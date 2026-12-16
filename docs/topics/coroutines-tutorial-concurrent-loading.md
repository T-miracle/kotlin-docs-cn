<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 教程二：并发加载)

<web-summary>在 Kotlin 协程与流教程的第二部分，学习如何使用协程并发加载数据。</web-summary>

上一部分让应用在加载文章时保持了响应，但评论请求仍然逐个执行。

多个协程可以并发运行，也可能并行执行。在这一部分，你将使用多个协程并发请求评论，缩短加载总耗时。

## 并发运行的协程 {id="concurrent-coroutines"}

如果一项操作可以在另一项操作完成前开始，这两项操作就能并发执行。在 JVM 上，多个协程可以在同一个线程上并发运行。当一个协程挂起时，它会暂时让出线程，另一个协程就可以在这个线程上运行。

![两个协程与其他任务共用一个线程。协程启动后可以挂起，稍后再恢复执行，线程在此期间可以处理其他任务。](concurrent-coroutines.svg){width="700"}

要并发加载评论，你将为 `getArticleInfoList()` 返回的每个 `ArticleInfo` 对象分别启动一个协程。每个协程调用 `getComments(articleInfo)` 请求对应文章的评论。当一个协程在等待响应时挂起，UI 线程就能运行另一个协程，安排发送下一个 HTTP 请求。

这样，尽管 UI 线程一次只能执行一个协程，多个 HTTP 请求却可以同时处于进行中。

## 协程作用域与结构化并发 {id="coroutine-scopes-and-structured-concurrency"}

启动多个协程时，往往需要将它们作为一个整体来管理。_结构化并发_ 将每个子协程与启动它的作用域关联起来，让你可以统一管理这些协程。

可以使用协程构建函数 [`coroutineScope()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/coroutine-scope.html) 创建一个 `CoroutineScope`。该函数接收一个挂起 Lambda 表达式，并将新建的 `CoroutineScope` 作为 [Lambda 表达式的接收者](lambdas.md#function-literals-with-receiver)，这样就能在该作用域中启动子协程。

例如，下面的函数在该作用域上调用两次协程构建函数 [`.launch()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html)，启动两个子协程。每个子协程都会调用 [`delay()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/delay.html)，按 `Duration` 指定的时长挂起，同时让线程保持可用。要用秒表示时长，请从 `kotlin.time` 包导入扩展属性 `seconds`。

```kotlin
import kotlinx.coroutines.delay
import kotlin.time.Duration.Companion.seconds

suspend fun printMessages() = coroutineScope {
    launch {
        delay(1.seconds)
        println("Hello")
    }

    launch {
        delay(2.seconds)
        println("World")
    }
}
```

第一个子协程先恢复执行并打印 `Hello`，随后第二个子协程恢复执行并打印 `World`。只有当两个子协程都完成后，`printMessages()` 才会返回。

## 从协程返回值 {id="return-values-from-coroutines"}

除了协程构建函数 `.launch()`，也可以用 [`.async()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html) 启动协程。

这两个函数都是 `CoroutineScope` 的扩展函数，因此可以在 `coroutineScope()` 代码块中调用其中任意一个来启动子协程。

如何选择取决于是否需要协程返回结果。

* 如果协程无需产生结果，请用 `.launch()`。它会返回一个代表该协程的 [`Job`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/) 句柄。
* 如果需要结果，请用 `.async()`。它会返回一个 [`Deferred`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/) 句柄，代表协程完成后才能获取的结果。

要获取 `.async()` 启动的协程的结果，请调用 [`await()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/await.html)。如果结果尚未就绪，`await()` 会挂起调用方，直到目标协程完成，再返回结果。

```kotlin
suspend fun calculateAnswer(): Int = coroutineScope {
    val deferredAnswer: Deferred<Int> = async {
        6 * 7
    }

    deferredAnswer.await()
}
```

要一次获取多个 `Deferred` 句柄代表的结果，可以调用 [`.awaitAll()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/await-all.html) 扩展函数。所有协程都成功完成后，`.awaitAll()` 会以列表形式返回结果。

