[//]: # (title: Compose Multiplatform 1.11.1 新特性)

本次发布的主要亮点包括：

* [原生文本输入](#native-text-input)
* [Compose 界面测试 API v2](#compose-ui-tests-v2)
* [Web 目标的滚动行为与原生界面保持一致](#scroll-on-web-targets-brought-in-line-with-native-ui)

你可以在 [GitHub](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.11.0) 上查看此版本的完整变更列表。有关各组件的版本，请参阅[依赖项](#dependencies)一节。

## 破坏性变更与弃用项 {id="breaking-changes-and-deprecations"}

### 非 Android 目标的着色器包装类 {id="shader-wrapper-for-non-android-targets"}

在非 Android 目标上，`Shader` 类型原本是 `org.jetbrains.skia.Shader` 的 `actual typealias`，现在改成了 Compose 专用的包装类。这样，通用 API 就不再直接依赖 Skia/Skiko。

迁移步骤：

* 要在 Compose API 中使用 Skia/Skiko 着色器，需要使用 `SkShader.asComposeShader()` 将其进行包装。
* 要从 Compose 的 `Shader` 访问底层 Skia 类型，请使用 `Shader.skiaShader` 扩展属性。
* 如果使用了依赖 `Shader` API 的第三方库，请将它们升级到兼容新 API 的版本。

### 提高最低 Kotlin 版本要求 {id="minimum-kotlin-version-increased"}

如果项目包含原生目标或 Web 目标，则需要将 Kotlin 升级到 2.3.10 才能使用最新功能。

### 调整 iOS 目标支持 {id="changes-to-ios-target-support"}

Compose Multiplatform 不再支持 Apple x86_64 目标平台，因为这些目标平台在 Kotlin 中已被弃用。因此，`iosX64` 和 `macosX64` 目标平台已从所有模块中完全移除。

我们还将支持的最低 iOS 版本从 13.0 提高到了 14.0。

### 弃用项 {id="deprecations"}

* 在 Compose Multiplatform 1.9.0 中，我们[引入了 `WebElementView`](https://kotlinlang.org/docs/multiplatform/whats-new-compose-190.html#new-api-for-embedding-html-content) 可组合函数，让你可以在 Web 应用中无缝集成 HTML 元素。为了更清楚地表明该组件专用于 HTML，我们将其改名为 `HtmlElementView`。现已弃用 `WebElementView`，请改用 `HtmlElementView`。
* `Key.Home` 已被弃用，因为它的映射方式存在错误。请使用 `Key.MoveHome` 进行键盘导航，或使用 `Key.SystemHome` 执行系统级别的操作。

## 跨平台更新 {id="across-platforms"}

### Compose 界面测试 API v2 {id="compose-ui-tests-v2"}

Compose Multiplatform 为非 Android 目标添加了对 [`ComposeUiTest` API v2](https://developer.android.com/develop/ui/compose/testing/migrate-v2) 的支持。新 API 的默认测试调度器从 `UnconfinedTestDispatcher` 改为 `StandardTestDispatcher`，确保协程按事件队列顺序执行，从而提高测试可靠性，让结果更贴近生产环境中的实际行为。

在 Compose UI 测试 v2 中，我们也增加了对 `effectContext` 参数的支持。这个参数允许你在运行 Compose 组件时指定一个自定义的协程上下文。

原先的 `runComposeUiTest`、`runSkikoComposeUiTest` 和 `runDesktopComposeUiTest` 等测试 API 已弃用，请改用相应的 v2 版本。

### Skia 更新至里程碑版本 144 {id="skia-updated-to-milestone-144"}

Compose Multiplatform 通过 Skiko 使用的 Skia 版本已更新至 Milestone 144 版本。

此前使用的是 Milestone 138。两个版本之间的变更见[发布说明](https://skia.googlesource.com/skia/+/refs/heads/chrome/m144/RELEASE_NOTES.md)。

## iOS {id="ios"}

### 原生文本输入 {id="native-text-input"}
<primary-label ref="Experimental"/>

Compose Multiplatform 引入了新的文本输入实现，通过原生 iOS `UIView` 和 `UITextInput`、`UIKeyInput` 协议管理输入。这让你能够使用原生 iOS 文本编辑功能，包括精确移动插入点、使用原生手势和选取文本，以及通过系统上下文菜单执行 `Autofill`、`Translate` 和 `Search` 等操作。新实现保留了 iOS 原生界面的外观与交互方式，同时也更容易适应 Apple 未来的更新。

原有的 Compose Multiplatform 文本输入方式适合需要跨平台一致性的应用，而原生方式更注重为 iOS 用户提供符合平台习惯的体验。

要启用这种新的文本输入方式，需要在 iOS 源码集中使用 `usingNativeTextInput` 选项：

```kotlin
@ExperimentalComposeUiApi
BasicTextField(
    value = state,
    keyboardOptions = KeyboardOptions(
        platformImeOptions = PlatformImeOptions {
            usingNativeTextInput(true)
        }
    )
)
```

原生文本输入支持 `BasicTextField(TextFieldValue)` 和 `BasicTextField(TextFieldState)` 两种 API，也兼容通过 `isNewContextMenuEnabled` 标志启用的新上下文菜单 API。

### 默认启用并发渲染 {id="concurrent-rendering-enabled-by-default"}

在 Compose Multiplatform 1.8.0 中，我们[引入了一个选项](whats-new-compose-180.md#opt-in-concurrent-rendering)，允许将渲染任务转移到专用渲染线程中执行。

从 Compose Multiplatform 1.11.0 开始，并发渲染默认启用。

## Web {id="web"}

### Web 目标的滚动行为与原生界面保持一致 {id="scroll-on-web-targets-brought-in-line-with-native-ui"}

此前，Compose Multiplatform 在 Web 上的滚动性能一直不及原生界面。1.11.0 大幅改进了触摸事件的处理方式，让 Compose Web 应用的滚动体验与其他目标平台保持一致。你可以在最新版 [KotlinConf Web 应用](https://jetbrains.github.io/kotlinconf-app/)中体验这些改进。

我们还[优化了 Coil 在 Web 上的图片解码性能](https://github.com/coil-kt/coil/pull/3305)。如果你使用 Coil，建议升级到 3.4.0 以获得最佳体验。

有关修复细节、改进说明和演示，请参阅问题报告 [CMP-9727](https://youtrack.jetbrains.com/issue/CMP-9727)。

## 依赖项 {id="dependencies"}

| 库 | Maven 坐标 | 所基于的 Jetpack 版本 |
|--------------------|------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Runtime            | `org.jetbrains.compose.runtime:runtime*:1.11.1`                        | [Runtime 1.11.2](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.11.2)                                     |
| UI                 | `org.jetbrains.compose.ui:ui*:1.11.1`                                  | [UI 1.11.2](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.11.2)                                               |
| Foundation         | `org.jetbrains.compose.foundation:foundation*:1.11.1`                  | [Foundation 1.11.2](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.11.2)                               |
| Material           | `org.jetbrains.compose.material:material*:1.11.1`                      | [Material 1.11.2](https://developer.android.com/jetpack/androidx/releases/compose-material#1.11.2)                                   |
| Material3          | `org.jetbrains.compose.material3:material3*:1.11.0-alpha07`            | [Material3 1.5.0-alpha17](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.5.0-alpha17)                   |
| Material3 Adaptive | `org.jetbrains.compose.material3.adaptive:adaptive*:1.3.0-alpha07`     | [Material3 Adaptive 1.3.0-alpha10](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive#1.3.0-alpha10) |
| Lifecycle          | `org.jetbrains.androidx.lifecycle:lifecycle-*:2.11.0-beta01`           | [Lifecycle 2.11.0-beta01](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.11.0-beta01)                           |
| Navigation         | `org.jetbrains.androidx.navigation:navigation-*:2.9.2`                 | [Navigation 2.9.7](https://developer.android.com/jetpack/androidx/releases/navigation#2.9.7)                                         |
| Navigation3        | `org.jetbrains.androidx.navigation3:navigation3-*:1.1.2`               | [Navigation3 1.1.2](https://developer.android.com/jetpack/androidx/releases/navigation3#1.1.2)                                       |
| Navigation Event   | `org.jetbrains.androidx.navigationevent:navigationevent-compose:1.1.1` | [Navigation Event 1.1.1](https://developer.android.com/jetpack/androidx/releases/navigationevent#1.1.1)                              |
| SavedState         | `org.jetbrains.androidx.savedstate:savedstate*:1.4.0`                  | [SavedState 1.4.0](https://developer.android.com/jetpack/androidx/releases/savedstate#1.4.0)                                         |
| WindowManager Core | `org.jetbrains.androidx.window:window-core:1.5.1`                      | [WindowManager 1.5.1](https://developer.android.com/jetpack/androidx/releases/window#1.5.1)                                          |