<!--- TEST_NAME ChannelsGuideTest -->
<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 通道)

通过 `Deferred` 可以方便地在协程之间传递单个值。如果需要传递一连串值，可以使用通道。

## 通道基础 {id="channel-basics"}

[通道](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-channel/)是一种在协程之间传递数据的通信原语。一个协程可以向通道 _发送_ 数据，另一个协程可以从通道 _接收_ 这些数据。

![使用通道](using-channel.png)

下面是一个示例。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

fun main() = runBlocking {
//sampleStart
    val channel = Channel<Int>()
    launch {
        // this might be heavy CPU-consuming computation or async logic, 
        // we'll just send five squares
        for (x in 1..5) channel.send(x * x)
    }
    // here we print five received integers:
    repeat(5) { println(channel.receive()) }
    println("Done!")
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-01.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-01.kt).
>
{style="note"}

代码输出如下。

```text
1
4
9
16
25
Done!
```

<!--- TEST -->

发送（生产）数据的协程通常称为生产者，接收（消费）数据的协程称为消费者。一个通道可以有一个或多个生产者，也可以有一个或多个消费者。

![多个协程共用通道](using-channel-many-coroutines.png)

当多个协程从同一通道接收数据时，每个元素只会交给一个消费者处理一次。元素被接收后，会立即从通道中移除。

通道在概念上与 `BlockingQueue` 很相似。关键区别在于，通道使用可挂起的 [send][SendChannel.send] 和 [receive][ReceiveChannel.receive]，分别替代阻塞式的 `put` 和 `take`。

### 通道接口 {id="channel-interfaces"}

通道有三个相关接口，即 `SendChannel`、`ReceiveChannel` 和 `Channel`，其中 `Channel` 继承前两个接口。通常，创建通道后，会将其作为 `SendChannel` 实例传给生产者，让生产者只能发送数据。向消费者传递的则是 `ReceiveChannel` 实例，让消费者只能接收数据。`send` 和 `receive` 都声明为挂起函数。

```kotlin
interface SendChannel<in E> {
    suspend fun send(element: E)
    fun close(): Boolean
}

interface ReceiveChannel<out E> {
    suspend fun receive(): E
}

interface Channel<E> : SendChannel<E>, ReceiveChannel<E>
```

生产者可以关闭通道，表示不会再发送新元素。

## 通道类型 {id="channel-types"}

库中定义了多种通道，它们的区别在于内部可以存储多少个元素，以及调用 `send()` 时是否可能挂起。对于各种仍处于打开状态的通道，`receive()` 的行为相似。有可用元素时接收一个元素，否则挂起等待。

<deflist collapsible="true">
   <def title="无限容量通道" id="unlimited-channel">
       <p>无限容量通道最接近普通队列。生产者可以不断发送元素，通道容量不设上限，调用 <code>send()</code> 不会挂起。如果程序耗尽内存，就会出现内存不足错误。消费者尝试从空通道接收元素时，会挂起等待，直到有新元素发送过来。</p>
       <img src="unlimited-channel.png" alt="无限容量通道" width="500"/>
   </def>
   <def title="缓冲通道" id="buffered-channel">
       <p>缓冲通道的容量由指定的数值限制。生产者可以不断发送元素，通道会在内部保存这些元素，直到占满缓冲区。缓冲区满后，下一次调用 <code>send()</code> 会挂起，直到有空间可用。</p>
       <img src="buffered-channel.png" alt="缓冲通道" width="500"/>
   </def>
   <def title="会合通道" id="rendezvous-channel">
       <p>会合通道没有缓冲区，相当于容量为零的缓冲通道。先调用的函数（<code>send()</code> 或 <code>receive()</code>）会挂起，等待另一方调用对应的函数。</p>
       <p>调用 <code>send()</code> 时，如果没有已挂起的 <code>receive()</code> 在等待接收元素，<code>send()</code> 就会挂起。同样，调用 <code>receive()</code> 时，如果没有已挂起的 <code>send()</code> 在等待发送元素，<code>receive()</code> 也会挂起。</p>
       <p>这种通道称为“会合”（rendezvous）通道，正是因为 <code>send()</code> 和 <code>receive()</code> 需要相互等待，直到双方都准备就绪。</p>
       <img src="rendezvous-channel.png" alt="会合通道" width="500"/>
   </def>
   <def title="合并通道" id="conflated-channel">
       <p>发送到合并通道的新元素会覆盖之前尚未接收的元素，因此接收者总是只能获取最新的元素。调用 <code>send()</code> 不会挂起。</p>
       <img src="conflated-channel.gif" alt="合并通道" width="500"/>
   </def>
