[//]: # (title: Kotlin 2.5.0 新特性)

<show-structure depth="1"/>

<web-summary>阅读 Kotlin 2.5.0 版本说明，了解新增语言特性，以及标准库、JVM、Native、Wasm、JS、Gradle、BTA 和 Kotlin 编译器的更新。</web-summary>

_[发布日期：2026 年 12 月 2 日](releases.md#release-history)_

Kotlin 2.5.0 已发布，[Kotlin/Wasm 正式进入稳定阶段](#kotlin-wasm-is-stable)！主要变化如下：

* **语言**：[`only-syntax` 模式下按名称解构、未使用返回值检查器以及编译期常量的改进均已稳定](#stable-language-features)。
* **标准库**：[新增实验性函数，简化 `if` 表达式的常见写法](#new-functions-for-simplifying-common-patterns-with-if-expressions)，并[为 Unicode 码点提供实验性支持](#support-for-unicode-code-points)。
* **Kotlin/JVM**：[支持 Java 28](#kotlin-jvm)。
* **Kotlin/Native**：[Swift 导出进入 Beta 阶段，并提供新的 DSL](#swift-export-goes-beta-with-a-new-gradle-dsl)。
* **Kotlin Multiplatform**：
  [多平台库采用新的发布格式](#new-publication-format-for-kotlin-multiplatform-libraries)。
* **Kotlin/JS**：[支持 `es2020` 目标](#kotlin-js)。
* **Kotlin 编译器**：[编译 `klib` 时内联函数的行为更加一致](#consistent-cross-module-function-inlining-during-klib-compilation)。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 升级到 Kotlin 2.5.0 {id=update-to-kotlin-250}

最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 和 [Android Studio](https://developer.android.com/studio) 均内置最新版 Kotlin。

要升级到 Kotlin 2.5.0，请确保 IDE 已更新至最新版本，并在构建脚本中[将 Kotlin 版本改为](releases.md#update-to-a-new-kotlin-version) 2.5.0。

## 新增稳定特性 {id=new-stable-features}
<primary-label ref="stable"/>

以下特性在先前的 Kotlin 版本中以实验形式推出，现已在 Kotlin 2.5.0 中进入[稳定阶段](components-stability.md#stability-levels-explained)，使用时无需再选择加入：

* [Kotlin/Wasm 进入稳定阶段](#kotlin-wasm-is-stable)。
* [编译期常量的改进](properties.md#编译时常量)。
* [`@IntroducedAt` 注解](java-to-kotlin-interop.md#overloads-generation)，
  用于按版本为可选参数生成重载。
* [未使用返回值检查器](unused-return-value-checker.md)，现在默认以
  `check` 模式启用。
* [按名称解构](https://kotlinlang.org/docs/destructuring-declarations.html#name-based-destructuring)，适用于
  `only-syntax` 模式，该模式现已成为默认模式。
* [新增数学常量 TAU](#new-mathematical-constant-tau)。
* [新增 `KCallable.container` 属性](#retrieving-the-container-of-a-callable-member)。
* [新增 `ES2020` 目标](#new-es2020-target)。
* [新增声明 npm 依赖的 DSL](#new-dsl-for-declaring-npm-dependencies)。
* [新增用于 Gradle 的 Kotlin 设置插件](#new-kotlin-settings-plugin)。

## 尚未稳定的新特性 {id=new-experimental-features}
<primary-label ref="experimental-exp"/>

本次发布还提供以下尚未稳定的特性，涵盖 [Beta](components-stability.md#stability-levels-explained)、[Alpha](components-stability.md#stability-levels-explained) 和[实验性](components-stability.md#stability-levels-explained)三个级别：

* [Swift 导出进入 Beta 阶段，并提供新的 DSL](#swift-export-goes-beta-with-a-new-gradle-dsl)
* [SwiftPM 导入进入 Beta 阶段](#swiftpm-import-is-now-in-beta)
* [通过 Swift 导出生成 SwiftPM 包](#generating-swiftpm-packages-with-swift-export)
* [伴生扩展与伴生块](#companion-extensions-and-blocks)
* [完整值类](#full-value-classes)
* [改进结构类的相等性比较检查](#improved-checks-for-equality-comparisons-on-structural-classes)
* [新增函数，简化 `if` 表达式的常见写法](#new-functions-for-simplifying-common-patterns-with-if-expressions)
* [支持 Unicode 码点](#support-for-unicode-code-points)
* [支持不使用 webpack 的浏览器应用](#support-for-browser-applications-without-webpack)
* [新增 Kotlin/Wasm 浏览器测试 DSL](#new-dsl-for-browser-testing)
* [Kotlin Multiplatform 的新编译方案](#new-experimental-compilation-scheme-for-kotlin-multiplatform)
* [Kotlin Multiplatform 库的新发布格式](#new-publication-format-for-kotlin-multiplatform-libraries)
* [新的 Node.js 工具链供应机制](#new-node-js-toolchain-provisioning)
* [未使用返回值检查器的新 DSL 属性](#new-dsl-properties-for-the-unused-return-value-checker)

## 语言 {id=language}

Kotlin 2.5.0 将早期版本引入的多项语言特性提升至稳定阶段，还引入了实验性的伴生扩展、伴生块和完整值类。

### 稳定的语言特性 {id=stable-language-features}
<secondary-label ref="language"/>

Kotlin 2.3.0 至 2.4.0 引入了多项[实验性](components-stability.md#stability-levels-explained)语言特性。以下特性在本次发布中进入了[稳定阶段](components-stability.md#stability-levels-explained)：

* [编译期常量的改进](properties.md#编译时常量)。
* [`@IntroducedAt` 注解](java-to-kotlin-interop.md#overloads-generation)，
  用于按版本为可选参数生成重载。
* [未使用返回值检查器](unused-return-value-checker.md)，现在默认以
  `check` 模式启用。
* [按名称解构](https://kotlinlang.org/docs/destructuring-declarations.html#name-based-destructuring)，适用于
  `only-syntax` 模式，该模式现已成为默认模式。

  在此模式下，现有的解构语法 `val (x, y)` 仍然按位置解构，新语法
  `(val x, val y)` 则按名称解构。以下视频简要介绍了这项特性：

<video src="https://www.youtube.com/v/He8J34KHEY4" title="Kotlin 中的按名称解构"/>

### 伴生扩展与伴生块 {id=companion-extensions-and-blocks}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="language"/>

Kotlin 2.5.0 引入了伴生扩展和伴生块。

以前，如果想声明可以通过类型名访问的扩展、函数和属性，该类型必须定义伴生对象。伴生扩展和伴生块解除了这一限制，现在可以：

* 在顶层扩展声明中添加 `companion` 修饰符来声明伴生扩展，
  即使被扩展的类型没有声明伴生对象也可以。
* 在类或接口内的 `companion {}` 块中声明函数和属性，无需创建对象实例。
  在支持静态成员的平台上，编译器会将这些声明生成为静态成员。
  因此，在 JVM 上无需再为它们添加 `@JvmStatic` 注解。

以下示例将 `UnitX` 声明为伴生扩展，并在伴生块中声明 `Zero`：

```kotlin
// Declares UnitX as a companion extension
companion val Vector.UnitX get() = Vector(1.0, 0.0)

data class Vector(val x: Double, val y: Double) {
    companion {
        // Declares Zero in a companion block
        val Zero: Vector get() = Vector(0.0, 0.0)
    }
}

fun main() {
    println(Vector.UnitX)
    // Vector(x=1.0, y=0.0)

    println(Vector.Zero)
    // Vector(x=0.0, y=0.0)
}
```

有关设计的详细信息，请参阅该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0449-companions-block-extension.md)。你也可以阅读相关[博文](https://blog.jetbrains.com/kotlin/2026/09/the-companions-to-come/)。

伴生扩展和伴生块仍处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        // Enables companion blocks and extensions
        freeCompilerArgs.add("-Xcompanion-blocks-and-extensions")

        // Enables companion blocks
        // freeCompilerArgs.add("-Xcompanion-blocks")
    }
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <!-- Enables companion blocks and extensions -->
                    <arg>-Xcompanion-blocks-and-extensions</arg>

                    <!-- Enables companion blocks only -->
                    <!-- <arg>-Xcompanion-blocks</arg> -->
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-11968) 中提供反馈。

### 完整值类 {id=full-value-classes}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="language"/>

> 要了解完整值类及其与 JVM 上的
> [Project Valhalla](https://openjdk.org/projects/valhalla) 之间的关系，请参阅我们的
> [博文](https://blog.jetbrains.com/kotlin/2026/11/value-classes-in-kotlin-2-5-0-and-beyond/)。
>
{style="note"}

Kotlin 2.5.0 之前，[内联值类](inline-classes.md)只能将单个值包装为自定义类型。需要多个属性时，必须使用普通类或数据类。对于这些类，即使区分对象身份对该类型毫无意义，仍然可以通过引用区分包含相同数据的两个实例。这可能限制运行时优化，也可能使代码在没有必要的情况下依赖对象引用是否始终相同。

Kotlin 2.5.0 为完整值类引入了实验性支持。这类类型的值由各个属性共同决定，具体实例的身份无关紧要。例如，可以声明完整值类 `Complex`，用实部和虚部两个属性表示复数：

```kotlin
value class Complex(val real: Double, val imaginary: Double)
```

与数据类类似，编译器会自动为完整值类生成 `equals()`、`hashCode()` 和 `toString()` 函数。但两者还有以下区别：

* 不生成 `componentN()` 函数。可以改用
  [按名称解构](destructuring-declarations.md#name-based-destructuring)，无需选择加入。
* 不生成 `copy()` 函数。后续版本将支持使用 `copy vars` 代替。
  详情请参阅 [KT-44653](https://youtrack.jetbrains.com/issue/KT-44653)。

有关完整值类和数据类的更多区别，请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0454-better-immutability-value-classes-MFVC.md#multi-field-value-classes)。

#### 抽象值类 {id=abstract-value-classes}

完整值类也可以是抽象类。与[接口](interfaces.md)不同，抽象值类可以定义初始化逻辑，每次构造子类实例时都会执行这些逻辑。

例如，值类 `OrderedInterval` 的构造函数接受 `start` 和 `end` 两个参数。值类 `IntInterval` 将这两个值分别存储在 `start` 和 `end` 属性中。

```kotlin
sealed value class OrderedInterval<T : Comparable<T>> protected constructor(
    start: T,
    end: T,
) {
    init {
        require(start <= end)
    }
}

value class IntInterval(
    val start: Int,
    val end: Int
) : OrderedInterval<Int>(start, end)
```

详情请参阅 KEEP 提案中的[继承](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0454-better-immutability-value-classes-MFVC.md#mfvc-and-inheritance)一节。

#### 值对象 {id=value-objects}

你可以声明没有属性的完整值类。这类声明称为_值对象_，适合表示只有一个可能的值且没有对象标识的类型，如状态或标记。例如：

```kotlin
sealed interface UserResponse

value class UserFound(val user: User) : UserResponse
value object UserUnknown : UserResponse
```

详情请参阅 KEEP 提案中的[值对象](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0454-better-immutability-value-classes-MFVC.md#value-objects)一节。

#### 如何启用 {id=how-to-enable-full-value-classes}

此功能处于[实验性阶段](components-stability.md#stability-levels-explained)。如需选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xfull-value-classes")
    }
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xfull-value-classes</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

### 改进对结构类相等性比较的检查 {id=improved-checks-for-equality-comparisons-on-structural-classes}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="language"/>

Kotlin 2.5.0 增加了对数据类、数据对象、不可继承的值类和枚举类所参与的相等性比较的分析。这些类统称为_结构类_。

编译器会对这些类进行严格的相等性检查。如果根据操作数的已知类型可以确定 `==` 始终返回 `false` 或 `!=` 始终返回 `true`，编译器就会报告这类比较。这有助于发现诸如将向量与点进行比较之类的错误，即使两个类的属性完全相同：

```kotlin
data class Point(val x: Double, val y: Double) {
    companion object {
        val ZERO: Point = Point(0.0, 0.0)
    }
}

data class Vector(val x: Double, val y: Double)

fun normalize(v: Vector) {
    if (v == Point.ZERO) {
        // Diagnostic: this comparison is always false.
        // A Vector is being compared with a Point.
    }
    // ...
}
```

如需启用此功能，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xstrict-equality-for-structural-classes")
    }
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xstrict-equality-for-structural-classes</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

详情请参阅此功能的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0456-equals.md)。

## 标准库 {id=standard-library}

此版本的 Kotlin 标准库新增了可简化 `if` 表达式的实验性函数，还提供了对 Unicode 码点的实验性支持。

### 新增数学常量 TAU {id=new-mathematical-constant-tau}
<secondary-label ref="standard-library"/>

Kotlin 2.5.0 在 `kotlin.math` 包中引入了 `TAU` 常量。

`TAU` 是一个 `Double` 类型的编译期常量，表示圆的周长与半径之比，等于 `2 * PI`，约为 6.28319。由于一整圈为 `TAU` 弧度，因此可以用它表示一圈的任意比例。例如，四分之一圈为 `TAU / 4` 弧度。

使用 `TAU` 可以让一些数学表达式更易读，也省去了自行声明 `2 * PI` 常量的麻烦。

### 新增函数以简化常见的 `if` 表达式写法 {id=new-functions-for-simplifying-common-patterns-with-if-expressions}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

Kotlin 2.5.0 引入了新的标准库函数，你可以在返回 `Boolean` 值之前检查该值，也可以根据该值生成可空的结果。

以前，这些操作需要显式编写带 `else` 分支的 `if` 表达式。现在可以使用以下函数简化写法：

* `onTrue()` 在 `Boolean` 值为 `true` 时执行指定的代码块，并始终返回原始 `Boolean` 值。
* `onFalse()` 在 `Boolean` 值为 `false` 时执行指定的代码块，并始终返回原始 `Boolean` 值。
* `ifOrNull()` 在 `Boolean` 值为 `true` 时执行指定的代码块并返回其结果，
  在值为 `false` 时直接返回 `null`，不执行代码块。

这些函数处于[实验性阶段](components-stability.md#stability-levels-explained)，需要使用 `@OptIn(ExperimentalStdlibApi::class)` 注解或 `-opt-in=kotlin.ExperimentalStdlibApi` 编译器选项选择加入。

以下示例展示了这些函数的用法：

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
    val tags = mutableSetOf("kotlin", "jvm")

    // Uses the onTrue() function to print a message when add() returns true
    val added = tags.add("wasm").onTrue {
        println("Tag added")
    }
    println(added)
    // Tag added
    // true

    // Uses the onFalse() function to print a message when remove() returns false
    val removed = tags.remove("native").onFalse {
        println("Tag not found")
    }
    println(removed)
    // Tag not found
    // false

    // Uses the ifOrNull() function to return a message when "wasm" is in tags
    val message = ifOrNull("wasm" in tags) {
        "Wasm tag is available"
    }
    println(message)
    // Wasm tag is available
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.5.0" validate="false"}

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-6938) 中提交反馈。

### 支持 Unicode 码点 {id=support-for-unicode-code-points}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

Kotlin 2.5.0 在 `kotlin.text.unicode` 包中引入了内联值类 `CodePoint` 及相关 API，让你可以跨平台处理 Unicode 码点。

在 Kotlin 中，一个 `Char` 表示一个 UTF-16 码元。然而，有些 Unicode 码点需要两个 `Char` 值来表示，这两个值称为代理对。如果程序将字符串视为 `Char` 序列进行遍历，就会把代理对的两部分当作两个独立的元素处理。

值类 `CodePoint` 表示一个 Unicode 码点，其底层类型为 `Int`，用于存储码点的整数值。通过该类，你可以获取表示该码点所需的 UTF-16 码元数、码点所属的 Unicode 类别，以及它是否为字母、数字或空白字符等信息。

使用新 API，你可以统计和遍历码点、转换大小写，以及在文本中追加、插入、替换或删除码点。你还可以比较码点、执行算术运算、创建区间，以及双向遍历文本。文本 API 仍使用 UTF-16 码元偏移量表示位置。

这些 API 处于[实验性阶段](components-stability.md#stability-levels-explained)，需要使用 `@OptIn(ExperimentalUnicodeApi::class)` 注解或 `-opt-in=kotlin.text.unicode.ExperimentalUnicodeApi` 编译器选项选择加入。

详情请参阅此功能的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/stdlib/KEEP-0400-unicode-codepoints.md)。

## Kotlin/JVM {id=kotlin-jvm}
<secondary-label ref="jvm"/>

Kotlin 2.5.0 新增了对 Java 28 字节码的支持，还引入了 `container` 属性，用于获取声明可调用成员的容器。

### 获取可调用成员所在的容器 {id=retrieving-the-container-of-a-callable-member}
<secondary-label ref="jvm"/>

以前，没有公开的 API 可以通过属性引用或函数引用获取声明该成员的类。对于普通成员，只能将引用强制转换为内部类的实例，例如 `((callable as PropertyReference1Impl).owner as ClassReference).jClass.kotlin`。对于在 `companion` 块中声明的成员，则无法获取其容器。

Kotlin 2.5.0 为 [`KCallable`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-callable/) 接口新增了 `container` 属性，让你可以直接获取声明任意 `KProperty` 或 `KFunction` 的容器：

```kotlin
import kotlin.reflect.*

class Person(val name: String)

fun main() {
    val person = Person("John")
    inspect(person::name) // "Person's name is John"
}

fun inspect(p: KProperty0<*>) {
    val container = (p.container as? KClass<*>)?.simpleName?.let { "$it's " }
    println("${container ?: ""}${p.name} is ${p.get()}")
}
```

对于类、接口或对象的成员，该属性返回相应的 `KClass`。对于顶层声明，它返回文件类。对于局部函数和局部委托属性，它返回 `null`。

## Kotlin Multiplatform

在 Kotlin 2.5.0 中，SwiftPM 导入功能已进入 Beta 阶段。此版本还引入了 Kotlin Multiplatform 的实验性编译方案，以及一种可以显著减小多平台库发布体积的新发布格式。

### SwiftPM 导入功能进入 Beta 阶段 {id=swiftpm-import-is-now-in-beta}
<primary-label ref="beta"/>
<secondary-label ref="multiplatform"/>

[向 Kotlin Multiplatform 项目添加 SwiftPM 依赖项](https://kotlinlang.org/docs/multiplatform/multiplatform-spm-import.html)的机制现已进入 Beta 阶段。你可以借此集成 Firebase 或 Google Maps 等常用的 iOS 原生 SDK，还可以发布依赖 Swift 包的 KMP 库。

接下来，我们会着手稳定此功能并处理用户反馈。如果遇到问题，请在 [YouTrack](https://kotl.in/issue) 中报告，或在 [Slack 专用频道](https://kotlinlang.slack.com/archives/C09TW68099C)中寻求帮助。

### Kotlin Multiplatform 新增实验性编译方案 {id=new-experimental-compilation-scheme-for-kotlin-multiplatform}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="multiplatform"/>

Kotlin 2.5.0 为 Kotlin Multiplatform（KMP）引入了实验性编译方案，让编译器与 IDE 处理通用源码集的方式更加一致。此变更可以避免通用代码中的引用被意外解析为平台专属声明，提高重载决议和类型推断的一致性，还让我们能够为通用源码集实现增量编译。有关 KMP 独立编译及其试用方法的更多信息，请参阅我们的[博文](https://blog.jetbrains.com/kotlin/2026/09/a-more-reliable-compilation-scheme-for-kotlin-multiplatform-modules/)。

### Kotlin Multiplatform 库的新发布格式 {id=new-publication-format-for-kotlin-multiplatform-libraries}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="multiplatform"/>

Kotlin 2.5.0 为 Kotlin Multiplatform 库引入了新的发布格式，可以显著减小库的发布体积。新格式将各平台的制品（JVM 和 Android 除外）打包为单个 `.kar` 归档文件，即经过 XZ 二次压缩的 ZIP 归档文件。

这一变更旨在应对 Maven Central 近期引入的[发布体积限制](https://central.sonatype.org/publish/maven-central-publishing-limits/)。采用新格式后，添加目标不再产生新文件，因此发布体积不会显著增加。在某些情况下，整个项目的发布体积甚至比以前单个目标的发布体积还小。例如，[cryptography-kotlin](https://github.com/whyoleg/cryptography-kotlin) 库整个多模块项目的发布制品从 7,539 个文件、91 MB 减少到 1,036 个文件、23 MB。

如需为特定模块启用新格式，请在该模块的构建脚本中进行以下配置：

```kotlin
kotlin {
    publishing {
        publicationFormat.set(KotlinPublicationFormat.KOTLIN_ARCHIVE)
    }
}
```

也可以将以下属性添加到 `gradle.properties` 文件中，为项目的所有模块启用新格式：

```properties
kotlin.publicationFormat=KOTLIN_ARCHIVE
```

虽然使用新格式发布制品仍处于[实验性阶段](components-stability.md#stability-levels-explained)，但所有项目均已支持使用这种制品。这一变更仅涉及库作者，对应用开发者没有影响。

欢迎在 [YouTrack](https://kotl.in/issue) 中提交反馈和报告问题。

### 为 JVM 目标增量编译通用代码 {id=incremental-compilation-of-common-code-for-jvm-targets}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="multiplatform"/>

Kotlin 2.5.0 引入了实验性功能，支持在同一模块内增量编译面向 JVM 目标的通用代码。

以前，在包含 JVM 或 Android 目标的多平台模块中更改通用代码时，Gradle 会以非增量方式重新编译整个模块。这是因为增量编译期间，`commonMain` 可能错误地访问到 `jvmMain` 等平台源码集中的声明，导致增量构建与全新构建的结果不同。

现在，编译器会跟踪每个声明来自哪个源码集。更改通用代码时，编译器只会重新编译受影响的文件，平台专属声明对通用代码仍然不可见。因此，增量构建既能保持较快的速度，又能获得与全新构建一致的结果。

如需试用，请将以下属性添加到 `gradle.properties` 文件中：

```properties
kotlin.jvm.enableIncrementalCompilationOfCommonSources=true
```

对于 JVM 和 Android 目标，此功能会在通用代码发生变化的模块内增量重新编译受影响的文件。如果更改还影响到依赖该模块的其他模块，[新的实验性编译方案](#new-experimental-compilation-scheme-for-kotlin-multiplatform)会确保增量重新编译的结果正确。

欢迎在 [YouTrack](https://kotl.in/issue) 中提交反馈。

## Kotlin/Native

Kotlin 2.5.0 新增了对 Xcode 27 的支持。Swift 导出功能进入 Beta 阶段，并引入了新的 Gradle DSL 和 SwiftPM 包生成功能。

### 支持 Xcode 27 及原生目标支持方面的变化 {id=support-for-xcode-27-and-changes-to-native-target-support}
<secondary-label ref="native"/>

从 Kotlin 2.5.0 开始，Kotlin/Native 编译器支持 Xcode 最新的稳定主版本 Xcode 27.0。

现在你可以更新 Xcode，使用最新 API 继续为 Apple 操作系统开发 Kotlin 项目。

由于 Apple 在最新版本的 Xcode 中不再支持 32 位 watchOS 目标，Kotlin/Native 目标 `watchosArm32` 的弃用级别也随之提升为错误。

本次发布还继续推进旧版 Intel 芯片 Apple 设备目标 `macosX64`、`tvosX64` 和 `watchosX64` 的弃用流程。编译器现在会在处理这些目标时报错。

详情请参阅 [Kotlin/Native 目标支持](native-target-support.md)。

### Swift 导出进入 Beta 阶段并引入新的 Gradle DSL {id=swift-export-goes-beta-with-a-new-gradle-dsl}
<primary-label ref="beta"/>
<secondary-label ref="native"/>

在 Kotlin 2.5.0 中，Swift 导出进入 [Beta 阶段](components-stability.md#stability-levels-explained)，并引入了更易用的 Gradle DSL。新 DSL 减少了重复代码，提高了配置的复用率，让你可以更轻松地将 Kotlin 代码公开给 Swift。

主要变更如下：

| 功能 | 之前 | 现在 |
|---------------------------------|-----------------------------------------------------------------|-------------------------------------------------------|
| 入口 | `swiftExport {}` | `export { swift {} }` |
| 包名折叠规则属性 | `flattenPackage = "com.example.sandbox"` | `rootPackage = "com.example.sandbox"` |
| 导出已声明的依赖项 | `export(project(":subproject")) {}` | 自动导出，无需显式调用 `export()` |
| 覆盖依赖项配置 | `export(libs.utils) {}` | `xcodeIntegration { configure(libs.utils) {} }` |
| 编译器参数 | `configure { freeCompilerArgs.add("-Xexpect-actual-classes") }` | 已移除 |

以下是使用新 Swift 导出 DSL 的完整构建配置：

```kotlin
// subproject/build.gradle.kts
kotlin {

    iosArm64()
    iosSimulatorArm64()

    // This configuration is used when exporting ":subproject"
    // as a dependency of ":shared"
    export {
        swift {
            // Set the root module name
            moduleName = "Subproject"

            // Set the collapse rule
            // Removes package prefix from generated Swift code
            rootPackage = "com.subproject.library"
        }
    }
}

// shared/build.gradle.kts
kotlin {

    iosArm64()
    iosSimulatorArm64()

    export {
        swift {
            // Sets the root module name
            moduleName = "Shared"

            // Sets the collapse rule
            // Removes package prefix from generated Swift code
            rootPackage = "com.example.sandbox"

            // Enables Xcode integration for this module
            xcodeIntegration {
                // Configures external module export
                configure(libs.utils) {
                    // Optional: overrides the exported module name
                    moduleName = "Utils"
                    // Optional: overrides the collapse rule of the exported dependency
                    rootPackage = "com.example.utils"
                }
            }
        }
    }

    sourceSets {
        commonMain {
            dependencies {
                // These dependencies are automatically
                // included in Swift export
                api(project(":subproject"))
                api(libs.utils)
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="完整的 DSL 示例"}

此外，Swift 导出配置现在可以随库一起发布。如果库作者提供了用于覆盖默认值的选项，Gradle 会在执行 Swift 导出时自动读取并应用这些选项。

如果遇到问题，请在 [YouTrack](https://kotl.in/issue) 中报告，或[申请邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)加入 Slack 的 [#swift-export](https://kotlinlang.slack.com/archives/C073GUW6WN9) 频道。

### 使用 Swift 导出生成 SwiftPM 包 {id=generating-swiftpm-packages-with-swift-export}
<primary-label ref="beta"/>
<secondary-label ref="native"/>

在 Kotlin 2.5.0 中，除了直接集成，你还可以配置 Swift 导出，生成可供 Apple 平台（iOS、macOS 等）原生应用使用的自包含 Swift 包。请注意，**导入** Swift 包的项目暂时无法使用此机制。我们计划在 Kotlin 2.5.20 中为这类项目提供支持。详情请参阅 [KT-90005](https://youtrack.jetbrains.com/issue/KT-90005)。

如需启用 Swift 包生成功能，请在构建脚本中使用 `export.swift.swiftPackageIntegration` DSL。详情请参阅 [Swift 导出文档](native-swift-export-setup.md#swift-package-generation)。

## Kotlin/Wasm

从 Kotlin 2.5.0 开始，Kotlin/Wasm 已进入稳定阶段。此版本还减小了挂起 lambda 表达式生成的二进制文件的体积，支持在不使用 webpack 的情况下构建浏览器应用，并将新的浏览器测试 DSL 扩展到了 `wasmJs` 目标。

### Kotlin/Wasm 正式稳定 {id=kotlin-wasm-is-stable}
<secondary-label ref="wasm"/>

从 Kotlin 2.5.0 开始，Kotlin/Wasm 已进入[稳定阶段](components-stability.md#stability-levels-explained)，可以用于生产环境。

与 Beta 版相比，稳定版 Kotlin/Wasm 生成的二进制文件更小，应用加载速度更快。Kotlin/Wasm 的语义也与其他 Kotlin 目标保持一致，确保同一份代码在不同平台上运行时行为一致。

稳定版 Kotlin/Wasm API 遵循 [Kotlin 兼容性规则](kotlin-evolution-principles.md#incompatible-changes)。如果必须引入破坏性变更，我们会提供平滑的迁移途径，让你有时间更新代码。此次稳定化的范围不包括[与 JavaScript 的互操作](wasm-js-interop.md)、[对 WebAssembly 组件模型的支持](wasm-overview.md#webassembly-component-model)，以及用于通用 WebAssembly 互操作的 [`@WasmImport` 和 `@WasmExport` 注解](wasm-faq.md#how-can-i-import-and-export-functions-directly-between-wasm-modules)。这些功能仍在演进，未来版本可能会有所变化。

入门时，你可以尝试[使用 Compose Multiplatform 构建 Web 应用](wasm-get-started.md)或[使用 WASI 运行 Kotlin/Wasm 应用](wasm-wasi.md)。欢迎在 [Slack 的 #webassembly 频道](https://kotlinlang.slack.com/archives/CDFP59223)中分享反馈，或在 [YouTrack](https://kotl.in/issue) 中报告问题。

### 减小挂起 lambda 表达式生成的二进制文件的体积 {id=reduced-binary-size-for-suspend-lambdas}
<secondary-label ref="wasm"/>

Kotlin 2.5.0 将 [lambda 表达式共享类](whatsnew2420.md#reduced-binary-size-for-lambdas-and-functional-interfaces)的机制扩展到了挂起 lambda 表达式。编译器现在会为结构相同的挂起 lambda 表达式复用同一个类，无需为每个表达式单独生成类。这样一来，部署的 Kotlin/Wasm 应用的二进制文件体积平均可减小 3%～4%。

由于此变更引入了更多动态调用，因此可能会影响运行时性能。如果遇到问题，请在我们的[问题跟踪器](https://youtrack.jetbrains.com/issue/KT-87125)中报告。

### 支持在不使用 webpack 的情况下构建浏览器应用 {id=support-for-browser-applications-without-webpack}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="wasm"/>

以前，Kotlin/Wasm 的 `browser {}` 环境使用 webpack 打包待分发的应用，并通过开发服务器运行应用。webpack 的主要用途是打包 npm 依赖项，但 Kotlin/Wasm 应用通常只有少量 npm 依赖项。你可能也更愿意使用其他打包工具或自己的配置。

Kotlin 2.5.0 引入了另一种基于 ES 模块和[导入映射](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/script/type/importmap)的模式。分发任务会将编译后的文件和 npm 依赖项复制到专用目录，并生成导入映射。你可以直接部署生成的内容，也可以使用任意打包工具进一步处理。如需启用此模式，请将以下内容添加到构建文件中：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalWasmDsl
import org.jetbrains.kotlin.gradle.dsl.KotlinBrowserBundler

kotlin {
    @OptIn(ExperimentalWasmDsl::class)
    wasmJs {
        browser(bundler = KotlinBrowserBundler.NONE)
    }
}
```

默认配置仍然使用 webpack，现有构建不受影响。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-87136) 中提交反馈。

### 新的浏览器测试 DSL {id=new-dsl-for-browser-testing}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="wasm"/>

Kotlin 2.4.20 为 Kotlin/JS 引入了[实验性浏览器测试 DSL](whatsnew2420.md#a-new-dsl-for-browser-testing)，用于替代已弃用的 Karma 测试运行器。Kotlin 2.5.0 为 `wasmJs` 目标启用了同一套 DSL。

以前，在浏览器中运行 Kotlin/Wasm 测试只能使用 Karma。使用新 DSL 时，Kotlin Gradle 插件会通过 [Playwright](https://playwright.dev/) 驱动浏览器并管理浏览器发行版，支持 Chromium、Firefox 和 WebKit（Safari）浏览器引擎。你无需手动安装浏览器。

如需试用新的浏览器测试 DSL，请在 `wasmJs {}` 和 `js {}` 目标的 `browser {}` 块中添加 `test {}` 块，并使用 `@OptIn(ExperimentalJsTestDsl::class)` 注解选择加入：

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.ExperimentalJsTestDsl
import kotlin.time.Duration.Companion.seconds

kotlin {
    wasmJs {
        browser {
            @OptIn(ExperimentalJsTestDsl::class)
            test {
                // Configures the timeout for all browser runners
                timeout = 30.seconds

                // Runs browsers in headless mode only in CI
                headless = providers
                    .environmentVariable("CI")
                    .map { it.toBoolean() }
                    .orElse(false)

                // Enables browser runners
                chromium()
                firefox()
                webkit()
            }
        }
    }
}
```

同一目标中不能同时使用新的 `test {}` 块和 `testTask { useKarma { } }` 块。迁移时，请移除 Karma 配置并启用相应的浏览器运行器。详情请参阅[在浏览器中运行 Kotlin/Wasm 代码的测试](wasm-run-tests.md)。

新的浏览器测试 DSL 正在积极开发中。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-87082) 中提交反馈。

## Kotlin/JS {id=kotlin-js}

Kotlin 2.5.0 新增了 `es2020` 编译目标、用于声明 npm 依赖项的新 DSL 和新的 TypeScript 生成方案，还改进了 Node.js 工具链。

### 新增 ES2020 目标 {id=new-es2020-target}
<secondary-label ref="js"/>

Kotlin 2.5.0 为 Kotlin/JS 编译器和 Gradle 插件新增了 `es2020` 目标。以前只有 `es5` 和 `es2015` 两个目标，面向 ES2015 时，需要单独启用对 `BigInt` 等较新 JavaScript 特性的支持。面向 ES2020 时，无需额外配置即可使用截至 ECMAScript 2020 的所有受支持的 JavaScript 特性，包括 `BigInt`。

如需启用新目标，请在 `compilerOptions {}` 块中将 `target` 设为 `es2020`：

```kotlin
kotlin {
    js {
        compilerOptions {
            target.set("es2020")
        }
    }
}
```

### 用于声明 npm 依赖项的新 DSL {id=new-dsl-for-declaring-npm-dependencies}
<secondary-label ref="js"/>

Kotlin 2.5.0 引入了可直接声明 npm 依赖项的专用 DSL，并支持延迟指定版本和本地包。

除了改善使用体验，新 DSL 还让插件摆脱了对已弃用的 Gradle 内部 API 的依赖，进一步减少了不必要的配置，并为 Kotlin/JS 和 Kotlin/Wasm 项目支持 [Gradle 项目隔离](https://docs.gradle.org/current/userguide/isolated_projects.html)奠定了基础。

以前，你需要像处理 Maven 依赖项一样，将 `npm()` 函数创建的依赖项传给 Gradle 配置，例如 `implementation(npm("cowsay", "^1.0.0"))`。Gradle 配置专为发布到 Maven 仓库的依赖项设计，因此 Gradle 不知道如何处理 npm 包。以前需要借助 Gradle 内部 API 才能支持这些包，而且配置类型不起作用，`implementation`、`api`、`compileOnly` 和 `runtimeOnly` 的行为完全相同。采用新 DSL 后，npm 依赖项的解析不再依赖 Gradle 配置。

新 DSL 允许你直接在源码集的 `dependencies {}` 块中声明 npm 依赖项。调用哪个函数决定了依赖项会写入生成的 `package.json` 文件中的哪个字段：

```kotlin
kotlin {
    sourceSets {
        jsMain.dependencies {
            // Goes to dependencies in package.json
            npm("lodash", "^4.17.21")
            // Goes to devDependencies in package.json
            npmDev("webpack-bundle-analyzer", "^4.10.2")
        }
    }
}
```

现在，将 npm 依赖项添加到 Gradle 配置会触发弃用警告，IDE 会提供快速修复操作，帮你移除外层配置。为了保持命名一致，其他 `package.json` 字段对应的函数也已重命名：

| 已弃用的函数 | 新函数 | 说明 |
|----------------------------|----------------------|------------------------------------------|
| `devNpm()`               | `npmDev()`      |                                          |
| `optionalNpm()`     | `npmOptional()` |                                          |
| `peerNpm()` | `npmPeer()` | 不支持基于文件的依赖项。 |

新函数还接受 `Provider<String>` 类型的版本。对于本地包，`npm()`、`npmDev()` 和 `npmOptional()` 函数接受 `File` 类型的位置参数。

例如，你可以使用 Gradle 版本目录管理 npm 依赖项的版本：

```kotlin
kotlin {
    sourceSets {
        jsMain {
            dependencies {
                npm("my-design-system", file("local-packages/my-design-system"))
                npmDev("webpack-bundle-analyzer", providers.gradleProperty("bundleAnalyzerVersion"))
            }
        }
    }
}
```

现在，每次编译都会收集所用的所有源码集（如 `commonMain`、`webMain` 和 `jsMain`）中的 npm 声明。由于同一个包在 `package.json` 的每个字段中只能出现一次，插件会按以下方式合并重复声明：

* 完全相同的声明只保留一份。
* `file:`、`git:` 或 tarball 的 URL 等位置说明符无法合并，因此插件会在一条诊断消息中
  列出所有冲突及对应的源码集。

详情请参阅 [npm 依赖项](js-project-setup.md#npm-dependencies)。

### 更新默认的 Node.js 版本 {id=new-default-nodejs-version}
<secondary-label ref="js"/>

对于 Kotlin/JS 项目，Kotlin Gradle 插件会自动在主机上下载并安装 Node.js 环境。此前，插件默认使用 Node.js 24.16.0。该版本内置了受[证书安全事件](https://emudhra.com/en/post/certificate-security-incident)影响的 eMudhra 根证书，导致构建过程信任了已失陷的证书。

从 Kotlin 2.5.0 开始，插件默认使用 Node.js 24.22.1，该版本已移除受影响的证书。更新到 Kotlin 2.5.0 后，项目会自动采用新的默认版本，无需其他更改。

如果需要其他版本的 Node.js，仍然可以为子项目或整个项目[显式指定版本](js-project-setup.md#change-node-js-version)。

### 新的 Node.js 工具链配置机制 {id=new-node-js-toolchain-provisioning}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="js"/>

Kotlin 2.5.0 引入了 Node.js 工具链，为 Kotlin Gradle 插件提供了下载和安装 Node.js 的新方式。工具链在整个构建共用的 Gradle 构建服务中运行，该服务会：

* 直接从 [Node.js 官方网站](https://nodejs.org/dist)下载 Node.js 发行版，
  无需配置 Gradle 仓库。
* 将发行版安装到 Kotlin 用户主目录下，默认安装位置为 `~/.kotlin/toolchains/nodejs`。
  每个平台的每个版本只下载一次。同一台计算机上的所有构建都会复用同一份发行版，
  包括并行运行的构建。
* 仅在任务需要 Node.js 可执行文件时执行安装。

以前，插件通过根项目配置 Node.js。子项目在配置阶段使用它，而插件会临时添加一个专用的 Ivy 仓库，将发行版作为依赖项解析后再移除该仓库。这种设计会破坏项目隔离，还会与集中式仓库声明冲突。

#### 启用 Node.js 工具链 {id=enable-the-nodejs-toolchain}

如需启用 Node.js 工具链，请在 `settings.gradle.kts` 文件中应用 `org.jetbrains.kotlin.ecosystem` 设置插件，并显式注册工具链服务。

由于 Node.js 工具链 DSL 处于[实验性阶段](components-stability.md#stability-levels-explained)，请使用 `@OptIn(ExperimentalNodeJsToolchainDsl::class)` 选择加入：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalNodeJsToolchainDsl

plugins {
    id("org.jetbrains.kotlin.ecosystem") version "2.5.0"
}

@OptIn(ExperimentalNodeJsToolchainDsl::class)
kotlin {
    toolchainManagement {
        nodeJs {
            toolchainService { } // enables the default download-based service
        }
    }
}
```

如需从自定义镜像下载 Node.js，请配置 `downloadBaseUrl` 属性：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalNodeJsToolchainDsl

@OptIn(ExperimentalNodeJsToolchainDsl::class)
kotlin {
    toolchainManagement {
        nodeJs {
            toolchainService {
                downloadBaseUrl = "https://my.mirror.example.com/nodejs/dist"
            }
        }
    }
}
```

如需使用主机上已安装的 Node.js 实例（例如在离线构建中），请改用预装服务。如果没有显式指定路径，插件会使用 `PATH` 中的 `node`：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalNodeJsToolchainDsl
import org.jetbrains.kotlin.gradle.dsl.toolchain.nodejs.PreInstalledNodeJsToolchainService

@OptIn(ExperimentalNodeJsToolchainDsl::class)
kotlin {
    toolchainManagement {
        nodeJs {
            toolchainService(PreInstalledNodeJsToolchainService::class) {
                nodeJsExecutable = "/usr/local/bin/node"
            }
        }
    }
}
```

工具链只能在构建级别配置，因此子项目无法声明相互冲突的工具链选项。如果以前为了在 `repositoriesMode = PREFER_SETTINGS` 下解决此问题而手动声明了 Ivy 仓库，现在可以移除该声明。

在启用工具链前，项目会继续沿用原有的根项目配置。`NodeJsEnvSpec` 的设置（如 `version` 和 `download = false`）对 Kotlin/JS 和 Kotlin/Wasm 目标仍然有效。

#### 选择 Node.js 版本 {id=select-a-nodejs-version}

Kotlin 2.5.0 新增了 Gradle 属性 `kotlin.defaultNodeJsVersion`，可以更改 Node.js 工具链和原有根项目配置使用的默认 Node.js 版本：

```properties
kotlin.defaultNodeJsVersion=24.22.1
```

Node.js 工具链目前会忽略 `NodeJsEnvSpec.version` 设置，原有机制仍支持该设置。我们计划在未来版本中允许按操作选择 Node.js 版本。例如，解析 npm 依赖项时使用一个版本，运行测试时使用另一个版本。

详情请参阅 [Node.js 工具链配置](js-project-setup.md#node-js-toolchain-provisioning)。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-88882) 中提交反馈。

### 为实现挂起函数接口的类新增诊断 {id=new-diagnostic-for-implementing-suspend-function-interfaces}
<secondary-label ref="js"/>

在 Kotlin/JS 中，类可以实现挂起函数接口：

```kotlin
class BackgroundTask : suspend () -> Unit {
    override suspend fun invoke() {
        println("Running")
    }
}
```

这类代码可以成功编译，但 JavaScript 对它的支持并不完整。如果将实例向上转型为挂起函数接口，JavaScript 会将该值视为普通函数，调用时会在运行时抛出 `TypeError`：

```kotlin
suspend fun execute(task: suspend () -> Unit) {
    // Throws TypeError: task is not a function
    task()
}

suspend fun main() {
    // Upcasts BackgroundTask to suspend () -> Unit
    execute(BackgroundTask())
}
```

为了让开发者在编译期就能发现这一限制，Kotlin 2.5.0 新增了一项诊断，对每个实现挂起函数接口的 Kotlin/JS 类发出警告。

不过，如果不将实例转换为挂起函数接口，直接调用实例是合法的，且行为符合预期：

```kotlin
suspend fun main() {
    val task = BackgroundTask()
    task.invoke()  // Works correctly
    task()         // Works correctly
}
```

由于编译器会对所有类似情况报告此诊断，如果确定自己的代码不涉及类型转换，就可以抑制该警告：

```kotlin
@Suppress("IMPLEMENTING_SUSPEND_FUNCTION_INTERFACE")
class BackgroundTask : suspend () -> Unit {
    override suspend fun invoke() {
        println("Running")
    }
}
```

否则，请改用带有常规方法的普通类或挂起 lambda 表达式。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-64821) 中提交反馈。

### 新的 TypeScript 生成方案 {id=new-typescript-generation-schema}
<secondary-label ref="js"/>

在 Kotlin 2.5.0 中，我们重新设计了 TypeScript 的生成方式。现在，生成声明的工作由独立的 Analysis API 完成，不再由 JS IR 编译器直接处理。这一变更让我们得以引入两项新功能：

* [将 Kotlin 类型别名导出到 TypeScript](#export-kotlin-type-aliases-to-typescript)
* [将 KDoc 注释导出到 TypeScript 声明文件](#export-of-kdoc-comments-to-typescript-declaration-files)

新的 TypeScript 生成方案默认启用。如果遇到问题，可以将以下内容添加到 `gradle.properties` 文件中来禁用它：

```properties
kotlin.js.generateRichTypeScriptDeclarations=false
```

禁用新的 TypeScript 生成方案后，将无法导出 KDoc 和类型别名。

#### 将 Kotlin 类型别名导出到 TypeScript {id=export-kotlin-type-aliases-to-typescript}
<primary-label ref="experimental-general"/>
<secondary-label ref="js"/>

现在，只要[类型别名](type-aliases.md)指向的类型可以导出，你就可以使用 [`@JsExport`](js-to-kotlin-interop.md#jsexport-annotation) 注解标记该别名。编译器会生成相应的 TypeScript 类型别名，这样你就可以在 Kotlin 和 TypeScript 中使用相同的简称，无需反复写出冗长的底层类型：

```kotlin
// Kotlin
@JsExport
class Product(val id: String, val title: String)

@JsExport
typealias Catalog = Array<Product>

@JsExport
fun firstProduct(catalog: Catalog): Product = catalog.first()
```

生成的声明文件会保留 `Catalog` 这个名称：

```typescript
// TypeScript
declare type Catalog = Array<Product>;
declare function firstProduct(catalog: Catalog): Product;
```

详情请参阅 [`@JsExport` 注解](js-to-kotlin-interop.md#jsexport-annotation)。

#### 将 KDoc 注释导出到 TypeScript 声明文件 {id=export-of-kdoc-comments-to-typescript-declaration-files}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="js"/>

Kotlin 2.5.0 新增了一个选项，可以将已导出的 Kotlin 声明中的 [KDoc](kotlin-doc.md) 注释复制到生成的 `.d.ts` 声明文件中。

以前，生成声明文件时会丢失所有文档注释，因此导出的 API 在 TypeScript 中没有任何说明。启用新选项后，使用该库的 TypeScript 用户可以在 IDE 中看到与 Kotlin 用户相同的描述、参数说明和示例。

如需选择加入，请将 `-Xexport-kdoc` 编译器选项添加到 `build.gradle.kts` 文件中：

```kotlin
kotlin {
    js {
        compilations.all {
            compileTaskProvider.configure {
                compilerOptions {
                    freeCompilerArgs.add("-Xexport-kdoc")
                }
            }
        }
    }
}
```

例如，假设有以下带文档注释的 Kotlin 声明：

```kotlin
// Kotlin
/**
* Calculates the total price of the given products.
*
* @param products The products to sum up.
* @return The total price in cents.
*/
@JsExport
fun totalPrice(products: Array<Product>): Int = products.sumOf { it.price }
```

现在，生成的 `.d.ts` 声明文件会保留这些文档注释：

```typescript
// TypeScript
/**
* Calculates the total price of the given products.
*
* @param products The products to sum up.
* @return The total price in cents.
*/
declare function totalPrice(products: Array<Product>): number;
```

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-56493) 中提交反馈。

### 支持转换为绝对非空类型 {id=support-for-casts-to-definitely-non-nullable-types}
<secondary-label ref="js"/>

Kotlin 2.5.0 现在支持在 Kotlin/JS 中将值转换为 `T & Any` 等[绝对非空类型](generics.md#definitely-non-nullable-types)，与 Kotlin/JVM 和 Kotlin/Native 的行为保持一致。

以前，将 `null` 转换为任何非空类型时，Kotlin/JS 都会抛出 `ClassCastException`，因此通用代码在 JS 上的行为可能与其他平台不同。现在，`null` 值转换失败时会抛出 `NullPointerException`：

```kotlin
fun <T> castToNonNull(value: T) = value as (T & Any)

fun main() {
    // Throws NullPointerException
    castToNonNull<String?>(null)
}
```

新行为默认启用。这是一项破坏性变更，请更新所有为这类转换捕获 `ClassCastException` 的代码。

### 将类型导出为 TypeScript 的 `unknown` {id=export-types-as-typescript-unknown}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="js"/>

在 Kotlin 2.5.0 中，编译器可以在 `.d.ts` 声明文件中为 `dynamic`、`Any` 和隐式导出的类型生成 TypeScript 的 [`unknown`](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-0.html#new-unknown-top-type) 类型，从而提高类型安全性。

以前，这些声明在 TypeScript 端的类型为 `any`，这会禁用类型检查，掩盖不安全的用法。使用 `unknown` 类型时，TypeScript 要求用户先收窄值的类型再使用该值，这样就能在编译期发现错误，无需等到运行时。

如需选择加入，请将 `-Xdts-use-unknown-instead-any` 编译器选项添加到 `build.gradle.kts` 文件中：

```kotlin
kotlin {
    js {
        compilerOptions {
            freeCompilerArgs.add("-Xdts-use-unknown-instead-any")
        }
    }
}
```

例如，假设有以下带 `@JsExport` 注解的 Kotlin 声明：

```kotlin
// Kotlin
@JsExport
fun parseConfig(raw: dynamic): Any = raw
```

现在，它会生成以下 TypeScript 声明：

```typescript
// TypeScript
declare function parseConfig(raw: unknown): NonNullable<unknown>;
```

由于此变更会影响生成的声明，库用户可能需要添加显式类型检查。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-49791) 中提交反馈。

### 检查整数除以零的情况 {id=check-for-integer-division-by-zero}
<primary-label ref="experimental-general"/>
<secondary-label ref="js"/>

Kotlin 2.5.0 新增了整数除零检查，让整数除以零时抛出 `ArithmeticException` 异常。这与 Kotlin/JVM 和 Kotlin/Native 编译器处理此类情况的方式一致。

以前，Kotlin/JS 在除以零时会直接返回 `0`，因为 JavaScript 将 `1 / 0` 求值为 `Infinity`，而编译器又通过按位运算截断了结果。这会导致通用代码在 JS 上可能产生不同的结果，而且错误不易察觉。

新检查处于[实验性阶段](components-stability.md#stability-levels-explained)。如需选择加入，请将 `-Xinteger-division-check` 编译器选项添加到 `build.gradle.kts` 文件中：

```kotlin
kotlin {
    js {
        compilerOptions {
            freeCompilerArgs.add("-Xinteger-division-check")
        }
    }
}
```

这项检查会为每次整数除法增加一次比较，因此会带来少量运行时开销。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-17719) 中提交反馈。

## Gradle

Kotlin 2.5.0 与 Gradle 8.14 至 9.8.1 完全兼容。你也可以使用更高版本的 Gradle，直至最新发布版。不过，这样做可能会触发弃用警告，而且某些 Gradle 新功能可能无法正常工作。

### 支持的最低 AGP 版本提高到 8.8.2 {id=minimum-supported-agp-version-bumped-to-882}
<secondary-label ref="gradle"/>

从 Kotlin 2.5.0 开始，支持的最低 Android Gradle 插件版本为 8.8.2。

### 新的 Kotlin 设置插件 {id=new-kotlin-settings-plugin}
<secondary-label ref="gradle"/>

Kotlin 2.5.0 为 Gradle 引入了新的 Kotlin 设置插件。该插件简化了在 Gradle 父项目和子项目之间配置通用设置的流程。

初始版本仅支持实验性的 [Node.js 工具链服务](#new-node-js-toolchain-provisioning)。未来的 Kotlin 版本将支持更多功能。

如需使用 Kotlin 设置插件，请将以下内容添加到 `settings.gradle(.kts)` 文件中：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    id("org.jetbrains.kotlin.ecosystem") version "2.5.0"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id('org.jetbrains.kotlin.ecosystem') version '2.5.0'
}
```

</tab>
</tabs>

### 未使用返回值检查器新增 DSL 属性 {id=new-dsl-properties-for-the-unused-return-value-checker}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="gradle"/>

Kotlin 2.5.0 新增了 `returnValueCheckerMode` 和 `returnValueCheckerModeForTests` 两个 Gradle DSL 属性，用于配置[未使用返回值检查器](unused-return-value-checker.md)。

`returnValueCheckerMode` 属性控制检查器对主源码集使用的模式。你可以使用 `returnValueCheckerModeForTests` 单独配置检查器对非主源码集使用的模式。例如，在大型项目中引入检查器时，可以对测试代码禁用检查。

如果未设置 `returnValueCheckerModeForTests` 属性，它会沿用 `returnValueCheckerMode` 属性的值。

如需更改检查器使用的模式，请将以下内容添加到 `build.gradle.kts` 文件中：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi
import org.jetbrains.kotlin.gradle.dsl.ReturnValueCheckerMode

@OptIn(ExperimentalKotlinGradlePluginApi::class)
kotlin {
    // Uses full mode for main source sets
    returnValueCheckerMode = ReturnValueCheckerMode.Full

    // Disables the checker for non-main source sets
    returnValueCheckerModeForTests = ReturnValueCheckerMode.Disabled
}
```

## 构建工具 API {id=build-tools-api}

在 Kotlin 2.5.0 中，Kotlin Gradle 插件默认对 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据目标使用构建工具 API（BTA）。BTA 还会在整个构建会话期间保留编译器缓存。

### 默认对 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据启用 BTA {id=kotlinjs-kotlinwasm-kotlin-metadata-enabled-by-default}

从 Kotlin 2.4.20 开始，BTA [支持 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据](whatsnew2420.md#support-for-kotlin-js-kotlin-wasm-and-kotlin-metadata)。

在 Kotlin 2.5.0 中，Kotlin Gradle 插件中的 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据目标默认使用 BTA。

如果此变更引发问题，可以使用以下 Gradle 属性分别为各目标禁用 BTA：

```properties
kotlin.wasm.runViaBuildToolsApi=false
kotlin.js.runViaBuildToolsApi=false
kotlin.metadata.runViaBuildToolsApi=false
```

### 在整个构建会话期间保留编译器缓存 {id=compiler-caches-persist-for-the-entire-build-session}

从 Kotlin 2.5.0 开始，BTA 会在整个构建会话期间保留编译器缓存，使用 BTA 的 Kotlin Gradle 插件也会如此。以前，BTA 在会话中的每次构建操作结束后都会清空这些缓存。

此变更可以加快编译速度，但会略微增加构建会话期间的内存消耗。在针对 Ktor 项目的基准测试中，编译速度提高了 5%～10%，平均耗时从 22 秒缩短至 20 秒。由于 Kotlin/Native 不使用 Kotlin 守护进程，基准测试运行了除 Kotlin/Native 任务之外的所有 `compile*` 任务。

如果你的项目因此出现内存紧张的情况，请[增大 Kotlin 守护进程的堆大小](kotlin-daemon.md#memory-management)。

如果遇到问题，请在 [YouTrack](https://kotl.in/issue) 中报告。

## Kotlin 编译器 {id=kotlin-compiler}

Kotlin 2.5.0 进一步改进了 `klib` 编译期间的函数内联，并提升了类型推断性能。

### 在 klib 编译期间统一跨模块函数内联行为 {id=consistent-cross-module-function-inlining-during-klib-compilation}
<secondary-label ref="compiler"/>

Kotlin 2.4.0 在 `klib` 编译期间[统一了 Kotlin/Native、Kotlin/JS 和 Kotlin/Wasm 的模块内函数内联行为](whatsnew24.md#consistent-intra-module-function-inlining-during-klib-compilation)。各 Kotlin 平台采用一致的函数内联行为，有助于我们履行兼容性承诺。

Kotlin 2.4.0 还引入了对 `klib` 编译期间**跨模块**内联的支持，以确保项目中的所有内联函数都能以一致的方式内联。Kotlin 2.5.0 默认启用跨模块内联。

如果使用此功能时遇到意外问题，可以通过以下命令行编译器选项将其禁用：

```bash
-Xklib-ir-inliner=disabled
```

欢迎在 [YouTrack](https://kotl.in/issue) 中提交反馈和报告问题。

### 为 Gradle 和 Maven 项目生成编译器引用索引 {id=compiler-reference-index-for-gradle-and-maven-projects}
<secondary-label ref="compiler"/>

从 Kotlin 2.5.0 开始，Kotlin Gradle 插件和 Maven 插件默认生成编译器引用索引（CRI）。该索引可以提高 IntelliJ IDEA 在大型仓库中的搜索效率，缩短耗时最长的搜索所需的时间。

以前，为了查找某个声明的用法，IntelliJ IDEA 需要分析项目中包含该声明名称的所有文件，包括引用了其他无关同名声明的文件。现在，Kotlin 编译器会在构建期间记录哪些文件引用了哪些声明，并将这些数据保存为 CRI。IntelliJ IDEA 借助该索引，将不可能包含相关用法的文件排除在搜索范围之外。这样可以显著加快搜索速度，同时不影响搜索结果。我们的基准测试表明，搜索耗时最多可缩短 78.7%，具体取决于项目规模。

Kotlin 仅支持在 Kotlin/JVM 编译期间生成 CRI。除了在持续集成（CI）环境中运行的构建外，此功能默认启用。因此，在多平台项目中，CRI 仅覆盖 JVM 目标。在 Maven 项目中，生成 CRI 还需要启用[增量编译](maven-kotlin-compiler.md#enable-incremental-compilation)。

如需显式启用或禁用 CRI 生成，请将 Gradle 属性 `kotlin.compiler.generateCompilerRefIndex` 设为 `true` 或 `false`。

### 提升类型推断性能 {id=improved-type-inference-performance}
<primary-label ref="experimental-general"/>
<secondary-label ref="compiler"/>

Kotlin 2.5.0 通过减少类型推断期间生成的约束来提升编译器性能。以前，复杂的泛型代码可能生成过多约束，导致编译或 IDE 分析卡住。这一变更可能影响某些边缘情况下的类型推断，尤其是涉及构建器推断或具有非常规上下界的复杂平台类型时。因此，编译器可能推断出不同的类型、选择不同的重载，或报告不同的诊断信息。这些差异都在预期之内。

此功能默认启用。如需恢复以前的类型推断行为，请使用 `-XXLanguage:-EliminateSecondKindIncorporation` 编译器选项。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-85879) 中提交反馈。

## Kotlin 编译器插件 {id=kotlin-compiler-plugins}

Kotlin 2.5.0 改进了 Lombok 编译器插件对 Kotlin 类的支持，并在 kapt 插件中引入了直接生成 Java 存根的实验性方案。

### Lombok 改进对 Kotlin 类的支持 {id=lombok-improved-support-for-kotlin-classes}

Kotlin 2.5.0 扩展了 Lombok 编译器插件对 Kotlin 类的支持。以下改进让插件离 [Beta 阶段](components-stability.md#stability-levels-explained)又近了一步：

* **单个 Kotlin 类支持多个注解**。现在可以在同一个 Kotlin 类上组合使用多个 Lombok 注解。
  如果多个注解都会在伴生对象中生成声明，插件会将这些声明合并到
  同一个伴生对象中。
* **对 Kotlin 类强制执行访问级别限制**。现在，`AccessLevel.PROTECTED`（例如，应用于 `@Log` 或
  `@NoArgsConstructor` 时）映射到 Kotlin 的 `protected` 可见性，生成的声明
  只能在带注解的类及其子类中访问。由于 Kotlin 没有包级私有可见性，
  使用 `AccessLevel.MODULE` 或 `AccessLevel.PACKAGE` 现在会导致编译器报错。
* **与 Java 兼容的 `@EqualsAndHashCode` 语义**：
  * **使用 `canEqual()` 保证类层次结构中相等关系的对称性**。对于开放类、抽象类、密封类以及
    具有 Any 以外的超类型的类，插件除了生成 `equals()` 和 `hashCode()`，还会生成 `canEqual()` 函数，
    确保子类之间的相等性检查满足对称性。
  * **为 null 分配单独的哈希值**。生成的 `hashCode()` 函数为值为 null 的属性分配专用常量，
    避免与 0 或空字符串等哈希值为零的值发生哈希冲突。
* **支持 `lombok.fieldDefaults.defaultPrivate`**。在 `lombok.config` 配置文件中将 `lombok.fieldDefaults.defaultPrivate` 选项设为
  `true` 后，插件会将没有显式可见性修饰符的 Java 字段视为私有字段，
  因此 Kotlin 代码会通过生成的 getter 和 setter 访问这些字段。

```kotlin
import lombok.AccessLevel
import lombok.EqualsAndHashCode
import lombok.NoArgsConstructor
import lombok.extern.slf4j.Slf4j

@Slf4j(access = AccessLevel.PROTECTED)
@NoArgsConstructor(staticName = "empty", force = true)
@EqualsAndHashCode
open class Message(val id: Int?, val text: String) {
    fun logCreation() {
        log.info("Message $id: $text")
    }
}
```

以上更新以 Kotlin 2.4.20 中的变更为基础。该版本引入了对直接在 Kotlin 类上应用以下 Lombok 注解的支持：

* `@NoArgsConstructor`
* `@ToString`
* `@EqualsAndHashCode`
* `lombok.extern` 包中的日志记录器注解（`@Slf4j`、`@Log`、`@CommonsLog`、`@Flogger`、`@JBossLog`、
  `@Log4j`、`@Log4j2` 和 `@XSlf4j`）

有关更多详情和配置选项，请参阅 [Lombok 插件文档](lombok.md)。

### kapt 生成 Java 存根的新方案 {id=kapt-new-scheme-for-generating-java-stubs}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="compiler"/>

为生成 Java 存根，[kapt](kapt.md) 编译器插件目前使用 JCTree API 作为中间表示。该 API 不保证向后兼容性，也让生成正确的存根变得更复杂，尤其是在处理类型时。

Kotlin 2.5.0 引入了直接写入 Java 源码的新存根生成方案。如需试用此方案，请配置 `stubGenerationScheme` 选项：

<tabs group="build-script">
<tab title="Gradle" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.dsl.KaptStubGenerationScheme

kapt {
    stubGenerationScheme = KaptStubGenerationScheme.DIRECT
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<configuration>
    <stubGenerationScheme>direct</stubGenerationScheme>
</configuration>
```

</tab>
<tab title="CLI" group-key="command-line">

```bash
-Kapt-stub-generation-scheme=direct
```

</tab>
</tabs>

新选项处于[实验性阶段](components-stability.md#stability-levels-explained)，默认仍使用 JCTree 方案。我们计划在未来版本中将 `direct` 设为默认方案，并逐步弃用对 `JCTree` 的依赖。

欢迎在我们的问题跟踪器 [YouTrack](https://kotl.in/issue) 中提交反馈。

## 破坏性变更和弃用 {id=breaking-changes-and-deprecations}

本节重点介绍重要的破坏性变更和弃用项。如需查看完整概述，请参阅[兼容性指南](compatibility-guide-25.md)。

* 为逐步将运行 Kotlin 编译器所需的最低 JDK 版本从 JDK 8 提高到 JDK 17，
  Kotlin 2.5.0 引入了一项编译错误。提高最低 JDK 版本要求有助于加快开发速度，
  并让编译器能够使用要求更高 Java 版本的新库。JDK 17 的支持周期较长，
  有助于我们保持与后续版本的 Gradle 和 Maven 的兼容性。你可以使用
  `-Xallow-pre-17-runtime-jdk` 编译器选项绕过此错误。Kotlin 2.5.20 将移除此选项，
  届时必须使用 JDK 17 或更高版本。

  如果在升级项目时遇到困难，请在 [YouTrack](https://kotl.in/issue) 上分享你的经历，
  或通过 Kotlin Slack 直接联系开发者。你可以[申请邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)
  加入 [#compiler](https://kotlinlang.slack.com/archives/C7L3JB43G) 频道。
* 从 Kotlin 2.5.0 开始，
  [GitHub Releases](https://github.com/jetbrains/kotlin/releases) 和
  [Maven Central](https://repo.maven.apache.org/maven2/org/jetbrains/kotlin/kotlin-native-prebuilt/) 上的 Kotlin/Native 预构建归档文件采用相同的
  命名约定，即 `kotlin-native-prebuilt-<version>-<platform>`。从 Kotlin 2.6.0 开始，Kotlin/Native 将只使用
  这一命名约定。请更新所有直接从 GitHub 下载这些制品的脚本，改用
  新的归档文件名。
* 从 Kotlin 2.5.0 开始，编译器[不再支持 `-language-version=2.0` 或 `-language-version=2.1`](compatibility-guide-25.md#drop-support-for-language-version-2-0)。
* 从 Kotlin 2.5.0 开始，全面弃用与 Android Gradle 插件（AGP）的直接集成。
  无论使用哪个 AGP 版本（包括 AGP 8.x），你都会看到弃用警告：
  * 如果使用 `kotlin-android` 插件，请更新至 AGP 9.0 或更高版本，并改用它
    [内置的 Kotlin 支持](https://developer.android.com/build/migrate-to-built-in-kotlin)。
  * 在 Kotlin Multiplatform 项目中，如果你将 `androidTarget` 块与 `com.android.application` 和
    `com.android.library` 插件一起使用，请更新至 AGP 9.0 或更高版本。对于库模块，请迁移到 [Google 提供的 Android 目标插件](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#migrate-to-google-s-plugin-for-android-targets)，
    并将 `androidTarget` 块重命名为 `android`。
* 在 Kotlin 2.5.0 中，编译器会针对 Kotlin/Wasm 外部接口中的伴生对象
  单独报告 `COMPANION_OBJECT_IN_EXTERNAL_INTERFACE` 错误。如果你之前为伴生对象抑制了 `NESTED_CLASS_IN_EXTERNAL_INTERFACE`，
  请改为抑制 `COMPANION_OBJECT_IN_EXTERNAL_INTERFACE`。引用这类伴生对象会生成一个
  空的 JavaScript 对象。如需保留这一行为，请为接口添加 `@JsName("Object")` 注解。
* Kotlin/Native 目标 `watchosArm32` 的弃用级别提升为错误。
* 编译器现在会在处理已弃用的 `macosX64`、`tvosX64` 和 `watchosX64` 目标时报错。
* 从 Kotlin 2.5.0 开始，Android NDK 目标 `androidNativeArm32`、`androidNativeArm64`、`androidNativeX86` 和
  `androidNativeX64` 均[已弃用](compatibility-guide-25.md#deprecate-android-ndk-targets)。这些目标已有一段时间未得到积极维护，
  用户也较少。我们计划在 Kotlin 2.5.0 至 2.6.0 的发布周期内逐步弃用所有 Android NDK 目标，
  最终移除对它们的支持。
* 从 Kotlin 2.5.0 开始，编译器不再接受由 1.6.0 之前版本的编译器生成的
  `klib` 制品（ABI 版本为 1.5.0 或更早）。如果你的项目依赖这类制品，请更新相应的库，
  或使用受支持的编译器版本重新编译该库。

  此变更不影响兼容性保证。基于 klib 的编译器（Kotlin/Native、Kotlin/JS 和
  Kotlin/Wasm）仍保证
  [向后兼容 `klib` 制品](kotlin-evolution-principles.md#kotlin-klib-binaries)，支持范围涵盖编译器
  1.9.20 及更高版本。

## 安全漏洞修复 {id=security-vulnerability-fixes}

> 如需集中跟踪 Kotlin 及其生态系统的安全修复，请订阅新推出的 [Kotlin 安全通讯](https://kotlinlang.org/security-newsletter/)。
> 详情请参阅我们的[博文](https://blog.jetbrains.com/kotlin/2026/11/introducing-the-kotlin-security-newsletter/)。
>
{style="note"}

Kotlin 2.5.0 包含以下安全更新：

* 我们修复了四个安全问题。详情请参阅
  [安全公告](https://www.jetbrains.com/privacy-security/issues-fixed/?product=Kotlin)。我们通常会在版本发布几天后
  发布安全公告。
* 我们更新了七个第三方依赖项，以解决已知漏洞。详情请参阅
  [GitHub 上的发布说明](https://github.com/JetBrains/kotlin/releases/tag/v2.5.0)。

## 文档更新 {id=documentation-updates}

我们对 Kotlin 生态系统的文档进行了以下更新：

* [使用 Kotlin 工具链创建并发布 Kotlin Multiplatform 应用](https://kotlinlang.org/docs/multiplatform/kotlin-toolchain.html)
  —— 跟随新教程构建并发布多平台应用。
* [将 Jetpack Compose 应用迁移到 Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/migrate-from-android.html)
  —— 跟随更新后的教程，使用 AGP 9.1.1 迁移你的 Android 应用。
* Compose Multiplatform 更新：
  * [显示 PDF 文件](https://kotlinlang.org/docs/multiplatform/compose-pdf.html) —— 了解如何在 Compose Multiplatform 应用中
    渲染 PDF 文档。
  * [分享内容](https://kotlinlang.org/docs/multiplatform/compose-share-feature.html) —— 了解如何使用各平台的原生分享功能
    从应用中分享内容。
  * [WebGL 互操作](https://kotlinlang.org/docs/multiplatform/compose-webgl-interop.html) —— 探索如何将 WebGL 内容
    与面向 Web 的 Compose Multiplatform 结合使用。
  * [使用 AppCDS 和 AOT 缩短启动时间](https://kotlinlang.org/docs/multiplatform/compose-native-distribution.html#improving-startup-time-with-appcds-and-aot)
    —— 通过 AppCDS 和提前编译加快桌面应用的启动速度。
  * 调整 Compose 视图的大小以适应内容 —— 了解将 Compose 视图嵌入 [SwiftUI](https://kotlinlang.org/docs/multiplatform/compose-swiftui-integration.html#size-compose-views-to-fit-their-content)
    或 [UIKit](https://kotlinlang.org/docs/multiplatform/compose-uikit-integration.html#size-compose-views-to-fit-their-content) 时如何自动调整视图大小。
  * [Tab 键导航与键盘焦点](https://kotlinlang.org/docs/multiplatform/compose-desktop-tabbing.html) —— 了解
    如何在面向桌面的 Compose Multiplatform 中管理键盘焦点和 Tab 键导航。
  * [图片与应用内图标](https://kotlinlang.org/docs/multiplatform/compose-desktop-images.html) —— 了解如何在
    面向桌面的 Compose Multiplatform 中处理图片和图标。
* [Kotlin 后端开发常见问题](jvm-backend-faq.md) —— 查找有关使用 Maven 构建、测试和发布
  Kotlin 后端应用的常见问题解答。
* [`kotlin-jpa`](kotlin-jpa-plugin.md) 和 [`kotlin-spring`](kotlin-spring-plugin.md) 编译器插件 —— 了解如何
  为 JPA 和 Spring 配置 Kotlin 项目。
* [从 Kotlin 调用 Java](java-interop.md) —— 通过更新后的指南了解如何从 Kotlin 调用 Java 代码。
* [Kotlin 与 AI](kotlin-with-ai.md) —— 探索如何使用 Kotlin 构建 AI 驱动的应用，以及如何借助 AI
  进行 Kotlin 开发。
* [Kotlin 开发的 AI 工具](ai-for-development.md) —— 探索用于交互式开发、AI 智能体和大规模智能体编排的
  AI 工具，包括 JetBrains Air。
* [Kotlin AI 技能](kotlin-ai-skills.md) —— 使用可复用的指令帮助 AI 智能体
  更可靠地完成 Kotlin 专属任务。
* [通过 Swift 导出与 Swift 互操作](native-swift-export.md) —— 探索 Swift 导出的最新功能，
  了解如何在 Swift 中以符合惯用写法的方式调用 Kotlin 代码。
* [设置 Kotlin/JS 项目](js-project-setup.md)和[在 Kotlin/JS 中运行测试](js-running-tests.md) —— 了解如何
  配置浏览器以及使用新的浏览器测试 DSL。
* [Kotlin/JS 编译器功能](js-ir-compiler.md) —— 了解 Kotlin/JS 编译器如何优化代码，
  以提升性能、减小体积并加快开发速度。
* [反射](reflection.md) —— 了解如何在运行时检查程序结构，从而读取属性、
  调用函数和创建实例。
* [枚举类](enum-classes.md) —— 了解何时以及如何使用 Kotlin 枚举类。
* [异步控制流与挂起函数](async-programming.md) —— 探索实现异步控制流的不同方式，
  了解如何使用挂起函数以顺序编程的风格表达异步控制流。
* [协程与流教程](coroutines-and-flows-tutorial.md) —— 在创建文章加载应用的过程中，
  学习 Kotlin 协程与流的基础知识。
* [KSP 如何对 Kotlin 代码建模](ksp-kotlin-model.md) —— 探索 KSP 如何将源码表示为
  处理器可以遍历的符号层次结构。
* 序列化格式 —— 了解如何创建
  [自定义序列化格式](serialization-custom-formats.md)以及如何使用
  [CBOR](serialization-cbor.md) 和
  [ProtoBuf](serialization-protobuf.md) 格式。
* Ktor 更新：
  * [支持 HTTP/3](https://ktor.io/docs/server-http3.html) —— 了解如何让 Ktor 应用通过 HTTP/3 提供服务。
  * [类型安全的身份验证](https://ktor.io/docs/server-typed-auth.html)和
    [类型安全的会话身份验证](https://ktor.io/docs/server-typed-session-auth.html) —— 了解如何使用类型安全的身份验证 API
    保护路由。
  * [类型安全的 OAuth 2.0 流程](https://ktor.io/docs/server-oauth2-flows.html) —— 在 Ktor
    服务器中使用类型安全的 API 实现 OAuth 2.0 流程。
  * [OpenID Connect](https://ktor.io/docs/server-oidc.html) —— 了解如何在 Ktor 中使用 OpenID Connect
    验证用户身份。
* Exposed 更新：
  * [从 JDBC DAO 迁移到 R2DBC DAO](https://www.jetbrains.com/help/exposed/migrating-from-jdbc-to-r2dbc-dao.html)
    —— 了解如何将 DAO 代码从 JDBC 迁移到 R2DBC。
  * [DAO CRUD 操作](https://www.jetbrains.com/help/exposed/dao-crud-operations.html) —— 在 DAO 主题中对照 JDBC 示例，
    查看 R2DBC 专属示例。
