[//]: # (title: Kotlin 1.3 新特性)

<web-summary>阅读 Kotlin 1.3 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_发布日期：2018 年 10 月 29 日_

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 协程正式发布 {id=coroutines-release}

经过长期而广泛的实际检验，协程正式发布了！从 Kotlin 1.3 开始，协程的语言支持和 API 都已[完全稳定](components-stability.md)。请查看新版[协程概述](coroutines-overview.md)。

Kotlin 1.3 支持对挂起函数使用可调用引用，并在反射 API 中增加了协程支持。

## Kotlin/Native

Kotlin 1.3 继续改进 Native 目标平台。详情请参阅 [Kotlin/Native 概述](native-overview.md)。

## 多平台项目 {id=multiplatform-projects}

在 1.3 版中，我们重新设计了多平台项目模型，使其表达能力更强、配置更灵活，也更方便共享公共代码。此外，现在还支持将 Kotlin/Native 作为目标平台！

与旧模型相比，主要区别如下：

  * 在旧模型中，公共代码和平台专用代码必须放在不同的模块中，并通过 `expectedBy` 依赖项关联。现在，两者放在同一模块的不同源代码根目录中，简化了项目配置。
  * 为各个受支持的平台提供了大量[预设平台配置](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#targets)。
  * [依赖项配置](https://kotlinlang.org/docs/multiplatform/multiplatform-add-dependencies.html)已更改，现在要为每个源代码根目录分别指定依赖项。
  * 可以在任意一组目标平台之间共享源码集。例如，在面向 JS、Android 和 iOS 的模块中，可以有一个仅由 Android 和 iOS 共享的源码集。
  * 现在支持[发布多平台库](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-lib-setup.html)。

更多信息请参阅[多平台编程文档](https://kotlinlang.org/docs/multiplatform/get-started.html)。

## 契约 {id=contracts}

Kotlin 编译器会执行大量静态分析，以发出警告并减少样板代码。其中一项重要特性是智能转换，即根据已执行的类型检查自动转换类型：

```kotlin
fun foo(s: String?) {
    if (s != null) s.length // Compiler automatically casts 's' to 'String'
}
```

但一旦将这些检查提取到单独的函数中，智能转换就会失效：

```kotlin
fun String?.isNotNull(): Boolean = this != null

fun foo(s: String?) {
    if (s.isNotNull()) s.length // No smartcast :(
}
```

为改善这类场景下的行为，Kotlin 1.3 引入了名为*契约*的实验性机制。

*契约*允许函数以编译器能理解的方式显式描述自己的行为。目前支持两大类用法：

* 声明函数调用结果与传入的实参值之间的关系，改进智能转换分析：

```kotlin
fun require(condition: Boolean) {
    // This is a syntax form which tells the compiler:
    // "if this function returns successfully, then the passed 'condition' is true"
    contract { returns() implies condition }
    if (!condition) throw IllegalArgumentException(...)
}

fun foo(s: String?) {
    require(s is String)
    // s is smartcast to 'String' here, because otherwise
    // 'require' would have thrown an exception
}
```

* 在使用高阶函数时改进变量初始化分析：

```kotlin
fun synchronize(lock: Any?, block: () -> Unit) {
    // It tells the compiler:
    // "This function will invoke 'block' here and now, and exactly one time"
    contract { callsInPlace(block, EXACTLY_ONCE) }
}

fun foo() {
    val x: Int
    synchronize(lock) {
        x = 42 // Compiler knows that lambda passed to 'synchronize' is called
               // exactly once, so no reassignment is reported
    }
    println(x) // Compiler knows that lambda will be definitely called, performing
               // initialization, so 'x' is considered to be initialized here
}
```

### 标准库中的契约 {id=contracts-in-stdlib}

标准库（`stdlib`）已经使用契约来改进上述分析。契约的这一部分已**稳定**，无需额外选择加入即可直接受益：

```kotlin
//sampleStart
fun bar(x: String?) {
    if (!x.isNullOrEmpty()) {
        println("length of '$x' is ${x.length}") // Yay, smartcast to not-null!
    }
}
//sampleEnd
fun main() {
    bar(null)
    bar("42")
}
```
{kotlin-runnable="true"}

### 自定义契约 {id=custom-contracts}

也可以为自己的函数声明契约，但此特性仍处于**实验阶段**。当前语法还只是早期原型，今后很可能会变化。此外，Kotlin 编译器目前不会验证契约，因此开发者有责任确保契约正确且可靠。

调用标准库的 `contract` 函数即可在其提供的 DSL 作用域中声明自定义契约：

```kotlin
fun String?.isNullOrEmpty(): Boolean {
    contract {
        returns(false) implies (this@isNullOrEmpty != null)
    }
    return this == null || isEmpty()
}
```

有关语法细节和兼容性说明，请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/kotlin-contracts.md)。

## 将 when 的主体表达式保存到变量中 {id=capturing-when-subject-in-a-variable}

在 Kotlin 1.3 中，可以将 `when` 的主体表达式的值保存到变量中：

```kotlin
fun Request.getBody() =
        when (val response = executeRequest()) {
            is Success -> response.body
            is HttpError -> throw HttpException(response.status)
        }
```

以前也可以在 `when` 之前提取这个变量，但在 `when` 中声明的 `val` 的作用域仅限于 `when` 的主体，从而避免了命名空间污染。[查看 `when` 的完整文档](control-flow.md#when-expressions-and-statements)。

## 在接口的伴生对象中使用 @JvmStatic 和 @JvmField {id=jvmstatic-and-jvmfield-in-companions-of-interfaces}

从 Kotlin 1.3 开始，可以用 `@JvmStatic` 和 `@JvmField` 注解标记接口的伴生对象（`companion object`）中的成员。在生成的类文件中，这些成员会被提升到相应接口中，并标记为 `static`。

例如，以下 Kotlin 代码：

```kotlin
interface Foo {
    companion object {
        @JvmField
        val answer: Int = 42

        @JvmStatic
        fun sayHello() {
            println("Hello, world!")
        }
    }
}
```

等价于以下 Java 代码：

```java
interface Foo {
    public static int answer = 42;
    public static void sayHello() {
        // ...
    }
}
```

## 注解类中的嵌套声明 {id=nested-declarations-in-annotation-classes}

在 Kotlin 1.3 中，注解类可以包含嵌套类、接口、对象和伴生对象：

```kotlin
annotation class Foo {
    enum class Direction { UP, DOWN, LEFT, RIGHT }
    
    annotation class Bar

    companion object {
        fun foo(): Int = 42
        val bar: Int = 42
    }
}
```

## 无参 main 函数 {id=parameterless-main}

按照惯例，Kotlin 程序的入口点是签名类似于 `main(args: Array<String>)` 的函数，其中 `args` 表示传给程序的命令行实参。不过，许多应用不支持命令行实参，因此这个形参经常用不到。

Kotlin 1.3 引入了更简洁的无参 `main` 函数。现在 Kotlin 版的“Hello, World”少写了 19 个字符！

```kotlin
fun main() {
    println("Hello, world!")
}
```
{kotlin-runnable="true"}

## 支持更多形参的函数 {id=functions-with-big-arity}

在 Kotlin 中，函数类型由接受不同数量形参的泛型类表示，例如 `Function0<R>`、`Function1<P0, R>`、`Function2<P0, P1, R>` 等。这种方式的局限在于这些类的数量有限，最多只到 `Function22`。

Kotlin 1.3 放宽了这一限制，支持包含更多形参的函数：

```kotlin
fun trueEnterpriseComesToKotlin(block: (Any, Any, ... /* 42 more */, Any) -> Any) {
    block(Any(), Any(), ..., Any())
}
```

## 渐进模式 {id=progressive-mode}

Kotlin 非常重视代码的稳定性和向后兼容性。根据 Kotlin 的兼容性政策，破坏性变更（例如导致原本能正常编译的代码无法编译的更改）只能在主要版本（如 **1.2**、**1.3**）中引入。

我们认为，许多用户希望尽早获得关键的编译器错误修复，让代码更安全、更准确。因此，Kotlin 1.3 引入了编译器的*渐进模式*。向编译器传入 `-progressive` 参数即可启用该模式。

在渐进模式下，对语言语义的部分修复可以立即生效。这些修复都有两个重要特点：

* 保持源码与旧版编译器的向后兼容性。也就是说，在渐进模式下能编译通过的代码，在非渐进模式下也能正常编译。
* 只会让代码在某些方面*更安全*，例如禁止不可靠的智能转换，或使生成的代码行为更稳定、更易预测。

启用渐进模式可能需要改写部分代码，但改动量应该不大。渐进模式中的所有修复都经过精心挑选和审查，并有工具辅助迁移。对于积极维护且会快速升级到最新语言版本的代码库，渐进模式是个不错的选择。

## 内联类 {id=inline-classes}

> 内联类处于 [Alpha 阶段](components-stability.md)。将来可能会出现不兼容的更改，需要手动迁移。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。详情请参阅[参考文档](inline-classes.md)。
>
{style="warning"}

Kotlin 1.3 引入了一种新的声明形式 `inline class`。可以将内联类视为带有一些限制的普通类，其中一项限制是内联类必须恰好有一个属性：

```kotlin
inline class Name(val s: String)
```

Kotlin 编译器利用这一限制充分优化内联类的运行时表示，尽可能用底层属性的值替代类实例，从而省去构造函数调用，减轻垃圾回收压力，并为其他优化创造条件：

```kotlin
inline class Name(val s: String)
//sampleStart
fun main() {
    // In the next line no constructor call happens, and
    // at the runtime 'name' contains just string "Kotlin"
    val name = Name("Kotlin")
    println(name.s) 
}
//sampleEnd
```
{kotlin-runnable="true"}

详情请参阅内联类的[参考文档](inline-classes.md)。

## 无符号整数 {id=unsigned-integers}

> 无符号整数处于 [Beta 阶段](components-stability.md)。其实现已接近稳定，但将来可能仍需要执行迁移步骤。我们会尽量减少你需要做的改动。
>
{style="warning"}

Kotlin 1.3 引入了以下无符号整数类型：

* `kotlin.UByte`：8 位无符号整数，取值范围为 0 至 255
* `kotlin.UShort`：16 位无符号整数，取值范围为 0 至 65535
* `kotlin.UInt`：32 位无符号整数，取值范围为 0 至 2³² − 1
* `kotlin.ULong`：64 位无符号整数，取值范围为 0 至 2⁶⁴ − 1

有符号类型的大部分功能也适用于相应的无符号类型：

```kotlin
fun main() {
//sampleStart
// You can define unsigned types using literal suffixes
val uint = 42u 
val ulong = 42uL
val ubyte: UByte = 255u

// You can convert signed types to unsigned and vice versa via stdlib extensions:
val int = uint.toInt()
val byte = ubyte.toByte()
val ulong2 = byte.toULong()

// Unsigned types support similar operators:
val x = 20u + 22u
val y = 1u shl 8
val z = "128".toUByte()
val range = 1u..5u
//sampleEnd
println("ubyte: $ubyte, byte: $byte, ulong2: $ulong2")
println("x: $x, y: $y, z: $z, range: $range")
}
```
{kotlin-runnable="true"}

详情请参阅[参考文档](unsigned-integer-types.md)。

## @JvmDefault

> `@JvmDefault` 是[实验性特性](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin 支持多个 Java 版本，包括不允许在接口中定义默认方法的 Java 6 和 Java 7。为了方便使用，Kotlin 编译器绕过了这一限制，不过该方案与 Java 8 引入的 `default` 方法不兼容。

这可能给 Java 互操作带来问题，因此 Kotlin 1.3 引入了 `@JvmDefault` 注解。带有该注解的方法在 JVM 上会生成为 `default` 方法：

```kotlin
interface Foo {
    // Will be generated as 'default' method
    @JvmDefault
    fun foo(): Int = 42
}
```

> 警告！使用 `@JvmDefault` 标记 API 会对二进制兼容性产生重大影响。在生产环境中使用 `@JvmDefault` 前，请务必仔细阅读[参考文档](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-default/index.html)。
>
{style="warning"}

## 标准库 {id=standard-library}

### 多平台随机数 {id=multiplatform-random}

在 Kotlin 1.3 之前，各个平台没有统一的随机数生成方式，只能使用平台专用方案，例如 JVM 上的 `java.util.Random`。此版本引入了所有平台都能使用的 `kotlin.random.Random` 类，解决了这一问题：

```kotlin
import kotlin.random.Random

fun main() {
//sampleStart
    val number = Random.nextInt(42)  // number is in range [0, limit)
    println(number)
//sampleEnd
}
```
{kotlin-runnable="true"}

### isNullOrEmpty 和 orEmpty 扩展 {id=isnullorempty-and-orempty-extensions}

标准库已经为一些类型提供了 `isNullOrEmpty` 和 `orEmpty` 扩展。前者在接收者为 `null` 或为空时返回 `true`，后者在接收者为 `null` 时返回空实例。Kotlin 1.3 为集合、映射和对象数组提供了类似的扩展。

### 在两个现有数组之间复制元素 {id=copy-elements-between-two-existing-arrays}

现有的各种数组类型（包括无符号数组）都提供了 `array.copyInto(targetArray, targetOffset, startIndex, endIndex)` 函数，方便使用纯 Kotlin 实现基于数组的容器。

```kotlin
fun main() {
//sampleStart
    val sourceArr = arrayOf("k", "o", "t", "l", "i", "n")
    val targetArr = sourceArr.copyInto(arrayOfNulls<String>(6), 3, startIndex = 3, endIndex = 6)
    println(targetArr.contentToString())
    
    sourceArr.copyInto(targetArr, startIndex = 0, endIndex = 3)
    println(targetArr.contentToString())
//sampleEnd
}
```
{kotlin-runnable="true"}

### associateWith

常见的一项操作是从一组键出发，为每个键关联一个值来构建映射。以前可以用 `associate { it to getValue(it) }` 实现。现在有了更高效、也更容易发现的写法：`keys.associateWith { getValue(it) }`。

```kotlin
fun main() {
//sampleStart
    val keys = 'a'..'f'
    val map = keys.associateWith { it.toString().repeat(5).capitalize() }
    map.forEach { println(it) }
//sampleEnd
}
```

### ifEmpty 和 ifBlank 函数 {id=ifempty-and-ifblank-functions}

集合、映射、对象数组、字符序列和序列现在都提供 `ifEmpty` 函数，可以指定接收者为空时要使用的备用值：

```kotlin
fun main() {
//sampleStart
    fun printAllUppercase(data: List<String>) {
        val result = data
        .filter { it.all { c -> c.isUpperCase() } }
            .ifEmpty { listOf("<no uppercase>") }
        result.forEach { println(it) }
    }
    
    printAllUppercase(listOf("foo", "Bar"))
    printAllUppercase(listOf("FOO", "BAR"))
//sampleEnd
}
```
{kotlin-runnable="true"}

字符序列和字符串还提供了 `ifBlank` 扩展。它的作用与 `ifEmpty` 类似，但在字符串为空或仅包含空白字符时都会使用备用值。

```kotlin
fun main() {
//sampleStart
    val s = "    \n"
    println(s.ifBlank { "<blank>" })
    println(s.ifBlank { null })
//sampleEnd
}
```
{kotlin-runnable="true"}

### 反射中的密封类 {id=sealed-classes-in-reflection}

`kotlin-reflect` 新增了 `KClass.sealedSubclasses` API，可用于列举 `sealed` 类的所有直接子类型。

### 其他小幅变更 {id=smaller-changes}

* `Boolean` 类型现在拥有伴生对象。
* 新增 `Any?.hashCode()` 扩展，接收者为 `null` 时返回 0。
* `Char` 现在提供 `MIN_VALUE` 和 `MAX_VALUE` 常量。
* 基本类型的伴生对象新增了 `SIZE_BYTES` 和 `SIZE_BITS` 常量。

## 工具支持 {id=tooling}

### IDE 中的代码风格支持 {id=code-style-support-in-ide}

Kotlin 1.3 在 IntelliJ IDEA 中增加了对[推荐代码风格](coding-conventions.md)的支持。迁移指南请参阅[此页面](code-style-migration-guide.md)。

### kotlinx.serialization

[kotlinx.serialization](https://github.com/Kotlin/kotlinx.serialization) 是一个支持跨平台序列化和反序列化 Kotlin 对象的库。它原本是独立项目。从 Kotlin 1.3 开始，其编译器插件与其他插件一样随 Kotlin 编译器一同分发。主要变化在于，Kotlin IDE 插件现在已内置序列化支持，无需再手动检查序列化 IDE 插件是否与所用的 Kotlin IDE 插件版本兼容。

请查看[详细信息](https://github.com/Kotlin/kotlinx.serialization#current-project-status)。

> 尽管 kotlinx.serialization 现已随 Kotlin 编译器一同分发，但在 Kotlin 1.3 中仍属于实验性特性。
>
{style="warning"}

### 脚本支持更新 {id=scripting-update}

> 脚本支持处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin 1.3 继续改进脚本 API，引入了对脚本定制的实验性支持，例如添加外部属性、提供静态或动态依赖项等。

详情请参阅 [KEEP-75](https://github.com/Kotlin/KEEP/blob/master/proposals/scripting-support.md)。

### 支持临时文件 {id=scratches-support}

Kotlin 1.3 新增了对可运行的 Kotlin *临时文件*的支持。临时文件是扩展名为 `.kts` 的 Kotlin 脚本文件，可以直接在编辑器中运行并查看求值结果。

详情请参阅[临时文件文档](https://www.jetbrains.com/help/idea/scratches.html)。
