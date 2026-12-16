[//]: # (title: 修改集合)

[可变集合](collections-overview.md#read-only-and-mutable-collections)支持添加、移除元素等修改集合内容的操作。本页介绍所有 `MutableCollection` 实现都支持的写操作。有关 `List` 和 `Map` 的专用操作，请分别参阅[列表特有的操作](list-operations.md)和[映射特有的操作](map-operations.md)。

## 添加元素 {id="adding-elements"}

使用 [`add()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-list/add.html) 可以向列表或集添加单个元素。对于列表，新元素会追加到末尾。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 3, 4)
    numbers.add(5)
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

[`addAll()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/add-all.html) 将传入对象的所有元素添加到列表或集中。实参可以是 `Iterable`、`Sequence` 或 `Array`。接收者和实参的类型可以不同，例如，可以把 `Set` 中的所有元素添加到 `List` 中。

对列表调用 `addAll()` 时，新元素按实参中的顺序添加。也可以用第一个实参指定插入位置。传入集合的第一个元素会插入该位置，其余元素依次紧随其后。原列表中从该位置开始的元素都会向后移动。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 5, 6)
    numbers.addAll(arrayOf(7, 8))
    println(numbers)
    numbers.addAll(2, setOf(3, 4))
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

也可以使用 [`plus` 运算符](collection-combine.md)的就地修改版本 [`plusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/plus-assign.html)（`+=`）。对可变集合使用 `+=` 时，它会添加右侧指定的单个元素或另一个集合中的所有元素。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two")
    numbers += "three"
    println(numbers)
    numbers += listOf("four", "five")
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

## 移除元素 {id="removing-elements"}

使用 [`remove()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/remove.html) 可以从可变集合中移除一个元素。它接收元素值，每次调用只移除一个与该值相等的元素。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 3, 4, 3)
    numbers.remove(3)                    // removes the first `3`
    println(numbers)
    numbers.remove(5)                    // removes nothing
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

要一次移除多个元素，可以使用以下函数。

* [`removeAll()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/remove-all.html) 移除传入集合中出现过的所有元素。也可以传入谓词，此时会移除所有使谓词返回 `true` 的元素。
* [`retainAll()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/retain-all.html) 与 `removeAll()` 作用相反，只保留传入集合中出现过的元素。传入谓词时，只保留满足条件的元素。
* [`clear()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-list/clear.html) 移除集合中的所有元素，使集合变为空集合。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 3, 4)
    println(numbers)
    numbers.retainAll { it >= 3 }
    println(numbers)
    numbers.clear()
    println(numbers)

    val numbersSet = mutableSetOf("one", "two", "three", "four")
    numbersSet.removeAll(setOf("one", "two"))
    println(numbersSet)
//sampleEnd
}
```
{kotlin-runnable="true"}

也可以用 [`minusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/minus-assign.html)（`-=`）移除元素。它是 [`minus`](collection-combine.md) 的就地修改版本。如果右侧是单个元素，`-=` 只移除 _第一次_ 出现的匹配项。如果右侧是集合，则移除 _所有_ 匹配项，包括列表中的重复项。右侧集合中没有匹配项的元素不会影响结果。

```kotlin

fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "three", "four")
    numbers -= "three"
    println(numbers)
    numbers -= listOf("four", "five")
    //numbers -= listOf("four")    // does the same as above
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true"}

## 更新元素 {id="updating-elements"}

列表和映射还支持更新元素，详情请参阅[列表特有的操作](list-operations.md)和[映射特有的操作](map-operations.md)。对于集，更新元素相当于移除一个元素再添加另一个元素，因此没有单独的更新操作。
