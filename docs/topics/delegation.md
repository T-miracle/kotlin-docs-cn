[//]: # (title: 委托)

[委托模式](https://en.wikipedia.org/wiki/Delegation_pattern)让一个对象把工作交给另一个对象，从而复用已有实现。Kotlin 原生支持这种模式，你无需为每个成员手写转发代码。

例如，类 `Derived` 可以把接口 `Base` 的所有公有成员委托给对象 `b`，从而实现该接口。

```kotlin
interface Base {
    fun print()
}

class BaseImpl(val x: Int) : Base {
    override fun print() { print(x) }
}

class Derived(b: Base) : Base by b

fun main() {
    val base = BaseImpl(10)
    val derived = Derived(base)

    derived.print()
    // 10
}
```
{kotlin-runnable="true"}

超类型列表中的 `Base by b` 告诉编译器，让 `Derived` 实例保存对 `b` 的引用，并自动生成将 `Base` 接口的方法调用转发给 `b` 的代码。

## 重写通过委托实现的接口成员

你可以在 `Derived` 中[重写](inheritance.md#overriding-methods)个别成员。下面的 `derived.printMessage()` 调用 `Derived` 自己的实现，输出 `abc`。`derived.printMessageLine()` 仍由 `b` 处理，输出 `10`。

```kotlin
interface Base {
    fun printMessage()
    fun printMessageLine()
}

class BaseImpl(val x: Int) : Base {
    override fun printMessage() { print(x) }
    override fun printMessageLine() { println(x) }
}

class Derived(b: Base) : Base by b {
    override fun printMessage() { println("abc") }
}

fun main() {
    val base = BaseImpl(10)
    val derived = Derived(base)

    derived.printMessage()
    // abc
    derived.printMessageLine()
    // 10
}
```
{kotlin-runnable="true"}

重写只影响通过 `Derived` 实例访问的成员。下面的 `derived.print()` 会转发给 `b`。执行 `BaseImpl.print()` 时，`this` 指向 `b`，因此读取的是 `b.message`。直接访问 `derived.message` 才会得到 `Derived` 重写的值。

```kotlin
interface Base {
    val message: String
    fun print()
}

class BaseImpl(x: Int) : Base {
    override val message = "BaseImpl: x = $x"
    override fun print() { println(message) }
}

class Derived(b: Base) : Base by b {
    // 此属性不会从 b 的 `print` 实现中访问
    override val message = "Message of Derived"
}

fun main() {
    val base = BaseImpl(10)
    val derived = Derived(base)

    derived.print()
    // BaseImpl: x = 10
    println(derived.message)
    // Message of Derived
}
```
{kotlin-runnable="true"}

要了解如何委托单个属性的访问操作，请参阅[委托属性](delegated-properties.md)。
