[//]: # (title: 内联值类)

将一个值包装在类中，可以更准确地表达它在特定领域中的含义。不过，使用普通包装类可能需要在堆上额外分配对象，带来运行时开销。如果包装的是原始类型，性能差异可能更加明显，因为运行时通常会专门优化原始类型，普通包装类却无法直接享受这些优化。

为此，Kotlin 提供了一种特殊的类，称为**内联值类**，简称**内联类**。内联类是[基于值的类](https://github.com/Kotlin/KEEP/blob/master/notes/value-classes.md)的一个子集。它们只表示值，没有独立的对象标识。

要声明内联类，请在 `class` 前加上 `value` 修饰符。

```kotlin
value class Password(private val s: String)
```

在面向 JVM 的代码中，除了 `value` 修饰符，还需要为类添加 `@JvmInline` 注解。

```kotlin
// 适用于 JVM 后端
@JvmInline
value class Password(private val s: String)
```

内联类的主构造函数必须声明一个属性。在运行时，编译器可以直接用这个属性的值表示内联类实例。具体规则见下文的[运行时表示](#表示)。

```kotlin
// 实际上不会实例化 'Password' 类
// 在运行时 'securePassword' 只包含 'String'
val securePassword = Password("不要在生产环境中尝试这个")
```

这正是“内联”一词的由来。类所包装的数据可以直接出现在使用该类的位置，类似于[内联函数](inline-functions.md)的函数体可以直接展开到调用处。



## 成员

与普通类一样，内联类也可以声明属性和函数，包含 `init` 块和[次构造函数](classes.md#secondary-constructors)。

```kotlin
@JvmInline
value class Person(private val fullName: String) {
    init {
        require(fullName.isNotEmpty()) {
            "全名不能为空"
        }
    }

    constructor(firstName: String, lastName: String) : this("$firstName $lastName") {
        require(lastName.isNotBlank()) {
            "姓氏不能为空"
        }
    }

    val length: Int
        get() = fullName.length

    fun greet() {
        println("你好，$fullName")
    }
}

fun main() {
    val name1 = Person("Kotlin", "Mascot")
    val name2 = Person("Kodee")
    name1.greet() // `greet()` 函数被调用为静态方法
    println(name2.length) // 属性 getter 被调用为静态方法
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.9"}

除了主构造函数中包装的值，内联类不能再存储其他实例状态。额外声明的属性不能有[幕后字段](properties.md#backing-fields)，只能通过访问器计算值，因此不支持 `lateinit` 属性和委托属性。

## 继承

内联类可以实现接口。

```kotlin
interface Printable {
    fun prettyPrint(): String
}

@JvmInline
value class Name(val s: String) : Printable {
    override fun prettyPrint(): String = "Let's $s!"
}

fun main() {
    val name = Name("Kotlin")
    println(name.prettyPrint()) // 仍然作为静态方法调用
}
```

内联类不能继承其他类，而且始终是 `final` 的，因此其他类也不能继承它。

## 运行时表示 {id=表示}

Kotlin 编译器会为每个内联类生成一个包装类。运行时，内联类实例既可以用包装对象表示，也可以直接用底层类型的值表示。这类似于 JVM 上的 `Int` 可以[表示为](numbers.md#boxing-and-caching-numbers-on-the-jvm)原始类型 `int` 或包装类型 `Integer`。

为了提高效率，编译器会尽量直接使用底层类型的值。有时仍需要创建包装对象。通常，将内联类实例当作其他类型使用时就会发生装箱。

```kotlin
interface I

@JvmInline
value class Foo(val i: Int) : I

fun asInline(f: Foo) {}
fun <T> asGeneric(x: T) {}
fun asInterface(i: I) {}
fun asNullable(i: Foo?) {}

fun <T> id(x: T): T = x

fun main() {
    val f = Foo(42) 
    
    asInline(f)    // 未装箱：作为 Foo 本身使用
    asGeneric(f)   // 装箱：作为泛型类型 T 使用
    asInterface(f) // 装箱：作为类型 I 使用
    asNullable(f)  // 装箱：作为 Foo? 使用，与 Foo 不同
    
    // 在下面的示例中，'f' 首先在传递给 'id' 时装箱，然后在从 'id' 返回时取消装箱
    // 最终，'c' 包含未装箱的表示（只是 '42'），与 'f' 一致
    val c = id(f)  
}
```

同一个内联类的值有时直接用底层值表示，有时用包装对象表示，因此[引用相等](equality.md#referential-equality)比较对它没有明确的意义。Kotlin 禁止对内联类的值使用这种比较。

内联类还可以将类型参数用作底层类型。此时，编译器会将其映射到类型参数的上界。没有显式上界时，默认上界为 `Any?`。

```kotlin
@JvmInline
value class UserId<T>(val value: T)

fun compute(s: UserId<String>) {} // 编译器生成 fun compute-<hashcode>(s: Any?)
```

### 名称修饰 {id=重命名}

编译器直接用底层类型表示内联类时，可能产生意外的平台签名冲突。例如，下面两个重载在 Kotlin 源码中参数类型不同，但如果直接映射到 JVM，参数类型就都是 `int`。

```kotlin
@JvmInline
value class UInt(val x: Int)

// 在 JVM 上表示为 'public final void compute(int x)'
fun compute(x: Int) { }

// 在 JVM 上也表示为 'public final void compute(int x)'！
fun compute(x: UInt) { }
```

为了避免冲突，编译器会在使用内联类的函数名后附加一个稳定的哈希值，这称为**名称修饰**（name mangling）。例如，`fun compute(x: UInt)` 在 JVM 上会表示为 `public final void compute-<hashcode>(int x)`，从而与另一个重载区分开来。

### 从 Java 代码调用

要从 Java 调用接受内联类参数的函数，可以在函数声明前加上 `@JvmName` 注解，显式指定一个 Java 可调用的名称，关闭该函数的自动名称修饰。

```kotlin
@JvmInline
value class UInt(val x: Int)

fun compute(x: Int) { }

@JvmName("computeUInt")
fun compute(x: UInt) { }
```

默认情况下，Kotlin 会尽可能将内联类编译为**未装箱表示**，这使得从 Java 访问这些类型比较困难。要了解如何生成可从 Java 访问的**装箱表示**，请参阅[从 Java 调用 Kotlin](java-to-kotlin-interop.md#inline-value-classes)。

## 内联类与类型别名 {id=vs}

内联类与[类型别名](type-aliases.md)看起来很相似。两者都能为某种数据提供一个新名称，而且运行时都可以用底层类型表示。

关键区别在于赋值兼容性。类型别名与它所指代的类型可以互相赋值，指代同一类型的不同别名之间也可以互相赋值。内联类与其底层类型则不能直接互相赋值。

这是因为内联类定义了一个新类型，而类型别名只为已有类型提供另一个名称。

```kotlin
typealias NameTypeAlias = String

@JvmInline
value class NameInlineClass(val s: String)

fun acceptString(s: String) {}
fun acceptNameTypeAlias(n: NameTypeAlias) {}
fun acceptNameInlineClass(p: NameInlineClass) {}

fun main() {
    val nameAlias: NameTypeAlias = ""
    val nameInlineClass: NameInlineClass = NameInlineClass("")
    val string: String = ""

    acceptString(nameAlias) // OK：传递别名而不是基础类型
    acceptString(nameInlineClass) // 不OK：不能传递内联类而不是基础类型

    // 反之亦然：
    acceptNameTypeAlias(string) // OK：传递基础类型而不是别名
    acceptNameInlineClass(string) // 不OK：不能传递基础类型而不是内联类
}
```

## 内联类和委托

如果内联类包装的值实现了某个接口，就可以将该接口的实现委托给这个值。

```kotlin
interface MyInterface {
    fun bar()
    fun foo() = "foo"
}

@JvmInline
value class MyInterfaceWrapper(val myInterface: MyInterface) : MyInterface by myInterface

fun main() {
    val my = MyInterfaceWrapper(object : MyInterface {
        override fun bar() {
            // 体
        }
    })
    println(my.foo()) // 输出 "foo"
}
```
