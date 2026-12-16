<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 流)

流表示一系列可异步产生的值。挂起函数一次调用返回一个值，而流可以让你处理随时间推移依次产生的多个值。

可以用流构建 _流处理链_，实现逐步加载数据、响应事件流以及提供订阅式 API 等功能。

流处理链由一系列操作组成，涉及以下角色。

* **发射器**负责产生值。
* **中间操作符**（可选）接收流中的值，对它们执行操作，并返回另一个流。
* **收集器**负责消费流中的值。

下面通过一个简单的示例说明这些角色如何协作。

```kotlin
import kotlinx.coroutines.flow.*

//sampleStart
suspend fun main() {
    // The emitter produces values
    flowOf(0x4B, 0x6F, 0x74, 0x6C, 0x69, 0x6E)
        // The intermediate operator consumes values,
        // applies an operation, and returns another flow
        .map { value -> value.toChar() }
        // The collector consumes the transformed values
        .collect { updatedValue ->
            println("Say '$updatedValue'!")
        }
}
//sampleEnd
```
{kotlin-runnable="true"}

值从发射器流向收集器，也就是从 *上游* 流向 *下游*。中间操作符收集上游流，对其中的值执行操作，并返回一个新的下游流。对于下一个收集器来说，这个下游流又成了它的上游流。

![流由发射器、可选的中间操作符和收集器组成，值从上游流向下游。](flow-upstream-downstream.svg){width=700}

Kotlin 提供以下两类流。

