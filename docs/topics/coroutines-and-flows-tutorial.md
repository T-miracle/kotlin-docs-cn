<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 协程与流教程)

<web-summary>通过循序渐进的实践教程学习如何使用 Kotlin 协程与流。</web-summary>

在 IntelliJ IDEA 中完成本教程的实践任务，学习如何使用 Kotlin 协程与流。

> 无需事先了解协程，但应熟悉 Kotlin 的基本语法。
>
> 如果刚开始学习 Kotlin，建议先通过 [Kotlin 之旅](kotlin-tour-welcome.md)掌握语言基础。
>
{style="tip"}

本教程将带你开发一个从本地服务器加载文章及评论的应用。你会逐步实现不同的加载策略，并在每一步学习 Kotlin 协程与流的新用法。完成教程后，应用将能并发加载数据、报告进度、支持取消并处理失败，同时保持界面响应流畅。

你将分六步实现这些加载策略。

<p>
   <img src="icon-1.svg" width="20" alt="第一步"/> <a href="coroutines-tutorial-blocking-requests.md">用挂起函数替换阻塞调用</a><br/>
   <img src="icon-2.svg" width="20" alt="第二步"/> <a href="coroutines-tutorial-concurrent-loading.md">并发加载文章</a><br/>
   <img src="icon-3.svg" width="20" alt="第三步"/> <a href="coroutines-tutorial-cancel-coroutines.md">通过结构化并发取消并发加载</a><br/>
   <img src="icon-4.svg" width="20" alt="第四步"/> <a href="coroutines-tutorial-loading-progress-with-flow.md">使用流显示加载进度</a><br/>
   <img src="icon-5.svg" width="20" alt="第五步"/> <a href="coroutines-tutorial-channelflow.md">使用 <code>channelFlow()</code> 并发发射值</a><br/>
   <img src="icon-6.svg" width="20" alt="第六步"/> <a href="coroutines-tutorial-exceptions.md">处理加载文章时的异常</a><br/>
</p>

> 如果你更喜欢适合初学者的视频课程，可以观看 Sebastian Aigner 的 [Kotlin 协程四小时完整课程](https://www.youtube.com/watch?v=2kkvXR-J45E)。
> 该课程涵盖了本教程中的许多主题，并使用同一个配套项目。
>
{style="tip"}

## 开始之前 {id="before-you-start"}

开始教程前，请先完成以下准备工作。

1. 使用 [JetBrains Toolbox App](https://www.jetbrains.com/toolbox-app/) 安装最新版 IntelliJ IDEA，也可以下载[独立安装程序](https://www.jetbrains.com/idea/download/)。
2. 确保已安装 [JDK 17 或更高版本](https://www.oracle.com/java/technologies/downloads/)，并已[配置 Gradle 使用该 JDK](https://www.jetbrains.com/help/idea/gradle-jvm-selection.html)。
3. 在 IntelliJ IDEA 中选择 **File | New | Get from Version Control**，使用以下 URL 克隆[项目模板](https://github.com/kotlin-hands-on/intro-coroutines-flows)。

   ```text
   https://github.com/kotlin-hands-on/intro-coroutines-flows
   ```

4. 切换到 `main` 分支。该分支包含待完成的任务。

### 了解项目结构 {id="explore-the-project"}

本教程使用的任务文件位于 `desktop-client/src/jvmMain/kotlin/org/example/articles/tasks` 目录中。你需要补全这些文件中用 `TODO()` 标出的位置。

![协程与流教程的项目结构](coroutines-tutorial-project-structure.png){width="700"}

如果想练习编写流的测试，可以在 `desktop-client/src/jvmTest/kotlin/org/example/articles/exercises` 目录中找到选做练习。

可以查看以下目录和模块，了解各项任务与应用的关系。稍后还需要修改其中的一些文件。

`desktop-client` 模块包含以下内容。

* **Compose 界面和视图模型**位于 `src/jvmMain/kotlin/org/example/articles/ui`，负责调用你编写的任务函数。
* **阻塞式和挂起式网络客户端**位于 `src/jvmMain/kotlin/org/example/articles/network`，用于加载文章和评论。
* **教程测试**位于 `src/jvmTest/kotlin/org/example/articles/tasks`，每项任务结束时会说明应运行哪些测试。
* **测试数据**位于 `src/jvmTest/kotlin/org/example/articles/data`，包含测试使用的模拟服务和预期结果。

项目还包含以下模块。

* `server` 模块中的**本地 Ktor 服务器**用于模拟响应延迟和失败的 HTTP 响应。
* `shared` 模块包含客户端和服务器共用的**文章数据与本地服务器配置**。

可以在[项目仓库](https://github.com/kotlin-hands-on/intro-coroutines-flows/tree/solutions)的 `solutions` 分支中找到所有任务的参考实现。

### 运行应用 {id="run-the-application"}

运行应用前，请确保本地服务器所需的端口 `9020` 未被占用。

1. 在 IntelliJ IDEA 中选择 **Articles** 运行配置，然后点击 **Run** ![运行图标](run-icon.png){width=20}{type="joined"}。

   ![选择 Articles 运行配置并点击运行](run-articles-app.png){width="600"}

   也可以在命令行中执行以下命令来运行应用。

    ```bash
    ./gradlew :desktop-client:run
    ```

2. 等待本地服务器启动。服务器就绪后，文章加载应用会在单独的窗口中打开。

每完成一项任务，就可以从 **Loading Mode** 菜单中选择相应的选项，查看实现效果。

![文章应用中的 Loading Mode 菜单](articles-app.png){width="700"}

在教程的第一部分，你将了解阻塞式网络调用，并学习如何用挂起函数替换它们，让界面保持响应。

## 下一步 {id="next-step"}

<list id="tour-nav">
  <li>
    <a as="button" href="coroutines-tutorial-blocking-requests.md" mode="classic" icon="arrow-right" icon-position="right">开始</a>
  </li>
</list>
