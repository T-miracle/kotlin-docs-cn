[//]: # (title: 反射)
<web-summary>了解 Kotlin 内置的反射功能，以及如何借助独立的 kotlin-reflect 库全面检查程序的运行时结构。</web-summary>

_反射_ 是一组语言和库特性，可以在运行时检查程序的结构。例如，你可以读取或更新属性、调用函数，或调用类的构造函数来创建实例。如果在编译时无法确定要使用的声明，反射会很有帮助。

反射通过运行时对象描述编译后的声明。例如，[`KClass`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/) 表示类，[`KType`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-type/) 表示类型，[`KCallable`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-callable/) 的子类型表示属性或函数。你可以检查这些对象，也可以通过它们读取值或调用函数。

## 反射的工作原理 {id=how-reflection-works}

[反射 API](https://kotlinlang.org/api/core/kotlin-reflect/) 使用 `KClass`、`KFunction` 等 Kotlin 类型表示编译后的声明。反射对象表示声明本身。例如，通过 `KProperty` 就能获取属性名和返回类型，无需从某个实例中读取该属性的值。

Kotlin 语言和标准库提供了类字面量、[可调用引用](lambdas.md#callable-reference)等基本功能。要在运行时更深入地检查程序结构，请引入 [`kotlin-reflect`](https://kotlinlang.org/api/core/kotlin-reflect/) 库。

反射 API 分布在以下几个包中：

* [`kotlin.reflect`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/) 属于标准库，包含核心反射类型和函数。
* [`kotlin.reflect.full`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/) 提供用于检查 Kotlin 声明的扩展。
* [`kotlin.reflect.jvm`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.jvm/) 提供 JVM 专属扩展，用于衔接 Kotlin 和 Java 的反射机制。

> 各平台对反射的支持可能有所不同。本文以 Kotlin/JVM 的反射 API 为准。另请参阅 [Kotlin/JS 中的反射](js-reflection.md)。
>
{style="note"}

### 与 Java 反射的互操作性 {id=interoperability-with-java-reflection}

在 JVM 上，`kotlin-reflect` 库通过 [`kotlin.reflect.jvm`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.jvm/) 包中的扩展实现 Kotlin 与 Java 反射对象之间的转换。例如，你可以找到实现 Kotlin 属性 getter 的 Java 方法，以及该属性的幕后字段：

```kotlin
import kotlin.reflect.jvm.*

class User(val name: String)

fun main() {
    println(User::name.javaGetter)
    // public final java.lang.String User.getName()

    println(User::name.javaField)
    // private final java.lang.String User.name
}
```

Kotlin 属性不一定有对应的 Java 字段或 getter。上例中的两个扩展属性在找不到各自对应的 Java 反射对象时都会返回 `null`。

Kotlin 的 `KClass` 与 Java 的 `Class` 对象也可以相互转换。要获取与某个 Java 类对应的 Kotlin 类，请使用 `.kotlin` 扩展属性：

```kotlin
fun getKClass(o: Any): KClass<Any> = value.javaClass.kotlin
```

## 获取运行时类 {id=obtain-a-runtime-class}

大多数反射操作都从获取 [`KClass`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/) 开始。获取方式取决于编译时能否确定目标类：

* 如果编译时已经知道类名，使用 `ClassName::class` 引用该类。
* 使用 `value::class` 获取值在运行时的实际类。它可能比声明的类型更具体。

```kotlin
import kotlin.reflect.KClass

class User(val name: String)

open class Language
class Kotlin : Language()

fun main() {
    // Returns a KClass that represents User.
    val userClass: KClass<User> = User::class
    println(userClass.simpleName)
    // User

    val language: Language = Kotlin()

    // Returns a KClass that represents
    // the concrete class of the value at runtime
    val runtimeClass: KClass<out Language> = language::class
    println(runtimeClass.simpleName)
    // Kotlin
}
```
{kotlin-runnable="true"}

Kotlin 标准库提供了检查类的基本工具。要在运行时进行更深入的检查，请添加 `kotlin-reflect` 依赖并使用该库的 API。

## 添加 JVM 依赖 {id=add-the-jvm-dependency}

在 JVM 平台上，Kotlin 编译器发行包将反射所需的运行时组件单独打包为 `kotlin-reflect.jar`。不使用反射的应用可以排除这个制品，减小运行时类路径中所含文件的总体积。

要在 Gradle 或 Maven 项目中使用反射，请添加对 `kotlin-reflect` 的依赖：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
dependencies {
    implementation(kotlin("reflect"))
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-reflect</artifactId>
        <version>${kotlin.version}</version>
    </dependency>
</dependencies>
```

</tab>
</tabs>

如果不使用 Gradle 或 Maven，请确保项目的类路径包含 `kotlin-reflect.jar`。命令行编译器默认会添加这个库。要将其从类路径中排除，请使用 `-no-reflect` [编译器选项](compiler-reference.md#compiler-options)。

## 检查类型 {id=inspect-types}

`KClass` 和 `KType` 记录的信息不同。`KClass` 表示类，不保留类型实参和可空性。例如，`List<String>` 和 `List<Int>` 都用 `List::class` 表示，`String` 和 `String?` 都用 `String::class` 表示。对于静态已知的类型 `T`，可以调用 [`typeOf<T>()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/type-of.html) 获取包含类型实参和可空性信息的 `KType`。

在下例中，`classifier` 属性指向类型对应的类或类型形参，`arguments` 集合包含该类型的类型实参。因此，代码可以分别检查 `List` 和 `String?`：

```kotlin
import kotlin.reflect.typeOf

fun main() {
    val type = typeOf<List<String?>>()

    println(type.classifier)
    // class kotlin.collections.List
    println(type.arguments.single().type)
    // kotlin.String?
}
```

> 在 JVM 上，即使源码中的类型带有注解，生成的类型对象也不包含这些注解。`kotlin-reflect` 库的后续版本可能会增加对类型注解的支持。
>
{style="note"}

## 检查值 {id=check-values}

如果能在代码中直接写出目标类型，可以使用 [`is`、`as` 和 `as?` 运算符](typecasts.md)。如果目标类保存在 `KClass` 对象中，请使用以下函数：

* [`isInstance()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/is-instance.html) 检查值是否为该类的实例，返回 `true` 或 `false`。
* [`cast()`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/cast.html) 将值转换为目标类型并返回。如果值为 `null` 或类型不兼容，则抛出异常。
* [`safeCast()`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/safe-cast.html) 将值转换为目标类型并返回。如果值为 `null` 或类型不兼容，则返回 `null`。

```kotlin
import kotlin.reflect.cast
import kotlin.reflect.safeCast

fun main() {
    val expectedClass = String::class
    val value: Any = "Kotlin"

    // Checks the value without casting it
    println(expectedClass.isInstance(value))
    // true

    // Return the value as a String
    val text = expectedClass.cast(value)
    println(text.length)
    // 6

    // An incompatible cast throws an exception
    val failedCast = runCatching {
        Int::class.cast(value)
    }
    println(failedCast.isFailure)
    // true

    // A safe cast represents the same mismatch with null
    val number = Int::class.safeCast(value)
    println(number)
    // null
}
```
{kotlin-runnable="true"}

## 检查类 {id=inspect-a-class}

获取 `KClass` 后，可以先检查其成员，了解有哪些声明可用。
使用 [`members`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/members.html) 属性检查类的函数和属性。它返回一个 `KCallable` 对象集合，涵盖该类中所有可访问的声明，包括继承而来的声明。

例如，以下代码列出了数据类中可访问的函数和属性：

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    println(User::class.members.map { it.name }.sorted())
    // [age, component1, component2, copy, equals, hashCode, name, toString]
}
```

`kotlin.reflect.full` 包提供了更具体的属性，方便你按种类、作用域和接收者筛选声明：

| 属性 | 返回内容 |
|-----------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| [`declaredMembers`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/declared-members.html) | 直接在该类中声明的函数和属性，不含继承的声明 |
| [`functions`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/functions.html) | 该类可用的所有函数，包括该类及其超类中的非静态函数，以及该类中声明的静态函数 |
| [`declaredFunctions`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/declared-functions.html) | 该类中声明的所有函数 |
| [`memberFunctions`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/member-functions.html) | 该类及其超类中声明的非静态、非扩展函数 |
| [`declaredMemberFunctions`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/declared-member-functions.html) | 该类中声明的非静态、非扩展函数 |
| [`memberExtensionFunctions`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/member-extension-functions.html) | 该类或其超类中声明的成员扩展函数 |
| [`declaredMemberExtensionFunctions`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/declared-member-extension-functions.html) | 该类中声明的扩展函数 |
| [`staticFunctions`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/static-functions.html) | 该类中声明的静态函数 |
| [`memberProperties`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/member-properties.html) | 该类及其超类中声明的非扩展属性 |
| [`declaredMemberProperties`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/declared-member-properties.html) | 该类中声明的非扩展属性 |
| [`memberExtensionProperties`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/member-extension-properties.html) | 该类或其超类中声明的成员扩展属性 |
| [`declaredMemberExtensionProperties`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/declared-member-extension-properties.html) | 该类中声明的成员扩展属性 |
| [`staticProperties`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/static-properties.html) | 表示 Java 类中声明的静态字段的属性 |

在满足需求的前提下，尽量选择返回范围最小的属性。例如，序列化器可以用 `declaredMemberProperties` 只处理特定类自己声明的属性，而查找可调用 API 的框架可能需要用 `memberFunctions` 一并获取继承的函数。

你还可以通过反射[检查密封类的子类](sealed-classes.md#inspect-sealed-subclasses-with-reflection)。

## 读取属性 {id=read-a-property}

反射可以读取运行时选定的属性。例如，UI 配置指定要显示 `User` 对象的 `name` 属性。应用需要先找到对应的属性声明，再调用其 getter：

```kotlin
import kotlin.reflect.full.memberProperties

data class User(val name: String, val age: Int)

fun readProperty(instance: Any, propertyName: String): Any? {
    // Inspect the runtime class
    val runtimeClass = instance::class

    // Find the property declaration
    val property = runtimeClass.memberProperties
        .firstOrNull { it.name == propertyName }
        ?: error("Unknown property: $propertyName")

    // Call the getter with the object as a receiver
    return property.getter.call(instance)
}

fun main() {
    val user = User("Jane Doe", 22)

    println(readProperty(user, "name"))
    // Jane Doe
    println(readProperty(user, "age"))
    // 22
}
```

本例通过 [`memberProperties`](https://kotlinlang.org/api/core/kotlin-reflect/kotlin.reflect.full/member-properties.html) 获取未绑定的属性对象。这些对象描述类的属性，但没有绑定到具体实例，因此调用 `getter.call()` 时需要传入 `instance` 作为接收者。运行时选定的属性可能返回任意类型的值，所以结果类型为 `Any?`。

> 如果编译时就知道要读取哪个属性，建议直接访问该属性或使用[可调用引用](lambdas.md#callable-reference)，无需使用反射。
>
{style="tip"}

## 调用函数 {id=call-a-function}

动态调用函数的方式与[读取属性](#read-a-property)类似。如果能按声明顺序提供所有实参，可以使用 [`call()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-callable/call.html)。调用未绑定的成员函数时，先传入对象实例，再依次传入普通实参：

```kotlin
import kotlin.reflect.full.memberFunctions

class Formatter {
    fun format(text: String, uppercase: Boolean): String =
        if (uppercase) text.uppercase() else text
}

fun main() {
    val formatter = Formatter()

    // Find the function by its name at runtime
    val function = Formatter::class.memberFunctions
        .single { it.name == "format" }

    // Supply the receiver first, then the declared arguments in order
    val result = function.call(formatter, "Kotlin", true)

    println(result)
    // KOTLIN
}
```

本例传入三个值，依次为 `Formatter` 接收者、`text` 和 `uppercase`。返回类型同样是 `Any?`。如果接收者或实参不兼容，调用会在运行时报错。

也可以使用 [`callBy()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-callable/call-by.html) 函数将值与 `KParameter` 对象关联起来，这样就无需按位置传参：

```kotlin
import kotlin.reflect.full.instanceParameter
import kotlin.reflect.full.memberFunctions
import kotlin.reflect.full.valueParameters

class Greeter {
    fun greet(name: String, punctuation: String = "!") =
        "Hello, $name$punctuation"
}

fun main() {
    val greeter = Greeter()
    val function = Greeter::class.memberFunctions
        .single { it.name == "greet" }

    // valueParameters contains parameters declared in greet()
    // but not the Greeter receiver
    val nameParameter = function.valueParameters
        .single { it.name == "name" }

    val result = function.callBy(
        mapOf(
            // Member functions need an instance receiver
            function.instanceParameter!! to greeter,
            nameParameter to "Kotlin"
        )
    )

    println(result)
    // Hello, Kotlin!
}
```

本例中，`instanceParameter` 标识成员函数的接收者，`valueParameters` 只包含函数签名中声明的值参数。

> 如果已有完整且顺序正确的实参列表，请使用 `call()`。
>
> 如果要将实参与形参对象匹配，或让可选参数使用默认值，请使用 `callBy()`。
>
{style="tip"}
