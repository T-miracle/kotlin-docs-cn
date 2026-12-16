[//]: # (title: 区间和数列)

在 Kotlin 中，可以用区间和数列表示一系列值。本页介绍如何用运算符创建区间、遍历区间、指定步长以及使用等差数列。

## 区间 {id="range"}

使用 `kotlin.ranges` 包中的 [`.rangeTo()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/range-to.html) 和 [`.rangeUntil()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/range-until.html) 函数，可以方便地创建区间。

区间表示起点和终点明确的一组有序值。遍历整数区间时，默认每次递增 1。例如，`1..4` 表示 1、2、3 和 4。

可以根据是否包含上界来选择区间运算符。

* 包含上界时，用 `..` 运算符调用 `.rangeTo()` 函数。区间包含起始值和结束值。
* 不包含上界时，用 `..<` 运算符调用 `.rangeUntil()` 函数。区间包含起始值，但不包含结束值。

下面是两种写法的示例。

```kotlin
fun main() {
//sampleStart
    // Includes both 1 and 4
    println(4 in 1..4)
    // true

    // Includes 1, excludes 4
    println(4 in 1..<4)
    // false
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-rangeto-rangeuntil"}

区间特别适合用在 `for` 循环中。

```kotlin
fun main() {
//sampleStart
    for (i in 1..4) print(i)
    // 1234
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-for-loop"}

要按降序遍历数字，可以用 [`downTo`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/down-to.html) 函数代替 `..`。

```kotlin
fun main() {
//sampleStart
    for (i in 4 downTo 1) print(i)
    // 4321
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-downto"}

如果希望每一步的增量不是默认的 1，可以用 [`step()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/step.html) 函数指定步长。

```kotlin
fun main() {
//sampleStart
    for (i in 0..8 step 2) print(i)
    println()
    // 02468
    for (i in 0..<8 step 2) print(i)
    println()
    // 0246
    for (i in 8 downTo 0 step 2) print(i)
    // 86420
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-step"}

## 数列 {id="progressions"}

`Int`、`Long` 和 `Char` 等类型的区间可以看作[等差数列](https://en.wikipedia.org/wiki/Arithmetic_progression)。Kotlin 分别用专门的类型 [`IntProgression`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/-int-progression/index.html)、[`LongProgression`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/-long-progression/index.html) 和 [`CharProgression`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/-char-progression/index.html) 表示这些数列。

数列有三个基本属性，分别是首项 `first`、末项 `last` 和非零步长 `step`。从首项开始，后续每一项都等于前一项加上步长。遍历步长为正的数列相当于在 Java 或 JavaScript 中使用带索引的 `for` 循环。

```java
for (int i = first; i <= last; i += step) {
  // ...
}
```

遍历闭区间时会隐式创建一个数列，其首项 `first` 和末项 `last` 分别是区间的两个端点，步长 `step` 为 1。

```kotlin
fun main() {
//sampleStart
    for (i in 1..10) print(i)
    // 12345678910
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-progressions"}

要指定数列的步长，请对区间调用 `step` 函数。

```kotlin

fun main() {
//sampleStart
    for (i in 1..8 step 2) print(i)
    // 1357
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-progressions-step"}

数列的末项 `last` 按以下规则计算。
* 步长为正时，取不大于结束值且满足 `(last - first) % step == 0` 的最大值。
* 步长为负时，取不小于结束值且满足 `(last - first) % step == 0` 的最小值。

因此，末项 `last` 不一定等于指定的结束值。

```kotlin

fun main() {
//sampleStart
    for (i in 1..9 step 3) print(i) // the last element is 7
    // 147
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-progressions-last"}

数列实现了 `Iterable<N>` 接口，其中 `N` 分别为 `Int`、`Long` 或 `Char`，因此可以对数列使用 `map`、`filter` 等[集合函数](collection-operations.md)。

```kotlin

fun main() {
//sampleStart
    println((1..10).filter { it % 2 == 0 })
    // [2, 4, 6, 8, 10]
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-ranges-progressions-filter"}
