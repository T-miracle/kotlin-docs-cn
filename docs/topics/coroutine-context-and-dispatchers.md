<!--- TEST_NAME DispatcherGuideTest -->
<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 协程上下文与调度器)

协程总是在某个上下文中执行。协程上下文由 Kotlin 标准库定义的 [CoroutineContext](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.coroutines/-coroutine-context/) 类型的值表示。

协程上下文由多种元素组成，主要包括前面介绍过的协程 [Job] 和本节将介绍的调度器。

## 调度器与线程 {id="dispatchers-and-threads"}

协程上下文中的 _协程调度器_（参阅 [CoroutineDispatcher]）决定协程在哪些线程上运行。它可以将协程限制在特定线程上执行，也可以将协程分派到线程池，或让它不受特定线程的限制。

[launch] 和 [async] 等协程构建器都接收一个可选的 [CoroutineContext](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.coroutines/-coroutine-context/) 参数，可以用它显式指定新协程的调度器和其他上下文元素。

试着运行下面的示例。

```kotlin
import kotlinx.coroutines.*

//sampleStart
fun main() = runBlocking<Unit> {
    launch { // context of the parent, main runBlocking coroutine
        println("main runBlocking      : I'm working in thread ${Thread.currentThread().name}")
    }
    launch(Dispatchers.Unconfined) { // not confined -- will work with main thread
        println("Unconfined            : I'm working in thread ${Thread.currentThread().name}")
    }
    launch(Dispatchers.Default) { // will get dispatched to DefaultDispatcher 
        println("Default               : I'm working in thread ${Thread.currentThread().name}")
    }
    launch(newSingleThreadContext("MyOwnThread")) { // will get its own new thread
        println("newSingleThreadContext: I'm working in thread ${Thread.currentThread().name}")
    }
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-01.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-01.kt).
>
{style="note"}

输出如下，具体顺序可能有所不同。

```text
Unconfined            : I'm working in thread main
Default               : I'm working in thread DefaultDispatcher-worker-1
newSingleThreadContext: I'm working in thread MyOwnThread
main runBlocking      : I'm working in thread main
```

<!--- TEST LINES_START_UNORDERED -->

使用 `launch { ... }` 时，如果没有传入其他参数，新协程会继承启动它的 [CoroutineScope] 的上下文，包括其中的调度器。本例中，继承的是在 `main` 线程上运行的主协程 `runBlocking` 的上下文。

[Dispatchers.Unconfined] 是一种特殊的调度器。使用它时，协程看起来也在 `main` 线程上运行，但底层机制有所不同，稍后会详细介绍。

如果作用域没有显式指定其他调度器，就会使用默认调度器 [Dispatchers.Default]，它使用共享的后台线程池。
  
[newSingleThreadContext] 为协程创建一个专用线程。专用线程的资源开销很大，在实际应用中，必须在不再需要时调用 [close][ExecutorCoroutineDispatcher.close] 释放它，或将创建的调度器保存在顶层变量中，供整个应用复用。

## 受限调度器与非受限调度器 {id="unconfined-vs-confined-dispatcher"}
 
使用非受限调度器 [Dispatchers.Unconfined] 时，协程会在调用方线程上启动并运行到首次挂起。挂起之后，协程在哪个线程上恢复完全取决于所调用的挂起函数。这种调度器适合不执行 CPU 密集型计算，也不更新必须由特定线程访问的共享数据（例如 UI 状态）的协程。

默认情况下，协程会继承外层 [CoroutineScope] 的调度器。例如，[runBlocking] 默认将执行限制在调用方线程上。继承它的调度器后，协程也会在该线程上按可预测的先进先出顺序调度。

```kotlin
import kotlinx.coroutines.*

