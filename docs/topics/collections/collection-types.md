[//]: # (title: 集合类型)

Kotlin 提供三种主要的集合类型，即[列表（List）](#list)、[集（Set）](#set)和[映射（Map）](#map)。请根据数据的存储和访问方式选择合适的类型。

## 列表（List） {id="list"}

[`List<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/index.html) 按指定顺序存储元素，支持按索引访问。索引从零开始，到 `lastIndex`（即 `list.size - 1`）结束。列表允许包含重复元素，包括指向同一对象的多个引用。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")

    println("Number of elements: ${numbers.size}")
    // Number of elements: 4

    println("Third element: ${numbers.get(2)}")
    // Third element: three

    println("Fourth element: ${numbers[3]}")
    // Fourth element: four

    println("Index of element \"two\": ${numbers.indexOf("two")}")
    // Index of element "two": 1
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

> 按索引访问的性能取决于列表的实现。如果要处理所有元素，建议直接遍历列表，避免反复按索引访问。
>
{style="tip"}

如果两个列表的大小相同，且对应位置上的元素都[结构相等](equality.md#structural-equality)，这两个列表就相等。

```kotlin
data class Person(var name: String, var age: Int)

fun main() {
//sampleStart
    val bob = Person("Bob", 31)
    val people = listOf(Person("Adam", 20), bob, bob)
    val people2 = listOf(Person("Adam", 20), Person("Bob", 31), bob)

    println(people == people2)
    // true

    bob.age = 32
    println(people == people2)
    // false
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

[`MutableList<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-list/index.html) 在 `List` 的基础上增加了列表特有的写操作。与[数组](arrays.md)不同，可变列表的大小会随元素的增删而变化。你也可以替换指定位置上的元素。

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf(1, 2, 3, 4)
    // Adds an element to the list
    numbers.add(5)
    // Removes the element at index 1
    numbers.removeAt(1)
    // Replaces the element at index 0
    numbers[0] = 0

    numbers.shuffle()
    println(numbers)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

`MutableList` 的默认实现是 [`ArrayList`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-array-list/index.html)。

## 集（Set） {id="set"}

[`Set<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-set/index.html) 中的元素互不重复。`Set<T>` 接口不保证迭代顺序，具体顺序取决于实现。如果元素类型可空且具体实现支持 `null`，集就可以包含至多一个 `null` 元素。\

如果两个集的大小相同，且一个集中的每个元素都能在另一个集中找到相等的元素，这两个集就相等。

```kotlin
fun main() {
//sampleStart
    val numbers = setOf(1, 2, 3, 4)
    println("Number of elements: ${numbers.size}")
    // Number of elements: 4

    if (numbers.contains(1)) println("1 is in the set")
    // 1 is in the set

    val numbersBackwards = setOf(4, 3, 2, 1)
    println("The sets are equal: ${numbers == numbersBackwards}")
    // The sets are equal: true
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

[`MutableSet<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-set/index.html) 在 `Set` 的基础上增加了 `MutableCollection` 提供的写操作。

[`LinkedHashSet`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-linked-hash-set/index.html) 是 `MutableSet` 的默认实现。它会保留元素的插入顺序，因此 `first()` 和 `last()` 等依赖顺序的函数会返回可预测的结果。

```kotlin
fun main() {
//sampleStart
    // LinkedHashSet is the default implementation
    val numbers = setOf(1, 2, 3, 4)
    val numbersBackwards = setOf(4, 3, 2, 1)

    println(numbers.first() == numbersBackwards.first())
    // false

    println(numbers.first() == numbersBackwards.last())
    // true
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

如果无需保证迭代顺序，可以使用另一种实现 [`HashSet`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-hash-set/index.html)。它比 `LinkedHashSet` 占用的内存更少，但由于迭代顺序没有保证，不能指望 `first()` 和 `last()` 按插入顺序返回元素。

## 映射（Map） {id="map"}

[`Map<K, V>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-map/index.html) 虽然没有继承 `Collection` 接口，但也是 Kotlin 的集合类型。`Map` 存储的是 _键值对_，也称为 _条目_。键必须唯一，不同的键可以对应相等的值。`Map` 接口提供了按键取值、查找键或值等专用操作。

```kotlin
fun main() {
//sampleStart
    val numbersMap = mapOf("key1" to 1, "key2" to 2, "key3" to 3, "key4" to 1)

    println("All keys: ${numbersMap.keys}")
    // All keys: [key1, key2, key3, key4]

    println("All values: ${numbersMap.values}")
    // All values: [1, 2, 3, 1]

    if ("key2" in numbersMap) println("Value by key \"key2\": ${numbersMap["key2"]}")
    // Value by key "key2": 2

    if (1 in numbersMap.values) println("The value 1 is in the map")
    // The value 1 is in the map

    // Checks for the value with containsValue(), equivalent to the previous condition
    if (numbersMap.containsValue(1)) println("The value 1 is in the map")
    // The value 1 is in the map
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

如果键类型可空且具体实现支持 `null` 键，映射就可以包含至多一个 `null` 键。值能否为 `null` 同样取决于值的类型和映射的实现。

只要包含相同的键值对，两个映射就相等，与条目顺序无关。

```kotlin
fun main() {
//sampleStart
    val numbersMap = mapOf("key1" to 1, "key2" to 2, "key3" to 3, "key4" to 1)
    val anotherMap = mapOf("key2" to 2, "key1" to 1, "key4" to 1, "key3" to 3)

    println("The maps are equal: ${numbersMap == anotherMap}")
    // The maps are equal: true
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

[`MutableMap<K, V>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-map/index.html) 在 `Map` 的基础上增加了映射特有的写操作。例如，可以添加新键值对，或更新指定键对应的值。

```kotlin
fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2)
    numbersMap.put("three", 3)
    numbersMap["one"] = 11

    println(numbersMap)
    // {one=11, two=2, three=3}
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.3"}

[`LinkedHashMap`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-linked-hash-map/index.html) 是 `MutableMap` 的默认实现，会保留条目的插入顺序。另一种实现 [`HashMap`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-hash-map/index.html) 则不保证条目顺序。

## 双端队列（ArrayDeque） {id="arraydeque"}

[`ArrayDeque<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-array-deque/) 是双端队列的一种实现，允许在队首和队尾添加或移除元素。在 Kotlin 中，`ArrayDeque` 既可用作栈，也可用作队列。它使用可调整大小的数组存储元素。

```kotlin
fun main() {
    val deque = ArrayDeque(listOf(1, 2, 3))

    deque.addFirst(0)
    deque.addLast(4)
    println(deque)
    // [0, 1, 2, 3, 4]

    println(deque.first())
    // 0

    println(deque.last())
    // 4

    deque.removeFirst()
    deque.removeLast()
    println(deque)
    // [1, 2, 3]
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}