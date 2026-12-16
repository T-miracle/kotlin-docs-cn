[//]: # (title: Kotlin 1.4.0 新特性)

<web-summary>阅读 Kotlin 1.4.0 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2020 年 8 月 17 日](releases.md#release-history)_

Kotlin 1.4.0 对所有组件进行了多项改进，[重点提升质量和性能](https://blog.jetbrains.com/kotlin/2020/08/kotlin-1-4-released-with-a-focus-on-quality-and-performance/)。下文介绍本次发布中最重要的变化。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 语言新特性与改进 {id=language-features-and-improvements}

Kotlin 1.4.0 带来了多项语言新特性和改进，包括：

* [Kotlin 接口支持 SAM 转换](#sam-conversions-for-kotlin-interfaces)
* [面向库作者的显式 API 模式](#explicit-api-mode-for-library-authors)
* [混用具名实参与位置实参](#mixing-named-and-positional-arguments)
* [尾随逗号](#trailing-comma)
* [可调用引用改进](#callable-reference-improvements)
* [在循环内的 when 表达式中使用 break 和 continue](#using-break-and-continue-inside-when-expressions-included-in-loops)

### Kotlin 接口支持 SAM 转换 {id=sam-conversions-for-kotlin-interfaces}

在 Kotlin 1.4.0 之前，只有[从 Kotlin 使用 Java 方法和 Java 接口](java-interop.md#sam-conversions)时才能执行 SAM（单一抽象方法）转换。现在，Kotlin 接口也支持 SAM 转换。只需使用 `fun` 修饰符将 Kotlin 接口显式标记为函数式接口。

如果函数的形参类型是只有一个抽象方法的函数式接口，传入 lambda 表达式作为实参时就会发生 SAM 转换。编译器会自动将 lambda 表达式转换为实现了该抽象成员函数的类的实例。

```kotlin
fun interface IntPredicate {
    fun accept(i: Int): Boolean
}

val isEven = IntPredicate { it % 2 == 0 }

fun main() { 
    println("Is 7 even? - ${isEven.accept(7)}")
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

[详细了解 Kotlin 函数式接口和 SAM 转换](fun-interfaces.md)。

### 面向库作者的显式 API 模式 {id=explicit-api-mode-for-library-authors}

Kotlin 编译器为库作者提供了_显式 API 模式_。在此模式下，编译器会执行额外检查，帮助你设计更清晰、更一致的库 API。对于通过库的公开 API 暴露的声明，此模式有以下要求：

* 如果使用默认可见性会使声明成为公开 API 的一部分，就必须显式指定可见性修饰符，避免意外公开声明。
* 对于公开 API 中的属性和函数，必须显式指定属性类型和函数返回类型。这样 API 用户就能明确知道所用成员的类型。

根据配置，违反上述要求会导致错误（_严格模式_）或警告（_警告模式_）。考虑到可读性和常见用法，以下声明不受这些检查的限制：

* 主构造函数
* 数据类的属性
* 属性的 getter 和 setter
* 带有 `override` 修饰符的方法

显式 API 模式仅分析模块的生产代码。

要在显式 API 模式下编译模块，请在 Gradle 构建脚本中添加以下内容：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {    
    // for strict mode
    explicitApi() 
    // or
    explicitApi = ExplicitApiMode.Strict
    
    // for warning mode
    explicitApiWarning()
    // or
    explicitApi = ExplicitApiMode.Warning
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {    
    // for strict mode
    explicitApi() 
    // or
    explicitApi = 'strict'
    
    // for warning mode
    explicitApiWarning()
    // or
    explicitApi = 'warning'
}
```

</tab>
</tabs>

如果使用命令行编译器，请添加 `-Xexplicit-api` 选项并将其值设为 `strict` 或 `warning`，以切换到显式 API 模式。

```bash
-Xexplicit-api={strict|warning}
```

[在 KEEP 提案中详细了解显式 API 模式](https://github.com/Kotlin/KEEP/blob/master/proposals/explicit-api-mode.md)。

### 混用具名实参与位置实参 {id=mixing-named-and-positional-arguments}

在 Kotlin 1.3 中，调用函数时如果使用了[具名实参](functions.md#named-arguments)，就必须将所有未指定名称的实参（位置实参）放在第一个具名实参之前。例如，可以调用 `f(1, y = 2)`，却不能调用 `f(x = 1, 2)`。

如果所有实参的位置都正确，而你只想为中间的某个实参指定名称，这种限制就很不方便。指定名称尤其有助于明确布尔值或 `null` 对应的是哪个形参。

Kotlin 1.4 取消了这一限制。现在可以为一系列位置实参中间的某个实参指定名称。只要顺序正确，就可以任意混用位置实参和具名实参。

```kotlin
fun reformat(
    str: String,
    uppercaseFirstLetter: Boolean = true,
    wordSeparator: Char = ' '
) {
    // ...
}

//Function call with a named argument in the middle
reformat("This is a String!", uppercaseFirstLetter = false , '-')
```

### 尾随逗号 {id=trailing-comma}

在 Kotlin 1.4 中，实参列表、形参列表、`when` 分支的条件列表以及解构声明的分量列表等都可以添加尾随逗号。这样，在添加新项或调整顺序时就无需反复增删分隔逗号。

当参数或值分多行书写时，尾随逗号尤其方便，因为可以直接交换参数或值所在的行。

```kotlin
fun reformat(
    str: String,
    uppercaseFirstLetter: Boolean = true,
    wordSeparator: Character = ' ', //trailing comma
) {
    // ...
}
```

```kotlin
val colors = listOf(
    "red",
    "green",
    "blue", //trailing comma
)
```

### 可调用引用改进 {id=callable-reference-improvements}

Kotlin 1.4 在更多场景下支持可调用引用：

* 引用带有默认参数值的函数
* 在要求返回 `Unit` 的位置使用函数引用
* 根据函数实参数量调整引用
* 对可调用引用执行挂起转换

#### 引用带有默认参数值的函数 {id=references-to-functions-that-include-parameters-with-default-values}

现在可以引用带有默认参数值的函数。如果对函数 `foo` 的可调用引用不接受实参，就会使用默认值 `0`。

```kotlin
fun foo(i: Int = 0): String = "$i!"

fun apply(func: () -> String): String = func()

fun main() {
    println(apply(::foo))
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

以前，必须为 `apply` 或 `foo` 函数额外编写一个重载。

```kotlin
// some new overload
fun applyInt(func: (Int) -> String): String = func(0) 
```

#### 在要求返回 Unit 的位置使用函数引用 {id=function-references-in-unit-returning-functions}

在 Kotlin 1.4 中，需要返回 `Unit` 的函数类型时，可以传入对返回任意类型的函数的引用。以前这种场景下只能传入 lambda 表达式，现在二者均可。

```kotlin
fun foo(f: () -> Unit) { }
fun returnsInt(): Int = 42

fun main() {
    foo { returnsInt() } // this was the only way to do it  before 1.4
    foo(::returnsInt) // starting from 1.4, this also works
}
```

#### 根据函数实参数量调整引用 {id=references-that-adapt-based-on-the-number-of-arguments-in-a-function}

现在，编译器可以根据实参数量适配对带有可变参数（`vararg`）的函数的引用。可以在实参列表末尾传入任意数量的同类型实参。

```kotlin
fun foo(x: Int, vararg y: String) {}

fun use0(f: (Int) -> Unit) {}
fun use1(f: (Int, String) -> Unit) {}
fun use2(f: (Int, String, String) -> Unit) {}

fun test() {
    use0(::foo) 
    use1(::foo) 
    use2(::foo) 
}
```

#### 对可调用引用执行挂起转换 {id=suspend-conversion-on-callable-references}

从 Kotlin 1.4.0 开始，除了对 lambda 表达式执行挂起转换外，还可以对可调用引用执行挂起转换。

```kotlin
fun call() {}
fun takeSuspend(f: suspend () -> Unit) {}

fun test() {
    takeSuspend { call() } // OK before 1.4
    takeSuspend(::call) // In Kotlin 1.4, it also works
}
```

### 在循环内的 when 表达式中使用 break 和 continue {id=using-break-and-continue-inside-when-expressions-included-in-loops}

在 Kotlin 1.3 中，循环内的 `when` 表达式不允许使用不带标签的 `break` 和 `continue`。这些关键字被保留给 `when` 表达式将来可能支持的[分支贯穿行为](https://en.wikipedia.org/wiki/Switch_statement#Fallthrough)。

因此，要在循环内的 `when` 表达式中使用 `break` 和 `continue`，必须为它们指定[标签](returns.md#中断和继续标签)，写起来很繁琐。

```kotlin
fun test(xs: List<Int>) {
    LOOP@for (x in xs) {
        when (x) {
            2 -> continue@LOOP
            17 -> break@LOOP
            else -> println(x)
        }
    }
}
```

从 Kotlin 1.4 开始，可以在循环内的 `when` 表达式中使用不带标签的 `break` 和 `continue`。它们会分别终止最近一层外部循环或进入其下一次迭代。

```kotlin
fun test(xs: List<Int>) {
    for (x in xs) {
        when (x) {
            2 -> continue
            17 -> break
            else -> println(x)
        }
    }
}
```

`when` 的分支贯穿行为仍有待进一步设计。

## IDE 中的新工具 {id=new-tools-in-the-ide}

使用 Kotlin 1.4 时，可以借助 IntelliJ IDEA 中的新工具简化 Kotlin 开发：

* [更加灵活的新项目向导](#new-flexible-project-wizard)
* [协程调试器](#coroutine-debugger)

### 更加灵活的新项目向导 {id=new-flexible-project-wizard}

新版 Kotlin 项目向导让你能够集中创建和配置不同类型的 Kotlin 项目，包括在缺少图形界面时较难配置的多平台项目。

![Kotlin 项目向导中的多平台项目](multiplatform-project-1-wn.png)

新版 Kotlin 项目向导既简单又灵活：

1. 根据需要*选择项目模板*。后续版本还会添加更多模板。
2. *选择构建系统*，可选 Gradle（Kotlin 或 Groovy DSL）、Maven 或 IntelliJ IDEA。Kotlin 项目向导只会显示所选项目模板支持的构建系统。
3. 直接在主界面上*预览项目结构*。

此时可以直接完成项目创建，也可以在下一个界面中继续*配置项目*：

4. *添加或移除模块和目标平台*，可选范围取决于项目模板。
5. *配置模块和目标平台*，例如目标 JVM 版本、目标模板和测试框架。

![在 Kotlin 项目向导中配置目标平台](multiplatform-project-2-wn.png)

未来我们会增加更多配置选项和模板，使 Kotlin 项目向导更加灵活。

可以跟随以下教程试用新版 Kotlin 项目向导：

* [创建基于 Kotlin/JVM 的控制台应用](jvm-get-started.md)
* [创建使用 React 的 Kotlin/JS 应用](js-react.md)
* [创建 Kotlin/Native 应用](native-get-started.md)

### 协程调试器 {id=coroutine-debugger}

许多人已经在使用[协程](coroutines-guide.md)进行异步编程。但在 Kotlin 1.4 之前，调试协程很不方便。由于协程会在线程间切换，很难判断某个协程正在做什么，也不容易检查其上下文。有时甚至无法通过断点跟踪执行步骤，只能依靠日志或在脑中推演代码的执行过程来调试。

在 Kotlin 1.4 中，Kotlin 插件提供了新功能，让调试协程方便了许多。

> 调试功能要求使用 `kotlinx-coroutines-core` 1.3.8 或更高版本。
>
{style="note"}

**Debug** 工具窗口新增了 **Coroutines** 标签页，可查看正在运行和已挂起的协程信息。协程按运行它们的调度器分组。

![调试协程](coroutine-debugger-wn.png)

现在可以执行以下操作：
* 轻松检查每个协程的状态。
* 查看运行中和已挂起协程的局部变量及捕获变量的值。
* 查看创建协程时的完整调用栈和协程内部的调用栈。调用栈包含所有栈帧及其变量值，甚至包括在常规调试中会丢失的内容。

要获取包含每个协程状态和调用栈的完整报告，请在 **Coroutines** 标签页中点击右键，然后选择 **Get Coroutines Dump**。目前协程转储的内容较为简单，我们计划在后续 Kotlin 版本中使其更易读、更实用。

![协程转储](coroutines-dump-wn.png)

更多协程调试信息请参阅[这篇博客文章](https://blog.jetbrains.com/kotlin/2020/07/kotlin-1-4-rc-debugging-coroutines/)和 [IntelliJ IDEA 文档](https://www.jetbrains.com/help/idea/debug-kotlin-coroutines.html)。

## 新编译器 {id=new-compiler}

新版 Kotlin 编译器将显著提高编译速度，为所有受支持的平台提供统一的编译架构，并提供编译器扩展 API。这是一项长期工作，在 Kotlin 1.4.0 中已经完成了以下几步：

* 默认启用[功能更强大的新类型推断算法](#new-more-powerful-type-inference-algorithm)。
* 引入[新的 JVM 和 JS IR 后端](#unified-backends-and-extensibility)。这两个后端稳定后将默认启用。

### 功能更强大的新类型推断算法 {id=new-more-powerful-type-inference-algorithm}

Kotlin 1.4 使用了功能更强大的新类型推断算法。在 Kotlin 1.3 中，可以通过编译器选项试用新算法，现在已默认启用。[YouTrack](https://youtrack.jetbrains.com/issues/KT?q=Tag:%20fixed-in-new-inference%20) 列出了新算法修复的全部问题。下面是其中一些显著改进：

* [更多场景下可以自动推断类型](#more-cases-where-type-is-inferred-automatically)
* [对 lambda 表达式的最后一个表达式执行智能转换](#smart-casts-for-a-lambda-s-last-expression)
* [对可调用引用执行智能转换](#smart-casts-for-callable-references)
* [改进委托属性的类型推断](#better-inference-for-delegated-properties)
* [支持不同实参类型的 Java 接口 SAM 转换](#sam-conversion-for-java-interfaces-with-different-arguments)
* [在 Kotlin 中使用 Java SAM 接口](#java-sam-interfaces-in-kotlin)

#### 更多场景下可以自动推断类型 {id=more-cases-where-type-is-inferred-automatically}

新算法可以在许多以前需要显式指定类型的场景下推断出类型。例如，在以下示例中，它能正确推断出 lambda 形参 `it` 的类型为 `String?`：

```kotlin
//sampleStart
val rulesMap: Map<String, (String?) -> Boolean> = mapOf(
    "weak" to { it != null },
    "medium" to { !it.isNullOrBlank() },
    "strong" to { it != null && "^[a-zA-Z0-9]+$".toRegex().matches(it) }
)
//sampleEnd

fun main() {
    println(rulesMap.getValue("weak")("abc!"))
    println(rulesMap.getValue("strong")("abc"))
    println(rulesMap.getValue("strong")("abc!"))
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

在 Kotlin 1.3 中，必须显式声明 lambda 形参，或将 `to` 替换为显式指定泛型实参的 `Pair` 构造函数，代码才能编译通过。

#### 对 lambda 表达式的最后一个表达式执行智能转换 {id=smart-casts-for-a-lambda-s-last-expression}

在 Kotlin 1.3 中，除非显式指定预期类型，否则编译器不会对 lambda 表达式中的最后一个表达式执行智能转换。因此，在以下示例中，Kotlin 1.3 会将变量 `result` 的类型推断为 `String?`：

```kotlin
val result = run {
    var str = currentValue()
    if (str == null) {
        str = "test"
    }
    str // the Kotlin compiler knows that str is not null here
}
// The type of 'result' is String? in Kotlin 1.3 and String in Kotlin 1.4
```

在 Kotlin 1.4 中，新的推断算法会对 lambda 表达式中的最后一个表达式执行智能转换，再根据转换后更精确的类型推断 lambda 的返回类型。因此，变量 `result` 的类型变为 `String`。

在 Kotlin 1.3 中，遇到这种情况时往往需要显式添加非空断言（`!!`）或类型转换（如 `as String`）。现在这些操作都可以省略了。

#### 对可调用引用执行智能转换 {id=smart-casts-for-callable-references}

在 Kotlin 1.3 中，无法获取对象经智能转换后的成员引用。Kotlin 1.4 现在支持这种用法：

```kotlin
import kotlin.reflect.KFunction

sealed class Animal
class Cat : Animal() {
    fun meow() {
        println("meow")
    }
}

class Dog : Animal() {
    fun woof() {
        println("woof")
    }
}

//sampleStart
fun perform(animal: Animal) {
    val kFunction: KFunction<*> = when (animal) {
        is Cat -> animal::meow
        is Dog -> animal::woof
    }
    kFunction.call()
}
//sampleEnd

fun main() {
    perform(Cat())
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

变量 `animal` 分别智能转换为 `Cat` 和 `Dog` 后，就可以使用不同的成员引用 `animal::meow` 和 `animal::woof`。也就是说，经过类型检查后，可以获取对应子类型的成员引用。

#### 改进委托属性的类型推断 {id=better-inference-for-delegated-properties}

以前，编译器在分析 `by` 关键字之后的委托表达式时不会考虑委托属性的类型。例如，以下代码以前无法编译，现在编译器可以正确推断出 `old` 和 `new` 两个形参的类型为 `String?`：

```kotlin
import kotlin.properties.Delegates

fun main() {
    var prop: String? by Delegates.observable(null) { p, old, new ->
        println("$old → $new")
    }
    prop = "abc"
    prop = "xyz"
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

#### 支持不同实参类型的 Java 接口 SAM 转换 {id=sam-conversion-for-java-interfaces-with-different-arguments}

Kotlin 从一开始就支持 Java 接口的 SAM 转换，但有一种情况例外，给使用现有 Java 库带来了不便。如果调用的 Java 方法有两个 SAM 接口类型的形参，传入的两个实参必须同为 lambda 表达式或同为普通对象，不能一个是 lambda 表达式，另一个是对象。

新算法解决了这个问题。现在，只要需要传入 SAM 接口实例，都可以传入 lambda 表达式。

```java
// FILE: A.java
public class A {
    public static void foo(Runnable r1, Runnable r2) {}
}
```

```kotlin
// FILE: test.kt
fun test(r1: Runnable) {
    A.foo(r1) {}  // Works in Kotlin 1.4
}
```

#### 在 Kotlin 中使用 Java SAM 接口 {id=java-sam-interfaces-in-kotlin}

在 Kotlin 1.4 中，可以在 Kotlin 代码里使用 Java SAM 接口并对其应用 SAM 转换。

```kotlin
import java.lang.Runnable

fun foo(r: Runnable) {}

fun test() { 
    foo { } // OK
}
```

在 Kotlin 1.3 中，要执行 SAM 转换，必须在 Java 代码中声明上面的 `foo` 函数。

### 统一后端与可扩展性 {id=unified-backends-and-extensibility}

Kotlin 有三个生成可执行代码的后端，分别是 Kotlin/JVM、Kotlin/JS 和 Kotlin/Native。Kotlin/JVM 和 Kotlin/JS 是各自独立开发的，共享的代码很少。Kotlin/Native 则采用了围绕 Kotlin 代码的中间表示（IR）构建的新基础架构。

我们正在将 Kotlin/JVM 和 Kotlin/JS 迁移到同一套 IR。这样，三个后端就可以共享大量逻辑，采用统一的编译流程。大多数特性、优化和错误修复只需实现一次，即可应用于所有平台。这两个基于 IR 的新后端都处于 [Alpha 阶段](components-stability.md)。

共用的后端基础架构还让多平台编译器扩展成为可能。你将可以在编译流程中加入自定义处理和转换逻辑，这些逻辑会自动适用于所有平台。

欢迎试用目前处于 Alpha 阶段的 [JVM IR](#new-jvm-ir-backend) 和 [JS IR](#new-js-ir-backend) 后端，并向我们反馈。

## Kotlin/JVM {id=kotlin-jvm}

Kotlin 1.4.0 针对 JVM 平台做了多项改进，包括：
 
* [新的 JVM IR 后端](#new-jvm-ir-backend)
* [生成接口默认方法的新模式](#new-modes-for-generating-default-methods)
* [统一空值检查的异常类型](#unified-exception-type-for-null-checks)
* [JVM 字节码中的类型注解](#type-annotations-in-the-jvm-bytecode)

### 新的 JVM IR 后端 {id=new-jvm-ir-backend}

与 Kotlin/JS 一样，我们正在将 Kotlin/JVM 迁移到[统一的 IR 后端](#unified-backends-and-extensibility)。这样，大多数特性和错误修复只需实现一次，就能应用于所有平台。你也可以借此创建适用于所有平台的多平台扩展。

Kotlin 1.4.0 尚未为此类扩展提供公开 API，但我们正在与 [Jetpack Compose](https://developer.android.com/jetpack/compose) 等合作伙伴密切合作。他们已经在使用新后端构建自己的编译器插件。

欢迎试用目前处于 Alpha 阶段的新版 Kotlin/JVM 后端，并通过[问题跟踪系统](https://youtrack.jetbrains.com/issues/KT)报告问题或提交功能请求。这将帮助我们统一编译流程，让 Kotlin 社区更早用上 Jetpack Compose 等编译器扩展。

要启用新的 JVM IR 后端，请在 Gradle 构建脚本中添加以下编译器选项：

```kotlin
kotlinOptions.useIR = true
```

> 如果[启用了 Jetpack Compose](https://developer.android.com/jetpack/compose/setup?hl=en)，就会自动启用新的 JVM 后端，无需在 `kotlinOptions` 中指定编译器选项。
>
{style="note"}

使用命令行编译器时，请添加 `-Xuse-ir` 选项。

> 只有启用了新后端，才能使用由新 JVM IR 后端编译的代码，否则会报错。因此，不建议库作者在生产环境中切换到新后端。
>
{style="note"}

### 生成默认方法的新模式 {id=new-modes-for-generating-default-methods}

将 Kotlin 代码编译为面向 JVM 1.8 及更高版本的字节码时，已经可以将 Kotlin 接口中的非抽象方法编译为 Java 的 `default` 方法。以前需要用 `@JvmDefault` 注解标记这些方法，并使用 `-Xjvm-default` 编译器选项启用该注解的处理。

1.4.0 新增了生成默认方法的模式。使用 `-Xjvm-default=all` 会将 Kotlin 接口中的*所有*非抽象方法编译为 Java 的 `default` 方法。为了兼容依赖于旧接口的代码（这些接口编译时未生成 `default` 方法），还新增了 `all-compatibility` 模式。

有关 Java 互操作中默认方法的更多信息，请参阅[互操作文档](java-to-kotlin-interop.md#default-methods-in-interfaces)和[这篇博客文章](https://blog.jetbrains.com/kotlin/2020/07/kotlin-1-4-m3-generating-default-methods-in-interfaces/)。

### 统一空值检查的异常类型 {id=unified-exception-type-for-null-checks}

从 Kotlin 1.4.0 开始，运行时空值检查失败时统一抛出 `java.lang.NullPointerException`，取代原来的 `KotlinNullPointerException`、`IllegalStateException`、`IllegalArgumentException` 和 `TypeCastException`。这项变化适用于 `!!` 运算符、方法开头的参数空值检查、平台类型表达式的空值检查，以及目标为非空类型的 `as` 运算符。`lateinit` 空值检查和显式调用 `checkNotNull`、`requireNotNull` 等库函数的情况不受影响。

这项变化使 Kotlin 编译器和多种字节码处理工具（例如 Android 的 [R8 优化器](https://developer.android.com/studio/build/shrink-code)）能够对空值检查执行更多优化。

对开发者而言，变化并不大。虽然抛出的异常类型发生了变化，但异常携带的错误消息与以往相同。

### JVM 字节码中的类型注解 {id=type-annotations-in-the-jvm-bytecode}

Kotlin 现在可以在 JVM 字节码（目标版本为 1.8 或更高）中生成类型注解，以便在运行时通过 Java 反射访问。要在字节码中生成类型注解，请执行以下步骤：

1. 确保声明的注解具有正确的目标（Java 的 `ElementType.TYPE_USE` 或 Kotlin 的 `AnnotationTarget.TYPE`）和保留策略（`AnnotationRetention.RUNTIME`）。
2. 将注解类声明编译为目标版本为 1.8 或更高的 JVM 字节码。可以用 `-jvm-target=1.8` 编译器选项指定版本。
3. 将使用该注解的代码也编译为目标版本为 1.8 或更高的 JVM 字节码（`-jvm-target=1.8`），同时添加 `-Xemit-jvm-type-annotations` 编译器选项。

目前，标准库以 JVM 1.6 为目标版本编译，因此标准库中的类型注解尚不会写入字节码。

目前仅支持以下基本场景：

- 方法形参、方法返回类型和属性类型上的类型注解。
- 类型实参的不变投影，例如 `Smth<@Ann Foo>` 和 `Array<@Ann Foo>`。

在以下示例中，`String` 类型上的 `@Foo` 注解可以写入字节码，随后由库代码使用：

```kotlin
@Target(AnnotationTarget.TYPE)
annotation class Foo

class A {
    fun foo(): @Foo String = "OK"
}
```

## Kotlin/JS {id=kotlin-js}

在 JS 平台上，Kotlin 1.4.0 提供了以下改进：

- [新的 Gradle DSL](#new-gradle-dsl)
- [新的 JS IR 后端](#new-js-ir-backend)

### 新的 Gradle DSL {id=new-gradle-dsl}

`kotlin.js` Gradle 插件调整了 Gradle DSL，提供了多项新的配置选项，并与 `kotlin-multiplatform` 插件使用的 DSL 更加一致。主要变化包括：

- 通过 `binaries.executable()` 显式启用可执行文件生成。详细了解[如何运行 Kotlin/JS 及其运行环境](js-project-setup.md#execution-environments)。
- 在 Gradle 配置中通过 `cssSupport` 配置 webpack 的 CSS 和样式加载器。详细了解[如何使用 CSS 和样式加载器](js-project-setup.md#css)。
- 改进了 npm 依赖项管理。现在必须指定版本号或[语义化版本（semver）](https://docs.npmjs.com/about-semantic-versioning)范围。还可以通过 `devNpm`、`peerNpm` 和 `optionalNpm` 分别声明 npm 的_开发依赖_、_对等依赖_和_可选依赖_。[详细了解如何直接在 Gradle 中管理 npm 包依赖项](js-project-setup.md#npm-dependencies)。
- 加强了与 Kotlin 外部声明生成器 [Dukat](https://github.com/Kotlin/dukat) 的集成。现在既可以在构建时生成外部声明，也可以通过 Gradle 任务手动生成。

### 新的 JS IR 后端 {id=new-js-ir-backend}

[Kotlin/JS 的 IR 后端](js-ir-compiler.md)目前处于 [Alpha 阶段](components-stability.md)。它为 Kotlin/JS 目标平台提供了多项新功能，重点包括通过消除无用代码来减小生成代码的体积，以及改善与 JavaScript 和 TypeScript 的互操作性。

要启用 Kotlin/JS IR 后端，请在 `gradle.properties` 中设置 `kotlin.js.compiler=ir`，或将编译器类型 `IR` 传给 Gradle 构建脚本中的 `js` 函数：

<!--suppress ALL -->

```groovy
kotlin {
    js(IR) { // or: LEGACY, BOTH
        // ...
    }
    binaries.executable()
}
```

配置新后端的详细方法请参阅 [Kotlin/JS IR 编译器文档](js-ir-compiler.md)。

借助新的 [@JsExport](js-to-kotlin-interop.md#jsexport-annotation) 注解以及**根据 Kotlin 代码[生成 TypeScript 定义](js-project-setup.md#generation-of-typescript-declaration-files-d-ts)**的能力，Kotlin/JS IR 编译器后端改进了与 JavaScript 和 TypeScript 的互操作性。这也让你更容易将 Kotlin/JS 代码与现有工具集成、创建**混合应用**，并利用多平台项目的代码共享功能。

[详细了解 Kotlin/JS IR 编译器后端提供的功能](js-ir-compiler.md)。

## Kotlin/Native {id=kotlin-native}

在 1.4.0 版中，Kotlin/Native 新增了大量特性和改进，包括：

* [在 Swift 和 Objective-C 中支持挂起函数](#support-for-kotlin-s-suspending-functions-in-swift-and-objective-c)
* [默认支持 Objective-C 泛型](#objective-c-generics-support-by-default)
* [与 Objective-C 和 Swift 互操作时的异常处理](#exception-handling-in-objective-c-swift-interop)
* [默认在 Apple 目标平台上生成发行版的 .dSYM 文件](#generate-release-dsyms-on-apple-targets-by-default)
* [性能改进](#performance-improvements)
* [简化 CocoaPods 依赖项管理](#simplified-management-of-cocoapods-dependencies)

### 在 Swift 和 Objective-C 中支持 Kotlin 挂起函数 {id=support-for-kotlin-s-suspending-functions-in-swift-and-objective-c}

1.4.0 增加了在 Swift 和 Objective-C 中使用挂起函数的基本支持。现在，将 Kotlin 模块编译为 Apple 框架时，挂起函数会以带有回调的函数形式提供（在 Swift 和 Objective-C 中称为 `completionHandler`）。如果生成的框架头文件中包含此类函数，就可以在 Swift 或 Objective-C 代码中调用它们，甚至重写它们。

例如，编写以下 Kotlin 函数后：

```kotlin
suspend fun queryData(id: Int): String = ...
```

可以在 Swift 中这样调用：

```swift
queryData(id: 17) { result, error in
   if let e = error {
       print("ERROR: \(e)")
   } else {
       print(result!)
   }
}
```

[详细了解如何在 Swift 和 Objective-C 中使用挂起函数](native-objc-interop.md)。

### 默认支持 Objective-C 泛型 {id=objective-c-generics-support-by-default}

早期 Kotlin 版本为 Objective-C 互操作中的泛型提供了实验性支持。从 1.4.0 开始，Kotlin/Native 默认根据 Kotlin 代码生成支持泛型的 Apple 框架。在某些情况下，这会导致调用 Kotlin 框架的现有 Objective-C 或 Swift 代码失效。要生成不带泛型的框架头文件，请添加 `-Xno-objc-generics` 编译器选项。

```kotlin
kotlin {
    targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget> {
        binaries.all {
            freeCompilerArgs += "-Xno-objc-generics"
        }
    }
}
```

请注意，[Objective-C 互操作文档](native-objc-interop.md#generics)中列出的所有细节和限制仍然适用。

### 与 Objective-C 和 Swift 互操作时的异常处理 {id=exception-handling-in-objective-c-swift-interop}

1.4.0 对 Kotlin 生成的 Swift API 中的异常转换方式做了小幅调整。Kotlin 和 Swift 的错误处理机制有根本区别。Kotlin 的异常都是非受检异常，而 Swift 只有受检错误。因此，要让 Swift 代码知道可能出现哪些异常，应使用 `@Throws` 注解标记 Kotlin 函数，并列出可能抛出的异常类。

编译为 Swift 或 Objective-C 框架时，带有或继承了 `@Throws` 注解的函数在 Objective-C 中表示为可产生 `NSError*` 的方法，在 Swift 中表示为 `throws` 方法。

以前，除 `RuntimeException` 和 `Error` 外，所有异常都以 `NSError` 的形式传播。现在，只有 `@Throws` 注解参数中列出的异常类及其子类的实例才会转换为 `NSError`。其他传播到 Swift 或 Objective-C 的 Kotlin 异常将被视为未处理的异常，导致程序终止。

### 默认在 Apple 目标平台上生成发行版的 .dSYM 文件 {id=generate-release-dsyms-on-apple-targets-by-default}

从 1.4.0 开始，Kotlin/Native 编译器默认会为 Darwin 平台上的发行版二进制文件生成[调试符号文件](https://developer.apple.com/documentation/xcode/building_your_app_to_include_debugging_information)（`.dSYM`）。使用 `-Xadd-light-debug=disable` 编译器选项即可禁用此功能。在其他平台上，此功能默认关闭。要在 Gradle 中切换此选项，请使用：

```kotlin
kotlin {
    targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget> {
        binaries.all {
            freeCompilerArgs += "-Xadd-light-debug={enable|disable}"
        }
    }
}
```

[详细了解崩溃报告的符号化处理](native-debugging.md#debug-ios-applications)。

### 性能改进 {id=performance-improvements}

Kotlin/Native 的多项性能改进同时提升了开发效率和程序运行速度。下面是几个例子：

- 为加快对象分配速度，除了系统分配器，现在还可以选择 [mimalloc](https://github.com/microsoft/mimalloc) 内存分配器。在部分基准测试中，mimalloc 的速度可达到系统分配器的两倍。目前，Kotlin/Native 对 mimalloc 的支持仍处于实验阶段。使用 `-Xallocator=mimalloc` 编译器选项即可切换。

- 我们重新设计了 C 互操作库的构建方式。借助新工具，Kotlin/Native 生成互操作库的速度最高可达原来的 4 倍，构件体积则缩小至原来的 25% 至 30%。

- 垃圾回收（GC）优化提升了整体运行时性能，在包含大量长生命周期对象的项目中尤其明显。`HashMap` 和 `HashSet` 集合通过避免多余的装箱操作提高了运行速度。

- 1.3.70 引入了两项提高 Kotlin/Native 编译性能的新特性：[缓存项目依赖项以及从 Gradle 守护进程运行编译器](https://blog.jetbrains.com/kotlin/2020/03/kotlin-1-3-70-released/#kotlin-native)。此后，我们修复了许多问题，提高了这两项特性的整体稳定性。

### 简化 CocoaPods 依赖项管理 {id=simplified-management-of-cocoapods-dependencies}

以前，将项目与依赖管理工具 CocoaPods 集成后，多平台项目中的 iOS、macOS、watchOS 或 tvOS 部分只能在 Xcode 中单独构建，其余部分则可以在 IntelliJ IDEA 中构建。

此外，每次添加对 CocoaPods 中的 Objective-C 库（Pod 库）的依赖时，都必须从 IntelliJ IDEA 切换到 Xcode，执行 `pod install` 并在 Xcode 中运行构建。

现在，可以直接在 IntelliJ IDEA 中管理 Pod 依赖项，同时享受代码高亮、补全等功能。还可以通过 Gradle 构建整个 Kotlin 项目，无需切换到 Xcode。只有在编写 Swift 或 Objective-C 代码，或者在模拟器和设备上运行应用时，才需要打开 Xcode。

现在还可以使用存储在本地的 Pod 库。

可以根据需要在以下项目之间添加依赖关系：
* Kotlin 项目与远程 CocoaPods 仓库或本机存储的 Pod 库。
* Kotlin Pod（用作 CocoaPods 依赖项的 Kotlin 项目）与包含一个或多个构建目标的 Xcode 项目。

完成初始配置后，每次向 `cocoapods` 添加新依赖项，只需在 IntelliJ IDEA 中重新导入项目即可。新依赖项会自动添加，无需额外操作。

[了解如何添加依赖项](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-libraries.html)。

## Kotlin Multiplatform

> 多平台项目支持处于 [Alpha 阶段](components-stability.md)。将来可能会出现不兼容的更改，需要手动迁移。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

[Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 可以减少为[不同平台](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#targets)重复编写和维护相同代码所需的时间，同时保留原生编程的灵活性和优势。我们继续投入精力开发和改进多平台特性：

* [利用分层项目结构在多个目标平台之间共享代码](#sharing-code-in-several-targets-with-the-hierarchical-project-structure)
* [在分层结构中使用原生库](#leveraging-native-libs-in-the-hierarchical-structure)
* [只需声明一次 kotlinx 依赖项](#specifying-dependencies-only-once)

> 多平台项目需要 Gradle 6.0 或更高版本。
>
{style="note"}

### 利用分层项目结构在多个目标平台之间共享代码 {id=sharing-code-in-several-targets-with-the-hierarchical-project-structure}

借助新增的分层项目结构支持，可以在[多个平台](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#targets)之间共享[多平台项目](https://kotlinlang.org/docs/multiplatform/multiplatform-discover-project.html)中的代码。

以前，添加到多平台项目中的代码只能放在两种源码集中。一种是平台专用源码集，只能供一个目标平台使用，其他平台无法复用。另一种是公共源码集，如 `commonMain` 或 `commonTest`，由项目中的所有平台共享。在公共源码集中，只有通过 [`expect` 声明及相应的平台专用 `actual` 实现](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)才能调用平台专用 API。

这种方式很容易实现[在所有平台间共享代码](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-on-all-platforms)，却很难[仅在部分目标平台间共享代码](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-on-similar-platforms)。对于能够复用大量公共逻辑和第三方 API 的相似平台，这一点尤为不便。

例如，面向 iOS 的典型多平台项目包含两个与 iOS 有关的目标平台，分别用于 iOS ARM64 设备和 x64 模拟器。两者各有独立的平台专用源码集，但实际开发中很少需要为设备和模拟器编写不同的代码，而且两者的依赖项也非常相似，因此可以共享 iOS 专用代码。

在这种情况下，理想的方式是让*两个 iOS 目标平台共享一个源码集*，其中的 Kotlin/Native 代码仍可直接调用 iOS 设备和模拟器都支持的 API。

![iOS 目标平台之间共享的代码](iosmain-hierarchy.png){width=300}

现在，[分层项目结构](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-on-similar-platforms)可以满足这一需求。它会根据使用各源码集的目标平台，推断并调整每个源码集中可用的 API 和语言特性。

对于常见的目标平台组合，可以使用快捷函数创建分层结构。例如，使用 `ios()` 快捷函数就能创建上图中的两个 iOS 目标平台及其共享源码集：

```kotlin
kotlin {
    ios() // iOS device and simulator targets; iosMain and iosTest source sets
}
```

对于其他目标平台组合，可以使用 `dependsOn` 关系连接源码集，[手动创建层次结构](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html#manual-configuration)。

![分层结构](manual-hierarchical-structure.svg)

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin{
    sourceSets {
        val desktopMain by creating {
            dependsOn(commonMain)
        }
        val linuxX64Main by getting {
            dependsOn(desktopMain)
        }
        val mingwX64Main by getting {
            dependsOn(desktopMain)
        }
        val macosX64Main by getting {
            dependsOn(desktopMain)
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        desktopMain {
            dependsOn(commonMain)
        }
        linuxX64Main {
            dependsOn(desktopMain)
        }
        mingwX64Main {
            dependsOn(desktopMain)
        }
        macosX64Main {
            dependsOn(desktopMain)
        }
    }
}

```

</tab>
</tabs>

借助分层项目结构，库也能为部分目标平台提供通用 API。详细了解[如何在库中共享代码](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-in-libraries)。

### 在分层结构中使用原生库 {id=leveraging-native-libs-in-the-hierarchical-structure}

在多个原生目标平台共享的源码集中，可以使用 Foundation、UIKit 和 POSIX 等平台相关库。这样，平台专用依赖项带来的限制更少，能够共享的原生代码也更多。

整个过程自动完成，无需额外操作。IntelliJ IDEA 会帮助你找出可以在共享代码中使用的公共声明。

[详细了解如何使用平台相关库](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#connect-platform-specific-libraries)。

### 只需声明一次依赖项 {id=specifying-dependencies-only-once}

现在，同一个库的依赖项只需在共享源码集中声明一次，无需再分别在共享源码集和使用该库的平台专用源码集中声明对不同变体的依赖。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        val commonMain by getting {
            dependencies {
                implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        commonMain {
            dependencies {
                implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
            }
        }
    }
}
```

</tab>
</tabs>

请勿使用带有 `-common`、`-native` 等平台后缀的 kotlinx 库构件名，因为这些名称已不再受支持。请改用库的基本构件名，例如上例中的 `kotlinx-coroutines-core`。

目前此项变化不影响以下库：
* `stdlib`：从 Kotlin 1.4.0 开始，[自动添加标准库依赖项](#dependency-on-the-standard-library-added-by-default)。
* `kotlin.test`：仍需使用 `test-common` 和 `test-annotations-common`。我们将在后续版本中处理这些依赖项。

如果只有某个特定平台需要某项依赖，仍可使用带有 `-jvm` 或 `-js` 等后缀的标准库和 kotlinx 库的平台专用变体，例如 `kotlinx-coroutines-core-jvm`。

[详细了解如何配置依赖项](gradle-configure-project.md#configure-dependencies)。

## Gradle 项目改进 {id=gradle-project-improvements}

除了针对 [Kotlin Multiplatform](#kotlin-multiplatform)、[Kotlin/JVM](#kotlin-jvm)、[Kotlin/Native](#kotlin-native) 和 [Kotlin/JS](#kotlin-js) 的 Gradle 项目新特性及改进，还有以下适用于所有 Kotlin Gradle 项目的变化：

* [默认添加标准库依赖项](#dependency-on-the-standard-library-added-by-default)
* [Kotlin 项目要求使用较新版本的 Gradle](#minimum-gradle-version-for-kotlin-projects)
* [改进 IDE 对 Gradle Kotlin DSL 的支持](#improved-gradle-kts-support-in-the-ide)

### 默认添加标准库依赖项 {id=dependency-on-the-standard-library-added-by-default}

现在所有 Kotlin Gradle 项目（包括多平台项目）都会默认添加 `stdlib` 依赖项，无需手动声明。

标准库和 Kotlin Gradle 插件采用相同的版本编号，因此自动添加的标准库版本与插件版本一致。

对于平台专用源码集，插件会使用相应平台的标准库变体。其余源码集则会添加公共标准库。Kotlin Gradle 插件会根据 Gradle 构建脚本中的 `kotlinOptions.jvmTarget` [编译器选项](gradle-compiler-options.md)选择合适的 JVM 标准库。

[了解如何更改默认行为](gradle-configure-project.md#dependency-on-the-standard-library)。

### Kotlin 项目要求的最低 Gradle 版本 {id=minimum-gradle-version-for-kotlin-projects}

要在 Kotlin 项目中使用新特性，请将 Gradle 更新到[最新版本](https://gradle.org/releases/)。多平台项目要求使用 Gradle 6.0 或更高版本，其他 Kotlin 项目则可以使用 Gradle 5.4 或更高版本。

### 改进 IDE 对 *.gradle.kts 的支持 {id=improved-gradle-kts-support-in-the-ide}

在 1.4.0 中，我们继续改进 IDE 对 Gradle Kotlin DSL 脚本（`*.gradle.kts` 文件）的支持。新版本带来了以下变化：

- _显式加载脚本配置_以提高性能。以前，IDE 会在后台自动加载对构建脚本的更改。为提高性能，1.4.0 禁用了构建脚本配置的自动加载。现在，只有显式应用更改时，IDE 才会加载这些更改。

  如果使用低于 6.0 的 Gradle 版本，需要在编辑器中点击 **Load Configuration** 手动加载脚本配置。

  ![加载 *.gradle.kts 配置](gradle-kts-load-config.png)

  使用 Gradle 6.0 或更高版本时，可以点击 **Load Gradle Changes** 或重新导入 Gradle 项目，显式应用更改。
 
  在搭配 Gradle 6.0 或更高版本使用的 IntelliJ IDEA 2020.1 中，我们还添加了 **Load Script Configurations** 操作。它只加载脚本配置的更改，无需更新整个项目，耗时远少于重新导入整个项目。

  ![加载 *.gradle.kts 脚本更改与 Gradle 更改](gradle-kts.png)

  对于新建的脚本，或首次使用新版 Kotlin 插件打开项目时，也应执行 **Load Script Configurations** 操作。
  
  使用 Gradle 6.0 或更高版本时，现在可以一次加载所有脚本。以前需要逐个加载，每次请求都要运行 Gradle 配置阶段，对大型 Gradle 项目而言可能消耗大量资源。
  
  目前，批量加载仅适用于 `build.gradle.kts` 和 `settings.gradle.kts` 文件（欢迎为相关[问题](https://github.com/gradle/gradle/issues/12640)投票）。要为 `init.gradle.kts` 或已应用的[脚本插件](https://docs.gradle.org/current/userguide/plugins.html#sec:script_plugins)启用语法高亮，请沿用原来的方式，将它们添加到独立脚本列表中。IDE 会按需单独加载这些脚本的配置。也可以为它们启用自动重新加载。
    
  ![将 *.gradle.kts 添加到独立脚本列表](gradle-kts-standalone.png)
  
- _改进错误报告_。以前，只能在单独的日志文件中查看 Gradle 守护进程的错误。现在，Gradle 守护进程会直接返回所有错误信息，并显示在 **Build** 工具窗口中，方便排查。

## 标准库 {id=standard-library}

Kotlin 1.4.0 标准库的主要变化如下：

- [通用异常处理 API](#common-exception-processing-api)
- [新增数组和集合函数](#new-functions-for-arrays-and-collections)
- [字符串操作函数](#functions-for-string-manipulations)
- [位运算](#bit-operations)
- [委托属性改进](#delegated-properties-improvements)
- [从 KType 转换为 Java Type](#converting-from-ktype-to-java-type)
- [Kotlin 反射的 ProGuard 配置](#proguard-configurations-for-kotlin-reflection)
- [现有 API 改进](#improving-the-existing-api)
- [标准库构件的 module-info 描述符](#module-info-descriptors-for-stdlib-artifacts)
- [弃用项](#deprecations)
- [移除已弃用的实验性协程](#exclusion-of-the-deprecated-experimental-coroutines)

### 通用异常处理 API {id=common-exception-processing-api}

以下 API 已移至公共库：

* 扩展函数 `Throwable.stackTraceToString()` 返回包含栈跟踪信息的异常详细说明，`Throwable.printStackTrace()` 将该说明打印到标准错误输出。
* 函数 `Throwable.addSuppressed()` 用于指定为了传递当前异常而被抑制的其他异常，属性 `Throwable.suppressedExceptions` 返回所有被抑制异常的列表。
* `@Throws` 注解列出函数编译为平台方法（JVM 或原生平台）时需要检查的异常类型。

### 新增数组和集合函数 {id=new-functions-for-arrays-and-collections}

#### 集合 {id=collections}

在 1.4.0 中，标准库新增了多个用于处理**集合**的实用函数：

* `setOfNotNull()` 将传入实参中的所有非空值组成一个集合。

    ```kotlin
    fun main() {
    //sampleStart
        val set = setOfNotNull(null, 1, 2, 0, null)
        println(set)
    //sampleEnd
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* 序列也支持 `shuffled()`。

    ```kotlin
    fun main() {
    //sampleStart
        val numbers = (0 until 50).asSequence()
        val result = numbers.map { it * 2 }.shuffled().take(5)
        println(result.toList()) //five random even numbers below 100
    //sampleEnd
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* `onEach()` 和 `flatMap()` 新增了相应的 `*Indexed()` 版本。它们对集合元素执行的操作会额外接收元素索引作为参数。

    ```kotlin
    fun main() {
    //sampleStart
        listOf("a", "b", "c", "d").onEachIndexed {
            index, item -> println(index.toString() + ":" + item)
        }
    
       val list = listOf("hello", "kot", "lin", "world")
              val kotlin = list.flatMapIndexed { index, item ->
                  if (index in 1..2) item.toList() else emptyList() 
              }
    //sampleEnd
              println(kotlin)
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* 新增 `*OrNull()` 版本，包括 `randomOrNull()`、`reduceOrNull()` 和 `reduceIndexedOrNull()`。集合为空时，这些函数返回 `null`。

    ```kotlin
    fun main() {
    //sampleStart
         val empty = emptyList<Int>()
         empty.reduceOrNull { a, b -> a + b }
         //empty.reduce { a, b -> a + b } // Exception: Empty collection can't be reduced.
    //sampleEnd
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* `runningFold()`、其同义函数 `scan()` 和 `runningReduce()` 与 `fold()` 和 `reduce()` 类似，会依次对集合元素执行指定操作。区别在于，这些新函数会按顺序返回所有中间结果。

    ```kotlin
    fun main() {
    //sampleStart
        val numbers = mutableListOf(0, 1, 2, 3, 4, 5)
        val runningReduceSum = numbers.runningReduce { sum, item -> sum + item }
        val runningFoldSum = numbers.runningFold(10) { sum, item -> sum + item }
    //sampleEnd
        println(runningReduceSum.toString())
        println(runningFoldSum.toString())
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* `sumOf()` 接受一个选择器函数，对集合中的每个元素应用该函数，并返回结果之和。求和结果可以是 `Int`、`Long`、`Double`、`UInt` 或 `ULong` 类型，在 JVM 上还可以是 `BigInteger` 或 `BigDecimal`。

    ```kotlin
    data class OrderItem(val name: String, val price: Double, val count: Int)
    
    fun main() {
    //sampleStart
        val order = listOf<OrderItem>(
            OrderItem("Cake", price = 10.0, count = 1),
            OrderItem("Coffee", price = 2.5, count = 3),
            OrderItem("Tea", price = 1.5, count = 2))
    
        val total = order.sumOf { it.price * it.count } // Double
        val count = order.sumOf { it.count } // Int
    //sampleEnd
        println("You've ordered $count items that cost $total in total")
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* 为遵循 Kotlin 集合 API 的统一命名约定，`min()` 和 `max()` 分别更名为 `minOrNull()` 和 `maxOrNull()`。函数名中的 `*OrNull` 后缀表示接收者集合为空时返回 `null`。同样，1.4 还为 `minBy()`、`maxBy()`、`minWith()` 和 `maxWith()` 添加了对应的 `*OrNull()` 同义函数。
* 新增的扩展函数 `minOf()` 和 `maxOf()` 会对集合元素应用给定的选择器函数，并分别返回结果中的最小值和最大值。

    ```kotlin
    data class OrderItem(val name: String, val price: Double, val count: Int)
    
    fun main() {
    //sampleStart
        val order = listOf<OrderItem>(
            OrderItem("Cake", price = 10.0, count = 1),
            OrderItem("Coffee", price = 2.5, count = 3),
            OrderItem("Tea", price = 1.5, count = 2))
        val highestPrice = order.maxOf { it.price }
    //sampleEnd
        println("The most expensive item in the order costs $highestPrice")
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

    此外还有接受 `Comparator` 实参的 `minOfWith()` 和 `maxOfWith()`。这四个函数都提供了对应的 `*OrNull()` 版本，在集合为空时返回 `null`。

* `flatMap` 和 `flatMapTo` 新增了重载，允许转换函数的返回类型与接收者的类型不同。具体包括：
    * 在 `Iterable`、`Array` 和 `Map` 上使用返回 `Sequence` 的转换函数
    * 在 `Sequence` 上使用返回 `Iterable` 的转换函数

    ```kotlin
    fun main() {
    //sampleStart
        val list = listOf("kot", "lin")
        val lettersList = list.flatMap { it.asSequence() }
        val lettersSeq = list.asSequence().flatMap { it.toList() }    
    //sampleEnd
        println(lettersList)
        println(lettersSeq.toList())
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* 提供了从可变列表中移除首尾元素的快捷函数 `removeFirst()` 和 `removeLast()`，以及相应的 `*OrNull()` 版本。

#### 数组 {id=arrays}

为了使不同容器类型的操作体验更加一致，我们还为**数组**添加了以下函数：

* `shuffle()` 随机打乱数组元素的顺序。
* `onEach()` 对每个数组元素执行指定操作，并返回数组本身。
* `associateWith()` 和 `associateWithTo()` 以数组元素为键构建映射。
* `reverse()` 可以反转数组指定区间内的元素顺序。
* `sortDescending()` 可以按降序排列数组指定区间内的元素。
* 公共库现在也提供了对数组指定区间进行排序的 `sort()` 和 `sortWith()` 函数。

```kotlin
fun main() {
//sampleStart
    var language = ""
    val letters = arrayOf("k", "o", "t", "l", "i", "n")
    val fileExt = letters.onEach { language += it }
       .filterNot { it in "aeuio" }.take(2)
       .joinToString(prefix = ".", separator = "")
    println(language) // "kotlin"
    println(fileExt) // ".kt"

    letters.shuffle()
    letters.reverse(0, 3)
    letters.sortDescending(2, 5)
    println(letters.contentToString()) // [k, o, t, l, i, n]
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

此外，还新增了在 `CharArray`、`ByteArray` 与 `String` 之间相互转换的函数：
* `ByteArray.decodeToString()` 和 `String.encodeToByteArray()`
* `CharArray.concatToString()` 和 `String.toCharArray()`

```kotlin
fun main() {
//sampleStart
	val str = "kotlin"
    val array = str.toCharArray()
    println(array.concatToString())
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

#### ArrayDeque

我们还新增了双端队列实现 `ArrayDeque` 类。双端队列允许在队首和队尾添加或移除元素，这些操作的摊销时间复杂度为常数。需要队列或栈时，可以优先考虑双端队列。

```kotlin
fun main() {
    val deque = ArrayDeque(listOf(1, 2, 3))

    deque.addFirst(0)
    deque.addLast(4)
    println(deque) // [0, 1, 2, 3, 4]

    println(deque.first()) // 0
    println(deque.last()) // 4

    deque.removeFirst()
    deque.removeLast()
    println(deque) // [1, 2, 3]
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

`ArrayDeque` 的底层使用可调整大小的数组。它将元素存储在由 `Array` 实现的环形缓冲区中，仅在数组已满时扩容。

### 字符串操作函数 {id=functions-for-string-manipulations}

1.4.0 的标准库对字符串操作 API 做了多项改进：

* `StringBuilder` 新增了实用的扩展函数，包括 `set()`、`setRange()`、`deleteAt()`、`deleteRange()` 和 `appendRange()` 等。

    ```kotlin
        fun main() {
        //sampleStart
            val sb = StringBuilder("Bye Kotlin 1.3.72")
            sb.deleteRange(0, 3)
            sb.insertRange(0, "Hello", 0 ,5)
            sb.set(15, '4')
            sb.setRange(17, 19, "0")
            print(sb.toString())
        //sampleEnd
        }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

* 公共库现在提供了 `StringBuilder` 的部分已有函数，包括 `append()`、`insert()`、`substring()` 和 `setLength()` 等。
* 公共库新增了 `Appendable.appendLine()` 和 `StringBuilder.appendLine()` 函数，用于取代这两个类型原来仅在 JVM 上提供的 `appendln()` 函数。

    ```kotlin
    fun main() {
    //sampleStart
        println(buildString {
            appendLine("Hello,")
            appendLine("world")
        })
    //sampleEnd
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

### 位运算 {id=bit-operations}

新增以下位运算函数：
* `countOneBits()` 
* `countLeadingZeroBits()`
* `countTrailingZeroBits()`
* `takeHighestOneBit()`
* `takeLowestOneBit()` 
* `rotateLeft()` 和 `rotateRight()`（实验性）

```kotlin
fun main() {
//sampleStart
    val number = "1010000".toInt(radix = 2)
    println(number.countOneBits())
    println(number.countTrailingZeroBits())
    println(number.takeHighestOneBit().toString(2))
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

### 委托属性改进 {id=delegated-properties-improvements}

1.4.0 新增了以下特性，让 Kotlin 委托属性更易用：
- 现在可以将属性委托给另一个属性。
- 新接口 `PropertyDelegateProvider` 允许通过一条声明创建委托提供者。
- `ReadWriteProperty` 现在继承自 `ReadOnlyProperty`，因此两者都可以用于只读属性。

除了新增 API，我们还通过一些优化减小了生成的字节码体积。[这篇博客文章](https://blog.jetbrains.com/kotlin/2019/12/what-to-expect-in-kotlin-1-4-and-beyond/#delegated-properties)介绍了这些优化。

[详细了解委托属性](delegated-properties.md)。

### 从 KType 转换为 Java Type {id=converting-from-ktype-to-java-type}

标准库新增了扩展属性 `KType.javaType`（目前处于实验阶段），可以根据 Kotlin 类型获取 `java.lang.reflect.Type`，无需引入完整的 `kotlin-reflect` 依赖项。

```kotlin
import kotlin.reflect.javaType
import kotlin.reflect.typeOf

@OptIn(ExperimentalStdlibApi::class)
inline fun <reified T> accessReifiedTypeArg() {
   val kType = typeOf<T>()
   println("Kotlin type: $kType")
   println("Java type: ${kType.javaType}")
}

@OptIn(ExperimentalStdlibApi::class)
fun main() {
   accessReifiedTypeArg<String>()
   // Kotlin type: kotlin.String
   // Java type: class java.lang.String
  
   accessReifiedTypeArg<List<String>>()
   // Kotlin type: kotlin.collections.List<kotlin.String>
   // Java type: java.util.List<java.lang.String>
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

### Kotlin 反射的 ProGuard 配置 {id=proguard-configurations-for-kotlin-reflection}

从 1.4.0 开始，`kotlin-reflect.jar` 内置了 Kotlin 反射所需的 ProGuard 和 R8 配置。大多数使用 R8 或 ProGuard 的 Android 项目无需额外配置就能使用 `kotlin-reflect`。你不再需要复制针对 `kotlin-reflect` 内部实现的 ProGuard 规则，但仍需显式列出要通过反射访问的所有 API。

### 现有 API 改进 {id=improving-the-existing-api}

* 一些函数现在可以在接收者为 `null` 时使用，例如：
    * 字符串的 `toBoolean()`
    * 数组的 `contentEquals()`、`contentHashCode()` 和 `contentToString()`

* `Double` 和 `Float` 的 `NaN`、`NEGATIVE_INFINITY` 和 `POSITIVE_INFINITY` 现已声明为 `const`，可以用作注解实参。

* `Double` 和 `Float` 新增了常量 `SIZE_BITS` 和 `SIZE_BYTES`，分别表示该类型实例的二进制表示所占的位数和字节数。

* 顶层函数 `maxOf()` 和 `minOf()` 现在可以接受可变数量的实参（`vararg`）。

### 标准库构件的 module-info 描述符 {id=module-info-descriptors-for-stdlib-artifacts}

Kotlin 1.4.0 为默认的标准库构件添加了 `module-info.java` 模块信息，以便搭配 [jlink 工具](https://docs.oracle.com/en/java/javase/11/tools/jlink.html)使用。该工具可以生成自定义的 Java 运行时镜像，仅包含应用所需的平台模块。以前也可以将 jlink 与 Kotlin 标准库构件一起使用，但必须使用带有 `modular` 分类标识的独立构件，配置过程也较繁琐。
在 Android 上，请确保使用 Android Gradle 插件 3.2 或更高版本，以正确处理包含模块信息的 JAR 文件。

### 弃用项 {id=deprecations}

#### Double 和 Float 的 toShort() 和 toByte() {id=toshort-and-tobyte-of-double-and-float}

由于目标类型的取值范围较窄、存储空间较小，`Double` 和 `Float` 的 `toShort()` 和 `toByte()` 函数可能产生意外结果，因此已弃用。

要将浮点数转换为 `Byte` 或 `Short`，请分两步进行：先转换为 `Int`，再转换为目标类型。

#### 浮点数数组的 contains()、indexOf() 和 lastIndexOf() {id=contains-indexof-and-lastindexof-on-floating-point-arrays}

`FloatArray` 和 `DoubleArray` 的扩展函数 `contains()`、`indexOf()` 和 `lastIndexOf()` 已弃用。它们使用 [IEEE 754](https://en.wikipedia.org/wiki/IEEE_754) 标准的相等性规则，在某些边界情况下与全序关系定义的相等性不一致。详情请参阅[此问题](https://youtrack.jetbrains.com/issue/KT-28753)。

#### 集合的 min() 和 max() 函数 {id=min-and-max-collection-functions}

集合函数 `min()` 和 `max()` 已弃用，请改用 `minOrNull()` 和 `maxOrNull()`。新名称更准确地反映了集合为空时返回 `null` 的行为。详情请参阅[此问题](https://youtrack.jetbrains.com/issue/KT-38854)。

### 移除已弃用的实验性协程 {id=exclusion-of-the-deprecated-experimental-coroutines}
 
在 1.3.0 中，`kotlin.coroutines.experimental` API 已弃用，由 `kotlin.coroutines` 取代。1.4.0 从标准库中移除了 `kotlin.coroutines.experimental`，完成了弃用流程。对于在 JVM 上仍使用旧 API 的用户，我们提供了包含全部实验性协程 API 的兼容构件 `kotlin-coroutines-experimental-compat.jar`。该构件已发布到 Maven，也与标准库一起包含在 Kotlin 发行包中。

## JSON 序列化进入稳定阶段 {id=stable-json-serialization}

随着 Kotlin 1.4.0 的发布，我们也推出了 [kotlinx.serialization](https://github.com/Kotlin/kotlinx.serialization) 首个稳定版的候选版本 1.0.0-RC。`kotlinx-serialization-core`（原名为 `kotlinx-serialization-runtime`）中的 JSON 序列化 API 现已稳定。其他序列化格式的库及核心库的部分高级功能仍处于实验阶段。

我们对 JSON 序列化 API 做了大幅调整，使其更一致、更易用。今后，该 API 将在保持向后兼容的前提下继续演进。不过，如果使用过早期版本，迁移到 1.0.0-RC 时仍需改写部分代码。为此，我们提供了 **[Kotlin 序列化指南](serialization.md)**。这是 `kotlinx.serialization` 的完整文档，介绍了主要特性的使用方法，并帮助你解决可能遇到的问题。

> **注意**：`kotlinx-serialization` 1.0.0-RC 仅适用于 Kotlin 1.4 编译器，与更早的编译器版本不兼容。
>
{style="note"}

## 脚本与 REPL {id=scripting-and-repl}

在 1.4.0 中，Kotlin 脚本支持获得了多项功能和性能改进。主要变化包括：

- [新的依赖项解析 API](#new-dependencies-resolution-api)
- [新的 REPL API](#new-repl-api)
- [已编译脚本缓存](#compiled-scripts-cache)
- [构件更名](#artifacts-renaming)

为了帮助你熟悉 Kotlin 脚本，我们准备了一个[示例项目](https://github.com/Kotlin/kotlin-script-examples)，其中包含标准脚本（`*.main.kts`）示例，以及使用 Kotlin 脚本 API 和自定义脚本定义的示例。欢迎试用并通过[问题跟踪系统](https://youtrack.jetbrains.com/issues/KT)反馈。

### 新的依赖项解析 API {id=new-dependencies-resolution-api}

1.4.0 引入了用于解析外部依赖项（如 Maven 构件）的新 API 及其实现。此 API 通过新构件 `kotlin-scripting-dependencies` 和 `kotlin-scripting-dependencies-maven` 发布。`kotlin-script-util` 库原有的依赖项解析功能已弃用。

### 新的 REPL API {id=new-repl-api}

新的实验性 REPL API 已成为 Kotlin 脚本 API 的一部分。已发布的构件中包含该 API 的多种实现，部分实现还提供代码补全等高级功能。我们已在 [Kotlin Jupyter 内核](https://blog.jetbrains.com/kotlin/2020/05/kotlin-kernel-for-jupyter-notebook-v0-8/)中使用该 API，现在你也可以在自己的自定义 shell 和 REPL 中试用它。

### 已编译脚本缓存 {id=compiled-scripts-cache}

Kotlin 脚本 API 现在支持实现已编译脚本的缓存，可显著加快未修改脚本的后续执行速度。默认的高级脚本实现 `kotlin-main-kts` 已内置缓存。

### 构件更名 {id=artifacts-renaming}

为避免构件名称引起混淆，我们将 `kotlin-scripting-jsr223-embeddable` 和 `kotlin-scripting-jvm-host-embeddable` 分别更名为 `kotlin-scripting-jsr223` 和 `kotlin-scripting-jvm-host`。这些构件依赖 `kotlin-compiler-embeddable`，后者会重定位捆绑的第三方库以避免冲突。更名后，脚本构件默认使用通常更安全的 `kotlin-compiler-embeddable`。如果需要依赖未重定位版本 `kotlin-compiler` 的构件，请使用带 `-unshaded` 后缀的版本，例如 `kotlin-scripting-jsr223-unshaded`。此次更名仅涉及供用户直接使用的脚本构件，其他构件的名称保持不变。

## 迁移到 Kotlin 1.4.0 {id=migrating-to-kotlin-1-4-0}

Kotlin 插件中的迁移工具可帮助你将项目从旧版 Kotlin 迁移到 1.4.0。

只需将 Kotlin 版本改为 `1.4.0`，然后重新导入 Gradle 或 Maven 项目。IDE 随后会询问是否迁移。
 
如果同意，IDE 会执行迁移代码检查，找出在 1.4.0 中不再适用或不再推荐的写法，并给出修改建议。

![执行迁移](run-migration-wn.png){width=300}

各项代码检查有不同的[严重级别](https://www.jetbrains.com/help/idea/configuring-inspection-severities.html)，可以帮助你判断哪些建议应采纳、哪些可以忽略。

![迁移检查](migration-inspection-wn.png)

Kotlin 1.4.0 是一个功能版本，可能引入不兼容的语言变更。详细列表请参阅 **[Kotlin 1.4 兼容性指南](compatibility-guide-14.md)**。
