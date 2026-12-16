<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 协程基础)

应用同时处理多项任务的能力称为并发。Kotlin 使用 _协程_ 实现并发。协程是可以挂起的计算过程，让你能用清晰的顺序代码表达并发逻辑。多个协程可以并发运行，也可能并行执行。

在 JVM 和 Kotlin/Native 上，包括协程在内的并发代码都运行在由操作系统管理的 _线程_ 上。协程可以挂起而不阻塞线程。例如，一个协程等待数据时可以挂起，让另一个协程在同一线程上运行，从而充分利用资源。

![线程并行执行与并发执行的对比](parallelism-and-concurrency.svg){width="700"}

有关两者的更多区别，请参阅[协程和 JVM 线程的比较](#comparing-coroutines-and-jvm-threads)。

## 挂起函数 {id="suspending-functions"}

_挂起函数_ 是协程最基本的组成部分。它允许正在执行的操作暂停，稍后再恢复执行，无需改变代码的组织结构。

使用 `suspend` 关键字声明挂起函数。

```kotlin
suspend fun greet() {
    println("Hello world from a suspending function")
}
```

挂起函数只能在其他挂起函数或挂起 Lambda 表达式中调用。要在 Kotlin 应用的入口处调用挂起函数，请用 `suspend` 关键字标记 `main()` 函数。

```kotlin
suspend fun main() {
    showUserInfo()
}

suspend fun showUserInfo() {
    println("Loading user...")
    greet()
    println("User: John Smith")
}

suspend fun greet() {
    println("Hello world from a suspending function")
}
```
{kotlin-runnable="true"}

这个示例还没有并发执行任务。但使用 `suspend` 标记函数后，就可以在函数内调用其他挂起函数并执行并发代码。

`suspend` 是 Kotlin 语言本身的关键字，而大部分协程功能都由 [`kotlinx.coroutines`](https://github.com/Kotlin/kotlinx.coroutines) 库提供。

## 在项目中添加 kotlinx.coroutines 库 {id=add-the-kotlinx-coroutines-library-to-your-project}

要在项目中使用 `kotlinx.coroutines` 库，请根据所用的构建工具添加相应的依赖配置。

<tabs group="build-tool">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
repositories {
    mavenCentral()
}

dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
repositories {
    mavenCentral()
}

dependencies {
    implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
}
```
</tab>

<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<project>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlinx</groupId>
            <artifactId>kotlinx-coroutines-core</artifactId>
            <version>%coroutinesVersion%</version>
        </dependency>
    </dependencies>
    ...
</project>
```

</tab>
</tabs>


## 创建你的第一组协程 {id="create-your-first-coroutines"}

> 本页示例在调用协程构建函数 `CoroutineScope.launch()` 和 `CoroutineScope.async()` 时显式写出了 `this`。
> 这两个构建器都是 `CoroutineScope` 的[扩展函数](extensions.md)，`this` 指代作为接收者的当前 `CoroutineScope`。
>
> 具体示例请参阅[将协程构建器调用提取到单独的函数中](#extract-coroutine-builders-from-the-coroutine-scope)。
>
{style="note"}

在 Kotlin 中创建协程涉及以下几个要素。

* 一个[挂起函数](#suspending-functions)。
* 供协程运行的[协程作用域](#coroutine-scope-and-structured-concurrency)，例如 `withContext()` 函数提供的作用域。
* 用于启动协程的[协程构建器](#coroutine-builder-functions)，例如 `CoroutineScope.launch()`。
* 控制协程使用哪些线程的[调度器](#coroutine-dispatchers)。

下面的示例演示如何在多线程环境中使用多个协程。

1. 导入 `kotlinx.coroutines` 库中的声明。

    ```kotlin
    import kotlinx.coroutines.*
    ```

2. 用 `suspend` 关键字标记可以暂停和恢复执行的函数。

    ```kotlin
    suspend fun greet() {
        println("The greet() on the thread: ${Thread.currentThread().name}")
    }
    
    suspend fun main() {}
    ```

    > 有些项目允许将 `main()` 声明为 `suspend`，但在集成现有代码或使用框架时，可能无法这样做。
    > 此时，请查阅框架文档，确认框架是否支持调用挂起函数。
    > 如果不支持，可以通过 [`runBlocking()`](#runblocking) 阻塞当前线程来调用挂起函数。
    > 
    {style="note"}

3. 添加 [`delay()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/delay.html#) 函数，模拟获取数据或写入数据库等可能挂起的任务。

    ```kotlin
    suspend fun greet() {
        println("The greet() on the thread: ${Thread.currentThread().name}")
        delay(1000L)
    }
   ```

    <!-- > 可以用 Kotlin 标准库中的 [`kotlin.time.Duration`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.time/-duration/) 表示时长，例如 `delay(1.seconds)`，无需换算成毫秒。
    >
    {style="tip"} -->

4. 用 [`withContext(Dispatchers.Default)`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/with-context.html#) 为多线程并发代码提供一个入口，让代码在共享线程池中运行。

    ```kotlin
    suspend fun main() {
        withContext(Dispatchers.Default) {
            // Add the coroutine builders here
        }
    }
    ```

   > 挂起函数 `withContext()` 通常用于[切换上下文](coroutine-context-and-dispatchers.md#jumping-between-threads)。在本例中，它还为并发代码提供了一个非阻塞入口。它使用[`Dispatchers.Default` 调度器](#coroutine-dispatchers)在共享线程池上执行多线程代码。默认情况下，线程池的线程数上限等于运行时可用的 CPU 核心数，但这个上限至少为 2。
   > 
   > 在 `withContext()` 代码块中启动的协程共用同一个协程作用域，从而保证[结构化并发](#coroutine-scope-and-structured-concurrency)。
   > 
   {style="note"}

5. 使用[协程构建函数](#coroutine-builder-functions)，例如 [`CoroutineScope.launch()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html)，启动协程。

    ```kotlin
    suspend fun main() {
        withContext(Dispatchers.Default) { // this: CoroutineScope
            // Starts a coroutine inside the scope with CoroutineScope.launch()
            this.launch { greet() }
            println("The withContext() on the thread: ${Thread.currentThread().name}")
        }
    }
    ```

6. 将以上代码组合起来，让多个协程在共享线程池上并发运行。

    ```kotlin
    // Imports the coroutines library
    import kotlinx.coroutines.*

    // Imports the kotlin.time.Duration to express duration in seconds
    import kotlin.time.Duration.Companion.seconds

    // Defines a suspending function
    suspend fun greet() {
        println("The greet() on the thread: ${Thread.currentThread().name}")
        // Suspends for 1 second and releases the thread
        delay(1.seconds) 
        // The delay() function simulates a suspending API call here
        // You can add suspending API calls here like a network request
    }

    suspend fun main() {
        // Runs the code inside this block on a shared thread pool
        withContext(Dispatchers.Default) { // this: CoroutineScope
            this.launch() {
                greet()
            }
   
            // Starts another coroutine
            this.launch() {
                println("The CoroutineScope.launch() on the thread: ${Thread.currentThread().name}")
                delay(1.seconds)
                // The delay function simulates a suspending API call here
                // You can add suspending API calls here like a network request
            }
    
            println("The withContext() on the thread: ${Thread.currentThread().name}")
        }
    }
    ```
    {kotlin-runnable="true"}

尝试多次运行该示例。由于线程的运行时机由操作系统决定，每次运行的输出顺序和线程名都可能不同。

> 如果想了解更多信息，可以在输出中的线程名旁显示协程名。
> 为此，请在构建工具或 IDE 的运行配置中添加虚拟机选项 `-Dkotlinx.coroutines.debug`。
>
> 详情请参阅[调试协程](coroutines-debugging.md)。
>
{style="tip"}

## 协程作用域与结构化并发 {id="coroutine-scope-and-structured-concurrency"}

应用中运行着大量协程时，需要按组管理它们。Kotlin 协程通过 _结构化并发_ 实现这一点。

按照这一原则，协程通过父子关系组成树形结构，各任务的生命周期相互关联。协程的生命周期是从创建到完成、失败或取消所经历的一系列状态。

父协程在结束前会等待所有子协程完成。如果父协程失败或被取消，它的所有子协程也会被递归取消。这种关联使取消和错误处理更加安全、可预测。

为维持结构化并发，新协程需要在 [`CoroutineScope`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope/) 中启动，由该作用域定义并管理其生命周期。`CoroutineScope` 包含 _协程上下文_，其中指定了调度器等执行属性。在一个协程的当前作用域中启动另一个协程时，后者会自动成为前者的子协程。

对 `CoroutineScope` 调用 `CoroutineScope.launch()` 等[协程构建函数](#coroutine-builder-functions)时，新启动的协程会成为该作用域所关联协程的子协程。构建器代码块中的[接收者](lambdas.md#function-literals-with-receiver)是一个嵌套的 `CoroutineScope`，在其中启动的协程又会成为该协程的子协程。

### 用 `coroutineScope()` 函数创建协程作用域 {id="create-a-coroutine-scope-with-the-coroutinescope-function"}

要基于当前协程上下文创建新的协程作用域，请使用 [`coroutineScope()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/coroutine-scope.html) 函数。它会创建一棵协程子树的根协程。这个根协程是代码块中直接启动的协程的父协程，也是这些协程后续启动的协程的祖先。`coroutineScope()` 会执行传入的挂起代码块，等待代码块及其中启动的所有协程都完成后再返回。

下面是一个示例。

```kotlin
// Imports the kotlin.time.Duration to express duration in seconds
import kotlin.time.Duration.Companion.seconds

import kotlinx.coroutines.*

// If the coroutine context doesn't specify a dispatcher,
// CoroutineScope.launch() uses Dispatchers.Default
//sampleStart
suspend fun main() {
    // Root of the coroutine subtree
    coroutineScope { // this: CoroutineScope
        this.launch {
            this.launch {
                delay(2.seconds)
                println("Child of the enclosing coroutine completed")
            }
            println("Child coroutine 1 completed")
        }
        this.launch {
            delay(1.seconds)
            println("Child coroutine 2 completed")
        }
    }
    // Runs only after all children in the coroutineScope have completed
    println("Coroutine scope completed")
}
//sampleEnd
```
{kotlin-runnable="true"}

由于示例没有指定[调度器](#coroutine-dispatchers)，在 `coroutineScope()` 代码块中调用 `CoroutineScope.launch()` 启动的协程会继承当前上下文。如果上下文中没有指定调度器，`CoroutineScope.launch()` 就会使用在共享线程池上运行的 `Dispatchers.Default`。

### 将协程构建器调用提取到单独的函数中 {id="extract-coroutine-builders-from-the-coroutine-scope"}

有时，你可能想将 [`CoroutineScope.launch()`](#coroutinescope-launch) 等协程构建器调用提取到单独的函数中。

以下面的代码为例。

```kotlin
suspend fun main() {
    coroutineScope { // this: CoroutineScope
        // Calls CoroutineScope.launch() where CoroutineScope is the receiver
        this.launch { println("1") }
        this.launch { println("2") }
    } 
}
```

> 可以省略 `this.launch` 中的 `this`，直接写成 `launch`。
> 示例显式写出 `this`，是为了强调它是 `CoroutineScope` 的扩展函数。
>
> 有关 Kotlin 中带接收者的 Lambda 表达式的工作方式，请参阅[带接收者的函数字面量](lambdas.md#function-literals-with-receiver)。
>
{style="tip"}

`coroutineScope()` 接收一个以 `CoroutineScope` 为接收者的 Lambda 表达式。在这个表达式内，隐式接收者是 `CoroutineScope`，因此 `CoroutineScope.launch()` 和 [`CoroutineScope.async()`](#coroutinescope-async) 等构建函数会解析为该接收者上的[扩展函数](extensions.md#extension-functions)。

要将这些构建器调用提取到另一个函数中，同时保留现有写法，该函数就必须声明 `CoroutineScope` 接收者，否则会出现编译错误。

```kotlin
import kotlinx.coroutines.*
//sampleStart
suspend fun main() {
    coroutineScope {
        launchAll()
    }
}

fun CoroutineScope.launchAll() { // this: CoroutineScope
    // Calls .launch() on CoroutineScope
    this.launch { println("1") }
    this.launch { println("2") } 
}
//sampleEnd
/* -- Calling launch without declaring CoroutineScope as the receiver results in a compilation error --

fun launchAll() {
    // Compilation error: this is not defined
    this.launch { println("1") }
    this.launch { println("2") }
}
 */
```
{kotlin-runnable="true"}

在本例中，`launchAll()` 只在当前 `CoroutineScope` 中启动协程，然后立即返回，因此不需要 `suspend` 关键字。只有函数在返回之前可能需要暂停和恢复执行时，才应将它标记为 `suspend`。

## 协程构建函数 {id="coroutine-builder-functions"}

协程构建函数接收一个 `suspend` [Lambda 表达式](lambdas.md)，该表达式定义协程要执行的代码。常见的协程构建函数包括以下几种。

* [`CoroutineScope.launch()`](#coroutinescope-launch)
* [`CoroutineScope.async()`](#coroutinescope-async)
* [`runBlocking()`](#runblocking)
* [`withContext()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/with-context.html)
* [`coroutineScope()`](#create-a-coroutine-scope-with-the-coroutinescope-function)

协程构建函数需要一个供协程运行的 `CoroutineScope`。可以使用现有作用域，也可以用 `coroutineScope()`、[`runBlocking()`](#runblocking) 或 [`withContext()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/with-context.html#) 等辅助函数创建新的作用域。不同的构建器决定了协程如何启动，以及调用方如何获取结果。

### `CoroutineScope.launch()` {id=coroutinescope-launch}

协程构建函数 [`CoroutineScope.launch()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html#) 是 `CoroutineScope` 的扩展函数。它会在现有的[协程作用域](#coroutine-scope-and-structured-concurrency)中启动新协程，同时让作用域中的其他代码继续执行。

如果某项任务无需返回结果，或你不想等待它完成，可以用 `CoroutineScope.launch()` 让它与其他工作并发执行。

```kotlin
// Imports the kotlin.time.Duration to enable expressing duration in milliseconds
import kotlin.time.Duration.Companion.milliseconds

import kotlinx.coroutines.*

suspend fun main() {
    withContext(Dispatchers.Default) {
        performBackgroundWork()
    }
}

//sampleStart
suspend fun performBackgroundWork() = coroutineScope { // this: CoroutineScope
    // Starts a coroutine that runs without blocking the scope
    this.launch {
        // Suspends to simulate background work
        delay(100.milliseconds)
        println("Sending notification in background")
    }

    // Main coroutine continues while a previous one suspends
    println("Scope continues")
}
//sampleEnd
```
{kotlin-runnable="true"}

运行示例可以看到，`CoroutineScope.launch()` 没有阻塞 `main()`。协程在后台执行任务时，`main()` 仍在执行其他代码。

> `CoroutineScope.launch()` 返回一个 [`Job`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/) 句柄。
> 通过该句柄可以等待启动的协程完成。
> 详情请参阅[取消与超时](coroutines-cancellation.md#cancel-coroutines)。
> 
{style="tip"}

### `CoroutineScope.async()` {id=coroutinescope-async}

协程构建函数 [`CoroutineScope.async()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html) 是 `CoroutineScope` 的扩展函数。它在现有[协程作用域](#coroutine-scope-and-structured-concurrency)中启动并发计算，并返回一个代表未来结果的 [`Deferred`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/) 句柄。调用 `.await()` 可以挂起当前协程，等待结果就绪。

```kotlin
// Imports the kotlin.time.Duration to enable expressing duration in milliseconds
import kotlin.time.Duration.Companion.milliseconds

import kotlinx.coroutines.*

//sampleStart
suspend fun main() = withContext(Dispatchers.Default) { // this: CoroutineScope
    // Starts downloading the first page
    val firstPage = this.async {
        delay(50.milliseconds)
        "First page"
    }

    // Starts downloading the second page in parallel
    val secondPage = this.async {
        delay(100.milliseconds)
        "Second page"
    }

    // Awaits both results and compares them
    val pagesAreEqual = firstPage.await() == secondPage.await()
    println("Pages are equal: $pagesAreEqual")
}
//sampleEnd
```
{kotlin-runnable="true"}

### `runBlocking()` {id="runblocking"}

协程构建函数 [`runBlocking()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html) 会创建一个协程作用域，并阻塞当前[线程](#comparing-coroutines-and-jvm-threads)，直到该作用域中启动的协程全部结束。

只有需要在非挂起代码中调用挂起代码且没有其他办法时，才应使用 `runBlocking()`。

```kotlin
import kotlin.time.Duration.Companion.milliseconds
import kotlinx.coroutines.*

// A third-party interface you can't change
interface Repository {
    fun readItem(): Int
}

object MyRepository : Repository {
    override fun readItem(): Int {
        // Bridges to a suspending function
        return runBlocking {
            myReadItem()
        }
    }
}

suspend fun myReadItem(): Int {
    delay(100.milliseconds)
    return 4
}
```

## 协程调度器 {id="coroutine-dispatchers"}

[_协程调度器_](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/#)控制协程在哪个线程或线程池上执行。协程不一定绑定到某个线程。根据调度器的安排，协程可以在一个线程上挂起，然后在另一个线程上恢复执行。因此，许多协程可以并发运行，无需为每个协程单独分配线程。

> 即使同一个协程在不同线程上挂起和恢复，也能保证它在恢复后可以访问挂起前写入的值。
>
{style="tip"}

调度器和[协程作用域](#coroutine-scope-and-structured-concurrency)共同决定协程在何时、何处运行。作用域管理协程的生命周期，调度器决定执行代码所用的线程。

> 无需为每个协程单独指定调度器。默认情况下，协程会继承父作用域的调度器。要让协程在不同的上下文中执行，可以另行指定调度器。
> 
> 如果协程上下文中没有调度器，启动协程的构建器默认使用 `Dispatchers.Default`。
>
{style="note"}

`kotlinx.coroutines` 库为不同场景提供了不同的调度器。例如，[`Dispatchers.Default`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-default.html) 在共享线程池中执行协程，让后台任务与主线程分开运行，适合数据处理等 CPU 密集型操作。

要为 `CoroutineScope.launch()` 这样的协程构建器指定调度器，请将调度器作为实参传入。

```kotlin
suspend fun runWithDispatcher() = coroutineScope { // this: CoroutineScope
    this.launch(Dispatchers.Default) {
        println("Running on ${Thread.currentThread().name}")
    }
}
```

也可以使用 `withContext()` 代码块，让其中的所有代码在指定的调度器上运行。

```kotlin
// Imports the kotlin.time.Duration to enable expressing duration in milliseconds
import kotlin.time.Duration.Companion.milliseconds

import kotlinx.coroutines.*

//sampleStart
suspend fun main() = withContext(Dispatchers.Default) { // this: CoroutineScope
    println("Running withContext block on ${Thread.currentThread().name}")

    val one = this.async {
        println("First calculation starting on ${Thread.currentThread().name}")
        val sum = (1L..500_000L).sum()
        delay(200L)
        println("First calculation done on ${Thread.currentThread().name}")
        sum
    }

    val two = this.async {
        println("Second calculation starting on ${Thread.currentThread().name}")
        val sum = (500_001L..1_000_000L).sum()
        println("Second calculation done on ${Thread.currentThread().name}")
        sum
    }

    // Waits for both calculations and prints the result
    println("Combined total: ${one.await() + two.await()}")
}
//sampleEnd
```
{kotlin-runnable="true"}

有关协程调度器的更多用法，以及 [`Dispatchers.IO`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-i-o.html) 和 [`Dispatchers.Main`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-main.html) 等其他调度器的介绍，请参阅[协程上下文与调度器](coroutine-context-and-dispatchers.md)。

## 协程和 JVM 线程的比较 {id="comparing-coroutines-and-jvm-threads"}

与 JVM 线程一样，协程可以并发执行代码。但协程是可挂起的计算过程，两者的底层工作方式有所不同。

_线程_ 由操作系统管理，可以在多个 CPU 核心上并行执行任务，是 JVM 实现并发的常用方式。创建平台线程时，操作系统会为它的栈分配内存，并通过内核在线程之间切换。这让线程具备强大的执行能力，同时也需要较多资源。每个平台线程通常需要几 MB 内存，JVM 通常只能同时管理几千个这样的线程。

协程无需绑定到特定线程。它可以在一个线程上挂起，在另一个线程上恢复，因此大量协程可以共享同一个线程池。协程挂起时，线程仍可执行其他任务。这使得协程比平台线程轻量得多，一个进程有可能同时运行数百万个协程而不耗尽系统资源。

![协程与线程的比较](coroutines-and-threads.svg){width="700"}

下面的示例启动 50,000 个协程，每个协程等待 5 秒，然后打印一个句点（`.`）。

```kotlin
import kotlin.time.Duration.Companion.seconds
import kotlinx.coroutines.*

suspend fun main() {
    withContext(Dispatchers.Default) {
        // Launches 50,000 coroutines that each wait five seconds, then print a period
        printPeriods()
    }
}

//sampleStart
suspend fun printPeriods() = coroutineScope { // this: CoroutineScope
    // Launches 50,000 coroutines that each wait five seconds, then print a period
    repeat(50_000) {
        this.launch {
            delay(5.seconds)
            print(".")
        }
    }
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

下面改用 JVM 线程实现同样的功能。

```kotlin
import kotlin.concurrent.thread

fun main() {
    repeat(50_000) {
        thread {
            Thread.sleep(5000L)
            print(".")
        }
    }
}
```
{kotlin-runnable="true" validate="false"}

由于每个线程都需要独立的栈，运行这个版本要占用更多内存。50,000 个线程可能占用多达 100 GB 内存，而在这个示例中，同样数量的协程约占用 500 MB。

根据操作系统、JDK 版本和相关设置的不同，使用 JVM 线程的版本可能会出现内存不足错误，也可能会降低线程创建速度，以避免同时运行过多线程。

## 下一步 {id="what-s-next"}

* 通过[组合挂起函数](composing-suspending-functions.md)了解如何组合多个挂起函数。
* 通过[取消与超时](coroutines-cancellation.md)了解如何取消协程和处理超时。
* 通过[协程上下文与调度器](coroutine-context-and-dispatchers.md)深入了解协程执行和线程管理。
* 通过[流](coroutines-flow.md)了解如何返回多个异步计算的值。
