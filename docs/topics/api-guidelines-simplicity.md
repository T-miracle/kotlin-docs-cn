[//]: # (title: 简洁性)

需要掌握的概念越少，解释越清楚，用户就越容易理解库的工作方式。为此，可以限制 API 中操作和抽象的数量。

为库中的声明设置恰当的[可见性](visibility-modifiers.md)，避免在公开 API 中暴露内部实现细节。用户应当只能访问那些明确为公开使用而设计、并且有文档说明的 API。

以下做法有助于保持 API 简洁。

## 使用显式 API 模式 {id=use-explicit-api-mode}

建议启用 Kotlin 编译器的[显式 API 模式](whatsnew14.md#explicit-api-mode-for-library-authors)。在这种模式下，你必须在设计库的 API 时明确表达自己的意图。

* 公开声明时，显式添加可见性修饰符，避免依赖默认的公有可见性。这能促使你仔细考虑要将哪些声明纳入公开 API。
* 显式指定所有公有函数的返回类型和公有属性的类型，避免类型推断结果的变化意外改变 API。

## 复用已有概念 {id=reuse-existing-concepts}

复用已有类型可以控制 API 的规模。例如，需要表示时长时，可以直接使用 [`kotlin.time.Duration`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/)，省去定义新类型的工作。这样既能简化开发，也能提高与其他库的互操作性。

依赖第三方库的类型或平台专属类型时要慎重，因为这可能会让你的库与特定依赖或平台紧密绑定，代价有时会超过收益。

`String`、`Long`、`Pair` 和 `Triple` 等通用类型往往很实用。不过，如果自定义抽象数据类型更适合封装领域逻辑，就值得为此定义新类型。

## 定义核心 API 并在此基础上扩展 {id=define-and-build-on-top-of-core-api}

另一种保持简洁的方法是围绕少数核心操作建立一个小型概念模型。先用文档清楚说明这些操作的行为，再直接复用或组合核心函数来开发新操作，扩展 API。

* 在 [Kotlin Flow API](coroutines-flow.md) 中，[`filter`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/filter.html) 和 [`map`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/map.html) 等常用操作都基于 [`transform`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/transform.html) 实现。
* 在 [Kotlin 时间 API](time-measurement.md) 中，[`measureTime`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/measure-time.html) 函数使用了 [`TimeSource.Monotonic`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-time-source/-monotonic/)。

在核心组件上构建其他操作通常很有帮助，但也可以灵活处理。例如，你可以提供经过优化的实现或平台专属的变体，以扩展功能或支持更多种类的输入。

只要用户能用核心操作解决较复杂的问题，又能在保持行为不变的前提下用其他操作重构解法，概念模型就能保持简洁。

## 下一步 {id=next-step}

下一节将介绍如何提高 API 的[可读性](api-guidelines-readability.md)。
