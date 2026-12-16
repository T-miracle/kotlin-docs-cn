[//]: # (title: 数组)
<web-summary>了解如何在 Kotlin 中创建数组、访问和修改数组元素，以及如何比较和转换数组。</web-summary>

数组是一种长度固定的数据结构，按顺序存储指定类型或其子类型的值。你可以通过索引访问数组元素。

Kotlin 提供了 [`Array<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-array/) 类和[原始类型数组](#原始类型数组)。

## 何时使用数组 {id=when-to-use-arrays}

如果需要与 Java API 互操作，或有特殊的底层需求，例如对性能的要求高于一般应用程序，或需要构建自定义数据结构，可以使用数组。

大多数情况下，建议优先使用[集合](collections-overview.md)。下表列出了数组和集合的主要区别。

| 特性 | 数组 | 集合 |
|---|---|---|
| 大小 | 固定 | 取决于集合类型 |
| 是否有只读形式 | 没有，元素始终可修改 | 有，例如 `List` 和 `Set` |
| 添加和移除元素 | 不直接支持。<br/>需要分配新数组并复制元素 | 可变集合支持 |
| 能否用 `==` 判断结构相等 | 不能，`==` 比较的是引用。<br/>请使用 [`.contentEquals()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/content-equals.html) | 能 |
| 原始类型的值 | 原始类型数组直接存储值，<br/>无需装箱 | 通常需要装箱 |
| 与 Java 互操作 | 映射到 `T[]` | 映射到 `java.util.List` 和<br/> `java.util.Set` 等类型 |
| 函数式过滤和<br/>转换操作 | 支持的操作有限 | 支持的操作丰富 |

了解如何[将数组转换为集合](#convert-to-collections)。

## 创建数组

可以通过以下两种方式创建数组。

* 使用 [`arrayOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/array-of.html)、[`arrayOfNulls()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/array-of-nulls.html#kotlin$arrayOfNulls(kotlin.Int))
  或 [`emptyArray()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/empty-array.html) 函数。
* 使用 `Array` 构造函数。

> 用 `val` 声明数组变量只能防止对变量重新赋值。
> 无论使用 `val` 还是 `var`，都可以修改数组元素。两者的区别仅在于能否更改变量指向的数组。
> 如果需要只读视图，请使用[集合](collections-overview.md)。
>
{style="note"}

### 用已知的值创建数组 {id=array-with-values}

如果已知各个元素的值，可以使用 [`arrayOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/array-of.html) 函数创建数组。
Kotlin 会自动推断元素类型。

```kotlin
fun main() {
//sampleStart
    val simpleArray = arrayOf(1, 2, 3) // Array<Int>
    println(simpleArray.joinToString())
    // 1, 2, 3
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-simple-array-kotlin"}

### 空数组 {id=empty-array}

要创建不含任何元素的数组，请使用 [`emptyArray()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/empty-array.html) 函数。
可以在赋值符号的左侧或右侧指定元素类型。

```kotlin
val emptyArrayRight = emptyArray<String>()
val emptyArrayLeft: Array<String> = emptyArray()
```

了解[如何向数组添加元素](#add-and-remove-elements)。

### 元素均为 null 的数组 {id=array-with-nulls}

要创建指定长度且所有元素均为 `null` 的数组，
请使用 [`arrayOfNulls()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/array-of-nulls.html#kotlin$arrayOfNulls(kotlin.Int)) 函数。

```kotlin
fun main() {
//sampleStart
    val nullArray: Array<Int?> = arrayOfNulls(3)
    println(nullArray.joinToString())
    // null, null, null
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-null-array-kotlin"}

### 数组构造函数 {id=array-constructor}

`Array` 构造函数接收两个参数，分别是数组长度和一个根据索引返回元素值的函数。

```kotlin
fun main() {
//sampleStart
    val zeroes = Array<Int>(3) { 0 }
    println(zeroes.joinToString())
    // 0, 0, 0

    val squares = Array(5) { i -> i * i }
    println(squares.joinToString())
    // 0, 1, 4, 9, 16
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-array-constructor-kotlin"}

### 嵌套数组

要创建嵌套数组或多维数组，可以将数组作为另一个数组的元素。
各个内层数组的类型和长度可以不同。

```kotlin
fun main() {
//sampleStart
    // 创建一个二维数组
    val twoDArray = Array(2) { Array<Int>(2) { 0 } }
    println(twoDArray.contentDeepToString())
    // [[0, 0], [0, 0]]

    // 创建一个三维数组
    val threeDArray = Array(3) { Array(3) { Array<Int>(3) { 0 } } }
    println(threeDArray.contentDeepToString())
    // [[[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[0, 0, 0], [0, 0, 0], [0, 0, 0]]]
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-multidimensional-array-kotlin"}

### 原始类型数组 {id=原始类型数组}

如果用 `Array` 类存储原始类型的值，编译器会将这些值装箱为对象。
要避免装箱开销，可以使用专门的原始类型数组。
这些数组类型不继承 [`Array<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-array/) 类，但提供了类似的函数和属性。

| Kotlin 类型 | 对应的 Java 类型 |
|-----------------------------------------------------------------------------------------|-----------------|
| [`BooleanArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-boolean-array/)   | `boolean[]`     |
| [`ByteArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-byte-array/)         | `byte[]`        |
| [`CharArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-char-array/)         | `char[]`        |
| [`DoubleArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-double-array/)     | `double[]`      |
| [`FloatArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-float-array/)       | `float[]`       |
| [`IntArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-int-array/)           | `int[]`         |
| [`LongArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-long-array/)         | `long[]`        |
| [`ShortArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-short-array/)       | `short[]`       |

> Kotlin 没有专门的 `StringArray` 类型，因为 `String` 不属于原始类型。
> 要创建字符串数组，可以使用 [`arrayOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/array-of.html) 让编译器推断元素类型，也可以用 `arrayOf<String>()` 显式指定类型。
>
{style="note"}

可以通过以下两种方式创建原始类型数组。

* 使用构造函数。

  ```kotlin
  fun main() {
  //sampleStart
      // Creates an Int array of size 5 with the values initialized to zero
      val primitiveTypeArray = IntArray(5)
      println(primitiveTypeArray.joinToString())
      // 0, 0, 0, 0, 0

      // Creates an Int array and takes an initializer function
      val squares = IntArray(5) { i -> i * i }
      println(squares.joinToString())
      // 0, 1, 4, 9, 16
  //sampleEnd
  }
  ```
  {kotlin-runnable="true" id="arrays-primitive-type-array-kotlin"}

* 使用工厂函数。

  ```kotlin
  fun main() {
  //sampleStart
      // Creates an Int array with 5 elements
      val numbers = intArrayOf(1, 2, 3, 4, 5)
      println(numbers.joinToString())
      // 1, 2, 3, 4, 5

      // Creates a Char array with 3 elements
      val characters = charArrayOf('K', 't', 'l')
      println(characters.joinToString())
      // K, t, l

      // Creates a Double array with 3 elements
      val doubles = doubleArrayOf(0.22, 4.16, 0.5)
      println(doubles.joinToString())
      // 0.22, 4.16, 0.5
  //sampleEnd
  }
  ```
  {kotlin-runnable="true"}

> 要将原始类型数组转换为对象数组，请使用 [`.toTypedArray()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-typed-array.html) 函数。
>
> 要将对象数组转换为原始类型数组，请使用 [`.toBooleanArray()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-boolean-array.html)、
> [`.toByteArray()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-byte-array.html)、[`.toCharArray()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-char-array.html) 等函数。
>
{style="note"}

## 数组操作 {id=使用数组进行操作}

数组和集合支持许多相同的操作，包括遍历、查找、排序和转换。
在 Kotlin 中，你可以用数组向函数传递可变数量的实参，也可以直接操作数组。
下表列出了常用的属性和函数。

| 成员 | 返回值 |
|---|---|
| [`size`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-array/size.html) | 元素个数 |
| [`indices`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/indices.html) | 有效索引的范围 |
| [`lastIndex`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/last-index.html) | 最后一个元素的索引，空数组为 `-1` |
| [`first()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/first.html) 和 [`last()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/last.html) | 分别返回首个和末尾元素 |
| [`isEmpty()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/is-empty.html) 和 [`isNotEmpty()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/is-not-empty.html) | 分别在数组为空和非空时返回 `true` |
| [`contains()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/contains.html) | 数组包含指定元素时返回 `true` |

> 有关数组属性和函数的详细信息，请参阅 [API 参考](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-array/)。
>
{style="tip"}

本节介绍一些最常用的数组操作。

### 访问和修改元素

要访问或修改数组中的元素，请使用[索引访问操作符](operator-overloading.md#indexed-access-operator)（`[]`）。

```kotlin
fun main() {
//sampleStart
    val simpleArray = arrayOf(1, 2, 3)
    val twoDArray = Array(2) { Array<Int>(2) { 0 } }

    // 访问元素并修改它
    simpleArray[0] = 10
    twoDArray[0][0] = 2

    // 打印修改后的元素
    println(simpleArray[0])
    // 10
    println(twoDArray[0][0])
    // 2
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-access-array-kotlin"}

> 在 JVM 上，如果访问的索引超出数组范围，Kotlin 会在运行时抛出 `ArrayIndexOutOfBoundsException`。
>
{style="note"}

也可以使用 [`fill(element, fromIndex, toIndex)`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/fill.html) 函数原地替换指定范围内的元素。
该范围包含起始索引 `fromIndex`，不包含结束索引 `toIndex`。

```kotlin
fun main() {
//sampleStart
    val arr = IntArray(3)
    println(arr.joinToString())
    // 0, 0, 0

   arr.fill(1)
   println(arr.joinToString())
   // 1, 1, 1

   arr.fill(0, 0, 2)
   println(arr.joinToString())
   // 0, 0, 1
//sampleEnd
}
```
{kotlin-runnable="true"}

在 Kotlin 中，数组具有_不变性_。这意味着 `Array<String>` 不是 `Array<Any>` 的子类型。
这样可以避免运行时类型错误。要表达协变，可以使用 `Array<out Any>`
[类型投影](generics.md#type-projections)。

```kotlin
fun main() {
//sampleStart
    fun printArr(arr: Array<out Any>) {
        for (item in arr) print("$item, ")
    }

    printArr(arrayOf("k", "t", "n"))
    // k, t, n,
//sampleEnd
}
```
{kotlin-runnable="true"}

### 添加和移除元素 {id=add-and-remove-elements}

数组的长度固定，因此不支持 `.add()` 和 `.remove()` 函数。要添加或移除元素，
需要创建新数组。可以使用以下方法。

* 使用 [`.copyOf`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/copy-of.html) 函数。指定较小的长度会截去末尾的元素，指定较大的长度则会在末尾补入默认值。

  ```kotlin
  fun main() {
  //sampleStart
      var arr = intArrayOf(0, 1, 2)

      arr = arr.copyOf(arr.size + 1)
      println(arr.joinToString())
      // 0, 1, 2, 0

      arr[arr.lastIndex] = 3
      println(arr.joinToString())
      // 0, 1, 2, 3
  //sampleEnd
  }
  ```
  {kotlin-runnable="true"}

* 使用 `+` 或 `+=` 操作符追加元素。

  ```kotlin
  fun main() {
  //sampleStart
      var arr = intArrayOf(0, 1, 2)

      arr += 3
      println(arr.joinToString())
      // 0, 1, 2, 3

      arr = arr + intArrayOf(4, 5)
      println(arr.joinToString())
      // 0, 1, 2, 3, 4, 5
  //sampleEnd
  }
  ```
  {kotlin-runnable="true"}

> 如果需要频繁添加或移除元素，
> 建议使用[可变集合](collections-overview.md#read-only-and-mutable-collections)。
>
{style="tip"}

### 比较数组 {id=compare-arrays}

要判断两个数组的元素及其顺序是否相同，请使用 [`.contentEquals()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/content-equals.html) 函数。
对于嵌套数组，可以使用 [`.contentDeepEquals()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/content-deep-equals.html) 函数递归比较内层数组的内容。

```kotlin
fun main() {
//sampleStart
    val simpleArray = arrayOf(1, 2, 3)
    val anotherArray = arrayOf(1, 2, 3)

    // 比较数组的内容
    println(simpleArray.contentEquals(anotherArray))
    // true

    // 使用中缀表示法，在元素更改后比较数组的内容
    simpleArray[0] = 10
    println(simpleArray contentEquals anotherArray)
    // false
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-compare-array-kotlin"}

> 请勿使用相等（`==`）和不等（`!=`）[操作符](equality.md#structural-equality)比较数组的内容。
> 对于数组，这两个操作符判断的是两个变量是否指向同一个对象。
>
> 如需了解 Kotlin 数组采用这种行为的原因，请参阅这篇[博客文章](https://blog.jetbrains.com/kotlin/2015/09/feedback-request-limitations-on-data-classes/#Appendix.Comparingarrays)。
>
{style="warning"}

### 转换数组

Kotlin 提供了许多实用的数组转换函数，本节将介绍其中几个。
完整列表请参阅 [API 参考](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-array/)。

#### 求和

要计算数组中所有元素的总和，请使用 [`.sum()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sum.html) 函数。

```kotlin
fun main() {
//sampleStart
    val sumArray = arrayOf(1, 2, 3)
    println(sumArray.sum())
    // 6
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-sum-array-kotlin"}

> `.sum()` 函数仅适用于元素为 `Int` 等[数值类型](numbers.md)的数组。
>
{style="note"}

#### 排序和随机打乱顺序 {id=sort-and-shuffle}

使用 [`.sort()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/sort.html) 函数可以按元素的自然顺序对数组进行排序，
使用 [`.shuffle()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/shuffle.html) 函数则可以随机打乱元素的顺序。

```kotlin
fun main() {
//sampleStart
    val simpleArray = arrayOf(1, 2, 3)

    // Randomly shuffles elements
    simpleArray.shuffle()
    println(simpleArray.joinToString())

    // Sorts elements
    simpleArray.sort()
    println(simpleArray.joinToString())
    // 1, 2, 3
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-shuffle-array-kotlin"}

如果想得到排序后的新数组并保留原数组不变，
请使用 [`.sortedArray()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/sorted-array.html) 函数。

### 向函数传递可变数量的参数 {id=pass-variable-number-of-arguments-to-a-function}

在 Kotlin 中，通过 [`vararg`](functions.md#可变参数数量varargs) 形参可以向函数传递可变数量的实参。
这在无法预先确定实参数量时尤其有用，例如格式化消息或构建 SQL 查询时。

如果要把数组中的元素传给带有可变参数的函数，请使用_展开操作符_（`*`）。
它会将数组中的每个元素作为单独的实参传给函数。

```kotlin
fun main() {
    val lettersArray = arrayOf("c", "d")
    printAllStrings("a", "b", *lettersArray)
    // abcd
}

fun printAllStrings(vararg strings: String) {
    for (string in strings) {
        print(string)
    }
}
```
{kotlin-runnable="true" id="arrays-vararg-array-kotlin"}

详情请参阅[可变数量的参数（varargs）](functions.md#可变参数数量varargs)。

## 转换为集合 {id=convert-to-collections}

如果有些 API 使用数组，有些使用集合，就可能需要在两者之间进行转换。
要将数组转换为集合，可以使用 [`.toList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-list.html)、[`.toSet()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-set.html) 和 [`.toMap()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-map.html) 函数。
这些函数会将数组中的元素复制到独立的集合中。
之后替换原数组中的元素不会影响该集合。

### 转换为 List 或 Set {id=convert-to-list-or-set}

要将数组转换为 `List` 或 `Set`，请分别使用 [`.toList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-list.html)
和 [`.toSet()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-set.html) 函数。

```kotlin
fun main() {
//sampleStart
    val simpleArray = arrayOf("a", "b", "c", "c")

    // 转换为 Set
    println(simpleArray.toSet())
    // [a, b, c]

    // 转换为 List
    println(simpleArray.toList())
    // [a, b, c, c]
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-convert-list-set-kotlin"}

除非能确定原数组不会被修改，也不会与其他代码共享，
否则请避免使用 [`.asList()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/as-list.html)
及相关的 `as*` 函数。这些函数只封装原数组，不会复制元素。
因此，对原数组的修改会反映在列表中，反之亦然。

```kotlin
fun main() {
//sampleStart
    val simpleArray = arrayOf("a", "b", "c")

    val list = simpleArray.asList()
    simpleArray[0] = "d"
    println(list)
    // [d, b, c]
//sampleEnd
}
```
{kotlin-runnable="true"}

### 转换为 Map {id=convert-to-map}

要将数组转换为 `Map`，请使用 [`.toMap()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-map.html) 函数。

只有元素类型为 [`Pair<K,V>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-pair/) 的数组才能通过该函数转换为 `Map`。
每个 `Pair` 实例的第一个分量用作键，第二个分量用作值。
如果同一个键出现多次，则采用最后一次出现时对应的值。

以下示例使用[中缀表示法](functions.md#infix-notation)
调用 [`.to`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/to.html) 函数来创建 `Pair` 实例。

```kotlin
fun main() {
//sampleStart
    val pairArray = arrayOf("apple" to 120, "banana" to 150, "cherry" to 90, "apple" to 140)

    // Converts to a Map
    // Fruits are keys, calorie numbers are values
    // The latest "apple" value overwrites the first one
    println(pairArray.toMap())
    // {apple=140, banana=150, cherry=90}
//sampleEnd
}
```
{kotlin-runnable="true" id="arrays-convert-map-kotlin"}

## 下一步 {id=下一步是什么}

* 阅读[集合概览](collections-overview.md)，了解为什么在大多数情况下建议优先使用集合。
* 了解其他[基本类型](types-overview.md)。
* 如果你是 Java 开发者，请阅读[从 Java 迁移到 Kotlin 的集合指南](java-to-kotlin-collections-guide.md)。
