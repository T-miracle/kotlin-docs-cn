<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 取消与超时)

通过取消操作，可以请求协程提前停止，避免继续执行不再需要的工作。例如，协程还在运行时，用户可能关闭了窗口或离开了当前界面。

取消协程可以提前释放资源，防止协程继续访问已释放的对象。还可以用它停止长期运行、反复执行以下任务的协程。

* 发送心跳。
* 执行定时任务。
* 根据最新读数更新状态，例如刷新时钟界面。

协程通过 [`Job`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/) 句柄实现取消。该句柄表示协程的生命周期和父子关系。通过 `Job` 可以检查协程是否处于活动状态，还可以按照[结构化并发](coroutines-basics.md#coroutine-scope-and-structured-concurrency)的规则一起取消该协程及其子协程。

## 取消协程 {id="cancel-coroutines"}

对协程的 `Job` 句柄调用 [`cancel()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/cancel.html) 会取消协程。[协程构建函数](coroutines-basics.md#coroutine-builder-functions)中的 [`.launch()`](coroutines-basics.md#coroutinescope-launch) 返回 `Job`，而 [`.async()`](coroutines-basics.md#coroutinescope-async) 返回 [`Deferred`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/)，它实现了 `Job` 接口，支持相同的取消操作。

可以手动调用 `cancel()`，也可以在取消父协程时通过取消传播自动触发取消。

协程被取消后，下次检查取消状态时会抛出 [`CancellationException`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-cancellation-exception/)。`kotlinx.coroutines` 库中的 `delay()` 等挂起函数会在挂起时检查取消状态。

使用 [`awaitCancellation()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/await-cancellation.html) 可以让协程一直挂起，直到被取消。这相当于调用 `delay(Duration.INFINITE)`。

> 要了解协程何时以及如何检查取消状态，请参阅[挂起点与取消](#suspension-points-and-cancellation)。
>
{style="tip"}

下面的示例演示如何手动取消协程。

```kotlin
import kotlinx.coroutines.*

suspend fun main() {
//sampleStart
withContext(Dispatchers.Default) {
    // Used as a signal that the coroutine has started running
    val childStarted = CompletableDeferred<Unit>()

    val childJob: Job = launch {
        println("The coroutine has started")

        // Completes the CompletableDeferred,
        // signaling that the coroutine has started running
        childStarted.complete(Unit)
        try {
            // Suspends indefinitely
            // This call will never return unless the coroutine is canceled
            awaitCancellation()
        } catch (e: CancellationException) {
            println("The coroutine was canceled: $e")

            // Always rethrow cancellation exceptions!
            throw e
        }
        println("This line will never be executed")
    }

    // Waits for the coroutine to start before canceling it
    childStarted.await()

    // Cancels the coroutine,
    // so awaitCancellation() throws a CancellationException
    childJob.cancel()
}
// Coroutine builders such as withContext() or coroutineScope()
// wait for all child coroutines to complete,
// even when the children are canceled
println("All coroutines have completed")
//sampleEnd
}
```
{kotlin-runnable="true" id="manual-cancellation-example"}

在本例中，[`CompletableDeferred`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-completable-deferred/) 用于通知调用方协程已经开始运行。协程开始执行时调用 `complete()`，而 `await()` 会等到该 `CompletableDeferred` 完成后才返回。取消协程本身无需这一步。示例加入这项检查是为了保证协程在取消前已开始执行并打印消息，方便你复现结果。

由于 `Deferred` 实现了 `Job`，通过协程构建函数 `async()` 创建的协程也可以用同样的方式取消。

```kotlin
val deferred = async { /* ... */ }
deferred.cancel()
```

> 捕获 `CancellationException` 可能中断取消传播。
> 如果必须捕获该异常，请在处理后重新抛出，让取消请求沿协程层次结构正确传播。
>
> 详情请参阅[协程异常处理](exception-handling.md#cancellation-and-exceptions)。
>
{style="warning"}

### 取消的传播 {id="cancellation-propagation"}

[结构化并发](coroutines-basics.md#coroutine-scope-and-structured-concurrency)确保取消一个协程时也会取消它的所有子协程，避免父协程取消后子协程仍继续工作。

下面是一个示例。

```kotlin
import kotlinx.coroutines.*

suspend fun main() {
    withContext(Dispatchers.Default) {
//sampleStart
// Used as a signal that the child coroutines have been launched
val childrenLaunched = CompletableDeferred<Unit>()

// Launches two child coroutines
val parentJob = launch {
    launch {
        println("Child coroutine 1 has started running")
        try {
            awaitCancellation()
        } finally {
            println("Child coroutine 1 has been canceled")
        }
    }
    launch {
        println("Child coroutine 2 has started running")
        try {
            awaitCancellation()
        } finally {
            println("Child coroutine 2 has been canceled")
        }
    }
    // Completes the CompletableDeferred,
    // signaling that the child coroutines have been launched
    childrenLaunched.complete(Unit)
}
// Waits for the parent coroutine to signal that it has launched
// all of its children
childrenLaunched.await()

// Cancels the parent coroutine, which cancels all its children
parentJob.cancel()
//sampleEnd
    }
}
```
{kotlin-runnable="true" id="cancellation-propagation-example"}

在本例中，每个子协程都使用了[`finally` 块](exceptions.md#finally-block)，因此已开始执行的子协程被取消时，会运行其中的代码。这里的 `CompletableDeferred` 只能表明取消之前已经发起了对子协程的启动调用，不能保证它们已开始执行。如果在开始执行前就被取消，则不会打印任何内容。

## 让协程响应取消请求 {id="cancellation-is-cooperative"}

Kotlin 协程采用 _协作式取消_。协程只有通过[挂起](#suspension-points-and-cancellation)或[显式检查取消状态](#check-for-cancellation-explicitly)，才能响应取消请求。

本节介绍如何添加[挂起点](#suspension-points-and-cancellation)让协程响应取消请求，例如调用 [`yield()`](#the-yield-suspending-function) 函数。

### 挂起点与取消 {id="suspension-points-and-cancellation"}

协程收到取消请求后，如果没有显式检查取消状态，仍会继续执行，直到到达可能挂起的位置，即 _挂起点_。如果在此处挂起，支持取消的挂起函数会检查协程是否已被取消。如果已取消，就会抛出 `CancellationException` 并中止当前操作。

调用 `suspend` 函数是一个挂起点，但不一定会实际挂起。例如，等待 `Deferred` 的结果时，只有该 `Deferred` 尚未完成，协程才会挂起。

在下面的示例中，常用的挂起函数会让协程挂起，使其能够检查取消状态并在已取消时停止执行。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.sync.Mutex
import kotlinx.coroutines.channels.Channel
import kotlin.time.Duration.Companion.milliseconds
import kotlin.time.Duration

suspend fun main() {
//sampleStart
withContext(Dispatchers.Default) {
    val childJobs = listOf(
        launch {
            // Suspends until canceled
            awaitCancellation()
        },
        launch {
            // Suspends until canceled
            delay(Duration.INFINITE)
        },
        launch {
            val channel = Channel<Int>()
            // Suspends while waiting for a value that's never sent
            channel.receive()
        },
        launch {
            val deferred = CompletableDeferred<Int>()
            // Suspends while waiting for a value that's never completed
            deferred.await()
        },
        launch {
            val mutex = Mutex(locked = true)
            // Suspends while waiting for a mutex that remains locked indefinitely
            mutex.lock()
        }
    )

    // Gives the child coroutines time to start and suspend
    delay(100.milliseconds)

    // Cancels all child coroutines
    childJobs.forEach { it.cancel() }
}
println("All child jobs completed!")
//sampleEnd
}
```
{kotlin-runnable="true" id="suspension-points-example"}

> `kotlinx.coroutines` 库中的挂起函数通过 [`suspendCancellableCoroutine()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/suspend-cancellable-coroutine.html) 等机制配合取消操作。该函数会在协程挂起时检查取消状态。
> 使用 [`suspendCoroutine()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines/suspend-coroutine.html) 实现的自定义挂起函数则不会自动响应取消请求。
>
{style="tip"}

### 挂起函数 `yield()` {id="the-yield-suspending-function"}

如果协程始终不挂起，其他协程就必须等它执行完才能在同一个线程上运行。因此，多个从不挂起的协程在同一线程上只能依次执行。长时间不挂起的协程如果也不检查取消状态，即使收到取消请求也不会及时停止。

对于 CPU 密集型计算或其他长时间不挂起的代码，请定期调用 [`yield()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/yield.html)。这个函数会让出当前线程，让其他协程有机会在该线程上运行，同时确保当前协程定期检查取消状态。如果协程已取消，`yield()` 会抛出 `CancellationException`。

![对比不检查取消状态、使用 `ensureActive()` 或 `isActive` 检查以及调用 `yield()` 时协程对取消的响应](yield-and-cancellation.svg)

下面是一个示例。

```kotlin
import kotlinx.coroutines.*

fun main() {
//sampleStart
// runBlocking uses the current thread for running all coroutines
runBlocking {
    val coroutineCount = 5
    repeat(coroutineCount) { coroutineIndex ->
        launch {
            val id = coroutineIndex + 1
            repeat(5) { iterationIndex ->
                val iteration = iterationIndex + 1
                // Suspends temporarily to give other coroutines a chance to run
                // Without this, the coroutines run sequentially
                yield()
                // Prints the coroutine index and iteration index
                println("$id * $iteration = ${id * iteration}")
            }
        }
    }
}
//sampleEnd
}
```
{kotlin-runnable="true" id="yield-example"}

在本例中，每个协程都会调用 `yield()`，让其他协程有机会在两次迭代之间运行。

### 显式检查取消状态 {id="check-for-cancellation-explicitly"}

显式检查取消状态可以让长时间运行的代码在不挂起的情况下响应取消。不过，如果长时间运行的协程不挂起，同一线程上的其他协程可能要等它结束才能运行。除非这正是你需要的行为，否则建议改用 [`yield()`](#the-yield-suspending-function)。

根据所用的 API，检查可能返回布尔值，也可能抛出异常。

* 协程已取消时，[`isActive`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/is-active.html) 属性返回 `false`。
* 协程已取消时，[`ensureActive()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/ensure-active.html) 函数抛出 `CancellationException`。

### 取消协程时中断阻塞代码 {id="interrupt-blocking-code-when-coroutines-are-canceled"}

在 JVM 上，`Thread.sleep()` 和 `BlockingQueue.take()` 等函数会阻塞当前线程。中断线程可以使这些函数提前停止。不过，在协程中调用它们时，取消协程并不会自动中断线程。

如果希望取消协程时也中断线程，请用 [`runInterruptible()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-interruptible.html) 包裹阻塞代码。

```kotlin
import kotlinx.coroutines.*

suspend fun main() {
//sampleStart
withContext(Dispatchers.Default) {
    val childStarted = CompletableDeferred<Unit>()
    val childJob = launch {
        try {
            // Cancellation triggers a thread interruption
            runInterruptible {
                childStarted.complete(Unit)
                try {
                    // Blocks the current thread for a very long time
                    Thread.sleep(Long.MAX_VALUE)
                } catch (e: InterruptedException) {
                    println("Thread interrupted (Java): $e")
                    throw e
                }
            }
        } catch (e: CancellationException) {
            println("Coroutine canceled (Kotlin): $e")
            throw e
        }
    }
    childStarted.await()

    // Cancels the coroutine and interrupts the thread executing Thread.sleep()
    childJob.cancel()
}
//sampleEnd
}
```
{kotlin-runnable="true" id="interrupt-cancellation-example"}

## 取消协程时安全地处理返回值 {id="handle-values-safely-when-canceling-coroutines"}

已挂起的协程被取消后，恢复执行时会抛出 `CancellationException`，即使返回值已经就绪也不会交给调用方。这称为 _及时取消_。它可以防止代码在已取消的协程作用域中继续执行，例如避免更新已经关闭的界面。

下面是一个示例。

```kotlin
// Defines a coroutine scope that uses the UI thread
class ScreenWithButtons(private val scope: CoroutineScope) {
    fun loadAndUpdateButtons(filename: String) {
        scope.launch {
            // withContext() checks for cancellation before entering the block
            // and after the block returns
            val buttonNames = withContext(Dispatchers.IO) {
                // This is a blocking call that doesn't react to cancellation
                readLines(filename)
            }

            // It's safe to call updateUi()
            // because withContext() doesn't return if the coroutine is canceled,
            // and no code running on the UI thread can dispose of the buttons before this call
            updateUi(buttonNames)
        }
    }

    // Call this function only from the UI thread because it accesses the buttons
    // Throws an exception if called after the buttons are disposed
    private fun updateUi(buttonNames: List<String>) {
        // Placeholder code that updates the buttons with specified names
    }

    // Call this function only from the UI thread
    fun leaveScreen() {
        // Cancels the scope when leaving the screen
        // You can no longer update the UI
        scope.cancel()
    }
}

// UI controller code
setHandler(Event.ScreenClosed) {
    // Runs on the UI thread
    screenWithButtons.leaveScreen()
    buttons.dispose()
}
```

在本例中，`withContext(Dispatchers.IO)` 支持协作式取消。如果 `leaveScreen()` 在 `withContext(Dispatchers.IO)` 返回按钮名称之前取消协程，`updateUi()` 就不会执行。

及时取消可以避免继续使用失效的值，但也可能在重要的值仍在使用时中止代码，导致该值丢失。例如，协程获取了一个 `AutoCloseable` 资源，却在执行到关闭资源的代码之前被取消。为避免这种情况，应确保清理逻辑即使在接收该值的协程被取消后也能执行。

下面是一个示例。

```kotlin
import java.nio.file.*
import java.nio.charset.*
import kotlinx.coroutines.*
import java.io.*

// Uses a scope that runs its coroutines on the UI thread
class ScreenWithFileContents(private val scope: CoroutineScope) {
    fun displayFile(path: Path) {
        scope.launch {
            // Stores the reader in a variable, so the finally block can close it
            var reader: BufferedReader? = null

            try {
                withContext(Dispatchers.IO) {
                    reader = Files.newBufferedReader(
                        path, Charset.forName("US-ASCII")
                    )
                }
                // Uses the stored reader after withContext() completes
                updateUi(reader!!)
            } finally {
                // Ensures the reader is closed even when the coroutine is canceled
                reader?.close()
            }
        }
    }

    private suspend fun updateUi(reader: BufferedReader) {
        // Shows the file contents
        while (true) {
            val line = withContext(Dispatchers.IO) {
                reader.readLine()
            }
            if (line == null)
                break
            addOneLineToUi(line)
        }
    }

    private fun addOneLineToUi(line: String) {
        // Placeholder for code that adds one line to the UI
    }

    // Only callable from the UI thread
    fun leaveScreen() {
        // Cancels the scope and prevents its coroutines from updating the UI
        scope.cancel()
    }
}
```

在本例中，将 `BufferedReader` 保存在变量里并在 `finally` 块中关闭它，可以确保即使协程被取消，资源也能释放。

### 执行不可取消的代码块 {id="run-non-cancelable-blocks"}

如果希望协程中的某段代码不受取消影响，可以将 [`NonCancellable`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-non-cancellable/) 作为实参传给协程构建函数 `withContext()`。

> 避免将 `NonCancellable` 与 `.launch()` 或 `.async()` 等其他协程构建器一起使用。这样做会切断协程的父子关系，破坏结构化并发。
>
{style="warning"}

如果某些操作必须执行完毕，即使中途取消协程也不能中止，就可以使用 `NonCancellable`。例如，调用挂起函数 `close()` 关闭资源时就可能需要这样做。

下面是一个示例。

```kotlin
import kotlinx.coroutines.*
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
val serviceStarted = CompletableDeferred<Unit>()

fun startService() {
    println("Starting the service...")
    serviceStarted.complete(Unit)
}

suspend fun shutdownServiceAndWait() {
    println("Shutting down...")
    delay(100.milliseconds)
    println("Successfully shut down!")
}

suspend fun main() {
    withContext(Dispatchers.Default) {
        val childJob = launch {
            startService()
            try {
                awaitCancellation()
            } finally {
                withContext(NonCancellable) {
                    // Without withContext(NonCancellable),
                    // this function doesn't complete because the coroutine is canceled
                    shutdownServiceAndWait()
                }
            }
        }
        serviceStarted.await()
        childJob.cancel()
    }
    println("Exiting the program")
}
//sampleEnd
```
{kotlin-runnable="true" id="noncancellable-blocks-example"}

## 超时 {id="timeout"}

设置超时后，协程会在指定时长过后自动取消。可以用这种方式停止耗时过长的操作。

例如，从服务器下载图片的请求超时后，可以重试或改用本地缓存。

要设置超时，请调用 [`withTimeoutOrNull()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/with-timeout-or-null.html) 函数，传入一个 `Duration` 值。

```kotlin
import kotlinx.coroutines.*
import kotlin.time.Duration.Companion.milliseconds

//sampleStart
suspend fun slowOperation(): String {
    try {
        delay(300.milliseconds)
        return "A"
    } catch (e: CancellationException) {
        println("The slow operation has been canceled: $e")
        throw e
    }
}

suspend fun fastOperation(): String {
    try {
        delay(15.milliseconds)
        return "B"
    } catch (e: CancellationException) {
        println("The fast operation has been canceled: $e")
        throw e
    }
}

suspend fun main() {
    withContext(Dispatchers.Default) {
        val slow = withTimeoutOrNull(100.milliseconds) {
            slowOperation()
        }
        println("The slow operation finished with $slow")
        val fast = withTimeoutOrNull(100.milliseconds) {
            fastOperation()
        }
        println("The fast operation finished with $fast")
    }
}
//sampleEnd
```
{kotlin-runnable="true" id="timeout-example"}

如果操作未能在指定的 `Duration` 内完成，`withTimeoutOrNull()` 会返回 `null`。
