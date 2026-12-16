[//]: # (title: 预览 Compose 界面)

创建_预览_可组合项后，你可以直接在 IntelliJ IDEA 或 Android Studio 中查看界面的渲染效果，无需运行模拟器。借助这项 [Jetpack Compose 核心功能](https://developer.android.com/develop/ui/compose/tooling/previews)，你可以使用测试数据查看组件在不同配置下的显示效果。还可以通过 [Compose 热重载](compose-hot-reload.md)，在桌面 JVM 目标上运行的应用中即时查看代码更改的效果。

> 要在 Kotlin Multiplatform 项目的通用代码中启用 Compose 预览，需要配置 Android 目标，因为预览功能依赖 Android 库。
> 
{style="note"}

Compose Multiplatform 最初通过自定义库提供了功能有限的 `@Preview` 注解。由于原生 AndroidX 注解现已全面支持多平台，从 Compose Multiplatform 1.10.0 起，旧实现已弃用。

本页介绍以下内容。

* [如何在不同项目配置中为通用代码启用预览功能](#preview-setup)
* [如何使用预览并通过额外参数自定义预览](#use-previews)
* [Compose Multiplatform、AGP 和预览注解支持哪些组合](#supported-configurations)

## 预览设置 {id="preview-setup"}

如果要创建**新项目**，可以使用 IDE 中预先配置好预览功能的向导。

首先安装适用于 IntelliJ IDEA 和 Android Studio 的 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)。新项目中的 `App` 函数已标有 `@Preview` 注解，可直接预览。

![在集成开发环境中预览可组合项](compose-preview-split.png){width=700 style="block"}

要在**现有项目**中启用预览，请在项目的 `build.gradle.kts` 文件中添加以下依赖项。

1. 为 `commonMain` 源码集添加注解依赖项。根据 Compose Multiplatform 版本选择新注解或旧注解。
2. 将工具依赖项添加到类路径。具体声明方式取决于 Android 目标配置。

注解依赖项应指向一种 `@Preview` 实现，例如：

```kotlin
kotlin {
    sourceSets {
        commonMain.dependencies {
            // The new annotation, available in CMP 1.10.0 and later
            implementation("org.jetbrains.compose.ui:ui-tooling-preview:1.10.0")
            // To import the new annotation:
            // import androidx.compose.ui.tooling.preview.Preview

            // The old annotation, deprecated in CMP 1.10.0
            implementation("org.jetbrains.compose.components:components-ui-tooling-preview:1.10.0")
            // To import the old annotation:
            // import org.jetbrains.compose.ui.tooling.preview.Preview
        }
    }
}
```

根据 [Android 目标配置](#android-target-configurations)，在通用代码模块的 `build.gradle.kts` 文件中，选择以下一种方式在顶层 `dependencies {}` 块中声明工具依赖项。

* 如果使用 `com.android.application` 或 `com.android.library` 插件，请按如下方式声明：

    ```kotlin
    dependencies {
        debugImplementation("org.jetbrains.compose.ui:ui-tooling:1.10.0")
    }
    ```
* 如果使用 `com.android.kotlin.multiplatform.library` 插件，请按如下方式声明：

    ```kotlin
    dependencies {
        androidRuntimeClasspath("org.jetbrains.compose.ui:ui-tooling:1.10.0")
    }
    ```

## 使用预览功能 {id="use-previews"}

Compose Multiplatform 支持 Android 工具提供的全部预览功能。你可以启用交互式预览、复制预览图像，或使用不同参数预览同一个 `@Preview` 可组合项的多个版本。详情请参阅 [Android 预览指南](https://developer.android.com/develop/ui/compose/tooling/previews)。

<video src="compose_preview_interactive_mode.mp4" alt="交互模式" width="350" preview-src="compose_preview_interactive_mode.png"/>

通过配置额外的参数，你可以控制 `@Composable` 函数在设计时预览中的显示方式。Compose Multiplatform 为 `@Preview` 注解提供了以下参数选项：

* `name`：预览内容的显示名称。
* `group`：预览组的名称，便于将相关预览分组并选择要显示的组。
* `widthDp`：最大宽度，单位为[dp](https://developer.android.com/reference/kotlin/androidx/compose/ui/unit/Dp)。
* `heightDp`：以 dp 为单位表示的最大高度。
* `locale`：当前应用所使用的区域设置。
* `showBackground`：是否在预览中使用默认背景色。
* `backgroundColor`：预览的背景色，以 32 位 ARGB 整数表示。

## 支持的配置 {id="supported-configurations"}

根据依赖项版本和项目配置，你可以采用以下组合启用 Compose 预览。

* Compose Multiplatform 1.9、旧版 `@Preview` 注解和 `androidTarget {}` 配置块。
* Compose Multiplatform 1.10、旧版 `@Preview` 注解和 `androidTarget {}` 配置块。
* Compose Multiplatform 1.10、新版 `@Preview` 注解和 `androidTarget {}` 配置块。
* Compose Multiplatform 1.10、新版 `@Preview` 注解和 AGP 9.0 的 `androidLibrary {}` 配置块。有关如何升级 KMP 应用，请参阅 [AGP 9.0 升级指南](multiplatform-project-agp-9-migration.md)。

> IntelliJ IDEA 预计将于 2026 年第一季度支持 AGP 9.0。
>
{style="note"}

### 可用的注解 {id="available-annotations"}

在 Compose Multiplatform 中，共有两种 `@Preview` 注解可供使用：

* `androidx.compose.ui.tooling.preview.Preview`
  * 这是 Android Jetpack 原有的注解，从 Compose Multiplatform 1.10 起支持多平台。在通用代码中也可使用 Android 声明中的全部参数。
  * 所需的运行时依赖项是 `org.jetbrains.compose.ui:ui-tooling-preview`。
  * 建议今后使用此注解。
* `org.jetbrains.compose.ui.tooling.preview.Preview`
  * 这是该注解最早的多平台实现，旨在提供与纯 Android 开发类似的体验。它支持的参数较少，但具备基本的预览功能。
  * 所需的运行时依赖项是 `org.jetbrains.compose.components:components-ui-tooling-preview`。
  * 从 Compose Multiplatform 1.10 起，此注解已弃用。

要在共享代码中使用其中一种注解，请[按上述步骤](#preview-setup)为 `commonMain` 源码集添加相应的运行时依赖项。

### Android 目标配置 {id="android-target-configurations"}

如果你的项目使用了 Android Gradle 插件 8.x，那么 Kotlin Multiplatform 相关部分应该使用 `com.android.application` 插件来构建 Android 应用，或者使用 `com.android.library` 插件来构建 Android 库。相应的配置信息应放在 `build.gradle.kts` 文件中的 `androidTarget {}` 块内。

Android Gradle 插件 9.0 提供了新的 [KMP Android 库插件](https://developer.android.com/kotlin/multiplatform/plugin)（`com.android.kotlin.multiplatform.library`），使用 `androidLibrary {}` 块配置 Android 目标。此插件也可与 AGP 8.x 搭配使用，但这种组合存在已知问题，不建议使用。

> 最新稳定版 Android Studio 支持 AGP 9.0。IntelliJ IDEA 尚不支持，预计将于 2026 年第一季度提供支持。
>
{style="note"}

有关升级到 AGP 9.0 的详细信息，请参阅[我们的迁移指南页面](multiplatform-project-agp-9-migration.md)。
