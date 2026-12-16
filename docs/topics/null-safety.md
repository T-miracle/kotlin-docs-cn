[//]: # (title: 空安全)

Kotlin 的空安全机制能显著降低空引用带来的风险。引入空引用曾被称为[价值十亿美元的错误](https://en.wikipedia.org/wiki/Null_pointer#History)。

在包括 Java 在内的许多编程语言中，访问空引用的成员都会引发异常。在 Java 中，这种异常称为空指针异常（`NullPointerException`，简称 _NPE_）。

Kotlin 将可空性纳入类型系统。你可以显式声明哪些变量或属性允许取值为 `null`。对于非空变量，编译器会阻止你将 `null` 赋给它们。

这样，许多与空值有关的问题在编译时就能被发现。明确标出哪些值可能为 `null`，也让代码更健壮、更易读、更易维护。

在 Kotlin 中，以下情况可能导致 NPE：

* 显式抛出异常，即执行 [`throw NullPointerException()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-null-pointer-exception/)。
* 对空值使用[非空断言运算符 `!!`](#not-null-assertion-operator)。
* 初始化期间的数据不一致，例如：
  * 构造函数将尚未完成初始化的对象通过 `this` 暴露给其他代码（即[泄漏 `this`](https://youtrack.jetbrains.com/issue/KTIJ-9751)）。
  * 超类构造函数调用了可重写的成员，而派生类中重写的实现访问了尚未初始化的状态（参阅[派生类的初始化顺序](inheritance.md#derived-class-initialization-order)）。
* 与 Java 互操作时出现问题，例如：
  * 访问[平台类型](java-interop.md#null-safety-and-platform-types)的引用所指向的对象的成员，而该引用实际为 `null`。
  * 泛型的可空性不匹配。例如，Java 代码向 Kotlin 的 `MutableList<String>` 添加了 `null`。如果列表允许包含空值，应使用 `MutableList<String?>`。
  * 由外部 Java 代码引起的其他问题。

> 另一个与空安全相关的异常是 [`UninitializedPropertyAccessException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-uninitialized-property-access-exception/)。如果在初始化之前读取非空属性，Kotlin 可能会抛出这个异常。这种情况通常发生在使用 [`lateinit` 属性](properties.md#late-initialized-properties-and-variables)时。
>
{style="tip"}

## 可空类型和非空类型 {id=nullable-types-and-non-nullable-types}

Kotlin 的类型系统区分可空类型和非空类型。前者允许值为 `null`，后者则不允许。例如，不能将 `null` 赋给 `String` 类型的变量：

```kotlin
fun main() {
//sampleStart
    // 给变量赋值一个非空字符串
    var a: String = "abc"
    // 尝试将 null 重新赋值给非空变量
    a = null
    print(a)
    // null 不能作为非空类型 String 的值
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}

由于编译器能保证 `a` 的值是非空的 `String`，你可以直接访问它的属性或调用它的方法，不必担心因 `a` 为空而触发 NPE：

```kotlin
fun main() {
//sampleStart
    // 给变量赋值一个非空字符串
    val a: String = "abc"
    // 返回非空变量的长度
    val l = a.length
    print(l)
    // 3
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}

要允许变量的值为 `null`，请在类型名后加上 `?`。例如，`String?` 表示可空的字符串类型，既可以保存 `String` 值，也可以保存 `null`：

```kotlin
fun main() {
//sampleStart
    // 给变量赋值一个可空字符串
    var b: String? = "abc"
    // 成功将 null 重新赋值给可空变量
    b = null
    print(b)
    // null
//sampleEnd
}
```
{kotlin-runnable="true"}

由于 `b` 的值可能为 `null`，直接访问它的 `length` 属性可能导致 NPE。编译器会阻止这种访问并报错：

```kotlin
fun main() {
//sampleStart
    // 给变量赋值一个可空字符串
    var b: String? = "abc"
    // 将 null 重新赋值给可空变量
    b = null
    // 尝试直接返回可空变量的长度
    val l = b.length
    print(l)
    // 只能对可空接收者类型 String? 使用安全调用 (?.) 或非空断言 (!!.) 
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" validate="false"}

在上例中，编译器要求你在访问属性时考虑接收者可能为 `null` 的情况。处理可空类型的方法包括：

* [使用 `if` 条件检查 `null`](#check-for-null-with-the-if-conditional)
* [安全调用运算符 `?.`](#safe-call-operator)
* [Elvis 运算符 `?:`](#elvis-operator)
* [非空断言运算符 `!!`](#not-null-assertion-operator)
* [可空接收者](#nullable-receiver)
* [`let` 函数](#let-function)
* [安全类型转换 `as?`](#safe-casts)
* [元素可空的集合](#collections-of-a-nullable-type)

下面分别介绍这些处理空值的方法。

## 使用 `if` 条件检查 `null` {id=check-for-null-with-the-if-conditional}

一种避免空指针异常的方法是使用 `if` 表达式显式检查值是否为 `null`。

例如，检查 `b` 是否为 `null`，然后再访问 `b.length`：

```kotlin
fun main() {
//sampleStart
    // 给可空变量赋值 null
    val b: String? = null
    // 先检查是否为 null，然后再访问长度
    val l = if (b != null) b.length else -1
    print(l)
    // -1
//sampleEnd
}
```
{kotlin-runnable="true"}

编译器会跟踪 `b != null` 这一检查的结果。在条件成立的分支中，编译器会通过[智能转换](typecasts.md#smart-casts)将 `b` 的类型从 `String?` 转换为 `String`，因此可以直接访问 `length` 属性。

你也可以使用更复杂的条件：

```kotlin
fun main() {
//sampleStart
    // 给可空字符串赋值
    val b: String? = "Kotlin"

    // 先检查是否为 null，然后再访问长度
    if (b != null && b.length > 0) {
        print("String of length ${b.length}")
        // String of length 6
    } else {
        // Provides alternative if the condition is not met
        print("Empty string")
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

只有当编译器能保证 `b` 的值从检查到使用期间保持不变时，上述写法才有效。详见[智能转换的前提条件](typecasts.md#smart-cast-prerequisites)。

## 安全调用运算符 {id=safe-call-operator}

安全调用运算符 `?.` 提供了更简洁的空值处理方式。如果接收者为 `null`，安全调用会直接返回 `null`，避免抛出 NPE：

```kotlin
fun main() {
//sampleStart
    // 给可空字符串赋值
    val a: String? = "Kotlin"
    // 给可空变量赋值 null
    val b: String? = null
    
    // 检查 null 性并返回长度或 null
    println(a?.length)
    // 6
    println(b?.length)
    // null
//sampleEnd
}
```
{kotlin-runnable="true"}

如果 `b` 不为 `null`，表达式 `b?.length` 就返回 `b.length`，否则返回 `null`。因此，这个表达式的类型是 `Int?`。

对于 [`var` 和 `val` 声明的变量](basic-syntax.md#variables)，都可以使用 `?.` 运算符：

* 可空的 `var` 变量可以初始化为 `null`（如 `var nullableValue: String? = null`），也可以初始化为非空值（如 `var nullableValue: String? = "Kotlin"`）。之后随时可以重新赋值，包括赋值为 `null`。
* 可空的 `val` 变量同样可以初始化为 `null`（如 `val nullableValue: String? = null`）或非空值（如 `val nullableValue: String? = "Kotlin"`），但初始化后不能重新赋值。

安全调用尤其适合链式调用。例如，员工 Bob 可能还没有分配到任何部门，而他所在的部门也可能还没有负责人。要获取 Bob 所在部门负责人的姓名，可以这样写：

```kotlin
bob?.department?.head?.name
```

只要链中有一个属性的值为 `null`，整个表达式就返回 `null`。

你还可以将安全调用放在赋值语句的左侧：

```kotlin
person?.department?.head = managersPool.getManager()
```

如果安全调用链中任一接收者为 `null`，就会跳过赋值，连右侧的表达式也不会求值。例如，只要 `person` 或 `person.department` 为 `null`，就不会调用右侧的函数。用 `if` 表达式可以写出等价的代码：

```kotlin
if (person != null && person.department != null) {
    person.department.head = managersPool.getManager()
}
```

## Elvis 运算符 {id=elvis-operator}

在处理可空类型时，你可以检查是否为 `null` 并提供一个替代值。
例如，如果 `b` 不为 `null`，则访问 `b.length`。否则，返回一个替代值：

```kotlin
fun main() {
//sampleStart
    // 给可空变量赋值 null  
    val b: String? = null
    // 检查是否为 null。如果不为 null，返回长度；如果为 null，返回 0
    val l: Int = if (b != null) b.length else 0
    println(l)
    // 0
//sampleEnd
}
```
{kotlin-runnable="true"}

使用 Elvis 运算符 `?:` 可以省去完整的 `if` 表达式，让代码更简洁：

```kotlin
fun main() {
//sampleStart
    // 给可空变量赋值 null  
    val b: String? = null
    // 检查是否为 null。如果不为 null，返回长度；如果为 null，返回一个非 null 值
    val l = b?.length ?: 0
    println(l)
    // 0
//sampleEnd
}
```
{kotlin-runnable="true"}

如果 Elvis 运算符左侧表达式的值不为 `null`，就返回该值。只有当左侧的值为 `null` 时，才会对右侧表达式求值并返回其结果。

在 Kotlin 中，`throw` 和 `return` 也是表达式，因此可以放在 Elvis 运算符右侧。这种写法特别适合检查函数参数：

```kotlin
fun foo(node: Node): String? {
    // 检查 getParent()。如果不为 null，赋值给 parent；如果为 null，返回 null
    val parent = node.getParent() ?: return null
    // 检查 getName()。如果不为 null，赋值给 name；如果为 null，抛出异常
    val name = node.getName() ?: throw IllegalArgumentException("name expected")
    // ...
}
```

## 非空断言运算符 {id=not-null-assertion-operator}

非空断言运算符 `!!` 用于断言某个值不为 `null`。

如果该值确实不为 `null`，`!!` 就以对应的非空类型返回原值。如果该值为 `null`，`!!` 就会抛出空指针异常（NPE）。

例如，当 `b` 不为 `null` 时，`b!!` 的类型为 `String`，因此可以直接访问 `length` 属性：

```kotlin
fun main() {
//sampleStart
    // 将一个可空字符串赋值给变量
    val b: String? = "Kotlin"
    // 将 b 视为非空并访问其长度
    val l = b!!.length
    println(l)
    // 6
//sampleEnd
}
```
{kotlin-runnable="true"}

当 `b` 为 `null` 时，计算 `b!!` 就会抛出 NPE：

```kotlin
fun main() {
//sampleStart
    // 将 null 赋值给一个可空变量  
    val b: String? = null
    // 将 b 视为非空并尝试访问其长度
    val l = b!!.length
    println(l) 
    // 异常：线程 "main" 中的 java.lang.NullPointerException
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" validate="false"}

有时你可以确定某个值绝不会为 `null`，但编译器受限于类型检查规则，无法得出相同的结论。这时可以使用 `!!` 运算符显式告诉编译器该值非空。

## 可空接收者 {id=nullable-receiver}

可以为[可空接收者类型](extensions.md#nullable-receivers)定义扩展函数，这样就能在值可能为 `null` 的变量上调用这些函数。

你可以在扩展函数内部统一处理空值，无需每次调用前都检查接收者是否为 `null`。

例如，[`.toString()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/to-string.html) 扩展函数可以在可空接收者上调用。
当它在 `null` 值上被调用时，会安全地返回字符串 `"null"`，而不会抛出异常：

```kotlin
//sampleStart
fun main() {
    // 将 null 赋值给存储在 person 变量中的可空 Person 对象
    val person: Person? = null

    // 对可空的 person 变量应用 .toString 并打印字符串
    println(person.toString())
    // null
}

// 定义一个简单的 Person 类
data class Person(val name: String)
//sampleEnd
```
{kotlin-runnable="true"}

在上面的例子中，即使 `person` 为 `null`，`.toString()` 函数仍然安全地返回了字符串 `"null"`。这对于调试和日志记录非常有帮助。

如果希望接收者为空时得到的是 `null` 而非字符串 `"null"`，可以使用[安全调用运算符 `?.`](#safe-call-operator)。这样，只有当接收者不为 `null` 时才会调用 `.toString()`，否则表达式直接返回 `null`：

```kotlin
//sampleStart
fun main() {
    // 将一个可空的 Person 对象赋值给变量
    val person1: Person? = null
    val person2: Person? = Person("Alice")

    // 如果 person 为 null，则打印 "null"；否则打印 person.toString() 的结果
    println(person1?.toString())
    // null
    println(person2?.toString())
    // Person(name=Alice)
}

// 定义一个 Person 类
data class Person(val name: String)
//sampleEnd
```
{kotlin-runnable="true"}

因此，即使接收者可能为 `null`，也可以使用 `?.` 安全地访问它的属性或调用它的方法。

## `let` 函数 {id=let-function}

要让一段代码仅在值非空时执行，可以将安全调用运算符 `?.` 与 [`let` 函数](scope-functions.md#let)结合使用。

这样就可以先对表达式求值，再仅当结果非空时执行代码块，无需手动检查结果是否为 `null`：

```kotlin
fun main() {
//sampleStart
    // 声明一个包含可空字符串的列表
    val listWithNulls: List<String?> = listOf("Kotlin", null)

    // 遍历列表中的每个项
    for (item in listWithNulls) {
        // 检查项是否为 null，只有在非 null 时才打印值
        item?.let { println(it) }
        // Kotlin 
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

## 安全类型转换 {id=safe-casts}

Kotlin 中常规的[类型转换](typecasts.md#unsafe-cast-operator)运算符是 `as`。如果值与目标类型不匹配，转换可能抛出异常。

要安全地转换类型，可以使用 `as?` 运算符。如果值与目标类型不匹配，它就返回 `null`：

```kotlin
fun main() {
//sampleStart
    // 声明一个 Any 类型的变量，可以持有任何类型的值
    val a: Any = "Hello, Kotlin!"

    // 使用 'as?' 操作符安全转换为 Int
    val aInt: Int? = a as? Int
    // 使用 'as?' 操作符安全转换为 String
    val aString: String? = a as? String

    println(aInt)
    // null
    println(aString)
    // "Hello, Kotlin!"
//sampleEnd
}
```
{kotlin-runnable="true"}

上例中，`a` 的值不是 `Int`，所以第一次转换失败，输出 `null`。由于该值是 `String`，第二次转换成功，输出 `Hello, Kotlin!`。

## 元素可空的集合 {id=collections-of-a-nullable-type}

要从元素可空的集合中筛选出所有非空元素，请使用 `filterNotNull()` 函数：

```kotlin
fun main() {
//sampleStart
    // 声明一个包含一些 null 和非 null 整数值的列表
    val nullableList: List<Int?> = listOf(1, 2, null, 4)

    // 过滤掉 null 值，得到一个只包含非 null 整数的列表
    val intList: List<Int> = nullableList.filterNotNull()
  
    println(intList)
    // [1, 2, 4]
//sampleEnd
}
```
{kotlin-runnable="true"}

## 下一步 {id=whats-next}

* 学习如何在 [Java 和 Kotlin 中处理可空性](java-to-kotlin-nullability-guide.md)。
* 了解泛型中的[绝对非空类型](generics.md#definitely-non-nullable-types)。
