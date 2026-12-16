[//]: # (title: 测试策略)
[//]: # (description: 了解 Lincheck 中模型检查与压力测试的区别。)

Lincheck 提供两种并发数据结构测试策略，分别是模型检查和压力测试。

本文介绍两种策略的区别，
以及选择测试策略时需要考虑的因素。

## 模型检查 {id=model-checking}

使用模型检查时，Lincheck 会模拟各种可能的线程交错执行方式，
并报告其中会引发错误的情况。

要使用模型检查测试数据结构，请在 `LincheckSettings` 中选择 `modelChecking()`。

```kotlin
```
{ src="kotlinx-lincheck/TreiberStackTest.kt" include-symbol="TreiberStackTest.modelCheckingTest" }

采用模型检查策略时，Lincheck 会在访问共享内存（`read` 和 `write`）的位置
或同步点插入显式的线程切换指令。同步点包括获取和释放锁、
`park`/`unpark`、`wait`/`notify` 等。

通过控制线程切换，Lincheck 可以做到以下两点。

* 以确定性的方式探索程序可能出现的不同执行调度。
* 提供详细的执行轨迹。

目前，使用模型检查时，Lincheck 必须假定程序执行遵循
[顺序一致性内存模型](https://en.wikipedia.org/wiki/Sequential_consistency)。
因此，对于指令重排序、内存缓存行为等在较宽松的
[Java 内存模型](https://en.wikipedia.org/wiki/Java_memory_model)下可能出现的现象，Lincheck 不会模拟，也就无法发现由此导致的缺陷。

> 详情请参阅[模型检查](lincheck-model-checking.md)。
>
{style="tip"}

## 压力测试 {id=stress-testing}

使用压力测试时，Lincheck 会多次执行每个场景，以提高发现错误的概率。

Lincheck 默认使用压力测试来测试数据结构。
要显式选择此策略，请在 `LincheckSettings` 中使用 `stress()`。

```kotlin
```
{ src="kotlinx-lincheck/CounterStructureTest.kt" include-symbol="CounterStructureTest.stressTest" }

在压力测试中，Lincheck 不控制或跟踪线程切换，因此测试速度更快，
也无需对内存模型作任何假设。
但压力测试无法保证结果可以复现，Lincheck 也无法提供执行轨迹。

## 选择策略 {id=choose-a-strategy}

选择策略时，请考虑以下因素。

<table style="both">
    <tr>
        <td></td>
        <td><b>模型检查</b></td>
        <td><b>压力测试</b></td>
    </tr>
    <tr>
        <td><b>速度</b></td>
        <td>较慢。</td>
        <td>较快。</td>
    </tr>
    <tr>
        <td><b>可复现性</b></td>
        <td>输入数据不变时，测试结果完全相同。</td>
        <td>每次运行时的线程调度可能不同，因此测试结果也可能不同。</td>
    </tr>
    <tr>
        <td><b>前提假设</b></td>
        <td><list>
            <li>假设内存模型满足顺序一致性。</li>
            <li>无法发现由该模型之外的行为引发的缺陷。</li>
        </list></td>
        <td><list>
            <li>不对内存模型作任何假设。</li>
            <li>无论错误的根本原因是什么，都有机会发现。</li>
        </list></td>
    </tr>
    <tr>
        <td><b>报告的详细程度</b></td>
        <td>同时报告导致错误的并发场景和执行轨迹。</td>
        <td>仅报告并发场景。</td>
    </tr>
    <tr>
        <td><b>标准库覆盖范围</b></td>
        <td><list>
            <li>不模拟弱引用等部分标准库特性的行为。</li>
            <li>无法发现由这些特性引发的缺陷。</li>
        </list></td>
        <td>使用任何特性引发的缺陷都有机会被发现。</td>
    </tr>
</table>

## 下一步 {id=what-s-next}

了解如何[配置测试策略](lincheck-testing-strategies-options.md)，包括自定义场景生成方式、
启用执行停滞检测，以及为库指定线程安全保证。

## 另请参阅 {id=see-also}

* [生成操作实参](lincheck-argument-generation-constraints.md)
* [配置操作执行选项](lincheck-operation-execution-options.md)
* [检查非阻塞进展保证](lincheck-progress-guarantees.md)
* [定义算法的顺序规约](lincheck-results-validation.md)
