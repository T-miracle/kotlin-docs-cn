[//]: # (title: 继承)

> 在设计类的继承层次结构时，可以优先考虑[抽象类](classes.md#abstract-classes)或[接口](interfaces.md)。
> 抽象类和接口默认都可以被继承，其他类可以继承并实现它们的成员。
>
{style="tip"}

Kotlin 中所有类都有一个共同的超类 `Any`。如果类没有显式声明超类型，它的默认超类就是 `Any`。

```kotlin
class Example // 隐式继承自 Any
```

`Any` 定义了三个方法，分别是 `equals()`、`hashCode()` 和 `toString()`。所有 Kotlin 类都继承了这些方法。

Kotlin 中的普通类默认为 `final`，无法被继承。要允许其他类继承它，请使用 `open` 关键字。

```kotlin
open class Base // 类是可继承的
```

详见[`open` 关键字](#open-keyword)。

要显式声明超类型，请在类头中加上冒号，后面写出超类型。

```kotlin
open class Base(p: Int)

class Derived(p: Int) : Base(p)
```

如果<tooltip term="派生类">派生类</tooltip>有主构造函数，就必须在类头中调用基类的构造函数。调用时可以使用派生类主构造函数的参数。

如果<tooltip term="派生类">派生类</tooltip>没有主构造函数，每个次构造函数都必须用 `super` 调用基类的构造函数，或用 `this` 委托给另一个最终会调用基类构造函数的次构造函数。这样，无论通过哪个构造函数创建<tooltip term="派生类">派生类</tooltip>的实例，基类部分都能得到初始化。

在这种情况下，不同的次构造函数可以调用基类的不同构造函数。

```kotlin
class MyView : View {
    constructor(ctx: Context) : super(ctx)

    constructor(ctx: Context, attrs: AttributeSet) : super(ctx, attrs)
}
```

## `open` 关键字 {id=open-keyword}

在 Kotlin 中，`open` 用在类上表示该类可以被继承，用在成员（函数或属性）上表示该成员可以被子类重写。普通类及其新声明的成员默认为 `final`。要允许继承和重写，需要分别给类和相应的成员加上 `open`。

```kotlin
// Base class with the open keyword to allow inheritance
open class Person(
    val name: String,
) {
    // Open function that can be overridden in a subclass
    open fun introduce() {
        println("Hello, my name is $name.")
    }
}

// Subclass that inherits from Person and overrides the introduce() function
class Student(
    name: String,
    val school: String,
) : Person(name) {
    override fun introduce() {
        println("Hi, I'm $name, and I study at $school.")
    }
}
```

重写基类成员时，重写后的成员默认仍可被后续子类重写。如果希望禁止进一步重写，请给该成员加上 `final`。

```kotlin
// Base class with the open keyword to allow inheritance
open class Person(
    val name: String,
) {
    // Open function that can be overridden in a subclass
    open fun introduce() {
        println("Hello, my name is $name.")
    }
}

// Subclass that inherits from Person and overrides the introduce() function
class Student(
    name: String,
    val school: String,
) : Person(name) {
    // The final keyword prevents further overrides in subclasses
    final override fun introduce() {
        println("Hi, I'm $name, and I study at $school.")
    }
}
```

## 重写方法 {id=overriding-methods}

在 Kotlin 中，基类要显式标明哪些方法允许重写，子类也要显式标明自己重写了哪些方法。

```kotlin
open class Shape {
    open fun draw() { /*...*/ }
    fun fill() { /*...*/ }
}

class Circle() : Shape() {
    override fun draw() { /*...*/ }
}
```

`Circle.draw()` 必须带有 `override` 修饰符，否则编译器会报错。`Shape.fill()` 没有标记为 `open`，因此无论是否添加 `override`，子类都不能声明签名相同的方法。对于 `final` 类，由于无法派生子类，给它的成员加上 `open` 也没有实际作用。

带有 `override` 的成员默认可以再次被子类重写。要禁止再次重写，请加上 `final`。

```kotlin
open class Rectangle() : Shape() {
    final override fun draw() { /*...*/ }
}
```

## 重写属性 {id=重写属性}

重写属性与重写方法类似。<tooltip term="派生类">派生类</tooltip>重写基类的属性时，必须使用 `override` 关键字，且属性类型必须兼容。重写只读属性时，可以提供属性初始化表达式，也可以自定义 getter。

```kotlin
open class Shape {
    open val vertexCount: Int = 0
}

class Rectangle : Shape() {
    override val vertexCount = 4
}
```

可以用 `var` 属性重写 `val` 属性，但不能用 `val` 重写 `var`。这是因为 `val` 只要求提供 getter。用 `var` 重写它，相当于在<tooltip term="派生类">派生类</tooltip>中增加了 setter。反过来则会丢失原有的 setter。

也可以在主构造函数中声明属性时直接使用 `override`。

```kotlin
interface Shape {
    val vertexCount: Int
}

class Rectangle(override val vertexCount: Int = 4) : Shape // 总是有4个顶点

class Polygon : Shape {
    override var vertexCount: Int = 0  // 以后可以设置为任意数字
}
```

## 派生类初始化顺序 {id=derived-class-initialization-order}

创建<tooltip term="派生类">派生类</tooltip>实例时，先对传给基类构造函数的实参求值，再初始化基类部分。基类初始化完成后，才会执行<tooltip term="派生类">派生类</tooltip>自己的初始化逻辑。

```kotlin
//sampleStart
open class Base(val name: String) {

    init { println("初始化基类") }

    open val size: Int = 
        name.length.also { println("在基类中初始化 size: $it") }
}

class Derived(
    name: String,
    val lastName: String,
) : Base(name.replaceFirstChar { it.uppercase() }.also { println("基类参数: $it") }) {

    init { println("初始化派生类") }

    override val size: Int =
        (super.size + lastName.length).also { println("在派生类中初始化 size: $it") }
}
//sampleEnd

fun main() {
    println("构造派生类(\"hello\", \"world\")")
    Derived("hello", "world")
}
```
{kotlin-runnable="true"}

执行基类构造函数时，<tooltip term="派生类">派生类</tooltip>声明或重写的属性还没有完成初始化。如果基类的初始化代码直接访问这些属性，或通过被重写的 `open` 成员间接访问它们，就可能得到错误结果，甚至引发运行时错误。因此，设计基类时应避免在构造函数、属性初始化表达式和 `init` 块中使用 `open` 成员。

## 调用超类实现 {id=调用超类实现}

在<tooltip term="派生类">派生类</tooltip>中，可以通过 `super` 调用超类提供的函数或属性访问器实现。

```kotlin
open class Rectangle {
    open fun draw() { println("绘制矩形") }
    val borderColor: String get() = "黑色"
}

class FilledRectangle : Rectangle() {
    override fun draw() {
        super.draw()
        println("填充矩形")
    }

    val fillColor: String get() = super.borderColor
}
```

在内部类中，要调用外部类的超类实现，可以用外部类名限定 `super`，例如 `super@Outer`。

```kotlin
open class Rectangle {
    open fun draw() { println("绘制矩形") }
    val borderColor: String get() = "黑色"
}

//sampleStart
class FilledRectangle: Rectangle() {
    override fun draw() {
        val filler = Filler()
        filler.drawAndFill()
    }
    
    inner class Filler {
        fun fill() { println("填充") }
        fun drawAndFill() {
            super@FilledRectangle.draw() // 调用 Rectangle 的 draw() 实现
            fill()
            println("绘制带颜色的填充矩形，颜色为 ${super@FilledRectangle.borderColor}") // 使用 Rectangle 的 borderColor 的 get() 实现
        }
    }
}
//sampleEnd

fun main() {
    val fr = FilledRectangle()
    fr.draw()
}
```
{kotlin-runnable="true"}

## 重写规则 {id=overriding-rules}

如果一个类从多个直接超类型继承了同一成员的不同实现，就必须重写该成员，给出自己的实现。重写时可以复用继承来的实现。

要指定调用哪个超类型的实现，请在 `super` 后用尖括号写出超类型的名称，例如 `super<Base>`。

```kotlin
open class Rectangle {
    open fun draw() { /* ... */ }
}

interface Polygon {
    fun draw() { /* ... */ } // 接口成员默认为 'open'
}

class Square() : Rectangle(), Polygon {
    // 编译器要求必须重写 draw()：
    override fun draw() {
        super<Rectangle>.draw() // 调用 Rectangle.draw()
        super<Polygon>.draw() // 调用 Polygon.draw()
    }
}
```

`Square` 可以继承 `Rectangle` 类并实现 `Polygon` 接口。由于二者都提供了 `draw()` 的实现，`Square` 必须重写 `draw()` 来消除歧义。
