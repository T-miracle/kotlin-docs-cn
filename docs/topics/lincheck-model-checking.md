[//]: # (title: 模型检查)
[//]: # (description: 了解 Lincheck 中模型检查的工作原理及其局限性。)

使用模型检查策略测试代码时，Lincheck 会在访问共享内存（`read` 和 `write`）的位置
或同步点插入显式的线程切换指令。同步点包括获取和释放锁、
`park`/`unpark`、`wait`/`notify` 等。通过这种方式，Lincheck 可以控制程序的执行调度，
探索不同的调度方式，找出会导致错误结果的情况。

采用模型检查测试并发代码时，Lincheck 会确保对执行调度的探索
具备以下特性。
* [确定性](#deterministic-exploration)。只要输入数据不变，每次运行模型检查测试
  都会返回相同的结果。
* [有界性](#bounded-exploration)。每个测试只探索有限数量的执行调度。可能的执行调度数量会随程序规模呈指数增长，
  每次都穷尽所有调度会显著增加测试时间。
  可以通过修改
  [`invocationsPerScenario`](lincheck-testing-strategies-options.md#scenario-generation) 的值来调整上限。

相比压力测试，模型检查让 Lincheck 能够收集执行轨迹，并保证在测试失败后复现缺陷。
更详细的比较请见[测试策略](lincheck-testing-strategies.md)
一文中的表格。

## 确定性探索 {id=deterministic-exploration}

Lincheck 的模型检查要求被测代码在输入数据和执行调度相同时，
产生相同的结果。正是这种确定性让 Lincheck 能够收集执行轨迹，
并在测试失败后复现缺陷。因此，非确定性代码会妨碍
模型检查正常工作。

如果执行结果不确定，Lincheck 会报告错误。

```text
Non-determinism found. Probably caused by non-deterministic code (WeakHashMap, Object.hashCode, etc).
== Reporting the first execution without execution trace ==
= Invalid execution results =
| -------- |
| Thread 1 |
| -------- |
| inc(): 2 |
| -------- |

== Reporting the second execution ==
= Invalid execution results =
| -------- |
| Thread 1 |
| -------- |
| inc(): 3 |
| -------- |
```

Lincheck 可以控制部分非确定性来源。其他来源可能受到使用限制，
也可能导致测试意外失败。

### 可控的非确定性来源 {id=controlled-sources-of-non-determinism}

采用模型检查策略运行测试时，Lincheck 会控制以下非确定性来源。

* **线程切换**。Lincheck 自行控制线程切换，不依赖 JVM 的调度。它会在访问共享内存（`read` 和 `write`）的位置
  或同步点插入显式的线程切换指令。同步点包括获取和释放锁、
  `park`/`unpark`、`wait`/`notify` 等。
* **随机数生成器**。Lincheck 使用固定的随机种子。
* **对象标识哈希码**。Lincheck 会固定对象的[标识哈希码](https://docs.oracle.com/javase/8/docs/api/java/lang/System.html#identityHashCode-java.lang.Object)。
* **时间 API 调用**。Lincheck 会拦截时间 API 调用并[返回确定的结果](#time-api-calls)。
* **顶层属性和伴生对象属性**。在模型检查测试的两次调用之间，Lincheck 会重置顶层 `var` 属性
  和 `companion object` 属性的值。这两类属性相当于 Kotlin 中的全局变量。

  ```kotlin
  ```
  { src="kotlinx-lincheck/VariableResetTest.kt" include-symbol="VariableResetTest" }

### 不可控的非确定性来源 {id=uncontrolled-sources-of-non-determinism}

Lincheck 只能控制[部分非确定性来源](#controlled-sources-of-non-determinism)。如果代码中存在 Lincheck 无法控制的
非确定性行为，你可能无法使用 Lincheck 测试这部分代码，
或者需要采取变通措施。

下文将分别介绍以下几种不可控的非确定性来源。

* [线程局部变量](#thread-local-variables)
* [弱引用](#weak-references)
* [I/O API 调用](#i-o-api-calls)

## 有界探索 {id=bounded-exploration}

测试并发代码时，Lincheck 会多次运行每个执行场景，
每次运行探索一种不同的执行调度。可能的执行调度数量会随程序规模呈指数增长，
因此，Lincheck 会限制单个执行场景的[调用次数](lincheck-testing-strategies-options.md#scenario-generation)，
以缩短测试时间。
如果探索全部执行调度所需的调用次数超过了设定的上限，
Lincheck 就会在达到上限时停止探索。

当 Lincheck 无法分析_所有_执行调度时，会尽量均衡地分析逻辑上不同的调度方式。
* Lincheck 先探索所有只发生一次抢占式线程切换的调度，再探索发生两次切换的调度，以此类推。
* 选择下一种要探索的调度时，Lincheck 优先考虑在新位置发生线程切换的调度。

### 示例：只切换一次线程的调度 {id=example-schedules-with-one-thread-switch}

下面展示了在双线程场景中，Lincheck 如何模拟只发生一次抢占式线程切换的执行调度。

![Lincheck 为同一个双线程场景模拟的四种执行调度，
每种调度只发生一次线程切换。](model-checking.svg){width=700}

Lincheck 首先模拟在第一个线程中发生切换的调度，所以下一次更有可能模拟
在第二个线程中发生切换的调度。如此继续，直到探索的调度数量达到上限，
或已尝试所有可能的调度。

## 已知限制及变通方法 {id=known-limitations-and-workarounds}

模型检查策略有以下已知限制。

### 宽松的 Java 内存模型 {id=relaxed-java-memory-model}

使用模型检查时，Lincheck 必须假定程序执行遵循
[顺序一致性内存模型](https://en.wikipedia.org/wiki/Sequential_consistency)。

Java 使用的[宽松内存模型](https://en.wikipedia.org/wiki/Java_memory_model)允许指令重排序、内存缓存行为等现象，
这些现象可能引发缺陷。使用模型检查时，Lincheck 无法模拟这些现象，
因而无法发现相关缺陷。

> 可以在 [GitHub](https://github.com/JetBrains/lincheck/issues/370) 上为相关问题投票并跟踪进展。
>
{style="tip"}

即使假设内存模型满足顺序一致性，也能发现大多数并发缺陷。不过，
Lincheck 仍可能漏掉某些由底层机制引发的缺陷。例如，如果缺少 `@Volatile` 修饰符，
存储缓冲区或编译器重排序可能引发 Lincheck 模型检查器无法发现的缺陷。

```kotlin
```
{ src="kotlinx-lincheck/RelaxedMemoryModelTest.kt" include-symbol="RelaxedMemoryModelTest" }

#### 变通方法 {id="workaround-relaxed-java-memory-model"}

如果希望在不假设内存模型满足顺序一致性的情况下测试并发代码，可以使用 Lincheck
为并发数据结构提供的[压力测试策略](lincheck-testing-strategies.md#stress-testing)。

### 在场景外创建的线程 {id=threads-created-outside-the-scenario}

Lincheck 只能跟踪在并发场景内创建的线程，可能漏掉在场景外创建的线程中出现的缺陷。
例如，使用[协程的默认调度器](https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html)，
或使用 Java 的 [`ForkJoinPool`](https://docs.oracle.com/javase/8/docs/api/java/util/concurrent/ForkJoinPool.html) 公共线程池时，就可能出现这种情况。

> 可以在 [GitHub](https://github.com/JetBrains/lincheck/issues/388) 上为相关问题投票并跟踪进展。
>
{style="tip"}

#### 变通方法 {id="workaround-externally-created-threads"}

可以按以下方式使用固定大小的线程池。

* 用作局部协程调度器。
* 替代 `ForkJoinPool` 使用的公共线程池。

这样可以确保 Lincheck 能够跟踪并发场景中线程的生命周期和活动。

<tabs>
 <tab id="coroutines" title="用作局部协程调度器">
     <code-block lang="kotlin"
                 src="kotlinx-lincheck/FixedThreadPoolTests.kt"
                 include-symbol="FixedThreadPoolDispatcherTest"/>
 </tab>
 <tab id="forkjoinpool" title="替代公共线程池">
     <code-block lang="kotlin"
                 src="kotlinx-lincheck/FixedThreadPoolTests.kt"
                 include-symbol="FixedThreadPoolExecutorServiceTest"/>
 </tab>
</tabs>

### 线程局部变量 {id=thread-local-variables}

多次调用同一场景时，Lincheck 不会重置线程局部变量，
但会重置[顶层 `var` 属性和 `companion object` 属性](#controlled-sources-of-non-determinism)。
因此，同一测试多次运行的结果可能不一致。

> 可以在 [GitHub](https://github.com/JetBrains/lincheck/issues/571) 上为相关问题投票并跟踪进展。
>
{style="tip"}

示例如下。

```kotlin
```
{ src="kotlinx-lincheck/ThreadLocalVariableTest.kt" include-symbol="ThreadLocalVariableTest,localCounter" }

由于计数器的值会在多次场景调用之间累加，此测试会失败并报告以下错误。

```text
| ---------------------------------------------------------------------------------------- |
|                   Main Thread                   |                Thread 1                |
| ---------------------------------------------------------------------------------------- |
| getLocalCounter(): AtomicInteger#1              |                                        |
| thread(block = Lambda#1): Thread#1              |                                        |
| switch (reason: waiting for Thread 1 to finish) |                                        |
|                                                 | run()                                  |
|                                                 |   counter ➜ AtomicInteger#1            |
|                                                 |   AtomicInteger#1.getAndIncrement(): 2 |
| Thread#1.join()                                 |                                        |
| counter.element ➜ AtomicInteger#1               |                                        |
| AtomicInteger#1.get(): 3                        |                                        |
| ---------------------------------------------------------------------------------------- |
```

#### 变通方法 {id="workaround-thread-local-variables"}

可以手动实现线程局部变量，将线程 ID 作为键，把对应的值存储在 `ConcurrentHashMap` 中。

```kotlin
```
{ src="kotlinx-lincheck/ThreadLocalVariableTest.kt" include-symbol="ThreadLocalVariableWorkaroundTest" }

由于 `threadLocalCounters` 是[顶层 `var` 属性](#controlled-sources-of-non-determinism)，Lincheck 会在各次调用之间重置它，
避免计数器的值不断累加。

### 弱引用 {id=weak-references}

如果一个对象只有弱引用指向它，Lincheck 无法控制垃圾回收器何时将其回收。
对相应的弱引用调用 `get()` 会产生不确定的结果。即使使用了弱引用，测试也有可能通过。
但如果 Lincheck 发现[同一测试多次运行的结果不一致](#deterministic-exploration)，
就会报告非确定性错误。

> 可以在 [GitHub](https://github.com/JetBrains/lincheck/issues/279) 上为相关问题投票并跟踪进展。
>
{style="tip"}

### 时间 API 调用 {id=time-api-calls}

Lincheck 模拟 `java.lang.System.nanoTime()` 和 `java.lang.System.currentTimeMillis()` 调用时，始终返回
预先定义的常量，以[避免同一测试多次运行的结果不一致](#deterministic-exploration)。

这种做法可能无法正确模拟超时、耗时比较、限流等
依赖时间流逝的逻辑。

> 可以在 [GitHub](https://github.com/JetBrains/lincheck/issues/390) 上为相关问题投票并跟踪进展。
>
{style="tip"}

### I/O API 调用 {id=i-o-api-calls}

Lincheck 不支持调用 I/O API，包括文件和套接字操作，以[避免同一测试
多次运行的结果不一致](#deterministic-exploration)。

> 可以在 [GitHub](https://github.com/JetBrains/lincheck/issues/1027) 上为相关问题投票并跟踪进展。
>
{style="tip"}

调用 I/O API 会引发 `java.lang.IllegalStateException`。

```kotlin
```
{ src="kotlinx-lincheck/FilesCreateTempFileTest.kt" include-symbol="FilesCreateTempFileTest" }

### 虚拟线程 {id=virtual-threads}

对[虚拟线程](https://docs.oracle.com/en/java/javase/21/core/virtual-threads.html)的支持尚未经过验证，
因此无法保证其正常工作。在验证完成之前，对于需要模型检查的场景，
建议使用平台线程。

> 可以在 [GitHub](https://github.com/JetBrains/lincheck/issues/261) 上为相关问题投票并跟踪进展。
>
{style="tip"}

## 另请参阅 {id=see-also}

* 使用模型检查[测试任意并发代码](lincheck-testing-arbitrary-code.md)
* 使用模型检查[测试并发数据结构](lincheck-how-to-test-data-structures.md)
* [配置 Lincheck 测试策略](lincheck-testing-strategies-options.md)
* [比较模型检查与压力测试](lincheck-testing-strategies.md)
