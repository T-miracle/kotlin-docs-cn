[//]: # (title: Kotlin Multiplatform 兼容性指南)

<show-structure depth="1"/>

本指南汇总了使用 Kotlin Multiplatform 开发项目时可能遇到的[不兼容变更](https://kotlinlang.org/docs/kotlin-evolution-principles.html#incompatible-changes)。

> 有关 Compose Multiplatform 的更多信息，请参阅 [Compose Multiplatform 新特性](https://kotlinlang.org/docs/multiplatform/whats-new-compose.html)和 [Kotlin 与 Jetpack 的兼容性](compose-compatibility-and-versioning.md)。
> 
{style="note"}

当前的 Kotlin 稳定版是 %kotlinVersion%。你需要关注哪些特性的弃用周期，取决于项目使用的 Kotlin 版本。例如：

* 从 Kotlin 1.7.0 升级到 Kotlin 1.9.0 时，请查看 [Kotlin 1.9.0](#kotlin-1-9-0-1-9-25) 和 [Kotlin 1.7.0–1.8.22](#kotlin-1-7-0-1-8-22) 中的不兼容变更。
* 从 Kotlin 1.9.0 升级到 Kotlin 2.0.0 时，请查看 [Kotlin 2.0.0](#kotlin-2-0-0-and-later) 和 [Kotlin 1.9.0–1.9.25](#kotlin-1-9-0-1-9-25) 中的不兼容变更。

## 版本兼容性 {id="version-compatibility"}

配置项目时，请检查 Kotlin Multiplatform Gradle 插件版本与 Gradle、Xcode 和 Android Gradle 插件版本的兼容性。Kotlin Multiplatform Gradle 插件的版本应与项目使用的 Kotlin 版本一致。

| Kotlin Multiplatform 插件的版本 | Gradle                                | Android Gradle 插件                               | Xcode   |
|-------------------------------------|---------------------------------------|-----------------------------------------------------|---------|
| 2.5.0 | %minGradleVersion%–%maxGradleVersion% | %minAndroidGradleVersion%–%maxAndroidGradleVersion% | %xcode% |
| 2.4.20–2.4.21                       | 7.6.3–9.7.0                           | 8.5.2–9.3.1                                         | 26.4    |
| 2.4.0–2.4.10                        | 7.6.3–9.5.0                           | 8.5.2–9.1.0                                         | 26.4    |
| 2.3.20–2.3.21                       | 7.6.3–9.3.0                           | 8.2.2–9.0.0                                         | 26.0    |
| 2.3.10                              | 7.6.3–9.0.0                           | 8.2.2–9.0.0                                         | 26.0    |
| 2.3.0                               | 7.6.3–9.0.0                           | 8.2.2–8.13.0                                        | 26.0    |
| 2.2.21                              | 7.6.3–8.14                            | 7.3.1–8.11.1                                        | 26.0    |
| 2.2.20                              | 7.6.3–8.14                            | 7.3.1–8.11.1                                        | 16.4    |
| 2.2.0–2.2.10                        | 7.6.3–8.14                            | 7.3.1–8.10.0                                        | 16.3    |
| 2.1.21                              | 7.6.3–8.12.1                          | 7.3.1–8.7.2                                         | 16.3    |
| 2.1.20                              | 7.6.3–8.11                            | 7.4.2–8.7.2                                         | 16.0    |
| 2.1.0–2.1.10                        | 7.6.3–8.10*                           | 7.4.2–8.7.2                                         | 16.0    |
| 2.0.21                              | 7.5–8.8*                              | 7.4.2–8.5                                           | 16.0    |
| 2.0.20                              | 7.5–8.8*                              | 7.4.2–8.5                                           | 15.3    |
| 2.0.0                               | 7.5–8.5                               | 7.4.2–8.3                                           | 15.3    |
| 1.9.20                              | 7.5–8.1.1                             | 7.4.2–8.2                                           | 15.0    |

> *Kotlin 2.0.20–2.0.21 和 Kotlin 2.1.0–2.1.10 完全兼容 Gradle 8.6 及更低版本。它们也支持 Gradle 8.7–8.10，只有一个例外：使用 Kotlin Multiplatform Gradle 插件时，如果在多平台项目的 JVM 目标中调用 `withJava()` 函数，可能会看到弃用警告。详情请参阅[默认创建的 Java 源码集](#java-source-sets-created-by-default)。*
>
{style="warning"}

## Kotlin 2.0.0 及更高版本 {id="kotlin-2-0-0-and-later"}

本节介绍在 Kotlin 2.0.0–%kotlinVersion% 期间结束弃用周期并生效的不兼容变更。

<anchor name="rename-of-android-target-to-androidtarget"/>

<anchor name="android-target-rename"/>
### 为 Android 目标迁移到 Google 的插件 {id="migrate-to-google-s-plugin-for-android-targets"}

**发生了什么变化？**

在 Kotlin 2.3.0 之前，我们通过 `com.android.application` 和 `com.android.library` 插件支持 Android 目标。这是在 Google 的 Android 团队推出 Kotlin Multiplatform 专用插件之前采用的临时方案。

最初，我们使用 `android` 块，后来改用 `androidTarget` 块，以便将 `android` 这个名称留给新插件。

现在，Android 团队已提供 [`com.android.kotlin.multiplatform.library` 插件](https://developer.android.com/kotlin/multiplatform/plugin)，你可以在此插件中重新使用 `android` 块。

Kotlin 2.3.0 开始在 Kotlin Multiplatform 项目使用 `androidTarget` 名称时发出弃用警告。Kotlin 2.3.10 暂时对 Android Gradle 插件（AGP）8.x 屏蔽了此警告。从 Kotlin 2.5.0 开始，通过 `androidTarget` 块直接与 `com.android.application` 和 `com.android.library` 插件集成的方式已正式弃用，无论使用哪个 AGP 版本都会收到警告。

**建议如何迁移？**

请迁移到新版 `com.android.kotlin.multiplatform.library` 插件，并将所有 `androidTarget` 块改为 `android` 块。具体步骤请参阅 Google 的[迁移指南](https://developer.android.com/kotlin/multiplatform/plugin#migrate)。

**这些变更何时生效？**

以下是 Kotlin Multiplatform Gradle 插件的弃用周期：

* 1.9.0：在 Kotlin Multiplatform 项目中使用 `android` 名称时发出弃用警告。
* 2.1.0：将此警告升级为错误。
* 2.2.0：从 Kotlin Multiplatform Gradle 插件中移除 `android` 目标 DSL。
* 2.3.0：新版 Android 插件可用。在 Kotlin Multiplatform 项目中使用 `androidTarget` 名称时发出弃用警告。
* 2.3.10：对使用 AGP 8.x 的 Kotlin Multiplatform 项目，暂时撤销使用 `androidTarget` 名称时的弃用警告。
* 2.5.0：无论使用哪个版本的 AGP，通过 `androidTarget` 直接集成时都会发出弃用警告。

### 弃用位码嵌入功能 {id="deprecated-bitcode-embedding"}

**发生了什么变化？**

Xcode 14 弃用了位码嵌入功能，Xcode 15 则为所有 Apple 目标移除了该功能。相应地，Kotlin 也弃用了框架配置中的 `embedBitcode` 参数，以及 `-Xembed-bitcode` 和 `-Xembed-bitcode-marker` 命令行参数。

**建议如何迁移？**

如果仍在使用旧版 Xcode，但希望升级到 Kotlin 2.0.20 或更高版本，请在 Xcode 项目中禁用位码嵌入功能。

**这些变更何时生效？**

以下是预定的弃用周期：

* 2.0.20：Kotlin/Native 编译器不再支持嵌入位码。
* 2.1.0：在 Kotlin Multiplatform Gradle 插件中弃用 `embedBitcode` DSL，使用时发出警告。
* 2.2.0：将警告升级为错误。
* 2.3.0：移除 `embedBitcode` DSL。

<anchor name="java-source-set-created-by-default"/>
### 默认创建的 Java 源码集 {id="java-source-sets-created-by-default"}

**发生了什么变化？**

为适应 Gradle 的变化，Kotlin Multiplatform 正在逐步停用 `jvm` 目标中的 `withJava()` 函数。该函数通过创建必要的 Java 源码集来集成 Gradle 的 Java 插件。从 Kotlin 2.1.20 开始，默认就会创建这些 Java 源码集。从 Kotlin 2.5.0 开始，调用 `withJava()` 会导致编译错误（该 API 在 Gradle 8.14 中仍可用，Gradle 9.0 已禁止使用）。

**建议如何迁移？**

以前，你必须显式调用 `withJava()` 函数才能创建 `src/jvmMain/java` 和 `src/jvmTest/java` 源码集：

```kotlin
kotlin {
    jvm {
        withJava()
    }
}
``` 

现在，你可以从构建脚本中移除 `withJava()` 调用，并将现有 Java 源文件移到默认的 JVM 源码集目录中：

* 将主要的 Java 源文件从 `src/main/java` 目录移至 `src/jvmMain/java` 目录。
* 将 Java 测试源文件从 `src/test/java` 目录移至 `src/jvmTest/java` 目录。

此外，Gradle 现在只在存在 Java 源码时执行 Java 编译任务。这会触发以往不会执行的 JVM 目标验证。如果为 `KotlinJvmCompile` 任务或在 `compilerOptions` 中显式配置了不兼容的 JVM 目标，验证就会失败。有关如何确保 JVM 目标兼容，请参阅[检查相关编译任务的 JVM 目标兼容性](https://kotlinlang.org/docs/gradle-configure-project.html#check-for-jvm-target-compatibility-of-related-compile-tasks)。

如果项目使用的 Gradle 版本高于 8.7，既不依赖 [Java](https://docs.gradle.org/current/userguide/java_plugin.html)、[Java Library](https://docs.gradle.org/current/userguide/java_library_plugin.html) 或 [Application](https://docs.gradle.org/current/userguide/application_plugin.html) 等 Gradle Java 插件，也不依赖需要这些插件的第三方 Gradle 插件，就可以移除 `withJava()` 调用。

如果项目使用了 Gradle 的 [Application](https://docs.gradle.org/current/userguide/application_plugin.html) 插件，我们建议迁移到[新的实验性 DSL](https://kotlinlang.org/docs/whatsnew2120.html#kotlin-multiplatform-new-dsl-to-replace-gradle-s-application-plugin)。从 Gradle 8.7 开始，Application 插件无法再与 Kotlin Multiplatform Gradle 插件配合使用。

如果想在多平台项目中同时使用 Kotlin Multiplatform Gradle 插件和 Gradle Java 插件，请参阅[弃用 Kotlin Multiplatform Gradle 插件与 Gradle Java 插件的兼容性支持](multiplatform-compatibility-guide.md#deprecated-compatibility-with-kotlin-multiplatform-gradle-plugin-and-gradle-java-plugins)。

如果同时使用 Kotlin 2.1.20 和高于 8.7 的 Gradle 版本，Gradle 的 [Java 测试夹具插件](https://docs.gradle.org/current/userguide/java_testing.html#sec:java_test_fixtures)将无法正常工作。请升级到已修复该问题的 [Kotlin 2.1.21](https://kotlinlang.org/docs/releases.html#release-details)。

如遇问题，请在[问题跟踪系统](https://kotl.in/issue)中报告，或在[公开 Slack 频道](https://kotlinlang.slack.com/archives/C19FD9681)中寻求帮助。

**这些变更何时生效？**

以下是预定的弃用周期：

* Gradle 高于 8.6：在使用早期 Kotlin 版本的多平台项目中调用 `withJava()` 函数时发出弃用警告。
* Gradle 9.0：将此警告升级为错误。
* 2.1.20：无论使用哪个版本的 Gradle，调用 `withJava()` 时都会发出弃用警告。
* 2.5.0：将调用 `withJava()` 时的警告升级为错误。

<anchor name="declaring-multiple-targets"/>
### 声明多个相似的目标 {id="declaring-several-similar-targets"}

**发生了什么变化？**

我们不建议在同一个 Gradle 项目中声明多个相似的目标。例如：

```kotlin
kotlin {
    jvm("jvmKtor")
    jvm("jvmOkHttp") // Not recommended and produces a deprecation warning
}
```

一种常见需求是同时提供两套相关的代码实现。例如，在 `:shared` Gradle 项目中，你可能希望使用 `jvm("jvmKtor")` 和 `jvm("jvmOkHttp")` 两个配置，分别通过 Ktor 和 OkHttp 库实现网络功能：

```kotlin
// shared/build.gradle.kts:
kotlin {
    jvm("jvmKtor") {
        attributes.attribute(/* ... */)
    }
    jvm("jvmOkHttp") {
        attributes.attribute(/* ... */)
    }

    sourceSets {
        val commonMain by getting
        val commonJvmMain by sourceSets.creating {
            dependsOn(commonMain)
            dependencies {
                // Shared dependencies
            }
        }
        val jvmKtorMain by getting {
            dependsOn(commonJvmMain)
            dependencies {
                // Ktor dependencies
            }
        }
        val jvmOkHttpMain by getting {
            dependsOn(commonJvmMain)
            dependencies {
                // OkHttp dependencies
            }
        }
    }
}
```

这种方式的配置相当复杂：

* 你需要为 `:shared` 和每个使用方配置 Gradle 属性。否则，Gradle 无法确定使用方需要基于 Ktor 还是 OkHttp 的实现，因而无法解析依赖关系。
* 你需要手动配置 `commonJvmMain` 源码集。
* 配置涉及 Gradle 和 Kotlin Gradle 插件的底层抽象及相关 API。

**建议如何迁移？**

这种配置之所以复杂，是因为基于 Ktor 和 OkHttp 的实现在同一个 Gradle 项目中。很多情况下，可以将它们拆分到不同的 Gradle 项目中。下面是这种重构的一般步骤：

1. 将原项目中的两个重复目标合并为一个目标。如果它们共用某个源码集，请将其内容和配置迁移到新目标的默认源码集中：

    ```kotlin
    // shared/build.gradle.kts:
    kotlin {
        jvm()
        
        sourceSets {
            jvmMain {
                // Copy the configuration of jvmCommonMain here
            }
        }
    }
    ```

2. 添加两个新的 Gradle 项目。通常可以在 `settings.gradle.kts` 文件中调用 `include` 方法。例如：

    ```kotlin
    include(":okhttp-impl")
    include(":ktor-impl")
    ```

3. 配置每个新的 Gradle 项目：

    * 由于每个项目只编译到一个目标，通常不需要 `kotlin("multiplatform")` 插件。本例中可以使用 `kotlin("jvm")` 插件。
    * 将原来各目标专属源码集的内容移到相应项目中，例如从 `jvmKtorMain` 移到 `ktor-impl/src`。
    * 复制源码集的配置信息：依赖项、编译器选项等。
    * 在新的 Gradle 项目中添加对原项目的依赖。

    ```kotlin
    // ktor-impl/build.gradle.kts:
    plugins {
        kotlin("jvm")
    }
    
    dependencies {
        project(":shared") // Add dependency on the original project
        // Copy dependencies of jvmKtorMain here
    }
    
    kotlin {
        compilerOptions {
            // Copy compiler options of jvmKtorMain here
        }
    }
    ```

这种方式需要投入更多精力完成初始配置，但无需使用 Gradle 或 Kotlin Gradle 插件的底层组件，因此配置好的构建系统更容易使用和维护。

> 我们无法为每种情况都提供详细的迁移步骤。如果上述说明不适用，请在这个 [YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-59316)中描述你的具体情况。
>
{style="tip"}

**这些变更何时生效？**

以下是预定的弃用周期：

* 1.9.20：在 Kotlin Multiplatform 项目中使用多个相似目标时发出弃用警告。
* 2.1.0：除 Kotlin/JS 目标外，在上述情况下报错。有关这一例外的详情，请参阅 [YouTrack](https://youtrack.jetbrains.com/issue/KT-47038/KJS-MPP-Split-JS-target-into-JsBrowser-and-JsNode) 中的相关问题。

<anchor name="deprecate-pre-hmpp-dependencies"/>
### 弃用对以旧模式发布的多平台库的支持 {id="deprecated-support-of-multiplatform-libraries-published-in-legacy-mode"}

**发生了什么变化？**

此前，我们已在 Kotlin Multiplatform 项目中[弃用旧模式](#deprecated-gradle-properties-for-hierarchical-structure-support)，禁止发布旧版二进制文件，并鼓励你将项目迁移到[分层结构](multiplatform-hierarchy.md)。

为了继续逐步淘汰生态系统中的旧版二进制文件，从 Kotlin 1.9.0 开始，使用旧版库的做法也已弃用。如果项目依赖这些库，你会看到以下警告：

```none
The dependency group:artifact:1.0 was published in the legacy mode. Support for such dependencies will be removed in the future
```

**建议如何迁移？**

**如果你使用多平台库**，大多数库已经迁移到分层结构，通常只需更新库版本。详情请查阅相应库的文档。

如果库仍然只提供旧格式的二进制文件，请联系维护者，向他们反馈这一兼容性问题。

**如果你是库作者**，请将 Kotlin Gradle 插件更新到最新版，并确保已经处理好[已弃用的 Gradle 属性](#deprecated-gradle-properties-for-hierarchical-structure-support)。

Kotlin 团队乐于协助整个生态系统完成迁移。如有任何问题，欢迎[在 YouTrack 中提交问题](https://kotl.in/issue)。

**这些变更何时生效？**

以下是预定的弃用周期：

* 1.9.0：依赖旧版库时发出弃用警告。
* 2.0.0：将依赖旧版库时的警告升级为错误。
* 2.0.0 之后：不再支持依赖旧版库。使用此类依赖项可能导致构建失败。

<anchor name="deprecate-hmpp-properties"/>
### 弃用控制层次结构支持的 Gradle 属性 {id="deprecated-gradle-properties-for-hierarchical-structure-support"}

**发生了什么变化？**

随着 Kotlin 的发展，多平台项目逐步支持了[层次结构](multiplatform-hierarchy.md)。你可以在通用源码集 `commonMain` 和平台专属源码集（如 `jvmMain`）之间添加中间源码集。

过渡期间，工具链尚不稳定，因此我们引入了几个 Gradle 配置选项，供用户按需启用或禁用这些功能。

从 Kotlin 1.6.20 开始，默认启用分层项目结构，同时保留了这些配置选项，以便用户遇到问题时停用该功能。收集并整理了用户反馈后，我们现在开始逐步移除这些选项。

以下属性已弃用：

* `kotlin.internal.mpp.hierarchicalStructureByDefault`
* `kotlin.mpp.enableCompatibilityMetadataVariant`
* `kotlin.mpp.hierarchicalStructureSupport`
* `kotlin.mpp.enableGranularSourceSetsMetadata`
* `kotlin.native.enableDependencyPropagation`

**建议如何迁移？**

* 请从你的 `gradle.properties` 和 `local.properties` 文件中删除这些属性。
* 不要在 Gradle 构建脚本或自定义 Gradle 插件中以编程方式设置这些属性。
* 如果构建中使用的第三方 Gradle 插件设置了已弃用的属性，请联系插件维护者，建议他们移除这些设置。

从 Kotlin 1.6.20 开始，Kotlin 工具链默认就不设置这些属性，因此我们预计移除它们不会造成重大影响。大多数变化在重新构建项目后就会显现。

如果你是库作者，还可以进一步确认使用方能否正常使用你的库。

**这些变更何时生效？**

以下是预定的弃用周期：

* 1.8.20：使用已弃用的 Gradle 属性时发出警告。
* 1.9.20：将此警告升级为错误。
* 2.0.0：移除已弃用的属性。Kotlin Gradle 插件会忽略这些属性的设置。

如果移除这些属性后遇到问题，请[在 YouTrack 中提交问题](https://kotl.in/issue)。

<anchor name="target-presets-deprecation"/>
### 已弃用的目标预设 API {id="deprecated-target-presets-api"}

**发生了什么变化？**

在开发早期，Kotlin Multiplatform 引入了一组用于处理“目标预设”的 API。每个目标预设本质上都是一个创建特定 Kotlin Multiplatform 目标的工厂。如今，`jvm()` 和 `iosSimulatorArm64()` 等 DSL 函数能以更直接、简洁的方式完成相同的工作，因此这些 API 大多已无必要。

为了减少混淆并提供更明确的指引，Kotlin Gradle 插件中所有与预设相关的 API 均已弃用，包括：

* `org.jetbrains.kotlin.gradle.dsl.KotlinMultiplatformExtension` 中的 `presets` 属性
* `org.jetbrains.kotlin.gradle.plugin.KotlinTargetPreset` 接口及其所有子类型
* `fromPreset` 方法的各个重载

**建议如何迁移？**

请改用相应的 [Kotlin 目标 DSL](multiplatform-dsl-reference.md#targets)，例如：

<table>
    <tr>
        <td>以前</td>
        <td>现在</td>
    </tr>
    <tr>
<td>

```kotlin
kotlin {
    targets {
        fromPreset(presets.iosArm64, 'ios')
    }
}
```

</td>
<td>

```kotlin
kotlin {
    iosArm64()
}
```

</td>
</tr>
</table>

**这些变更何时生效？**

以下是预定的弃用周期：

* 1.9.20：使用任何与预设相关的 API 时发出警告。
* 2.0.0：将此警告升级为错误。
* 2.2.0：从 Kotlin Gradle 插件的公开 API 中移除与预设相关的 API。仍然使用这些 API 的代码会出现“无法解析引用”的错误。未经新版 Kotlin Gradle 插件重新编译的二进制文件（如 Gradle 插件）也可能出现链接错误。

<anchor name="target-shortcuts-deprecation"/>
### 弃用 Apple 目标的快捷声明方式 {id="deprecated-apple-target-shortcuts"}

**发生了什么变化？**

Kotlin Multiplatform DSL 已弃用 `ios()`、`watchos()` 和 `tvos()` 等目标快捷声明。这些快捷声明原本用于为 Apple 目标创建相应的源码集层次结构，但很难扩展，有时还会造成混淆。

例如，`ios()` 会同时创建 `iosArm64` 和 `iosX64` 目标，却不包含在搭载 Apple M 系列芯片的计算机上开发时必需的 `iosSimulatorArm64` 目标。修改这个快捷声明的实现相当复杂，还可能影响现有的用户项目。

**建议如何迁移？**

Kotlin Gradle 插件现在内置了一个层次结构模板，其中为常见场景预定义了中间源码集。从 Kotlin 1.9.20 开始，该模板默认启用。

请直接指定目标列表，插件会根据列表自动创建相应的中间源码集，无需再使用快捷声明。

例如，如果项目包含 `iosArm64` 和 `iosSimulatorArm64` 目标，插件会自动生成 `iosMain` 和 `iosTest` 中间源码集。如果项目包含 `iosArm64` 和 `macosArm64` 目标，就会生成 `appleMain` 和 `appleTest` 源码集。

如需更多信息，请参阅[分层项目结构](multiplatform-hierarchy.md)。

**这些变更何时生效？**

以下是预定的弃用周期：

* 1.9.20：使用 `ios()`、`watchos()` 和 `tvos()` 快捷声明时发出警告，并默认启用层次结构模板。
* 2.1.0：使用目标快捷声明时报错。
* 2.2.0：从 Kotlin Multiplatform Gradle 插件中移除目标快捷声明 DSL。

### 升级 Kotlin 后使用了错误版本的 iOS 框架 {id="incorrect-version-of-ios-framework-after-kotlin-upgrade"}

**出了什么问题？**

采用直接集成方式时，Kotlin 代码的更改有时不会反映在 Xcode 的 iOS 应用中。直接集成通过 `embedAndSignAppleFrameworkForXcode` 任务将多平台项目生成的 iOS 框架接入 Xcode 中的 iOS 应用。

如果将多平台项目的 Kotlin 版本从 1.9.2x 升级到 2.0.0（或从 2.0.0 降级到 1.9.2x），然后修改 Kotlin 文件并尝试构建应用，Xcode 可能会误用旧版 iOS 框架，导致改动无法在 iOS 应用中生效。

**有什么解决办法吗？**

1. 在 Xcode 中选择 **Product** | **Clean Build Folder** 清理构建目录。
2. 在终端中，运行以下命令：

   ```none
   ./gradlew clean
   ```

3. 重新构建该应用，以确保使用了新版本的 iOS 框架。

**何时修复这个问题？**

我们计划在 Kotlin 2.0.10 中修复此问题。你可以在[参与 Kotlin 抢先体验计划](https://kotlinlang.org/docs/eap.html)页面查看 Kotlin 2.0.10 的预览版是否已发布。

详情请参阅 [YouTrack 中的相应问题](https://youtrack.jetbrains.com/issue/KT-68257)。

## Kotlin 1.9.0–1.9.25 {id="kotlin-1-9-0-1-9-25"}

本节介绍在 Kotlin 1.9.0–1.9.25 期间结束弃用周期并生效的不兼容变更。

<anchor name="compilation-source-deprecation"/>
### 移除将 Kotlin 源码集直接添加到编译单元的 API {id="removed-api-for-adding-kotlin-source-sets-directly-to-the-kotlin-compilation" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

`KotlinCompilation.source` 已移除。不再支持以下写法：

```kotlin
kotlin {
    jvm()
    js()
    iosArm64()
    iosSimulatorArm64()
    
    sourceSets {
        val commonMain by getting
        val myCustomIntermediateSourceSet by creating {
            dependsOn(commonMain)
        }
        
        targets["jvm"].compilations["main"].source(myCustomIntermediateSourceSet)
    }
}
```

**建议如何迁移？**

要替换 `KotlinCompilation.source(someSourceSet)`，可以使用 `.srcDir()` 函数将源码直接添加到相应的源码集。也可以新建源码集，并让 `KotlinCompilation` 的默认源码集通过 `dependsOn` 依赖 `someSourceSet`。你还可以根据[源码集约定](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.dsl/-kotlin-multiplatform-source-set-conventions/)直接引用源码。
这些方式都对 IDE 友好，通常也最可靠。此外，还有一种适用于所有情况的方式，即使用 `KotlinCompilation.defaultSourceSet.dependsOn(someSourceSet)`。

你可以用以下任意一种方式来修改上面的代码：

```kotlin
kotlin {
    jvm()
    js()
    iosArm64()
    iosSimulatorArm64()

    sourceSets {
        val myCustomIntermediateSourceSet by creating {
            // The commonMain source set needs to be accessed with the 
            // .get() function
            dependsOn(commonMain.get())
        }

        // Option #1. Add your sources directly to the appropriate source
        // set:
        commonMain {
            kotlin.srcDir(layout.projectDirectory.dir("src/commonMain/my-custom-kotlin"))
        }

        // Option #2. Use the conventions provided with default
        // Kotlin Multiplatform targets for their main and test
        // source sets:
        jvmMain {
            dependsOn(myCustomIntermediateSourceSet)
        }

        // Option #3. A more generic solution. Use it if your build script 
        // requires a more advanced approach:
        targets["jvm"].compilations["main"].defaultSourceSet.dependsOn(myCustomIntermediateSourceSet)
    }
}
```

**这些变更何时生效？**

以下是弃用周期的详细安排：

* 1.9.0：使用 `KotlinCompilation.source` 时发出弃用警告。
* 1.9.20：将此警告升级为错误。
* 2.3.0：从 Kotlin Gradle 插件中移除 `KotlinCompilation.source`。继续使用它会在编译构建脚本时出现“无法解析引用”的错误。

<anchor name="kotlin-js-plugin-deprecation"/>
### 从 `kotlin-js` Gradle 插件迁移到 `kotlin-multiplatform` Gradle 插件 {id="migration-from-kotlin-js-gradle-plugin-to-kotlin-multiplatform-gradle-plugin" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

从 Kotlin 1.9.0 开始，`kotlin-js` Gradle 插件已弃用。它与 `kotlin-multiplatform` 插件的 `js()` 目标功能相同，内部实现也一样。这种重复容易引起混淆，还增加了 Kotlin 团队的维护负担。我们建议改用 `kotlin-multiplatform` 插件及其 `js()` 目标。

**建议如何迁移？**

1. 如果 `settings.gradle.kts` 文件中使用了 `pluginManagement {}` 块，请将其中的 `kotlin-js` Gradle 插件替换为 `kotlin-multiplatform` 插件：

   <tabs>
   <tab title="kotlin-js">

   ```kotlin
   // settings.gradle.kts:
   pluginManagement {
       plugins {
           // Remove the following line:
           kotlin("js") version "1.9.0"
       }
       
       repositories {
           // ...
       }
   }
   ```

   </tab>
   <tab title="kotlin-multiplatform">

   ```kotlin
   // settings.gradle.kts:
   pluginManagement {
       plugins {
           // Add the following line instead:
           kotlin("multiplatform") version "1.9.0"
       }
       
       repositories {
           // ...
       }
   }
   ```

   </tab>
   </tabs>

   如果通过其他方式安装插件，请参阅 [Gradle 官方文档](https://docs.gradle.org/current/userguide/plugins.html)中的迁移指南。

2. 将 `main` 和 `test` 文件夹中的所有源文件分别移到同级的 `jsMain` 和 `jsTest` 文件夹中。
3. 调整依赖项声明：

   * 建议在 `sourceSets {}` 块中分别配置各源码集的依赖项。在 `jsMain {}` 中配置生产代码的依赖项，在 `jsTest {}` 中配置测试代码的依赖项。详情请参阅[添加依赖项](multiplatform-add-dependencies.md)。
   * 如果想在顶层块中声明依赖项，需要将 `api("group:artifact:1.0")` 改为 `add("jsMainApi", "group:artifact:1.0")`，其他声明依此类推。

     > 此时，请确保顶层 `dependencies {}` 块位于 `kotlin {}` 块**之后**，否则会出现“找不到配置”错误。
     >
     {style="note"}

   你可以通过以下任意一种方式来修改 `build.gradle.kts` 文件中的代码：

   <tabs>
   <tab title="kotlin-js">

   ```kotlin
   // build.gradle.kts:
   plugins {
       kotlin("js") version "1.9.0"
   }
   
   dependencies {
       testImplementation(kotlin("test"))
       implementation("org.jetbrains.kotlinx:kotlinx-html:0.8.0")
   }
   
   kotlin {
       js {
           // ...
       }
   }
   ```

   </tab>
   <tab title="kotlin-multiplatform">

   ```kotlin
   // build.gradle.kts:
   plugins {
       kotlin("multiplatform") version "1.9.0"
   }
   
   kotlin {
       js {
           // ...
       }
       
       // Option #1. Declare dependencies in the sourceSets {} block:
       sourceSets {
           val jsMain by getting {
               dependencies {
                   // No need for the js prefix here, you can just copy and paste it from the top-level block
                   implementation("org.jetbrains.kotlinx:kotlinx-html:0.8.0")
               }
          }
       }
   }
   
   dependencies {
       // Option #2. Add the js prefix to the dependency declaration:
       add("jsTestImplementation", kotlin("test"))
   }
   ```

   </tab>
   </tabs>

4. 在 `kotlin {}` 块中，Kotlin Gradle 插件提供的 DSL 基本不变。但如果之前按名称引用任务或配置等底层 Gradle 对象，就需要调整名称，通常只需添加前缀 `js`。例如，`browserTest` 任务现在叫作 `jsBrowserTest`。

**这些变更何时生效？**

以下是 `kotlin-js` Gradle 插件的弃用周期：

* 1.9.0：使用 `kotlin-js` 插件时发出弃用警告。
* 2.4.0：[将警告升级为错误](https://youtrack.jetbrains.com/issue/KT-59305)。
* 2.5.0：[移除 `kotlin-js` Gradle 插件](https://youtrack.jetbrains.com/issue/KT-85440)。

<anchor name="jvmWithJava-preset-deprecation"/>
### 弃用 `jvmWithJava` 预设 {id="deprecated-jvmwithjava-preset" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

`targetPresets.jvmWithJava` 已弃用。

**建议如何迁移？**

请改用 `jvm { withJava() }` 目标。切换到 `jvm { withJava() }` 后，需要调整包含 `.java` 源文件的目录路径。

例如，使用默认目标名 `jvm` 时，目录路径应按以下方式调整：

| 以前 | 现在 |
|-----------------|--------------------|
| `src/main/java` | `src/jvmMain/java` |
| `src/test/java` | `src/jvmTest/java` |

**这些变更何时生效？**

以下是预定的弃用周期：

* 1.3.40：使用 `targetPresets.jvmWithJava` 时发出警告。
* 1.9.20：将此警告升级为错误。
* 1.9.20 之后：移除 `targetPresets.jvmWithJava` API。尝试使用该 API 会导致构建脚本编译失败。

> 尽管整个 `targetPresets` API 已经被弃用，但 `jvmWithJava` 预设的弃用时间表有所不同。
>
{style="note"}

<anchor name="android-sourceset-layout-v1-deprecation"/>
### 弃用旧版 Android 源码集布局 {id="deprecated-legacy-android-source-set-layout" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

从 Kotlin 1.9.0 开始，默认使用[新版 Android 源码集布局](multiplatform-android-layout.md)。对旧布局的支持已弃用，使用 Gradle 属性 `kotlin.mpp.androidSourceSetLayoutVersion` 会触发弃用警告。

**这些变更何时生效？**

以下是弃用周期的详细安排：

* 1.9.0 及更早版本：使用 `kotlin.mpp.androidSourceSetLayoutVersion=1` 时发出警告。可设置 Gradle 属性 `kotlin.mpp.androidSourceSetLayoutVersion1.nowarn=true` 抑制该警告。
* 1.9.20：将警告升级为错误。该错误**无法**抑制。
* 2.4.0：移除对旧版 Android 源码集布局的支持，并[移除 Gradle 属性 `kotlin.mpp.androidSourceSetLayoutVersion=1`](https://youtrack.jetbrains.com/issue/KT-82265)。

<anchor name="common-sourceset-with-dependson-deprecation"/>
### 弃用为 `commonMain` 和 `commonTest` 自定义 `dependsOn` 关系的做法 {id="deprecated-commonmain-and-commontest-with-custom-dependson" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

`commonMain` 和 `commonTest` 源码集通常分别是 `main` 和 `test` 源码集层次结构的根节点。手动为这些源码集配置 `dependsOn` 关系可以改变这一默认行为。

维护这种配置需要额外的精力，还需要了解多平台构建的实现细节。这也降低了代码的可读性和复用性，因为使用者必须仔细阅读构建脚本，才能确定 `commonMain` 是否真的是 `main` 源码集层次结构的根节点。

因此，在 `commonMain` 和 `commonTest` 上使用 `dependsOn` 的做法已弃用。

**建议如何迁移？**

假设项目使用 `commonMain.dependsOn(customCommonMain)`，现在需要将包含 `customCommonMain` 源码集的项目升级到 1.9.20。大多数情况下，`customCommonMain` 和 `commonMain` 参与相同的编译单元，你可以将 `customCommonMain` 合并到 `commonMain` 中：

1. 将 `customCommonMain` 的源代码复制到 `commonMain` 中。
2. 将 `customCommonMain` 的所有依赖项都添加到 `commonMain` 中。
3. 将 `customCommonMain` 中所有的编译器选项设置都添加到 `commonMain` 中。

在极少数情况下，`customCommonMain` 参与的编译单元可能多于 `commonMain`。这种配置需要在构建脚本中额外进行底层设置。如果不确定自己的项目是否属于这种情况，通常就不属于。

如果你的项目属于这种情况，请交换这两个源码集的内容，将 `customCommonMain` 的源码和设置移到 `commonMain` 中，反之亦然。

**这些变更何时生效？**

以下是预定的弃用周期：

* 1.9.0：在 `commonMain` 上使用 `dependsOn` 时发出警告。
* 1.9.20 之后：在 `commonMain` 或 `commonTest` 上使用 `dependsOn` 时报错。

### 处理前向声明的新方式 {id="new-approach-to-forward-declarations" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

JetBrains 团队改进了 Kotlin 的前向声明机制，使其行为更可预测：

* 只能通过 `cnames` 或 `objcnames` 包导入前向声明。
* 与 C 和 Objective-C 中对应的前向声明交互时，必须显式进行类型转换。

**建议如何迁移？**

* 假设某个 C 库在 `library.package` 包中为 `cstructName` 提供了前向声明。以前可以使用 `import library.package.cstructName` 直接从库中导入这个声明。现在只能通过专门的前向声明包导入，例如 `import cnames.structs.cstructName`。`objcnames` 也遵循同样的规则。

* 以两个 objcinterop 库为例：其中一个使用了 `objcnames.protocols.ForwardDeclaredProtocolProtocol`，而另一个则包含了实际的定义：

  ```ObjC
  // First objcinterop library
  #import <Foundation/Foundation.h>
  
  @protocol ForwardDeclaredProtocol;
  
  NSString* consumeProtocol(id<ForwardDeclaredProtocol> s) {
      return [NSString stringWithUTF8String:"Protocol"];
  }
  ```

  ```ObjC
  // Second objcinterop library
  // Header:
  #import <Foundation/Foundation.h>
  @protocol ForwardDeclaredProtocol
  @end
  // Implementation:
  @interface ForwardDeclaredProtocolImpl : NSObject <ForwardDeclaredProtocol>
  @end

  id<ForwardDeclaredProtocol> produceProtocol() {
      return [ForwardDeclaredProtocolImpl new];
  }
  ```

  以前，对象之间可以直接转换。现在，转换到这种前向声明时必须显式使用 `as`：

  ```kotlin
  // Kotlin code:
  fun test() {
      consumeProtocol(produceProtocol() as objcnames.protocols.ForwardDeclaredProtocolProtocol)
  }
  ```

  > 只有对应的实际类才能转换为 `objcnames.protocols.ForwardDeclaredProtocolProtocol`，否则会报错。
  >
  {style="note"}

**这些变更何时生效？**

从 Kotlin 1.9.20 开始，在 Kotlin 代码中与对应的 C 或 Objective-C 前向声明交互时，必须显式进行类型转换。此外，只能通过专用的包导入这些前向声明。

## Kotlin 1.7.0–1.8.22 {id="kotlin-1-7-0-1-8-22"}

本节介绍在 Kotlin 1.7.0–1.8.22 期间结束弃用周期并生效的不兼容变更。

<anchor name="deprecated-compatibility-with-kmp-gradle-plugin-and-gradle-java-plugins"/>
### 弃用 Kotlin Multiplatform Gradle 插件与 Gradle Java 插件的兼容性支持 {id="deprecated-compatibility-with-kotlin-multiplatform-gradle-plugin-and-gradle-java-plugins" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

在同一项目中同时应用 Kotlin Multiplatform Gradle 插件和 Gradle 的 [Java](https://docs.gradle.org/current/userguide/java_plugin.html)、[Java Library](https://docs.gradle.org/current/userguide/java_library_plugin.html) 或 [Application](https://docs.gradle.org/current/userguide/application_plugin.html) 插件时，会收到弃用警告。如果 Kotlin Multiplatform 项目中的其他 Gradle 插件应用了 Gradle Java 插件，也会触发此警告。例如，[Spring Boot Gradle 插件](https://docs.spring.io/spring-boot/gradle-plugin/index.html)
会自动应用 Application 插件。

我们添加这条弃用警告，是因为 Kotlin Multiplatform 项目模型与 Gradle 的 Java 生态系统插件之间存在根本性的兼容问题。后者目前没有考虑到其他插件可能会：

* 以不同于 Java 生态系统插件的方式为 JVM 目标发布或编译代码。
* 在同一项目中包含两个不同的 JVM 目标，例如 JVM 和 Android。
* 采用复杂的多平台项目结构，其中可能包含多个非 JVM 目标。

遗憾的是，目前 Gradle 并没有提供任何 API 来解决这些问题。

此前，我们在 Kotlin Multiplatform 中采用了一些变通方案来集成 Java 生态系统插件。但这些方案始终没有真正解决兼容性问题，而且自 Gradle 8.8 发布后就不再可行。详情请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-66542/Gradle-JVM-target-with-withJava-produces-a-deprecation-warning)。

虽然目前还没有确切的解决方案，但我们承诺继续以某种方式支持在 Kotlin Multiplatform 项目中编译 Java 源码。至少，我们会支持在多平台项目中编译 Java 源码以及使用 Gradle 的 [`java-base`](https://docs.gradle.org/current/javadoc/org/gradle/api/plugins/JavaBasePlugin.html) 插件。

**建议如何迁移？**

如果多平台项目出现这条弃用警告，我们建议你：
1. 确定项目是否确实需要 Gradle Java 插件。如果不需要，可以考虑移除。
2. 检查是否只有一个任务使用该 Gradle Java 插件。如果是，移除插件可能并不费力。例如，如果任务使用 Gradle Java 插件创建 Javadoc JAR 文件，可以改为手动定义 Javadoc 任务。

如果仍希望在多平台项目中同时使用 Kotlin Multiplatform Gradle 插件和这些 Gradle Java 插件，我们建议你：

1. 在你的 Gradle 项目中创建一个独立的子项目。
2. 在该子项目中应用 Gradle Java 插件。
3. 在该子项目中添加对多平台父项目的依赖。

> 该子项目**不得**是多平台项目，并且只能用于设置对多平台项目的依赖。
>
{style="warning"}

假设你有一个名为 `my-main-project` 的多平台项目，希望使用 [Java Library](https://docs.gradle.org/current/userguide/java_library_plugin.html) Gradle 插件。

创建子项目（这里命名为 `subproject-A`）后，父项目的结构应如下所示：

```text
.
├── build.gradle
├── settings.gradle.kts
├── subproject-A
    └── build.gradle.kts
    └── src
        └── Main.java
```

在子项目 `build.gradle.kts` 文件的 `plugins {}` 块中应用 Java Library 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    id("java-library")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id('java-library')
}
```

</tab>
</tabs>

在子项目的 `build.gradle.kts` 文件中添加对多平台父项目的依赖：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    implementation(project(":my-main-project")) // The name of your parent multiplatform project
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    implementation project(':my-main-project') // The name of your parent multiplatform project
}
```

</tab>
</tabs>


你的父项目现在已经配置好了，可以同时使用这两个插件。

### 自动生成的目标访问器使用方式变更 {id="new-approach-to-auto-generated-targets" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

在 `kotlin.targets {}` 块内无法再使用 Gradle 自动生成的目标访问器。请改用 `findByName("targetName")` 方法。

请注意，在 `kotlin.targets {}` 块外仍可以使用这些访问器，例如 `kotlin.targets.linuxX64`。

**建议如何迁移？**

<table>
    <tr>
        <td>以前</td>
        <td>现在</td>
    </tr>
    <tr>
<td>

```kotlin
kotlin {
    targets {
        configure(['windows',
            'linux']) {
        }
    }
}
```

</td>
<td>

```kotlin
kotlin {
    targets {
        configure([findByName('windows'),
            findByName('linux')]) {
        }
    }
}
```

</td>
    </tr>
</table>

**这些变更何时生效？**

在 Kotlin 1.7.20 中，当在 `kotlin.targets {}` 块中使用目标访问器时，会出现错误。

如需更多信息，请参阅[YouTrack 中的相应问题记录](https://youtrack.jetbrains.com/issue/KT-47047)。

### Gradle 编译任务的输入和输出变更 {id="changes-in-gradle-input-and-output-compile-tasks" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

Kotlin 编译任务不再继承 Gradle 的 `AbstractCompile` 任务，因此该任务的 `sourceCompatibility` 和 `targetCompatibility` 两个输入在 Kotlin 用户的脚本中不再可用。

编译任务还有其他不兼容变更，详见下表。

**建议如何迁移？**

| 以前 | 现在 |
|---------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| `SourceTask.stableSources` 输入不再可用。 | 请改用 `sources` 输入。`setSource()` 方法仍然可用。 |
| `sourceFilesExtensions` 输入已移除。 | 编译任务仍然实现 `PatternFilterable` 接口，可以使用该接口的方法筛选 Kotlin 源文件。 |
| `Gradle destinationDir: File` 输出已弃用。 | 请改用 `destinationDirectory: DirectoryProperty` 输出。 |
| `KotlinCompile` 任务的 `classpath` 属性已弃用。 | 所有编译任务都通过 `libraries` 输入指定编译所需的库列表。 |

**这些变更何时生效？**

Kotlin 1.7.20 移除了上述输入，替换了输出，并弃用了 `classpath` 属性。

如需更多信息，请参阅[YouTrack 中的相应问题记录](https://youtrack.jetbrains.com/issue/KT-32805)。

### 编译单元依赖项的新配置名称 {id="new-configuration-names-for-dependencies-on-the-compilation" initial-collapse-state="collapsed" collapsible="true"}

**发生了什么变化？**

Kotlin Multiplatform Gradle 插件为编译单元创建的配置已更名。

在 Kotlin Multiplatform 项目中，每个目标默认有两个编译单元，即 `main` 和 `test`，它们分别对应不同的源码集，如 `jvmMain` 和 `jvmTest`。以前，测试编译单元及其对应源码集的配置同名，可能发生名称冲突。如果因此将包含平台专属属性的配置引入另一个配置，就可能出现问题。

现在，编译单元的配置名称会添加 `Compilation` 后缀。如果项目或插件硬编码了旧配置名，就无法再正常编译。

相应源码集的依赖项配置名称保持不变。

**建议如何迁移？**

<table>
    <tr>
        <td></td>
        <td>以前</td>
        <td>现在</td>
    </tr>
    <tr>
        <td rowspan="2"><code>jvmMain</code> 编译单元的依赖项</td>
<td>

```kotlin
jvm<Scope>
```

</td>
<td>

```kotlin
jvmCompilation<Scope>
```

</td>
    </tr>
    <tr>
<td>

```kotlin
dependencies {
    add("jvmImplementation",
        "foo.bar.baz:1.2.3")
}
```

</td>
<td>

```kotlin
dependencies {
    add("jvmCompilationImplementation",
        "foo.bar.baz:1.2.3")
}
```

</td>
    </tr>
    <tr>
        <td><code>jvmMain</code> 源码集的依赖项</td>
<td colspan="2">

```kotlin
jvmMain<Scope>
```

</td>
    </tr>
    <tr>
        <td><code>jvmTest</code> 编译单元的依赖项</td>
<td>

```kotlin
jvmTest<Scope>
```

</td>
<td>

```kotlin
jvmTestCompilation<Scope>
```

</td>
    </tr>
    <tr>
        <td><code>jvmTest</code> 源码集的依赖项</td>
<td colspan="2">

```kotlin
jvmTest<Scope>
```

</td>
    </tr>
</table>

可用的范围包括 `Api`、`Implementation`、`CompileOnly` 和 `RuntimeOnly`。

**这些变更何时生效？**

从 Kotlin 1.8.0 开始，在硬编码字符串中使用旧配置名会报错。

如需更多信息，请参阅[YouTrack 中的相应问题记录](https://youtrack.jetbrains.com/issue/KT-35916/)。
