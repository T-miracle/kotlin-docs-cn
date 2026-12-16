[//]: # (title: Kotlin %kotlinEapVersion% 新特性)

<primary-label ref="eap"/>

<show-structure depth="1"/>

<web-summary>阅读 Kotlin 抢先体验版的版本说明，在正式发布之前试用最新的实验性 Kotlin 特性。</web-summary>

_[发布日期：%kotlinEapReleaseDate%](eap.md#build-details)_

> 本文重点介绍抢先体验版（EAP）中的一些重要改进，
> 未涵盖该版本的全部功能。
>
> 完整变更列表见 [GitHub 更新日志](https://github.com/JetBrains/kotlin/releases/tag/v%kotlinEapVersion%)。
>
{style="note"}

Kotlin %kotlinEapVersion% 已发布！本次 EAP 发布的部分亮点如下：

* **语言**：[`only-syntax` 模式下基于名称的解构、未使用返回值检查器和改进的编译期常量进入稳定阶段](#stable-language-features)。
* **标准库**：[用于简化 `if` 表达式常见写法的新实验性函数](#new-functions-for-simplifying-common-patterns-with-if-expressions)和[对 Unicode 码点的实验性支持](#support-for-unicode-code-points)。
* **Kotlin/JVM**：[支持 Java 28](#kotlin-jvm)。
* **Kotlin/Native**：[Swift 导出进入 Beta 阶段，引入新 DSL](#swift-export-goes-beta-with-a-new-gradle-dsl)。
* **Kotlin 多平台**：[新的实验性 Kotlin 多平台编译方案](#new-experimental-compilation-scheme-for-kotlin-multiplatform)和[新的多平台库发布格式](#new-publication-format-for-kotlin-multiplatform-libraries)。
* **Kotlin/JS**：[支持 `es2020` 目标](#kotlin-js)。
* **Kotlin 编译器**：[`klib` 编译期间内联函数的行为更加一致](#consistent-cross-module-function-inlining-during-klib-compilation)。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 更新到 Kotlin %kotlinEapVersion% {id=update-to-kotlin-kotlineapversion}

最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)
和 [Android Studio](https://developer.android.com/studio) 已内置最新版 Kotlin。

要更新到新版 Kotlin，请确保 IDE 已更新到最新版本，并在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)
改为 %kotlinEapVersion%。

## 语言 {id=language}

Kotlin %kotlinEapVersion% 将早期版本引入的多项语言特性提升至稳定阶段，还引入了实验性的
伴生扩展、伴生块和完整值类。

### 稳定的语言特性 {id=stable-language-features}

<secondary-label ref="language"/>

Kotlin 2.3.0 至 2.4.0 引入了多项[实验性](components-stability.md#stability-levels-explained)语言特性。
其中，以下特性在此版本中已进入[稳定阶段](components-stability.md#stability-levels-explained)：

* [改进的编译期常量](whatsnew24.md#improved-compile-time-constants)。

* [`@IntroducedAt` 注解](whatsnew24.md#new-introducedat-annotation-to-generate-version-based-overloads-for-optional-parameters)，用于根据版本为可选形参生成重载。

* [未使用返回值检查器](whatsnew23.md#unused-return-value-checker)，现已默认启用。

* `only-syntax` 模式下[基于名称的解构](destructuring-declarations.md#name-based-destructuring)。该模式现在是默认模式。

  在此模式下，旧的解构语法 `val (x, y)` 仍然按位置解构，而新语法 `(val x, val y)` 则按名称解构。你可以通过以下视频了解这项特性：

  <video src="https://www.youtube.com/v/He8J34KHEY4" title="Kotlin 中的按名称解构"/>

### 伴生扩展和伴生块 {id=companion-extensions-and-blocks}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="language"/>

Kotlin %kotlinEapVersion% 引入了伴生扩展和伴生块。

以前，如果想声明可通过类型名访问的扩展、函数和属性，该类型就必须
具有伴生对象。伴生扩展和伴生块移除了这一限制，允许你：

* 为顶层扩展添加 `companion` 修饰符，声明伴生扩展，即使被扩展的类型没有伴生对象也可以。
* 在类或接口的 `companion {}` 块中声明函数和属性，无须创建对象实例。在支持静态成员的平台上，编译器会将这些声明生成为静态成员。因此，在 JVM 上无须再为它们添加 `@JvmStatic` 注解。

以下示例将 `UnitX` 声明为伴生扩展，并在伴生块中声明了 `Zero`：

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

设计详情见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0449-companions-block-extension.md)。也可以阅读我们的[博客文章](https://blog.jetbrains.com/kotlin/2026/09/the-companions-to-come/)了解此特性。

伴生扩展和伴生块处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请将
以下编译器选项添加到构建文件中：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xcompanion-blocks-and-extensions")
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
                    <arg>-Xcompanion-blocks-and-extensions</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-11968) 上提供反馈。

### 完整值类 {id=full-value-classes}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="language"/>

在 Kotlin %kotlinEapVersion% 之前，[内联值类](inline-classes.md)允许你围绕
单个值创建自定义包装类型。若类型需要多个属性，就必须使用普通类或数据类。但对于这些类，
即使两个实例包含相同的数据，仍然可以通过引用区分它们，哪怕这种区别
对该类型毫无意义。这可能限制运行时优化，还可能使代码不必要地依赖于
对象引用是否保持不变。

Kotlin %kotlinEapVersion% 引入了实验性的完整值类。定义这类类型时，所有属性共同构成
一个值，单个实例的身份并不重要。例如，可以声明一个完整值类
`Complex`，通过实部和虚部两个属性表示复数：

```kotlin
value class Complex(val real: Double, val imaginary: Double)
```

与数据类类似，编译器会自动为完整值类生成 `equals()`、`hashCode()` 和 `toString()` 函数。
不过，完整值类有以下区别：

* 没有 `componentN()` 函数。可以改用[基于名称的解构](destructuring-declarations.md#name-based-destructuring)，无须选择加入。
* 没有 `copy()` 函数。未来可以改用 `copy vars`。更多信息见 [KT-44653](https://youtrack.jetbrains.com/issue/KT-44653)。

与数据类的更多区别见 KEEP 提案的[继承](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0454-better-immutability-value-classes-MFVC.md#mfvc-and-inheritance)一节。

#### 抽象值类 {id=abstract-value-classes}

完整值类可以是抽象的。与[接口](interfaces.md)不同，抽象值类可以定义每个子类构造时都会执行的初始化逻辑。

例如，值类 `OrderedInterval` 接受 `start` 和 `end` 作为构造函数形参。值类 `IntInterval`
将这些值存储在自己的 `start` 和 `end` 属性中。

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

更多信息见 KEEP 提案的[继承](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0454-better-immutability-value-classes-MFVC.md#mfvc-and-inheritance)一节。

#### 值对象 {id=value-objects}

完整值类也可以没有属性。这类声明称为_值对象_，适用于表示只有一个可能值、
且无须区分实例身份的类型，例如状态或标记。例如：

```kotlin
sealed interface UserResponse

value class UserFound(val user: User) : UserResponse
value object UserUnknown : UserResponse
```

更多信息见 KEEP 提案的[值对象](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0454-better-immutability-value-classes-MFVC.md#value-objects)一节。

#### 如何启用 {id=how-to-enable}

此特性处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请将以下编译器选项
添加到构建文件中：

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

### 改进结构类的相等性比较检查 {id=improved-checks-for-equality-comparisons-on-structural-classes}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="language"/>

Kotlin %kotlinEapVersion% 新增了对数据类、数据对象、
final 值类和枚举类的相等性比较分析。这些类统称为_结构类_。

对于这些类，编译器采用严格的相等性检查，根据操作数的已知类型，报告使用 `==` 时结果恒为 `false`、
或使用 `!=` 时结果恒为 `true` 的比较。这些检查有助于发现将向量与点进行比较
等错误，即使这两个类具有相同的属性也能发现：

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

要启用此功能，请在构建文件中添加以下编译器选项：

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

更多信息见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0456-equals.md)。

## 标准库 {id=standard-library}

此版本的 Kotlin 标准库引入了用于简化 `if` 表达式的新实验性函数，并提供
对 Unicode 码点的实验性支持。

### 用于简化 `if` 表达式常见写法的新函数 {id=new-functions-for-simplifying-common-patterns-with-if-expressions}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

Kotlin %kotlinEapVersion% 引入了新的标准库函数，让你可以在返回 `Boolean` 值之前检查它，
或根据该值返回可空结果。

此前，这些写法需要显式编写带有 `else` 分支的 `if` 表达式。现在可以使用以下
函数简化代码：

* `onTrue()` 在 `Boolean` 值为 `true` 时执行指定的代码块，并返回原布尔值。
* `onFalse()` 在 `Boolean` 值为 `false` 时执行指定的代码块，并返回原布尔值。
* `ifOrNull()` 在 `Boolean` 值为 `true` 时执行指定的代码块并返回其结果。值为 `false` 时，函数直接返回 `null`，不执行代码块。

这些函数处于[实验阶段](components-stability.md#stability-levels-explained)，需要使用
`@OptIn(ExperimentalStdlibApi::class)` 注解或编译器选项 `-opt-in=kotlin.ExperimentalStdlibApi` 选择加入。

例如：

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
{kotlin-runnable="true" kotlin-min-compiler-version="2.5.0-Beta1" validate="false"}

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-6938) 上提供反馈。

### 支持 Unicode 码点 {id=support-for-unicode-code-points}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

Kotlin %kotlinEapVersion% 在 `kotlin.text.unicode` 包中引入了 `CodePoint` 内联值类
及相关 API，让你可以跨平台处理 Unicode 码点。

一个 `Char` 表示一个 UTF-16 码元。然而，某些 Unicode 码点需要两个 `Char` 值来表示，这两个值称为代理对。
当程序按 `Char` 值遍历字符串时，会将代理对中的两部分作为独立的元素处理。

`CodePoint` 值类表示一个 Unicode 码点，底层使用 `Int` 存储其整数值。
你可以通过该类获取表示这个码点所需的 UTF-16 码元数量、对应的 Unicode 类别，
以及它是否为字母、数字或空白字符等信息。

新 API 让你可以统计和遍历码点、转换其大小写，以及在文本中追加、插入、替换或删除码点。
你还可以比较码点、进行算术运算、创建区间，以及双向遍历文本。文本 API
仍使用 UTF-16 码元偏移量表示位置。

这些 API 处于[实验阶段](components-stability.md#stability-levels-explained)，需要使用 `@OptIn(ExperimentalUnicodeApi::class)`
注解或编译器选项 `-opt-in=kotlin.text.unicode.ExperimentalUnicodeApi` 选择加入。

更多信息见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/stdlib/KEEP-0400-unicode-codepoints.md)。

## Kotlin/JVM {id=kotlin-jvm}
<secondary-label ref="jvm"/>

从 Kotlin %kotlinEapVersion% 开始，编译器可以生成包含 Java 28 字节码的类。

## Kotlin/Native

Kotlin %kotlinEapVersion% 将 Swift 导出提升到 Beta 阶段，并引入新的 Gradle DSL。

### Swift 导出进入 Beta 阶段，引入新的 Gradle DSL {id=swift-export-goes-beta-with-a-new-gradle-dsl}

<primary-label ref="beta"/>
<secondary-label ref="native"/>

在 Kotlin %kotlinEapVersion% 中，Swift 导出进入 [Beta 阶段](components-stability.md#stability-levels-explained)，
并获得了更易用的 Gradle DSL。新的 DSL 减少了重复配置，提高了配置的复用率，
让你更容易将 Kotlin 代码公开给 Swift。

主要变化如下：

| 功能 | 之前 | 现在 |
|---------------------------------|-----------------------------------------------------------------|-------------------------------------------------------|
| 入口 | `swiftExport {}` | `export { swift {} }` |
| 折叠规则属性 | `flattenPackage = "com.example.sandbox"` | `rootPackage = "com.example.sandbox"` |
| 导出已声明的依赖项 | `export(project(":subproject")) {}` | 自动导出，无须显式调用 `export()` |
| 覆盖依赖项配置 | `export(libs.utils) {}` | `xcodeIntegration { configure(libs.utils) {} }` |
| 编译器实参 | `configure { freeCompilerArgs.add("-Xexpect-actual-classes") }` | 已移除 |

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

此外，现在可以发布 Swift 导出配置。如果库作者提供了选项覆盖值，
Gradle 会在 Swift 导出时自动读取并应用这些值。

如遇问题，请在 [YouTrack](https://kotl.in/issue) 中报告，或[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)
并加入 Slack 的 [#swift-export](https://kotlinlang.slack.com/archives/C073GUW6WN9) 频道。

## Kotlin 多平台 {id=kotlin-multiplatform}

Kotlin %kotlinEapVersion% 为 Kotlin 多平台引入了新的实验性编译方案和新的发布
格式，后者可以显著减小已发布多平台库的体积。

### Kotlin 多平台的新实验性编译方案 {id=new-experimental-compilation-scheme-for-kotlin-multiplatform}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="multiplatform"/>

Kotlin %kotlinEapVersion% 为 Kotlin 多平台（KMP）引入了新的实验性编译方案，让
编译器与 IDE 处理公共源码集的方式更加一致。这一变更可以防止公共代码意外
解析到平台专属声明，提高重载解析和类型推断的一致性，并为
实现公共源码集的增量编译创造了条件。有关 KMP 分离编译及其试用方法，
请参阅我们的[博客文章](https://blog.jetbrains.com/kotlin/2026/09/a-more-reliable-compilation-scheme-for-kotlin-multiplatform-modules/)。

### Kotlin 多平台库的新发布格式 {id=new-publication-format-for-kotlin-multiplatform-libraries}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="multiplatform"/>

Kotlin %kotlinEapVersion% 为 Kotlin 多平台库引入了新的发布格式，显著减小了
已发布库的体积。新格式将 JVM 和 Android 以外的平台构件打包为单个 `.kar`
归档文件，即经过 XZ 二次压缩的 ZIP 归档文件。

此变更有助于应对 Maven Central 最近引入的[发布体积限制](https://central.sonatype.org/publish/maven-central-publishing-limits/)。
使用新格式时，新增目标不再产生新文件，因此发布物的
体积增长更小。在某些情况下，整个发布物甚至比之前单个目标的发布物更小。
例如，对于 [cryptography-kotlin](https://github.com/whyoleg/cryptography-kotlin) 库，整个多模块项目发布的构件
从 7539 个文件、91 MB 减少到了 1036 个文件、23 MB。

要为某个模块启用新格式，请在该模块的构建脚本中进行以下配置：

```kotlin
kotlin {
    publishing {
        publicationFormat.set(KotlinPublicationFormat.KOTLIN_ARCHIVE)
    }
}
```

或者，要为项目的所有模块启用新格式，请在 `gradle.properties` 文件中添加以下属性：

```properties
kotlin.publicationFormat=KOTLIN_ARCHIVE
```

虽然使用新格式发布仍处于[实验阶段](components-stability.md#stability-levels-explained)，
但所有项目都已可以使用这种构件。此变更仅与库作者有关，不会影响
最终应用的开发者。

欢迎在 [YouTrack](https://kotl.in/issue) 中提供反馈并报告问题。

## Kotlin/JS {id=kotlin-js}
<secondary-label ref="js"/>

Kotlin %kotlinEapVersion% 为 Kotlin/JS 编译器和 Gradle 插件新增了 `es2020` 目标。此前，仅有 `es5` 和
`es2015` 两个目标，要使用 `BigInt` 等较新的 JavaScript 特性，必须在面向 ES2015 时单独启用。
以 ES2020 为目标后，你可以直接使用截至 ECMAScript 2020 的所有已支持 JavaScript 特性，包括 `BigInt`，
无须额外配置。

要启用新目标，请在 `compilerOptions {}` 块中将 `target` 设为 `es2020`：

```kotlin
kotlin {
    js {
        compilerOptions {
            target.set("es2020")
        }
    }
}
```

## Kotlin 编译器 {id=kotlin-compiler}

Kotlin %kotlinEapVersion% 进一步改进了 `klib` 编译期间的函数内联，并优化了类型推断
性能。

### 统一 klib 编译期间的跨模块函数内联行为 {id=consistent-cross-module-function-inlining-during-klib-compilation}

<secondary-label ref="compiler"/>

Kotlin 2.4.0 在 `klib` 编译期间为 [Kotlin/Native、Kotlin/JS 和
Kotlin/Wasm 统一了模块内函数内联的行为](whatsnew24.md#consistent-intra-module-function-inlining-during-klib-compilation)。
不同 Kotlin 平台的函数内联行为保持一致，有助于提供兼容性保证。

Kotlin 2.4.0 还允许在 `klib` 编译期间启用**跨模块**内联，确保
项目中所有内联函数的内联方式一致。Kotlin %kotlinEapVersion% 默认启用跨模块内联。

如果此功能引发意外问题，可以使用以下命令行编译器选项禁用：

```bash
-Xklib-ir-inliner=disabled
```

欢迎在 [YouTrack](https://kotl.in/issue) 中提供反馈并报告问题。

### 提升类型推断性能 {id=improved-type-inference-performance}

<primary-label ref="experimental-opt-in"/>
<secondary-label ref="compiler"/>

Kotlin %kotlinEapVersion% 通过减少类型推断期间生成的约束数量，提高了编译器性能。
以前，复杂的泛型代码可能产生过多约束，导致编译或 IDE 分析卡住。此
变更可能影响某些边界情况下的类型推断，尤其是涉及构建器推断或
上下界特殊的复杂平台类型时。因此，编译器可能推断出不同的类型、选择不同的重载，或报告
不同的诊断信息。这些差异可能是本次改进带来的预期结果。

此功能默认启用。要恢复之前的类型推断行为，请使用
`-XXLanguage:-EliminateSecondKindIncorporation` 选项。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-85879) 上提供反馈。

## 破坏性变更和弃用项 {id=breaking-changes-and-deprecations}

Kotlin %kotlinEapVersion% 通过新增编译错误，进一步推进将运行
Kotlin 编译器所需的最低 JDK 版本从 JDK 8 提高到 JDK 17 的计划。提高最低 JDK 版本有助于加快开发，并让编译器
可以使用需要新版 Java 的新库。JDK 17 的支持周期很长，有助于我们保持
与新版 Gradle 和 Maven 的兼容性。可以使用编译器选项 `-Xallow-pre-17-runtime-jdk` 关闭此错误。
当 Kotlin 2.5.20 或 2.6.0 强制要求使用 JDK 17 时，将移除此选项。

如果在升级项目时遇到困难，请在 [YouTrack](https://kotl.in/issue) 上分享你的经历，或通过
Kotlin Slack 直接联系开发者。[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)
并加入 [#compiler](https://kotlinlang.slack.com/archives/C7L3JB43G) 频道。
