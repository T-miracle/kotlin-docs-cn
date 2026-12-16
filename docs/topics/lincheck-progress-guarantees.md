[//]: # (title: 进展保证)
[//]: # (description: 了解如何使用 Lincheck 检查算法是否满足无障碍进展保证。)

许多并发算法都提供[非阻塞进展保证](https://en.wikipedia.org/wiki/Non-blocking_algorithm)，
例如无等待（wait-freedom）、无锁（lock-freedom）或无障碍（obstruction-freedom）。

Lincheck 只支持验证无障碍性。不过，无锁算法和无等待算法也必须满足无障碍性，
因此，违反无障碍性就意味着同时违反了这两种更强的保证。

要验证程序是否满足无障碍进展保证，请在 `modelChecking` 中设置 `checkObstructionFreedom = true`。

```kotlin
```
{ src="kotlinx-lincheck/NonBlockingGuaranteesTests.kt" include-symbol="ConcurrentSkipListMapTest.modelCheckingTest" }

> `checkObstructionFreedom` 选项仅适用于
> [模型检查](lincheck-testing-strategies.md#model-checking)策略。
>
{style="warning"}

Lincheck 通过检查其他线程全部暂停时某个线程能否继续取得进展，来验证无障碍性。
如果某个线程[困在循环中](lincheck-testing-strategies-options.md#stalled-execution-detection)无法取得进展，
Lincheck 就会报告活锁。

如果某些函数按设计就会阻塞，可以用
[`@Operation(blocking = true)`](lincheck-operation-execution-options.md#blocking-operations) 标记它们，避免误报。

## 示例：检查 `ConcurrentHashMap` 是否满足无障碍性 {id=example-test-concurrenthashmap-for-obstruction-freedom}

在本例中，你将测试 `ConcurrentHashMap` 的 `put()` 函数。

1. 创建 `ConcurrentHashMapTest.kt` 文件。
2. 为 `ConcurrentHashMap` 创建测试类，声明 `put()` 函数和测试函数，
   并在测试函数中启用 `checkObstructionFreedom` 选项。

   ```kotlin
   ```
   { src="kotlinx-lincheck/NonBlockingGuaranteesTests.kt" include-symbol="ConcurrentHashMapTest" }

   此处使用 [`threads`](lincheck-testing-strategies-options.md#scenario-generation) 和
   [`operationsPerThread`](lincheck-testing-strategies-options.md#scenario-generation)
   选项来减少可能的执行场景数量。这两个选项不会改变本例中测试的成败，
   但能显著缩短测试时间。

3. 运行测试。测试应当失败，并生成以下报告。

   ```text
   = The algorithm should be non-blocking, but an active lock is detected =
   | --------------------- |
   | Thread 1  | Thread 2  |
   | --------------------- |
   | put(1, 0) | put(1, 1) |
   | --------------------- |

   The following interleaving leads to the error:
   | -------------------------------------------------------------------------------------------------------------- |
   |                                          Thread 1                                          |     Thread 2      |
   | -------------------------------------------------------------------------------------------------------------- |
   | put(1, 0): <hung>                                                                          |                   |
   |   map.put(1, 0)                                                                            |                   |
   |     putVal(1, 0, false)                                                                    |                   |
   |       spread(1): 1                                                                         |                   |
   |       table ➜ null                                                                         |                   |
   |       loop(1 iterations) at ConcurrentHashMap.putVal(ConcurrentHashMap.java:1016)          |                   |
   |         <iteration 1>                                                                      |                   |
   |           initTable()                                                                      |                   |
   |             loop(1 iterations) at ConcurrentHashMap.initTable(ConcurrentHashMap.java:2293) |                   |
   |             table ➜ null                                                                   |                   |
   |             switch                                                                         |                   |
   |                                                                                            | put(1, 1): <hung> |
   | -------------------------------------------------------------------------------------------------------------- |
   ```

4. 在 `put()` 函数的注解中添加 `blocking = true` 选项。

   ```kotlin
   ```
   { src="kotlinx-lincheck/NonBlockingGuaranteesTests.kt" include-symbol="ConcurrentHashMapWithBlockingTest.put" }

5. 重新运行测试。现在测试应当通过。

## 示例：检查 `ConcurrentSkipListMap` 是否满足无障碍性 {id=example-test-concurrentskiplistmap-for-obstruction-freedom}

在本例中，你将测试非阻塞数据结构 `ConcurrentSkipListMap` 的 `put()` 函数。

1. 创建 `ConcurrentSkipListMapTest.kt` 文件。
2. 为 `ConcurrentSkipListMap` 创建测试类，声明 `put()` 函数和测试函数，
   并在测试函数中启用 `checkObstructionFreedom` 选项。

   ```kotlin
   ```
   { src="kotlinx-lincheck/NonBlockingGuaranteesTests.kt" include-symbol="ConcurrentSkipListMapTest" }

3. 运行测试。测试应当通过。

## 另请参阅 {id=see-also}

* [配置实参生成约束](lincheck-argument-generation-constraints.md)
* [配置操作执行方式](lincheck-operation-execution-options.md)
* [验证执行结果](lincheck-results-validation.md)
