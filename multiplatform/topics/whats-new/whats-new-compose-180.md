[//]: # (title: Compose Multiplatform 1.8.2 新特性)
本次发布的主要亮点包括：

* [可变字体](#variable-fonts)
* [拖放](#drag-and-drop)
* [深层链接](#deep-linking)
* [改进无障碍支持](#accessibility-support-improvements)
* [预加载资源](#preloading-of-resources)
* [导航库支持浏览器控件](#browser-controls-supported-in-the-navigation-library)

请参阅 [GitHub 上的完整变更列表](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.8.0)。

## 依赖项 {id="dependencies"}

* Gradle 插件 `org.jetbrains.compose` 1.8.2 基于以下 Jetpack Compose 库：
    * [Runtime 1.8.2](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.8.2)
    * [UI 1.8.2](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.8.2)
    * [Foundation 1.8.2](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.8.2)
    * [Material 1.8.2](https://developer.android.com/jetpack/androidx/releases/compose-material#1.8.2)
    * [Material 3 1.3.2](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.3.2)
* Lifecycle 库 `org.jetbrains.androidx.lifecycle:lifecycle-*:2.9.0` 基于 [Jetpack Lifecycle 2.9.0](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.9.0)。
* Navigation 库 `org.jetbrains.androidx.navigation:navigation-*:2.9.0-beta03` 基于 [Jetpack Navigation 2.9.0](https://developer.android.com/jetpack/androidx/releases/navigation#2.9.0)。
* Material3 Adaptive 库 `org.jetbrains.compose.material3.adaptive:adaptive*:1.2.0-alpha03` 基于 [Jetpack Material3 Adaptive 1.1.0](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive#1.1.0)。
* SavedState 库 `org.jetbrains.androidx.savedstate:savedstate:1.3.1` 基于 [Jetpack SavedState 1.3.0](https://developer.android.com/jetpack/androidx/releases/savedstate#1.3.0)。
* WindowManager 核心库 `org.jetbrains.androidx.window:window-core:1.4.0-alpha07` 基于 [Jetpack WindowManager 1.4.0-alpha04](https://developer.android.com/jetpack/androidx/releases/window#1.4.0-alpha04)。

## 破坏性变更 {id="breaking-changes"}

### Compose Multiplatform 全面迁移到 K2 编译器 {id="full-migration-of-compose-multiplatform-to-the-k2-compiler"}

在此版本中，Compose Multiplatform 代码库已全面迁移至 K2 编译器。从 1.8.0 开始，依赖 Compose Multiplatform 的项目生成的原生和 Web 平台 klib 只能与 Kotlin 2.1.0 或更高版本搭配使用。

除了 Compose 编译器 Gradle 插件本身的变化外，这对你的项目还有以下影响：

* 如果应用使用的库依赖 Compose Multiplatform，建议将项目升级至 Kotlin 2.1.20，并将依赖项更新至使用 Compose Multiplatform 1.8.0 和 Kotlin 2.1.x 编译的版本。
* 如果你开发的库依赖 Compose Multiplatform，请将项目升级至 Kotlin 2.1.x 和 Compose 1.8.0，然后重新编译库并发布新版本。

如果你在升级到 Compose Multiplatform 1.8.0 时遇到任何兼容性问题，请通过在 [YouTrack](https://youtrack.jetbrains.com/newIssue?project=CMP) 中提交问题来告知我们。

### 移除对 `material-icons-core` 的隐式依赖 {id="implicit-dependency-on-material-icons-core-removed"}

Compose Multiplatform 1.8.2 引入了 [Material 组件的变更](https://android.googlesource.com/platform/frameworks/support/+/1d1abef790da93325a83fe19b50ccdec06be6956)，不再传递依赖 `material-icons-core`。此举符合[逐步淘汰使用 K1 构建的依赖项的政策](#full-migration-of-compose-multiplatform-to-the-k2-compiler)。

如果你需要在项目中继续使用 `material-icons-core` 库，就需要在 `build.gradle.kts` 文件中明确添加该依赖项，例如：

```kotlin
implementation("org.jetbrains.compose.material:material-icons-core:1.7.3")
```

你也可以使用 Material Symbols 库中的[Android 矢量 XML 图标](compose-multiplatform-resources-usage.md#icons)。

### Navigation 从 Bundle 迁移到 SavedState {id="migration-from-bundle-to-savedstate-in-navigation"}

Compose Multiplatform 1.8.2 与 Android Navigation 组件一样，改用 `SavedState` 类存储界面状态。因此，在导航图中声明目的地时，原有的状态数据访问方式不再适用。将 [Navigation 库](compose-navigation-routing.md)升级至 2.9.* 版本时，请改用 `SavedState` 提供的访问器函数。

> 为了构建更加稳健的架构，应采用[类型安全的导航方式](https://developer.android.com/guide/navigation/design/type-safety)，避免使用字符串路径进行导航。
>
{style="note"}

Before:

```kotlin
composable(Destinations.Followers.route) { navBackStackEntry ->
    val uId = navBackStackEntry.arguments?.getString("userid")
    val page = navBackStackEntry.arguments?.getString("page")
    if (uId != null && page != null) {
        FollowersMainComposable(navController, accountId = uId, page = page)
    }
}
```

从 Compose Multiplatform 1.8.2 版本开始：

```kotlin
composable(Destinations.Followers.route) { navBackStackEntry ->
    val uId = navBackStackEntry.arguments?.read { getStringOrNull("userid") }
    val page = navBackStackEntry.arguments?.read { getStringOrNull("page") }
    if (uId != null && page != null) {
        FollowersMainComposable(navController, accountId = uId, page = page)
    }
}
```

### 在 iOS 上弃用 `ComposeUIViewControllerDelegate` {id="deprecated-composeuiviewcontrollerdelegate-on-ios"}

`ComposeUIViewControllerDelegate` API 已弃用，建议改用父视图控制器。在 Compose Multiplatform 1.8.2 中使用此 API 时，会收到警告，提示你在父视图控制器中重写 `UIViewController` 的相关方法。

有关父子视图控制器关系的更多信息，请参阅苹果公司的开发者[文档](https://developer.apple.com/documentation/uikit/uiviewcontroller)。

### 在 iOS 上移除过时的 `platformLayers` 选项 {id="removed-obsolete-platformlayers-option-on-ios"}

[1.6.0 版本引入了](whats-new-compose-160.md#separate-platform-views-for-popups-dialogs-and-dropdowns-ios-desktop)实验性选项 `platformLayers`，用于启用另一种分层模式，允许弹出窗口和对话框显示在父容器的边界之外。

在 iOS 上，此模式现已默认启用，相应的开关也已移除。

### 测试中的破坏性变更 {id="breaking-changes-in-tests"}

#### 调整测试中处理协程延迟的方式 {id="new-handling-of-coroutine-delays-in-tests"}

此前，在 Compose Multiplatform 测试中，包含 `delay()` 调用的副作用不会被视为空闲。因此，下面的测试会一直挂起：

```kotlin
@Test
fun loopInLaunchedEffectTest() = runComposeUiTest {
    setContent {
        LaunchedEffect(Unit) {
            while (true) {
                delay(1000)
                println("Tick")
            }
        }
    }
}
```

现在，当在组合的作用域中启动的协程调用 `delay()` 时，`waitForIdle()`、`awaitIdle()` 和 `runOnIdle()` 函数会将 Compose 视为空闲。这个变更解决了上述测试挂起的问题，但会导致依靠 `waitForIdle()`、`awaitIdle()` 和 `runOnIdle()` 来执行包含 `delay()` 的协程的测试失败。

要在这些测试中获得相同的结果，需要手动推进测试时钟：

```kotlin
var updateText by mutableStateOf(false)
var text by mutableStateOf("0")
setContent {
    LaunchedEffect(updateText) {
        if (updateText) {
            delay(1000)
            text = "1"
        }
    }
}
updateText = true
waitForIdle()
// Since waitForIdle() no longer waits for the delayed LaunchedEffect() to complete,
// the test needs to advance time to make the following assertion correct:
mainClock.advanceTimeBy(1001)

assertEquals("1", text)
```

如果测试已通过 `mainClock.advanceTimeBy()` 调用来推进测试时钟，重组、布局、绘制和副作用的行为可能会发生变化。

#### `runOnIdle()` 的实现与 Android 保持一致 {id="implementation-of-runonidle-aligned-with-android"}

为了让 Compose Multiplatform 中对 `runOnIdle()` 测试函数的实现能够与 Android 的行为保持一致，我们进行了以下修改：

* `runOnIdle()` 现在会在 UI 线程上执行传入的 `action`。
* `runOnIdle()` 在执行 `action` 之后，不会再调用 `waitForIdle()` 了。

如果测试依赖于 `runOnIdle()` 执行后额外调用的 `waitForIdle()`，请在将测试更新至 Compose Multiplatform 1.8.2 时按需显式添加这次调用。

#### 测试中的时间推进与渲染分离 {id="advancing-time-in-tests-is-decoupled-from-rendering"}

在 Compose Multiplatform 1.8.2 中，如果时间尚未推进到下一帧的渲染阶段，`mainClock.advanceTimeBy()` 函数将不会引发重组、布局更新或绘制操作（虚拟测试帧每 16 毫秒会进行一次渲染）。

如果测试依赖于每次调用 `mainClock.advanceTimeBy()` 都触发渲染，这一变化可能导致测试失败。详情见[拉取请求的说明](https://github.com/JetBrains/compose-multiplatform-core/pull/1618)。

## 跨平台更新 {id="across-platforms"}

### 可变字体 {id="variable-fonts"}

Compose Multiplatform 1.8.2 在所有平台上都支持可变字体。借助可变字体，只需一个字体文件就能涵盖各种样式设置，包括字重、字宽、倾斜角度、斜体、自定义轴值、影响排版灰度的视觉字重以及针对不同字号的光学调整。

详情请参阅[Jetpack Compose 文档](https://developer.android.com/develop/ui/compose/text/fonts#variable-fonts)。

### Skia 更新至里程碑版本 132 {id="skia-updated-to-milestone-132"}

Compose Multiplatform 通过 Skiko 使用的 Skia 版本已更新至 Milestone 132 版本。

此前使用的是 Milestone 126。两个版本之间的变更见[发布说明](https://skia.googlesource.com/skia/+/main/RELEASE_NOTES.md#milestone-132)。

### 新的 Clipboard 接口 {id="new-clipboard-interface"}

Compose Multiplatform 采用了 Jetpack Compose 新推出的 `Clipboard` 接口。

由于 [Web 剪贴板 API](https://developer.mozilla.org/en-US/docs/Web/API/Clipboard_API) 采用异步方式，原有的 `ClipboardManager` 接口无法用于 Web 目标平台。该接口现已弃用，建议改用 `Clipboard`。新接口支持挂起（`suspend`）函数，兼容包括 Web 在内的所有目标平台。

目前，通用代码中的剪贴板相关操作受到 API 设计的限制。详情请参阅[CMP-7624](https://youtrack.jetbrains.com/issue/CMP-7624)。

### 行高对齐 {id="line-height-alignment"}

此前，用于控制行高对齐方式的通用 API 仅在 Android 上生效，现在所有平台都支持此 API。使用 `LineHeightStyle.Alignment` 可以配置文本在行高所分配空间内的对齐方式。可以选择底部、居中或顶部对齐，也可以根据字体的上伸高度和下伸深度按比例对齐。

<img src="compose-180-LineHeightStyle.png" alt="行高对齐方式" width="508"/>

Material3 的行高对齐方式默认为 `Center`。除非另行指定，否则在所有平台上，Material3 组件的文本都会在 `lineHeight` 指定的空间内居中显示。

## iOS {id="ios"}

### 深层链接 {id="deep-linking"}

搭配使用 Compose Multiplatform 1.8.2 和 [org.jetbrains.androidx.navigation.navigation-compose](compose-navigation-routing.md) %org.jetbrains.androidx.navigation%，即可按 Compose 的常规方式在 iOS 上实现深层链接。为目的地设置深层链接，然后通过 `NavController` 导航即可。

要了解如何在通用代码中引入深层链接，请参阅[](compose-navigation-deep-links.md)。

### XCFramework 中的 Compose 资源 {id="compose-resources-in-xcframeworks"}

Compose Multiplatform 现在可以直接将资源嵌入到生成的 XCFramework 中。你可以将包含资源的 Compose 库作为标准的 XCFramework 来构建和使用。 

此功能需要使用版本为 2.2 或更高版本的 Kotlin Gradle 插件。

### 改进无障碍支持 {id="accessibility-support-improvements"}

#### 支持从右向左书写的语言 {id="support-for-right-to-left-languages"}

Compose Multiplatform 1.8.2 新增了对从右到左书写的语言的无障碍支持，包括根据文本方向正确处理手势。

如需了解更多关于 RTL 语言支持的信息，请参阅[从右到左的语言](compose-rtl.md)。

#### 可滚动列表的无障碍支持 {id="accessibility-for-scrollable-lists"}

此版本提高了滚动边界和元素位置的计算速度与准确性。计算时会考虑屏幕缺口和边缘等因素对安全区域的影响，确保在靠近边距或间隙处滚动时，无障碍功能也能正常工作。

我们还新增了滚动状态播报功能。启用 VoiceOver 后，用三指滚动时会听到以下列表状态提示：

* 到达列表顶部时播报“第一页”。
* 向前滚动时播报“下一页”。
* 向后滚动时播报“上一页”。
* 到达列表末尾时播报“最后一页”。

这些提示已本地化，VoiceOver 会用你选择的语言播报。

#### 容器视图的无障碍支持 {id="accessibility-for-container-views"}

从 Compose Multiplatform 1.8.2 版本开始，你可以为容器定义遍历语义属性，从而确保在滚动或滑动浏览复杂视图时，数据能够按照正确的顺序被读取。

遍历属性既能让屏幕阅读器按正确的顺序朗读，也允许用户上下轻扫以在遍历组之间导航。要启用容器无障碍导航模式，请在 VoiceOver 开启时用两根手指在屏幕上旋转。

有关遍历语义属性的更多信息，请参阅[无障碍](compose-accessibility.md#traversal-order)章节。

#### 无障碍文本输入 {id="accessible-text-input"}

Compose Multiplatform 1.8.2 增加了对文本输入框的无障碍支持。文本输入框获得焦点后会标记为可编辑，以便辅助技术正确识别。

现在，界面测试也可以使用无障碍文本输入功能。

#### 支持使用触控板和键盘控制 {id="support-for-control-via-trackpad-and-keyboard"}

iOS 版 Compose Multiplatform 新增了两种无需触摸屏即可控制设备的输入方式：

* 启用“辅助触控”（**设置** | **辅助功能** | **触控** | **辅助触控**）后，可以使用连接的鼠标或触控板控制 iPhone 或 iPad 上的指针，点击屏幕上的图标、浏览“辅助触控”菜单或使用屏幕键盘输入。
* 启用“全键盘控制”（**设置** | **辅助功能** | **键盘** | **全键盘控制**）后，可以使用连接的键盘控制设备。按 **Tab** 键导航，按**空格键**激活项目。

#### 按需加载无障碍树 {id="loading-accessibility-tree-on-demand"}

Compose Multiplatform 现在会自动将 Compose 语义树与 iOS 无障碍树同步，无需手动配置。只有当 iOS 无障碍引擎首次发出请求时，语义树才会完全加载。当屏幕阅读器停止与其交互时，语义树会自动销毁。

因此，iOS 语音控制、VoiceOver 和其他依赖无障碍树的辅助功能都能得到完整支持。

此前[用于配置无障碍树同步](compose-ios-accessibility.md#choose-the-tree-synchronization-option)的 `AccessibilitySyncOptions` 类已无必要，现已移除。

#### 提高无障碍属性计算的准确性 {id="improved-accuracy-of-accessibility-property-calculations"}

我们调整了 Compose Multiplatform 组件的无障碍行为，使其与 UIKit 组件一致。现在，界面元素能提供丰富的无障碍信息，完全透明（alpha 值为 0）的组件则不再暴露给辅助技术。

通过调整语义描述，我们还修复了若干无障碍属性计算错误，例如 `DropDown` 元素缺失点击区域信息、可见文本与无障碍标签不一致，以及单选按钮状态不正确。

### iOS 日志 API 进入稳定阶段 {id="stable-api-for-ios-logging"}

iOS 上的系统日志记录 API 现已稳定。使用 `enableTraceOSLog()` 函数无需再选择加入实验性 API，其行为现在与 Android 上的日志记录方式一致。你可以使用 Xcode Instruments 分析生成的跟踪信息，进行调试和性能分析。

### 拖放 {id="drag-and-drop"}
<primary-label ref="Experimental"/>

iOS 版 Compose Multiplatform 新增了拖放支持，允许将内容拖入或拖出 Compose 应用（演示视频见拉取请求 [1690](https://github.com/JetBrains/compose-multiplatform-core/pull/1690)）。使用 `dragAndDropSource` 和 `dragAndDropTarget` 修饰符可以指定可拖动的内容和拖放目标。

在 iOS 上，拖放数据由 [`UIDragItem`](https://developer.apple.com/documentation/uikit/uidragitem) 对象表示。该对象包含跨进程数据传输所需的信息，以及供应用内部使用的本地对象。例如，可以使用 `DragAndDropTransferData(listOf(UIDragItem.fromString(text)))` 实现文本拖放，其中 `UIDragItem.fromString(text)` 会将文本编码为适合拖放的格式。目前只支持 `String` 和 `NSObject` 两种类型。

对于常见的使用场景，请参阅 Jetpack Compose 文档中的[专门文章](https://developer.android.com/develop/ui/compose/touch-input/user-interactions/drag-and-drop)。

### 改进可滚动互操作视图的触摸处理 {id="improved-touch-handling-for-scrolling-interop-views"}

在本版本中：

* 对于那些内容不可滚动、以模态 `UIViewController` 的形式呈现的 Compose 视图，用户可以通过向下滑动屏幕来关闭它。
* 嵌套的可滚动视图现在可以在通用[触摸互操作框架](compose-ios-touch.md)中正常工作。无论是在可滚动的 Compose 视图中滚动原生内容，还是在可滚动的原生视图中滚动 Compose 内容，界面都会按照 iOS 的逻辑处理可能存在歧义的触摸序列。

### 可选择启用并发渲染 {id="opt-in-concurrent-rendering"}
<primary-label ref="Experimental"/>

iOS 版 Compose Multiplatform 现在支持将渲染任务交给专用渲染线程。在不需要与 UIKit 互操作的场景中，并发渲染可提升性能。

可以通过启用 `ComposeUIViewControllerConfiguration` 类中的 `useSeparateRenderThreadWhenPossible` 标志，或在 `ComposeUIViewController` 的配置块中直接设置 `parallelRendering` 属性，来选择在单独的渲染线程上执行渲染命令的编码操作：

```kotlin
@OptIn(ExperimentalComposeUiApi::class)
fun main(vararg args: String) {
    UIKitMain {
        ComposeUIViewController(configure = { parallelRendering = true }) {
            // ...
        }
    }
}
```

## Web {id="web"}

### 导航库支持浏览器控件 {id="browser-controls-supported-in-the-navigation-library"}

使用 Compose Multiplatform 构建的 Kotlin/Wasm 和 Kotlin/JS 应用现在支持浏览器的基本导航控件。使用 `window.bindToNavigation()` 方法将浏览器窗口与主导航图关联后，Web 应用就能正确响应用户通过浏览器的**后退**和**前进**按钮浏览历史记录的操作（演示视频见拉取请求 [1621](https://github.com/JetBrains/compose-multiplatform-core/pull/1621)）。

Web 应用还会更新浏览器地址栏以显示当前目的地的路由。当用户输入正确编码了路由的 URL 时，应用会直接跳转到相应的目的地（演示视频见拉取请求 [1640](https://github.com/JetBrains/compose-multiplatform-core/pull/1640)）。`window.bindToNavigation()` 方法提供了可选参数 `getBackStackEntryPath`，可用于自定义路由字符串到 URL 的转换方式。

### 设置浏览器光标 {id="setting-the-browser-cursor"}
<primary-label ref="Experimental"/>

我们引入了实验性函数 `PointerIcon.Companion.fromKeyword()`，用于设置浏览器页面上的鼠标指针图标。向该函数传入关键字，就可以为选择文本、打开上下文菜单或指示加载进度等场景指定不同的指针图标。

查看[所有可用的关键字](https://developer.mozilla.org/en-US/docs/Web/CSS/cursor)。

### 预加载资源 {id="preloading-of-resources"}
<primary-label ref="Experimental"/>

Compose Multiplatform 1.8.2 引入了一项新的实验性 API，用于为 Web 目标预先加载字体和图片。预先加载这些资源有助于避免出现诸如未设置样式的文本突然显示、图片或图标闪烁之类的视觉问题。

现在可以使用以下函数加载和缓存资源：

* `preloadFont()` 用于预加载字体文件。
* `preloadImageBitmap()` 用于预加载位图。
* `preloadImageVector()` 用于预加载矢量图像。

详情请参阅[文档](compose-web-resources.md#preload-resources-using-the-compose-multiplatform-preload-api)。

## 桌面端 {id="desktop"}

### 改进 Windows 上的软件渲染 {id="software-rendering-improvement-on-windows"}

在 Windows 上改用 Skia 推荐的 clang 编译器后，依赖 CPU 的渲染操作显著加快。通常，大部分渲染任务由 GPU 完成，只有少量计算在 CPU 上执行，因此这项改进在纯软件渲染时最明显。例如，在某些虚拟机中，或在使用 [Skia 不支持的旧显卡](https://github.com/JetBrains/skiko/blob/30df516c1a1a25237880f3e0fe83e44a13821292/skiko/src/jvmMain/kotlin/org/jetbrains/skiko/GraphicsApi.jvm.kt#L13)时，
Compose Multiplatform 构建的 Windows 应用的运行速度最高可达使用 Compose Multiplatform 1.7.3 构建时的 6 倍。

这项改进加上对 Windows ARM64 的支持，显著提升了在 macOS 的 Windows 虚拟机中运行 Compose Multiplatform 界面应用的性能。

### 支持 Windows ARM64 {id="support-for-windows-for-arm64"}

Compose Multiplatform 1.8.2 新增了在 Windows ARM64 上通过 JVM 运行应用的支持，显著改善了在 ARM 架构的 Windows 设备上构建和运行应用的体验。

## Gradle 插件 {id="gradle-plugin"}

### 支持更改生成的 Res 类名 {id="option-to-change-the-generated-res-class-name"}

现在可以自定义生成的资源类的名称。应用通过该类访问资源。在多模块项目中，自定义类名有助于区分不同模块的资源，并保持命名风格一致。

要定义一个自定义名称，请在 `build.gradle.kts` 文件中的 `compose.resources` 块中添加以下代码行：

```kotlin
compose.resources {
    nameOfResClass = "MyRes"
}
```

如需了解更多详细信息，请查看[该拉取请求](https://github.com/JetBrains/compose-multiplatform/pull/5296)。

### `androidLibrary` 目标支持多平台资源 {id="support-for-multiplatform-resources-in-the-androidlibrary-target"}
<primary-label ref="Experimental"/>

从 Android Gradle 插件 8.8.0 开始，可以在新的 `androidLibrary` 目标中使用生成的资源文件。为适应这一变化，Compose Multiplatform 新增了目标配置选项，用于处理打包到 Android assets 目录中的多平台资源文件。

如果你正在使用 `androidLibrary` 目标，那么请在配置中启用相关资源：

```
kotlin {
    androidLibrary {
        androidResources.enable = true
    }
}
```

否则，你会遇到以下异常情况：`org.jetbrains.compose.resources.MissingResourceException: Missing resource with path: …`。