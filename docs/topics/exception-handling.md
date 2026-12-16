<!--- TEST_NAME ExceptionsGuideTest -->
<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 协程异常处理)

本节介绍异常处理，以及异常如何触发协程取消。我们已经知道，协程被取消后会在挂起点抛出 [CancellationException]，协程机制会忽略这种异常。下面看看取消过程中抛出其他异常，或同一个父协程的多个子协程都抛出异常时，会发生什么。

## 异常传播 {id="exception-propagation"}

按处理异常的方式，协程构建器可分为两类。一类自动传播异常，如 [launch]。另一类将异常交给调用方处理，如 [async] 和 [produce]。使用这些构建器创建 _根协程_（即没有父协程的协程）时，前者将异常视为**未捕获异常**，处理方式类似于 Java 的 `Thread.uncaughtExceptionHandler`。后者则依赖调用方通过 [await][Deferred.await] 或 [receive][ReceiveChannel.receive] 等操作获取并处理最终的异常。关于 [produce] 和 [receive][ReceiveChannel.receive]，请参阅[通道](https://github.com/Kotlin/kotlinx.coroutines/blob/master/docs/channels.md)。

下面的简单示例通过 [GlobalScope] 创建根协程，展示两者的区别。

> [GlobalScope] 是需要谨慎使用的 API，使用不当可能引发难以发现的问题。为整个应用创建根协程是少数适合使用 `GlobalScope` 的场景之一。使用时必须通过 `@OptIn(DelicateCoroutinesApi::class)` 显式选择加入。
>
{style="note"}

```kotlin
import kotlinx.coroutines.*

//sampleStart
@OptIn(DelicateCoroutinesApi::class)
fun main() = runBlocking {
    val job = GlobalScope.launch { // root coroutine with launch
        println("Throwing exception from launch")
        throw IndexOutOfBoundsException() // Will be printed to the console by Thread.defaultUncaughtExceptionHandler
    }
    job.join()
    println("Joined failed job")
    val deferred = GlobalScope.async { // root coroutine with async
        println("Throwing exception from async")
        throw ArithmeticException() // Nothing is printed, relying on user to call await
    }
    try {
        deferred.await()
        println("Unreached")
    } catch (e: ArithmeticException) {
        println("Caught ArithmeticException")
    }
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-exceptions-01.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-exceptions-01.kt).
>
{style="note"}

开启[调试](https://github.com/Kotlin/kotlinx.coroutines/blob/master/docs/coroutine-context-and-dispatchers.md#debugging-coroutines-and-threads)后，代码输出如下。

```text
Throwing exception from launch
Exception in thread "DefaultDispatcher-worker-1 @coroutine#2" java.lang.IndexOutOfBoundsException
Joined failed job
Throwing exception from async
Caught ArithmeticException
```

<!--- TEST EXCEPTION-->

## CoroutineExceptionHandler {id="coroutineexceptionhandler"}

默认情况下，**未捕获异常**会打印到控制台。你可以通过根协程上下文中的 [CoroutineExceptionHandler] 元素自定义这一行为。它类似于根协程及其所有子协程共用的 `catch` 块，作用与 [`Thread.uncaughtExceptionHandler`](https://docs.oracle.com/javase/8/docs/api/java/lang/Thread.html#setUncaughtExceptionHandler-java.lang.Thread.UncaughtExceptionHandler-) 相似。处理器被调用时，协程已经因异常而结束，因此无法在 `CoroutineExceptionHandler` 中恢复该协程。通常可以用处理器记录异常、显示错误消息、终止或重启应用。


`CoroutineExceptionHandler` 只处理**未捕获异常**，即没有通过其他方式处理的异常。通常，所有 _子协程_（在另一个 [Job] 的上下文中创建的协程）都会将异常处理委托给父协程。父协程再向上委托，直到根协程。因此，在这些子协程的上下文中设置的 `CoroutineExceptionHandler` 不会被调用。此外，[async] 构建器会捕获所有异常并将其保存在返回的 [Deferred] 对象中，因此为它设置的 `CoroutineExceptionHandler` 也不会生效。

> 监督作用域中的直接子协程不会将异常传播给父协程，因此不受上述规则约束。详情请参阅下文的[监督](#supervision)。
>
{style="note"}  

```kotlin
import kotlinx.coroutines.*

@OptIn(DelicateCoroutinesApi::class)
fun main() = runBlocking {
//sampleStart
    val handler = CoroutineExceptionHandler { _, exception -> 
        println("CoroutineExceptionHandler got $exception") 
    }
    val job = GlobalScope.launch(handler) { // root coroutine, running in GlobalScope
        throw AssertionError()
    }
    val deferred = GlobalScope.async(handler) { // also root, but async instead of launch
        throw ArithmeticException() // Nothing will be printed, relying on user to call deferred.await()
    }
    joinAll(job, deferred)
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-exceptions-02.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-exceptions-02.kt).
>
{style="note"}

代码输出如下。

```text
CoroutineExceptionHandler got java.lang.AssertionError
```

<!--- TEST-->

## 取消与异常 {id="cancellation-and-exceptions"}

取消与异常密切相关。协程内部使用 `CancellationException` 实现取消。异常处理器会忽略这种异常，因此通常只在需要额外调试信息时，才用 `catch` 块捕获它。通过 [Job.cancel] 取消协程会使该协程终止，但不会取消它的父协程。

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking {
//sampleStart
    val job = launch {
        val child = launch {
            try {
                delay(Long.MAX_VALUE)
            } finally {
                println("Child is cancelled")
            }
        }
        yield()
        println("Cancelling child")
        child.cancel()
        child.join()
        yield()
        println("Parent is not cancelled")
    }
    job.join()
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-exceptions-03.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-exceptions-03.kt).
>
{style="note"}

代码输出如下。

```text
Cancelling child
Child is cancelled
Parent is not cancelled
```

<!--- TEST-->

如果普通子协程因 `CancellationException` 以外的异常而失败，该异常就会导致父协程被取消。这个行为无法通过异常处理器改写，它为[结构化并发](https://github.com/Kotlin/kotlinx.coroutines/blob/master/docs/composing-suspending-functions.md#structured-concurrency-with-async)提供了稳定的协程层次结构。此时不会调用子协程上的 [CoroutineExceptionHandler] 实现。

> 在这些示例中，[CoroutineExceptionHandler] 始终安装在 [GlobalScope] 中创建的协程上。为主协程 [runBlocking] 作用域中启动的子协程安装异常处理器并无意义。即使安装了处理器，当子协程异常结束时，主协程仍会被取消。
>
{style="note"}

父协程要等所有子协程都终止后，才会处理最初的异常。下面的示例展示了这一点。

```kotlin
import kotlinx.coroutines.*

@OptIn(DelicateCoroutinesApi::class)
fun main() = runBlocking {
//sampleStart
    val handler = CoroutineExceptionHandler { _, exception -> 
        println("CoroutineExceptionHandler got $exception") 
    }
    val job = GlobalScope.launch(handler) {
        launch { // the first child
            try {
                delay(Long.MAX_VALUE)
            } finally {
                withContext(NonCancellable) {
                    println("Children are cancelled, but exception is not handled until all children terminate")
                    delay(100)
                    println("The first child finished its non cancellable block")
                }
            }
        }
        launch { // the second child
            delay(10)
            println("Second child throws an exception")
            throw ArithmeticException()
        }
    }
    job.join()
//sampleEnd 
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-exceptions-04.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-exceptions-04.kt).
>
{style="note"}

代码输出如下。

```text
Second child throws an exception
Children are cancelled, but exception is not handled until all children terminate
The first child finished its non cancellable block
CoroutineExceptionHandler got java.lang.ArithmeticException
```

<!--- TEST-->

## 异常聚合 {id="exceptions-aggregation"}

同一个协程的多个子协程因异常而失败时，一般遵循“第一个异常优先”的规则，即处理最先发生的异常。之后发生的其他异常都会作为受抑制异常附加到第一个异常上。

<!--- INCLUDE
import kotlinx.coroutines.exceptions.*
-->

```kotlin
import kotlinx.coroutines.*
import java.io.*

@OptIn(DelicateCoroutinesApi::class)
fun main() = runBlocking {
    val handler = CoroutineExceptionHandler { _, exception ->
        println("CoroutineExceptionHandler got $exception with suppressed ${exception.suppressed.contentToString()}")
    }
    val job = GlobalScope.launch(handler) {
        launch {
            try {
                delay(Long.MAX_VALUE) // it gets cancelled when another sibling fails with IOException
            } finally {
                throw ArithmeticException() // the second exception
            }
        }
        launch {
            delay(100)
            throw IOException() // the first exception
        }
        delay(Long.MAX_VALUE)
    }
    job.join()  
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-exceptions-05.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-exceptions-05.kt).
>
{style="note"}

代码输出如下。

```text
CoroutineExceptionHandler got java.io.IOException with suppressed [java.lang.ArithmeticException]
```

<!--- TEST-->

> 目前，这种机制仅适用于 Java 1.7 及更高版本。
> JS 和 Native 上的限制是暂时的，未来将会解除。
>
{style="note"}

取消异常对异常传播是透明的。默认情况下，协程会解开这层包装，保留原始异常。

```kotlin
import kotlinx.coroutines.*
import java.io.*

@OptIn(DelicateCoroutinesApi::class)
fun main() = runBlocking {
//sampleStart
    val handler = CoroutineExceptionHandler { _, exception ->
        println("CoroutineExceptionHandler got $exception")
    }
    val job = GlobalScope.launch(handler) {
        val innerJob = launch { // all this stack of coroutines will get cancelled
            launch {
                launch {
                    throw IOException() // the original exception
                }
            }
        }
        try {
            innerJob.join()
        } catch (e: CancellationException) {
            println("Rethrowing CancellationException with original cause")
            throw e // cancellation exception is rethrown, yet the original IOException gets to the handler  
        }
    }
    job.join()
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-exceptions-06.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-exceptions-06.kt).
>
{style="note"}

代码输出如下。

```text
Rethrowing CancellationException with original cause
CoroutineExceptionHandler got java.io.IOException
```

<!--- TEST-->

## 监督 {id="supervision"}

如前所述，协程失败产生的影响通常会沿协程层次结构双向传播。下面看看什么情况下需要让它只向一个方向传播。

例如，一个 UI 组件在自己的作用域内定义了任务。如果某个子任务失败，往往无需取消整个 UI 组件的任务。但如果组件被销毁，其任务被取消，就需要取消所有子任务，因为已经不再需要它们的结果。

再如，服务器进程可能会创建多个子任务，并需要 _监督_ 它们的执行情况，跟踪失败并只重启失败的任务。

### 监督任务 {id="supervision-job"}

[SupervisorJob][SupervisorJob()] 可以满足这些需求。它与普通的 [Job][Job()] 类似，区别在于子任务的失败或取消不会传播到监督任务及其其他子任务。下面的示例展示了这一点。

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking {
//sampleStart
    val supervisor = SupervisorJob()
    with(CoroutineScope(coroutineContext + supervisor)) {
        // launch the first child -- its exception is ignored for this example (don't do this in practice!)
        val firstChild = launch(CoroutineExceptionHandler { _, _ ->  }) {
            println("The first child is failing")
            throw AssertionError("The first child is cancelled")
        }
        // launch the second child
        val secondChild = launch {
            firstChild.join()
            // Cancellation of the first child is not propagated to the second child
            println("The first child is cancelled: ${firstChild.isCancelled}, but the second one is still active")
            try {
                delay(Long.MAX_VALUE)
            } finally {
                // But cancellation of the supervisor is propagated
                println("The second child is cancelled because the supervisor was cancelled")
            }
        }
        // wait until the first child fails & completes
        firstChild.join()
        println("Cancelling the supervisor")
        supervisor.cancel()
        secondChild.join()
    }
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-supervision-01.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-supervision-01.kt).
>
{style="note"}

代码输出如下。

```text
The first child is failing
The first child is cancelled: true, but the second one is still active
Cancelling the supervisor
The second child is cancelled because the supervisor was cancelled
```

<!--- TEST-->

### 监督作用域 {id="supervision-scope"}

在指定作用域内并发执行任务时，可以用 [supervisorScope][_supervisorScope] 替代 [coroutineScope][_coroutineScope]。取消只会向下传播。只有作用域自身失败或被取消时，才会取消所有子协程。和 [coroutineScope][_coroutineScope] 一样，它也会等到所有子协程都结束后才完成。

```kotlin
import kotlin.coroutines.*
import kotlinx.coroutines.*

fun main() = runBlocking {
//sampleStart
    try {
        supervisorScope {
            val child = launch {
                try {
                    println("The child is sleeping")
                    delay(Long.MAX_VALUE)
                } finally {
                    println("The child is cancelled")
                }
            }
            // Give our child a chance to execute and print using yield 
            yield()
            println("Throwing an exception from the scope")
            throw AssertionError()
        }
    } catch(e: AssertionError) {
        println("Caught an assertion error")
    }
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-supervision-02.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-supervision-02.kt).
>
{style="note"}

代码输出如下。

```text
The child is sleeping
Throwing an exception from the scope
The child is cancelled
Caught an assertion error
```

<!--- TEST-->

#### 受监督协程中的异常 {id="exceptions-in-supervised-coroutines"}

普通任务与监督任务的另一个重要区别在于异常处理。子协程的失败不会传播给监督任务，因此每个子协程都应通过相应的异常处理机制处理自己的异常。这意味着在 [supervisorScope][_supervisorScope] 内直接用 `launch` 启动的协程会像根协程一样，使用其作用域中安装的 [CoroutineExceptionHandler]。详情请参阅[CoroutineExceptionHandler](#coroutineexceptionhandler)。

```kotlin
import kotlin.coroutines.*
import kotlinx.coroutines.*

fun main() = runBlocking {
//sampleStart
    val handler = CoroutineExceptionHandler { _, exception -> 
        println("CoroutineExceptionHandler got $exception") 
    }
    supervisorScope {
        val child = launch(handler) {
            println("The child throws an exception")
            throw AssertionError()
        }
        println("The scope is completing")
    }
    println("The scope is completed")
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-supervision-03.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-supervision-03.kt).
>
{style="note"}

代码输出如下。

```text
The scope is completing
The child throws an exception
CoroutineExceptionHandler got java.lang.AssertionError
The scope is completed
```

<!--- TEST-->

<!--- MODULE kotlinx-coroutines-core -->
<!--- INDEX kotlinx.coroutines -->

[CancellationException]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-cancellation-exception/index.html
[launch]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html
[async]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html
[Deferred.await]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/await.html
[GlobalScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-global-scope/index.html
[CoroutineExceptionHandler]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-exception-handler/index.html
[Job]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/index.html
[Deferred]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/index.html
[Job.cancel]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/cancel.html
[runBlocking]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html
[SupervisorJob()]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-supervisor-job.html
[Job()]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job.html
[_coroutineScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/coroutine-scope.html
[_supervisorScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/supervisor-scope.html

<!--- INDEX kotlinx.coroutines.channels -->

[produce]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/produce.html
[ReceiveChannel.receive]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-receive-channel/receive.html

<!--- END -->
