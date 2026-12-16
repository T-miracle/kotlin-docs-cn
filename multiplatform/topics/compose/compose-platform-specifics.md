[//]: # (title: 不同平台上的默认用户界面行为)

Compose Multiplatform 旨在让应用在各平台上的表现尽可能一致。本页介绍为不同平台编写共享界面代码时不可避免的差异和暂时需要做出的取舍。

## 项目结构 {id="project-structure"}

每个目标平台都需要专属的入口点。

* 在 Android 上，`Activity` 负责显示通用代码中的主可组合项。
* 在 iOS 上，由标有 `@main` 的类或结构体初始化应用。
* 在 JVM 上，`main()` 函数负责启动应用并调用主可组合函数。
* 在 Kotlin/JS 或 Kotlin/Wasm 应用中，`main()` 函数将通用代码中的可组合项挂载到网页上。

如果应用需要的平台专属 API 尚不支持 Kotlin Multiplatform，你就需要在相应平台的源码集中调用这些 API。动手前不妨先查阅 [klibs.io](https://klibs.io/)。这是 JetBrains 开发的 Kotlin Multiplatform 库目录，已收录了许多用于网络通信、数据库操作和协程等的库。

## 输入方式 {id="input-methods"}

### 软键盘 {id="software-keyboards"}

各平台处理软键盘的方式略有不同，例如文本框获得焦点时，键盘的显示方式可能不同。

Compose Multiplatform 沿用 [Compose 的窗口边衬区机制](https://developer.android.com/develop/ui/compose/system/insets)，并在 iOS 上通过[安全区域](https://developer.apple.com/documentation/UIKit/positioning-content-relative-to-the-safe-area)实现这一机制。具体实现会影响 iOS 上软键盘的位置。请在两个平台上都检查一下，确保键盘不会遮挡重要的界面元素。

### 触控与鼠标支持 {id="touch-and-mouse-support"}

目前，桌面端将所有指针操作都视为鼠标手势，因此不支持多点触控手势。例如，双指捏合缩放需要同时处理两个触摸事件，因而在 Compose Multiplatform 桌面端不可用。

## 用户界面行为与外观 {id="ui-behavior-and-appearance"}

### 平台专属功能 {id="platform-specific-functionality"}

一些常见的界面元素由平台控制，无法通过 Compose Multiplatform 自定义，因此在各平台上的外观有所不同。

原生弹出菜单就是一例。在 Compose Multiplatform 文本框中选中文本时，菜单中提供的 **Copy**、**Translate** 等默认操作取决于应用所在的平台。

### 滚动物理效果 {id="scroll-physics"}

Android 和 iOS 上的滚动体验符合各自平台的惯例。桌面端目前仅支持使用鼠标滚轮滚动，详见[](#touch-and-mouse-support)。

### 互操作视图 {id="interop-views"}

要将原生视图嵌入通用可组合项中，或将可组合项嵌入原生视图中，请先了解 Compose Multiplatform 在各平台上提供的互操作机制。

有关 iOS 上的互操作，请参阅 [SwiftUI](compose-swiftui-integration.md) 和 [UIKit](compose-uikit-integration.md) 指南。

在桌面端，Compose Multiplatform 支持[](compose-desktop-swing-interoperability.md)。

对于网页应用，Compose Multiplatform 支持[HTML 元素的嵌入](whats-new-compose-190.md#new-api-for-embedding-html-content)以及[WebGL 的互操作性](compose-webgl-interop.md)。

### 返回手势 {id="back-gesture"}

Android 设备默认支持返回手势，所有界面都会以某种方式响应 **Back** 按钮。

iOS 默认不提供返回手势，但鼓励开发者自行实现，以满足用户预期。为与 Android 的行为保持一致，Compose Multiplatform 在 iOS 上默认支持返回手势。

在桌面端，Compose Multiplatform 默认使用 **Esc** 键触发返回操作。

详情请参阅[](compose-navigation.md#back-gesture)部分。

### 文本 {id="text"}

Compose Multiplatform 无法保证各平台渲染的文本在像素级别完全一致。

* 如果不显式指定字体，各系统会使用各自的默认字体。
* 即便使用相同的字体，各平台的字符替换机制也可能造成肉眼可见的差异。

这些差异对用户体验没有明显影响，因为各平台的默认字体符合用户预期。不过，像素差异可能会影响截图测试等操作。

<!-- this should be covered in benchmarking, not as a baseline Compose Multiplatform limitation 
### Initial performance

On iOS, you may notice a delay in the initial performance of individual screens compared to Android.
This can happen because Compose Multiplatform compiles UI shaders on demand.
So, if a particular shader is not cached yet, compiling it may delay rendering of a scene.

This issue affects only the first launch of each screen.
Once all necessary shaders are cached, subsequent launches are not delayed by compilation.
-->

## 开发体验 {id="developer-experience"}

### 预览 {id="previews"}

_预览_ 用于展示标有 `@Preview` 的可组合项的布局。在 IntelliJ IDEA 和 Android Studio 中，你可以在共享界面代码旁查看预览。

要使用预览功能，需要按要求配置项目并显式声明依赖项。有关配置方法，请参阅[](compose-previews.md)。

### 热重载 {id="hot-reload"}

热重载可让应用即时反映代码变更，无需额外操作。在 Compose Multiplatform 中，只有 JVM（桌面端）目标支持热重载。你可以先利用这项功能快速排查问题，再切换到目标平台进一步调试。

详情请参阅[](compose-hot-reload.md)。

## 下一步 {id="what-s-next"}

继续了解 Compose Multiplatform 如何实现以下组件。
  * [资源](compose-multiplatform-resources.md)
  * [](compose-lifecycle.md)
  * [](compose-viewmodel.md)
  * [](compose-navigation-routing.md)
