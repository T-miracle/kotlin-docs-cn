[//]: # (title: 异常和错误处理)

<web-summary>了解如何在 Kotlin 中使用异常处理运行时错误。</web-summary>

运行时错误可能中断程序的执行。通过抛出和捕获异常，你可以为这类错误指定处理方式。Kotlin 将所有异常都视为 _非受检异常_（unchecked exception）。你可以捕获异常，但编译器不强制要求你处理或[声明](java-to-kotlin-interop.md#checked-exceptions)它们。

> 要了解 Kotlin 与 Java、Swift 和 Objective-C 互操作时如何处理异常，请参阅[与 Java、Swift 和 Objective-C 的异常互操作](#exception-interoperability-with-java-swift-and-objective-c)。
>
{style="tip"}

处理异常主要包括两个步骤：

* **抛出异常**，表明程序遇到了问题。
* **捕获异常**，根据具体情况解决问题，或通知开发者或用户。

Kotlin 使用 [`Exception`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-exception/) 类及其子类表示异常。`Exception` 继承自 [`Throwable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-throwable/)。详情请参阅[异常层次结构](#exception-hierarchy)。
由于 `Exception` 是[开放类（`open class`）](inheritance.md)，你可以继承它，为应用程序定义[自定义异常](#create-custom-exceptions)。

## 抛出异常 {id=throw-exceptions}

要显式报告运行时错误，可以用 `throw` 关键字抛出异常。异常是[对象](classes.md#creating-instances)，通常在抛出时创建相应异常类的实例。

创建异常实例时可以不传入任何参数：

```kotlin
throw IllegalArgumentException()
```

为了便于追溯问题的来源，可以提供自定义消息和引发该异常的原始异常：

```kotlin
val cause = IllegalStateException("原始原因：非法状态")

// 如果 userInput 是负数，则抛出 IllegalArgumentException
// 同时显示原始原因，由 cause IllegalStateException 表示
if (userInput < 0) {
    throw IllegalArgumentException("输入必须是非负数", cause)
}
```

在这个例子中，如果用户输入负数，代码就会抛出 `IllegalArgumentException`。你可以自定义错误消息，并通过 `cause` 保留原始异常。原始异常也会出现在[堆栈跟踪](#stack-trace)中。

### 使用前置条件函数抛出异常 {id=throw-exceptions-with-precondition-functions}

Kotlin 还提供了以下前置条件函数，可以在条件不满足时自动抛出异常：

| 前置条件函数                           | 使用场景          | 抛出的异常                                                                                                          |
|----------------------------------|---------------|----------------------------------------------------------------------------------------------------------------|
| [`require()`](#require-function) | 检查传入的参数是否合法 | [`IllegalArgumentException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-argument-exception/) |
| [`check()`](#check-function)     | 检查对象或变量状态的有效性 | [`IllegalStateException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-state-exception/)       |
| [`error()`](#error-function)     | 表示非法状态或条件     | [`IllegalStateException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-state-exception/)       |

如果某个条件不成立，程序就无法继续正常执行，可以使用这些函数简化检查逻辑。

#### `require()` 函数 {id=require-function}

如果函数需要有效的参数才能继续执行，请使用 [`require()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/require.html) 函数检查传入的参数。

如果 `require()` 中的条件未满足，它会抛出 [`IllegalArgumentException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-argument-exception/)：

```kotlin
fun getIndices(count: Int): List<Int> {
    require(count >= 0) { "Count must be non-negative. You set count to $count." }
    return List(count) { it + 1 }
}

fun main() {
    // 这将抛出 IllegalArgumentException
    println(getIndices(-1))
    
    // 取消下面一行的注释以查看一个有效的例子
    // println(getIndices(3))
    // [1, 2, 3]
}
```
{kotlin-runnable="true"}

> 编译器可以根据 `require()` 的检查结果进行[智能转换](typecasts.md#smart-casts)。例如，使用 `require()` 检查参数是否非空，检查通过后，编译器就可以将参数智能转换为非空类型：
>
> ```kotlin
> fun printNonNullString(str: String?) {
>     // 空值性检查
>     require(str != null) 
>     // 在成功检查后，'str' 保证不为 null，并自动智能转换为非空的 String
>     println(str.length)
> }
> ```
>
{style="note"}

#### `check()` 函数 {id=check-function}

使用 [`check()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/check.html) 函数来验证对象或变量的状态。
如果检查失败，表示存在需要解决的逻辑错误。

如果 `check()` 函数中指定的条件为 `false`，它会抛出 [`IllegalStateException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-state-exception/)：

```kotlin
fun main() {
    var someState: String? = null

    fun getStateValue(): String {

        val state = checkNotNull(someState) { "State must be set beforehand!" }
        check(state.isNotEmpty()) { "State must be non-empty!" }
        return state
    }
    // 如果取消下面一行的注释，程序将抛出 IllegalStateException
    // getStateValue()

    someState = ""

    // 如果取消下面一行的注释，程序将抛出 IllegalStateException
    // getStateValue() 
    someState = "non-empty-state"

    // 这将打印 "non-empty-state"
    println(getStateValue())
}
```
{kotlin-runnable="true"}

> 编译器可以根据 `check()` 的检查结果进行[智能转换](typecasts.md#smart-casts)。例如，使用 `check()` 检查变量是否非空，检查通过后，编译器就可以将变量智能转换为非空类型：
>
> ```kotlin
> fun printNonNullString(str: String?) {
>     // 空值性检查
>     check(str != null) 
>     // 在成功检查后，'str' 保证不为 null，并自动智能转换为非空的 String
>     println(str.length)
> }
> ```
>
{style="note"}

#### `error()` 函数 {id=error-function}

使用 [`error()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/error.html) 函数可以显式抛出异常，表明程序进入了非法状态或遇到了按逻辑不应发生的情况。这在 `when` 表达式中特别有用，可以清楚地标出按预期不应执行的分支。

下面的示例用 `error()` 处理未定义的用户角色。如果用户角色不在预定义的角色之列，就会抛出 [`IllegalStateException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-state-exception/)：

```kotlin
class User(val name: String, val role: String)

fun processUserRole(user: User) {
    when (user.role) {
        "admin" -> println("${user.name} 是管理员。")
        "editor" -> println("${user.name} 是编辑。")
        "viewer" -> println("${user.name} 是查看者。")
        else -> error("未定义的角色: ${user.role}")
    }
}

fun main() {
    // 这按预期工作
    val user1 = User("Alice", "admin")
    processUserRole(user1)
    // Alice 是管理员。

    // 这将抛出 IllegalStateException
    val user2 = User("Bob", "guest")
    processUserRole(user2)
}
```
{kotlin-runnable="true"}

## 使用 `try-catch` 块处理异常 {id=handle-exceptions-using-try-catch-blocks}

抛出异常会中断程序的正常执行。你可以将可能抛出异常的代码放在 `try` 块中，用 `catch` 块捕获并处理异常。程序会按顺序检查各个 `catch` 块，选择第一个参数类型与异常类型相同或为其[超类](inheritance.md)的块。

例如：

```kotlin
try {
    // 可能抛出异常的代码
} catch (e: SomeException) {
    // 处理异常的代码
}
```

一种常见的写法是将 `try-catch` 用作表达式，这样就能直接使用 `try` 块或 `catch` 块返回的值：

```kotlin
fun main() {
    val num: Int = try {

        // 如果 count() 成功完成，其返回值将赋值给 num
        count()
        
    } catch (e: ArithmeticException) {
        
        // 如果 count() 抛出异常，catch 块返回 -1，
        // 并将其赋值给 num
        -1
    }
    println("结果: $num")
}

// 模拟一个可能抛出 ArithmeticException 的函数
fun count(): Int {
    
    // 修改此值以返回不同的 num 值
    val a = 0
    
    return 10 / a
}
```
{kotlin-runnable="true"}

处理异常时不一定需要用到异常实例。例如，你可以在 `catch` 块中提供备用值或通用的错误消息。

可以用下划线（`_`）代替异常参数名，明确表示这里有意忽略异常实例：

```kotlin
import java.io.File
import java.io.IOException

//sampleStart
fun main() {
    val userSettings = try {
        File("user-settings.json").readText()

    // Catches IOException without using the exception instance
    } catch (_: IOException) {
        // Uses a fallback value if loading the file fails
        "{}"
    }

    println(userSettings)
}
//sampleEnd
```
{kotlin-runnable="true"}

同一个 `try` 块可以有多个 `catch` 块，分别处理不同类型的异常。由于程序从上到下依次匹配，应该将更具体的异常类型放在前面，更一般的类型放在后面。

以下面的[自定义异常](#create-custom-exceptions)为例：

```kotlin
open class WithdrawalException(message: String) : Exception(message)
class InsufficientFundsException(message: String) : WithdrawalException(message)

fun processWithdrawal(amount: Double, availableFunds: Double) {
    if (amount > availableFunds) {
        throw InsufficientFundsException("余额不足，无法进行取款。")
    }
    if (amount < 1 || amount % 1 != 0.0) {
        throw WithdrawalException("无效的取款金额。")
    }
    println("取款处理完成")
}

fun main() {
    val availableFunds = 500.0

    // 修改此值以测试不同的场景
    val withdrawalAmount = 500.5

    try {
        processWithdrawal(withdrawalAmount.toDouble(), availableFunds)

    // catch 块的顺序很重要！
    } catch (e: InsufficientFundsException) {
        println("捕获到 InsufficientFundsException: ${e.message}")
    } catch (e: WithdrawalException) {
        println("捕获到 WithdrawalException: ${e.message}")
    }
}
```
{kotlin-runnable="true"}

用于处理 `WithdrawalException` 的 `catch` 块也能捕获其子类的实例，例如 `InsufficientFundsException`，除非前面已有更具体的 `catch` 块捕获了该异常。

### `finally` 块 {id=finally-block}

无论 `try` 块正常完成还是抛出异常，程序都会执行 `finally` 块。你可以在其中安排清理工作，例如在 `try` 和 `catch` 块执行完毕后关闭文件或释放网络连接。

`try-catch-finally` 的典型用法如下：

```kotlin
try {
    // 可能抛出异常的代码
}
catch (e: YourException) {
    // 异常处理器
}
finally {
    // 始终执行的代码
}
```

如果没有发生异常，`try` 表达式的值就是 `try` 块中最后一个表达式的值。如果异常被捕获，结果就取自相应 `catch` 块中的最后一个表达式。`finally` 块总会执行，但它的值不会成为 `try` 表达式的结果。

例如：

```kotlin
fun divideOrNull(a: Int): Int {
    
    // try 块始终会被执行
    // 如果发生异常（如除零错误），会立即跳转到 catch 块
    try {
        val b = 44 / a
        println("try 块: 执行除法: $b")
        return b
    }
    
    // catch 块由于 ArithmeticException（如果 a == 0 则为除零错误）被执行
    catch (e: ArithmeticException) {
        println("catch 块: 遇到 ArithmeticException $e")
        return -1
    }
    finally {
        println("finally 块: finally 块始终会被执行")
    }
}

fun main() {
    
    // 修改此值以获取不同的结果。ArithmeticException 将返回: -1
    divideOrNull(0)
}
```
{kotlin-runnable="true"}

> 在 Kotlin 中，管理实现了 [`AutoCloseable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-auto-closeable/) 接口的资源（如 `FileInputStream` 或 `FileOutputStream`）时，惯用的做法是调用 [`.use()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/use.html) 函数。无论代码块正常结束还是抛出异常，函数都会自动关闭资源，无需手写 `finally` 块。这样，Kotlin 就不需要引入类似 [Java 的 `try-with-resources`](https://docs.oracle.com/javase/tutorial/essential/exceptions/tryResourceClose.html) 的专用语法。
>
> ```kotlin
> FileWriter("test.txt").use { writer ->
> writer.write("some text") 
> // 在此代码块之后，.use 函数会自动调用 writer.close()，类似于 finally 块
> }
> ```
>
{style="note"}

如果只需要清理资源，无需捕获异常，可以将 `try` 与 `finally` 搭配使用，省略 `catch` 块：

```kotlin
class MockResource { 
    fun use() { 
        println("资源正在使用中") 
        // 模拟资源的使用 
        // 如果发生除零错误则会抛出 ArithmeticException
        val result = 100 / 0
        
        // 如果抛出异常，则此行不会被执行
        println("结果: $result") 
    }
    
    fun close() { 
        println("资源已关闭") 
    }
}

fun main() { 
    val resource = MockResource()
//sampleStart 
    try {
        
        // 尝试使用资源 
        resource.use()
        
    } finally {
        
        // 确保资源始终被关闭，即使发生异常 
        resource.close()
    }

    // 如果抛出异常，则此行不会被打印
    println("程序结束")
//sampleEnd
}
```
{kotlin-runnable="true"}

在这个例子中，无论是否发生异常，`finally` 块都会关闭资源。

`try` 块后面必须至少有一个 `catch` 块或一个 `finally` 块，也可以同时包含两者。

## 创建自定义异常 {id=create-custom-exceptions}

如果需要更精确地描述应用程序中的错误，可以继承内置的 `Exception` 类，定义自己的异常类型：

```kotlin
class MyException: Exception("我的消息")
```

在这个例子中，异常的默认消息为 `"我的消息"`。如果不需要提供消息，可以省略该参数。

> Kotlin 中的异常对象携带状态，包括记录创建时调用路径的[堆栈跟踪](#stack-trace)。请避免用[对象声明](object-declarations.md#object-declarations-overview)定义单例异常。每次需要抛出异常时都创建新的实例，才能让它准确反映当时的上下文。
>
{style="tip"}

自定义异常也可以继承已有的异常子类，例如 `ArithmeticException`：

```kotlin
class NumberTooLargeException: ArithmeticException("我的消息")
```

> 如果希望其他类能够继承你的自定义异常类，请将它声明为 `open`。这是因为 [Kotlin 类默认为 `final`](inheritance.md)，不允许被继承。
>
> 例如：
>
> ```kotlin
> // 将自定义异常声明为 open 类，使其可以被子类化
> open class MyCustomException(message: String): Exception(message)
>
> // 创建自定义异常的子类
> class SpecificCustomException: MyCustomException("特定错误消息")
> ```
>
{style="note"}

自定义异常的行为与内置异常一样。你可以使用 `throw` 关键字抛出它们，并通过 `try-catch-finally` 块进行处理。
下面是一个示例：

```kotlin
class NegativeNumberException: Exception("参数小于零。")
class NonNegativeNumberException: Exception("参数为非负数。")

fun myFunction(number: Int) {
    if (number < 0) throw NegativeNumberException()
    else if (number >= 0) throw NonNegativeNumberException()
}

fun main() {
    
    // 修改此函数中的值以获取不同的异常
    myFunction(1)
}
```
{kotlin-runnable="true"}

如果应用程序可能遇到多种错误，可以为异常建立层次结构，让不同错误的处理逻辑更清晰。用[抽象类](classes.md#abstract-classes)或[密封类](sealed-classes.md#constructors)作为基类，定义异常的共同特征，再为各种具体的异常分别创建子类。
为自定义异常的构造参数设置默认值后，调用方既可以使用默认消息，也可以根据具体情况提供更详细的信息。

在下面的例子中，密封类 `AccountException` 是整个异常层次结构的基类。它的子类 `APIKeyExpiredException` 展示了如何借助参数默认值灵活地提供异常详情：

```kotlin
//sampleStart
// Creates a sealed class as the base for an exception hierarchy for account-related errors
sealed class AccountException(message: String, cause: Throwable? = null):
    Exception(message, cause)

// 创建 AccountException 的子类
class InvalidAccountCredentialsException : AccountException("检测到无效的账户凭证")

// 创建 AccountException 的子类，允许添加自定义消息和原因
class APIKeyExpiredException(message: String = "API 密钥过期", cause: Throwable? = null) : AccountException(message, cause)

// 修改占位符函数的值以获得不同的结果
fun areCredentialsValid(): Boolean = true
fun isAPIKeyExpired(): Boolean = true
//sampleEnd

// 验证账户凭证和 API 密钥
fun validateAccount() {
    if (!areCredentialsValid()) throw InvalidAccountCredentialsException()
    if (isAPIKeyExpired()) {
        // 示例：抛出带有特定原因的 APIKeyExpiredException
        val cause = RuntimeException("由于网络错误，API 密钥验证失败")
        throw APIKeyExpiredException(cause = cause)
    }
}

fun main() {
    try {
        validateAccount()
        println("操作成功：账户凭证和 API 密钥有效。")
    } catch (e: AccountException) {
        println("错误：${e.message}")
        e.cause?.let { println("原因：${it.message}") }
    }
}
```
{kotlin-runnable="true"}

## `Nothing` 类型 {id=nothing-type}

在 Kotlin 中，每个表达式都有类型。例如，`throw IllegalArgumentException()` 的类型是 [`Nothing`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-nothing.html)。这个内置类型是所有其他类型的子类型，因此也称为[底类型](https://en.wikipedia.org/wiki/Bottom_type)。无论上下文期望哪种类型，都可以使用类型为 `Nothing` 的表达式。`Nothing` 也可用作函数返回类型或泛型的类型实参。

`Nothing` 表示函数或表达式无法正常返回，例如总是抛出异常或进入无限循环。对于尚未实现或设计为始终抛出异常的函数，可以用 `Nothing` 向编译器和代码读者明确表达这一意图。
如果编译器将函数的返回类型推断为 `Nothing`，就会给出诊断信息。显式声明返回类型为 `Nothing` 即可消除该提示。

在下面的例子中，编译器根据 `Nothing` 返回类型判定函数调用之后的代码不可达：

```kotlin
class Person(val name: String?)

fun fail(message: String): Nothing {
    throw IllegalArgumentException(message)
    // 这个函数永远不会成功返回。
    // 它总是会抛出异常。
}

fun main() {
    // 创建一个 Person 实例，其中 'name' 为 null
    val person = Person(name = null)
    
    val s: String = person.name ?: fail("Name required")

    // 此时 's' 保证已被初始化
    println(s)
}
```
{kotlin-runnable="true"}

Kotlin 的 [`TODO()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-t-o-d-o.html) 函数也以 `Nothing` 为返回类型。它可以用作占位符，标出尚待实现的代码：

```kotlin
fun notImplementedFunction(): Int {
    TODO("This function is not yet implemented")
}

fun main() {
    val result = notImplementedFunction()
    // 这会抛出 NotImplementedError
    println(result)
}
```
{kotlin-runnable="true"}

每次调用 `TODO()` 都会抛出 [`NotImplementedError`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-not-implemented-error/)。

## 异常类 {id=exception-classes}

Kotlin 中以下常见异常都是 [`RuntimeException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-runtime-exception/) 的子类：

* [`ArithmeticException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-arithmetic-exception/) 在无法执行算术运算时抛出，例如整数除以零时。

    ```kotlin
    val example = 2 / 0 // 抛出 ArithmeticException
    ```

* [`IndexOutOfBoundsException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-index-out-of-bounds-exception/) 在索引超出有效范围时抛出，例如访问数组或字符串中不存在的位置时。

    ```kotlin
    val myList = mutableListOf(1, 2, 3)
    myList.removeAt(3)  // 抛出 IndexOutOfBoundsException
    ```

    > 要避免索引越界时抛出异常，可以使用 [`getOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/get-or-null.html) 函数：
    >
    > ```kotlin
    > val myList = listOf(1, 2, 3)
    > // 返回 null，而不是 IndexOutOfBoundsException
    > val element = myList.getOrNull(3)
    > println("Index 3 处的元素: $element")
    > ```
    >
    {style="note"}

* [`NoSuchElementException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-no-such-element-exception/) 在访问集合中不存在的元素时抛出。例如，对空集合调用 [`first()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first.html) 或 [`last()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/last.html) 时就会抛出该异常。

    ```kotlin
    val emptyList = listOf<Int>()
    val firstElement = emptyList.first()  // 抛出 NoSuchElementException
    ```

    > 为避免此异常，可以使用更安全的替代方法，例如 [`firstOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first-or-null.html) 函数：
    >
    > ```kotlin
    > val emptyList = listOf<Int>()
    > // 返回 null，而不是 NoSuchElementException
    > val firstElement = emptyList.firstOrNull()
    > println("空列表中的第一个元素: $firstElement")
    > ```
    >
    {style="note"}

* [`NumberFormatException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-number-format-exception/) 在将字符串转换为数值类型时，如果字符串格式无效，就会抛出该异常。

    ```kotlin
    val string = "This is not a number"
    val number = string.toInt() // 抛出 NumberFormatException
    ```
    
    > 为了避免这个异常，可以使用更安全的替代方案，例如 [`toIntOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-int-or-null.html) 函数：
    >
    > ```kotlin
    > val nonNumericString = "not a number"
    > // 返回 null，而不是 NumberFormatException
    > val number = nonNumericString.toIntOrNull()
    > println("转换后的数字: $number")
    > ```
    >
    {style="note"}

* [`NullPointerException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-null-pointer-exception/) 在程序尝试通过空引用访问对象时抛出。Kotlin 的空安全机制大幅降低了出现这种异常的风险，但在对空值使用 `!!` 运算符或与 Java 互操作时，仍可能遇到这种异常。

    ```kotlin
    val text: String? = null
    println(text!!.length)  // 抛出 NullPointerException
    ```

Kotlin 中的异常都是非受检异常，你可以根据需要决定是否捕获它们。

### 异常层次结构 {id=exception-hierarchy}

Kotlin 异常层次结构的根是 [`Throwable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-throwable/) 类。它的两个主要分支是 [`Error`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-error/) 和 [`Exception`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-exception/)。

* `Error` 的子类表示应用程序通常无法自行恢复的严重错误，例如 [`OutOfMemoryError`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-out-of-memory-error/) 或 `StackOverflowError`。应用程序一般不会尝试处理这类错误。

* `Exception` 的子类表示应用程序可能需要处理的异常情况，例如 [`RuntimeException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-runtime-exception/) 和 `IOException`（输入输出异常）。

![异常层次结构 - Throwable 类](throwable.svg){width=700}

许多 `RuntimeException` 源于代码中缺少必要的检查，可以事先预防。Kotlin 的类型系统有助于避免 `NullPointerException` 等常见异常。对于除以零等潜在的运行时错误，编译器也能在某些情况下给出警告。下图展示了 `RuntimeException` 的子类型层次结构：

![`RuntimeException` 的层次结构](runtime-exception.svg){width=700}

## 堆栈跟踪 {id=stack-trace}

_堆栈跟踪_ 是运行时环境生成的调试报告，记录了程序执行到某个位置时的函数调用序列，常用于查找错误或异常的来源。

例如，在 JVM 上运行以下代码时，未捕获的异常会使 JVM 自动打印堆栈跟踪：

```kotlin
fun main() {
//sampleStart    
    throw ArithmeticException("This is an arithmetic exception!")
//sampleEnd    
}
```
{kotlin-runnable="true"}

在 JVM 环境中运行此代码会生成以下输出：

```text
Exception in thread "main" java.lang.ArithmeticException: This is an arithmetic exception!
    at MainKt.main(Main.kt:3)
    at MainKt.main(Main.kt)
```

第一行描述了异常，包含以下信息：

* 异常类型：`java.lang.ArithmeticException`
* 线程：`main`
* 异常消息：`"This is an arithmetic exception!"`

接下来，每个以 `at` 开头的行都代表一个 _堆栈跟踪元素_，也称为 _栈帧_：

* `at MainKt.main (Main.kt:3)` 表示方法名为 `MainKt.main`，执行位置是源文件 `Main.kt` 的第 3 行。
* `at MainKt.main (Main.kt)` 表示调用栈中还有一个来自 `Main.kt` 的 `main()` 方法，此处未列出行号。

## 与 Java、Swift 和 Objective-C 的异常互操作 {id=exception-interoperability-with-java-swift-and-objective-c}

Kotlin 将所有异常都视为非受检异常。从区分受检异常和非受检异常的语言调用 Kotlin 代码时，需要考虑异常处理机制的差异。与 Java、Swift 和 Objective-C 互操作时，可以使用 [`@Throws`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-throws/) 注解。
该注解用于声明函数可能抛出的异常。详情请参阅[从 Java 调用 Kotlin](java-to-kotlin-interop.md#checked-exceptions)和[与 Swift/Objective-C 互操作](native-objc-interop.md#errors-and-exceptions)。
