[//]: # (title: Kotlin 1.5.30 新特性)

<web-summary>阅读 Kotlin 1.5.30 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2021 年 8 月 24 日](releases.md#release-history)_

Kotlin 1.5.30 更新了语言特性，提供了未来变更的预览，改进了平台支持和开发工具，还新增了一些标准库函数。

主要改进包括：
* 语言特性更新，包括实验性的 `when` 语句穷尽性检查、显式选择加入机制的变更等
* 原生支持 Apple 芯片
* Kotlin/JS IR 后端进入 Beta 阶段
* 改善 Gradle 插件的使用体验

也可以阅读[发布公告](https://blog.jetbrains.com/kotlin/2021/08/kotlin-1-5-30-released/)或观看以下视频，快速了解这些变化：

<video src="https://www.youtube.com/v/rNbb3A9IdOo" title="Kotlin 1.5.30"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 语言特性 {id=language-features}

Kotlin 1.5.30 提供了后续语言变更的预览，并改进了显式选择加入机制和类型推断：
* [对密封类型和布尔类型的 when 语句进行穷尽性检查](#exhaustive-when-statements-for-sealed-and-boolean-subjects)
* [使用挂起函数类型作为超类型](#suspending-functions-as-supertypes)
* [隐式使用实验性 API 也需要显式选择加入](#requiring-opt-in-on-implicit-usages-of-experimental-apis)
* [在不同目标上使用选择加入要求注解的规则变更](#changes-to-using-opt-in-requirement-annotations-with-different-targets)
* [改进递归泛型类型的类型推断](#improvements-to-type-inference-for-recursive-generic-types)
* [取消构建器推断限制](#eliminating-builder-inference-restrictions)

### 对密封类型和布尔类型的 when 语句进行穷尽性检查 {id=exhaustive-when-statements-for-sealed-and-boolean-subjects}

> 对穷尽式 when 语句的支持处于[实验阶段](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-12380) 反馈。
>
{style="warning"}

_穷尽式_ [`when`](control-flow.md#when-expressions-and-statements) 语句的分支覆盖主体表达式所有可能的类型或值，也可以只列出部分类型，再用 `else` 分支覆盖其余情况。

我们计划禁止不穷尽的 `when` 语句，使其行为与 `when` 表达式一致。为便于平稳迁移，现在可以配置编译器，在以密封类或布尔值为判断对象的 `when` 语句未覆盖所有情况时发出警告。Kotlin 1.6 将默认发出这些警告，后续版本则会将其提升为错误。

> 对于枚举类型，编译器已经会发出警告。
>
{style="note"}

```kotlin
sealed class Mode {
    object ON : Mode()
    object OFF : Mode()
}

fun main() {
    val x: Mode = Mode.ON
    when (x) { 
        Mode.ON -> println("ON")
    }
// WARNING: Non exhaustive 'when' statements on sealed classes/interfaces 
// will be prohibited in 1.7, add an 'OFF' or 'else' branch instead

    val y: Boolean = true
    when (y) {  
        true -> println("true")
    }
// WARNING: Non exhaustive 'when' statements on Booleans will be prohibited 
// in 1.7, add a 'false' or 'else' branch instead
}
```

要在 Kotlin 1.5.30 中启用此特性，请使用语言版本 `1.6`。也可以启用[渐进模式](whatsnew13.md#progressive-mode)，将这些警告提升为错误。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets.all {
        languageSettings.apply {
            languageVersion = "1.6"
            //progressiveMode = true // false by default
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets.all {
        languageSettings {
            languageVersion = '1.6'
            //progressiveMode = true // false by default
        }
    }
}
```

</tab>
</tabs>

### 使用挂起函数类型作为超类型 {id=suspending-functions-as-supertypes}

> 使用挂起函数类型作为超类型是[实验性特性](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-18707) 反馈。
>
{style="warning"}

Kotlin 1.5.30 提供了将 `suspend` 函数类型用作超类型的预览功能，目前仍有一些限制。

```kotlin
class MyClass: suspend () -> Unit {
    override suspend fun invoke() { TODO() }
}
```

要启用此特性，请使用 `-language-version 1.6` 编译器选项：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets.all {
        languageSettings.apply {
            languageVersion = "1.6"
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets.all {
        languageSettings {
            languageVersion = '1.6'
        }
    }
}
```

</tab>
</tabs>

此特性有以下限制：
* 不能同时将普通函数类型和 `suspend` 函数类型用作超类型。这与 JVM 后端实现 `suspend` 函数类型的方式有关。在 JVM 后端中，挂起函数类型表示为带有标记接口的普通函数类型。仅凭标记接口无法区分哪些父接口表示挂起函数，哪些表示普通函数。
* 不能将多个 `suspend` 函数类型用作超类型。涉及类型检查时，也不能同时将多个普通函数类型用作超类型。

### 隐式使用实验性 API 也需要显式选择加入 {id=requiring-opt-in-on-implicit-usages-of-experimental-apis}

> 选择加入要求机制处于[实验阶段](components-stability.md)，随时可能变化。[了解如何显式选择加入](opt-in-requirements.md)。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

库作者可以将实验性 API 标记为[需要显式选择加入](opt-in-requirements.md#create-opt-in-requirement-annotations)，提醒用户该 API 仍处于实验阶段。使用此 API 时，编译器会发出警告或报告错误，只有在用户[明确同意](opt-in-requirements.md#opt-in-to-api)后才会停止报告。

在 Kotlin 1.5.30 中，只要声明的签名包含实验性类型，编译器就会将整个声明视为实验性的。也就是说，隐式使用实验性 API 也需要显式选择加入。例如，如果函数的返回类型被标记为实验性 API，即使函数声明本身没有显式标记这一要求，使用该函数时也必须选择加入。

```kotlin
// Library code

@RequiresOptIn(message = "This API is experimental.")
@Retention(AnnotationRetention.BINARY)
@Target(AnnotationTarget.CLASS)
annotation class MyDateTime // Opt-in requirement annotation

@MyDateTime
class DateProvider // A class requiring opt-in

// Client code

// Warning: experimental API usage
fun createDateSource(): DateProvider { /* ... */ }

fun getDate(): Date {
    val dateSource = createDateSource() // Also warning: experimental API usage
    // ... 
}
```

详细了解[选择加入要求](opt-in-requirements.md)。

### 在不同目标上使用选择加入要求注解的规则变更 {id=changes-to-using-opt-in-requirement-annotations-with-different-targets}

> 选择加入要求机制处于[实验阶段](components-stability.md)，随时可能变化。[了解如何显式选择加入](opt-in-requirements.md)。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin 1.5.30 为在不同[目标](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-target/)上使用和声明选择加入要求注解引入了新规则。对于编译时难以切实处理的用法，编译器现在会报错。具体规则如下：
* 在使用处，禁止使用选择加入要求注解标记局部变量和值形参。
* 只有被重写的原声明也带有标记时，才可以标记重写声明。
* 禁止标记幕后字段和 getter。可以改为标记对应属性。
* 声明选择加入要求注解时，禁止将注解目标设为 `TYPE` 或 `TYPE_PARAMETER`。

详细了解[选择加入要求](opt-in-requirements.md)。

### 改进递归泛型类型的类型推断 {id=improvements-to-type-inference-for-recursive-generic-types}

Kotlin 和 Java 都允许定义递归泛型类型，即在类型形参中引用自身的泛型类型。在 Kotlin 1.5.30 中，对于递归泛型，编译器可以仅根据相应类型形参的上界推断出类型实参。这样就能使用多种基于递归泛型类型的设计模式，Java 中常用这些模式设计构建器 API。

```kotlin
// Kotlin 1.5.20
val containerA = PostgreSQLContainer<Nothing>(DockerImageName.parse("postgres:13-alpine")).apply {
    withDatabaseName("db")
    withUsername("user")
    withPassword("password")
    withInitScript("sql/schema.sql")
}

// Kotlin 1.5.30
val containerB = PostgreSQLContainer(DockerImageName.parse("postgres:13-alpine"))
    .withDatabaseName("db")
    .withUsername("user")
    .withPassword("password")
    .withInitScript("sql/schema.sql")
```

可以传入 `-Xself-upper-bound-inference` 或 `-language-version 1.6` 编译器选项启用此项改进。更多新支持的用法示例见[这条 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-40804)。

### 取消构建器推断限制 {id=eliminating-builder-inference-restrictions}

构建器推断是一种特殊的类型推断方式，可以根据 lambda 实参内部其他调用提供的类型信息，推断外层调用的类型实参。调用 [`buildList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-list.html) 或 [`sequence()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/sequence.html) 等泛型构建器函数时，这一机制很有用，例如 `buildList { add("string") }`。

此前，在这类 lambda 实参中，构建器推断正在推断的类型信息只能提供给编译器，无法在代码中使用。例如，如果没有显式指定类型实参，就无法在 `buildList()` 的 lambda 实参中调用 [`get()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/get.html)。

Kotlin 1.5.30 提供了 `-Xunrestricted-builder-inference` 编译器选项来取消这些限制。添加该选项后，就能在泛型构建器函数的 lambda 实参中使用以前禁止的调用：

```kotlin
@kotlin.ExperimentalStdlibApi
val list = buildList {
    add("a")
    add("b")
    set(1, null)
    val x = get(1)
    if (x != null) {
        removeAt(1)
    }
}

@kotlin.ExperimentalStdlibApi
val map = buildMap {
    put("a", 1)
    put("b", 1.1)
    put("c", 2f)
}
```

也可以通过 `-language-version 1.6` 编译器选项启用此特性。

## Kotlin/JVM

Kotlin 1.5.30 为 Kotlin/JVM 带来了以下新功能：
* [实例化注解类](#instantiation-of-annotation-classes)
* [改进可空性注解的支持配置](#improved-nullability-annotation-support-configuration)

有关 JVM 平台上 Kotlin Gradle 插件的更新，请参阅 [Gradle](#gradle) 一节。

### 实例化注解类 {id=instantiation-of-annotation-classes}

> 实例化注解类是[实验性特性](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-45395) 反馈。
>
{style="warning"}

从 Kotlin 1.5.30 开始，可以在任意代码中调用[注解类](annotations.md)的构造函数来创建实例。此功能适用于 Java 中通过实现注解接口来解决的同类场景。

```kotlin
annotation class InfoMarker(val info: String)

fun processInfo(marker: InfoMarker) = ...

fun main(args: Array<String>) {
    if (args.size != 0)
        processInfo(getAnnotationReflective(args))
    else
        processInfo(InfoMarker("default"))
}
```

使用 `-language-version 1.6` 编译器选项即可启用此功能。现有的注解类限制仍然适用，例如参数必须声明为 `val`，且不能定义次构造函数以外的成员。

在[这份 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/annotation-instantiation.md)中详细了解注解类的实例化。

### 改进可空性注解的支持配置 {id=improved-nullability-annotation-support-configuration}

Kotlin 编译器能够读取多种[可空性注解](java-interop.md#nullability-annotations)，从 Java 获取可空性信息。这样，在 Kotlin 中调用 Java 代码时，编译器就能报告可空性不匹配的问题。

从 Kotlin 1.5.30 开始，可以针对特定类型的可空性注解配置编译器如何报告可空性不匹配。使用编译器选项 `-Xnullability-annotations=@<package-name>:<report-level>`，在参数中指定可空性注解所在包的全限定名及以下报告级别之一：
* `ignore`：忽略可空性不匹配。
* `warn`：发出警告。
* `strict`：报告错误。

请查看[受支持的可空性注解的完整列表](java-interop.md#nullability-annotations)及其所在包的全限定名。

例如，要为新支持的 [RxJava](https://github.com/ReactiveX/RxJava) 3 可空性注解启用错误报告，请使用 `-Xnullability-annotations=@io.reactivex.rxjava3.annotations:strict`。默认情况下，这类可空性不匹配只会触发警告。

## Kotlin/Native

Kotlin/Native 获得了多项更新和改进：
* [支持 Apple 芯片](#apple-silicon-support)
* [改进 CocoaPods Gradle 插件的 Kotlin DSL](#improved-kotlin-dsl-for-the-cocoapods-gradle-plugin)
* [实验性支持与 Swift 5.5 的 async/await 互操作](#experimental-interoperability-with-swift-5-5-async-await)
* [改进对象和伴生对象到 Swift 和 Objective-C 的映射](#improved-swift-objective-c-mapping-for-objects-and-companion-objects)
* [弃用 MinGW 目标平台上不使用导入库直接链接 DLL 的方式](#deprecation-of-linkage-against-dlls-without-import-libraries-for-mingw-targets)

### 支持 Apple 芯片 {id=apple-silicon-support}

Kotlin 1.5.30 引入了对 [Apple 芯片](https://support.apple.com/en-us/HT211814)的原生支持。

以前，在搭载 Apple 芯片的主机上使用 Kotlin/Native 编译器和工具需要 [Rosetta 转译环境](https://developer.apple.com/documentation/apple-silicon/about-the-rosetta-translation-environment)。从 Kotlin 1.5.30 开始，编译器和工具可以直接在 Apple 芯片硬件上运行，无需额外操作。

我们还引入了以下新目标，使 Kotlin 代码可以在 Apple 芯片上原生运行：
* `macosArm64`
* `iosSimulatorArm64`
* `watchosSimulatorArm64`
* `tvosSimulatorArm64`

使用 Intel 处理器或 Apple 芯片的主机都支持这些新目标。已有的所有目标也都可在 Apple 芯片主机上使用。

请注意，在 1.5.30 中，`kotlin-multiplatform` Gradle 插件仅为 Apple 芯片目标提供基本支持。具体来说，`ios`、`tvos` 和 `watchos` 这些目标快捷函数还不包含新的模拟器目标。
我们会继续改善新目标的使用体验。

### 改进 CocoaPods Gradle 插件的 Kotlin DSL {id=improved-kotlin-dsl-for-the-cocoapods-gradle-plugin}

#### Kotlin/Native 框架的新参数 {id=new-parameters-for-kotlinnative-frameworks}

Kotlin 1.5.30 改进了用于配置 Kotlin/Native 框架的 CocoaPods Gradle 插件 DSL。现在，除了框架名称，还可以在 Pod 配置中设置以下参数：
* 指定生成动态框架还是静态框架
* 显式启用依赖项导出
* 启用位码嵌入

要使用新 DSL，请将项目更新到 Kotlin 1.5.30，并在 `build.gradle(.kts)` 文件的 `cocoapods` 部分指定参数：

```kotlin
cocoapods {
    frameworkName = "MyFramework" // This property is deprecated 
    // and will be removed in future versions
    // New DSL for framework configuration:
    framework {
        // All Framework properties are supported
        // Framework name configuration. Use this property instead of 
        // deprecated 'frameworkName'
        baseName = "MyFramework"
        // Dynamic framework support
        isStatic = false
        // Dependency export
        export(project(":anotherKMMModule"))
        transitiveExport = false // This is default.
        // Bitcode embedding
        embedBitcode(BITCODE)
    }
}
```

#### 支持自定义 Xcode 配置名称 {id=support-custom-names-for-xcode-configuration}

Kotlin CocoaPods Gradle 插件支持自定义 Xcode 构建配置名称。如果你在 Xcode 中为构建配置使用了 `Staging` 等特殊名称，也可以利用这项功能。

要指定自定义名称，请在 `build.gradle(.kts)` 文件的 `cocoapods` 部分使用 `xcodeConfigurationToNativeBuildType` 参数：

```kotlin
cocoapods {
    // Maps custom Xcode configuration to NativeBuildType
    xcodeConfigurationToNativeBuildType["CUSTOM_DEBUG"] = NativeBuildType.DEBUG
    xcodeConfigurationToNativeBuildType["CUSTOM_RELEASE"] = NativeBuildType.RELEASE
}
```

此参数不会出现在 Podspec 文件中。Xcode 启动 Gradle 构建流程时，Kotlin CocoaPods Gradle 插件会选择相应的原生构建类型。

> 默认支持 `Debug` 和 `Release` 配置，无需显式声明。
>
{style="note"}

### 实验性支持与 Swift 5.5 的 async/await 互操作 {id=experimental-interoperability-with-swift-5-5-async-await}

> 与 Swift async/await 的并发互操作处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-47610) 反馈。
>
{style="warning"}

我们在 [1.4.0 中增加了从 Objective-C 和 Swift 调用 Kotlin 挂起函数的支持](whatsnew14.md#support-for-kotlin-s-suspending-functions-in-swift-and-objective-c)，现在继续改进这一功能，以支持 Swift 5.5 引入的[使用 `async` 和 `await` 修饰符的并发编程](https://github.com/apple/swift-evolution/blob/main/proposals/0296-async-await.md)。

对于返回类型可空的挂起函数，Kotlin/Native 编译器现在会在生成的 Objective-C 头文件中写入 `_Nullable_result` 特性。这样，在 Swift 中就能将它们作为可空性正确的 `async` 函数调用。

此特性仍处于实验阶段，将来可能受到 Kotlin 和 Swift 两方面变化的影响。目前提供的预览版仍有一些限制，欢迎在[这条 YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-47610)中查看最新进展并反馈意见。

### 改进对象和伴生对象到 Swift 和 Objective-C 的映射 {id=improved-swift-objective-c-mapping-for-objects-and-companion-objects}

现在，原生 iOS 开发者可以用更符合习惯的方式获取对象和伴生对象。例如，假设 Kotlin 中有以下对象：

```kotlin
object MyObject {
    val x = "Some value"
}

class MyClass {
    companion object {
        val x = "Some value"
    }
}
```

在 Swift 中，可以通过 `shared` 和 `companion` 属性访问它们：

```swift
MyObject.shared
MyObject.shared.x
MyClass.companion
MyClass.Companion.shared
```

详细了解 [Swift 和 Objective-C 互操作](native-objc-interop.md)。

### 弃用 MinGW 目标平台上不使用导入库直接链接 DLL 的方式 {id=deprecation-of-linkage-against-dlls-without-import-libraries-for-mingw-targets}

[LLD](https://lld.llvm.org/) 是 LLVM 项目中的链接器。与默认的 ld.bfd 相比，它具备多项优势，尤其是性能更好，因此我们计划在 Kotlin/Native 的 MinGW 目标上采用 LLD。

不过，最新稳定版 LLD 在 MinGW（Windows）目标上不支持直接链接 DLL，需要使用[导入库](https://stackoverflow.com/questions/3573475/how-does-the-import-library-work-details/3573527#3573527)。虽然 Kotlin/Native 1.5.30 尚不要求提供导入库，但我们添加了一条警告，提醒你直接链接 DLL 与将来 MinGW 的默认链接器 LLD 不兼容。

欢迎在[这条 YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-47605)中分享你对切换到 LLD 链接器的看法和顾虑。

## Kotlin Multiplatform

1.5.30 为 Kotlin Multiplatform 带来了以下重要更新：
* [在共享原生代码中使用自定义 `cinterop` 库](#ability-to-use-custom-cinterop-libraries-in-shared-native-code)
* [支持 XCFramework](#support-for-xcframeworks)
* [Android 构件的新默认发布配置](#new-default-publishing-setup-for-android-artifacts)

### 在共享原生代码中使用自定义 cinterop 库 {id=ability-to-use-custom-cinterop-libraries-in-shared-native-code}

Kotlin Multiplatform 提供了[在共享源码集中使用平台相关互操作库的选项](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#connect-platform-specific-libraries)。在 1.5.30 之前，此选项仅适用于 Kotlin/Native 发行包随附的[平台库](native-platform-libs.md)。从 1.5.30 开始，也可以使用自定义 `cinterop` 库。要启用此功能，请在 `gradle.properties` 中添加 `kotlin.mpp.enableCInteropCommonization=true` 属性：

```none
kotlin.mpp.enableGranularSourceSetsMetadata=true
kotlin.native.enableDependencyPropagation=false
kotlin.mpp.enableCInteropCommonization=true
```

### 支持 XCFramework {id=support-for-xcframeworks}

所有 Kotlin Multiplatform 项目现在都支持将 XCFramework 作为输出格式。Apple 引入 XCFramework 来替代通用（fat）框架。借助 XCFramework，你可以：
* 将适用于所有目标平台和架构的代码打包在一起。
* 将应用发布到 App Store 前，无需手动移除所有不需要的架构。

如果希望在 Apple M1 上同时为真机和模拟器使用 Kotlin 框架，XCFramework 会很有用。

要使用 XCFramework，请更新 `build.gradle(.kts)` 脚本：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.plugin.mpp.apple.XCFramework

plugins {
    kotlin("multiplatform")
}

kotlin {
    val xcf = XCFramework()
  
    ios {
        binaries.framework {
            baseName = "shared"
            xcf.add(this)
        }
    }
    watchos {
        binaries.framework {
            baseName = "shared"
            xcf.add(this)
        }
    }
    tvos {
        binaries.framework {
            baseName = "shared"
            xcf.add(this)
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.plugin.mpp.apple.XCFrameworkConfig

plugins {
    id 'org.jetbrains.kotlin.multiplatform'
}

kotlin {
    def xcf = new XCFrameworkConfig(project)

    ios {
        binaries.framework {
            baseName = "shared"
            xcf.add(it)
        }
    }
    watchos {
        binaries.framework {
            baseName = "shared"
            xcf.add(it)
        }
    }
    tvos {
        binaries.framework {
            baseName = "shared"
            xcf.add(it)
        }
    }
}
```

</tab>
</tabs>

声明 XCFramework 后，会注册以下新的 Gradle 任务：
* `assembleXCFramework`
* `assembleDebugXCFramework`（额外生成[包含 dSYM 文件](native-debugging.md#debug-ios-applications)的调试构件）
* `assembleReleaseXCFramework`

观看[这段 WWDC 视频](https://developer.apple.com/videos/play/wwdc2019/416/)了解有关 XCFramework 的更多信息。

### Android 构件的新默认发布配置 {id=new-default-publishing-setup-for-android-artifacts}

使用 `maven-publish` Gradle 插件时，可以通过在构建脚本中指定 [Android 目标平台的多平台库发布配置](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-lib-setup.html#publish-an-android-library)所需的 [Android 变体](https://developer.android.com/studio/build/build-variants)名称来发布库。Kotlin Gradle 插件会自动生成发布项。

在 1.5.30 之前，生成的发布[元数据](https://docs.gradle.org/current/userguide/publishing_gradle_module_metadata.html)会包含每个已发布 Android 变体的构建类型属性，因此只有使用相同构建类型的库用户才能使用该变体。Kotlin 1.5.30 引入了新的默认发布配置：
* 如果项目发布的所有 Android 变体都具有相同的构建类型属性，则发布时会省略该属性，使这些变体兼容任意构建类型。
* 如果发布的变体具有不同的构建类型属性，则仅对属性值为 `release` 的变体省略该属性。这样，发行版变体可以兼容使用方的任意构建类型，其他变体则只兼容使用方匹配的构建类型。

要停用此行为并保留所有变体的构建类型属性，请设置 Gradle 属性 `kotlin.android.buildTypeAttribute.keep=true`。

## Kotlin/JS

1.5.30 为 Kotlin/JS 带来了两项主要改进：
* [JS IR 编译器后端进入 Beta 阶段](#js-ir-compiler-backend-reaches-beta)
* [改善使用 Kotlin/JS IR 后端时的应用调试体验](#better-debugging-experience-for-applications-with-the-kotlin-js-ir-backend)

### JS IR 编译器后端进入 Beta 阶段 {id=js-ir-compiler-backend-reaches-beta}

Kotlin/JS [基于 IR 的编译器后端](whatsnew14.md#unified-backends-and-extensibility)在 1.4.0 中以 [Alpha 版](components-stability.md)亮相，现已进入 Beta 阶段。

此前，我们发布了 JS IR 后端迁移指南，帮助你将项目迁移到新后端。现在，我们又推出了 [Kotlin/JS Inspection Pack](https://plugins.jetbrains.com/plugin/17183-kotlin-js-inspection-pack/) IDE 插件，可在 IntelliJ IDEA 中直接显示需要做的修改。

### 改善使用 Kotlin/JS IR 后端时的应用调试体验 {id=better-debugging-experience-for-applications-with-the-kotlin-js-ir-backend}

Kotlin 1.5.30 为 Kotlin/JS IR 后端增加了 JavaScript 源码映射生成功能。启用 IR 后端后，即可获得完整的 Kotlin/JS 调试支持，包括断点、单步执行，以及清晰易读且能准确定位到源码的栈跟踪信息。

了解如何[在浏览器或 IntelliJ IDEA 中调试 Kotlin/JS](js-debugging.md)。

## Gradle

为了[改善 Kotlin Gradle 插件的使用体验](https://youtrack.jetbrains.com/issue/KT-45778)，我们实现了以下功能：
* [支持 Java 工具链](#support-for-java-toolchains)，包括[在旧版 Gradle 中通过 `UsesKotlinJavaToolchain` 接口指定 JDK 主目录](#ability-to-specify-jdk-home-with-useskotlinjavatoolchain-interface)。
* [更方便地显式指定 Kotlin 守护进程的 JVM 参数](#easier-way-to-explicitly-specify-kotlin-daemon-jvm-arguments)。

### 支持 Java 工具链 {id=support-for-java-toolchains}

Gradle 6.7 引入了对 [Java 工具链](https://docs.gradle.org/current/userguide/toolchains.html)的支持。
使用此功能可以：
* 使用与运行 Gradle 本身不同的 JDK 和 JRE 来编译代码、运行测试和执行程序。
* 使用尚未发布的语言版本编译和测试代码。

借助工具链，Gradle 可以自动检测本地 JDK，并安装构建所需但尚未安装的 JDK。现在，无论 Gradle 本身在哪个 JDK 上运行，都可以复用[构建缓存](gradle-compilation-and-caches.md#gradle-build-cache-support)。

Kotlin Gradle 插件支持为 Kotlin/JVM 编译任务使用 Java 工具链。
Java 工具链的作用包括：
* 设置 JVM 目标平台可用的 [`jdkHome` 选项](gradle-compiler-options.md#attributes-specific-to-jvm)。
  > [直接设置 `jdkHome` 选项的方式已弃用](https://youtrack.jetbrains.com/issue/KT-46541)。
  >
  {style="warning"}

* 如果用户没有显式设置 `jvmTarget`，则将 [`kotlinOptions.jvmTarget`](gradle-compiler-options.md#attributes-specific-to-jvm) 设为工具链的 JDK 版本。如果未配置工具链，`jvmTarget` 字段使用默认值。详细了解 [JVM 目标兼容性](gradle-configure-project.md#check-for-jvm-target-compatibility-of-related-compile-tasks)。

* 影响 [`kapt` 工作进程](kapt.md#run-kapt-tasks-in-parallel)运行时使用的 JDK。

使用以下代码设置工具链。请将占位符 `<MAJOR_JDK_VERSION>` 替换为要使用的 JDK 版本：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvmToolchain {
        (this as JavaToolchainSpec).languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)) // "8"
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvmToolchain {
        languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)) // "8"
    }
}
```

</tab>
</tabs>

请注意，通过 `kotlin` 扩展设置工具链也会更新 Java 编译任务的工具链。

也可以通过 `java` 扩展设置工具链，Kotlin 编译任务会使用它：

```kotlin
java {
    toolchain {
        languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)) // "8"
    }
}
```

有关如何为 `KotlinCompile` 任务设置任意 JDK 版本，请参阅[使用任务 DSL 设置 JDK 版本](gradle-configure-project.md#set-jdk-version-with-the-task-dsl)。

在 Gradle 6.1 至 6.6 中，请[使用 `UsesKotlinJavaToolchain` 接口设置 JDK 主目录](#ability-to-specify-jdk-home-with-useskotlinjavatoolchain-interface)。

### 通过 UsesKotlinJavaToolchain 接口指定 JDK 主目录 {id=ability-to-specify-jdk-home-with-useskotlinjavatoolchain-interface}

所有支持通过 [`kotlinOptions`](gradle-compiler-options.md) 设置 JDK 的 Kotlin 任务现在都实现了 `UsesKotlinJavaToolchain` 接口。要设置 JDK 主目录，请填入 JDK 的路径，并替换 `<JDK_VERSION>` 占位符：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
project.tasks
    .withType<UsesKotlinJavaToolchain>()
    .configureEach {
        it.kotlinJavaToolchain.jdk.use(
            "/path/to/local/jdk",
            JavaVersion.<LOCAL_JDK_VERSION>
        )
    }
```


</tab>
<tab title="Groovy" group-key="groovy">

```groovy
project.tasks
    .withType(UsesKotlinJavaToolchain.class)
    .configureEach {
        it.kotlinJavaToolchain.jdk.use(
            '/path/to/local/jdk',
            JavaVersion.<LOCAL_JDK_VERSION>
        )
    }
```

</tab>
</tabs>

Gradle 6.1 至 6.6 请使用 `UsesKotlinJavaToolchain` 接口。从 Gradle 6.7 开始，请改用 [Java 工具链](#support-for-java-toolchains)。

使用此功能时，[kapt 任务的工作进程](kapt.md#run-kapt-tasks-in-parallel)仅使用[进程隔离模式](https://docs.gradle.org/current/userguide/worker_api.html#changing_the_isolation_mode)，并忽略 `kapt.workers.isolation` 属性。

### 更方便地显式指定 Kotlin 守护进程的 JVM 参数 {id=easier-way-to-explicitly-specify-kotlin-daemon-jvm-arguments}

Kotlin 1.5.30 引入了新的 Kotlin 守护进程 JVM 参数处理逻辑。以下列表中，后面的设置会覆盖前面的设置：

* 如果没有指定任何参数，Kotlin 守护进程会与以前一样继承 Gradle 守护进程的参数。例如，在 `gradle.properties` 文件中：

    ```none
    org.gradle.jvmargs=-Xmx1500m -Xms=500m
    ```

* 如果 Gradle 守护进程的 JVM 参数中包含 `kotlin.daemon.jvm.options` 系统属性，则仍按原有方式使用它：

    ```none
    org.gradle.jvmargs=-Dkotlin.daemon.jvm.options=-Xmx1500m -Xms=500m
    ```

* 可以在 `gradle.properties` 文件中添加 `kotlin.daemon.jvmargs` 属性：

    ```none
    kotlin.daemon.jvmargs=-Xmx1500m -Xms=500m
    ```

* 可以在 `kotlin` 扩展中指定参数：

  <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    kotlin {
        kotlinDaemonJvmArgs = listOf("-Xmx486m", "-Xms256m", "-XX:+UseParallelGC")
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    kotlin {
        kotlinDaemonJvmArgs = ["-Xmx486m", "-Xms256m", "-XX:+UseParallelGC"]
    }
    ```

    </tab>
    </tabs>

* 可以为特定任务指定参数：

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    tasks
        .matching { it.name == "compileKotlin" && it is CompileUsingKotlinDaemon }
        .configureEach {
            (this as CompileUsingKotlinDaemon).kotlinDaemonJvmArguments.set(listOf("-Xmx486m", "-Xms256m", "-XX:+UseParallelGC"))
        }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">
  
    ```groovy
    tasks
        .matching {
            it.name == "compileKotlin" && it instanceof CompileUsingKotlinDaemon
        }
        .configureEach {
            kotlinDaemonJvmArguments.set(["-Xmx1g", "-Xms512m"])
        }
    ```

    </tab>
    </tabs>

    > 在这种情况下，执行任务时可能会启动新的 Kotlin 守护进程实例。详细了解 [JVM 参数如何影响 Kotlin 守护进程](gradle-compilation-and-caches.md#setting-kotlin-daemon-s-jvm-arguments)。
    >
    {style="note"}

有关 Kotlin 守护进程的更多信息，请参阅 [Kotlin 守护进程及其在 Gradle 中的用法](gradle-compilation-and-caches.md#the-kotlin-daemon-and-how-to-use-it-with-gradle)。

## 标准库 {id=standard-library}

Kotlin 1.5.30 改进了标准库中的 `Duration` 和 `Regex` API：
* [更改 `Duration.toString()` 的输出](#changing-duration-tostring-output)
* [从字符串解析 Duration](#parsing-duration-from-string)
* [在指定位置进行正则表达式匹配](#matching-with-regex-at-a-particular-position)
* [使用正则表达式将字符串拆分为序列](#splitting-regex-to-a-sequence)

### 更改 Duration.toString() 的输出 {id=changing-duration-tostring-output}

> Duration API 处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

在 Kotlin 1.5.30 之前，[`Duration.toString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/to-string.html) 会选择能让数值最紧凑易读的时间单位，以该单位表示时长并返回字符串。现在，返回的字符串可以由多个数值分量组成，每个分量使用自己的单位。每个数值后跟相应单位的缩写，例如 `d`、`h`、`m` 和 `s`。示例如下：

|**函数调用示例**|**原有输出**|**当前输出**|
| --- | --- | --- |
Duration.days(45).toString()|`45.0d`|`45d`|
Duration.days(1.5).toString()|`36.0h`|`1d 12h`|
Duration.minutes(1230).toString()|`20.5h`|`20h 30m`|
Duration.minutes(2415).toString()|`40.3h`|`1d 16h 15m`|
Duration.minutes(920).toString()|`920m`|`15h 20m`|
Duration.seconds(1.546).toString()|`1.55s`|`1.546s`|
Duration.milliseconds(25.12).toString()|`25.1ms`|`25.12ms`|

负时长的表示方式也有变化。负时长以负号（`-`）开头。如果包含多个分量，还会用圆括号将它们括起来。例如 `-12m` 和 `-(1h 30m)`。

不足一秒的时长由单个数值和小于秒的单位表示，例如 `ms`（毫秒）、`us`（微秒）或 `ns`（纳秒）。示例包括 `140.884ms`、`500us` 和 `24ns`。这类时长不再使用科学记数法。

要用单一单位表示时长，请使用重载函数 `Duration.toString(unit, decimals)`。

> 在序列化和数据交换等场景中，建议使用 [`Duration.toIsoString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/to-iso-string.html)。相比 `Duration.toString()`，它采用更严格的 [ISO-8601](https://www.iso.org/iso-8601-date-and-time-format.html) 格式。
>
{style="note"}

### 从字符串解析 Duration {id=parsing-duration-from-string}

> Duration API 处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎在[这条问题记录](https://github.com/Kotlin/KEEP/issues/190)中反馈。
>
{style="warning"}

Kotlin 1.5.30 的 Duration API 新增了以下函数：
* [`parse()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/parse.html) 支持解析以下函数的输出：
    * [`toString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/to-string.html)。
    * [`toString(unit, decimals)`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/to-string.html)。
    * [`toIsoString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/to-iso-string.html)。
* [`parseIsoString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/parse-iso-string.html) 仅解析 `toIsoString()` 生成的格式。
* [`parseOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/parse-or-null.html) 和 [`parseIsoStringOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/parse-iso-string-or-null.html) 与上面两个解析函数的行为相似，但遇到无效的时长格式时会返回 `null`，避免抛出 `IllegalArgumentException`。

以下是 `parse()` 和 `parseOrNull()` 的用法示例：

```kotlin
import kotlin.time.Duration
import kotlin.time.ExperimentalTime

@ExperimentalTime
fun main() {
//sampleStart
    val isoFormatString = "PT1H30M"
    val defaultFormatString = "1h 30m"
    val singleUnitFormatString = "1.5h"
    val invalidFormatString = "1 hour 30 minutes"
    println(Duration.parse(isoFormatString)) // "1h 30m"
    println(Duration.parse(defaultFormatString)) // "1h 30m"
    println(Duration.parse(singleUnitFormatString)) // "1h 30m"
    //println(Duration.parse(invalidFormatString)) // throws exception
    println(Duration.parseOrNull(invalidFormatString)) // "null"
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}

以下是 `parseIsoString()` 和 `parseIsoStringOrNull()` 的用法示例：

```kotlin
import kotlin.time.Duration
import kotlin.time.ExperimentalTime

@ExperimentalTime
fun main() {
//sampleStart
    val isoFormatString = "PT1H30M"
    val defaultFormatString = "1h 30m"
    println(Duration.parseIsoString(isoFormatString)) // "1h 30m"
    //println(Duration.parseIsoString(defaultFormatString)) // throws exception
    println(Duration.parseIsoStringOrNull(defaultFormatString)) // "null"
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}

### 在指定位置进行正则表达式匹配 {id=matching-with-regex-at-a-particular-position}

> `Regex.matchAt()` 和 `Regex.matchesAt()` 函数处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-34021) 反馈。
>
{style="warning"}

新增的 `Regex.matchAt()` 和 `Regex.matchesAt()` 函数用于检查正则表达式能否从 `String` 或 `CharSequence` 中的指定位置开始匹配。

`matchesAt()` 返回布尔值：

```kotlin
fun main(){
//sampleStart
    val releaseText = "Kotlin 1.5.30 is released!"
    // regular expression: one digit, dot, one digit, dot, one or more digits
    val versionRegex = "\\d[.]\\d[.]\\d+".toRegex()
    println(versionRegex.matchesAt(releaseText, 0)) // "false"
    println(versionRegex.matchesAt(releaseText, 7)) // "true"
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}

`matchAt()` 在匹配成功时返回匹配结果，否则返回 `null`：

```kotlin
fun main(){
//sampleStart
    val releaseText = "Kotlin 1.5.30 is released!"
    val versionRegex = "\\d[.]\\d[.]\\d+".toRegex()
    println(versionRegex.matchAt(releaseText, 0)) // "null"
    println(versionRegex.matchAt(releaseText, 7)?.value) // "1.5.30"
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}

### 使用正则表达式将字符串拆分为序列 {id=splitting-regex-to-a-sequence}

> `Regex.splitToSequence()` 和 `CharSequence.splitToSequence(Regex)` 函数处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-23351) 反馈。
>
{style="warning"}

新增的 `Regex.splitToSequence()` 函数是 [`split()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-regex/split.html) 的惰性版本。它以给定正则表达式的匹配项为分隔符拆分字符串，以[序列（Sequence）](sequences.md)的形式返回结果，因此后续操作可以惰性执行。

```kotlin
fun main(){
//sampleStart
    val colorsText = "green, red , brown&blue, orange, pink&green"
    val regex = "[,\\s]+".toRegex()
    val mixedColor = regex.splitToSequence(colorsText)
        .onEach { println(it) }
        .firstOrNull { it.contains('&') }
    println(mixedColor) // "brown&blue"
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}

`CharSequence` 也新增了类似的函数：

```kotlin
    val mixedColor = colorsText.splitToSequence(regex)
```
{kotlin-runnable="false"}

## 序列化 1.3.0-RC {id=serialization-130-rc}

`kotlinx.serialization` [1.3.0-RC](https://github.com/Kotlin/kotlinx.serialization/releases/tag/v1.3.0-RC) 为 JSON 序列化带来了以下新功能：
* 支持通过 Java I/O 流进行序列化
* 在属性级别控制默认值
* 可选择在序列化时排除空值
* 在多态序列化中自定义类判别符

详情请参阅[变更日志](https://github.com/Kotlin/kotlinx.serialization/releases/tag/v1.3.0-RC)。
<!-- 以及 [kotlinx.serialization 1.3.0 发布公告](TODO)。 -->