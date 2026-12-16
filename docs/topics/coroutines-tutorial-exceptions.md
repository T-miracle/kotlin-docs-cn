<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 教程六：处理异常)

<web-summary>在 Kotlin 协程与流教程的最后一部分，学习如何处理协程与流中的异常。</web-summary>

到目前为止，实现的加载函数都假设每个 HTTP 请求能够成功。

这一部分将模拟在网络不稳定时请求文章和评论，并处理响应失败引发的异常。你将了解异常如何在协程的层次结构中传播，以及如何让各次加载尝试彼此独立。

## 处理协程中的异常 {id="handle-exceptions-in-coroutines"}

可以使用[`try` 和 `catch` 代码块](exceptions.md#handle-exceptions-using-try-catch-blocks)处理协程中的异常。将可能抛出异常的代码放在 `try` 块中，在 `catch` 块中处理异常。

以下示例使用应用自定义的 `NetworkException` 异常。

```kotlin
loadingScope.launch {
    val startTime = TimeSource.Monotonic.markNow()
    try {
        val articleResults = observeArticlesUnstable(service)
        updateResultsWithFailures(articleResults, startTime)
    } catch (e: NetworkException) {
        e.printStackTrace()
    }
}
```

在这个例子中，`updateResultsWithFailures()` 收集 `observeArticlesUnstable()` 返回的流。如果流在收集过程中抛出 `NetworkException`，`catch` 块就会捕获异常并打印堆栈跟踪。

还可以用 `finally` 块在 `try` 块和相应的 `catch` 块之后执行清理代码。无论 `try` 块中的代码是正常完成、抛出异常，还是因协程取消而中止，清理代码都会执行。详情请参阅[`finally` 块](exceptions.md#finally-block)。

### 异常在协程层次结构中的传播 {id="exception-propagation-in-coroutine-hierarchies"}

在结构化并发中，协程通过父子关系构成层次结构。默认情况下，子协程中未处理的异常会传播给父协程，`CancellationException` 除外。传播上来的异常会取消父协程，父协程又会取消其他子协程。如果一项操作需要所有子协程都成功，这种机制就能避免在部分任务失败后继续做无用功。

下面的示例展示了子协程中抛出的异常如何传播到父协程。

```kotlin
loadingScope.launch { // Parent coroutine
    launch { // First child coroutine
        delay(1.seconds)
        // This message isn't printed because the parent coroutine
        // cancels this child
        println("Coroutine completed")
    }

    launch { // Second child coroutine
        // The exception propagates to the parent coroutine and cancels it
        throw NetworkException("Loading articles was unsuccessful.")
    }
}
```

这里没有用 `catch` 块处理子协程抛出的 `NetworkException`，因此异常会传播到父协程，导致父协程被取消。

下面修改这个示例，在第二个子协程内部处理异常。

```kotlin
loadingScope.launch { // Parent coroutine
    launch { // First child coroutine
        delay(1.seconds)
        // This message is printed because
        // the parent coroutine remains active
        println("Coroutine completed")
    }

    launch { // Second child coroutine
        try {
            throw NetworkException("Loading articles was unsuccessful.")
        } catch (e: NetworkException) {
            // The exception doesn't propagate to the parent coroutine
            e.printStackTrace()
        }
    }
}
```

现在，`catch` 块会处理异常，因此异常不会向上传播，父协程也不会被取消。如果需要在某项操作失败后继续执行其他独立操作，并向用户提供有用的结果，可以采用这种方式。

### 使用 `SupervisorJob` 隔离失败 {id="isolate-failures-with-supervisorjob"}

子协程执行的任务不一定都需要一起失败。如果它们执行的是彼此独立的操作，一个子协程中的异常就不应取消父协程或影响其他子协程。

对于相互独立的子协程，可以用 [`SupervisorJob`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-supervisor-job.html) 代替普通的 `Job`。某个子协程失败时，`SupervisorJob` 不会因此被取消。其他子协程可以继续运行，你也可以在同一作用域中启动新的子协程。

> 取消 `SupervisorJob` 会取消它的所有子协程。
>
{style="note"}

### 观察加载失败时的行为 {id="observe-a-failed-loading-attempt"}

打开 `desktop-client/src/jvmMain/.../articles/tasks/Task6Exceptions.kt` 文件。

这个文件声明了 `ArticleResult` 类型，表示一篇文章的加载结果。

```kotlin
sealed interface ArticleResult {
    data class Success(val article: Article) : ArticleResult
    data class Failure(val articleInfo: ArticleInfo, val exception: Throwable) : ArticleResult
}
```

`Success` 对象保存已加载的 `Article` 对象。`Failure` 对象保存文章信息和导致请求中止的异常。

初始版本的 `observeArticlesUnstable()` 函数逐篇加载评论，没有处理异常。

```kotlin
fun observeArticlesUnstable(service: BlogService): Flow<ArticleResult> = flow {
    val articleInfoList = service.getArticleInfoListUnstable()
    articleInfoList.forEach { articleInfo ->
        val comments = service.getCommentsUnstable(articleInfo)
        emit(ArticleResult.Success(Article(articleInfo, comments)))
    }
}
```

运行应用，从 **Loading Mode** 菜单中选择 **UNSTABLE_NETWORK**，然后点击 **Load comments**。

第一次收到失败响应时就会抛出 `NetworkException`，中止本次加载。应用随后显示 **Loading status: failed** 和 **Loading failed: HTTP 500**。

`desktop-client/src/jvmMain/.../articles/ui/ArticlesViewModel.kt` 文件中的 `loadingScope` 属性目前使用普通的 `Job`。

```kotlin
private val loadingScope =
    CoroutineScope(Job(viewModelScope.coroutineContext.job) + Dispatchers.Main)
```

每次加载都在一个协程中运行，该协程的 `Job` 是上述 `Job` 的子任务。第一次失败响应引发的 `NetworkException` 会传播到父 `Job`，使其被取消。

再次点击 **Load comments** 时，应用无法在 `loadingScope` 中开始新的加载，因为它的 `Job` 已被取消。

### 任务：让每次加载相互独立 {id="task-implement-independent-loading-attempts"}

打开 `desktop-client/src/jvmMain/.../articles/ui/ArticlesViewModel.kt` 文件，找到 `loadingScope` 属性。

```kotlin
private val loadingScope =
    CoroutineScope(Job(viewModelScope.coroutineContext.job) + Dispatchers.Main)
```

修改这个属性，确保某次加载抛出的异常不会取消 `loadingScope`，也不会妨碍后续加载。同时，还要确保取消 `viewModelScope` 时，`loadingScope` 仍会随之取消。

#### 独立加载提示 {initial-collapse-state="collapsed" collapsible="true" id="independent-loading-tip"}

使用 `SupervisorJob`，并将 `viewModelScope.coroutineContext.job` 设为它的父任务。

#### 独立加载的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="independent-loading-solution"}

用 `SupervisorJob` 替换普通的 `Job`。

```kotlin
private val loadingScope =
    CoroutineScope(
        SupervisorJob(viewModelScope.coroutineContext.job) + Dispatchers.Main
    )
```

现在，单次加载中的异常不再取消 `loadingScope`，应用可以再次尝试加载。如果取消 `viewModelScope`，取消请求仍会传播到 `loadingScope` 及其子协程。

### 观察独立加载的行为 {id="observe-independent-loading-attempts"}

再次运行应用，选择 **UNSTABLE_NETWORK**，然后点击 **Load comments**。

`observeArticlesUnstable()` 函数仍未处理异常，因此收到失败响应时，本次加载依然会失败。

[`CoroutineExceptionHandler`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-exception-handler/) 用于处理协程无法向父协程传播的异常。由于 `SupervisorJob` 不处理来自子协程的异常，应用会将一个 `CoroutineExceptionHandler` 传给 `.launch()`。该处理器接收 `NetworkException` 并更新加载状态。

不过，这个异常不会再取消 `loadingScope`。如果再次点击 **Load comments**，应用会在新协程中重新尝试加载。

## 在网络不稳定时加载评论 {id="load-comments-from-an-unstable-network"}

目前，只要一个评论请求失败，整个加载过程就会停止。下面将分别处理这些失败，让其余请求继续执行。

`desktop-client/src/jvmMain/.../articles/network/BlogService.kt` 文件声明了 `getArticleInfoListUnstable()` 和 `getCommentsUnstable()` 两个挂起函数，用于在请求数据时模拟网络故障。

```kotlin
override suspend fun getArticleInfoListUnstable(): List<ArticleInfo> {
    log("Started loading articles")
    val response = client.get(articlesUnstableEndpoint)
    response.throwIfUnsuccessful("Loaded articles failure: ${response.status}")
    return response.body<List<ArticleInfo>>()
        .also {
            log("Loaded articles unstable")
        }
}

override suspend fun getCommentsUnstable(articleInfo: ArticleInfo): List<Comment> {
    log("Started loading comments for article ${articleInfo.title}")
    val response = client.get(commentsUnstableEndpoint(articleInfo.id))
    response.throwIfUnsuccessful("Loaded comments failure for article ${articleInfo.title}: ${response.status}")
    return response.body<List<Comment>>()
        .also {
            log("Loaded comments unstable for article ${articleInfo.title}")
        }
}
```

每个函数都会发送一个有 30% 概率收到失败响应的 HTTP 请求。收到失败响应时，两个函数共用的 `throwIfUnsuccessful()` 函数会抛出 `NetworkException`。

```kotlin
private fun HttpResponse.throwIfUnsuccessful(failureLog: String) {
    if (!status.isSuccess()) {
        log(failureLog)
        throw NetworkException("HTTP ${status.value}")
    }
}
```

该异常类型也声明在同一个文件中。

```kotlin
class NetworkException(message: String) : Exception(message)
```

在请求任何评论之前，应用会先调用 `getArticleInfoListUnstable()`。如果它抛出 `NetworkException`，异常就会从流中传播出去，中止本次加载。初始版本的 `observeArticlesUnstable()` 也会让单个评论请求的异常向外传播。这样一来，即使其他文章的评论仍能正常加载，只要有一个评论请求失败，整个加载过程就会中止。

各个评论请求相互独立，因此下一个任务将分别处理每次失败。

### 任务：实现在不稳定的网络中加载文章 {id="task-implement-article-loading-from-an-unstable-network"}

再次打开 `desktop-client/src/jvmMain/.../articles/tasks/Task6Exceptions.kt` 文件，找到以下 `observeArticlesUnstable()` 函数。

```kotlin
fun observeArticlesUnstable(service: BlogService): Flow<ArticleResult> = flow {
    val articleInfoList = service.getArticleInfoListUnstable()
    articleInfoList.forEach { articleInfo ->
        val comments = service.getCommentsUnstable(articleInfo)
        emit(ArticleResult.Success(Article(articleInfo, comments)))
    }
}
```

修改该函数，完成以下操作。

* 调用 `getArticleInfoListUnstable()` 请求可用文章的列表。
* 为每个 `ArticleInfo` 对象启动一个子协程。
* 通过 `getCommentsUnstable()` 并发加载各篇文章的评论。
* 当一篇文章的评论加载完成时，发送一个 `ArticleResult.Success` 对象。
* 如果请求某篇文章的评论时抛出 `NetworkException`，就发送一个 `ArticleResult.Failure` 对象。

将 `getArticleInfoListUnstable()` 调用保留在 `try` 块之外，让它抛出的所有异常都能从流中传播出去，中止本次加载。

#### 网络不稳定时加载文章的提示 {initial-collapse-state="collapsed" collapsible="true" id="unstable-loading-tip"}

参考 `desktop-client/src/jvmMain/.../articles/tasks/Task5AsyncProgress.kt` 文件中 `observeArticlesConcurrently()` 的 `channelFlow()` 结构。在每个子协程中，把 `getCommentsUnstable()` 调用放入 `try` 块，并在 `catch` 块中捕获 `NetworkException`。

```kotlin
launch {
    val result = try {
        /* Create an ArticleResult.Success object */
    } catch (exception: NetworkException) {
        /* Create an ArticleResult.Failure object */
    }
    send(result)
}
```

#### 网络不稳定时加载文章的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="unstable-loading-solution"}

1. 使用 `channelFlow()` 构建函数创建流。
2. 调用 `getArticleInfoListUnstable()` 并保存返回的列表。
3. 用 `.forEach()` 逐个处理 `ArticleInfo` 对象。
4. 从 `kotlinx.coroutines` 包导入协程构建函数 `.launch()`。
5. 对每个对象调用 `.launch()`，启动一个子协程来加载对应的评论。
6. 在每个子协程中执行以下操作。
    * 在 `try` 块中调用 `getCommentsUnstable()`，用文章信息和评论创建一个 `ArticleResult.Success` 对象。
    * 在 `catch` 块中用文章信息和异常创建一个 `ArticleResult.Failure` 对象。
    * 用 `send()` 发送结果。

```kotlin
import kotlinx.coroutines.launch

fun observeArticlesUnstable(service: BlogService): Flow<ArticleResult> = channelFlow {
    val articleInfoList = service.getArticleInfoListUnstable()
    articleInfoList.forEach { articleInfo ->
        launch {
            val result = try {
                ArticleResult.Success(Article(articleInfo, service.getCommentsUnstable(articleInfo)))
            } catch (exception: NetworkException) {
                ArticleResult.Failure(articleInfo, exception)
            }
            send(result)
        }
    }
}
```

子协程中的 `catch` 块会处理 `NetworkException`，因此异常不会传播到 `channelFlow()` 代码块，也不会影响其他子协程。`getArticleInfoListUnstable()` 调用位于 `try` 块之外，因此它抛出的异常仍会从流中传播出去，中止本次加载。

### 观察网络不稳定时的加载行为 {id="observe-loading-from-an-unstable-network"}

运行应用，从 **Loading Mode** 菜单中选择 **UNSTABLE_NETWORK**，然后点击 **Load comments**。

应用会显示成功加载的每篇文章，并用红色列出失败的评论请求。单个评论请求失败不会中止其余请求。加载结束后，应用会显示 **Loading status: completed with errors**。

![网络不稳定时的文章列表，其中失败的请求以红色显示](unstable-network-failure.png){width="700"}

如果再次点击 **Load comments**，应用可以重新尝试加载，因为上一次异常没有取消 `loadingScope`。

由于故障是随机模拟的，也可能所有请求都成功，或在刚开始加载时就失败。

### 测试你的实现 {id="test-your-implementation"}

运行 `desktop-client/src/jvmTest/.../articles/tasks/Task6ExceptionsKtTest.kt` 文件中的测试。

测试通过 Turbine 库收集流，并检查 `observeArticlesUnstable()` 是否符合以下要求。

* 每篇文章的评论加载成功后，都发送一个 `ArticleResult.Success` 对象。
* 每篇文章的评论加载失败时，都发送一个包含 `NetworkException` 的 `ArticleResult.Failure` 对象。
* 每篇文章都发送了一个结果后，流正常完成。
* 在预期的并发加载时长内完成。
* 如果请求文章列表失败，向外传播 `NetworkException`。

测试改用 `UnstableMockBlogService` 代替 `MockBlogService`，模拟指定的评论请求或文章列表请求失败。这样可以让故障可预测，便于比较实际结果和预期结果。

## 下一步 {id="what-s-next"}

你已完成协程与流教程！

你学习了挂起函数、协程并发执行、结构化并发、取消、流和异常传播，并用这些知识让应用在保持界面响应的同时并发加载评论、逐步显示结果，还能处理网络不稳定时的请求失败。

如果你对协程有疑问或反馈，可以通过以下途径交流。

* 在 **Kotlin Slack** 中，先获取[邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，然后加入 [#coroutines](https://kotlinlang.slack.com/archives/C1CFAFJSK) 频道。
* 在 **Kotlin 问题跟踪系统**中[报告新问题](https://youtrack.jetbrains.com/newIssue?project=KT)。

想进一步学习协程，可以阅读以下主题。

* [协程基础](coroutines-basics.md)
* [取消协程](coroutines-cancellation.md)
* [流](coroutines-flow.md)

<list id="tour-nav">
  <li>
    <a as="button" href="coroutines-tutorial-channelflow.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
</list>