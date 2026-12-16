# 静态分派

如果编译器根据声明的类型就能确定调用哪个函数，这种调用方式就称为**静态分派**。Kotlin 在选择扩展函数时，依据的是扩展接收者的静态类型。

```kotlin
open class Shape {
    open fun name() = "Shape"
}

class Circle : Shape() {
    override fun name() = "Circle"
}

fun Shape.describe() = "Shape extension"
fun Circle.describe() = "Circle extension"

fun main() {
    val shape: Shape = Circle()
    println(shape.describe()) // Shape extension
    println(shape.name())     // Circle
}
```

虽然 `shape` 引用的是 `Circle` 实例，但变量声明的类型是 `Shape`，所以编译器选择了 `Shape.describe()`。

调用可重写的成员函数 `name()` 时，运行时会根据对象的实际类型选择 `Circle` 的实现。这称为**动态分派**。