* [**冷流**](#cold-flows)在被收集时才开始产生值。每个收集器都会触发一次全新且独立的执行。
* [**热流**](#hot-flows)的发射过程独立于收集器，所有收集器共享同一条数据流。

> 可以使用 [Turbine 库](https://github.com/cashapp/turbine)测试 Kotlin 流。
> 它可以简化单元测试中对流发射值的收集和断言，也支持测试流正常完成或失败的情况。
>
{style="tip"}

## 冷流 {id="cold-flows"}

与[序列](sequences.md)一样，冷流采用惰性求值。

冷流构建器的代码块只有在收集器开始收集时才会执行。每个新的收集器都会触发流重新执行。

### 创建冷流 {id="create-a-cold-flow"}

使用 [`flow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/flow.html) 构建函数创建冷流。在它的代码块内，用 [`emit()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-flow-collector/emit.html) 向收集器发射值。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

//sampleStart
fun main() {
    // Creates a flow
    val pageFlow = flow {
        for (page in 1..3) {
            println("Loading page $page...")

            // Emits each page as it is loaded
            emit("Page $page")
        }
    }
    println("Creating a cold flow doesn't run it!")
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，`flow()` 构建函数返回一个 [`Flow<T>`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-flow/)，此时还没有执行代码块。冷流定义了如何产生值，只有在[收集它](#collect-a-cold-flow)时才会真正开始产生值。

还可以使用以下函数创建冷流。

* [`flowOf()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/flow-of.html) 根据给定的值创建流。
* [`.asFlow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/as-flow.html) 将已有的可迭代对象（例如区间）转换为流。

下面是一个示例。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

fun main() {
    // Creates a flow from provided values
    val predefinedPageFlow = flowOf("Page 1", "Page 2", "Page 3")
    // Creates a flow from a range
    val generatedPageFlow = (1..3).asFlow()
}
```

### 收集冷流 {id="collect-a-cold-flow"}

使用 [`collect()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/collect.html) 函数收集冷流时，会触发上游流开始发射值。如果向 `collect()` 传入 Lambda 表达式，它会依次接收每个值。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
suspend fun main() {
    withContext(Dispatchers.Default) {
        val pageFlow = flow {
            for (page in 1..3) {
                println("Loading page $page...")
                emit("Page $page")
            }
        }
        // Collects the flow with a lambda that receives each emitted page
        pageFlow.collect { page ->
            println("Processing $page...")
            delay(100.milliseconds)
            println("Done processing $page.")
        }
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

每次调用 `collect()` 都会从头执行整个冷流。如果多个收集器收集同一个冷流，各自的收集过程相互独立。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
suspend fun main() {
    val pageFlow = flow {
        // Reads the name of the current coroutine
        val coroutineName = currentCoroutineContext()[CoroutineName]?.name

        println("Starting emissions in $coroutineName")
        for (page in 1..3) {
            println("Loading page $page in $coroutineName")
            emit("Page $page")
        }
        println("Done emitting in $coroutineName")
    }

    withContext(Dispatchers.Default) {
        // Launches a collector that processes each page slowly
        launch(CoroutineName("a slow coroutine")) {
            pageFlow.collect {
                println("Processing $it slowly")
                delay(100.milliseconds)
                println("Done processing $it slowly")
            }
        }

        // Launches a collector that processes each page quickly
        launch(CoroutineName("a fast coroutine")) {
            pageFlow.collect {
                println("Processing $it quickly")
                delay(10.milliseconds)
                println("Done processing $it quickly")
            }
        }
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，[`CoroutineName`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-name/) 为每个协程指定名称。`CoroutineName` 常用于[调试](coroutine-context-and-dispatchers.md#naming-coroutines-for-debugging)，这里可以帮助我们看出每次收集由哪个收集器执行。

### 流的中间操作符 {id="intermediate-flow-operators"}

中间操作符对上游流执行操作，返回一个新的下游流。这些操作符具有冷流的特性，即使上游是热流，返回的流也要等到被收集时才开始处理值。

[kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines) 库提供了[多种中间操作符](coroutines-flow-operators.md)来转换和处理流。如果内置操作符无法满足需求，也可以自行定义操作符。

下面的示例实现了一个简化版的 [`.map()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/map.html) 操作符，对发射的每个值执行转换。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

//sampleStart
// A simplified custom implementation of the default .map() operator
fun <T, R> Flow<T>.myMap(transform: suspend (value: T) -> R): Flow<R> = flow {
    // Collects values from the upstream flow
    this@myMap.collect { value ->
        // Transforms each collected value and emits the result
        emit(transform(value))
    }
}

suspend fun main() {
    // Creates a flow, applies the custom map operator, and collects the transformed values
    flowOf(1, 2, 3).myMap { 2 * it }.collect {
        println("Collecting $it")
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

#### 在流构建器中调用挂起函数 {id="call-suspending-functions-inside-a-flow-builder"}

与序列不同，在 `flow()` 构建函数的代码块中可以调用挂起函数。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

//sampleStart
suspend fun loadPage(): Int {
    delay(100)
    return 3
}

suspend fun main() {
    flow {
        emit(loadPage())
    }.collect {
        println(it)
        // 3
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

不过，`flow()` 必须在运行其代码块的同一个协程上下文中发射值。不能启动另一个协程来调用 `emit()`，也不能通过 `withContext()` 切换上下文后再发射值。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

//sampleStart
suspend fun main() {
    // This fails with an exception!
    flow {
        // Changes the coroutine context with withContext()
        withContext(Dispatchers.IO) {
            emit('a')
        }
    }.collect {
        println("This never prints")
    }
}
//sampleEnd
```
{kotlin-runnable="true" validate="false"}

这项限制适用于 `flow()` 构建函数。

如果需要让上游流在另一个协程上下文中运行，可以[使用 `.flowOn()` 操作符切换上下文](#change-the-coroutine-context-of-a-cold-flow-with-flowon)。

如果需要从多个协程发射值，可以使用 [`channelFlow()`](#emit-values-concurrently-with-channelflow)。


#### 使用 `.flowOn()` 更改冷流的协程上下文 {id="change-the-coroutine-context-of-a-cold-flow-with-flowon"}

默认情况下，冷流与收集器在同一个协程上下文中运行。

如果希望流在不同的协程上下文中运行，可以使用 [`.flowOn()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/flow-on.html) 操作符。它遵循 *上下文保持* 原则，只改变上游流的协程上下文，下游流仍在调用方的上下文中运行。

在下面的示例中，冷流在一个协程上下文中发射值，在另一个协程上下文中收集值。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

//sampleStart
suspend fun main() {
    withContext(Dispatchers.Default + CoroutineName("downstream")) {
        flow {
            val coroutineName = currentCoroutineContext()[CoroutineName]?.name

            // Emits in the coroutine context applied with .flowOn()
            println("Emitting '1' in $coroutineName")
            // Emitting '1' in upstream
            emit(1)

        // Changes the coroutine context of the upstream flow
        }.flowOn(Dispatchers.IO + CoroutineName("upstream"))
            .collect {
            val coroutineName = currentCoroutineContext()[CoroutineName]?.name

            // Collects in the caller's coroutine context
            println("Collecting '$it' in $coroutineName")
            // Collecting '1' in downstream
        }
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

### 处理流中的异常 {id="handle-exceptions-in-flows"}

发射器和收集器都可能抛出异常。

如果收集流时没有处理异常，异常就会从收集器向上游传播，最终抛给 `collect()` 的调用方。

可以用 `try-catch` 块包裹 `collect()` 调用来处理这些异常。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

class MyFlowException(message: String) : Exception(message)

//sampleStart
suspend fun main() {
    val myFlow = flow {
        try {
            // The emit() function calls the lambda passed to collect()
            emit('a')
        } catch (e: MyFlowException) {
            println("Collector threw $e")

            // Rethrows the downstream exception
            throw e
        }
    }
    // Wraps flow collection in try-catch
    try {
        myFlow.collect {
            // Throws an exception from the collect() lambda
            throw MyFlowException("Can't process '$it'!")
        }
    } catch (e: MyFlowException) {
        println("Flow collection failed with $e")
        // Rethrows the exception to the caller
        throw e
    }
}
//sampleEnd
```
{kotlin-runnable="true" validate="false"}

在本例中，收集器收到 `emit()` 发射的值时抛出异常，`flow()` 构建函数捕获了这个来自下游的异常。

如果在流构建函数内部捕获了收集器抛出的异常，请将它重新抛出。这样可以保持异常透明性，让 `collect()` 的调用方处理该异常。

#### 使用 `.catch()` 操作符处理上游异常 {id="use-the-catch-operator-to-handle-upstream-exceptions"}

要在异常到达收集器之前处理它，请使用 [`.catch()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/catch.html) 操作符。

`.catch()` 可以处理上游流的异常，例如通过 `emit()` 向下游发射一个备用值。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

//sampleStart
suspend fun main() {
    flow {
        emit("a")
        emit("b")

        // Throws an exception from the upstream flow
        throw UnsupportedOperationException(
            "I am tired of listing letters"
        )
    }.catch { upstreamException ->
        println("Upstream completed with $upstreamException!")

        // Emits a fallback value downstream
        emit("Upstream terminated with an exception!")
    }.collect {
        println("Got '$it'")
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，上游流先发射一些值，然后抛出异常。`.catch()` 操作符处理该异常，并发射备用值 `"Upstream terminated with an exception!"`。

如果流在正常运行期间可能抛出一些预期的异常，请在 `.catch()` 中处理可恢复的异常，并重新抛出所有未预期的异常。

下面的示例使用流加载数据并报告进度。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
sealed interface LoadingState {
    sealed interface Terminal: LoadingState
    object Started: LoadingState
    data class Percentage(val percents: Int): LoadingState
    object Failed: Terminal
    object Done: Terminal
}

fun loadBlob(url: String) = flow {
    emit(LoadingState.Started)

    val failureChancePerStep = 1 - java.lang.Math.pow(0.99, 10.0)

    repeat(10) { step ->
        if (Random.nextDouble() < failureChancePerStep)
            throw IOException("Failed to load!")
        emit(LoadingState.Percentage((step + 1) * 10))
        delay(10.milliseconds)
    }
    emit(LoadingState.Done)
}.catch { e ->
    println("Loading data failed with $e")
    if (e is IOException) {
        // Handles an expected exception
        emit(LoadingState.Failed)
    } else {
        // Rethrows unexpected exceptions, so the collect() fails with them
        throw e
    }
}

suspend fun main() {
    loadBlob("https://example.com/").collect {
        println("Got '$it'")
    }
}
//sampleEnd
```
{kotlin-runnable="true" validate="false"}

在本例中，如果加载因预期的异常而失败，`.catch()` 就会调用 `emit()` 发射一个备用状态。对于未预期的异常，请在 `.catch()` 中重新抛出，让 `collect()` 的调用方接收到流未处理的异常。

`.catch()` 操作符不会处理收集器抛出的异常。如果传给 `collect()` 的 Lambda 表达式可能抛出异常，请用 `try-catch` 块包裹 `collect()` 调用来处理。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*

suspend fun main() {
    val myFlow = flow {
        for (char in listOf('a', 'o', '5', 'c')) {
            try {
                emit(char)
            } catch (e: IllegalArgumentException) {
                println("Collector doesn't support character '$char': $e")

                // Rethrows the downstream exception
                throw e
            }
        }
    }.catch { e ->
        // Doesn't run because the exception happens downstream
        println("Upstream threw an exception: $e")
    }

    try {
        myFlow.collect {
            require(!it.isDigit()) { "Digits are not allowed!" }
        }
    } catch (e: IllegalArgumentException) {
        // Handles the exception from the collect() lambda
        println("Flow collection failed with $e")
    }
}
```
{kotlin-runnable="true"}

由于 `collect()` 的 Lambda 表达式位于 `.catch()` 下游，`.catch()` 无法处理它抛出的异常。如果希望用 `.catch()` 处理逐个值执行的代码所抛出的异常，请将这段代码放入 `.catch()` 之前的 [`.onEach()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/on-each.html) 中。

`.onEach()` 会在每个值向下游发射之前执行传入的 Lambda 表达式。如果 `.catch()` 处理了 `.onEach()` 抛出的异常，流就会结束，不会再发射下一个值。

下面是一个示例。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds

suspend fun main() {
    flowOf('a', 'o', '5', 'c')
        // Runs before each value is emitted downstream
        .onEach {
            require(!it.isDigit()) { "Digits are not allowed!" }
            println("Got '$it'")
        }
        .catch { e ->
            println("Caught an exception: $e")
        }
        .collect()
}
```
{kotlin-runnable="true"}

在本例中，`.onEach()` 位于 `.catch()` 上游，因此当 `'5'` 未通过 `require()` 检查时，`.catch()` 能够处理相应的异常。

#### 发生异常后重新启动上游流 {id="restart-the-upstream-flow-after-an-exception"}

有些操作可能因临时故障而失败，例如网络请求遇到连接中断。此时可以使用 [`.retry()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/retry.html) 操作符，在发生异常后重新启动上游流。

`.retry()` 接收异常，如果传入的 Lambda 表达式返回 `true`，就重新开始收集，最多重试指定的次数。例如，`.retry(3)` 在首次尝试失败后，最多重新收集上游流三次。

如果 Lambda 表达式返回 `false`，`.retry()` 会停止重试并重新抛出异常。

> 如果需要更灵活地控制重试逻辑，请使用 [`.retryWhen()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/retry-when.html)。
> 与 `.retry()` 一样，它会接收异常。此外，它还会接收当前尝试的编号，并且可以在重试前发射值。
>
{style="note"}

下面的示例在出现 `IOException` 后最多重试加载三次。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.Duration.Companion.seconds

//sampleStart
sealed interface LoadingState {
    sealed interface Terminal: LoadingState
    object Started: LoadingState
    data class Percentage(val percents: Int): LoadingState
    object Failed: Terminal
    object Done: Terminal
}

fun loadBlob(url: String) = flow {
    emit(LoadingState.Started)

    val failureChancePerStep = 1 - java.lang.Math.pow(0.99, 10.0)

    repeat(10) { step ->
        if (Random.nextDouble() < failureChancePerStep)
            throw IOException("Failed to load!")
        emit(LoadingState.Percentage((step + 1) * 10))
        delay(10.milliseconds)
    }
    emit(LoadingState.Done)
}.retry(3) { e ->
    if (e is IOException) {
        // This is an expected error
        // Waits for one second before retrying
        delay(1.seconds)
        true
    } else {
        // Stops retrying and rethrows unexpected exceptions
        false
    }
}

suspend fun main() {
    loadBlob("https://example.org/").collect {
        println("Got $it")
    }
}
//sampleEnd
```
{kotlin-runnable="true" validate="false"}

### 取消流的收集 {id="flow-cancellation"}

当不再需要结果时，例如请求超时后，可以取消流的收集。

流的收集与调用 `collect()` 的协程关联。取消该协程时，收集随之停止，对上游流的收集也会被取消。

要取消流的收集，请对收集协程的 `Job` 调用 `cancel()`。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
val myFlow = flow {
    var i = 0
    try {
        while (true) {
            println("Emitting $i")
            emit(i)
            println("Emitted $i")
            ++i
            delay(10.milliseconds)
        }
    } catch (e: Throwable) {
        println("Upstream finished with $e")
        throw e
    }
}

suspend fun main() {
    coroutineScope {
        val job = launch {
            try {
                myFlow.collect {
                    println("Processing $it")
                    delay(5.milliseconds)
                }
            } catch (e: Throwable) {
                println("Collection finished with $e")
                throw e
            }
        }
        delay(100.milliseconds)

        // Cancels the coroutine that collects the flow
        job.cancel()
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

收集器也可以通过抛出 `CancellationException` 来取消上游流，再由相应的操作符捕获这个异常，让收集协程保持活动状态。

[`.take()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/take.html) 操作符利用这种行为在收集到指定数量的值后停止收集。例如，`.take(3)` 只收集上游流的前三个值，然后取消对它的收集。

下面的示例使用简化版的 `.take()` 操作符。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
// Defines a simplified version of the default .take() operator
fun <T> Flow<T>.myTake(count: Int): Flow<T> = flow {
    require(count > 0)
    val cancellationException = CancellationException()
    var elementsRemaining = count
    try {
        this@myTake.collect {
            emit(it)
            --elementsRemaining
            if (elementsRemaining == 0) {
                // Cancels the upstream flow after the requested number of values
                throw cancellationException
            }
        }
    } catch (e: Throwable) {
        if (e === cancellationException) {
            // Handles the CancellationException used to cancel the upstream flow
            // Completes the flow after the set number of values in .myTake()
        } else {
            // Rethrows unexpected exceptions
            throw e
        }
    }
}

suspend fun main() {
    (0..1000).asFlow().myTake(3).collect {
        println("Got $it")
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，`.myTake()` 持续转发上游流的值，直到发射完指定数量的值。随后它抛出 `CancellationException` 来取消上游流。

### 使用 `channelFlow()` 并发发射值 {id="emit-values-concurrently-with-channelflow"}

如果只需在单个协程中发射值，使用 `flow()` 构建函数既简单又高效。如果要从多个协程并发地向同一个流发射值，请使用 [`channelFlow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/channel-flow.html) 构建函数。它适合需要逐步报告结果的并发任务，例如从多个来源加载数据。

`channelFlow()` 构建函数创建一个冷流，借助[通道](channels.md)让多个协程发送值。在构建器的代码块中，使用 [`send()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-send-channel/send.html) 代替 `emit()` 产生值。

下面的示例使用 `channelFlow()` 实现简化版的 [`.merge()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/merge.html) 操作符，并发收集两个流，然后重新发射收到的值。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
// Defines a simplified version of the default .merge() operator
fun <T> Flow<T>.myMerge(other: Flow<T>): Flow<T> = channelFlow {
    // CoroutineScope and SendChannel are available as receivers here
    // Launches a coroutine that collects the receiver flow
    launch {
        // Collects the receiver flow
        this@myMerge.collect {
            send(it)
        }
    }
    launch {
        // Launches a coroutine that collects the other flow
        other.collect {
            // Calls SendChannel.send
            send(it)
        }
    }
}

suspend fun main() {
    val flow1 = (0..3).asFlow().onEach { delay(20.milliseconds) }
    val flow2 = (6..9).asFlow().onEach { delay(50.milliseconds) }
    flow1.myMerge(flow2).collect { println(it) }
}
//sampleEnd
```
{kotlin-runnable="true"}

`channelFlow()` 使用缓冲通道。生产者可以提前发送值，直到缓冲区被填满。默认情况下，缓冲区最多容纳 64 个值。缓冲区满后，生产者会挂起，等待缓冲区腾出空间。

通过 [`.buffer()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/buffer.html) 可以更改缓冲区容量。例如，`.buffer(12)` 允许生产者比收集器最多领先 12 个值，而 `.buffer(0)` 会移除缓冲区，此时每个值都要等收集器能接收时才能发送。

下面是一个示例。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
suspend fun main() {
    val oneHundredNumbers = channelFlow {
        repeat(100) {
            println("Sending $it")
            send(it)
        }
    }

    // Uses the default buffer capacity
    oneHundredNumbers.collect {
        println("Processing $it")
        delay(10.milliseconds)
    }

    // Removes the buffer so sending and processing interleave from the start
    oneHundredNumbers.buffer(0).collect {
        println("Processing $it")
        delay(10.milliseconds)
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，`oneHundredNumbers` 流使用默认的缓冲区容量，`oneHundredNumbers.buffer(0)` 流则没有缓冲区。

使用默认容量时，生产者可以快速发送值，直到缓冲区被填满。随后 `send()` 会挂起，等待缓冲区腾出空间，这时 `Sending` 和 `Processing` 消息开始交替出现。

使用 `.buffer(0)` 时，每次调用 `send()` 都要等收集器准备好接收该值，因此 `Sending` 和 `Processing` 从一开始就会交替出现。

## 热流 {id="hot-flows"}

热流是独立于收集器发射值的共享流。即使没有活动的收集器，它仍然可以发射值。多个收集器可以从已经运行的流中收集同一批值，无需分别启动新的执行过程。

热流的收集器称为 *订阅者*。

如果应用中的多个部分需要响应同一系列更新，例如收到聊天消息、用户执行操作或界面状态发生变化，就可以使用热流。

Kotlin 提供两种热流。

* [`SharedFlow`](#create-a-sharedflow) 向多个订阅者广播值，适合广播陆续发生的事件，例如消息或通知。
* [`StateFlow`](#create-a-stateflow) 是始终保存最新状态值的特殊 `SharedFlow`，适合表示随时间变化的状态，例如界面状态。

### 创建 `SharedFlow` {id="create-a-sharedflow"}

[`SharedFlow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-shared-flow/) 是一种热流，会将陆续发射的值广播给订阅者。

使用 [`MutableSharedFlow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-mutable-shared-flow.html) 函数可以创建 `SharedFlow`。

`MutableSharedFlow` 提供了发射值的函数。如果直接公开它，类外部的代码也能向流中发射值。

为防止外部代码发射值，可以将可变流保存在私有的[幕后属性](properties.md#backing-properties)中，再通过 [`.asSharedFlow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/as-shared-flow.html) 函数公开只读的 `SharedFlow`。要向订阅者发射值，请在 `MutableSharedFlow` 上调用 `emit()`。

```kotlin
data class Message(
    val senderId: Int,
    val time: Instant,
    val text: String,
)

class Chatroom {
    // Stores the SharedFlow in a private backing property
    private val _messages = MutableSharedFlow<Message>()

    // Exposes a read-only SharedFlow to subscribers
    val messages: SharedFlow<Message>
        get() = _messages.asSharedFlow()

    suspend fun sendMessageToEveryone(message: Message) {
        // Emits the message to subscribers
        _messages.emit(message)
    }
}
```

与收集冷流一样，可以使用 `collect()` 函数收集 `SharedFlow` 中的值。

还可以配置 `SharedFlow`，让它立即向新订阅者重放先前发射的值。重放缓存类似于一个小型历史缓冲区，用来保存最近发射的固定数量的值。

通过 `MutableSharedFlow()` 的 `replay` 参数，可以设置新订阅者会收到多少个先前发射的值。

```kotlin
// Sets the number of already emitted messages new subscribers receive on subscription
const val MESSAGES_TO_REMEMBER = 10

class Chatroom {
    private val _messages = MutableSharedFlow<Message>(

        // Replays the set amount of last emitted messages to new subscribers
        replay = MESSAGES_TO_REMEMBER
    )

    val messages: SharedFlow<Message>
        get() = _messages.asSharedFlow()

    suspend fun sendMessageToEveryone(message: Message) {
        // Emits the message to subscribers of the messages flow
        _messages.emit(message)
    }
}
```

热流的收集不会自行结束，因此不再需要收集时，必须[取消负责收集的协程](#cancel-hot-flows)。

> 热流本身没有关闭或取消操作。
> 取消收集只会让相应的订阅者停止收集。
> 要停止发射新值，请取消为热流产生值的协程或作用域。
>
{style="note"}

下面的示例用 `SharedFlow` 模拟聊天室。每条新消息都会发送给当前的活动订阅者，稍后加入的订阅者还能收到重放的近期消息。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.random.*
import java.io.IOException
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.*

data class Message(
    val senderId: Int,
    val time: Instant,
    val text: String,
)

// Sets the number of already emitted messages that new subscribers receive on subscription
const val MESSAGES_TO_REMEMBER = 10

class Chatroom {
    // Stores the SharedFlow in a private backing property
    private val _messages = MutableSharedFlow<Message>(

        // Replays the set amount of last emitted messages to new subscribers
        replay = MESSAGES_TO_REMEMBER
    )

    // Exposes a read-only SharedFlow to subscribers
    val messages: SharedFlow<Message>
        get() = _messages.asSharedFlow()


    // Emits the message to subscribers
    suspend fun sendMessageToEveryone(message: Message) {
        _messages.emit(message)
    }
}

suspend fun main() {
    val nUsers = 3
    val chatroom = Chatroom()
    withContext(Dispatchers.Default) {
        // Starts a message reader for each user
        val messageReaders = List(nUsers) { userId ->
            // Starts collection before messages are emitted
            launch(start = CoroutineStart.UNDISPATCHED) {
                chatroom.messages.collect { message ->
                    println("User $userId received $message")
                }
            }
        }
        // Sends a greeting from each user
        repeat(nUsers) { userId ->
            chatroom.sendMessageToEveryone(
                Message(
                    userId,
                    Clock.System.now(),
                    "Hello from $userId!"
                )
            )
        }
        // Delays to make sure people have enough time to chat
        delay(100.milliseconds)
        // Cancels readers because SharedFlow collection doesn't finish by itself
        messageReaders.forEach { it.cancel() }
    }

}
```
{kotlin-runnable="true"}

在本例中，[`CoroutineStart.UNDISPATCHED`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-start/-u-n-d-i-s-p-a-t-c-h-e-d/) 会立即启动每个收集协程。

这样就能确保在 `sendMessageToEveryone()` 发射消息之前，每个协程都已执行到 `collect()`，订阅了 `messages` 并挂起等待。否则，收集协程可能启动得较晚，如果重放缓存太小，就会错过早先发射的消息。

#### 使用显式幕后字段公开热流 {id="use-explicit-backing-fields-to-expose-hot-flows"}
<primary-label ref="experimental-opt-in"/>

可以使用[显式幕后字段](whatsnew23.md#explicit-backing-fields)公开只读的 `SharedFlow`，同时在类内部保留可变的幕后字段。

使用显式幕后字段时，在 `field` 声明中定义实现类型。在类内部，编译器会将属性智能转换为幕后字段的类型，因此可以直接调用 `emit()`，无需另行声明私有幕后属性。

> 显式幕后字段不会创建 `.asSharedFlow()` 提供的只读包装对象。
> 只有在无需担心调用方将公开的流向下转型时，才应使用这种方式。
>
{style="warning"}

下面是一个示例。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.Clock
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.ExperimentalTime
import kotlin.time.Instant

data class Message(
    val senderId: Int,
    val time: Instant,
    val text: String,
)

const val MESSAGES_TO_REMEMBER = 10

//sampleStart
class Chatroom {
    // Exposes a read-only SharedFlow with a mutable backing field
    val messages: SharedFlow<Message>
        field = MutableSharedFlow<Message>(
            replay = MESSAGES_TO_REMEMBER
        )

    suspend fun sendMessageToEveryone(message: Message) {
        // Emits through the mutable backing field inside Chatroom
        messages.emit(message)
    }
}
//sampleEnd

suspend fun main() {
    val nUsers = 3
    val chatroom = Chatroom()

    withContext(Dispatchers.Default) {
        val messageReaders = List(nUsers) { userId ->
            launch(start = CoroutineStart.UNDISPATCHED) {
                chatroom.messages.collect { message ->
                    println("User $userId received $message")
                }
            }
        }

        repeat(nUsers) { userId ->
            chatroom.sendMessageToEveryone(
                Message(
                    senderId = userId,
                    time = Clock.System.now(),
                    text = "Hello from $userId!"
                )
            )
        }

        delay(100.milliseconds)
        messageReaders.forEach { it.cancel() }
    }
}
```
{kotlin-runnable="true"}

### 创建 `StateFlow` {id="create-a-stateflow"}

[`StateFlow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-state-flow/) 是一种保存单个状态值的热流。当新值取代当前值时，它会发射更新。新订阅者一开始收集就会收到当前值，之后会随状态变化收到新值。

可以用 `StateFlow` 表示随时间变化的状态，例如加载进度、界面状态或对象状态。

要创建 `StateFlow`，请调用 [`MutableStateFlow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-mutable-state-flow.html) 函数并传入初始值。

```kotlin
// Creates a MutableStateFlow with LoadingState.Started as the initial value
val result = MutableStateFlow<LoadingState>(LoadingState.Started)
```

要设置当前状态，请使用 [`value`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-mutable-state-flow/value.html) 属性。

```kotlin
fun loadBlob(url: String): StateFlow<LoadingState> {
    val result = MutableStateFlow<LoadingState>(LoadingState.Started)

    DownloadManager.startLoading(
        url,
        onPercentageLoaded = { percentage ->
            // Replaces the current state with the latest progress
            result.value = LoadingState.Percentage(percentage)
        },
        onCompletion = {
            // Replaces the current state with the completion state
            result.value = LoadingState.Done
        },
        onFailure = {
            // Replaces the current state with the failure state
            result.value = LoadingState.Failed
        }
    )
}
```

> 给 `value` 赋值会以线程安全的方式替换当前状态，但读取旧值再据此更新 `value` 的整个过程并不具有原子性。
> 如果新状态依赖于旧状态，请改用 `.update()`。
>
{style="note"}

与 `MutableSharedFlow` 类似，`MutableStateFlow` 也提供发射更新的 API。如果直接公开这个对象，即便将它声明为只读类型，接收方仍能将它向下转型为 `MutableStateFlow` 并更新状态。

要避免这种情况，请使用 [`.asStateFlow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/as-state-flow.html) 函数将可变流作为只读的 `StateFlow` 公开。

```kotlin
fun loadBlob(url: String): StateFlow<LoadingState> {
    val result = MutableStateFlow<LoadingState>(LoadingState.Started)

    DownloadManager.startLoading(
        url,
        onPercentageLoaded = { percentage ->
            result.value = LoadingState.Percentage(percentage)
        },
        onCompletion = {
            result.value = LoadingState.Done
        },
        onFailure = {
            result.value = LoadingState.Failed
        }
    )

    // Exposes the loading state as a read-only StateFlow
    return result.asStateFlow()
}
```

下面的示例使用 `StateFlow` 报告基于回调的 API 提供的加载进度。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.*
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.Duration.Companion.seconds
import kotlin.io.encoding.*
import java.io.IOException
import kotlin.random.Random

//sampleStart
sealed interface LoadingState {
    sealed interface Terminal: LoadingState
    object Started: LoadingState
    data class Percentage(val percents: Int): LoadingState
    object Failed: Terminal
    object Done: Terminal
}

fun loadBlob(url: String): StateFlow<LoadingState> {
    // Creates a mutable StateFlow with the initial loading state
    val result = MutableStateFlow<LoadingState>(LoadingState.Started)
    DownloadManager.startLoading(
        url,
        onPercentageLoaded = { percentage ->
            // Replaces the current state with the latest progress
            result.value = LoadingState.Percentage(percentage)
        },
        onCompletion = {
            // Replaces the current state with the completion state
            result.value = LoadingState.Done
        },
        onFailure = {
            // Replaces the current state with the failure state
            result.value = LoadingState.Failed
        }
    )
    // Exposes the loading state as a read-only StateFlow
    return result.asStateFlow()
}

// Defines a callback-based API that downloads data asynchronously
object DownloadManager {
    // Starts loading the url asynchronously
    fun startLoading(
        url: String,
        onPercentageLoaded: (Int) -> Unit,
        onCompletion: () -> Unit,
        onFailure: (Throwable) -> Unit
    ) {
        // Uses GlobalScope for illustrative purposes only,
        // to keep this example self-contained
        GlobalScope.launch {
            val failureChancePerStep = 1 - java.lang.Math.pow(0.99, 10.0)

            repeat(10) { step ->
                if (Random.nextDouble() < failureChancePerStep) {
                    onFailure(IOException("Failed to load!"))
                    return@launch
                }
                onPercentageLoaded((step + 1) * 10)
                delay(10.milliseconds)
            }
            onCompletion()
        }
    }
}

suspend fun main() {
    loadBlob("https://example.com/").onEach { state ->
        when (state) {
            is LoadingState.Started -> {
                // Waits for progress updates
            }
            is LoadingState.Percentage ->
                println("Loaded ${state.percents}...")
            is LoadingState.Failed ->
                println("Loading failed.")
            is LoadingState.Done ->
                println("Finished loading!")
        }
    }.takeWhile { it !is LoadingState.Terminal }.collect()
}
//sampleEnd
```
{kotlin-runnable="true"}

> 示例中使用 [`GlobalScope`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-global-scope/) 只是为了简化基于回调的 API。
> 在自己的应用中，请将 `CoroutineScope` 传给启动任务的函数（例如本例中的 `startLoading()`），然后在该作用域中启动协程，以便调用方在不再需要任务时取消它。
>
{style="note"}

由于 `StateFlow` 是热流，收集不会自行结束。本例使用 `.takeWhile()` 操作符，在加载进入终止状态时停止收集。

只有新值与当前值不相等时，`StateFlow` 才会发射更新。

> 应避免在 `StateFlow` 中存储可变对象。
> 直接修改对象本身不会替换当前值，因此收集器不会收到更新。
>
{style="warning"}

也可以根据当前状态计算新状态，再更新 `StateFlow`。请使用 [`.update()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/update.html) 函数执行这种更新。`.update()` 会以原子方式更新值，特别适合多个协程同时更新同一个 `MutableStateFlow` 的情况。

> 如果只需要更新共享值，无需持续观察状态变化，可以使用 Kotlin 原子操作 API，例如 [`AtomicInt`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/-atomic-int/) 或 [`AtomicReference`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/-atomic-reference/)。
>
{style="note"}

下面的示例将点赞数存储在 `StateFlow` 中，每次根据上一个状态计算新状态。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.*
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.Duration.Companion.seconds
import kotlin.io.encoding.*
import java.io.IOException
import kotlin.random.Random

//sampleStart
class Post(val id: Long) {
    // Stores the current number of likes as a StateFlow
    private val _numberOfLikes = MutableStateFlow<Int>(
        // Sets the initial number of likes
        0
    )

    // Exposes a read-only StateFlow with the current number of likes
    val numberOfLikes: StateFlow<Int>
        get() = _numberOfLikes.asStateFlow()


    // Adds a like
    fun like() {
        // Increments the number of likes atomically for concurrent and multithreaded calls
        _numberOfLikes.update { it + 1 }
    }
}

suspend fun drawUpdatedNumberOfLikes(likes: Int) {
    // Displays the latest number of likes
    println("${Clock.System.now()}: the number of likes is $likes")
}

suspend fun main() {
    withContext(Dispatchers.Default) {
        val post = Post(15)
        val notifyingJob = launch {
            post.numberOfLikes.collect {
                drawUpdatedNumberOfLikes(it)
            }
        }
        // Simulates users who like the post
        coroutineScope {
            repeat(10) {
                launch {
                    delay(Random.nextInt(100).milliseconds)
                    post.like()
                }
            }
        }
        // Cancels collection after all simulated users finish
        notifyingJob.cancelAndJoin()
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，`.update()` 以原子方式增加点赞数，避免多个协程同时调用 `like()` 时丢失更新。

#### 在 `StateFlow` 中存储累积状态 {id="store-accumulated-state-in-a-stateflow"}

有时，订阅者需要获取历次发射的累积结果，单独一个最新值无法满足需求。

例如，聊天室可以将完整的消息历史记录作为一个状态值。新用户加入聊天室时，先收到当前的消息历史记录。之后每当新消息到达，用户就会继续收到更新。

可以用 `StateFlow` 表示这种行为。

具体做法是使用 `StateFlow<List<Message>>` 将完整的消息历史记录存储为当前值。相比之下，`SharedFlow<Message>` 会把每条聊天消息作为独立事件广播。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.*
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.Duration.Companion.seconds
import kotlin.io.encoding.*
import java.io.IOException
import kotlin.random.Random

//sampleStart
data class Message(
    val senderId: Int,
    val time: Instant,
    val text: String,
)

class Chatroom {
    // Stores the full message history
    private val _messageHistory = MutableStateFlow<List<Message>>(emptyList())

    // Exposes a read-only StateFlow with the current message history
    val messageHistory: StateFlow<List<Message>>
        get() = _messageHistory.asStateFlow()

    // Sends a message to all subscribers of the messageHistory flow
    suspend fun sendMessageToEveryone(message: Message) {
        // Adds the new message to the current history atomically
        _messageHistory.update {
            it + message
        }
    }
}

suspend fun main() {
    val nUsers = 3
    val chatroom = Chatroom()
    withContext(Dispatchers.Default) {
        // Starts a message reader for each user
        val messageReaders = List(nUsers) { userId ->
            launch(start = CoroutineStart.UNDISPATCHED) {
                chatroom.messageHistory.collect { currentHistory ->
                    println("User $userId sees the history as $currentHistory")
                }
            }
        }
        // Sends a greeting from each user
        repeat(nUsers) { userId ->
            chatroom.sendMessageToEveryone(
                Message(
                    userId,
                    Clock.System.now(),
                    "Hello from $userId!"
                )
            )
        }
        // Delays to make sure users have enough time to receive updates
        delay(100.milliseconds)
        // Cancels readers because StateFlow collection doesn't finish by itself
        messageReaders.forEach { it.cancel() }
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，`messageHistory` 将包含所有历史消息的列表保存为当前状态。发送新消息时，`.update()` 根据原有记录创建一个包含新消息的列表，并以原子方式更新状态。

> 如果每次更新不可变集合都创建一个新集合，更新耗时可能会随着集合增大而增加。
> 可以用处于[实验阶段](components-stability.md#stability-levels-explained)的 [`kotlinx.collections.immutable`](https://github.com/Kotlin/kotlinx.collections.immutable) 库创建持久化集合，提高不可变集合的更新效率。
>
{style="tip"}

由于 `messageHistory` 是 `StateFlow`，订阅者一开始收集就会收到当前的消息历史记录。之后，每当有新消息发出并改变聊天记录时，订阅者就会收到新的列表。

### 将冷流转换为热流 {id="convert-cold-flows-to-hot-flows"}

冷流会为每个收集器单独执行上游操作。如果多个订阅者需要共享同一次上游收集产生的值，可以把冷流转换为热流。

下面通过简化版的 `.shareIn()` 演示这一思路。它只收集一次冷流，将收到的值发射到 `MutableSharedFlow` 中，再将其作为只读的 `SharedFlow` 公开。

```kotlin
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.*

fun <T> Flow<T>.simpleShareIn(scope: CoroutineScope): SharedFlow<T> {
    val sharedFlow = MutableSharedFlow<T>()
    scope.launch {
        this@simpleShareIn.collect {
            sharedFlow.emit(it)
        }
    }
    return sharedFlow.asSharedFlow()
}

suspend fun main() {

}
```

在本例中，`simpleShareIn()` 会在给定的作用域中启动新协程。要停止收集上游流，请[取消运行收集协程的作用域](#cancel-hot-flows)。

如果上游流抛出异常，收集协程就会失败。可以在共享流之前使用 `.catch()` 或 `.retry()` 等操作符，及时[处理上游异常](#handle-exceptions-in-hot-flows)，避免收集协程失败。

内置的 [`.shareIn()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/share-in.html) 函数封装了这种用法，无需自己创建 `MutableSharedFlow`。它还提供了控制上游收集何时开始和停止，以及新订阅者能收到多少个历史值的选项。

使用内置的 `.shareIn()` 函数时，请提供以下参数。

* 用于收集上游流的协程作用域。
* 控制何时开始和停止收集上游流的 [`SharingStarted`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-sharing-started/) 策略。
   例如，[`SharingStarted.Eagerly`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-sharing-started/-companion/-eagerly.html) 会立即在指定作用域中启动上游收集，无需等待订阅者开始收集。
* 可选参数 `replay`，控制新订阅者会收到多少个先前发射的值。

`.shareIn()` 会在指定的协程作用域中收集上游流，并向订阅者广播上游发射的值。

下面的示例用 `.shareIn()` 将冷流转换为热流，让多个订阅者共享序列化后的聊天消息。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.*
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.Duration.Companion.seconds
import kotlin.io.encoding.*
import java.io.IOException
import kotlin.random.Random

//sampleStart
data class Message(
    val senderId: Int,
    val time: Instant,
    val text: String,
)

class Chatroom {
    // Stores the message flow
    private val _messages = MutableSharedFlow<Message>()

    // Exposes a read-only SharedFlow with emitted messages
    // New subscribers don't receive already emitted messages
    val messages: SharedFlow<Message>
        get() = _messages.asSharedFlow()

    // Sends a message to all subscribers of the messages flow
    suspend fun sendMessageToEveryone(message: Message) {
        _messages.emit(message)
    }
}

suspend fun main() {
    val nUsers = 3
    val chatroom = Chatroom()
    withContext(Dispatchers.Default) {
        // Creates a child scope of the currently running coroutine
        val derivedFlowsScope = CoroutineScope(
            currentCoroutineContext() + Job(currentCoroutineContext()[Job])
        )
        // Shares serialized messages between subscribers
        val serializedMessages: SharedFlow<String> =
            chatroom
                .messages
                .map {
                    // Serializes each message once for the shared flow
                    "senderId: ${it.senderId}, time: ${it.time}, text: " +
                        Base64.Default.encode(it.text.encodeToByteArray())
                }
                .shareIn(
                    // Starts the sharing coroutine in this scope.
                    // The upstream flow, including .map(), runs in that coroutine
                    derivedFlowsScope,

                    // Starts collecting the upstream flow immediately,
                    // before the first subscriber appears
                    SharingStarted.Eagerly,

                    // Doesn't replay previous serialized messages to new subscribers
                    replay = 0,
                )

        // Starts a message reader for each user
        val messageReaders = List(nUsers) { userId ->
            launch(start = CoroutineStart.UNDISPATCHED) {
                serializedMessages.collect { serializedMessage ->
                    println("User $userId observes the message $serializedMessage")
                }
            }
        }
        // Sends a greeting from each user
        repeat(nUsers) { userId ->
            chatroom.sendMessageToEveryone(
                Message(
                    userId,
                    Clock.System.now(),
                    "Hello from $userId!"
                )
            )
        }
        // Delays to make sure users have enough time to receive updates
        delay(100.milliseconds)
        // Cancels readers because SharedFlow collection doesn't finish by itself
        messageReaders.forEach { it.cancel() }
        // Cancels the scope that runs the derived hot flow
        derivedFlowsScope.cancel()
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，[`.map()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/map.html) 操作符创建了一个对每条消息进行序列化的冷流。如果没有 `.shareIn()`，每个收集器都会单独执行序列化。`.shareIn()` 让订阅者共享同一次上游收集，因此每条消息只需序列化一次，就能与所有订阅者共享。

由于 `SharingStarted.Eagerly` 会立即启动上游收集，一旦调用 `.shareIn()`，得到的热流就会开始收集 `chatroom.messages`。

同样，可以使用 [`.stateIn()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/state-in.html) 函数将冷流转换为 `StateFlow`。

与 `.shareIn()` 不同，这里使用的 `.stateIn()` 重载需要传入初始值，因为 `StateFlow` 必须始终有一个当前值。

下面是一个示例。

```kotlin
val lastUpdateFlow: StateFlow<Instant?> =
    chatroom
        .messageHistory
        .map { currentHistory -> currentHistory.lastOrNull()?.time }
        .stateIn(
            // Starts the sharing coroutine in this scope
            // The upstream flow, including .map(), runs in that coroutine
            derivedFlowsScope,

            // Starts collecting when the first subscriber appears
            // and stops when the last subscriber disappears
            SharingStarted.WhileSubscribed(),
            // Sets the initial state before the first upstream emission
            null,
        )
```

### 取消热流的收集 {id="cancel-hot-flows"}

取消一个订阅者不会让热流停止。

取消收集热流的协程时，只有相应的订阅者会停止收集。热流仍然可以向其他订阅者发射值，负责产生这些值的协程也可以继续运行。

热流本身没有取消操作。要停止产生新值，请取消为热流产生值的协程或作用域。

使用 `.shareIn()` 或 `.stateIn()` 扩展函数创建的热流可以持续收集上游流，直到共享协程被取消。要停止收集上游流，请取消运行共享协程的作用域。

> 也可以使用 [`SharingStarted.WhileSubscribed()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-sharing-started/-companion/-while-subscribed.html) 在没有订阅者时自动停止上游收集。
>
{style="tip"}

下面的示例取消传给 `.stateIn()` 的作用域，让派生的热流停止收集新值。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.*
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.Duration.Companion.seconds
import kotlin.io.encoding.*
import java.io.IOException
import kotlin.random.Random

data class Message(
    val senderId: Int,
    val time: Instant,
    val text: String,
)

class Chatroom {
    // Stores the message history
    private val _messageHistory = MutableStateFlow<List<Message>>(emptyList())

    // Exposes a read-only StateFlow with the current message history
    val messageHistory: StateFlow<List<Message>>
        get() = _messageHistory.asStateFlow()

    // Sends a message to all subscribers of the messageHistory flow
    suspend fun sendMessageToEveryone(message: Message) {
        _messageHistory.update {
            it + message
        }
    }
}

//sampleStart
suspend fun main() {
    val chatroom = Chatroom()
    withContext(Dispatchers.Default) {
        // Creates a child scope of the currently running coroutine
        val derivedFlowsScope = CoroutineScope(
            currentCoroutineContext() + Job(currentCoroutineContext()[Job])
        )
        val totalMessages = chatroom.messageHistory
            .map { currentHistory ->
                currentHistory.size
            }.onEach {
                println("There are currently $it messages")
            }.stateIn(
                // Starts the sharing coroutine in this scope
                derivedFlowsScope
            )
        // Updates messageHistory
        chatroom.sendMessageToEveryone(
            Message(0, Clock.System.now(), "We are shutting down soon!")
        )
        delay(100.milliseconds)
        // Cancels the scope that runs the derived hot flow
        derivedFlowsScope.cancel()
        // Updates messageHistory, but totalMessages no longer receives the update
        chatroom.sendMessageToEveryone(
            Message(0, Clock.System.now(), "We have shut down.")
        )
        println("Last collected history size: ${totalMessages.value}")
        println("Actual history size: ${chatroom.messageHistory.value.size}")
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，调用 `derivedFlowsScope.cancel()` 后，`totalMessages` 就会停止从 `messageHistory` 收集更新。

调用 `sendMessageToEveryone()` 的协程没有被取消，所以该函数仍能更新 `messageHistory`。因此，`totalMessages.value` 保持最后一次收集时的列表大小，而 `chatroom.messageHistory.value.size` 会显示实际的消息数量。

### 处理热流中的异常 {id="handle-exceptions-in-hot-flows"}

对于[冷流](#handle-exceptions-in-flows)，如果没有先用 `.catch()` 等操作符处理上游异常，异常就会传播到 `collect()` 的调用方。

热流不会将生产者的异常传播给订阅者。如果向 `MutableSharedFlow` 发射值或更新 `MutableStateFlow` 的代码抛出异常，请在运行这段代码的协程中处理它。如果订阅者在收集时抛出异常，请在收集协程中处理。

使用 `.shareIn()` 或 `.stateIn()` 扩展函数创建的热流会在共享协程中收集上游流。如果上游流抛出异常，共享协程就会因异常而结束。

```kotlin
import kotlinx.coroutines.flow.*
import kotlinx.coroutines.*

//sampleStart
suspend fun main() {
    withContext(Dispatchers.Default) {
        launch {
            flow<Int> {
                error("An upstream failure")
            }.stateIn(
                this@launch
            )
        }
    }
}
//sampleEnd
```
{kotlin-runnable="true" validate="false"}

失败后，可以[重新开始收集上游流](#restart-the-upstream-flow-after-an-exception)。为此，请将 `.retry()` 操作符放在 `.shareIn()` 或 `.stateIn()` 之前。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.flow.*
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
suspend fun main() {
    coroutineScope {
        launch {
            var currentAttempt = 0

            val stateFlow = flow {
                delay(10.milliseconds)

                if (currentAttempt++ < 5) {
                    println("An error happened!")
                    error("An upstream failure")
                } else {
                    println("Success.")
                    emit(10)
                }
            }
                // Restarts the upstream flow after recoverable failures
                .retry(retries = 5)
                .stateIn(
                    // Starts the sharing coroutine in this scope
                    this@launch
                )

            stateFlow.collect {
                println("Observed $it")

                // Cancels collection and the sharing coroutine
                this@launch.cancel()
            }
        }
    }
}
//sampleEnd
```
{kotlin-runnable="true"}

在本例中，流先失败五次才发射一个值。由于 `.retry()` 在 `.stateIn()` 之前执行，每次上游失败都会在影响共享协程之前得到处理。

上游流发射 `10` 后，收集协程收到这个值并取消自身。由于它同时也是共享协程的父协程，派生的热流也就停止了。
