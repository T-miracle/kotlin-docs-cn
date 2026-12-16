[//]: # (title: Kotlin 1.6.20 新特性)

<web-summary>阅读 Kotlin 1.6.20 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2022 年 4 月 4 日](releases.md#release-history)_

Kotlin 1.6.20 提供了未来语言特性的预览，将分层结构设为多平台项目的默认结构，并对其他组件做了多项改进。

也可以观看以下视频，快速了解这些变化：

<video src="https://www.youtube.com/v/8F19ds109-o" title="Kotlin 1.6.20 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 语言 {id=language}

在 Kotlin 1.6.20 中，可以试用以下两项语言新特性：

* [Kotlin/JVM 上下文接收者原型](#prototype-of-context-receivers-for-kotlin-jvm)
* [绝对非空类型](#definitely-non-nullable-types)

### Kotlin/JVM 上下文接收者原型 {id=prototype-of-context-receivers-for-kotlin-jvm}

> 此特性仍为原型，仅适用于 Kotlin/JVM。启用 `-Xcontext-receivers` 后，编译器将生成不能用于生产代码的预发布版二进制文件。请仅在练习项目中试用上下文接收者。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin 1.6.20 不再将接收者的数量限制为一个。如果需要更多接收者，可以在函数、属性和类的声明中添加上下文接收者，使声明依赖于上下文（称为_上下文声明_）。这类声明具有以下特点：

* 声明的所有上下文接收者都必须作为隐式接收者存在于调用方的作用域中。
* 声明的上下文接收者会作为隐式接收者引入声明体的作用域。

```kotlin
interface LoggingContext {
    val log: Logger // This context provides a reference to a logger 
}

context(LoggingContext)
fun startBusinessOperation() {
    // You can access the log property since LoggingContext is an implicit receiver
    log.info("Operation has started")
}

fun test(loggingContext: LoggingContext) {
    with(loggingContext) {
        // You need to have LoggingContext in a scope as an implicit receiver
        // to call startBusinessOperation()
        startBusinessOperation()
    }
}
```

要在项目中启用上下文接收者，请使用 `-Xcontext-receivers` 编译器选项。有关该特性及其语法的详细说明，请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/context-receivers.md#detailed-design)。

请注意，目前的实现仍为原型：

* 启用 `-Xcontext-receivers` 后，编译器会生成不能用于生产代码的预发布版二进制文件。
* 目前 IDE 仅为上下文接收者提供最基本的支持。

欢迎在练习项目中试用这项特性，并在[这条 YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-42435)中分享你的想法和使用体验。如果遇到问题，请[提交新问题](https://kotl.in/issue)。

### 绝对非空类型 {id=definitely-non-nullable-types}

> 绝对非空类型处于 [Beta 阶段](components-stability.md)。该特性已接近稳定，但将来可能仍需要执行迁移步骤。我们会尽量减少你需要做的改动。
>
{style="warning"}

为改善继承 Java 泛型类和实现 Java 泛型接口时的互操作性，Kotlin 1.6.20 允许通过新语法 `T & Any` 在使用处将泛型类型形参标记为绝对非空。此语法源自[交集类型](https://en.wikipedia.org/wiki/Intersection_type)的记法，目前要求 `&` 左侧是上界可空的类型形参，右侧是非空的 `Any`：

```kotlin
fun <T> elvisLike(x: T, y: T & Any): T & Any = x ?: y

fun main() {
    // OK
    elvisLike<String>("", "").length
    // Error: 'null' cannot be a value of a non-null type
    elvisLike<String>("", null).length

    // OK
    elvisLike<String?>(null, "").length
    // Error: 'null' cannot be a value of a non-null type
    elvisLike<String?>(null, null).length
}
```
{validate="false"}

将语言版本设为 `1.7` 即可启用此特性：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets.all {
        languageSettings.apply {
            languageVersion = "1.7"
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
            languageVersion = '1.7'
        }
    }
}
```

</tab>
</tabs>

在 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/definitely-non-nullable-types.md)中详细了解绝对非空类型。

## Kotlin/JVM

Kotlin 1.6.20 引入了以下特性：

* 改善 JVM 接口默认方法的兼容性，包括[为接口新增 `@JvmDefaultWithCompatibility` 注解](#new-jvmdefaultwithcompatibility-annotation-for-interfaces)和[调整 `-Xjvm-default` 各模式的兼容性](#compatibility-changes-in-the-xjvm-default-modes)。
* [JVM 后端支持在单个模块内并行编译](#support-for-parallel-compilation-of-a-single-module-in-the-jvm-backend)。
* [支持对函数式接口构造函数使用可调用引用](#support-for-callable-references-to-functional-interface-constructors)。

### 为接口新增 @JvmDefaultWithCompatibility 注解 {id=new-jvmdefaultwithcompatibility-annotation-for-interfaces}

Kotlin 1.6.20 引入了新的 [`@JvmDefaultWithCompatibility`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-default-with-compatibility/) 注解。将其与 `-Xjvm-default=all` 编译器选项配合使用，就能为 Kotlin 接口中的任意非抽象成员[在 JVM 接口中生成默认方法](java-to-kotlin-interop.md#default-methods-in-interfaces)。

如果调用方使用的 Kotlin 接口是在未启用 `-Xjvm-default=all` 时编译的，那么调用方可能与启用此选项后编译的代码存在二进制不兼容。在 Kotlin 1.6.20 之前，为避免此问题，[推荐的方式](https://blog.jetbrains.com/kotlin/2020/07/kotlin-1-4-m3-generating-default-methods-in-interfaces/#JvmDefaultWithoutCompatibility)是使用 `-Xjvm-default=all-compatibility` 模式，并为无需此类兼容性的接口添加 `@JvmDefaultWithoutCompatibility` 注解。

这种方式有一些不足：

* 添加新接口时很容易忘记加上注解。
* 通常，非公开部分的接口数量比公开 API 中的接口更多，导致需要在代码中的许多地方添加注解。

现在可以使用 `-Xjvm-default=all` 模式，并用 `@JvmDefaultWithCompatibility` 注解标记接口。只需一次性为公开 API 中的所有接口添加该注解，以后新增的非公开代码就不需要添加任何注解。

欢迎在[这条 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-48217)中反馈你对新注解的看法。

### -Xjvm-default 各模式的兼容性变更 {id=compatibility-changes-in-the-xjvm-default-modes}

Kotlin 1.6.20 允许以默认模式（编译器选项 `-Xjvm-default=disable`）编译依赖于其他模块的模块，即使依赖的模块使用 `-Xjvm-default=all` 或 `-Xjvm-default=all-compatibility` 模式编译也可以。与以前一样，如果所有模块都使用 `-Xjvm-default=all` 或 `-Xjvm-default=all-compatibility` 模式，编译也能成功。欢迎在这条 [YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-47000)中反馈。

Kotlin 1.6.20 弃用了编译器选项 `-Xjvm-default` 的 `compatibility` 和 `enable` 模式。其他模式有关兼容性的说明也有所调整，但总体逻辑保持不变。可以查看[更新后的说明](java-to-kotlin-interop.md#compatibility-modes-for-default-methods)。

有关 Java 互操作中默认方法的更多信息，请参阅[互操作文档](java-to-kotlin-interop.md#default-methods-in-interfaces)和[这篇博客文章](https://blog.jetbrains.com/kotlin/2020/07/kotlin-1-4-m3-generating-default-methods-in-interfaces/)。

### JVM 后端支持在单个模块内并行编译 {id=support-for-parallel-compilation-of-a-single-module-in-the-jvm-backend}

> JVM 后端在单个模块内并行编译的功能处于[实验阶段](components-stability.md)，随时可能更改或移除。此功能需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-46085) 反馈。
>
{style="warning"}

我们继续努力[缩短新 JVM IR 后端的编译时间](https://youtrack.jetbrains.com/issue/KT-46768)。Kotlin 1.6.20 为 JVM IR 后端引入了实验性的并行编译模式，可以并行编译模块中的所有文件。并行编译最多可将总编译时间缩短 15%。

使用[编译器选项](compiler-reference.md#compiler-options) `-Xbackend-threads` 即可启用实验性的后端并行模式。此选项接受以下实参：

* `N`：要使用的线程数。建议不要超过 CPU 核心数，否则线程间的上下文切换会抵消并行执行的收益。
* `0`：为每个 CPU 核心分配一个独立线程。

[Gradle](gradle.md) 可以并行执行任务，但如果整个项目或项目的大部分在 Gradle 看来只是一个大型任务，这种并行方式的作用就很有限。如果项目包含一个超大的单体模块，可以使用并行编译来加快编译速度。如果项目由许多小模块组成，且 Gradle 已经并行执行构建任务，再引入一层并行处理反而可能因上下文切换而降低性能。

> 并行编译有以下限制：
> * 无法与 [kapt](kapt.md) 一起使用，因为此版本的 kapt 会禁用 IR 后端。
> * 需要更多 JVM 堆内存。所需堆内存大小与线程数成正比。
>
{style="note"}


### 支持对函数式接口构造函数使用可调用引用 {id=support-for-callable-references-to-functional-interface-constructors}

> 对函数式接口构造函数使用可调用引用的功能处于[实验阶段](components-stability.md)，随时可能更改或移除。此功能需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-47939) 反馈。
>
{style="warning"}

函数式接口的构造函数支持[可调用引用](lambdas.md#callable-reference)后，就可以将提供了同名工厂函数的普通接口迁移为[函数式接口](fun-interfaces.md)，同时保持源码兼容性。

请看以下代码：

```kotlin
interface Printer {
    fun print()
}

fun Printer(block: () -> Unit): Printer = object : Printer { override fun print() = block() }
```

启用对函数式接口构造函数的可调用引用支持后，只需一条函数式接口声明就能替代上述代码：

```kotlin
fun interface Printer {
    fun print()
}
```

编译器会隐式创建构造函数，因此原来使用 `::Printer` 函数引用的代码仍能编译通过。例如：

```kotlin
documentsStorage.addPrinter(::Printer)
```
{validate="false"}

要保持二进制兼容性，请为旧函数 `Printer` 添加级别为 `DeprecationLevel.HIDDEN` 的 [`@Deprecated`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-deprecated/) 注解：

```kotlin
@Deprecated(message = "Your message about the deprecation", level = DeprecationLevel.HIDDEN)
fun Printer(...) {...}
```
{validate="false"}

使用编译器选项 `-XXLanguage:+KotlinFunInterfaceConstructorReference` 即可启用此特性。

## Kotlin/Native

Kotlin/Native 1.6.20 继续完善新组件，使开发体验与其他 Kotlin 平台更加一致：

* [新内存管理器进展](#an-update-on-the-new-memory-manager)
* [新内存管理器支持并发清扫](#concurrent-implementation-for-the-sweep-phase-in-new-memory-manager)
* [实例化注解类](#instantiation-of-annotation-classes)
* [与 Swift async/await 互操作时返回 Swift 的 Void，取代 KotlinUnit](#interop-with-swift-async-await-returning-void-instead-of-kotlinunit)
* [使用 libbacktrace 改进栈跟踪](#better-stack-traces-with-libbacktrace)
* [支持独立的 Android 可执行文件](#support-for-standalone-android-executables)
* [性能改进](#performance-improvements)
* [改进导入 cinterop 模块时的错误处理](#improved-error-handling-during-cinterop-modules-import)
* [支持 Xcode 13 的库](#support-for-xcode-13-libraries)

### 新内存管理器进展 {id=an-update-on-the-new-memory-manager}

> 新版 Kotlin/Native 内存管理器处于 [Alpha 阶段](components-stability.md)。将来可能会出现不兼容的更改，需要手动迁移。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48525) 反馈。
>
{style="note"}

在 Kotlin 1.6.20 中，可以试用新版 Kotlin/Native 内存管理器的 Alpha 版。它消除了 JVM 和 Native 平台在内存管理上的差异，为多平台项目提供一致的开发体验。例如，创建同时支持 Android 和 iOS 的跨平台移动应用会容易得多。

新版 Kotlin/Native 内存管理器取消了在线程之间共享对象的限制，还提供了安全、无内存泄漏的并发编程原语，无需特殊管理或添加注解。

新内存管理器将在后续版本中默认启用，欢迎现在就开始试用。可以阅读[这篇博客文章](https://blog.jetbrains.com/kotlin/2021/08/try-the-new-kotlin-native-memory-manager-development-preview/)，了解新内存管理器并查看演示项目，也可以直接按照[迁移说明](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/NEW_MM.md)进行尝试。

请在自己的项目中试用新内存管理器，并通过问题跟踪系统 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48525) 反馈。

### 新内存管理器支持并发清扫 {id=concurrent-implementation-for-the-sweep-phase-in-new-memory-manager}

如果已经切换到 [Kotlin 1.6 中公布的](whatsnew16.md#preview-of-the-new-memory-manager)新内存管理器，你可能会发现程序运行速度大幅提升。我们的基准测试显示性能平均提升了 35%。从 1.6.20 开始，新内存管理器还提供了清扫阶段的并发实现，有望进一步提高性能并缩短垃圾回收暂停时间。

要为新版 Kotlin/Native 内存管理器启用此功能，请传入以下编译器选项：

```bash
-Xgc=cms 
```

欢迎在这条 [YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-48526)中反馈新内存管理器的性能表现。

### 实例化注解类 {id=instantiation-of-annotation-classes}

Kotlin/JVM 和 Kotlin/JS 对注解类实例化的支持在 Kotlin 1.6.0 中已[稳定](components-stability.md)。从 1.6.20 开始，Kotlin/Native 也支持实例化注解类。

详细了解[注解类的实例化](annotations.md#instantiation)。

### 与 Swift async/await 互操作时返回 Void，取代 KotlinUnit {id=interop-with-swift-async-await-returning-void-instead-of-kotlinunit}

> 与 Swift async/await 的并发互操作处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-47610) 反馈。
>
{style="warning"}

我们继续改进[与 Swift async/await 的实验性互操作](whatsnew1530.md#experimental-interoperability-with-swift-5-5-async-await)（Swift 5.5 起可用）。Kotlin 1.6.20 调整了处理返回类型为 `Unit` 的 `suspend` 函数的方式。

以前，这些函数在 Swift 中表示为返回 `KotlinUnit` 的 `async` 函数。但与非挂起函数一样，它们更合适的返回类型是 `Void`。

为避免破坏现有代码，我们新增了一个 Gradle 属性。启用后，编译器会将返回 `Unit` 的挂起函数转换为返回 `Void` 的 Swift `async` 函数：

```none
# gradle.properties
kotlin.native.binary.unitSuspendFunctionObjCExport=proper
```

我们计划在后续 Kotlin 版本中将此行为设为默认行为。

### 使用 libbacktrace 改进栈跟踪 {id=better-stack-traces-with-libbacktrace}

> 使用 libbacktrace 解析源码位置的功能处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48424) 反馈。
>
{style="warning"}

Kotlin/Native 现在可以为 `linux*`（`linuxMips32` 和 `linuxMipsel32` 除外）和 `androidNative*` 目标生成包含文件位置和行号的详细栈跟踪信息，方便调试。

此功能底层使用 [libbacktrace](https://github.com/ianlancetaylor/libbacktrace) 库。可以通过以下代码示例查看区别：

```kotlin
fun main() = bar()
fun bar() = baz()
inline fun baz() {
    error("")
}
```

* **在 1.6.20 之前：**

```text
Uncaught Kotlin exception: kotlin.IllegalStateException:
   at 0   example.kexe        0x227190       kfun:kotlin.Throwable#<init>(kotlin.String?){} + 96
   at 1   example.kexe        0x221e4c       kfun:kotlin.Exception#<init>(kotlin.String?){} + 92
   at 2   example.kexe        0x221f4c       kfun:kotlin.RuntimeException#<init>(kotlin.String?){} + 92
   at 3   example.kexe        0x22234c       kfun:kotlin.IllegalStateException#<init>(kotlin.String?){} + 92
   at 4   example.kexe        0x25d708       kfun:#bar(){} + 104
   at 5   example.kexe        0x25d68c       kfun:#main(){} + 12
```
{collapsible="true"}

* **在 1.6.20 中使用 libbacktrace：**

```text
Uncaught Kotlin exception: kotlin.IllegalStateException:
   at 0   example.kexe        0x229550    kfun:kotlin.Throwable#<init>(kotlin.String?){} + 96 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Throwable.kt:24:37)
   at 1   example.kexe        0x22420c    kfun:kotlin.Exception#<init>(kotlin.String?){} + 92 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:23:44)
   at 2   example.kexe        0x22430c    kfun:kotlin.RuntimeException#<init>(kotlin.String?){} + 92 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:34:44)
   at 3   example.kexe        0x22470c    kfun:kotlin.IllegalStateException#<init>(kotlin.String?){} + 92 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:70:44)
   at 4   example.kexe        0x25fac8    kfun:#bar(){} + 104 [inlined] (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/libraries/stdlib/src/kotlin/util/Preconditions.kt:143:56)
   at 5   example.kexe        0x25fac8    kfun:#bar(){} + 104 [inlined] (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:4:5)
   at 6   example.kexe        0x25fac8    kfun:#bar(){} + 104 (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:2:13)
   at 7   example.kexe        0x25fa4c    kfun:#main(){} + 12 (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:1:14)
```
{collapsible="true"}

Apple 目标平台的栈跟踪已包含文件位置和行号，使用 libbacktrace 还可以获得内联函数调用的更多细节：

* **在 1.6.20 之前：**

```text
Uncaught Kotlin exception: kotlin.IllegalStateException:
   at 0   example.kexe    0x10a85a8f8    kfun:kotlin.Throwable#<init>(kotlin.String?){} + 88 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Throwable.kt:24:37)
   at 1   example.kexe    0x10a855846    kfun:kotlin.Exception#<init>(kotlin.String?){} + 86 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:23:44)
   at 2   example.kexe    0x10a855936    kfun:kotlin.RuntimeException#<init>(kotlin.String?){} + 86 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:34:44)
   at 3   example.kexe    0x10a855c86    kfun:kotlin.IllegalStateException#<init>(kotlin.String?){} + 86 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:70:44)
   at 4   example.kexe    0x10a8489a5    kfun:#bar(){} + 117 (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:2:1)
   at 5   example.kexe    0x10a84891c    kfun:#main(){} + 12 (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:1:14)
...
```
{collapsible="true"}


* **在 1.6.20 中使用 libbacktrace：**

```text
Uncaught Kotlin exception: kotlin.IllegalStateException:
   at 0   example.kexe    0x10669bc88    kfun:kotlin.Throwable#<init>(kotlin.String?){} + 88 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Throwable.kt:24:37)
   at 1   example.kexe    0x106696bd6    kfun:kotlin.Exception#<init>(kotlin.String?){} + 86 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:23:44)
   at 2   example.kexe    0x106696cc6    kfun:kotlin.RuntimeException#<init>(kotlin.String?){} + 86 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:34:44)
   at 3   example.kexe    0x106697016    kfun:kotlin.IllegalStateException#<init>(kotlin.String?){} + 86 (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/kotlin-native/runtime/src/main/kotlin/kotlin/Exceptions.kt:70:44)
   at 4   example.kexe    0x106689d35    kfun:#bar(){} + 117 [inlined] (/opt/buildAgent/work/c3a91df21e46e2c8/kotlin/libraries/stdlib/src/kotlin/util/Preconditions.kt:143:56)
>>  at 5   example.kexe    0x106689d35    kfun:#bar(){} + 117 [inlined] (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:4:5)
   at 6   example.kexe    0x106689d35    kfun:#bar(){} + 117 (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:2:13)
   at 7   example.kexe    0x106689cac    kfun:#main(){} + 12 (/private/tmp/backtrace/src/commonMain/kotlin/app.kt:1:14)
...
```
{collapsible="true"}

要用 libbacktrace 生成更详细的栈跟踪信息，请在 `gradle.properties` 中添加以下内容：

```none
# gradle.properties
kotlin.native.binary.sourceInfoType=libbacktrace
```

欢迎在[这条 YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-48424)中分享使用 libbacktrace 调试 Kotlin/Native 的体验。

### 支持独立的 Android 可执行文件 {id=support-for-standalone-android-executables}

以前，Kotlin/Native 为 Android Native 生成的可执行文件实际上是可用作 NativeActivity 的共享库。现在可以选择为 Android Native 目标生成标准可执行文件。

为此，请在项目的 `build.gradle(.kts)` 文件中配置 `androidNative` 目标的可执行文件代码块，添加以下二进制选项：

```kotlin
kotlin {
    androidNativeX64("android") {
        binaries {
            executable {
                binaryOptions["androidProgramType"] = "standalone"
            }
        }
    }
}
```

从 Kotlin 1.7.0 开始，此功能将默认启用。如果想保留当前行为，请使用以下设置：

```kotlin
binaryOptions["androidProgramType"] = "nativeActivity"
```

感谢 Mattia Iavarone [实现此功能](https://github.com/jetbrains/kotlin/pull/4624)！

### 性能改进 {id=performance-improvements}

我们正在努力[加快 Kotlin/Native 的编译速度](https://youtrack.jetbrains.com/issue/KT-42294)，改善开发体验。

Kotlin 1.6.20 对 Kotlin 生成的 LLVM IR 做了多项性能优化和错误修复。内部项目的基准测试显示，平均性能提升如下：

* 运行时间缩短 15%。
* 发行版和调试版二进制文件的代码体积均减小 20%。
* 发行版二进制文件的编译时间缩短 26%。

在一个大型内部项目中，这些变更还使调试版二进制文件的编译时间缩短了 10%。

为此，我们对编译器生成的部分合成对象采用静态初始化，改进了各函数的 LLVM IR 组织方式，并优化了编译器缓存。

### 改进导入 cinterop 模块时的错误处理 {id=improved-error-handling-during-cinterop-modules-import}

本次发布改进了使用 `cinterop` 工具导入 Objective-C 模块时的错误处理（导入 CocoaPods 的 Pod 时通常会用到该工具）。以前，处理 Objective-C 模块时如果出现错误，例如头文件编译失败，你只能看到 `fatal error: could not build module $name` 之类的信息，难以判断原因。现在，`cinterop` 工具会提供更详细的错误说明。

### 支持 Xcode 13 的库 {id=support-for-xcode-13-libraries}

从此版本开始，Kotlin/Native 全面支持 Xcode 13 随附的库。可以在 Kotlin 代码的任意位置访问这些库。

## Kotlin Multiplatform

1.6.20 为 Kotlin Multiplatform 带来了以下重要更新：

* [所有新建的多平台项目默认启用分层结构支持](#hierarchical-structure-support-for-multiplatform-projects)
* [Kotlin CocoaPods Gradle 插件为 CocoaPods 集成新增多项实用功能](#kotlin-cocoapods-gradle-plugin)

### 多平台项目的分层结构支持 {id=hierarchical-structure-support-for-multiplatform-projects}

Kotlin 1.6.20 默认启用分层结构支持。自 [Kotlin 1.4.0 引入此功能](whatsnew14.md#sharing-code-in-several-targets-with-the-hierarchical-project-structure)以来，我们对前端做了大量改进，也让 IDE 导入功能趋于稳定。

以前，在多平台项目中添加代码有两种方式。一种是放在平台专用源码集中，代码仅限一个目标平台使用，其他平台无法复用。另一种是放在公共源码集中，由 Kotlin 当前支持的所有目标平台共享。

现在，可以在多个相似的原生目标平台之间[共享源码](#better-code-sharing-in-your-project)，复用大量公共逻辑和第三方 API。工具会提供正确的默认依赖项，并确定共享代码中可用的 API。这样就省去了复杂的构建配置，也无需通过变通方法让 IDE 支持在原生目标之间共享源码集，还能避免误用仅适用于其他目标平台的 API。

[库作者](#more-opportunities-for-library-authors)也能从中受益。借助分层项目结构，可以发布和使用为部分目标平台提供公共 API 的库。

默认情况下，以分层项目结构发布的库只兼容使用分层结构的项目。

#### 改进项目中的代码共享 {id=better-code-sharing-in-your-project}

没有分层结构支持时，很难只在_部分_ [Kotlin 目标平台](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#targets)之间共享代码。一个常见的例子是，在所有 iOS 目标之间共享代码，同时还能访问 Foundation 等 iOS 专用[依赖项](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#connect-platform-specific-libraries)。

现在，借助分层项目结构，无需额外配置就能实现上述需求。在新结构中，源码集组成层次结构。对于任一源码集，只要其编译面向的所有目标平台都支持某项平台专用语言特性或依赖项，就可以在该源码集中使用它。

例如，一个典型的多平台项目包含两个目标 `iosArm64` 和 `iosX64`，分别用于 iOS 设备和模拟器。Kotlin 工具能识别出两者都提供了某个函数，因此允许你在中间源码集 `iosMain` 中访问该函数。

![iOS 分层结构示例](ios-hierarchy-example.jpg){width=700}

Kotlin 工具链会提供正确的默认依赖项，例如 Kotlin/Native 标准库或原生库。此外，Kotlin 工具会尽可能准确地识别共享代码可用的 API 范围，以免在与 Windows 平台共享的代码中使用 macOS 专用函数等。

#### 为库作者提供更多可能 {id=more-opportunities-for-library-authors}

现在，发布多平台库时，其中间源码集的 API 也会一并正确发布，供使用方调用。Kotlin 工具链同样会自动判断使用方源码集中有哪些可用的 API，并检查不安全的用法，例如在 JS 代码中使用面向 JVM 的 API。详细了解[如何在库中共享代码](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-in-libraries)。

#### 配置与设置 {id=configuration-and-setup}

从 Kotlin 1.6.20 开始，所有新建的多平台项目都采用分层项目结构，无需额外配置。

* 如果已经[手动启用分层结构](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-on-similar-platforms)，可以从 `gradle.properties` 中移除以下已弃用的选项：

  ```none
  # gradle.properties
  kotlin.mpp.enableGranularSourceSetsMetadata=true
  kotlin.native.enableDependencyPropagation=false // or 'true', depending on your previous setup
  ```

* 为获得最佳体验，建议搭配 Kotlin 1.6.20 使用 [Android Studio 2021.1.1](https://developer.android.com/studio)（Bumblebee）或更高版本。

* 如果希望禁用分层结构支持，可以在 `gradle.properties` 中设置以下选项：

  ```none
  # gradle.properties
  kotlin.mpp.hierarchicalStructureSupport=false
  ```

#### 提供反馈 {id=leave-your-feedback}

这项变化对整个生态系统影响重大。欢迎试用此功能，并通过[问题跟踪系统](https://kotl.in/issue)报告遇到的困难，帮助我们进一步改进。

### Kotlin CocoaPods Gradle 插件 {id=kotlin-cocoapods-gradle-plugin}

为简化 CocoaPods 集成，Kotlin 1.6.20 提供了以下功能：

* CocoaPods 插件新增了用于构建包含所有已注册目标的 XCFramework 以及生成 Podspec 文件的任务。如果想构建构件并将其部署到本地 CocoaPods 仓库，无需直接与 Xcode 集成，这些任务就能派上用场。
  
  详细了解[如何构建 XCFramework](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html#build-xcframeworks)。

* 此前，在项目中使用 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)时，需要为整个 Gradle 项目指定所需的 Pod 版本。现在可以选择以下方式：
  * 直接在 `cocoapods` 代码块中指定 Pod 版本。
  * 继续使用 Gradle 项目版本。
  
  如果两个属性都未配置，就会报错。

* 现在可以在 `cocoapods` 代码块中配置 Pod 名称，无需更改整个 Gradle 项目的名称。

* CocoaPods 插件引入了 `extraSpecAttributes` 属性，用于配置 Podspec 文件中原来硬编码的属性，例如 `libraries` 和 `vendored_frameworks`。

```kotlin
kotlin {
    cocoapods {
        version = "1.0"
        name = "MyCocoaPod"
        extraSpecAttributes["social_media_url"] = 'https://twitter.com/kotlin'
        extraSpecAttributes["vendored_frameworks"] = 'CustomFramework.xcframework'
        extraSpecAttributes["libraries"] = 'xml'
    }
}
```

请查看 Kotlin CocoaPods Gradle 插件的完整 [DSL 参考文档](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-dsl-reference.html)。

## Kotlin/JS

1.6.20 中 Kotlin/JS 的改进主要涉及 IR 编译器：

* [开发版二进制文件的增量编译（IR）](#incremental-compilation-for-development-binaries-with-ir-compiler)
* [默认惰性初始化顶层属性（IR）](#lazy-initialization-of-top-level-properties-by-default-with-ir-compiler)
* [默认为项目模块生成独立的 JS 文件（IR）](#separate-js-files-for-project-modules-by-default-with-ir-compiler)
* [Char 类优化（IR）](#char-class-optimization)
* [导出改进（IR 后端和旧版后端）](#improvements-to-export-and-typescript-declaration-generation)
* [确保为异步测试执行 @AfterTest](#aftertest-guarantees-for-asynchronous-tests)

### 使用 IR 编译器增量编译开发版二进制文件 {id=incremental-compilation-for-development-binaries-with-ir-compiler}

为了提高使用 IR 编译器开发 Kotlin/JS 应用的效率，我们引入了新的_增量编译_模式。

在此模式下，使用 Gradle 任务 `compileDevelopmentExecutableKotlinJs` 构建**开发版二进制文件**时，编译器会按模块缓存编译结果。在后续编译中，未修改的源文件会复用已缓存的编译结果，从而加快编译速度，改动较少时效果尤其明显。此项改进只针对开发过程，旨在缩短编辑、构建和调试周期，不影响生产构件的构建。

要为开发版二进制文件启用增量编译，请在项目的 `gradle.properties` 中添加以下内容：

```none
# gradle.properties
kotlin.incremental.js.ir=true // false by default
```

在我们的测试项目中，新模式使增量编译速度最高提升了 30%。不过，由于需要创建和填充缓存，此模式下的全新构建会变慢。

欢迎在[这条 YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-50203)中分享你在 Kotlin/JS 项目中使用增量编译的体验。

### IR 编译器默认惰性初始化顶层属性 {id=lazy-initialization-of-top-level-properties-by-default-with-ir-compiler}

在 Kotlin 1.4.30 中，我们为 JS IR 编译器引入了[顶层属性惰性初始化](whatsnew1430.md#lazy-initialization-of-top-level-properties)的原型。惰性初始化使应用启动时无需初始化所有属性，从而缩短启动时间。我们在一个实际的 Kotlin/JS 应用中测得启动速度提升了约 10%。

经过完善和充分测试，IR 编译器现在默认对顶层属性采用惰性初始化。

```kotlin
// lazy initialization
val a = run {
    val result = // intensive computations
        println(result)
    result
} // run is executed upon the first usage of the variable
```

如果需要在应用启动时立即初始化某个属性，请为其添加 [`@EagerInitialization`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.native/-eager-initialization/) 注解。

### IR 编译器默认为项目模块生成独立的 JS 文件 {id=separate-js-files-for-project-modules-by-default-with-ir-compiler}

以前，JS IR 编译器提供了[为各项目模块生成独立 `.js` 文件的选项]( https://youtrack.jetbrains.com/issue/KT-44319)，默认则为整个项目生成单个 `.js` 文件。单个文件可能过大，使用起来也不方便，因为即使只需要项目中的一个函数，也得将整个 JS 文件作为依赖项引入。拆分为多个文件可以提高灵活性，减小此类依赖项的体积。此前可通过编译器选项 `-Xir-per-module` 启用该功能。

从 1.6.20 开始，JS IR 编译器默认会为项目中的各个模块生成独立的 `.js` 文件。

要将项目编译为单个 `.js` 文件，现在可以使用以下 Gradle 属性：

```none
# gradle.properties
kotlin.js.ir.output.granularity=whole-program // `per-module` is the default
```

在早期版本中，实验性的按模块编译模式（使用 `-Xir-per-module=true` 标志启用）会调用每个模块的 `main()` 函数。这与常规的单个 `.js` 文件模式不一致。从 1.6.20 开始，两种模式都只会调用主模块的 `main()` 函数。如果需要在加载模块时运行某些代码，可以使用带有 `@EagerInitialization` 注解的顶层属性。请参阅[默认惰性初始化顶层属性（IR）](#lazy-initialization-of-top-level-properties-by-default-with-ir-compiler)。

### Char 类优化 {id=char-class-optimization}

Kotlin/JS 编译器现在处理 `Char` 类时无需装箱（与[内联类](inline-classes.md)类似），加快了 Kotlin/JS 代码中的字符操作。

除了提高性能，这项变化还改变了 `Char` 导出到 JavaScript 的方式。现在它会被转换为 `Number`。

### 改进导出和 TypeScript 声明生成 {id=improvements-to-export-and-typescript-declaration-generation}

Kotlin 1.6.20 对导出机制（[`@JsExport`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/-js-export/) 注解）做了多项修复和改进，包括[生成 TypeScript 声明（`.d.ts`）](js-project-setup.md#generation-of-typescript-declaration-files-d-ts)。我们增加了导出接口和枚举的功能，还修复了一些用户先前报告的边界情况下的导出行为。详情请参阅 [YouTrack 中的导出改进列表](https://youtrack.jetbrains.com/issues?q=Project:%20Kotlin%20issue%20id:%20KT-45434,%20KT-44494,%20KT-37916,%20KT-43191,%20KT-46961,%20KT-40236)。

详细了解[如何在 JavaScript 中使用 Kotlin 代码](js-to-kotlin-interop.md)。

### 确保为异步测试执行 @AfterTest {id=aftertest-guarantees-for-asynchronous-tests}

在 Kotlin 1.6.20 中，[`@AfterTest`](https://kotlinlang.org/api/latest/kotlin.test/kotlin.test/-after-test/) 函数现在可以在 Kotlin/JS 异步测试中正常工作。如果测试函数的返回类型静态解析为 [`Promise`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/-promise/)，编译器就会安排在对应的 [`then()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/-promise/then.html) 回调中执行 `@AfterTest` 函数。

## 安全性 {id=security}

Kotlin 1.6.20 引入了几项提高代码安全性的功能：

* [在 klib 中使用相对路径](#using-relative-paths-in-klibs)
* [在 Kotlin/JS Gradle 项目中持久保存 yarn.lock](#persisting-yarn-lock-for-kotlin-js-gradle-projects)
* [默认使用 `--ignore-scripts` 安装 npm 依赖项](#installation-of-npm-dependencies-with-ignore-scripts-by-default)

### 在 klib 中使用相对路径 {id=using-relative-paths-in-klibs}

`klib` 格式的库[包含](native-libraries.md#library-format)源文件的序列化 IR 表示，其中还包含源文件路径，以便生成正确的调试信息。Kotlin 1.6.20 之前，保存的都是绝对路径。考虑到库作者可能不希望公开绝对路径，1.6.20 提供了另一种选择。

如果发布 `klib` 时只希望在构件中保留源文件的相对路径，现在可以通过 `-Xklib-relative-path-base` 编译器选项传入一个或多个源文件基准路径：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.withType(org.jetbrains.kotlin.gradle.dsl.KotlinCompile::class).configureEach {
    // $base is a base path of source files
    kotlinOptions.freeCompilerArgs += "-Xklib-relative-path-base=$base"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.withType(org.jetbrains.kotlin.gradle.dsl.KotlinCompile).configureEach {
    kotlinOptions {
        // $base is a base path of source files
        freeCompilerArgs += "-Xklib-relative-path-base=$base"
    }
}
``` 

</tab>
</tabs>

### 在 Kotlin/JS Gradle 项目中持久保存 yarn.lock {id=persisting-yarn-lock-for-kotlin-js-gradle-projects}

> 此项功能已回移至 Kotlin 1.6.10。
>
{style="note"}

Kotlin/JS Gradle 插件现在可以持久保存 `yarn.lock` 文件，无需额外的 Gradle 配置就能锁定项目中的 npm 依赖项版本。此功能会改变默认项目结构，在项目根目录下自动生成 `kotlin-js-store` 目录，用于存放 `yarn.lock` 文件。

强烈建议将 `kotlin-js-store` 目录及其内容提交到版本控制系统。将锁文件纳入版本控制是[推荐做法](https://classic.yarnpkg.com/blog/2016/11/24/lockfiles-for-all/)，可以确保在其他开发者的计算机和 CI/CD 服务等不同环境中使用完全相同的依赖树构建应用。锁文件还能防止在新计算机上检出项目时 npm 依赖项悄然更新，从而降低安全风险。

[Dependabot](https://github.com/dependabot) 等工具也可以解析 Kotlin/JS 项目的 `yarn.lock` 文件。如果项目依赖的某个 npm 包遭到入侵，这些工具就能发出警告。

如有需要，可以在构建脚本中修改目录名和锁文件名：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin> {
    rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension>().lockFileDirectory =
        project.rootDir.resolve("my-kotlin-js-store")
    rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension>().lockFileName = "my-yarn.lock"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin) {
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).lockFileDirectory =
        file("my-kotlin-js-store")
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).lockFileName = 'my-yarn.lock'
}
``` 

</tab>
</tabs>

> 更改锁文件名可能导致依赖项检查工具无法再识别该文件。
> 
{style="warning"}

### 默认使用 --ignore-scripts 安装 npm 依赖项 {id=installation-of-npm-dependencies-with-ignore-scripts-by-default}

> 此项功能已回移至 Kotlin 1.6.10。
>
{style="note"}

Kotlin/JS Gradle 插件现在默认禁止在安装 npm 依赖项时执行[生命周期脚本](https://docs.npmjs.com/cli/v8/using-npm/scripts#life-cycle-scripts)，以降低运行遭到篡改的 npm 包中恶意代码的风险。

要恢复旧配置，可以在 `build.gradle(.kts)` 中添加以下内容，显式允许执行生命周期脚本：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin> {
    rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension>().ignoreScripts = false
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin) {
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).ignoreScripts = false
}
``` 

</tab>
</tabs>

详细了解 [Kotlin/JS Gradle 项目的 npm 依赖项](js-project-setup.md#npm-dependencies)。

## Gradle

Kotlin 1.6.20 对 Kotlin Gradle 插件做了以下变更：

* 新增用于指定 Kotlin 编译器执行策略的[属性 `kotlin.compiler.execution.strategy` 和 `compilerExecutionStrategy`](#properties-for-defining-kotlin-compiler-execution-strategy)。
* [弃用 `kapt.use.worker.api`、`kotlin.experimental.coroutines` 和 `kotlin.coroutines` 选项](#deprecation-of-build-options-for-kapt-and-coroutines)。
* [移除 `kotlin.parallel.tasks.in.project` 构建选项](#removal-of-the-kotlin-parallel-tasks-in-project-build-option)。

### 指定 Kotlin 编译器执行策略的属性 {id=properties-for-defining-kotlin-compiler-execution-strategy}

在 Kotlin 1.6.20 之前，需要通过系统属性 `-Dkotlin.compiler.execution.strategy` 指定 Kotlin 编译器执行策略，在某些情况下不太方便。Kotlin 1.6.20 引入了同名的 Gradle 属性 `kotlin.compiler.execution.strategy` 和编译任务属性 `compilerExecutionStrategy`。

原有的系统属性仍然有效，但将在后续版本中移除。

目前各属性的优先级如下：

* 任务属性 `compilerExecutionStrategy` 优先于系统属性和 Gradle 属性 `kotlin.compiler.execution.strategy`。
* Gradle 属性优先于系统属性。

这些属性可以指定以下三种编译器执行策略：

| 策略 | Kotlin 编译器的执行位置 | 支持增量编译 | 其他特点 |
|----------------|--------------------------------------|-------------------------|------------------------------------------------------------------------|
| 守护进程 | 独立的 Kotlin 守护进程 | 是 | *默认策略*。不同的 Gradle 守护进程可以共享同一个 Kotlin 守护进程。 |
| 进程内执行 | Gradle 守护进程内部 | 否 | 可以与 Gradle 守护进程共享堆内存。 |
| 进程外执行 | 每次调用都使用独立的进程 | 否 | — |


相应地，`kotlin.compiler.execution.strategy` 属性（系统属性和 Gradle 属性）的可选值如下：
1. `daemon`（默认）
2. `in-process`
3. `out-of-process`

在 `gradle.properties` 中使用 Gradle 属性 `kotlin.compiler.execution.strategy`：

```none
# gradle.properties
kotlin.compiler.execution.strategy=out-of-process
```

任务属性 `compilerExecutionStrategy` 的可选值如下：

1. `org.jetbrains.kotlin.gradle.tasks.KotlinCompilerExecutionStrategy.DAEMON`（默认）
2. `org.jetbrains.kotlin.gradle.tasks.KotlinCompilerExecutionStrategy.IN_PROCESS`
3. `org.jetbrains.kotlin.gradle.tasks.KotlinCompilerExecutionStrategy.OUT_OF_PROCESS`

在构建脚本 `build.gradle.kts` 中使用任务属性 `compilerExecutionStrategy`：

```kotlin
import org.jetbrains.kotlin.gradle.dsl.KotlinCompile
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilerExecutionStrategy

// ...

tasks.withType<KotlinCompile>().configureEach {
    compilerExecutionStrategy.set(KotlinCompilerExecutionStrategy.IN_PROCESS)
}
```

欢迎在[这条 YouTrack 任务](https://youtrack.jetbrains.com/issue/KT-49299)中反馈。

### 弃用 kapt 和协程的构建选项 {id=deprecation-of-build-options-for-kapt-and-coroutines}

Kotlin 1.6.20 调整了以下属性的弃用级别：

* 已弃用借助 `kapt.use.worker.api` 选项通过 Kotlin 守护进程运行 [kapt](kapt.md) 的方式。现在这样做会在 Gradle 输出中产生警告。从 1.3.70 开始，[kapt 默认使用 Gradle 工作进程](kapt.md#run-kapt-tasks-in-parallel)，建议继续使用这种方式。

  我们将在后续版本中移除 `kapt.use.worker.api` 选项。

* 已弃用 Gradle DSL 选项 `kotlin.experimental.coroutines` 和 `gradle.properties` 中的 `kotlin.coroutines` 属性。现在可以直接使用_挂起函数_，或在 `build.gradle(.kts)` 文件中[添加 `kotlinx.coroutines` 依赖项](gradle-configure-project.md#set-a-dependency-on-a-kotlinx-library)。
  
  有关协程的更多信息，请参阅[协程指南](coroutines-guide.md)。

### 移除 kotlin.parallel.tasks.in.project 构建选项 {id=removal-of-the-kotlin-parallel-tasks-in-project-build-option}

我们在 Kotlin 1.5.20 中宣布[弃用构建选项 `kotlin.parallel.tasks.in.project`](whatsnew1520.md#deprecation-of-the-kotlin-parallel-tasks-in-project-build-property)。Kotlin 1.6.20 已移除此选项。

视项目情况而定，在 Kotlin 守护进程中并行编译可能需要更多内存。要缓解内存不足的问题，可以[增大 Kotlin 守护进程的堆内存](gradle-compilation-and-caches.md#setting-kotlin-daemon-s-jvm-arguments)。

详细了解 Kotlin Gradle 插件[目前支持的编译器选项](gradle-compiler-options.md)。