</deflist>

创建通道时，可以指定通道类型。如果需要缓冲通道，也可以指定缓冲区大小。

```kotlin
val rendezvousChannel = Channel<String>()
val bufferedChannel = Channel<String>(10)
val conflatedChannel = Channel<String>(CONFLATED)
val unlimitedChannel = Channel<String>(UNLIMITED)
```

`Channel()` 函数默认创建会合通道。下文大部分示例都使用这种类型。有关使用缓冲区的示例，请参阅[缓冲通道](#buffered-channels)。

<!--- CLEAR -->

## 关闭和遍历通道 {id="closing-and-iteration-over-channels"}

与普通队列不同，通道可以关闭，表示不会再有新元素到来。接收方可以方便地使用普通的 `for` 循环从通道接收元素。
 
从概念上说，调用 [close][SendChannel.close] 就像向通道发送一个特殊的关闭标记。接收方收到这个标记后，迭代就会停止。这样可以保证在正常关闭前发送的所有元素都会被接收。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

fun main() = runBlocking {
//sampleStart
    val channel = Channel<Int>()
    launch {
        for (x in 1..5) channel.send(x * x)
        channel.close() // we're done sending
    }
    // here we print received values using `for` loop (until the channel is closed)
    for (y in channel) println(y)
    println("Done!")
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-02.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-02.kt).
>
{style="note"}

<!--- TEST 
1
4
9
16
25
Done!
-->

## 构建通道生产者 {id="building-channel-producers"}

在并发代码中，经常需要让一个协程产生一系列元素。这是 _生产者与消费者_ 模式的一部分。可以把这样的生产者封装为一个以通道为参数的函数，但这与通过函数返回值传递结果的惯用写法不太一致。

使用协程构建器 [produce] 可以方便地让生产者返回通道。消费端则可以用扩展函数 [consumeEach] 代替 `for` 循环。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

//sampleStart
fun CoroutineScope.produceSquares(): ReceiveChannel<Int> = produce {
    for (x in 1..5) send(x * x)
}

fun main() = runBlocking {
    val squares = produceSquares()
    squares.consumeEach { println(it) }
    println("Done!")
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-03.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-03.kt).
>
{style="note"}

<!--- TEST 
1
4
9
16
25
Done!
-->

## 流水线 {id="pipelines"}

流水线是一种分阶段处理数据的模式。首先，一个协程产生一连串值，这个过程可以无限持续。

```kotlin
fun CoroutineScope.produceNumbers() = produce<Int> {
    var x = 1
    while (true) send(x++) // infinite stream of integers starting from 1
}
```

然后，另一个或多个协程接收这些值，处理后输出新的结果。下面的例子只计算每个数的平方。

```kotlin
fun CoroutineScope.square(numbers: ReceiveChannel<Int>): ReceiveChannel<Int> = produce {
    for (x in numbers) send(x * x)
}
```

主程序负责启动并连接整条流水线。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

fun main() = runBlocking {
//sampleStart
    val numbers = produceNumbers() // produces integers from 1 and on
    val squares = square(numbers) // squares integers
    repeat(5) {
        println(squares.receive()) // print first five
    }
    println("Done!") // we are done
    coroutineContext.cancelChildren() // cancel children coroutines
//sampleEnd
}

fun CoroutineScope.produceNumbers() = produce<Int> {
    var x = 1
    while (true) send(x++) // infinite stream of integers starting from 1
}

fun CoroutineScope.square(numbers: ReceiveChannel<Int>): ReceiveChannel<Int> = produce {
    for (x in numbers) send(x * x)
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-04.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-04.kt).
>
{style="note"}

<!--- TEST 
1
4
9
16
25
Done!
-->

> 所有创建协程的函数都定义为 [CoroutineScope] 的扩展函数，因此可以借助[结构化并发](composing-suspending-functions.md#structured-concurrency-with-async)避免应用中残留仍在运行的全局协程。
>
{style="note"}

## 用流水线生成素数 {id="prime-numbers-with-pipeline"}

下面用生成素数的例子进一步演示协程流水线的用法。先生成一个无限数列。

```kotlin
fun CoroutineScope.numbersFrom(start: Int) = produce<Int> {
    var x = start
    while (true) send(x++) // infinite stream of integers from start
}
```

下面这个流水线阶段负责筛选输入的数字，移除所有能被给定素数整除的数。

```kotlin
fun CoroutineScope.filter(numbers: ReceiveChannel<Int>, prime: Int) = produce<Int> {
    for (x in numbers) if (x % prime != 0) send(x)
}
```

现在可以构建流水线了。从 2 开始生成数字，从当前通道取出一个素数，每找到一个素数就启动一个新的流水线阶段。
 
```
numbersFrom(2) -> filter(2) -> filter(3) -> filter(5) -> filter(7) ... 
```
 
下面的示例在主线程的上下文中运行整条流水线，打印前十个素数。所有协程都启动在主协程 [runBlocking] 的作用域内，因此无需显式维护已启动协程的列表。打印前十个素数后，调用扩展函数 [cancelChildren][kotlin.coroutines.CoroutineContext.cancelChildren] 即可取消所有子协程。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

fun main() = runBlocking {
//sampleStart
    var cur = numbersFrom(2)
    repeat(10) {
        val prime = cur.receive()
        println(prime)
        cur = filter(cur, prime)
    }
    coroutineContext.cancelChildren() // cancel all children to let main finish
//sampleEnd    
}

fun CoroutineScope.numbersFrom(start: Int) = produce<Int> {
    var x = start
    while (true) send(x++) // infinite stream of integers from start
}

fun CoroutineScope.filter(numbers: ReceiveChannel<Int>, prime: Int) = produce<Int> {
    for (x in numbers) if (x % prime != 0) send(x)
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-05.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-05.kt).
>
{style="note"}

代码输出如下。

```text
2
3
5
7
11
13
17
19
23
29
```

<!--- TEST -->

也可以用标准库的 [`iterator`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/iterator.html) 协程构建器构建相同的流水线。将 `produce` 换成 `iterator`，`send` 换成 `yield`，`receive` 换成 `next`，`ReceiveChannel` 换成 `Iterator`，再移除协程作用域即可。此时也不再需要 `runBlocking`。不过，上例中使用通道的流水线有一个优势，在 [Dispatchers.Default] 上下文中运行时，它可以真正利用多个 CPU 核心。

实际上，用这种方式查找素数效率很低。真实的流水线往往需要调用其他挂起函数，例如异步访问远程服务。`sequence` 和 `iterator` 不允许任意挂起，因此无法用来构建这类流水线。完全异步的 `produce` 则没有这种限制。
 
## 扇出 {id="fan-out"}

多个协程可以从同一个通道接收元素，分担工作。先创建一个定期产生整数的生产者协程，每秒产生十个数。

```kotlin
fun CoroutineScope.produceNumbers() = produce<Int> {
    var x = 1 // start from 1
    while (true) {
        send(x++) // produce next
        delay(100) // wait 0.1s
    }
}
```

接下来可以创建多个处理协程。这里每个协程只打印自己的 ID 和接收到的数字。

```kotlin
fun CoroutineScope.launchProcessor(id: Int, channel: ReceiveChannel<Int>) = launch {
    for (msg in channel) {
        println("Processor #$id received $msg")
    }    
}
```

现在启动五个处理协程，让它们运行将近一秒，观察结果。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

fun main() = runBlocking<Unit> {
//sampleStart
    val producer = produceNumbers()
    repeat(5) { launchProcessor(it, producer) }
    delay(950)
    producer.cancel() // cancel producer coroutine and thus kill them all
//sampleEnd
}

fun CoroutineScope.produceNumbers() = produce<Int> {
    var x = 1 // start from 1
    while (true) {
        send(x++) // produce next
        delay(100) // wait 0.1s
    }
}

fun CoroutineScope.launchProcessor(id: Int, channel: ReceiveChannel<Int>) = launch {
    for (msg in channel) {
        println("Processor #$id received $msg")
    }    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-06.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-06.kt).
>
{style="note"}

输出类似如下。每个整数具体由哪个处理协程接收，可能因运行而异。

```text
Processor #2 received 1
Processor #4 received 2
Processor #0 received 3
Processor #1 received 4
Processor #3 received 5
Processor #2 received 6
Processor #4 received 7
Processor #0 received 8
Processor #1 received 9
Processor #3 received 10
```

<!--- TEST lines.size == 10 && lines.withIndex().all { (i, line) -> line.startsWith("Processor #") && line.endsWith(" received ${i + 1}") } -->

取消生产者协程会关闭它的通道，因此处理协程最终也会结束对通道的遍历。

注意，`launchProcessor` 中显式使用 `for` 循环遍历通道来实现扇出。这种写法适合多个协程共同消费一个通道。某个处理协程失败时，循环本身不会取消通道，其他仍在运行的协程可以继续接收元素。如果改用 `consumeEach`，该处理协程无论正常结束还是异常退出，都会取消底层通道。

## 扇入 {id="fan-in"}

多个协程也可以向同一个通道发送元素。例如，可以创建一个传递字符串的通道，再定义一个挂起函数，按指定的时间间隔向通道反复发送指定字符串。

```kotlin
suspend fun sendString(channel: SendChannel<String>, s: String, time: Long) {
    while (true) {
        delay(time)
        channel.send(s)
    }
}
```

下面启动两个发送字符串的协程，观察执行结果。它们都是主协程的子协程，在主线程上下文中运行。

<!--- CLEAR -->

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

fun main() = runBlocking {
//sampleStart
    val channel = Channel<String>()
    launch { sendString(channel, "foo", 200L) }
    launch { sendString(channel, "BAR!", 500L) }
    repeat(6) { // receive first six
        println(channel.receive())
    }
    coroutineContext.cancelChildren() // cancel all children to let main finish
//sampleEnd
}

suspend fun sendString(channel: SendChannel<String>, s: String, time: Long) {
    while (true) {
        delay(time)
        channel.send(s)
    }
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-07.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-07.kt).
>
{style="note"}

输出如下。

```text
foo
foo
BAR!
foo
foo
BAR!
```

<!--- TEST -->

## 缓冲通道 {id="buffered-channels"}

此前的示例使用的是没有缓冲区的会合通道。

[Channel()] 工厂函数和 [produce] 构建器都接收可选参数 `capacity`，用于指定 _缓冲区大小_。缓冲区允许发送方连续发送多个元素后再挂起。这类似于指定容量的 `BlockingQueue`，不过队列满时阻塞的是线程。

观察以下代码的行为。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

fun main() = runBlocking<Unit> {
//sampleStart
    val channel = Channel<Int>(4) // create buffered channel
    val sender = launch { // launch sender coroutine
        repeat(10) {
            println("Sending $it") // print before sending each element
            channel.send(it) // will suspend when buffer is full
        }
    }
    // don't receive anything... just wait....
    delay(1000)
    sender.cancel() // cancel sender coroutine
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-08.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-08.kt).
>
{style="note"}

虽然缓冲通道的容量为 _4_，但程序会打印 _5_ 次 “sending”。

```text
Sending 0
Sending 1
Sending 2
Sending 3
Sending 4
```

<!--- TEST -->

前四个元素会进入缓冲区，发送方尝试发送第五个元素时才会挂起。

## 通道的公平性 {id="channels-are-fair"}

多个协程对通道发起的发送和接收操作会按调用顺序得到 _公平_ 处理。通道遵循先进先出规则，例如最先调用 `receive` 的协程会最先收到元素。在下面的示例中，两个协程 “ping” 和 “pong” 从共享的 “table” 通道接收 “ball” 对象。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

//sampleStart
data class Ball(var hits: Int)

fun main() = runBlocking {
    val table = Channel<Ball>() // a shared table
    launch { player("ping", table) }
    launch { player("pong", table) }
    table.send(Ball(0)) // serve the ball
    delay(1000) // delay 1 second
    coroutineContext.cancelChildren() // game over, cancel them
}

suspend fun player(name: String, table: Channel<Ball>) {
    for (ball in table) { // receive the ball in a loop
        ball.hits++
        println("$name $ball")
        delay(300) // wait a bit
        table.send(ball) // send the ball back
    }
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-09.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-09.kt).
>
{style="note"}

“ping” 协程先启动，因此它先接到球。尽管它把球发回球桌后立即再次开始接球，但 “pong” 协程已经在等待接球，所以这次会由 “pong” 接到球。

```text
ping Ball(hits=1)
pong Ball(hits=2)
ping Ball(hits=3)
pong Ball(hits=4)
```

<!--- TEST -->

有时，执行器的调度方式可能让通道看起来不公平。详情请参阅[相关问题](https://github.com/Kotlin/kotlinx.coroutines/issues/111)。

## 定时通道 {id="ticker-channels"}

定时通道是一种特殊的会合通道，按照指定的时间间隔产生 `Unit`。它单独使用时作用有限，但可以用来构建基于时间的复杂 [produce] 流水线，以及执行窗口处理等依赖时间的操作的运算符。也可以在 [select] 中使用定时通道，在每次计时触发时执行操作。

使用工厂函数 [ticker] 可以创建定时通道。不再需要新元素时，请对该通道调用 [ReceiveChannel.cancel]。

下面通过示例观察它的工作方式。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.channels.*

//sampleStart
fun main() = runBlocking<Unit> {
    val tickerChannel = ticker(delayMillis = 200, initialDelayMillis = 0) // create a ticker channel
    var nextElement = withTimeoutOrNull(1) { tickerChannel.receive() }
    println("Initial element is available immediately: $nextElement") // no initial delay

    nextElement = withTimeoutOrNull(100) { tickerChannel.receive() } // all subsequent elements have 200ms delay
    println("Next element is not ready in 100 ms: $nextElement")

    nextElement = withTimeoutOrNull(120) { tickerChannel.receive() }
    println("Next element is ready in 200 ms: $nextElement")

    // Emulate large consumption delays
    println("Consumer pauses for 300ms")
    delay(300)
    // Next element is available immediately
    nextElement = withTimeoutOrNull(1) { tickerChannel.receive() }
    println("Next element is available immediately after large consumer delay: $nextElement")
    // Note that the pause between `receive` calls is taken into account and next element arrives faster
    nextElement = withTimeoutOrNull(120) { tickerChannel.receive() }
    println("Next element is ready in 100ms after consumer pause in 300ms: $nextElement")

    tickerChannel.cancel() // indicate that no more elements are needed
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}
<!--- KNIT example-channel-10.kt -->
> 查看[完整代码](https://github.com/Kotlin/kotlinx.coroutines/blob/master/kotlinx-coroutines-core/jvm/test/guide/example-channel-10.kt).
>
{style="note"}

程序会打印以下几行。

```text
Initial element is available immediately: kotlin.Unit
Next element is not ready in 100 ms: null
Next element is ready in 200 ms: kotlin.Unit
Consumer pauses for 300ms
Next element is available immediately after large consumer delay: kotlin.Unit
Next element is ready in 100ms after consumer pause in 300ms: kotlin.Unit
```

<!--- TEST -->

[ticker] 会考虑消费者可能出现的停顿。默认情况下，发生停顿后，它会调整产生下一个元素前的延迟，尽量保持固定的生成频率。
 
如果希望在元素之间保持固定延迟，可以将 `mode` 参数设为 [TickerMode.FIXED_DELAY]。

<!--- MODULE kotlinx-coroutines-core -->
<!--- INDEX kotlinx.coroutines -->

[CoroutineScope]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope/index.html
[runBlocking]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html
[kotlin.coroutines.CoroutineContext.cancelChildren]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/cancel-children.html
[Dispatchers.Default]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-default.html

<!--- INDEX kotlinx.coroutines.channels -->

[SendChannel.send]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-send-channel/send.html
[ReceiveChannel.receive]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-receive-channel/receive.html
[SendChannel.close]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-send-channel/close.html
[produce]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/produce.html
[consumeEach]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/consume-each.html
[Channel()]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-channel.html
[ticker]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/ticker.html
[ReceiveChannel.cancel]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-receive-channel/cancel.html
[TickerMode.FIXED_DELAY]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-ticker-mode/-f-i-x-e-d_-d-e-l-a-y/index.html

<!--- INDEX kotlinx.coroutines.selects -->

[select]: https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.selects/select.html

<!--- END -->
