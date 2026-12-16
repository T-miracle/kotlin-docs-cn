[//]: # (title: Kotlin 2.0.0 新特性)

<web-summary>阅读 Kotlin 2.0.0 发布说明，了解语言新特性、Kotlin Multiplatform、JVM、Native、JS 和 Wasm 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2024 年 5 月 21 日](releases.md#release-history)_

Kotlin 2.0.0 已发布，[全新的 Kotlin K2 编译器](#kotlin-k2-compiler)正式进入稳定阶段！此版本还有以下亮点：

* [全新的 Compose 编译器 Gradle 插件](#new-compose-compiler-gradle-plugin)
* [使用 invokedynamic 生成 Lambda 函数](#generation-of-lambda-functions-using-invokedynamic)
* [kotlinx-metadata-jvm 库进入稳定阶段](#the-kotlinx-metadata-jvm-library-is-stable)
* [在 Apple 平台上使用 signpost 监控 Kotlin/Native 的 GC 性能](#monitoring-gc-performance-with-signposts-on-apple-platforms)
* [解决 Kotlin/Native 中 Objective-C 方法的冲突](#resolving-conflicts-with-objective-c-methods)
* [Kotlin/Wasm 支持具名导出](#support-for-named-export)
* [Kotlin/Wasm 中带有 @JsExport 注解的函数支持无符号基本类型](#support-for-unsigned-primitive-types-in-functions-with-jsexport)
* [默认使用 Binaryen 优化生产构建](#optimized-production-builds-by-default-using-binaryen)
* [用于配置多平台项目编译器选项的新 Gradle DSL](#new-gradle-dsl-for-compiler-options-in-multiplatform-projects)
* [用于替代 enumValues 的泛型函数进入稳定阶段](#stable-replacement-of-the-enum-class-values-generic-function)
* [AutoCloseable 接口进入稳定阶段](#stable-autocloseable-interface)

对 JetBrains 团队来说，Kotlin 2.0 是一座重要的里程碑，也是 KotlinConf 2024 的焦点。在开幕主题演讲中，我们公布了令人振奋的更新，并介绍了近期在 Kotlin 语言方面的工作。欢迎观看：

<video src="https://www.youtube.com/v/Ar73Axsz2YA" title="KotlinConf 2024 主题演讲"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

最新版 IntelliJ IDEA 和 Android Studio 已内置支持 Kotlin 2.0.0 的 Kotlin 插件。
你无需在 IDE 中更新 Kotlin 插件，
只需在构建脚本中将 [Kotlin 版本改为](releases.md#update-to-a-new-kotlin-version) 2.0.0。

* 有关 IntelliJ IDEA 对 Kotlin K2 编译器的支持详情，请参阅 [IDE 支持](#support-in-ides)。
* 有关 IntelliJ IDEA 对 Kotlin 的支持详情，请参阅 [Kotlin 版本发布](releases.md#ide-support)。

## Kotlin K2 编译器 {id=kotlin-k2-compiler}

经过长期努力，JetBrains 团队终于可以宣布 K2 编译器进入稳定阶段。
Kotlin 2.0.0 默认使用全新的 Kotlin K2 编译器，它在所有目标平台（JVM、Native、Wasm 和 JS）上均已进入[稳定阶段](components-stability.md)。新编译器大幅提升了性能，加快了语言新特性的开发进程，统一了 Kotlin 支持的所有平台的编译器实现，并为多平台项目提供了更好的架构。

为了确保新编译器的质量，JetBrains 团队从用户项目和内部项目中选取了 1,000 万行代码，并成功完成编译。另有 18,000 名开发者参与了稳定性测试，在共计 80,000 个项目中测试了新 K2 编译器，并报告了发现的问题。

为了让迁移到新编译器的过程尽可能顺利，我们编写了 [K2 编译器迁移指南](k2-compiler-migration-guide.md)。
指南介绍了新编译器的诸多优势，重点说明了迁移时可能遇到的变化，以及必要时如何回退到上一版本。

我们在一篇[博文](https://blog.jetbrains.com/kotlin/2024/04/k2-compiler-performance-benchmarks-and-how-to-measure-them-on-your-projects/)中探讨了 K2 编译器在不同项目中的性能表现。如果你想查看 K2 编译器的实际性能数据，或了解如何在自己的项目中收集性能基准测试数据，可以阅读这篇文章。

你还可以观看 KotlinConf 2024 上的这场演讲，听首席语言设计师 Michail Zarečenskij 介绍 Kotlin 语言和 K2 编译器各项特性的演进：

<video src="https://www.youtube.com/v/tAGJ5zJXJ7w" title="Kotlin 2.0 及后续版本的语言特性"/>

### K2 编译器当前的限制 {id=current-k2-compiler-limitations}

在 Gradle 项目中启用 K2 有一些限制。如果项目使用的 Gradle 版本低于
8.3，以下操作可能会受到影响：

* 编译 `buildSrc` 中的源码。
* 编译所包含的构建中的 Gradle 插件。
* 编译用于 Gradle 版本低于 8.3 的项目中的其他 Gradle 插件。
* 构建 Gradle 插件的依赖项。

如果遇到上述问题，可以采取以下措施：

* 为 `buildSrc`、所有 Gradle 插件及其依赖项设置语言版本：

  ```kotlin
  kotlin {
      compilerOptions {
          languageVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9)
          apiVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9)
      }
  }
  ```

  > 如果你为特定任务配置了语言版本和 API 版本，这些值将覆盖通过
  > `compilerOptions` 扩展设置的值。此时，语言版本和 API 版本都不应高于 1.9。
  >
  {style="note"}

* 将项目的 Gradle 版本更新到 8.3 或更高版本。

### 智能转换改进 {id=smart-cast-improvements}

在某些情况下，Kotlin 编译器可以自动将对象转换为特定类型，省去手动显式转换的步骤。这称为[智能转换](typecasts.md#smart-casts)。
Kotlin K2 编译器现在能在更多场景中进行智能转换。

在 Kotlin 2.0.0 中，我们改进了以下场景中的智能转换：

* [局部变量与后续作用域](#local-variables-and-further-scopes)
* [使用逻辑或运算符的类型检查](#type-checks-with-logical-or-operator)
* [内联函数](#inline-functions)
* [函数类型的属性](#properties-with-function-types)
* [异常处理](#exception-handling)
* [自增和自减运算符](#increment-and-decrement-operators)

#### 局部变量与后续作用域 {id=local-variables-and-further-scopes}

以前，如果在 `if` 条件中判断某个变量不为 `null`，编译器就会对其进行智能转换。
在 `if` 块的作用域内，后续代码都可以利用这一信息。

但如果在 `if` 条件**之外**将判断结果保存到变量中，`if` 条件就无法获取原变量的类型信息，因此无法进行智能转换。`when` 表达式和 `while` 循环也存在同样的问题。

从 Kotlin 2.0.0 开始，如果先声明变量，再在 `if`、`when` 或 `while` 条件中使用它，编译器就可以在相应代码块中利用已收集的变量信息进行智能转换。

这在需要将布尔条件提取为变量时很有用。你可以为变量起一个有意义的名称，既能提高代码的可读性，又能在后续代码中复用该变量。例如：

```kotlin
class Cat {
    fun purr() {
        println("Purr purr")
    }
}

fun petAnimal(animal: Any) {
    val isCat = animal is Cat
    if (isCat) {
        // In Kotlin 2.0.0, the compiler can access
        // information about isCat, so it knows that
        // animal was smart-cast to the type Cat.
        // Therefore, the purr() function can be called.
        // In Kotlin 1.9.20, the compiler doesn't know
        // about the smart cast, so calling the purr()
        // function triggers an error.
        animal.purr()
    }
}

fun main() {
    val kitty = Cat()
    petAnimal(kitty)
    // Purr purr
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-smart-casts-k2-local-variables" validate="false"}

#### 使用逻辑或运算符的类型检查 {id=type-checks-with-logical-or-operator}

在 Kotlin 2.0.0 中，如果使用逻辑或运算符 `||` 组合对某个对象的多项类型检查，编译器会将对象智能转换为这些类型最近的公共超类型。以前，编译器总是将其智能转换为 `Any` 类型。

因此，以前要访问对象的属性或调用其函数，仍需手动检查对象的类型。例如：

```kotlin
interface Status {
    fun signal() {}
}

interface Ok : Status
interface Postponed : Status
interface Declined : Status

fun signalCheck(signalStatus: Any) {
    if (signalStatus is Postponed || signalStatus is Declined) {
        // signalStatus is smart-cast to a common supertype Status
        signalStatus.signal()
        // Prior to Kotlin 2.0.0, signalStatus is smart cast 
        // to type Any, so calling the signal() function triggered an
        // Unresolved reference error. The signal() function can only 
        // be called successfully after another type check:

        // check(signalStatus is Status)
        // signalStatus.signal()
    }
}
```

> 公共超类型是联合类型的**近似表示**。Kotlin 不支持[联合类型](https://en.wikipedia.org/wiki/Union_type)。
>
{style="note"}

#### 内联函数 {id=inline-functions}

在 Kotlin 2.0.0 中，K2 编译器改变了处理内联函数的方式，可以结合其他编译器分析结果来判断进行智能转换是否安全。

具体来说，编译器现在将内联函数视为带有隐式 [`callsInPlace`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.contracts/-contract-builder/calls-in-place.html) 契约的函数。也就是说，编译器假定，传入内联函数的 Lambda 表达式若被调用，就会在该内联函数执行期间就地执行。因此，编译器可以推断，Lambda 表达式捕获的变量引用不会通过它逸出。

编译器会结合这一信息和其他分析结果，判断对捕获的变量进行智能转换是否安全。例如：

```kotlin
interface Processor {
    fun process()
}

inline fun inlineAction(f: () -> Unit) = f()

fun nextProcessor(): Processor? = null

fun runProcessor(): Processor? {
    var processor: Processor? = null
    inlineAction {
        // In Kotlin 2.0.0, the compiler knows that processor 
        // is a local variable, and inlineAction() is an inline function, so 
        // references to processor can't be leaked. Therefore, it's safe 
        // to smart-cast processor.

        // If processor isn't null, processor is smart-cast
        if (processor != null) {
            // The compiler knows that processor isn't null, so no safe call 
            // is needed
            processor.process()

            // In Kotlin 1.9.20, you have to perform a safe call:
            // processor?.process()
        }

        processor = nextProcessor()
    }

    return processor
}
```

#### 函数类型的属性 {id=properties-with-function-types}

早期 Kotlin 版本中的一个缺陷导致编译器无法对类中具有函数类型的属性进行智能转换。
Kotlin 2.0.0 的 K2 编译器修复了这个问题。例如：

```kotlin
class Holder(val provider: (() -> Unit)?) {
    fun process() {
        // In Kotlin 2.0.0, if provider isn't null, then
        // provider is smart-cast
        if (provider != null) {
            // The compiler knows that provider isn't null
            provider()

            // In 1.9.20, the compiler doesn't know that provider isn't 
            // null, so it triggers an error:
            // Reference has a nullable type '(() -> Unit)?', use explicit '?.invoke()' to make a function-like call instead
        }
    }
}
```

如果你重载了 `invoke` 运算符，这项改进也同样适用。例如：

```kotlin
interface Provider {
    operator fun invoke()
}

interface Processor : () -> String

class Holder(val provider: Provider?, val processor: Processor?) {
    fun process() {
        if (provider != null) {
            provider()
            // In 1.9.20, the compiler triggers an error: 
            // Reference has a nullable type 'Provider?' use explicit '?.invoke()' to make a function-like call instead
        }
    }
}
```

#### 异常处理 {id=exception-handling}

在 Kotlin 2.0.0 中，我们改进了异常处理，使智能转换信息可以传递到 `catch` 和 `finally` 块。编译器会跟踪对象的类型是否可空，从而提高代码的安全性。例如：

```kotlin
//sampleStart
fun testString() {
    var stringInput: String? = null
    // stringInput is smart-cast to String type
    stringInput = ""
    try {
        // The compiler knows that stringInput isn't null
        println(stringInput.length)
        // 0

        // The compiler rejects previous smart cast information for 
        // stringInput. Now stringInput has the String? type.
        stringInput = null

        // Trigger an exception
        if (2 > 1) throw Exception()
        stringInput = ""
    } catch (exception: Exception) {
        // In Kotlin 2.0.0, the compiler knows stringInput 
        // can be null, so stringInput stays nullable.
        println(stringInput?.length)
        // null

        // In Kotlin 1.9.20, the compiler says that a safe call isn't
        // needed, but this is incorrect.
    }
}

//sampleEnd
fun main() {
    testString()
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-smart-casts-k2-exception-handling"}

#### 自增和自减运算符 {id=increment-and-decrement-operators}

在 Kotlin 2.0.0 之前，编译器无法识别使用自增或自减运算符后对象类型可能发生的变化。由于编译器无法准确跟踪对象类型，代码可能会出现无法解析引用的错误。Kotlin 2.0.0 已修复此问题：

```kotlin
interface Rho {
    operator fun inc(): Sigma = TODO()
}

interface Sigma : Rho {
    fun sigma() = Unit
}

interface Tau {
    fun tau() = Unit
}

fun main(input: Rho) {
    var unknownObject: Rho = input

    // Check if unknownObject inherits from the Tau interface
    // Note, it's possible that unknownObject inherits from both
    // Rho and Tau interfaces.
    if (unknownObject is Tau) {

        // Use the overloaded inc() operator from interface Rho.
        // In Kotlin 2.0.0, the type of unknownObject is smart-cast to
        // Sigma.
        ++unknownObject

        // In Kotlin 2.0.0, the compiler knows unknownObject has type
        // Sigma, so the sigma() function can be called successfully.
        unknownObject.sigma()

        // In Kotlin 1.9.20, the compiler doesn't perform a smart cast
        // when inc() is called so the compiler still thinks that 
        // unknownObject has type Tau. Calling the sigma() function 
        // throws a compile-time error.
        
        // In Kotlin 2.0.0, the compiler knows unknownObject has type
        // Sigma, so calling the tau() function throws a compile-time 
        // error.
        unknownObject.tau()
        // Unresolved reference 'tau'

        // In Kotlin 1.9.20, since the compiler mistakenly thinks that 
        // unknownObject has type Tau, the tau() function can be called,
        // but it throws a ClassCastException.
    }
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-smart-casts-k2-increment-decrement-operators" validate="false"}

### Kotlin Multiplatform 改进 {id=kotlin-multiplatform-improvements}

在 Kotlin 2.0.0 中，我们针对 Kotlin Multiplatform 对 K2 编译器做了以下改进：

* [在编译期间分离通用源码和平台源码](#separation-of-common-and-platform-sources-during-compilation)
* [预期声明与实际声明可以具有不同的可见性级别](#different-visibility-levels-of-expected-and-actual-declarations)

#### 在编译期间分离通用源码和平台源码 {id=separation-of-common-and-platform-sources-during-compilation}

以前，受设计所限，Kotlin 编译器在编译期间无法将通用源码集与平台源码集分开。因此，通用代码可以访问平台代码，导致各平台上的行为不一致。此外，通用代码的部分编译器设置和依赖项也会意外地影响平台代码。

在 Kotlin 2.0.0 中，我们为新的 Kotlin K2 编译器重新设计了编译方案，确保严格分离通用源码集和平台源码集。使用[预期函数与实际函数](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html#expected-and-actual-functions)时，这一变化最为明显。
以前，通用代码中的函数调用可能会解析到平台代码中的函数。例如：

<table>
   <tr>
       <td>通用代码</td>
       <td>平台代码</td>
   </tr>
   <tr>
<td>

```kotlin
fun foo(x: Any) = println("common foo")

fun exampleFunction() {
    foo(42)
}
```

</td>
<td>

```kotlin
// JVM
fun foo(x: Int) = println("platform foo")

// JavaScript
// There is no foo() function overload
// on the JavaScript platform
```

</td>
</tr>
</table>

在此示例中，通用代码的行为因运行平台而异：

* 在 JVM 平台上，通用代码中的 `foo()` 调用会执行平台代码中的 `foo()` 函数，
  输出 `platform foo`。
* 在 JavaScript 平台上，由于平台代码中没有对应函数，通用代码中的 `foo()` 调用
  会执行通用代码中的 `foo()` 函数，输出 `common foo`。

在 Kotlin 2.0.0 中，通用代码无法访问平台代码，因此在这两个平台上，`foo()` 调用都会解析到通用代码中的 `foo()` 函数，输出 `common foo`。

除了提高跨平台行为的一致性，我们还着力解决了 IntelliJ IDEA 或 Android Studio 与编译器行为不一致的问题。例如，以前使用[预期类与实际类](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html#expected-and-actual-classes)时，会出现以下情况：

<table>
   <tr>
       <td>通用代码</td>
       <td>平台代码</td>
   </tr>
   <tr>
<td>

```kotlin
expect class Identity {
    fun confirmIdentity(): String
}

fun common() {
    // Before 2.0.0,
    // it triggers an IDE-only error
    Identity().confirmIdentity()
    // RESOLUTION_TO_CLASSIFIER : Expected class
    // Identity has no default constructor.
}
```

</td>
<td>

```kotlin
actual class Identity {
    actual fun confirmIdentity() = "expect class fun: jvm"
}
```

</td>
</tr>
</table>

在此示例中，预期类 `Identity` 没有默认构造函数，因此在通用代码中无法调用它的默认构造函数。
以前，只有 IDE 会报错，代码在 JVM 上仍能成功编译。现在，编译器也会正确报错：

```none
Expected class 'expect class Identity : Any' does not have default constructor
```

##### 解析行为保持不变的情况 {id=when-resolution-behavior-doesn-t-change}

我们还在向新的编译方案迁移，因此，调用其他源码集中的函数时，解析行为仍保持不变。你主要会在通用代码中使用多平台库的重载函数时注意到这种差异。

假设某个库有两个签名不同的 `whichFun()` 函数：

```kotlin
// Example library

// MODULE: common
fun whichFun(x: Any) = println("common function")

// MODULE: JVM
fun whichFun(x: Int) = println("platform function")
```

如果在通用代码中调用 `whichFun()`，编译器会将该调用解析到库中与实参类型最匹配的函数：

```kotlin
// A project that uses the example library for the JVM target

// MODULE: common
fun main() {
    whichFun(2)
    // platform function
}
```

如果不使用外部库，而是在当前项目的通用源码集和 JVM 源码集中分别声明 `whichFun()` 的两个重载，通用代码就无法访问平台专属版本。因此，下面的调用会解析到通用源码集中的函数：

```kotlin
// Example library isn't used

// MODULE: common
fun whichFun(x: Any) = println("common function")

fun main() {
    whichFun(2)
    // common function
}

// MODULE: JVM
fun whichFun(x: Int) = println("platform function")
```

与多平台库类似，`commonTest` 模块位于单独的源码集中，因此仍然可以访问平台专属代码。由此，`commonTest` 模块中函数调用的解析行为也与旧编译方案一致。

未来，我们会让这些情况的处理方式与新编译方案更加一致。

#### 预期声明与实际声明可以具有不同的可见性级别 {id=different-visibility-levels-of-expected-and-actual-declarations}

在 Kotlin 2.0.0 之前，如果在 Kotlin Multiplatform 项目中使用[预期声明与实际声明](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)，
两者必须具有相同的[可见性级别](visibility-modifiers.md)。
Kotlin 2.0.0 允许两者的可见性级别不同，但**仅限于**实际声明的可见范围_大于_预期声明的情况。例如：

```kotlin
expect internal class Attribute // Visibility is internal
actual class Attribute          // Visibility is public by default,
                                // which is more permissive
```

同样，如果在实际声明中使用[类型别名](type-aliases.md)，其**底层类型**的可见范围应大于或等于预期声明的可见范围。例如：

```kotlin
expect internal class Attribute                 // Visibility is internal
internal actual typealias Attribute = Expanded

class Expanded                                  // Visibility is public by default,
                                                // which is more permissive
```

### 对编译器插件的支持 {id=compiler-plugins-support}

目前，Kotlin K2 编译器支持以下 Kotlin 编译器插件：

* [`all-open`](all-open-plugin.md)
* [AtomicFU](https://github.com/Kotlin/kotlinx-atomicfu)
* [`jvm-abi-gen`](https://github.com/JetBrains/kotlin/tree/master/plugins/jvm-abi-gen)
* [`js-plain-objects`](https://github.com/JetBrains/kotlin/tree/master/plugins/js-plain-objects)
* [kapt](whatsnew1920.md#preview-kapt-compiler-plugin-with-k2)
* [Lombok](lombok.md)
* [`no-arg`](no-arg-plugin.md)
* [Parcelize](https://plugins.gradle.org/plugin/org.jetbrains.kotlin.plugin.parcelize)
* [SAM with receiver](sam-with-receiver-plugin.md)
* [serialization](serialization.md)
* [Power-assert](power-assert.md)

此外，Kotlin K2 编译器还支持：

* [Jetpack Compose](https://developer.android.com/jetpack/compose) 编译器插件 2.0.0，
  该插件已[迁入 Kotlin 仓库](https://android-developers.googleblog.com/2024/04/jetpack-compose-compiler-moving-to-kotlin-repository.html)。
* [Kotlin 符号处理（KSP）插件](ksp-overview.md)（从 [KSP2](https://android-developers.googleblog.com/2023/12/ksp2-preview-kotlin-k2-standalone.html) 开始）。

> 如果还使用了其他编译器插件，请查阅各插件的文档，确认它们是否兼容 K2。
>
{style="tip"}

### 实验性 Kotlin Power-assert 编译器插件 {id=experimental-kotlin-power-assert-compiler-plugin}

> Kotlin Power-assert 插件处于[实验阶段](components-stability.md#stability-levels-explained)，
> 随时可能发生变化。
>
{style="warning"}

Kotlin 2.0.0 引入了实验性的 Power-assert 编译器插件。该插件在失败消息中加入上下文信息，改善了测试编写体验，让调试更轻松高效。

为了编写有效的测试，开发者往往需要使用复杂的断言库。Power-assert 插件可以自动生成包含断言表达式中间值的失败消息，简化了这一过程，
帮助开发者快速了解测试失败的原因。

测试中的断言失败时，改进后的错误消息会显示断言中所有变量和子表达式的值，让你一眼看出是条件中的哪一部分导致了失败。这对检查多个条件的复杂断言尤其有用。

要在项目中启用该插件，请在 `build.gradle(.kts)` 文件中进行配置：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("multiplatform") version "2.0.0"
    kotlin("plugin.power-assert") version "2.0.0"
}

powerAssert {
    functions = listOf("kotlin.assert", "kotlin.test.assertTrue")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '2.0.0'
    id 'org.jetbrains.kotlin.plugin.power-assert' version '2.0.0'
}

powerAssert {
    functions = ["kotlin.assert", "kotlin.test.assertTrue"]
}
```

</tab>
</tabs>

在文档中详细了解 [Kotlin Power-assert 插件](power-assert.md)。

### 如何启用 Kotlin K2 编译器 {id=how-to-enable-the-kotlin-k2-compiler}

从 Kotlin 2.0.0 开始，Kotlin K2 编译器默认启用，无需额外操作。

### 在 Kotlin Playground 中试用 Kotlin K2 编译器 {id=try-the-kotlin-k2-compiler-in-kotlin-playground}

Kotlin Playground 支持 2.0.0 版。[立即试用！](https://pl.kotl.in/czuoQprce)

### IDE 支持 {id=support-in-ides}

默认情况下，IntelliJ IDEA 和 Android Studio 仍使用旧版编译器来实现代码分析、代码补全、高亮显示等 IDE 功能。要在 IDE 中完整体验 Kotlin 2.0，请启用 K2 模式。

在 IDE 中前往 **Settings** | **Languages & Frameworks** | **Kotlin**，选中 **Enable K2 mode**。
IDE 随后会使用 K2 模式分析代码。

![启用 K2 模式](k2-mode.png){width=200}

启用 K2 模式后，由于编译器行为发生变化，IDE 的分析结果可能会有所不同。请参阅[迁移指南](k2-compiler-migration-guide.md)，了解新 K2 编译器与旧版编译器的区别。

* 在[我们的博客](https://blog.jetbrains.com/idea/2024/11/k2-mode-becomes-stable/)中详细了解 K2 模式。
* 我们正在积极收集有关 K2 模式的反馈，欢迎在[公开 Slack 频道](https://kotlinlang.slack.com/archives/C0B8H786P)中分享你的看法。

### 反馈对新 K2 编译器的意见 {id=leave-your-feedback-on-the-new-k2-compiler}

欢迎提供任何反馈！

* 请在[问题跟踪系统](https://kotl.in/issue)中报告你在使用新 K2 编译器时遇到的问题。
* [启用“Send usage statistics”选项](https://www.jetbrains.com/help/idea/settings-usage-statistics.html)，
  允许 JetBrains 收集有关 K2 使用情况的匿名数据。

## Kotlin/JVM

从 2.0.0 版开始，编译器可以生成包含 Java 22 字节码的类。
此版本还带来了以下变更：

* [使用 invokedynamic 生成 Lambda 函数](#generation-of-lambda-functions-using-invokedynamic)
* [kotlinx-metadata-jvm 库进入稳定阶段](#the-kotlinx-metadata-jvm-library-is-stable)

### 使用 invokedynamic 生成 Lambda 函数 {id=generation-of-lambda-functions-using-invokedynamic}

Kotlin 2.0.0 默认使用新的方式生成 Lambda 函数，即使用 `invokedynamic`。与传统的生成匿名类的方式相比，这一变化减小了应用的二进制文件体积。

从第一个版本起，Kotlin 就将 Lambda 表达式编译成匿名类。从 [Kotlin 1.5.0](whatsnew15.md#lambdas-via-invokedynamic) 开始，可以使用编译器选项 `-Xlambdas=indy` 改用 `invokedynamic` 生成 Lambda 函数。在 Kotlin
2.0.0 中，`invokedynamic` 成为默认的生成方式。这种方式能减小二进制文件体积，还能让 Kotlin 更好地利用 JVM 的优化，使应用受益于 JVM 当前和未来的性能改进。

目前，与常规的 Lambda 编译方式相比，这种方式有三项限制：

* 使用 `invokedynamic` 编译的 Lambda 表达式无法序列化。
* 实验性 [`reflect()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.jvm/reflect.html) API 不支持
  由 `invokedynamic` 生成的 Lambda 函数。
* 对此类 Lambda 表达式调用 `.toString()` 得到的字符串可读性较差：

```kotlin
fun main() {
    println({})

    // With Kotlin 1.9.24 and reflection, returns
    // () -> kotlin.Unit
    
    // With Kotlin 2.0.0, returns
    // FileKt$$Lambda$13/0x00007f88a0004608@506e1b77
}
```

要保留生成 Lambda 函数的旧行为，可以选择以下方式之一：

* 为特定的 Lambda 表达式添加 `@JvmSerializableLambda` 注解。
* 使用编译器选项 `-Xlambdas=class`，以旧方式生成模块中的所有 Lambda 函数。

### kotlinx-metadata-jvm 库进入稳定阶段 {id=the-kotlinx-metadata-jvm-library-is-stable}

在 Kotlin 2.0.0 中，`kotlinx-metadata-jvm` 库进入了[稳定阶段](components-stability.md#stability-levels-explained)。该库的包名和坐标现已改用 `kotlin`，你可以通过 `kotlin-metadata-jvm`（去掉了“x”）找到它。

以前，`kotlinx-metadata-jvm` 库有独立的发布计划和版本号。今后，我们会按照 Kotlin 的发布周期构建和发布 `kotlin-metadata-jvm` 的更新，并提供与 Kotlin 标准库相同的向后兼容性保证。

`kotlin-metadata-jvm` 库提供了一套 API，用于读取和修改
Kotlin/JVM 编译器生成的二进制文件中的元数据。

<!-- Learn more about the `kotlinx-metadata-jvm` library in the [documentation](kotlin-metadata-jvm.md). -->

## Kotlin/Native

此版本包含以下变更：

* [使用 signpost 监控 GC 性能](#monitoring-gc-performance-with-signposts-on-apple-platforms)
* [解决 Objective-C 方法冲突](#resolving-conflicts-with-objective-c-methods)
* [调整 Kotlin/Native 中编译器实参的日志级别](#changed-log-level-for-compiler-arguments)
* [为 Kotlin/Native 显式添加标准库和平台依赖项](#explicitly-added-standard-library-and-platform-dependencies-to-kotlin-native)
* [Gradle 配置缓存中的任务错误](#tasks-error-in-gradle-configuration-cache)

### 在 Apple 平台上使用 signpost 监控 GC 性能 {id=monitoring-gc-performance-with-signposts-on-apple-platforms}

以前，只能通过查看日志来监控 Kotlin/Native 垃圾回收器（GC）的性能，而这些日志没有与常用于排查 iOS 应用性能问题的工具集 Xcode Instruments 集成。

从 Kotlin 2.0.0 开始，GC 会通过 Instruments 中可见的 signpost（事件标记）报告暂停。借助 signpost，你可以在应用中记录自定义日志。现在，调试 iOS 应用性能时，你可以检查 GC 暂停与应用卡顿是否发生在同一时间。

在[文档](native-memory-manager.md#monitor-gc-performance)中详细了解如何分析 GC 性能。

### 解决 Objective-C 方法冲突 {id=resolving-conflicts-with-objective-c-methods}

Objective-C 方法可以具有不同的名称，但参数的数量和类型相同。例如 [`locationManager:didEnterRegion:`](https://developer.apple.com/documentation/corelocation/cllocationmanagerdelegate/1423560-locationmanager?language=objc) 和 [`locationManager:didExitRegion:`](https://developer.apple.com/documentation/corelocation/cllocationmanagerdelegate/1423630-locationmanager?language=objc)。
在 Kotlin 中，这些方法具有相同的签名，因此尝试使用它们时会触发重载冲突错误。

以前，你必须手动抑制重载冲突诊断才能避免这一编译错误。为了改善 Kotlin 与 Objective-C 的互操作性，Kotlin 2.0.0 引入了新的 `@ObjCSignatureOverride` 注解。

如果从 Objective-C 类继承了多个参数类型相同但参数名不同的函数，此注解会指示 Kotlin 编译器忽略重载冲突。

使用此注解也比笼统地抑制错误更安全。它仅适用于重写 Objective-C 方法的场景，这些场景已获得支持并经过测试。笼统地抑制错误则可能掩盖重要错误，导致代码在没有任何提示的情况下出问题。

### 调整编译器实参的日志级别 {id=changed-log-level-for-compiler-arguments}

在此版本中，`compile`、`link` 和 `cinterop` 等 Kotlin/Native Gradle 任务中编译器实参的日志级别已从 `info` 改为 `debug`。

默认级别改为 `debug` 后，日志级别与其他 Gradle 编译任务保持一致，调试日志中会包含所有编译器实参等详细信息。

### 为 Kotlin/Native 显式添加标准库和平台依赖项
{id=explicitly-added-standard-library-and-platform-dependencies-to-kotlin-native}

以前，Kotlin/Native 编译器会隐式解析标准库和平台依赖项，导致 Kotlin Gradle 插件在不同 Kotlin 目标平台上的行为不一致。

现在，Kotlin/Native 的每个 Gradle 编译单元都会通过 `compileDependencyFiles` [编译参数](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#compilation-parameters)将标准库和平台依赖项显式加入编译期库路径。

### Gradle 配置缓存中的任务错误 {id=tasks-error-in-gradle-configuration-cache}

从 Kotlin 2.0.0 开始，你可能会遇到配置缓存错误，提示 `invocation of Task.project at execution time is unsupported`（不支持在执行时调用 Task.project）。

该错误会出现在 `NativeDistributionCommonizerTask` 和 `KotlinNativeCompile` 等任务中。

不过，这是一则误报。真正的问题在于构建中存在与
Gradle 配置缓存不兼容的任务，例如 `publish*` 任务。

错误消息指向了其他原因，因此你可能很难立即发现这一点。

由于错误报告没有明确指出真正的原因，[Gradle 团队已着手修正报告](https://github.com/gradle/gradle/issues/21290)。

## Kotlin/Wasm

Kotlin 2.0.0 提升了性能，并改进了与 JavaScript 的互操作性：

* [默认使用 Binaryen 优化生产构建](#optimized-production-builds-by-default-using-binaryen)
* [支持具名导出](#support-for-named-export)
* [带有 `@JsExport` 注解的函数支持无符号基本类型](#support-for-unsigned-primitive-types-in-functions-with-jsexport)
* [在 Kotlin/Wasm 中生成 TypeScript 声明文件](#generation-of-typescript-declaration-files-in-kotlin-wasm)
* [支持捕获 JavaScript 异常](#support-for-catching-javascript-exceptions)
* [可选择启用对新异常处理提案的支持](#new-exception-handling-proposal-is-now-supported-as-an-option)
* [将 `withWasm()` 函数拆分为 JS 和 WASI 两个变体](#the-withwasm-function-is-split-into-js-and-wasi-variants)

### 默认使用 Binaryen 优化生产构建 {id=optimized-production-builds-by-default-using-binaryen}

现在，Kotlin/Wasm 工具链会在所有项目的生产编译中自动使用 [Binaryen](https://github.com/WebAssembly/binaryen) 工具，无需像以前那样手动配置。我们预计这将提高运行时性能并减小项目的二进制文件体积。

> 此变更仅影响生产编译。开发编译流程保持不变。
>
{style="note"}

### 支持具名导出 {id=support-for-named-export}

以前，Kotlin/Wasm 导出的所有声明都通过默认导出的方式引入 JavaScript：

```javascript
//JavaScript:
import Module from "./index.mjs"

Module.add()
```

现在，可以按名称逐个导入带有 `@JsExport` 注解的 Kotlin 声明：

```kotlin
// Kotlin:
@JsExport
fun add(a: Int, b: Int) = a + b
```

```javascript
//JavaScript:
import { add } from "./index.mjs"
```

具名导出让 Kotlin 模块与 JavaScript 模块之间的代码共享更简单，提高了代码可读性，也方便你管理模块间的依赖关系。

### 带有 @JsExport 注解的函数支持无符号基本类型 {id=support-for-unsigned-primitive-types-in-functions-with-jsexport}

从 Kotlin 2.0.0 开始，可以在外部声明以及带有 `@JsExport` 注解的函数中使用[无符号基本类型](unsigned-integer-types.md)。该注解让 JavaScript 代码可以调用 Kotlin/Wasm 函数。

以前，[无符号基本类型](unsigned-integer-types.md)无法直接用于导出声明和外部声明。现在，你可以导出以无符号基本类型作为返回类型或参数类型的函数，也可以使用返回或接收无符号基本类型的外部声明。

有关 Kotlin/Wasm 与 JavaScript 互操作的更多信息，请参阅[文档](wasm-js-interop.md#use-javascript-code-in-kotlin)。

### 在 Kotlin/Wasm 中生成 TypeScript 声明文件
{id=generation-of-typescript-declaration-files-in-kotlin-wasm}

> 在 Kotlin/Wasm 中生成 TypeScript 声明文件的功能处于[实验阶段](components-stability.md#stability-levels-explained)，
> 随时可能被移除或更改。
>
{style="warning"}

在 Kotlin 2.0.0 中，Kotlin/Wasm 编译器可以根据 Kotlin 代码中所有带有 `@JsExport` 注解的声明生成 TypeScript 类型定义。IDE 和 JavaScript 工具可利用这些定义提供代码自动补全、辅助类型检查，让你更轻松地在 JavaScript 中引入 Kotlin 代码。

Kotlin/Wasm 编译器会收集所有带有 `@JsExport` 注解的[顶层函数](wasm-js-interop.md#functions-with-the-jsexport-annotation)，并在 `.d.ts` 文件中自动生成 TypeScript 类型定义。

要生成 TypeScript 类型定义，请在 `build.gradle(.kts)` 文件的 `wasmJs {}` 块中添加 `generateTypeScriptDefinitions()` 函数：

```kotlin
kotlin {
    wasmJs {
        binaries.executable()
        browser {
        }
        generateTypeScriptDefinitions()
    }
}
```

### 支持捕获 JavaScript 异常 {id=support-for-catching-javascript-exceptions}

以前，Kotlin/Wasm 代码无法捕获 JavaScript 异常，因此很难处理程序中源自 JavaScript 端的错误。

在 Kotlin 2.0.0 中，Kotlin/Wasm 支持捕获 JavaScript 异常。你可以在 `try-catch` 块中指定 `Throwable` 或 `JsException` 等类型，妥善处理这些错误。

此外，无论是否发生异常都会执行的 `finally` 块也能正常工作了。目前虽然可以捕获 JavaScript 异常，但发生异常时尚不提供调用栈等额外信息。[我们正在开发这些功能](https://youtrack.jetbrains.com/issue/KT-68185/WasmJs-Attach-js-exception-object-to-JsException)。

### 可选择启用对新异常处理提案的支持 {id=new-exception-handling-proposal-is-now-supported-as-an-option}

此版本的 Kotlin/Wasm 新增了对 WebAssembly 新版[异常处理提案](https://github.com/WebAssembly/exception-handling/blob/main/proposals/exception-handling/Exceptions.md)的支持。

此更新让新提案的实现满足了 Kotlin 的要求，使 Kotlin/Wasm 能够在仅支持最新版提案的虚拟机上运行。

要启用新的异常处理提案，请使用默认关闭的编译器选项 `-Xwasm-use-new-exception-proposal`。

### 将 withWasm() 函数拆分为 JS 和 WASI 两个变体 {id=the-withwasm-function-is-split-into-js-and-wasi-variants}

以前用于向层次结构模板提供 Wasm 目标平台的 `withWasm()` 函数已弃用，请改用专门的 `withWasmJs()` 和 `withWasmWasi()` 函数。

现在，你可以在定义树结构时将 WASI 和 JS 目标平台分到不同组中。

## Kotlin/JS

此版本为 Kotlin 引入了面向现代 JS 的编译支持，涵盖更多 ES2015 标准特性。主要变更包括：

* [新的编译目标](#new-compilation-target)
* [将挂起函数编译为 ES2015 生成器](#suspend-functions-as-es2015-generators)
* [向 main 函数传递实参](#passing-arguments-to-the-main-function)
* [Kotlin/JS 项目支持按文件编译](#per-file-compilation-for-kotlin-js-projects)
* [改进集合的互操作性](#improved-collection-interoperability)
* [支持 createInstance()](#support-for-createinstance)
* [支持类型安全的普通 JavaScript 对象](#support-for-type-safe-plain-javascript-objects)
* [支持 npm 包管理器](#support-for-npm-package-manager)
* [编译任务变更](#changes-to-compilation-tasks)
* [停止提供旧版 Kotlin/JS JAR 构件](#discontinuing-legacy-kotlin-js-jar-artifacts)

### 新的编译目标 {id=new-compilation-target}

Kotlin 2.0.0 为 Kotlin/JS 新增了编译目标 `es2015`。通过它，你可以一次性启用 Kotlin 支持的所有 ES2015 特性。

可以在 `build.gradle(.kts)` 文件中按如下方式设置：

```kotlin
kotlin {
    js {
        compilerOptions {
            target.set("es2015")
        }
    }
}
```

新目标会自动启用 [ES 类与模块](whatsnew19.md#experimental-support-for-es2015-classes-and-modules)以及新支持的 [ES 生成器](#suspend-functions-as-es2015-generators)。

### 将挂起函数编译为 ES2015 生成器 {id=suspend-functions-as-es2015-generators}

此版本[实验性地支持](components-stability.md#stability-levels-explained)将[挂起函数](composing-suspending-functions.md)编译为 ES2015 生成器。

用生成器替代状态机有望减小项目最终的打包体积。例如，
JetBrains 团队使用 ES2015 生成器后，Space 项目的打包体积缩小了 20%。

[在官方文档中详细了解 ES2015（ECMAScript 2015，又称 ES6）](https://262.ecma-international.org/6.0/)。

### 向 main 函数传递实参 {id=passing-arguments-to-the-main-function}

从 Kotlin 2.0.0 开始，你可以指定 `main()` 函数的 `args` 来源。这让你更容易使用命令行和传递实参。

为此，请在 `js {}` 块中使用新的 `passAsArgumentToMainFunction()` 函数，传入返回字符串数组的表达式：

```kotlin
kotlin {
    js {
        binary.executable()
        passAsArgumentToMainFunction("Deno.args")
    }
}
```

该表达式在运行时求值，结果将作为 `args: Array<String>` 实参传给 `main()` 函数。

如果使用 Node.js 运行时，还可以使用一个专用别名。只需配置一次，就能将 `process.argv` 传给 `args` 参数，无需每次手动添加：

```kotlin
kotlin {
    js {
        binary.executable()
        nodejs {
            passProcessArgvToMainFunction()
        }
    }
}
```

### Kotlin/JS 项目支持按文件编译
{id=per-file-compilation-for-kotlin-js-projects}

Kotlin 2.0.0 为 Kotlin/JS 项目的输出新增了一种粒度选项。你现在可以配置按文件编译，为每个 Kotlin 文件生成一个 JavaScript 文件。这有助于显著减小最终打包体积，缩短程序加载时间。

以前只有两种输出选项。Kotlin/JS 编译器可以为整个项目生成单个 `.js` 文件，但该文件可能过大，使用起来不方便。哪怕只需要使用项目中的一个函数，也必须将整个 JavaScript 文件作为依赖项引入。另一种方式是配置编译器，为项目中的每个模块生成单独的 `.js` 文件。这仍是默认选项。

考虑到模块文件也可能过大，Kotlin 2.0.0 增加了粒度更细的输出方式，为每个 Kotlin 文件生成一个 JavaScript 文件（如果包含导出声明，则生成两个）。请按以下步骤启用按文件编译模式：

1. 在构建文件中添加 [`useEsModules()`](whatsnew19.md#experimental-support-for-es2015-classes-and-modules) 函数，
   以支持 ECMAScript 模块：

   ```kotlin
   // build.gradle.kts
   kotlin {
       js(IR) {
           useEsModules() // Enables ES2015 modules
           browser()
       }
   }
   ```

   也可以使用新的 `es2015` [编译目标](#new-compilation-target)。

2. 使用编译器选项 `-Xir-per-file`，或在 `gradle.properties` 文件中添加：

   ```none
   # gradle.properties
   kotlin.js.ir.output.granularity=per-file // `per-module` is the default
   ```

### 改进集合的互操作性 {id=improved-collection-interoperability}

从 Kotlin 2.0.0 开始，可以将签名中包含 Kotlin 集合类型的声明导出到
JavaScript（以及 TypeScript）。此功能适用于 `Set`、`Map`、`List` 及其对应的可变集合类型。

要在 JavaScript 中使用 Kotlin 集合，请先为所需声明添加 [`@JsExport`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/-js-export/) 注解：

```kotlin
// Kotlin
@JsExport
data class User(
    val name: String,
    val friends: List<User> = emptyList()
)

@JsExport
val me = User(
    name = "Me",
    friends = listOf(User(name = "Kodee"))
)
```

然后，就可以在 JavaScript 中像使用普通 JavaScript 数组一样使用这些集合：

```javascript
// JavaScript
import { User, me, KtList } from "my-module"

const allMyFriendNames = me.friends
    .asJsReadonlyArrayView()
    .map(x => x.name) // ['Kodee']
```

> 目前还无法在 JavaScript 中创建 Kotlin 集合。我们计划在 Kotlin 2.0.20 中添加此功能。
>
{style="note"}

### 支持 createInstance() {id=support-for-createinstance}

从 Kotlin 2.0.0 开始，可以在 Kotlin/JS 目标平台上使用 [`createInstance()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.full/create-instance.html) 函数。以前，该函数仅在 JVM 上可用。

[KClass](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-class/) 接口中的这个函数可以创建指定类的新实例，适合在运行时获取 Kotlin 类的引用后使用。

### 支持类型安全的普通 JavaScript 对象 {id=support-for-type-safe-plain-javascript-objects}

> `js-plain-objects` 插件处于[实验阶段](components-stability.md#stability-levels-explained)，
> 随时可能被移除或更改。`js-plain-objects` 插件**仅**支持 K2 编译器。
>
{style="warning"}

为了方便使用 JavaScript API，Kotlin 2.0.0 提供了新的 [`js-plain-objects`](https://github.com/JetBrains/kotlin/tree/master/plugins/js-plain-objects) 插件，用于创建类型安全的普通 JavaScript 对象。该插件会检查代码中带有 `@JsPlainObject` 注解的[外部接口](wasm-js-interop.md#external-interfaces)，并添加：

* 伴生对象中的内联 `invoke` 运算符函数，可用作构造函数。
* `.copy()` 函数，用于创建对象的副本，同时调整部分属性。

例如：

```kotlin
import kotlinx.js.JsPlainObject

@JsPlainObject
external interface User {
    var name: String
    val age: Int
    val email: String?
}

fun main() {
    // Creates a JavaScript object
    val user = User(name = "Name", age = 10)
    // Copies the object and adds an email
    val copy = user.copy(age = 11, email = "some@user.com")

    println(JSON.stringify(user))
    // { "name": "Name", "age": 10 }
    println(JSON.stringify(copy))
    // { "name": "Name", "age": 11, "email": "some@user.com" }
}
```

通过这种方式创建 JavaScript 对象更安全，因为在编译时就能发现错误，IDE 甚至可以直接高亮显示这些错误，无需等到运行时。

请看下面的示例。它使用外部接口描述 JavaScript 对象的结构，并通过 `fetch()` 函数与 JavaScript API 交互：

```kotlin
import kotlinx.js.JsPlainObject

@JsPlainObject
external interface FetchOptions {
    val body: String?
    val method: String
}

// A wrapper for Window.fetch
suspend fun fetch(url: String, options: FetchOptions? = null) = TODO("Add your custom behavior here")

// A compile-time error is triggered as "metod" is not recognized
// as method
fetch("https://google.com", options = FetchOptions(metod = "POST"))
// A compile-time error is triggered as method is required
fetch("https://google.com", options = FetchOptions(body = "SOME STRING")) 
```

相比之下，如果改用 `js()` 函数创建 JavaScript 对象，错误只有在运行时才会被发现，甚至可能完全不会触发：

```kotlin
suspend fun fetch(url: String, options: FetchOptions? = null) = TODO("Add your custom behavior here")

// No error is triggered. As "metod" is not recognized, the wrong method 
// (GET) is used.
fetch("https://google.com", options = js("{ metod: 'POST' }"))

// By default, the GET method is used. A runtime error is triggered as 
// body shouldn't be present.
fetch("https://google.com", options = js("{ body: 'SOME STRING' }"))
// TypeError: Window.fetch: HEAD or GET Request cannot have a body
```

要使用 `js-plain-objects` 插件，请将以下内容添加到 `build.gradle(.kts)` 文件中：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("plugin.js-plain-objects") version "2.0.0"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.plugin.js-plain-objects" version "2.0.0"
}
```

</tab>
</tabs>

### 支持 npm 包管理器 {id=support-for-npm-package-manager}

以前，Kotlin Multiplatform Gradle 插件只能使用 [Yarn](https://yarnpkg.com/lang/en/) 作为包管理器来下载和安装 npm 依赖项。从 Kotlin 2.0.0 开始，你也可以选择 [npm](https://www.npmjs.com/) 作为包管理器，这样在配置环境时就能少管理一个工具。

为保持向后兼容，默认包管理器仍为 Yarn。要使用 npm 作为包管理器，请在 `gradle.properties` 文件中设置以下属性：

```kotlin
kotlin.js.yarn = false
```

### 编译任务变更 {id=changes-to-compilation-tasks}

以前，`webpack` 和 `distributeResources` 两个编译任务的目标目录相同。此外，`distribution` 任务也将 `dist` 声明为输出目录，导致输出重叠并触发编译警告。

为此，从 Kotlin 2.0.0 开始，我们做了以下调整：

* `webpack` 任务现在使用单独的目标目录。
* 彻底移除了 `distributeResources` 任务。
* `distribution` 任务现在的类型为 `Copy`，目标目录为 `dist`。

### 停止提供旧版 Kotlin/JS JAR 构件
{id=discontinuing-legacy-kotlin-js-jar-artifacts}

从 Kotlin 2.0.0 开始，Kotlin 发行版不再包含扩展名为 `.jar` 的旧版 Kotlin/JS 构件。使用这些构件的旧版 Kotlin/JS 编译器已停止支持，采用 `klib` 格式的 IR 编译器也不需要它们。

## Gradle 改进 {id=gradle-improvements}

Kotlin 2.0.0 完全兼容 Gradle 6.8.3 至 8.5。你也可以使用更新的 Gradle 版本，最高可用到最新版，但可能会看到弃用警告，或遇到部分 Gradle 新功能无法正常工作的情况。

此版本包含以下变更：

* [用于配置多平台项目编译器选项的新 Gradle DSL](#new-gradle-dsl-for-compiler-options-in-multiplatform-projects)
* [全新的 Compose 编译器 Gradle 插件](#new-compose-compiler-gradle-plugin)
* [新增用于区分 JVM 和 Android 发布库的属性](#new-attribute-to-distinguish-jvm-and-android-published-libraries)
* [改进 Kotlin/Native 中 CInteropProcess 的 Gradle 依赖处理](#improved-gradle-dependency-handling-for-cinteropprocess-in-kotlin-native)
* [Gradle 中的可见性变更](#visibility-changes-in-gradle)
* [Gradle 项目中存放 Kotlin 数据的新目录](#new-directory-for-kotlin-data-in-gradle-projects)
* [按需下载 Kotlin/Native 编译器](#kotlin-native-compiler-downloaded-when-needed)
* [弃用定义编译器选项的旧方式](#deprecated-old-ways-of-defining-compiler-options)
* [提高支持的最低 AGP 版本](#bumped-minimum-supported-agp-version)
* [新增用于试用最新语言版本的 Gradle 属性](#new-gradle-property-for-trying-the-latest-language-version)
* [构建报告新增 JSON 输出格式](#new-json-output-format-for-build-reports)
* [kapt 配置从父配置继承注解处理器](#kapt-configurations-inherit-annotation-processors-from-superconfigurations)
* [Kotlin Gradle 插件不再使用已弃用的 Gradle 约定](#kotlin-gradle-plugin-no-longer-uses-deprecated-gradle-conventions)

### 用于配置多平台项目编译器选项的新 Gradle DSL {id=new-gradle-dsl-for-compiler-options-in-multiplatform-projects}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能被移除或更改。请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 中反馈使用体验。
>
{style="warning"}

在 Kotlin 2.0.0 之前，使用 Gradle 为多平台项目配置编译器选项时，只能在较低层级进行配置，例如按任务、编译单元或源码集配置。为了方便你在项目中统一配置编译器选项，Kotlin 2.0.0 引入了新的 Gradle DSL。

使用新 DSL，你可以在扩展级别为所有目标平台和 `commonMain` 等共享源码集配置编译器选项，也可以在目标平台级别为某个特定目标平台配置：

```kotlin
kotlin {
    compilerOptions {
        // Extension-level common compiler options that are used as defaults
        // for all targets and shared source sets
        allWarningsAsErrors.set(true)
    }
    jvm {
        compilerOptions {
            // Target-level JVM compiler options that are used as defaults
            // for all compilations in this target
            noJdk.set(true)
        }
    }
}
```

现在，项目的整体配置分为三个层级。最高为扩展级别，其次为目标平台级别，最低为编译单元级别（通常是编译任务）：

![Kotlin 编译器选项的层级](compiler-options-levels.svg){width=700}

上层设置作为下层的约定值（默认值）：

* 扩展级编译器选项的值是目标平台级编译器选项的默认值，也适用于
  `commonMain`、`nativeMain` 和 `commonTest` 等共享源码集。
* 目标平台级编译器选项的值是编译单元（任务）级编译器选项的默认值，
  例如 `compileKotlinJvm` 和 `compileTestKotlinJvm` 任务的默认值。

反过来，下层配置会覆盖上层的相关设置：

* 任务级编译器选项会覆盖目标平台级或扩展级的相关配置。
* 目标平台级编译器选项会覆盖扩展级的相关配置。

配置项目时，请注意设置编译器选项的一些旧方式已被[弃用](#deprecated-old-ways-of-defining-compiler-options)。

欢迎在多平台项目中试用新 DSL 并在 [YouTrack](https://kotl.in/issue) 中反馈。我们计划将此 DSL 作为配置编译器选项的推荐方式。

### 全新的 Compose 编译器 Gradle 插件 {id=new-compose-compiler-gradle-plugin}

负责将可组合函数转换为 Kotlin 代码的 Jetpack Compose 编译器现已合并到 Kotlin 仓库。今后，Compose 编译器将始终与 Kotlin 同步发布，这有助于 Compose 项目迁移到 Kotlin 2.0.0。Compose 编译器的版本号也随之提升至 2.0.0。

要在项目中使用新版 Compose 编译器，请在 `build.gradle(.kts)` 文件中应用 `org.jetbrains.kotlin.plugin.compose` Gradle 插件，并将其版本设置为与 Kotlin 一致的 2.0.0。

有关此变更的详情及迁移说明，请参阅 [Compose 编译器](https://kotlinlang.org/docs/multiplatform/compose-compiler.html)文档。

### 新增用于区分 JVM 和 Android 发布库的属性 {id=new-attribute-to-distinguish-jvm-and-android-published-libraries}

从 Kotlin 2.0.0 开始，Gradle 属性 [`org.gradle.jvm.environment`](https://docs.gradle.org/current/userguide/variant_attributes.html#sub:jvm_default_attributes)
默认随所有 Kotlin 变体一起发布。

此属性有助于区分 Kotlin Multiplatform 库的 JVM 和 Android 变体，指明某个库变体更适合哪种 JVM 环境。目标环境可以是“android”、“standard-jvm”或“no-jvm”。

发布此属性后，纯 Java 项目等非多平台项目在使用同时面向 JVM 和 Android 的 Kotlin Multiplatform 库时，也能更可靠地选择合适的变体。

如有必要，可以禁用此属性的发布。为此，请在 `gradle.properties` 文件中添加以下 Gradle 选项：

```none
kotlin.publishJvmEnvironmentAttribute=false
```

### 改进 Kotlin/Native 中 CInteropProcess 的 Gradle 依赖处理
{id=improved-gradle-dependency-handling-for-cinteropprocess-in-kotlin-native}

此版本改进了 `defFile` 属性的处理方式，以便在 Kotlin/Native 项目中更好地管理 Gradle 任务依赖关系。

以前，如果 `defFile` 属性指向另一个尚未执行的任务的输出，Gradle 构建就可能失败。临时解决方案是添加对该任务的依赖：

```kotlin
kotlin {
    macosArm64("native") {
        compilations.getByName("main") {
            cinterops {
                val cinterop by creating {
                    defFileProperty.set(createDefFileTask.flatMap { it.defFile.asFile })
                    project.tasks.named(interopProcessingTaskName).configure {
                        dependsOn(createDefFileTask)
                    }
                }
            }
        }
    }
}
```

为了解决此问题，我们新增了一个名为 `definitionFile` 的 `RegularFileProperty` 类型属性。现在，Gradle 会延迟检查 `definitionFile` 属性是否存在，等到构建过程中相关任务执行完毕后再检查。这样就无需添加额外的依赖关系。

`CInteropProcess` 任务和 `CInteropSettings` 类改用 `definitionFile` 属性替代 `defFile` 和 `defFileProperty`：

<tabs group ="build-script">
<tab id="kotlin" title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    macosArm64("native") {
        compilations.getByName("main") {
            cinterops {
                val cinterop by creating {
                    definitionFile.set(project.file("def-file.def"))
                }
            }
        }
    }
}
```

</tab>
<tab id="groovy" title="Groovy" group-key="groovy">

```groovy
kotlin {
    macosArm64("native") {
        compilations.main {
            cinterops {
                cinterop {
                    definitionFile.set(project.file("def-file.def"))
                }
            }
        }
    }
}
```

</tab>
</tabs>

> `defFile` 和 `defFileProperty` 参数已弃用。
>
{style="warning"}

### Gradle 中的可见性变更 {id=visibility-changes-in-gradle}

> 此变更仅影响 Kotlin DSL 用户。
>
{style="note"}

在 Kotlin 2.0.0 中，我们修改了 Kotlin Gradle 插件，让构建脚本更可控、更安全。以前，某些本应只在特定 DSL 上下文中使用的 Kotlin DSL 函数和属性，在其他 DSL 上下文中也意外可见。这可能导致误用编译器选项、重复应用设置等配置错误：

```kotlin
kotlin {
    // Target DSL couldn't access methods and properties defined in the
    // kotlin{} extension DSL
    jvm {
        // Compilation DSL couldn't access methods and properties defined
        // in the kotlin{} extension DSL and Kotlin jvm{} target DSL
        compilations.configureEach {
            // Compilation task DSLs couldn't access methods and
            // properties defined in the kotlin{} extension, Kotlin jvm{}
            // target or Kotlin compilation DSL
            compileTaskProvider.configure {
                // For example:
                explicitApi()
                // ERROR as it is defined in the kotlin{} extension DSL
                mavenPublication {}
                // ERROR as it is defined in the Kotlin jvm{} target DSL
                defaultSourceSet {}
                // ERROR as it is defined in the Kotlin compilation DSL
            }
        }
    }
}
```

为了解决此问题，我们添加了 `@KotlinGradlePluginDsl` 注解，确保 Kotlin Gradle 插件的 DSL 函数和属性只在预期的层级可见。以下层级相互隔离：

* Kotlin 扩展
* Kotlin 目标平台
* Kotlin 编译单元
* Kotlin 编译任务

对于最常见的配置错误，如果构建脚本配置不当，编译器现在会发出警告并提供修复建议。例如：

```kotlin
kotlin {
    jvm {
        sourceSets.getByName("jvmMain").dependencies {
            implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core-jvm:1.7.3")
        }
    }
}
```

在此示例中，针对 `sourceSets` 的警告消息为：

```none
[DEPRECATION] 'sourceSets: NamedDomainObjectContainer<KotlinSourceSet>' is deprecated.Accessing 'sourceSets' container on the Kotlin target level DSL is deprecated. Consider configuring 'sourceSets' on the Kotlin extension level.
```

欢迎反馈你对这一变更的看法！你可以在 [Slack 的 #gradle 频道](https://kotlinlang.slack.com/archives/C19FD9681)中直接向 Kotlin 开发者反馈。[获取 Slack 邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)。

### Gradle 项目中存放 Kotlin 数据的新目录 {id=new-directory-for-kotlin-data-in-gradle-projects}

> 请勿将 `.kotlin` 目录提交到版本控制系统。
> 例如，如果你使用 Git，请将 `.kotlin` 添加到项目的 `.gitignore` 文件中。
>
{style="warning"}

在 Kotlin 1.8.20 中，Kotlin Gradle 插件改为将数据存储在 Gradle 项目缓存目录 `<project-root-directory>/.gradle/kotlin` 中。但 `.gradle` 目录专供 Gradle 使用，因此无法保证这种做法今后仍然可行。

为此，从 Kotlin 2.0.0 开始，Kotlin 数据默认存储在 `<project-root-directory>/.kotlin` 中。
为保持向后兼容，部分数据仍会存储在 `.gradle/kotlin` 目录中。

你可以配置以下新增的 Gradle 属性：

| Gradle 属性 | 说明 |
|-----------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| `kotlin.project.persistent.dir` | 配置项目级数据的存储位置。默认为 `<project-root-directory>/.kotlin`。 |
| `kotlin.project.persistent.dir.gradle.disableWrite` | 布尔值，控制是否禁止将 Kotlin 数据写入 `.gradle` 目录。默认为 `false`。 |

将这些属性添加到项目的 `gradle.properties` 文件中即可生效。

### 按需下载 Kotlin/Native 编译器
{id=kotlin-native-compiler-downloaded-when-needed}

在 Kotlin 2.0.0 之前，只要在多平台项目的 Gradle 构建脚本中配置了 [Kotlin/Native 目标平台](native-target-support.md)，Gradle 就会在[配置阶段](https://docs.gradle.org/current/userguide/build_lifecycle.html#sec:configuration)下载 Kotlin/Native 编译器。

即使[执行阶段](https://docs.gradle.org/current/userguide/build_lifecycle.html#sec:execution)没有要为 Kotlin/Native 目标平台编译代码的任务，也会下载。
对于只想检查项目中
JVM 或 JavaScript 代码的用户，这种下载方式的效率尤其低下。例如，有些用户只需要在持续集成（CI）
流程中对 Kotlin 项目执行测试或检查。

在 Kotlin 2.0.0 中，我们改变了 Kotlin Gradle 插件的这一行为。现在，插件**仅**在请求为 Kotlin/Native 目标平台编译代码时，才会在[执行阶段](https://docs.gradle.org/current/userguide/build_lifecycle.html#sec:execution)下载 Kotlin/Native 编译器。

Kotlin/Native 编译器的依赖项也改为在执行阶段单独下载，不再随编译器一起下载。

如果新行为导致问题，可以在 `gradle.properties` 文件中添加以下 Gradle 属性，暂时恢复原来的行为：

```none
kotlin.native.toolchain.enabled=false
```

从 Kotlin 1.9.20-Beta 开始，Kotlin/Native 发行版除了发布到 CDN，还会发布到 [Maven Central](https://repo.maven.apache.org/maven2/org/jetbrains/kotlin/kotlin-native-prebuilt/)。

因此，我们调整了 Kotlin 查找和下载所需构件的方式。现在默认使用项目 `repositories {}` 块中指定的 Maven 仓库来替代 CDN。

你可以在 `gradle.properties` 文件中设置以下 Gradle 属性，暂时恢复原来的行为：

```none
kotlin.native.distribution.downloadFromMaven=false
```

如遇问题，请在我们的问题跟踪系统 [YouTrack](https://kotl.in/issue) 中报告。这两个用于更改默认行为的 Gradle 属性都是临时属性，将在未来版本中移除。

### 弃用定义编译器选项的旧方式 {id=deprecated-old-ways-of-defining-compiler-options}

此版本继续改进编译器选项的设置方式，以消除不同方式之间的歧义，简化项目配置。

从 Kotlin 2.0.0 开始，以下用于指定编译器选项的 DSL 已弃用：

* 所有 Kotlin 编译任务都实现的 `KotlinCompile` 接口中的 `kotlinOptions` DSL。请改用
  `KotlinCompilationTask<CompilerOptions>`。
* `KotlinCompilation` 接口中类型为 `HasCompilerOptions` 的 `compilerOptions` 属性。此 DSL
  与其他 DSL 不一致，且配置的 `KotlinCommonCompilerOptions` 对象与
  `KotlinCompilation.compileTaskProvider` 编译任务中的 `compilerOptions` 配置的是同一个对象，容易造成混淆。

  我们建议改用 Kotlin 编译任务中的
  `compilerOptions` 属性：

  ```kotlin
  kotlinCompilation.compileTaskProvider.configure {
      compilerOptions { ... }
  }
  ```

  例如：

  ```kotlin
  kotlin {
      js(IR) {
          compilations.all {
              compileTaskProvider.configure {
                  compilerOptions.freeCompilerArgs.add("-Xir-minimized-member-names=false")
              }
          }
      }
  }
  ```

* `KotlinCompilation` 接口中的 `kotlinOptions` DSL。
* `KotlinNativeArtifactConfig` 接口、`KotlinNativeLink` 类
  和 `KotlinNativeLinkArtifactTask` 类中的 `kotlinOptions` DSL。请改用 `toolOptions` DSL。
* `KotlinJsDce` 接口中的 `dceOptions` DSL。请改用 `toolOptions` DSL。

有关如何在 Kotlin Gradle 插件中指定编译器选项的更多信息，请参阅[如何定义选项](gradle-compiler-options.md#how-to-define-options)。

### 提高支持的最低 AGP 版本 {id=bumped-minimum-supported-agp-version}

从 Kotlin 2.0.0 开始，支持的最低 Android Gradle 插件版本为 7.1.3。

### 新增用于试用最新语言版本的 Gradle 属性 {id=new-gradle-property-for-trying-the-latest-language-version}

在 Kotlin 2.0.0 之前，可以使用 Gradle 属性 `kotlin.experimental.tryK2` 试用新 K2 编译器。
由于 Kotlin 2.0.0 默认启用 K2 编译器，我们将此属性改为 `kotlin.experimental.tryNext`，让你可以在项目中试用最新的语言版本。在 `gradle.properties` 文件中使用此属性后，Kotlin Gradle 插件会将语言版本设为当前 Kotlin 版本默认语言版本的下一个版本。例如，Kotlin 2.0.0 的默认语言版本为 2.0，启用此属性后，语言版本会设为 2.1。

新 Gradle 属性在[构建报告](gradle-compilation-and-caches.md#build-reports)中生成的指标与之前使用 `kotlin.experimental.tryK2` 时类似。输出中会包含配置的语言版本。例如：

```none
##### 'kotlin.experimental.tryNext' results #####
:app:compileKotlin: 2.1 language version
:lib:compileKotlin: 2.1 language version
##### 100% (2/2) tasks have been compiled with Kotlin 2.1 #####
```

有关如何启用构建报告及报告内容的更多信息，请参阅[构建报告](gradle-compilation-and-caches.md#build-reports)。

### 构建报告新增 JSON 输出格式 {id=new-json-output-format-for-build-reports}

Kotlin 1.7.0 引入了构建报告，帮助跟踪编译器性能。此后，我们陆续添加了更多指标，让报告更详尽，更有助于排查性能问题。以前，输出到本地文件时仅支持 `*.txt` 格式。Kotlin 2.0.0 新增了对 JSON 输出格式的支持，方便你使用其他工具进行分析。

要将构建报告的输出格式配置为 JSON，请在 `gradle.properties` 文件中声明以下属性：

```none
kotlin.build.report.output=json

// The directory to store your build reports
kotlin.build.report.json.directory=my/directory/path
```

也可以运行以下命令：

```shell
./gradlew assemble -Pkotlin.build.report.output=json -Pkotlin.build.report.json.directory="my/directory/path"
``` 

配置完成后，Gradle 会在指定目录中生成构建报告，文件名为 `${project_name}-date-time-<sequence_number>.json`。

下面是一份 JSON 格式的构建报告片段示例，其中包含构建指标和汇总指标：

```json
"buildOperationRecord": [
    {
     "path": ":lib:compileKotlin",
      "classFqName": "org.jetbrains.kotlin.gradle.tasks.KotlinCompile_Decorated",
      "startTimeMs": 1714730820601,
      "totalTimeMs": 2724,
      "buildMetrics": {
        "buildTimes": {
          "buildTimesNs": {
            "CLEAR_OUTPUT": 713417,
            "SHRINK_AND_SAVE_CURRENT_CLASSPATH_SNAPSHOT_AFTER_COMPILATION": 19699333,
            "IR_TRANSLATION": 281000000,
            "NON_INCREMENTAL_LOAD_CURRENT_CLASSPATH_SNAPSHOT": 14088042,
            "CALCULATE_OUTPUT_SIZE": 1301500,
            "GRADLE_TASK": 2724000000,
            "COMPILER_INITIALIZATION": 263000000,
            "IR_GENERATION": 74000000,
...
          }
        }
...
 "aggregatedMetrics": {
    "buildTimes": {
      "buildTimesNs": {
        "CLEAR_OUTPUT": 782667,
        "SHRINK_AND_SAVE_CURRENT_CLASSPATH_SNAPSHOT_AFTER_COMPILATION": 22031833,
        "IR_TRANSLATION": 333000000,
        "NON_INCREMENTAL_LOAD_CURRENT_CLASSPATH_SNAPSHOT": 14890292,
        "CALCULATE_OUTPUT_SIZE": 2370750,
        "GRADLE_TASK": 3234000000,
        "COMPILER_INITIALIZATION": 292000000,
        "IR_GENERATION": 89000000,
...
      }
    }
```

### kapt 配置从父配置继承注解处理器 {id=kapt-configurations-inherit-annotation-processors-from-superconfigurations}

在 Kotlin 2.0.0 之前，如果你在单独的 Gradle 配置中定义一组共用的注解处理器，并在子项目的 kapt 专属配置中继承该配置，kapt 会因找不到注解处理器而跳过注解处理。在 Kotlin 2.0.0 中，kapt 可以正确识别对注解处理器的间接依赖。

例如，对于使用 [Dagger](https://dagger.dev/) 的子项目，可以在 `build.gradle(.kts)` 文件中使用以下配置：

```kotlin
val commonAnnotationProcessors by configurations.creating
configurations.named("kapt") { extendsFrom(commonAnnotationProcessors) }

dependencies {
    implementation("com.google.dagger:dagger:2.48.1")
    commonAnnotationProcessors("com.google.dagger:dagger-compiler:2.48.1")
}
```

在此示例中，Gradle 配置 `commonAnnotationProcessors` 是供所有项目共用的注解处理配置。使用 [`extendsFrom()`](https://docs.gradle.org/current/dsl/org.gradle.api.artifacts.Configuration.html#org.gradle.api.artifacts.Configuration:extendsFrom) 方法将 `commonAnnotationProcessors` 添加为父配置后，kapt 会发现
Gradle 配置 `commonAnnotationProcessors` 依赖 Dagger 注解处理器，因此会将 Dagger 注解处理器纳入自己的注解处理配置。

感谢 Christoph Loy [实现此功能](https://github.com/JetBrains/kotlin/pull/5198)！

### Kotlin Gradle 插件不再使用已弃用的 Gradle 约定 {id=kotlin-gradle-plugin-no-longer-uses-deprecated-gradle-conventions}

在 Kotlin 2.0.0 之前，如果使用 Gradle 8.2 或更高版本，Kotlin Gradle 插件会误用 Gradle 8.2 中已弃用的 Gradle 约定，导致 Gradle 在构建时发出弃用警告。在 Kotlin 2.0.0 中，Kotlin
Gradle 插件已更新，使用 Gradle 8.2 或更高版本时不再触发这些弃用警告。

## 标准库 {id=standard-library}

此版本进一步提升了 Kotlin 标准库的稳定性，并让更多现有函数可在各平台的通用代码中使用：

* [用于替代 enumValues 的泛型函数进入稳定阶段](#stable-replacement-of-the-enum-class-values-generic-function)
* [AutoCloseable 接口进入稳定阶段](#stable-autocloseable-interface)
* [受保护属性 AbstractMutableList.modCount 可用于通用代码](#common-protected-property-abstractmutablelist-modcount)
* [受保护函数 AbstractMutableList.removeRange 可用于通用代码](#common-protected-function-abstractmutablelist-removerange)
* [String.toCharArray(destination) 可用于通用代码](#common-string-tochararray-destination-function)

### 用于替代 enumValues 的泛型函数进入稳定阶段 {id=stable-replacement-of-the-enum-class-values-generic-function}

在 Kotlin 2.0.0 中，`enumEntries<T>()` 函数进入了[稳定阶段](components-stability.md#stability-levels-explained)。
`enumEntries<T>()` 函数用于替代泛型函数 `enumValues<T>()`。新函数返回一个列表，包含给定枚举类型 `T` 的所有枚举项。此前，我们还引入了枚举类的 `entries` 属性，用于替代编译器合成的 `values()` 函数，该属性也已进入稳定阶段。有关 `entries` 属性的更多信息，请参阅 [Kotlin 1.8.20 新特性](whatsnew1820.md#a-modern-and-performant-replacement-of-the-enum-class-values-function)。

> 目前仍支持 `enumValues<T>()` 函数，但我们建议改用开销更小的 `enumEntries<T>()` 函数。每次调用 `enumValues<T>()` 都会创建新数组，而 `enumEntries<T>()` 每次都返回同一个列表，效率高得多。
>
{style="tip"}

例如：

```kotlin
enum class RGB { RED, GREEN, BLUE }

inline fun <reified T : Enum<T>> printAllValues() {
    print(enumEntries<T>().joinToString { it.name })
}

printAllValues<RGB>()
// RED, GREEN, BLUE
```

### AutoCloseable 接口进入稳定阶段 {id=stable-autocloseable-interface}

在 Kotlin 2.0.0 中，通用的 [`AutoCloseable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-auto-closeable/) 接口进入[稳定阶段](components-stability.md#stability-levels-explained)。它让你可以轻松关闭资源，并提供了两个实用函数：

* `use()` 扩展函数会对选定的资源执行给定的代码块，
  随后无论是否抛出异常，都会正确关闭资源。
* `AutoCloseable()` 构造函数用于创建 `AutoCloseable` 接口的实例。

在下面的示例中，我们定义了 `XMLWriter` 接口，并假设有一个资源实现了该接口。
例如，该资源可以是一个负责打开文件、写入 XML 内容并关闭文件的类：

```kotlin
interface XMLWriter {
    fun document(encoding: String, version: String, content: XMLWriter.() -> Unit)
    fun element(name: String, content: XMLWriter.() -> Unit)
    fun attribute(name: String, value: String)
    fun text(value: String)

    fun flushAndClose()
}

fun writeBooksTo(writer: XMLWriter) {
    val autoCloseable = AutoCloseable { writer.flushAndClose() }
    autoCloseable.use {
        writer.document(encoding = "UTF-8", version = "1.0") {
            element("bookstore") {
                element("book") {
                    attribute("category", "fiction")
                    element("title") { text("Harry Potter and the Prisoner of Azkaban") }
                    element("author") { text("J. K. Rowling") }
                    element("year") { text("1999") }
                    element("price") { text("29.99") }
                }
                element("book") {
                    attribute("category", "programming")
                    element("title") { text("Kotlin in Action") }
                    element("author") { text("Dmitry Jemerov") }
                    element("author") { text("Svetlana Isakova") }
                    element("year") { text("2017") }
                    element("price") { text("25.19") }
                }
            }
        }
    }
}
```

### 受保护属性 AbstractMutableList.modCount 可用于通用代码
{id=common-protected-property-abstractmutablelist-modcount}

在此版本中，`AbstractMutableList` 的 `protected` 属性 [`modCount`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-abstract-mutable-list/mod-count.html) 可用于通用代码。以前，各平台都能使用 `modCount` 属性，但通用代码无法使用。现在，你可以在通用代码中自定义 `AbstractMutableList` 的实现并访问该属性。

此属性记录集合发生结构性修改的次数，包括改变集合大小的操作，以及可能导致正在进行的迭代返回错误结果的列表修改操作。

实现自定义列表时，可以使用 `modCount` 属性记录和检测并发修改。

### 受保护函数 AbstractMutableList.removeRange 可用于通用代码
{id=common-protected-function-abstractmutablelist-removerange}

在此版本中，`AbstractMutableList` 的 `protected` 函数 [`removeRange()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-abstract-mutable-list/remove-range.html) 可用于通用代码。以前，各平台都能使用该函数，但通用代码无法使用。现在，你可以在通用代码中自定义 `AbstractMutableList` 的实现并重写该函数。

该函数移除列表中指定范围内的元素。通过重写它，可以充分利用自定义实现的特点，提升列表操作的性能。

### String.toCharArray(destination) 函数可用于通用代码
{id=common-string-tochararray-destination-function}

此版本引入了通用的 [`String.toCharArray(destination)`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-char-array.html) 函数。以前，该函数仅在 JVM 上可用。

我们将它与已有的 [`String.toCharArray()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-char-array.html) 函数做个比较。
后者会创建一个新的 `CharArray`，其中包含指定字符串的字符。而新的通用函数 `String.toCharArray(destination)` 会将 `String` 中的字符复制到已有的目标 `CharArray` 中。如果你已经有一个待填充的缓冲区，这就很有用：

```kotlin
fun main() {
    val myString = "Kotlin is awesome!"
    val destinationArray = CharArray(myString.length)

    // Convert the string and store it in the destinationArray:
    myString.toCharArray(destinationArray)

    for (char in destinationArray) {
        print("$char ")
        // K o t l i n   i s   a w e s o m e ! 
    }
}
```
{kotlin-runnable="true"}

## 安装 Kotlin 2.0.0 {id=install-kotlin-200}

从 IntelliJ IDEA 2023.3 和 Android Studio Iguana（2023.2.1）Canary 15 开始，Kotlin 插件作为内置插件随 IDE 一起分发。因此，你无法再从 JetBrains Marketplace 安装该插件。

要更新到新版 Kotlin，请在构建脚本中将 [Kotlin 版本改为](releases.md#update-to-a-new-kotlin-version) 2.0.0。
