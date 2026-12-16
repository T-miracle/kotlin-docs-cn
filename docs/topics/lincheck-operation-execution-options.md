[//]: # (title: 操作执行选项)
[//]: # (description: 了解 Lincheck 为并发操作提供的执行选项。)

Lincheck 提供了多种选项来控制特定操作的执行方式，例如让一组操作在同一个线程中运行、
让某个操作只执行一次，或将操作标记为阻塞操作。

本文介绍各种执行选项及其设置方法。

## 单线程操作组 {id=single-thread-operation-groups}

某些操作不能彼此并发执行，例如单生产者单消费者队列中同属生产者一侧的操作。

要让一组操作始终不会彼此并行执行，请在声明这些操作时
使用 `nonParallelGroup` 选项。

```kotlin
```
{ src="kotlinx-lincheck/NonParallelGroupTest.kt" include-symbol="NonParallelGroupTest.poll,NonParallelGroupTest.peek,NonParallelGroupTest.offer,NonParallelGroupTest.isEmpty" }

Lincheck 保证同一非并行组内的操作不会彼此并行执行。
不过，它们仍可与组外的操作并行执行。

```text
| --------------------- |
| Thread 1  | Thread 2  |
| --------------------- |
| poll()    | offer(0)  |
| peek()    | offer(0)  |
| poll()    | isEmpty() |
| poll()    | isEmpty() |
| isEmpty() | isEmpty() |
| --------------------- |
```

## 只执行一次的操作 {id=single-use-operations}

使用 `runOnce` 选项可让每次测试调用只执行一次该操作。

```kotlin
```
{ src="kotlinx-lincheck/RunOnceTest.kt" include-symbol="RunOnceTest.singleOp,RunOnceTest.regularOp" }

下面是生成的场景示例。

```text
| ----------------------------- |
| Thread 1      | Thread 2      |
| ----------------------------- |
| regularOp()   | singleOp()    |
| regularOp()   | regularOp()   |
| ----------------------------- |
```

## 阻塞操作 {id=blocking-operations}

如果操作按设计就会阻塞执行，请使用 `blocking` 选项。在检查
[非阻塞保证](lincheck-progress-guarantees.md)的测试中，如果执行因标有 `blocking` 的操作而停滞，
Lincheck 不会因此判定测试失败。

```kotlin
```
{ src="kotlinx-lincheck/NonBlockingGuaranteesTests.kt" include-symbol="ConcurrentHashMapWithBlockingTest.put" }

## 可取消的操作 {id=cancelable-operations}

使用 `cancellableOnSuspension` 选项指定操作是否可以
[在挂起时取消](https://kotlinlang.org/docs/cancellation-and-timeouts.html#suspension-points-and-cancellation)。

```kotlin
```
{ src="kotlinx-lincheck/CancellableOperationsTests.kt" include-symbol="CancellableOnSuspensionTest.receive" }

以下面的通道测试为例。

```kotlin
```
{ src="kotlinx-lincheck/CancellableOperationsTests.kt" include-symbol="CancellableOnSuspensionTest" }

<table>
<tr><td><code>cancellableOnSuspension = false</code></td><td><code>cancellableOnSuspension = true</code></td></tr>
<tr>
<td>如果 <code>receive()</code> 挂起，在此场景的剩余执行过程中，它会一直保持挂起状态。
<code-block lang="text">
| ----------------------------------- |
|      Thread 1    |      Thread 2    |
| ----------------------------------- |
| send(3)          | send(3) + cancel |
| receive()        | send(2) + cancel |
| receive()        | receive()        |
| receive()        | receive()        |
| send(1) + cancel | receive()        |
| ----------------------------------- |
</code-block>
</td>
<td>Lincheck 会探索 <code>receive()</code> 挂起后被取消的场景，
更贴近协程代码的实际行为。
<code-block lang="text">
| --------------------------------------- |
|      Thread 1      |      Thread 2      |
| --------------------------------------- |
| send(3)            | send(3) + cancel   |
| receive() + cancel | send(2) + cancel   |
| receive() + cancel | receive()          |
| receive() + cancel | receive() + cancel |
| send(1) + cancel   | receive() + cancel |
| --------------------------------------- |
</code-block>
</td>
</tr>
</table>

### 及时取消 {id=prompt-cancellation}

如果已启用 `cancellableOnSuspension`，而且操作应当支持
[及时取消](https://kotlinlang.org/docs/cancellation-and-timeouts.html#handle-values-safely-when-canceling-coroutines)，
还可以将 `promptCancellation` 设为 `true`。

```kotlin
```
{ src="kotlinx-lincheck/CancellableOperationsTests.kt" include-symbol="PromptCancellationTest.receive" }

以下面的通道测试为例。

```kotlin
```
{ src="kotlinx-lincheck/CancellableOperationsTests.kt" include-symbol="PromptCancellationTest" }

<table>
<tr><td><code>promptCancellation = false</code></td><td><code>promptCancellation = true</code></td></tr>
<tr>
<td>Lincheck 只能在操作真正挂起<b>之后</b>尝试取消它。如果在 Lincheck 尝试取消之前操作已经恢复，
取消就会失败，操作会正常完成。
<code-block lang="text">
| --------------------------------------- |
|      Thread 1      |      Thread 2      |
| --------------------------------------- |
| send(2)            | send(2)            |
| send(2) + cancel   | receive() + cancel |
| receive() + cancel | receive()          |
| receive()          | send(3) + cancel   |
| send(2)            | receive()          |
| --------------------------------------- |
</code-block>
</td>
<td>即使操作<b>已经恢复</b>，只要还没来得及运行，Lincheck 仍可取消它。
这模拟了协程的实际行为，即从协程恢复到真正处理结果之间，
协程仍有可能被取消。
<code-block lang="text">
| ---------------------------------------------- |
|      Thread 1      |         Thread 2          |
| ---------------------------------------------- |
| send(2)            | send(2)                   |
| send(2) + cancel   | receive() + cancel        |
| receive() + cancel | receive() + prompt_cancel |
| receive()          | send(3) + cancel          |
| send(2)            | receive()                 |
| ---------------------------------------------- |
</code-block>
</td>
</tr>
</table>

## 另请参阅 {id=see-also}

* [检查非阻塞进展保证](lincheck-progress-guarantees.md)
* [定义算法的顺序规约](lincheck-results-validation.md)
