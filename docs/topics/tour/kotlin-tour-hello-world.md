[//]: # (title: 初级：Hello, world!)

<no-index/>


下面这个简单的程序会输出“Hello, world!”：

```kotlin
fun main() {
    println("Hello, world!")
    // Hello, world!
}
```
{kotlin-runnable="true" id="hello-world-kotlin"}

这段程序用到了以下 Kotlin 语法：

* 使用 `fun` 关键字声明函数。
* `main()` 函数是程序的入口。
* 函数体写在花括号 `{}` 中。
* [`println()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/println.html) 和 [`print()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/print.html) 函数都将传入的值写到标准输出。`println()` 还会在输出后换行。

函数是一组用来完成特定任务的指令。定义函数后，每次需要执行这项任务时，直接调用它即可，无需重复编写这些指令。后面的章节会详细介绍函数。在此之前，我们会在所有示例中使用 `main()` 函数。

## 变量

程序可以用变量存储数据。Kotlin 提供了两种声明变量的方式：

* 使用 `val` 声明只读变量。
* 使用 `var` 声明可变变量。

> 只读变量一旦赋值，就不能重新赋值。
>
{style="note"}

使用赋值运算符 `=` 为变量赋值。

例如：

```kotlin
fun main() { 
    val popcorn = 5    // 有5盒爆米花
    val hotdog = 7     // 有7个热狗
    var customers = 10 // 有10位顾客在排队
    
    // 部分顾客离开队列
    customers = 8
    println(customers)
    // 8
}
```
{kotlin-runnable="true" id="kotlin-tour-variables"}

> 你也可以在源文件中直接声明变量，把它们写在 `main()` 等函数和类的外面。这样的声明称为**顶层声明**。
>
{style="tip"}


> 建议优先使用 `val`，只在需要重新赋值时使用 `var`。这样可以降低意外更改变量值的风险。
>
{style="note"}

## 字符串模板

要将变量的值输出到标准输出，可以使用**字符串模板**。字符串是用双引号 `"` 括起来的字符序列。你可以在字符串中嵌入以美元符号 `$` 开头的模板表达式，读取变量或对象中的数据，并将其转换为文本。

要计算一段表达式并插入结果，请在美元符号 `$` 后加上花括号 `{}`，并将表达式写在括号内。

例如：

```kotlin
fun main() {
    val customers = 10
    println("There are $customers customers")
    // There are 10 customers
    
    println("There are ${customers + 1} customers")
    // There are 11 customers
}
```
{kotlin-runnable="true" id="kotlin-tour-string-templates"}

详情请参阅[字符串模板](strings.md#string-templates)。

注意，我们没有显式声明变量的类型。Kotlin 已经推断出它们的类型为 `Int`。[下一章](kotlin-tour-basic-types.md)将介绍 Kotlin 的各种基本类型以及如何声明这些类型的变量。

## 练习 {id=实践 completion-point="true"}

<deflist appearance="clear" collapsible="true">
<def title="使用字符串模板输出消息" id="hello-world-exercise-1">

补全下面的代码，让程序将 `"Mary is 20 years old"` 写到标准输出：

```kotlin
fun main() {
    val name = "Mary"
    val age = 20
    // 在这里写下你的代码
}
```
{validate="false" kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/HelloWorldTest.kt" id="kotlin-tour-hello-world-exercise"}

```kotlin
fun main() {
    val name = "Mary"
    val age = 20
    println("$name is $age years old")
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/HelloWorldTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-hello-world-solution"}

</def>
</deflist>

<seealso></seealso>

<list id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-basic-types.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
