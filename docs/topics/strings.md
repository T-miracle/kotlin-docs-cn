[//]: # (title: 字符串（Strings）)
<web-summary>了解如何在 Kotlin 中使用字符串字面量、字符串模板和多行字符串，以及如何执行常见的文本操作。</web-summary>

[`String`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/) 类型表示[字符](characters.md)序列，可用于表示单词、句子、消息或结构化文本。

`String` 类型是不可变的。创建 `String` 对象后，它的内容在整个生命周期中保持不变。看似修改字符串的操作实际上会创建一个新字符串。

## 声明字符串 {id=declare-strings}

将文本用双引号（`""`）括起来，就可以写出 `String` 字面量。声明变量时，可以显式指定 `String` 类型，也可以让 Kotlin 根据初始值推断类型：

```kotlin
val name: String = "Kotlin"
val message = "Hello, world!" // Kotlin infers String
```

用双引号括起来的字符串字面量支持[转义序列](characters.md#escape-sequences)，例如 `\n` 和 `\t`：

```kotlin
val message = "Hello,\nworld!"
val quote = "Kotlin says, \"Hi\"."
```

### 多行字符串 {id=多行字符串}

如果文本包含多行，或者你不想对文本中的引号进行转义，可以使用三引号（`""" """`）括起来的多行字符串：

```kotlin
val text = """
Hello,
Kotlin
"""

val quote = """Kotlin says, "Hi"."""
```

> 多行字符串不支持转义序列。
> Kotlin 会将这些字符视为普通文本。
>
{style="note"}

多行字符串会保留源代码中的换行和缩进。如果你希望字符串在运行时保持源文件中的文本布局，这一特性就很有用。

在下面的示例中，每行开头的空格都是结果字符串的一部分：

```kotlin
val text = """
    Hello,
    Kotlin
"""
```

要去除各行共有的缩进，请使用 [`trimIndent()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/trim-indent.html) 函数。它会找出所有非空白行中的最小缩进量，然后从每行开头去掉相应的缩进：

```kotlin
fun main() {
//sampleStart
    val text = """
        Hello,
        Kotlin
    """.trimIndent()

    println(text)
//sampleEnd
}
```
{kotlin-runnable="true"}

如果想更精确地控制如何去除缩进，可以使用 [`trimMargin()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/trim-margin.html) 函数。它会移除每行开头的边界前缀及其之前的所有空白字符：

```kotlin
fun main() {
//sampleStart
    val text = """
        |Hello,
        |Kotlin
    """.trimMargin()

    println(text)
//sampleEnd
}
```
{kotlin-runnable="true"}

默认情况下，`trimMargin()` 函数使用竖线（`|`）作为边界前缀。你也可以传入其他字符作为参数，例如 `trimMargin(">")`。

> 无论在哪个平台上，使用 `trimIndent()` 或 `trimMargin()` 等函数处理字符串后，结果字符串都只使用换行符（`\n`）分隔各行。
>
{style="note"}


## 字符串模板 {id=string-templates}

使用字符串模板可以将变量和表达式直接嵌入 `String` 字面量中，这个过程称为 _插值_。普通字符串和多行字符串都支持字符串模板。

要在字符串中插入变量，请使用 `$` 符号：

```kotlin
fun main() {
//sampleStart
    val name = "Kotlin"
    println("Hello, $name")
    // Hello, Kotlin
//sampleEnd
}
```
{kotlin-runnable="true"}

要在字符串中插入表达式，或者让变量名紧挨着其他文本，请使用 `${}`：

```kotlin
fun main() {
//sampleStart
    val text = "abc"
    println("The length of $text is ${text.length}")
    // The length of abc is 3

    val language = "Kotlin"
    println("${language}Lang")
    // KotlinLang
//sampleEnd
}
```
{kotlin-runnable="true"}

> 也可以使用 `+` 运算符拼接字符串。不过，字符串模板通常更易读，也更符合 Kotlin 的惯用写法。
>
{style="tip"}

模板表达式中还可以包含用双引号括起来的字符串，无需对引号进行转义：

```kotlin
// Double-quoted string
val test = "${"test".uppercase()}"

// Multiline string
val result = """
Result: ${"OK".lowercase()}
"""
```

### 字符串模板中的可空值 {id=nullable-values-in-string-templates}

如果参与插值的表达式或变量的值为 `null`，Kotlin 编译器就会在结果字符串中插入文本 `null`。要用其他值替代 `null`，可以使用 [Elvis 运算符](null-safety.md#elvis-operator)（`?:`）：

```kotlin
fun main(){
//sampleStart
    val text: String? = null

    println("Hello, $text")
    // Hello, null

    println("Hello, ${text ?: "Kotlin"}")
    // Hello, Kotlin
//sampleEnd
}
```
{kotlin-runnable="true"}

### 多美元符号字符串插值 {id=multi-dollar-string-interpolation}

在普通字符串模板中，单个美元符号（`$`）即可触发插值。如果需要在字符串中保留美元符号本身，可以使用**多美元符号字符串插值**。

使用这种方式时，你可以指定需要连续出现多少个美元符号才触发插值。连续出现的美元符号少于指定数量时，Kotlin 会将它们视为普通字符。

例如，在字符串字面量前加上 `$$`，就需要连续两个美元符号才能触发插值：

```kotlin
val KClass<*>.jsonSchema : String
    get() = $$"""
    {
      "$schema": "https://json-schema.org/draft/2020-12/schema",
      "$id": "https://example.com/product.schema.json",
      "$dynamicAnchor": "meta",
      "title": "$${simpleName ?: qualifiedName ?: "unknown"}",
      "type": "object"
    }
    """
```

> 多美元符号字符串插值不会影响已有的单美元符号插值代码。你可以继续使用单个 `$`，仅在需要时使用多个美元符号。
>
{style="tip"}

## 基本字符串操作 {id=basic-string-operations}

Kotlin 提供了多种字符串操作。本节介绍其中一些最常用的操作。

> 有关所有可用函数的详细信息，请参阅 [API 参考](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/)。
>
{style="tip"}

### 获取字符串长度 {id=get-string-length}

要获取字符串中 UTF-16 代码单元的数量，请使用 [`length`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/length.html) 属性：

```kotlin
fun main (){
//sampleStart
    val language = "Kotlin"
    println(language.length)
    // 6
//sampleEnd
}
```
{kotlin-runnable="true"}

### 访问字符 {id=access-characters}

使用索引运算符（`[]`）可以访问字符串中的单个字符：

```kotlin
fun main (){
//sampleStart
    val language = "Kotlin"

    println(language[0])
    // K
    println(language[5])
    // n
//sampleEnd
}
```
{kotlin-runnable="true"}

> 字符串索引从零开始。
> 如果索引超出有效范围，Kotlin 会抛出异常。
>
{style="tip"}

你还可以遍历字符串中的字符：

```kotlin
fun main(){
//sampleStart
    for (char in "Kotlin") {
      println(char)
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

### 截取字符串 {id=extract-parts-of-a-string}

要截取字符串的一部分，可以使用以下任一函数：

* [`substring()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/substring.html) 将选中的部分作为新字符串返回。
* [`subSequence()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/sub-sequence.html) 将选中的部分作为 `CharSequence` 返回。

例如：

```kotlin
fun main() {
//sampleStart
    val text = "Kotlin"
    println(text.substring(1))
    // otlin
    println(text.substring(1, 5))
    // otli
    println(text.subSequence(1, 5))
    // otli
//sampleEnd
}
```
{kotlin-runnable="true"}

由于 `String` 类型不可变，这些函数都不会修改原字符串。

### 比较字符串 {id=compare-strings}

使用 `==` 运算符可以判断两个字符串的内容是否相同：

```kotlin
fun main(){
//sampleStart
    println("kotlin" == "kotlin")
    // true

    println("kotlin" == "Kotlin")
    // false
//sampleEnd
}
```
{kotlin-runnable="true"}

你也可以使用 [`compareTo()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/compare-to.html) 函数按字典序逐个字符比较两个字符串。它会依次比较对应位置的字符，直到遇到第一对不同的字符或其中一个字符串结束。返回值的含义如下：

* 两个字符串相等时，返回 `0`。
* 接收者按字典序排在实参之前时，返回小于 `0` 的值。
* 接收者按字典序排在实参之后时，返回大于 `0` 的值。

```kotlin
fun main() {
//sampleStart
    println("abc".compareTo("abd") < 0)
    // true

    println("abc".compareTo("ABC") > 0)
    // true

    // Pass true to ignore case differences
    println("abc".compareTo("ABC", ignoreCase = true) == 0)
    // true
//sampleEnd
}
```
{kotlin-runnable="true"}

### 处理字符串内容 {id=work-with-string-content}

如果想更改字符串内容，可以使用 [`.trim()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/trim.html)、[`.replace()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/replace.html)、[`.uppercase()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/uppercase.html) 和 [`.lowercase()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/lowercase.html) 等函数创建修改后的副本：

```kotlin
fun main() {
//sampleStart
    val text = "  Hello, Kotlin  "

    println(text.trim())
    // Hello, Kotlin

    println(text.replace("Kotlin", "world"))
    //   Hello, world

    println(text.uppercase())
    //   HELLO, KOTLIN

    println(text.lowercase())
    //   hello, kotlin
//sampleEnd
}
```
{kotlin-runnable="true"}

你还可以使用 [`contains()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/contains.html)、[`startsWith()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/starts-with.html) 和 [`endsWith()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/ends-with.html) 函数检查字符串的内容：

```kotlin
fun main() {
//sampleStart
    val domain = "kotlinlang.org"

    // Checks if the string contains "."
    println(domain.contains("."))
    // true

    // Checks if the string starts with "kotlin"
    println(domain.startsWith("kotlin"))
    // true

    // Checks if the string ends with ".org"
    println(domain.endsWith(".org"))
    // true
//sampleEnd
}
 ```
{kotlin-runnable="true"}

### 拆分字符串 {id=split-strings}

使用 [`split()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/split.html) 函数可以按分隔符将字符串拆分为多个部分：

```kotlin
fun main() {
//sampleStart
    val numbers = "one, two, three"
    println(numbers.split(", "))
    // [one, two, three]
//sampleEnd
}
```
{kotlin-runnable="true"}

要按行拆分字符串，请使用 [`lines()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/lines.html) 函数：

```kotlin
fun main() {
//sampleStart
    val numbers = "one\ntwo\nthree"
    println(numbers.lines())
    // [one, two, three]
//sampleEnd
}
```
{kotlin-runnable="true"}

### 构建字符串并设置格式 {id=build-and-format-strings}

> 在 Kotlin 中，大多数格式化任务都可以用[字符串模板](#string-templates)完成。
>
{style="tip"}

使用 `+` 运算符拼接字符串时，每次拼接都可能创建新的 `String` 对象。在循环中反复拼接字符串或拼接大量片段时，这种方式可能效率较低。可以使用 `buildString()` 函数或 `StringBuilder` 将所有片段收集到同一个可变缓冲区中，最后只生成一个字符串。

如果决定要追加哪些内容的逻辑比较复杂，例如需要根据多个条件分别追加不同的片段，可以使用 [`buildString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/build-string.html) 函数。使用 `buildString()` 时，无需直接管理缓冲区。该函数会在内部创建一个 `StringBuilder`，执行你提供的代码块，然后返回生成的字符串。

```kotlin
fun main() {
//sampleStart

    val hasErrors = true
    val hasWarnings = true
    val isComplete = false

    // buildString creates an empty buffer
    val status = buildString {
        // Appends "Errors found" to the buffer
        if (hasErrors) append("Errors found")
        if (hasWarnings) {
            // The buffer is not empty, appends "; "
            if (isNotEmpty()) append("; ")
            // Appends "Warnings found"
            append("Warnings found")
        }
        // isComplete = false, nothing to append
        if (isComplete) {
            if (isNotEmpty()) append("; ")
            append("Completed")
        }
        // The buffer is not empty, skips the fallback
        if (isEmpty()) append("OK")
    }

    println(status)
    // Errors found; Warnings found
//sampleEnd
}
```
{kotlin-runnable="true"}

如果需要直接操作缓冲区，例如修改已有文本，可以使用 [`StringBuilder`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/-string-builder/)：

```kotlin
fun main() {
//sampleStart
    val text = "Hello, Kotlin"
    val builder = StringBuilder(text)

    builder.replace(7, 13, "world")
    println(builder.toString())
    // Hello, world
//sampleEnd
}
```
{kotlin-runnable="true"}

在 JVM 上，还可以使用 [`String.format()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/format.html) 函数设置字符串的格式：

```kotlin
val text = String.format("Hello, %s", "Kotlin")
```

> 仅当你在 JVM 上确实需要使用格式说明符时，才使用 `String.format()` 函数。
> 有关格式说明符的更多信息，请参阅 [Java 的 Formatter 类文档](https://docs.oracle.com/javase/8/docs/api/java/util/Formatter.html#summary)。
>
{style="note"}

## 字符串转换 {id=string-conversion}

我们经常用字符串表示其他类型的值，例如数字、`Boolean` 值或从输入中读取的标识符。Kotlin 提供了将值转换为字符串的函数，也提供了将字符串解析为其他类型的函数。

要获取值的字符串表示形式，请使用 [`toString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/to-string.html) 函数：

```kotlin
val number = 10
val text = number.toString()
```

在使用字符串模板或拼接字符串时，Kotlin 会自动将值转换为字符串。

要将字符串转换为其他类型，请使用相应的解析函数：

* 整数：[`toByte()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-byte.html)、[`toShort()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-short.html)、[`toInt()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-int.html)、[`toLong()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-long.html)
* 浮点数：[`toDouble()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-double.html)、[`toFloat()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-float.html)
* 布尔值：[`toBoolean()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-boolean.html)、[`toBooleanStrict()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/to-boolean-strict.html)

如果字符串格式有效，这些函数会返回指定类型的值。处理用户输入或其他无法完全掌控的数据时，输入格式可能不符合要求。这时可以使用带有 `OrNull` 后缀的相应函数。解析失败时，这些函数会返回 `null`，不会抛出异常：

```kotlin
val toInt = "10".toInt() // 10

// 1000000000000 exceeds maximum value of Int
val toIntInvalid = "1000000000000".toIntOrNull()

val toBoolean = "true".toBooleanStrict() // true
val toBooleanInvalid = "yes".toBooleanStrictOrNull() // null
```
