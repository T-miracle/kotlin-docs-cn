[//]: # (title: 未使用返回值检查器)

未使用返回值检查器用于检测_被忽略的结果_。如果表达式的结果类型为 `Unit`、`Nothing`、`Nothing?` 以外的类型，且结果没有以下任何用途，就视为被忽略：

* 存入变量或属性。
* 作为返回值返回，或作为异常抛出。
* 作为实参传给其他函数。
* 用作普通调用或安全调用的接收者。
* 用于 `if`、`when` 或 `while` 等条件判断。
* 用作 Lambda 表达式的最后一条语句。

对于 `++`、`--` 等自增和自减运算，以及右侧会退出当前函数的布尔短路表达式（例如 `condition || return`），即使结果被忽略，检查器也不会报告。

有些函数返回的结果很重要，调用时却可能无意中丢弃了它。检查器可以帮助你发现这类错误，避免意外行为，也便于定位问题。

在下例中，代码创建了一个字符串，却从未使用它，因此检查器会报告该结果被忽略：

```kotlin
fun formatGreeting(name: String): String {
    if (name.isBlank()) return "Hello, anonymous user!"
    if (!name.contains(' ')) {
        // The checker reports a warning that this result is ignored:
        // "Unused return value of 'plus'."
        "Hello, " + name.replaceFirstChar(Char::titlecase) + "!"
    }
    val [first, last] = name.split(' ')
    return "Hello, $first! Or should I call you Dr. $last?"
}
```

> 关于未使用返回值检查器的更多信息，请参阅相关的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0412-unused-return-value-checker.md)。
>
{style="note"}

## 配置未使用返回值检查器 {id=configure-the-unused-return-value-checker}

你可以选择以下模式之一，控制编译器如何报告被忽略的结果：

