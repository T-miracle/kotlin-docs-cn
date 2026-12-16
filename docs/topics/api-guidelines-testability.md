[//]: # (title: 可测试性)

除了[测试库本身](api-guidelines-consistency.md#maintain-conventions-and-quality)，还要确保使用这个库的代码易于测试。

## 避免全局状态和有状态的顶层函数 {id=avoid-global-state-and-stateful-top-level-functions}

尽量避免让库依赖全局变量保存的状态，也不要在公开 API 中提供有状态的顶层函数。使用这类 API 时，测试代码必须设法控制这些全局值，这会增加测试难度。

例如，假设某个库提供了一个可以在任何地方调用的函数，用于获取当前时间。

```kotlin
val instant: Instant = Clock.now()
println(instant)
```

`now()` 总是返回真实的当前时间，而测试往往需要指定一个模拟时间。这就使调用该 API 的代码很难测试。

为了方便测试，[`kotlinx-datetime`](https://github.com/Kotlin/kotlinx-datetime) 提供的 API 允许用户先获取一个 `Clock` 实例，再通过该实例读取当前时间。

```kotlin
val clock: Clock = Clock.System
val instant: Instant = clock.now()
println(instant)
```

这样，用户就可以把 `Clock` 实例注入自己的类，并在测试时用模拟时钟替换真实时钟。

## 接下来读什么 {id=what-s-next}

如果还没有读过以下章节，可以继续了解这些主题。

* [向后兼容性](api-guidelines-backward-compatibility.md)介绍如何在发布新版本时保持兼容。
* [编写实用的文档](api-guidelines-informative-documentation.md)系统介绍了编写文档的有效做法。
