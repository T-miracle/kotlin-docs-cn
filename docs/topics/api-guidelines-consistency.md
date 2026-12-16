[//]: # (title: 一致性)

一致性是 API 易用性的关键。统一参数顺序、命名约定和错误处理机制，能让用户更容易理解库的行为，也更有把握正确使用它。这些做法有助于减少困惑和误用，改善开发体验，让应用更加健壮。

## 保持参数顺序、命名和用法一致 {id=preserve-parameter-order-naming-and-usage}

设计库时，请统一参数顺序、命名方式和函数重载的使用方式。例如，已有方法用 `offset` 和 `length` 指定范围，除非有充分的理由，新方法也应沿用这一约定，避免改用 `startIndex` 和 `endIndex`。

同一函数的各个重载应当对含义相同的输入表现出相同的行为。用户通常期望仅改变传入值的类型不会影响结果。例如，下面三次调用的输入含义相同，创建的实例也彼此相等。

```kotlin
BigDecimal(200)
BigDecimal(200L)
BigDecimal("200")
```

避免将 `startIndex`、`stopIndex` 和含义相近的 `beginIndex`、`endIndex` 混用。同样，指代集合中的值时，从 `element`、`item`、`entry`、`entity` 等名称中选定一个并始终沿用。

相关方法的命名应当有规律，让用户能从名称推测行为。例如，Kotlin 标准库提供了 `first` 和 `firstOrNull`、`single` 和 `singleOrNull` 这样成对的函数。用户可以看出，在找不到符合要求的元素时，带 `OrNull` 后缀的版本可能返回 `null`，另一个版本则可能抛出异常。

参数应按从一般到具体的顺序声明，把必需的输入放在前面，可选的输入放在后面。例如，[`CharSequence.findAnyOf`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/find-any-of.html) 的第一个参数是 `strings` 集合，接着是 `startIndex`，最后是 `ignoreCase` 标志。

假设一个管理员工档案的库提供了以下员工查询 API。

```kotlin
fun findStaffBySeniority(
    startIndex: Int, 
    minYearsServiceExclusive: Int
): List<Employee>

fun findStaffByAge(
    minAgeInclusive: Int, 
    startIndex: Int
): List<Employee>
```

这组 API 很容易用错。两个函数的参数都是 `Int`，但 `startIndex` 在两个函数中的位置不同，而且工龄下限不包含边界值，年龄下限却包含边界值。熟悉其中一个函数的用户，很容易误以为另一个函数也遵循同样的约定。

## 用面向对象的方式表示数据和状态 {id=use-object-oriented-design-for-data-and-state}

Kotlin 同时支持面向对象和函数式编程。请用类表示 API 中的数据和状态。如果数据和状态具有层次结构，可以考虑使用继承。

如果能通过参数传入所需的全部状态，优先使用顶层函数。如果用户经常需要链式调用这些函数，可以将它们写成扩展函数，以提高可读性。

## 选择合适的错误处理机制 {id=choose-the-appropriate-error-handling-mechanism}

Kotlin 提供了多种错误处理机制。API 可以抛出异常、返回 `null`、使用自定义结果类型，或使用内置的 [`Result`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-result/) 类型。请根据场景选择合适的方式，并在整个库中保持一致。

如果无法获取或计算出数据，可以使用可空返回类型，通过 `null` 表示数据缺失。其他情况下，可以抛出异常或返回 `Result`。

也可以为同一操作提供两个版本，一个抛出异常，另一个捕获异常并将其封装在结果类型中。用 `Catching` 后缀标明函数会在内部捕获异常。标准库中的 [`run`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/run.html) 和 [`runCatching`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/run-catching.html) 就遵循这一约定，协程库中通道的 [`receive`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-receive-channel/receive.html) 和 [`receiveCatching`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.channels/-receive-channel/receive-catching.html) 方法也是如此。

避免用异常控制正常的执行流程。设计 API 时，让用户能在尝试操作前检查条件，减少不必要的错误处理。这里可以采用[命令与查询分离](https://martinfowler.com/bliki/CommandQuerySeparation.html)模式。

## 遵守约定并保证质量 {id=maintain-conventions-and-quality}

一致性也体现在能否持续保证库的质量。

使用自动化静态分析工具（linter）检查代码是否符合 Kotlin 通用约定和项目自身的约定。

Kotlin 库还应配备一套单元测试和集成测试，覆盖每个 API 入口在文档中承诺的所有行为。测试应涵盖多种输入，尤其是已知的边界值和极端情况。对于未经测试的行为，应当假定其不可靠。

在开发过程中，用这套测试验证改动是否破坏了已有行为。将测试纳入标准化的构建和发布流程，每次发布都运行。还可以在构建流程中集成 [Kover](https://github.com/Kotlin/kotlinx-kover) 等工具来衡量测试覆盖率并生成报告。

## 下一步 {id=next-step}

下一节将介绍如何提高 API 的[可预测性](api-guidelines-predictability.md)。
