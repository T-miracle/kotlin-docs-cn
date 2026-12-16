[//]: # (title: Kotlin/JS 反射)

Kotlin/JS 对 Kotlin [反射 API](reflection.md) 的支持有限，目前只支持以下部分。

* [类引用](reflection.md#obtain-a-runtime-class)（`::class`）
* [`KType` 和 `typeOf()`](#ktype-and-typeof)
* [`KClass` 和 `createInstance()`](#kclass-and-createinstance)

## 类引用 {id="class-references"}

`::class` 语法会返回一个类引用，指向实例所属的类或指定类型对应的类。在 Kotlin/JS 中，`::class` 表达式的值是 [KClass](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-class/) 的精简实现，仅支持以下功能。
* [simpleName](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-class/simple-name.html) 和 [isInstance()](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-class/is-instance.html) 成员。
* [cast()](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/cast.html) 和 [safeCast()](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/safe-cast.html) 扩展函数。

此外，还可以通过 [KClass.js](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/js.html) 访问类对应的 [JsClass](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/-js-class/index.html) 实例。`JsClass` 实例本身就是对构造函数的引用，可以将它传给需要构造函数引用的 JavaScript 函数。

## KType 和 typeOf() {id="ktype-and-typeof"}

[`typeOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/type-of.html) 函数为指定类型构造一个 [`KType`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-type/) 实例。除 Java 特有的部分外，Kotlin/JS 完整支持 `KType` API。

## KClass 和 createInstance() {id="kclass-and-createinstance"}

[`createInstance()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.full/create-instance.html) 函数可以根据 [KClass](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-class/) 类引用创建指定类的新实例，便于在运行时使用 Kotlin 类引用。

## 示例 {id="example"}

以下示例展示了如何在 Kotlin/JS 中使用反射。

```kotlin
open class Shape
class Rectangle : Shape()

inline fun <reified T> accessReifiedTypeArg() =
    println(typeOf<T>().toString())

fun main() {
    val s = Shape()
    val r = Rectangle()

    println(r::class.simpleName) // Prints "Rectangle"
    println(Shape::class.simpleName) // Prints "Shape"
    println(Shape::class.js.name) // Prints "Shape"

    println(Shape::class.isInstance(r)) // Prints "true"
    println(Rectangle::class.isInstance(s)) // Prints "false"
    val rShape = Shape::class.cast(r) // Casts a Rectangle "r" to Shape

    accessReifiedTypeArg<Rectangle>() // Accesses the type via typeOf(). Prints "Rectangle"
}
```
