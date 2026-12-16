[//]: # (title: 使用 Kotlin Toolchain 创建并发布 Kotlin Multiplatform 应用)

[Kotlin Toolchain](https://kotlin-toolchain.org/) 是 JetBrains 推出的一款工具，用于构建、测试、运行和发布 Kotlin 项目。它提供命令行界面（CLI）和声明式配置，因此你可以在终端或 IDE 中工作，也可以使用 AI 辅助开发工具。只需少量设置和配置，编程智能体就能借助 Kotlin Toolchain 完成从创建项目到发布应用的整个流程。

[Kotlin AI 技能官方仓库](https://github.com/Kotlin/kotlin-agent-skills/tree/main)中包含专为 Kotlin Toolchain 设计的技能。

本文将带你使用 Kotlin Toolchain 从头创建一个 Kotlin Multiplatform 项目。

也可以直接向智能体提出以下请求：

```text
Create a new Kotlin Multiplatform app for Android, iOS, desktop, and web with the Kotlin Toolchain CLI (https://kotlin-toolchain.org/latest).
```

> Kotlin Toolchain 目前处于 [Alpha 阶段](supported-platforms.md#general-kotlin-stability-levels)。
> 欢迎在 Kotlin Multiplatform 项目中试用，
> 并在 [YouTrack](https://youtrack.jetbrains.com/issues/KTC)
> 和 [Slack 专用频道](https://kotlinlang.slack.com/archives/C062WG3A7T8)中提交反馈。
>
{style="note"}

## 前提条件 {id=prerequisites}

### 安装 Kotlin Toolchain CLI {id="toolchain-script-install"}

智能体可以自行安装 Kotlin Toolchain，你也可以使用安装脚本手动安装：

<tabs>
<tab title="macOS 或 Linux">

```shell
curl -fsSL https://kotl.in/install.sh | sh
```

</tab>

<tab title="Windows">

```shell
powershell -ExecutionPolicy ByPass -c "irm 'https://kotl.in/install.ps1' | iex"
```

</tab>
</tabs>

安装脚本会下载 Kotlin Toolchain CLI，将其放到 `~/.local/bin` 目录中，并确保该目录已加入 `PATH`。无需使用 `sudo` 命令。

运行 `kotlin --version`，检查 CLI 是否可用。

### 构建 iOS 应用 {id=building-ios-apps}

使用 Kotlin Toolchain 时，无需打开 Xcode，就能直接在 CLI 或 IDE 中完成 iOS 开发流程中的大部分工作，包括构建、运行和发布应用。

需要 Xcode 时，Kotlin Toolchain 会提示你安装并说明如何设置。建议从 [App Store](https://apps.apple.com/us/app/xcode/id497799835) 安装 Xcode。

安装 Xcode 是为了向 Kotlin Toolchain 提供构建 iOS 应用所需的命令行工具，并支持某些项目特有的工作流程。

## 创建项目 {id=create-a-project}

使用 Kotlin Toolchain 生成新项目的步骤如下：

1. 进入希望 Kotlin Toolchain 在其中创建项目的目录，例如 **Projects**。
2. 运行以下命令：

   ```shell
   kotlin new
   ```

3. 系统提示输入项目路径时，输入目录名称，例如 `ktc-kmp`。
4. 在模板列表中选择 **Kotlin Multiplatform application**。
5. 按**空格键**选择或取消选择目标平台，按 **Enter** 确认。

   > 即使最终的应用只面向 Android 和 iOS，也可以考虑添加桌面目标。
   > 这样可以加快开发和迭代速度，还能使用 [Compose 热重载](compose-hot-reload.md)，
   > 无需重启应用即可查看界面更改。
   >
   {style="tip"}

6. 输入项目 ID，或留空让工具根据目录名生成默认 ID。

   整个项目都会使用该 ID 标识应用，包括 Kotlin 包名、Android 命名空间和应用 ID，以及 iOS 的应用包标识符。

7. 确认安装 AI 智能体配置。这会创建项目专属的 AGENTS.md 文件，提供通用建议，
   并生成 MCP 服务器配置。
8. 按**空格键**选择你常用的 AI 智能体，按 **Enter** 确认。

Kotlin Toolchain 会生成项目，包括配置文件、源代码和包装器脚本。默认还会初始化 Git 仓库。

生成的项目包含多个 `*App` 模块，分别提供各平台的应用入口点，还有一个存放通用代码的 `shared` 模块。项目级 `project.yaml` 文件列出了所有模块，每个模块通过自己的 `module.yaml` 文件进行配置。每个应用模块都显式依赖 `shared` 模块。以 Android 模块为例：

```yaml
# androidApp/module.yaml
product: android/app

dependencies:
  # Shared module dependency
  - //shared
  # Android-specific dependency
  - $libs.androidx.activity.compose
  - $compose.preview
  - $compose.uiTooling

settings:
  compose: enabled
  android:
    namespace: org.example.ktckmp
    applicationId: org.example.ktckmp
```

每个模块的基本结构都遵循 [KMP 源码集模型](multiplatform-discover-project.md#source-sets)，只是命名方式有所不同，例如使用 `src@android` 代替 `androidMain`。

## 运行项目 {id=run-the-project}

运行项目的步骤如下：

1. 进入项目目录（上例中的 `ktc-kmp`）。
2. 运行 `kotlin run`，查看可运行的应用列表。
   可用模块与生成项目时选择的目标平台相对应：

    ```shell
    $ kotlin run
    
    Multiple modules are available to run, please choose:
    ❯ desktopApp (with Hot Reload 🔥)
    androidApp
    iosApp    
    webApp
    ```

3. 也可以使用 `-m`（`--module`）选项直接运行某个模块，例如：

    ```shell
    # Build and run the desktop JVM app
    kotlin run -m desktopApp
    ```

## 发布应用 {id=publish-the-applications}

确认应用运行效果符合预期后，就可以发布了。

### iOS {id=for-ios}

Kotlin Toolchain 简化了发布到 [TestFlight](https://developer.apple.com/testflight/) 的配置流程。要发布 iOS 应用，请运行：

```shell
kotlin publish testflight
```

此命令会启动一个提供详细说明的向导，引导你使用 [App Store Connect](https://appstoreconnect.apple.com/login) API 密钥设置发布流程，只需少量手动操作。后续发布时，运行同一条命令即可自动完成发布。

如需手动设置和发布，请参阅 [Kotlin Toolchain 文档](https://kotlin-toolchain.org/latest/user-guide/publishing/ios-application)。

### Android {id=for-android}

要设置并发布 Android 应用，请按照 [Kotlin Toolchain 文档](https://kotlin-toolchain.org/latest/user-guide/publishing/android-application)中的说明操作。

### 其他目标平台 {id=other-target-platforms}

你也可以打包 [JVM 应用](https://kotlin-toolchain.org/latest/user-guide/product-types/jvm-app/#packaging)或 [Wasm 应用](https://kotlin-toolchain.org/latest/user-guide/product-types/wasm-js-app/#packaging)，但目前尚未完全支持这些平台上的发布流程。

## 在 IntelliJ IDEA 或 Android Studio 中开发项目 {id=work-on-a-project-in-intellij-idea-or-android-studio}

你可以在 IntelliJ IDEA 或 Android Studio 中开发并运行该项目。

> 要在 Android Studio 中使用 Kotlin Toolchain 的全部功能，请使用[最新稳定版](https://developer.android.com/studio/releases)，
> 至少需要 Android Studio Rabbit。
>
{style="tip"}

安装 [Kotlin Multiplatform 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)，为 IDE 添加对 Kotlin Multiplatform 项目的支持，以及对 Kotlin Toolchain 项目结构和运行配置的支持。

### 直接在 IDE 中创建项目 {id=create-a-project-directly-in-the-ide}

安装 Kotlin Multiplatform 和 Kotlin Toolchain 插件后，也可以直接在 IDE 中创建项目：

1. 打开 IntelliJ IDEA 或 Android Studio。
2. 选择 **File** | **New** | **Project**。
3. 选择 **Kotlin Multiplatform**，然后在 **Build system** 中选择 **Kotlin Toolchain**。
4. 填写其余项目详情，点击 **Create**。

项目创建并导入后，IDE 会自动为所有已声明的模块注册运行配置，你可以从 IDE 工具栏运行相应的应用。

## 下一步 {id=what-s-next}

* 有关 Kotlin Toolchain 的定义及用途，请参阅[产品常见问题解答](https://kotlin-toolchain.org/latest/faq/)。
* [从头开始的教程](https://kotlin-toolchain.org/latest/getting-started/tutorial/)
  展示了如何使用 Kotlin Toolchain 创建“Hello, World!”项目，并逐步将其转换为采用复杂模板化配置的多平台项目。
* 要深入了解 Kotlin Toolchain，请参阅[用户指南](https://kotlin-toolchain.org/latest/user-guide/)。
