<!--- TEST_NAME ComposingGuideTest -->
<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 组合挂起函数)

本节介绍组合挂起函数的几种方式。

## 默认按顺序执行 {id="sequential-by-default"}

假设我们在别处定义了两个挂起函数，分别用于调用远程服务或执行某项计算。为简化示例，这里只让每个函数延迟一秒来模拟实际工作。

```kotlin
suspend fun doSomethingUsefulOne(): Int {
    delay(1000L) // pretend we are doing something useful here
    return 13
}

suspend fun doSomethingUsefulTwo(): Int {
    delay(1000L) // pretend we are doing something useful here, too
    return 29
}
```

如果需要 _按顺序_ 调用这两个函数，先调用 `doSomethingUsefulOne`，_然后_ 调用 `doSomethingUsefulTwo`，最后计算两个结果之和，该怎么做？在实际应用中，我们可能需要根据第一个函数的结果决定是否调用第二个函数，或决定如何调用它。

像平常一样依次调用即可。协程中的代码和普通代码一样，默认按 _顺序_ 执行。下面的示例通过测量两个挂起函数的总执行时间来说明这一点。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*
import kotlin.system.*

fun main() = runBlocking<Unit> {
//sampleStart
    val time = measureTimeMillis {
        val one = doSomethingUsefulOne()
        val two = doSomethingUsefulTwo()
        println("The answer is ${one + two}")
    }
    println("Completed in $time ms")
//sampleEnd    
}

suspend fun doSomethingUsefulOne(): Int {
    delay(1000L) // pretend we are doing something useful here
    return 13
}

suspend fun doSomethingUsefulTwo(): Int {
    delay(1000L) // pretend we are doing something useful here, too
    return 29
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-compose-01.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-compose-01.kt).
>
{style="note"}

输出类似如下。

```text
The answer is 42
Completed in 2017 ms
```

<!--- TEST ARBITRARY_TIME -->

## 使用 async 并发执行 {id="concurrent-using-async"}

如果 `doSomethingUsefulOne` 和 `doSomethingUsefulTwo` 之间没有依赖关系，就可以用 [async] 让它们 _并发_ 执行，更快地得到结果。
 
[async] 和 [launch] 都会启动一个独立的轻量级协程，与其他协程并发执行。区别在于，`launch` 返回一个不携带计算结果的 [Job]，而 `async` 返回一个 [Deferred]。它类似于轻量级的非阻塞 Future，表示一个稍后才能得到的结果。调用它的 `.await()` 可以获取最终结果。由于 `Deferred` 也实现了 `Job`，可以在需要时取消它。

```kotlin
import kotlinx.coroutines.*
import kotlin.system.*

fun main() = runBlocking<Unit> {
//sampleStart
    val time = measureTimeMillis {
        val one = async { doSomethingUsefulOne() }
        val two = async { doSomethingUsefulTwo() }
        println("The answer is ${one.await() + two.await()}")
    }
    println("Completed in $time ms")
//sampleEnd    
}

suspend fun doSomethingUsefulOne(): Int {
    delay(1000L) // pretend we are doing something useful here
    return 13
}

suspend fun doSomethingUsefulTwo(): Int {
    delay(1000L) // pretend we are doing something useful here, too
    return 29
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-compose-02.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-compose-02.kt).
>
{style="note"}

输出类似如下。

```text
The answer is 42
Completed in 1017 ms
```

<!--- TEST ARBITRARY_TIME -->

两个协程并发执行，因此耗时缩短了一半。请注意，使用协程时始终需要显式地发起并发执行。

## 延迟启动 async {id="lazily-started-async"}

将 [async] 的 `start` 参数设为 [CoroutineStart.LAZY]，就可以延迟启动协程。此时，只有调用 [await][Deferred.await] 请求结果，或调用其 `Job` 的 [start][Job.start] 函数时，协程才会启动。试着运行下面的示例。

```kotlin
import kotlinx.coroutines.*
import kotlin.system.*

