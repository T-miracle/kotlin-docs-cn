[//]: # (title: Kotlin 1.5.0 新特性)

<web-summary>阅读 Kotlin 1.5.0 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2021 年 5 月 5 日](releases.md#release-history)_

Kotlin 1.5.0 引入了新的语言特性和基于 IR 的稳定版 JVM 编译器后端，改进了性能，并将部分实验性特性提升至稳定阶段，同时弃用了一些过时的功能。

也可以查看[发布公告](https://blog.jetbrains.com/kotlin/2021/05/kotlin-1-5-0-released/)中的变更概述。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 语言特性 {id=language-features}

Kotlin 1.5.0 将以下[在 1.4.30 中提供预览](whatsnew1430.md#language-features)的语言新特性提升至稳定阶段：
* [支持 JVM 记录](#jvm-records-support)
* [密封接口](#sealed-interfaces)与[密封类改进](#package-wide-sealed-class-hierarchies)
* [内联类](#inline-classes)

有关这些特性的详细介绍，请参阅[这篇博客文章](https://blog.jetbrains.com/kotlin/2021/02/new-language-features-preview-in-kotlin-1-4-30/)和 Kotlin 文档中的相应页面。

### 支持 JVM 记录 {id=jvm-records-support}

Java 发展迅速。为了确保 Kotlin 继续与 Java 互操作，我们新增了对 Java 最新特性之一——[记录类](https://openjdk.java.net/jeps/395)的支持。

Kotlin 对 JVM 记录的支持包括双向互操作：
* 在 Kotlin 代码中，可以像使用带属性的普通类一样使用 Java 记录类。
* 要在 Java 代码中将 Kotlin 类用作记录，请将其声明为 `data` 类并添加 `@JvmRecord` 注解。

```kotlin
@JvmRecord
data class User(val name: String, val age: Int)
```

[详细了解如何在 Kotlin 中使用 JVM 记录](jvm-records.md)。

<video src="https://www.youtube.com/v/iyEWXyuuseU" title="Kotlin 1.5.0 对 JVM 记录的支持"/>

### 密封接口 {id=sealed-interfaces}

Kotlin 接口现在可以使用 `sealed` 修饰符。它在接口上的作用与在类上相同：编译时即可确定密封接口的所有直接实现。

```kotlin
sealed interface Polygon
```

例如，可以利用这一点编写穷尽所有分支的 `when` 表达式。

```kotlin
fun draw(polygon: Polygon) = when (polygon) {
   is Rectangle -> // ...
   is Triangle -> // ...
   // else is not needed - all possible implementations are covered
}

```

此外，一个类可以直接继承多个密封接口，因此密封接口可以帮助你构建更灵活的受限类层次结构。

```kotlin
class FilledRectangle: Polygon, Fillable
```

[详细了解密封接口](sealed-classes.md)。

<video src="https://www.youtube.com/v/d_Mor21W_60" title="密封接口和密封类的改进"/>

### 包范围内的密封类层次结构 {id=package-wide-sealed-class-hierarchies}

密封类的直接子类现在可以位于同一编译单元、同一包中的任意文件中。此前，所有直接子类都必须出现在同一文件中。

直接子类可以是顶层声明，也可以嵌套在任意层级的具名类、具名接口或具名对象中。

密封类的直接子类必须具有有效的限定名，因此不能是局部类或匿名对象。

[详细了解密封类层次结构](sealed-classes.md#inheritance)。

### 内联类 {id=inline-classes}

内联类是[基于值的类](https://github.com/Kotlin/KEEP/blob/master/notes/value-classes.md)的一个子集，只用于保存值。可以用内联类包装特定类型的值，避免因分配内存而产生额外开销。

声明内联类时，可以在类名之前使用 `value` 修饰符：

```kotlin
value class Password(val s: String)
```

使用 JVM 后端时，还必须添加特殊的 `@JvmInline` 注解：

```kotlin
@JvmInline
value class Password(val s: String)
```

此处的 `inline` 修饰符已弃用，继续使用会触发警告。

[详细了解内联类](inline-classes.md)。

<video src="https://www.youtube.com/v/LpqvtgibbsQ" title="从内联类到值类"/>

## Kotlin/JVM

Kotlin/JVM 在内部实现和面向用户的功能方面都有多项改进，主要包括：

* [JVM IR 后端进入稳定阶段](#stable-jvm-ir-backend)
* [JVM 默认目标版本改为 1.8](#new-default-jvm-target-1-8)
* [通过 invokedynamic 实现 SAM 适配器](#sam-adapters-via-invokedynamic)
* [通过 invokedynamic 实现 lambda 表达式](#lambdas-via-invokedynamic)
* [弃用 @JvmDefault 和旧版 Xjvm-default 模式](#deprecation-of-jvmdefault-and-old-xjvm-default-modes)
* [改进可空性注解处理](#improvements-to-handling-nullability-annotations)

### JVM IR 后端进入稳定阶段 {id=stable-jvm-ir-backend}

Kotlin/JVM 编译器[基于 IR 的后端](whatsnew14.md#new-jvm-ir-backend)现已[稳定](components-stability.md)并默认启用。

从 [Kotlin 1.4.0](whatsnew14.md) 开始，开发者就可以预览基于 IR 的后端。现在，它已成为语言版本 `1.5` 的默认后端。较早的语言版本仍默认使用旧后端。

有关 IR 后端的优势和未来发展方向，请参阅[这篇博客文章](https://blog.jetbrains.com/kotlin/2021/02/the-jvm-backend-is-in-beta-let-s-make-it-stable-together/)。

如果需要在 Kotlin 1.5.0 中使用旧后端，请在项目配置文件中添加以下内容：

* 在 Gradle 中：

 <tabs group="build-script">
 <tab title="Kotlin" group-key="kotlin">

 ```kotlin
 tasks.withType<org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile> {
   kotlinOptions.useOldBackend = true
 }
 ```

 </tab>
 <tab title="Groovy" group-key="groovy">

 ```groovy
 tasks.withType(org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile) {
  kotlinOptions.useOldBackend = true
 }
 ```

 </tab>
 </tabs>

* 在 Maven 中：

 ```xml
 <configuration>
     <args>
         <arg>-Xuse-old-backend</arg>
     </args>
 </configuration>
 ```

### JVM 默认目标版本改为 1.8 {id=new-default-jvm-target-1-8}

Kotlin/JVM 编译的默认目标版本现为 `1.8`。`1.6` 目标版本已弃用。

如果需要为 JVM 1.6 构建项目，仍然可以切换到此目标版本。请查看相应的配置方法：

* [Gradle](gradle-compiler-options.md#attributes-specific-to-jvm)
* [Maven](maven-kotlin-compiler.md#attributes-specific-to-jvm)
* [命令行编译器](compiler-reference.md#jvm-target-version)

### 通过 invokedynamic 实现 SAM 适配器 {id=sam-adapters-via-invokedynamic}

在以下情况下，Kotlin 1.5.0 会使用动态调用（`invokedynamic`）编译 SAM（单一抽象方法）转换：
* SAM 类型为 [Java 接口](java-interop.md#sam-conversions)时，对任意表达式执行转换。
* SAM 类型为 [Kotlin 函数式接口](fun-interfaces.md#sam-转换)时，对 lambda 表达式执行转换。

新实现使用 [`LambdaMetafactory.metafactory()`](https://docs.oracle.com/javase/8/docs/api/java/lang/invoke/LambdaMetafactory.html#metafactory-java.lang.invoke.MethodHandles.Lookup-java.lang.String-java.lang.invoke.MethodType-java.lang.invoke.MethodType-java.lang.invoke.MethodHandle-java.lang.invoke.MethodType-)，编译时无需再生成辅助包装类。这能减小应用 JAR 文件的体积，提高 JVM 启动性能。

要恢复基于匿名类生成的旧实现，请添加编译器选项 `-Xsam-conversions=class`。

了解如何在 [Gradle](gradle-compiler-options.md)、[Maven](maven-kotlin-compiler.md#specify-compiler-options) 和[命令行编译器](compiler-reference.md#compiler-options)中添加编译器选项。

### 通过 invokedynamic 实现 lambda 表达式 {id=lambdas-via-invokedynamic}

> 将普通 Kotlin lambda 表达式编译为 invokedynamic 是[实验性特性](components-stability.md)，随时可能更改或移除。此特性需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-45375) 反馈。
>
{style="warning"}

Kotlin 1.5.0 实验性地支持将普通 Kotlin lambda 表达式（未转换为函数式接口实例的 lambda 表达式）编译为动态调用（`invokedynamic`）。此实现使用 [`LambdaMetafactory.metafactory()`](https://docs.oracle.com/javase/8/docs/api/java/lang/invoke/LambdaMetafactory.html#metafactory-java.lang.invoke.MethodHandles.Lookup-java.lang.String-java.lang.invoke.MethodType-java.lang.invoke.MethodType-java.lang.invoke.MethodHandle-java.lang.invoke.MethodType-) 在运行时生成所需的类，从而减小二进制文件体积。与常规的 lambda 表达式编译方式相比，目前有三个限制：

* 编译为 invokedynamic 的 lambda 表达式无法序列化。
* 对这类 lambda 表达式调用 `toString()` 所得到的字符串可读性较差。
* 实验性的 [`reflect`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.jvm/reflect.html) API 不支持使用 `LambdaMetafactory` 创建的 lambda 表达式。

要试用此特性，请添加编译器选项 `-Xlambdas=indy`。欢迎通过这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-45375)反馈。

了解如何在 [Gradle](gradle-compiler-options.md)、[Maven](maven-kotlin-compiler.md#specify-compiler-options) 和[命令行编译器](compiler-reference.md#compiler-options)中添加编译器选项。

### 弃用 @JvmDefault 和旧版 Xjvm-default 模式 {id=deprecation-of-jvmdefault-and-old-xjvm-default-modes}

在 Kotlin 1.4.0 之前，可以将 `@JvmDefault` 注解与 `-Xjvm-default=enable` 或 `-Xjvm-default=compatibility` 模式配合使用，为 Kotlin 接口中的特定非抽象成员生成 JVM 默认方法。

Kotlin 1.4.0 [引入了新的 `Xjvm-default` 模式](https://blog.jetbrains.com/kotlin/2020/07/kotlin-1-4-m3-generating-default-methods-in-interfaces/)，可以为整个项目启用默认方法生成。

Kotlin 1.5.0 弃用了 `@JvmDefault` 和两种旧版 Xjvm-default 模式，即 `-Xjvm-default=enable` 和 `-Xjvm-default=compatibility`。

[详细了解 Java 互操作中的默认方法](java-to-kotlin-interop.md#default-methods-in-interfaces)。

### 改进可空性注解处理 {id=improvements-to-handling-nullability-annotations}

Kotlin 可以通过[可空性注解](java-interop.md#nullability-annotations)获取并处理 Java 类型的可空性信息。Kotlin 1.5.0 对此做了多项改进：

* 能够读取已编译的 Java 依赖库中类型实参上的可空性注解。
* 在以下位置支持以 `TYPE_USE` 为目标的可空性注解：
  * 数组
  * 可变参数
  * 字段
  * 类型形参及其边界
  * 基类和接口的类型实参
* 如果可空性注解有多个适用于某个类型的目标，且其中包括 `TYPE_USE`，则优先采用 `TYPE_USE`。例如，如果 `@Nullable` 同时支持 `TYPE_USE` 和 `METHOD` 两个目标，那么方法签名 `@Nullable String[] f()` 会被视为 `fun f(): Array<String?>!`。

对于这些新增支持的情况，从 Kotlin 调用 Java 时，如果类型的可空性不匹配，编译器会发出警告。使用 `-Xtype-enhancement-improvements-strict-mode` 编译器选项可为这些情况启用严格模式，将警告提升为错误。

[详细了解空安全和平台类型](java-interop.md#null-safety-and-platform-types)。

## Kotlin/Native

Kotlin/Native 的性能和稳定性都有提升。主要变化如下：
* [性能改进](#performance-improvements)
* [默认关闭内存泄漏检查器](#deactivation-of-the-memory-leak-checker)

### 性能改进 {id=performance-improvements}

在 1.5.0 中，Kotlin/Native 通过多项性能改进加快了编译和运行速度。

在调试模式下，`linuxX64`（仅限 Linux 主机）和 `iosArm64` 目标现在支持[编译器缓存](https://blog.jetbrains.com/kotlin/2020/03/kotlin-1-3-70-released/#kotlin-native)。启用后，除首次编译外，大多数调试构建的编译速度都会明显提高。测试项目的测量结果显示速度提升了约 200%。

要为新支持的目标启用编译器缓存，请在项目的 `gradle.properties` 中添加相应配置：
* 对于 `linuxX64`：`kotlin.native.cacheKind.linuxX64=static`
* 对于 `iosArm64`：`kotlin.native.cacheKind.iosArm64=static`

如果启用编译器缓存后遇到问题，请通过问题跟踪系统 [YouTrack](https://kotl.in/issue) 报告。

以下改进也加快了 Kotlin/Native 代码的运行速度：
* 内联简单的属性访问器。
* 在编译时对字符串字面量上的 `trimIndent()` 调用求值。

### 默认关闭内存泄漏检查器 {id=deactivation-of-the-memory-leak-checker}

Kotlin/Native 内置的内存泄漏检查器现在默认关闭。

此检查器最初供内部使用，只能检测有限场景下的内存泄漏。后来我们还发现，它存在可能导致应用崩溃的问题，因此决定默认关闭它。

在某些场景下，例如单元测试中，内存泄漏检查器仍然有用。可以添加以下代码来启用它：

```kotlin
Platform.isMemoryLeakCheckerActive = true
```

不建议在应用运行时启用该检查器。

## Kotlin/JS

Kotlin/JS 在 1.5.0 中继续演进。我们正在推动 [JS IR 编译器后端](js-ir-compiler.md)走向稳定，同时还带来了以下更新：

* [将 webpack 升级到版本 5](#upgrade-to-webpack-5)
* [支持 IR 编译器的框架和库](#frameworks-and-libraries-for-the-ir-compiler)

### 升级到 webpack 5 {id=upgrade-to-webpack-5}

Kotlin/JS Gradle 插件现在为浏览器目标使用 webpack 5，取代了 webpack 4。这是一次包含不兼容变更的主版本升级。如果使用自定义 webpack 配置，请务必查阅 [webpack 5 发行说明](https://webpack.js.org/blog/2020-10-10-webpack-5-release/)。

[详细了解如何使用 webpack 打包 Kotlin/JS 项目](js-project-setup.md#webpack-bundling)。

### 支持 IR 编译器的框架和库 {id=frameworks-and-libraries-for-the-ir-compiler}

> Kotlin/JS IR 编译器处于 [Alpha 阶段](components-stability.md)。将来可能会出现不兼容的更改，需要手动迁移。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

在开发 Kotlin/JS 编译器 IR 后端的同时，我们还鼓励并帮助库作者在 `both` 模式下构建项目。该模式可以为两种 Kotlin/JS 编译器分别生成构件，促进新编译器生态系统的发展。

许多知名框架和库已经支持 IR 后端，例如 [KVision](https://kvision.io/)、[fritz2](https://www.fritz2.dev/) 和 [doodle](https://github.com/nacular/doodle) 等。如果项目使用了这些库，就可以通过 IR 后端进行构建，体验它带来的改进。

如果你正在编写自己的库，请使用 `both` 模式编译，以便用户也能搭配新编译器使用它。


## Kotlin Multiplatform

Kotlin 1.5.0 [简化了为各平台选择测试依赖项的过程](#simplified-test-dependencies-usage-in-multiplatform-projects)，现在由 Gradle 插件自动完成。

多平台项目现在可以使用新的[字符类别查询 API](#new-api-for-getting-a-char-category-now-available-in-multiplatform-code)。

## 标准库 {id=standard-library}

标准库有多项变化和改进，既有实验性特性进入稳定阶段，也有新功能加入：

* [无符号整数类型进入稳定阶段](#stable-unsigned-integer-types)
* [与区域设置无关的文本大小写转换 API 进入稳定阶段](#stable-locale-agnostic-api-for-upper-lowercasing-text)
* [字符到整数的转换 API 进入稳定阶段](#stable-char-to-integer-conversion-api)
* [Path API 进入稳定阶段](#stable-path-api)
* [向下取整除法与 mod 运算符](#floored-division-and-the-mod-operator)
* [Duration API 变更](#duration-api-changes)
* [多平台代码支持新的字符类别查询 API](#new-api-for-getting-a-char-category-now-available-in-multiplatform-code)
* [新增集合函数 firstNotNullOf()](#new-collections-function-firstnotnullof)
* [String?.toBoolean() 的严格版本](#strict-version-of-string-toboolean)

通过[这篇博客文章](https://blog.jetbrains.com/kotlin/2021/04/kotlin-1-5-0-rc-released)了解更多标准库变更。

<video src="https://www.youtube.com/v/MyTkiT2I6-8" title="标准库新特性"/>

### 无符号整数类型进入稳定阶段 {id=stable-unsigned-integer-types}

`UInt`、`ULong`、`UByte` 和 `UShort` 无符号整数类型现已[稳定](components-stability.md)。这些类型上的运算以及相应的区间和数列也已稳定。无符号数组及其操作仍处于 Beta 阶段。

[详细了解无符号整数类型](unsigned-integer-types.md)。

### 与区域设置无关的文本大小写转换 API 进入稳定阶段 {id=stable-locale-agnostic-api-for-upper-lowercasing-text}

本次发布引入了不受区域设置影响的文本大小写转换 API。它可以替代受区域设置影响的 `toLowerCase()`、`toUpperCase()`、`capitalize()` 和 `decapitalize()` 函数，帮助你避免因区域设置不同而出现错误。

Kotlin 1.5.0 提供了以下已完全[稳定](components-stability.md)的替代方案：

* 对于 `String` 函数：

  |**早期版本**|**1.5.0 中的替代方案**|
  | --- | --- |
  |`String.toUpperCase()`|`String.uppercase()`|
  |`String.toLowerCase()`|`String.lowercase()`|
  |`String.capitalize()`|`String.replaceFirstChar { it.uppercase() }`|
  |`String.decapitalize()`|`String.replaceFirstChar { it.lowercase() }`|

* 对于 `Char` 函数：

  |**早期版本**|**1.5.0 中的替代方案**|
  | --- | --- |
  |`Char.toUpperCase()`|`Char.uppercaseChar(): Char`<br/>`Char.uppercase(): String`|
  |`Char.toLowerCase()`|`Char.lowercaseChar(): Char`<br/>`Char.lowercase(): String`|
  |`Char.toTitleCase()`|`Char.titlecaseChar(): Char`<br/>`Char.titlecase(): String`|

> Kotlin/JVM 还提供了显式接受 `Locale` 形参的 `uppercase()`、`lowercase()` 和 `titlecase()` 重载。
>
{style="note"}

旧 API 函数已标记为弃用，将在后续版本中移除。

文本处理函数的完整变更列表见 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/stdlib/locale-agnostic-case-conversions.md)。

### 字符到整数的转换 API 进入稳定阶段 {id=stable-char-to-integer-conversion-api}

从 Kotlin 1.5.0 开始，将字符转换为编码值或数字值的新函数已[稳定](components-stability.md)。这些函数取代了旧 API，后者很容易与字符串到整数的转换混淆。

新 API 通过更明确的命名消除了这种混淆，使代码行为一目了然。

此版本引入的 `Char` 转换函数按用途分为以下几组：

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

旧版转换 API 现已弃用，包括 `Number.toChar()` 及其各个实现（`Int.toChar()` 除外），以及 `Char.toInt()` 等将 `Char` 转换为数值类型的扩展函数。

[在 KEEP 提案中详细了解字符到整数的转换 API](https://github.com/Kotlin/KEEP/blob/master/proposals/stdlib/char-int-conversions.md)。

### Path API 进入稳定阶段 {id=stable-path-api}

包含 `java.nio.file.Path` 扩展的[实验性 Path API](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io.path/java.nio.file.-path/) 现已[稳定](components-stability.md)。

```kotlin
// construct path with the div (/) operator
val baseDir = Path("/base")
val subDir = baseDir / "subdirectory"

// list files in a directory
val kotlinFiles: List<Path> = Path("/home/user").listDirectoryEntries("*.kt")
```

[详细了解 Path API](whatsnew1420.md#extensions-for-java-nio-file-path)。

### 向下取整除法与 mod 运算符 {id=floored-division-and-the-mod-operator}

标准库新增了以下模运算相关操作：
* `floorDiv()` 返回[向下取整除法](https://en.wikipedia.org/wiki/Floor_and_ceiling_functions)的结果，适用于整数类型。
* `mod()` 返回向下取整除法的余数（即取模结果），适用于所有数值类型。

这些操作与已有的[整数除法](numbers.md#integer-division)和 [rem()](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-int/rem.html) 函数（或 `%` 运算符）看起来十分相似，但处理负数时行为有所不同：
* `a.floorDiv(b)` 将结果向下取整（朝更小的整数方向），而普通的 `/` 则将结果向零截断。
* `a.mod(b)` 等于 `a` 减去 `a.floorDiv(b) * b`。结果要么为零，要么与 `b` 同号，而 `a % b` 可能与 `b` 异号。

```kotlin
fun main() {
//sampleStart
    println("Floored division -5/3: ${(-5).floorDiv(3)}")
    println( "Modulus: ${(-5).mod(3)}")
    
    println("Truncated division -5/3: ${-5 / 3}")
    println( "Remainder: ${-5 % 3}")
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

### Duration API 变更 {id=duration-api-changes}

> Duration API 处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

实验性的 [Duration](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/) 类可以用不同的时间单位表示时长。在 1.5.0 中，Duration API 有以下变化：

* 内部表示从 `Double` 改为 `Long`，提高了精度。
* 新增 API，可将时长转换为以特定时间单位表示的 `Long` 值。原来使用 `Double` 值的 API 已弃用。例如，[`Duration.inWholeMinutes`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/in-whole-minutes.html) 以 `Long` 类型返回时长包含的整分钟数，取代了 `Duration.inMinutes`。
* 新增伴生对象函数，用于根据数值构造 `Duration`。例如，[`Duration.seconds(Int)`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/seconds.html) 创建表示整数秒数的 `Duration` 对象。`Int.seconds` 等旧扩展属性已弃用。

```kotlin
import kotlin.time.Duration
import kotlin.time.ExperimentalTime

@ExperimentalTime
fun main() {
//sampleStart
    val duration = Duration.milliseconds(120000)
    println("There are ${duration.inWholeSeconds} seconds in ${duration.inWholeMinutes} minutes")
//sampleEnd
}
```
{validate="false"}

### 多平台代码支持新的字符类别查询 API {id=new-api-for-getting-a-char-category-now-available-in-multiplatform-code}

Kotlin 1.5.0 为多平台项目引入了按 Unicode 标准查询字符类别的新 API。以下函数现在可以在所有平台及公共代码中使用。

判断字符是否为字母或数字的函数：
* [`Char.isDigit()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-digit.html)
* [`Char.isLetter()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-letter.html)
* [`Char.isLetterOrDigit()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-letter-or-digit.html)

```kotlin
fun main() {
//sampleStart
    val chars = listOf('a', '1', '+')
    val (letterOrDigitList, notLetterOrDigitList) = chars.partition { it.isLetterOrDigit() }
    println(letterOrDigitList) // [a, 1]
    println(notLetterOrDigitList) // [+]
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

检查字符大小写的函数：
* [`Char.isLowerCase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-lower-case.html)
* [`Char.isUpperCase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-upper-case.html)
* [`Char.isTitleCase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-title-case.html)

```kotlin
fun main() {
//sampleStart
    val chars = listOf('ǅ', 'ǈ', 'ǋ', 'ǲ', '1', 'A', 'a', '+')
    val (titleCases, notTitleCases) = chars.partition { it.isTitleCase() }
    println(titleCases) // [ǅ, ǈ, ǋ, ǲ]
    println(notTitleCases) // [1, A, a, +]
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

其他函数：
* [`Char.isDefined()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-defined.html)
* [`Char.isISOControl()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-i-s-o-control.html)

多平台项目现在还支持 [`Char.category`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/category.html) 属性及其返回类型，即枚举类 [`CharCategory`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-char-category/)。该枚举类表示 Unicode 标准定义的字符通用类别。

[详细了解字符](characters.md)。

### 新增集合函数 firstNotNullOf() {id=new-collections-function-firstnotnullof}

新函数 [`firstNotNullOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first-not-null-of.html) 和 [`firstNotNullOfOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first-not-null-of-or-null.html) 分别将 [`mapNotNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map-not-null.html) 与 [`first()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first.html) 或 [`firstOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/first-or-null.html) 结合起来。它们依次对原集合的元素应用自定义选择器函数，并返回第一个非空结果。如果不存在非空结果，`firstNotNullOf()` 会抛出异常，`firstNotNullOfOrNull()` 则返回 `null`。

```kotlin
fun main() {
//sampleStart
    val data = listOf("Kotlin", "1.5")
    println(data.firstNotNullOf(String::toDoubleOrNull))
    println(data.firstNotNullOfOrNull(String::toIntOrNull))
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

### String?.toBoolean() 的严格版本 {id=strict-version-of-string-toboolean}

以下两个新函数是现有 [String?.toBoolean()](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-boolean.html) 的严格版本，区分大小写：
* [`String.toBooleanStrict()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-boolean-strict.html) 在输入为 `"true"` 和 `"false"` 以外的字符串时抛出异常。
* [`String.toBooleanStrictOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-boolean-strict-or-null.html) 在输入为 `"true"` 和 `"false"` 以外的字符串时返回 `null`。

```kotlin
fun main() {
//sampleStart
    println("true".toBooleanStrict())
    println("1".toBooleanStrictOrNull())
    // println("1".toBooleanStrict()) // Exception
//sampleEnd    
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

## kotlin-test 库 {id=kotlin-test-library}
[kotlin-test](https://kotlinlang.org/api/latest/kotlin.test/) 库新增了以下特性：
* [简化多平台项目中测试依赖项的使用](#simplified-test-dependencies-usage-in-multiplatform-projects)
* [为 Kotlin/JVM 源码集自动选择测试框架](#automatic-selection-of-a-testing-framework-for-kotlin-jvm-source-sets)
* [断言函数更新](#assertion-function-updates)

### 简化多平台项目中测试依赖项的使用 {id=simplified-test-dependencies-usage-in-multiplatform-projects}

现在，只需在 `commonTest` 源码集中添加 `kotlin-test` 依赖项，Gradle 插件就会为各个测试源码集推断出相应的平台依赖项：
* JVM 源码集使用 `kotlin-test-junit`，参阅[为 Kotlin/JVM 源码集自动选择测试框架](#automatic-selection-of-a-testing-framework-for-kotlin-jvm-source-sets)。
* Kotlin/JS 源码集使用 `kotlin-test-js`。
* 公共源码集使用 `kotlin-test-common` 和 `kotlin-test-annotations-common`。
* Kotlin/Native 源码集无需额外构件。

此外，任何共享源码集或平台专用源码集都可以使用 `kotlin-test` 依赖项。

已有的显式声明依赖项的 kotlin-test 配置在 Gradle 和 Maven 中仍然有效。

详细了解[如何设置测试库依赖项](gradle-configure-project.md#set-dependencies-on-test-libraries)。

### 为 Kotlin/JVM 源码集自动选择测试框架 {id=automatic-selection-of-a-testing-framework-for-kotlin-jvm-source-sets}

Gradle 插件现在会自动选择测试框架并添加相应的依赖项。只需在公共源码集中添加 `kotlin-test` 依赖项即可。

Gradle 默认使用 JUnit 4。因此，`kotlin("test")` 依赖项会解析为 JUnit 4 对应的变体，即 `kotlin-test-junit`：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        val commonTest by getting {
            dependencies {
                implementation(kotlin("test")) // This brings the dependency
                                               // on JUnit 4 transitively
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        commonTest {
            dependencies {
                implementation kotlin("test") // This brings the dependency 
                                              // on JUnit 4 transitively
            }
        }
    }
}
```

</tab>
</tabs>

可以在测试任务中调用 [`useJUnitPlatform()`](https://docs.gradle.org/current/javadoc/org/gradle/api/tasks/testing/Test.html#useJUnitPlatform) 或 [`useTestNG()`](https://docs.gradle.org/current/javadoc/org/gradle/api/tasks/testing/Test.html#useTestNG) 来选择 JUnit 5 或 TestNG：

```groovy
tasks {
    test {
        // enable TestNG support
        useTestNG()
        // or
        // enable JUnit Platform (a.k.a. JUnit 5) support
        useJUnitPlatform()
    }
}
```

要禁用自动选择测试框架的功能，请在项目的 `gradle.properties` 中添加 `kotlin.test.infer.jvm.variant=false`。

详细了解[如何设置测试库依赖项](gradle-configure-project.md#set-dependencies-on-test-libraries)。

### 断言函数更新 {id=assertion-function-updates}

本次发布新增了一些断言函数，并改进了现有函数。

`kotlin-test` 库现在支持以下功能：

* **检查值的类型**

  可以使用新增的 `assertIs<T>` 和 `assertIsNot<T>` 检查值的类型：

  ```kotlin
  @Test
  fun testFunction() {
      val s: Any = "test"
      assertIs<String>(s)  // throws AssertionError mentioning the actual type of s if the assertion fails
      // can now print s.length because of contract in assertIs
      println("${s.length}")
  }
  ```

  由于类型擦除，`assertIs<List<String>>(value)` 只会检查 `value` 是否为 `List` 类型，无法检查列表元素的类型是否为 `String`。

* **比较数组、序列和任意可迭代对象的内容**

  新增了一组 `assertContentEquals()` 重载，用于比较未实现[结构相等性](equality.md#structural-equality)的各类集合的内容：

  ```kotlin
  @Test
  fun test() {
      val expectedArray = arrayOf(1, 2, 3)
      val actualArray = Array(3) { it + 1 }
      assertContentEquals(expectedArray, actualArray)
  }
  ```

* **为 `Double` 和 `Float` 新增 `assertEquals()` 与 `assertNotEquals()` 重载**

  新增的 `assertEquals()` 重载可以在指定的绝对误差范围内比较两个 `Double` 或 `Float` 数值。函数的第三个参数指定允许的绝对误差：

  ```kotlin
   @Test
  fun test() {
      val x = sin(PI)

      // precision parameter
      val tolerance = 0.000001

      assertEquals(0.0, x, tolerance)
  }
  ```

* **新增检查集合及其他对象所含内容的函数**

  现在可以使用 `assertContains()` 判断集合或其他对象是否包含指定内容。此函数适用于 Kotlin 集合，以及 `IntRange`、`String` 等支持 `contains()` 运算符的类型：

  ```kotlin
  @Test
  fun test() {
      val sampleList = listOf<String>("sample", "sample2")
      val sampleString = "sample"
      assertContains(sampleList, sampleString)  // element in collection
      assertContains(sampleString, "amp")       // substring in string
  }
  ```

* **`assertTrue()`、`assertFalse()` 和 `expect()` 现在是内联函数**

  这些函数现在支持内联，因此可以在传入的 lambda 表达式中调用[挂起函数](composing-suspending-functions.md)：

  ```kotlin
  @Test
  fun test() = runBlocking<Unit> {
      val deferred = async { "Kotlin is nice" }
      assertTrue("Kotlin substring should be present") {
          deferred.await() .contains("Kotlin")
      }
  }
  ```

## kotlinx 系列库 {id=kotlinx-libraries}

与 Kotlin 1.5.0 一同发布的还有以下 kotlinx 库的新版本：
* `kotlinx.coroutines` [1.5.0-RC](#coroutines-1-5-0-rc)
* `kotlinx.serialization` [1.2.1](#serialization-1-2-1)
* `kotlinx-datetime` [0.2.0](#datetime-0-2-0)

### 协程 1.5.0-RC {id=coroutines-1-5-0-rc}

`kotlinx.coroutines` [1.5.0-RC](https://github.com/Kotlin/kotlinx.coroutines/releases/tag/1.5.0-RC) 带来了以下更新：
* [新的通道 API](channels.md)
* 响应式集成进入稳定阶段
* 其他改进

从 Kotlin 1.5.0 开始，[实验性协程](whatsnew14.md#exclusion-of-the-deprecated-experimental-coroutines)已禁用，`-Xcoroutines=experimental` 标志也不再受支持。

详情请参阅[变更日志](https://github.com/Kotlin/kotlinx.coroutines/releases/tag/1.5.0-RC)和 [`kotlinx.coroutines` 1.5.0 发布公告](https://blog.jetbrains.com/kotlin/2021/05/kotlin-coroutines-1-5-0-released/)。

<video src="https://www.youtube.com/v/EVLnWOcR0is" title="kotlinx.coroutines 1.5.0"/>

### 序列化 1.2.1 {id=serialization-1-2-1}

`kotlinx.serialization` [1.2.1](https://github.com/Kotlin/kotlinx.serialization/releases/tag/v1.2.1) 带来了以下更新：
* 提升 JSON 序列化性能
* JSON 序列化支持多个名称
* 实验性支持从带有 `@Serializable` 注解的类生成 .proto 模式定义
* 其他改进

详情请参阅[变更日志](https://github.com/Kotlin/kotlinx.serialization/releases/tag/v1.2.1)和 [`kotlinx.serialization` 1.2.1 发布公告](https://blog.jetbrains.com/kotlin/2021/05/kotlinx-serialization-1-2-released/)。

<video src="https://www.youtube.com/v/698I_AH8h6s" title="kotlinx.serialization 1.2.1"/>

### 日期与时间 0.2.0 {id=datetime-0-2-0}

`kotlinx-datetime` [0.2.0](https://github.com/Kotlin/kotlinx-datetime/releases/tag/v0.2.0) 带来了以下更新：
* 日期时间对象支持 `@Serializable` 注解
* 规范化 `DateTimePeriod` 和 `DatePeriod` 的 API
* 其他改进

详情请参阅[变更日志](https://github.com/Kotlin/kotlinx-datetime/releases/tag/v0.2.0)和 [`kotlinx-datetime` 0.2.0 发布公告](https://blog.jetbrains.com/kotlin/2021/05/kotlinx-datetime-0-2-0-is-out/)。

## 迁移到 Kotlin 1.5.0 {id=migrating-to-kotlin-150}

Kotlin 插件 1.5.0 可用后，IntelliJ IDEA 和 Android Studio 会提示你更新插件。

要将现有项目迁移到 Kotlin 1.5.0，只需将 Kotlin 版本改为 `1.5.0`，然后重新导入 Gradle 或 Maven 项目。[了解如何更新到 Kotlin 1.5.0](releases.md#update-to-a-new-kotlin-version)。

要使用 Kotlin 1.5.0 创建新项目，请更新 Kotlin 插件，然后通过 **File** | **New** | **Project** 启动项目向导。

可以从 [GitHub 发布页面](https://github.com/JetBrains/kotlin/releases/tag/v1.5.0)下载新版命令行编译器。

Kotlin 1.5.0 是一个功能版本，可能引入不兼容的语言变更。详细列表请参阅 [Kotlin 1.5 兼容性指南](compatibility-guide-15.md)。
