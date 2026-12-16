[//]: # (title: Compose Multiplatform 与 Jetpack Compose 的关系)

<web-summary>了解 Compose Multiplatform 和 Jetpack Compose 这两个界面工具包的关系及其协作方式。</web-summary>

![JetBrains 开发的 Compose Multiplatform，以及 Google 开发的 Jetpack Compose](compose-multiplatform-and-jetpack-compose.png){width=730}

<tldr>
本文介绍 Compose Multiplatform 和 Jetpack Compose 如何协作、各目标平台如何解析库依赖，以及如何为多平台项目创建或改造界面库。
</tldr>

Compose Multiplatform 是 JetBrains 开发的跨平台界面工具包。它扩展了 Google 的 [Jetpack Compose](https://developer.android.com/jetpack/compose) 工具包，在原有的 Android 支持之外增加了对其他目标平台的支持。

借助 Compose Multiplatform，可以在[通用 Kotlin 代码](multiplatform-discover-project.md#common-code)中调用 Compose API，编写能在 Android、iOS、桌面和 Web 上运行的共享界面代码。

|                  | **Compose Multiplatform**  | **Jetpack Compose** |
|------------------|----------------------------|---------------------|
| **平台** | Android、iOS、桌面、Web | Android |
| **支持方** | JetBrains                  | Google              |

## Jetpack Compose 与可组合函数 {id="jetpack-compose-and-composables"}

Jetpack Compose 是用于构建 Android 原生界面的声明式工具包。它的基础是标有 `@Composable` 注解的可组合函数。这些函数定义界面的各个部分，并在底层数据变化时自动更新。可以组合这些函数来构建布局、处理用户输入、管理状态和添加动画。Jetpack Compose 还提供 `Text`、`Button`、`Row` 和 `Column` 等常用界面组件，支持通过修饰符自定义这些组件。

Compose Multiplatform 遵循相同的原理。它与 Jetpack Compose 共享 Compose 编译器和运行时，提供相同的 API，包括 `@Composable` 函数、`remember` 等状态管理工具、布局组件、修饰符和动画支持。因此，可以直接运用已有的 Jetpack Compose 开发经验，为 Android、iOS、桌面和 Web 构建跨平台界面。

## Compose Multiplatform 与 Jetpack Compose 的功能 {id="compose-multiplatform-and-jetpack-compose-features"}

> 几乎所有 Jetpack Compose 学习资料，包括 [Google 官方文档](https://developer.android.com/jetpack/compose/documentation)，都能帮助你理解这两个界面框架的基本原理。
> 
{style="tip"}

使用 Compose Multiplatform 时，还需要留意各平台特有的功能和限制。

* [Android 专属组件](compose-android-only-components.md)列出了与 Android 平台紧密耦合、无法在 Compose Multiplatform 通用代码中使用的 API。
* 一些平台专属 API 只能在对应平台上使用，例如桌面端的窗口管理 API 和 iOS 上的 UIKit 互操作 API。

以下是常用组件及 API 的可用性概览：

|                                                                                                                     | **Compose Multiplatform**                                                                                 | **Jetpack Compose**                                                                                    |
|---------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| [Compose Animation](https://developer.android.com/jetpack/androidx/releases/compose-animation) | 支持 | 支持 |
| [Compose Compiler](https://developer.android.com/jetpack/androidx/releases/compose-compiler) | 支持 | 支持 |
| [Compose Foundation](https://developer.android.com/jetpack/androidx/releases/compose-foundation) | 支持 | 支持 |
| [Compose Material](https://developer.android.com/jetpack/androidx/releases/compose-material) | 支持 | 支持 |
| [Compose Material 3](https://developer.android.com/jetpack/androidx/releases/compose-material30) | 支持 | 支持 |
| [Compose Runtime](https://developer.android.com/jetpack/androidx/releases/compose-runtime) | 支持，但不包括 `androidx.compose.runtime.rxjava2` 和 `androidx.compose.runtime.rxjava3` | 支持 |
| [Compose UI](https://developer.android.com/jetpack/androidx/releases/compose-ui) | 支持 | 支持 |
| [Jetpack Lifecycle](https://developer.android.com/jetpack/androidx/releases/lifecycle) | [支持](compose-lifecycle.md) | 支持 |
| [Jetpack ViewModel](https://developer.android.com/topic/libraries/architecture/viewmodel) | [支持](compose-viewmodel.md) | 支持 |
| [Jetpack Navigation Compose](https://developer.android.com/jetpack/androidx/releases/navigation) | [支持](compose-navigation-routing.md) | 支持 |
| 资源 | 通过 `Res` 类访问 [Compose Multiplatform 资源库](compose-multiplatform-resources.md) | 通过 `R` 类访问 [Android 资源系统](https://developer.android.com/jetpack/compose/resources) |
| [Maps Compose](https://developers.google.com/maps/documentation/android-sdk/maps-compose) | 不支持 | 支持 |
| 用于界面组件、导航和架构等的[第三方库](#libraries-for-compose-multiplatform) | [Compose Multiplatform 库](https://github.com/terrakok/kmp-awesome?tab=readme-ov-file#-compose-ui) | Jetpack Compose 和 Compose Multiplatform 库 |

## 技术细节 {id="technical-details"}

Compose Multiplatform 基于 Google 发布的代码和版本构建。Google 主要负责 Android 平台上的 Jetpack Compose，同时也与 JetBrains 密切合作，推动 Compose Multiplatform 的发展。

Jetpack 包含 Google 为 Android 平台开发的 Foundation 和 Material 等库。为了让通用代码能够使用[这些库的 API](https://github.com/JetBrains/compose-multiplatform-core)，JetBrains 维护了相应的多平台版本，并为 Android 以外的目标构建这些库。

> 有关发布周期的更多信息，请参见[兼容性与版本](compose-compatibility-and-versioning.md#jetpack-compose-and-compose-multiplatform-release-cycles)。
> 
{style="tip"}

为 Android 构建 Compose Multiplatform 应用时，项目使用 Google 发布的 Jetpack Compose 制品。例如，添加 `compose.material3` 依赖项后，Android 目标会使用 `androidx.compose.material3:material3`，其他目标则使用 `org.jetbrains.compose.material3:material3`。Gradle 会根据多平台制品中的模块元数据自动选择合适的制品。

## Compose Multiplatform 相关库 {id="libraries-for-compose-multiplatform"}

使用 Compose Multiplatform，可以将调用 Compose API 的库发布为 [Kotlin Multiplatform 库](multiplatform-publish-lib-setup.md)，供面向不同平台的 Kotlin 代码使用。

如果正在使用 Compose API 开发新库，可以考虑直接用 Compose Multiplatform 构建跨平台库。如果已有面向 Android 的 Jetpack Compose 库，也可以将其改造为跨平台库。生态系统中已有许多 [Compose Multiplatform 库](https://github.com/terrakok/kmp-awesome#-compose-ui)可供参考。

通过 Compose Multiplatform 发布的库也能直接用于仅使用 Jetpack Compose 的应用。这些应用只需使用库的 Android 制品即可。

## 下一步 {id="what-s-next"}

继续了解 Compose Multiplatform 如何实现以下组件。
  * [](compose-lifecycle.md)
  * [资源](compose-multiplatform-resources.md)
  * [](compose-viewmodel.md)
  * [](compose-navigation-routing.md)
