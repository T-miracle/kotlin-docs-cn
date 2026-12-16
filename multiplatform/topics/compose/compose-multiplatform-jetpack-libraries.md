# 多平台 Jetpack 库的打包方式

Compose Multiplatform 将 Jetpack Compose 和相关 AndroidX 库的功能扩展到 Android 以外的平台。如 [Android 开发者网站](https://developer.android.com/kotlin/multiplatform)所述，Android 团队发布的许多 Jetpack 库（如 `androidx.annotation`）已全面支持多平台，可直接用于 KMP 项目。其他一些库，如 Compose 本身、Navigation、Lifecycle 和 ViewModel，还需要额外支持才能用于通用代码。

JetBrains 的 Compose Multiplatform 团队为这些库构建 Android 以外各平台的制品，并将它们与原有的 Android 制品一起发布到同一个组 ID 下。这样，在通用源码集中添加多平台依赖项后，应用的 Android 发行版会使用 Android 制品，其他目标的发行版则会使用为相应平台构建的制品。

以下是该流程的概要：

![多平台 Jetpack 库的打包与依赖解析流程](androidx-cmp-artifacts.svg)

例如，图中的“适用于 iOS 的 Navigation 制品”指以下多平台制品的集合。
* `org.jetbrains.androidx.navigation.navigation-compose-uikitarm64`
* `org.jetbrains.androidx.navigation.navigation-compose-uikitsimarm64`
* `org.jetbrains.androidx.navigation.navigation-common-iosarm64`
* `org.jetbrains.androidx.navigation.navigation-runtime-iossimulatorarm64`
* 其他相关制品。

这些制品与其他平台的制品以及对原始 Android 库（`androidx.navigation.navigation-compose`）的引用会一起发布。只需声明统一的 `org.jetbrains.androidx.navigation.navigation-compose` 依赖项即可使用它们。Compose Multiplatform Gradle 插件负责将平台专属制品映射到相应的发行版。

因此，添加此依赖项的 Kotlin Multiplatform 项目在构建 Android 应用时使用原始 Android Navigation 库，构建 iOS 应用时则使用 JetBrains 构建的对应 iOS 库。

## 适用于多平台项目的 Compose 包 {id="compose-packages-available-for-multiplatform-projects"}

在 Compose 基础库中，核心库 `androidx.compose.runtime` 已全面支持多平台。[先前使用的](whats-new-compose-190.md#multiplatform-targets-in-androidx-compose-runtime-runtime) `org.jetbrains.compose.runtime` 制品现在是它的别名。此外，Compose Multiplatform 还提供以下实现。
   * `androidx.compose.ui` 和 `androidx.compose.foundation` 的多平台版本在 Compose Multiplatform 项目中分别以 `org.jetbrains.compose.ui` 和 `org.jetbrains.compose.foundation` 的形式提供。
   * `androidx.compose.material3` 和 `androidx.compose.material` 的多平台版本采用相同的打包方式，分别为 `org.jetbrains.compose.material3` 和 `org.jetbrains.compose.material`。Material 3 库的版本独立于 Compose Multiplatform 的版本，因此可以直接指定依赖项来代替 `material3` 别名，例如使用 EAP 版本。
   * Material 3 自适应库以独立制品（`org.jetbrains.compose.material3.adaptive:adaptive*`）的形式提供。

## 额外的多平台库 {id="additional-multiplatform-libraries"}

构建 Compose 应用所需的一些功能超出了 AndroidX 的范围，因此 JetBrains 将这些功能实现为多平台库，并将其随 Compose Multiplatform 一起提供，例如：

* Compose Multiplatform Gradle 插件，其功能包括：
    * 提供了一种用于配置 Compose Multiplatform 项目的 Gradle DSL。
    * 帮助为桌面和 Web 目标创建发行包。
    * 配合多平台资源库，让各目标都能正确访问资源。
* `org.jetbrains.compose.components.resources` 提供[多平台资源](compose-multiplatform-resources.md)支持。
* `org.jetbrains.compose.components.uiToolingPreview` 支持在 IntelliJ IDEA 和 Android Studio 中预览通用代码构建的 Compose 界面。
* `org.jetbrains.compose.components.animatedimage` 支持显示动画图片。
* `org.jetbrains.compose.components.splitpane` 实现了类似 Swing 的 [JSplitPane](https://docs.oracle.com/javase/8/docs/api/javax/swing/JSplitPane.html) 的功能。


