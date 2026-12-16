[//]: # (title: Compose Multiplatform 1.7.3 新特性)

本次发布的主要亮点包括：

* [类型安全的导航](#type-safe-navigation)
* [共享元素转场](#shared-element-transitions)
* [将资源打包到 Android assets 目录](#resources-packed-into-android-assets)
* [自定义资源目录](#custom-resource-directories)
* [支持多平台测试资源](#support-for-multiplatform-test-resources)
* [iOS 原生元素处理触摸事件的新默认行为](#new-default-behavior-for-processing-touch-in-ios-native-elements)
* [在通用代码中使用 Material3 的 `adaptive` 和 `material3-window-size-class`](#material3-adaptive-adaptive)
* [拖放](#drag-and-drop)
* [桌面端采用 `BasicTextField`](#basictextfield-renamed-from-basictextfield2-adopted-on-desktop)

请参阅 [GitHub 上的完整变更列表](https://github.com/JetBrains/compose-multiplatform/blob/master/CHANGELOG.md#170-october-2024)。

## 依赖项 {id="dependencies"}

* Gradle 插件 `org.jetbrains.compose` 1.7.3 基于以下 Jetpack Compose 库：
  * [Runtime 1.7.5](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.7.5)
  * [UI 1.7.5](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.7.5)
  * [Foundation 1.7.5](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.7.5)
  * [Material 1.7.5](https://developer.android.com/jetpack/androidx/releases/compose-material#1.7.5)
  * [Material 3 1.3.1](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.3.1)
* Lifecycle 库 `org.jetbrains.androidx.lifecycle:lifecycle-*:2.8.3` 基于 [Jetpack Lifecycle 2.8.5](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.8.5)。
* Navigation 库 `org.jetbrains.androidx.navigation:navigation-*:2.8.0-alpha10` 基于 [Jetpack Navigation 2.8.0](https://developer.android.com/jetpack/androidx/releases/navigation#2.8.0)。
* Material3 Adaptive 库 `org.jetbrains.compose.material3.adaptive:adaptive-*:1.0.0` 基于 [Jetpack Material3 Adaptive 1.0.0](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive#1.0.0)。

## 破坏性变更 {id="breaking-changes"}

### 最低 AGP 版本提高到 8.1.0 {id="minimum-agp-version-raised-to-8-1-0"}

Compose Multiplatform 1.7.0 使用的 Jetpack Compose 1.7.0 和 Lifecycle 2.8.0 都不支持 AGP 7。因此，升级到 Compose Multiplatform 1.7.3 时，可能还需要升级 AGP 依赖项。

> Android Studio 中针对 Android 可组合函数新推出的预览功能[需要使用最新的 AGP 版本之一](#resources-packed-into-android-assets)。
>
{style="note"}

### 弃用 Java 资源 API，改用多平台资源库 {id="java-resources-api-is-deprecated-in-favor-of-the-multiplatform-resource-library"}

本次发布明确弃用了 `compose.ui` 包中的 Java 资源 API，包括 `painterResource()`、`loadImageBitmap()`、`loadSvgPainter()` 和 `loadXmlImageVector()` 函数，以及 `ClassLoaderResourceLoader` 类和依赖该类的函数。

建议迁移到[多平台资源库](compose-multiplatform-resources.md)。虽然 Compose Multiplatform 可以使用 Java 资源，但 Java 资源无法利用框架提供的生成访问器、多模块支持、本地化等扩展功能。

如果仍需访问 Java 资源，你可以复制[此拉取请求中建议的实现](https://github.com/JetBrains/compose-multiplatform-core/pull/1457)。这样，在升级到 Compose Multiplatform 1.7.3 并尽可能改用多平台资源后，原有代码仍可正常运行。

### iOS 原生元素处理触摸事件的新默认行为 {id="new-default-behavior-for-processing-touch-in-ios-native-elements"}

在 1.7.3 之前，Compose Multiplatform 无法响应互操作视图中的触摸事件，所有事件都由互操作视图自行处理。

Compose Multiplatform 1.7.3 改进了互操作视图中触摸序列的处理逻辑。默认情况下，首次触摸后会有短暂的延迟，让父级可组合函数有时间判断用户是否想与原生视图交互，并做出相应处理。

如需更多信息，请参阅[本页面的 iOS 部分](#ios-touch-interop)中的说明，或阅读关于此功能的[文档](compose-ios-touch.md)。

### 在 iOS 上必须禁用最小帧时长限制 {id="disabling-minimum-frame-duration-on-ios-is-mandatory"}

开发者经常忽略高刷新率屏幕的相关警告，导致用户在支持 120 Hz 刷新率的设备上也看不到流畅的动画。现在，Compose Multiplatform 会严格执行这项检查。如果应用的 `Info.plist` 文件缺少 `CADisableMinimumFrameDurationOnPhone` 键，或其值为 `false`，应用就会在运行时崩溃。

你可以通过将 `ComposeUIViewControllerConfiguration.enforceStrictPlistSanityCheck` 属性设置为 `false` 来禁用这种行为。

### 桌面端弃用 Modifier.onExternalDrag {id="deprecated-modifier-onexternaldrag-on-desktop"}

实验性的 `Modifier.onExternalDrag` 及相关 API 已被弃用，取而代之的是新的 `Modifier.dragAndDropTarget`。`DragData` 接口已被移至 `compose.ui.draganddrop` 包中。

在 Compose Multiplatform 1.7.0 中继续使用这些 API 会触发弃用错误。1.8.0 将彻底移除 `onExternalDrag` 修饰符。

## 跨平台更新 {id="across-platforms"}

### 共享元素转场 {id="shared-element-transitions"}

Compose Multiplatform 现在提供了在共享元素的可组合函数之间实现平滑过渡的 API。这种过渡尤其适用于导航，能帮助用户看清界面元素如何变化。

如需深入了解 API 的相关内容，请参阅[Jetpack Compose 文档](https://developer.android.com/develop/ui/compose/animation/shared-elements)。

### 类型安全的导航 {id="type-safe-navigation"}

Compose Multiplatform 采用了 Jetpack Compose 在导航路由中以类型安全的方式传递对象的机制。借助 Navigation 2.8.0 引入的 API，Compose 可以在编译时检查导航结构的类型安全性，作用与基于 XML 的导航系统中的 [Safe Args](https://developer.android.com/guide/navigation/use-graph/pass-data#Safe-args) 插件相同。

详情请参阅[Google 关于 Navigation Compose 中类型安全的文档](https://developer.android.com/guide/navigation/design/type-safety)。

### 多平台资源 {id="multiplatform-resources"}

#### 将资源打包到 Android assets 目录 {id="resources-packed-into-android-assets"}

现在，所有多平台资源都会打包到 Android 的 assets 中。这样，Android Studio 就能预览 Android 源码集中的 Compose Multiplatform 可组合函数。

> Android Studio 的预览功能仅适用于 Android 源码集中的可组合函数。同时，使用该功能还需要安装最新版本的 AGP：8.5.2、8.6.0-rc01 或 8.7.0-alpha04。
>
{style="note"}

Android 上的 WebView 和媒体播放器组件也可以直接访问多平台资源，只需使用简单的路径，例如 `Res.getUri(“files/index.html”)`。

下面的 Android 可组合函数展示了如何加载 HTML 资源页面，页面中还引用了图片资源：

```kotlin
// androidMain/kotlin/com/example/webview/App.kt
@OptIn(ExperimentalResourceApi::class)
@Composable
@Preview
fun App() {
    MaterialTheme {
        val uri = Res.getUri("files/webview/index.html")

        // Adding a WebView inside AndroidView with layout as full screen.
        AndroidView(factory = {
            WebView(it).apply {
                layoutParams = ViewGroup.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    ViewGroup.LayoutParams.MATCH_PARENT
                )
            }
        }, update = {
            it.loadUrl(uri)
        })
    }
}
```
{initial-collapse-state="collapsed" collapsible="true"  collapsed-title="AndroidView(factory = { WebView(it).apply"}

示例使用以下简单的 HTML 文件：

```html
<html>
<header>
    <title>
        Cat Resource
    </title>
</header>
<body>
    <img src="cat.jpg">
</body>
</html>
```
{initial-collapse-state="collapsed" collapsible="true"  collapsed-title="<title>Cat Resource</title>"}

在这个例子中，这两个资源文件都位于 `commonMain` 源码集中：

![composeResources 目录的文件结构](compose-resources-android-webview.png){width="230"}

#### 自定义资源目录 {id="custom-resource-directories"}

在配置 DSL 中使用新增的 `customDirectory` 选项，就能[将自定义目录与特定源码集关联](compose-multiplatform-resources-setup.md#custom-resource-directories)。例如，你可以将下载的文件用作资源。

#### 多平台字体缓存 {id="multiplatform-font-cache"}

Compose Multiplatform 将 Android 的字体缓存机制扩展到了其他平台，以免加载 `Font` 资源时重复读取数据。

#### 支持多平台测试资源 {id="support-for-multiplatform-test-resources"}

资源库现已支持测试资源。你可以：

* 向测试源码集中添加资源。
* 使用生成的访问器，这些访问器仅在相应的源码集中可用。
* 仅在运行测试时将测试资源打包到应用中。

#### 通过字符串 ID 访问资源 {id="resources-mapped-to-string-ids-for-easy-access"}

现在，每种类型的资源都有对应的文件名映射。例如，可通过 `Res.allDrawableResources` 获取所有 `drawable` 资源的映射，再传入字符串标识符来访问所需资源：

```kotlin
Image(painterResource(Res.allDrawableResources["compose_multiplatform"]!!), null)
```

#### 将字节数组转换为 ImageBitmap 或 ImageVector 的函数 {id="functions-for-converting-byte-arrays-into-imagebitmap-or-imagevector"}

以下新增函数可将 `ByteArray` 转换为图像资源：

* `decodeToImageBitmap()` 函数可以将 JPEG、PNG、BMP 或 WEBP 格式的文件转换为 `ImageBitmap` 对象。
* `decodeToImageVector()` 函数可以将 XML 格式的向量文件转换为 `ImageVector` 对象。
* `decodeToSvgPainter()` 函数可以将 SVG 文件转换为 `Painter` 对象。不过，这个功能在 Android 系统中并不可用。

详情请参阅[文档](compose-multiplatform-resources-usage.md#convert-byte-arrays-into-images)。

### 新增通用模块 {id="new-common-modules"}

#### material3.adaptive:adaptive* {id="material3-adaptive-adaptive"}

Compose Multiplatform 的通用代码现已支持 Material3 Adaptive 模块。要使用这些模块，请在模块的 `build.gradle.kts` 文件中为源码集显式添加相应依赖项：

```kotlin
commonMain.dependencies {
    implementation("org.jetbrains.compose.material3.adaptive:adaptive:1.0.0-alpha03")
    implementation("org.jetbrains.compose.material3.adaptive:adaptive-layout:1.0.0-alpha03")
    implementation("org.jetbrains.compose.material3.adaptive:adaptive-navigation:1.0.0-alpha03")
}
```

#### material3.material3-adaptive-navigation-suite {id="material3-material3-adaptive-navigation-suite"}

在 Compose 中[构建自适应导航系统](https://developer.android.com/develop/ui/compose/layouts/adaptive/build-adaptive-navigation)需要使用 Material3 自适应导航套件。现在可以在 Compose Multiplatform 的通用代码中使用该套件。请在模块的 `build.gradle.kts` 文件中为源码集显式添加相应依赖项：

```kotlin
commonMain.dependencies {
    implementation(compose.material3AdaptiveNavigationSuite)
}
```

#### material3:material3-window-size-class {id="material3-material3-window-size-class"}

要使用 [`WindowSizeClass`](https://developer.android.com/reference/kotlin/androidx/compose/material3/windowsizeclass/package-summary) 类，请在模块的 `build.gradle.kts` 文件中为通用源码集显式添加 `material3-window-size-class` 依赖项：

```kotlin
commonMain.dependencies {
    implementation("org.jetbrains.compose.material3:material3-window-size-class:1.7.3")
}
```

`calculateWindowSizeClass()` 函数在通用代码中目前还不可用。但是，你可以在平台专属代码中导入并使用它，例如：

```kotlin
// desktopMain/kotlin/main.kt
import androidx.compose.material3.windowsizeclass.calculateWindowSizeClass

// ...

val size = calculateWindowSizeClass()
```

#### material-navigation {id="material-navigation"}

现在可以在 Compose Multiplatform Navigation 和通用代码中使用 `material-navigation` 库。请在模块的 `build.gradle.kts` 文件中为通用源码集添加以下依赖项：

```kotlin
commonMain.dependencies {
    implementation("org.jetbrains.androidx.navigation:navigation-compose:2.8.0-alpha10")
    implementation("org.jetbrains.compose.material:material-navigation:1.7.0-beta02")
}
```

### Skia 更新至里程碑版本 126 {id="skia-updated-to-milestone-126"}

Compose Multiplatform 通过 [Skiko](https://github.com/JetBrains/skiko) 使用的 Skia 已升级到 Milestone 126。

之前使用的是 Milestone 116。两个版本之间的变更见[发布说明](https://skia.googlesource.com/skia/+/refs/heads/main/RELEASE_NOTES.md#milestone-126)。

### 新的绘图 API GraphicsLayer {id="graphicslayer-a-new-drawing-api"}

Jetpack Compose 1.7.0 中新增的绘图层功能现在也已在 Compose Multiplatform 中可用。

与 `Modifier.graphicsLayer` 不同，新的 `GraphicsLayer` 类允许你在任何地方渲染可组合函数内容。在那些需要将动画内容渲染到不同场景中的情况下，这个类会非常有用。

如需更详细的说明及示例，请参阅[参考文档](https://developer.android.com/reference/kotlin/androidx/compose/ui/graphics/layer/GraphicsLayer)。

### LocalLifecycleOwner 移出 Compose UI {id="locallifecycleowner-moved-out-of-compose-ui"}

`LocalLifecycleOwner` 类已从 Compose UI 包中移至 Lifecycle 包中。

现在，你可以独立于 Compose UI 访问该类并调用其基于 Compose 的辅助 API。但如果没有 Compose UI 提供的绑定，`LocalLifecycleOwner` 实例就没有平台专属实现，无法监听平台专属事件。

## iOS {id="ios"}

### 改进 Compose Multiplatform 与原生 iOS 之间的触摸事件互操作 {id="ios-touch-interop"}

此次更新改进了 iOS 互操作视图中的触摸事件处理机制。Compose Multiplatform 现在会尝试判断触摸操作应由互操作视图还是 Compose 处理。这样一来，应用就能正确处理在 UIKit 或 SwiftUI 视图区域内开始的触摸序列。

默认情况下，Compose Multiplatform 会等待 150 毫秒再将触摸事件传给互操作视图：

* 如果在这段时间内手指移动的距离超过阈值，父级可组合函数就会拦截触摸序列，不再将其转发给互操作视图。
* 如果手指没有明显移动，Compose 就不再处理后续触摸事件，全部交由互操作视图处理。

这种行为与原生的 [`UIScrollView`](https://developer.apple.com/documentation/uikit/uiscrollview) 一致，可防止互操作视图拦截从其内部开始的所有触摸序列。例如，假设在可滚动列表中嵌入了占据大半个屏幕的视频播放器。如果播放器拦截所有触摸事件，Compose Multiplatform 就无法感知用户的手势，用户也就很难滚动列表。

### 提升原生性能 {id="native-performance-improvements"}

在 Kotlin 2.0.20 中，Kotlin/Native 团队大幅提升了 iOS 上 Compose 应用的运行速度和流畅度。Compose Multiplatform 1.7.3 采用了这些优化，还引入了 Jetpack Compose 1.7.0 的性能改进。

我们将 Compose Multiplatform 1.7.3 与 Kotlin 2.0.20 的组合，同 Compose Multiplatform 1.6.11 与 Kotlin 2.0.0 的组合进行了比较，发现前者在各项指标上都表现更好：

* *LazyGrid* 基准测试模拟了 `LazyVerticalGrid` 的滚动，是最接近实际使用场景的测试，平均速度提高了**约 9%**。测试还显示，容易让人感觉界面响应迟缓的丢帧现象显著减少。你可以亲自试试，用 Compose Multiplatform 构建的 iOS 应用应该会流畅得多。
* *VisualEffects* 基准测试渲染大量随机分布的组件，速度达到原来的 **3.6** 倍。每渲染 1000 帧所需的平均 CPU 时间从 8.8 秒缩短到了 2.4 秒。
* *AnimatedVisibility* 可组合函数以动画方式显示和隐藏图像，渲染速度提高了**约 6%**。

除此之外，Kotlin 2.0.20 在垃圾收集器中引入了实验性的[并发标记功能](https://kotlinlang.org/docs/whatsnew2020.html#concurrent-marking-in-garbage-collector)。启用并发标记功能可以缩短垃圾收集器的暂停时间，从而在所有测试基准中带来更显著的性能提升。

你可以在 Compose Multiplatform 仓库中查看这些专门为 Compose 编写的基准测试代码：

* [Kotlin/Native 性能测试](https://github.com/JetBrains/compose-multiplatform/tree/master/benchmarks/kn-performance)
* [Kotlin/JVM 与 Kotlin/Native 基准测试对比](https://github.com/JetBrains/compose-multiplatform/tree/master/benchmarks/ios/jvm-vs-kotlin-native)

## 桌面端 {id="desktop"}

### 拖放 {id="drag-and-drop"}

桌面端的 Compose Multiplatform 现已支持将内容拖入或拖出 Compose 应用。可以使用 `dragAndDropSource` 和 `dragAndDropTarget` 修饰符指定拖放操作的源和目标。

> 虽然这些修饰符在通用代码中是可以使用的，但目前它们仅适用于桌面端和 Android 源码集。请继续关注后续版本更新。
> 
{style="note"}

对于常见的使用场景，请参阅 Jetpack Compose 文档中的[专门文章](https://developer.android.com/develop/ui/compose/touch-input/user-interactions/drag-and-drop)。

### 桌面端采用由 BasicTextField2 更名而来的 BasicTextField {id="basictextfield-renamed-from-basictextfield2-adopted-on-desktop"}

Jetpack Compose 已将 `BasicTextField2` 组件稳定化并将其重命名为 `BasicTextField`。本次发布将这一变更引入了 Compose Multiplatform 的桌面端目标平台。我们还计划在 1.7.0 稳定版中将其引入 iOS。

新的 `BasicTextField`：

* 可更可靠地管理状态。
* 提供新的 `TextFieldBuffer` API，便于以编程方式修改文本字段的内容。
* 新增多个用于视觉转换和样式设置的 API。
* 可访问 `UndoState`，以便恢复字段之前的状态。

### ComposePanel 渲染设置 {id="render-settings-for-composepanel"}

现在可以在 `ComposePanel` 构造函数中指定新增的 `RenderSettings.isVsyncEnabled` 参数，让渲染后端禁用垂直同步。这样可以缩短从输入到界面更新之间的延迟，但可能会导致画面撕裂。

默认行为保持不变：`ComposePanel` 会尝试使可绘图元素的显示与 VSync 同步。

## Web {id="web"}

### Kotlin/Wasm 应用不再需要 skiko.js {id="skiko-js-is-redundant-for-kotlin-wasm-applications"}

使用 Compose Multiplatform 构建的 Kotlin/Wasm 应用不再需要 `skiko.js` 文件。可以从 `index.html` 中移除对它的引用，以加快应用加载速度。未来的 Kotlin/Wasm 发行包将彻底移除 `skiko.js` 文件。

> 在 Compose Multiplatform 1.9.0 之前，Kotlin/JS 应用仍需要 `skiko.js` 文件。变更时间见 [Compose Multiplatform 1.9.3 新特性](whats-new-compose-190.md#skiko-js-is-no-longer-needed)。
{style="note"}
