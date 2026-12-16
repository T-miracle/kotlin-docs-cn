[//]: # (title: 嵌套类和内部类)

在一个类中声明的类称为**嵌套类**。默认情况下，创建嵌套类的实例时不需要外部类的实例。

```kotlin
class Outer {
    private val bar: Int = 1
    class Nested {
        fun foo() = 2
    }
}

val demo = Outer.Nested().foo() // == 2
```

类和接口都可以嵌套声明。你可以在类中声明接口，也可以在接口中声明类或其他接口。

```kotlin
interface OuterInterface {
    class InnerClass
    interface InnerInterface
}

class OuterClass {
    class InnerClass
    interface InnerInterface
}
```

## 内部类 {id=内部类}

用 `inner` 标记的嵌套类称为**内部类**。每个内部类实例都持有对外部类实例的引用，因此可以访问外部类的成员，包括私有成员。

```kotlin
class Outer {
    private val bar: Int = 1
    inner class Inner {
        fun foo() = bar
    }
}

val demo = Outer().Inner().foo() // == 1
```

在内部类中，`this` 指向当前内部类实例。要引用外部类实例，可以写 `this@Outer`。详见[带限定符的 `this` 表达式](this-expressions.md)。

## 匿名内部类

可以用[对象表达式](object-declarations.md#object-expressions)创建匿名内部类的实例。

```kotlin
window.addMouseListener(object : MouseAdapter() {

    override fun mouseClicked(e: MouseEvent) { ... }

    override fun mouseEntered(e: MouseEvent) { ... }
})
```

> 在 JVM 上，如果 Java 接口只有一个抽象方法，就可以在接口名后写一个 lambda 表达式，创建该函数式接口的实例。
>
> ```kotlin
> val listener = ActionListener { println("clicked") }
> ```
>
{style="note"}
