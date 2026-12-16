<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url> <show-structure depth="2"/>

[//]: # (title: 教程五：使用 channelFlow 并发发射值)

<web-summary>在 Kotlin 协程与流教程的第五部分，学习如何使用 channelFlow() 并发发射值。</web-summary>

上一部分用流在每篇文章的评论加载完毕后显示文章，但应用仍是逐篇请求评论。

这一部分将使用 `channelFlow()` 并发加载多篇文章的评论。每篇文章的评论一旦就绪，应用就可以显示相应的 `Article` 对象。

## 使用 `channelFlow()` 函数并发发射值 {id="emit-values-concurrently-with-the-channelflow-function"}

如果只需在单个协程中依次发射值，使用 `flow()` 构建函数既简单又高效。如果需要从多个协程并发产生值，请使用 [`channelFlow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/channel-flow.html) 构建函数。

与 `flow()` 一样，`channelFlow()` 也创建冷流，但它通过[_通道_](channels.md)从多个协程发送值。它的代码块提供了用于启动子协程的 `CoroutineScope`，以及供子协程发送值的 [`SendChannel`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-send-channel/)。

在 `channelFlow()` 代码块中，按以下方式操作。

* 使用协程构建函数 `.launch()` 启动子协程。
* 使用 [`send()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-send-channel/send.html) 代替 `emit()` 来产生值。

例如，下面的函数启动两个子协程，向同一个流发送值。

```kotlin
fun messageFlow(): Flow<String> = channelFlow {
    launch {
        send("Hello")
    }

    launch {
        send("World")
    }
}
```

由于子协程并发运行，收集器接收这些值的顺序没有保证。

### 任务：并发加载时报告进度 {id="task-implement-concurrent-progress-reporting"}

打开 `desktop-client/src/jvmMain/.../articles/tasks/Task5AsyncProgress.kt` 文件，找到包含 `TODO()` 占位符的 `observeArticlesConcurrently()` 函数。

```kotlin
// Task: Implement concurrent loading of comments using flows
fun observeArticlesConcurrently(service: BlogService): Flow<Article> {
    TODO()
}
```

实现该函数，完成以下操作。

* 请求可用文章的列表。
* 为每个 `ArticleInfo` 对象启动一个子协程。
* 并发加载各篇文章的评论。
* 每篇文章的评论加载完毕后，发送对应的 `Article` 对象。

#### 并发加载进度报告提示 {initial-collapse-state="collapsed" collapsible="true" id="concurrent-progress-tip"}

使用 `channelFlow()` 创建流。在它的代码块中，使用 `for` 循环为每个 `ArticleInfo` 对象启动一个子协程。

```kotlin
for (articleInfo in list) {
    launch {
        send(/* Create an Article object */)
    }
}
```

每个子协程都可以独立调用挂起函数 `getComments()`，并发送得到的 `Article` 对象。

#### 并发加载进度报告的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="concurrent-progress-solution"}

1. 使用 `channelFlow()` 构建函数创建流。
2. 调用 `getArticleInfoList()` 并保存返回的列表。
3. 用 `for` 循环逐个处理 `ArticleInfo` 对象。
4. 对每个对象调用 `.launch()`，启动一个子协程来加载对应的评论。
5. 在每个子协程中执行以下操作。
    * 调用 `getComments()`。
    * 用文章信息和评论创建 `Article` 对象。
    * 使用 `send()` 发送该 `Article` 对象。

```kotlin
// Task: Implement concurrent loading of comments using flows
fun observeArticlesConcurrently(service: BlogService): Flow<Article> = channelFlow {
    val list = service.getArticleInfoList()
    for (articleInfo in list) {
        launch {
            send(Article(articleInfo, service.getComments(articleInfo)))
        }
    }
}
```

每次调用 `.launch()` 都会启动一个子协程，请求一篇文章的评论。`getComments()` 返回评论后，协程就会创建并发送相应的 `Article` 对象。

### 观察并发加载进度 {id="observe-concurrent-progress"}

运行应用，从 **Loading Mode** 菜单中选择 **CONCURRENT_WITH_PROGRESS**，然后点击 **Load comments**。

在这种模式下，`ArticlesViewModel.loadComments()` 会调用 `observeArticlesConcurrently()`，将返回的 `Flow<Article>` 传给 `updateResultsWithProgress()`。

```kotlin
CONCURRENT_WITH_PROGRESS -> {
    val articleFlow = observeArticlesConcurrently(service)
    updateResultsWithProgress(articleFlow, startTime)
}
```

`updateResultsWithProgress()` 开始收集流时，`channelFlow()` 代码块及其中的子协程就会启动。

子协程并发请求评论，并在每篇文章的评论就绪后发送相应的 `Article` 对象。应用每收到一个对象就更新一次界面上的文章列表。

加载大约需要两秒，文章会陆续显示。由于各个评论请求的耗时不同，文章的显示顺序也不固定。

![channelFlow 并发加载评论时文章陆续显示](concurrent-channelflow-loading.png){width="700"}

### 选做任务：为并发加载编写测试 {initial-collapse-state="collapsed" collapsible="true" id="concurrent-loading-tests-exercise"}

本练习以教程[上一部分](coroutines-tutorial-loading-progress-with-flow.md)的选做测试练习为基础。请继续使用 Turbine 库和相同的测试结构，用到的函数包括 `.test()`、`awaitItem()`、`awaitComplete()`、`runTest()` 和 `.measureTime()`。

> 更简单的做法是对流调用 [`.toSet()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/to-set.html) 扩展函数，将所有值直接收集到一个集中。
>
{style="tip"}

并发加载时，流发射值的顺序没有保证。要忽略顺序验证结果，请先用 [`.toSet()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/to-set.html) 扩展函数将预期列表和收集到的列表都转换为集，再进行比较。

与之前一样，可以用 `testScheduler.timeSource.measureTime()` 测量经过的虚拟时间。它返回 `Duration`，因此可以直接与 `ArticlesFakeDataResults.expectedConcurrentList.duration` 比较。

使用 [`assertTrue()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-true.html) 函数验证耗时是否未超过预期上限。

打开 `desktop-client/src/jvmTest/.../articles/exercises/AsyncProgressTurbineTest.kt` 文件。以下测试函数中有待替换的 `TODO()` 占位符。

```kotlin
class AsyncProgressTurbineTest {
    @Test
    fun `test observeArticlesConcurrently Result`() = runTest {
        TODO()
    }

    @Test
    fun `test observeArticlesConcurrently Duration`() = runTest {
        TODO()
    }
}
```

实现以下两个测试。

* `test observeArticlesConcurrently Result()` 验证 `observeArticlesConcurrently()` 是否发射了所有预期的 `Article` 对象，忽略发射顺序。
* `test observeArticlesConcurrently Duration()` 验证是否能在预期的并发加载时长内完成收集。

将 `MockBlogService` 对象传给 `observeArticlesConcurrently()` 函数，并使用以下测试数据。

* `ArticlesFakeDataResults.expectedConcurrentList.list` 包含预期的 `Article` 对象。
* `ArticlesFakeDataResults.expectedConcurrentList.duration` 包含加载时长的上限。
* `ArticlesFakeData.getArticles().size` 给出需要从流中获取的值的个数。

#### 并发加载测试的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="concurrent-loading-tests-solution"}

按以下步骤实现 `test observeArticlesConcurrently Result()` 函数。

1. 创建一个可变列表，存储流发射的 `Article` 对象。
2. 将 `MockBlogService` 传给 `observeArticlesConcurrently()`，对返回的流调用 `.test()` 扩展函数。
3. 以 `ArticlesFakeData.getArticles().size` 为重复次数调用 `repeat()`。
4. 每次迭代时，调用 `awaitItem()` 并将返回的 `Article` 对象添加到可变列表中。
5. 调用 `awaitComplete()` 验证流是否正常完成。
6. 用 `.toSet()` 扩展函数将预期列表和收集到的列表转换为集。
7. 用 `assertEquals()` 比较这两个集。
8. 按照 IDE 的提示导入所需符号。

```kotlin
import app.cash.turbine.test
import org.example.articles.data.ArticlesFakeDataResults
import org.example.articles.data.MockBlogService
import org.example.articles.model.Article
import org.example.data.ArticlesFakeData
import kotlin.test.assertEquals

@Test
fun `test observeArticlesConcurrently Result`() = runTest {
    val results = mutableListOf<Article>()
    observeArticlesConcurrently(MockBlogService).test {
        repeat(ArticlesFakeData.getArticles().size) {
            results += awaitItem()
        }
        awaitComplete()
    }
    assertEquals(
        expected = ArticlesFakeDataResults.expectedConcurrentList.list.toSet(),
        actual = results.toSet(),
        message = "Wrong set of emitted articles for 'observeArticlesConcurrently' " +
                "(order isn't guaranteed when loading concurrently, but all articles should still arrive)"
    )
}
```

按以下步骤实现 `test observeArticlesConcurrently Duration()` 测试。

1. 在 `testScheduler.timeSource.measureTime()` 代码块中收集流，并保存该函数返回的 `Duration`。
2. 将 `MockBlogService` 传给 `observeArticlesConcurrently()`，对返回的流调用 `.test()` 扩展函数。
3. 以 `ArticlesFakeData.getArticles().size` 为重复次数调用 `repeat()`，每次迭代时调用 `awaitItem()`。
4. 调用 `awaitComplete()` 验证流是否正常完成。
5. 将 `ArticlesFakeDataResults.expectedConcurrentList.duration` 保存为预期上限。
6. 用 `assertTrue()` 验证耗时未超过预期上限。
7. 从 `kotlin.test` 导入 `assertTrue()`，从 `kotlin.time` 导入 `.measureTime()`。

```kotlin
import kotlin.test.assertTrue
import kotlin.time.measureTime

@Test
fun `test observeArticlesConcurrently Duration`() = runTest {
    val totalTime = testScheduler.timeSource.measureTime {
        observeArticlesConcurrently(MockBlogService).test {
            repeat(ArticlesFakeData.getArticles().size) { awaitItem() }
            awaitComplete()
        }
    }
    val upperBound = ArticlesFakeDataResults.expectedConcurrentList.duration
    assertTrue(
        totalTime <= upperBound,
        "Concurrent loading took $totalTime of virtual time, expected at most $upperBound"
    )
}
```

### 测试你的实现 {id="test-your-implementation"}

如果完成了选做的测试编写练习，请运行 `desktop-client/src/jvmTest/.../articles/exercises/AsyncProgressTurbineTest.kt` 文件中的测试。否则，请运行 `desktop-client/src/jvmTest/.../articles/tasks/Task5AsyncProgressKtTest.kt` 文件中的测试。

测试通过 Turbine 库收集流，并检查 `observeArticlesConcurrently()` 是否满足以下要求。

* 发送全部预期的 `Article` 对象，不限制顺序。
* 发送所有对象后正常完成。
* 在预期的并发加载时长内完成。

由于并发加载无法保证对象的发射顺序，结果测试会先将列表转为集再比较。

在下一部分，你将处理因网络不稳定导致请求失败时抛出的异常。

## 下一步 {id="next-step"}

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="coroutines-tutorial-loading-progress-with-flow.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="coroutines-tutorial-exceptions.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