//sampleStart
fun main() = runBlocking<Unit> {
    launch(Dispatchers.Unconfined) { // not confined -- will work with main thread
        println("Unconfined      : I'm working in thread ${Thread.currentThread().name}")
        delay(500)
        println("Unconfined      : After delay in thread ${Thread.currentThread().name}")
    }
    launch { // context of the parent, main runBlocking coroutine
        println("main runBlocking: I'm working in thread ${Thread.currentThread().name}")
        delay(1000)
        println("main runBlocking: After delay in thread ${Thread.currentThread().name}")
    }
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-02.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-02.kt).
>
{style="note"}

输出如下。
 
```text
Unconfined      : I'm working in thread main
main runBlocking: I'm working in thread main
Unconfined      : After delay in thread kotlinx.coroutines.DefaultExecutor
main runBlocking: After delay in thread main
```

<!--- TEST LINES_START -->
 
从 `runBlocking {...}` 继承上下文的协程继续在 `main` 线程上执行，而使用非受限调度器的协程则在 [delay] 函数使用的默认执行器线程上恢复执行。

> 非受限调度器是一种高级机制，只适用于少数特殊场景。例如，某项操作必须立即执行，推迟调度没有必要或可能产生不良副作用。常规代码中应避免使用非受限调度器。
>
{style="note"}

## 调试协程与线程 {id="debugging-coroutines-and-threads"}

协程可能在一个线程上挂起，又在另一个线程上恢复执行。即使使用单线程调度器，如果没有专门的工具，也很难弄清楚某个协程在什么时候、什么位置执行了哪些操作。

### 使用 IntelliJ IDEA 调试 {id="debugging-with-idea"}

Kotlin 插件提供的协程调试器可以简化在 IntelliJ IDEA 中调试协程的过程。

> 调试功能支持 `kotlinx-coroutines-core` 1.3.8 及更高版本。
>
{style="note"}

**Debug** 工具窗口中的 **Coroutines** 标签页会显示正在运行和已经挂起的协程，并按各自的调度器分组。

![调试协程](coroutine-idea-debugging-1.png){width=700}

协程调试器支持以下操作。
* 检查每个协程的状态。
* 查看运行中和已挂起的协程的局部变量及捕获变量的值。
* 查看创建协程时的完整调用栈，以及协程内部的调用栈。栈中包含所有栈帧及对应的变量值，包括常规调试时可能丢失的信息。
* 获取每个协程的状态和调用栈的完整报告。在 **Coroutines** 标签页中点击鼠标右键，选择 **Get Coroutines Dump**。

设置断点并以调试模式运行应用，即可开始调试协程。

