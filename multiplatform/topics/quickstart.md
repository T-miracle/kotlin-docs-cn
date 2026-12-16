[//]: # (title: Kotlin Multiplatform 快速入门)

<web-summary>JetBrains 为 IntelliJ IDEA 和 Android Studio 提供官方 Kotlin 开发支持。</web-summary>

<secondary-label ref="IntelliJ IDEA"/>
<secondary-label ref="Android Studio"/>

本教程将带你构建并运行一个简单的 Kotlin Multiplatform 应用，其界面使用 Compose Multiplatform 编写。

## 选择构建工具 {id=choose-a-build-tool}

本快速入门指南介绍如何在 IDE 中使用 Gradle 创建和运行 Kotlin Multiplatform 项目。Gradle 既适用于新建项目，也可继续用于现有的 Gradle 项目。如果你希望在项目中引入 Kotlin Multiplatform，或想在熟悉的 Gradle 环境中尝试多平台开发，可以从这篇指南开始。

如果要从头创建项目，也可以试试 JetBrains 专为 Kotlin Multiplatform 打造的 Kotlin Toolchain。它提供命令行界面（CLI），配置格式清晰易懂，很适合用于 AI 工作流。

<a href="kotlin-toolchain.md" as="button" mode="rock" icon="arrow-right" icon-position="right">使用 Kotlin Toolchain 开始 KMP 开发</a>

## 设置环境 {id=set-up-the-environment}

先配置 IntelliJ IDEA 或 Android Studio、`ANDROID_HOME` 环境变量以及 Xcode。

1. 选择并安装 IDE。IntelliJ IDEA 和 Android Studio 都全面支持 KMP。
    
    建议使用 [JetBrains Toolbox 应用](https://www.jetbrains.com/toolbox/app/)安装 IDE。若要单独安装，请下载 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 或 [Android Studio](https://developer.android.com/studio) 的安装程序。

    为获得最佳体验，请使用最新稳定版。

2. 安装 Kotlin Multiplatform IDE 插件。可以在插件市场（**Settings | Plugins | Marketplace**）中查找，也可以从[插件网页](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)安装。
    
3. 如果尚未设置 `ANDROID_HOME` 环境变量，请根据所用的命令行环境进行设置。

    <tabs>
    <tab title= "Bash or Zsh">
   
    将以下命令添加到 `.profile` 或 `.zprofile` 文件中。
        
    ```shell
    export ANDROID_HOME=~/Library/Android/sdk
    ```
   
    </tab>
    <tab title= "Windows PowerShell or CMD">

    在 PowerShell 中，可以使用以下命令添加持久环境变量（详见 [PowerShell 文档](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables)）。

    ```shell
    [Environment]::SetEnvironmentVariable('ANDROID_HOME', '<path to the SDK>', 'Machine')
    ```

    在 CMD 中，请使用 [`setx`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/setx) 命令。
    
    ```shell
    setx ANDROID_HOME "<path to the SDK>"
    ```
    </tab>
    </tabs>

4. 要创建 iOS 应用，需要一台安装了 [Xcode](https://apps.apple.com/us/app/xcode/id497799835) 的 macOS 计算机。IDE 会在后台调用 Xcode 来构建 iOS 框架。

    开始开发 KMP 项目之前，请至少启动一次 Xcode，让它完成初始设置。

    > 每次更新 Xcode 后，都需要手动启动它并下载更新后的工具。Kotlin Multiplatform IDE 插件会执行环境预检，在 Xcode 配置有误时发出提醒。
    >
    {style="note"}

## 创建项目 {id=create-a-project}

<tabs>
<tab title= "IntelliJ IDEA">

使用 Kotlin Multiplatform 项目生成器创建项目。

1. 在主菜单中选择 **File** | **New** | **Project**。
2. 在左侧列表中选择 **Kotlin Multiplatform**。根据需要设置 **Name** 和 **Location**。**Project ID** 会根据项目名称自动生成。
3. 下文以 **Gradle** 项目为例。继续之前，请确保在 **Build system** 中选择了 **Gradle**。
4. 要试用所有支持的平台，请选择 Android、iOS、Desktop、Web 和 Server。在 **UI implementation** 中保持选中 **Share UI**，以便在对应目标上使用 Compose Multiplatform 作为界面框架。

   > 桌面目标自动包含 [](compose-hot-reload.md) 功能，保存代码后即可看到界面变化。即使不打算开发桌面应用，也可以在项目中添加桌面目标，加快界面代码的迭代。
   > 
   {style="note"}

5. 点击 **Create** 按钮，等待 IDE 生成并导入项目。

![IntelliJ IDEA 向导使用默认设置，并选中了 Android、iOS、桌面和 Web 平台](idea-wizard-1step.png){width=600}

</tab>
<tab title= "Android Studio">

使用向导创建新项目。

1. 在主菜单中选择 **File** | **New** | **New project**。
2. 在默认的 **Phone and Tablet** 模板类别中选择 **Kotlin Multiplatform**。

    ![在 Android Studio 中新建项目的第一步](as-wizard-1.png){width="400"}

3. 根据需要设置项目名称、包名和保存位置，然后点击 **Next**。请将 **Build configuration language** 保持为 Kotlin DSL。
4. 要创建完整的演示项目，请选择所有可用平台，包括 Android、iOS、Desktop、Web 和 Server。在提供 **Share UI** 选项的平台上保持选中该选项，以便在对应目标上使用 Compose Multiplatform 作为界面框架。

   > 桌面目标自动包含 [](compose-hot-reload.md) 功能，保存代码后即可看到界面变化。即使不打算开发桌面应用，也可以在项目中添加桌面目标，加快界面代码的迭代。
   >
   {style="note"}

5. 点击 **Finish** 按钮，等待 IDE 生成并导入项目。

![Android Studio 向导的最后一步，已选中 Android、iOS、桌面和 Web 平台](as-wizard-3step.png){width=600}

</tab>
</tabs>

各平台共享的代码位于 `shared` 模块中。`Platform.kt` 文件中有一个用于获取平台名称的 [`expect`](multiplatform-expect-actual.md) 声明。

在不同平台上运行应用时，你会看到相同的界面布局，显示的平台名称则由各自的原生调用提供。

## 查看环境预检结果 {id=consult-the-preflight-checks}

为确保项目环境配置正确，请点击 IDE 右侧栏或底栏中的预检图标 ![带飞机图案的项目环境预检图标](ide-preflight-checks.png){width="20"}，打开 **Project Environment Preflight Checks** 工具窗口。

在此窗口中，可以查看哪些检查已通过、重新运行检查或更改检查设置。通常，窗口在检测到问题时自动打开，其他时候保持隐藏。

也可以在 **Search Everywhere** 对话框中找到预检命令。连按两次 <shortcut>Shift</shortcut>，搜索包含“preflight”的命令。

![在 Search Everywhere 中输入 preflight 后的搜索结果](double-shift-preflight-checks.png){width=600}

## 生成的项目包含哪些模块 {id=modules-in-the-generated-project}

IDE 导入项目后，你会看到以下部分或全部模块，具体取决于在 Kotlin Multiplatform 向导中选择的平台。

* **androidApp** 用于构建 Android 应用。
* **desktopApp** 用于构建 JVM 桌面应用。
* **iosApp** 是用于构建 iOS 应用的 Xcode 项目。它依赖 **shared** 模块，并将其作为 iOS 框架使用。
* **shared** 是一个 Kotlin Multiplatform 模块，包含 Android、桌面、iOS 和 Web 应用的通用代码。
* **webApp** 用于构建 Web 应用，包括 Kotlin/JS 和 Kotlin/Wasm 两个版本。
* 只有选择了服务器平台才会创建 **server** 和 **core** 模块。**core** 存放服务器与客户端应用共享的代码，**server** 用于配置服务端点。

  > 如果选择了服务器平台，IDE 会将应用入口集中放在 `app` 目录下。否则，应用模块会创建在项目根目录下。
  >
  {style="tip"} 

`shared` 模块会针对每个目标分别编译。例如，构建 Android 应用时，编译器将其视为 Kotlin/JVM 模块，构建 iOS 应用时则将其视为 Kotlin/Native 模块。

## 运行示例应用 {id=run-the-sample-apps}

IDE 向导创建的项目包含为 iOS、Android、桌面和 Web 应用生成的运行配置，以及用于运行服务器应用的 Gradle 任务。

要启动应用，请从 IDE 右上角的下拉菜单中选择运行配置，然后点击 **Run** 按钮。

<tabs>
<tab title="Android">

要运行 Android 应用，请启动 **androidApp** 运行配置。

![下拉菜单中高亮显示的 Android 运行配置](run-android-configuration.png){width=250}

默认情况下，应用会在第一台可用的虚拟设备上运行。

![在虚拟设备上运行的 Android 应用](run-android-app.png){width=300}

要手动创建 Android 运行配置（**Run | Edit Configurations**），请选择 **Android App** 作为运行配置模板，然后选择 **[project name].androidApp** 模块。

</tab>
<tab title="iOS">

> 构建 iOS 应用需要一台安装了 Xcode 的 macOS 计算机。
>
{style="note"}

选择 **iosApp** 运行配置和一台模拟设备。

![下拉菜单中高亮显示的 iOS 运行配置](run-ios-configuration.png){width=250}

此运行配置会在后台使用 Xcode 构建 iOS 应用，并通过 iOS 模拟器启动应用。首次构建时会收集原生依赖项并缓存构建数据，以加快后续运行速度。

![在虚拟设备上运行的 iOS 应用](run-ios-app.png){width=350}

</tab>
<tab title="Desktop">

桌面应用的默认运行配置名为 **desktopApp [hot] 🔥**。

![下拉菜单中高亮显示的默认桌面运行配置](run-desktop-configuration.png){width=250}

使用此配置即可运行 JVM 桌面应用。

![JVM 应用](run-desktop-app.png){width=600}

要手动创建支持热重载的桌面运行配置（**Run | Edit Configurations**），请选择 **Gradle** 运行配置模板，将其指向 **[app name]:desktopApp** Gradle 项目，并使用以下命令。

```shell
hotRun --mainClass "com.example.demo.MainKt"
```

</tab>
<tab title="Web">

默认会为 Web 创建两个运行配置，即 **webApp [wasmJs]** 和 **webApp [js]**。它们运行的是同一应用，分别由 Kotlin/Wasm 和 Kotlin/JS 构建。

![下拉菜单中高亮显示的默认 Wasm 运行配置](run-wasm-configuration.png){width=250}

启动此配置后，IDE 会构建 Kotlin/Wasm 应用，并在默认浏览器中打开它。

![浏览器中的 Web 应用](run-wasm-app.png){width=600}

要手动创建 Web 运行配置，请选择 **Gradle** 运行配置模板，将其指向 **[app name]:webApp** Gradle 项目并指定 `wasmJsBrowserDevelopmentRun` 任务。对于 Kotlin/JS 版本，请指定 `jsBrowserDevelopmentRun` 任务。

</tab>
</tabs>

## 排查问题 {id=troubleshooting}

设置 Kotlin Multiplatform 时遇到的问题通常源于 Java、Android SDK 或 Xcode 配置有误。  

### Java 和 JDK {id=java-and-jdk}

以下是与 Java 配置相关的常见问题。

* 某些工具可能找不到已安装的 Java，或者使用了错误的版本。请将 `JAVA_HOME` 环境变量设为相应 JDK 的安装目录（推荐使用 [JetBrains Runtime](https://github.com/JetBrains/JetBrainsRuntime)），然后将 `JAVA_HOME` 下的 `bin` 目录的路径追加到 `PATH` 变量中。
* 如果在 Android Studio 中遇到 Gradle JDK 问题，请选择 **Settings** | **Build, Execution, Deployment** | **Build Tools** | **Gradle**，检查配置是否正确。

### Android 工具 {id=android-tools}

如果无法启动 `adb` 等 Android 工具，请确保已将 `ANDROID_HOME/tools`、`ANDROID_HOME/tools/bin` 和 `ANDROID_HOME/platform-tools` 的路径添加到 `PATH` 环境变量中。

### Xcode {id=xcode}

如果 iOS 运行配置提示没有可用的虚拟设备，或者环境预检未通过，请启动 Xcode 并检查 iOS SDK 是否有更新。

### 获取帮助 {id=get-help}

* 在 **Kotlin Slack** 上[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)并加入 [#multiplatform](https://kotlinlang.slack.com/archives/C3PQML5NU) 频道。
* 在 **Kotlin Multiplatform 工具问题跟踪系统**中[报告新问题](https://youtrack.jetbrains.com/newIssue?project=KMT)。

## 下一步 {id=what-s-next}

通过以下入门教程，进一步了解 KMP 项目结构以及如何编写共享代码。

* [](compose-multiplatform-new-project.md)介绍如何使用 Compose Multiplatform 编写共享界面代码。
* [](multiplatform-upgrade-app.md)介绍如何在使用原生界面的多平台项目中编写共享代码。

深入了解 Kotlin Multiplatform 的具体应用场景。

* [使用多平台依赖项](multiplatform-add-dependencies.md)
* [组织多平台项目的代码和构建产物](multiplatform-project-configuration.md)
* 通过 [](compose-multiplatform-and-jetpack-compose.md) 了解 Compose Multiplatform 界面框架及其在 Compose 生态系统中的定位。

探索现有的 KMP 代码。

* [示例](multiplatform-samples.md)包含 JetBrains 官方示例和展示 KMP 功能的精选项目。
* GitHub 上的相关主题
  * [kotlin-multiplatform](https://github.com/topics/kotlin-multiplatform) 收录了使用 Kotlin Multiplatform 开发的项目。
  * [kotlin-multiplatform-sample](https://github.com/topics/kotlin-multiplatform-sample) 收录了使用 KMP 编写的示例项目。
* [klibs.io](https://klibs.io) 是 KMP 库搜索平台。它为 GitHub 上的项目和 Maven Central 中的构件建立索引，可精细筛选搜索结果，并[支持 AI 工作流](https://klibs.io/ai)。
