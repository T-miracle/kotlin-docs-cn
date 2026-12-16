[//]: # (title: 测试任意并发代码)
[//]: # (description: 了解如何使用 Lincheck 的 `runConcurrentTest()` 函数测试任意并发代码。)

Lincheck 提供了 `runConcurrentTest()` 函数，可以测试任意并发代码。

`runConcurrentTest()` 函数会多次执行一段并发代码，使用模型检查
探索各种可能的执行调度。

使用 Lincheck 测试并发代码的步骤如下。

1. 创建一个测试类。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterTestWithInvocations.kt" include-lines="8,24" }

2. 在类中定义一个测试成员函数，在其中调用 `runConcurrentTest()`。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterTestWithInvocations.kt" include-symbol="CounterTestWithInvocations.test" }

   > 该函数接受一个可选参数，用来指定要探索的执行调度数量。
   > 默认值为 `10_000`。
   >
   {style="tip"}

3. 运行测试。如果测试失败，Lincheck 会生成报告，列出一种导致错误的执行调度。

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

## 示例：测试 `ConcurrentHashMap` 的函数 {id=example-test-concurrenthashmap-functions}

以下示例测试了 `ConcurrentHashMap` 的函数。

```kotlin
```
{ src="kotlinx-lincheck/ConcurrentHashMapDeadlockTest.kt" }

测试失败了，因为 Lincheck 发现以下执行调度会导致死锁。

1. 线程 2 将 `key2` 映射到索引为 1 的桶，锁定该桶，
   然后开始执行 `computeIfAbsent("key1")`。在线程 2 映射 `key1` 并锁定对应的桶**之前**，
   执行权从线程 2 切换到线程 1。
2. 线程 1 将 `key1` 映射到索引为 0 的桶，锁定该桶，
   然后开始执行 `computeIfAbsent("key2")`。线程 1 将 `key2` 映射到索引为 1 的桶，
   尝试锁定它，但该桶已被线程 2 锁定。
   执行权从线程 1 切换到线程 2。
3. 线程 2 尝试锁定 `key1` 对应的桶，但该桶已被线程 1 锁定。

两个线程都在等待对方释放锁，因此发生了死锁。

![Lincheck 测试失败报告截图。](concurrenthashmapdeadlock.png){thumbnail="true" width=700}

## 下一步 {id=what-s-next}

了解如何[使用 Lincheck 测试数据结构](lincheck-how-to-test-data-structures.md)。

## 另请参阅 {id=see-also}

* [Lincheck 中的模型检查](lincheck-model-checking.md)
* [在 Kotlin Multiplatform 项目中使用 Lincheck](lincheck-kmp.md)
