[//]: # (title: Android 专属组件)

Compose Multiplatform 基于 [Jetpack Compose](https://developer.android.com/jetpack/compose) 构建。它的大部分功能适用于所有平台，但有些 API 和库只能在 Android 目标中使用，原因是它们专为 Android 设计，或者尚未移植到其他平台。本页汇总了 Compose Multiplatform API 中的这部分内容。

> 在 [Jetpack Compose 文档](https://developer.android.com/jetpack/compose/documentation)或社区文章中，你有时会看到只能在 Android 目标中使用的 API。如果尝试在 `commonMain` 代码中使用，IDE 会提示该 API 不可用。
>
{style="note"}

## Android 专属 API {id=android-only-api}

其他平台不需要 Android 中的某些概念，因此这些平台不提供相应的 Android 专属 API。这些 API 通常会使用 `android.*` 包中的类，或配置 Android 特有的行为。以下是一些示例。

* [`android.content.Context`](https://developer.android.com/reference/android/content/Context) 类
* [`LocalContext`](https://developer.android.com/reference/kotlin/androidx/compose/ui/platform/package-summary#LocalContext()) 和 [`LocalConfiguration`](https://developer.android.com/reference/kotlin/androidx/compose/ui/platform/package-summary#LocalConfiguration()) 变量
* [`android.graphics.BitmapFactory`](https://developer.android.com/reference/android/graphics/BitmapFactory) 和 [`android.graphics.Bitmap`](https://developer.android.com/reference/android/graphics/Bitmap) 类
* [`ImageBitmap.asAndroidBitmap()`](https://developer.android.com/reference/kotlin/androidx/compose/ui/graphics/ImageBitmap#(androidx.compose.ui.graphics.ImageBitmap).asAndroidBitmap()) 函数
* [`android.app.Activity`](https://developer.android.com/reference/android/app/Activity) 类
* [`android.app.Activity.setContent()`](https://developer.android.com/reference/kotlin/androidx/activity/ComponentActivity#(androidx.activity.ComponentActivity).setContent(androidx.compose.runtime.CompositionContext,kotlin.Function0)) 函数
* [`ComposeView`](https://developer.android.com/reference/kotlin/androidx/compose/ui/platform/ComposeView) 类
* [`LocalView`](https://developer.android.com/reference/kotlin/androidx/compose/ui/platform/package-summary#LocalView()) 变量
* [`Modifier.pointerInteropFilter()`](https://github.com/androidx/androidx/blob/41cb7d5c422180edd89efde4076f9dc724d3a313/compose/ui/ui/src/androidMain/kotlin/androidx/compose/ui/input/pointer/PointerInteropFilter.android.kt) 函数
* [Hilt](https://developer.android.com/jetpack/compose/libraries#hilt) 依赖注入库

通常没有充分理由将这类 API 抽象为通用 API，因此最好只在 `androidMain` 中使用。

## 签名中包含 Android 类的 API {id=api-with-android-classes-in-their-signatures}

Compose Multiplatform 的部分 API 在签名中使用了 `android.*`、`androidx.*`（不包括 `androidx.compose.*`）中的类，但其行为也适用于其他平台。

* [资源管理](https://developer.android.com/jetpack/compose/resources)所用的 `stringResource`、`animatedVectorResource`、`Font` 和 `*.R` 类。详情请参见[图片和资源](compose-multiplatform-resources.md)。
* [导航](https://developer.android.com/jetpack/compose/navigation)。详情请参见[导航和路由](compose-navigation-routing.md)。
* [`ViewModel`](https://developer.android.com/jetpack/compose/libraries#viewmodel) 类。详情请参见[多平台 ViewModel](compose-viewmodel.md)。
* [Paging](https://developer.android.com/jetpack/compose/libraries#paging) 库。
* [`ConstraintLayout`](https://developer.android.com/reference/androidx/constraintlayout/widget/ConstraintLayout) 布局。
* [地图](https://developer.android.com/jetpack/compose/libraries#maps)库。
* [预览](https://developer.android.com/reference/kotlin/androidx/compose/ui/tooling/preview/package-summary)工具和用于预览[桌面端](https://plugins.jetbrains.com/plugin/16541-compose-multiplatform-ide-support)应用的插件。
* [`WebView`](https://developer.android.com/reference/android/webkit/WebView) 类。
* 其他尚未移植到 Compose Multiplatform 的 Jetpack Compose 库。

这些 API 将来是否会移植到 `commonMain`，取决于实现复杂度和实际需求。

应用开发中常用的权限、设备（蓝牙、GPS、相机）和 I/O（网络、文件、数据库）等 API 不在 Compose Multiplatform 的范围内。
<!-- To find alternative solutions, see [Search for Multiplatform libraries](search-libs.md). -->

## 签名中不包含 Android 类的 API {id=api-without-android-classes-in-their-signatures}

某些 API 即使在签名中不包含 `android.*` 或 `androidx.*` 中的类，功能也适用于其他平台，仍可能只有 Android 目标可用。通常是因为底层实现依赖大量平台特性，为其他平台编写相应的实现需要时间。

通常，这类 API 会先在面向 Android 目标的 Jetpack Compose 中推出，随后移植到 Compose Multiplatform。

在 Compose Multiplatform %org.jetbrains.compose% 中，以下 API **无法**在 `commonMain` 中使用。

* [`Modifier.imeNestedScroll()`](https://github.com/androidx/androidx/blob/0e8dd4edd03f6e802303e5325ad11e89292c26c3/compose/foundation/foundation-layout/src/androidMain/kotlin/androidx/compose/foundation/layout/WindowInsetsConnection.android.kt) 函数
* [`Modifier.systemGestureExclusion()`](https://github.com/androidx/androidx/blob/0e8dd4edd03f6e802303e5325ad11e89292c26c3/compose/foundation/foundation/src/androidMain/kotlin/androidx/compose/foundation/SystemGestureExclusion.kt) 函数
* [`Modifier.magnifier()`](https://github.com/androidx/androidx/blob/41cb7d5c422180edd89efde4076f9dc724d3a313/compose/foundation/foundation/src/androidMain/kotlin/androidx/compose/foundation/Magnifier.kt) 函数
* [`LocalOverscrollConfiguration`](https://github.com/androidx/androidx/blob/41cb7d5c422180edd89efde4076f9dc724d3a313/compose/foundation/foundation/src/androidMain/kotlin/androidx/compose/foundation/OverscrollConfiguration.kt) 变量
* [`AnimatedImageVector.animatedVectorResource` API](https://developer.android.com/jetpack/compose/resources#animated-vector-drawables)
* [material3-adaptive](https://developer.android.com/jetpack/androidx/releases/compose-material3-adaptive) 库
* [material3-window-size-class](https://developer.android.com/reference/kotlin/androidx/compose/material3/windowsizeclass/package-summary) 库

## 请求移植 Android API {id=request-to-port-android-api}

对于每个可以从 Android 移植的 API，Compose Multiplatform 的 YouTrack 中都有一个[待处理的问题](https://youtrack.jetbrains.com/issues/CMP)。如果你发现某个 Android API 可以移植为通用 API，但还没有对应的问题，请[创建一个](https://youtrack.jetbrains.com/newIssue?project=CMP)。
