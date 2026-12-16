[//]: # (title: 集合转换)

Kotlin 标准库提供了一组用于 _转换_ 集合的扩展函数。它们根据指定的规则从已有集合构建新集合。本页介绍常用的集合转换函数。

## 映射 {id="map"}

_映射_ 是指对一个集合中的元素逐一应用函数，再用结果构建新集合。最基本的映射函数 [`map()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map.html) 会依次对每个元素执行给定的 Lambda 表达式，并将结果按原元素的顺序组成列表返回。如果转换还需要元素索引作为参数，请使用 [`mapIndexed()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map-indexed.html)。\

```kotlin

fun main() {
//sampleStart
    val numbers = setOf(1, 2, 3)
    println(numbers.map { it * 3 })
    println(numbers.mapIndexed { idx, value -> value * idx })
//sampleEnd
}
```
{kotlin-runnable="true"}

如果某些元素的转换结果为 `null`，而你想从结果集合中排除这些空值，可以用 [`mapNotNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map-not-null.html) 代替 `map()`，或用 [`mapIndexedNotNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map-indexed-not-null.html) 代替 `mapIndexed()`。

```kotlin

fun main() {
//sampleStart
    val numbers = setOf(1, 2, 3)
    println(numbers.mapNotNull { if ( it == 2) null else it * 3 })
    println(numbers.mapIndexedNotNull { idx, value -> if (idx == 0) null else value * idx })
//sampleEnd
}
```
{kotlin-runnable="true"}

转换 `Map` 时，可以用 [`mapKeys()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map-keys.html) 只转换键并保留原值，也可以用 [`mapValues()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map-values.html) 只转换值并保留原键。两者都将整个映射条目传给转换函数，因此在转换过程中可以同时使用键和值。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mapOf("key1" to 1, "key2" to 2, "key3" to 3, "key11" to 11)
    println(numbersMap.mapKeys { it.key.uppercase() })
    println(numbersMap.mapValues { it.value + it.key.length })
//sampleEnd
}
```
{kotlin-runnable="true"}

## 配对 {id="zip"}

_配对_ 是指将两个集合中位置相同的元素组成二元组。Kotlin 标准库提供了 [`zip()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/zip.html) 扩展函数来完成这一操作。

对集合或数组调用 `zip()` 并传入另一个集合或数组时，会得到一个由 `Pair` 对象组成的 `List`。每个二元组中的第一个元素来自接收者。

如果两个集合的大小不同，`zip()` 的结果大小与较小的集合相同。较大集合末尾多出的元素不会包含在结果中。

也可以使用中缀表示法 `a zip b` 调用 `zip()`。

```kotlin

fun main() {
//sampleStart
    val colors = listOf("red", "brown", "grey")
    val animals = listOf("fox", "bear", "wolf")
    println(colors zip animals)

    val twoAnimals = listOf("fox", "bear")
    println(colors.zip(twoAnimals))
//sampleEnd
}
```
{kotlin-runnable="true"}

调用 `zip()` 时，还可以传入一个接收两个参数的转换函数。它会依次接收来自接收者和实参中相同位置的两个元素，返回值会按顺序组成结果列表。

```kotlin

fun main() {
//sampleStart
    val colors = listOf("red", "brown", "grey")
    val animals = listOf("fox", "bear", "wolf")

    println(colors.zip(animals) { color, animal -> "The ${animal.replaceFirstChar { it.uppercase() }} is $color"})
//sampleEnd
}
```
{kotlin-runnable="true"}

如果已有一个由 `Pair` 组成的列表，可以执行反向操作，将它 _拆分_ 成两个列表。

* 第一个列表包含原列表中每个 `Pair` 的第一个元素。
* 第二个列表包含每个 `Pair` 的第二个元素。

调用 [`unzip()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/unzip.html) 即可拆分二元组列表。

```kotlin

fun main() {
//sampleStart
    val numberPairs = listOf("one" to 1, "two" to 2, "three" to 3, "four" to 4)
    println(numberPairs.unzip())
//sampleEnd
}
```
{kotlin-runnable="true"}

## 关联 {id="associate"}

_关联_ 操作可以根据集合元素及其关联的值构建映射。根据所选的关联方式，原集合中的元素既可以作为键，也可以作为值。

基本的关联函数 [`associateWith()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/associate-with.html) 会创建一个 `Map`，以原集合中的元素为键，以指定转换函数对各元素的计算结果为值。如果多个元素相等，映射中只保留最后一次关联的结果。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    println(numbers.associateWith { it.length })
//sampleEnd
}
```
{kotlin-runnable="true"}

要以原集合中的元素为值来构建映射，可以使用 [`associateBy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/associate-by.html)。它接收一个根据元素生成键的函数。如果多个元素生成相同的键，映射中只保留最后一个元素。

