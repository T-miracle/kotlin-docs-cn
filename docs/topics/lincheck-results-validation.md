[//]: # (title: 执行结果验证与状态校验)
[//]: # (description: 了解 Lincheck 如何验证并发执行的结果。)

Lincheck 运行完为并发数据结构生成的场景后，会根据指定的
验证模型（例如可线性化性）验证结果。如果用户提供了校验函数，
Lincheck 还会用它检查数据结构的最终状态。

## 验证执行结果 {id=verification}

验证时，Lincheck 会尝试为并发场景中的操作找到一种顺序执行方式，
使其产生与并发执行相同的结果。

![Lincheck 验证过程示意图。Lincheck 将并发执行的结果
与不同顺序执行方式的结果进行比较。](verification-process.svg){width=700}

具体的[验证模型](#verification-models)可能会对顺序执行方式施加额外约束。
如果所有满足验证条件的顺序执行方式都无法产生实际观察到的结果，
Lincheck 就会报告错误。

### 顺序规约 {id=sequential-specification}

默认情况下，Lincheck 在验证时会使用
_并发_数据结构自身的操作来构造顺序执行序列。

也可以指定一个具有对应操作的顺序数据结构，这样做有以下好处。
* 确认并发数据结构与顺序数据结构产生相同的结果。

  单线程实现通常比线程安全的实现更简单，因此更容易验证其正确性。
  例如，可以比较 `HashMap` 和 `ConcurrentHashMap`，或 `LinkedList` 和
  `ConcurrentLinkedQueue`。

  通过比较两种实现的执行结果，可以检查较复杂的并发结构
  是否具有与单线程环境下较简单的结构相同的行为。

* 在同一个测试中同时验证顺序执行的正确性和并发安全性。

![Lincheck 验证过程示意图。Lincheck 将并发执行的结果
与多种顺序执行方式的结果进行比较。顺序执行时使用
指定的顺序版数据结构提供的操作。](verification-process-seq.svg){width=700}

要指定数据结构的顺序版本，请按以下步骤操作。

1. 实现一个数据结构，为 Lincheck 测试的所有并发函数提供对应的顺序版本。
2. 在 `scenarioGeneration` 中设置 `sequentialSpecification` 选项。

   ```kotlin
   ```
   { src="kotlinx-lincheck/SequentialSpecificationTest.kt" include-symbol="ConcurrentLinkedQueueTest.stressTest" }

以下 Lincheck 测试使用单线程的 `LinkedList` 作为
`ConcurrentLinkedQueue` 的顺序规约。

```kotlin
```
{ src="kotlinx-lincheck/SequentialSpecificationTest.kt" include-symbol="ConcurrentLinkedQueueTest,SequentialQueue" }

### 验证模型 {id=verification-models}

默认情况下，Lincheck 根据可线性化性模型验证并发执行的结果。
要应用其他验证模型，请使用 `verifier` 选项。

```kotlin
```
{ src="kotlinx-lincheck/LinearizabilitySerializabilityTest.kt" include-symbol="ConcurrentQueueTest.customVerifierTest" }

Lincheck 提供以下验证器类。

* `LinearizabilityVerifier` 是默认验证器。如果存在一种顺序执行方式，在产生相同结果的同时
  保留并发执行中各操作之间的[先行发生（happens-before）](https://en.wikipedia.org/wiki/Happened-before)关系，
  则并发执行有效。
* `QuiescentConsistencyVerifier` 使用_静止一致性_（quiescent consistency）模型。它与可线性化性模型类似，
  但不对标有 `@QuiescentConsistent` 的操作施加先行发生约束。

   ```kotlin
   @Operation
   @QuiescentConsistent
   fun someOperation() = { ... }
   ```

   > `QuiescentConsistencyVerifier` 不跟踪实际的[静止点](https://bura.brunel.ac.uk/bitstream/2438/9717/1/Fulltext.pdf)。
   > 因此，验证器可能漏掉跨越静止点边界时出现的缺陷。
   >
   {style="note"}

* `SerializabilityVerifier` 使用_可串行化性_（serializability）模型。只要存在
  某种顺序执行方式能产生与并发执行相同的结果，并发执行就有效。
  该模型不考虑先行发生约束，适合并发操作之间相对顺序
  无关紧要的数据结构。

#### 比较可串行化性和可线性化性 {id=compare-serializability-and-linearizability}

要理解这两种模型的区别，可以看看一个数据结构为何能满足可串行化性，却不满足可线性化性。

1. 考察以下数据结构。

   ```kotlin
   ```
   { src="kotlinx-lincheck/LinearizabilitySerializabilityTest.kt" include-symbol="ConcurrentQueue" }

   这个并发数据结构的行为有误。它像普通队列一样存储元素，却随机返回元素。

2. 实现队列的顺序版本，使其能够正确存储和返回元素。

   ```kotlin
   ```
   { src="kotlinx-lincheck/LinearizabilitySerializabilityTest.kt" include-symbol="CorrectSequentialQueue" }

3. 创建测试类，声明 `put()` 和 `poll()` 操作。

   ```kotlin
   ```
   { src="kotlinx-lincheck/LinearizabilitySerializabilityTest.kt" include-lines="35-43,84" }

4. 声明并运行可串行化性测试。

   ```kotlin
   ```
   { src="kotlinx-lincheck/LinearizabilitySerializabilityTest.kt" include-symbol="ConcurrentQueueTest.serializabilityTest" }

   测试应当通过。

5. 声明并运行可线性化性测试。

   ```kotlin
   ```
   { src="kotlinx-lincheck/LinearizabilitySerializabilityTest.kt" include-symbol="ConcurrentQueueTest.linearizabilityTest" }

   测试应当失败，并生成以下报告。

   ```text
   | -------------------- |
   | Thread 1  | Thread 2 |
   | -------------------- |
   |           | put(2)   |
   |           | put(1)   |
   | put(3)    |          |
   | poll(): 1 |          |
   | -------------------- |
   ```

6. 分析结果。

   可串行化性测试通过，说明存在_某种_队列操作的顺序排列，
   可以产生 `poll(): 1` 这一结果。下图展示了其中一种排列。

   ![动画演示如何将双线程场景的操作重排为单线程场景。
   线程 2 先执行 put(2) 和 put(1)，线程 1 随后执行
   put(3) 和 poll(): 1。重排后的单线程场景依次执行
   put(1)、put(2)、put(3)、poll(): 1。由于 put(1) 排在最前面，
   poll() 正确返回了 1。](reorder.gif){width=500}

   可线性化性对操作顺序还有额外的限制。如果在并发执行中，操作 `A` 在操作
   `B` 开始之前已完成，那么在顺序执行中，`A` 必须先于 `B` 执行。
   下图展示了一种满足可线性化性的执行方式。

   ![动画演示如何将双线程场景的操作重排为单线程场景。
   线程 1 先执行 put(1) 和 put(2)，线程 2 随后执行
   poll(): 1 和 poll(): 2。单线程场景依次执行
   put(1)、put(2)、poll(): 1 和 poll(): 2。每个 poll() 操作
   返回的值都正确。](reorderLin.gif){width=500}

   在前面失败的测试中，Lincheck 验证时不能随意调整 `put()` 操作的顺序，
   因此找不到符合可线性化性约束且产生相同结果的顺序执行方式，测试由此失败。

## 校验最终状态 {id=validation}

默认情况下，Lincheck 在执行完生成的场景后不校验并发数据结构的状态。
要检查最终状态，请在测试类中为校验函数添加 `@Validate` 注解。

```kotlin
```
{ src="kotlinx-lincheck/ValidationTest.kt" include-symbol="ValidationTest.validate" }

校验函数应满足以下要求。
* 不接受任何参数。
* 如果数据结构处于无效状态，则抛出异常。

## 下一步 {id=what-s-next}

* [配置实参生成约束](lincheck-argument-generation-constraints.md)
* [配置操作执行方式](lincheck-operation-execution-options.md)
* [检查非阻塞进展保证](lincheck-progress-guarantees.md)
