[//]: # (title: 中级：带接收者的 Lambda 表达式)

<no-index/>


本章介绍如何在 Lambda 表达式中使用接收者，以及如何借助这种写法创建领域特定语言（DSL）。

## 带接收者的 Lambda 表达式 {id=lambda-expressions-with-receiver}

你在初级之旅中已经学习了 [Lambda 表达式](kotlin-tour-functions.md#lambda-expressions)。Lambda 表达式也可以带有接收者。这样，在表达式中就能直接访问接收者的成员函数和属性，无需反复写出接收者，让代码更简洁、更易维护。

> 带接收者的 Lambda 表达式也称为带接收者的函数字面量（function literals with receiver）。
>
{style="tip"}

声明带接收者的函数类型时，先写出接收者类型和点号 `.`，再按通常的方式写出参数类型和返回类型。例如：

```kotlin
MutableList<Int>.() -> Unit
```

该函数类型包含：

* 接收者类型为 `MutableList<Int>`。
* 空圆括号 `()` 表示没有其他参数。
* 返回类型为 `Unit`。

请看下面这个在画布上绘制图形的示例：

```kotlin
class Canvas {
    fun drawCircle() = println("🟠 Drawing a circle")
    fun drawSquare() = println("🟥 Drawing a square")
}

// 带接收者的 Lambda 表达式定义
fun render(block: Canvas.() -> Unit): Canvas {
    val canvas = Canvas()
    // 使用带接收者的 Lambda 表达式
    canvas.block()
    return canvas
}

fun main() {
    render {
        drawCircle()
        // 🟠 Drawing a circle
        drawSquare()
        // 🟥 Drawing a square
    }
}
```
{kotlin-runnable="true" id="kotlin-intermediate-tour-lambda-expression-with-receiver"}

在这个示例中：

* `Canvas` 类有两个函数，用于模拟绘制圆形或方形。
* `render()` 函数接收一个 `block` 参数，并返回一个 `Canvas` 类的实例。
* `block` 的类型是带接收者的函数类型，接收者类型为 `Canvas`。
* `render()` 创建一个 `Canvas` 实例，然后以该实例为接收者调用 `block()`。
* `main()` 函数调用 `render()` 函数，并传入一个 Lambda 表达式作为 `block` 参数。
* 在传入 `render()` 的 Lambda 表达式内部，程序直接调用了 `Canvas` 实例的 `drawCircle()` 和 `drawSquare()` 函数。

因此，调用 `drawCircle()` 和 `drawSquare()` 时，就像在 `Canvas` 类内部调用它们一样，无需写出接收者。

带接收者的 Lambda 表达式在创建领域特定语言（DSL）时非常有用。
由于可以直接访问接收者的成员函数和属性而无需显式引用接收者，代码变得更加简洁。

以配置菜单项为例，先定义 `MenuItem` 和 `Menu` 两个类。`Menu` 类中有一个用于添加菜单项的 `item()` 函数，以及一个存放所有菜单项的列表 `items`：

```kotlin
class MenuItem(val name: String)

class Menu(val name: String) {
    val items = mutableListOf<MenuItem>()

    fun item(name: String) {
        items.add(MenuItem(name))
    }
}
```

接着定义 `menu()` 函数，作为构建菜单的入口。它的 `init` 参数接收一个带接收者的 Lambda 表达式：

```kotlin
fun menu(name: String, init: Menu.() -> Unit): Menu {
    // 创建 Menu 类的实例
    val menu = Menu(name)
    // 在该类实例上调用带接收者的 Lambda 表达式 init()
    menu.init()
    return menu
}
```

现在，你可以使用这个 DSL 来配置菜单，并创建一个 `printMenu()` 函数，将菜单结构打印到控制台：

```kotlin
class MenuItem(val name: String)

class Menu(val name: String) {
    val items = mutableListOf<MenuItem>()

    fun item(name: String) {
        items.add(MenuItem(name))
    }
}

fun menu(name: String, init: Menu.() -> Unit): Menu {
    val menu = Menu(name)
    menu.init()
    return menu
}

//sampleStart
fun printMenu(menu: Menu) {
    println("Menu: ${menu.name}")
    menu.items.forEach { println("  Item: ${it.name}") }
}

// 使用 DSL
fun main() {
    // 创建菜单
    val mainMenu = menu("Main Menu") {
        // 将项目添加到菜单
        item("Home")
        item("Settings")
        item("Exit")
    }

    // 打印菜单
    printMenu(mainMenu)
    // Menu: Main Menu
    //   Item: Home
    //   Item: Settings
    //   Item: Exit
}
//sampleEnd
```
{kotlin-runnable="true" id="kotlin-intermediate-tour-lambda-expression-with-receiver-dsl"}

有了带接收者的 Lambda 表达式，构建菜单就只需几行代码。这种写法既适合创建和初始化对象，也适合配置对象。设计 API、界面框架和配置构建器的 DSL 时，经常会用到它，让使用者可以专注于要表达的结构和逻辑。

Kotlin 标准库中的 [`buildList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-list.html) 和 [`buildString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/build-string.html) 函数也采用了这种设计。

> 使用带接收者的 Lambda 表达式可以实现**类型安全构建器**（type-safe builders），让编译器在编译时就发现 DSL 中的类型错误。
> 想了解更多，请参阅 [类型安全构建器](type-safe-builders.md)。
>
{style="tip"}

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="使用带接收者的 Lambda 表达式处理数据" id="lambda-receivers-exercise-1">

你有一个 `fetchData()` 函数，它接受一个带接收者的 Lambda 表达式。
请更新 Lambda 表达式，使用 `append()` 函数，使代码输出为：`Data received - Processed`。

```kotlin
fun fetchData(callback: StringBuilder.() -> Unit) {
    val builder = StringBuilder("Data received")
    builder.callback()
}

fun main() {
    fetchData {
        // 在此处编写你的代码
        // Data received - Processed
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/FetchDataTest.kt" validate="false" id="kotlin-tour-lambda-receivers-exercise-1"}

```kotlin
fun fetchData(callback: StringBuilder.() -> Unit) {
    val builder = StringBuilder("Data received")
    builder.callback()
}

fun main() {
    fetchData {
        append(" - Processed")
        println(this.toString())
        // Data received - Processed
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/FetchDataTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-lambda-receivers-solution-1"}

</def>
<def title="处理双击事件" id="lambda-receivers-exercise-2">

你有一个 `Button` 类，以及 `ButtonEvent` 和 `Position` 数据类。
请调用 `Button` 类的 `onEvent()` 成员函数，在检测到双击事件时输出 `"Double click!"`。

```kotlin
class Button {
    fun onEvent(action: ButtonEvent.() -> Unit) {
        // 模拟双击事件（不是右键点击）
        val event = ButtonEvent(isRightClick = false, amount = 2, position = Position(100, 200))
        event.action() // 触发事件回调
    }
}

data class ButtonEvent(
    val isRightClick: Boolean,
    val amount: Int,
    val position: Position
)

data class Position(
    val x: Int,
    val y: Int
)

fun main() {
    val button = Button()

    button.onEvent {
        // 在这里写下你的代码
        // Double click!
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/ButtonEventTest.kt" validate="false" id="kotlin-tour-lambda-receivers-exercise-2"}

```kotlin
class Button {
    fun onEvent(action: ButtonEvent.() -> Unit) {
        // 模拟双击事件（不是右键点击）
        val event = ButtonEvent(isRightClick = false, amount = 2, position = Position(100, 200))
        event.action() // 触发事件回调
    }
}

data class ButtonEvent(
    val isRightClick: Boolean,
    val amount: Int,
    val position: Position
)

data class Position(
    val x: Int,
    val y: Int
)

fun main() {
    val button = Button()
    
    button.onEvent {
        if (!isRightClick && amount == 2) {
            println("Double click!")
            // Double click!
        }
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/ButtonEventTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-lambda-receivers-solution-2"}

</def>
<def title="生成元素值逐个加一的新列表" id="lambda-receivers-exercise-3">

根据给出的函数框架，为 `List<Int>` 定义扩展函数 `incremented`，返回一个新列表，其中每个元素都比原列表对应的元素大 1。

```kotlin
fun List<Int>.incremented(): List<Int> {
    val originalList = this
    return buildList {
        // 在这里编写你的代码
    }
}

fun main() {
    val originalList = listOf(1, 2, 3)
    val newList = originalList.incremented()
    println(newList)
    // [2, 3, 4]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/IncrementedTest.kt" validate="false" id="kotlin-tour-lambda-receivers-exercise-3"}

```kotlin
fun List<Int>.incremented(): List<Int> {
    val originalList = this
    return buildList {
        for (n in originalList) add(n + 1)
    }
}

fun main() {
    val originalList = listOf(1, 2, 3)
    val newList = originalList.incremented()
    println(newList)
    // [2, 3, 4]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/IncrementedTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-lambda-receivers-solution-3"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-scope-functions.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-classes-interfaces.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
