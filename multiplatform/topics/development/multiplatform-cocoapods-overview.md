[//]: # (title: CocoaPods 概览与配置)

<tldr>
   这是一种本地集成方式，适用于以下情况：<br/>

   * 你采用单一仓库，其中的 iOS 项目使用 CocoaPods。
   * 你的 Kotlin Multiplatform 项目有 CocoaPods 依赖项。<br/>

   [选择最适合你的集成方式](multiplatform-ios-integration-overview.md)
</tldr>

Kotlin/Native 支持与 [CocoaPods 依赖管理器](https://cocoapods.org/)集成。你既可以添加对 Pod 库的依赖，也可以将 Kotlin 项目用作 CocoaPods 依赖项。

> CocoaPods 集成方式不能与[直接集成](multiplatform-direct-integration.md)使用的 `embedAndSignAppleFrameworkForXcode` 机制同时使用。
>
{style="warning"}

你可以直接在 IntelliJ IDEA 或 Android Studio 中管理 Pod 依赖项，并使用代码高亮和补全等功能。借助 Gradle，你可以构建整个 Kotlin 项目，无需切换到 Xcode。

只有在修改 Swift/Objective-C 代码或在 Apple 模拟器或真机上运行应用时，才需要 Xcode。要使用 Xcode，请先[更新 Podfile](#update-podfile-for-xcode)。

## 配置 CocoaPods 环境 {id=set-up-an-environment-to-work-with-cocoapods}

选择你喜欢的安装工具来安装 [CocoaPods 依赖管理器](https://cocoapods.org/)：

<tabs>
<tab title="RVM">

1. 如果尚未安装 [RVM](https://rvm.io/rvm/install)，请先安装。
2. 安装 Ruby。你可以选择特定版本：

    ```bash
    rvm install ruby %rubyVersion%
    ```

3. 安装 CocoaPods：

    ```bash
    sudo gem install -n /usr/local/bin cocoapods
    ```

</tab>
<tab title="Rbenv">

1. 如果尚未安装 rbenv，请先[从 GitHub 安装 rbenv](https://github.com/rbenv/rbenv#installation)。
2. 安装 Ruby。你可以选择特定版本：

    ```bash
    rbenv install %rubyVersion%
    ```

3. 将该 Ruby 版本设为特定目录的本地版本，或整台计算机的全局版本：

    ```bash
    rbenv global %rubyVersion%
    ```
    
4. 安装 CocoaPods：

    ```bash
    sudo gem install -n /usr/local/bin cocoapods
    ```

</tab>
<tab title="系统自带的 Ruby">

> 此安装方式不适用于搭载 Apple M 系列芯片的设备。请使用其他工具配置 CocoaPods 环境。
>
{style="note"}

你可以使用 macOS 通常自带的 Ruby 安装 CocoaPods 依赖管理器：

```bash
sudo gem install cocoapods
```

</tab>
<tab title="Homebrew">

> 使用 Homebrew 安装 CocoaPods 可能会遇到兼容性问题。
>
> 安装 CocoaPods 时，Homebrew 还会安装使用 Xcode 所需的 [Xcodeproj](https://github.com/CocoaPods/Xcodeproj) gem 包。但 Homebrew 无法更新该包，如果已安装的 Xcodeproj 尚不支持最新版 Xcode，安装 Pod 时就会报错。遇到这种情况时，请尝试使用其他工具安装 CocoaPods。
>
{style="warning"}

1. 如果尚未安装 [Homebrew](https://brew.sh/)，请先安装。
2. 安装 CocoaPods：

    ```bash
    brew install cocoapods
    ```

</tab>
</tabs>

如果在安装过程中遇到问题，请参阅[可能遇到的问题及解决方法](#possible-issues-and-solutions)。

## 创建项目 {id=create-a-project}

配置好 CocoaPods 环境后，就可以配置 Kotlin Multiplatform 项目以使用 Pod。下面以新生成的项目为例介绍配置步骤：

1. 使用 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)
   或 [Kotlin Multiplatform 网页向导](https://kmp.jetbrains.com)生成面向 Android 和 iOS 的新项目。
   如果使用网页向导，请解压下载的压缩包，然后在 IDE 中导入项目。
2. 将 Kotlin CocoaPods Gradle 插件添加到版本目录
   （`gradle/libs.versions.toml` 文件）中：

   ```toml
   [plugins]
   kotlinCocoapods = { id = "org.jetbrains.kotlin.native.cocoapods", version.ref = "kotlin" }
   ```

3. 打开项目根目录下的 `build.gradle.kts` 文件，将以下别名添加到 `plugins {}` 块中：

   ```kotlin
   alias(libs.plugins.kotlinCocoapods) apply false
   ```

4. 打开要集成 CocoaPods 的模块（例如 `sharedLogic` 模块），将以下别名
   添加到 `build.gradle.kts` 文件的 `plugins {}` 块中：

   ```kotlin
   alias(libs.plugins.kotlinCocoapods)
   ```

现在可以[在 Kotlin Multiplatform 项目中配置 CocoaPods](#configure-the-project) 了。

## 配置项目 {id=configure-the-project}

要在多平台项目中配置 Kotlin CocoaPods Gradle 插件，请执行以下步骤：

1. 在项目共享模块的 `build.gradle(.kts)` 文件中同时应用 CocoaPods 插件和 Kotlin Multiplatform 插件。

   > 如果你已[使用 IDE 插件或网页向导创建项目](#create-a-project)，请跳过此步骤。
   > 
   {style="note"}
    
    ```kotlin
    plugins {
        kotlin("multiplatform") version "%kotlinVersion%"
        kotlin("native.cocoapods") version "%kotlinVersion%"
    }
    ```

2. 在 `cocoapods` 块中配置 Podspec 文件的 `version`、`summary`、`homepage` 和 `baseName`：
    
    ```kotlin
    plugins {
        kotlin("multiplatform") version "%kotlinVersion%"
        kotlin("native.cocoapods") version "%kotlinVersion%"
    }
 
    kotlin {
        cocoapods {
            // Required properties
            // Specify the required Pod version here
            // Otherwise, the Gradle project version is used
            version = "1.0"
            summary = "Some description for a Kotlin/Native module"
            homepage = "Link to a Kotlin/Native module homepage"
   
            // Optional properties
            // Configure the Pod name here instead of changing the Gradle project name
            name = "MyCocoaPod"

            framework {
                // Required properties              
                // Framework name configuration. Use this property instead of deprecated 'frameworkName'
                baseName = "MyFramework"
                
                // Optional properties
                // Specify the framework linking type. It's dynamic by default. 
                isStatic = false
                // Dependency export
                // Uncomment and specify another project module if you have one:
                // export(project(":<your other KMP module>"))
                transitiveExport = false // This is default.
            }

            // Maps custom Xcode configuration to NativeBuildType
            xcodeConfigurationToNativeBuildType["CUSTOM_DEBUG"] = NativeBuildType.DEBUG
            xcodeConfigurationToNativeBuildType["CUSTOM_RELEASE"] = NativeBuildType.RELEASE
        }
    }
    ```

    > 请在 [Kotlin Gradle 插件仓库](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/targets/native/cocoapods/CocoapodsExtension.kt)中查看 Kotlin DSL 的完整语法。
    >
    {style="note"}
    
3. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。
4. 生成 [Gradle Wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html)，避免在 Xcode 构建期间
   出现兼容性问题。

应用 CocoaPods 插件后，插件会执行以下操作：

* 为所有 macOS、iOS、tvOS 和 watchOS 目标添加 `debug` 和 `release` 两种框架作为输出二进制文件。
* 创建 `podspec` 任务，用于为项目生成 [Podspec](https://guides.cocoapods.org/syntax/podspec.html)
  文件。

`Podspec` 文件包含输出框架的路径以及若干脚本阶段，用于在构建 Xcode 项目时自动构建此框架。

## 为 Xcode 更新 Podfile {id=update-podfile-for-xcode}

要将 Kotlin 项目导入 Xcode 项目，请执行以下步骤：

1. 修改 Kotlin 项目 iOS 部分的 Podfile：

   * 如果项目的依赖项来自 Git、HTTP 或自定义 Podspec 仓库，请在 Podfile 中指定
     Podspec 的路径。

     例如，如果添加了对 `podspecWithFilesExample` 的依赖，请在 Podfile 中声明其 Podspec 路径：

     ```ruby
     target 'ios-app' do
        # ... other dependencies ...
        pod 'podspecWithFilesExample', :path => 'cocoapods/externalSources/url/podspecWithFilesExample' 
     end
     ```

     `:path` 应指向该 Pod 的文件路径。

   * 如果从自定义 Podspec 仓库添加库，请在 Podfile 开头指定规范的[位置](https://guides.cocoapods.org/syntax/podfile.html#source)：



     ```ruby
     source 'https://github.com/Kotlin/kotlin-cocoapods-spec.git'

     target 'kotlin-cocoapods-xcproj' do
         # ... other dependencies ...
         pod 'example'
     end
     ```

2. 在项目目录中运行 `pod install`。

   首次运行 `pod install` 时会创建 `.xcworkspace` 文件，其中包含
   原来的 `.xcodeproj` 和 CocoaPods 项目。
3. 关闭 `.xcodeproj`，改为打开新建的 `.xcworkspace` 文件，以免项目依赖项出现问题。
4. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

如果不对 Podfile 做上述修改，`podInstall` 任务会失败，CocoaPods 插件也会在日志中输出错误消息。

## 可能遇到的问题及解决方法 {id=possible-issues-and-solutions}

### 安装 CocoaPods {id=cocoapods-installation initial-collapse-state="collapsed" collapsible="true"}

#### 安装 Ruby {id=ruby-installation}

CocoaPods 用 Ruby 编写，可以通过 macOS 通常自带的 Ruby 安装。Ruby 1.9 及更高版本内置了 RubyGems 包管理框架，可以帮助你安装 [CocoaPods 依赖管理器](https://guides.cocoapods.org/using/getting-started.html#installation)。

如果安装或运行 CocoaPods 时遇到问题，请按照[本指南](https://www.ruby-lang.org/en/documentation/installation/)安装 Ruby，或参阅 [RubyGems 网站](https://rubygems.org/pages/download/)安装该框架。

#### 版本兼容性 {id=version-compatibility}

我们建议使用最新版 Kotlin。此 CocoaPods 配置要求的最低 Kotlin 版本为 1.7.0。

### 使用 Xcode 时出现构建错误 {id=build-errors-when-using-xcode initial-collapse-state="collapsed" collapsible="true"}

某些 CocoaPods 安装方式可能导致 Xcode 构建错误。通常，Kotlin Gradle 插件会在 `PATH` 中查找 `pod` 可执行文件，但查找结果可能因环境而异。

要显式设置 CocoaPods 的安装路径，可以手动或通过 shell 命令将路径添加到项目的 `local.properties` 文件中：

* 如果使用代码编辑器，请将以下行添加到 `local.properties` 文件中：

    ```text
    kotlin.apple.cocoapods.bin=/Users/Jane.Doe/.rbenv/shims/pod
    ```

* 如果使用终端，请运行以下命令：

    ```shell
    echo -e "kotlin.apple.cocoapods.bin=$(which pod)" >> local.properties
    ```

### 找不到模块或框架 {id=module-or-framework-not-found initial-collapse-state="collapsed" collapsible="true"}

安装 Pod 时，可能会遇到与 [C 互操作](https://kotlinlang.org/docs/native-c-interop.html)有关的 `module 'SomeSDK' not found` 或 `framework 'SomeFramework' not found` 错误。请尝试以下解决方法：

#### 更新软件包 {id=update-packages}

更新安装工具和已安装的包（gem）：

<tabs>
<tab title="RVM">

1. 更新 RVM：

   ```bash
   rvm get stable
   ```

2. 更新 Ruby 的包管理器 RubyGems：

    ```bash
    gem update --system
    ```

3. 将所有已安装的 gem 包升级到最新版：

    ```bash
    gem update
    ```

</tab>
<tab title="Rbenv">

1. 更新 rbenv：

    ```bash
    cd ~/.rbenv
    git pull
    ```

2. 更新 Ruby 的包管理器 RubyGems：

    ```bash
    gem update --system
    ```

3. 将所有已安装的 gem 包升级到最新版：

    ```bash
    gem update
    ```

</tab>
<tab title="Homebrew">

1. 更新 Homebrew 包管理器：

   ```bash
   brew update
   ```

2. 将所有已安装的软件包升级到最新版：

   ```bash
   brew upgrade
   ````

</tab>
</tabs>

#### 指定框架名称 {id=specify-the-framework-name}

1. 在下载的 Pod 目录 `[shared_module_name]/build/cocoapods/synthetic/IOS/Pods/...` 中
   查找 `module.modulemap` 文件。
2. 检查模块中的框架名称，例如 `SDWebImageMapKit {}`。如果框架名称与 Pod 名称不一致，
   请显式指定框架名称：

    ```kotlin
    pod("SDWebImage/MapKit") {
        moduleName = "SDWebImageMapKit"
    }
    ```

#### 指定头文件 {id=specify-headers}

如果 Pod 不包含 `.modulemap` 文件（如 `pod("NearbyMessages")`），请显式指定主头文件：

```kotlin
pod("NearbyMessages") {
    version = "1.1.1"
    headers = "GNSMessages.h"
}
```

详情请参阅 [CocoaPods 文档](https://guides.cocoapods.org/)。如果以上方法都无效，错误仍然存在，请在 [YouTrack](https://youtrack.jetbrains.com/newissue?project=kt) 中提交问题。

### 应用包缺少资源 {id=missing-resources-in-the-app-bundle initial-collapse-state="collapsed" collapsible="true"}

如果 iOS 应用构建成功却在启动时崩溃，或者最终的 `.ipa` 包中缺少自定义字体、图片等资源，可能是 Pod 与项目的集成方式有问题。

**预防方法**：请使用 Kotlin CocoaPods Gradle 插件提供的 Gradle 任务 `podInstall`，避免直接运行 `pod install` 命令。该任务会创建所需目录并自动完成配置：

```bash
./gradlew podInstall
open iosApp/iosApp.xcworkspace
```

**问题原因**：在尚未构建过的项目中（例如刚克隆仓库后或在 CI/CD 流水线中）运行原生 `pod install` 命令时，资源目录还没有创建。Compose Multiplatform Gradle 插件在生成的 `.podspec` 文件中指定了资源位置 `spec.resources = ['build/compose/cocoapods/compose-resources']`，但该路径只有在构建后才存在。因此，CocoaPods 会忽略这个不存在的目录，在配置 Xcode 项目时遗漏这些资源。之后即使构建项目时生成了资源，Xcode 也不会将它们复制到最终的应用包中。

### Rsync 错误 {id=rsync-error initial-collapse-state="collapsed" collapsible="true"}

你可能会遇到 `rsync error: some files could not be transferred` 错误。这是一个[已知问题](https://github.com/CocoaPods/CocoaPods/issues/11946)，发生在 Xcode 的应用目标启用了用户脚本沙盒的情况下。

要解决此问题，请执行以下步骤：

1. 在应用目标中禁用用户脚本沙盒：

   ![禁用 CocoaPods 用户脚本沙盒](disable-sandboxing-cocoapods.png){width=700}

2. 停止可能已在沙盒中运行的 Gradle 守护进程：

    ```shell
    ./gradlew --stop
    ```

## 下一步 {id=what-s-next}

* [在 Kotlin 项目中添加对 Pod 库的依赖](multiplatform-cocoapods-libraries.md)
* [配置 Kotlin 项目与 Xcode 项目之间的依赖关系](multiplatform-cocoapods-xcode.md)
* [查看完整的 CocoaPods Gradle 插件 DSL 参考](multiplatform-cocoapods-dsl-reference.md)
