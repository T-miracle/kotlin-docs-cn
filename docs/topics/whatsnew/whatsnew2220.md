[//]: # (title: Kotlin 2.2.20 新特性)

<web-summary>阅读 Kotlin 2.2.20 版本说明，了解新的语言特性、Kotlin 多平台、JVM、Native、JS 和 Wasm 更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2025 年 9 月 10 日](releases.md#release-history)_

<tldr>
    <p>有关错误修复版本 2.2.21 的详情，请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.2.21">更新日志</a>。</p>
</tldr>

Kotlin 2.2.20 已发布，为 Web 开发带来重要变更。[Kotlin/Wasm 已进入 Beta 阶段](#kotlin-wasm)，
改进了[与 JavaScript 互操作时的异常处理](#improved-exception-handling-in-kotlin-wasm-and-javascript-interop)、
[npm 依赖项管理](#separated-npm-dependencies)和[内置的浏览器调试支持](#support-for-debugging-in-browsers-without-configuration)，
并为 [`js` 和 `wasmJs` 目标新增了共享源码集](#shared-source-set-for-js-and-wasmjs-targets)。

其他主要亮点包括：

* **Kotlin 多平台**：[Swift 导出默认可用](#swift-export-available-by-default)，[Kotlin 库的跨平台编译进入稳定阶段](#stable-cross-platform-compilation-for-kotlin-libraries)，并引入[声明公共依赖项的新方式](#new-approach-for-declaring-common-dependencies)。
* **语言**：[改进向带有挂起函数类型的重载传递 lambda 表达式时的重载解析](#improved-overload-resolution-for-lambdas-with-suspend-function-types)。
* **Kotlin/Native**：[支持 Xcode 26 和栈保护值，减小发布版二进制文件的体积](#kotlin-native)。
* **Kotlin/JS**：[将 `Long` 值编译为 JavaScript 的 `BigInt`](#usage-of-the-bigint-type-to-represent-kotlin-s-long-type)。

> 面向 Web 的 Compose 多平台进入 Beta 阶段。更多信息见[博客文章](https://blog.jetbrains.com/kotlin/2025/09/compose-multiplatform-1-9-0-compose-for-web-beta/)。
>
{style="note"}

你也可以观看以下视频，快速了解本次更新：

<video src="https://www.youtube.com/v/QWpp5-LlTqA" title="Kotlin 2.2.21 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

最新版 IntelliJ IDEA 和 Android Studio 已内置支持 Kotlin 2.2.20 的 Kotlin 插件。
要更新到这一版本，只需将构建脚本中的 Kotlin 版本改为 2.2.20。

详情请参阅[更新到新版本](releases.md#update-to-a-new-kotlin-version)。

## 语言 {id=language}

在 Kotlin 2.2.20 中，你可以试用计划在 Kotlin 2.3.0 中推出的语言特性，包括
[改进向带有 `suspend` 函数类型的重载传递 lambda 表达式时的重载解析](#improved-overload-resolution-for-lambdas-with-suspend-function-types)
和[支持在显式声明返回类型的表达式体中使用 `return` 语句](#support-for-return-statements-in-expression-bodies-with-explicit-return-types)。此版本还
改进了 [`when` 表达式的穷尽性检查](#data-flow-based-exhaustiveness-checks-for-when-expressions)、
[对具化 `Throwable` 类型的捕获](#support-for-reified-types-in-catch-clauses)和 [Kotlin 契约](#improved-kotlin-contracts)。

### 改进涉及 `suspend` 函数类型的 lambda 表达式重载解析 {id=improved-overload-resolution-for-lambdas-with-suspend-function-types}

以前，如果函数分别针对普通函数类型和 `suspend` 函数类型定义了重载，传入 lambda 表达式时会出现歧义，
导致编译错误。显式类型转换可以绕过这一错误，但编译器又会错误地
发出 `No cast needed` 警告：

```kotlin
// Defines two overloads
fun transform(block: () -> Int) {}
fun transform(block: suspend () -> Int) {}

fun test() {
    // Fails with overload resolution ambiguity
    transform({ 42 })

    // Uses an explicit cast, but the compiler incorrectly reports 
    // a "No cast needed" warning
    transform({ 42 } as () -> Int)
}
```

现在，如果同时定义了接受普通函数类型和 `suspend` 函数类型的重载，未进行类型转换的 lambda 表达式会解析到
普通函数类型的重载。使用 `suspend` 关键字可以显式选择挂起函数类型的重载：

```kotlin
// Resolves to transform(() -> Int)
transform({ 42 })

// Resolves to transform(suspend () -> Int)
transform(suspend { 42 })
```

此行为将在 Kotlin 2.3.0 中默认启用。要立即试用，请通过
以下编译器选项将语言版本设为 `2.3`：

```kotlin
-language-version 2.3
```

或在 `build.gradle(.kts)` 文件中配置：

```kotlin
kotlin {
    compilerOptions {
        languageVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_2_3)
    }
}
```

欢迎通过我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-23610) 提供反馈。

### 支持在显式声明返回类型的表达式体中使用 `return` 语句 {id=support-for-return-statements-in-expression-bodies-with-explicit-return-types}

以前，在表达式体中使用 `return` 会导致编译错误，因为函数的返回类型
可能因此被推断为 `Nothing`。

```kotlin
fun example() = return 42
// Error: Returns are prohibited for functions with an expression body
```

现在，只要显式指定返回类型，就可以在表达式体中使用 `return`：

```kotlin
// Specifies the return type explicitly
fun getDisplayNameOrDefault(userId: String?): String = getDisplayName(userId ?: return "default")

// Fails because it doesn't specify the return type explicitly
fun getDisplayNameOrDefault(userId: String?) = getDisplayName(userId ?: return "default")
```

类似地，在使用表达式体的函数中，lambda 表达式和嵌套表达式内的 `return` 语句此前会意外通过编译。
现在，只要显式指定返回类型，Kotlin 就支持这些用法。未显式指定
返回类型的用法将在 Kotlin 2.3.0 中弃用：

```kotlin
// Return type isn't explicitly specified, and the return statement is inside a lambda
// which will be deprecated
fun returnInsideLambda() = run { return 42 }

// Return type isn't explicitly specified, and the return statement is inside the initializer
// of a local variable, which will be deprecated
fun returnInsideIf() = when {
    else -> {
        val result = if (someCondition()) return "" else "value"
        result
    }
}
```

此行为将在 Kotlin 2.3.0 中默认启用。要立即试用，请使用
以下编译器选项将语言版本设为 `2.3`：

```kotlin
-language-version 2.3
```

或在 `build.gradle(.kts)` 文件中配置：

```kotlin
kotlin {
    compilerOptions {
        languageVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_2_3)
    }
}
```

欢迎通过我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-76926) 提供反馈。

### 基于数据流的 `when` 表达式穷尽性检查 {id=data-flow-based-exhaustiveness-checks-for-when-expressions}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.2.20 为 `when` 表达式引入了**基于数据流**的穷尽性检查。
此前，编译器的检查仅限于 `when` 表达式本身，
因此你经常不得不添加多余的 `else` 分支。
现在，编译器还会跟踪先前的条件检查和提前返回，
因而可以移除多余的 `else` 分支。

例如，编译器现在知道 `if` 条件满足时函数就会返回，
所以 `when` 表达式只需处理其余情况：

```kotlin
enum class UserRole { ADMIN, MEMBER, GUEST }

fun getPermissionLevel(role: UserRole): Int {
    // Covers the Admin case outside of the when expression
    if (role == UserRole.ADMIN) return 99

    return when (role) {
        UserRole.MEMBER -> 10
        UserRole.GUEST -> 1
        // You no longer have to include this else branch 
        // else -> throw IllegalStateException()
    }
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。
要启用此功能，请在 `build.gradle(.kts)` 文件中添加以下编译器选项：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xdata-flow-based-exhaustiveness")
    }
}
```

### 在 `catch` 子句中支持具化类型 {id=support-for-reified-types-in-catch-clauses}
<primary-label ref="experimental-opt-in"/>

在 Kotlin 2.2.20 中，编译器允许在 `inline` 函数的 `catch` 子句中使用[具化类型形参](inline-functions.md#reified-type-parameters)。

例如：

```kotlin
inline fun <reified ExceptionType : Throwable> handleException(block: () -> Unit) {
    try {
        block()
        // This is now allowed after the change
    } catch (e: ExceptionType) {
        println("Caught specific exception: ${e::class.simpleName}")
    }
}

fun main() {
    // Tries to perform an action that might throw an IOException
    handleException<java.io.IOException> {
        throw java.io.IOException("File not found")
    }
    // Caught specific exception: IOException
}
```

此前，尝试在 `inline` 函数中捕获具化的 `Throwable` 类型会导致错误。

此行为将在 Kotlin 2.4.0 中默认启用。
要立即使用，请在 `build.gradle(.kts)` 文件中添加以下编译器选项：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xallow-reified-type-in-catch")
    }
}
```

Kotlin 团队感谢外部贡献者 [Iven Krall](https://github.com/kralliv) 做出的贡献。

### 改进 Kotlin 契约 {id=improved-kotlin-contracts}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.2.20 对 [Kotlin 契约](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.contracts/contract.html)进行了多项改进，包括：

* [在契约的类型断言中支持泛型](#support-for-generics-in-contract-type-assertions)。
* [支持在属性访问器和特定运算符函数中使用契约](#support-for-contracts-inside-property-accessors-and-specific-operator-functions)。
* [在契约中支持 `returnsNotNull()` 函数](#support-for-the-returnsnotnull-function-in-contracts)，用于保证在满足条件时返回非空值。
* [新增 `holdsIn` 关键字](#new-holdsin-keyword)，允许在传入的 lambda 表达式中假定某些条件成立。

这些改进处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，仍需
在声明契约时使用 `@OptIn(ExperimentalContracts::class)` 注解。使用 `holdsIn` 关键字和 `returnsNotNull()`
函数还需添加 `@OptIn(ExperimentalExtendedContracts::class)` 注解。

要使用这些改进，还需添加以下各节中介绍的编译器选项。

欢迎通过[问题跟踪器](https://kotl.in/issue)提供反馈。

#### 在契约的类型断言中支持泛型 {id=support-for-generics-in-contract-type-assertions}

现在，你可以编写对泛型类型执行类型断言的契约：

```kotlin
import kotlin.contracts.*

sealed class Failure {
    class HttpError(val code: Int) : Failure()
    // Insert other failure types here
}

sealed class Result<out T, out F : Failure> {
    class Success<T>(val data: T) : Result<T, Nothing>()
    class Failed<F : Failure>(val failure: F) : Result<Nothing, F>()
}

@OptIn(ExperimentalContracts::class)
// Uses a contract to assert a generic type
fun <T, F : Failure> Result<T, F>.isHttpError(): Boolean {
    contract {
        returns(true) implies (this@isHttpError is Result.Failed<Failure.HttpError>)
    }
    return this is Result.Failed && this.failure is Failure.HttpError
}
```

在此示例中，契约对 `Result` 对象执行类型断言，使编译器能安全地将其[智能转换](typecasts.md#smart-casts)
为断言指定的泛型类型。

此特性处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请将以下编译器选项
添加到 `build.gradle(.kts)` 文件：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xallow-contracts-on-more-functions")
    }
}
```

#### 支持在属性访问器和特定运算符函数中使用契约 {id=support-for-contracts-inside-property-accessors-and-specific-operator-functions}

现在可以在属性访问器和特定运算符函数中定义契约。
这样，契约可以用于更多类型的声明，使用起来也更灵活。

例如，你可以在 getter 内使用契约，让编译器对接收者对象执行智能转换：

```kotlin
import kotlin.contracts.*

val Any.isHelloString: Boolean
    get() {
        @OptIn(ExperimentalContracts::class)
        // Enables smart casting the receiver to String when the getter returns true
        contract { returns(true) implies (this@isHelloString is String) }
        return "hello" == this
    }

fun printIfHelloString(x: Any) {
    if (x.isHelloString) {
        // Prints the length after the smart cast of the receiver to String
        println(x.length)
        // 5
    }
}
```

此外，还可以在以下运算符函数中使用契约：

* `invoke`
* `contains`
* `rangeTo`、`rangeUntil`
* `componentN`
* `iterator`
* `unaryPlus`、`unaryMinus`、`not`
* `inc`、`dec`

以下示例在运算符函数中使用契约，确保变量在 lambda 表达式内完成初始化：

```kotlin
import kotlin.contracts.*

class Runner {
    @OptIn(ExperimentalContracts::class)
    // Enables initialization of variables assigned inside the lambda
    operator fun invoke(block: () -> Unit) {
        contract {
            callsInPlace(block, InvocationKind.EXACTLY_ONCE)
        }
        block()
    }
}

fun testOperator(runner: Runner) {
    val number: Int
    runner {
        number = 1
    }
    // Prints the value after definite initialization guaranteed by the contract
    println(number)
    // 1
}
```

此特性处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请将以下编译器选项
添加到 `build.gradle(.kts)` 文件：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xallow-contracts-on-more-functions")
    }
}
```

#### 在契约中支持 `returnsNotNull()` 函数 {id=support-for-the-returnsnotnull-function-in-contracts}

Kotlin 2.2.20 为契约引入了 [`returnsNotNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.contracts/-contract-builder/returns-not-null.html) 函数。
你可以用它保证在满足特定条件时，函数返回非空值。
这样就可以用一个简洁的函数代替分别处理可空和非空值的重载，简化代码：

```kotlin
import kotlin.contracts.*

@OptIn(ExperimentalContracts::class, ExperimentalExtendedContracts::class)
fun decode(encoded: String?): String? {
    contract {
        // Guarantees a non-null return value when the input is non-null
        (encoded != null) implies (returnsNotNull())
    }
    if (encoded == null) return null
    return java.net.URLDecoder.decode(encoded, "UTF-8")
}

fun useDecodedValue(s: String?) {
    // Uses a safe call since the return value may be null
    decode(s)?.length
    if (s != null) {
        // Treats the return value as non-null after the smart cast
        decode(s).length
    }
}
```

在此示例中，`decode()` 函数的契约让编译器能够在输入非空时对返回值执行智能转换，
无须额外检查空值或编写多个重载。

此特性处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请将以下编译器选项
添加到 `build.gradle(.kts)` 文件：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xallow-condition-implies-returns-contracts")
    }
}
```

#### 新增 `holdsIn` 关键字 {id=new-holdsin-keyword}

Kotlin 2.2.20 为契约引入了新的 [`holdsIn`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.contracts/-contract-builder/holds-in.html) 关键字。
使用它可以让编译器在特定 lambda 表达式中假定某个布尔条件为 `true`。借助这种契约，
你可以构建支持条件智能转换的 DSL。

例如：

```kotlin
import kotlin.contracts.*

@OptIn(ExperimentalContracts::class, ExperimentalExtendedContracts::class)
fun <T> T.alsoIf(condition: Boolean, block: (T) -> Unit): T {
    contract {
        // Declares that the lambda runs at most once
        callsInPlace(block, InvocationKind.AT_MOST_ONCE)
        // Declares that the condition is assumed to be true inside the lambda
        condition holdsIn block
    }
    if (condition) block(this)
    return this
}

fun useApplyIf(input: Any) {
    val result = listOf(1, 2, 3)
        .first()
        .alsoIf(input is Int) {
            // The input parameter is smart cast to Int inside the lambda
            // Prints the sum of input and first list element
            println(input + it)
            // 2
        }
        .toString()
}
```

此特性处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请将以下编译器选项
添加到 `build.gradle(.kts)` 文件：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xallow-holdsin-contract")
    }
}
```

## Kotlin/JVM 支持使用 `invokedynamic` 编译 `when` 表达式 {id=kotlinjvm-support-invokedynamic-with-when-expressions}
<primary-label ref="experimental-opt-in"/> 

在 Kotlin 2.2.20 中，可以使用 `invokedynamic` 编译 `when` 表达式。此前，包含多个类型检查的 `when`
表达式会编译成字节码中一长串 `instanceof` 检查。

现在，只要满足以下条件，就可以使用 `invokedynamic` 为 `when` 表达式生成更紧凑的字节码，
与 Java `switch` 语句生成的字节码类似：

* 除 `else` 外，所有条件都是 `is` 或 `null` 检查。
* 表达式不包含[守卫条件（`if`）](control-flow.md#guard-conditions-in-when-expressions)。
* 条件不涉及无法直接执行类型检查的类型，例如 Kotlin 可变集合（`MutableList`）或函数类型（`kotlin.Function1`、`kotlin.Function2` 等）。
* 除 `else` 外，至少有两个条件。
* 所有分支检查的都是 `when` 表达式的同一主体。

例如：

```kotlin
open class Example

class A : Example()
class B : Example()
class C : Example()

fun test(e: Example) = when (e) {
    // Uses invokedynamic with SwitchBootstraps.typeSwitch
    is A -> 1
    is B -> 2
    is C -> 3
    else -> 0
}
```

启用新功能后，此示例的 `when` 表达式将编译为一次 `invokedynamic` 类型分派，
无须执行多次 `instanceof` 检查。

要启用此功能，请将 Kotlin 代码的 JVM 编译目标设为 21 或更高版本，并添加以下编译器选项：

```bash
-Xwhen-expressions=indy
```

或将其添加到 `build.gradle(.kts)` 文件的 `compilerOptions {}` 块中：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xwhen-expressions=indy")
    }
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。欢迎通过我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-65688) 提供反馈。

## Kotlin 多平台 {id=kotlin-multiplatform}

Kotlin 2.2.20 为 Kotlin 多平台带来了重要变更。Swift 导出默认可用，
新增了共享源码集，还可以试用管理公共依赖项的新方式。

### Swift 导出默认可用 {id=swift-export-available-by-default}
<primary-label ref="experimental-general"/> 

Kotlin 2.2.20 提供了对 Swift 导出的实验性支持。你可以直接导出 Kotlin 源码，
按照 Swift 的惯用方式从 Swift 调用 Kotlin 代码，无须使用 Objective-C 头文件。

这有助于显著改善面向 Apple 目标的多平台开发体验。例如，如果你的 Kotlin 模块
包含顶层函数，借助 Swift 导出就可以按模块清晰地导入这些函数，避免 Objective-C 中令人困惑的下划线
和经过改编的名称。

主要特性包括：

* **多模块支持**。每个 Kotlin 模块都导出为单独的 Swift 模块，简化了函数调用。
* **包支持**。导出时显式保留 Kotlin 包，避免生成的 Swift 代码中出现命名冲突。
* **类型别名**。Kotlin 类型别名会导出并保留在 Swift 中，提高了可读性。
* **增强原始类型的可空性支持**。使用 Objective-C 互操作时，为保留可空性，必须将
  `Int?` 等类型装箱为 `KotlinInt` 等包装类。Swift 导出可以直接转换可空性信息。
* **重载**。在 Swift 中调用 Kotlin 的重载函数时不会产生歧义。
* **扁平化包结构**。可以将 Kotlin 包转换为 Swift 枚举，从生成的 Swift 代码中移除包前缀。
* **自定义模块名**。可以在 Kotlin 项目的 Gradle 配置中自定义生成的 Swift 模块名称。

#### 如何启用 Swift 导出 {id=how-to-enable-swift-export}

此功能处于[实验阶段](components-stability.md#stability-levels-explained)，目前仅适用于通过[直接集成](https://kotlinlang.org/docs/multiplatform/multiplatform-direct-integration.html)
将 iOS 框架接入 Xcode 项目的工程。这是在 IntelliJ IDEA 中使用 Kotlin 多平台插件
或通过 [Web 向导](https://kmp.jetbrains.com/)创建多平台项目时的标准配置。

要试用 Swift 导出，请配置 Xcode 项目：

1. 在 Xcode 中打开项目设置。
2. 在 **Build Phases** 选项卡中，找到包含 `embedAndSignAppleFrameworkForXcode` 任务的 **Run Script** 阶段。
3. 调整脚本，在运行脚本阶段改用 `embedSwiftExportForXcode` 任务：

   ```bash
   ./gradlew :<Shared module name>:embedSwiftExportForXcode
   ```

   ![添加 Swift 导出脚本](xcode-swift-export-run-script-phase.png){width=700}

4. 构建项目。Swift 模块会生成在构建输出目录中。

此功能默认可用。如果你已在先前版本中启用该功能，现在可以从
`gradle.properties` 文件中移除 `kotlin.experimental.swift-export.enabled`。

> 为节省时间，可以克隆我们已配置好 Swift 导出的[公开示例项目](https://github.com/Kotlin/swift-export-sample)。
>
{style="tip"}

有关 Swift 导出的更多信息，请参阅[文档](native-swift-export.md)。

#### 提供反馈 {id=leave-feedback}

我们计划在未来的 Kotlin 版本中扩展 Swift 导出支持，并逐步将其提升到稳定阶段。在
Kotlin 2.2.20 之后，我们会重点改善 Kotlin 和 Swift 的互操作性，尤其是协程和流方面。

支持 Swift 导出是 Kotlin 多平台的一项重要变更，欢迎提供反馈：

* 通过 Kotlin Slack 直接联系开发团队。请先[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)，然后加入 [#swift-export](https://kotlinlang.slack.com/archives/C073GUW6WN9) 频道。
* 在 [YouTrack](https://kotl.in/issue) 中报告使用 Swift 导出时遇到的问题。

### 为 `js` 和 `wasmJs` 目标提供共享源码集 {id=shared-source-set-for-js-and-wasmjs-targets}

此前，Kotlin 多平台默认不为 JavaScript（`js`）和 WebAssembly（`wasmJs`）这两个 Web 目标提供共享源码集。
要在 `js` 和 `wasmJs` 之间共享代码，必须手动配置自定义源码集，或者分别为
`js` 和 `wasmJs` 编写两份代码。例如：

```kotlin
// commonMain
expect suspend fun readCopiedText(): String

// jsMain
external interface Navigator { val clipboard: Clipboard }
// Different interop in JS and Wasm
external interface Clipboard { fun readText(): Promise<String> }
external val navigator: Navigator

suspend fun readCopiedText(): String {
    // Different interop in JS and Wasm
    return navigator.clipboard.readText().await()
}

// wasmJsMain
external interface Navigator { val clipboard: Clipboard }
external interface Clipboard { fun readText(): Promise<JsString> }
external val navigator: Navigator

suspend fun readCopiedText(): String {
    return navigator.clipboard.readText().await().toString()
}
```

从此版本开始，Kotlin Gradle 插件会为 Web 添加新的共享源码集（包括 `webMain` 和 `webTest`），
前提是你使用[默认层次结构模板](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html#default-hierarchy-template)。

这样，`web` 源码集就成了 `js` 和 `wasmJs` 源码集的共同父源码集。更新后的源码集
层次结构如下：

![使用包含 web 的默认层次结构模板的示例](default-hierarchy-example-with-web.svg)

新的源码集允许你为 `js` 和 `wasmJs` 目标编写同一份代码。
将共享代码放到 `webMain` 中，它就会自动适用于两个目标：

```kotlin
// commonMain
expect suspend fun readCopiedText(): String

// webMain
@OptIn(ExperimentalWasmJsInterop::class)
private suspend fun <R : JsAny?> Promise<R>.await(): R = suspendCancellableCoroutine { continuation ->
    this.then(
        onFulfilled = { continuation.resumeWith(Result.success(it)); null },
        onRejected = { continuation.resumeWithException(it.asJsException()); null }
    )
}

external interface Navigator { val clipboard: Clipboard }
external interface Clipboard { fun readText(): Promise<JsString> }
external val navigator: Navigator

actual suspend fun readCopiedText(): String {
    return navigator.clipboard.readText().await().toString()
}
```

此更新简化了 `js` 和 `wasmJs` 目标之间的代码共享。以下两种场景尤其适用：

* 如果你是库作者，希望同时支持 `js` 和 `wasmJs` 目标，又不想重复编写代码。
* 如果你正在开发面向 Web 的 Compose 多平台应用，并为 `js` 和 `wasmJs` 目标启用交叉编译，
  以兼容更多浏览器。借助这种回退模式，创建的网站可以直接在各种浏览器中使用，
  现代浏览器使用 `wasmJs`，旧版浏览器使用 `js`。

要试用此功能，请在 `build.gradle(.kts)` 文件的 `kotlin {}` 块中使用[默认层次结构模板](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html#default-hierarchy-template)：

```kotlin
kotlin {
    js()
    wasmJs()

    // Enables the default source set hierarchy, including webMain and webTest
    applyDefaultHierarchyTemplate()
}
```

如果项目中有自定义的共享源码集，或使用 `js("web")` 重命名了目标，请在启用默认层次结构前
仔细考虑可能的冲突。要解决冲突，可以重命名发生冲突的源码集或目标，
或者停用默认层次结构。

### Kotlin 库的跨平台编译进入稳定阶段 {id=stable-cross-platform-compilation-for-kotlin-libraries}

Kotlin 2.2.20 完成了[路线图上的一项重要任务](https://youtrack.jetbrains.com/issue/KT-71290)，将
Kotlin 库的跨平台编译提升到稳定阶段。

现在可以使用任意[受支持的主机](native-target-support.md#hosts)生成发布 Kotlin 库所需的 `.klib` 构件。这大幅简化了
发布流程，尤其是对于过去必须使用 Mac 的 Apple 目标。

此功能默认可用。如果此前通过 `kotlin.native.enableKlibsCrossCompilation=true` 启用了交叉编译，
现在可以从 `gradle.properties` 文件中移除该设置。

此功能仍有一些限制。以下情况仍需使用 Mac：

* 库或其依赖的任何模块中存在 [cinterop 依赖项](native-c-interop.md)。
* 项目中配置了 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)。
* 需要为 Apple 目标构建或测试[最终二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)。

有关发布多平台库的更多信息，请参阅[文档](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-lib-setup.html)。

### 声明公共依赖项的新方式 {id=new-approach-for-declaring-common-dependencies}
<primary-label ref="experimental-opt-in"/>

为简化使用 Gradle 配置多平台项目的过程，从 Kotlin 2.2.20 开始，如果项目使用 Gradle 8.8 或更高版本，
就可以在 `kotlin {}` 块内的顶层 `dependencies {}` 块中声明公共依赖项。
这些依赖项的行为与在 `commonMain` 源码集中声明时相同。这一功能类似于
Kotlin/JVM 项目和纯 Android 项目中使用的依赖项块，在 Kotlin 多平台中目前处于[实验阶段](components-stability.md#stability-levels-explained)。

在项目级别声明公共依赖项，可以减少各源码集中的重复配置，简化
构建设置。你仍可以根据需要在各源码集中添加平台专属依赖项。

要试用此功能，请在顶层 `dependencies {}` 块之前添加 `@OptIn(ExperimentalKotlinGradlePluginApi::class)` 注解
以选择加入。例如：

```kotlin
kotlin {
    @OptIn(ExperimentalKotlinGradlePluginApi::class)
    dependencies {
        implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
    }
}
```

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-76446) 上提供有关此功能的反馈。

### 新增依赖项目标支持诊断 {id=new-diagnostic-for-target-support-in-dependencies}

在 Kotlin 2.2.20 之前，如果构建脚本中的依赖项未能支持源码集要求的全部目标，
Gradle 输出的错误消息很难让人理解问题所在。

Kotlin 2.2.20 新增了一项诊断，可以清楚地显示每个依赖项支持和不支持哪些目标。

此诊断默认启用。如果出于某些原因需要禁用它，请在[此 YouTrack 问题](https://kotl.in/kmp-dependencies-diagnostic-issue)下留言告知我们。
可以在 `gradle.properties` 文件中使用以下 Gradle 属性禁用该诊断：

| 属性 | 说明 |
|----------------------------------------------------------|----------------------------------------------------------------|
| `kotlin.kmp.eagerUnresolvedDependenciesDiagnostic=false` | 仅在编译和导入元数据时运行诊断 |
| `kotlin.kmp.unresolvedDependenciesDiagnostic=false` | 完全禁用诊断 |

## Kotlin/Native {id=kotlin-native}

本次发布支持 Xcode 26，改善了与 Objective-C/Swift 的互操作性和调试体验，还引入了新的二进制选项。

### 支持 Xcode 26 {id=support-for-xcode-26}

从 Kotlin 2.2.2**1** 开始，Kotlin/Native 编译器支持当时最新的 Xcode 稳定版 Xcode 26。
现在可以更新 Xcode，使用最新 API 继续开发面向 Apple 操作系统的 Kotlin
项目。

### 二进制文件支持栈保护值 {id=support-for-stack-canaries-in-binaries}

从 Kotlin 2.2.20 开始，Kotlin/Native 生成的二进制文件支持栈保护值（stack canary）。
作为栈保护机制的一部分，这项安全功能可防范栈破坏，缓解一些常见的应用漏洞。
Swift 和 Objective-C 已提供这一功能，现在 Kotlin 也支持了。

Kotlin/Native 中栈保护的实现遵循 [Clang](https://clang.llvm.org/docs/ClangCommandLineReference.html#cmdoption-clang-fstack-protector) 栈保护机制的行为。

要启用栈保护值，请在 `gradle.properties` 文件中添加以下[二进制选项](native-binary-options.md)：

```none
kotlin.native.binary.stackProtector=yes
```

此属性为所有容易发生栈破坏的 Kotlin 函数启用该功能。还可选用以下模式：

* `kotlin.native.binary.stackProtector=strong` 使用更严格的启发式规则识别容易发生栈破坏的函数。
* `kotlin.native.binary.stackProtector=all` 为所有函数启用栈保护。

请注意，在某些情况下，栈保护可能带来性能开销。

### 减小发布版二进制文件的体积 {id=smaller-binary-size-for-release-binaries}
<primary-label ref="experimental-opt-in"/> 

Kotlin 2.2.20 引入了 `smallBinary` 选项，有助于减小发布版二进制文件的体积。
此选项的实际作用是在 LLVM 编译阶段将编译器的默认优化实参设为 `-Oz`。

启用 `smallBinary` 选项后，可以减小发布版二进制文件的体积，并缩短构建时间。不过，
某些情况下运行时性能可能受到影响。

新功能目前处于[实验阶段](components-stability.md#stability-levels-explained)。要在项目中试用，
请在 `gradle.properties` 文件中添加以下[二进制选项](native-binary-options.md)：

```none
kotlin.native.binary.smallBinary=true
```

Kotlin 团队感谢 [Troels Lund](https://github.com/troelsbjerre) 协助实现这一功能。

### 改进调试器的对象摘要 {id=improved-debugger-object-summaries}

Kotlin/Native 现在能为 LLDB 和 GDB 等调试工具生成更清晰的对象摘要，提升了
调试信息的可读性，让调试更加方便。

例如，请看以下对象：

```kotlin
class Point(val x: Int, val y: Int)
val point = Point(1, 2)
```

以前，检查对象时只能看到有限的信息，包括指向对象内存地址的指针：

```none
(lldb) v point
(ObjHeader *) point = [x: ..., y: ...]
(lldb) v point->x
(int32_t *) x = 0x0000000100274048
```

从 Kotlin 2.2.20 开始，调试器会显示更丰富的信息，包括实际值：

```none
(lldb) v point
(ObjHeader *) point = Point(x=1, y=2)
(lldb) v point->x
(int32_t) point->x = 1
```

Kotlin 团队感谢 [Nikita Nazarov](https://github.com/nikita-nazarov) 协助实现这一功能。

有关在 Kotlin/Native 中调试的更多信息，请参阅[文档](native-debugging.md)。

### Objective-C 头文件中块类型的显式形参名 {id=explicit-names-in-block-types-for-objective-c-headers}

Kotlin 2.2.20 引入了一个选项，可以为从 Kotlin/Native 项目导出的 Objective-C 头文件中的 Kotlin 函数类型
添加显式形参名。形参名能改善 Xcode 的自动补全建议，并有助于避免 Clang 警告。

以前，生成的 Objective-C 头文件会省略块类型中的形参名。在这种情况下，Xcode 自动补全
会建议在 Objective-C 块中省略形参名来调用这些函数，生成的块会触发 Clang 警告。

例如，对于以下 Kotlin 代码：

```kotlin
// Kotlin:
fun greetUser(block: (name: String) -> Unit) = block("John")
```

生成的 Objective-C 头文件没有形参名：

```objc
// Objective-C:
+ (void)greetUserBlock:(void (^)(NSString *))block __attribute__((swift_name("greetUser(block:)")));
```

因此，在 Xcode 中从 Objective-C 调用 `greetUserBlock()` 函数时，IDE 会给出以下建议：

```objc
// Objective-C:
greetUserBlock:^(NSString *) {
    // ...
};
```

建议中的 `(NSString *)` 缺少形参名，导致 Clang 发出警告。

借助新选项，Kotlin 将 Kotlin 函数类型中的形参名传递给 Objective-C 块类型，使 Xcode
能在建议中使用它们：

```objc
// Objective-C:
greetUserBlock:^(NSString *name) {
    // ...
};
```

要启用显式形参名，请在 `gradle.properties` 文件中添加以下[二进制选项](native-binary-options.md)：

```none
kotlin.native.binary.objcExportBlockExplicitParameterNames=true
```

Kotlin 团队感谢 [Yijie Jiang](https://github.com/edisongz) 实现这一功能。

### 减小 Kotlin/Native 发行包的体积 {id=reduced-size-of-kotlin-native-distribution}

以前，Kotlin/Native 发行包包含两个存放编译器代码的 JAR 文件：

* `konan/lib/kotlin-native.jar`
* `konan/lib/kotlin-native-compiler-embeddable.jar`

从 Kotlin 2.2.20 开始，不再发布 `kotlin-native.jar`。

移除的 JAR 文件是旧版可嵌入编译器，现在已无须使用。此变更显著
减小了发行包的体积。

因此，以下选项已弃用并移除：

* Gradle 属性 `kotlin.native.useEmbeddableCompilerJar=false`。Kotlin/Native 项目现在始终
  使用可嵌入编译器 JAR 文件。
* `KotlinCompilerPluginSupportPlugin.getPluginArtifactForNative()` 函数。现在始终使用 [`getPluginArtifact()`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-compiler-plugin-support-plugin/get-plugin-artifact.html)
  函数。

更多信息见 [YouTrack 问题](https://kotl.in/KT-51301)。

### 默认将 KDoc 导出到 Objective-C 头文件 {id=exporting-kdocs-to-objective-c-headers-by-default}

编译 Kotlin/Native 最终二进制文件并生成 Objective-C 头文件时，现在会默认导出 [KDoc](kotlin-doc.md) 注释。

此前，你必须手动将 `-Xexport-kdoc` 选项添加到构建文件中。现在，该选项会自动传递给编译任务。

此选项将 KDoc 注释嵌入 klib，并在生成 Apple 框架时从 klib 提取注释。因此，
在 Xcode 等工具中使用自动补全时，能够看到类和方法的注释。

可以在 `build.gradle(.kts)` 文件的 `binaries {}` 块中
禁止将 klib 中的 KDoc 注释导出到生成的 Apple 框架：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

kotlin {
    iosArm64 {
        binaries {
            framework { 
                baseName = "sdk"
                @OptIn(ExperimentalKotlinGradlePluginApi::class)
                exportKdoc.set(false)
            }
        }
    }
}
```

更多信息见[文档](native-objc-interop.md#provide-documentation-with-kdoc-comments)。

### 弃用 `x86_64` Apple 目标 {id=deprecation-of-x86-64-apple-targets}

Apple 在几年前就停止生产采用 Intel 芯片的设备，并[于近期宣布](https://www.youtube.com/live/51iONeETSng?t=3288s)，
macOS Tahoe 26 将是支持 Intel 架构的最后一个操作系统版本。

这使我们越来越难以在构建节点上充分测试这些目标，尤其是在未来的 Kotlin
版本中，我们还将更新对随 macOS 26 提供的 Xcode 版本的支持。

从 Kotlin 2.2.20 开始，`macosX64` 和 `iosX64` 目标降至第 2 支持级别。这意味着 CI
会定期测试这些目标能否编译，但不一定会自动测试它们能否运行。

我们计划在 Kotlin 2.2.20 至 2.4.0 的发布周期内逐步弃用所有 `x86_64` Apple 目标，
并最终移除对它们的支持。涉及以下目标：

* `macosX64`
* `iosX64`
* `tvosX64`
* `watchosX64`

有关支持级别的更多信息，请参阅 [Kotlin/Native 目标支持](native-target-support.md)。

## Kotlin/Wasm {id=kotlin-wasm}

Kotlin/Wasm 现已进入 Beta 阶段，稳定性进一步提高，并提供了独立的 npm 依赖项目录、
[改进的 JavaScript 互操作异常处理](#improved-exception-handling-in-kotlin-wasm-and-javascript-interop)、
[内置浏览器调试支持](#support-for-debugging-in-browsers-without-configuration)等多项改进。

### 分离 npm 依赖项 {id=separated-npm-dependencies}

以前，Kotlin/Wasm 项目中的所有 [npm](https://www.npmjs.com/) 依赖项都会一同安装在项目目录中，
包括 Kotlin 工具的依赖项和你自己的依赖项。它们也会一同记录在项目的锁文件
（`package-lock.json` 或 `yarn.lock`）中。

因此，每当 Kotlin 工具更新依赖项时，即使你自己没有添加
或更改任何依赖项，也需要更新锁文件。

从 Kotlin 2.2.20 开始，Kotlin 工具的 npm 依赖项安装在项目之外。现在，
工具依赖项和你的依赖项（用户依赖项）分别存放在不同的目录中：

* **工具依赖项目录**

  `<kotlin-user-home>/kotlin-npm-tooling/<yarn|npm>/hash/node_modules`

* **用户依赖项目录**

  `build/wasm/node_modules`

此外，项目目录中的锁文件仅包含用户定义的依赖项。

这一改进让锁文件只记录你自己的依赖项，有助于保持项目整洁，
减少不必要的文件改动。

这一变更默认对 `wasm-js` 目标启用，暂不适用于 `js` 目标。虽然
我们计划在未来版本中为 `js` 目标实现此功能，但在 Kotlin 2.2.20 中，
`js` 目标的 npm 依赖项行为保持不变。

### 改进 Kotlin/Wasm 与 JavaScript 互操作时的异常处理 {id=improved-exception-handling-in-kotlin-wasm-and-javascript-interop}

以前，在 JavaScript（JS）中抛出的异常（错误）传入 Kotlin/Wasm 代码后，Kotlin 难以解析这些异常。

有时，反方向也会出现问题。在 Wasm 代码中抛出或经由 Wasm 代码传递给 JS 的异常
会被包装成不含任何详细信息的 `WebAssembly.Exception`。这些 Kotlin 异常处理问题
增加了调试难度。

从 Kotlin 2.2.20 开始，两个方向上的异常处理体验都有所改善：

* JS 抛出异常时，Kotlin 端可以看到更多信息。
  当此类异常经过 Kotlin 传播回 JS 时，不会再被包装成 WebAssembly 异常。
* Kotlin 抛出的异常现在可以在 JS 端作为 JS 错误捕获。

新的异常处理机制会在支持 [`WebAssembly.JSTag`](https://webassembly.github.io/exception-handling/js-api/#dom-webassembly-jstag)
功能的现代浏览器中自动生效：

* Chrome 115+
* Firefox 129+
* Safari 18.4+

在旧版浏览器中，异常处理行为保持不变。

### 支持免配置浏览器调试 {id=support-for-debugging-in-browsers-without-configuration}

以前，浏览器无法自动访问调试所需的 Kotlin/Wasm 项目源码。
要在浏览器中调试 Kotlin/Wasm 应用，必须手动配置构建流程以提供这些源码，
具体做法是在 `build.gradle(.kts)` 文件中添加以下代码片段：

```kotlin
devServer = (devServer ?: KotlinWebpackConfig.DevServer()).apply {
    static = (static ?: mutableListOf()).apply {
        add(project.rootDir.path)
    }
}
```

从 Kotlin 2.2.20 开始，无须额外配置即可在[现代浏览器](wasm-faq.md#which-browsers-support-kotlin-wasm)中调试应用。
运行 Gradle 开发任务（`*DevRun`）时，Kotlin 会自动向浏览器提供源文件，你可以直接
设置断点、检查变量并单步执行 Kotlin 代码。

此变更省去了手动配置步骤，简化了调试。Kotlin Gradle 插件现在已包含
所需配置。如果此前已将这些配置添加到 `build.gradle(.kts)` 文件中，请移除它们以避免冲突。

所有 Gradle `*DevRun` 任务都默认启用浏览器调试。这些任务既提供应用本身，
也提供其源文件。因此，请仅在本地开发时使用，避免在云端或生产环境中运行，
以免公开暴露源码。

#### 解决调试期间反复重新加载的问题 {id=handle-repeated-reloads-during-debugging}

默认提供源码可能导致[浏览器在 Kotlin 编译和打包完成之前反复重新加载应用](https://youtrack.jetbrains.com/issue/KT-80582/Multiple-reloads-when-using-webpack-dev-server-after-2.2.20-Beta2#focus=Comments-27-12596427.0-0)。
临时解决办法是调整 webpack 配置，忽略 Kotlin 源文件并停止监视对外提供的静态文件。
在项目根目录下的 `webpack.config.d` 目录中添加一个 `.js` 文件，内容如下：

```kotlin
config.watchOptions = config.watchOptions || {
    ignored: ["**/*.kt", "**/node_modules"]
}

if (config.devServer) {
    config.devServer.static = config.devServer.static.map(file => {
        if (typeof file === "string") {
        return { directory: file,
                 watch: false,
        }
    } else {
        return file
    }
    })
}
```

### 不再生成空的 `yarn.lock` 文件 {id=elimination-of-empty-yarnlock-files}

以前，Kotlin Gradle 插件（KGP）会自动生成 `yarn.lock` 文件，其中包含
Kotlin 工具链所需的 npm 包信息，以及项目或所用库已有的 [npm](https://www.npmjs.com/) 依赖项。

现在，KGP 会单独管理工具链依赖项，只有在项目包含 npm 依赖项时才会生成
项目级 `yarn.lock` 文件。

添加 npm 依赖项时，KGP 会自动创建 `yarn.lock` 文件，并在移除所有 npm 依赖项后
删除 `yarn.lock` 文件。

这让项目结构更整洁，也更容易跟踪项目实际引入 npm 依赖项的时间。

从 Kotlin 2.2.20 开始，这一行为在 Kotlin/Wasm 项目中默认生效，无须额外配置。

### 使用类的完全限定名时新增的编译错误 {id=new-compiler-error-in-fully-qualified-class-names}

在 Kotlin/Wasm 中，编译器默认不在生成的二进制文件中存储类的完全限定名（FQN）。
这样可以避免增大应用体积。

因此，在之前的 Kotlin 版本中，访问 `KClass::qualifiedName` 属性会返回空字符串，
无法获得类的限定名。

从 Kotlin 2.2.20 开始，在 Kotlin/Wasm 项目中使用 `KClass::qualifiedName` 属性时，编译器会报错，
除非你显式启用了限定名功能。

此变更可以防止访问 `qualifiedName` 属性时意外得到空字符串，并通过在编译期发现问题
改善开发体验。

此诊断默认启用，编译器会自动报告错误。要禁用该诊断并允许 Kotlin/Wasm 存储完全限定名，
请在 `build.gradle(.kts)` 文件中添加以下选项，
指示编译器存储所有类的完全限定名：

```kotlin
kotlin {
    wasmJs {
        ...
        compilerOptions {
            freeCompilerArgs.add("-Xwasm-kclass-fqn")
        }
    }
}
```

> 请注意，启用此选项会增大应用体积。
>
{style="note"}

## Kotlin/JS

Kotlin 2.2.20 支持用 `BigInt` 类型表示 Kotlin 的 `Long` 类型，因此可以在导出的
声明中使用 `Long`。此版本还新增了一个用于精简 Node.js 实参的 DSL 函数。

### 使用 `BigInt` 类型表示 Kotlin 的 `Long` 类型 {id=usage-of-the-bigint-type-to-represent-kotlin-s-long-type}
<primary-label ref="experimental-opt-in"/>

在 ES2020 标准之前，JavaScript（JS）没有能够精确表示
超过 53 位整数的原始类型。

因此，Kotlin/JS 以前使用包含两个 `number` 属性的 JavaScript 对象
表示 `Long` 值（宽度为 64 位）。这种自定义实现让 Kotlin 与 JavaScript 的互操作变得更加复杂。

从 Kotlin 2.2.20 开始，编译为现代 JavaScript（ES2020）时，
Kotlin/JS 使用 JavaScript 内置的 `BigInt` 类型表示 Kotlin 的 `Long` 值。

这使得[向 JavaScript 导出 `Long` 类型](#usage-of-long-in-exported-declarations)成为可能。此功能也在
Kotlin 2.2.20 中引入，从而简化了 Kotlin 与 JavaScript 的互操作。

要启用此功能，请在 `build.gradle(.kts)` 文件中添加以下编译器选项：

```kotlin
kotlin {
    js {
        ...
        compilerOptions {
            freeCompilerArgs.add("-Xes-long-as-bigint")
        }
    }
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。欢迎通过我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-57128) 提供反馈。

#### 在导出的声明中使用 `Long` {id=usage-of-long-in-exported-declarations}

由于 Kotlin/JS 使用自定义的 `Long` 表示形式，很难提供一种简单直接的方法，
让 JavaScript 操作 Kotlin 的 `Long` 值。因此，以前无法将使用 `Long` 类型的 Kotlin 代码导出到 JavaScript。
这会影响所有使用 `Long` 的代码，例如函数形参、类属性或构造函数。

现在，Kotlin 的 `Long` 类型可以编译为 JavaScript 的 `BigInt` 类型。Kotlin/JS 支持向 JavaScript 导出 `Long` 值，
简化了 Kotlin 和 JavaScript 代码之间的互操作。

要启用此功能，请按以下步骤操作：

1. 在 `build.gradle(.kts)` 文件的 `freeCompilerArgs` 属性中添加以下编译器选项，
   允许在 Kotlin/JS 中导出 `Long`：

    ```kotlin
    kotlin {
        js {
            ...
            compilerOptions {                   
                freeCompilerArgs.add("-XXLanguage:+JsAllowLongInExportedDeclarations")
            }
        }
    }
    ```

2. 启用 `BigInt` 类型。启用方法见[使用 `BigInt` 类型表示 Kotlin 的 `Long` 类型](#usage-of-the-bigint-type-to-represent-kotlin-s-long-type)。

### 用于精简实参的新 DSL 函数 {id=new-dsl-function-for-cleaner-arguments}

以前，使用 Node.js 运行 Kotlin/JS 应用时，传给程序的实参（`args`）包括：

* `Node` 可执行文件的路径。
* 脚本的路径。
* 你实际提供的命令行实参。

但通常预期 `args` 只包含命令行实参。要达到这一效果，以前必须在
`build.gradle(.kts)` 文件或 Kotlin 代码中使用 `drop()` 函数手动跳过前两个实参：

```kotlin
fun main(args: Array<String>) {
    println(args.drop(2).joinToString(", "))
}
```

这种变通方法需要反复编写相同代码，容易出错，也不利于跨平台共享代码。

为解决此问题，Kotlin 2.2.20 引入了新的 DSL 函数 `passCliArgumentsToMainFunction()`。

使用该函数后，只会传入命令行实参，不再包含 `Node` 和脚本的路径：

```kotlin
fun main(args: Array<String>) {
    // No need for drop() and only your custom arguments are included 
    println(args.joinToString(", "))
}
```

这减少了样板代码，避免了手动丢弃实参时可能出现的错误，并提高了跨平台兼容性。

要启用此功能，请在 `build.gradle(.kts)` 文件中添加以下 DSL 函数：

```kotlin
kotlin {
    js {
        nodejs {
            passCliArgumentsToMainFunction()
        }
    }
}
```

## Gradle

Kotlin 2.2.20 在 Gradle 构建报告中为 Kotlin/Native 任务新增了编译器性能指标，
还改进了增量编译体验。

### 构建报告新增 Kotlin/Native 任务的编译器性能指标 {id=new-compiler-performance-metrics-in-build-reports-for-kotlinnative-tasks}

在 Kotlin 1.7.0 中，我们引入了[构建报告](gradle-compilation-and-caches.md#build-reports)，帮助跟踪编译器
性能。此后，我们不断添加指标，让报告更加详细，便于排查
性能问题。

在 Kotlin 2.2.20 中，构建报告还包含 Kotlin/Native 任务的编译器性能指标。

有关构建报告及其配置的更多信息，请参阅[启用构建报告](gradle-compilation-and-caches.md#enabling-build-reports)。

### 预览 Kotlin/JVM 增量编译改进 {id=preview-improved-incremental-compilation-for-kotlinjvm}
<primary-label ref="experimental-general"/>

Kotlin 2.0.0 引入了前端经过优化的新一代 K2 编译器。Kotlin 2.2.20 在此基础上利用新
前端改善了 Kotlin/JVM 在某些复杂增量编译场景中的性能。

在这些改进趋于稳定之前，它们默认关闭。要启用这些改进，请在
`gradle.properties` 文件中添加以下属性：

```none
kotlin.incremental.jvm.fir=true
```

目前，[`kapt` 编译器插件](kapt.md)与这一新行为不兼容。我们正争取在未来的
Kotlin 版本中添加支持。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-72822) 上提供有关此功能的反馈。

### 增量编译可检测内联函数中 lambda 表达式的变更 {id=incremental-compilation-detects-changes-in-lambdas-of-inline-functions}

在 Kotlin 2.2.20 之前，如果启用增量编译并修改了内联函数中 lambda 表达式的逻辑，
编译器不会重新编译其他模块中对该内联函数的调用。因此，这些调用处会使用
旧版 lambda 表达式，可能导致意外行为。

在 Kotlin 2.2.20 中，编译器现在可以检测内联函数中 lambda 表达式的变更，并自动重新编译调用处。

### 改进库发布流程 {id=improvements-for-library-publication}

Kotlin 2.2.20 新增了多项 Gradle 任务，让库发布更简单。你可以使用这些任务生成密钥对、上传
公钥，并在本地执行检查，确保在上传到 Maven Central 仓库之前能够通过验证。

有关如何在发布流程中使用这些任务的更多信息，请参阅[将库发布到 Maven Central](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-libraries.html)。

#### 新增用于生成和上传 PGP 密钥的 Gradle 任务 {id=new-gradle-tasks-for-generating-and-uploading-pgp-keys}

在 Kotlin 2.2.20 之前，要将多平台库发布到 Maven Central 仓库，必须安装
`gpg` 等第三方程序来生成用于签名发布物的密钥对。现在，Kotlin Gradle 插件随附的
Gradle 任务可直接生成密钥对并上传公钥，无须再安装其他程序。

##### 生成密钥对 {id=generate-a-key-pair}

使用 `generatePgpKeys` 任务生成密钥对。运行时，必须按以下格式提供私钥存储库的密码
和你的姓名：

```bash
./gradlew -Psigning.password=example-password generatePgpKeys --name "John Smith <john@example.com>"
```

该任务将密钥对存储在 `build/pgp` 目录中。

> 请将密钥对移至安全位置，防止意外删除或未经授权的访问。
> 
{style="warning"}

##### 上传公钥 {id=upload-the-public-key}

`uploadPublicPgpKey` 任务将公钥上传到 Ubuntu 的密钥服务器 `keyserver.ubuntu.com`。运行时，
请提供 `.asc` 格式的公钥文件路径：

```bash
./gradlew uploadPublicPgpKey --keyring /path_to/build/pgp/public_KEY_ID.asc
```

#### 新增用于在本地测试验证流程的 Gradle 任务 {id=new-gradle-tasks-to-test-verification-locally}

Kotlin 2.2.20 还新增了多项 Gradle 任务，用于在将库上传到 Maven Central 仓库之前在本地测试验证流程。

如果你同时使用 Kotlin Gradle 插件以及 Gradle 的[签名插件](https://docs.gradle.org/current/userguide/signing_plugin.html)和 [Maven 发布插件](https://docs.gradle.org/current/userguide/publishing_maven.html)，可以运行 `checkSigningConfiguration` 和 `checkPomFileFor<PUBLICATION_NAME>Publication` 任务，检查配置是否符合 Maven Central 的要求。请将 `<PUBLICATION_NAME>` 替换为你的发布物名称。

Gradle 的 `build` 或 `check` 任务不会自动运行这些任务，因此需要手动执行。
例如，如果有名为 `KotlinMultiplatform` 的发布物：

```bash
./gradlew checkSigningConfiguration checkPomFileForKotlinMultiplatformPublication
```

`checkSigningConfiguration` 任务会检查以下条件：

* 签名插件已配置密钥。
* 配置的公钥已上传到 `keyserver.ubuntu.com` 或 `keys.openpgp.org` 密钥服务器。
* 所有发布物都已启用签名。

如果任一检查失败，该任务会返回错误，并提供解决问题的说明。

`checkPomFileFor<PUBLICATION_NAME>Publication` 任务会检查 `pom.xml` 文件是否满足 Maven Central 的[要求](https://central.sonatype.org/publish/requirements/#required-pom-metadata)。
如果不满足，该任务会返回错误，详细说明 `pom.xml` 文件中的哪些部分不符合要求。

## Maven 的 `kotlin-maven-plugin` 支持 Kotlin 守护进程 {id=maven-support-for-the-kotlin-daemon-in-the-kotlin-maven-plugin}

Kotlin 2.2.20 进一步扩展了 [Kotlin 2.2.0 引入的构建工具 API](whatsnew22.md#new-experimental-build-tools-api)，
在 `kotlin-maven-plugin` 中新增了对 [Kotlin 守护进程](kotlin-daemon.md)的支持。使用 Kotlin 守护进程时，Kotlin
编译器会在单独的隔离进程中运行，从而防止其他 Maven 插件覆盖系统属性。
示例见[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-43894/Maven-Windows-error-RuntimeException-Could-not-find-installation-home-path)。

从 Kotlin 2.2.20 开始，默认使用 Kotlin 守护进程。如需恢复原来的行为，请在
`pom.xml` 文件中将以下属性设为 `false`，以停用该功能：

```xml
<properties>
    <kotlin.compiler.daemon>false</kotlin.compiler.daemon>
</properties>
```

Kotlin 2.2.20 还引入了新的 `jvmArgs` 属性，可用于自定义 Kotlin 守护进程的
默认 JVM 实参。例如，要覆盖 `-Xmx` 和 `-Xms` 选项，请在 `pom.xml` 文件中添加以下内容：

```xml
<properties>
    <kotlin.compiler.daemon.jvmArgs>Xmx1500m,Xms500m</kotlin.compiler.daemon.jvmArgs>
</properties>
```

## Kotlin 编译器选项的通用描述格式 {id=new-common-schema-for-kotlin-compiler-options}

Kotlin 2.2.20 为所有编译器选项引入了通用描述格式，发布在 [`org.jetbrains.kotlin:kotlin-compiler-arguments-description`](https://central.sonatype.com/artifact/org.jetbrains.kotlin/kotlin-compiler-arguments-description) 中。
该构件同时提供了所有编译器选项、选项说明及相关元数据的代码表示和等价的 JSON 表示（供非 JVM 用户使用），
元数据包括引入各个选项的版本或选项进入稳定阶段的版本等。你可以使用这种
描述格式生成自定义的选项视图，或根据需要分析选项。

## 标准库 {id=standard-library}

此版本为标准库引入了新的实验性功能，包括在 Kotlin/JS 中通过反射识别接口
类型、公共原子类型的更新函数，以及用于调整数组大小的 `copyOf()` 重载。

### 支持在 Kotlin/JS 中通过反射识别接口类型 {id=support-for-identifying-interface-types-through-reflection-in-kotlinjs}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.2.20 为 Kotlin/JS 标准库添加了[实验性](components-stability.md#stability-levels-explained)属性 [`KClass.isInterface`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/is-interface.html)。

通过此属性，可以检查类引用是否代表 Kotlin 接口。这样，Kotlin/JS 又向 Kotlin/JVM 看齐了一步。
在 Kotlin/JVM 中，可以使用 `KClass.java.isInterface` 检查类是否代表接口。

要选择加入，请使用 `@OptIn(ExperimentalStdlibApi::class)` 注解：

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun inspect(klass: KClass<*>) {
    // Prints true for interfaces
    println(klass.isInterface)
}
```

欢迎通过我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-78581) 提供反馈。

### 公共原子类型的新更新函数 {id=new-update-functions-for-common-atomic-types}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.2.20 引入了新的实验性函数，用于更新公共原子类型的值和对应原子数组中的元素。
这些函数都以原子方式计算新值并替换当前值，返回结果因函数而异：

* [`update()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/update.html) 和 [`updateAt()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/update-at.html) 设置新值，不返回结果。
* [`fetchAndUpdate()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/fetch-and-update.html) 和 [`fetchAndUpdateAt()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/fetch-and-update-at.html) 设置新值并返回更改前的值。
* [`updateAndFetch()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/update-and-fetch.html) 和 [`updateAndFetchAt()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/update-and-fetch-at.html) 设置新值并返回更新后的值。

可以使用这些函数实现没有内置支持的原子变换，例如乘法或按位运算。
此前，要将公共原子类型的值递增并读取原值，必须在循环中使用 [`compareAndSet()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent/-atomic-int/compare-and-set.html) 函数。

与公共原子类型的所有 API 一样，这些函数也处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请使用 `@OptIn(ExperimentalAtomicApi::class)` 注解。

以下示例展示了如何执行不同类型的更新，并返回原值或更新后的值：

```kotlin
import kotlin.concurrent.atomics.*
import kotlin.random.Random

@OptIn(ExperimentalAtomicApi::class)
fun main() {
    val counter = AtomicLong(Random.nextLong())
    val minSetBitsThreshold = 20

    // Sets a new value without using the result
    counter.update { if (it < 0xDECAF) 0xCACA0 else 0xC0FFEE }

    // Retrieves the current value, then updates it
    val previousValue = counter.fetchAndUpdate { 0x1CEDL.shl(Long.SIZE_BITS - it.countLeadingZeroBits()) or it }

    // Updates the value, then retrieves the result
    val current = counter.updateAndFetch {
        if (it.countOneBits() < minSetBitsThreshold) it.shl(20) or 0x15BADL else it
    }

    val hexFormat = HexFormat {
        upperCase = true
        number {
            removeLeadingZeros = true
        }
    }
    println("Previous value: ${previousValue.toHexString(hexFormat)}")
    println("Current value: ${current.toHexString(hexFormat)}")
    println("Expected status flag set: ${current and 0xBAD != 0xBADL}")
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.2.20"}

欢迎通过我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-76389) 提供反馈。

### 支持数组的 `copyOf()` 重载 {id=support-for-copyof-overloads-for-arrays}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.2.20 为 [`copyOf()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/copy-of.html) 函数引入了实验性重载。
该重载适用于泛型数组 `Array<T>` 和所有原始类型数组。

可以使用此函数扩大数组，并用初始化 lambda 表达式提供的值填充新增的元素。
这样可以减少自定义样板代码，同时解决了调整泛型数组 `Array<T>` 大小时结果的元素类型会变为可空类型（`Array<T?>`）这一常见问题。

例如：

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
    val row1: Array<String> = arrayOf("one", "two")
    // Resizes the array and populates the new elements using the lambda
    val row2: Array<String> = row1.copyOf(4) { "default" }
    println(row2.contentToString())
    // [one, two, default, default]
}
```

此 API 处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请使用 `@OptIn(ExperimentalStdlibApi::class)` 注解。

欢迎通过[问题跟踪器](https://youtrack.jetbrains.com/issue/KT-70984)提供反馈。

## Compose 编译器 {id=compose-compiler}

本次发布的 Compose 编译器新增了警告，并改善了构建指标输出的可读性，让使用体验更加顺畅。

### 默认形参的语言版本限制 {id=language-version-restrictions-for-default-parameters}

从此版本开始，如果编译时指定的语言版本低于
抽象或开放可组合函数支持默认形参所需的版本，Compose 编译器就会报错。

Compose 编译器从 Kotlin 2.1.0 开始支持抽象函数中的默认形参，从 Kotlin 2.2.0
开始支持开放函数中的默认形参。如果使用较新版本的 Compose 编译器，同时以较旧的 Kotlin 语言版本为目标，
库开发者需要注意，即使该语言版本不支持，抽象或开放函数中的默认形参
仍可能出现在公开 API 中。

### K2 编译器的可组合函数目标警告 {id=composable-target-warnings-for-the-k2-compiler}

从此版本开始，使用 K2 编译器时，如果 [`@ComposableTarget`](https://developer.android.com/reference/kotlin/androidx/compose/runtime/ComposableTarget)
不匹配，编译器会发出警告。

例如：

```text
@Composable fun App() {
  Box { // <-- `Box` is a `@UiComposable`
    Path(...) // <-- `Path` is a `@VectorComposable`
    ^^^^^^^^^
    warning: Calling a Vector composable function where a UI composable was expected
  }
}
```
### 在构建指标中使用完全限定名 {id=fully-qualified-names-in-build-metrics}

构建指标中报告的类名和函数名现在都是完全限定名，便于区分
不同包中的同名声明。

此外，构建指标不再包含默认形参中复杂表达式的转储，因此更易阅读。

## 破坏性变更和弃用项 {id=breaking-changes-and-deprecations}

本节介绍值得关注的重要破坏性变更和弃用项：

* [kapt](kapt.md) 编译器插件现已默认使用 K2 编译器。因此，用于
  控制该插件是否使用 K2 编译器的 `kapt.use.k2` 属性已弃用。如果将该属性设为 `false` 以停用
  K2 编译器，Gradle 会发出警告。

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下值得关注的变化：

* [Kotlin 路线图](roadmap.md)列出了 Kotlin 语言和生态系统演进的最新优先事项。
* [属性](properties.md)介绍了 Kotlin 中使用属性的多种方式。
* [条件与循环](control-flow.md)介绍了 Kotlin 中条件和循环的工作原理。
* [Kotlin/JavaScript](js-overview.md)介绍了 Kotlin/JS 的使用场景。
* [面向 Web 开发](gradle-configure-project.md#targeting-the-web)介绍了 Gradle 为 Web 开发提供的不同目标。
* [Kotlin 守护进程](kotlin-daemon.md)介绍了 Kotlin 守护进程及其与构建系统和 Kotlin 编译器的配合方式。
* [协程概览](coroutines-overview.md)介绍了协程概念，帮助你开始学习协程。
* [Kotlin/Native 二进制选项](native-binary-options.md)介绍了 Kotlin/Native 的二进制选项及其配置方法。
* [调试 Kotlin/Native](native-debugging.md)介绍了使用 Kotlin/Native 进行调试的多种方式。
* [自定义 LLVM 后端的技巧](native-llvm-passes.md)介绍了 Kotlin/Native 如何使用 LLVM，以及如何调整优化阶段。
* [Exposed DAO API 入门](https://www.jetbrains.com/help/exposed/get-started-with-exposed-dao.html)介绍了如何使用 Exposed 的数据访问对象（DAO）API 在关系数据库中存储和检索数据。
* Exposed 文档中与 R2DBC 相关的新增页面：
  * [使用数据库](https://www.jetbrains.com/help/exposed/working-with-database.html)
  * [使用 ConnectionFactory](https://www.jetbrains.com/help/exposed/working-with-connectionfactory.html)
  * [自定义类型映射](https://www.jetbrains.com/help/exposed/custom-type-mapping.html)
* [HTMX 集成](https://ktor.io/docs/htmx-integration.html)介绍了 Ktor 如何为 HTMX 提供实验性的一等支持。

## 如何更新到 Kotlin 2.2.20 {id=how-to-update-to-kotlin-2220}

IntelliJ IDEA 和 Android Studio 均内置了 Kotlin 插件。

要更新到新版 Kotlin，请在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)改为 2.2.20。