调用 `associateBy()` 时，还可以额外传入一个值转换函数。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    println(numbers.associateBy { it.first().uppercaseChar() })
    println(numbers.associateBy(keySelector = { it.first().uppercaseChar() }, valueTransform = { it.length }))
//sampleEnd
}
```
{kotlin-runnable="true"}

如果键和值都要从集合元素生成，还可以使用 [`associate()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/associate.html)。它接收一个返回 `Pair` 的 Lambda 表达式，二元组的两个元素分别对应映射条目的键和值。

`associate()` 会创建生命周期很短的 `Pair` 对象，可能影响性能。建议在性能要求不高或这种写法更合适时使用它。

例如，如果要从同一个元素同时生成键和对应的值，就很适合使用 `associate()`。

```kotlin

fun main() {
data class FullName (val firstName: String, val lastName: String)

fun parseFullName(fullName: String): FullName {
    val nameParts = fullName.split(" ")
    if (nameParts.size == 2) {
        return FullName(nameParts[0], nameParts[1])
    } else throw Exception("Wrong name format")
}

//sampleStart
    val names = listOf("Alice Adams", "Brian Brown", "Clara Campbell")
    println(names.associate { name -> parseFullName(name).let { it.lastName to it.firstName } })
//sampleEnd
}
```
{kotlin-runnable="true"}

这里先对元素调用转换函数，再用返回对象的属性构建二元组。

## 扁平化 {id="flatten"}

处理嵌套集合时，可以用标准库中的扁平化函数将各个内层集合中的元素合并到同一层。

第一个函数是 [`flatten()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/flatten.html)。可以对由多个集合组成的集合调用它，例如包含多个 `Set` 的 `List`。它会返回一个包含所有内层集合元素的列表。

```kotlin

fun main() {
//sampleStart
    val numberSets = listOf(setOf(1, 2, 3), setOf(4, 5, 6), setOf(1, 2))
    println(numberSets.flatten())
//sampleEnd
}
```
{kotlin-runnable="true"}

另一个函数 [`flatMap()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/flat-map.html) 可以更灵活地处理嵌套集合。它接收一个将元素映射到集合的函数，然后把每次映射得到的集合中的元素合并为一个列表。因此，`flatMap()` 相当于先调用 `map()` 将各个元素映射成集合，再调用 `flatten()`。

```kotlin

data class StringContainer(val values: List<String>)

fun main() {
//sampleStart
    val containers = listOf(
        StringContainer(listOf("one", "two", "three")),
        StringContainer(listOf("four", "five", "six")),
        StringContainer(listOf("seven", "eight"))
    )
    println(containers.flatMap { it.values })
//sampleEnd
}

```
{kotlin-runnable="true"}

## 字符串表示 {id="string-representation"}

要以便于阅读的形式展示集合内容，可以用 [`joinToString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/join-to-string.html) 和 [`joinTo()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/join-to.html) 将集合转换为字符串。

`joinToString()` 根据指定的参数将集合元素拼接为一个 `String`。`joinTo()` 执行相同的拼接操作，并将结果追加到指定的 [`Appendable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-appendable/index.html) 对象。

使用默认参数时，拼接效果类似于对集合调用 `toString()`，各个元素的字符串表示之间用逗号和空格分隔。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    println(numbers)
    println(numbers.joinToString())

    val listString = StringBuffer("The list of numbers: ")
    numbers.joinTo(listString)
    println(listString)
//sampleEnd
}
```
{kotlin-runnable="true"}

要自定义字符串格式，可以指定 `separator`、`prefix` 和 `postfix` 参数。结果字符串以 `prefix` 开头，以 `postfix` 结尾，相邻元素之间用 `separator` 分隔。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    println(numbers.joinToString(separator = " | ", prefix = "start: ", postfix = ": end"))
//sampleEnd
}
```
{kotlin-runnable="true"}

对于较大的集合，可以用 `limit` 限制结果中包含的元素个数。如果集合大小超过 `limit`，其余元素会统一替换为一个由 `truncated` 参数指定的字符串。

```kotlin

fun main() {
//sampleStart
    val numbers = (1..100).toList()
    println(numbers.joinToString(limit = 10, truncated = "<...>"))
//sampleEnd
}
```
{kotlin-runnable="true"}

要自定义每个元素的字符串表示，请传入 `transform` 函数。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    println(numbers.joinToString { "Element: ${it.uppercase()}"})
//sampleEnd
}
```
{kotlin-runnable="true"}
