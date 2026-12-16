<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 协程指南)

Kotlin 标准库只提供一组最基本的底层 API，供其他库实现协程功能。在 Kotlin 中，`async` 和 `await` 既不是关键字，也不属于标准库。对于异步操作，Kotlin 的 _挂起函数_ 提供了比 Future 和 Promise 更安全、更不易出错的抽象。

`kotlinx.coroutines` 是 JetBrains 开发的协程库，提供了丰富的高级协程原语，包括本指南介绍的 `.launch()`、`.async()` 等。

本指南分主题介绍 `kotlinx.coroutines` 的核心功能，并提供了一系列示例。如果你更喜欢通过视频学习，可以观看 [Sebastian Aigner 的 Kotlin 协程四小时完整课程](https://www.youtube.com/watch?v=2kkvXR-J45E)。课程从协程基础讲起，结合示例和练习介绍结构化并发、取消、异常处理和流。

要使用协程，请为项目[添加对 `kotlinx-coroutines-core` 模块的依赖](coroutines-basics.md#add-the-kotlinx-coroutines-library-to-your-project)。

## 目录 {id="table-of-contents"}

* [协程基础](coroutines-basics.md)
* [协程与流入门教程](coroutines-and-flows-tutorial.md)
* [取消与超时](coroutines-cancellation.md)
* [流](coroutines-flow.md)
* [组合挂起函数](composing-suspending-functions.md)
* [协程上下文与调度器](coroutine-context-and-dispatchers.md)
* [调试协程](coroutines-debugging.md)
* [通道](channels.md)
* [协程异常处理](exception-handling.md)
* [共享可变状态与并发](shared-mutable-state-and-concurrency.md)
* [Select 表达式（实验性）](select-expression.md)
* [使用 IntelliJ IDEA 调试协程教程](debug-coroutines-with-idea.md)
* [使用 IntelliJ IDEA 调试 Kotlin Flow 教程](debug-flow-with-idea.md)

## 更多参考资料 {id="additional-references"}

* [使用协程进行 UI 编程的指南](https://github.com/Kotlin/kotlinx.coroutines/blob/master/ui/coroutines-guide-ui.md)
* [协程设计文档（KEEP）](https://github.com/Kotlin/KEEP/blob/master/proposals/coroutines.md)
* [完整的 kotlinx.coroutines API 参考](https://kotlinlang.org/api/kotlinx.coroutines/)
* [在 Android 中使用协程的最佳实践](https://developer.android.com/kotlin/coroutines/coroutines-best-practices)
* [Android 上的 Kotlin 协程与流学习资源](https://developer.android.com/kotlin/coroutines/additional-resources)
