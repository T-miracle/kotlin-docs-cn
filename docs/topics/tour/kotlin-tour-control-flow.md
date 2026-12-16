[//]: # (title: 初级：控制流)

<no-index/>


和其他编程语言一样，Kotlin 可以根据条件的真假决定执行哪些代码，也可以通过循环重复执行某段代码。

## 条件表达式 {id=conditional-expressions}

在 Kotlin 中，可以使用 `if` 和 `when` 进行条件判断。

> 如果 `if` 和 `when` 都适用，建议优先使用 `when`，原因如下：
>
> * 使代码更易读。
> * 更容易添加另一个分支。
> * 减少代码中的错误。
>
{style="note"}

### `if` {id=if}

使用 `if` 时，将条件表达式写在圆括号 `()` 中，将条件为真时要执行的操作写在花括号 `{}` 中：

```kotlin
fun main() {
//sampleStart
    val d: Int
    val check = true

    if (check) {
        d = 1
    } else {
        d = 2
    }

    println(d)
    // 1
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-if"}

Kotlin 没有三元运算符 `condition ? then : else`。你可以直接将 `if` 用作表达式。如果分支中只有一个表达式，就可以省略花括号 `{}`：

```kotlin
fun main() { 
//sampleStart
    val a = 1
    val b = 2

    println(if (a > b) a else b) // 返回值：2
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-if-expression"}

### `when` {id=when}

在有多个分支的条件表达式中使用 `when`。

使用 `when` 的步骤：

* 将要检查的值放在圆括号 `()` 中。
* 将分支放在花括号 `{}` 内。
* 在每个分支中用 `->` 分隔条件和条件成立时要执行的操作。

`when` 可以用作语句或表达式。用作**语句**时，它执行相应的操作，无需返回结果。

以下是将 `when` 用作语句的示例：

```kotlin
fun main() {
//sampleStart
    val obj = "Hello"

    when (obj) {
        // 检查 obj 是否等于 "1"
        "1" -> println("One")
        // 检查 obj 是否等于 "Hello"
        "Hello" -> println("Greeting")
        // 默认分支
        else -> println("Unknown")     
    }
    // Greeting
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-when-statement"}

> 请注意，所有分支条件都是按顺序检查的，直到其中一个条件被满足。
> 因此，只会执行第一个符合条件的分支。
>
{style="note"}

**表达式**会返回一个值，后续代码可以使用这个值。

下面的示例将 `when` 用作表达式，把结果赋给变量，再用 `println()` 函数输出这个变量的值：

```kotlin
fun main() {
//sampleStart    
    val obj = "Hello"    
    
    val result = when (obj) {
        // 如果 obj 等于 "1"，则将 result 设置为 "One"
        "1" -> "One"
        // 如果 obj 等于 "Hello"，则将 result 设置为 "Greeting"
        "Hello" -> "Greeting"
        // 如果没有满足前面的条件，将 result 设置为 "Unknown"
        else -> "Unknown"
    }
    println(result)
    // Greeting
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-when-expression"}

上面的 `when` 示例都有一个主体，即 `obj`。你也可以省略主体。

这个示例使用**不带主体**的 `when` 表达式依次检查多个布尔表达式：

```kotlin
fun main() {
    val trafficLightState = "Red" // 这可以是 "Green"、"Yellow" 或 "Red"

    val trafficAction = when {
        trafficLightState == "Green" -> "Go"
        trafficLightState == "Yellow" -> "Slow down"
        trafficLightState == "Red" -> "Stop"
        else -> "Malfunction"
    }

    println(trafficAction)
    // Stop
}
```
{kotlin-runnable="true" id="kotlin-tour-when-expression-boolean"}

也可以将 `trafficLightState` 作为主体，写出等价的代码：

```kotlin
fun main() {
    val trafficLightState = "Red" // 这可以是 "Green"、"Yellow" 或 "Red"

    val trafficAction = when (trafficLightState) {
        "Green" -> "Go"
        "Yellow" -> "Slow down"
        "Red" -> "Stop"
        else -> "Malfunction"
    }

    println(trafficAction)  
    // Stop
}
```
{kotlin-runnable="true" id="kotlin-tour-when-expression-boolean-subject"}

指定主体通常可以提高代码的可读性和可维护性，还能帮助 Kotlin 检查 `when` 表达式是否穷尽了所有情况。如果 `when` 表达式没有主体，就必须提供 `else` 分支。

## 条件表达式练习 {id=practice-conditional-expressions}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="比较两个骰子的点数" id="conditional-expressions-exercise-1">

创建一个简单的游戏，如果投掷两个骰子结果相同，你就赢了。
使用 `if` 判断两个骰子的点数是否相同。相同时打印 `You win :)`，否则打印 `You lose :(`。

> 本练习通过导入声明引入 `Random`，以便调用 `Random.nextInt()` 函数生成随机的 `Int` 值。
> 关于导入包的更多信息，请参见 [包和导入](packages.md)。
>
{style="tip"}

<deflist collapsible="true">
    <def title="提示">
        使用 <a href="operator-overloading.md#equality-and-inequality-operators">相等运算符</a>（<code>==</code>）来比较骰子结果。
    </def>
</deflist>

```kotlin
import kotlin.random.Random

fun main() {
    val firstResult = Random.nextInt(6)
    val secondResult = Random.nextInt(6)
    // 在这里写下你的代码
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowConditionalExercise1Test.kt" validate="false" id="kotlin-tour-control-flow-conditional-exercise-1"}

```kotlin
import kotlin.random.Random

fun main() {
    val firstResult = Random.nextInt(6)
    val secondResult = Random.nextInt(6)
    if (firstResult == secondResult)
        println("You win :)")
    else
        println("You lose :(")
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowConditionalExercise1Test.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-control-flow-conditional-solution-1"}

</def>
<def title="输出游戏手柄按钮对应的操作" id="conditional-expressions-exercise-2">

用 `when` 表达式修改下面的程序，让它根据游戏手柄的按钮打印表中对应的操作。`button` 的初始值为 `"A"`，你可以修改它来测试其他按钮。

| **按钮** | **操作**                |
|--------|-------------------------|
| A      | Yes                     |
| B      | No                      |
| X      | Menu                    |
| Y      | Nothing                 |
| 其他   | There is no such button |

```kotlin
var button = "A"

fun main() {
    println(
        // 在这里写下你的代码
    )
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowConditionalExercise2Test.kt" validate="false" id="kotlin-tour-control-flow-conditional-exercise-2"}

```kotlin
var button = "A"

fun main() {
    println(
        when (button) {
            "A" -> "Yes"
            "B" -> "No"
            "X" -> "Menu"
            "Y" -> "Nothing"
            else -> "There is no such button"
        }
    )
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowConditionalExercise2Test.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-control-flow-conditional-solution-2"}

</def>
</deflist>

## 区间 {id=ranges}

循环常用来遍历区间。先来看看如何构造区间。

在 Kotlin 中，最常用的区间运算符是 `..`。例如，遍历 `1..4` 会依次得到 `1, 2, 3, 4`。

要创建不包含结束值的区间，请使用 `..<` 运算符。例如，遍历 `1..<4` 会得到 `1, 2, 3`。

使用 [`downTo`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.ranges/down-to.html) 可以按降序遍历。例如，遍历 `4 downTo 1` 会得到 `4, 3, 2, 1`。

要使用不同于 1 的步长，请用 [`step`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.ranges/step.html) 指定步长。例如，遍历 `1..5 step 2` 会得到 `1, 3, 5`。

你也可以对 `Char` 类型的区间做相同的操作：

* `'a'..'d'` 等价于 `'a', 'b', 'c', 'd'`
* `'z' downTo 's' step 2` 等价于 `'z', 'x', 'v', 't'`

## 循环 {id=loops}

编程时最常用的两种循环是 `for` 和 `while`。`for` 用于逐个遍历一系列值，`while` 则在指定条件成立时重复执行操作。

### `for` {id=for}

现在，你可以用 `for` 循环遍历从 1 到 5 的整数，并依次输出它们。

将循环变量和区间写在圆括号 `()` 中，中间用 `in` 关键字分隔。将每次循环要执行的操作写在花括号 `{}` 中：

```kotlin
fun main() {
//sampleStart
    for (number in 1..5) { 
        // number 是迭代器，1..5 是区间
        print(number)
    }
    // 12345
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-for-loop"}

你也可以用循环遍历集合：

```kotlin
fun main() { 
//sampleStart
    val cakes = listOf("胡萝卜", "芝士", "巧克力")

    for (cake in cakes) {
        println("好吃，这是一个 $cake 蛋糕！")
    }
    // 好吃，这是 胡萝卜 蛋糕！
    // 好吃，这是 芝士 蛋糕！
    // 好吃，这是 巧克力 蛋糕！
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-for-collection-loop"}

### `while` {id=while}

`while` 可以有两种使用方式：

* `while` 先检查条件，条件为真时执行代码块。
* `do-while` 先执行代码块，再检查条件，因此代码块至少执行一次。

在第一种用法中（`while`）：

* 在圆括号 `()` 内声明你的 `while` 循环的条件表达式，以决定循环是否继续。
* 在花括号 `{}` 内添加你要执行的操作。

> 下面的示例使用[自增运算符](operator-overloading.md#increments-and-decrements) `++` 将变量 `cakesEaten` 的值加一。
>
{style="tip"}

```kotlin
fun main() {
//sampleStart
    var cakesEaten = 0
    while (cakesEaten < 3) {
        println("吃一块蛋糕")
        cakesEaten++
    }
    // 吃一块蛋糕
    // 吃一块蛋糕
    // 吃一块蛋糕
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-while-loop"}

在第二种用法中（`do-while`）：

* 在 `do` 关键字后的花括号 `{}` 中写出要执行的操作。
* 接着在 `while` 关键字后的圆括号 `()` 中写出判断是否继续循环的条件。

```kotlin
fun main() {
//sampleStart
    var cakesEaten = 0
    var cakesBaked = 0
    while (cakesEaten < 3) {
        println("吃一块蛋糕")
        cakesEaten++
    }
    do {
        println("烤一块蛋糕")
        cakesBaked++
    } while (cakesBaked < cakesEaten)
    // 吃一块蛋糕
    // 吃一块蛋糕
    // 吃一块蛋糕
    // 烤一块蛋糕
    // 烤一块蛋糕
    // 烤一块蛋糕
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-while-do-loop"}

有关条件表达式和循环的更多信息和示例，请参见 [条件和循环](control-flow.md)。

掌握了 Kotlin 控制流的基础知识后，接下来学习如何编写自己的[函数](kotlin-tour-functions.md)。

## 循环练习 {id=practice-loops completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="使用 while 和 do-while 循环统计披萨片数" id="loops-exercise-1">

你有一个程序在累加披萨片数，直到达到一整份披萨的 8 片。请用两种方式重构这个程序：

* 使用 `while` 循环。
* 使用 `do-while` 循环。

```kotlin
fun main() {
    var pizzaSlices = 0
    // 在这里开始重构
    pizzaSlices++
    println("There's only $pizzaSlices slice/s of pizza :(")
    pizzaSlices++
    println("There's only $pizzaSlices slice/s of pizza :(")
    pizzaSlices++
    println("There's only $pizzaSlices slice/s of pizza :(")
    pizzaSlices++
    println("There's only $pizzaSlices slice/s of pizza :(")
    pizzaSlices++
    println("There's only $pizzaSlices slice/s of pizza :(")
    pizzaSlices++
    println("There's only $pizzaSlices slice/s of pizza :(")
    pizzaSlices++
    println("There's only $pizzaSlices slice/s of pizza :(")
    pizzaSlices++
    // 在这里结束重构
    println("There are $pizzaSlices slices of pizza. Hooray! We have a whole pizza! :D")
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowLoopsExercise1Test.kt" validate="false" id="kotlin-tour-control-flow-loops-exercise-1"}

```kotlin
fun main() {
    var pizzaSlices = 0
    while ( pizzaSlices < 7 ) {
        pizzaSlices++
        println("There's only $pizzaSlices slice/s of pizza :(")
    }
    pizzaSlices++
    println("There are $pizzaSlices slices of pizza. Hooray! We have a whole pizza! :D")
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowLoopsExercise1Test.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 1" id="kotlin-tour-control-flow-loops-exercise-1-solution-1"}

```kotlin
fun main() {
    var pizzaSlices = 0
    pizzaSlices++
    do {
        println("There's only $pizzaSlices slice/s of pizza :(")
        pizzaSlices++
    } while ( pizzaSlices < 8 )
    println("There are $pizzaSlices slices of pizza. Hooray! We have a whole pizza! :D")
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowLoopsExercise1Test.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 2" id="kotlin-tour-control-flow-loops-exercise-1-solution-2"}

</def>
<def title="玩 Fizz buzz 游戏" id="loops-exercise-2">

编写一个程序来模拟 [Fizz buzz](https://en.wikipedia.org/wiki/Fizz_buzz) 游戏。
你的任务是从 1 到 100 打印数字，任何能被 3 整除的数字用“fizz”替换，任何能被 5 整除的数字用“buzz”替换。
任何能被 3 和 5 同时整除的数字必须用“fizzbuzz”替换。

<deflist collapsible="true">
    <def title="提示 1">
        使用 <code>for</code> 循环来计数，使用 <code>when</code> 表达式来决定每一步要打印什么。
    </def>
</deflist>

<deflist collapsible="true">
    <def title="提示 2">
        使用求余运算符（<code>%</code>）计算两个数相除的余数，再用<a href="operator-overloading.md#equality-and-inequality-operators">相等运算符</a>（<code>==</code>）检查余数是否为零。
    </def>
</deflist>

```kotlin
fun main() {
    // 在这里写下你的代码
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowLoopsExercise2Test.kt" validate="false" id="kotlin-tour-control-flow-loops-exercise-2"}

```kotlin
fun main() {
    for (number in 1..100) {
        println(
            when {
                number % 15 == 0 -> "fizzbuzz"
                number % 3 == 0 -> "fizz"
                number % 5 == 0 -> "buzz"
                else -> "$number"
            }
        )
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowLoopsExercise2Test.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-control-flow-loops-solution-2"}

</def>
<def title="输出以指定字母开头的单词" id="loops-exercise-3">

你有一个单词列表。使用 `for` 和 `if` 只打印以字母 `l` 开头的单词。

<deflist collapsible="true">
    <def title="提示">
        对于 `String` 类型，使用 <a href="https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/starts-with.html"> <code>.startsWith()</code> </a> 函数。
    </def>
</deflist>

```kotlin
fun main() {
    val words = listOf("dinosaur", "limousine", "magazine", "language")
    // 在这里写下你的代码
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowLoopsExercise3Test.kt" validate="false" id="kotlin-tour-control-flow-loops-exercise-3"}

```kotlin
fun main() {
    val words = listOf("dinosaur", "limousine", "magazine", "language")
    for (w in words) {
        if (w.startsWith("l"))
            println(w)
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/ControlFlowLoopsExercise3Test.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-control-flow-loops-solution-3"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-collections.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-functions.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
