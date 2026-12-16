[//]: # (title: Compose Multiplatform 1.10.3 新特性)

本次发布的主要亮点包括：

 * [统一的 `@Preview` 注解](#unified-preview-annotation)
 * [支持 Navigation 3](#support-for-navigation-3)
 * [集成 Compose 热重载](#compose-hot-reload-integration)

你可以在 [GitHub](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.10.0) 上查看此版本的完整变更列表。有关各组件的版本，请参阅[依赖项](#dependencies)一节。

## 破坏性变更与弃用项 {id="breaking-changes-and-deprecations"}

### 弃用依赖项别名 {id="deprecated-dependency-aliases"}

Compose Multiplatform Gradle 插件提供的依赖项别名（如 `compose.ui`）自 1.10.0-beta01 起已弃用。建议在版本目录中直接引用库。具体的替代方案请参阅相应的弃用提示。

这项变更有助于让 Compose Multiplatform 库的依赖关系更清晰。未来，我们希望为 Compose Multiplatform 提供物料清单（BOM），方便用户配置相互兼容的版本。

### 弃用 `PredictiveBackHandler()` {id="deprecated-predictivebackhandler"}

Compose Multiplatform 引入 `PredictiveBackHandler()` 函数，旨在让其他平台也能使用 Android 原生的返回导航手势。随着 Navigation 3 的发布，原有实现已弃用，请改用新的 [Navigation Event](https://developer.android.com/jetpack/androidx/releases/navigationevent) 库及其 API。具体来说，请用 `NavigationBackHandler()` 替换 `PredictiveBackHandler()`。
新函数封装了更通用的 `NavigationEventHandler()` 实现。

最简单的迁移方式如下：

<compare type="top-bottom">
    <code-block lang="kotlin">
         PredictiveBackHandler(enabled = true) { progress ->
            try {
                progress.collect { event ->
                    // Animate the back gesture progress
                }
                // Process the completed back gesture
            } catch(e: Exception) {
                // Process the canceled back gesture
            }
        }
    </code-block>
    <code-block lang="kotlin">
        // Use an empty state as a stub to satisfy the required argument
        val navState = rememberNavigationEventState(NavigationEventInfo.None)
        NavigationBackHandler(
            state = navState,
            isBackEnabled = true,
            onBackCancelled = {
                // Process the canceled back gesture
            },
            onBackCompleted = {
              // Process the completed back gesture
            }
        )
        LaunchedEffect(navState.transitionState) {
            val transitionState = navState.transitionState
            if (transitionState is NavigationEventTransitionState.InProgress) {
                val progress = transitionState.latestEvent.progress
                // Animate the back gesture progress
            }
        }
    </code-block>
</compare>

Here:

* `state` 是必填参数。`NavigationEventInfo` 用于保存与界面状态有关的上下文信息。如果目前无需保存任何信息，可以用 `NavigationEventInfo.None` 占位。
* `onBack` 参数已拆分为 `onBackCancelled` 和 `onBackCompleted`，因此无需再单独跟踪取消操作。
* `NavigationEventState.transitionState` 属性用于跟踪用户实际执行手势的进度。

有关实现细节，请参阅[导航事件 API 参考文档中的 NavigationEventHandler 页面](https://developer.android.com/reference/kotlin/androidx/navigationevent/NavigationEventHandler)。

### 提高最低 Kotlin 版本要求 {id="minimum-kotlin-version-increased"}

如果项目包含原生目标或 Web 目标，则需要将 Kotlin 升级到 2.2.20 才能使用最新功能。

## 跨平台更新 {id="across-platforms"}

### 统一的 `@Preview` 注解 {id="unified-preview-annotation"}

我们已经统一了跨平台预览的处理方式。现在你可以在 `commonMain` 源码集中使用 `androidx.compose.ui.tooling.preview.Preview` 注解来实现预览功能。

其他预览注解均已弃用，包括 `org.jetbrains.compose.ui.tooling.preview.Preview` 以及桌面端专用的 `androidx.compose.desktop.ui.tooling.preview.Preview`。

### 自动调整互操作视图的大小 {id="autosizing-interop-views"}

在桌面端和 iOS 上，Compose Multiplatform 现在支持原生互操作元素根据内容自动调整大小，无需手动计算精确尺寸或预先指定固定尺寸。

* 在桌面端，`SwingPanel` 会根据嵌入组件的最小尺寸、推荐尺寸以及最大尺寸自动调整自身的大小。
* 在 iOS 上，UIKit 互操作视图现在能根据视图的适配尺寸（固有内容尺寸）调整大小。这适用于通过 `UIHostingController` 承载的 SwiftUI 视图，也适用于不依赖 `NSLayoutConstraints` 的 `UIView` 子类。

### `Popup` 和 `Dialog` 的属性进入稳定阶段 {id="stable-popup-and-dialog-properties"}

`DialogProperties` 中的以下属性已从实验阶段进入稳定阶段：`usePlatformInsets`、`useSoftwareKeyboardInset` 和 `scrimColor`。

同样，`PopupProperties` 中的 `usePlatformDefaultWidth` 和 `usePlatformInsets` 也已稳定。

不带 `PopupProperties` 参数的 `Popup` 重载的弃用级别已提升至 `ERROR`，需要改用新的 API。

### Skia 更新至里程碑版本 138 {id="skia-updated-to-milestone-138"}

Compose Multiplatform 通过 Skiko 使用的 Skia 版本已更新至 Milestone 138 版本。

此前使用的是 Milestone 132。两个版本之间的变更见[发布说明](https://skia.googlesource.com/skia/+/refs/heads/chrome/m138/RELEASE_NOTES.md)。

### 支持 Navigation 3 {id="support-for-navigation-3"}
<primary-label ref="Experimental"/>

Navigation 3 是专为 Compose 设计的新导航库。你可以完全控制返回栈，在不同目的地之间导航就像在列表中添加或删除元素一样简单。有关设计原则和决策依据，请参阅 [Navigation 3 文档](https://developer.android.com/guide/navigation/navigation-3)和[发布博文](https://android-developers.googleblog.com/2025/05/announcing-jetpack-navigation-3-for-compose.html)。

Compose Multiplatform 1.10.0-beta01 为在非 Android 目标平台上使用新的导航 API 提供了 Alpha 级别的支持。此次发布的多平台制品包括：

* Navigation 3 UI 库，`org.jetbrains.androidx.navigation3:navigation3-ui`
* Navigation 3 的 ViewModel 支持库，`org.jetbrains.androidx.lifecycle:lifecycle-viewmodel-navigation3`
* Navigation 3 的 Material 3 自适应布局库，`org.jetbrains.compose.material3.adaptive:adaptive-navigation3`

你可以在基于原版 Android 仓库改编的 [nav3-recipes](https://github.com/terrakok/nav3-recipes) 示例中查看如何跨平台使用 Navigation 3。

一些平台专属的实现细节：

* 在 iOS 上，可以使用 [EndEdgePanGestureBehavior](https://github.com/JetBrains/compose-multiplatform-core/pull/2519) 选项（默认为 `Disabled`）管理从结束边缘发起的[平移手势](https://developer.apple.com/documentation/uikit/handling-pan-gestures)所触发的导航。在从左向右（LTR）的界面中，结束边缘位于屏幕右侧，在从右向左（RTL）的界面中则位于左侧。与之相对的起始边缘始终用于滑动返回手势。
* 在桌面浏览器中按 **Esc** 键会返回上一页，也能关闭对话框、弹出窗口和 Material 3 的 `SearchBar` 等组件，与桌面应用的行为一致。
* Compose Multiplatform 1.10 中的 Navigation 3 暂不支持[通过浏览器历史记录导航](compose-navigation-routing.md#support-for-browser-navigation-in-web-apps)或在地址栏输入目的地进行导航。这些功能将推迟到该多平台库的后续版本中提供。

## iOS {id="ios"}

### 窗口边衬区 {id="window-insets"}

Compose Multiplatform 现在支持 `WindowInsetsRulers`，可以根据状态栏、导航栏或屏幕键盘等占用的窗口边衬区来定位界面元素并调整其大小。

新的 `WindowInsetsRulers` 和原有的 `WindowInsets` 使用同一种机制获取各平台的窗口边衬区数据，从而保证两者一致。

> 此前 `WindowInsets.Companion.captionBar` 没有标记为 `@Composable`。为了让它在各平台上的行为保持一致，我们添加了 `@Composable` 注解。
> 
{style="note"}

### 改进输入法配置 {id="improved-ime-configuration"}

在 [1.9.0 引入的 iOS 输入法自定义功能](whats-new-compose-190.md#ime-options)基础上，此版本新增了一组 API，可通过 `PlatformImeOptions` 配置文本输入视图。

这些新的 API 使得在某个字段获得焦点并触发 IME 时，能够自定义输入界面的外观：

 * `UIResponder.inputView` 用于指定一个自定义输入视图，以替换系统的默认键盘。
 * `UIResponder.inputAccessoryView` 用于定义一种自定义辅助视图，该视图会在输入法被激活时附加到系统键盘或自定义的 `inputView` 上。

### 将互操作视图置于叠加层 {id="overlay-placement-for-interop-views"}
<primary-label ref="Experimental"/>

现在，可以使用实验性的 `placedAsOverlay` 标志将 `UIKitView` 和 `UIKitViewController` 放置在 Compose 界面上方，让这些互操作视图支持透明背景和原生着色器效果。

要将互操作视图显示为叠加层，请使用 `@OptIn(ExperimentalComposeUiApi::class)` 注解，并在 `UIKitInteropProperties` 中将 `placedAsOverlay` 参数设为 `true`：

```kotlin
UIKitViewController(
    modifier = modifier,
    update = {},
    factory = { factory.createNativeMap() },
    properties = UIKitInteropProperties(placedAsOverlay = true)
)
```

请注意，该视图会显示在 Compose 界面上方，遮挡同一区域内的其他可组合组件。

## Web {id="web"}

### 资源缓存 {id="resource-caching"}
<primary-label ref="Experimental"/>

Compose Multiplatform 现在使用 [Web Cache API](https://developer.mozilla.org/en-US/docs/Web/API/Cache) 缓存静态资源和字符串资源请求的成功响应。浏览器的默认缓存机制可能需要多次发送 HTTP 请求来验证已存储的内容，在低带宽环境下尤其缓慢。新方法可以避免这些延迟。每次应用启动或页面刷新时，缓存都会清空，以确保资源与应用的当前状态一致。

详情请参阅[拉取请求](https://github.com/JetBrains/compose-multiplatform/pull/5379)和[缓存 Web 资源](compose-web-resources.md#caching-web-resources)文档。

## 桌面端 {id="desktop"}

### 集成 Compose 热重载 {id="compose-hot-reload-integration"}

Compose 热重载插件现已随 Compose Multiplatform Gradle 插件一同提供。包含桌面目标的 Compose Multiplatform 项目默认启用热重载，无需单独配置插件。

如果项目已显式声明 Compose 热重载插件，可以选择以下做法：

 * 你可以安全地删除该声明，从而使用 Compose Multiplatform Gradle 插件提供的版本。
 * 保留对特定版本的显式声明。该版本会优先于捆绑版本。

随附的 Compose 热重载插件要求 Kotlin 2.1.20 或更高版本。如果检测到更低的 Kotlin 版本，热重载将不可用。

## Gradle {id="gradle"}

### 支持 AGP 9.0.0 {id="support-for-agp-9-0-0"}

Compose Multiplatform 新增了对 Android Gradle Plugin 9.0.0 版本的支持。为确保与新版本的 AGP 兼容，请务必将 Compose Multiplatform 升级到 1.9.3 或 1.10.0 版本。

为了从长远来看使更新过程更加顺畅，我们建议你修改项目结构，使用专门的 Android 应用模块来进行开发。

## 依赖项 {id="dependencies"}

| 库 | Maven 坐标 | 所基于的 Jetpack 版本 |
|--------------------|------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Runtime            | `org.jetbrains.compose.runtime:runtime*:1.10.3`                        | [Runtime 1.10.5](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.10.5)                                     |
| UI                 | `org.jetbrains.compose.ui:ui*:1.10.3`                                  | [UI 1.10.5](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.10.5)                                               |
| Foundation         | `org.jetbrains.compose.foundation:foundation*:1.10.3`                  | [Foundation 1.10.5](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.10.5)                               |
| Material           | `org.jetbrains.compose.material:material*:1.10.3`                      | [Material 1.10.5](https://developer.android.com/jetpack/androidx/releases/compose-material#1.10.5)                                   |
| Material3          | `org.jetbrains.compose.material3:material3*:1.10.0-alpha05`            | [Material3 1.5.0-alpha08](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.5.0-alpha08)                   |
| Material3 Adaptive | `org.jetbrains.compose.material3.adaptive:adaptive*:1.3.0-alpha02`     | [Material3 Adaptive 1.3.0-alpha03](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive#1.3.0-alpha03) |
| Lifecycle          | `org.jetbrains.androidx.lifecycle:lifecycle-*:2.10.0`                  | [Lifecycle 2.10.0](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.10.0)                                         |
| Navigation         | `org.jetbrains.androidx.navigation:navigation-*:2.9.2`                 | [Navigation 2.9.7](https://developer.android.com/jetpack/androidx/releases/navigation#2.9.7)                                         |
| Navigation3        | `org.jetbrains.androidx.navigation3:navigation3-*:1.0.0-alpha06`       | [Navigation3 1.0.0](https://developer.android.com/jetpack/androidx/releases/navigation3#1.0.0)                                       |
| Navigation Event   | `org.jetbrains.androidx.navigationevent:navigationevent-compose:1.0.1` | [Navigation Event 1.0.2](https://developer.android.com/jetpack/androidx/releases/navigationevent#1.0.2)                              |
| SavedState         | `org.jetbrains.androidx.savedstate:savedstate*:1.4.0`                  | [SavedState 1.4.0](https://developer.android.com/jetpack/androidx/releases/savedstate#1.4.0)                                         |
| WindowManager Core | `org.jetbrains.androidx.window:window-core:1.5.1`                      | [WindowManager 1.5.1](https://developer.android.com/jetpack/androidx/releases/window#1.5.1)                                          |
