# 自适应布局

为了在各类设备上提供一致的用户体验，请让应用界面适应不同的屏幕尺寸、屏幕方向和输入方式。

## 设计自适应布局 {id=designing-adaptive-layouts}

设计自适应布局时，请遵循以下主要原则。

* 优先采用列表与详情、信息流、辅助窗格等[标准布局](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts)模式。
* 复用内边距、排版等设计元素的共享样式，保持视觉一致性。遵循各平台的设计指南，同时让不同设备上的导航模式保持一致。
* 将复杂布局拆分为可复用的可组合函数，让布局更灵活、更模块化。
* 根据屏幕密度和方向调整布局。

## 使用窗口尺寸类别 {id=using-window-size-classes}

窗口尺寸类别通过预定义的阈值（也称为断点）对不同的屏幕尺寸进行分类，帮助你设计、开发和测试自适应布局。

窗口尺寸类别按宽度和高度两个维度，分别将应用可用的显示区域分为紧凑、中等和扩展三类。更改布局时，请测试布局在各种窗口尺寸下的行为，尤其要关注各个断点附近的表现。

要使用 `WindowSizeClass`，请在模块的 `build.gradle.kts` 文件中为通用源码集添加 `material3.adaptive` 依赖项。

```kotlin
commonMain.dependencies {
    implementation("org.jetbrains.compose.material3.adaptive:adaptive:%org.jetbrains.compose.material3.adaptive%")
}
```

使用 `WindowSizeClass` API 可以根据可用的显示空间更改应用布局。例如，可以根据窗口高度决定是否显示顶部应用栏。

```kotlin
import androidx.window.core.layout.WindowSizeClass
import androidx.compose.material3.adaptive.currentWindowAdaptiveInfoV2
...

@Composable
fun MyApp(
    windowSizeClass: WindowSizeClass = currentWindowAdaptiveInfoV2().windowSizeClass
) {
    // Determines whether the top app bar should be displayed
    val showTopAppBar = windowSizeClass.isHeightAtLeastBreakpoint(WindowSizeClass.HEIGHT_DP_MEDIUM_LOWER_BOUND)

    // Uses bar visibility to define UI 
    MyScreen(
        showTopAppBar = showTopAppBar,
        /* ... */
    )
}
```

<!--- 等待关于 @Preview 和热重载的页面
## 预览布局 {id=previewing-layouts}

共有三种不同的 @Preview。

* Android Studio 提供的 Android 专属注解，用于 `androidMain`。
* 独立的桌面端注解插件，使用我们自己的实现（仅用于桌面端源码集），搭配 uiTooling 插件。
* 通用注解，Android Studio 也支持，可在通用代码中使用，但仅适用于 Android。
-->

## 下一步 {id=what-s-next}

有关自适应布局的更多信息，请参见 [Jetpack Compose 文档](https://developer.android.com/develop/ui/compose/layouts/adaptive)。
