[//]: # (title: Kotlin 1.4.30 新特性)

<web-summary>阅读 Kotlin 1.4.30 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2021 年 2 月 3 日](releases.md#release-history)_

Kotlin 1.4.30 提供了多项新语言特性的预览版，将 Kotlin/JVM 编译器的新 IR 后端提升至 Beta 阶段，并带来了多项性能和功能改进。

也可以阅读[这篇博客文章](https://blog.jetbrains.com/kotlin/2021/02/kotlin-1-4-30-released/)了解新特性。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 语言特性 {id=language-features}

Kotlin 1.5.0 将带来多项语言新特性，包括 JVM 记录支持、密封接口和稳定版内联类。在 Kotlin 1.4.30 中，可以通过预览模式试用这些特性和改进。欢迎在相应的 YouTrack 工单中反馈意见，以便我们在 1.5.0 发布之前处理。

* [支持 JVM 记录](#jvm-records-support)
* [密封接口](#sealed-interfaces)与[密封类改进](#package-wide-sealed-class-hierarchies)
* [内联类改进](#improved-inline-classes)

要在预览模式中启用这些语言特性及改进，需要添加特定的编译器选项。详情见下文。

有关新特性预览的更多信息，请参阅[这篇博客文章](https://blog.jetbrains.com/kotlin/2021/02/new-language-features-preview-in-kotlin-1-4-30/)。

### 支持 JVM 记录 {id=jvm-records-support}

> JVM 记录是[实验性特性](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-42430) 反馈。
>
{style="warning"}

[JDK 16](https://openjdk.java.net/projects/jdk/16/) 计划将一种新的 Java 类类型——[记录（record）](https://openjdk.java.net/jeps/395)——提升至稳定阶段。为了在充分发挥 Kotlin 优势的同时保持与 Java 的互操作性，Kotlin 引入了对记录类的实验性支持。

使用 Java 中声明的记录类时，可以像使用 Kotlin 中带有属性的类一样直接操作，无需额外步骤。

从 1.4.30 开始，可以在 Kotlin 中为[数据类](data-classes.md)添加 `@JvmRecord` 注解，将其声明为记录类：

```kotlin
@JvmRecord
data class User(val name: String, val age: Int)
```

要试用 JVM 记录的预览版，请添加编译器选项 `-Xjvm-enable-preview` 和 `-language-version 1.5`。

我们会继续完善对 JVM 记录的支持，欢迎通过这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-42430)反馈。

有关实现方式、限制和语法的更多信息，请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/jvm-records.md)。

### 密封接口 {id=sealed-interfaces}

> 密封接口是[实验性特性](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-42433) 反馈。
>
{style="warning"}

Kotlin 1.4.30 引入了_密封接口_的原型。密封接口是对密封类的补充，可以帮助你构建更灵活的受限类层次结构。

密封接口可以用作“内部”接口，限制直接实现只能在同一模块中声明。例如，可以利用这一点编写穷尽所有分支的 `when` 表达式。

```kotlin
sealed interface Polygon

class Rectangle(): Polygon
class Triangle(): Polygon

// when() is exhaustive: no other polygon implementations can appear
// after the module is compiled
fun draw(polygon: Polygon) = when (polygon) {
    is Rectangle -> // ...
    is Triangle -> // ...
}

```

密封接口的另一种用途是让一个类拥有两个或更多密封超类型。

```kotlin
sealed interface Fillable {
   fun fill()
}
sealed interface Polygon {
   val vertices: List<Point>
}

class Rectangle(override val vertices: List<Point>): Fillable, Polygon {
   override fun fill() { /*...*/ }
}
```

要试用密封接口的预览版，请添加编译器选项 `-language-version 1.5`。切换到该语言版本后，就可以在接口上使用 `sealed` 修饰符。欢迎通过这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-42433)反馈。

[详细了解密封接口](sealed-classes.md)。

### 包范围内的密封类层次结构 {id=package-wide-sealed-class-hierarchies}

> 包范围内的密封类层次结构是[实验性特性](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-42433) 反馈。
>
{style="warning"}

现在可以更灵活地组织密封类的层次结构。只要属于同一编译单元和同一个包，直接子类就可以位于任意文件中。以前，所有直接子类都必须在同一文件中声明。

直接子类可以是顶层声明，也可以嵌套在任意层级的具名类、具名接口或具名对象中。密封类的直接子类必须具有有效的限定名，因此不能是局部类或匿名对象。

要试用包范围内的密封类层次结构，请添加编译器选项 `-language-version 1.5`。欢迎通过这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-42433)反馈。

[详细了解包范围内的密封类层次结构](sealed-classes.md#inheritance)。

### 内联类改进 {id=improved-inline-classes}

> 内联值类处于 [Beta 阶段](components-stability.md)。它们已接近稳定，但将来可能仍需要执行迁移步骤。我们会尽量减少你需要做的改动。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-42434) 反馈。
>
{style="warning"}

Kotlin 1.4.30 将[内联类](inline-classes.md)提升至 [Beta 阶段](components-stability.md)，并带来了以下新特性和改进：

* 由于内联类[基于值](https://docs.oracle.com/en/java/javase/15/docs/api/java.base/java/lang/doc-files/ValueBased.html)，现在可以用 `value` 修饰符定义它们。目前，`inline` 和 `value` 修饰符在此处等价。我们计划在后续 Kotlin 版本中弃用此处的 `inline` 修饰符。

  从现在起，使用 JVM 后端时，Kotlin 要求在内联类声明前添加 `@JvmInline` 注解：
  
  ```kotlin
  inline class Name(private val s: String)
  
  value class Name(private val s: String)
  
  // For JVM backends
  @JvmInline
  value class Name(private val s: String)
  ```

* 内联类可以包含 `init` 代码块。可以在其中添加实例化后立即执行的代码：
  
  ```kotlin
  @JvmInline
  value class Negative(val x: Int) {
    init {
        require(x < 0) { }
    }
  }
  ```

* 从 Java 代码调用接受内联类参数的函数。在 Kotlin 1.4.30 之前，由于函数名会被改编，Java 无法调用此类函数。现在可以手动禁用名称改编。要从 Java 调用此类函数，请在函数声明前添加 `@JvmName` 注解：

  ```kotlin
  inline class UInt(val x: Int)
  
  fun compute(x: Int) { }
  
  @JvmName("computeUInt")
  fun compute(x: UInt) { }
  ```

* 为修复原有行为中的错误，此版本更改了函数名称改编方案，因此 ABI 也发生了变化。

  从 1.4.30 开始，Kotlin 编译器默认使用新的名称改编方案。要强制编译器使用 1.4.0 的旧方案以保持二进制兼容性，请使用编译器标志 `-Xuse-14-inline-classes-mangling-scheme`。

Kotlin 1.4.30 将内联类提升至 Beta 阶段，我们计划在后续版本中使其稳定。欢迎通过这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-42434)反馈。

要试用内联类的预览版，请添加编译器选项 `-Xinline-classes` 或 `-language-version 1.5`。

有关名称改编算法的详情，请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/inline-classes.md)。

[详细了解内联类](inline-classes.md)。

## Kotlin/JVM

### JVM IR 编译器后端进入 Beta 阶段 {id=jvm-ir-compiler-backend-reaches-beta}

Kotlin/JVM [基于 IR 的编译器后端](whatsnew14.md#unified-backends-and-extensibility)在 1.4.0 中以 [Alpha 版](components-stability.md)亮相，现已进入 Beta 阶段。这是 IR 后端稳定并成为 Kotlin/JVM 编译器默认后端前的最后一个阶段。

我们取消了对使用 IR 编译器生成的二进制文件的限制。此前，只有启用新后端才能使用新 JVM IR 后端编译的代码。从 1.4.30 开始，该限制已取消，因此可以使用新后端构建供第三方使用的组件，例如库。欢迎试用新后端的 Beta 版，并通过[问题跟踪系统](https://kotl.in/issue)反馈。

要启用新的 JVM IR 后端，请在项目配置文件中添加以下内容：
* 在 Gradle 中：

  <tabs group="build-script">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  tasks.withType(org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile::class) {
    kotlinOptions.useIR = true
  }
  ```
  
  </tab>
  <tab title="Groovy" group-key="groovy">
  
  ```groovy
  tasks.withType(org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile) {
    kotlinOptions.useIR = true
  }
  ```

  </tab>
  </tabs>

* 在 Maven 中：

  ```xml
  <configuration>
      <args>
          <arg>-Xuse-ir</arg>
      </args>
  </configuration>
  ```

通过[这篇博客文章](https://blog.jetbrains.com/kotlin/2021/02/the-jvm-backend-is-in-beta-let-s-make-it-stable-together/)详细了解 JVM IR 后端带来的变化。

## Kotlin/Native

### 性能改进 {id=performance-improvements}

1.4.30 对 Kotlin/Native 做了多项性能优化，缩短了编译时间。例如，在[使用 Kotlin Multiplatform Mobile 进行网络通信和数据存储](https://github.com/kotlin-hands-on/kmm-networking-and-data-storage/tree/final)的示例中，重新构建框架所需的时间从 9.5 秒（1.4.10）缩短至 4.5 秒（1.4.30）。

### Apple watchOS 64 位模拟器目标 {id=apple-watchos-64-bit-simulator-target}

从 watchOS 7.0 开始，x86 模拟器目标已弃用。为支持新版 watchOS，Kotlin/Native 新增了 `watchosX64` 目标，用于在 64 位架构上运行模拟器。

### 支持 Xcode 12.2 的库 {id=support-for-xcode-122-libraries}

我们新增了对 Xcode 12.2 随附的新库的支持。现在可以从 Kotlin 代码中使用它们。

## Kotlin/JS

### 顶层属性的惰性初始化 {id=lazy-initialization-of-top-level-properties}

> 顶层属性的惰性初始化是[实验性特性](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-44320) 反馈。
>
{style="warning"}

Kotlin/JS 的 [IR 后端](js-ir-compiler.md)引入了顶层属性惰性初始化的原型实现。这样，应用启动时需要立即初始化的顶层属性会减少，预计能显著缩短启动时间。

我们将继续完善惰性初始化。欢迎试用当前原型，并通过这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-44320)或 [`#javascript`](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道分享想法和试用结果。该频道位于官方 [Kotlin Slack](https://kotlinlang.slack.com) 中（[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)）。

要使用惰性初始化，请在使用 JS IR 编译器编译代码时添加 `-Xir-property-lazy-initialization` 选项。

## Gradle 项目改进 {id=gradle-project-improvements}

### 支持 Gradle 配置缓存 {id=support-the-gradle-configuration-cache}

从 1.4.30 开始，Kotlin Gradle 插件支持[配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html)，可以加快构建过程。运行命令时，Gradle 会执行配置阶段并计算任务图，然后缓存结果，供后续构建复用。

要开始使用此特性，可以[使用 Gradle 命令](https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:usage)，也可以[配置基于 IntelliJ 的 IDE]( https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:ide:intellij)。

## 标准库 {id=standard-library}

### 与区域设置无关的文本大小写转换 API {id=locale-agnostic-api-for-upperlowercasing-text}

> 与区域设置无关的 API 处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-42437) 反馈。
>
{style="warning"}

本次发布引入了不受区域设置影响的实验性 API，用于转换字符串和字符的大小写。现有的 `toLowerCase()`、`toUpperCase()`、`capitalize()` 和 `decapitalize()` 函数都受区域设置影响，因此代码在不同平台区域设置下的行为可能不同。例如，在土耳其语区域设置下，使用 `toUpperCase` 转换字符串“kotlin”时，结果中的大写 I 会带点，得到“KOTLİN”。

```kotlin
// current API
println("Needs to be capitalized".toUpperCase()) // NEEDS TO BE CAPITALIZED

// new API
println("Needs to be capitalized".uppercase()) // NEEDS TO BE CAPITALIZED
```

Kotlin 1.4.30 提供了以下替代方案：

* 对于 `String` 函数：

  |**早期版本**|**1.4.30 中的替代方案**|
  | --- | --- |
  |`String.toUpperCase()`|`String.uppercase()`|
  |`String.toLowerCase()`|`String.lowercase()`|
  |`String.capitalize()`|`String.replaceFirstChar { it.uppercase() }`|
  |`String.decapitalize()`|`String.replaceFirstChar { it.lowercase() }`|

* 对于 `Char` 函数：

  |**早期版本**|**1.4.30 中的替代方案**|
  | --- | --- |
  |`Char.toUpperCase()`|`Char.uppercaseChar(): Char`<br/>`Char.uppercase(): String`|
  |`Char.toLowerCase()`|`Char.lowercaseChar(): Char`<br/>`Char.lowercase(): String`|
  |`Char.toTitleCase()`|`Char.titlecaseChar(): Char`<br/>`Char.titlecase(): String`|

> Kotlin/JVM 还提供了显式接受 `Locale` 形参的 `uppercase()`、`lowercase()` 和 `titlecase()` 重载。
>
{style="note"}

文本处理函数的完整变更列表见 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/stdlib/locale-agnostic-string-conversions.md)。

### 明确区分 Char 的编码值与数字值转换 {id=clear-char-to-code-and-char-to-digit-conversions}

> 消除 `Char` 转换歧义的新 API 处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-44333) 反馈。
>
{style="warning"}

现有的 `Char` 到数值的转换函数会以不同的数值类型返回字符的 UTF-16 编码值。这很容易与字符串到整数的转换混淆，后者返回的是字符串表示的数值：

```kotlin
"4".toInt() // returns 4
'4'.toInt() // returns 52
// and there was no common function that would return the numeric value 4 for Char '4'
```

为避免混淆，我们决定将 `Char` 转换分为编码值转换和数字值转换两类，并使用含义明确的函数名：

* 获取 `Char` 的整数编码值，或根据给定编码值构造 `Char`：
 
  ```kotlin
  fun Char(code: Int): Char
  fun Char(code: UShort): Char
  val Char.code: Int
  ```

* 将 `Char` 转换为它所表示的数字的值：

  ```kotlin
  fun Char.digitToInt(radix: Int): Int
  fun Char.digitToIntOrNull(radix: Int): Int?
  ```
* 使用 `Int` 的扩展函数，将非负的一位数转换为对应的 `Char`：

  ```kotlin
  fun Int.digitToChar(radix: Int): Char
  ```

详情请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/stdlib/char-int-conversions.md)。

