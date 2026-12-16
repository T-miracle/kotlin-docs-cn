[//]: # (title: 为 Kotlin Multiplatform 应用配置 GitHub Actions 持续集成)

<web-summary>了解如何使用 GitHub Actions 为 Kotlin Multiplatform（KMP）应用设置持续集成（CI/CD）。
使用 CI 运行共享测试，并为 iOS、Android 和桌面端构建制品。</web-summary>

本指南通过示例介绍如何使用 GitHub Actions 为 Kotlin Multiplatform 应用设置持续集成。你将配置一个工作流，每当有人向 `main` 分支推送更改或提交拉取请求时，工作流就会运行共享测试，并为 Android、iOS 和桌面端构建制品。

本指南基于 [Jetcaster KMP 示例](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/)。你可以查看[仓库中的操作和工作流配置](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/tree/main/.github)，也可以按照下文的详细步骤操作。

本指南建议将 CI 配置分为两部分：

* [用于设置 Java 和 Gradle 的可复用 GitHub 组合操作](#create-a-composite-action-for-gradle-setup)。
* [GitHub Actions 主工作流](#define-the-build-workflow)，负责在每次向 `main` 分支推送更改或提交拉取请求时
  运行测试并触发各平台的构建。

## 创建用于设置 Gradle 的组合操作 {id=create-a-composite-action-for-gradle-setup}

创建一个[组合操作](https://docs.github.com/en/actions/tutorials/create-actions/create-a-composite-action)，让各个作业的 Java 和 Gradle 配置保持同步。你将在工作流的不同作业中复用该操作，确保所有构建使用相同的配置。

在本例中，该操作会安装 Java 17 并配置默认的 Gradle 版本。要设置该操作，请创建 `.github/actions/gradle-setup/action.yml` 文件：

```yaml
name: gradle-setup
description: Setup Java and Gradle
runs:
  using: "composite"
  steps:
    - name: Setup Java
      uses: actions/setup-java@v4.0.0
      with:
        java-version: "17"
        distribution: "temurin"
    - name: Setup Gradle
      uses: gradle/actions/setup-gradle@v5.0.0
```

## 定义构建工作流 {id=define-the-build-workflow}

定义工作流的运行时机并配置 Gradle 选项：

* 每次向 `main` 分支推送更改或提交拉取请求时，都应运行工作流。
* Gradle 选项应禁用 Gradle 守护进程，并启用并行执行和缓存。

创建 `.github/workflows/build.yml` 文件，添加以下基本配置：

```yaml
name: Build

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]
  workflow_dispatch:

env:
  GRADLE_OPTS: "-Dorg.gradle.jvmargs=-Xmx4096M -Dorg.gradle.daemon=false -Dorg.gradle.parallel=true -Dorg.gradle.caching=true"
```

使用这份配置后，你还可以通过 [workflow_dispatch](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) 手动触发工作流。

现在可以添加运行测试和构建应用制品的作业了。

### 运行共享测试 {id=run-shared-tests}

此作业使用 Gradle 的 `jvmTest` 任务运行测试，在为所有平台构建应用之前验证更改：

1. 检出要运行测试的仓库。
2. 使用之前准备的 `gradle-setup` 组合操作设置 Java 和 Gradle。
3. 使用 `./gradlew` 命令运行测试。
4. 将 `**/build/reports/tests/` 目录中的测试报告作为制品上传。

要设置此作业，请将以下内容添加到 `.github/workflows/build.yml` 文件中：

```yaml
jobs:
  test:
    name: Run tests
    runs-on: ubuntu-latest
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Gradle setup
        uses: ./.github/actions/gradle-setup

      - name: Run unit tests
        run: ./gradlew jvmTest

      - name: Upload test reports
        uses: actions/upload-artifact@v4
        with:
          name: test-reports
          path: "**/build/reports/tests/"
```

测试运行完成后，工作流应开始构建应用制品。

### 构建 Android 调试包 {id=build-the-android-debug-package}

此作业使用 Gradle 的 `:mobile:assembleDebug` 任务构建 Android 调试版 APK：

1. 检出用于构建应用包的仓库。
2. 使用之前准备的 `gradle-setup` 组合操作设置 Java 和 Gradle。
3. 使用 `./gradlew` 命令构建 APK。
4. 上传 `mobile/build/outputs/apk/debug/` 目录中生成的应用包。

在 `.github/workflows/build.yml` 文件的 `jobs` 部分继续添加以下内容：

```yaml
jobs:
  # ...
  build-android:
    name: Build Android
    runs-on: ubuntu-latest
    needs: test
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Gradle setup
        uses: ./.github/actions/gradle-setup

      - name: Build Android debug APK
        run: ./gradlew :mobile:assembleDebug

      - name: Upload Android debug APK
        uses: actions/upload-artifact@v4
        with:
          name: android-apk
          path: mobile/build/outputs/apk/debug/*.apk
```

### 构建 iOS 模拟器应用 {id=build-the-ios-simulator-application}

此作业面向 iOS 模拟器构建应用，因此无需正式为应用签名。构建使用 `xcodebuild` 完成：

1. 检出用于构建应用的仓库。
2. 使用之前准备的 `gradle-setup` 组合操作设置 Java 和 Gradle。
3. 使用 `xcodebuild` 构建 iOS 应用。示例展示了 Jetcaster KMP 项目使用的选项。
4. 将包含已构建应用的文件夹（`build/Build/Products/Debug-iphonesimulator/*` 下的全部内容）作为制品上传。

iOS 应用在包含 `xcodebuild` 的 macOS 运行器（`macos-latest`）上构建。

继续修改 `.github/workflows/build.yml` 文件：

```yaml
jobs:
  #...
  build-ios:
    name: Build iOS simulator app
    runs-on: macos-latest
    needs: test
    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Gradle setup
        uses: ./.github/actions/gradle-setup

      - name: Build iOS simulator app
        run: |
          xcodebuild build \
          -project JetcasterMigration/JetcasterMigration.xcodeproj \
          -configuration Debug \
          -scheme JetcasterMigration \
          -sdk iphonesimulator \
          -derivedDataPath ./build \
          -verbose

      - name: Upload app folder
        uses: actions/upload-artifact@v4
        with:
          name: iphonesimulator-app
          path: build/Build/Products/Debug-iphonesimulator/*
```

## 推送并测试 CI 配置 {id=push-and-test-your-ci}

将工作流配置推送到 `main` 分支，或创建包含这些配置文件的拉取请求时，CI 工作流就会首次触发。

你可以在仓库的 **Actions** 选项卡中查看工作流结果，确认一切运行正常。

记住，你还可以手动触发工作流。在左侧操作列表中选择相应的工作流，然后点击 **Run workflow**。

## 下一步 {id=what-s-next}

有关完整的 CI 配置示例，请参阅 [Jetcaster 示例](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/tree/main/.github)。它还包含为 macOS、Windows 和 Linux 构建桌面 JVM 应用的作业。

有关如何使用 GitHub Actions 将应用发布到应用商店，请参阅 [Marco Gomiero 撰写的系列文章](https://www.marcogomiero.com/posts/2024/kmp-ci-ios/)。