```kotlin
suspend fun calculateAnswers(): List<Int> = coroutineScope {
    val deferredAnswers: List<Deferred<Int>> = listOf(
        async { 6 * 7 },
        async { 7 * 8 }
    )

    deferredAnswers.awaitAll()
}
```

### 任务：实现并发加载 {id="task-implement-concurrent-loading"}

打开 `desktop-client/src/jvmMain/.../articles/tasks/Task2SequentialVsAsynchronous.kt` 文件。

找到其中带有 `TODO()` 占位符的 `loadArticlesConcurrently()` 函数。

```kotlin
// Task: Implement concurrent loading of articles
suspend fun loadArticlesConcurrently(service: BlogService): List<Article> = coroutineScope {
    TODO()
}
```

以 `Task1BlockVsSuspend.kt` 文件中的挂起函数 `loadArticles()` 为基础实现这个函数。并发加载不同 `ArticleInfo` 对象对应的评论，等所有 HTTP 请求完成后返回得到的 `Article` 对象。

#### 并发加载提示 {initial-collapse-state="collapsed" collapsible="true" id="concurrent-loading-tip"}

`loadArticlesConcurrently()` 已经通过 `coroutineScope()` 创建了一个 `CoroutineScope`。将挂起函数 `loadArticles()` 的加载逻辑复制到这个代码块中，再用 `.async()` 为每个 `ArticleInfo` 对象启动一个子协程。

可以参考下面的代码结构。

```kotlin
val deferredArticles: List<Deferred<Article>> = articleInfoList.map { article ->
    async {
        // Request the comments and create an Article object
    }
}
deferredArticles.awaitAll() // List<Article>
```

#### 并发加载的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="concurrent-loading-solution"}

一种实现方式如下。

1. 调用 `getArticleInfoList()` 请求所有可用的 `ArticleInfo` 对象。
2. 使用 `.map()` 扩展函数将每个 `ArticleInfo` 对象转换为一个 `Deferred<Article>` 句柄。
    * 调用 `.async()` 启动子协程。
    * 在协程中调用 `getComments()`，将文章信息和评论组合成一个 `Article` 对象。
3. 对得到的 `Deferred<Article>` 句柄列表调用 `.awaitAll()` 扩展函数。
4. 等所有子协程完成后，返回 `.awaitAll()` 生成的 `List<Article>`。

```kotlin
suspend fun loadArticlesConcurrently(service: BlogService): List<Article> = coroutineScope {
    service.getArticleInfoList()
        .map { article ->
            async {
                Article(
                    article,
                    service.getComments(article)
                )
            }
        }
        .awaitAll()
}
```

### 观察并发加载 {id="observe-concurrent-loading"}

运行应用，从 **Loading Mode** 菜单中选择 **CONCURRENT**，然后点击 **Load comments**。

应用在发送每个 HTTP 请求前无需等待上一个请求的响应。一个协程等待响应时，另一个协程就可以对另一个 `ArticleInfo` 对象调用 `getComments()`。

现在，加载时间从约 10 秒缩短到了约 2 秒。由于请求并发进行，总耗时主要取决于最长的模拟延迟，无需将所有延迟相加。

![并发加载](concurrent-loading.png){width="700"}

### 测试你的实现 {id="test-your-implementation"}

运行 `desktop-client/src/jvmTest/.../articles/tasks/Task2SequentialVsAsynchronousKtTest.kt` 文件中的测试。

测试会检查 `loadArticlesConcurrently()` 是否返回预期的 `Article` 对象，以及加载是否耗用了 2 秒虚拟时间，这与可能出现的最长模拟延迟相同。

在下一部分，你将了解结构化并发如何让并发加载支持取消。

## 下一步 {id="next-step"}

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="coroutines-tutorial-blocking-requests.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="coroutines-tutorial-cancel-coroutines.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
