[//]: # (title: Compose Multiplatform 1.9.3 新特性)

本次发布的主要亮点包括：

* [`@Preview` 注解的参数](#parameters-for-the-preview-annotation)
* [自定义阴影](#customizable-shadows)
* [新的上下文菜单 API](#new-context-menu-api)
* [Material 3 Expressive 主题](#material-3-expressive-theme)
* [iOS 上的帧率配置](#frame-rate-configuration)
* [面向 Web 的 Compose Multiplatform 进入 Beta 阶段](#compose-multiplatform-for-web-in-beta)
* [无障碍支持](#accessibility-support)
* [Kotlin/JS 不再需要 skiko.js](#skiko-js-is-no-longer-needed)
* [嵌入 HTML 内容的新 API](#new-api-for-embedding-html-content)

请参阅 [GitHub 上的完整变更列表](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.9.0)。

## 依赖项 {id="dependencies"}

* Gradle 插件 `org.jetbrains.compose` 1.9.3 基于以下 Jetpack Compose 库：
   * [Runtime 1.9.4](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.9.4)
   * [UI 1.9.4](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.9.4)
   * [Foundation 1.9.4](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.9.4)
   * [Material 1.9.4](https://developer.android.com/jetpack/androidx/releases/compose-material#1.9.4)
   * [Material3 1.4.0](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.4.0)

* Compose Multiplatform 的 `org.jetbrains.compose.material3:1.9.0` 库基于 [Jetpack Material3 1.4.0](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.4.0)。由于 Compose Multiplatform 和 Material3 [独立管理版本](#decoupled-material3-versioning)，你可以为项目选择更新的预发布版本。
* Compose Material3 Adaptive 库 `org.jetbrains.compose.material3.adaptive:adaptive*:1.2.0` 基于 [Jetpack Material3 Adaptive 1.2.0](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive#1.2.0)。
* Lifecycle 库 `org.jetbrains.androidx.lifecycle:lifecycle-*:2.9.6` 基于 [Jetpack Lifecycle 2.9.4](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.9.4)。
* Navigation 库 `org.jetbrains.androidx.navigation:navigation-*:2.9.1` 基于 [Jetpack Navigation 2.9.4](https://developer.android.com/jetpack/androidx/releases/navigation#2.9.4)。
* SavedState 库 `org.jetbrains.androidx.savedstate:savedstate:1.3.6` 基于 [Jetpack SavedState 1.3.3](https://developer.android.com/jetpack/androidx/releases/savedstate#1.3.3)。
* Android Jetpack 库 `org.jetbrains.androidx.window:window-core:1.4.0` 基于 [Jetpack WindowManager 1.4.0](https://developer.android.com/jetpack/androidx/releases/window#1.4.0)。

## 跨平台更新 {id="across-platforms"}

### `@Preview` 注解的参数 {id="parameters-for-the-preview-annotation"}

Compose Multiplatform 的 `@Preview` 注解新增了以下参数，用于配置设计时预览中 `@Composable` 函数的渲染方式：

* `name`：预览内容的显示名称。
* `group`：预览的组名，便于将相关预览分组并选择要显示的组。
* `widthDp`：最大宽度（以 dp 为单位）。
* `heightDp`：最大高度（以 dp 为单位）。
* `locale`：当前应用所使用的区域设置。
* `showBackground`：是否为预览应用默认背景色。
* `backgroundColor`：指定预览背景色的 32 位 ARGB 整数。

这些新的预览参数在 IntelliJ IDEA 和 Android Studio 中都能被识别并正常使用。

### 自定义阴影 {id="customizable-shadows"}

Compose Multiplatform 1.9.0 基于 Jetpack Compose 新增的阴影绘制原语和 API，支持自定义阴影。除了已有的 `shadow` 修饰符，现在还可以使用新的 API 更灵活地创建复杂的阴影效果。

以下两种新原语分别用于创建外阴影和内阴影：`DropShadowPainter()` 和 `InnerShadowPainter()`。

要将这些阴影应用到界面组件上，可以使用 `dropShadow` 或 `innerShadow` 修饰符：

<list columns="2">
   <li><code-block lang="kotlin">
        Box(
            Modifier.size(120.dp)
                .dropShadow(
                    RectangleShape,
                    DropShadow(12.dp)
                )
                .background(Color.White)
        )
        Box(
            Modifier.size(120.dp)
                .innerShadow(
                    RectangleShape,
                    InnerShadow(12.dp)
                )
        )
   </code-block></li>
   <li><img src="compose-advanced-shadows.png" type="inline" alt="可自定义的阴影效果" width="200"/></li>
</list>

你可以绘制任意形状和颜色的阴影，甚至可以将阴影的几何形状用作蒙版，用渐变色填充阴影：

<img src="compose-expressive-shadows.png" alt="富有表现力的阴影" width="244"/>

详情请参阅[shadow API 参考文档](https://developer.android.com/reference/kotlin/androidx/compose/ui/graphics/shadow/package-summary.html)。

### 新的上下文菜单 API {id="new-context-menu-api"}

现在可以通过 Jetpack Compose 的新 API 自定义 `SelectionContainer` 和 `BasicTextField` 的上下文菜单。iOS 和 Web 已完整支持此功能，桌面端也提供了初步支持。

<list columns="2">
   <li><img src="compose_basic_text_field.png" type="inline" alt="BasicTextField 的上下文菜单" width="420"/></li>
   <li><img src="compose_selection_container.png" type="inline" alt="SelectionContainer 的上下文菜单" width="440"/></li>
</list>

要启用这一新的 API，请在应用入口处使用以下设置：

```kotlin
ComposeFoundationFlags.isNewContextMenuEnabled = true
```

详情请参阅[上下文菜单 API 参考文档](https://developer.android.com/reference/kotlin/androidx/compose/foundation/text/contextmenu/data/package-summary)。

### Material 3 Expressive 主题 {id="material-3-expressive-theme"}
<primary-label ref="Experimental"/>

Compose Multiplatform 现在支持 Material 3 库中实验性的 [`MaterialExpressiveTheme`](https://developer.android.com/reference/kotlin/androidx/compose/material3/package-summary?hl=en#MaterialExpressiveTheme(androidx.compose.material3.ColorScheme,androidx.compose.material3.MotionScheme,androidx.compose.material3.Shapes,androidx.compose.material3.Typography,kotlin.Function0))，你可以用它自定义 Material Design 应用，让用户体验更具个性。

> 为了与 Jetpack Material3 [1.4.0-beta01](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.4.0-beta01) 保持一致，所有标有 `ExperimentalMaterial3ExpressiveApi` 和 `ExperimentalMaterial3ComponentOverrideApi` 的公开 API 均已移除。
>
> 要使用这些实验性功能，必须显式指定 Material3 的 Alpha 版本。
{style="note"}

要使用 Expressive 主题，请按以下步骤操作：

1. 引入 Material 3 的实验性版本：

    ```kotlin
    implementation("org.jetbrains.compose.material3:material3:1.9.0-alpha04")
    ```

2. 使用 `MaterialExpressiveTheme()` 函数设置界面元素的整体风格。此函数需要通过 `@OptIn(ExperimentalMaterial3ExpressiveApi::class)` 选择加入。你可以指定 `colorScheme`、`motionScheme`、`shapes` 和 `typography` 等参数。

[`Button()`](https://kotlinlang.org/api/compose-multiplatform/material3/androidx.compose.material3/-button.html) 和 [`Checkbox()`](https://kotlinlang.org/api/compose-multiplatform/material3/androidx.compose.material3/-checkbox.html) 等组件会自动使用你提供的值。

<img src="compose_expressive_theme.animated.gif" alt="Material 3 Expressive" width="250" preview-src="compose_expressive_theme.png"/>

### `androidx.compose.runtime:runtime` 中的多平台目标 {id="multiplatform-targets-in-androidx-compose-runtime-runtime"}

为了让 Compose Multiplatform 与 Jetpack Compose 更好地保持一致，我们直接在 `androidx.compose.runtime:runtime` 制品中添加了对所有目标平台的支持。

`org.jetbrains.compose.runtime:runtime` 制品仍保持完全兼容，现在仅用作别名。

### `runComposeUiTest()` 支持 `suspend` lambda 表达式 {id="runcomposeuitest-with-suspend-lambda"}

`runComposeUiTest()` 函数现在接受挂起（`suspend`）lambda 表达式，因此你可以使用 `awaitIdle()` 等挂起函数。

新 API 确保测试在所有受支持的平台上都能正确执行，并能在 Web 环境中正确处理异步操作：

* 对于 JVM 和原生目标，`runComposeUiTest()` 的行为类似于 `runBlocking()`，但会跳过延迟。
* 对于 Web 目标（Wasm 和 JS），该函数返回一个 `Promise`，执行测试体时会跳过延迟。

## iOS {id="ios"}

### 帧率配置 {id="frame-rate-configuration"}

iOS 版 Compose Multiplatform 现在支持为可组合函数配置首选渲染帧率。如果动画卡顿，可以尝试提高帧率。如果动画变化缓慢或画面静止，则可以降低帧率以减少耗电量。

你可以按照以下方法设置首选的帧率类别：

```kotlin
Modifier.preferredFrameRate(FrameRateCategory.High)
```

如果需要为某个可组合函数指定具体的首选帧率，也可以用非负数指定每秒帧数：

```kotlin
Modifier.preferredFrameRate(30f)
```

在同一 `@Composable` 中多次使用 `preferredFrameRate` 时，系统会采用指定值中的最大值。不过，设备硬件可能会限制帧率上限，通常最高为 120 Hz。

### 输入法选项 {id="ime-options"}

Compose Multiplatform 1.9.0 版本新增了对 iOS 平台特有的 IME 自定义功能的支持，现在你可以在文本输入组件中直接使用 `PlatformImeOptions` 来配置原生 UIKit 文本输入相关的设置，比如键盘类型、自动纠错功能以及回车键的行为等：

```kotlin
BasicTextField(
    value = "",
    onValueChange = {},
    keyboardOptions = KeyboardOptions(
        platformImeOptions = PlatformImeOptions {
            keyboardType(UIKeyboardTypeEmailAddress)
        }
    )
)
```

## Web {id="web"}

### 面向 Web 的 Compose Multiplatform 进入 Beta 阶段 {id="compose-multiplatform-for-web-in-beta"}

面向 Web 的 Compose Multiplatform 现已进入 Beta 阶段，正是尝试使用它的好时机。可阅读[我们的博客文章](https://blog.jetbrains.com/kotlin/2025/09/compose-multiplatform-1-9-0-compose-for-web-beta/)了解这一阶段取得的进展。

在推出稳定版之前，我们计划：

* 支持在移动浏览器中拖放。
* 改进无障碍支持。
* 解决与 `TextField` 组件相关的问题。

### 无障碍支持 {id="accessibility-support"}

Compose Multiplatform 现在为 Web 目标提供了初步的无障碍支持。屏幕阅读器可以读取描述性标签，用户也可以在无障碍导航模式下浏览页面并点击按钮。

此版本暂不支持以下功能：

* 为互操作视图以及带滚动功能和滑块的容器视图提供无障碍支持。
* 遍历索引。

你可以为某个组件定义[语义属性](compose-accessibility.md#semantic-properties)，从而为无障碍功能提供各种必要的详细信息，例如该组件的文本描述、功能类型、当前状态或唯一标识符等。

例如，为可组合函数设置 `Modifier.semantics { heading() }`，可以告知辅助技术该元素是标题，类似于文档中的章标题或节标题。屏幕阅读器可据此帮助用户在各个标题之间直接跳转。

```kotlin
Text(
    text = "This is heading", 
    modifier = Modifier.semantics { heading() }
)
```

无障碍功能默认启用。你可以随时通过 `isA11YEnabled` 参数将其禁用：

```kotlin
ComposeViewport(
    viewportContainer = document.body!!,
    configure = { isA11YEnabled = false }
) {
    Text("Hello, Compose Multiplatform for web")
}
```

### 不再需要 skiko.js {id="skiko-js-is-no-longer-needed"}

从 Compose Multiplatform 1.7.0 开始，Kotlin/Wasm 应用就不再需要 `skiko.js`。从此版本开始，Kotlin/JS 应用也是如此。Skiko 的 Web 运行时现在以 ES 模块的形式提供，直接集成到应用编译生成的 JavaScript 代码中，因此这两种 Web 目标都不再需要单独的 `skiko.js` 文件。

你可以从你的 `index.html` 文件中删除 `<script src="skiko.js">` 标签。

### 嵌入 HTML 内容的新 API {id="new-api-for-embedding-html-content"}

> 在 Compose Multiplatform 1.11.0 中，`WebElementView()` 被重命名为 `HtmlElementView()`。详情请参阅[弃用通知](whats-new-compose-111.md#deprecations)。
>
{style="note"}

借助新增的 `WebElementView()` 可组合函数，你可以将 HTML 元素嵌入应用。

嵌入的 HTML 元素会按照 Compose 代码中指定的尺寸覆盖画布的相应区域。它会拦截该区域内的输入事件，因此 Compose Multiplatform 不会收到这些事件。

以下是一个示例，展示了如何使用 `WebElementView()` 来创建并嵌入一个 HTML 元素，从而在你的 Compose 应用中显示交互式的地图视图：

```kotlin
private val ttOSM =
    "https://www.openstreetmap.org/export/embed.html?bbox=4.890965223312379%2C52.33722052818563%2C4.893990755081177%2C52.33860862450587&amp;layer=mapnik"

@Composable
fun Map() {
    Box(
        modifier = Modifier.fillMaxWidth().fillMaxHeight()
    ) {
        WebElementView(
            factory = {
                (document.createElement("iframe")
                        as HTMLIFrameElement)
                    .apply { src = ttOSM }
            },
            modifier = Modifier.fillMaxSize(),
            update = { iframe -> iframe.src = iframe.src }
        )
    }
}
```

由于 `CanvasBasedWindow` 已弃用，此功能仅支持 `ComposeViewport` 入口点。

### 简化导航图绑定 API {id="simplified-api-for-binding-to-the-navigation-graph"}

Compose Multiplatform 推出了一项新的 API，用于将浏览器的导航状态与 `NavController` 关联起来：

```kotlin
suspend fun NavController.bindToBrowserNavigation()
```

新函数无需直接与 `window` API 交互，简化了 Kotlin/Wasm 和 Kotlin/JS 源码集中的代码。

之前使用的 `Window.bindToNavigation()` 函数已经被弃用，现在推荐使用新的 `NavController.bindToBrowserNavigation()` 函数。

Before:

```kotlin
LaunchedEffect(Unit) {
    // Directly interacts with the window object
    window.bindToNavigation(navController)
}
```

After:

```kotlin
LaunchedEffect(Unit) {
    // Implicitly accesses the window object
    navController.bindToBrowserNavigation()
}
```

## 桌面端 {id="desktop"}

### 在显示窗口前进行配置 {id="configuring-windows-before-display"}

Compose Multiplatform 新增了 `SwingFrame()` 和 `SwingDialog()` 两个可组合函数。它们分别与现有的 `Window()` 和 `DialogWindow()` 类似，但多了一个 `init` 块。

某些窗口属性必须在窗口显示之前设置，此前无法配置这些属性。新的 `init` 块会在窗口或对话框显示之前执行。你可以在其中调用 `java.awt.Window.setType` 等方法配置窗口，或添加需要提前注册的事件监听器。

建议仅在 `init` 块中配置窗口或对话框显示后就无法更改的属性。对于其他配置，请继续使用 `LaunchedEffect(window)` 模式，以保持兼容性，确保代码在后续更新中仍能正常运行。

## Gradle 插件 {id="gradle-plugin"}

### Material3 独立管理版本 {id="decoupled-material3-versioning"}

Material3 库和 Compose Multiplatform Gradle 插件的版本及稳定性级别不再需要保持一致。DSL 别名 `compose.material3` 引用的是 Jetpack Compose 稳定版中的 Material3 1.9.0，但你也可以为项目选择预发布版本。

要使用支持 Expressive 设计的 Material3 版本，请将 `build.gradle.kts` 文件中的 Material 3 依赖项替换为以下内容：

```kotlin
implementation("org.jetbrains.compose.material3:material3:1.9.0-alpha04")
```

### 统一 Web 分发方式 {id="unified-web-distribution"}

新增的 Gradle 任务 `composeCompatibilityBrowserDistribution` 将 Kotlin/JS 和 Kotlin/Wasm 两个版本合并到同一个分发包中。这样，Wasm 应用在不支持现代 Wasm 功能的浏览器中就可以回退到 JS 版本。

### 支持 AGP 9.0.0 {id="support-for-agp-9-0-0"}

Compose Multiplatform 新增了对 Android Gradle Plugin 9.0.0 版本的支持。为确保与新版本的 AGP 兼容，请务必将 Compose Multiplatform 升级到 1.9.3 或 1.10.0 版本。

为了让今后的升级更顺利，建议调整项目结构，为 Android 应用设置单独的模块。