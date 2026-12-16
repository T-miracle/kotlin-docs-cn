[//]: # (title: 序列)

除了集合，Kotlin 标准库还提供了 _序列_（[`Sequence<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/-sequence/index.html)）。序列本身不存储元素，而是在迭代时产生元素。序列提供了与 [`Iterable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-iterable/index.html) 类似的函数，但在多步处理数据时采用了不同的执行方式。

对 `Iterable` 执行多步处理时，各步骤采用及早求值。每一步都先执行完毕，返回一个中间集合，下一步再处理这个集合。序列则尽可能采用惰性求值，直到请求整条处理链的结果时才开始实际计算。

操作的执行顺序也有所不同。`Sequence` 逐个处理元素，对每个元素依次执行各个步骤。`Iterable` 则先对整个集合完成一个步骤，再进入下一步。

序列可以避免为中间步骤创建结果集合，从而提高整条处理链的性能。不过，惰性求值本身也有开销。在集合较小或计算较简单时，这部分开销可能很明显。因此，请根据具体场景在 `Sequence` 和 `Iterable` 之间做出选择。

## 创建序列 {id="construct"}

### 根据元素创建 {id="from-elements"}

调用 [`sequenceOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/sequence-of.html) 时将各个元素作为实参传入，即可创建序列。

```kotlin
val numbersSequence = sequenceOf("four", "three", "two", "one")
```

### 从 Iterable 创建 {id="from-an-iterable"}

如果已有一个 `Iterable` 对象，例如 `List` 或 `Set`，可以对它调用 [`asSequence()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/as-sequence.html) 来创建序列。

```kotlin
val numbers = listOf("one", "two", "three", "four")
val numbersSequence = numbers.asSequence()

```

### 使用函数生成 {id="from-a-function"}

还可以用函数计算序列中的元素。调用 [`generateSequence()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/generate-sequence.html) 时，传入负责计算元素的函数即可。也可以显式指定首个元素，或通过一次函数调用得到首个元素。当传入的函数返回 `null` 时，序列停止生成元素。下面的函数不会返回 `null`，因此生成的是无限序列。

```kotlin

fun main() {
//sampleStart
    val oddNumbers = generateSequence(1) { it + 2 } // `it` is the previous element
    println(oddNumbers.take(5).toList())
    //println(oddNumbers.count())     // error: the sequence is infinite
//sampleEnd
}
```
{kotlin-runnable="true"}

要用 `generateSequence()` 创建有限序列，可以让传入的函数在生成最后一个所需元素后返回 `null`。

```kotlin

fun main() {
//sampleStart
    val oddNumbersLessThan10 = generateSequence(1) { if (it < 8) it + 2 else null }
    println(oddNumbersLessThan10.count())
//sampleEnd
}
```
{kotlin-runnable="true"}

### 分批生成 {id="from-chunks"}

使用 [`sequence()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/sequence.html) 可以逐个生成序列元素，也可以按任意大小分批生成。该函数接收一个 Lambda 表达式，在其中可以调用 [`yield()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/-sequence-scope/yield.html) 和 [`yieldAll()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.sequences/-sequence-scope/yield-all.html)。它们会向序列的使用者提供元素，并挂起生成过程，直到使用者请求下一个元素。`yield()` 接收单个元素，`yieldAll()` 可以接收 `Iterable`、`Iterator` 或另一个 `Sequence`。传给 `yieldAll()` 的序列可以是无限序列，但这样的调用必须放在最后，因为之后的调用永远不会执行。

```kotlin

fun main() {
//sampleStart
    val oddNumbers = sequence {
        yield(1)
        yieldAll(listOf(3, 5))
        yieldAll(generateSequence(7) { it + 2 })
    }
    println(oddNumbers.take(5).toList())
//sampleEnd
}
```
{kotlin-runnable="true"}

## 序列操作 {id="sequence-operations"}

根据需要保存的状态量，序列操作可以分为两类。

* _无状态操作_ 独立处理每个元素，无需保存状态，例如 [`map()`](collection-transformations.md#map) 和 [`filter()`](collection-filtering.md)。
   只需保存少量固定大小的状态的操作也归入这一类，例如 [`take()` 和 `drop()`](collection-parts.md)。
* _有状态操作_ 需要保存较多状态，所需空间通常与序列的元素个数成正比。

如果某项操作返回另一个惰性生成的序列，就称为 _中间操作_。其他操作称为 _终端操作_，例如 [`toList()`](constructing-collections.md#copy) 和 [`sum()`](collection-aggregate.md)。只有执行终端操作，才会实际获取序列中的元素。

序列通常可以多次遍历，但某些实现只允许遍历一次。这种限制会在相应的文档中明确说明。

## 序列处理示例 {id="sequence-processing-example"}

下面用一个示例对比 `Iterable` 和 `Sequence` 的处理方式。

### Iterable {id="iterable"}

假设有一个单词列表。下面的代码筛选出长度超过三个字符的单词，并打印前四个符合条件的单词的长度。

```kotlin

fun main() {
//sampleStart
    val words = "The quick brown fox jumps over the lazy dog".split(" ")
    val lengthsList = words.filter { println("filter: $it"); it.length > 3 }
        .map { println("length: ${it.length}"); it.length }
        .take(4)

    println("Lengths of first 4 words longer than 3 chars:")
    println(lengthsList)
//sampleEnd
}
```
{kotlin-runnable="true"}

运行这段代码时，可以看到 `filter()` 和 `map()` 按照它们在代码中出现的顺序执行。先为所有元素打印 `filter:`，再为筛选后保留的元素打印 `length:`，最后输出末尾两行代码的结果。

列表的处理过程如下图所示。

![列表的处理过程](list-processing.svg)

### Sequence {id="sequence"}

下面改用序列实现相同的功能。

```kotlin

fun main() {
//sampleStart
    val words = "The quick brown fox jumps over the lazy dog".split(" ")
    //convert the List to a Sequence
    val wordsSequence = words.asSequence()

    val lengthsSequence = wordsSequence.filter { println("filter: $it"); it.length > 3 }
        .map { println("length: ${it.length}"); it.length }
        .take(4)

    println("Lengths of first 4 words longer than 3 chars")
    // terminal operation: obtaining the result as a List
    println(lengthsSequence.toList())
//sampleEnd
}
```
{kotlin-runnable="true"}

从输出中可以看出，只有在构建结果列表时，`filter()` 和 `map()` 中的处理逻辑才开始执行。因此，首先会看到以 `"Lengths of.."` 开头的一行文字，随后才开始处理序列。每当有元素通过筛选，就会先对它执行映射，再筛选下一个元素。当结果达到 4 个时，处理就会停止，因为 `take(4)` 最多只返回 4 个元素。

序列的处理过程如下图所示。

![序列的处理过程](sequence-processing.svg) {width="700"}

在这个例子中，序列按需处理元素，找到四个符合条件的元素后就停止，因此执行的操作比直接处理列表时更少。
