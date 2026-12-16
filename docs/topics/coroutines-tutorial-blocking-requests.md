<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>
<show-structure depth="2"/>

[//]: # (title: 教程一：用挂起函数替换阻塞调用)

<web-summary>在 Kotlin 协程与流教程的第一部分，了解阻塞调用和挂起函数的区别。</web-summary>

在这一部分，你将用两种策略加载文章及其评论。先从负责更新界面和处理用户输入的线程（即 _UI 线程_）同步发送请求。

观察阻塞这个线程对应用的影响，然后改用挂起函数发送相同的请求，让应用在等待数据时仍能响应用户操作。

## 了解文章加载任务 {id="explore-the-article-loading-task"}

打开 `desktop-client/src/jvmMain/kotlin/org/example/articles/tasks/Task1BlockVsSuspend.kt` 文件。里面有两个包含 `TODO()` 占位符的 `loadArticles()` 函数。

```kotlin
fun loadArticles(serviceBlocking: BlogServiceBlocking): List<Article> {
    TODO()
}

suspend fun loadArticles(service: BlogService): List<Article> {
    TODO()
}
```

应用根据所选的加载模式调用相应的 `loadArticles()` 函数。

* **BLOCKING** 调用参数类型为 `BlogServiceBlocking` 的函数。
* **SUSPENDING** 调用参数类型为 `BlogService` 的挂起函数。

> 文件中还有 `main0()` 和 `main()` 函数，但本教程无需用它们启动应用。
> 请直接[运行 **Articles** 应用](coroutines-and-flows-tutorial.md#run-the-application)。
>
{style="note"}

两个 `loadArticles()` 函数都会创建并返回 `Article` 数据类的实例。每个实例由一个 `ArticleInfo` 对象和一个包含多个 `Comment` 实例的列表组成。这些数据类声明在以下文件中。

* `shared/src/main/kotlin/org/example/blog/ArticleInfo.kt` 包含两个数据类。
    * `ArticleInfo` 存储文章的 ID、作者和标题。
    * `Comment` 存储评论的作者和内容。
* `desktop-client/src/jvmMain/kotlin/org/example/articles/model/Article.kt` 包含 `Article` 数据类，它将文章信息与评论组合在一起，声明为 `Article(info: ArticleInfo, comments: List<Comment>)`。

## 阻塞式请求 {id="blocking-requests"}

如果应用必须等某项操作结束才能处理其他工作，就可能失去响应。

在 JVM 上，应用通过线程执行任务。如果处理用户交互的线程必须等待某项操作完成，它在此期间就无法执行其他任务。让线程这样等待的操作称为 _阻塞操作_。

`network/BlogServiceBlocking.kt` 文件中的 `BlogServiceBlocking` 类使用 [Retrofit](https://github.com/lysine-dev/retrofit) 库的阻塞式 API 发送 HTTP 请求。

实现阻塞式加载时需要用到以下函数。

* `getArticleInfoList()` 请求可用文章的列表。
* `getComments(articleInfo: ArticleInfo)` 请求指定 `ArticleInfo` 对应的文章评论。

例如，`getArticleInfoList()` 函数包含以下代码。

```kotlin
fun getArticleInfoList(): List<ArticleInfo> {
    log("Started loading articles (blocking)")
    return retrofitService.getArticlesCall()
        .execute()
        .body()
        .orEmpty()
        .also {
            log("Loaded articles (blocking)")
        }
}
```

`getArticlesCall()` 负责准备 HTTP 请求。`execute()` 发送请求并阻塞当前线程，直到服务器返回响应。

### 任务：实现阻塞函数 {id="task-implement-the-blocking-function"}

在 `Task1BlockVsSuspend.kt` 文件中找到以下包含 `TODO()` 的函数。

```kotlin
fun loadArticles(serviceBlocking: BlogServiceBlocking): List<Article> {
    TODO()
}
```

> 动手前，请打开 `desktop-client/src/jvmMain/.../articles/network/BlogServiceBlocking.kt`，查看可用于加载文章和评论的函数。
>
{style="tip"}

用代码替换 `TODO()` 占位符，完成以下操作。

* 加载所有可用的 `ArticleInfo` 对象。
* 加载每篇文章的评论。
* 将每个 `ArticleInfo` 对象与相应的评论组合起来。
* 返回得到的 `Article` 对象。

#### 阻塞函数的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="blocking-function-solution"}

1. 调用 `getArticleInfoList()` 并保存返回的列表。
2. 使用 [`.map()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/map.html) 扩展函数处理每个 `ArticleInfo` 对象。
    * 调用 `getComments()` 加载对应的评论。
    * 将 `ArticleInfo` 对象和评论组合成一个 `Article` 对象。
3. 返回 `.map()` 生成的列表。

```kotlin
fun loadArticles(serviceBlocking: BlogServiceBlocking): List<Article> {
    val articleInfoList = serviceBlocking.getArticleInfoList()
    return articleInfoList.map { articleInfo: ArticleInfo ->
        Article(
            articleInfo,
            serviceBlocking.getComments(articleInfo)
        )
    }
}
```

### 观察阻塞行为 {id="observe-the-blocking-behavior"}

[运行应用](coroutines-and-flows-tutorial.md#run-the-application)，从 **Loading Mode** 菜单中选择 **BLOCKING**，然后点击 **Load comments**。

为了模拟真实的网络延迟，本地服务器会将每个评论请求的响应延迟 0.25 至 2 秒。阻塞式实现一次只加载一篇文章的评论，因此这些延迟加起来约为 10 秒。

应用在 UI 线程上调用阻塞式的 `loadArticles()` 函数。加载文章和评论时，`BlogServiceBlocking` 会为每个 HTTP 请求调用 Retrofit 的 `execute()` 函数。在 `loadArticles()` 返回之前，UI 线程无法更新窗口或处理输入。因此，表情符号会停止旋转，应用也会失去响应，直到所有文章和评论都加载完毕。这就解释了为什么实际应用不宜在 UI 线程上执行阻塞操作，需要换一种方式加载数据。

![运行阻塞函数的结果](blocking-function.png){width="700"}

## 挂起函数 {id="suspending-functions"}

Kotlin 提供了[_挂起函数_](coroutines-basics.md#suspending-functions)，它可以在 _挂起点_ 暂停执行，稍后从该处继续，期间无需阻塞线程。挂起函数只能在其他挂起函数或挂起 Lambda 表达式中调用。

使用 `suspend` 关键字声明挂起函数。

```kotlin
suspend fun suspendableComputation() { /* ... */ }
```

`network/BlogService.kt` 文件中的 `BlogService` 接口将 `getArticleInfoList()` 和 `getComments()` 声明为挂起函数。私有类 `BlogServiceImpl` 通过 Ktor 实现这两个函数。下面以 `getArticleInfoList()` 为例。

```kotlin
override suspend fun getArticleInfoList(): List<ArticleInfo> {
    log("Started loading articles")
    return client.get(articlesEndpoint)
        .body<List<ArticleInfo>>()
        .also {
            log("Loaded articles")
        }
}
```

Ktor 的挂起扩展函数 [`.get()`](https://api.ktor.io/ktor-client-core/io.ktor.client.request/get.html) 会发送 HTTP 请求。在等待响应期间，`getArticleInfoList()` 可以挂起，让线程处理其他任务。服务器返回响应后，函数继续执行。

仅仅添加 `suspend` 关键字无法消除代码中的阻塞行为。这个关键字将函数声明为挂起函数，使它能调用其他挂起函数。由于 `getArticleInfoList()` 和 `getComments()` 是挂起函数，第二个 `loadArticles()` 函数也使用了 `suspend` 关键字。

### 协程 {id="coroutines"}

[_协程_](coroutines-overview.md)是可以挂起和恢复执行的计算过程。在 JVM 上，协程在线程上运行。协程挂起时，计算会暂停，执行状态会保存在内存中，原先的线程可以转而执行其他任务。

![协程的挂起过程](suspension-process.gif){width="700"}

新协程在 [`CoroutineScope`](coroutines-basics.md#coroutine-scope-and-structured-concurrency) 中启动。`CoroutineScope` 定义了协程的运行上下文，并管理协程的生命周期。

启动协程需要用到[_协程构建函数_](coroutines-basics.md#coroutine-builder-functions)，例如 [`.launch()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html)。`.launch()` 接收一个挂起 Lambda 表达式，其中包含新协程要执行的代码。你可以在这个表达式中调用挂起函数。

在本项目中，`loadingScope` 是用于加载文章的 `CoroutineScope`。每次点击 **Load comments**，`desktop-client/src/jvmMain/.../articles/ui/ArticlesViewModel.kt` 文件中的 `ArticlesViewModel.loadComments()` 都会调用协程构建函数 `.launch()`，在新协程中运行所选的加载模式。

```kotlin
loadingJob = loadingScope.launch(coroutineExceptionHandler) {
    when (loadingMode) {
        BLOCKING -> {
            val articleList = loadArticles(blockingService)
            // ...
        }

        SUSPENDING -> {
            val articleList = loadArticles(service)
            // ...
        }

        // ...
    }
}
```

由于 `.launch()` 接收挂起 Lambda 表达式，因此可以在其中调用挂起函数 `loadArticles(service)`。

### 任务：实现挂起函数 {id="task-implement-the-suspending-function"}

在 `Task1BlockVsSuspend.kt` 文件中，替换以下函数中的 `TODO()` 占位符。

```kotlin
suspend fun loadArticles(service: BlogService): List<Article> {
    TODO()
}
```

> 动手前，请打开 `desktop-client/src/jvmMain/.../articles/network/BlogService.kt`，查看可用于加载文章和评论的挂起函数。
>
{style="tip"}

沿用阻塞式实现的加载流程，用代码替换 `TODO()`，完成以下操作。

* 加载所有可用的 `ArticleInfo` 对象。
* 加载每篇文章的评论。
* 将每个 `ArticleInfo` 对象与相应的评论组合起来。
* 返回得到的 `Article` 对象。

#### 挂起函数的参考实现 {initial-collapse-state="collapsed" collapsible="true" id="suspending-function-solution"}

1. 调用挂起函数 `getArticleInfoList()` 并保存返回的列表。
2. 使用 `.map()` 扩展函数处理每个 `ArticleInfo` 对象。
   * 调用挂起函数 `getComments()` 加载对应的评论。
   * 将 `ArticleInfo` 对象和评论组合成一个 `Article` 对象。
3. 返回 `.map()` 生成的列表。

```kotlin
suspend fun loadArticles(service: BlogService): List<Article> {
    val articleInfoList = service.getArticleInfoList()
    return articleInfoList.map { articleInfo: ArticleInfo ->
        Article(
            articleInfo,
            service.getComments(articleInfo)
        )
    }
}
```

### 观察挂起行为 {id="observe-the-suspending-behavior"}

运行应用，从 **Loading Mode** 菜单中选择 **SUSPENDING**，然后点击 **Load comments**。

挂起版 `loadArticles()` 的加载逻辑与阻塞版相同，但在等待响应时不会阻塞 UI 线程。调用 `getArticleInfoList()` 和 `getComments()` 时，协程可以挂起，让应用保持响应。你会看到，加载文章和评论时，表情符号仍在旋转。由于应用仍然按顺序逐篇请求评论，加载过程依然需要约 10 秒。

![观察挂起式加载模式](suspending-loading.png){width="700"}

## 测试你的实现 {id="test-your-implementation"}

运行 `desktop-client/src/jvmTest/.../articles/tasks/Task1BlockVsSuspendKtTest.kt` 文件中的测试。

在 IntelliJ IDEA 中，点击测试类声明旁边编辑器边栏中的 **Run** 图标。

> 详情请参阅[运行测试](jvm-test-using-junit.md#run-tests)。
>
{style="tip"}

这些测试会检查挂起函数 `loadArticles()` 是否返回预期的 `Article` 对象，以及是否按顺序加载评论。测试使用虚拟时间，因此无需实际等待模拟的延迟。

你已经完成了教程的第一部分。

使用挂起函数后，无需改变加载逻辑，UI 线程就能在等待响应时处理其他任务。

在下一部分，你将并发发送评论请求，缩短加载总耗时。

## 下一步 {id="next-step"}

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="coroutines-and-flows-tutorial.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="coroutines-tutorial-concurrent-loading.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
