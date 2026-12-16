[//]: # (title: 获取单个元素)

Kotlin 提供了一组从集合中获取单个元素的函数。本页介绍的函数既适用于列表，也适用于集。

根据[列表的定义](collections-overview.md)，列表是有序的集合，因此可以通过位置引用列表中的每个元素。除了本页介绍的函数，列表还提供了更多按索引获取和查找元素的方法。详情请参阅[列表特有的操作](list-operations.md)。

根据[集的定义](collections-overview.md)，`Set` 接口不保证元素顺序。不过，具体实现仍会按某种顺序遍历元素。例如，`LinkedHashSet` 按插入顺序遍历，`SortedSet` 可以按自然顺序遍历。即使迭代顺序未知，依赖元素位置的函数也能返回结果，但如果不了解具体实现，调用方就无法预测这些结果。

## 按位置获取 {id="retrieve-by-position"}

使用 [`elementAt()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/element-at.html) 可以获取指定位置的元素。传入一个整数作为位置，就能得到该位置上的元素。第一个元素的位置为 `0`，最后一个为 `size - 1`。

如果集合不支持按索引访问，或无法通过静态类型确定它是否支持按索引访问，`elementAt()` 就很有用。对于 `List`，更惯用的写法是使用[索引访问运算符](list-operations.md#retrieve-elements-by-index)（`get()` 或 `[]`）。

```kotlin

fun main() {
//sampleStart
    val numbers = linkedSetOf("one", "two", "three", "four", "five")
    println(numbers.elementAt(3))

    val numbersSortedSet = sortedSetOf("one", "two", "three", "four")
    println(numbersSortedSet.elementAt(0)) // elements are stored in the ascending order
//sampleEnd
}
```
{kotlin-runnable="true"}

还可以通过 [`first()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first.html) 和 [`last()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/last.html) 分别获取集合的第一个和最后一个元素。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five")
    println(numbers.first())
    println(numbers.last())
//sampleEnd
}
```
{kotlin-runnable="true"}

为了避免位置越界时抛出异常，可以使用 `elementAt()` 的以下安全版本。

* [`elementAtOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/element-at-or-null.html) 在指定位置越界时返回 `null`。
* [`elementAtOrElse()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/element-at-or-else.html) 额外接收一个 Lambda 表达式，其参数类型为 `Int`，返回类型为集合的元素类型。指定位置越界时，函数会把该位置传给 Lambda 表达式，并返回它的计算结果。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five")
    println(numbers.elementAtOrNull(5))
    println(numbers.elementAtOrElse(5) { index -> "The value for index $index is undefined"})
//sampleEnd
}
```
{kotlin-runnable="true"}

## 按条件获取 {id="retrieve-by-condition"}

[`first()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first.html) 和 [`last()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/last.html) 也可以用来查找满足指定谓词的元素。传入谓词时，`first()` 返回第一个使谓词返回 `true` 的元素，`last()` 返回最后一个满足条件的元素。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five", "six")
    println(numbers.first { it.length > 3 })
    println(numbers.last { it.startsWith("f") })
//sampleEnd
}
```
{kotlin-runnable="true"}

如果没有匹配的元素，两个函数都会抛出异常。要在这种情况下得到 `null`，可以改用 [`firstOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first-or-null.html) 和 [`lastOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/last-or-null.html)。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five", "six")
    println(numbers.firstOrNull { it.length > 6 })
//sampleEnd
}
```
{kotlin-runnable="true"}

如果以下别名更符合使用场景，也可以使用它们。

* 用 [`find()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/find.html) 代替 `firstOrNull()`。
* 用 [`findLast()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/find-last.html) 代替 `lastOrNull()`。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf(1, 2, 3, 4)
    println(numbers.find { it % 2 == 0 })
    println(numbers.findLast { it % 2 == 0 })
//sampleEnd
}
```
{kotlin-runnable="true"}

## 使用选择器获取 {id="retrieve-with-selector"}

如果需要先映射元素再获取结果，可以使用 [`firstNotNullOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first-not-null-of.html)。它将以下两个步骤合并为一次操作。
- 依次用选择器函数映射集合元素。
- 找到第一个非空结果后立即返回。

如果所有结果都为 `null`，`firstNotNullOf()` 会抛出 `NoSuchElementException`。要在这种情况下返回 `null`，请使用 [`firstNotNullOfOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first-not-null-of-or-null.html)。

```kotlin
fun main() {
//sampleStart
    val list = listOf<Any>(0, "true", false)
    // Converts each element to string and returns the first one that has required length
    val longEnough = list.firstNotNullOf { item -> item.toString().takeIf { it.length >= 4 } }
    println(longEnough)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

## 随机获取元素 {id="random-element"}

要从集合中随机获取一个元素，请调用 [`random()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/random.html)。可以不传参数，也可以传入一个 [`Random`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.random/-random/index.html) 对象作为随机数源。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf(1, 2, 3, 4)
    println(numbers.random())
//sampleEnd
}
```
{kotlin-runnable="true"}

对空集合调用 `random()` 会抛出异常。如果希望返回 `null`，请使用 [`randomOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/random-or-null.html)。

## 检查元素是否存在 {id="check-element-existence"}

要检查集合是否包含某个元素，请使用 [`contains()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/contains.html)。如果集合中有元素与实参通过 `equals()` 比较相等，函数就返回 `true`。也可以用 `in` 运算符调用 `contains()`。

要一次检查多个元素是否都在集合中，可以调用 [`containsAll()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/contains-all.html)，将包含这些元素的集合作为实参传入。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five", "six")
    println(numbers.contains("four"))
    println("zero" in numbers)

    println(numbers.containsAll(listOf("four", "two")))
    println(numbers.containsAll(listOf("one", "zero")))
//sampleEnd
}
```
{kotlin-runnable="true"}

还可以调用 [`isEmpty()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/is-empty.html) 或 [`isNotEmpty()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/is-not-empty.html) 检查集合是否为空。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five", "six")
    println(numbers.isEmpty())
    println(numbers.isNotEmpty())

    val empty = emptyList<String>()
    println(empty.isEmpty())
    println(empty.isNotEmpty())
//sampleEnd
}
```
{kotlin-runnable="true"}
