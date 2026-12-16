[//]: # (title: 字符（Characters）)
<web-summary>了解 Kotlin 中 Char 类型的语法、Unicode 支持、转义序列和常用字符操作。</web-summary>

[`Char`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-char/) 类型以一个 UTF-16 代码单元表示单个字符。

使用 `Char` 表示单个字符，例如字母、数字、标点或空白字符。字符序列请使用 [`String`](strings.md)。

> `Char` 不是数值类型，但你可以获取每个字符对应的 Unicode 数值。
> 参阅 [](#character-conversion)。
>
{style="tip"}

## 语法 {id="syntax"}

声明字符变量时，用单引号（`' '`）括起字符。你可以显式指定 `Char` 类型，也可以让 Kotlin 根据初始值推断类型：

```kotlin
val letter: Char = 'a'

// Kotlin infers Char because the values are written in single quotes
val digit = '1'
val symbol = '!'
val space = ' '
val separator = ':'
```

字符字面量必须恰好包含一个字符，否则 Kotlin 编译器会报错：

```kotlin
val invalid = 'AB' // Error
val invalidEmpty = '' // Error
```
{validate="false"}

### 可空值 {id="nullable-values"}

如果值可能为空，请使用 `Char?`：

```kotlin
val maybeAbsent: Char? = null
```

> 在 JVM 上，Kotlin 会在需要时对可空的 `Char` 值进行装箱。[数值类型](numbers.md#boxing-and-caching-numbers-on-the-jvm)也遵循这一规则。
>
{style="note"}


## Unicode 支持 {id="unicode-support"}

Kotlin 使用 UTF-16 代码单元表示 `Char` 值。每个 `Char` 只能存储一个 UTF-16 代码单元，因此未必能表示一个完整的 Unicode 字符。

### 基本多文种平面 {id="basic-multilingual-plane"}

单个 `Char` 的取值范围是 `\u0000` 到 `\uFFFF`。这一范围覆盖了基本多文种平面（BMP），其中包含几乎所有现代语言使用的字符以及大量符号。

要通过 Unicode 数值指定字符，请在 `\u` 后写上从 [Unicode 码表](https://www.unicode.org/charts/)中查到的四位十六进制数：

```kotlin
val unicodeNumber = '\u0031' // Equals '1'
```

### 补充字符 {id="supplementary-characters"}

基本多文种平面以外的 Unicode 字符（例如某些表情符号和古代文字中的字符）无法用单个 `Char` 表示。UTF-16 将这类字符编码为 _代理对_（surrogate pair），即在 `String` 中用两个 `Char` 值共同表示一个 Unicode 字符：

```kotlin
fun main() {
//sampleStart
    val emoji = "🥦"

    println(emoji.length) // 2
    println(emoji[0])     // First surrogate
    println(emoji[1])     // Second surrogate
//sampleEnd
}
```

> 如果需要逐个处理这类字符，可以用 32 位的 `Int` 值存储 Unicode 码点。
>
{style="tip"}


## 转义序列 {id="escape-sequences"}

对于难以直接写入源代码或在源代码中有特殊含义的字符，可以使用转义序列。

每个转义序列都以反斜杠（`\`）开头。

| **支持的转义序列** | **说明** |
|------------------------|-----------------------|
| `\t` | 制表符 |
| `\b` | 退格符 |
| `\n` | 换行符（LF） |
| `\r` | 回车符（CR） |
| `\'` | 单引号 |
| `\"` | 双引号 |
| `\\` | 反斜杠 |
| `\$` | 美元符号 |


例如：

```kotlin
val newLine = '\n'
val dollar = '\$'
val backslash = '\\'
```

## 字符操作 {id="operations"}

`Char` 支持字符比较、字符类别判断、大小写转换以及到数值类型的显式转换。

### 字符比较 {id="character-comparison"}

你可以使用标准[比较运算符](keyword-reference.md#operators-and-special-symbols)比较 `Char` 值，例如 `==`、`!=`、`<`、`>`、`<=` 和 `>=`。

Kotlin 根据 `Char` 值对应的 Unicode 数值进行比较，返回一个 `Boolean` 值：

```kotlin
val before = 'a' < 'b' // true
val after = 'c' > 'd' // false
val different = 'A' == 'a' // false
val equal = 'A' == 'A' // true
```

### 字符处理 {id="character-processing"}

Kotlin 提供了判断字符类别和转换大小写的函数。例如：

```kotlin
fun main() {
//sampleStart
    val myChar = 'A'
    // Checks if the character represents a digit
    println(myChar.isDigit()) // false
    // Checks if the character represents an uppercase letter
    println(myChar.isUpperCase()) // true
    // Returns a lowercase version
    println(myChar.lowercaseChar()) // 'a'
//sampleEnd
}
```
{kotlin-runnable="true"}

> 有关可用函数的更多信息，请参阅 [API 参考](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-char/)。
>
{style="note"}


### 字符算术运算 {id="character-arithmetic"}

将字符加上或减去一个整数，就可以得到另一个字符：

```kotlin
fun main() {
//sampleStart
    val a = 'a'

    println(a + 1)  // b
    println(a + 2)  // c
    println(a - 32) // A
//sampleEnd
}
```
{kotlin-runnable="true"}

> 这些运算依据字符的 Unicode 数值，与特定语言的字母排列顺序无关。
>
{style="note"}

对于可变变量，还可以使用前缀或后缀形式的自增（`++`）和自减（`--`）运算符：

```kotlin
fun main() {
//sampleStart
    var a = 'A'

    a += 10
    println(a)   // 'K'

    println(++a) // 'L'  prefix increment
    println(a++) // 'L'  postfix increment
    println(a)   // 'M'

    println(--a) // 'L'  prefix decrement
    println(a--) // 'L'  postfix decrement
    println(a)   // 'K'
//sampleEnd
}
```
{kotlin-runnable="true"}

### 字符转换 {id="character-conversion"}

要将 `Char` 转换为数值类型，需要显式转换：

* 使用 `.code` 获取字符对应的 Unicode 数值：

  ```kotlin
  fun main() {
  //sampleStart
      val letter = 'A'
      println(letter.code) // 65
  //sampleEnd
  }
  ```
  {kotlin-runnable="true"}

* 如果字符表示十进制数字，可以使用 `digitToInt()` 获取对应的整数：
  ```kotlin
  fun main() {
  //sampleStart
      val digit = '7'
      println(digit.digitToInt()) // 7
  //sampleEnd
  }
  ```
  {kotlin-runnable="true"}

  > 如果字符可能不是有效的数字字符，请使用 `digitToIntOrNull()`。
  >
  {style="tip"}