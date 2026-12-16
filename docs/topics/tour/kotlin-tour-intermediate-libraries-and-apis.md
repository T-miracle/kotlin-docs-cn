[//]: # (title: 中级：库和 API)

<no-index/>


充分利用 Kotlin 已有的库和 API，可以减少重复开发，让你把更多时间花在自己的程序上。

库将可复用的代码打包分发，帮助你简化常见任务。库中可以用包和对象来组织相关的类、函数和工具。库通过 API（应用程序编程接口）向开发者提供可在代码中使用的函数、类和属性。

![Kotlin 库和 API](kotlin-library-diagram.svg){width=600}

下面来看看 Kotlin 提供了哪些选择。

## 标准库 {id=the-standard-library}

Kotlin 标准库提供了常用的类型、函数、集合和工具，帮助你写出简洁且富有表现力的代码。标准库中的许多声明，包括 [`kotlin` 包](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/)下的所有声明，都可以在任意 Kotlin 文件中直接使用，无需显式导入：

```kotlin
fun main() {
    val text = "emosewa si niltoK"
    
   // Use the reversed() function from the standard library
    val reversedText = text.reversed()

    // Use the print() function from the standard library
    print(reversedText)
    // Kotlin is awesome
}
```
{kotlin-runnable="true" id="kotlin-tour-libraries-stdlib"}

标准库的某些功能需要先导入才能使用。例如，要使用标准库的计时功能，需要导入 [`kotlin.time` 包](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.time/)中的相关声明。

在文件开头写上 `import` 关键字，再指定要导入的包及其内容：

```kotlin
import kotlin.time.*
```

星号 `*` 表示通配符导入，告诉 Kotlin 导入包中的所有可见声明。伴生对象不支持使用 `*` 导入所有成员，因此必须显式列出需要的成员。

例如：

```kotlin
import kotlin.time.Duration
import kotlin.time.Duration.Companion.hours
import kotlin.time.Duration.Companion.minutes

fun main() {
    val thirtyMinutes: Duration = 30.minutes
    val halfHour: Duration = 0.5.hours
    println(thirtyMinutes == halfHour)
    // true
}
```
{kotlin-runnable="true" id="kotlin-tour-libraries-time"}

这个示例依次执行以下操作：

* 导入 `Duration` 类，以及其伴生对象中的扩展属性 `hours` 和 `minutes`。
* 使用 `minutes` 属性将 `30` 转换为表示 30 分钟的 `Duration` 值。
* 使用 `hours` 属性将 `0.5` 转换为同样表示 30 分钟的 `Duration` 值。
* 检查两个时长是否相等，并输出结果。

### 编写代码前先查找现有实现 {id=search-before-you-build}

动手编写代码之前，先看看标准库是否已经提供所需的功能。标准库在以下领域提供了丰富的类、函数和属性：

* [集合](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/)
* [序列](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.sequences/)
* [字符串处理](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/)
* [时间管理](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.time/)

要了解标准库的其他功能，请浏览 [API 参考](https://kotlinlang.org/api/core/kotlin-stdlib/)。

## Kotlin 库 {id=kotlin-libraries}

标准库涵盖了许多常见的使用场景，但无法满足所有需求。Kotlin 团队和社区开发了众多库来补充标准库的功能。例如，[`kotlinx-datetime`](https://kotlinlang.org/api/kotlinx-datetime/) 可以帮助你在不同平台上处理日期和时间。

你可以在[搜索平台](https://klibs.io/)上查找实用的库。使用这些库通常还需要添加依赖项或插件。每个库的 GitHub 仓库中都有将它引入 Kotlin 项目的说明。

将库添加到项目后，就可以导入其中的包了。下面的示例演示如何导入 `kotlinx-datetime` 库中的包，获取纽约的当前时间：

```kotlin
import kotlinx.datetime.*

fun main() {
    val now = Clock.System.now() // Get current instant
    println("Current instant: $now")

    val zone = TimeZone.of("America/New_York")
    val localDateTime = now.toLocalDateTime(zone)
    println("Local date-time in NY: $localDateTime")
}
```
{kotlin-runnable="true" id="kotlin-tour-libraries-datetime"}

这个示例依次执行以下操作：

* 导入 `kotlinx.datetime` 包中的声明。
* 调用 `Clock.System.now()` 函数获取表示当前时刻的 `Instant` 实例，将其赋给变量 `now`。
* 输出当前时刻。
* 使用 `TimeZone.of()` 函数查找纽约所在的时区，将结果赋给变量 `zone`。
* 在表示当前时刻的实例上调用 `.toLocalDateTime()` 函数，传入纽约所在的时区。
* 将结果赋给变量 `localDateTime`。
* 输出转换到纽约时区后的当地时间。

> 要详细了解本例用到的函数和类，请参阅 [API 参考](https://kotlinlang.org/api/kotlinx-datetime/kotlinx-datetime/kotlinx.datetime/)。
>
{style="tip"}

## 选择启用 API {id=opt-in-to-apis}

库作者可以将某些 API 标记为需要显式选择启用（opt-in）后才能使用。这些 API 通常还在开发中，未来可能发生变化。如果没有选择启用，你会看到类似下面的警告或错误：

```text
This declaration needs opt-in. Its usage should be marked with '@...' or '@OptIn(...)'
```

要选择启用某个 API，请写上 `@OptIn`，然后在圆括号内写出该 API 的标记注解类名，后跟双冒号 `::` 和 `class`。

例如，从 [API 参考](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/to-u-int-array.html)中可以看到，标准库的 `uintArrayOf()` 函数带有 `@ExperimentalUnsignedTypes` 标记：

```kotlin
@ExperimentalUnsignedTypes
inline fun uintArrayOf(vararg elements: UInt): UIntArray
```

在代码中，选择启用的写法如下：

```kotlin
@OptIn(ExperimentalUnsignedTypes::class)
```

下面的示例显式选择启用 `uintArrayOf()` 函数，用它创建一个无符号整数数组，然后修改其中一个元素：

```kotlin
@OptIn(ExperimentalUnsignedTypes::class)
fun main() {
    // Create an unsigned integer array
    val unsignedArray: UIntArray = uintArrayOf(1u, 2u, 3u, 4u, 5u)

    // Modify an element
    unsignedArray[2] = 42u
    println("Updated array: ${unsignedArray.joinToString()}")
    // Updated array: 1, 2, 42, 4, 5
}
```
{kotlin-runnable="true" id="kotlin-tour-libraries-apis"}

这是最简单的启用方式。要了解其他方式，请参阅[选择启用要求](opt-in-requirements.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="计算复利" id="libraries-exercise-1">

你正在开发一款金融应用，帮助用户计算投资的未来价值。按复利计算本息总额的公式如下：

<math>A = P \times (1 + \displaystyle\frac{r}{n})^{nt}</math>

其中：

* `A` 是计息后的本息总额（本金加利息）。
* `P` 是本金（初始投资金额）。
* `r` 是以小数表示的年利率。
* `n` 是每年的计息次数。
* `t` 是投资年限。

请按以下要求修改代码：

1. 从 [`kotlin.math` 包](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.math/)导入所需的函数。
2. 补全 `calculateCompoundInterest()` 函数体，计算按复利计息后的本息总额。

```kotlin
// Write your code here

fun calculateCompoundInterest(P: Double, r: Double, n: Int, t: Int): Double {
    // Write your code here
}

fun main() {
    val principal = 1000.0
    val rate = 0.05
    val timesCompounded = 4
    val years = 5
    val amount = calculateCompoundInterest(principal, rate, timesCompounded, years)
    println("The accumulated amount is: $amount")
    // The accumulated amount is: 1282.0372317085844
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/CalculateCompoundInterestTest.kt" validate="false" id="kotlin-tour-libraries-exercise-1"}

```kotlin
import kotlin.math.*

fun calculateCompoundInterest(P: Double, r: Double, n: Int, t: Int): Double {
    return P * (1 + r / n).pow(n * t)
}

fun main() {
    val principal = 1000.0
    val rate = 0.05
    val timesCompounded = 4
    val years = 5
    val amount = calculateCompoundInterest(principal, rate, timesCompounded, years)
    println("The accumulated amount is: $amount")
    // The accumulated amount is: 1282.0372317085844
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/CalculateCompoundInterestTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-libraries-solution-1"}

</def>
<def title="测量数据处理耗时" id="libraries-exercise-2">

你想测量程序执行多项数据处理任务所需的时间。请修改代码，添加正确的导入语句并使用 [`kotlin.time`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.time/) 包中的相应函数：

```kotlin
// Write your code here

fun main() {
    val timeTaken = /* Write your code here */ {
        // Simulate some data processing
        val data = List(1000) { it * 2 }
        val filteredData = data.filter { it % 3 == 0 }

        // Simulate processing the filtered data
        val processedData = filteredData.map { it / 2 }
        println("Processed data")
    }

    println("Time taken: $timeTaken") // e.g. 16 ms
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/MeasureTimeTest.kt" validate="false" id="kotlin-tour-libraries-exercise-2"}

```kotlin
import kotlin.time.measureTime

fun main() {
    val timeTaken = measureTime {
        // Simulate some data processing
        val data = List(1000) { it * 2 }
        val filteredData = data.filter { it % 3 == 0 }

        // Simulate processing the filtered data
        val processedData = filteredData.map { it / 2 }
        println("Processed data")
    }

    println("Time taken: $timeTaken") // e.g. 16 ms
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/MeasureTimeTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-libraries-solution-2"}

</def>
<def title="选择启用实验性 API" id="libraries-exercise-3">

Kotlin 新版本的标准库中有一项新功能，你想试用它，但必须先显式选择启用。这项功能带有 [`@ExperimentalStdlibApi`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-experimental-stdlib-api/) 标记。你应该在代码中如何声明选择启用？

```kotlin
@OptIn(ExperimentalStdlibApi::class)
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-libraries-solution-3"}

</def>
</deflist>

## 下一步 {id=what-s-next}

恭喜你完成了中级之旅！欢迎[分享你的学习体验](https://surveys.hotjar.com/bf4ce865-99ce-4fc1-b107-e9b16bc31592)。

接下来，可以通过以下教程探索 Kotlin 的常见应用场景：

<deflist>
    <def title="Kotlin 后端开发" id="kotlin-tour-whats-next">
        <p>使用 Spring Boot 和 Kotlin 创建后端应用。</p>
        <p><a href="jvm-create-project-with-spring-boot.md" id="kotlin-tour-backend-tutorial">开始</a></p>
    </def>
    <def title="Kotlin 多平台">
        <p>从头创建跨平台应用，共享业务逻辑和用户界面。</p>
        <p><a href="https://kotlinlang.org/docs/multiplatform/compose-multiplatform-new-project.html" id="kotlin-tour-cmp-tutorial">开始</a></p>
    </def>
</deflist>

<seealso></seealso>

<list id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-null-safety.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
</list>
