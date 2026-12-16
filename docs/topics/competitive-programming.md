[//]: # (title: 用 Kotlin 参加编程竞赛)

本教程面向两类读者：从未用过 Kotlin 的编程竞赛选手，以及从未参加过编程竞赛的 Kotlin 开发者。阅读本教程需要有一定的编程基础。

[编程竞赛](https://en.wikipedia.org/wiki/Competitive_programming)是一种智力竞赛，参赛者需要编写程序，在严格的限制下解决定义明确的算法问题。有些题目只需几行代码，普通开发者就能解决。有些则要求掌握特定的算法和数据结构，并具备丰富的实践经验。Kotlin 虽然并非专为编程竞赛设计，却很适合用来解题。它所需的样板代码很少，简洁程度接近动态类型脚本语言，同时具备静态类型语言的工具支持和性能优势。

有关如何在 IntelliJ IDEA 中创建 Kotlin 项目，请参阅[创建控制台应用](jvm-get-started.md)。参加编程竞赛时，通常只需创建一个项目，每道题的解答各占一个源文件。

## 简单示例：可达数字问题 {id=简单示例-可达数字问题}

让我们看一个具体的例子。

4 月 26 日举行的 [Codeforces](https://codeforces.com/) 第 555 轮比赛面向第 3 组（Div. 3），其中有适合各个水平的开发者尝试的题目。你可以查看[全部题目](https://codeforces.com/contest/1157)。最简单的 [A 题：可达数字](https://codeforces.com/contest/1157/problem/A)要求实现题目描述的一个简单算法。

新建一个 Kotlin 源文件，文件名可以自定，例如 `A.kt`。先实现题目中定义的函数：

定义函数 f(x)：先给 x 加 1，然后去掉所得数字末尾的所有零。

Kotlin 同时支持命令式和函数式编程。你可以利用[尾递归](functions.md#尾递归函数)等特性，用函数式风格实现 `f`：

```kotlin
tailrec fun removeZeroes(x: Int): Int =
    if (x % 10 == 0) removeZeroes(x / 10) else x

fun f(x: Int) = removeZeroes(x + 1)
```

也可以使用传统的 [`while` 循环](control-flow.md)和用 [`var`](basic-syntax.md#variables) 声明的可变变量，以命令式风格实现 `f`：

```kotlin
fun f(x: Int): Int {
    var cur = x + 1
    while (cur % 10 == 0) cur /= 10
    return cur
}
```

借助类型推断，Kotlin 代码中很多地方都可以省略类型标注，但每个声明在编译时仍有明确的静态类型。

接下来只需编写主函数，读取标准输入中的初始数字 `n`，反复应用函数 `f`，统计这一过程中出现过多少个不同的整数。

在 JVM 上使用 Kotlin 时，可以直接使用丰富高效的集合与数据结构，例如动态数组（`ArrayList`）、基于哈希表的映射和集合（`HashMap`、`HashSet`），以及基于树的有序映射和集合（`TreeMap`、`TreeSet`）。用整数哈希集合记录已经到达的值，就能写出直观的命令式解法：

<tabs group="kotlin-versions">
<tab title="Kotlin 1.6.0 及更高版本" group-key="kotlin-1-6">

```kotlin
fun main() {
    var n = readln().toInt() // 从输入中读取整数
    val reached = HashSet<Int>() // 可变哈希集
    while (reached.add(n)) n = f(n) // 迭代函数 f
    println(reached.size) // 打印输出的答案
}
```

编程竞赛的输入格式有严格规定，测试数据保证符合题目要求，因此无需处理格式错误的输入。这里可以直接使用 [`readln()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/readln.html) 读取一行，读不到输入时它会抛出异常。同样，如果字符串不能解析为整数，[`String.toInt()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-int.html) 也会抛出异常。

</tab>
<tab title="早期版本" group-key="kotlin-1-5">

```kotlin
fun main() {
    var n = readLine()!!.toInt() // 从输入中读取整数
    val reached = HashSet<Int>() // 可变哈希集 
    while (reached.add(n)) n = f(n) // 迭代函数 f
    println(reached.size) // 打印输出的答案
}
```

注意，[`readLine()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/read-line.html) 调用后使用了[非空断言运算符](null-safety.md#not-null-assertion-operator) `!!`。`readLine()` 的返回类型为 `String?`，到达输入末尾时会返回 `null`，因此调用者需要处理没有输入的情况。

编程竞赛的测试数据保证符合规定的输入格式，因此可以用 `!!` 断言读到的字符串非空。如果实际值为 `null`，就会抛出异常。同样，如果输入无法解析为整数，[`String.toInt()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-int.html) 也会抛出异常。

</tab>
</tabs>

如果比赛规则允许使用预先编写的代码，可以准备一套常用的辅助函数作为解题模板，方便编写和阅读代码。例如，可以定义以下读取输入的函数：

<tabs group="kotlin-versions">
<tab title="Kotlin 1.6.0 及更高版本" group-key="kotlin-1-6">

```kotlin
private fun readStr() = readln() // 字符串行
private fun readInt() = readStr().toInt() // 单整数
// 与您在解决方案中使用的其他类型类似
```

</tab>
<tab title="早期版本" group-key="kotlin-1-5">

```kotlin
private fun readStr() = readLine()!! // 字符串行
private fun readInt() = readStr().toInt() // 单整数
// 与您在解决方案中使用的其他类型类似
```

</tab>
</tabs>

注意这里使用了 `private` [可见性修饰符](visibility-modifiers.md)。虽然解题时通常无需考虑可见性，但将辅助函数设为文件私有后，同一个包中的多份解答就可以使用相同的模板，不会因公开声明重名而报错。

## 函数式集合操作示例：长数字问题 {id=函数操作符示例-长数字问题}

处理更复杂的问题时，Kotlin 丰富的集合操作可以减少样板代码，让一连串数据转换按从上到下、从左到右的顺序展开。例如，[B 题：长数字](https://codeforces.com/contest/1157/problem/B)可以用简单的贪心算法求解。采用这种写法，连一个可变变量都不需要：

<tabs group="kotlin-versions">
<tab title="Kotlin 1.6.0 及更高版本" group-key="kotlin-1-6">

```kotlin
fun main() {
    // 读取输入
    val n = readln().toInt()
    val s = readln()
    val fl = readln().split(" ").map { it.toInt() }
    // 定义局部函数 f
    fun f(c: Char) = '0' + fl[c - '1']
    // 贪婪查找第一个和最后一个索引
    val i = s.indexOfFirst { c -> f(c) > c }
        .takeIf { it >= 0 } ?: s.length
    val j = s.withIndex().indexOfFirst { (j, c) -> j > i && f(c) < c }
        .takeIf { it >= 0 } ?: s.length
    // 撰写并写下答案
    val ans =
        s.substring(0, i) +
        s.substring(i, j).map { c -> f(c) }.joinToString("") +
        s.substring(j)
    println(ans)
}
```

</tab>
<tab title="早期版本" group-key="kotlin-1-5">

```kotlin
fun main() {
    // 读取输入
    val n = readLine()!!.toInt()
    val s = readLine()!!
    val fl = readLine()!!.split(" ").map { it.toInt() }
    // 定义局部函数 f
    fun f(c: Char) = '0' + fl[c - '1']
    // 贪婪查找第一个和最后一个索引
    val i = s.indexOfFirst { c -> f(c) > c }
        .takeIf { it >= 0 } ?: s.length
    val j = s.withIndex().indexOfFirst { (j, c) -> j > i && f(c) < c }
        .takeIf { it >= 0 } ?: s.length
    // 撰写并写下答案
    val ans =
        s.substring(0, i) +
        s.substring(i, j).map { c -> f(c) }.joinToString("") + 
        s.substring(j)
    println(ans)
}
```

</tab>
</tabs>

这段紧凑的代码除了使用集合转换，还用到了局部函数和 [Elvis 运算符](null-safety.md#elvis-operator) `?:` 等特性。例如，`.takeIf { it >= 0 } ?: s.length` 这种[惯用写法](idioms.md)可以简洁地表达“如果值非负，就使用该值，否则使用字符串长度”。当然，也可以引入可变变量，用命令式风格实现相同的逻辑。

要进一步简化编程竞赛中的输入处理，可以使用以下辅助函数：

<tabs group="kotlin-versions">
<tab title="Kotlin 1.6.0 及更高版本" group-key="kotlin-1-6">

```kotlin
private fun readStr() = readln() // 字符串行
private fun readInt() = readStr().toInt() // 单整数
private fun readStrings() = readStr().split(" ") // 字符串列表
private fun readInts() = readStrings().map { it.toInt() } // 整数列表
```

</tab>
<tab title="早期版本" group-key="kotlin-1-5">

```kotlin
private fun readStr() = readLine()!! // 字符串行
private fun readInt() = readStr().toInt() // 单整数
private fun readStrings() = readStr().split(" ") // 字符串列表
private fun readInts() = readStrings().map { it.toInt() } // 整数列表
```

</tab>
</tabs>

有了这些辅助函数，读取输入的代码更加简洁，几乎可以逐行对应题目规定的输入格式：

```kotlin
// 读取输入
val n = readInt()
val s = readStr()
val fl = readInts()
```

竞赛代码通常只写一次，后续很少维护，因此变量名一般比生产代码中的短。即使如此，名称也往往有助于记忆。例如，用 `a` 表示数组，`i`、`j` 表示索引，`r` 和 `c` 表示行号和列号，`x` 和 `y` 表示坐标。对于输入数据，直接沿用题目中的名称往往最方便。遇到需要大量代码的复杂问题时，建议为变量和函数选用更长、更能说明用途的名称。

## 更多提示和技巧

编程竞赛中经常会看到这样的输入说明：

输入的第一行包含两个整数 `n` 和 `k`。

在 Kotlin 中，可以对整数列表使用[解构声明](destructuring-declarations.md)，用一行代码解析输入：

```kotlin
val (n, k) = readInts()
```

输入格式不太规整时，你可能会想到 JVM 的 `java.util.Scanner` 类。Kotlin 与 JVM 库互操作很方便，但 `java.util.Scanner` 的解析速度较慢。解析 10<sup>5</sup> 个或更多整数时，它可能超过常见的 2 秒时限，而简单的 `split(" ").map { it.toInt() }` 通常就能在时限内完成。

在 Kotlin 中，通常可以配合 [`println(...)`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/println.html) 和[字符串模板](strings.md#string-templates)直接输出结果。不过，如果要输出约 10<sup>5</sup> 行或更多内容，逐行调用 `println` 会因频繁刷新输出而变慢。要高效地将数组或列表输出为多行，可以调用 [`joinToString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/join-to-string.html)，并将分隔符设为 `"\n"`：

```kotlin
println(a.joinToString("\n")) // 单独行的数组/列表的每个元素
```

## 学习 Kotlin

Kotlin 易于入门，有 Java 经验的开发者尤其容易上手。可以先阅读本站参考文档中的[基本语法](basic-syntax.md)。

IntelliJ IDEA 内置了 [Java 到 Kotlin 转换器](https://www.jetbrains.com/help/idea/converting-a-java-file-to-kotlin-file.html)。熟悉 Java 的读者可以用它了解相应的 Kotlin 语法。转换结果并不总是理想，因此仍值得进一步学习 [Kotlin 惯用写法](idioms.md)。

[Kotlin Koans](koans.md) 也是学习 Kotlin 语法和标准库 API 的好资源。
