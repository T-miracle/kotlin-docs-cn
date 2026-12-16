[//]: # (title: Compose Multiplatform 1.12.2 新特性)

本次发布的主要亮点包括：

 * [自动字体回退](#automatic-font-fallback)
 * [Compose 热重载为 AI 智能体提供 MCP 服务器](#mcp-server-for-ai-agents-in-compose-hot-reload)
 * [窗口和对话框 API v2](#window-and-dialog-api-v2)

你可以在 [GitHub](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.12.0) 上查看此版本的完整变更列表。有关各组件的版本，请参阅[依赖项](#dependencies)一节。

## 破坏性变更与弃用项 {id="breaking-changes-and-deprecations"}

用于管理应用主题的 `LocalSystemTheme` 属性已弃用。通过 `@InternalComposeUiApi` 注解暂时仍可使用该属性，但它将在未来版本中被替换。

## 跨平台更新 {id="across-platforms"}

### Skia 更新至里程碑版本 150 {id="skia-updated-to-milestone-150"}

Compose Multiplatform 通过 Skiko 使用的 Skia 版本已更新至 Milestone 150 版本。

Compose Multiplatform 1.11 使用的是里程碑版本 144。两个版本的差异见[发布说明](https://skia.googlesource.com/skia/+/refs/heads/chrome/m150/RELEASE_NOTES.md)。

此次更新还解决了本身已包含 Skia 的应用（例如基于 Chromium 的应用）在 iOS 平台上遇到的符号重复冲突。

## iOS {id="ios"}

### 提升惰性布局的滚动性能 {id="improved-lazy-layout-scrolling-performance"}

Compose Multiplatform 改进了 iOS 上惰性布局的滚动性能。列表项的停用操作已移到绘制阶段之外，使绘制更快完成，滚动也更流畅。

## Web {id="web"}

### 自动字体回退 {id="automatic-font-fallback"}
<primary-label ref="Experimental"/>

以前，如果应用加载的字体不包含某个字符，就会显示占位符（通常是一个方框 □，俗称“豆腐块”）。

现在，Compose Multiplatform 在 Web 上渲染时如果遇到缺失的字符，会按需自动下载对应的 Noto 字体子集。下载完成后，Compose 会重新渲染受影响的文本。请注意，在字体下载完成前，屏幕上可能短暂显示占位符。

## 桌面端 {id="desktop"}

### Compose 热重载为 AI 智能体提供 MCP 服务器 {id="mcp-server-for-ai-agents-in-compose-hot-reload"}
<primary-label ref="Experimental"/>

Compose 热重载现在附带一个实验性的[模型上下文协议（MCP）](https://modelcontextprotocol.io/)服务器，让 AI 编程智能体直接与正在运行的 Compose 应用交互。

过去，AI 智能体修改 Compose 代码后，无法可靠地验证结果。它们既不能确认热重载是否成功，也无法查看渲染后的界面、读取运行时日志或异常信息。借助 MCP 服务器，智能体可以自行触发重载、截取屏幕截图、检查语义树、模拟用户点击和文本输入，并读取应用日志，无需你手动操作。

有关完整的 MCP 工具列表和连接方法，请参阅[供 AI 智能体使用的 MCP 服务器](compose-hot-reload.md#mcp-server-for-ai-agents)。

### 窗口和对话框 API v2 {id="window-and-dialog-api-v2"}
<primary-label ref="Experimental"/>

我们为桌面端的 `WindowState` 和 `DialogState` 推出了实验性的 v2 API，解决了现有 API 的一些局限。新 API 位于 `androidx.compose.ui.window.v2` 包中。

v2 API 让你能更精细地控制窗口和对话框的位置及大小。你可以：
* 选择窗口要显示在哪个屏幕上。
* 自定义定位和尺寸调整策略，包括根据内容的固有尺寸调整布局。
* 设置窗口的最小和最大尺寸。
* 相对于父窗口定位对话框。

v2 API 也明确体现了窗口状态变化的异步特性，将请求的状态与实际状态区分开来。

例如，要打开一个尺寸固定、位于屏幕中央的窗口，可以这样操作：

```kotlin
import androidx.compose.material.Text
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.application
import androidx.compose.ui.window.v2.Window
import androidx.compose.ui.window.v2.WindowBoundsProvider
import androidx.compose.ui.window.v2.WindowPositionProvider
import androidx.compose.ui.window.v2.WindowSizeProvider
import androidx.compose.ui.window.v2.rememberWindowState

@OptIn(ExperimentalComposeUiApi::class)
fun main() = application {
    val windowState = rememberWindowState(
        initialBoundsProvider = WindowBoundsProvider(
            positionProvider = WindowPositionProvider.CenteredOnScreen,
            sizeProvider = WindowSizeProvider.Fixed(DpSize(400.dp, 200.dp))
        )
    )

    Window(
        onCloseRequest = ::exitApplication,
        state = windowState,
    ) {
        Text("Hello, World!", fontSize = 48.sp)
    }
}
```

v2 API 还支持一些以前无法实现的用法。例如，可以让窗口根据内容确定大小，并在窗口更大时允许内容通过 `fillMaxSize()` 等修饰符扩展。详情请参阅[窗口和对话框 API v2](compose-desktop-top-level-windows-management.md#window-and-dialog-api-v2)。

## 依赖项 {id="dependencies"}

| 库 | Maven 坐标 | 所基于的 Jetpack 版本 |
|--------------------|------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------|
| Runtime            | `org.jetbrains.compose.runtime:runtime*:1.12.2`                        | [Runtime 1.12.1](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.12.1)                     |
| UI                 | `org.jetbrains.compose.ui:ui*:1.12.2`                                  | [UI 1.12.1](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.12.1)                               |
| Foundation         | `org.jetbrains.compose.foundation:foundation*:1.12.2`                  | [Foundation 1.12.1](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.12.1)               |
| Material           | `org.jetbrains.compose.material:material*:1.12.2`                      | [Material 1.12.1](https://developer.android.com/jetpack/androidx/releases/compose-material#1.12.1)                   |
| Material3          | `org.jetbrains.compose.material3:material3*:1.12.0-alpha03`            | [Material3 1.5.0-alpha22](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.5.0-alpha22)   |
| Material3 Adaptive | `org.jetbrains.compose.material3.adaptive:adaptive*:1.3.0`             | [Material3 Adaptive 1.3.0](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive#1.3.0) |
| Lifecycle          | `org.jetbrains.androidx.lifecycle:lifecycle-*:2.11.0`                  | [Lifecycle 2.11.0](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.11.0)                         |
| Navigation         | `org.jetbrains.androidx.navigation:navigation-*:2.10.0-rc01`           | [Navigation 2.10.0](https://developer.android.com/jetpack/androidx/releases/navigation#2.10.0)                       |
| Navigation3        | `org.jetbrains.androidx.navigation3:navigation3-*:1.2.0-rc01`          | [Navigation3 1.2.0](https://developer.android.com/jetpack/androidx/releases/navigation3#1.2.0)                       |
| Navigation Event   | `org.jetbrains.androidx.navigationevent:navigationevent-compose:1.1.0` | [Navigation Event 1.1.1](https://developer.android.com/jetpack/androidx/releases/navigationevent#1.1.1)              |
| SavedState         | `org.jetbrains.androidx.savedstate:savedstate*:1.4.0`                  | [SavedState 1.4.0](https://developer.android.com/jetpack/androidx/releases/savedstate#1.4.0)                         |
| WindowManager Core | `org.jetbrains.androidx.window:window-core:1.5.1`                      | [WindowManager 1.5.1](https://developer.android.com/jetpack/androidx/releases/window#1.5.1)                          |