[//]: # (title: 如何测试数据结构)
[//]: # (description: 了解如何使用 Lincheck 测试并发数据结构，包括设置测试和理解测试过程的内部工作原理。)

Lincheck 提供了用于测试并发数据结构的声明式接口。
你只需声明所有待测试的操作，无需说明如何执行测试。
Lincheck 会生成并运行并发执行场景，
然后分析结果。

下面使用 Lincheck 测试这个 `Counter` 数据结构。

```kotlin
```
{ src="kotlinx-lincheck/CounterStructureTest.kt" include-symbol="Counter" }

1. 创建测试类。

    ```kotlin
    class CounterTest {
    }
    ```

2. 声明一个类属性，保存待测数据结构的实例。

   ```kotlin
   private val c = Counter()
   ```

3. 将待测操作声明为成员函数，并为它们添加
   `@Operation` 注解。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterStructureTest.kt" include-symbol="CounterStructureTest.inc,CounterStructureTest.dec" }

   该注解告诉 Lincheck 在生成执行场景时
   应包含哪些方法。\

4. 声明一个调用 `Lincheck.runConcurrentTest()` 的测试函数，并为它添加 `@Test` 注解。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterStructureTest.kt" include-symbol="CounterStructureTest.test" }

   > 有关模型检查和压力测试的区别，请参阅
   > [测试策略](lincheck-testing-strategies.md)。
   >
   {style="tip"}

5. 运行测试。如果测试失败，Lincheck 会生成错误报告，
   列出导致错误的场景。

    ```text
    = Invalid execution results =
    | -------------------- |
    | Thread 1  | Thread 2 |
    | -------------------- |
    | dec(): -1 | inc(): 1 |
    | -------------------- |
    ```

## 测试过程 {id=the-testing-process}

测试数据结构时，Lincheck 会生成一组执行场景，
运行这些场景并分析结果。

以下面的 `Counter` 数据结构为例。

![包含 inc() 和 dec() 两个方法的 Counter 数据结构示意图](counter_structure.svg){width=150}

Lincheck 按以下步骤测试该结构。

1. 将声明的操作随机分配到不同线程，
   生成一组随机执行场景。

   ![四种执行场景示意图。每个场景中，
   操作在两个线程中的排列顺序各不相同。](execution_scenarios.svg){width=400}

   可以通过 Lincheck 提供的
   [配置选项](lincheck-testing-strategies-options.md#scenario-generation)
   指定线程数量和每个线程执行的操作数量。

2. 按照指定的测试策略执行生成的场景，可选策略包括
   [模型检查和压力测试](lincheck-testing-strategies.md)。Lincheck 会多次执行
   每个场景，以考察不同的执行调度。

   ![同一个执行场景对应的四种执行调度。
   每种调度中，各个操作在不同的时刻相互中断。](execution_schedules.svg){width=400}

3. 根据正确性条件验证执行结果。默认使用的条件是
   [可线性化性](https://en.wikipedia.org/wiki/Linearizability)。

   ![验证过程示意图。将某种执行调度的结果
   与相同操作按顺序执行的结果进行比较。](verification.svg){width=300}

   如果提供了
   [校验函数](lincheck-results-validation.md)，Lincheck 还可以在这一步校验数据结构的状态。

## 示例：测试 Treiber 栈的实现 {id=example-test-an-implementation-of-a-treiber-stack-structure}

下面的 [Treiber 栈](https://en.wikipedia.org/wiki/Treiber_stack)实现_存在错误_。

```kotlin
```
{ src="kotlinx-lincheck/TreiberStackTest.kt" include-symbol="TreiberStack" }

可以使用 Lincheck 测试这个数据结构，
观察刻意引入的缺陷如何影响程序行为。

1. 创建测试类。

   ```kotlin
   ```
   { src="kotlinx-lincheck/TreiberStackTest.kt" include-symbol="TreiberStackTest" }

2. 运行测试。Lincheck 会生成错误报告，
   给出导致错误的执行场景。

   ```text
   | ------------------------------ |
   |   Thread 1    |    Thread 2    |
   | ------------------------------ |
   | push(1): void |                |
   | ------------------------------ |
   | pop(): 1      | push(-1): void |
   | ------------------------------ |
   | pop(): -1     |                |
   | pop(): 1      |                |
   | ------------------------------ |
   ```

   上表展示了各项操作在线程间的分配情况及其返回值。
   Lincheck 还会给出导致错误结果的
   具体线程交错执行顺序。

   ```text
   | ----------------------------------------------------- |
   |                  Thread 1                  | Thread 2 |
   | ----------------------------------------------------- |
   | push(1)                                    |          |
   | ----------------------------------------------------- |
   | pop(): 1                                   |          |
   |   stack.pop(): 1                           |          |
   |     top.get(): Node#1                      |          |
   |     switch                                 |          |
   |                                            | push(-1) |
   |     oldHead.getNext(): null                |          |
   |     top.compareAndSet(Node#1, null): false |          |
   |     oldHead.getItem(): 1                   |          |
   |   result: 1                                |          |
   | ----------------------------------------------------- |
   | pop(): -1                                  |          |
   | pop(): 1                                   |          |
   | ----------------------------------------------------- |
   ```

   由于这段实现没有考虑其他线程中断 `pop()` 函数的情况，
   同一个元素 `1` 被 `pop()` 返回了两次，而这本不应该发生。

3. 修复数据结构。正确的实现会在更新栈顶失败后重新读取最新的 `oldHead`，
   重试成功后才返回相应的元素。

   ```kotlin
   ```
   { src="kotlinx-lincheck/TreiberStackTest.kt" include-symbol="TreiberStackCorrect.pop" }

## 下一步 {id=what-s-next}

了解 Lincheck 提供的[测试策略](lincheck-testing-strategies.md)。

## 另请参阅 {id=see-also}

* [生成操作实参](lincheck-argument-generation-constraints.md)
* [配置操作执行选项](lincheck-operation-execution-options.md)
* [检查非阻塞进展保证](lincheck-progress-guarantees.md)
* [定义算法的顺序规约](lincheck-results-validation.md)