## 序列化更新 {id=serialization-updates}

与 Kotlin 1.4.30 一同发布的还有 `kotlinx.serialization` [1.1.0-RC](https://github.com/Kotlin/kotlinx.serialization/releases/tag/v1.1.0-RC)，其中包含以下新特性：

* 支持内联类序列化
* 支持无符号基本类型序列化

### 支持内联类序列化 {id=inline-classes-serialization-support}

从 Kotlin 1.4.30 开始，可以让内联类[支持序列化](serialization.md)：

```kotlin
@Serializable
inline class Color(val rgb: Int)
```

> 此功能需要使用 1.4.30 的新 IR 编译器。
>
{style="note"}

在其他可序列化的类中使用可序列化的内联类时，序列化框架不会对内联类进行装箱。

详情请参阅 `kotlinx.serialization` [文档](https://github.com/Kotlin/kotlinx.serialization/blob/master/docs/value-classes.md#serializable-value-classes)。

### 支持无符号基本类型序列化 {id=unsigned-primitive-type-serialization-support}

从 1.4.30 开始，可以使用 [kotlinx.serialization](https://github.com/Kotlin/kotlinx.serialization) 提供的标准 JSON 序列化器处理 `UInt`、`ULong`、`UByte` 和 `UShort` 等无符号基本类型：

```kotlin
@Serializable
class Counter(val counted: UByte, val description: String)
fun main() {
   val counted = 239.toUByte()
   println(Json.encodeToString(Counter(counted, "tries")))
}
```

详情请参阅 `kotlinx.serialization` [文档](serialization-serialize-builtin-types.md#unsigned-numbers)。
