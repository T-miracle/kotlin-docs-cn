[//]: # (title: 集合操作概览)

Kotlin 标准库提供了丰富的集合操作函数，既包括获取、添加元素等简单操作，也包括查找、排序、筛选和转换等较复杂的操作。\

## 扩展函数和成员函数 {id="extension-and-member-functions"}

标准库采用两种方式声明集合操作，即集合接口的[成员函数](classes.md)和[扩展函数](extensions.md#extension-functions)。

成员函数定义集合类型的基本操作。例如，[`Collection`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-collection/index.html) 提供 [`isEmpty()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-collection/is-empty.html) 函数来检查集合是否为空，[`List`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/index.html) 提供 [`get()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/get.html) 函数来按索引访问元素。

自行实现集合接口时，必须实现其成员函数。为简化这项工作，可以使用标准库中提供的骨架实现，包括 [`AbstractCollection`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-abstract-collection/index.html)、[`AbstractList`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-abstract-list/index.html)、[`AbstractSet`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-abstract-set/index.html)、[`AbstractMap`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-abstract-map/index.html) 及其对应的可变版本。

其他集合操作以扩展函数的形式声明，例如筛选、转换和排序。

## 通用操作 {id="common-operations"}

[只读集合和可变集合](collections-overview.md#read-only-and-mutable-collections)都支持以下几类通用操作。

* [转换](collection-transformations.md)
* [筛选](collection-filtering.md)
* [`plus` 和 `minus` 运算符](collection-combine.md)
* [分组](collection-grouping.md)
* [获取集合的一部分](collection-parts.md)
* [获取单个元素](collection-elements.md)
* [排序](collection-ordering.md)
* [聚合操作](collection-aggregate.md)

这些页面介绍的操作会返回结果，原集合保持不变。例如，筛选操作会生成一个 _新集合_，包含所有满足筛选条件的元素。应将操作结果保存到变量中，或直接使用它，例如传给其他函数。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    numbers.filter { it.length > 3 }  // nothing happens with `numbers`, result is lost
    println("numbers are still $numbers")
    val longerThan3 = numbers.filter { it.length > 3 } // result is stored in `longerThan3`
    println("numbers longer than 3 chars are $longerThan3")
//sampleEnd
}
```
{kotlin-runnable="true"}

有些集合操作允许指定 _目标集合_。目标集合是一个可变集合，函数会把结果元素追加到其中，无需另建集合来返回结果。此类函数的名称以 `To` 结尾，并额外接收一个目标集合参数。例如，可以用 [`filterTo()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter-to.html) 代替 [`filter()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter.html)，用 [`associateTo()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/associate-to.html) 代替 [`associate()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/associate.html)。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    val filterResults = mutableListOf<String>()  //destination object
    numbers.filterTo(filterResults) { it.length > 3 }
    numbers.filterIndexedTo(filterResults) { index, _ -> index == 0 }
    println(filterResults) // contains results of both operations
//sampleEnd
}

```
{kotlin-runnable="true"}

为了方便使用，这些函数会返回目标集合，因此可以直接在调用时创建目标集合作为实参。

```kotlin

fun main() {
    val numbers = listOf("one", "two", "three", "four")
//sampleStart
    // filter numbers right into a new hash set,
    // thus eliminating duplicates in the result
    val result = numbers.mapTo(HashSet()) { it.length }
    println("distinct item lengths are $result")
//sampleEnd
}
```
{kotlin-runnable="true"}

筛选、关联、分组、扁平化等操作都有接受目标集合的函数。完整列表请参阅 [Kotlin 集合 API 参考](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/index.html)。

## 写操作 {id="write-operations"}

可变集合还支持改变集合状态的 _写操作_，例如添加、移除和更新元素。详情请参阅[集合写操作](collection-write.md)，以及[列表特有的操作](list-operations.md#list-write-operations)和[映射特有的操作](map-operations.md#map-write-operations)中的相应小节。

有些操作提供了成对的函数，一个就地修改集合，另一个将结果作为独立的集合返回。例如，[`sort()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sort.html) 会对可变集合就地排序，改变原集合的状态。[`sorted()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sorted.html) 则会创建一个新集合，其中包含按顺序排列的相同元素。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "four")
    val sortedNumbers = numbers.sorted()
    println(numbers == sortedNumbers)  // false
    numbers.sort()
    println(numbers == sortedNumbers)  // true
//sampleEnd
}
```
{kotlin-runnable="true"}
