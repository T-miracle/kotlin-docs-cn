[//]: # (title: 获取集合的一部分)

Kotlin 标准库提供了多种扩展函数，用于获取集合的一部分。你可以显式列出元素位置、指定结果大小，或用其他方式选择要保留的元素。

## 切片 {id="slice"}

[`slice()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/slice.html) 返回一个列表，包含指定索引处的元素。可以通过[区间](ranges.md)或整数集合传入索引。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five", "six")
    println(numbers.slice(1..3))
    println(numbers.slice(0..4 step 2))
    println(numbers.slice(setOf(3, 5, 0)))
//sampleEnd
}
```
{kotlin-runnable="true"}

## 取出或跳过元素 {id="take-and-drop"}

要从头开始取出指定数量的元素，请使用 [`take()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/take.html)。要取出末尾的若干个元素，请使用 [`takeLast()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/take-last.html)。如果指定的数量超过集合大小，这两个函数都会返回所有元素。\

要跳过开头或末尾指定数量的元素并保留其余元素，请分别使用 [`drop()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/drop.html) 和 [`dropLast()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/drop-last.html)。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five", "six")
    println(numbers.take(3))
    println(numbers.takeLast(3))
    println(numbers.drop(1))
    println(numbers.dropLast(5))
//sampleEnd
}
```
{kotlin-runnable="true"}

也可以用谓词决定取出或跳过多少个元素。以下四个函数分别与上面的四个函数对应。

* [`takeWhile()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/take-while.html) 从开头连续取出满足条件的元素，遇到第一个不满足条件的元素时停止，不包含该元素。如果首个元素就不满足条件，结果为空。
* [`takeLastWhile()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/take-last-while.html) 从末尾向前查找连续满足条件的元素，按原顺序返回这段元素。如果最后一个元素不满足条件，结果为空。
* [`dropWhile()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/drop-while.html) 与使用相同谓词的 `takeWhile()` 互补，返回从第一个不满足条件的元素到末尾的所有元素。
* [`dropLastWhile()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/drop-last-while.html) 与使用相同谓词的 `takeLastWhile()` 互补，返回从开头到最后一个不满足条件的元素为止的所有元素，包括该元素。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five", "six")
    println(numbers.takeWhile { !it.startsWith('f') })
    println(numbers.takeLastWhile { it != "three" })
    println(numbers.dropWhile { it.length == 3 })
    println(numbers.dropLastWhile { it.contains('i') })
//sampleEnd
}
```
{kotlin-runnable="true"}

## 分块 {id="chunked"}

使用 [`chunked()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/chunked.html) 可以按指定大小将集合分块。传入块大小 `size` 后，`chunked()` 会返回一个由多个列表组成的 `List`。第一块包含前 `size` 个元素，第二块包含接下来的 `size` 个元素，依此类推。最后一块的元素可能不足 `size` 个。

```kotlin

fun main() {
//sampleStart
    val numbers = (0..13).toList()
    println(numbers.chunked(3))
//sampleEnd
}
```
{kotlin-runnable="true"}

也可以在调用 `chunked()` 时传入一个 Lambda 表达式，直接转换每一块。Lambda 表达式接收一个代表当前块的临时列表。这个列表只在本次调用期间有效，请在 Lambda 表达式内处理完它。\

```kotlin

fun main() {
//sampleStart
    val numbers = (0..13).toList()
    println(numbers.chunked(3) { it.sum() })  // `it` is a chunk of the original collection
//sampleEnd
}
```
{kotlin-runnable="true"}

## 滑动窗口 {id="windowed"}

使用 [`windowed()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/windowed.html) 可以获取集合中所有指定长度的连续片段。可以把它想象成用一个固定大小的窗口沿着集合滑动，记录每次看到的元素。与 `chunked()` 按块划分不同，`windowed()` 默认每次向后移动一个元素，只保留完整的 _窗口_，并将所有窗口放入同一个 `List` 中返回。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five")
    println(numbers.windowed(3))
//sampleEnd
}
```
{kotlin-runnable="true"}

可以调整 `windowed()` 的以下可选参数。

* `step` 指定相邻两个窗口起始位置之间的距离，默认为 1。设为 2 时，窗口将分别从第一个、第三个、第五个元素等位置开始。
* `partialWindows` 决定是否保留集合末尾长度不足的窗口。例如，窗口大小为 3 时，从最后两个元素开始都无法组成完整的窗口。启用 `partialWindows` 后，结果会多出两个列表，大小分别为 2 和 1。

还可以在调用 `windowed()` 时传入 Lambda 表达式，直接转换每个窗口。

```kotlin

fun main() {
//sampleStart
    val numbers = (1..10).toList()
    println(numbers.windowed(3, step = 2, partialWindows = true))
    println(numbers.windowed(3) { it.sum() })
//sampleEnd
}
```
{kotlin-runnable="true"}

如果窗口大小为 2，可以使用专门的 [`zipWithNext()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/zip-with-next.html) 函数。它会将集合中除最后一个元素外的每个元素与其后继元素组成一个 `Pair`。相邻的两个二元组会共享一个元素，因此对 `[1, 2, 3, 4]` 调用该函数，得到的配对为 `[[1, 2], [2, 3], [3, 4]]`。调用 `zipWithNext()` 时也可以传入转换函数，该函数接收两个相邻的元素作为参数。

```kotlin

fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four", "five")
    println(numbers.zipWithNext())
    println(numbers.zipWithNext() { s1, s2 -> s1.length > s2.length})
//sampleEnd
}
```
{kotlin-runnable="true"}