fun main() = runBlocking<Unit> {
//sampleStart
    val time = measureTimeMillis {
        val one = async(start = CoroutineStart.LAZY) { doSomethingUsefulOne() }
        val two = async(start = CoroutineStart.LAZY) { doSomethingUsefulTwo() }
        // some computation
        one.start() // start the first one
        two.start() // start the second one
        println("The answer is ${one.await() + two.await()}")
    }
    println("Completed in $time ms")
//sampleEnd    
}

suspend fun doSomethingUsefulOne(): Int {
    delay(1000L) // pretend we are doing something useful here
    return 13
}

suspend fun doSomethingUsefulTwo(): Int {
    delay(1000L) // pretend we are doing something useful here, too
    return 29
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-compose-03.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-compose-03.kt).
>
{style="note"}

输出类似如下。

```text
The answer is 42
Completed in 1017 ms
```

<!--- TEST ARBITRARY_TIME -->

这里定义了两个协程，但没有像上例那样立即执行。我们可以通过 [start][Job.start] 控制开始执行的时机。先启动 `one`，再启动 `two`，然后分别等待两个协程完成。

如果只在 `println` 中调用 [await][Deferred.await]，而没有提前对各个协程调用 [start][Job.start]，两个协程就会依次执行。这是因为 [await][Deferred.await] 会启动对应的协程并等待它完成。延迟启动并不适合用来实现这种顺序执行。如果计算某个值需要调用挂起函数，可以用 `async(start = CoroutineStart.LAZY)` 代替标准库的 [lazy](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/lazy.html) 函数。


## 异步风格的函数 {id="async-style-functions"}

> 许多其他编程语言常用这种异步函数写法，因此这里也给出示例供参考。**强烈建议避免**在 Kotlin 协程中采用这种风格，原因见下文。
>
{style="note"}

可以借助 [async] 协程构建器定义异步风格的函数，_异步_ 调用 `doSomethingUsefulOne` 和 `doSomethingUsefulTwo`。这里通过 [GlobalScope] 绕开结构化并发。给这些函数名加上 `Async` 后缀，表明它们只负责启动异步计算，调用方需要通过返回的 `Deferred` 获取结果。

> [GlobalScope] 是需要谨慎使用的 API，使用不当可能引发难以发现的问题，下文将介绍其中一种。因此，要使用 `GlobalScope`，必须通过 `@OptIn(DelicateCoroutinesApi::class)` 显式选择加入。
>
{style="note"}

```kotlin
// The result type of somethingUsefulOneAsync is Deferred<Int>
@OptIn(DelicateCoroutinesApi::class)
fun somethingUsefulOneAsync() = GlobalScope.async {
    doSomethingUsefulOne()
}

// The result type of somethingUsefulTwoAsync is Deferred<Int>
@OptIn(DelicateCoroutinesApi::class)
fun somethingUsefulTwoAsync() = GlobalScope.async {
    doSomethingUsefulTwo()
}
```

这些 `xxxAsync` 函数**不是**挂起函数，可以在任何地方调用。不过，它们启动的任务始终会与调用方代码异步执行，这里的异步指 _并发_ 执行。
 
下面的示例展示了如何在协程外部使用这些函数。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*
import kotlin.system.*

//sampleStart
// note that we don't have `runBlocking` to the right of `main` in this example
fun main() {
    val time = measureTimeMillis {
        // we can initiate async actions outside of a coroutine
        val one = somethingUsefulOneAsync()
        val two = somethingUsefulTwoAsync()
        // but waiting for a result must involve either suspending or blocking.
        // here we use `runBlocking { ... }` to block the main thread while waiting for the result
        runBlocking {
            println("The answer is ${one.await() + two.await()}")
        }
    }
    println("Completed in $time ms")
}
//sampleEnd

@OptIn(DelicateCoroutinesApi::class)
fun somethingUsefulOneAsync() = GlobalScope.async {
    doSomethingUsefulOne()
}

@OptIn(DelicateCoroutinesApi::class)
fun somethingUsefulTwoAsync() = GlobalScope.async {
    doSomethingUsefulTwo()
}

