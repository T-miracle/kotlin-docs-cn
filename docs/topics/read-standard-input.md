[//]: # (title: 读取标准输入)

使用 `readln()` 函数可以从标准输入读取一整行数据，得到一个不含行尾换行符的字符串。

```kotlin
// Reads and stores the user input in a variable. For example: Hi there!
val myInput = readln()

println(myInput)
// Hi there!

// Reads and prints the user input without storing it in a variable. For example: Hi, Kotlin!
println(readln())
// Hi, Kotlin!
```

如果要将多行输入保存为一个字符串，可以使用 [`joinToString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.sequences/join-to-string.html) 函数将各行连接起来。

```kotlin
val input = generateSequence(::readlnOrNull)
  .joinToString("\n")
```

> 如果需要一直读取到输入结束，请使用 [`readlnOrNull()`](#handle-standard-input-safely)。这样，到达文件末尾时就不会因无数据可读而抛出异常。
>
{style="note"}

如果需要字符串以外的类型，可以调用 `toInt()`、`toLong()`、`toDouble()`、`toFloat()` 或 `toBoolean()` 等转换函数。下面的示例依次读取多行输入，转换为不同类型后分别保存在各个变量中。

```kotlin
// Converts the input from a string to an integer value. For example: 12
val myNumber = readln().toInt()
println(myNumber)
// 12

// Converts the input from a string to a double value. For example: 345 
val myDouble = readln().toDouble()
println(myDouble)
// 345.0

// Converts the input from a string to a boolean value. For example: true
val myBoolean = readln().toBoolean()
println(myBoolean)
// true
```

使用数值转换函数时，输入必须是目标类型能够表示的有效数值。例如，`"hello".toInt()` 会抛出异常，因为 `"hello"` 无法解析为整数。`toBoolean()` 的规则有所不同，只有输入与 `"true"` 忽略大小写后相等时才返回 `true`，其他情况都返回 `false`。

如果一行输入中有多个值，可以将分隔符传给 `split()` 函数。下面的示例从标准输入读取一行文本，按指定分隔符拆分为列表，再将列表中的每个元素转换为需要的类型。

```kotlin
// Reads the input, assuming the elements are separated by spaces, and converts them into integers. For example: 1 2 3 
val numbers = readln().split(' ').map { it.toInt() }
println(numbers)
//[1, 2, 3] 

// Reads the input, assuming the elements are separated by commas, and converts them into doubles. For example: 4,5,6
val doubles = readln().split(',').map { it.toDouble() }
println(doubles)
//[4.0, 5.0, 6.0]
```

> 在 Kotlin/JVM 上还可以[使用 Java 的 Scanner 读取标准输入](standard-input.md)。
>
{style="note"}

## 安全地处理标准输入 {id=handle-standard-input-safely}

要将用户输入的字符串安全地转换为整数，可以使用 `toIntOrNull()`。转换成功时，它返回相应的整数。如果字符串不是有效的整数，或数值超出 `Int` 的范围，它会返回 `null`。

```kotlin
// Returns null if the input is invalid. For example: Hello!
val wrongInt = readln().toIntOrNull()
println(wrongInt)
// null

// Converts a valid input from a string to an integer. For example: 13
val correctInt = readln().toIntOrNull()
println(correctInt)
// 13
```

`readlnOrNull()` 也有助于安全地处理用户输入。如果已经到达输入末尾，无法再读取一行，`readlnOrNull()` 会返回 `null`，而 `readln()` 会抛出异常。
