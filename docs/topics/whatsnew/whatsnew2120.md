[//]: # (title: Kotlin 2.1.20 新特性)

<web-summary>阅读 Kotlin 2.1.20 版本说明，了解新的语言特性、Kotlin 多平台、JVM、Native、JS 和 Wasm 更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2025 年 3 月 20 日](releases.md#release-history)_

Kotlin 2.1.20 已发布！本次发布的主要亮点如下：

* **K2 编译器更新**：[新版 kapt 和 Lombok 插件更新](#kotlin-k2-compiler)
* **Kotlin 多平台**：[替代 Gradle Application 插件的新 DSL](#kotlin-multiplatform-new-dsl-to-replace-gradle-s-application-plugin)
* **Kotlin/Native**：[支持 Xcode 16.3 并引入新的内联优化](#kotlin-native)
* **Kotlin/Wasm**：[默认启用自定义格式化器、支持 DWARF 并迁移到 Provider API](#kotlin-wasm)
* **Gradle 支持**：[兼容 Gradle 的隔离项目功能并支持自定义发布变体](#gradle)
* **标准库**：[公共原子类型、改进的 UUID 支持和新的时间跟踪功能](#standard-library)
* **Compose 编译器**：[放宽对 `@Composable` 函数的限制及其他更新](#compose-compiler)
* **文档**：[Kotlin 文档的重要改进](#documentation-updates)

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

最新版 IntelliJ IDEA 和 Android Studio 已内置支持 2.1.20 的 Kotlin 插件。
你无须更新 IDE 中的 Kotlin 插件，
只需将构建脚本中的 Kotlin 版本改为 2.1.20。

详情请参阅[更新到新版本](releases.md#update-to-a-new-kotlin-version)。

### 在支持 OSGi 的项目中下载 Kotlin 构件的源码 {id=download-sources-for-kotlin-artifacts-in-projects-with-osgi-support}

`kotlin-osgi-bundle` 库的发行包现在包含其所有依赖项的源码。
IntelliJ IDEA 可以下载这些源码，为 Kotlin 符号提供文档，并改善调试体验。

## Kotlin K2 编译器 {id=kotlin-k2-compiler}

我们在持续改进新一代 Kotlin K2 编译器的插件支持。本次发布更新了新版 kapt
和 Lombok 插件。

### 默认使用新版 kapt 插件 {id=new-default-kapt-plugin}
<primary-label ref="beta"/>

从 Kotlin 2.1.20 开始，所有项目都默认启用 kapt 编译器插件的 K2 实现。

早在 Kotlin 1.9.20 中，JetBrains 团队就推出了基于 K2 编译器的新版 kapt 插件。
此后，我们进一步完善了 K2 kapt 的内部实现，使其行为接近 K1 版本，
同时大幅提升了性能。

如果你在 K2 编译器中使用 kapt 时遇到问题，
可以暂时切换回之前的插件实现。

为此，请在项目的 `gradle.properties` 文件中添加以下选项：

```kotlin
kapt.use.k2=false
```

如有任何问题，请通过[问题跟踪器](https://youtrack.jetbrains.com/issue/KT-71439/K2-kapt-feedback)报告。

### Lombok 编译器插件支持 `@SuperBuilder` 并改进了 `@Builder` {id=lombok-compiler-plugin-support-for-superbuilder-and-updates-on-builder}
<primary-label ref="experimental-general"/>

[Kotlin Lombok 编译器插件](lombok.md)现已支持 `@SuperBuilder` 注解，让你更轻松地为类层次结构创建
构建器。以前，在 Kotlin 中使用 Lombok 时，开发者必须为有继承关系的类手动定义构建器。
使用 `@SuperBuilder` 后，构建器会自动继承超类的字段，
你可以在构造对象时初始化这些字段。

此外，本次更新还包含多项改进和问题修复：

* `@Builder` 注解现在可以用于构造函数，让对象创建更加灵活。详情
  见相应的 [YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-71547)。
* 修复了 Lombok 在 Kotlin 中生成代码时的多个问题，提高了整体兼容性。
  详情见 [GitHub 更新日志](https://github.com/JetBrains/kotlin/releases/tag/v2.1.20)。

有关 `@SuperBuilder` 注解的更多信息，请参阅 [Lombok 官方文档](https://projectlombok.org/features/experimental/SuperBuilder)。

## Kotlin 多平台引入替代 Gradle Application 插件的新 DSL {id=kotlin-multiplatform-new-dsl-to-replace-gradle-s-application-plugin}
<primary-label ref="experimental-opt-in"/>

从 Gradle 8.7 开始，[Application](https://docs.gradle.org/current/userguide/application_plugin.html) 插件
不再与 Kotlin 多平台 Gradle 插件兼容。Kotlin 2.1.20 引入了实验性
DSL 来实现类似的功能。新的 `executable {}` 块可为 JVM 目标配置执行任务和 Gradle
[发行包](https://docs.gradle.org/current/userguide/distribution_plugin.html#distribution_plugin)。

在构建脚本中的 `executable {}` 块之前添加以下 `@OptIn` 注解：

```kotlin
@OptIn(ExperimentalKotlinGradlePluginApi::class)
```

例如：

```kotlin
kotlin {
    jvm {
        @OptIn(ExperimentalKotlinGradlePluginApi::class)
        binaries {
            // Configures a JavaExec task named "runJvm" and a Gradle distribution for the "main" compilation in this target
            executable {
                mainClass.set("foo.MainKt")
            }

            // Configures a JavaExec task named "runJvmAnother" and a Gradle distribution for the "main" compilation
            executable(KotlinCompilation.MAIN_COMPILATION_NAME, "another") {
                // Set a different class
                mainClass.set("foo.MainAnotherKt")
            }

            // Configures a JavaExec task named "runJvmTest" and a Gradle distribution for the "test" compilation
            executable(KotlinCompilation.TEST_COMPILATION_NAME) {
                mainClass.set("foo.MainTestKt")
            }

            // Configures a JavaExec task named "runJvmTestAnother" and a Gradle distribution for the "test" compilation
            executable(KotlinCompilation.TEST_COMPILATION_NAME, "another") {
                mainClass.set("foo.MainAnotherTestKt")
            }
        }
    }
}
```

在此示例中，Gradle 的 [Distribution](https://docs.gradle.org/current/userguide/distribution_plugin.html#distribution_plugin)
插件会在第一个 `executable {}` 块处应用。

如遇问题，请通过[问题跟踪器](https://kotl.in/issue)报告，或在[公开 Slack 频道](https://kotlinlang.slack.com/archives/C19FD9681)告知我们。

## Kotlin/Native {id=kotlin-native}

### 支持 Xcode 16.3 {id=support-for-xcode-163}

从 Kotlin **2.1.21** 开始，Kotlin/Native 编译器支持当时最新的 Xcode 稳定版 Xcode 16.3。
你可以更新 Xcode，继续开发面向 Apple 操作系统的 Kotlin 项目。

2.1.21 版本还修复了相关的 [cinterop 问题](https://youtrack.jetbrains.com/issue/KT-75781/)，该问题曾导致
Kotlin 多平台项目编译失败。

### 新的内联优化 {id=kotlin-native-new-inlining-optimization}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.1.20 在实际生成代码之前新增了一轮内联优化。

Kotlin/Native 编译器新增的这轮内联优化预计比标准 LLVM 内联器表现更好，并能提升
生成代码的运行时性能。

新的内联优化目前处于[实验阶段](components-stability.md#stability-levels-explained)。如需试用，
请使用以下编译器选项：

```none
-Xbinary=preCodegenInlineThreshold=40
```

我们的实验表明，将阈值设为 40 个词法单元（token，即编译器解析的代码单元），可以在编译优化方面
取得较好的平衡。基准测试显示，整体性能因此提升了
9.5%。当然，你也可以尝试其他值。

如果发现二进制文件变大或编译时间变长，请通过 [YouTrack](https://kotl.in/issue) 报告。

## Kotlin/Wasm {id=kotlin-wasm}

本次发布改进了 Kotlin/Wasm 的调试体验和属性用法。开发构建现在默认启用自定义格式化器，
DWARF 调试支持让代码检查更加方便。此外，Provider API 简化了
Kotlin/Wasm 和 Kotlin/JS 中的属性使用方式。

### 默认启用自定义格式化器 {id=custom-formatters-enabled-by-default}

以前，在 Web 浏览器中调试 Kotlin/Wasm 代码时，需要[手动配置](whatsnew21.md#improved-debugging-experience-for-kotlin-wasm)自定义格式化器
来改善调试体验。

在此版本中，开发构建默认启用自定义格式化器，因此无须添加额外的 Gradle
配置。

要使用此功能，只需确保在浏览器的开发者工具中启用了自定义格式化器：

* 在 Chrome DevTools 中，找到 **Settings | Preferences | Console** 下的自定义格式化器复选框：

  ![在 Chrome 中启用自定义格式化器](wasm-custom-formatters-chrome.png){width=400}

* 在 Firefox DevTools 中，找到 **Settings | Advanced settings** 下的自定义格式化器复选框：

  ![在 Firefox 中启用自定义格式化器](wasm-custom-formatters-firefox.png){width=400}

此变更主要影响 Kotlin/Wasm 的开发构建。如果你对生产构建有特定要求，
需要相应调整 Gradle 配置。为此，请在 `wasmJs {}` 块中添加以下编译器选项：

```kotlin
// build.gradle.kts
kotlin {
    wasmJs {
        // ...

        compilerOptions {
            freeCompilerArgs.add("-Xwasm-debugger-custom-formatters")
        }
    }
}
```

### 支持使用 DWARF 调试 Kotlin/Wasm 代码 {id=support-for-dwarf-to-debug-kotlinwasm-code}

Kotlin 2.1.20 为 Kotlin/Wasm 引入了 DWARF（Debugging With Arbitrary Record Format）支持。

Kotlin/Wasm 编译器现在可以将 DWARF 数据嵌入生成的 WebAssembly（Wasm）二进制文件。
许多调试器和虚拟机可以读取这些数据，帮助你了解编译后的代码。

DWARF 主要用于在独立的 Wasm 虚拟机（VM）中调试 Kotlin/Wasm 应用。要使用
此功能，Wasm 虚拟机和调试器都必须支持 DWARF。

有了 DWARF 支持，你可以单步执行 Kotlin/Wasm 应用，检查变量，了解代码的运行情况。要启用
此功能，请使用以下编译器选项：

```bash
-Xwasm-generate-dwarf
```
### 将 Kotlin/Wasm 和 Kotlin/JS 的属性迁移到 Provider API {id=migration-to-provider-api-for-kotlinwasm-and-kotlinjs-properties}

以前，Kotlin/Wasm 和 Kotlin/JS 扩展中的属性都是可变属性（`var`），可以直接在构建脚本中赋值：

```kotlin
the<NodeJsExtension>().version = "2.0.0"
```

现在，这些属性通过 [Provider API](https://docs.gradle.org/current/userguide/properties_providers.html) 公开，
你需要使用 `.set()` 函数赋值：

```kotlin
the<NodeJsEnvSpec>().version.set("2.0.0")
```

Provider API 确保属性值按需计算，并与任务依赖关系正确集成，从而提高构建
性能。

这次变更弃用了直接为属性赋值的方式，请改用 `*EnvSpec` 类，
如 `NodeJsEnvSpec` 和 `YarnRootEnvSpec`。

此外，为避免混淆，我们还移除了多个任务别名：

| 已弃用的任务 | 替代任务 |
|------------------------|-----------------------------------------------------------------|
| `wasmJsRun`            | `wasmJsBrowserDevelopmentRun`                                   |
| `wasmJsBrowserRun`     | `wasmJsBrowserDevelopmentRun`                                   |
| `wasmJsNodeRun`        | `wasmJsNodeDevelopmentRun`                                      |
| `wasmJsBrowserWebpack` | `wasmJsBrowserProductionWebpack` 或 `wasmJsBrowserDistribution` |
| `jsRun`                | `jsBrowserDevelopmentRun`                                       |
| `jsBrowserRun`         | `jsBrowserDevelopmentRun`                                       |
| `jsNodeRun`            | `jsNodeDevelopmentRun`                                          |
| `jsBrowserWebpack` | `jsBrowserProductionWebpack` 或 `jsBrowserDistribution` |

如果你只在构建脚本中使用 Kotlin/JS 或 Kotlin/Wasm，Gradle 会自动处理赋值，无须采取任何措施。

但是，如果你维护的插件基于 Kotlin Gradle 插件，而且没有应用 `kotlin-dsl`，
则必须将属性赋值改为使用 `.set()` 函数。

## Gradle

Kotlin 2.1.20 与 Gradle 7.6.3 至 8.11 完全兼容。你也可以使用更高版本的 Gradle，直至最新
版本。不过，这样做可能会触发弃用警告，且某些新的 Gradle 功能可能无法正常工作。

此版本的 Kotlin 让 Kotlin Gradle 插件兼容 Gradle 的隔离项目功能，还支持
自定义 Gradle 发布变体。

### Kotlin Gradle 插件兼容 Gradle 的隔离项目功能 {id=kotlin-gradle-plugins-compatible-with-gradle-s-isolated-projects}
<primary-label ref="experimental-opt-in"/>

> 该功能在 Gradle 中尚处于 pre-Alpha 阶段，目前不支持 JS 和 Wasm 目标。
> 请仅在 Gradle 8.10 或更高版本中使用此功能，且仅用于评估。
>
{style="warning"}

从 Kotlin 2.1.0 起，你就可以在项目中[试用 Gradle 的隔离项目（Isolated Projects）功能](whatsnew21.md#preview-gradle-s-isolated-projects-in-kotlin-multiplatform)。

以前，试用隔离项目功能前，必须先配置 Kotlin Gradle 插件，让项目兼容
该功能。从 Kotlin 2.1.20 开始，无须再执行这一步。

现在，只需[设置系统属性](https://docs.gradle.org/current/userguide/isolated_projects.html#how_do_i_use_it)即可启用隔离项目功能。

Kotlin Gradle 插件在多平台项目以及仅包含 JVM 或 Android 目标的项目中
均支持 Gradle 的隔离项目功能。

对于多平台项目，如果升级后发现 Gradle 构建存在问题，可以添加以下配置，
停用 Kotlin Gradle 插件的新行为：

```none
kotlin.kmp.isolated-projects.support=disable
```

不过，在多平台项目中使用此 Gradle 属性后，就无法使用隔离项目功能。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-57279/Support-Gradle-Project-Isolation-Feature-for-Kotlin-Multiplatform) 上分享你使用此功能的体验。

### 支持添加自定义 Gradle 发布变体 {id=support-for-adding-custom-gradle-publication-variants}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.1.20 支持添加自定义 [Gradle 发布变体](https://docs.gradle.org/current/userguide/variant_attributes.html)。
此功能适用于多平台项目和以 JVM 为目标的项目。

> 此功能不能用于修改现有 Gradle 变体。
>
{style="note"}

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请使用 `@OptIn(ExperimentalKotlinGradlePluginApi::class)` 注解。

要添加自定义 Gradle 发布变体，请调用 `adhocSoftwareComponent()` 函数。该函数返回一个
[`AdhocComponentWithVariants`](https://docs.gradle.org/current/javadoc/org/gradle/api/component/AdhocComponentWithVariants.html)
实例，你可以在 Kotlin DSL 中配置它：

```kotlin
plugins {
    // Only JVM and Multiplatform are supported
    kotlin("jvm")
    // or
    kotlin("multiplatform")
}


kotlin {
    @OptIn(ExperimentalKotlinGradlePluginApi::class)
    publishing {
        // Returns an instance of AdhocSoftwareComponent
        adhocSoftwareComponent()
        // Alternatively, you can configure AdhocSoftwareComponent in the DSL block as follows
        adhocSoftwareComponent {
            // Add your custom variants here using the AdhocSoftwareComponent API
        }
    }
}
```

> 有关变体的更多信息，请参阅 Gradle 的[自定义发布指南](https://docs.gradle.org/current/userguide/publishing_customization.html)。
>
{style="tip"}

## 标准库 {id=standard-library}

本次发布为标准库引入了新的实验性功能，包括公共原子类型、改进的 UUID 支持
和新的时间跟踪功能。

### 公共原子类型 {id=common-atomic-types}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.1.20 在标准库的 `kotlin.concurrent.atomics`
包中引入了公共原子类型，方便你编写与平台无关的共享代码来执行线程安全的操作。这样，
Kotlin 多平台项目无须在多个源码集中重复编写依赖原子操作的逻辑，简化了开发。

`kotlin.concurrent.atomics` 包及其属性处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请使用 `@OptIn(ExperimentalAtomicApi::class)` 注解或编译器选项 `-opt-in=kotlin.ExperimentalAtomicApi`。

以下示例展示了如何使用 `AtomicInt` 安全地统计多个线程已处理的项目数：

```kotlin
// Imports the necessary libraries
import kotlin.concurrent.atomics.*
import kotlinx.coroutines.*

//sampleStart
@OptIn(ExperimentalAtomicApi::class)
suspend fun main() {
    // Initializes the atomic counter for processed items
    var processedItems = AtomicInt(0)
    val totalItems = 100
    val items = List(totalItems) { "item$it" }
    // Splits the items into chunks for processing by multiple coroutines
    val chunkSize = 20
    val itemChunks = items.chunked(chunkSize)
    coroutineScope {
        for (chunk in itemChunks) {
            launch {
                for (item in chunk) {
                    println("Processing $item in thread ${Thread.currentThread()}")
                    processedItems += 1 // Increment counter atomically
                }
            }
         }
    }
//sampleEnd
    // Prints the total number of processed items
    println("Total processed items: ${processedItems.load()}")
}
```
{validate="false" kotlin-runnable="true" kotlin-min-compiler-version="2.1.20"}

为方便 Kotlin 原子类型与 Java 的 [`java.util.concurrent.atomic`](https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/atomic/package-summary.html)
原子类型互操作，API 提供了 `.asJavaAtomic()` 和 `.asKotlinAtomic()` 扩展函数。在 JVM 上，Kotlin
原子类型和 Java 原子类型在运行时是同一类型，因此
两者可以相互转换，不会产生任何额外开销。

以下示例展示了如何配合使用 Kotlin 和 Java 的原子类型：

```kotlin
// Imports the necessary libraries
import kotlin.concurrent.atomics.*
import java.util.concurrent.atomic.*

//sampleStart
@OptIn(ExperimentalAtomicApi::class)
fun main() {
    // Converts Kotlin's AtomicInt to Java's AtomicInteger
    val kotlinAtomic = AtomicInt(42)
    val javaAtomic: AtomicInteger = kotlinAtomic.asJavaAtomic()
    println("Java atomic value: ${javaAtomic.get()}")
    // Java atomic value: 42

    // Converts Java's AtomicInteger back to Kotlin's AtomicInt
    val kotlinAgain: AtomicInt = javaAtomic.asKotlinAtomic()
    println("Kotlin atomic value: ${kotlinAgain.load()}")
    // Kotlin atomic value: 42
}
//sampleEnd
```
{validate="false" kotlin-runnable="true" kotlin-min-compiler-version="2.1.20"}

### UUID 解析、格式化和可比较性的变化 {id=changes-in-uuid-parsing-formatting-and-comparability}
<primary-label ref="experimental-opt-in"/>

JetBrains 团队将继续改进[标准库在 2.0.20 中引入的 UUID 支持](whatsnew2020.md#support-for-uuids-in-the-common-kotlin-standard-library)。

此前，`parse()` 函数只接受带连字符的十六进制格式的 UUID。从 Kotlin 2.1.20 开始，
`parse()` 可以解析带连字符和不带连字符的_两种_十六进制格式。

本次发布还引入了专门处理带连字符的十六进制格式的函数：

* `parseHexDash()` 从带连字符的十六进制格式解析 UUID。
* `toHexDashString()` 将 `Uuid` 转换为带连字符的十六进制格式的 `String`（功能与 `toString()` 相同）。

这些函数的用法类似于 [`parseHex()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/parse-hex.html)
和 [`toHexString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/to-hex-string.html)。后两个函数
是之前为纯十六进制格式引入的。明确区分解析和格式化函数的名称，有助于
提升代码的可读性和 UUID 的使用体验。

Kotlin 的 UUID 现在实现了 `Comparable` 接口。从 Kotlin 2.1.20 开始，你可以直接比较 `Uuid`
类型的值并对其排序。你可以使用 `<` 和 `>` 运算符，以及仅适用于
`Comparable` 类型或其集合的标准库扩展（如 `sorted()`），也可以将 UUID 传给任何
要求实现 `Comparable` 接口的函数或 API。

请注意，标准库对 UUID 的支持仍处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请使用 `@OptIn(ExperimentalUuidApi::class)` 注解或编译器选项 `-opt-in=kotlin.uuid.ExperimentalUuidApi`：

```kotlin
import kotlin.uuid.ExperimentalUuidApi
import kotlin.uuid.Uuid

//sampleStart
@OptIn(ExperimentalUuidApi::class)
fun main() {
    // parse() accepts a UUID in a plain hexadecimal format
    val uuid = Uuid.parse("550e8400e29b41d4a716446655440000")

    // Converts it to the hex-and-dash format
    val hexDashFormat = uuid.toHexDashString()
 
    // Outputs the UUID in the hex-and-dash format
    println(hexDashFormat)

    // Outputs UUIDs in ascending order
    println(
        listOf(
            uuid,
            Uuid.parse("780e8400e29b41d4a716446655440005"),
            Uuid.parse("5ab88400e29b41d4a716446655440076")
        ).sorted()
    )
   }
//sampleEnd
```
{validate="false" kotlin-runnable="true" kotlin-min-compiler-version="2.1.20"}

### 新的时间跟踪功能 {id=new-time-tracking-functionality}
<primary-label ref="experimental-opt-in"/>

从 Kotlin 2.1.20 开始，标准库支持表示某个时间点。此前，
只有 Kotlin 官方库 [`kotlinx-datetime`](https://kotlinlang.org/api/kotlinx-datetime/) 提供
这项功能。

标准库引入了 `kotlinx.datetime.Clock` 接口，
将其命名为 [`kotlin.time.Clock`](https://kotlinlang.org/api/core/2.1/kotlin-stdlib/kotlin.time/-clock/)，并将 `kotlinx.datetime.Instant`
类引入为 [`kotlin.time.Instant`](https://kotlinlang.org/api/core/2.1/kotlin-stdlib/kotlin.time/-instant/)。这些概念很适合放在标准库的 `time` 包中，因为
它们只涉及时间点。更复杂的日历和时区功能仍由
`kotlinx-datetime` 提供。

如果你需要精确跟踪时间，无须考虑时区或日期，`Instant` 和 `Clock` 就很有用。例如，
可以用它们记录带时间戳的事件、测量两个时间点之间的时长，或为系统进程
获取当前时刻。

为了与其他语言互操作，还提供了以下转换函数：

* [`.toKotlinInstant()`](https://kotlinlang.org/api/core/2.1/kotlin-stdlib/kotlin.time/to-kotlin-instant.html) 将时间值转换为 `kotlin.time.Instant` 实例。
* [`.toJavaInstant()`](https://kotlinlang.org/api/core/2.1/kotlin-stdlib/kotlin.time/to-java-instant.html) 将 `kotlin.time.Instant` 值转换为 `java.time.Instant` 值。
* [`Instant.toJSDate()`](https://kotlinlang.org/api/core/2.1/kotlin-stdlib/kotlin.time/to-j-s-date.html) 将 `kotlin.time.Instant` 值转换为 JS 的 `Date` 类实例。此转换
  会损失精度，因为 JS 表示日期时的精度为毫秒，而 Kotlin 可精确到纳秒。

标准库的新时间功能仍处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请使用 `@OptIn(ExperimentalTime::class)` 注解：

```kotlin
import kotlin.time.*

@OptIn(ExperimentalTime::class)
fun main() {

    // Get the current moment in time
    val currentInstant = Clock.System.now()
    println("Current time: $currentInstant")

    // Find the difference between two moments in time
    val pastInstant = Instant.parse("2023-01-01T00:00:00Z")
    val duration = currentInstant - pastInstant

    println("Time elapsed since 2023-01-01: $duration")
}
```
{validate="false" kotlin-runnable="true" kotlin-min-compiler-version="2.1.20"}

实现详情见这份 [KEEP 提案](https://github.com/Kotlin/KEEP/pull/387/files)。

## Compose 编译器 {id=compose-compiler}

在 2.1.20 中，Compose 编译器放宽了先前版本对 `@Composable` 函数施加的部分限制。
此外，Compose 编译器 Gradle 插件现在默认包含源代码信息，使所有平台的行为
与 Android 保持一致。

### 支持在 open `@Composable` 函数中使用带默认值的形参 {id=support-for-parameters-with-default-values-in-open-composable-functions}

以前，编译器会限制在 open `@Composable` 函数中使用带默认值的形参，因为生成的代码有误，
会在运行时崩溃。该问题现已解决，使用 Kotlin 2.1.20 或更高版本时，
这类形参已获得完整支持。

Compose 编译器在 [1.5.8 版本](https://developer.android.com/jetpack/androidx/releases/compose-compiler#1.5.8)之前允许在 open 函数中使用带默认值的形参，
因此具体的支持情况取决于项目配置：

* 如果使用 Kotlin 2.1.20 或更高版本编译 open 可组合函数，编译器会为带默认值的形参生成正确的包装函数。
  这些包装函数中包含与 1.5.8 之前的二进制文件兼容的版本，因此下游库
  也能使用该 open 函数。
* 如果使用低于 2.1.20 的 Kotlin 版本编译 open 可组合函数，Compose 会采用兼容模式，
  可能导致运行时崩溃。使用兼容模式时，编译器会发出警告，提示
  潜在问题。

### 允许 final 重写函数重新启动 {id=final-overridden-functions-are-allowed-to-be-restartable}

在 [2.1.0 版本中，虚函数被强制设为不可重启](whatsnew21.md#changes-to-open-and-overridden-composable-functions)。这里的虚函数指对 `open` 和 `abstract` 函数的重写，包括接口中的函数。
现在，如果函数是 final 类的成员或本身标记为 `final`，就不再受此限制，
可以照常重启或跳过。

升级到 Kotlin 2.1.20 后，受影响函数的行为可能会有所变化。若要强制保留前一版本
不可重启的行为，请为函数添加 `@NonRestartableComposable` 注解。

### 从公开 API 中移除 `ComposableSingletons` {id=composablesingletons-removed-from-public-api}

`ComposableSingletons` 是 Compose 编译器在优化 `@Composable` lambda 表达式时创建的类。对于
不捕获任何形参的 lambda 表达式，编译器只分配一次实例，并将其缓存在该类的属性中，从而减少运行时的内存分配。
生成的类具有内部可见性，仅用于优化编译单元
（通常是一个文件）内部的 lambda 表达式。

然而，这项优化此前也应用于 `inline` 函数体，导致 lambda 单例
暴露在公开 API 中。为解决此问题，从 2.1.20 开始，内联函数中的 `@Composable` lambda 表达式
不再优化为单例。同时，为了与采用旧模式编译的模块保持二进制兼容，
Compose 编译器仍会为内联函数生成单例类和 lambda 表达式。

### 默认包含源代码信息 {id=source-information-included-by-default}

Compose 编译器 Gradle 插件在 Android 上已默认启用[包含源代码信息](https://kotlinlang.org/api/kotlin-gradle-plugin/compose-compiler-gradle-plugin/org.jetbrains.kotlin.compose.compiler.gradle/-compose-compiler-gradle-plugin-extension/include-source-information.html)
功能。从 Kotlin 2.1.20 开始，所有平台都将默认启用该功能。

请检查你是否已通过 `freeCompilerArgs` 设置此选项。如果同时使用该插件，
选项实际上会被设置两次，可能导致构建失败。

## 破坏性变更和弃用项 {id=breaking-changes-and-deprecations}

* 为了让 Kotlin 多平台适应 Gradle 即将引入的变更，我们正在逐步淘汰 `withJava()` 函数。
  [现在默认创建 Java 源码集](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#java-source-sets-created-by-default)。如果使用 [Java 测试夹具](https://docs.gradle.org/current/userguide/java_testing.html#sec:java_test_fixtures) Gradle 插件，
  请直接升级到 [Kotlin 2.1.21](releases.md#release-history)，避免兼容性问题。
* JetBrains 团队正在继续推进 `kotlin-android-extensions` 插件的弃用工作。如果尝试在
  项目中使用该插件，现在会出现配置错误，且不会执行任何插件代码。
* Kotlin Gradle 插件已移除旧版 `kotlin.incremental.classpath.snapshot.enabled` 属性。
  以前，这个属性可用于在 JVM 上回退到内置 ABI 快照。现在，插件采用
  其他方法识别并避免不必要的重新编译，因此不再需要该属性。

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下值得关注的变化：

### 改版和新增的页面 {id=revamped-and-new-pages}

* [Kotlin 路线图](roadmap.md)介绍了 Kotlin 语言和生态系统演进的最新优先事项。
* [Gradle 最佳实践](gradle-best-practices.md)介绍了优化 Gradle
  构建和提升性能的关键做法。
* [Compose 多平台和 Jetpack Compose](https://kotlinlang.org/docs/multiplatform/compose-multiplatform-and-jetpack-compose.html)
   概述了这两个 UI 框架的关系。
* [Kotlin 多平台和 Flutter](https://kotlinlang.org/docs/multiplatform/kotlin-multiplatform-flutter.html)
  比较了这两个热门的跨平台框架。
* [与 C 互操作](native-c-interop.md)详细介绍了 Kotlin 与 C 的互操作性。
* [数字](numbers.md)介绍了 Kotlin 中表示数字的各种类型。

### 新增和更新的教程 {id=new-and-updated-tutorials}

* [将库发布到 Maven Central](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-libraries.html)
  介绍了如何将 KMP 库构件发布到最常用的 Maven 仓库。
* [将 Kotlin/Native 用作动态库](native-dynamic-libraries.md)介绍了如何创建 Kotlin 动态库。
* [将 Kotlin/Native 用作 Apple 框架](apple-framework.md)介绍了如何创建自己的框架，并在 macOS 和 iOS 的
  Swift/Objective-C 应用中使用 Kotlin/Native 代码。

## 如何更新到 Kotlin 2.1.20 {id=how-to-update-to-kotlin-2120}

从 IntelliJ IDEA 2023.3 和 Android Studio Iguana (2023.2.1) Canary 15 开始，Kotlin 插件
随 IDE 一同发布。这意味着你无法再从 JetBrains Marketplace 安装该插件。

要更新到新版 Kotlin，请在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)
改为 2.1.20。
