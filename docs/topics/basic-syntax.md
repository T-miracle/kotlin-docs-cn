[//]: # (title: 基本语法概览)

本页通过示例介绍 Kotlin 的基本语法。每节末尾的链接会带你进一步了解相应主题。

你也可以通过 JetBrains Academy 的免费 [Kotlin 核心课程](https://hyperskill.org/tracks?category=4&utm_source=jbkotlin_hs&utm_medium=referral&utm_campaign=kotlinlang-docs&utm_content=button_1&utm_term=22.03.23)系统学习 Kotlin 基础知识。

## 包定义和导入

如果要指定源文件所属的包，请在文件顶部写出包声明。

```kotlin
package my.demo

import kotlin.text.*

// ...
```

Kotlin 不要求目录结构与包名一致。源文件可以放在文件系统中的其他位置。

详见[包和导入](packages.md)。

## 程序入口点 {id=program-entry-point}

Kotlin 应用从 `main` 函数开始执行。

```kotlin
fun main() {
    println("Hello world!")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-hello-world"}

`main` 还有一种写法，使用 `Array<String>` 接收程序的命令行参数。

```kotlin
fun main(args: Array<String>) {
    println(args.contentToString())
}
```
{kotlin-runnable="true"}

## 打印到标准输出

`print` 将传入的值写入标准输出。

```kotlin
fun main() {
//sampleStart
    print("Hello ")
    print("world!")
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-print"}

`println` 在输出后换行，下一次输出会从新的一行开始。

```kotlin
fun main() {
//sampleStart
    println("Hello world!")
    println(42)
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-println"}

## 从标准输入读取 {id=read-from-the-standard-input}

`readln()` 从标准输入读取一整行，返回不含行尾换行符的字符串。

可以配合使用 `println()`、`readln()` 和 `print()`，先显示输入提示，再读取并显示用户输入的消息。

```kotlin
// 打印请求输入的消息
println("Enter any word: ")

// 读取并存储用户输入。例如：Happiness
val yourWord = readln()

// 打印包含输入的消息
print("You entered the word: ")
print(yourWord)
// You entered the word: Happiness
```

详见[读取标准输入](read-standard-input.md)。

## 函数 {id=function}

下面的函数接收两个 `Int` 参数，返回一个 `Int` 值。

```kotlin
//sampleStart
fun sum(a: Int, b: Int): Int {
    return a + b
}
//sampleEnd

fun main() {
    print("sum of 3 and 5 is ")
    println(sum(3, 5))
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-return-int"}

可以用单个表达式作为函数体，让编译器推断返回类型。

```kotlin
//sampleStart
fun sum(a: Int, b: Int) = a + b
//sampleEnd

fun main() {
    println("sum of 19 and 23 is ${sum(19, 23)}")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-function-expression"}

如果函数只执行操作，无需返回有用的结果，可以使用 `Unit` 作为返回类型。

```kotlin
//sampleStart
fun printSum(a: Int, b: Int): Unit {
    println("sum of $a and $b is ${a + b}")
}
//sampleEnd

fun main() {
    printSum(-1, 8)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-return-unit"}

对于这样的块体函数，可以省略返回类型 `Unit`。

```kotlin
//sampleStart
fun printSum(a: Int, b: Int) {
    println("sum of $a and $b is ${a + b}")
}
//sampleEnd

fun main() {
    printSum(-1, 8)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-function-omit-unit"}

详见[函数](functions.md)。

## 变量 {id=variables}

声明变量时，在变量名前写上关键字 `val` 或 `var`。

使用 `val` 声明只读局部变量。它只能赋值一次，初始化后不能重新赋值。这一限制针对变量本身，变量引用的对象仍可能是可变的。

```kotlin
fun main() {
//sampleStart
    // 声明变量 x 并初始化为 5
    val x: Int = 5
    // 5
//sampleEnd
    println(x)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-val"}

使用 `var` 声明可变变量。初始化后，可以给它重新赋值。

```kotlin
fun main() {
//sampleStart
    // 声明变量 x 并用值 5 对其进行初始化
    var x: Int = 5
    // 将新值 6 重新分配给变量 x
    x += 1
    // 6
//sampleEnd
    println(x)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-var"}

如果编译器能根据初始值推断变量类型，就可以省略变量名后的类型声明。

```kotlin
fun main() {
//sampleStart
    // 声明变量 x 并赋值为 5，`Int` 类型被推断出来
    val x = 5
    // 5
//sampleEnd
    println(x)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-inference"}

变量必须先初始化才能读取。你可以在声明时直接初始化，也可以先指定类型，稍后再赋值。

```kotlin
fun main() {
//sampleStart
    // 在声明时初始化变量 x；不需要指定类型
    val x = 5
    // 声明变量 c 但未初始化；需要指定类型
    val c: Int
    // 在声明后初始化变量 c
    c = 3
    // 5
    // 3
//sampleEnd
    println(x)
    println(c)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-initialize"}

还可以在文件顶层用 `val` 或 `var` 声明属性。

```kotlin
//sampleStart
val PI = 3.14
var x = 0

fun incrementX() {
    x += 1
}
// x = 0; PI = 3.14
// incrementX()
// x = 1; PI = 3.14
//sampleEnd

fun main() {
    println("x = $x; PI = $PI")
    incrementX()
    println("incrementX()")
    println("x = $x; PI = $PI")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-variable-top-level"}

有关如何声明属性，请参阅[属性](properties.md)。

## 创建类和实例

使用 `class` 关键字声明类。

```kotlin
class Shape
```

可以在主构造函数中声明属性，也可以在类体中声明属性。

```kotlin
class Rectangle(val height: Double, val length: Double) {
    val perimeter = (height + length) * 2 
}
```

在类名后的圆括号中声明主构造函数的参数。创建实例时，像调用函数一样传入相应的实参。

```kotlin
class Rectangle(val height: Double, val length: Double) {
    val perimeter = (height + length) * 2 
}
fun main() {
    val rectangle = Rectangle(5.0, 2.0)
    println("The perimeter is ${rectangle.perimeter}")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-class-constructor"}

在类名或主构造函数后加上冒号（`:`）即可指定基类。普通类默认为 `final`，要允许其他类继承它，请加上 `open` 修饰符。

```kotlin
open class Shape

class Rectangle(val height: Double, val length: Double) : Shape() {
    val perimeter = (height + length) * 2 
}
```

有关构造函数、继承和对象的详细信息，请参阅[类](classes.md)和[对象声明与对象表达式](object-declarations.md)。

## 注释

Kotlin 支持单行注释（行尾注释）和多行注释（块注释）。

```kotlin
// 这是一个行尾注释。

/* 这是一个跨多行的
    块注释。 */
```

Kotlin 的块注释可以嵌套。

```kotlin
/* 评论从这里开始
/* 包含嵌套注释 *​/  
并在此结束。 */
```

有关文档注释的语法，请参阅[为 Kotlin 代码编写文档](kotlin-doc.md)。

## 字符串模板

```kotlin
fun main() {
//sampleStart
    var a = 1
    // 模板中的简单名称：
    val s1 = "a is $a" 
    
    a = 2
    // 模板中的任意表达式：
    val s2 = "${s1.replace("is", "was")}, but now is $a"
//sampleEnd
    println(s2)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-string-templates"}

详见[字符串模板](strings.md#string-templates)。

## 条件表达式

```kotlin
//sampleStart
fun maxOf(a: Int, b: Int): Int {
    if (a > b) {
        return a
    } else {
        return b
    }
}
//sampleEnd

fun main() {
    println("max of 0 and 42 is ${maxOf(0, 42)}")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-conditional-expressions"}

Kotlin 的 `if` 也可以作为表达式使用，整个表达式的值取决于执行了哪个分支。

```kotlin
//sampleStart
fun maxOf(a: Int, b: Int) = if (a > b) a else b
//sampleEnd

fun main() {
    println("max of 0 and 42 is ${maxOf(0, 42)}")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-if-expression"}

详见[`if` 表达式](control-flow.md#if-expression)。

## for 循环

```kotlin
fun main() {
//sampleStart
    val items = listOf("apple", "banana", "kiwifruit")
    for (item in items) {
        println(item)
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-for-loop"}

也可以遍历索引，再通过索引访问元素。

```kotlin
fun main() {
//sampleStart
    val items = listOf("apple", "banana", "kiwifruit")
    for (index in items.indices) {
        println("item at $index is ${items[index]}")
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-for-loop-indices"}

详见[`for` 循环](control-flow.md#for-loops)。

## while 循环

```kotlin
fun main() {
//sampleStart
    val items = listOf("apple", "banana", "kiwifruit")
    var index = 0
    while (index < items.size) {
        println("item at $index is ${items[index]}")
        index++
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-while-loop"}

详见[`while` 循环](control-flow.md#while-loops)。

## when 表达式

```kotlin
//sampleStart
fun describe(obj: Any): String =
    when (obj) {
        1          -> "One"
        "Hello"    -> "Greeting"
        is Long    -> "Long"
        !is String -> "Not a string"
        else       -> "Unknown"
    }
//sampleEnd

fun main() {
    println(describe(1))
    println(describe("Hello"))
    println(describe(1000L))
    println(describe(2))
    println(describe("other"))
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-when-expression"}

详见[`when` 表达式和语句](control-flow.md#when-expressions-and-statements)。

## 区间 {id=ranges}

使用 `in` 运算符检查数字是否在指定区间内：

```kotlin
fun main() {
//sampleStart
    val x = 10
    val y = 9
    if (x in 1..y+1) {
        println("fits in range")
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-range-in"}

使用 `!in` 检查数字是否在区间之外。

```kotlin
fun main() {
//sampleStart
    val list = listOf("a", "b", "c")
    
    if (-1 !in 0..list.lastIndex) {
        println("-1 is out of range")
    }
    if (list.size !in list.indices) {
        println("list size is out of valid list indices range, too")
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-out-of-range"}

遍历区间中的整数：

```kotlin
fun main() {
//sampleStart
    for (x in 1..5) {
        print(x)
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-iterate-range"}

也可以指定步长或改变方向来遍历数列。

```kotlin
fun main() {
//sampleStart
    for (x in 1..10 step 2) {
        print(x)
    }
    println()
    for (x in 9 downTo 0 step 3) {
        print(x)
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-iterate-progression"}

详见[区间和数列](ranges.md)。

## 集合

遍历集合中的元素：

```kotlin
fun main() {
    val items = listOf("apple", "banana", "kiwifruit")
//sampleStart
    for (item in items) {
        println(item)
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-iterate-collection"}

使用 `in` 运算符检查集合是否包含某个对象。

```kotlin
fun main() {
    val items = setOf("apple", "banana", "kiwifruit")
//sampleStart
    when {
        "orange" in items -> println("juicy")
        "apple" in items -> println("apple is fine too")
    }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-collection-in"}

使用 [lambda 表达式](lambdas.md)过滤集合中的元素，并对保留的元素进行映射。

```kotlin
fun main() {
//sampleStart
    val fruits = listOf("banana", "avocado", "apple", "kiwifruit")
    fruits
      .filter { it.startsWith("a") }
      .sortedBy { it }
      .map { it.uppercase() }
      .forEach { println(it) }
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-collection-filter-map"}

详见[集合概览](collections-overview.md)。

## 可空值和空值检查

如果变量需要保存 `null`，请使用可空类型。在类型名后加 `?` 即可表示该类型可空，例如 `Int?`。

如果无法将字符串 `str` 解析为 `Int`，下面的函数就返回 `null`。

```kotlin
fun parseInt(str: String): Int? {
    return str.toIntOrNull()
}
```

调用可能返回 `null` 的函数时，可以先检查结果是否为空。

```kotlin
fun parseInt(str: String): Int? {
    return str.toIntOrNull()
}

//sampleStart
fun printProduct(arg1: String, arg2: String) {
    val x = parseInt(arg1)
    val y = parseInt(arg2)

    // 使用 `x * y` 会导致错误，因为它们可能包含 null 值。
    if (x != null && y != null) {
        // 在空检查后，`x` 和 `y` 会自动转换为非空类型。
        println(x * y)
    }
    else {
        println("'$arg1' or '$arg2' is not a number")
    }    
}
//sampleEnd

fun main() {
    printProduct("6", "7")
    printProduct("a", "7")
    printProduct("a", "b")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-function-nullable-value"}

也可以先处理结果为 `null` 的情况，提前返回。

```kotlin
fun parseInt(str: String): Int? {
    return str.toIntOrNull()
}

fun printProduct(arg1: String, arg2: String) {
    val x = parseInt(arg1)
    val y = parseInt(arg2)
    
//sampleStart
    // ...
    if (x == null) {
        println("Wrong number format in arg1: '$arg1'")
        return
    }
    if (y == null) {
        println("Wrong number format in arg2: '$arg2'")
        return
    }

    // 在空检查后，`x` 和 `y` 会自动转换为非空类型。
    println(x * y)
//sampleEnd
}

fun main() {
    printProduct("6", "7")
    printProduct("a", "7")
    printProduct("99", "b")
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-function-null-check"}

详见[空安全](null-safety.md)。

## 类型检查和智能转换 {id=类型检查和自动转换}

`is` 运算符检查一个值是否属于指定类型。如果编译器能确定检查之后变量的值不会改变，就会在相应的代码路径中自动完成**智能转换**，无需手动转换类型。

```kotlin
//sampleStart
fun getStringLength(obj: Any): Int? {
    if (obj is String) {
        // 在此分支中，`obj` 会自动转换为 `String`。
        return obj.length
    }

    // 在类型检查分支外部，`obj` 仍然是 `Any` 类型。
    return null
}
//sampleEnd

fun main() {
    fun printLength(obj: Any) {
        println("Getting the length of '$obj'. Result: ${getStringLength(obj) ?: "Error: The object is not a string"} ")
    }
    printLength("Incomprehensibilities")
    printLength(1000)
    printLength(listOf(Any()))
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-is-operator"}

如果类型不匹配时提前返回，后续代码也可以直接使用该类型的成员。

```kotlin
//sampleStart
fun getStringLength(obj: Any): Int? {
    if (obj !is String) return null

    // 在此分支中，`obj` 会自动转换为 `String`。
    return obj.length
}
//sampleEnd

fun main() {
    fun printLength(obj: Any) {
        println("Getting the length of '$obj'. Result: ${getStringLength(obj) ?: "Error: The object is not a string"} ")
    }
    printLength("Incomprehensibilities")
    printLength(1000)
    printLength(listOf(Any()))
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-is-operator-expression"}

在 `&&` 的左侧检查类型，右侧也能利用智能转换访问该类型的成员。

```kotlin
//sampleStart
fun getStringLength(obj: Any): Int? {
    // 在 `&&` 的右侧，`obj` 会自动转换为 `String`。
    if (obj is String && obj.length >= 0) {
        return obj.length
    }

    return null
}
//sampleEnd

fun main() {
    fun printLength(obj: Any) {
        println("Getting the length of '$obj'. Result: ${getStringLength(obj) ?: "Error: The object is not a string"} ")
    }
    printLength("Incomprehensibilities")
    printLength("")
    printLength(1000)
}
```
{kotlin-runnable="true" id="kotlin-basic-syntax-is-operator-logic"}

详见[类](classes.md)和[类型检查与转换](typecasts.md)。
