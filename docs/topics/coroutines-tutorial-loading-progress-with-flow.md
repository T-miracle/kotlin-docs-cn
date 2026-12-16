<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url> <show-structure depth="2"/>

[//]: # (title: 教程四：使用流显示加载进度)

<web-summary>在 Kotlin 协程与流教程的第四部分，学习如何使用流报告加载进度。</web-summary>

到目前为止，你实现的加载函数都要等所有评论加载完毕后才会返回文章。

这一部分将使用[流](coroutines-flow.md)加载每篇文章的评论，并生成对应的 `Article` 对象。这样，应用就能逐篇显示文章，无需等待完整列表加载完毕。

## 流 {id="flows"}

_流_ 表示一系列可异步产生的值。挂起函数一次调用返回一个值，而流可以随着时间的推移依次产生多个值。

在流中，产生值的代码称为 _发射器_，消费这些值的代码称为 _收集器_。

构建函数 [`flow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/flow.html) 用于创建[_冷流_](coroutines-flow.md#cold-flows)。只有收集器开始收集时，冷流才会产生值。每个收集器都会触发一次新的、相互独立的流执行过程。

在 `flow()` 代码块中，使用 [`emit()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-flow-collector/emit.html) 函数发射值。

```kotlin
fun messageFlow(): Flow<String> = flow {
    emit("Loading")
    emit("Finished")
}
```

> 在 `flow()` 代码块中可以调用挂起函数。
>
{style="tip"}

要收集流发射的值，请使用 [`collect()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/collect.html)。传给 `collect()` 的 Lambda 表达式会依次接收每个值。

```kotlin
suspend fun printMessages() {
    messageFlow().collect { message ->
        println(message)
    }
}
```

### 任务：实现进度报告 {id="task-implement-progress-reporting"}

打开 `desktop-client/src/jvmMain/.../articles/tasks/Task4Progress.kt` 文件，找到包含 `TODO()` 占位符的 `observeArticlesLoading()` 函数。

```kotlin
// Task: Implement loading of articles and comments using flows (with progress!)
fun observeArticlesLoading(service: BlogService): Flow<Article> = flow {
    TODO()
}
```

以 `desktop-client/src/jvmMain/.../articles/tasks/Task1BlockVsSuspend.kt` 文件中挂起函数 `loadArticles()` 的顺序加载逻辑为基础实现这个函数。一次只加载一篇文章的评论，每篇文章的评论加载完毕后，立即发射对应的 `Article` 对象。

#### 进度报告提示 {initial-collapse-state="collapsed" collapsible="true" id="progress-reporting-tip"}

调用 `service.getArticleInfoList()`，将返回的列表保存在名为 `list` 的变量中。接着，参照挂起函数 `loadArticles()` 中构建 `Article` 的代码，改用 `for` 循环来构建对象。

```kotlin
val list = service.getArticleInfoList()
for (articleInfo in list) {
    emit(/* Create an Article object */)
}
```

#### 进度报告的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="progress-reporting-solution"}

1. 调用 `getArticleInfoList()` 并保存返回的列表。
2. 使用 `for` 循环逐个处理 `ArticleInfo` 对象。
3. 对每个对象执行以下操作。
    * 调用 `getComments()`。
    * 用文章信息和评论创建 `Article` 对象。
    * 使用 `emit()` 发射该 `Article` 对象。

```kotlin
// Task: Implement loading of articles and comments using flows (with progress!)
fun observeArticlesLoading(service: BlogService): Flow<Article> = flow {
    val list = service.getArticleInfoList()
    for (articleInfo in list) {
        emit(Article(articleInfo, service.getComments(articleInfo)))
    }
}
```

每次 `getComments()` 调用完成后，流都会发射一个 `Article` 对象。收集器会立即接收这个对象，更新界面上的结果。

### 观察加载进度 {id="observe-loading-progress"}

运行应用，从 **Loading Mode** 菜单中选择 **WITH_PROGRESS**，然后点击 **Load comments**。

在这种模式下，`ArticlesViewModel.loadComments()` 会调用 `observeArticlesLoading()`，将返回的 `Flow<Article>` 传给 `updateResultsWithProgress()`。

```kotlin
WITH_PROGRESS -> {
    val articleFlow = observeArticlesLoading(service)
    updateResultsWithProgress(articleFlow, startTime)
}
```

`observeArticlesLoading()` 返回的是冷流，因此应用要等到 `updateResultsWithProgress()` 开始收集它时才会加载文章。

![收集流时启动文章加载并更新界面上的结果](flow-tutorial-progress.svg){width="700"}

开始收集后，应用会按顺序请求评论，所以加载全部文章仍需约 10 秒。不过，流每发射一个 `Article` 对象，应用就会立即将它添加到界面上的结果中。

![加载过程中已显示部分文章的列表](load-progress.png){width="700"}

### 选做任务：为顺序加载编写测试 {initial-collapse-state="collapsed" collapsible="true" id="sequential-loading-tests-exercise"}

[Turbine](https://github.com/cashapp/turbine) 是一个用于测试 Kotlin 流的库，可以检查流发射的值以及流如何结束。本任务将用它逐个获取流发射的值，并验证流能否正常完成。

> 更简单的做法是对流调用 [`.toList()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/to-list.html) 扩展函数，将所有值收集到一个列表中。
>
{style="tip"}

要在 Turbine 测试中收集流，请对流调用 [`.test()`](https://cashapp.github.io/turbine/docs/1.x/-turbine/app.cash.turbine/test.html) 扩展函数。在传给 `.test()` 的 Lambda 表达式中，使用以下函数。

* [`awaitItem()`](https://cashapp.github.io/turbine/docs/1.x/-turbine/app.cash.turbine/await-item.html) 挂起等待流发射下一个值，并返回这个值。
* [`awaitComplete()`](https://cashapp.github.io/turbine/docs/1.x/-turbine/app.cash.turbine/await-complete.html) 验证流在发射所有预期值之后是否正常完成。

`.test()` 是挂起函数。要在测试中调用它，请使用 [`runTest()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-test/kotlinx.coroutines.test/run-test.html)，该函数会在协程中运行测试代码。

`runTest()` 通过推进虚拟时间，跳过由其测试调度器控制的延迟。这样既能保留模拟的加载时长，又能让测试快速完成。

例如，下面的测试会验证流是否先发射 `1`，调用 `delay()` 等待 1 秒，再发射 `2` 并正常完成。

```kotlin
@Test
fun `test a delayed flow`() = runTest {
    flow {
        emit(1)
        delay(1.seconds)
        emit(2)
    }.test {
        assertEquals(1, awaitItem())
        assertEquals(2, awaitItem())
        awaitComplete()
    }
}
```

要测量收集流所经过的虚拟时间，请结合使用 [`.measureTime()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.time/measure-time.html) 函数和 [`testScheduler.timeSource`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-test/kotlinx.coroutines.test/-test-coroutine-scheduler/time-source.html) 属性。在 `runTest()` 代码块中，该属性表示测试调度器的虚拟时间源，`.measureTime()` 则以 `Duration` 的形式返回经过的时间。

```kotlin
val totalTime = testScheduler.timeSource.measureTime {
    // Collect the flow
}
```

打开 `desktop-client/src/jvmTest/.../articles/exercises/SequentialTest.kt` 文件。以下测试函数中有待替换的 `TODO()` 占位符。

```kotlin
class SequentialTest {
    @Test
    fun `test observeArticlesLoading Result`() = runTest {
        TODO()
    }

    @Test
    fun `test observeArticlesLoading Duration`() = runTest {
        TODO()
    }
}
```

请实现以下两个测试。

* `test observeArticlesLoading Result()` 验证 `observeArticlesLoading()` 是否按顺序发射预期的 `Article` 对象。
* `test observeArticlesLoading Duration()` 验证收集流所耗用的虚拟时间是否符合预期。

将 `MockBlogService` 对象传给 `observeArticlesLoading()` 函数，并使用以下测试数据。

* `ArticlesFakeDataResults.expectedSequentialList.list` 包含预期的 `Article` 对象。
* `ArticlesFakeDataResults.expectedSequentialList.duration` 包含预期的加载时长。
* `ArticlesFakeData.getArticles().size` 给出需要从流中获取的值的个数。

#### 顺序加载测试的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="sequential-loading-tests-solution"}

按以下步骤实现 `test observeArticlesLoading Result()` 函数。

1. 创建一个可变列表，存储流发射的 `Article` 对象。
2. 将 `MockBlogService` 传给 `observeArticlesLoading()`，对返回的流调用 `.test()` 扩展函数。
3. 以 `ArticlesFakeData.getArticles().size` 为重复次数调用 `repeat()`。
4. 每次迭代时，调用 `awaitItem()` 并将返回的 `Article` 对象添加到可变列表中。
5. 调用 `awaitComplete()` 验证流是否正常完成。
6. 用 `assertEquals()` 比较收集到的对象列表与 `ArticlesFakeDataResults.expectedSequentialList.list`。
7. 按照 IDE 的提示导入所需符号。

```kotlin
import app.cash.turbine.test
import org.example.articles.data.ArticlesFakeDataResults
import org.example.articles.data.MockBlogService
import org.example.articles.model.Article
import org.example.data.ArticlesFakeData
import kotlin.test.assertEquals

@Test
fun `test observeArticlesLoading Result`() = runTest {
    val results = mutableListOf<Article>()
    observeArticlesLoading(MockBlogService).test {
        repeat(ArticlesFakeData.getArticles().size) {
            results += awaitItem()
        }
        awaitComplete()
    }
    assertEquals(
        expected = ArticlesFakeDataResults.expectedSequentialList.list,
        actual = results,
        message = "Wrong emission order/result for 'observeArticlesLoading' " +
                "(loading is sequential, so articles should arrive in list order)"
    )
}
```

按以下步骤实现 `test observeArticlesLoading Duration()` 测试。

1. 从 `kotlin.time` 包导入 `measureTime()` 函数。
2. 在 `testScheduler.timeSource.measureTime()` 代码块中收集流，并保存该函数返回的 `Duration`。
3. 将 `MockBlogService` 传给 `observeArticlesLoading()`，对返回的流调用 `.test()` 扩展函数。
4. 以 `ArticlesFakeData.getArticles().size` 为重复次数调用 `repeat()`，每次迭代时调用 `awaitItem()`。
5. 调用 `awaitComplete()` 验证流是否正常完成。
6. 用 `assertEquals()` 比较测得的时长与 `ArticlesFakeDataResults.expectedSequentialList.duration`。

```kotlin
import kotlin.time.measureTime

@Test
fun `test observeArticlesLoading Duration`() = runTest {
    val totalTime = testScheduler.timeSource.measureTime {
        observeArticlesLoading(MockBlogService).test {
            repeat(ArticlesFakeData.getArticles().size) { awaitItem() }
            awaitComplete()
        }
    }
    assertEquals(
        expected = ArticlesFakeDataResults.expectedSequentialList.duration,
        actual = totalTime,
        message = "Wrong total virtual time for 'observeArticlesLoading'"
    )
}
```

### 测试你的实现 {id="test-your-implementation"}

如果完成了选做的测试编写练习，请运行 `desktop-client/src/jvmTest/.../articles/exercises/SequentialTest.kt` 文件中的测试。否则，请运行 `desktop-client/src/jvmTest/.../articles/tasks/Task4ProgressKtTest.kt` 文件中提供的测试。

这些测试使用 [Turbine 库](https://github.com/cashapp/turbine)收集并检查流发射的值，验证 `observeArticlesLoading()` 是否符合以下要求。

* 按顺序发射预期的 `Article` 对象。
* 发射所有对象后正常完成。
* 顺序加载的耗时符合预期。

测试使用虚拟时间，因此无需实际等待模拟的延迟。

在下一部分，你将用 `channelFlow()` 并发加载评论，并在每个 `Article` 对象就绪时立即发射它。

## 下一步 {id="next-step"}

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="coroutines-tutorial-cancel-coroutines.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="coroutines-tutorial-channelflow.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
