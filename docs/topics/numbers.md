[//]: # (title: 数字（Numbers）)
<web-summary>了解 Kotlin 中的数值类型、字面量、类型转换、算术运算、溢出以及 JVM 上特有的行为。</web-summary>

Kotlin 的数值类型可以表示以下两类值：
* 整数（[Byte](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-byte/)、
  [Short](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-short/)、
  [Int](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-int/)
  和 [Long](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-long/)）
* 浮点数（[Float](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-float/)
  和 [Double](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-double/)）

可以用数值类型存储和处理数值数据，例如进行算术运算、计数和记录测量结果。

## 选择数值类型 {id="choose-a-number-type"}

在大多数情况下，可以根据以下原则选择合适的数值类型。

* 整数通常用 `Int`。
* 超出 `Int` 取值范围的整数用 `Long`。
* 小数通常用 `Double`。
* 如果允许或要求使用较低精度，就用 `Float`。
* 如果 API 或数据格式有相应要求，就用 `Byte` 或 `Short`。

> Kotlin 还提供了[](unsigned-integer-types.md)。其中，无符号数组及其相关操作仍处于 Beta 阶段。
>
{style="tip"}

## 整数类型 {id=整数类型}

Kotlin 提供了四种整数类型，它们的大小和取值范围各不相同。

| 类型      | 大小（位） | 最小值                                          | 最大值                                            |
|---------|--------|----------------------------------------------|------------------------------------------------|
| `Byte`  | 8      | -128                                         | 127                                            |
| `Short` | 16     | -32768                                       | 32767                                          |
| `Int`   | 32     | -2,147,483,648 (-2<sup>31</sup>)             | 2,147,483,647 (2<sup>31</sup> - 1)             |
| `Long`  | 64     | -9,223,372,036,854,775,808 (-2<sup>63</sup>) | 9,223,372,036,854,775,807 (2<sup>63</sup> - 1) |


### 声明整数值 {id="declare-integer-values"}

Kotlin 支持以下几种整数字面量写法。

* 十进制：`123`
* 十六进制：`0x0F`
* 二进制：`0b00001011`

> Kotlin 不支持八进制字面量。
>
{style="note"}

声明数值时，可以显式指定类型。

```kotlin
val one: Int = 1

// Use underscores to improve readability
val oneBillion: Long = 1_000_000_000
val hexBytes: Int = 0x7F_EC_DE_5E
val bytes: Int = 0b01010010_01101001_10010100_10010010

val oneByte: Byte = 1
val oneShort: Short = 1
```

也可以在整数字面量后加上后缀 `L`，将其声明为 `Long` 类型。

```kotlin
val oneLong = 1L
```

显式指定数值类型时，编译器会检查数值是否在该类型的取值范围内。

```kotlin
// Value fits in Byte
val oneByte: Byte = 1

// Error: the value does not fit in Byte
val tooBig: Byte = 128
```

如果没有指定类型，Kotlin 会根据整数值推断类型。值在 `Int` 的取值范围内时，推断为 `Int`，否则推断为 `Long`。

```kotlin
val million = 1_000_000 // Int
val threeBillion = 3_000_000_000 // Long
```

如果值可能为 `null`，请使用可空类型。

```kotlin
val maybeAbsent: Int? = null
```

## 浮点类型 {id=floating-point-types}

Kotlin 提供了 `Float` 和 `Double` 两种类型来表示带小数部分的数。

这两种类型都遵循 [IEEE 754 标准](https://en.wikipedia.org/wiki/IEEE_754)。`Float` 表示 _单精度_ 浮点数，`Double` 表示 _双精度_ 浮点数。

两种浮点类型的大小和精度如下表所示。

| 类型       | 大小（位） | 有效数字位数（二进制） | 指数位数 | 十进制有效数字位数 |
|----------|--------|------|------|-------|
| `Float`  | 32     | 24   | 8    | 6-7   |
| `Double` | 64     | 53   | 11   | 15-16 |


### 声明浮点值 {id="declare-floating-point-values"}

编写浮点字面量时，可以使用小数点（`.`）或指数记数法。

```kotlin
val pi = 3.14
val avogadro = 6.02214076e23
```

默认情况下，Kotlin 将浮点字面量推断为 `Double` 类型。要声明 `Float` 类型的值，请加上后缀 `f` 或 `F`。

```kotlin
val pi = 3.14 // Double
val eFloat = 2.7182817f // Float
```

> 如果 `Float` 字面量的精度超出 `Float` 能表示的范围，Kotlin 会对该值进行舍入。
>
{style="note"}

如果值可能为 `null`，请使用可空类型。

```kotlin
val maybeAbsent: Double? = null
```

## 算术运算 {id="arithmetic-operations"}

Kotlin 支持标准的算术运算符 `+`、`-`、`*`、`/` 和 `%`。

下面的示例展示了如何使用这些运算符进行常见的计算。

```kotlin
fun main() {
//sampleStart
    println(1 + 2) // 3
    println(2_500_000_000L - 1L) // 2499999999
    println(3.14 * 2.71) // 8.5094
    println(10.0 / 3) // 3.3333333333333335
//sampleEnd
}
```
{kotlin-runnable="true"}

结果的类型取决于操作数的类型。详情请参阅[](#mixed-numeric-expressions)。

> 可以在自定义数值类中重载这些运算符。
> 详情请参阅[运算符重载](operator-overloading.md)。
>
{style="tip"}

### 整数除法 {id="integer-division"}

两个整数相除时，结果始终是整数，小数部分会被舍去。

```kotlin
fun main() {
//sampleStart
    val intValue = 5 / 2
    println(intValue) // 2

    val longValue = 5L / 2
    println(longValue) // 2
//sampleEnd
}
```
{kotlin-runnable="true"}

要得到浮点结果，请确保至少有一个操作数的类型是 `Float` 或 `Double`。

```kotlin
fun main() {
//sampleStart
    val a = 5 / 2.0
    println(a) // 2.5

    val b = 5 / 2.toDouble()
    println(b) // 2.5
//sampleEnd
}
```
{kotlin-runnable="true"}

## 类型转换 {id="type-conversion"}

各种数值类型之间没有子类型关系。为了避免在不知情的情况下丢失数据或出现意外行为，Kotlin 要求显式转换类型。

例如，如果函数的形参类型是 `Double`，就不能直接传入 `Int` 或 `Float` 类型的值，必须先进行转换。

```kotlin
fun main() {
//sampleStart
    fun printDouble(x: Double) {
        print(x)
    }

    val x = 1.0
    val xInt = 1
    val xFloat = 1.0f
    val one: Double = 1 // Error: initializer type mismatch

    printDouble(x) // OK
    printDouble(xInt) // Error: argument type mismatch
    printDouble(xFloat) // Error: argument type mismatch
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}

各种数值类型都支持相互转换。要将数值转换为其他类型，请调用相应的显式转换函数。

* `toByte()`
* `toShort()`
* `toInt()`
* `toLong()`
* `toFloat()`
* `toDouble()`

例如，下面的代码将 `Int` 类型的值转换为 `Double` 类型。

```kotlin
fun main() {
//sampleStart
    val intValue: Int = 1
    val doubleValue = intValue.toDouble()
    
    println(doubleValue) // 1.0
//sampleEnd
}
```
{kotlin-runnable="true"}

将浮点值转换为整数类型时，小数部分会被舍去。

```kotlin
fun main() {
//sampleStart
    val d: Double = 1.5
    val l: Long = d.toLong()
    
    println(l) // 1
//sampleEnd
}
```
{kotlin-runnable="true"}

### 混合数值类型的表达式 {id="mixed-numeric-expressions"}

Kotlin 在赋值或传递函数实参时不支持隐式数值类型转换。不过，同一个算术表达式可以包含多种数值类型。此时，Kotlin 会根据操作数的类型确定结果类型，算术运算符会自动执行转换。

```kotlin
val intNumber: Int = 1
val longNumber: Long = 1000
val result = intNumber + longNumber // 1001, Long
```

如果目标变量的类型取值范围更小，直接赋值时编译器就会报错。

```kotlin
val intNumber: Int = 1
val longNumber: Long = 1000
val result: Int = intNumber + longNumber
// Error: Initializer type mismatch
```

### 整数字面量类型 {id="integer-literal-types"}

在类型推断过程中，Kotlin 会先将没有后缀的整数字面量视为一种特殊的[整数字面量类型（ILT）](https://kotlinlang.org/spec/type-system.html#integer-literal-types)，再根据上下文确定具体类型。

```kotlin
//sampleStart
fun List<Any>.log() {
    println(joinToString(" | ") { it::class.simpleName ?: "Unknown" })
}

fun main() {
    listOf(1, 2).log()
    // Int | Int
    
    listOf(1L, 2L).log()
    // Long | Long
    
    // Compiler interprets 1 as an ILT and resolves it to Long
    listOf(1, 2L).log()
    // Long | Long
    
    // .toInt() converts the literal to Int
    listOf(1.toInt(), 2L).log()
    // Int | Long
}
//sampleEnd
```
{kotlin-runnable="true"}

对于 `Int` 和 `Long`，这种类型推断尤其容易被忽略，因为同一个数值在运行时转成字符串后看起来完全一样。为避免混淆，可以指定预期类型或显式转换数值。

```kotlin
//sampleStart
fun List<Any>.log() {
    println(joinToString(" | ") { it::class.simpleName ?: "Unknown" })
}

fun main() {
    val longValues: List<Long> = listOf(1, 2L)
    longValues.log()
    // Long | Long

    val numberValues: List<Number> = listOf(1.toInt(), 2L)
    numberValues.log()
    // Int | Long
}
//sampleEnd
```
{kotlin-runnable="true"}

也可以显式指定类型，让编译器在推断结果与预期不符时报错。

```kotlin
fun main() {
//sampleStart
    val intValues: List<Int> = listOf(1, 2L)
    // Error: initializer type mismatch
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}

> 详细说明请参阅语言规范中的[整数字面量类型](https://kotlinlang.org/spec/type-system.html#integer-literal-types)。
>
{style="tip"}

## 数据溢出 {id="data-overflow"}

每种数值类型只能表示其取值范围内的值。

如果运算结果超出这个范围，就会发生溢出。将数值转换为取值范围更小的数值类型时，也可能无法保留原值。

即使代码能通过编译，这些行为也可能影响运行结果。

### 算术运算中的溢出 {id="overflow-in-operations"}

每种整数类型都有固定的取值范围。当算术运算的结果超出这个范围时，就会发生 _数据溢出_。

```kotlin
fun main(){
//sampleStart
    val intNumber: Int = 2147483647
    // Max Int value is 2147483647
    println(intNumber + 1) // -2147483648
//sampleEnd
}
```
{kotlin-runnable="true"}

在这个例子中，`Int` 的最大值加 1 后超出了取值范围，结果回绕到了 `Int` 的最小值。

> 发生整数溢出时，编译器不会自动报错。
>
{style="note"}

### 取负时的溢出 {id="overflow-in-negation"}

取负时也可能发生溢出。例如，`Int.MIN_VALUE` 的相反数是一个超出 `Int` 取值范围的正整数。

```kotlin
fun main(){
//sampleStart
    val min = Int.MIN_VALUE
    println(-min) // -2147483648
//sampleEnd
}
```
{kotlin-runnable="true"}

### 窄化转换 {id="narrowing-conversions"}

将数值转换为取值范围更小的整数类型时，转换后的数值可能与原值不同。

```kotlin
fun main() {
//sampleStart
    val large: Int = 130
    val narrowed: Byte = large.toByte()

    println(narrowed) // -126
//sampleEnd
}
```
{kotlin-runnable="true"}

浮点类型遵循 [IEEE 754 标准](https://en.wikipedia.org/wiki/IEEE_754)，因此运算结果过大时可能得到 `Infinity`（正无穷大）。

```kotlin
fun main() {
//sampleStart
    println(Double.MAX_VALUE * 2) // Infinity
//sampleEnd
}
```
{kotlin-runnable="true"}

## 位运算 {id="bitwise-operations"}

Kotlin 为 `Int` 和 `Long` 提供了 _位运算_，可以通过一组[中缀函数](functions.md#infix-notation)和 `inv()` 函数来执行。

```kotlin
fun main() {
//sampleStart
    val x = 1
    
    println(x shl 2) // 4
    println(x and 0x000FF000) // 0
//sampleEnd
}
```
{kotlin-runnable="true"}

Kotlin 支持以下位运算。

* `shl()` – 有符号左移
* `shr()` – 有符号右移
* `ushr()` – 无符号右移
* `and()` – 按位与
* `or()` – 按位或
* `xor()` – 按位异或
* `inv()` – 按位求反

## 浮点数比较 {id="floating-point-number-comparison"}

在 Kotlin 中，浮点数的比较方式取决于操作数的静态类型。

当操作数的静态类型为 `Float` 或 `Double` 时，对这些数及其构成的区间进行的运算遵循 [IEEE 754 浮点算术标准](https://en.wikipedia.org/wiki/IEEE_754)。

如果通过 `Any`、`Comparable<...>` 或 `Collection<T>` 等类型处理浮点数，操作数的静态类型可能并非浮点类型。此时，Kotlin 会使用 `Float` 和 `Double` 各自实现的 `equals()` 和 `compareTo()` 方法。

这种情况下，比较结果有以下特点。

* `NaN` 等于自身。
* `NaN` 大于其他任何值，包括 `POSITIVE_INFINITY`（正无穷大）。
* `-0.0` 小于 `0.0`。

下面的示例对比了静态类型为浮点类型和静态类型为 `Any` 时的比较结果。

```kotlin
//sampleStart
fun generalizedEquals(a: Any, b: Any): Boolean {
    return a == b
}

fun main() {
    // Operands statically typed as floating-point numbers
    println(Double.NaN == Double.NaN) // false
    println(0.0 == -0.0) // true

    // Operands used through a non-floating-point static type
    println(generalizedEquals(Double.NaN, Double.NaN)) // true
    println(generalizedEquals(0.0, -0.0)) // false
}
//sampleEnd
```
{kotlin-runnable="true" id="kotlin-numbers-floating-comp"}

## JVM 上的数字装箱与缓存 {id="boxing-and-caching-numbers-on-the-jvm"}

在 JVM 上，非空数值通常以 `int`、`long` 或 `double` 等基本类型存储。使用[泛型](generics.md)或 `Int?` 等可空数值类型时，数值会被装箱为对象。

JVM 会缓存较小数值对应的装箱对象，以[优化内存使用](https://docs.oracle.com/javase/specs/jls/se22/html/jls-5.html#jls-5.1.7)。因此，两个相同的数值装箱后可能[引用相等](equality.md#referential-equality)。

例如，JVM 会缓存 `-128` 到 `127` 范围内的 `Integer` 对象，因此以下代码会输出 `true`。

```kotlin
fun main() {
//sampleStart
    val score: Int = 100
    val savedScore: Int? = score
    val displayedScore: Int? = score
    
    println(savedScore === displayedScore) // true
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}

对于超出缓存范围的数值，每次装箱都会得到不同的对象。即使这些对象[结构相等](equality.md#structural-equality)，它们的引用也不相等。因此，比较数值时应使用 `==`。

```kotlin
fun main() {
//sampleStart
    val score: Int = 10000
    val savedScore: Int? = score
    val displayedScore: Int? = score

    println(savedScore === displayedScore) // false
    println(savedScore == displayedScore) // true
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}