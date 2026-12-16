[//]: # (title: 筛选集合)

筛选是处理集合时最常见的操作之一。在 Kotlin 中，可以用 _谓词_ 定义筛选条件。谓词是接收集合元素并返回布尔值的函数，通常用 Lambda 表达式表示。返回 `true` 表示该元素满足条件，返回 `false` 则表示不满足。

标准库提供了一组扩展函数，只需调用一次就能筛选集合。这些函数不会改变原集合，因此既适用于[可变集合，也适用于只读集合](collections-overview.md#read-only-and-mutable-collections)。要继续处理筛选结果，可以将它赋给变量，或在筛选后链式调用其他函数。

## 按谓词筛选 {id="filter-by-predicate"}

最基本的筛选函数是 [`filter()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter.html)。传入谓词后，`filter()` 会返回满足条件的元素。对 `List` 和 `Set` 调用时，返回的都是 `List`。对 `Map` 调用时，返回的仍是 `Map`。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    val longerThan3 = numbers.filter { it.length > 3 }
    println(longerThan3)

    val numbersMap = mapOf("key1" to 1, "key2" to 2, "key3" to 3, "key11" to 11)
    val filteredMap = numbersMap.filter { (key, value) -> key.endsWith("1") && value > 10}
    println(filteredMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

`filter()` 的谓词只能检查元素的值。如果还需要根据元素的位置进行筛选，请使用 [`filterIndexed()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter-indexed.html)。传给它的谓词接收两个参数，分别是元素的索引和值。

要筛选不满足条件的元素，请使用 [`filterNot()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter-not.html)。它返回一个列表，包含使谓词返回 `false` 的所有元素。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    val filteredIdx = numbers.filterIndexed { index, s -> (index != 0) && (s.length < 5)  }
    val filteredNot = numbers.filterNot { it.length <= 3 }

    println(filteredIdx)
    println(filteredNot)
//sampleEnd
}
```
{kotlin-runnable="true"}

以下函数还可以通过筛选来缩小结果集合的元素类型范围。

* [`filterIsInstance()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter-is-instance.html) 返回指定类型的元素。对 `List<Any>` 调用 `filterIsInstance<T>()` 会得到 `List<T>`，因此可以直接在结果元素上调用 `T` 类型的函数。

    ```kotlin
    fun main() {
    //sampleStart
        val numbers = listOf(null, 1, "two", 3.0, "four")
        println("All String elements in upper case:")
        numbers.filterIsInstance<String>().forEach {
            println(it.uppercase())
        }
    //sampleEnd
    }
    ```
    {kotlin-runnable="true"}

* [`filterNotNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter-not-null.html) 返回所有非空元素。对 `List<T?>` 调用 `filterNotNull()` 会得到元素类型为非空类型 `T` 的列表，因此可以直接将这些元素当作非空对象使用。

    ```kotlin
    fun main() {
    //sampleStart
        val numbers = listOf(null, "one", "two", null)
        numbers.filterNotNull().forEach {
            println(it.length)   // length is unavailable for nullable Strings
        }
    //sampleEnd
    }
    ```
    {kotlin-runnable="true"}

## 分区 {id="partition"}

[`partition()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/partition.html) 根据谓词将集合分成两个列表，并以 `Pair` 的形式返回。第一个列表包含满足条件的元素，第二个列表包含原集合中其余的元素。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    val (match, rest) = numbers.partition { it.length > 3 }

    println(match)
    println(rest)
//sampleEnd
}
```
{kotlin-runnable="true"}

## 判断元素是否满足条件 {id="test-predicates"}

如果只需判断集合中的元素是否满足条件，可以使用以下函数。

* [`any()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/any.html) 在至少一个元素满足条件时返回 `true`。
* [`none()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/none.html) 在没有任何元素满足条件时返回 `true`。
* [`all()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/all.html) 在所有元素都满足条件时返回 `true`。
    对空集合调用 `all()` 时，无论传入什么有效谓词，结果都是 `true`。这种现象在逻辑学中称为 _[空真](https://en.wikipedia.org/wiki/Vacuous_truth)_。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    println(numbers.any { it.endsWith("e") })
    println(numbers.none { it.endsWith("a") })
    println(numbers.all { it.endsWith("e") })

    println(emptyList<Int>().all { it > 5 })   // vacuous truth
//sampleEnd
}
```
{kotlin-runnable="true"}

调用 `any()` 和 `none()` 时也可以不传入谓词，此时它们只检查集合是否为空。集合非空时，`any()` 返回 `true`，否则返回 `false`。`none()` 的结果恰好相反。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    val empty = emptyList<String>()

    println(numbers.any())
    println(empty.any())

    println(numbers.none())
    println(empty.none())
//sampleEnd
}
```
{kotlin-runnable="true"}
