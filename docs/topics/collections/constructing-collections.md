[//]: # (title: 创建集合)

## 根据元素创建集合 {id="construct-from-elements"}

最常见的方式是调用标准库函数 [`listOf<T>()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/list-of.html)、[`setOf<T>()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/set-of.html)、[`mutableListOf<T>()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/mutable-list-of.html) 或 [`mutableSetOf<T>()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/mutable-set-of.html)。如果将元素作为实参传入并用逗号分隔，编译器会自动推断元素类型。创建空集合时，请显式指定类型。

```kotlin
val numbersSet = setOf("one", "two", "three", "four")
val emptySet = mutableSetOf<String>()
```

同样，可以使用 [`mapOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map-of.html) 和 [`mutableMapOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/mutable-map-of.html) 创建映射。键和值以 `Pair` 对象的形式传入，通常用中缀函数 `to` 创建这些对象。

```kotlin
val numbersMap = mapOf("key1" to 1, "key2" to 2, "key3" to 3, "key4" to 1)
```

`to` 会创建生命周期很短的 `Pair` 对象，因此建议仅在性能要求不高时使用。要减少额外的内存开销，可以采用其他方式。例如，先创建可变映射，再通过写操作填充它。使用 [`apply()`](scope-functions.md#apply) 函数可以将这些初始化操作连贯地写在一起。

```kotlin
val numbersMap = mutableMapOf<String, String>().apply { this["one"] = "1"; this["two"] = "2" }
```

## 使用集合构建函数 {id="create-with-collection-builder-functions"}

还可以调用构建函数 [`buildList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-list.html)、[`buildSet()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-set.html) 或 [`buildMap()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-map.html)。它们会创建相应类型的可变集合，让你通过[写操作](collection-write.md)填充集合，然后返回包含相同元素的只读集合。

```kotlin
val map = buildMap { // this is MutableMap<String, Int>, types of key and value are inferred from the `put()` calls below
    put("a", 1)
    put("b", 0)
    put("c", 4)
}

println(map) // {a=1, b=0, c=4}
```

## 空集合 {id="empty-collections"}

标准库也提供了专门创建空集合的函数，包括 [`emptyList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/empty-list.html)、[`emptySet()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/empty-set.html) 和 [`emptyMap()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/empty-map.html)。创建空集合时，应指定集合所能容纳的元素类型。

```kotlin
val empty = emptyList<String>()
```

## 用初始化函数创建列表 {id="initializer-functions-for-lists"}

可以通过类似构造函数的写法创建列表。传入列表大小和一个初始化函数，后者根据每个元素的索引确定它的值。

```kotlin
fun main() {
//sampleStart
    val doubled = List(3, { it * 2 })  // or MutableList if you want to change its content later
    println(doubled)
//sampleEnd
}
```
{kotlin-runnable="true"}

## 使用具体类型的构造函数 {id="concrete-type-constructors"}

要创建 `ArrayList` 或 `LinkedList` 等具体类型的集合，可以直接调用相应类型的构造函数。`Set` 和 `Map` 的实现类也提供了类似的构造函数。

```kotlin
val linkedList = LinkedList<String>(listOf("one", "two", "three"))
val presizedSet = HashSet<Int>(32)
```

## 复制集合 {id="copy"}

要创建与现有集合包含相同元素的集合，可以使用复制函数。标准库中的集合复制函数执行的是 _浅复制_，新旧集合引用相同的元素对象。因此，修改某个元素对象的内部状态时，所有引用该对象的副本都能看到变化。

[`toList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-list.html)、[`toMutableList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-mutable-list.html) 和 [`toSet()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/to-set.html) 等复制函数会为某一时刻的集合创建快照。新集合包含与原集合相同的元素。此后，在原集合中添加或移除元素不会影响副本，对可变副本增删元素也不会影响原集合。

```kotlin
class Person(var name: String)
fun main() {
//sampleStart
    val alice = Person("Alice")
    val sourceList = mutableListOf(alice, Person("Bob"))
    val copyList = sourceList.toList()
    sourceList.add(Person("Charles"))
    alice.name = "Alicia"
    println("First item's name is: ${sourceList[0].name} in source and ${copyList[0].name} in copy")
    println("List size is: ${sourceList.size} in source and ${copyList.size} in copy")
//sampleEnd
}
```
{kotlin-runnable="true"}

这些函数还可以在集合类型之间转换，例如根据列表创建集，或根据集创建列表。

```kotlin
fun main() {
//sampleStart
    val sourceList = mutableListOf(1, 2, 3)
    val copySet = sourceList.toMutableSet()
    copySet.add(3)
    copySet.add(4)
    println(copySet)
//sampleEnd
}
```
{kotlin-runnable="true"}

你也可以让多个引用指向同一个集合实例。用已有集合初始化另一个集合变量时，就会创建这样的引用。通过任意一个引用修改集合后，其他引用也能看到变化。

```kotlin
fun main() {
//sampleStart
    val sourceList = mutableListOf(1, 2, 3)
    val referenceList = sourceList
    referenceList.add(4)
    println("Source size: ${sourceList.size}")
//sampleEnd
}
```
{kotlin-runnable="true"}

还可以在初始化时限制对集合的修改。例如，创建一个指向 `MutableList` 的 `List` 引用后，如果尝试通过该引用修改集合，编译器就会报错。

```kotlin
fun main() {
//sampleStart
    val sourceList = mutableListOf(1, 2, 3)
    val referenceList: List<Int> = sourceList
    //referenceList.add(4)            //compilation error
    sourceList.add(4)
    println(referenceList) // shows the current state of sourceList
//sampleEnd
}
```
{kotlin-runnable="true"}

## 通过对其他集合执行操作来创建集合 {id="invoke-functions-on-other-collections"}

许多集合操作都会生成新集合。例如，[筛选](collection-filtering.md)列表会创建一个包含所有符合条件的元素的新列表。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    val longerThan3 = numbers.filter { it.length > 3 }
    println(longerThan3)
//sampleEnd
}
```
{kotlin-runnable="true"}

[映射](collection-transformations.md#map)操作将转换结果组成列表。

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

[关联](collection-transformations.md#associate)操作生成映射。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    println(numbers.associateWith { it.length })
//sampleEnd
}
```
{kotlin-runnable="true"}

有关 Kotlin 集合操作的更多信息，请参阅[集合操作概览](collection-operations.md)。
