[//]: # (title: 初级：基本类型)

<no-index/>


在 Kotlin 中，每个变量和数据结构都有类型。
类型告诉编译器可以对变量或数据结构执行哪些操作，例如可以调用哪些函数、访问哪些属性。

在上一章中，我们给变量 `customers` 赋了一个整数值。Kotlin 据此推断出它的类型是 [`Int`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-int/)。这种自动确定类型的机制称为**类型推断**。由于 `Int` 是数值类型，编译器知道你可以对 `customers` 进行算术运算：

```kotlin
fun main() {
//sampleStart
    var customers = 10

    // 一些顾客离开队列
    customers = 8

    customers = customers + 3 // 加法示例：11
    customers += 7            // 加法示例：18
    customers -= 3            // 减法示例：15
    customers *= 2            // 乘法示例：30
    customers /= 3            // 除法示例：10

    println(customers) // 输出 10
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-basic-types-arithmetic"}

> `+=`、`-=`、`*=`、`/=` 和 `%=` 是复合赋值运算符。详情请参阅[复合赋值](operator-overloading.md#augmented-assignments)。
>
{style="tip"}

下表列出了 Kotlin 中常用的基本类型：

| **类别**  | **基本类型**                        | **示例代码**                                                     |
|-----------------------------------------------------------|------------------------------------|-------------------------------------------------------------------|
| [整数](numbers.md#整数类型) | `Byte`、`Short`、`Int`、`Long` | `val year: Int = 2020`<br/> `val amount: Long = 350_000_000` |
| [无符号整数](unsigned-integer-types.md) | `UByte`、`UShort`、`UInt`、`ULong` | `val score: UInt = 100u` |
| [浮点数](numbers.md#floating-point-types) | `Float`、`Double` | `val currentTemp: Float = 24.5f`<br/> `val price: Double = 19.99` |
| [布尔值](booleans.md) | `Boolean` | `val isEnabled: Boolean = true` |
| [字符](characters.md) | `Char` | `val separator: Char = ','` |
| [字符串](strings.md) | `String` | `val message: String = "Hello, world!"` |

有关基本类型及其属性的更多信息，请参阅[类型概览](types-overview.md)。

可以先声明变量，稍后再初始化。只要在第一次读取变量之前完成初始化即可。

如果声明变量时不提供初始值，就需要用 `:` 指定类型。例如：

```kotlin
fun main() {
//sampleStart
    // 未初始化的变量声明
    val d: Int
    // 变量初始化
    d = 3

    // 显式指定类型并初始化的变量
    val e: String = "hello"

    // 变量已经初始化，因此可以读取
    println(d) // 输出 3
    println(e) // 输出 hello
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-basic-types-initialization"}

如果在初始化之前读取变量，编译器就会报错：

```kotlin
fun main() {
//sampleStart
    // 未初始化的变量声明
    val d: Int
    
    // 触发错误
    println(d)
    // 报错：Variable 'd' must be initialized
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-basic-types-no-initialization" validate="false"}

现在你已经学会了如何声明基本类型的变量，接下来学习[集合](kotlin-tour-collections.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true">
<def title="显式声明变量类型" id="basic-types-exercise-1">

为每个变量显式指定正确的类型：

```kotlin
fun main() {
    val a: Int = 1000 
    val b = "log message"
    val c = 3.14
    val d = 100_000_000_000_000
    val e = false
    val f = '\n'
}
```
{validate="false" kotlin-runnable="true" id="kotlin-tour-basic-types-exercise"}

```kotlin
fun main() {
    val a: Int = 1000
    val b: String = "log message"
    val c: Double = 3.14
    val d: Long = 100_000_000_000_000
    val e: Boolean = false
    val f: Char = '\n'
}
```
{collapsible="true" collapsed-title="参考答案" id="kotlin-tour-basic-types-solution"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-hello-world.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-collections.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
