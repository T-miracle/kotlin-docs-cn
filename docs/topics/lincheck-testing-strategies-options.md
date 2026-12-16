[//]: # (title: 配置测试策略)
[//]: # (description: 了解 Lincheck 为模型检查和压力测试提供的各项配置选项。)

Lincheck 提供了多种测试策略配置选项，涵盖场景生成、
执行停滞检测、结果验证等方面。

## 如何启用选项 {id=how-to-enable-options}

在 `LincheckSettings` 中配置选项，然后将配置传给 `Lincheck.runConcurrentTest()`。

```kotlin
```
{ src="kotlinx-lincheck/CounterStructureTest.kt" include-symbol="CounterStructureTest.testWithRandomScenarios" }

## 场景输出 {id=scenario-output}

在数据结构测试中，Lincheck 默认将执行场景和场景最小化的进度打印到标准输出。
要关闭此输出，请设置 `LincheckSettings { scenarioGeneration { printExecutionScenarios = false } }`。

## 场景最小化 {id=scenario-minimization}

默认情况下，Lincheck 会尝试移除不改变测试行为的操作，
使失败场景尽可能简单。

要查看完整的失败场景，请在 `scenarioGeneration` 中设置 `minimizeFailedScenario = false`。

<compare first-title="完整场景" second-title="最小化后的场景">
<code-block lang="text">
| ------------------------- |
|    Thread 1    | Thread 2 |
| --------------------------|
| inc(): 1       |          |
| get(): 1       |          |
| get(): 1       |          |
| --------------------------|
| inc(): 4 [0,1] | inc(): 2 |
| get(): 4 [1,1] | inc(): 4 |
| get(): 4 [2,1] | get(): 4 |
| --------------------------|
| get(): 4       |          |
| get(): 4       |          |
| get(): 4       |          |
| --------------------------|
</code-block>
<code-block lang="text">
| ------------------- |
| Thread 1 | Thread 2 |
| ------------------- |
| inc(): 1 | inc(): 1 |
| ------------------- |
</code-block>
</compare>

## 场景生成 {id=scenario-generation}

| 选项 | 默认值 | 说明 |
|---|---|---|
| `randomScenarios` | `100` | 随机生成的并发场景数量。 |
| `invocationsPerScenario` | `10_000` | 每个并发场景的执行次数。 |
| `threads` | `2` | 每个场景中的线程数。 |
| `operationsBefore` | `5` | 场景的并行阶段开始前执行的操作数量。 |
| `operationsPerThread` | `5` | 场景的并行阶段中每个线程执行的操作数量。 |
| `operationsAfter` | `5` | 场景的并行阶段结束后执行的操作数量。 |
| `customScenarios` | – | [自定义并发场景](#defining-a-custom-scenario)列表。自定义场景先于随机生成的场景执行。 |

### 定义自定义场景 {id=defining-a-custom-scenario}

Lincheck 使用[领域特定语言](https://kotlinlang.org/docs/type-safe-builders.html)定义自定义场景。

```kotlin
```
{ src="kotlinx-lincheck/CustomScenarioTest.kt" include-symbol="Structure.test" }

每个场景包含三个可选部分。

* `initial` 定义并行阶段之前执行的操作。
* `parallel` 定义线程。每个线程用一个 `thread` 代码块定义，
  并行阶段可以包含多个 `thread` 代码块。
* `post` 定义并行阶段之后执行的操作。

使用 `actor(function, arg1, arg2, ...)` 函数定义操作。同一个代码块中的操作
按顺序执行。

## 执行停滞检测 {id=stalled-execution-detection}

在 `LincheckSettings` 中设置 `invocationTimeoutMs`。在 `modelChecking` 的 `loopDetection` 代码块中设置循环和递归的上限。

<table>
<tr><td>选项</td><td>默认值</td><td>说明</td></tr>
<tr>
    <td><code>invocationTimeoutMs</code></td>
    <td><code>30_000</code></td>
    <td>单次调用的超时时间，单位为毫秒。超时后，Lincheck 会报告执行停滞。</td></tr>
<tr>
    <td><code>loopBound</code></td>
    <td><code>50</code></td>
    <td>达到此循环迭代次数后，Lincheck 会报告执行停滞。<br/>
        如果 Lincheck 将耗时较长的循环误报为执行停滞，请调大 <code>loopBound</code>。<br/><br/>
        此选项仅适用于<a href="lincheck-testing-strategies.md#model-checking">模型检查</a>。</td></tr>
<tr>
    <td><code>recursionBound</code></td>
    <td><code>20</code></td>
    <td>达到此递归调用次数后，Lincheck 会报告执行停滞。<br/>
        <code>loopIterationsBeforeThreadSwitch</code> 应小于 <code>loopBound</code>。<br/><br/>
        此选项仅适用于<a href="lincheck-testing-strategies.md#model-checking">模型检查</a>。</td></tr>
</table>

## 循环中的线程切换 {id=thread-switching-in-loops}

<table><tr><td>选项</td><td>默认值</td><td>说明</td></tr>
<tr>
    <td><code>loopIterationsBeforeThreadSwitch</code></td>
    <td><code>10</code></td>
    <td>线程尝试切换到其他线程之前可以执行的循环迭代次数。<br/>
        <code>loopIterationsBeforeThreadSwitch</code> 应小于
        <a href="#stalled-execution-detection"><code>loopBound</code></a>。<br/><br/>
        此选项仅适用于<a href="lincheck-testing-strategies.md#model-checking">模型检查</a>。</td></tr>
</table>

## 验证执行结果 {id=verification}

在 `scenarioGeneration` 中设置以下选项。

<table>
<tr><td>选项</td><td>默认值</td><td>说明</td></tr>
<tr>
    <td><code>verifier</code></td>
    <td><code>LinearizabilityVerifier</code></td>
    <td><a href="lincheck-results-validation.md#verification-models">验证结果</a>时使用的验证器类，可选值如下。
        <list>
            <li><code>LinearizabilityVerifier</code></li>
            <li><code>SerializabilityVerifier</code></li>
            <li><code>QuiescentConsistencyVerifier</code></li>
        </list></td></tr>
<tr>
    <td><code>sequentialSpecification</code></td>
    <td>与待测数据结构相同。</td>
    <td>待测数据结构的顺序版本，用于
        <a href="lincheck-results-validation.md">验证执行结果</a>。</td>
</tr>
</table>

## 进展保证 {id=progress-guarantees}

<table><tr><td>选项</td><td>默认值</td><td>说明</td></tr>
<tr>
    <td><code>checkObstructionFreedom</code></td>
    <td><code>false</code></td>
    <td>将此选项设为 <code>true</code>，即可验证数据结构的操作是否满足<a href="lincheck-progress-guarantees.md">无障碍进展保证</a>。
        <br/><br/>
        此选项仅适用于<a href="lincheck-testing-strategies.md#model-checking">模型检查</a>。</td></tr>
</table>

## 库分析 {id=library-analysis}

在 `modelChecking` 中设置以下选项。

<table>
<tr><td>选项</td><td>默认值</td><td>说明</td></tr>
<tr>
    <td><code>analyzeStdLib</code></td>
    <td><code>true</code></td>
    <td>控制 Lincheck 是否分析标准库并发集合的内部实现。
        将此选项设为 <code>false</code> 可减少这些集合内部的线程切换。<br/><br/>
        此选项仅适用于<a href="lincheck-testing-strategies.md#model-checking">模型检查</a>。</td></tr>
<tr>
    <td><code>addGuarantee</code></td>
    <td>–</td>
    <td>使用 <code>addGuarantee</code> 选项为线程安全或与分析无关的方法<a href="#defining-a-guarantee">定义保证</a>，
        将这些方法的内部实现排除在模型检查之外。<br/><br/>
        此选项仅适用于<a href="lincheck-testing-strategies.md#model-checking">模型检查</a>。</td></tr>
</table>

### 定义保证 {id=defining-a-guarantee}

要定义保证，请链式调用构建器，依次选择类、方法和保证类型。

```kotlin
```
{ src="kotlinx-lincheck/CustomGuaranteeTest.kt" include-symbol="CustomGuaranteeTest.modelCheckingWithGuaranteesTest" }

1. 使用 `forClasses` 的任一重载选择类。

   * `forClasses(vararg fullClassNames: String)` 匹配完全限定名出现在
     `fullClassNames` 中的类。
   * `forClasses(vararg classes: KClass<*>)` 通过类引用匹配。
   * `forClasses(classPredicate: (fullClassName: String) -> Boolean)` 使用谓词
     根据完全限定名匹配类。

2. 选择要应用保证的方法。

   * `methods(methodNames: String)` 匹配名称出现在 `methodNames` 中的方法。
   * `methods(methodPredicate: (methodName: String) -> Boolean)` 使用谓词匹配方法。
   * `allMethods()` 匹配所选类的所有方法。

3. 选择保证类型。

   * `treatAsAtomic()` 将每个方法视为一个原子操作。Lincheck 不会在方法调用内部插入切换点，
     但可能在调用之前或之后插入切换点。

     对于已知线程安全的方法，请使用 `treatAsAtomic()`。
   * `ignore()` 将方法排除在分析之外。Lincheck 不会在方法调用内部、
     调用之前或之后插入切换点。

     > 如果方法内部使用了同步原语（如 `synchronized` 代码块），
     > 忽略该方法可能会导致 Lincheck 死锁。
     >
     {style="warning"}

     对于日志记录或调试工具等与分析无关的方法，请使用 `ignore()`。


## 下一步 {id=what-s-next}

了解如何为 Lincheck 执行场景中的操作[配置实参生成方式](lincheck-argument-generation-constraints.md)。

## 另请参阅 {id=see-also}

* [配置操作执行选项](lincheck-operation-execution-options.md)
* [检查非阻塞进展保证](lincheck-progress-guarantees.md)
* [定义算法的顺序规约](lincheck-results-validation.md)
