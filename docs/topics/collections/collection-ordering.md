[//]: # (title: 集合排序)

对某些集合类型来说，元素的顺序很重要。例如，即使两个列表包含相同的元素，只要排列顺序不同，它们就不相等。

在 Kotlin 中，可以用多种方式定义对象的顺序。

第一种是 _自然顺序_。实现了 [`Comparable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-comparable/index.html) 接口的类型都有自然顺序。排序时，如果没有指定其他顺序，就使用自然顺序。

大多数内置类型都支持比较。

* 数值类型按通常的数值大小排序。例如，`1` 大于 `0`，`-3.4f` 大于 `-5f`。
* `Char` 和 `String` 按[字典序](https://en.wikipedia.org/wiki/Lexicographical_order)排序。例如，`b` 大于 `a`，`world` 大于 `hello`。

要为自定义类型定义自然顺序，请让它实现 `Comparable` 接口。为此，需要实现 `compareTo()` 函数。它接收另一个相同类型的对象作为实参，并返回表示比较结果的整数。

* 正数表示接收者对象大于实参。
* 负数表示接收者对象小于实参。
* 零表示两个对象在此排序规则下相等。

下面的类演示了如何比较由主版本号和次版本号组成的版本。

```kotlin
class Version(val major: Int, val minor: Int): Comparable<Version> {
    override fun compareTo(other: Version): Int = when {
        this.major != other.major -> this.major compareTo other.major // compareTo() in the infix form
        this.minor != other.minor -> this.minor compareTo other.minor
        else -> 0
    }
}

fun main() {
    println(Version(1, 2) > Version(1, 3))
    println(Version(2, 0) > Version(1, 5))
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.6"}

使用 _自定义顺序_ 可以按自己的规则对任意类型的实例排序。你可以为不支持比较的对象定义顺序，也可以为支持比较的类型指定不同于自然顺序的规则。要自定义顺序，请为相应类型创建一个 [`Comparator`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-comparator/index.html)。它的 `compare()` 函数接收两个同类型的实例，并返回整数表示比较结果。返回值的含义与上面介绍的 `compareTo()` 相同。

```kotlin
fun main() {
//sampleStart
    val lengthComparator = Comparator { str1: String, str2: String -> str1.length - str2.length }
    println(listOf("aaa", "bb", "c").sortedWith(lengthComparator))
//sampleEnd
}
```
{kotlin-runnable="true"}

有了 `lengthComparator`，就可以将字符串默认的字典序改为按长度排序。

定义 `Comparator` 的一种简洁方式是使用标准库中的 [`compareBy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.comparisons/compare-by.html) 函数。它接收一个 Lambda 表达式，将实例转换成实现了 `Comparable` 的值，再按这些值的自然顺序对原实例排序。

使用 `compareBy()` 后，上例中的长度比较器可以简写如下。

```kotlin
fun main() {
//sampleStart
    println(listOf("aaa", "bb", "c").sortedWith(compareBy { it.length }))
//sampleEnd
}
```
{kotlin-runnable="true"}

也可以根据多个条件定义顺序。例如，要先按长度对字符串排序，长度相同时再按字母顺序排序，可以这样写。

```kotlin
fun main() {
//sampleStart
    val sortedStrings = listOf("aaa", "bb", "c", "b", "a", "aa", "ccc")
        .sortedWith { a, b ->
           when (val compareLengths = a.length.compareTo(b.length)) {
             0 -> a.compareTo(b)
             else -> compareLengths
           }
         }

    println(sortedStrings)
    // [a, b, c, aa, bb, aaa, ccc]
//sampleEnd
}
```
{kotlin-runnable="true"}

多条件排序很常见，因此 Kotlin 标准库提供了 [`.thenBy()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.comparisons/then-by.html) 函数，用于添加次要排序规则。

例如，结合使用 `compareBy()` 和 `.thenBy()` 可以实现与上例相同的效果，先按长度排序，再按字母顺序排序。

```kotlin
fun main() {
//sampleStart
    val sortedStrings = listOf("aaa", "bb", "c", "b", "a", "aa", "ccc")
        .sortedWith(compareBy<String> { it.length }.thenBy { it })

    println(sortedStrings)
    // [a, b, c, aa, bb, aaa, ccc]
//sampleEnd
}
```
{kotlin-runnable="true"}

Kotlin 的集合包提供了按自然顺序、自定义顺序或随机顺序排列元素的函数。本页介绍适用于[只读集合](collections-overview.md#read-only-and-mutable-collections)的排序函数。它们会创建一个新集合，其中的元素来自原集合，并按指定顺序排列。要对[可变集合](collections-overview.md#read-only-and-mutable-collections)就地排序，请参阅[列表特有的操作](list-operations.md#sort)。

## 自然顺序 {id="natural-order"}

如果集合元素实现了 `Comparable` 接口，可以使用 [`.sorted()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sorted.html) 和 [`.sortedDescending()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sorted-descending.html) 按元素的自然顺序分别进行升序和降序排列。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    println("Sorted ascending: ${numbers.sorted()}")
    println("Sorted descending: ${numbers.sortedDescending()}")
//sampleEnd
}
```
{kotlin-runnable="true"}

## 自定义顺序 {id="custom-orders"}

要按自定义顺序排序，或对未实现 `Comparable` 的对象排序，可以使用 [`.sortedBy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sorted-by.html) 和 [`.sortedByDescending()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sorted-by-descending.html)。这两个函数接收一个选择器函数，将元素映射为实现了 `Comparable` 的值，然后根据这些值的自然顺序对原元素进行升序或降序排列。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    val sortedNumbers = numbers.sortedBy { it.length }
    println("Sorted by length ascending: $sortedNumbers")
    val sortedByLast = numbers.sortedByDescending { it.last() }
    println("Sorted by the last letter descending: $sortedByLast")
//sampleEnd
}
```
{kotlin-runnable="true"}

如果已经定义了自己的 `Comparator`，可以将它传给 [`.sortedWith()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sorted-with.html) 扩展函数来指定排序规则。下面用这个函数按长度对字符串排序。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    println("Sorted by length ascending: ${numbers.sortedWith(compareBy { it.length })}")
//sampleEnd
}
```
{kotlin-runnable="true"}

## 检查元素是否有序 {id="check-sorted-order"}

可以用以下扩展函数检查元素是否已经按指定顺序排列。

* [`.isSorted()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/is-sorted.html)
* [`.isSortedDescending()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/is-sorted-descending.html)
* [`.isSortedWith(comparator)`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/is-sorted-with.html)
* [`.isSortedBy(selector)`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/is-sorted-by.html)
* [`.isSortedByDescending(selector)`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/is-sorted-by-descending.html)

如果元素符合指定顺序或元素个数少于两个，这些函数会返回 `true`。一旦发现顺序不符的一对元素，函数就会停止检查并返回 `false`。

对于 `HashSet` 等不保证迭代顺序的集合，多次调用可能得到不同的结果。生成元素的顺序不固定的序列也是如此。要获得一致的结果，请只对 `List` 等保证迭代顺序的集合调用这些函数。

检查 `Double` 和 `Float` 值时，这些函数将 `NaN` 视为大于其他任何值，将 `-0.0` 视为小于 `0.0`。此外，`.isSortedBy()` 和 `.isSortedByDescending()` 将选择器返回的 `null` 视为小于任何非空值。

对序列调用这些函数属于终端操作。它们会读取序列元素并返回一个 `Boolean` 值。

> 普通数组、基本类型数组和无符号数组也支持这些顺序检查函数。
> 无符号数组及其相关操作是[实验性 API](components-stability.md#stability-levels-explained)，需要使用 `@ExperimentalUnsignedTypes` 注解显式选择加入。
>
{style="note"}

下面的示例用 `.isSorted()` 和 `.isSortedBy()` 检查元素是否有序。

```kotlin
data class User(val name: String, val age: Int)

fun main() {
//sampleStart
    val numbers = listOf(1, 2, 3, 4)
    println(numbers.isSorted())
    // true

    val users = listOf(
        User("Alice", 24),
        User("Bob", 31),
        User("Charlie", 29),
    )
    println(users.isSortedBy(User::age))
    // false

    val descending = listOf(4, 3, 2, 1)
    println(descending.isSortedDescending())
    // true

//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4"}

## 反向排列 {id="reverse-order"}

[`.reversed()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/reversed.html) 函数会返回一个按相反顺序排列元素的集合。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    println(numbers.reversed())
//sampleEnd
}
```
{kotlin-runnable="true"}

`.reversed()` 会将元素按相反顺序复制到新集合中。因此，之后在原集合中增删或替换元素不会影响之前得到的结果。

另一个函数 [`.asReversed()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/as-reversed.html) 会返回原列表的反向视图。如果原列表不会改变，可以优先考虑这种开销可能更小的方式。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    val reversedNumbers = numbers.asReversed()
    println(reversedNumbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

如果原列表可变，对它的修改都会反映在反向视图中，反之亦然。

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "four")
    val reversedNumbers = numbers.asReversed()
    println(reversedNumbers)
    numbers.add("five")
    println(reversedNumbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

如果不确定原列表是否可变，或者原集合并非列表，则更适合使用 `.reversed()`，因为它返回的副本独立于原集合。

## 随机顺序 {id="random-order"}

[`.shuffled()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/shuffled.html) 会随机打乱集合元素的顺序，并将结果作为新的 `List` 返回。调用时可以不传参数，也可以传入一个 [`Random`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.random/-random/index.html) 对象。

```kotlin
fun main() {
//sampleStart
     val numbers = listOf("one", "two", "three", "four")
     println(numbers.shuffled())
//sampleEnd
}
```
{kotlin-runnable="true"}
