[//]: # (title: 协程)

应用通常需要同时处理多项任务，例如响应用户输入、加载数据和更新屏幕。通过并发，这些操作可以独立运行，互不阻塞。

实现并发最常见的方式是使用线程。线程是由操作系统管理的独立执行路径，但线程本身的开销较大，创建大量线程可能导致性能问题。

为了高效地实现并发，Kotlin 提供了以 _协程_ 为核心的异步编程方式。借助挂起函数，你可以按自然的先后顺序编写异步代码。协程比线程轻量，挂起时无需阻塞线程，占用的资源较少，适合实现细粒度并发。

大部分协程功能由 [`kotlinx.coroutines`](https://github.com/Kotlin/kotlinx.coroutines) 库提供，包括启动协程、管理并发和处理异步数据流等工具。

如果刚开始接触 Kotlin 协程，建议先阅读[协程基础](coroutines-basics.md)，再学习更复杂的主题。这篇指南通过简单的示例介绍挂起函数、协程构建器和结构化并发等核心概念。

<a href="coroutines-basics.md" as="button" mode="rock" icon="arrow-right" icon-position="right">开始使用协程</a>

> 可以查看 [KotlinConf app](https://github.com/JetBrains/kotlinconf-app) 示例项目，了解如何在实际应用中使用协程。
> 
{style="tip"}

## 协程的基本概念 {id="coroutine-concepts"}

`kotlinx.coroutines` 库提供了并发执行任务、组织协程执行和管理共享状态所需的核心组件。

### 挂起函数和协程构建器 {id="suspending-functions-and-coroutine-builders"}

Kotlin 协程以挂起函数为基础，让代码可以暂停和恢复执行，同时避免阻塞线程。用 `suspend` 关键字标记的函数可以挂起，从而以异步方式执行耗时操作。

要启动新协程，请使用 [`.launch()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/launch.html) 和 [`.async()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html) 等协程构建器。这些构建器是 [`CoroutineScope`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-scope/) 的扩展函数。作用域定义协程的生命周期，并提供协程上下文。

有关这些构建器的更多信息，请参阅[协程基础](coroutines-basics.md)和[组合挂起函数](composing-suspending-functions.md)。

### 协程上下文与执行行为 {id="coroutine-context-and-behavior"}

从 `CoroutineScope` 启动协程时，会为新协程创建控制其执行方式的上下文。`.launch()` 和 `.async()` 等构建器会自动为协程配置一组上下文元素。

* [`Job`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-job/) 接口跟踪协程的生命周期，并为结构化并发提供支持。
* [`CoroutineDispatcher`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-dispatcher/) 决定协程在哪里运行，例如在后台线程上，或在 UI 应用的主线程上。
* [`CoroutineExceptionHandler`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-coroutine-exception-handler/) 处理未捕获的异常。

这些元素与其他可选元素共同构成[_协程上下文_](coroutine-context-and-dispatchers.md)。默认情况下，子协程会继承父协程的上下文。协程之间的父子层次关系使结构化并发成为可能，你可以一起[取消](coroutines-cancellation.md)相关的协程，也可以统一[处理异常](exception-handling.md)。

### 异步流与共享可变状态 {id="asynchronous-flow-and-shared-mutable-state"}

Kotlin 提供了多种协程间通信方式。请根据协程之间共享值的需求选择合适的方式。

* 普通的冷流（[`Flow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-flow/)）只在协程主动收集时才产生值。
* [`Channel`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-channel/) 允许多个协程发送和接收值，每个值只交给一个接收协程。
* [`SharedFlow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-shared-flow/) 持续向所有正在收集的协程广播值。

多个协程访问或更新同一份可变数据时，就会 _共享可变状态_。如果缺乏协调，就可能出现竞态条件，使各项操作以难以预测的方式相互干扰。可以用 [`StateFlow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-state-flow/#) 封装共享数据，在一个协程中更新状态，在其他协程中收集最新值。
<!-- Learn more in [Shared mutable state and concurrency](shared-mutable-state-and-concurrency.md). -->

详情请参阅[流](coroutines-flow.md)、[通道](channels.md)和[协程与流教程](coroutines-and-flows-tutorial.md)。

## 下一步 {id="what-s-next"}

* 阅读[协程基础](coroutines-basics.md)，了解协程、挂起函数和构建器。
* 阅读[协程上下文与调度器](coroutine-context-and-dispatchers.md)，了解如何控制协程的执行方式。
* 了解如何使用 IntelliJ IDEA 的内置工具[调试协程](debug-coroutines-with-idea.md)。
* 要专门调试流，请参阅[使用 IntelliJ IDEA 调试 Kotlin Flow](debug-flow-with-idea.md)教程。
* 阅读[使用协程进行 UI 编程的指南](https://github.com/Kotlin/kotlinx.coroutines/blob/master/ui/coroutines-guide-ui.md)，了解如何用协程开发用户界面。
* 了解[在 Android 中使用协程的最佳实践](https://developer.android.com/kotlin/coroutines/coroutines-best-practices)。
* 查阅 [`kotlinx.coroutines` API 参考](https://kotlinlang.org/api/kotlinx.coroutines/)。
