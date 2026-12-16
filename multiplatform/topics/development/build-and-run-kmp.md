[//]: # (title: 构建并运行 Kotlin Multiplatform 应用)

Kotlin Multiplatform 使用 Gradle 作为构建系统。IntelliJ IDEA 和 Android Studio 的 [KMP IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)还会自动生成专用的运行配置，支持 Compose 热重载等功能。

## 构建并运行 KMP 应用 {id="build-and-run-kmp-applications"}

构建 KMP 应用只需 Gradle 和 Java。IntelliJ IDEA 和 Android Studio 还提供了许多提高 KMP 开发效率的功能，涵盖环境管理、构建脚本编写和多平台代码开发等方面。

在同一个 IDE 中，你可以为应用支持的各个平台运行应用：

* Android 应用在可用的 Android 虚拟设备上运行。
* iOS 应用在设备中心列出的 iOS 模拟器上运行。要在 iOS 设备上运行应用，需要一台安装了 Xcode 的 Mac。
* 桌面应用在系统的 JVM 上运行。
* Web 应用在默认浏览器中运行。

KMP IDE 插件提供的运行配置比普通的 Gradle 构建任务更高效：它们只会针对相应的目标触发构建过程，而默认的 Gradle 构建任务则会始终构建所有目标的调试版本和发布版本。

### 在 Android 模拟器上运行你的应用 {id="run-your-application-on-android-emulator"}

默认运行配置会自动列出可用的 Android 虚拟设备。如果没有可用设备，或想模拟其他设备，可以通过 Android 设备管理器进行配置。在 IntelliJ IDEA 中，选择 **View | Tool Window | Device Manager**。如果使用 Android Studio，请参阅[官方指南](https://developer.android.com/studio/run/managing-avds)。

> Android Studio 的设备管理器通常提供更多设备选项。创建设备后，整个系统都可以使用它，包括 IntelliJ IDEA 中的运行配置。
>
{style="tip"}

创建设备后，即可在运行配置中选择它。

1. 在运行配置列表中选择 **androidApp**。
2. 选择 Android 虚拟设备，点击 **Run**：

![在 Android 设备上运行 Compose Multiplatform 应用](compose-run-android.png){width=352}

IDE 会运行应用。如果所选虚拟设备尚未启动，IDE 会先启动设备。

### 在 Android 真机上运行 {id="run-on-a-real-android-device"}

要在 KMP 运行配置中使用 Android 真机，请先[设置设备并将其连接到计算机](https://developer.android.com/studio/run/device)。

设置正确后，真机会与虚拟设备一起出现在可用设备列表中。

### 在 iOS 模拟器中运行你的应用 {id="run-your-application-on-ios-simulator"}

如果你在初始设置时尚未启动过 Xcode，请在运行 iOS 应用之前启动它。接下来安装 iOS 平台支持组件。在 Xcode 中，选择 **Xcode | Settings | Components**，确保至少安装了一个 iOS 模拟器。

在用于 Kotlin Multiplatform 开发的 IDE 中，从运行配置列表选择 iOS 配置，再从旁边的列表选择模拟设备，点击 **Run**：

![在 iOS 设备上运行 Compose Multiplatform 应用](compose-run-ios.png){width=405}

#### 在 iOS 真机上运行 {id="run-on-a-real-ios-device" initial-collapse-state="collapsed" collapsible="true"}

你也可以在 iOS 真机上运行多平台应用。开始之前，先设置与你的 [Apple ID](https://support.apple.com/en-us/HT204316) 关联的团队 ID。

##### 输入你的团队 ID {id="set-your-team-id"}

如果是首次为项目设置新的团队 ID，请选择 **File | Open Project in Xcode**，在 Xcode 中打开项目：

1. 在左侧项目导航器中选择 **iosApp**。
2. 在 **Targets** 下选择 **iosApp**，切换到 **Signing & Capabilities** 选项卡。
3. 在 **Team** 列表中选择你的团队。

   如果尚未设置团队，请在 **Team** 列表中选择 **Add an Account**，然后按照 Xcode 的提示操作。

4. 确保应用的 Bundle Identifier 唯一，并且已成功为应用分配签名证书。

在 Xcode 中创建团队后，你可以在 IntelliJ IDEA 中更改所选团队：

1. 编辑 **iosApp** 的运行配置：

   ![编辑 iOS 运行配置](ios-edit-configurations.png){width=450}

2. 切换到 **Options** 选项卡，在 **Development team** 下拉菜单中更改团队，然后点击 **OK**。

##### 运行该应用 {id="run-the-app"}

用数据线连接 iPhone。如果已在 Xcode 中注册该设备，IntelliJ IDEA 应该会在运行配置的设备列表中显示它。选择相应设备并运行 `iosApp` 配置。

如果尚未在 Xcode 中注册 iPhone，请参阅 [Apple 的说明](https://developer.apple.com/documentation/xcode/running-your-app-in-simulator-or-on-a-device/)。主要步骤如下：

1. 用数据线将你的 iPhone 连接到电脑上。
2. 在 iPhone 的 **设置** | **隐私与安全性** 中启用开发者模式。
3. 在 Xcode 顶部菜单中选择 **Window** | **Devices and Simulators**。
4. 如果你的 iPhone 没有显示为已连接状态，请点击左下角的加号来选择它。
5. 按照屏幕上的提示完成配对过程。

在 Xcode 中注册 iPhone 后，在 IntelliJ IDEA 中选择 **iosApp** 运行配置，就能在可用设备列表中看到它。

### 在桌面端运行你的应用 {id="run-your-application-on-desktop"}

在运行配置列表中选择 **desktopApp [hot] 🔥**，点击 **Run**：

![在桌面端运行 Compose Multiplatform 应用](compose-run-desktop.png){width=350}

应用默认启用 [Compose 热重载](compose-hot-reload.md)。手动保存修改过的文件后，界面几乎会立即更新。

### 运行 Web 应用 {id="run-your-web-application"}

Web 目标有以下默认运行配置：

* **webApp[js]**：用于运行你的 Kotlin/JS 应用。
* **webApp[wasmJs]**：用于运行你的 Kotlin/Wasm 应用。

Web 应用会自动在默认浏览器中打开，地址为 [http://localhost:8080/](http://localhost:8080/)。

> 如果端口 8080 不可用，Gradle 会使用另一个端口进行构建。你可以在 Gradle 构建控制台中通过搜索“`Project is running at`”来找到实际使用的端口编号。
>
{style="note"}

![Compose Web 应用](first-compose-project-on-web.png){width=600}

#### Web 目标的兼容模式 {id="compatibility-mode-for-web-targets"}

为了让应用在各种浏览器中都能运行，可以启用兼容模式。此模式会同时为 `js` 和 `wasmJs` 目标编译应用，让现代浏览器使用 Wasm 版本，旧版浏览器使用 JS 版本。

要为你的应用启用兼容性模式，请执行以下操作：

1. 选择 **View | Tool Windows | Gradle** 打开 Gradle 工具窗口。
2. 在 **ComposeDemo | Tasks | compose** 中选择并运行 **composeCompatibilityBrowserDistribution** 任务。

   > 要成功运行这些任务，Gradle JVM 至少需要 Java 11。对于 Compose Multiplatform 项目，通常建议使用 Java 17 或更高版本。
   >
   {style="note"}

   ![运行兼容模式分发任务](web-compatibility-gradle-task.png){width=500}

   或者，你也可以在终端中，从根项目目录开始运行以下命令：

    ```bash
    ./gradlew composeCompatibilityBrowserDistribution
    ```

Gradle 任务完成后，你可以在 Web 应用模块的目录中找到兼容模式构件，例如 `webApp/build/dist/composeWebCompatibility/productionExecutable`。使用这些构件[发布应用](https://kotlinlang.org/docs/wasm-get-started.html#publish-the-application)即可同时支持 `js` 和 `wasmJs` 目标。