更多信息请参阅[协程调试教程](https://kotlinlang.org/docs/tutorials/coroutines/debug-coroutines-with-idea.html)。

### 使用日志调试 {id="debugging-using-logging"}

不使用协程调试器时，调试多线程应用的另一种方式是在每条日志中记录线程名。日志框架普遍支持这一功能。但使用协程时，仅凭线程名很难了解执行上下文，因此 `kotlinx.coroutines` 还提供了辅助调试功能。

添加 JVM 选项 `-Dkotlinx.coroutines.debug` 并运行以下代码。

```kotlin
import kotlinx.coroutines.*

fun log(msg: String) = println("[${Thread.currentThread().name}] $msg")

//sampleStart
fun main() = runBlocking<Unit> {
    val a = async {
        log("I'm computing a piece of the answer")
        6
    }
    val b = async {
        log("I'm computing another piece of the answer")
        7
    }
    log("The answer is ${a.await() * b.await()}")
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-03.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-03.kt).
>
{style="note"}

这里有三个协程，分别是 `runBlocking` 中的主协程（#1），以及异步计算 `a`（#2）和 `b`（#3）的两个协程。它们都在 `runBlocking` 的上下文中执行，并且只能在主线程上运行。代码输出如下。

```text
[main @coroutine#2] I'm computing a piece of the answer
[main @coroutine#3] I'm computing another piece of the answer
[main @coroutine#1] The answer is 42
```

<!--- TEST FLEXIBLE_THREAD -->

`log` 函数在方括号中打印线程名。可以看到，线程名 `main` 后附有当前执行的协程的标识符。开启调试模式后，系统会按创建顺序为所有协程分配连续的标识符。

> 使用 `-ea` 选项运行 JVM 也会开启调试模式。
> 有关调试功能的更多信息，请参阅 [DEBUG_PROPERTY_NAME] 属性的文档。
>
{style="note"}

## 在线程之间切换 {id="jumping-between-threads"}

使用 JVM 选项 `-Dkotlinx.coroutines.debug` 运行以下代码（参阅[调试协程与线程](#debugging-coroutines-and-threads)）。

```kotlin
import kotlinx.coroutines.*

fun log(msg: String) = println("[${Thread.currentThread().name}] $msg")

fun main() {
    newSingleThreadContext("Ctx1").use { ctx1 ->
        newSingleThreadContext("Ctx2").use { ctx2 ->
            runBlocking(ctx1) {
                log("Started in ctx1")
                withContext(ctx2) {
                    log("Working in ctx2")
                }
                log("Back to ctx1")
            }
        }
    }
}
```
<!--- KNIT example-context-04.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-04.kt).
>
{style="note"}

这个示例展示了两种使用协程的技巧。

第一种是为 [runBlocking] 指定上下文。第二种是调用 [withContext]，当指定的上下文与当前上下文不同时，它可能挂起当前协程并切换到新上下文。具体来说，指定不同的 [CoroutineDispatcher] 会触发额外的调度。代码块会被安排到新调度器上执行，执行完毕后再回到原调度器。

因此，以上代码的输出如下。

```text
[Ctx1 @coroutine#1] Started in ctx1
[Ctx2 @coroutine#1] Working in ctx2
[Ctx1 @coroutine#1] Back to ctx1
```

<!--- TEST -->

示例使用 Kotlin 标准库的 `use` 函数，确保 [newSingleThreadContext] 创建的线程资源在不再需要时得到释放。

## 上下文中的 Job {id="job-in-the-context"}

协程的 [Job] 是其上下文的一部分，可以用 `coroutineContext[Job]` 表达式获取。

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking<Unit> {
//sampleStart
    println("My job is ${coroutineContext[Job]}")
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-05.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-05.kt).
> 
{style="note"}

在[调试模式](#debugging-coroutines-and-threads)下，输出类似如下。

```
My job is "coroutine#1":BlockingCoroutine{Active}@6d311334
```

<!--- TEST lines.size == 1 && lines[0].startsWith("My job is \"coroutine#1\":BlockingCoroutine{Active}@") -->

[isActive] 是 [CoroutineScope] 提供的属性，可以方便地检查当前任务是否处于活动状态。对于包含 `Job` 的上下文，它相当于 `coroutineContext[Job]?.isActive == true`。

## 子协程 {id="children-of-a-coroutine"}

在另一个协程的 [CoroutineScope] 中启动新协程时，新协程会通过 [CoroutineScope.coroutineContext] 继承其上下文。新协程的 [Job] 会成为父协程任务的 _子任务_。如果父协程被取消，其所有子协程也会被递归取消。

有两种方式可以显式改变这种父子关系。

1. 启动协程时显式指定其他作用域，例如使用 `GlobalScope.launch`。新协程不会继承原父作用域的 `Job`。
2. 将另一个 `Job` 对象作为新协程的上下文传入，如下例所示。它会覆盖父作用域的 `Job`。
   
在这两种情况下，新协程都可以独立于发起调用的作用域运行。

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking<Unit> {
//sampleStart
    // launch a coroutine to process some kind of incoming request
    val request = launch {
        // it spawns two other jobs
        launch(Job()) { 
            println("job1: I run in my own Job and execute independently!")
            delay(1000)
            println("job1: I am not affected by cancellation of the request")
        }
        // and the other inherits the parent context
        launch {
            delay(100)
            println("job2: I am a child of the request coroutine")
            delay(1000)
            println("job2: I will not execute this line if my parent request is cancelled")
        }
    }
    delay(500)
    request.cancel() // cancel processing of the request
    println("main: Who has survived request cancellation?")
    delay(1000) // delay the main thread for a second to see what happens
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-06.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-06.kt).
>
{style="note"}

代码输出如下。

```text
job1: I run in my own Job and execute independently!
job2: I am a child of the request coroutine
main: Who has survived request cancellation?
job1: I am not affected by cancellation of the request
```

<!--- TEST -->

## 父协程的职责 {id="parental-responsibilities"}

父协程总会等待所有子协程完成。它无需显式跟踪自己启动的所有子协程，也不必在最后逐个调用 [Job.join] 等待它们结束。

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking<Unit> {
//sampleStart
    // launch a coroutine to process some kind of incoming request
    val request = launch {
        repeat(3) { i -> // launch a few children jobs
            launch  {
                delay((i + 1) * 200L) // variable delay 200ms, 400ms, 600ms
                println("Coroutine $i is done")
            }
        }
        println("request: I'm done and I don't explicitly join my children that are still active")
    }
    request.join() // wait for completion of the request, including all its children
    println("Now processing of the request is complete")
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-07.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-07.kt).
>
{style="note"}

运行结果如下。

```text
request: I'm done and I don't explicitly join my children that are still active
Coroutine 0 is done
Coroutine 1 is done
Coroutine 2 is done
Now processing of the request is complete
```

<!--- TEST -->

## 为协程命名以便调试 {id="naming-coroutines-for-debugging"}

如果协程频繁记录日志，而你只需关联来自同一协程的记录，自动分配的标识符通常就够用了。如果协程负责处理特定请求或执行某项后台任务，显式命名会更便于调试。[CoroutineName] 上下文元素的作用类似于线程名。开启[调试模式](#debugging-coroutines-and-threads)后，执行该协程的线程名中会包含协程名。

下面的示例展示了这种用法。

```kotlin
import kotlinx.coroutines.*

fun log(msg: String) = println("[${Thread.currentThread().name}] $msg")

fun main() = runBlocking(CoroutineName("main")) {
//sampleStart
    log("Started main coroutine")
    // run two background value computations
    val v1 = async(CoroutineName("v1coroutine")) {
        delay(500)
        log("Computing v1")
        6
    }
    val v2 = async(CoroutineName("v2coroutine")) {
        delay(1000)
        log("Computing v2")
        7
    }
    log("The answer for v1 * v2 = ${v1.await() * v2.await()}")
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-08.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-08.kt).
>
{style="note"}

添加 JVM 选项 `-Dkotlinx.coroutines.debug` 后，输出类似如下。
 
```text
[main @main#1] Started main coroutine
[main @v1coroutine#2] Computing v1
[main @v2coroutine#3] Computing v2
[main @main#1] The answer for v1 * v2 = 42
```

<!--- TEST FLEXIBLE_THREAD -->

## 组合上下文元素 {id="combining-context-elements"}

可以使用 `+` 运算符为协程上下文指定多个元素。例如，启动协程时可以同时显式指定调度器和协程名。

```kotlin
import kotlinx.coroutines.*

fun main() = runBlocking<Unit> {
//sampleStart
    launch(Dispatchers.Default + CoroutineName("test")) {
        println("I'm working in thread ${Thread.currentThread().name}")
    }
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-09.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-09.kt).
>
{style="note"}

添加 JVM 选项 `-Dkotlinx.coroutines.debug` 后，代码输出如下。

```text
I'm working in thread DefaultDispatcher-worker-1 @test#2
```

<!--- TEST FLEXIBLE_THREAD -->

## 协程作用域 {id="coroutine-scope"}

下面结合上下文、子协程和任务的知识，考虑如何管理与某个对象的生命周期相关联的协程。假设我们正在开发 Android 应用，需要在某个 Activity 的上下文中启动多个协程，异步获取和更新数据、执行动画等。为避免内存泄漏，必须在 Activity 被销毁时取消这些协程。可以手动管理上下文和任务，将协程与 Activity 的生命周期关联起来。`kotlinx.coroutines` 提供了封装这种关联的抽象，即 [CoroutineScope]。前面介绍的协程构建器就是它的扩展函数。

我们创建一个与 Activity 生命周期绑定的 [CoroutineScope] 实例，用它管理协程的生命周期。可以通过 [CoroutineScope()] 或 [MainScope()] 工厂函数创建实例。前者创建通用作用域，后者为 UI 应用创建作用域，默认使用 [Dispatchers.Main] 作为调度器。

```kotlin
class Activity {
    private val mainScope = MainScope()
    
    fun destroy() {
        mainScope.cancel()
    }
    // to be continued ...
```

现在可以通过定义好的 `mainScope` 在这个 `Activity` 的作用域中启动协程。为了演示，这里启动十个延迟时长各不相同的协程。

```kotlin
    // class Activity continues
    fun doSomething() {
        // launch ten coroutines for a demo, each working for a different time
        repeat(10) { i ->
            mainScope.launch {
                delay((i + 1) * 200L) // variable delay 200ms, 400ms, ... etc
                println("Coroutine $i is done")
            }
        }
    }
} // class Activity ends
``` 

在主函数中创建 Activity，调用测试函数 `doSomething`，500 毫秒后销毁 Activity。这会取消 `doSomething` 启动的所有协程。销毁 Activity 后，即使再等一会儿，也不会打印任何新消息。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*

class Activity {
    private val mainScope = CoroutineScope(Dispatchers.Default) // use Default for test purposes
    
    fun destroy() {
        mainScope.cancel()
    }

    fun doSomething() {
        // launch ten coroutines for a demo, each working for a different time
        repeat(10) { i ->
            mainScope.launch {
                delay((i + 1) * 200L) // variable delay 200ms, 400ms, ... etc
                println("Coroutine $i is done")
            }
        }
    }
} // class Activity ends

fun main() = runBlocking<Unit> {
//sampleStart
    val activity = Activity()
    activity.doSomething() // run test function
    println("Launched coroutines")
    delay(500L) // delay for half a second
    println("Destroying activity!")
    activity.destroy() // cancels all coroutines
    delay(1000) // visually confirm that they don't work
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-10.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-10.kt).
>
{style="note"}

示例输出如下。

```text
Launched coroutines
Coroutine 0 is done
Coroutine 1 is done
Destroying activity!
```

<!--- TEST -->

可以看到，只有前两个协程打印了消息。在 `Activity.destroy()` 中只调用一次 [`mainScope.cancel()`][CoroutineScope.cancel]，就取消了其余所有协程。

> Android 为具有生命周期的组件提供了内置的协程作用域支持。
> 详情请参阅[相关文档](https://developer.android.com/topic/libraries/architecture/coroutines#lifecyclescope)。
>
{style="note"}

### 线程局部数据 {id="thread-local-data"}

有时需要将线程局部数据传入协程，或在协程之间传递这些数据。由于协程不绑定到特定线程，手动处理往往需要编写大量重复代码。

对于 [`ThreadLocal`](https://docs.oracle.com/javase/8/docs/api/java/lang/ThreadLocal.html)，可以使用扩展函数 [asContextElement]。它会创建一个额外的上下文元素，用于保存给定 `ThreadLocal` 的值，并在每次协程切换上下文时恢复该值。

下面通过示例观察它的工作方式。

```kotlin
import kotlinx.coroutines.*

val threadLocal = ThreadLocal<String?>() // declare thread-local variable

fun main() = runBlocking<Unit> {
//sampleStart
    threadLocal.set("main")
    println("Pre-main, current thread: ${Thread.currentThread()}, thread local value: '${threadLocal.get()}'")
    val job = launch(Dispatchers.Default + threadLocal.asContextElement(value = "launch")) {
        println("Launch start, current thread: ${Thread.currentThread()}, thread local value: '${threadLocal.get()}'")
        yield()
        println("After yield, current thread: ${Thread.currentThread()}, thread local value: '${threadLocal.get()}'")
    }
    job.join()
    println("Post-main, current thread: ${Thread.currentThread()}, thread local value: '${threadLocal.get()}'")
//sampleEnd    
}
```  
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-context-11.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-context-11.kt).
>
{style="note"}

本例通过 [Dispatchers.Default] 在后台线程池中启动新协程。虽然协程可能在线程池的不同线程上执行，但无论在哪个线程上，都能访问通过 `threadLocal.asContextElement(value = "launch")` 指定的线程局部变量值。因此，开启[调试模式](#debugging-coroutines-and-threads)后，输出如下。

```text
Pre-main, current thread: Thread[main @coroutine#1,5,main], thread local value: 'main'
Launch start, current thread: Thread[DefaultDispatcher-worker-1 @coroutine#2,5,main], thread local value: 'launch'
After yield, current thread: Thread[DefaultDispatcher-worker-2 @coroutine#2,5,main], thread local value: 'launch'
Post-main, current thread: Thread[main @coroutine#1,5,main], thread local value: 'main'
```

<!--- TEST FLEXIBLE_THREAD -->

如果忘记设置相应的上下文元素，协程切换到其他线程后，访问到的线程局部变量值可能不符合预期。建议使用 [ensurePresent] 方法，在用法有误时立即报错。

`kotlinx.coroutines` 对 `ThreadLocal` 提供了内置支持，可以将它与库中的任何原语一起使用。不过有一项重要限制。直接修改线程局部变量后，新值不会传播给协程的调用方，因为上下文元素无法跟踪对 `ThreadLocal` 对象的每一次访问。下次挂起后，修改的值可能丢失。请使用 [withContext] 更新协程中的线程局部变量值，详情请参阅 [asContextElement]。

也可以将值保存在可变对象中，例如 `class Counter(var i: Int)`，再将该对象存入线程局部变量。此时，如果多个协程可能并发修改对象中的变量，就需要自行负责同步。

对于更高级的用法，例如与日志 MDC、事务上下文或其他在内部通过线程局部变量传递数据的库集成，请参阅需要实现的 [ThreadContextElement] 接口的文档。

<!--- MODULE kotlinx-coroutines-core -->
<!--- INDEX kotlinx.coroutines -->

[Job]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/index.html
[CoroutineDispatcher]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-dispatcher/index.html
[launch]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html
[async]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html
[CoroutineScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope/index.html
[Dispatchers.Unconfined]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-unconfined.html
[Dispatchers.Default]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-default.html
[newSingleThreadContext]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/new-single-thread-context.html
[ExecutorCoroutineDispatcher.close]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-executor-coroutine-dispatcher/close.html
[runBlocking]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html
[delay]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/delay.html
[DEBUG_PROPERTY_NAME]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-d-e-b-u-g_-p-r-o-p-e-r-t-y_-n-a-m-e.html
[withContext]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/with-context.html
[isActive]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/is-active.html
[CoroutineScope.coroutineContext]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope/coroutine-context.html
[Job.join]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/join.html
[CoroutineName]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-name/index.html
[CoroutineScope()]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope.html
[MainScope()]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-main-scope.html
[Dispatchers.Main]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-main.html
[CoroutineScope.cancel]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/cancel.html
[asContextElement]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/as-context-element.html
[ensurePresent]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/ensure-present.html
[ThreadContextElement]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-thread-context-element/index.html

<!--- END -->
