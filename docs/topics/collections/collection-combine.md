[//]: # (title: 组合集合)

Kotlin 提供了添加和移除集合元素以及合并集合的运算符和函数。这些操作会返回新的只读集合，原集合保持不变。

对于可变集合，也可以直接在原集合中添加或移除元素。详情请参阅[](collection-write.md)。

## 添加和移除元素 {id="add-and-remove-elements"}

在 Kotlin 中，可以使用 [`plus`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/plus.html)（`+`）和 [`minus`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/minus.html)（`-`）运算符添加或移除集合元素。第一个操作数是集合，第二个操作数可以是单个元素，也可以是另一个集合。两个运算符都会返回新的只读集合。

* `plus` 返回的集合包含原集合中的元素，以及第二个操作数指定的一个或多个元素。
* `minus` 返回移除指定元素后的集合。如果第二个操作数是单个元素，只移除第一次出现的匹配项。如果第二个操作数是集合，则移除原集合中与该集合中任一元素相等的所有元素。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    val plusList = numbers + "five"
    val minusList = numbers - listOf("three", "four")

    println(plusList)
    // [one, two, three, four, five]

    println(minusList)
    // [one, two]
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

对集合还可以使用[复合赋值运算符](operator-overloading.md#augmented-assignments) [`plusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/plus-assign.html)（`+=`）和 [`minusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/minus-assign.html)（`-=`）。

* 如果用 `var` 声明的变量存储只读集合，这些运算符会调用 `plus` 或 `minus`，再将结果集合赋回该变量。
* 如果用 `val` 声明的变量存储可变集合，这些运算符会调用 `plusAssign` 或 `minusAssign` 就地修改集合。

有关映射的 `plus` 和 `minus` 运算符，请参阅[映射特有的操作](map-operations.md)。

## 合并两个集合 {id="merge-two-collections"}

使用 [`union()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/union.html) 函数可以求两个集合的并集。它返回一个 `Set`，包含两个集合中所有不重复的元素。也可以使用中缀表示法 `a union b`。

结果保留第一个集合的迭代顺序，然后按第二个集合的迭代顺序追加尚未出现的元素。

```kotlin
fun main() {
//sampleStart
    val numbers = setOf("one", "two", "three")

    // Swapping the collections changes the result's iteration order
    println(numbers union setOf("four", "five"))
    // [one, two, three, four, five]
    println(setOf("four", "five") union numbers)
    // [four, five, one, two, three]
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

## 求两个集合的交集 {id="find-the-intersection-of-two-collections"}

要找出两个集合共有的元素（即交集），请使用 [`intersect()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/intersect.html)。
要找出仅在第一个集合中出现的元素（即差集），请使用 [`subtract()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/subtract.html)。

两个函数都返回 `Set`，也都支持中缀表示法（`a intersect b` 和 `a subtract b`）。

```kotlin
fun main() {
//sampleStart
    val numbers = setOf("one", "two", "three")

    // Finds elements present in both collections
    println(numbers intersect setOf("two", "one"))
    // [one, two]

    // Excludes elements present in the second collection
    println(numbers subtract setOf("three", "four"))
    // [one, two]

    // Reordering the second collection doesn't change the result
    println(numbers subtract setOf("four", "three"))
    // [one, two]
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

## 查找仅在一个集合中出现的元素 {id="find-elements-present-in-only-one-collection"}

要找出两个集合中仅属于其中一个集合的元素，可以分别求出两个方向的差集，再用 `union()` 合并结果。这种运算称为 _对称差_，返回一个 `Set`。

```kotlin
fun main() {
//sampleStart
    val numbers = setOf("one", "two", "three")
    val numbers2 = setOf("three", "four")

    // Combines the differences in both directions
    println((numbers - numbers2) union (numbers2 - numbers))
    // [one, two, four]
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}