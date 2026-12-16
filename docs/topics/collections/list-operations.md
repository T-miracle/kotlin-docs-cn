[//]: # (title: 列表特有的操作)

[列表（List）](collection-types.md#list)是 Kotlin 中最常用的内置集合类型。它支持通过索引访问元素，并在此基础上提供了一系列专用操作。

## 按索引获取元素 {id="retrieve-elements-by-index"}

列表支持 `elementAt()`、`first()`、`last()` 等所有通用的元素获取操作，详见[获取单个元素](collection-elements.md)。列表还支持按索引访问元素。最简单的读取方式是将索引传给 [`get()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/get.html) 函数，或使用简写形式 `[index]`。

如果索引为负数或大于等于列表大小，就会抛出异常。可以使用以下两个函数来避免这种异常。

* [`getOrElse()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/get-or-else.html) 允许传入一个函数，在索引越界时用它计算要返回的默认值。
* [`getOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/get-or-null.html) 在索引越界时返回 `null`。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf(1, 2, 3, 4)
    println(numbers.get(0))
    println(numbers[0])
    //numbers.get(5)                         // exception!
    println(numbers.getOrNull(5))             // null
    println(numbers.getOrElse(5, {it}))        // 5
//sampleEnd
}
```
{kotlin-runnable="true"}

## 获取列表的一部分 {id="retrieve-list-parts"}

除了[获取集合的一部分](collection-parts.md)中介绍的通用操作，列表还提供了 [`subList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/sub-list.html) 函数。它以列表的形式返回指定范围的视图。在原列表中替换该范围内的元素，之前创建的子列表也会反映这一变化，反之亦然。

```kotlin

fun main() {
//sampleStart
    val numbers = (0..13).toList()
    println(numbers.subList(3, 6))
//sampleEnd
}
```
{kotlin-runnable="true"}

## 查找元素的位置 {id="find-element-positions"}

### 线性查找 {id="linear-search"}

在任何列表中，都可以使用 [`indexOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/index-of.html) 和 [`lastIndexOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/last-index-of.html) 分别查找与指定实参相等的元素第一次和最后一次出现的位置。如果没有这样的元素，两个函数都会返回 `-1`。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf(1, 2, 3, 4, 2, 5)
    println(numbers.indexOf(2))
    println(numbers.lastIndexOf(2))
//sampleEnd
}
```
{kotlin-runnable="true"}

还有两个函数可以接收谓词来查找符合条件的元素。

* [`indexOfFirst()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/index-of-first.html) 返回第一个匹配元素的索引。如果没有匹配项，则返回 `-1`。
* [`indexOfLast()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/index-of-last.html) 返回最后一个匹配元素的索引。如果没有匹配项，则返回 `-1`。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 3, 4)
    println(numbers.indexOfFirst { it > 2})
    println(numbers.indexOfLast { it % 2 == 1})
//sampleEnd
}
```
{kotlin-runnable="true"}

### 在有序列表中进行二分查找 {id="binary-search-in-sorted-lists"}

在列表中还可以使用[二分查找](https://en.wikipedia.org/wiki/Binary_search_algorithm)。它通常比其他内置查找函数快得多，前提是列表已经按自然顺序或参数指定的顺序升序[排列](collection-ordering.md)。否则，查找结果未定义。

要在有序列表中查找元素，请将目标值传给 [`binarySearch()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/binary-search.html)。如果找到该元素，函数会返回它的索引。如果有多个相等的元素，可能返回其中任何一个的索引。如果没有找到，函数会返回 `(-insertionPoint - 1)`，其中 `insertionPoint` 是插入该元素后仍能保持列表有序的插入位置索引。

还可以指定要查找的索引范围，让函数只在指定范围内搜索。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "four")
    numbers.sort()
    println(numbers)
    println(numbers.binarySearch("two"))  // 3
    println(numbers.binarySearch("z")) // -5
    println(numbers.binarySearch("two", 0, 2))  // -3
//sampleEnd
}
```
{kotlin-runnable="true"}

#### 使用比较器进行二分查找 {id="comparator-binary-search"}

如果列表元素没有实现 `Comparable`，二分查找时就需要提供一个 [`Comparator`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-comparator/)。列表必须事先按这个比较器规定的顺序升序排列。

```kotlin

data class Product(val name: String, val price: Double)

