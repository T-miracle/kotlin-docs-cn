<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 教程三：通过结构化并发取消并发加载)

<web-summary>在 Kotlin 协程与流教程的第三部分，了解结构化并发如何让多个协程一起响应取消请求。</web-summary>

并发加载时，应用会启动多个子协程来请求评论。当不再需要加载数据时，应用必须能一起停止这些协程。例如，用户可能会关闭窗口、离开当前页面，或在耗时的加载操作完成前主动取消。此时，应用可以停止剩余工作，避免在后台继续运行。

本节将带你了解协程如何响应取消请求。

## 取消协程 {id="cancel-coroutines"}

协程的 `Job` 句柄表示它的生命周期和父子关系。你可以通过它请求协程提前停止。

协程构建函数 `.launch()` 返回 `Job`，`.async()` 返回 `Deferred`。由于 `Deferred` 实现了 `Job` 接口，两者都支持相同的取消操作。

要请求取消协程，请在其 `Job` 句柄上调用 [`cancel()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/cancel.html)。

在 Articles 应用中，`ArticlesViewModel.loadComments()` 将 `loadingScope.launch()` 返回的 `Job` 保存在 `loadingJob` 属性中。点击 **Cancel** 时，`ArticlesViewModel.cancelLoading()` 就会对该 `Job` 调用 `cancel()`。

## 取消的传播 {id="cancellation-propagation"}

上一部分的 `loadArticlesConcurrently()` 函数使用 `coroutineScope()` 将每个子协程与负责加载的父协程关联起来。结构化并发确保取消一个协程时，它的所有子协程也会被取消。这种行为称为 _取消传播_。

在 **CONCURRENT** 模式下，每次调用 `.async()` 都会启动一个子协程，为一个 `ArticleInfo` 对象请求评论。当应用取消负责加载的父协程时，取消请求会传播到这些子协程，让它们也停止工作。

### 挂起点与取消 {id="suspension-points-and-cancellation"}

Kotlin 协程的取消是 _协作式_ 的。协程在挂起或显式检查取消状态时响应取消请求。

收到取消请求后，如果没有显式检查，协程仍会继续执行，直到到达可能挂起的位置，即 _挂起点_。如果协程在此处挂起，支持取消的挂起函数就会检查它是否已被取消。如果已取消，函数会抛出 `CancellationException`，中止当前操作。

`loadArticlesConcurrently()` 中的每个子协程都会调用挂起函数 `getComments()`。它可以在等待 HTTP 响应时挂起，让协程有机会在该挂起点响应取消请求。

如果协程在等待 HTTP 响应时被取消，Ktor 客户端就会取消请求。在这个项目中，本地服务器还配置了 Ktor 的 [`HttpRequestLifecycle`](https://api.ktor.io/ktor-server-core/io.ktor.server.http/-http-request-lifecycle.html)，用于取消处理相应请求的协程。

### 在 `GlobalScope` 中启动协程 {id="start-coroutines-in-globalscope"}

有时，你可能希望启动一个独立于其他协程、可以在应用的整个生命周期内持续运行的协程。[`GlobalScope`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-global-scope/) 对象提供了一个与负责加载的父协程无关的作用域。

通过 `GlobalScope.async()` 启动的协程与加载协程没有父子关系。因此，取消加载协程时，它不会自动取消。

仍然可以对该协程自己的 `Deferred` 句柄调用 `cancel()` 来取消它。但在 `GlobalScope` 中启动协程会打破结构化并发的父子关系，所以取消请求不会自动传播过来。

> `GlobalScope` 是需要谨慎使用的 API，请尽量避免在生产应用中使用。
>
> 即使任务需要在应用的整个生命周期内保持活动状态，也建议使用与应用生命周期绑定的专用 `CoroutineScope`。
> 这样可以通过结构化并发将应用级协程关联起来，便于统一管理。
>
> 本任务使用 `GlobalScope` 是为了展示脱离结构化并发运行协程的风险。
>
{style="warning"}

### 任务：用 `GlobalScope` 实现加载 {id="task-implement-loading-with-globalscope"}

打开 `desktop-client/src/jvmMain/.../articles/tasks/Task3StructuredConcurrency.kt` 文件，找到包含 `TODO()` 占位符的 `loadArticlesNonCancelable()` 函数。

```kotlin
// Run both versions and try to cancel
suspend fun loadArticlesNonCancelable(service: BlogService): List<Article> {
    TODO()
}
```

> 从 **Loading Mode** 菜单中选择 **NON_CANCELABLE** 时，应用会调用这个函数。
>
{style="tip"}

以上一项任务的 `loadArticlesConcurrently()` 函数为基础，在 `GlobalScope` 中启动请求评论的协程，等所有协程都完成后返回得到的 `Article` 对象。

#### 使用 `GlobalScope` 加载的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="global-scope-loading-solution"}

1. 调用 `getArticleInfoList()` 并保存返回的列表。
2. 用 `.map()` 扩展函数处理每个 `ArticleInfo` 对象。
3. 在 `.map()` 中调用 `GlobalScope.async()`，在新协程中完成以下操作。
    * 调用 `getComments()`。
    * 用文章信息和评论创建 `Article` 对象。
4. 对得到的列表调用 `.awaitAll()` 扩展函数，返回加载完成的 `Article` 对象。

```kotlin
suspend fun loadArticlesNonCancelable(
    service: BlogService
): List<Article> {
    val articleInfoList = service.getArticleInfoList()
    val deferreds = articleInfoList.map { article ->
        GlobalScope.async {
            Article(article, service.getComments(article))
        }
    }
    return deferreds.awaitAll()
}
```

### 比较取消行为 {id="compare-the-cancellation-behavior"}

先运行应用，从 **Loading Mode** 菜单中选择 **CONCURRENT**。点击 **Load comments**，然后在加载完成前点击 **Cancel**。

点击 **Cancel** 时，`desktop-client/src/jvmMain/.../articles/ui/ArticlesViewModel.kt` 文件中的 `ArticlesViewModel.cancelLoading()` 会对 `loadingJob` 调用 `cancel()`。这个属性保存着 `loadComments()` 中调用 `.launch()` 返回的 `Job`。

在 **CONCURRENT** 模式下，取消请求沿着协程层次结构传播到 `loadArticlesConcurrently()` 启动的子协程。Ktor 客户端会取消这些协程尚未完成的 HTTP 请求，服务器则会为每个请求记录一条 `CANCELLED` 消息。

![控制台中的服务器日志显示 CONCURRENT 模式下尚未完成的评论请求已取消](cancelable-scope.png){width="700"}

接下来选择 **NON_CANCELABLE**，点击 **Load comments**，然后再次点击 **Cancel**。

应用仍会取消负责加载的父协程。不过，通过 `GlobalScope.async()` 启动的协程与它没有父子关系，因此不会收到传播过来的取消请求。即使父协程已取消，这些协程仍会继续请求评论，造成资源浪费。

![控制台输出显示，在 GlobalScope 中启动的协程仍在取消后发送评论请求](globalscope-cancel.png){width="700"}

### 测试你的实现 {id="test-your-implementation"}

运行 `desktop-client/src/jvmTest/.../articles/tasks/Task3StructuredConcurrencyKtTest.kt` 文件中的测试。

在 IntelliJ IDEA 中，可以点击测试类声明旁边编辑器边栏中的 **Run** 图标。详情请参阅[运行测试](https://www.jetbrains.com/help/idea/performing-tests.html)。

测试会验证 `loadArticlesNonCancelable()` 在加载完成时是否返回预期的 `Article` 对象，以及 `loadArticlesConcurrently()` 是否能响应取消请求。`test loadArticlesConcurrently Cancellation()` 在协程中启动 `loadArticlesConcurrently()`，等待 1 秒虚拟时间后取消协程的 `Job`。随后，它会检查 `Job` 是否已取消，以及取消过程是否在虚拟时间达到 2 秒前完成。

这些测试不会检查父协程取消后，在 `GlobalScope` 中启动的协程是否还会继续运行。

在下一部分，你将使用流，在每篇文章加载完成时报告进度。

## 下一步 {id="next-step"}

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="coroutines-tutorial-concurrent-loading.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="coroutines-tutorial-loading-progress-with-flow.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