* `check`（默认）启用检查器，忽略[已标记函数](#mark-functions-to-check-ignored-results)的结果时会发出警告。
* `full` 启用检查器，将项目中的所有函数都视为[已标记](#mark-functions-to-check-ignored-results)，忽略结果时会发出警告。
* `disable` 停用未使用返回值检查器。

> 函数的标记会传递给依赖你的代码的其他项目。如果这些项目启用了检查器，忽略已标记函数的结果时也会收到警告。
>
{style="note"}

要切换模式，请修改构建配置文件：

<tabs group="build-system">
<tab id="kotlin" title="Gradle">

Gradle DSL 属性 `returnValueCheckerMode` 控制主源码集使用的检查模式。

可以用 `returnValueCheckerModeForTests` 属性单独配置主源码集以外的源码集。例如，在大型项目中引入检查器时，可以先对测试代码停用检查：

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi
import org.jetbrains.kotlin.gradle.dsl.ReturnValueCheckerMode

@OptIn(ExperimentalKotlinGradlePluginApi::class)
kotlin {
    // Uses full mode for main source sets
    returnValueCheckerMode = ReturnValueCheckerMode.Full

    // Disables the checker for non-main source sets
    returnValueCheckerModeForTests = ReturnValueCheckerMode.Disabled
}
```

如果没有设置 `returnValueCheckerModeForTests`，它会沿用 `returnValueCheckerMode` 的值：


</tab>

<tab id="maven" title="Maven">

对于 Maven 项目，请在 `pom.xml` 文件中添加 `-Xreturn-value-checker` 编译器选项：

```xml
<!-- pom.xml -->
<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    ..
    <configuration>
        <args>
            <arg>-Xreturn-value-checker=full</arg>
        </args>
    </configuration>
</plugin>
```

</tab>
</tabs>

## 标记需要检查返回值的函数 {id=mark-functions-to-check-ignored-results}

在默认的 `check` 模式下，检查器只报告已标记函数的结果被忽略的情况。Kotlin 标准库中的大多数函数都带有标记。

> 忽略 Lambda 调用的结果也会触发警告，因为这类调用使用的是标准库中的 `invoke()` 运算符，其返回值不可忽略。
>
{style="note"}

要标记自己的代码，请使用 [`@MustUseReturnValues`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-must-use-return-values/) 注解。根据希望检查器覆盖的范围，可以将它应用于文件或类。

例如，可以标记整个文件：

```kotlin
// Marks all functions and classes in this file so the checker reports unused return values
@file:MustUseReturnValues

package my.project

fun someFunction(): String
```

也可以只标记某个类：

```kotlin
// Marks all functions in this class so the checker reports unused return values
@MustUseReturnValues
class Greeter {
    fun greet(name: String): String = "Hello, $name"
}

fun someFunction(): Int = ...
```

> 在 `full` 模式下，无需在代码中添加 `@MustUseReturnValues` 注解。
>
{style="note"}

## 抑制忽略结果的警告 {id=suppress-reports-for-ignored-results}

可以用 [`@IgnorableReturnValue`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-ignorable-return-value/) 注解标记特定函数，抑制相关警告。该注解适用于调用者经常忽略返回值且这种用法符合预期的函数，例如 `MutableList.add`：

```kotlin
@IgnorableReturnValue
fun <T> MutableList<T>.addAndIgnoreResult(element: T): Boolean {
    return add(element)
}
```

也可以仅在调用处抑制警告，无需为函数本身添加注解。只需用下划线（`_`）语法将结果赋给一个特殊的未命名变量：

```kotlin
// Non-ignorable function
fun computeValue(): Int = 42

fun main() {

    // Reports a warning: result is ignored
    computeValue()

    // Suppresses the warning only at this call site with a special unused variable
    val _ = computeValue()
}
```

### 忽略重写函数的返回值 {id=ignored-results-in-function-overrides}

重写函数会继承基类或接口中原始声明的注解所规定的检查规则。即使原始声明来自 Kotlin 标准库或其他依赖库，这条规则也适用。例如，如果忽略重写后的 `Any.hashCode()` 的返回值，检查器就会发出警告。

如果原函数带有 `@IgnorableReturnValue` 标记，重写后的函数不能[要求调用者使用返回值](#mark-functions-to-check-ignored-results)。
但在标有 `@MustUseReturnValues` 的类或接口中，如果某个重写函数的返回值可以安全地忽略，就可以给它添加 `@IgnorableReturnValue` 标记：

```kotlin
@MustUseReturnValues
interface Greeter {
    fun greet(name: String): String
}

object SilentGreeter : Greeter {
    @IgnorableReturnValue
    override fun greet(name: String): String = ""
}

fun check(g: Greeter) {
    // Reports a warning: unused return value
    g.greet("John")

    // No warning
    SilentGreeter.greet("John")
}
```

## 检查高阶函数中未使用的结果 {id=check-for-unused-results-in-higher-order-functions}

一些高阶函数（例如作用域函数 `let`）会返回 Lambda 表达式的结果。要检查这类高阶函数返回的 Lambda 结果是否被使用，请在函数契约中添加 [`returnsResultOf()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.contracts/-contract-builder/returns-result-of.html)。

> Kotlin 契约是一项实验性功能。声明带有契约的函数时，请添加 `@OptIn(ExperimentalContracts::class)` 注解以选择加入。
>
{style="warning"}

例如：

```kotlin
import kotlin.contracts.ExperimentalContracts
import kotlin.contracts.contract

@OptIn(ExperimentalContracts::class)
inline fun <T, R> T.customLet(block: (T) -> R): R {
    contract {
        returnsResultOf(block)
    }
    return block(this)
}
```

此后，调用带有该契约的函数（例如 `.customLet()`）时，检查器就能检查 Lambda 结果是否被使用：

```kotlin
fun handleNullablePackageName(packageName: String?, builder: StringBuilder) {
    // The checker doesn't report a warning because the return value of append() can be ignored
    packageName?.customLet { builder.append(it) }

    // The checker reports a warning because the returned string is unused
    packageName?.customLet { "kotlin.$it" }
}
```

> 使用 `returnsResultOf()` 契约会生成预发布版二进制文件，Kotlin 2.4.0 及更早版本的编译器无法读取这些文件。
>
{style="warning"}

## 与 Java 注解互操作 {id=interoperability-with-java-annotations}

一些 Java 库通过不同的注解实现了类似机制。未使用返回值检查器将以下注解视为与 `@MustUseReturnValues` 等效：

* [`com.google.errorprone.annotations.CheckReturnValue`](https://errorprone.info/api/latest/com/google/errorprone/annotations/CheckReturnValue.html)
* [`edu.umd.cs.findbugs.annotations.CheckReturnValue`](https://findbugs.sourceforge.net/api/edu/umd/cs/findbugs/annotations/CheckReturnValue.html)
* [`org.jetbrains.annotations.CheckReturnValue`](https://javadoc.io/doc/org.jetbrains/annotations/latest/org/jetbrains/annotations/CheckReturnValue.html)
* [`org.springframework.lang.CheckReturnValue`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/lang/CheckReturnValue.html)
* [`org.jooq.CheckReturnValue`](https://www.jooq.org/javadoc/latest/org.jooq/org/jooq/CheckReturnValue.html)

检查器还将 [`com.google.errorprone.annotations.CanIgnoreReturnValue`](https://errorprone.info/api/latest/com/google/errorprone/annotations/CanIgnoreReturnValue.html) 视为与 `@IgnorableReturnValue` 等效。