suspend fun doSomethingUsefulOne(): Int {
    delay(1000L) // pretend we are doing something useful here
    return 13
}

suspend fun doSomethingUsefulTwo(): Int {
    delay(1000L) // pretend we are doing something useful here, too
    return 29
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-compose-04.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-compose-04.kt).
>
{style="note"}

<!--- TEST ARBITRARY_TIME
The answer is 42
Completed in 1085 ms
-->

假设在执行 `val one = somethingUsefulOneAsync()` 之后、求值 `one.await()` 之前，代码中的逻辑错误引发异常，导致当前操作中止。通常，全局错误处理器可以捕获异常，记录错误并报告给开发者，程序则继续处理其他工作。然而，即使发起计算的操作已经中止，`somethingUsefulOneAsync` 启动的任务仍在后台运行。下一节将介绍如何通过结构化并发避免这个问题。

## 使用 async 实现结构化并发 {id="structured-concurrency-with-async"}

下面把[使用 async 并发执行](#concurrent-using-async)中的示例重构成一个函数，让它并发执行 `doSomethingUsefulOne` 和 `doSomethingUsefulTwo` 并返回结果之和。由于 [async] 是 [CoroutineScope] 的扩展函数，这里使用 [coroutineScope][_coroutineScope] 提供所需的作用域。

```kotlin
suspend fun concurrentSum(): Int = coroutineScope {
    val one = async { doSomethingUsefulOne() }
    val two = async { doSomethingUsefulTwo() }
    one.await() + two.await()
}
```

这样一来，如果 `concurrentSum` 函数执行过程中出现错误并抛出异常，其作用域中启动的所有协程都会被取消。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*
import kotlin.system.*

fun main() = runBlocking<Unit> {
//sampleStart
    val time = measureTimeMillis {
        println("The answer is ${concurrentSum()}")
    }
    println("Completed in $time ms")
//sampleEnd    
}

suspend fun concurrentSum(): Int = coroutineScope {
    val one = async { doSomethingUsefulOne() }
    val two = async { doSomethingUsefulTwo() }
    one.await() + two.await()
}

suspend fun doSomethingUsefulOne(): Int {
    delay(1000L) // pretend we are doing something useful here
    return 13
}

suspend fun doSomethingUsefulTwo(): Int {
    delay(1000L) // pretend we are doing something useful here, too
    return 29
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-compose-05.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-compose-05.kt).
>
{style="note"}

从上面 `main` 函数的输出可以看出，两个操作仍然并发执行。

```text
The answer is 42
Completed in 1017 ms
```

<!--- TEST ARBITRARY_TIME -->

取消请求会沿协程层次结构传播。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking<Unit> {
    try {
        failedConcurrentSum()
    } catch(e: ArithmeticException) {
        println("Computation failed with ArithmeticException")
    }
}

suspend fun failedConcurrentSum(): Int = coroutineScope {
    val one = async<Int> { 
        try {
            delay(Long.MAX_VALUE) // Emulates very long computation
            42
        } finally {
            println("First child was cancelled")
        }
    }
    val two = async<Int> { 
        println("Second child throws an exception")
        throw ArithmeticException()
    }
    one.await() + two.await()
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-compose-06.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-compose-06.kt).
>
{style="note"}

注意，当其中一个子协程（`two`）失败时，第一个 `async` 启动的协程和正在等待结果的父协程都会被取消。
```text
Second child throws an exception
First child was cancelled
Computation failed with ArithmeticException
```

<!--- TEST -->

<!--- MODULE kotlinx-coroutines-core -->
<!--- INDEX kotlinx.coroutines -->

[async]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html
[launch]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html
[Job]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/index.html
[Deferred]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/index.html
[CoroutineStart.LAZY]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-start/-l-a-z-y/index.html
[Deferred.await]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/await.html
[Job.start]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/start.html
[GlobalScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-global-scope/index.html
[CoroutineScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope/index.html
[_coroutineScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/coroutine-scope.html

<!--- END -->
