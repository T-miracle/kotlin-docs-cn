[//]: # (title: Compose Multiplatform 1.13.0 新特性)

本次发布的主要亮点包括：

* [在 SwiftUI 和 UIKit 中根据内容调整 Compose Multiplatform 视图大小](#content-based-sizing-for-compose-multiplatform-views-in-swiftui-and-uikit)
* [保存和自动填充密码](#saving-and-autofilling-passwords)
* [WebGL 互操作](#webgl-interop)
* [使用 AppCDS 或 AOT 加快桌面应用启动速度](#faster-desktop-startup-with-appcds-or-aot)

你可以在 [GitHub](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.13.0-beta01) 上查看此版本的完整变更列表。

有关各组件的版本，请参阅[依赖项](#dependencies)一节。有关此版本所包含的 AndroidX Compose 运行时的变更，请参阅 [`androidx.compose.runtime` 发布说明](https://developer.android.com/jetpack/androidx/releases/compose-runtime#version_113_2)。

## 跨平台更新 {id="across-platforms"}

### 进入稳定阶段的 API {id="apis-promoted-to-stable"}

以下功能在之前的 Compose Multiplatform 版本中处于[实验阶段](supported-platforms.md#general-kotlin-stability-levels)，现已进入[稳定阶段](supported-platforms.md#general-kotlin-stability-levels)，无需再选择加入：

* 在 iOS 上创建一个 `ComposeUIView()`，然后使用 `ComposeUIViewConfiguration` 对其进行配置。
* [使用 `ComposeViewportConfiguration` 为网页配置 `ComposeViewport()`](compose-css-styles.md)。
* [使用 `preload` API 为网页预加载资源](compose-web-resources.md#preload-resources-using-the-compose-multiplatform-preload-api)。

### 减小 Web 和桌面发行包体积 {id="smaller-distribution-sizes-for-web-and-desktop"}

Compose Multiplatform 1.13.0 进一步减小了应用发行包的体积：
* 对于 Web 应用，构建时使用的 `skiko.wasm` 运行时更小了，每个构建版本的文件大小从 8.6 MB 减至 7.4 MB。
* 对于桌面应用：
  * 打包时会移除与目标平台无关的桌面制品。例如，macOS 的 arm64 制品不再包含 x86_64 版本。
  * 如果打包时使用的 JRE 自带字体，这些字体会被移除。要保留字体，请在 Gradle 配置的 `compose.desktop.application.nativeDistributions {}` 块中将 `stripJreFonts` 设为 `false`。

## iOS {id="ios"}

### 在 SwiftUI 和 UIKit 中根据内容调整 Compose Multiplatform 视图大小 {id="content-based-sizing-for-compose-multiplatform-views-in-swiftui-and-uikit"}

现在，嵌入 SwiftUI 或 UIKit 布局中的 Compose Multiplatform 视图可以根据可用空间报告自身的理想尺寸。原生容器可以据此布置 Compose 内容，例如在保持宽度不变的情况下调整视图高度，或在保持高度不变的情况下调整宽度。

Compose Multiplatform 视图默认会使用 `PreferredSizeReportingStrategy.SizeThatFits` 来进行尺寸调整。在 UIKit 中，你不需要进行额外的尺寸配置。

在 SwiftUI 中，对于运行 iOS 16 或更高版本的设备，应保持这一默认设置。而对于运行在较低版本 iOS 系统上的 SwiftUI 应用，应使用 `PreferredSizeReportingStrategy.IntrinsicContentSize`，并手动指定尺寸调整方案。

有关设置说明及示例，请参阅：

* [在 SwiftUI 中根据内容调整视图大小](compose-swiftui-integration.md#size-compose-views-to-fit-their-content)
* [在 UIKit 中根据内容调整视图大小](compose-uikit-integration.md#size-compose-views-to-fit-their-content)

### 保存和自动填充密码 {id="saving-and-autofilling-passwords"}
<primary-label ref="Experimental"/>

> 由于一个已知问题，Compose Multiplatform 1.13.0 仅部分支持此功能。1.13.1 将提供完整支持。
>
{style="note"}

在 iOS 上，Compose Multiplatform 现在可以显示原生提示框，询问用户是否保存登录凭据，并自动填充 Compose 文本字段。请确保用户名和密码字段同时显示在屏幕上，以便 iOS 将其识别为登录表单。

例如，以下代码创建了一个简单的登录表单，该表单支持 iOS 系统的密码保存功能以及自动填充功能：

```kotlin
val email = rememberTextFieldState()
val password = rememberTextFieldState()

Column {
    TextField(state = email)
    SecureTextField(state = password)
}
```

详情请参阅[iOS 特有的文本输入选项](compose-ios-text-input.md#save-and-autofill-login-credentials)。

## Web {id="web"}

### WebGL 互操作 {id="webgl-interop"}
<primary-label ref="Experimental"/>

Compose Multiplatform 现在提供了实验性 API，可以在 Web 应用的 Compose 界面中集成 [WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API) 图形。你可以用它绘制自定义着色器效果和动画，也可以集成 three.js 等 JavaScript 渲染器来显示 3D 场景。

新 API 引入了 `WebGLRenderTarget`，用于将 WebGL 绘图结果渲染为 Compose 可以直接显示的纹理。你可以通过与 Compose 共享的 WebGL 上下文向纹理绘制内容。图形会与 Compose 控件和叠加层一同显示，并在动画的每一帧更新。使用 Compose 修饰符即可控制和自定义图形的显示方式，让它融入应用界面。

详情请参阅[WebGL 互操作性](compose-webgl-interop.md)。

### Web 端的系统窗口边衬区 {id="system-window-insets-on-web"}
<primary-label ref="Experimental"/>

面向 Web 的 Compose Multiplatform 现在支持通过标准的 `WindowInsets` API 处理系统窗口边衬区。界面可以采用边到边布局，同时避开屏幕缺口和屏幕键盘等区域，确保内容显示在安全区域内。

要启用此功能，请在你的 `ComposeViewport` 配置中将 `enableBrowserWindowInsets` 设置为 `true`。然后使用标准的修饰符来调整布局：

```kotlin
ComposeViewport(configure = { enableBrowserWindowInsets = true }) {
    Box(Modifier.fillMaxSize().safeDrawingPadding()) {
        Text("Content within the safe drawing area")
    }
}
```

你也可以通过 `WindowInsets.safeDrawing` 和 `WindowInsets.ime` 等 API 直接获取这些边衬区。

对于边到边渲染，需要在页面的 viewport `meta` 标签中添加 `viewport-fit=cover` 这一属性：

```html
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
```

> 如果未设置 `viewport-fit=cover`，浏览器会自行留出安全区域边距，并将安全区域边衬区报告为零。在这种情况下启用浏览器窗口边衬区，Compose Multiplatform 会记录一条警告。

### Web 端支持配置字体回退 {id="configurable-font-fallback-on-web"}

上一版本为应用所加载字体未涵盖的字符引入了[自动字体回退](compose-web-resources.md#automatic-font-fallback)。本版本允许你选择回退字体的来源，或禁用自动下载。

默认情况下，Compose Multiplatform 从 [Google Fonts](https://fonts.gstatic.com/s/) 下载回退字体。要使用其他来源，请在窗口配置中设置 `fontFallbackUrl` 参数：

```kotlin
createComposeWindow(
    configure = { fontFallbackUrl = "https://custom.fonts.com" }
) {
    BasicText("გამარჯობა")
}
```

要禁用自动字体回退功能，可将 `fontFallbackUrl` 设置为 `null`：

```kotlin
createComposeWindow(
    configure = { fontFallbackUrl = null }
) {
    BasicText("გამარჯობა")
}
```

## 桌面端 {id="desktop"}

### 使用 AppCDS 或 AOT 加快桌面应用启动速度 {id="faster-desktop-startup-with-appcds-or-aot"}

Compose Multiplatform 现在支持为桌面应用使用[应用类数据共享（AppCDS）](https://openjdk.org/jeps/310)和[提前编译缓存（AOT 缓存）](https://openjdk.org/jeps/514)。两种技术都通过预先生成的归档文件来缩短应用启动时间。

在对一个小型演示应用进行的基准测试中，启用 `AotPrebuild` 模式前后的启动耗时如下：

| 平台 | 冷启动 | 热启动（第二次运行） |
|-------------------------------|--------------------------------|--------------------------------|
| macOS（M1 Ultra） | 2017 毫秒 → 424 毫秒（速度为原来的 4.8 倍） | 936 毫秒 → 437 毫秒（速度为原来的 2.1 倍） |
| Windows（Dell Precision 5690） | 1356 毫秒 → 650 毫秒（速度为原来的 2.1 倍） | 1330 毫秒 → 656 毫秒（速度为原来的 2.0 倍） |

测量范围从进程启动到窗口显示。结果会因应用和运行环境而异。要使用 AOT 启动优化，建议采用最新版 [JetBrains Runtime（JBR）25](https://github.com/JetBrains/JetBrainsRuntime)。

要启用这些启动选项，请在 `build.gradle.kts` 文件中配置 `aot {}` 块：

```kotlin
compose.desktop {
    application {
        aot {
            mode = AotMode.AotPrebuild
        }
    }
}
```

有关可使用的模式、JDK 要求以及测试运行相关信息，请参阅[使用 AppCDS 和 AOT 优化应用的启动时间](compose-native-distribution.md#improving-startup-time-with-appcds-and-aot)。

### 在 macOS 和 Windows 上更流畅地调整窗口大小 {id="smoother-window-resizing-on-macos-and-windows"}

在 macOS 上使用 Metal、在 Windows 上使用 DirectX 时，现在可以更流畅地拖动调整 Compose Multiplatform 窗口的大小。渲染与窗口尺寸变化保持同步，从而减少卡顿并避免窗口边缘出现白条。

要启用此行为，请在显示任何窗口之前，通过 `System.setProperty()` 或 JVM 的 `-D` 标志，将相应渲染器的系统属性设为 `true`：

* 使用 Metal 的 macOS 系统：`skiko.rendering.macos.metalSynchronousLiveResize`
* 安装了 DirectX 的 Windows 系统：`skiko.rendering.windows.direct3DSynchronousLiveResize`

该功能要求 Compose 内容能够填充整个窗口。

## 依赖项 {id="dependencies"}

| 库 | Maven 坐标 | 所基于的 Jetpack 版本 |
|--------------------|------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Runtime            | `org.jetbrains.compose.runtime:runtime*:1.13.0`                        | [Runtime 1.13.0](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.13.0)                                     |
| UI                 | `org.jetbrains.compose.ui:ui*:1.13.0`                                  | [UI 1.13.0](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.13.0)                                               |
| Foundation         | `org.jetbrains.compose.foundation:foundation*:1.13.0`                  | [Foundation 1.13.0](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.13.0)                               |
| Material           | `org.jetbrains.compose.material:material*:1.13.0`                      | [Material 1.13.0](https://developer.android.com/jetpack/androidx/releases/compose-material#1.13.0)                                   |
| Material3          | `org.jetbrains.compose.material3:material3*:1.13.0`                    | [Material3 1.5.0](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.5.0)                                   |
| Material3 Adaptive | `org.jetbrains.compose.material3.adaptive:adaptive*:1.4.0-alpha01`     | [Material3 Adaptive 1.4.0-alpha03](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive#1.4.0-alpha03) |
| Lifecycle          | `org.jetbrains.androidx.lifecycle:lifecycle-*:2.11.0`                  | [Lifecycle 2.11.0](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.11.0)                                         |
| Navigation         | `org.jetbrains.androidx.navigation:navigation-*:2.10.0`                | [Navigation 2.10.0](https://developer.android.com/jetpack/androidx/releases/navigation#2.10.0)                                       |
| Navigation3        | `org.jetbrains.androidx.navigation3:navigation3-*:1.2.0`               | [Navigation3 1.2.0](https://developer.android.com/jetpack/androidx/releases/navigation3#1.2.0)                                       |
| Navigation Event   | `org.jetbrains.androidx.navigationevent:navigationevent-compose:1.1.0` | [Navigation Event 1.1.1](https://developer.android.com/jetpack/androidx/releases/navigationevent#1.1.1)                              |
| SavedState         | `org.jetbrains.androidx.savedstate:savedstate*:1.4.0`                  | [SavedState 1.4.0](https://developer.android.com/jetpack/androidx/releases/savedstate#1.4.0)                                         |
| WindowManager Core | `org.jetbrains.androidx.window:window-core:1.5.1`                      | [WindowManager 1.5.1](https://developer.android.com/jetpack/androidx/releases/window#1.5.1)                                          |