fun main() {
//sampleStart
    val productList = listOf(
        Product("WebStorm", 49.0),
        Product("AppCode", 99.0),
        Product("DotTrace", 129.0),
        Product("ReSharper", 149.0))

    println(productList.binarySearch(Product("AppCode", 99.0), compareBy<Product> { it.price }.thenBy { it.name }))
//sampleEnd
}
```
{kotlin-runnable="true"}

上例中的列表由未实现 `Comparable` 的 `Product` 实例组成。`Comparator` 规定，如果商品 `p1` 的价格低于 `p2`，那么 `p1` 排在 `p2` 前面。列表按价格升序排列后，就可以调用 `binarySearch()` 查找指定 `Product` 的索引。

如果列表采用不同于自然顺序的排列方式，例如对字符串进行不区分大小写的排序，自定义比较器也很有用。

```kotlin

fun main() {
//sampleStart
    val colors = listOf("Blue", "green", "ORANGE", "Red", "yellow")
    println(colors.binarySearch("RED", String.CASE_INSENSITIVE_ORDER)) // 3
//sampleEnd
}
```
{kotlin-runnable="true"}

#### 使用比较函数进行二分查找 {id="comparison-binary-search"}

使用 _比较函数_ 进行二分查找时，无需显式提供目标值。比较函数将列表元素映射为 `Int` 值，查找的目标是使函数返回零的元素。列表必须按比较函数的返回值升序排列，即从前往后，返回值不能减小。

```kotlin

import kotlin.math.sign
//sampleStart
data class Product(val name: String, val price: Double)

fun priceComparison(product: Product, price: Double) = sign(product.price - price).toInt()

fun main() {
    val productList = listOf(
        Product("WebStorm", 49.0),
        Product("AppCode", 99.0),
        Product("DotTrace", 129.0),
        Product("ReSharper", 149.0))

    println(productList.binarySearch { priceComparison(it, 99.0) })
}
//sampleEnd
```
{kotlin-runnable="true"}

无论使用比较器还是比较函数，都可以只在列表的指定范围内进行二分查找。

## 列表写操作 {id="list-write-operations"}

除了[集合写操作](collection-write.md)中介绍的通用操作，[可变列表](collections-overview.md#read-only-and-mutable-collections)还支持通过索引访问元素的专用写操作。

### 添加 {id="add"}

要在列表的指定位置插入元素，请调用 [`add()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-list/add.html) 或 [`addAll()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/add-all.html)，将插入位置作为额外的实参传入。原列表中从该位置开始的元素都会向右移动。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf("one", "five", "six")
    numbers.add(1, "two")
    numbers.addAll(2, listOf("three", "four"))
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

### 更新 {id="update"}

要替换指定位置的元素，可以使用 [`set()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-list/set.html) 或对应的运算符形式 `[]`。`set()` 不会改变其他元素的索引。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf("one", "five", "three")
    numbers[1] =  "two"
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

[`fill()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/fill.html) 将列表中的所有元素替换为指定值。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 3, 4)
    numbers.fill(3)
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

### 移除 {id="remove"}

要移除列表中指定位置的元素，请将该位置的索引传给 [`removeAt()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-list/remove-at.html)。移除后，后续所有元素的索引都会减一。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 3, 4, 3)
    numbers.removeAt(1)
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

### 排序 {id="sort"}

[集合排序](collection-ordering.md)介绍了如何按指定顺序获取集合元素。对于可变列表，标准库提供了类似的扩展函数来就地排序，直接改变原列表中的元素顺序。

就地排序函数与适用于只读列表的函数名称相似，只是少了 `ed` 或 `d` 后缀。

* 所有排序函数都用 `sort*` 代替 `sorted*`，例如 [`sort()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sort.html)、[`sortDescending()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sort-descending.html) 和 [`sortBy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sort-by.html)。
* 用 [`shuffle()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/shuffle.html) 代替 `shuffled()`。
* 用 [`reverse()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/reverse.html) 代替 `reversed()`。

对可变列表调用 [`asReversed()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/as-reversed.html) 会返回另一个可变列表，它是原列表的反向视图。对该视图的修改会反映在原列表中。下面的示例展示了可变列表的排序函数。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "four")

    numbers.sort()
    println("Sort into ascending: $numbers")
    numbers.sortDescending()
    println("Sort into descending: $numbers")

    numbers.sortBy { it.length }
    println("Sort into ascending by length: $numbers")
    numbers.sortByDescending { it.last() }
    println("Sort into descending by the last letter: $numbers")

    numbers.sortWith(compareBy<String> { it.length }.thenBy { it })
    println("Sort by Comparator: $numbers")

    numbers.shuffle()
    println("Shuffle: $numbers")

    numbers.reverse()
    println("Reverse: $numbers")
//sampleEnd
}
```
{kotlin-runnable="true"}
