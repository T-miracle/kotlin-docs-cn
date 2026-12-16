[//]: # (title: K2 编译器迁移指南)

Kotlin 编译器与语言及其生态系统一同演进。第一步是引入新的 JVM 和 JS 中间表示（IR）后端。两个后端共享部分逻辑，简化了面向不同目标平台的代码生成过程。接下来的一步就是引入名为 K2 的全新前端。

![Kotlin K2 编译器架构](k2-compiler-architecture.svg){width=700}

K2 编译器彻底重写了 Kotlin 前端，采用了更高效的新架构。最根本的变化是使用统一的数据结构来存储更丰富的语义信息。前端负责语义分析、调用解析和类型推断。

得益于新架构和更丰富的数据结构，K2 编译器带来了以下改进：

* **改进调用解析和类型推断**。编译器的行为更加一致，能够更准确地理解代码。
* **更容易为新语言特性引入语法糖**。今后引入新特性时，你可以写出更简洁、易读的代码。
* **缩短编译时间**。编译速度可以[显著提高](#performance-improvements)。
* **提升 IDE 性能**。IntelliJ IDEA 和 Android Studio 使用 K2 编译器分析 Kotlin 代码，提高了稳定性和性能。详情请参阅 [IDE 支持](#support-in-ides)。

本指南将介绍以下内容：

* 新版 K2 编译器的优势。
* 迁移过程中可能遇到的变化以及相应的代码调整方法。
* 如何回退到旧版编译器。

> 从 Kotlin 2.0.0 开始，默认启用 K2 编译器。有关 K2 编译器及 Kotlin 2.0.0 新特性的详情，请参阅 [Kotlin 2.0.0 新特性](whatsnew20.md)。
>
{style="note"}

## 性能改进 {id=performance-improvements}

为了评估 K2 编译器的性能，我们在 [Anki-Android](https://github.com/ankidroid/Anki-Android) 和 [Exposed](https://github.com/JetBrains/Exposed) 两个开源项目上进行了性能测试。主要改进如下：

* 编译速度最高提升 94%。例如，在 Anki-Android 项目中，全新构建耗时从 Kotlin 1.9.23 的 57.7 秒缩短至 Kotlin 2.0.0 的 29.7 秒。
* 初始化速度最高提升 488%。例如，在 Anki-Android 项目中，增量构建的初始化耗时从 Kotlin 1.9.23 的 0.126 秒缩短至 Kotlin 2.0.0 的 0.022 秒。
* 与旧版编译器相比，K2 编译器在分析阶段的速度最高提升 376%。例如，在 Anki-Android 项目中，增量构建的分析耗时从 Kotlin 1.9.23 的 0.581 秒缩短至 Kotlin 2.0.0 的 0.122 秒。

要详细了解这些改进以及我们分析 K2 编译器性能的方法，请阅读[博客文章](https://blog.jetbrains.com/kotlin/2024/04/k2-compiler-performance-benchmarks-and-how-to-measure-them-on-your-projects/)。

## 语言特性改进 {id=language-feature-improvements}

Kotlin K2 编译器改进了与[智能转换](#smart-casts)和 [Kotlin Multiplatform](#kotlin-multiplatform) 有关的语言特性。

### 智能转换 {id=smart-casts}

在特定情况下，Kotlin 编译器可以自动将对象转换为某个类型，无需你显式指定。这称为[智能转换](typecasts.md#smart-casts)。现在，Kotlin K2 编译器能在更多场景下执行智能转换。

Kotlin 2.0.0 改进了以下场景中的智能转换：

* [局部变量与后续作用域](#local-variables-and-further-scopes)
* [使用逻辑或运算符进行类型检查](#type-checks-with-the-logical-or-operator)
* [内联函数](#inline-functions)
* [函数类型的属性](#properties-with-function-types)
* [异常处理](#exception-handling)
* [自增和自减运算符](#increment-and-decrement-operators)

#### 局部变量与后续作用域 {id=local-variables-and-further-scopes}

以前，如果在 `if` 条件中判定某个变量不为 `null`，编译器就会对其执行智能转换。`if` 代码块内的后续代码也可以利用这一信息。

但如果在 `if` 条件**外部**将判断结果保存为变量，编译器就无法在 `if` 条件中获取被检查变量的信息，因此无法执行智能转换。`when` 表达式和 `while` 循环也存在同样的问题。

从 Kotlin 2.0.0 开始，如果先声明一个变量，再将它用于 `if`、`when` 或 `while` 条件，编译器就可以在相应的代码块内使用收集到的信息执行智能转换。

例如，可以将布尔条件提取为变量，给它起一个有意义的名字，既能提高代码的可读性，又能在后续代码中复用该变量。示例如下：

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

fun main(){
    val kitty = Cat()
    petAnimal(kitty)
    // Purr purr
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-smart-casts-k2-local-variables" validate="false"}

#### 使用逻辑或运算符进行类型检查 {id=type-checks-with-the-logical-or-operator}

在 Kotlin 2.0.0 中，如果使用逻辑或运算符（`||`）组合针对同一对象的多个类型检查，编译器会将对象智能转换为这些类型最近的公共超类型。此前，智能转换的结果始终是 `Any`。

因此，以前要访问对象的属性或调用其函数，还得再次手动检查对象的类型。例如：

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

> 公共超类型是[联合类型](https://en.wikipedia.org/wiki/Union_type)的**近似表示**。Kotlin [目前尚不支持联合类型](https://youtrack.jetbrains.com/issue/KT-13108/Denotable-union-and-intersection-types)。
>
{style="note"}

#### 内联函数 {id=inline-functions}

在 Kotlin 2.0.0 中，K2 编译器改变了处理内联函数的方式，可以结合其他分析结果判断执行智能转换是否安全。

具体来说，编译器现在会假定内联函数具有隐式的 [`callsInPlace`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.contracts/-contract-builder/calls-in-place.html) 契约。这意味着传给内联函数的 lambda 表达式会就地调用。因此，编译器知道，lambda 表达式不会使其函数体中使用的变量的引用逸出。

编译器结合这一信息与其他分析结果，判断能否安全地对捕获的变量执行智能转换。例如：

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
        // is a local variable and inlineAction() is an inline function, so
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

在早期版本的 Kotlin 中，由于一个缺陷，编译器无法对函数类型的类属性执行智能转换。Kotlin 2.0.0 的 K2 编译器已修复这个问题。例如：

```kotlin
class Holder(val provider: (() -> Unit)?) {
    fun process() {
        // In Kotlin 2.0.0, if provider isn't null,
        // it is smart-cast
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

这项改进也适用于重载了 `invoke` 运算符的情况。例如：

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
            // Reference has a nullable type 'Provider?', use explicit '?.invoke()' to make a function-like call instead
        }
    }
}
```

#### 异常处理 {id=exception-handling}

Kotlin 2.0.0 改进了异常处理机制，使智能转换信息可以传递到 `catch` 和 `finally` 代码块中。编译器可以持续跟踪对象的类型是否可空，从而提高代码的安全性。例如：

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

在 Kotlin 2.0.0 之前，编译器无法识别使用自增或自减运算符后对象类型可能发生的变化。由于无法准确跟踪对象类型，编译器可能会报告无法解析引用的错误。Kotlin 2.0.0 已修复此问题：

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

### Kotlin Multiplatform

K2 编译器在 Kotlin Multiplatform 方面有以下改进：

* [在编译期间分离公共源码和平台源码](#separation-of-common-and-platform-sources-during-compilation)
* [预期声明与实际声明的可见性级别可以不同](#different-visibility-levels-of-expected-and-actual-declarations)

#### 在编译期间分离公共源码和平台源码 {id=separation-of-common-and-platform-sources-during-compilation}

旧版 Kotlin 编译器受设计限制，在编译时无法将公共源码集和平台源码集彼此隔离。因此，公共代码可以访问平台代码，导致各平台的行为不同。此外，公共代码中的部分编译器设置和依赖项也会影响平台代码。

Kotlin 2.0.0 的 K2 编译器重新设计了编译方案，确保严格分离公共源码集和平台源码集。使用[预期函数和实际函数](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html#expected-and-actual-functions)时，这一变化最为明显。以前，公共代码中的函数调用可能会解析为平台代码中的函数。例如：

<table>
   <tr>
       <td>公共代码</td>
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
// There is no foo() function overload on the JavaScript platform
```

</td>
</tr>
</table>

在此示例中，公共代码的行为因运行平台而异：

* 在 JVM 平台上，调用公共代码中的 `foo()` 会执行平台代码中的 `foo()`，输出 `platform foo`。
* 在 JavaScript 平台上，由于平台代码中不存在对应的函数，调用公共代码中的 `foo()` 会执行公共代码中的 `foo()`，输出 `common foo`。

在 Kotlin 2.0.0 中，公共代码无法访问平台代码，因此两个平台都会将 `foo()` 调用解析为公共代码中的 `foo()`，输出 `common foo`。

除了提高各平台行为的一致性，我们还修复了 IntelliJ IDEA 或 Android Studio 与编译器行为不一致的问题。例如，以前使用[预期类和实际类](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html#expected-and-actual-classes)时会遇到以下情况：

<table>
   <tr>
       <td>公共代码</td>
       <td>平台代码</td>
   </tr>
   <tr>
<td>

```kotlin
expect class Identity {
    fun confirmIdentity(): String
}

fun common() {
    // Before 2.0.0, it triggers an IDE-only error
    Identity().confirmIdentity()
    // RESOLUTION_TO_CLASSIFIER : Expected class Identity has no default constructor.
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

在此示例中，预期类 `Identity` 没有默认构造函数，因此无法在公共代码中调用它。以前只有 IDE 会报错，代码在 JVM 上仍能编译通过。现在编译器也会正确地报告错误：

```none
Expected class 'expect class Identity : Any' does not have default constructor
```

##### 解析行为保持不变的情况 {id=when-resolution-behavior-doesn-t-change}

向新编译方案的迁移仍在进行中，因此调用其他源码集中的函数时，解析行为尚未改变。在公共代码中使用多平台库提供的重载时，这一区别尤其明显。

假设库中有两个签名不同的 `whichFun()` 函数：

```kotlin
// Example library

// MODULE: common
fun whichFun(x: Any) = println("common function")

// MODULE: JVM
fun whichFun(x: Int) = println("platform function")
```

如果在公共代码中调用 `whichFun()`，编译器会从库中选出形参类型与实参最匹配的函数：

```kotlin
// A project that uses the example library for the JVM target

// MODULE: common
fun main(){
    whichFun(2)
    // platform function
}
```

如果在同一源码集中声明 `whichFun()` 的重载，由于公共代码无法访问平台专用版本，调用就会解析为公共代码中的函数：

```kotlin
// Example library isn't used

// MODULE: common
fun whichFun(x: Any) = println("common function")

fun main(){
    whichFun(2)
    // common function
}

// MODULE: JVM
fun whichFun(x: Int) = println("platform function")
```

与多平台库类似，`commonTest` 模块位于独立的源码集中，因此也仍可访问平台专用代码。对 `commonTest` 模块中的函数调用进行解析时，行为与旧编译方案相同。

今后，这些情况的处理方式也会逐步与新编译方案保持一致。

#### 预期声明与实际声明的可见性级别可以不同 {id=different-visibility-levels-of-expected-and-actual-declarations}

在 Kotlin 2.0.0 之前，Kotlin Multiplatform 项目中的[预期声明和实际声明](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)必须具有相同的[可见性级别](visibility-modifiers.md)。Kotlin 2.0.0 也支持两者的可见性不同，但**仅限于**实际声明的可见范围_大于_预期声明的情况。例如：

```kotlin
expect internal class Attribute // Visibility is internal
actual class Attribute          // Visibility is public by default,
                                // which is more permissive
```

同样，如果在实际声明中使用[类型别名](type-aliases.md)，则**底层类型**的可见范围必须等于或大于预期声明的可见范围。例如：

```kotlin
expect internal class Attribute                 // Visibility is internal
internal actual typealias Attribute = Expanded

class Expanded                                  // Visibility is public by default,
                                                // which is more permissive
```

## 如何启用 Kotlin K2 编译器 {id=how-to-enable-the-kotlin-k2-compiler}

从 Kotlin 2.0.0 开始，默认启用 Kotlin K2 编译器。

要升级 Kotlin，请在 [Gradle](gradle-configure-project.md#apply-the-plugin) 或 [Maven](maven-configure-project.md) 构建脚本中将 Kotlin 版本改为 2.0.0 或更高版本。

### 在 Gradle 中使用 Kotlin 构建报告 {id=use-kotlin-build-reports-with-gradle}

Kotlin [构建报告](gradle-compilation-and-caches.md#build-reports)会记录 Kotlin 编译任务在各个编译阶段的耗时、所用的编译器和 Kotlin 版本，以及是否采用增量编译等信息，方便你评估构建性能。[Gradle 构建扫描](https://scans.gradle.com/)提供所有 Gradle 任务的性能概览，而 Kotlin 构建报告能让你更深入地了解 Kotlin 编译流程。

#### 如何启用构建报告 {id=how-to-enable-build-reports}

要启用构建报告，请在 `gradle.properties` 文件中指定报告的输出位置：

```none
kotlin.build.report.output=file
```

可以选择以下一种或多种输出方式：

| 选项 | 说明 |
|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `file` | 以易读的格式将构建报告保存到本地文件。默认路径为 `${project_folder}/build/reports/kotlin-build/${project_name}-timestamp.txt`。 |
| `single_file` | 以对象形式将构建报告保存到指定的本地文件。 |
| `build_scan` | 将构建报告保存到[构建扫描](https://scans.gradle.com/)的 `custom values` 部分。Gradle Enterprise 插件对自定义值的数量和长度有限制，因此大型项目可能会丢失部分值。 |
| `http` | 通过 HTTP(S) 的 POST 方法以 JSON 格式发送构建指标。当前版本的数据格式见 [Kotlin 仓库](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/report/data/GradleCompileStatisticsData.kt)，HTTP 端点示例见[这篇博客文章](https://blog.jetbrains.com/kotlin/2022/06/introducing-kotlin-build-reports/?_gl=1*1a7pghy*_ga*MTcxMjc1NzE5Ny4xNjY1NDAzNjkz*_ga_9J976DJZ68*MTcxNTA3NjA2NS4zNzcuMS4xNzE1MDc2MDc5LjQ2LjAuMA..&_ga=2.265800911.1124071296.1714976764-1712757197.1665403693#enable_build_reports)。 |
| `json` | 以 JSON 格式将构建报告保存到本地文件。使用 `kotlin.build.report.json.directory` 指定保存位置。默认文件名为 `${project_name}-build-<date-time>-<index>.json`。 |

有关构建报告的更多用法，请参阅[构建报告](gradle-compilation-and-caches.md#build-reports)。

## IDE 支持 {id=support-in-ides}

IntelliJ IDEA 和 Android Studio 都全面支持 K2 编译器，并默认使用它来改进代码分析、补全和高亮显示。升级到最新版本即可体验这些改进，无需额外配置。

## 在 Kotlin Playground 中试用 Kotlin K2 编译器 {id=try-the-kotlin-k2-compiler-in-the-kotlin-playground}

Kotlin Playground 支持 Kotlin 2.0.0 及更高版本。[立即试用！](https://pl.kotl.in/czuoQprce)

## 如何回退到旧版编译器 {id=how-to-roll-back-to-the-previous-compiler}

在 Kotlin 2.0.0 至 2.3.21 中，可以通过以下任一方式使用旧版编译器：

* 在 `build.gradle.kts` 文件中[将语言版本设置](gradle-compiler-options.md#example-of-setting-languageversion)为 `1.9`。

  或者
* 使用编译器选项 `-language-version 1.9`。

从 Kotlin 2.4.0 开始，无法再回退到旧版编译器。

## 变更 {id=changes}

引入新前端后，Kotlin 编译器发生了多项变化。我们将先介绍对代码影响最大的几项变化，并给出相应的最佳实践。为了便于进一步查阅，我们还按[主题](#per-subject-area)整理了这些变更。

本节重点介绍以下变更：

* [具有幕后字段的开放属性必须立即初始化](#immediate-initialization-of-open-properties-with-backing-fields)
* [弃用投影接收者上的合成 setter](#deprecated-synthetics-setter-on-a-projected-receiver)
* [禁止使用不可访问的泛型类型](#forbidden-use-of-inaccessible-generic-types)
* [统一同名 Kotlin 属性与 Java 字段的解析顺序](#consistent-resolution-order-of-kotlin-properties-and-java-fields-with-the-same-name)
* [改进 Java 基本类型数组的空安全](#improved-null-safety-for-java-primitive-arrays)
* [收紧预期类中抽象成员的规则](#stricter-rules-for-abstract-members-in-expected-classes)

### 具有幕后字段的开放属性必须立即初始化 {id=immediate-initialization-of-open-properties-with-backing-fields}

**有哪些变化？**

在 Kotlin 2.0 中，所有具有幕后字段的 `open` 属性都必须立即初始化，否则会出现编译错误。以前只有 `open var` 属性需要立即初始化，现在具有幕后字段的 `open val` 属性也必须如此：

```kotlin
open class Base {
    open val a: Int
    open var b: Int

    init {
        // Error starting with Kotlin 2.0 that earlier compiled successfully
        this.a = 1 //Error: open val must have initializer
        // Always an error
        this.b = 1 // Error: open var must have initializer
    }
}

class Derived : Base() {
    override val a: Int = 2
    override var b = 2
}
```

此项变更使编译器的行为更易于预测。假设使用带有自定义 setter 的 `var` 属性重写了一个 `open val` 属性。

使用自定义 setter 时，延迟初始化容易引起歧义，因为无法判断意图是初始化幕后字段还是调用 setter。即使你的意图是调用 setter，旧版编译器也无法保证该 setter 会初始化幕后字段。

**现在推荐怎么做？**

建议始终立即初始化具有幕后字段的开放属性。这样效率更高，也更不容易出错。

如果不想立即初始化属性，可以采用以下方法：

* 将属性声明为 `final`。
* 使用允许延迟初始化的私有幕后属性。

详情请参阅 [YouTrack 中的相关问题](https://youtrack.jetbrains.com/issue/KT-57555)。

### 弃用投影接收者上的合成 setter {id=deprecated-synthetics-setter-on-a-projected-receiver}

**有哪些变化？**

如果通过 Java 类的合成 setter 赋值，而所赋值的类型与该类的投影类型冲突，编译器就会报错。

假设 Java 类 `Container` 包含 `getFoo()` 和 `setFoo()` 方法：

```java
public class Container<E> {
    public E getFoo() {
        return null;
    }
    public void setFoo(E foo) {}
}
```

在下面的 Kotlin 代码中，`Container` 实例具有投影类型。调用 `setFoo()` 方法一直都会报错，但从 Kotlin 2.0.0 开始，通过合成属性 `foo` 赋值也会报错：

```kotlin
fun exampleFunction(starProjected: Container<*>, inProjected: Container<in Number>, sampleString: String) {
    starProjected.setFoo(sampleString)
    // Error since Kotlin 1.0

    // Synthetic setter `foo` is resolved to the `setFoo()` method
    starProjected.foo = sampleString
    // Error since Kotlin 2.0.0

    inProjected.setFoo(sampleString)
    // Error since Kotlin 1.0

    // Synthetic setter `foo` is resolved to the `setFoo()` method
    inProjected.foo = sampleString
    // Error since Kotlin 2.0.0
}
```

**现在推荐怎么做？**

如果此项变更导致代码报错，请重新审视类型声明。你可能不需要使用类型投影，也可能需要移除代码中的赋值操作。

详情请参阅 [YouTrack 中的相关问题](https://youtrack.jetbrains.com/issue/KT-54309)。

### 禁止使用不可访问的泛型类型 {id=forbidden-use-of-inaccessible-generic-types}

**有哪些变化？**

K2 编译器采用新架构后，处理不可访问的泛型类型的方式有所变化。通常，代码不应依赖不可访问的泛型类型，因为这表明项目的构建配置有误，导致编译器无法获取编译所需的信息。在 Kotlin 2.0.0 中，不能声明或调用涉及不可访问的泛型类型的函数字面量，也不能使用类型实参为不可访问的泛型类型的泛型。这项限制有助于避免在后续代码中出现编译错误。

例如，假设在模块一中声明了以下泛型类：


```kotlin
// Module one
class Node<V>(val value: V)
```

如果另一个模块（模块二）依赖模块一，其中的代码就可以访问 `Node<V>` 类，并在函数类型中使用它：

```kotlin
// Module two
fun execute(func: (Node<Int>) -> Unit) {}
// Function compiles successfully
```

但是，如果项目配置有误，导致第三个模块（模块三）只依赖模块二，那么编译模块三时，Kotlin 编译器将无法访问**模块一**中的 `Node<V>` 类。从 Kotlin 2.0.0 开始，模块三中任何使用 `Node<V>` 类型的 lambda 表达式或匿名函数都会触发错误，从而提前避免后续可能出现的编译错误、崩溃和运行时异常：

```kotlin
// Module three
fun test() {
    // Triggers an error in Kotlin 2.0.0, as the type of the implicit
    // lambda parameter (it) resolves to Node, which is inaccessible
    execute {}

    // Triggers an error in Kotlin 2.0.0, as the type of the unused
    // lambda parameter (_) resolves to Node, which is inaccessible
    execute { _ -> }

    // Triggers an error in Kotlin 2.0.0, as the type of the unused
    // anonymous function parameter (_) resolves to Node, which is inaccessible
    execute(fun (_) {})
}
```

除了函数字面量的值形参使用不可访问的泛型类型会报错外，如果某个类型的类型实参是不可访问的泛型类型，也会报错。

例如，保留模块一中的泛型类声明，在模块二中再声明泛型类 `Container<C>`。然后在模块二中声明一些使用 `Container<C>` 的函数，并将泛型类 `Node<V>` 作为类型实参：


<table>
   <tr>
       <td>模块一</td>
       <td>模块二</td>
   </tr>
   <tr>
<td>

```kotlin
// Module one
class Node<V>(val value: V)
```

</td>
<td>

```kotlin
// Module two
class Container<C>(vararg val content: C)

// Functions with generic class type that
// also have a generic class type argument
fun produce(): Container<Node<Int>> = Container(Node(42))
fun consume(arg: Container<Node<Int>>) {}
```

</td>
</tr>
</table>


在 Kotlin 2.0.0 中，如果尝试在模块三中调用这些函数，就会报错，因为模块三无法访问泛型类 `Node<V>`：

```kotlin
// Module three
fun test() {
    // Triggers an error in Kotlin 2.0.0, as generic class Node<V> is
    // inaccessible
    consume(produce())
}
```

后续版本将继续逐步弃用对不可访问类型的使用。Kotlin 2.0.0 已开始在部分涉及不可访问类型的场景中发出警告，其中也包括非泛型类型。

例如，沿用前面示例的模块配置，但将泛型类 `Node<V>` 改为非泛型类 `IntNode`，并在模块二中声明所有函数：

<table>
   <tr>
       <td>模块一</td>
       <td>模块二</td>
   </tr>
   <tr>
<td>

```kotlin
// Module one
class IntNode(val value: Int)
```

</td>
<td>

```kotlin
// Module two
// A function that contains a lambda
// parameter with `IntNode` type
fun execute(func: (IntNode) -> Unit) {}

class Container<C>(vararg val content: C)

// Functions with generic class type
// that has `IntNode` as a type argument
fun produce(): Container<IntNode> = Container(IntNode(42))
fun consume(arg: Container<IntNode>) {}
```

</td>
</tr>
</table>

在模块三中调用这些函数会触发一些警告：

```kotlin
// Module three
fun test() {
    // Triggers warnings in Kotlin 2.0.0, as class IntNode is
    // inaccessible.

    execute {}
    // Class 'IntNode' of the parameter 'it' is inaccessible.

    execute { _ -> }
    execute(fun (_) {})
    // Class 'IntNode' of the parameter '_' is inaccessible.

    // Will trigger a warning in future Kotlin releases, as IntNode is
    // inaccessible.
    consume(produce())
}
```

**现在推荐怎么做？**

如果遇到与不可访问的泛型类型有关的新警告，很可能是构建系统配置有误。建议检查构建脚本和配置。

如果其他方法都无效，可以让模块三直接依赖模块一。也可以修改代码，使这些类型在同一模块内可访问。

详情请参阅 [YouTrack 中的相关问题](https://youtrack.jetbrains.com/issue/KT-64474)。


### 统一同名 Kotlin 属性与 Java 字段的解析顺序 {id=consistent-resolution-order-of-kotlin-properties-and-java-fields-with-the-same-name}

**有哪些变化？**

在 Kotlin 2.0.0 之前，如果存在继承关系的 Java 类和 Kotlin 类分别含有同名的 Java 字段和 Kotlin 属性，编译器对这些名称的解析行为并不一致。IntelliJ IDEA 与编译器的行为也存在差异。设计 Kotlin 2.0.0 的新解析规则时，我们尽可能减少了对用户的影响。

例如，假设有一个 Java 类 `Base`：

```java
public class Base {
    public String a = "a";

    public String b = "b";
}
```

另有一个 Kotlin 类 `Derived` 继承自上述 `Base` 类：

```kotlin
class Derived : Base() {
    val a = "aa"

    // Declares custom get() function
    val b get() = "bb"
}

fun main() {
    // Resolves Derived.a
    println(a)
    // aa

    // Resolves Base.b
    println(b)
    // b
}
```

在 Kotlin 2.0.0 之前，`a` 解析为 Kotlin 类 `Derived` 中的属性，而 `b` 解析为 Java 类 `Base` 中的字段。

在 Kotlin 2.0.0 中，此示例中的解析行为已统一，Kotlin 属性优先于同名的 Java 字段。现在，`b` 解析为 `Derived.b`。

> 在 Kotlin 2.0.0 之前，如果使用 IntelliJ IDEA 跳转到 `a` 的声明或用法，IDE 会错误地跳转到 Java 字段，尽管目标应为 Kotlin 属性。
>
> 从 Kotlin 2.0.0 开始，IntelliJ IDEA 已能正确跳转到编译器解析出的位置。
>
{style="note"}

一般规则是子类优先。上例中，`Derived` 是 Java 类 `Base` 的子类，因此 `a` 被解析为 `Derived` 类中的 Kotlin 属性。

如果继承关系反过来，由 Java 类继承 Kotlin 类，则子类中的 Java 字段优先于同名的 Kotlin 属性。

请看以下示例：

<table>
   <tr>
       <td>Kotlin</td>
       <td>Java</td>
   </tr>
   <tr>
<td>

```kotlin
open class Base {
    val a = "aa"
}
```

</td>
<td>

```java
public class Derived extends Base {
    public String a = "a";
}
```

</td>
</tr>
</table>

此时，下面的代码会优先访问 Java 字段：

```kotlin
fun main() {
    // Resolves Derived.a
    println(a)
    // a
}
```

**现在推荐怎么做？**

如果这项变更影响了你的代码，请考虑是否确实需要使用相同的名称。如果存在继承关系的 Java 类和 Kotlin 类中确实需要同名的字段和属性，请记住子类中的字段或属性优先。

详情请参阅 [YouTrack 中的相关问题](https://youtrack.jetbrains.com/issue/KT-55017)。

### 改进 Java 基本类型数组的空安全 {id=improved-null-safety-for-java-primitive-arrays}

**有哪些变化？**

从 Kotlin 2.0.0 开始，编译器可以正确推断导入 Kotlin 的 Java 基本类型数组的可空性。编译器会保留数组的 `TYPE_USE` 注解指定的可空性，并在数组的使用方式不符合注解要求时报错。

通常，在 Kotlin 中使用带有 `@Nullable` 或 `@NotNull` 注解的 Java 类型时，这些类型会获得相应的 Kotlin 可空性：

```java
interface DataService {
    @NotNull ResultContainer<@Nullable String> fetchData();
}
```
```kotlin
val dataService: DataService = ...
dataService.fetchData() // -> ResultContainer<String?>
```

但以前将 Java 基本类型数组导入 Kotlin 时，所有 `TYPE_USE` 注解都会丢失。数组会被视为平台类型，可能导致代码不安全：

```java
interface DataProvider {
    int @Nullable [] fetchData();
}
```

```kotlin
val dataService: DataProvider = ...
dataService.fetchData() // -> IntArray .. IntArray?
// No error, even though `dataService.fetchData()` might be `null` according to annotations
// This might result in a NullPointerException
dataService.fetchData()[0]
```
此问题仅影响 `TYPE_USE` 注解，从未影响直接应用于声明的可空性注解。

**现在推荐怎么做？**

从 Kotlin 2.0.0 开始，Java 基本类型数组默认遵循 Kotlin 的空安全规则。如果使用了这些数组，请检查代码中是否出现以下新警告和错误：

* 如果不显式检查空值就使用带有 `@Nullable` 注解的 Java 基本类型数组，或者尝试向要求非空基本类型数组的 Java 方法传入 `null`，代码将无法编译。
* 对带有 `@NotNull` 注解的基本类型数组进行空值检查时，编译器会发出“Unnecessary safe call”（不必要的安全调用）或“Comparison with null always false”（与 null 比较的结果恒为 false）警告。

详情请参阅 [YouTrack 中的相关问题](https://youtrack.jetbrains.com/issue/KT-54521)。

### 收紧预期类中抽象成员的规则 {id=stricter-rules-for-abstract-members-in-expected-classes}

> 预期类和实际类处于 [Beta 阶段](components-stability.md#stability-levels-explained)。它们已接近稳定，但将来仍可能需要执行一些迁移步骤。我们会尽量减少你需要做的改动。
>
{style="warning"}

**有哪些变化？**

K2 编译器在编译期间将公共源码和平台源码分开处理，因此我们对预期类中的抽象成员实施了更严格的规则。

使用旧版编译器时，非抽象的预期类可以继承抽象函数而不[重写该函数](inheritance.md#overriding-rules)。由于编译器可以同时访问公共代码和平台代码，它能判断实际类中是否已重写并实现了相应的抽象函数。

现在，公共源码和平台源码分别编译，因此必须在预期类中显式重写继承的函数，让编译器知道该函数不是抽象函数。否则，编译器会报告 `ABSTRACT_MEMBER_NOT_IMPLEMENTED` 错误。

例如，假设在公共源码集中声明了一个抽象类 `FileSystem`，其中包含抽象函数 `listFiles()`。你在平台源码集中将 `listFiles()` 函数定义为实际声明的一部分。

在公共代码中，如果非抽象的预期类 `PlatformFileSystem` 继承自 `FileSystem`，它就会继承抽象函数 `listFiles()`。Kotlin 的非抽象类不能包含抽象函数，因此必须在重写 `listFiles()` 时省略 `abstract` 关键字，将其声明为非抽象函数：

<table>
   <tr>
       <td>公共代码</td>
       <td>平台代码</td>
   </tr>
   <tr>
<td>

```kotlin
abstract class FileSystem {
    abstract fun listFiles()
}
expect open class PlatformFileSystem() : FileSystem {
    // In Kotlin 2.0.0, an explicit override is needed
    expect override fun listFiles()
    // Before Kotlin 2.0.0, an override wasn't needed
}
```

</td>
<td>

```kotlin
actual open class PlatformFileSystem : FileSystem {
    actual override fun listFiles() {}
}
```

</td>
</tr>
</table>

**现在推荐怎么做？**

如果在非抽象的预期类中继承了抽象函数，请将其重写为非抽象函数。

详情请参阅 [YouTrack 中的相关问题](https://youtrack.jetbrains.com/issue/KT-59739/K2-MPP-reports-ABSTRACTMEMBERNOTIMPLEMENTED-for-inheritor-in-common-code-when-the-implementation-is-located-in-the-actual)。

### 按主题分类 {id=per-subject-area}

以下按主题列出的变更大多不会影响你的代码。可以通过各条目中的 YouTrack 链接进一步了解详情。问题 ID 旁标有星号（*）的变更已在本节开头介绍。

#### 类型推断 {id=type-inference initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| [KT-64189](https://youtrack.jetbrains.com/issue/KT-64189) | 如果显式指定的类型为 Normal，编译后的属性引用函数签名中的类型不正确 |
| [KT-47986](https://youtrack.jetbrains.com/issue/KT-47986) | 禁止在构建器推断上下文中将类型变量隐式推断为其上界 |
| [KT-59275](https://youtrack.jetbrains.com/issue/KT-59275) | K2：在数组字面量中调用泛型注解时必须显式指定类型实参 |
| [KT-53752](https://youtrack.jetbrains.com/issue/KT-53752) | 遗漏了交集类型的子类型检查 |
| [KT-59138](https://youtrack.jetbrains.com/issue/KT-59138) | 更改基于 Java 类型形参的类型在 Kotlin 中的默认表示 |
| [KT-57178](https://youtrack.jetbrains.com/issue/KT-57178) | 将前缀自增表达式的推断类型从 `inc()` 运算符的返回类型改为 getter 的返回类型 |
| [KT-57609](https://youtrack.jetbrains.com/issue/KT-57609) | K2：处理逆变形参时不再依赖是否存在 `@UnsafeVariance` |
| [KT-57620](https://youtrack.jetbrains.com/issue/KT-57620) | K2：禁止将原始类型的成员访问解析到被涵盖的成员 |
| [KT-64641](https://youtrack.jetbrains.com/issue/KT-64641) | K2：正确推断具有扩展函数类型形参的可调用对象的引用类型 |
| [KT-57011](https://youtrack.jetbrains.com/issue/KT-57011) | 显式指定解构变量的类型时，确保其实际类型与指定类型一致 |
| [KT-38895](https://youtrack.jetbrains.com/issue/KT-38895) | K2：修复整数字面量溢出时行为不一致的问题 |
| [KT-54862](https://youtrack.jetbrains.com/issue/KT-54862) | 匿名函数可能通过类型实参暴露匿名类型 |
| [KT-22379](https://youtrack.jetbrains.com/issue/KT-22379) | 带有 `break` 的 `while` 循环的条件可能导致不安全的智能转换 |
| [KT-62507](https://youtrack.jetbrains.com/issue/KT-62507) | K2：禁止在公共代码中对 `expect`/`actual` 顶层属性执行智能转换 |
| [KT-65750](https://youtrack.jetbrains.com/issue/KT-65750) | 改变返回类型的自增和加法运算符必须影响智能转换 |
| [KT-65349](https://youtrack.jetbrains.com/issue/KT-65349) | [LC] K2：某些在 K1 中正常工作的关联智能转换在显式指定变量类型后失效 |

#### 泛型 {id=generics initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| [KT-54309](https://youtrack.jetbrains.com/issue/KT-54309)* | [弃用投影接收者上的合成 setter](#deprecated-synthetics-setter-on-a-projected-receiver) |
| [KT-57600](https://youtrack.jetbrains.com/issue/KT-57600) | 禁止用泛型类型的形参重写具有原始类型形参的 Java 方法 |
| [KT-54663](https://youtrack.jetbrains.com/issue/KT-54663) | 禁止将可能为空的类型形参传给使用 `in` 投影的绝对非空形参 |
| [KT-54066](https://youtrack.jetbrains.com/issue/KT-54066) | 弃用在类型别名构造函数中违反上界约束的用法 |
| [KT-49404](https://youtrack.jetbrains.com/issue/KT-49404) | 修复基于 Java 类的逆变捕获类型的类型安全问题 |
| [KT-61718](https://youtrack.jetbrains.com/issue/KT-61718) | 禁止涉及自引用上界和捕获类型的不安全代码 |
| [KT-61749](https://youtrack.jetbrains.com/issue/KT-61749) | 禁止泛型外部类中的泛型内部类违反边界约束而导致类型不安全 |
| [KT-62923](https://youtrack.jetbrains.com/issue/KT-62923) | K2：对内部类的外部超类型中的投影引入 `PROJECTION_IN_IMMEDIATE_ARGUMENT_TO_SUPERTYPE` 诊断 |
| [KT-63243](https://youtrack.jetbrains.com/issue/KT-63243) | 继承基本类型集合时，如果另一个超类型还提供了特化实现，则报告 `MANY_IMPL_MEMBER_NOT_IMPLEMENTED` |
| [KT-60305](https://youtrack.jetbrains.com/issue/KT-60305) | K2：如果类型别名展开后的类型带有型变修饰符，则禁止调用其构造函数或继承它 |
| [KT-64965](https://youtrack.jetbrains.com/issue/KT-64965) | 修复因未正确处理带自引用上界的捕获类型而导致的类型安全漏洞 |
| [KT-64966](https://youtrack.jetbrains.com/issue/KT-64966) | 禁止在委托调用泛型构造函数时向泛型形参传入类型错误的值 |
| [KT-65712](https://youtrack.jetbrains.com/issue/KT-65712) | 上界为捕获类型时，补报遗漏的违反上界约束的错误 |

#### 解析 {id=resolution initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [KT-55017](https://youtrack.jetbrains.com/issue/KT-55017)* | [派生类的 Kotlin 属性与基类的 Java 字段参与重载解析时，选择 Kotlin 属性](#consistent-resolution-order-of-kotlin-properties-and-java-fields-with-the-same-name) |
| [KT-58260](https://youtrack.jetbrains.com/issue/KT-58260) | 使 `invoke` 约定与预期的语法糖展开结果一致 |
| [KT-62866](https://youtrack.jetbrains.com/issue/KT-62866) | K2：调整伴生对象优先于静态作用域时的限定符解析行为 |
| [KT-57750](https://youtrack.jetbrains.com/issue/KT-57750) | 使用星号导入同名类时，在类型解析阶段报告歧义错误 |
| [KT-63558](https://youtrack.jetbrains.com/issue/KT-63558) | K2：迁移与 `COMPATIBILITY_WARNING` 有关的解析逻辑 |
| [KT-51194](https://youtrack.jetbrains.com/issue/KT-51194) | 同一依赖项的两个不同版本都包含某个类时，漏报 `CONFLICTING_INHERITED_MEMBERS` |
| [KT-37592](https://youtrack.jetbrains.com/issue/KT-37592) | 带接收者的函数类型属性的 `invoke` 调用优先于扩展函数的 `invoke` 调用 |
| [KT-51666](https://youtrack.jetbrains.com/issue/KT-51666) | 限定的 `this`：引入并优先处理使用类型限定 `this` 的情况 |
| [KT-54166](https://youtrack.jetbrains.com/issue/KT-54166) | 确认类路径中全限定名冲突时的行为未指定 |
| [KT-64431](https://youtrack.jetbrains.com/issue/KT-64431) | K2：禁止在导入语句中将类型别名用作限定符 |
| [KT-56520](https://youtrack.jetbrains.com/issue/KT-56520) | K1/K2：较低层级存在歧义时，类型引用的分层解析行为不正确 |

#### 可见性 {id=visibility initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| [KT-64474](https://youtrack.jetbrains.com/issue/KT-64474/)* | [将使用不可访问类型的行为定义为未指定行为](#forbidden-use-of-inaccessible-generic-types) |
| [KT-55179](https://youtrack.jetbrains.com/issue/KT-55179) | 从内部可见的内联函数调用私有类的伴生对象成员时，漏报 `PRIVATE_CLASS_MEMBER_FROM_INLINE` |
| [KT-58042](https://youtrack.jetbrains.com/issue/KT-58042) | 如果对应的 getter 不可见，即使被重写的声明可见，也要使合成属性不可见 |
| [KT-64255](https://youtrack.jetbrains.com/issue/KT-64255) | 禁止从另一模块的派生类访问 `internal` setter |
| [KT-33917](https://youtrack.jetbrains.com/issue/KT-33917) | 禁止私有内联函数暴露匿名类型 |
| [KT-54997](https://youtrack.jetbrains.com/issue/KT-54997) | 禁止公开 API 中的内联函数隐式访问非公开 API |
| [KT-56310](https://youtrack.jetbrains.com/issue/KT-56310) | 智能转换不应影响受保护成员的可见性 |
| [KT-65494](https://youtrack.jetbrains.com/issue/KT-65494) | 禁止公有内联函数访问先前检查遗漏的私有运算符函数 |
| [KT-65004](https://youtrack.jetbrains.com/issue/KT-65004) | K1：重写受保护 `val` 的 `var` 的 setter 被生成为公有方法 |
| [KT-64972](https://youtrack.jetbrains.com/issue/KT-64972) | 禁止在 Kotlin/Native 链接时使用私有成员重写其他成员 |

#### 注解 {id=annotations initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-----------------------------------------------------------|--------------------------------------------------------------------------------------------------------|
| [KT-58723](https://youtrack.jetbrains.com/issue/KT-58723) | 禁止将不含 `EXPRESSION` 目标的注解应用于语句 |
| [KT-49930](https://youtrack.jetbrains.com/issue/KT-49930) | 检查 `REPEATED_ANNOTATION` 时忽略表达式外层的圆括号 |
| [KT-57422](https://youtrack.jetbrains.com/issue/KT-57422) | K2：禁止在属性 getter 上使用指定 `get` 使用处目标的注解 |
| [KT-46483](https://youtrack.jetbrains.com/issue/KT-46483) | 禁止在 `where` 子句中为类型形参添加注解 |
| [KT-64299](https://youtrack.jetbrains.com/issue/KT-64299) | 解析伴生对象上的注解时忽略了伴生对象的作用域 |
| [KT-64654](https://youtrack.jetbrains.com/issue/KT-64654) | K2：用户提供的注解与编译器要求的注解之间出现歧义 |
| [KT-64527](https://youtrack.jetbrains.com/issue/KT-64527) | 不应将枚举值上的注解复制到枚举值对应的类 |
| [KT-63389](https://youtrack.jetbrains.com/issue/KT-63389) | K2：对包裹在 `()?` 中的类型的不兼容注解报告 `WRONG_ANNOTATION_TARGET` |
| [KT-63388](https://youtrack.jetbrains.com/issue/KT-63388) | K2：对 `catch` 形参类型的注解报告 `WRONG_ANNOTATION_TARGET` |

#### 空安全 {id=null-safety initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| [KT-54521](https://youtrack.jetbrains.com/issue/KT-54521)* | [弃用在 Java 中标注为 Nullable 的数组类型的不安全用法](#improved-null-safety-for-java-primitive-arrays) |
| [KT-41034](https://youtrack.jetbrains.com/issue/KT-41034) | K2：更改安全调用与约定运算符组合使用时的求值语义 |
| [KT-50850](https://youtrack.jetbrains.com/issue/KT-50850) | 超类型的顺序决定继承函数的形参可空性 |
| [KT-53982](https://youtrack.jetbrains.com/issue/KT-53982) | 在公开签名中对局部类型做近似处理时保留可空性 |
| [KT-62998](https://youtrack.jetbrains.com/issue/KT-62998) | 在不安全赋值中，禁止向作为选择器的非空 Java 字段赋予可空值 |
| [KT-63209](https://youtrack.jetbrains.com/issue/KT-63209) | 对警告级别的 Java 类型中错误级别的可空实参补报遗漏的错误 |

#### Java 互操作 {id=java-interoperability initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-----------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| [KT-53061](https://youtrack.jetbrains.com/issue/KT-53061) | 禁止源码中的 Java 类与 Kotlin 类具有相同的全限定名 |
| [KT-49882](https://youtrack.jetbrains.com/issue/KT-49882) | 继承自 Java 集合的类因超类型顺序不同而表现不一致 |
| [KT-66324](https://youtrack.jetbrains.com/issue/KT-66324) | K2：Java 类继承 Kotlin 私有类时的行为未指定 |
| [KT-66220](https://youtrack.jetbrains.com/issue/KT-66220) | 将 Java 可变参数方法传给内联函数导致运行时生成嵌套数组 |
| [KT-66204](https://youtrack.jetbrains.com/issue/KT-66204) | 允许在 Kotlin–Java–Kotlin 继承层次中重写 `internal` 成员 |

#### 属性 {id=properties initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| [KT-57555](https://youtrack.jetbrains.com/issue/KT-57555)* | [[LC] 禁止延迟初始化具有幕后字段的开放属性](#immediate-initialization-of-open-properties-with-backing-fields) |
| [KT-58589](https://youtrack.jetbrains.com/issue/KT-58589) | 弃用在没有主构造函数或类为局部类时漏报 `MUST_BE_INITIALIZED` 的行为 |
| [KT-64295](https://youtrack.jetbrains.com/issue/KT-64295) | 如果可能在属性上调用 `invoke`，则禁止递归解析 |
| [KT-57290](https://youtrack.jetbrains.com/issue/KT-57290) | 如果基类来自其他模块，则弃用从不可见派生类对基类属性执行的智能转换 |
| [KT-62661](https://youtrack.jetbrains.com/issue/KT-62661) | K2：数据类属性漏报 `OPT_IN_USAGE_ERROR` |

#### 控制流 {id=control-flow initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-----------------------------------------------------------|--------------------------------------------------------------------------------------------|
| [KT-56408](https://youtrack.jetbrains.com/issue/KT-56408) | K1 与 K2 在类初始化块中的控制流分析规则不一致 |
| [KT-57871](https://youtrack.jetbrains.com/issue/KT-57871) | K1 与 K2 对圆括号中没有 `else` 分支的 `if` 条件表达式的处理不一致 |
| [KT-42995](https://youtrack.jetbrains.com/issue/KT-42995) | 在作用域函数中初始化变量时，`try/catch` 代码块漏报 `VAL_REASSIGNMENT` |
| [KT-65724](https://youtrack.jetbrains.com/issue/KT-65724) | 将数据流信息从 `try` 代码块传播到 `catch` 和 `finally` 代码块 |

#### 枚举类 {id=enum-classes initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-----------------------------------------------------------|----------------------------------------------------------------------------------------------|
| [KT-57608](https://youtrack.jetbrains.com/issue/KT-57608) | 禁止在枚举项初始化期间访问枚举类的伴生对象 |
| [KT-34372](https://youtrack.jetbrains.com/issue/KT-34372) | 补报枚举类中虚内联方法的错误 |
| [KT-52802](https://youtrack.jetbrains.com/issue/KT-52802) | 报告属性或字段与枚举项之间的解析歧义 |
| [KT-47310](https://youtrack.jetbrains.com/issue/KT-47310) | 调整伴生对象属性优先于枚举项时的限定符解析行为 |

#### 函数式（SAM）接口 {id=functional-sam-interfaces initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|
| [KT-52628](https://youtrack.jetbrains.com/issue/KT-52628) | 弃用在缺少注解时使用要求显式选择加入的 SAM 构造函数的做法 |
| [KT-57014](https://youtrack.jetbrains.com/issue/KT-57014) | 禁止向 JDK 函数式接口的 SAM 构造函数传入返回值可空性不正确的 lambda 表达式 |
| [KT-64342](https://youtrack.jetbrains.com/issue/KT-64342) | 对可调用引用的形参类型执行 SAM 转换导致 `ClassCastException` |

#### 伴生对象 {id=companion-object initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|-----------------------------------------------------------|--------------------------------------------------------------------------|
| [KT-54316](https://youtrack.jetbrains.com/issue/KT-54316) | 在调用之外引用伴生对象成员时签名无效 |
| [KT-47313](https://youtrack.jetbrains.com/issue/KT-47313) | 在 `V` 有伴生对象时更改 `(V)::foo` 引用的解析方式 |

#### 其他 {id=miscellaneous initial-collapse-state="collapsed" collapsible="true"}

| 问题 ID | 标题 |
|------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
| [KT-59739](https://youtrack.jetbrains.com/issue/KT-59739)* | K2/MPP：实现位于对应的实际声明中时，公共代码中的继承者会收到 `ABSTRACT_MEMBER_NOT_IMPLEMENTED` 错误 |
| [KT-49015](https://youtrack.jetbrains.com/issue/KT-49015) | 限定的 `this`：更改标签可能冲突时的行为 |
| [KT-56545](https://youtrack.jetbrains.com/issue/KT-56545) | 修复 Java 子类中意外发生重载冲突时 JVM 后端错误改编函数名的问题 |
| [KT-62019](https://youtrack.jetbrains.com/issue/KT-62019) | [LC 问题] 禁止在语句位置声明标注为 `suspend` 的匿名函数 |
| [KT-55111](https://youtrack.jetbrains.com/issue/KT-55111) | OptIn：禁止在标记注解约束下使用默认实参调用构造函数 |
| [KT-61182](https://youtrack.jetbrains.com/issue/KT-61182) | 在变量表达式与 `invoke` 解析的组合中意外允许了 `Unit` 转换 |
| [KT-55199](https://youtrack.jetbrains.com/issue/KT-55199) | 禁止将经过适配的可调用引用提升为 `KFunction` |
| [KT-65776](https://youtrack.jetbrains.com/issue/KT-65776) | [LC] K2 导致 `false && ...` 和 `false &VerticalLine;&VerticalLine; ...` 失效 |
| [KT-65682](https://youtrack.jetbrains.com/issue/KT-65682) | [LC] 弃用 `header` 和 `impl` 关键字 |
| [KT-45375](https://youtrack.jetbrains.com/issue/KT-45375) | 默认通过 `invokedynamic` 和 `LambdaMetafactory` 生成所有 Kotlin lambda 表达式 |

## 与 Kotlin 发行版的兼容性 {id=compatibility-with-kotlin-releases}

以下 Kotlin 版本支持新版 K2 编译器：

| Kotlin 版本 | 稳定性级别 |
|-----------------------|-----------------|
| 2.0.0–%kotlinVersion% | 稳定 |
| 1.9.20–1.9.25         | Beta            |
| 1.9.0–1.9.10 | JVM 处于 Beta 阶段 |
| 1.7.0–1.8.22          | Alpha           |

## 与 Kotlin 库的兼容性 {id=compatibility-with-kotlin-libraries}

在 Kotlin/JVM 中，K2 编译器可以使用任意 Kotlin 版本编译的库。

在 Kotlin Multiplatform 中，K2 编译器保证兼容使用 Kotlin 1.9.20 及更高版本编译的库。

## 编译器插件支持 {id=compiler-plugins-support}

目前，Kotlin K2 编译器支持以下 Kotlin 编译器插件：

* [`all-open`](all-open-plugin.md)
* [AtomicFU](https://github.com/Kotlin/kotlinx-atomicfu)
* [`jvm-abi-gen`](https://github.com/JetBrains/kotlin/tree/master/plugins/jvm-abi-gen)
* [`js-plain-objects`](https://github.com/JetBrains/kotlin/tree/master/plugins/js-plain-objects)
* [kapt](whatsnew1920.md#preview-kapt-compiler-plugin-with-k2)
* [Lombok](lombok.md)
* [`no-arg`](no-arg-plugin.md)
* [Parcelize](https://plugins.gradle.org/plugin/org.jetbrains.kotlin.plugin.parcelize)
* [Power-assert](power-assert.md)
* [SAM with receiver](sam-with-receiver-plugin.md)
* [Serialization](serialization.md)

此外，Kotlin K2 编译器还支持：

* [Jetpack Compose](https://developer.android.com/jetpack/compose) 编译器插件 1.5.0 及更高版本。
* [Kotlin 符号处理（KSP）](ksp-overview.md)（从 [KSP2](https://android-developers.googleblog.com/2023/12/ksp2-preview-kotlin-k2-standalone.html) 开始）。

> 如果使用其他编译器插件，请查阅相应文档，确认插件是否兼容 K2。
>
{style="tip"}

### 升级自定义编译器插件 {id=upgrade-your-custom-compiler-plugins}

> 自定义编译器插件使用的插件 API 仍处于[实验阶段](components-stability.md#stability-levels-explained)。该 API 随时可能发生变化，因此无法保证向后兼容性。
>
{style="warning"}

根据自定义插件的类型，升级过程分为以下两种情况。

#### 仅涉及后端的编译器插件 {id=backend-only-compiler-plugins}

如果插件只实现了 `IrGenerationExtension` 扩展点，升级过程与升级到其他新版编译器相同。请检查所用的 API 是否有变化，并根据需要修改代码。

#### 涉及后端和前端的编译器插件 {id=backend-and-frontend-compiler-plugins}

如果插件使用了与前端有关的扩展点，则需要使用新版 K2 编译器 API 重写插件。有关新 API 的介绍，请参阅 [FIR 插件 API](https://github.com/JetBrains/kotlin/blob/master/docs/fir/fir-plugins.md)。

> 如果对升级自定义编译器插件有疑问，欢迎加入 Slack 的 [#compiler](https://kotlinlang.slack.com/archives/C7L3JB43G) 频道，我们会尽力提供帮助。
>
{style="note"}

## 分享对新版 K2 编译器的反馈 {id=share-your-feedback-on-the-new-k2-compiler}

欢迎提供反馈！

* 如果在迁移到新版 K2 编译器时遇到问题，请在[问题跟踪系统](https://youtrack.jetbrains.com/newIssue?project=KT&summary=K2+release+migration+issue&description=Describe+the+problem+you+encountered+here.&c=tag+k2-release-migration)中报告。
* [启用 Send usage statistics 选项](https://www.jetbrains.com/help/idea/settings-usage-statistics.html)，允许 JetBrains 收集匿名的 K2 使用数据。
