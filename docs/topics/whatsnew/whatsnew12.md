[//]: # (title: Kotlin 1.2 新特性)

<web-summary>阅读 Kotlin 1.2 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_发布日期：2017 年 11 月 28 日_

## 目录 {id=table-of-contents}

* [多平台项目](#multiplatform-projects-experimental)
* [其他语言特性](#other-language-features)
* [标准库](#standard-library)
* [JVM 后端](#jvm-backend)
* [JavaScript 后端](#javascript-backend)

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 多平台项目（实验性） {id=multiplatform-projects-experimental}

多平台项目是 Kotlin 1.2 新增的**实验性**特性，可以在 Kotlin 支持的各个目标平台之间复用代码，包括 JVM、JavaScript 和未来的 Native。多平台项目包含三类模块：

* *公共模块*包含与平台无关的代码，以及平台相关 API 的声明。这些声明不包含实现。
* *平台模块*为公共模块中依赖平台的声明提供特定平台的实现，还包含其他平台相关代码。
* 常规模块面向某个特定平台，可以作为平台模块的依赖项，也可以依赖平台模块。

针对某个特定平台编译多平台项目时，会同时生成公共部分和平台专用部分的代码。

多平台项目的一项关键特性是可以通过*预期声明*和*实际声明*来表达公共代码对平台专用部分的依赖。预期声明指定 API（如类、接口、注解或顶层声明）。实际声明可以是该 API 的平台专用实现，也可以是指向外部库中已有实现的类型别名。例如：

公共代码：

```kotlin
// expected platform-specific API:
expect fun hello(world: String): String

fun greet() {
    // usage of the expected API:
    val greeting = hello("multiplatform world")
    println(greeting)
}

expect class URL(spec: String) {
    open fun getHost(): String
    open fun getPath(): String
}
```

JVM 平台代码：

```kotlin
actual fun hello(world: String): String =
    "Hello, $world, on the JVM platform!"

// using existing platform-specific implementation:
actual typealias URL = java.net.URL
```

详情和构建多平台项目的步骤请参阅[多平台编程文档](https://kotlinlang.org/docs/multiplatform/get-started.html)。

## 其他语言特性 {id=other-language-features}

### 注解中的数组字面量 {id=array-literals-in-annotations}

从 Kotlin 1.2 开始，可以使用新的数组字面量语法替代 `arrayOf` 函数，向注解传递数组实参：

```kotlin
@CacheConfig(cacheNames = ["books", "default"])
public class BookRepositoryImpl {
    // ...
}
```

数组字面量语法仅限用于注解实参。

### lateinit 顶层属性和局部变量 {id=lateinit-top-level-properties-and-local-variables}

现在可以对顶层属性和局部变量使用 `lateinit` 修饰符。例如，在构造某个对象时，如果传给构造函数的 lambda 表达式引用了另一个必须稍后才能定义的对象，就可以使用 `lateinit` 局部变量：

```kotlin
class Node<T>(val value: T, val next: () -> Node<T>)

fun main(args: Array<String>) {
    // A cycle of three nodes:
    lateinit var third: Node<Int>

    val second = Node(2, next = { third })
    val first = Node(1, next = { second })

    third = Node(3, next = { first })

    val nodes = generateSequence(first) { it.next() }
    println("Values in the cycle: ${nodes.take(7).joinToString { it.value.toString() }}, ...")
}
```
{kotlin-runnable="true"}

### 检查 lateinit var 是否已初始化 {id=check-whether-a-lateinit-var-is-initialized}

现在可以通过属性引用的 `isInitialized` 检查 `lateinit var` 是否已初始化：

```kotlin
class Foo {
    lateinit var lateinitVar: String

    fun initializationLogic() {
//sampleStart
        println("isInitialized before assignment: " + this::lateinitVar.isInitialized)
        lateinitVar = "value"
        println("isInitialized after assignment: " + this::lateinitVar.isInitialized)
//sampleEnd
    }
}

fun main(args: Array<String>) {
	Foo().initializationLogic()
}
```
{kotlin-runnable="true"}

### 为内联函数的函数类型形参设置默认值 {id=inline-functions-with-default-functional-parameters}

内联函数现在允许为会被内联的函数类型形参指定默认值：

```kotlin
//sampleStart
inline fun <E> Iterable<E>.strings(transform: (E) -> String = { it.toString() }) =
    map { transform(it) }

val defaultStrings = listOf(1, 2, 3).strings()
val customStrings = listOf(1, 2, 3).strings { "($it)" } 
//sampleEnd

fun main(args: Array<String>) {
    println("defaultStrings = $defaultStrings")
    println("customStrings = $customStrings")
}
```
{kotlin-runnable="true"}

### 使用显式类型转换信息进行类型推断 {id=information-from-explicit-casts-is-used-for-type-inference}

Kotlin 编译器现在可以在类型推断中利用类型转换提供的信息。例如，调用返回类型为类型形参 `T` 的泛型方法，并将返回值转换为特定类型 `Foo` 时，编译器现在能推断出此次调用中的 `T` 应绑定为 `Foo`。

这对 Android 开发者尤其重要，因为编译器现在可以正确分析 Android API 级别 26 中泛型方法 `findViewById` 的调用：

```kotlin
val button = findViewById(R.id.button) as Button
```

### 智能转换改进 {id=smart-cast-improvements}

如果将安全调用表达式的结果赋给变量，并检查该变量是否为 `null`，现在也会对安全调用的接收者执行智能转换：

```kotlin
fun countFirst(s: Any): Int {
//sampleStart
    val firstChar = (s as? CharSequence)?.firstOrNull()
    if (firstChar != null)
    return s.count { it == firstChar } // s: Any is smart cast to CharSequence

    val firstItem = (s as? Iterable<*>)?.firstOrNull()
    if (firstItem != null)
    return s.count { it == firstItem } // s: Any is smart cast to Iterable<*>
//sampleEnd
    return -1
}

fun main(args: Array<String>) {
  val string = "abacaba"
  val countInString = countFirst(string)
  println("called on \"$string\": $countInString")

  val list = listOf(1, 2, 3, 1, 2)
  val countInList = countFirst(list)
  println("called on $list: $countInList")
}
```
{kotlin-runnable="true"}

此外，如果局部变量只在 lambda 表达式之前被修改，现在也可以在该 lambda 表达式中对其执行智能转换：

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val flag = args.size == 0
    var x: String? = null
    if (flag) x = "Yahoo!"

    run {
        if (x != null) {
            println(x.length) // x is smart cast to String
        }
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

### 支持将 this::foo 简写为 ::foo {id=support-for-foo-as-a-shorthand-for-thisfoo}

对 `this` 成员的绑定可调用引用现在可以省略显式接收者，将 `this::foo` 简写为 `::foo`。在 lambda 表达式中引用外层接收者的成员时，使用可调用引用也更方便了。

### 破坏性变更：保证 try 块之后的智能转换安全 {id=breaking-change-sound-smart-casts-after-try-blocks}

以前，Kotlin 会使用 `try` 块中的赋值信息，在块结束后执行智能转换。这可能破坏类型安全和空安全，导致运行时故障。此版本通过收紧智能转换规则修复了这一问题，但某些依赖旧行为的代码将无法编译。

要恢复旧的智能转换行为，请向编译器传入回退参数 `-Xlegacy-smart-cast-after-try`。该参数将在 Kotlin 1.3 中弃用。

### 弃用：数据类重写 copy {id=deprecation-data-classes-overriding-copy}

如果数据类继承的类型已有同签名的 `copy` 函数，为数据类生成的 `copy` 实现就会使用超类型中的默认值，导致出乎意料的行为。如果超类型中没有带默认值的参数，还会在运行时失败。

Kotlin 1.2 已弃用会导致 `copy` 冲突的继承方式，并发出警告。Kotlin 1.3 将对此报错。

### 弃用：枚举项中的嵌套类型 {id=deprecation-nested-types-in-enum-entries}

由于初始化逻辑存在问题，已弃用在枚举项中定义内部类（`inner class`）以外的嵌套类型的做法。Kotlin 1.2 会发出警告，Kotlin 1.3 将对此报错。

### 弃用：向可变参数传递单个具名实参 {id=deprecation-single-named-argument-for-vararg}

为了与注解中的数组字面量保持一致，已弃用以具名形式向可变参数传递单个元素的写法（`foo(items = i)`）。请改用展开运算符和相应的数组工厂函数：

```kotlin
foo(items = *arrayOf(1))
```

编译器会优化掉此类场景中多余的数组创建操作，避免性能下降。传递单个元素的写法在 Kotlin 1.2 中会触发警告，Kotlin 1.3 将不再支持这种写法。

### 弃用：泛型类的内部类继承 Throwable {id=deprecation-inner-classes-of-generic-classes-extending-throwable}

如果泛型类的内部类继承自 `Throwable`，抛出和捕获异常时可能破坏类型安全。因此，此用法已弃用，在 Kotlin 1.2 中会触发警告，在 Kotlin 1.3 中将导致错误。

### 弃用：修改只读属性的幕后字段 {id=deprecation-mutating-backing-field-of-a-read-only-property}

已弃用在自定义 getter 中通过 `field = ...` 修改只读属性幕后字段的做法。Kotlin 1.2 会发出警告，Kotlin 1.3 将对此报错。

## 标准库 {id=standard-library}

### Kotlin 标准库构件与拆分包 {id=kotlin-standard-library-artifacts-and-split-packages}

Kotlin 标准库现在完全兼容 Java 9 模块系统。该系统禁止拆分包，即多个 JAR 文件在同一个包中声明类。为此，Kotlin 引入了新的构件 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8`，取代原有的 `kotlin-stdlib-jre7` 和 `kotlin-stdlib-jre8`。

在 Kotlin 看来，新构件中的声明仍位于原来的包中，但 Java 看到的包名有所变化。因此，切换到新构件时无需修改 Kotlin 源码。

为兼容新的模块系统，`kotlin-reflect` 库还移除了 `kotlin.reflect` 包中已弃用的声明。如果使用了这些声明，请改用从 Kotlin 1.1 开始支持的 `kotlin.reflect.full` 包中的声明。

### windowed, chunked, zipWithNext

`Iterable<T>`、`Sequence<T>` 和 `CharSequence` 的新扩展可用于缓冲或分批处理（`chunked`）、滑动窗口和计算移动平均值（`windowed`），以及成对处理相邻元素（`zipWithNext`）：

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val items = (1..9).map { it * it }

    val chunkedIntoLists = items.chunked(4)
    val points3d = items.chunked(3) { (x, y, z) -> Triple(x, y, z) }
    val windowed = items.windowed(4)
    val slidingAverage = items.windowed(4) { it.average() }
    val pairwiseDifferences = items.zipWithNext { a, b -> b - a }
//sampleEnd

    println("items: $items\n")

    println("chunked into lists: $chunkedIntoLists")
    println("3D points: $points3d")
    println("windowed by 4: $windowed")
    println("sliding average by 4: $slidingAverage")
    println("pairwise differences: $pairwiseDifferences")
}
```
{kotlin-runnable="true"}

### fill, replaceAll, shuffle/shuffled

新增了一组操作列表的扩展函数，包括适用于 `MutableList` 的 `fill`、`replaceAll` 和 `shuffle`，以及适用于只读 `List` 的 `shuffled`：

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val items = (1..5).toMutableList()
    
    items.shuffle()
    println("Shuffled items: $items")
    
    items.replaceAll { it * 2 }
    println("Items doubled: $items")
    
    items.fill(5)
    println("Items filled with 5: $items")
//sampleEnd
}
```
{kotlin-runnable="true"}

### kotlin-stdlib 中的数学运算 {id=math-operations-in-kotlin-stdlib}

应社区长期以来的需求，Kotlin 1.2 新增了 JVM 和 JS 通用的数学运算 API `kotlin.math`，包括：

* 常量：`PI` 和 `E`
* 三角函数 `cos`、`sin`、`tan` 及反三角函数 `acos`、`asin`、`atan`、`atan2`
* 双曲函数 `cosh`、`sinh`、`tanh` 及反双曲函数 `acosh`、`asinh`、`atanh`
* 幂与指数运算：`pow`（扩展函数）、`sqrt`、`hypot`、`exp`、`expm1`
* 对数运算：`log`、`log2`、`log10`、`ln`、`ln1p`
* 舍入：
    * 函数 `ceil`、`floor`、`truncate`、`round`（中间值舍入到偶数）
    * 扩展函数 `roundToInt`、`roundToLong`（中间值向正无穷方向舍入）
* 符号和绝对值：
    * 函数 `abs` 和 `sign`
    * 扩展属性 `absoluteValue` 和 `sign`
    * 扩展函数 `withSign`
* 取两个值中的较大值 `max` 和较小值 `min`
* 二进制表示：
    * 扩展属性 `ulp`
    * 扩展函数 `nextUp`、`nextDown`、`nextTowards`
    * `toBits`、`toRawBits`、`Double.fromBits`（位于 `kotlin` 包中）

上述函数也提供接受 `Float` 实参的版本，但不提供对应的常量。

### BigInteger 和 BigDecimal 的运算符与类型转换 {id=operators-and-conversions-for-biginteger-and-bigdecimal}

Kotlin 1.2 引入了一组函数，可用于操作 `BigInteger` 和 `BigDecimal`，以及将其他数值类型转换为这两种类型：

* 适用于 `Int` 和 `Long` 的 `toBigInteger`
* 适用于 `Int`、`Long`、`Float`、`Double` 和 `BigInteger` 的 `toBigDecimal`
* 算术和按位运算符函数：
    * 二元运算符 `+`、`-`、`*`、`/`、`%`，以及中缀函数 `and`、`or`、`xor`、`shl`、`shr`
    * 一元运算符 `-`、`++`、`--`，以及函数 `inv`

### 浮点数与位表示之间的转换 {id=floating-point-to-bits-conversions}

新增了在 `Double`、`Float` 及其位表示之间相互转换的函数：

* `toBits` 和 `toRawBits` 对 `Double` 返回 `Long`，对 `Float` 返回 `Int`。
* `Double.fromBits` 和 `Float.fromBits` 根据位表示创建浮点数。

### Regex 支持序列化 {id=regex-is-now-serializable}

`kotlin.text.Regex` 类现在实现了 `Serializable`，可以用于可序列化的类层次结构中。

### Closeable.use 在可用时调用 Throwable.addSuppressed {id=closeableuse-calls-throwableaddsuppressed-if-available}

如果已抛出异常，随后关闭资源时又抛出另一个异常，`Closeable.use` 会调用 `Throwable.addSuppressed`。

要启用此行为，请将 `kotlin-stdlib-jdk7` 添加到依赖项中。

## JVM 后端 {id=jvm-backend}

### 构造函数调用规范化 {id=constructor-calls-normalization}

从 1.0 版开始，Kotlin 就支持含有复杂控制流的表达式，例如 `try-catch` 表达式和内联函数调用。此类代码符合 Java 虚拟机规范，但如果这些表达式出现在构造函数调用的实参中，部分字节码处理工具就无法正确处理。

为缓解此问题，编译器新增了命令行选项 `-Xnormalize-constructor-calls=MODE`，用于让编译器为这些结构生成更接近 Java 编译结果的字节码。`MODE` 可取以下值：

* `disable`（默认）：沿用 Kotlin 1.0 和 1.1 的字节码生成方式。
* `enable`：为构造函数调用生成类似 Java 的字节码。这可能改变类的加载和初始化顺序。
* `preserve-class-initialization`：为构造函数调用生成类似 Java 的字节码，同时保留类的初始化顺序。这可能影响应用的整体性能。建议仅当多个类共享复杂状态且该状态会在类初始化时更新时，才使用此选项。

也可以手动处理：先将包含控制流的子表达式求值并存入变量，再将变量作为调用实参。这与 `-Xnormalize-constructor-calls=enable` 的效果类似。

### 调用 Java 默认方法 {id=java-default-method-calls}

在 Kotlin 1.2 之前，如果目标为 JVM 1.6，接口成员重写 Java 默认方法并通过 `super` 调用该方法时，会收到警告：`Super calls to Java default methods are deprecated in JVM target 1.6. Recompile with '-jvm-target 1.8'`。从 Kotlin 1.2 开始，这种情况会导致**错误**，因此必须将这类代码的 JVM 目标版本设为 1.8。

### 破坏性变更：统一平台类型上 x.equals(null) 的行为 {id=breaking-change-consistent-behavior-of-xequals-null-for-platform-types}

以前，当 `x` 是映射到 Java 基本类型的平台类型（`Int!`、`Boolean!`、`Short!`、`Long!`、`Float!`、`Double!`、`Char!`）且值为 `null` 时，调用 `x.equals(null)` 会错误地返回 `true`。从 Kotlin 1.2 开始，对平台类型的空值调用 `x.equals(...)` 会**抛出空指针异常（NPE）**，但 `x == ...` 不会。

要恢复 Kotlin 1.2 之前的行为，请向编译器传入 `-Xno-exception-on-explicit-equals-for-boxed-null` 标志。

### 破坏性变更：修复平台类型的空值通过内联扩展接收者传播的问题 {id=breaking-change-fix-for-platform-null-escaping-through-an-inlined-extension-receiver}

此前，在平台类型的空值上调用内联扩展函数时，编译器不会检查接收者是否为空，导致空值可能传入其他代码。Kotlin 1.2 强制在调用点执行此检查，如果接收者为 `null`，就会抛出异常。

要切换回旧行为，请向编译器传入回退标志 `-Xno-receiver-assertions`。

## JavaScript 后端 {id=javascript-backend}

### 默认启用类型化数组支持 {id=typedarrays-support-enabled-by-default}

将 `IntArray`、`DoubleArray` 等 Kotlin 基本类型数组转换为 [JavaScript 类型化数组](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Typed_arrays)的功能，以前需要显式启用，现在已默认启用。

## 工具 {id=tools}

### 将警告视为错误 {id=warnings-as-errors}

编译器现在提供了将所有警告视为错误的选项。可以在命令行中使用 `-Werror`，也可以使用以下 Gradle 配置：

```groovy
compileKotlin {
    kotlinOptions.allWarningsAsErrors = true
}
```