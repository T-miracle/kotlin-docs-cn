[//]: # (title: Lincheck 概览)
[//]: # (description: Lincheck 是用于测试 JVM 并发代码的框架。它会探索各种可能的线程交错执行方式，找出导致程序行为异常的情况。)

Lincheck 是一个用于测试 JVM 并发代码的框架。运行测试时，Lincheck 会探索程序中各种可能的线程交错执行方式，
并报告其中会引发错误的情况。

> 在 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 项目中，只能使用 Lincheck
> 测试在 JVM 上运行的代码。
>
{style="note"}

使用 Lincheck 编写并发测试时，只需列出各线程要执行的操作，并用断言说明预期结果。
其余工作由 Lincheck 完成。

```kotlin
```
{ src="kotlinx-lincheck/CounterTest.kt" include-symbol="CounterTest" }

如果测试失败，Lincheck 会给出导致错误的线程交错执行顺序以及线程切换点。

```text
| ------------------------------------------------------------------------------- |
|                   Main Thread                   |   Thread 1    |   Thread 2    |
| ------------------------------------------------------------------------------- |
| thread(block = Lambda#2): Thread#1              |               |               |
| thread(block = Lambda#3): Thread#2              |               |               |
| switch (reason: waiting for Thread 1 to finish) |               |               |
|                                                 |               | run()         |
|                                                 |               |   counter ➜ 0 |
|                                                 |               |   switch      |
|                                                 | run()         |               |
|                                                 |   counter ➜ 0 |               |
|                                                 |   counter = 1 |               |
|                                                 |               |   counter = 1 |
| Thread#1.join()                                 |               |               |
| Thread#2.join()                                 |               |               |
| counter.element ➜ 1                             |               |               |
| assertEquals(2, 1): threw AssertionFailedError  |               |               |
| ------------------------------------------------------------------------------- |
```

## Lincheck 的工作原理 {id=how-lincheck-works}

JVM 每次运行并发代码时，不同线程中的操作都可能以不同的顺序执行。
例如，一个线程中的操作可能被另一个线程中的操作中断。这本身并没有问题，
但如果代码存在并发缺陷，就可能引发错误。

![程序执行场景与两种执行调度的对比。在第一种调度中，
两个操作依次执行。在第二种调度中，第一个操作
被第二个操作中断。](scenario-vs-schedule.png){ width="700" }

> _执行场景_（execution scenario）定义各项操作如何分配到不同线程，
> 以及每个线程内部的操作执行顺序。
>
> _执行调度_（execution schedule，也称为_线程交错_）定义所有线程中各项操作的整体执行顺序。
>
{style="tip"}

Lincheck 提供两种测试策略，用来找出会引发错误的执行调度。
* **模型检查**。Lincheck 在程序中插入显式的线程切换指令，以此控制调度。
  这些指令位于同步点或访问共享内存的位置。通过模型检查，Lincheck
  可以生成导致错误的精确执行轨迹。
* **压力测试**。由操作系统控制调度。Lincheck 多次执行每个场景，
  提高发现错误的概率。

## 探索 Lincheck {id=explore-lincheck}

* 跟随 [Lincheck 入门](lincheck-getting-started.md)教程逐步了解 Lincheck 的各项功能。
* 了解 Lincheck 中[以声明式方式测试并发数据结构](lincheck-how-to-test-data-structures.md)的方法。

## 延伸阅读 {id=learn-more}

* Nikita Koval 的演讲《我们如何在 Kotlin 协程中测试并发算法》[视频](https://youtu.be/jZqkWfa11Js)，
  KotlinConf 2023。
* Maria Sokolova 的工作坊《Lincheck 与 JVM 并发测试》，
  [第一部分](https://www.youtube.com/watch?v=YNtUK9GK4pA)、[第二部分](https://www.youtube.com/watch?v=EW7mkAOErWw)，
  Hydra 2021。
* Nikita Koval 等人的论文《Lincheck：在 JVM 上测试并发数据结构的实用框架》，
  [论文全文](https://nikitakoval.org/publications/cav23-lincheck.pdf)，2023 年。
