[//]: # (title: 集合分组)

Kotlin 标准库提供了用于对集合元素分组的扩展函数。最基本的 [`groupBy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/group-by.html) 函数接收一个 Lambda 表达式，返回一个 `Map`。映射中的每个键都是 Lambda 表达式的计算结果，对应的值是由所有产生该结果的元素组成的 `List`。例如，可以用这个函数按首字母对字符串列表分组。

调用 `groupBy()` 时，还可以传入第二个 Lambda 表达式作为值转换函数。此时，结果映射中由 `keySelector` 生成的每个键，都会对应一个由组内各元素转换后的值组成的列表。

下面的示例先用 `groupBy()` 按首字母对字符串分组，再用 `for` 循环遍历结果映射中的各组。示例还演示了如何使用 `valueTransform` 将各组中的字符串转为大写。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five")

    // Groups the strings by their first letter using groupBy()
    val groupedByFirstLetter = numbers.groupBy { it.first().uppercase() }
    println(groupedByFirstLetter)
    // {O=[one], T=[two, three], F=[four, five]}

    // Iterates through each group and prints the key and its associated values
    for ((key, value) in groupedByFirstLetter) {
        println("Key: $key, Values: $value")
    }
    // Key: O, Values: [one]
    // Key: T, Values: [two, three]
    // Key: F, Values: [four, five]

    // Groups the strings by their first letter and transforms the values to uppercase
    val groupedAndTransformed = numbers.groupBy(keySelector = { it.first() }, valueTransform = { it.uppercase() })
    println(groupedAndTransformed)
    // {o=[ONE], t=[TWO, THREE], f=[FOUR, FIVE]}
//sampleEnd
}
```
{kotlin-runnable="true"}

如果要对元素分组并一次性对所有组执行某项操作，可以使用 [`groupingBy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/grouping-by.html)。它返回一个 [`Grouping`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-grouping/index.html) 实例，支持惰性分组，即等到实际执行操作时才构建各组。

`Grouping` 支持以下操作。

* [`eachCount()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/each-count.html) 统计每组的元素个数。
* [`fold()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/fold.html) 和 [`reduce()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/reduce.html) 将每组视为独立的集合，分别执行[折叠和归约](collection-aggregate.md#fold-and-reduce)操作并返回结果。
* [`aggregate()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/aggregate.html) 对每组中的元素依次执行指定操作，并返回结果。这是处理 `Grouping` 的通用方式。如果折叠或归约无法满足需求，可以用它实现自定义操作。

对 `groupingBy()` 的结果调用 `eachCount()` 后，可以用 `for` 循环遍历返回的 `Map`，获取每个键及其对应的元素个数。

下面的示例用 `groupingBy()` 按首字母对字符串分组，统计每组的元素个数，然后逐组打印键和元素个数。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five")

    // Groups the strings by their first letter using groupingBy() and counts the elements in each group
    val grouped = numbers.groupingBy { it.first() }.eachCount()

    // Iterates through each group and prints the key and its associated values
    for ((key, count) in grouped) {
        println("Key: $key, Count: $count")
        // Key: o, Count: 1
        // Key: t, Count: 2
        // Key: f, Count: 2
    }
//sampleEnd
}
```
{kotlin-runnable="true"}
