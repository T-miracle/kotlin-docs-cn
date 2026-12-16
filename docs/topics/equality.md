[//]: # (title: 相等性)

Kotlin 提供了两种判断相等性的方式：

* _结构相等_（`==`）通过 `equals()` 函数判断两个值是否相等。
* _引用相等_（`===`）检查两个引用是否指向同一个对象。

## 结构相等 {id=structural-equality}

结构相等关注的是两个对象的内容或结构是否相同。使用 `==` 运算符检查相等性，使用 `!=` 检查是否不相等。按照约定，`a == b` 这样的表达式会转换为：

```kotlin
a?.equals(b) ?: (b === null)
```

如果 `a` 不为 `null`，就调用它的 `equals(Any?)` 函数。否则，直接检查 `b` 是否也为 `null`：

```kotlin
fun main() {
    var a = "hello"
    var b = "hello"
    var c = null
    var d = null
    var e = d

    println(a == b)
    // true
    println(a == c)
    // false
    println(c == e)
    // true
}
```
{kotlin-runnable="true" validate="false"}

显式与 `null` 比较时，无需手动优化。编译器会自动将 `a == null` 转换为 `a === null`。

在 Kotlin 中，所有类都从 `Any` 继承 `equals()` 函数。它默认检查[引用相等](#referential-equality)。你可以重写 `equals()`，自定义判断结构相等的规则。

编译器会为值类和数据类自动生成 `equals()` 的重写实现，因此它们默认支持结构相等。

但如果超类将 `equals()` 声明为 `final`，数据类就会沿用超类的实现。

对于未使用 `data` 修饰符声明的普通类，编译器不会自动重写 `equals()`。如果这类对象沿用 `Any` 的默认实现，比较时就会检查引用是否相等。要按内容判断相等性，需要重写 `equals()`。

要自定义相等性检查，请重写 [`equals(other: Any?): Boolean`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-any/equals.html) 函数：

```kotlin
class Point(val x: Int, val y: Int) {
    override fun equals(other: Any?): Boolean {
        if (this === other) return true
        if (other !is Point) return false

        // 比较属性的结构性相等
        return this.x == other.x && this.y == other.y
    }
}
```
> 重写 `equals()` 时，还应重写 [`hashCode()` 函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-any/hash-code.html)，以确保相等的对象具有相同的哈希值。
>
{style="note"}

名称相同但签名不同的函数（如 `equals(other: Foo)`）不会影响 `==` 和 `!=` 运算符的行为。

结构相等与 `Comparable<...>` 接口定义的比较无关。要自定义相等运算符的行为，必须重写 `equals(Any?)`。

## 引用相等 {id=referential-equality}

引用相等检查两个引用是否指向同一个实例。

使用 `===` 运算符检查引用是否相等，使用 `!==` 检查引用是否不相等。当 `a` 和 `b` 指向同一对象或都为 `null` 时，`a === b` 的结果为 `true`：

```kotlin
fun main() {
    var a = "Hello"
    var b = a
    var c = "world"
    var d = "world"

    println(a === b)
    // true
    println(a === c)
    // false
    println(c === d)
    // true

}
```
{kotlin-runnable="true" validate="false"}

对于运行时以原始类型表示的值（例如未装箱的 `Int`），`===` 和 `==` 的检查结果相同。

> Kotlin/JS 对引用相等的实现有所不同。详情请参阅 [Kotlin/JS 文档](js-interop.md#equality)。
>
{style="tip"}

## 浮点数的相等性 {id=floating-point-numbers-equality}

如果两个操作数的静态类型都是浮点类型（`Float`、`Double` 或它们的可空类型），相等性检查遵循 [IEEE 754 浮点算术标准](https://en.wikipedia.org/wiki/IEEE_754)。

如果无法从静态类型确定操作数是浮点数，则按结构相等的规则判断。此时，相等性检查和排序与 IEEE 754 的规定有以下差异：

* `NaN` 等于自身。
* 排序时，`NaN` 大于其他任何值（包括 `POSITIVE_INFINITY`）。
* `-0.0` 不等于 `0.0`。

详情请参阅[浮点数比较](numbers.md#floating-point-number-comparison)。

## 数组的相等性 {id=array-equality}

要检查两个数组的元素及其顺序是否相同，请使用 [`contentEquals()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/content-equals.html)。

详情请参阅[比较数组](arrays.md#compare-arrays)。
