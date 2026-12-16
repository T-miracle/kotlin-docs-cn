[//]: # (title: 映射特有的操作)

在[映射](collection-types.md#map)中，可以自行指定键和值的类型。通过键访问条目的方式使映射支持多种专用操作，例如按键取值、按键或按值单独筛选。本页介绍标准库提供的映射处理函数。

## 获取键和值 {id="retrieve-keys-and-values"}

要从映射中获取值，请将键传给 [`get()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-map/get.html) 函数，也可以简写为 `[key]`。如果找不到指定的键，函数会返回 `null`。另一个函数 [`getValue()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/get-value.html) 的行为略有不同，默认情况下，找不到键时会抛出异常。还可以用以下函数处理键不存在的情况。

* [`getOrElse()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/get-or-else.html) 的用法与列表中的类似。键不存在时，它会返回给定 Lambda 表达式的计算结果。
* [`getOrDefault()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/get-or-default.html) 在找不到键时返回指定的默认值。

如果映射的值可以为 `null`，可以使用以下函数明确区分键不存在和键对应的值为 `null` 这两种情况。

* `getOrElseIfNull()` 在键不存在或对应的值为 `null` 时，返回默认值函数的计算结果。
* `getOrElseIfMissing()` 仅在键不存在时返回默认值函数的计算结果。

下面的示例展示了这些函数的区别。

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
//sampleStart
    val numbersMap = mapOf("one" to 1, "two" to 2, "three" to 3)
    println(numbersMap.get("one"))
    // 1

    println(numbersMap["one"])
    // 1

    println(numbersMap.getOrDefault("four", 10))
    // 10

    println(numbersMap["five"])
    // null

    val nullableMap = mapOf("one" to 1, "two" to null)
    println(nullableMap.getOrElseIfNull("two") { 0 })
    // 0

    println(nullableMap.getOrElseIfMissing("two") { 0 })
    // null

    // Throws an exception because "six" is missing from the map
    // numbersMap.getValue("six")

//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4"}

要处理映射中的所有键或所有值，可以分别访问 `keys` 和 `values` 属性。`keys` 是所有键组成的集，`values` 是所有值组成的集合。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mapOf("one" to 1, "two" to 2, "three" to 3)
    println(numbersMap.keys)
    println(numbersMap.values)
//sampleEnd
}
```
{kotlin-runnable="true"}

## 筛选 {id="filter"}

与其他集合一样，映射也可以用[筛选](collection-filtering.md)函数 [`filter()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter.html) 处理。对映射调用 `filter()` 时，谓词接收一个映射条目（`Map.Entry`），因此可以同时使用键和值来判断是否保留该条目。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mapOf("key1" to 1, "key2" to 2, "key3" to 3, "key11" to 11)
    val filteredMap = numbersMap.filter { (key, value) -> key.endsWith("1") && value > 10}
    println(filteredMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

映射还支持两种专用的筛选方式。[`filterKeys()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter-keys.html) 的谓词只检查键，[`filterValues()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter-values.html) 的谓词只检查值。两个函数都会返回由符合条件的条目组成的新映射。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mapOf("key1" to 1, "key2" to 2, "key3" to 3, "key11" to 11)
    val filteredKeysMap = numbersMap.filterKeys { it.endsWith("1") }
    val filteredValuesMap = numbersMap.filterValues { it < 10 }

    println(filteredKeysMap)
    println(filteredValuesMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

## plus 和 minus 运算符 {id="plus-and-minus-operators"}

由于映射通过键访问元素，[`plus`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/plus.html)（`+`）和 [`minus`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/minus.html)（`-`）运算符在映射上的行为与其他集合有所不同。`plus` 左侧是 `Map`，右侧可以是 `Pair` 或另一个 `Map`。它会返回包含两侧条目的新映射。如果两侧出现相同的键，结果采用右侧的条目。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mapOf("one" to 1, "two" to 2, "three" to 3)
    println(numbersMap + Pair("four", 4))
    println(numbersMap + Pair("one", 10))
    println(numbersMap + mapOf("five" to 5, "one" to 11))
//sampleEnd
}
```
{kotlin-runnable="true"}

`minus` 会根据左侧映射创建一个新映射，排除键出现在右侧操作数中的条目。右侧可以是单个键，也可以是由键组成的列表、集等集合。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mapOf("one" to 1, "two" to 2, "three" to 3)
    println(numbersMap - "one")
    println(numbersMap - listOf("two", "four"))
//sampleEnd
}
```
{kotlin-runnable="true"}

有关在可变映射上使用 [`plusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/plus-assign.html)（`+=`）和 [`minusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/minus-assign.html)（`-=`）运算符的详细说明，请参阅下文的[映射写操作](#map-write-operations)。

## 映射写操作 {id="map-write-operations"}

[可变映射](collections-overview.md#read-only-and-mutable-collections)支持通过键访问和修改值的专用写操作。

映射的写操作遵循以下规则。

* 可以更新条目的值。条目一旦添加，就不能直接更换它的键。
* 每个键只对应一个值。可以添加或移除整个条目。

下面介绍标准库为可变映射提供的写操作函数。

### 添加和更新条目 {id="add-and-update-entries"}

使用 [`put()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-map/put.html) 可以向可变映射添加一个键值对。对于默认实现 `LinkedHashMap`，新插入的条目在遍历时排在最后。对于有序映射，新条目的位置取决于键的排序规则。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2)
    numbersMap.put("three", 3)
    println(numbersMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

使用 [`putAll()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/put-all.html) 可以一次添加多个条目。实参可以是一个 `Map`，也可以是由 `Pair` 对象组成的 `Iterable`、`Sequence` 或 `Array`。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2, "three" to 3)
    numbersMap.putAll(setOf("four" to 4, "five" to 5))
    println(numbersMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

如果指定的键已存在，`put()` 和 `putAll()` 都会覆盖原值，因此也可以用它们更新条目的值。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2)
    val previousValue = numbersMap.put("one", 11)
    println("value associated with 'one', before: $previousValue, after: ${numbersMap["one"]}")
    println(numbersMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

还可以通过以下两种运算符简写形式添加条目。

* [`plusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/plus-assign.html)（`+=`）运算符。
* `set()` 对应的 `[]` 运算符。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2)
    numbersMap["three"] = 3     // calls numbersMap.put("three", 3)
    numbersMap += mapOf("four" to 4, "five" to 5)
    println(numbersMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

如果键已存在，这些运算符会覆盖相应条目的值。

#### 为缺失的条目添加默认值 {id="add-default-values-for-missing-entries"}

如果希望在已有值时返回该值，在没有可用值时添加默认值，可以使用 [`.getOrPut()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/get-or-put.html) 扩展函数。当键不存在或对应的值为 `null` 时，`.getOrPut()` 会存储并返回默认值。

对于值可空的映射，可以用 `.getOrPutIfNull()` 和 `.getOrPutIfMissing()` 控制如何处理 `null` 值。

* `getOrPutIfNull()` 的行为与 `getOrPut()` 相同，在键不存在或对应的值为 `null` 时使用默认值。
* `getOrPutIfMissing()` 仅在键不存在时使用默认值。

`getOrPutIfNull()` 和 `getOrPutIfMissing()` 是[实验性函数](components-stability.md#stability-levels-explained)。请使用 `@OptIn(ExperimentalStdlibApi::class)` 注解显式选择加入。

下面是一个示例。

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
//sampleStart
    val mapForNull = mutableMapOf<String, Int?>("one" to null)
    val mapForMissing = mutableMapOf<String, Int?>("one" to null)

    // Replaces the value because "one" has a null value
    mapForNull.getOrPutIfNull("one") { 1 }

    println(mapForNull)
    // {one=1}

    // Keeps the null value because "one" exists in the map
    mapForMissing.getOrPutIfMissing("one") { 1 }

    println(mapForMissing)
    // {one=null}
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4"}

### 移除条目 {id="remove-entries"}

要从可变映射中移除条目，请使用 [`remove()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-mutable-map/remove.html)。可以只传入键，也可以同时传入键和值。如果同时指定了键和值，只有当该键对应的值与第二个实参匹配时，才会移除该条目。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2, "three" to 3)
    numbersMap.remove("one")
    println(numbersMap)
    numbersMap.remove("three", 4)            //doesn't remove anything
    println(numbersMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

也可以对映射的 `keys` 或 `values` 调用 `remove()`，传入要移除的条目的键或值。对 `values` 调用时，`remove()` 只移除第一个具有指定值的条目。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2, "three" to 3, "threeAgain" to 3)
    numbersMap.keys.remove("one")
    println(numbersMap)
    numbersMap.values.remove(3)
    println(numbersMap)
//sampleEnd
}
```
{kotlin-runnable="true"}

可变映射也支持 [`minusAssign`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/minus-assign.html)（`-=`）运算符。

```kotlin

fun main() {
//sampleStart
    val numbersMap = mutableMapOf("one" to 1, "two" to 2, "three" to 3)
    numbersMap -= "two"
    println(numbersMap)
    numbersMap -= "five"             //doesn't remove anything
    println(numbersMap)
//sampleEnd
}
```
{kotlin-runnable="true"}
