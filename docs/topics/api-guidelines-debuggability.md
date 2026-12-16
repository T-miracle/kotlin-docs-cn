[//]: # (title: 可调试性)

用户会在你的库提供的功能之上开发自己的功能，难免需要定位并修复错误。开发时，他们可能使用调试器排查问题。到了生产环境，他们可能要借助日志和可观测性工具。以下做法有助于降低调试难度。

## 为有状态的类型提供 toString 方法 {id=provide-a-tostring-method-for-stateful-types}

为每个有状态的类型实现有意义的 `toString` 方法。即使是内部类型，这个方法也应该以易于理解的形式呈现实例的当前内容。

`toString` 的返回值经常会写入日志，因此实现时要考虑安全性，避免返回用户的敏感数据。

库中的不同类型应尽量采用统一的格式描述状态。如果这种格式是 API 契约的一部分，请在文档中明确、完整地说明格式，因为自动化测试套件等工具可能需要解析 `toString` 的输出。

例如，假设一个处理服务订阅的库定义了以下类型。

```kotlin
enum class SubscriptionResultReason {
    Success, InsufficientFunds, IncompatibleAccount
}

class SubscriptionResult(
    val result: Boolean,
    val reason: SubscriptionResultReason,
    val description: String
)
```

如果没有实现 `toString`，直接打印 `SubscriptionResult` 实例几乎得不到有用的信息。

```kotlin
fun main() {
    val result = SubscriptionResult(
       false,
       IncompatibleAccount,
       "Users account does not support this type of subscription"
    )
    
    //prints 'org.example.SubscriptionResult@13221655'
    println(result)
}
```

在调试器里也很难直接看出结果。

![调试器中显示的订阅结果](debugger-result.png){width=500}

只需添加一个简单的 `toString` 实现，两种情况下的输出就都会清楚得多。

```kotlin
//prints 'Subscription failed (reason=IncompatibleAccount, description="Users 
// account does not support this type of subscription")'
override fun toString(): String {
    val resultText = if(result) "succeeded" else "failed"
    return "Subscription $resultText (reason=$reason, description=\"$description\")"
}
```

![实现 toString 后，调试器直接显示订阅结果的内容](debugger-result-tostring.png){width=700}

虽然数据类可以自动生成 `toString` 方法，但出于向后兼容性的考虑，不建议仅为此使用数据类。详见[避免在 API 中使用数据类](api-guidelines-backward-compatibility.md#avoid-using-data-classes-in-your-api)。

`toString` 描述的状态并不限于业务领域的信息。它可以是上例中正在处理的请求的状态、与外部服务的连接是否正常，也可以是某项操作执行过程中的中间状态。

以下面的构建器类型为例。

```kotlin
class Person(
    val name: String?,
    val age: Int?,
    val children: List<Person>
) {
    override fun toString(): String =
        "Person(name=$name, age=$age, children=$children)"
}

class PersonBuilder {
    var name: String? = null
    var age: Int? = null
    val children = arrayListOf<Person>()


    fun child(personBuilder: PersonBuilder.() -> Unit = {}) {
       children.add(person(personBuilder))
    }
    fun build(): Person = Person(name, age, children)
}

fun person(personBuilder: PersonBuilder.() -> Unit = {}): Person = 
    PersonBuilder().apply(personBuilder).build()
```

可以像下图这样使用它。

![构建器的使用示例](halt-breakpoint.png){width=500}

如果程序在上图所示的断点处暂停，调试器显示的信息对排查问题帮助不大。

![程序在断点处暂停时显示的构建器信息](halt-result.png){width=500}

添加一个简单的 `toString` 实现，就能让输出更有用。

```kotlin
override fun toString(): String =
    "PersonBuilder(name=$name, age=$age, children=$children)"
```

此时调试器会显示以下内容。

![实现 toString 后在断点处查看构建器状态](halt-tostring-result.png){width=700}

这样一来，你就能立刻看出哪些字段已经设置了值，哪些还没有。

## 制定异常处理策略并写入文档 {id=adopt-and-document-a-policy-for-handling-exceptions}

如[选择合适的错误处理机制](api-guidelines-consistency.md#choose-the-appropriate-error-handling-mechanism)一节所述，在某些情况下，库适合通过抛出异常来报告错误。你可以为此定义自己的异常类型。

如果库封装了底层 API 以简化其用法，还需要处理依赖项抛出的异常。库可以抑制异常、原样向上传递、将异常转换为另一种类型，或通过其他方式向用户报告错误。

具体选择取决于使用场景。

* 如果用户采用库 A 只是为了更方便地使用库 B，那么库 A 可以考虑原样重新抛出库 B 产生的异常。
* 如果库 B 纯粹是库 A 的内部实现细节，库 A 就不应向用户暴露库 B 特有的异常。

为了让用户能有效地使用你的库，请采用一致的异常处理策略，并在文档中加以说明。这对调试尤为重要。用户应当能从调试器和日志中辨认出哪些异常来自你的库。

异常类型应表明错误的性质，异常携带的数据应有助于用户定位根本原因。一种常见的做法是用库特有的异常包装底层异常，让用户通过 `cause` 访问原始异常。

## 为自定义异常支持协程堆栈跟踪恢复 {id=support-coroutine-stack-trace-recovery-for-custom-exceptions}
<primary-label ref="experimental-general"/>

可以为库中的自定义异常类型添加协程[堆栈跟踪恢复](coroutines-debugging.md#stack-trace-recovery)支持，方便用户调试。这也能让库更好地支持 `kotlinx.coroutines` 和 Kotlin 中的其他异步运行时。

当一个协程通过挂起函数收到另一个协程抛出的异常时，堆栈跟踪恢复机制会创建该异常的副本，并补上调用该挂起函数之前的栈帧。

如果异常的构造函数无参数，或只接受异常消息、异常原因或这两者，`kotlinx.coroutines` 就能自动恢复堆栈跟踪。如果库中的异常类型需要额外的构造参数，例如行号或错误码，请实现 [`StackTraceRecoverable`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines.debug/-stack-trace-recoverable/) 接口。

实现这个接口时，需要重写 [`copyForStackTraceRecovery()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines.debug/-stack-trace-recoverable/copy-for-stack-trace-recovery.html) 函数。在重写的函数中，返回一个新的异常实例，供恢复堆栈跟踪时使用。如果不希望 `kotlinx.coroutines` 复制该异常，则返回 `null`。

`StackTraceRecoverable` 属于 Kotlin 标准库，因此实现该接口不会引入对 `kotlinx.coroutines` 的依赖。

下面的自定义异常在为恢复堆栈跟踪而创建新实例时，会保留 `line` 属性的值。

```kotlin
import kotlin.coroutines.ExperimentalStdlibCoroutineSupportApi
import kotlin.coroutines.debug.StackTraceRecoverable

@OptIn(ExperimentalStdlibCoroutineSupportApi::class)
class FileEditException
// The implementation requires a private constructor
// to pass the cause to the IllegalStateException constructor
private constructor(
    val line: Int,
    private val detail: String,
    cause: Throwable?,
) : IllegalStateException("When editing line $line: $detail", cause),
    // Implements StackTraceRecoverable for stack trace recovery
    StackTraceRecoverable<FileEditException> {

    constructor(line: Int, detail: String) : this(line, detail, null)

    // Copies the line number and message details
    override fun copyForStackTraceRecovery(): FileEditException =
        FileEditException(line, detail, this)
    }

fun main() {
    val original = FileEditException(15, "Unexpected token")

    // Normally, you don't need to call this function directly unless you're testing its behavior
    // The kotlinx.coroutines library invokes it automatically during stack trace recovery
    val copy = original.copyForStackTraceRecovery()

    println(copy.message)
    // When editing line 15: Unexpected token

    println(copy.cause == original)
    // true
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4.20"}

## 下一步 {id=next-step}

下一节将介绍如何提高库的[可测试性](api-guidelines-testability.md)。
