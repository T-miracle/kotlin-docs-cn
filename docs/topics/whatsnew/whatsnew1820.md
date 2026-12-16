[//]: # (title: Kotlin 1.8.20 新特性)

<web-summary>阅读 Kotlin 1.8.20 发布说明，了解语言新特性、Kotlin Multiplatform、JVM、Native、JS 和 Wasm 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2023 年 4 月 25 日](releases.md#release-history)_

Kotlin 1.8.20 已发布。以下是此版本的主要亮点。

* [新版 Kotlin K2 编译器的更新](#new-kotlin-k2-compiler-updates)
* [新增实验性 Kotlin/Wasm 目标](#new-kotlin-wasm-target)
* [Gradle 默认启用新的 JVM 增量编译机制](#new-jvm-incremental-compilation-by-default-in-gradle)
* [Kotlin/Native 目标更新](#update-for-kotlin-native-targets)
* [Kotlin Multiplatform 对 Gradle 复合构建的预览支持](#preview-of-gradle-composite-builds-support-in-kotlin-multiplatform)
* [改进 Xcode 中的 Gradle 错误输出](#improved-output-for-gradle-errors-in-xcode)
* [标准库提供对 AutoCloseable 接口的实验性支持](#support-for-the-autocloseable-interface)
* [标准库提供对 Base64 编码的实验性支持](#support-for-base64-encoding)

也可以观看以下视频，快速了解这些变化。

<video src="https://www.youtube.com/v/R1JpkpPzyBU" title="Kotlin 1.8.20 新特性"/>

> 有关 Kotlin 发布周期的信息，请参见 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

以下 IDE 可使用支持 Kotlin 1.8.20 的 Kotlin 插件。

| IDE | 支持的版本 |
|----------------|-------------------------------|
| IntelliJ IDEA  | 2022.2.x, 2022.3.x,  2023.1.x |
| Android Studio | Flamingo (222)                |

> 为了正确下载 Kotlin 制品和依赖项，请[配置 Gradle](#configure-gradle-settings) 以使用 Maven Central 仓库。
>
{style="warning"}

## 新版 Kotlin K2 编译器的更新 {id=new-kotlin-k2-compiler-updates}

Kotlin 团队持续改进 K2 编译器的稳定性。如 [Kotlin 1.7.0 发布公告](whatsnew17.md#new-kotlin-k2-compiler-for-the-jvm-in-alpha)所述，K2 仍处于 **Alpha** 阶段。此版本又做了多项改进，向 [K2 Beta 版](https://youtrack.jetbrains.com/issue/KT-52604)迈进了一步。

从 1.8.20 版本开始，Kotlin K2 编译器有以下更新。

* 提供序列化插件的预览版。
* 提供对 [JS IR 编译器](js-ir-compiler.md)的 Alpha 阶段支持。
* 引入即将发布的[新语言版本 Kotlin 2.0](https://blog.jetbrains.com/kotlin/2023/02/k2-kotlin-2-0/)。

通过以下视频进一步了解新编译器及其优势。

* [关于 新版 Kotlin K2 编译器，你需要知道的事](https://www.youtube.com/watch?v=iTdJJq_LyoY)
* [专家评析 新版 Kotlin K2 编译器](https://www.youtube.com/watch?v=db19VFLZqJM)

### 如何启用 Kotlin K2 编译器 {id=how-to-enable-the-kotlin-k2-compiler}

要启用并测试 Kotlin K2 编译器，请通过以下编译器选项使用新语言版本。

```bash
-language-version 2.0
```

可以在 `build.gradle(.kts)` 文件中指定该选项。

```kotlin
kotlin {
   sourceSets.all {
       languageSettings {
           languageVersion = "2.0"
       }
   }
}
```

之前的编译器选项 `-Xuse-k2` 已弃用。

> 新版 K2 编译器的 Alpha 版仅适用于 JVM 和 JS IR 项目，尚不支持 Kotlin/Native 或任何多平台项目。
>
{style="warning"}

### 反馈 新版 K2 编译器的使用体验 {id=leave-your-feedback-on-the-new-k2-compiler}

欢迎提出任何反馈！

* 通过 Kotlin Slack 直接向 K2 开发者反馈。请先[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)，再加入 [#k2-early-adopters](https://kotlinlang.slack.com/archives/C03PK0PE257) 频道。
* 在[问题跟踪系统](https://kotl.in/issue)中报告使用 新版 K2 编译器时遇到的问题。
* [启用 **Send usage statistics** 选项](https://www.jetbrains.com/help/idea/settings-usage-statistics.html)，允许 JetBrains 收集有关 K2 使用情况的匿名数据。

## 语言 {id=language}

随着 Kotlin 不断发展，我们在 1.8.20 中提供了以下语言新特性的预览版。

* [用更现代、更高效的方式替代枚举类的 values 函数](#a-modern-and-performant-replacement-of-the-enum-class-values-function)
* [与数据类相呼应的数据对象](#preview-of-data-objects-for-symmetry-with-data-classes)
* [放宽对内联类中带函数体的次构造函数的限制](#preview-of-lifting-restriction-on-secondary-constructors-with-bodies-in-inline-classes)

### 用更现代、更高效的方式替代枚举类的 values 函数 {id=a-modern-and-performant-replacement-of-the-enum-class-values-function}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。使用前需要选择加入（详见下文），请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见。
>
{style="warning"}

枚举类有一个由编译器合成的 `values()` 函数，返回一个包含所有已定义枚举常量的数组。不过，在 Kotlin 和 Java 中使用数组可能会带来[潜在的性能问题](https://github.com/Kotlin/KEEP/blob/master/proposals/enum-entries.md#examples-of-performance-issues)。此外，大多数 API 使用集合，最终还需要进行转换。为了解决这些问题，我们为枚举类引入了 `entries` 属性，用来替代 `values()` 函数。访问 `entries` 属性时，会返回一个预先分配的不可变列表，其中包含所有已定义的枚举常量。

> 我们仍支持 `values()` 函数，但建议改用 `entries` 属性。
>
{style="tip"}

```kotlin
enum class Color(val colorName: String, val rgb: String) {
    RED("Red", "#FF0000"),
    ORANGE("Orange", "#FF7F00"),
    YELLOW("Yellow", "#FFFF00")
}

@OptIn(ExperimentalStdlibApi::class)
fun findByRgb(rgb: String): Color? = Color.entries.find { it.rgb == rgb }
```
{validate="false"}

#### 如何启用 entries 属性 {id=how-to-enable-the-entries-property}

要试用此功能，请通过 `@OptIn(ExperimentalStdlibApi::class)` 选择加入，并启用编译器选项 `-language-version 1.9`。在 Gradle 项目中，可以将以下内容添加到 `build.gradle(.kts)` 文件中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks
    .withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask<*>>()
    .configureEach {
        compilerOptions
            .languageVersion
            .set(
                org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
            )
    }
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks
    .withType(org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask.class)
    .configureEach {
        compilerOptions.languageVersion =
            org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
    }
```

</tab>
</tabs>

> 从 IntelliJ IDEA 2023.1 开始，如果已选择加入此功能，IDE 中的相应检查会提示你将 `values()` 改为 `entries`，并提供快速修复。
>
{style="tip"}

有关此提案的详细信息，请参见 [KEEP 说明](https://github.com/Kotlin/KEEP/blob/master/proposals/enum-entries.md)。

### 与数据类相呼应的数据对象预览 {id=preview-of-data-objects-for-symmetry-with-data-classes}

使用数据对象可以声明具有单例语义且 `toString()` 输出简洁的对象。以下代码展示了在对象声明中添加 `data` 关键字如何改善 `toString()` 输出的可读性。

```kotlin
package org.example
object MyObject
data object MyDataObject

fun main() {
    println(MyObject) // org.example.MyObject@1f32e575
    println(MyDataObject) // MyDataObject
}
```

数据对象（`data object`）可以方便地与 `data class` 声明配合使用，因此尤其适合 `sealed` 层次结构（例如 `sealed class` 或 `sealed interface` 层次结构）。在以下代码中，将 `EndOfFile` 声明为 `data object` 而非常规 `object`，就能得到易读的 `toString` 输出，无需手动重写该函数。这样就与同一层次结构中的数据类定义保持了一致。

```kotlin
sealed interface ReadResult
data class Number(val number: Int) : ReadResult
data class Text(val text: String) : ReadResult
data object EndOfFile : ReadResult

fun main() {
    println(Number(7)) // Number(number=7)
    println(EndOfFile) // EndOfFile
}
```

#### 数据对象的语义 {id=semantics-of-data-objects}

自 [Kotlin 1.7.20](whatsnew1720.md#improved-string-representations-for-singletons-and-sealed-class-hierarchies-with-data-objects) 首次推出数据对象预览版以来，我们进一步完善了其语义。编译器现在会自动为数据对象生成一些便捷函数。

##### toString

数据对象的 `toString()` 函数返回对象的简单名称。

```kotlin
data object MyDataObject {
    val x: Int = 3
}

fun main() {
    println(MyDataObject) // MyDataObject
}
```

##### equals 和 hashCode {id=equals-and-hashcode}

`data object` 的 `equals()` 函数确保所有与该 `data object` 类型相同的对象都被视为相等。通常，运行时只会有一个数据对象实例，毕竟 `data object` 声明的是单例。但在极少数情况下，运行时可能会创建同一类型的另一个对象，例如通过 `java.lang.reflect` 使用平台反射，或使用底层调用该 API 的 JVM 序列化库。即便如此，这些对象也会被视为相等。

比较数据对象（`data object`）时，务必只比较结构是否相等（使用 `==` 运算符），切勿比较引用是否相等（使用 `===` 运算符）。这样可以避免在运行时存在多个数据对象实例的情况下出错。以下代码展示了这种特殊情况。

```kotlin
import java.lang.reflect.Constructor

data object MySingleton

fun main() {
    val evilTwin = createInstanceViaReflection()

    println(MySingleton) // MySingleton
    println(evilTwin) // MySingleton

    // Even when a library forcefully creates a second instance of MySingleton, its `equals` method returns true:
    println(MySingleton == evilTwin) // true

    // Do not compare data objects via ===.
    println(MySingleton === evilTwin) // false
}

fun createInstanceViaReflection(): MySingleton {
    // Kotlin reflection does not permit the instantiation of data objects.
    // This creates a new MySingleton instance "by force" (i.e., Java platform reflection)
    // Don't do this yourself!
    return (MySingleton.javaClass.declaredConstructors[0].apply { isAccessible = true } as Constructor<MySingleton>).newInstance()
}
```

生成的 `hashCode()` 函数与 `equals()` 函数行为一致，因此同一 `data object` 的所有运行时实例都具有相同的哈希码。

##### 数据对象没有 copy 和 componentN 函数 {id=no-copy-and-componentn-functions-for-data-objects}

虽然 `data object` 和 `data class` 声明经常一起使用，也有一些相似之处，但编译器不会为 `data object` 生成以下函数。

由于 `data object` 用来声明单例对象，编译器不会生成 `copy()` 函数。单例模式要求一个类只能有一个实例，允许创建实例的副本就会违反这一限制。

此外，与 `data class` 不同，`data object` 没有任何数据属性。解构这样的对象没有意义，因此编译器不会生成 `componentN()` 函数。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-4107) 上反馈对该功能的意见。

#### 如何启用数据对象预览 {id=how-to-enable-the-data-objects-preview}

要试用此功能，请启用编译器选项 `-language-version 1.9`。在 Gradle 项目中，可以将以下内容添加到 `build.gradle(.kts)` 文件中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks
    .withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask<*>>()
    .configureEach {
        compilerOptions
            .languageVersion
            .set(
                org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
            )
    }
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks
    .withType(org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask.class)
    .configureEach {
        compilerOptions.languageVersion =
            org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
    }
```

</tab>
</tabs>

### 预览内联类中带函数体的次构造函数 {id=preview-of-lifting-restriction-on-secondary-constructors-with-bodies-in-inline-classes}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。使用前需要选择加入（详见下文），请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见。
>
{style="warning"}

Kotlin 1.8.20 放宽了在[内联类](inline-classes.md)中使用带函数体的次构造函数的限制。

为了让初始化语义清晰，内联类最初只允许有一个公开的主构造函数，不能有 `init` 块或次构造函数。因此，无法封装底层值，也无法创建表示受约束值的内联类。

Kotlin 1.4.30 取消了对 `init` 块的限制，解决了上述问题。现在我们更进一步，在预览模式下允许使用带函数体的次构造函数。

```kotlin
@JvmInline
value class Person(private val fullName: String) {
    // Allowed since Kotlin 1.4.30:
    init { 
        check(fullName.isNotBlank()) {
            "Full name shouldn't be empty"
        }
    }

    // Preview available since Kotlin 1.8.20:
    constructor(name: String, lastName: String) : this("$name $lastName") {
        check(lastName.isNotBlank()) {
            "Last name shouldn't be empty"
        }
    }
}
```

#### 如何启用带函数体的次构造函数 {id=how-to-enable-secondary-constructors-with-bodies}

要试用此功能，请启用编译器选项 `-language-version 1.9`。在 Gradle 项目中，可以将以下内容添加到 `build.gradle(.kts)` 中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks
    .withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask<*>>()
    .configureEach {
        compilerOptions
            .languageVersion
            .set(
                org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
            )
    }
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks
    .withType(org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask.class)
    .configureEach {
        compilerOptions.languageVersion =
            org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
    }
```

</tab>
</tabs>


欢迎试用此功能并在 [YouTrack](https://kotl.in/issue) 上提交问题报告，帮助我们在 Kotlin 1.9.0 中默认启用该功能。

有关 Kotlin 内联类的演进历程，请参见[此 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/inline-classes.md)。

## 新增 Kotlin/Wasm 目标 {id=new-kotlin-wasm-target}

Kotlin/Wasm（Kotlin WebAssembly）在此版本中进入[实验阶段](components-stability.md#stability-levels-explained)。Kotlin 团队看好 [WebAssembly](https://webassembly.org/) 的发展前景，希望找到更好的方式，让你在使用它的同时充分发挥 Kotlin 的优势。

WebAssembly 使用自己的虚拟机运行，因此其二进制格式与平台无关。几乎所有现代浏览器都已支持 WebAssembly 1.0。配置 WebAssembly 运行环境时，只需启用 Kotlin/Wasm 所依赖的实验性垃圾回收模式。详细步骤请参见[如何启用 Kotlin/Wasm](#how-to-enable-kotlin-wasm)。

新的 Kotlin/Wasm 目标有以下几项突出优势。

* Kotlin/Wasm 无需使用 LLVM，因此编译速度比 Kotlin/Native 的 `wasm32` 目标更快。
* 借助 [Wasm 垃圾回收](https://github.com/WebAssembly/gc)，与 `wasm32` 目标相比，Kotlin/Wasm 更易于与 JS 互操作并与浏览器集成。
* Wasm 字节码紧凑且易于解析，因此应用的启动速度可能比使用 Kotlin/JS 和 JavaScript 时更快。
* Wasm 是静态类型语言，因此应用的运行时性能优于 Kotlin/JS 和 JavaScript。

从 1.8.20 版本开始，可以在实验性项目中使用 Kotlin/Wasm。我们为 Kotlin/Wasm 提供了开箱即用的 Kotlin 标准库（`stdlib`）和测试库（`kotlin.test`）。后续版本将增加 IDE 支持。

[观看此 YouTube 视频，进一步了解 Kotlin/Wasm](https://www.youtube.com/watch?v=-pqz9sKXatw)。

### 如何启用 Kotlin/Wasm {id=how-to-enable-kotlin-wasm}

要启用并测试 Kotlin/Wasm，请更新 `build.gradle.kts` 文件。

```kotlin
plugins {
    kotlin("multiplatform") version "1.8.20"
}

kotlin {
    wasm {
        binaries.executable()
        browser {
        }
    }
    sourceSets {
        val commonMain by getting
        val commonTest by getting {
            dependencies {
                implementation(kotlin("test"))
            }
        }
        val wasmMain by getting
        val wasmTest by getting
    }
}
```

> 查看[包含 Kotlin/Wasm 示例的 GitHub 仓库](https://github.com/Kotlin/kotlin-wasm-examples)。
>
{style="tip"}

要运行 Kotlin/Wasm 项目，需要更新目标环境的设置。

<tabs>
<tab title="Chrome">

* 对于 109 版

  使用命令行参数 `--js-flags=--experimental-wasm-gc` 运行应用。

* 对于 110 及更高版本

    1. 在浏览器中打开 `chrome://flags/#enable-webassembly-garbage-collection`。
    2. 启用 **WebAssembly Garbage Collection**。
    3. 重启浏览器。

</tab>
<tab title="Firefox">

对于 109 及更高版本

1. 在浏览器中打开 `about:config`。
2. 启用 `javascript.options.wasm_function_references` 和 `javascript.options.wasm_gc` 选项。
3. 重启浏览器。

</tab>
<tab title="Edge">

对于 109 及更高版本

使用命令行参数 `--js-flags=--experimental-wasm-gc` 运行应用。

</tab>
</tabs>

### 反馈 Kotlin/Wasm 的使用体验 {id=leave-your-feedback-on-kotlinwasm}

欢迎提出任何反馈！

* 通过 Kotlin Slack 直接向开发者反馈。请先[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)，再加入 [#webassembly](https://kotlinlang.slack.com/archives/CDFP59223) 频道。
* 在[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-56492)下报告使用 Kotlin/Wasm 时遇到的问题。

## Kotlin/JVM

Kotlin 1.8.20 提供了 [Java 合成属性引用的预览版](#preview-of-java-synthetic-property-references)，并[默认在 kapt 存根生成任务中支持 JVM IR 后端](#support-for-the-jvm-ir-backend-in-kapt-stub-generating-task-by-default)。

### Java 合成属性引用预览 {id=preview-of-java-synthetic-property-references}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见。
>
{style="warning"}

Kotlin 1.8.20 支持创建对 Java 合成属性的引用。以下面的 Java 代码为例。

```java
public class Person {
    private String name;
    private int age;

    public Person(String name, int age) {
        this.name = name;
        this.age = age;
    }

    public String getName() {
        return name;
    }

    public int getAge() {
        return age;
    }
}
```

Kotlin 一直允许使用 `person.age` 这样的写法，其中 `age` 是合成属性。现在还可以创建 `Person::age` 和 `person::age` 这样的引用。对 `name` 也可以使用相同的写法。

```kotlin
val persons = listOf(Person("Jack", 11), Person("Sofie", 12), Person("Peter", 11))
persons
    // Call a reference to Java synthetic property:
    .sortedBy(Person::age)
    // Call Java getter via the Kotlin property syntax:
    .forEach { person -> println(person.name) }
```
{validate="false"}

#### 如何启用 Java 合成属性引用 {id=how-to-enable-java-synthetic-property-references}

要试用此功能，请启用编译器选项 `-language-version 1.9`。在 Gradle 项目中，可以将以下内容添加到 `build.gradle(.kts)` 中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks
    .withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask<*>>()
    .configureEach {
        compilerOptions
            .languageVersion
            .set(
                org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
            )
    }
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks
    .withType(org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask.class)
    .configureEach {
        compilerOptions.languageVersion =
            org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
    }
```

</tab>
</tabs>

### kapt 存根生成任务默认支持 JVM IR 后端 {id=support-for-the-jvm-ir-backend-in-kapt-stub-generating-task-by-default}

在 Kotlin 1.7.20 中，我们[为 kapt 存根生成任务添加了对 JVM IR 后端的支持](whatsnew1720.md#support-for-the-jvm-ir-backend-in-kapt-stub-generating-task)。从此版本开始，默认启用这项支持，无需再在 `gradle.properties` 中指定 `kapt.use.jvm.ir=true`。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-49682) 上反馈对该功能的意见。

## Kotlin/Native

Kotlin 1.8.20 更新了 Kotlin/Native 支持的目标，改进了与 Objective-C 的互操作性和 CocoaPods Gradle 插件，还带来了其他更新。

* [Kotlin/Native 目标更新](#update-for-kotlin-native-targets)
* [弃用旧版内存管理器](#deprecation-of-the-legacy-memory-manager)
* [支持含 @import 指令的 Objective-C 头文件](#support-for-objective-c-headers-with-import-directives)
* [CocoaPods Gradle 插件支持仅链接模式](#support-for-the-link-only-mode-in-cocoapods-gradle-plugin)
* [将 UIKit 中的 Objective-C 扩展导入为类成员](#import-objective-c-extensions-as-class-members-in-uikit)
* [在编译器中重新实现编译器缓存管理](#reimplementation-of-compiler-cache-management-in-the-compiler)
* [弃用 CocoaPods Gradle 插件中的 `useLibraries()`](#deprecation-of-uselibraries-in-cocoapods-gradle-plugin)
  
### Kotlin/Native 目标更新 {id=update-for-kotlin-native-targets}
  
Kotlin 团队决定重新审视 Kotlin/Native 支持的目标列表，将目标划分为不同的支持级别，并从 Kotlin 1.8.20 开始弃用部分目标。有关受支持和已弃用目标的完整列表，请参见 [Kotlin/Native 目标支持](native-target-support.md)。

以下目标在 Kotlin 1.8.20 中已弃用，将在 1.9.20 中移除。

* `iosArm32`
* `watchosX86`
* `wasm32`
* `mingwX86`
* `linuxArm32Hfp`
* `linuxMips32`
* `linuxMipsel32`

其余目标根据 Kotlin/Native 编译器对它们的支持和测试程度分为三个级别。目标的支持级别可能会调整。例如，鉴于 `iosArm64` 对 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 的重要性，我们将尽力在未来提供全面支持。

如果你是库作者，可根据这些级别决定在 CI 工具中测试哪些目标、跳过哪些目标。Kotlin 团队开发 [kotlinx.coroutines](coroutines-guide.md) 等 Kotlin 官方库时也会采用同样的做法。

请阅读我们的[博客文章](https://blog.jetbrains.com/kotlin/2023/02/update-regarding-kotlin-native-targets/)，详细了解这些变更的原因。

### 弃用旧版内存管理器 {id=deprecation-of-the-legacy-memory-manager}

旧版内存管理器从 1.8.20 开始弃用，将在 1.9.20 中移除。[新版内存管理器](native-memory-manager.md)从 1.7.20 开始默认启用，之后我们一直在改进其稳定性和性能。

如果仍在使用旧版内存管理器，请从 `gradle.properties` 中移除 `kotlin.native.binary.memoryModel=strict` 选项，并按照[迁移指南](native-migration-guide.md)进行必要的修改。

新版内存管理器不支持 `wasm32` 目标。该目标也已[从此版本开始](#update-for-kotlin-native-targets)弃用，将在 1.9.20 中移除。

### 支持含 @import 指令的 Objective-C 头文件 {id=support-for-objective-c-headers-with-import-directives}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。使用前需要选择加入（详见下文），请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见。
>
{style="warning"}

Kotlin/Native 现在可以导入含 `@import` 指令的 Objective-C 头文件。使用带有自动生成的 Objective-C 头文件的 Swift 库，或使用 CocoaPods 依赖中以 Swift 编写的类时，这项功能很实用。

此前，cinterop 工具不支持 `-fmodules` 选项，因而无法分析通过 `@import` 指令依赖 Objective-C 模块的头文件。

从 Kotlin 1.8.20 开始，可以使用含 `@import` 的 Objective-C 头文件。为此，请在定义文件中通过 `compilerOpts` 将 `-fmodules` 选项传给编译器。如果使用 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)，请在 `pod()` 函数的配置块中按以下方式指定 cinterop 选项。

```kotlin
kotlin {
    ios()

    cocoapods {
        summary = "CocoaPods test library"
        homepage = "https://github.com/JetBrains/kotlin"

        ios.deploymentTarget = "13.5"

        pod("PodName") {
            extraOpts = listOf("-compiler-option", "-fmodules")
        }
    }
}
```

这是一项[备受期待的功能](https://youtrack.jetbrains.com/issue/KT-39120)。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见，帮助我们在未来版本中默认启用此功能。

### CocoaPods Gradle 插件支持仅链接模式 {id=support-for-the-link-only-mode-in-cocoapods-gradle-plugin}

从 Kotlin 1.8.20 开始，可以仅在链接动态框架时使用 Pod 依赖，而不生成 cinterop 绑定。如果已经生成了 cinterop 绑定，这项功能就能派上用场。

假设项目有两个模块，一个库和一个应用。库依赖某个 Pod，但只生成 `.klib`，不生成框架。应用依赖该库并生成动态框架。这时，需要将该框架与库所依赖的 Pod 链接起来，但由于已为库生成了 cinterop 绑定，因此无需再次生成。

要启用此功能，请在添加 Pod 依赖时使用 `linkOnly` 选项或相应的构建器属性。

```kotlin
cocoapods {
    summary = "CocoaPods test library"
    homepage = "https://github.com/JetBrains/kotlin"

    pod("Alamofire", linkOnly = true) {
        version = "5.7.0"
    }
}
```

> 如果对静态框架使用此选项，Pod 依赖将被完全移除，因为静态框架链接时不会使用 Pod。
>
{style="note"}

### 将 UIKit 中的 Objective-C 扩展导入为类成员 {id=import-objective-c-extensions-as-class-members-in-uikit}

从 Xcode 14.1 开始，部分 Objective-C 类的方法移入了分类（category），成为分类成员。这改变了生成的 Kotlin API，这些方法被导入为 Kotlin 扩展，而非成员方法。

在使用 UIKit 重写方法时，你可能遇到过由此引发的问题。例如，在 Kotlin 中创建 UIView 的子类时，无法再重写 `drawRect()` 或 `layoutSubviews()` 方法。

从 1.8.20 开始，与 NSView 或 UIView 类在同一头文件中声明的分类成员会被导入为相应类的成员。因此，在 NSView 和 UIView 的子类中可以像重写其他方法一样轻松地重写这些方法。

如果一切顺利，我们计划对所有 Objective-C 类默认启用此行为。

### 在编译器中重新实现编译器缓存管理 {id=reimplementation-of-compiler-cache-management-in-the-compiler}

为了加快编译器缓存机制的演进，我们将编译器缓存管理从 Kotlin Gradle 插件移至 Kotlin/Native 编译器中。这为多项重要改进铺平了道路，包括缩短编译时间和提高编译器缓存的灵活性。

如果遇到问题，需要恢复原有行为，请使用 Gradle 属性 `kotlin.native.cacheOrchestration=gradle`。

欢迎[在 YouTrack 上](https://kotl.in/issue)反馈意见。

### 弃用 CocoaPods Gradle 插件中的 useLibraries() {id=deprecation-of-uselibraries-in-cocoapods-gradle-plugin}

Kotlin 1.8.20 开始逐步弃用 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)中用于静态库的 `useLibraries()` 函数。

最初引入 `useLibraries()` 函数是为了支持依赖包含静态库的 Pod。如今这种情况已很少见。大多数 Pod 都以源码形式分发，而二进制分发通常采用 Objective-C 框架或 XCFramework。

由于该函数很少有人使用，而且引发的问题增加了 Kotlin CocoaPods Gradle 插件的开发难度，我们决定将其弃用。

有关框架和 XCFramework 的详细信息，请参见[构建最终的原生二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)。

## Kotlin Multiplatform

为了改善开发体验，Kotlin 1.8.20 为 Kotlin Multiplatform 带来了以下更新。

* [设置源码集层次结构的新方式](#new-approach-to-source-set-hierarchy)
* [Kotlin Multiplatform 对 Gradle 复合构建的预览支持](#preview-of-gradle-composite-builds-support-in-kotlin-multiplatform)
* [改进 Xcode 中的 Gradle 错误输出](#improved-output-for-gradle-errors-in-xcode)

### 设置源码集层次结构的新方式 {id=new-approach-to-source-set-hierarchy}

> 这种设置源码集层次结构的新方式处于[实验阶段](components-stability.md#stability-levels-explained)，在未来的 Kotlin 版本中可能发生变化，恕不另行通知。使用前需要选择加入（详见下文）。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见。
>
{style="warning"}

Kotlin 1.8.20 为多平台项目提供了一种设置源码集层次结构的新方式，即默认目标层次结构。我们希望用这种方式取代 `ios` 等存在[设计缺陷](#why-replace-shortcuts)的目标快捷配置。

默认目标层次结构的原理很简单。你只需显式声明项目要编译到的所有目标，Kotlin Gradle 插件就会根据这些目标自动创建共享源码集。

#### 设置项目 {id=set-up-your-project}

以下面这个简单的多平台移动应用为例。

```kotlin
@OptIn(ExperimentalKotlinGradlePluginApi::class)
kotlin {
    // Enable the default target hierarchy:
    targetHierarchy.default()

    android()
    iosArm64()
    iosSimulatorArm64()
}
```

可以把默认目标层次结构看作涵盖所有可能的目标及其共享源码集的模板。在代码中声明 `android`、`iosArm64` 和 `iosSimulatorArm64` 这几个最终目标后，Kotlin Gradle 插件会从模板中找到合适的共享源码集并为你创建它们。最终得到的层次结构如下图所示。

![使用默认目标层次结构的示例](default-hierarchy-example.svg){thumbnail="true" width="350" thumbnail-same-file="true"}

绿色表示项目中实际创建的源码集，灰色表示默认模板中被忽略的源码集。例如，由于项目中没有 watchOS 目标，Kotlin Gradle 插件就没有创建 `watchos` 源码集。

如果添加 `watchosArm64` 等 watchOS 目标，插件就会创建 `watchos` 源码集，并将 `apple`、`native` 和 `common` 源码集中的代码也编译到 `watchosArm64`。

默认目标层次结构的完整示意图见[文档](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html#default-hierarchy-template)。

> 在这个示例中，`apple` 和 `native` 源码集只会编译到 `iosArm64` 和 `iosSimulatorArm64` 目标。因此，尽管名称看起来适用范围更广，这两个源码集都能访问完整的 iOS API。对于 `native` 之类的源码集，这可能有违直觉，因为你可能认为它只能访问所有原生目标都支持的 API。这种行为未来可能发生变化。
>
{style="note"}

#### 为什么要替换快捷配置 {collapsible="true" id=why-replace-shortcuts}

创建源码集层次结构可能需要大量配置，容易出错，对初学者也不够友好。我们之前的解决方案是引入 `ios` 等快捷配置，自动创建一部分层次结构。但实践表明，快捷配置有一个很大的设计缺陷，就是难以更改。

以 `ios` 快捷配置为例，它只创建 `iosArm64` 和 `iosX64` 两个目标。这可能令人困惑，在搭载 M1 芯片的主机上开发时还可能引发问题，因为这些主机还需要 `iosSimulatorArm64` 目标。然而，直接在快捷配置中添加 `iosSimulatorArm64` 目标可能会给用户项目带来很大影响。

* `iosMain` 源码集中使用的所有依赖项都必须支持 `iosSimulatorArm64` 目标，否则依赖解析就会失败。
* 添加新目标后，`iosMain` 中使用的某些原生 API 可能不再可用（不过，添加 `iosSimulatorArm64` 时不太可能出现这种情况）。
* 某些情况下，例如在搭载 Intel 处理器的 MacBook 上开发个人小项目时，你可能根本不需要这项改动。

事实证明，快捷配置没能解决层次结构配置的问题，因此我们后来停止添加新的快捷配置。

默认目标层次结构乍看与快捷配置相似，但两者有一个关键区别，即**用户必须显式指定目标集合**。这个集合决定项目的编译与发布方式，以及项目如何参与依赖解析。由于目标集合是固定的，Kotlin Gradle 插件默认配置的变化对整个生态系统的影响应该会显著减小，借助工具辅助迁移也会容易得多。

#### 如何启用默认层次结构 {id=how-to-enable-the-default-hierarchy}

这项新功能处于[实验阶段](components-stability.md#stability-levels-explained)。在 Kotlin Gradle 构建脚本中，需要通过 `@OptIn(ExperimentalKotlinGradlePluginApi::class)` 选择加入。

详情请参见[分层项目结构](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html#default-hierarchy-template)。

#### 提供反馈 {id=leave-feedback}

对多平台项目而言，这是一项重大变更。欢迎[反馈意见](https://kotl.in/issue)，帮助我们进一步完善它。

### Kotlin Multiplatform 对 Gradle 复合构建的预览支持 {id=preview-of-gradle-composite-builds-support-in-kotlin-multiplatform}

> 从 Kotlin Gradle 插件 1.8.20 开始，Gradle 构建已支持此功能。要在 IDE 中使用此功能，请使用 IntelliJ IDEA 2023.1 Beta 2 (231.8109.2) 或更高版本，搭配 Kotlin Gradle 插件 1.8.20 和任意版本的 Kotlin IDE 插件。
>
{style="note"}

从 1.8.20 开始，Kotlin Multiplatform 支持 [Gradle 复合构建](https://docs.gradle.org/current/userguide/composite_builds.html)。复合构建可以将不同项目的构建或同一项目中不同部分的构建合并到一次构建中。

由于一些技术难题，Kotlin Multiplatform 此前仅部分支持 Gradle 复合构建。Kotlin 1.8.20 提供了改进版支持的预览，预计可以适用于更多类型的项目。要试用此功能，请将以下选项添加到 `gradle.properties` 中。

```none
kotlin.mpp.import.enableKgpDependencyResolution=true
```

此选项会启用新导入模式的预览版。除了支持复合构建外，我们还修复了一些重要问题，并做了多项改进，让多平台项目的导入过程更加稳定顺畅。

#### 已知问题 {id=known-issues}

目前仍是预览版，稳定性有待进一步提升，导入时可能会遇到一些问题。以下是我们计划在 Kotlin 1.8.20 正式发布之前修复的已知问题。

* 目前尚未提供适用于 IntelliJ IDEA 2023.1 EAP 的 Kotlin 1.8.20 插件。不过，仍可将 Kotlin Gradle 插件版本设为 1.8.20，在此 IDE 中试用复合构建。
* 如果项目包含指定了 `rootProject.name` 的构建，复合构建可能无法解析 Kotlin 元数据。临时解决方案及详情请参见[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-56536)。

欢迎试用此功能并在 [YouTrack](https://kotl.in/issue) 上提交问题报告，帮助我们在 Kotlin 1.9.0 中默认启用该功能。

### 改进 Xcode 中的 Gradle 错误输出 {id=improved-output-for-gradle-errors-in-xcode}

在 Xcode 中构建多平台项目遇到问题时，你可能见过“Command PhaseScriptExecution failed with a nonzero exit code”这条错误消息。它表明调用 Gradle 失败，但对定位问题帮助不大。

从 Kotlin 1.8.20 开始，Xcode 可以解析 Kotlin/Native 编译器的输出。此外，Gradle 构建失败时，Xcode 中还会显示引发此次失败的根异常的错误消息。在大多数情况下，这有助于查明问题的根源。

![改进 Xcode 中的 Gradle 错误输出](xcode-gradle-output.png){width=700}

用于集成 Xcode 的标准 Gradle 任务默认启用此行为。例如，`embedAndSignAppleFrameworkForXcode` 任务可以将多平台项目中的 iOS 框架连接到 Xcode 中的 iOS 应用。也可以通过 Gradle 属性 `kotlin.native.useXcodeMessageStyle` 启用或禁用此行为。

## Kotlin/JavaScript

Kotlin 1.8.20 改变了生成 TypeScript 定义的方式，还改进了调试体验。

* [从 Gradle 插件中移除 Dukat 集成](#removal-of-dukat-integration-from-gradle-plugin)
* [在源码映射中保留 Kotlin 变量名和函数名](#kotlin-variable-and-function-names-in-source-maps)
* [选择启用 TypeScript 定义文件生成](#opt-in-for-generation-of-typescript-definition-files)

### 从 Gradle 插件中移除 Dukat 集成 {id=removal-of-dukat-integration-from-gradle-plugin}

在 Kotlin 1.8.20 中，我们从 Kotlin/JavaScript Gradle 插件中移除了[实验性](components-stability.md#stability-levels-explained)的 Dukat 集成。此集成能够自动将 TypeScript 声明文件（`.d.ts`）转换为 Kotlin 外部声明。

仍可使用 [Dukat 工具](https://github.com/Kotlin/dukat)将 TypeScript 声明文件（`.d.ts`）转换为 Kotlin 外部声明。

> Dukat 工具处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。
>
{style="warning"}

### 在源码映射中保留 Kotlin 变量名和函数名 {id=kotlin-variable-and-function-names-in-source-maps}

为了方便调试，现在可以将 Kotlin 代码中声明的变量名和函数名添加到源码映射中。在 1.8.20 之前，源码映射中没有这些名称，因此调试器中看到的总是生成的 JavaScript 代码中的变量名和函数名。

可以通过 Gradle 文件 `build.gradle.kts` 中的 `sourceMapNamesPolicy` 或编译器选项 `-source-map-names-policy` 配置要添加的内容。下表列出了可用的设置。

| 设置 | 说明 | 输出示例 |
|-------------------------|---------------------------------------------------------------|-----------------------------------|
| `simple-names` | 添加变量名和函数的简单名称（默认）。 | `main` |
| `fully-qualified-names` | 添加变量名和函数的完全限定名。 | `com.example.kjs.playground.main` |
| `no` | 不添加变量名或函数名。 | 不适用 |

以下是 `build.gradle.kts` 文件中的配置示例。

```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.tasks.Kotlin2JsCompile>().configureEach {
    compilercompileOptions.sourceMapNamesPolicy.set(org.jetbrains.kotlin.gradle.dsl.JsSourceMapNamesPolicy.SOURCE_MAP_NAMES_POLICY_FQ_NAMES) // or SOURCE_MAP_NAMES_POLICY_NO, or SOURCE_MAP_NAMES_POLICY_SIMPLE_NAMES
}
```
{validate="false"}

调试工具（例如基于 Chromium 的浏览器提供的调试工具）可以从源码映射中提取原始 Kotlin 名称，使堆栈跟踪更易读。祝你调试顺利！

> 在源码映射中添加变量名和函数名的功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。
>
{style="warning"}

### 选择启用 TypeScript 定义文件生成 {id=opt-in-for-generation-of-typescript-definition-files}

此前，如果项目会生成可执行文件（`binaries.executable()`），Kotlin/JS IR 编译器就会收集所有标有 `@JsExport` 的顶层声明，并自动在 `.d.ts` 文件中生成 TypeScript 定义。

由于有些项目不需要此功能，我们在 Kotlin 1.8.20 中更改了这一行为。如果要生成 TypeScript 定义，必须在 Gradle 构建文件中显式配置。请在 `build.gradle.kts` 文件的 [`js` 部分](js-project-setup.md#execution-environments)添加 `generateTypeScriptDefinitions()`。例如，配置如下。

```kotlin
kotlin {
    js {
        binaries.executable()
        browser {
        }
        generateTypeScriptDefinitions()
    }
}
```
{validate="false"}

> 生成 TypeScript 定义（`d.ts`）的功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。
>
{style="warning"}

## Gradle

除了[多平台插件中的一些特殊情况](https://youtrack.jetbrains.com/issue/KT-55751)外，Kotlin 1.8.20 完全兼容 Gradle 6.8 至 7.6。你也可以使用更新的 Gradle 版本，直至最新版，但可能会遇到弃用警告，某些 Gradle 新功能也可能无法使用。

此版本带来了以下变更。

* [Gradle 插件版本对齐的新机制](#new-gradle-plugins-versions-alignment)
* [Gradle 默认启用新的 JVM 增量编译机制](#new-jvm-incremental-compilation-by-default-in-gradle)
* [精确备份编译任务的输出](#precise-backup-of-compilation-tasks-outputs)
* [所有 Gradle 版本都支持惰性创建 Kotlin/JVM 任务](#lazy-kotlin-jvm-tasks-creation-for-all-gradle-versions)
* [为编译任务的 destinationDirectory 指定非默认位置](#non-default-location-of-compile-tasks-destinationdirectory)
* [可选择不向 HTTP 统计服务报告编译器参数](#ability-to-opt-out-from-reporting-compiler-arguments-to-an-http-statistics-service)

### Gradle 插件版本对齐的新机制 {id=new-gradle-plugins-versions-alignment}

Gradle 提供了一种确保必须协同工作的依赖项始终[保持版本对齐](https://docs.gradle.org/current/userguide/dependency_version_alignment.html#aligning_versions_natively_with_gradle)的方法。Kotlin 1.8.20 也采用了这种方法，并默认启用，无需更改或更新配置。此外，也无需再使用[这一解析 Kotlin Gradle 插件传递依赖的临时解决方案](whatsnew18.md#resolution-of-kotlin-gradle-plugins-transitive-dependencies)。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-54691) 上反馈对该功能的意见。

### Gradle 默认启用新的 JVM 增量编译机制 {id=new-jvm-incremental-compilation-by-default-in-gradle}

[从 Kotlin 1.7.0 开始提供](whatsnew17.md#a-new-approach-to-incremental-compilation)的新增量编译机制现在默认启用，无需再在 `gradle.properties` 中指定 `kotlin.incremental.useClasspathSnapshot=true`。

欢迎在 YouTrack 中[提交问题](https://kotl.in/issue)，向我们反馈意见。

### 精确备份编译任务的输出 {id=precise-backup-of-compilation-tasks-outputs}

> 精确备份编译任务输出的功能处于[实验阶段](components-stability.md#stability-levels-explained)。要使用此功能，请将 `kotlin.compiler.preciseCompilationResultsBackup=true` 添加到 `gradle.properties` 中。欢迎在 [YouTrack](https://kotl.in/issue/experimental-ic-optimizations) 上反馈意见。
>
{style="warning"}

从 Kotlin 1.8.20 开始，可以启用精确备份，只备份 Kotlin 在[增量编译](gradle-compilation-and-caches.md#incremental-compilation)中重新编译的类。全量备份和精确备份都能帮助你在出现编译错误后重新进行增量构建。与全量备份相比，精确备份还能节省构建时间。对于大型项目或有大量任务执行备份的项目，全量备份可能占用**相当可观**的构建时间，尤其是当项目位于速度较慢的机械硬盘上时。

这项优化处于实验阶段。要启用它，请在 `gradle.properties` 文件中添加 Gradle 属性 `kotlin.compiler.preciseCompilationResultsBackup`。

```none
kotlin.compiler.preciseCompilationResultsBackup=true
```

#### JetBrains 使用精确备份的示例 {collapsible="true" id=example-of-precise-backup-usage-in-jetbrains}

下列图表展示了精确备份与全量备份的对比。

![全量备份与精确备份对比](comparison-of-full-and-precise-backups.png){width=700}

前两张图展示了在 Kotlin 项目中进行以下两种改动后，精确备份对构建 Kotlin Gradle 插件的影响。

1. 在许多模块都依赖的模块中添加一个新的公开方法，对 [ABI](https://en.wikipedia.org/wiki/Application_binary_interface) 做小幅改动。
2. 在没有其他模块依赖的模块中添加一个私有函数，做一处不影响 ABI 的小改动。

第三张图展示了在 [Space](https://www.jetbrains.com/space/) 项目中，对许多模块都依赖的 Kotlin/JS 模块做一处不影响 ABI 的小改动（添加一个私有函数）后，精确备份对构建 Web 前端的影响。

这些测量是在配备 Apple M1 Max 处理器的计算机上完成的。不同计算机的结果会略有差异。影响性能的因素包括但不限于以下几点。

* [Kotlin 守护进程](gradle-compilation-and-caches.md#the-kotlin-daemon-and-how-to-use-it-with-gradle)和 [Gradle 守护进程](https://docs.gradle.org/current/userguide/gradle_daemon.html)的预热程度。
* 磁盘的读写速度。
* CPU 的型号和繁忙程度。
* 受改动影响的模块及其规模。
* 改动是否影响 ABI。

#### 通过构建报告评估优化效果 {collapsible="true" id=evaluating-optimizations-with-build-reports}

要评估这项优化在你的计算机、项目和使用场景中的效果，可以使用 [Kotlin 构建报告](gradle-compilation-and-caches.md#build-reports)。请将以下属性添加到 `gradle.properties` 文件中，启用文本文件格式的报告。

```none
kotlin.build.report.output=file
```

以下是启用精确备份之前的报告片段示例。

```none
Task ':kotlin-gradle-plugin:compileCommonKotlin' finished in 0.59 s
<...>
Time metrics:
 Total Gradle task time: 0.59 s
 Task action before worker execution: 0.24 s
  Backup output: 0.22 s // Pay attention to this number 
<...>
```

以下是启用精确备份之后的报告片段示例。

```none
Task ':kotlin-gradle-plugin:compileCommonKotlin' finished in 0.46 s
<...>
Time metrics:
 Total Gradle task time: 0.46 s
 Task action before worker execution: 0.07 s
  Backup output: 0.05 s // The time has reduced
 Run compilation in Gradle worker: 0.32 s
  Clear jar cache: 0.00 s
  Precise backup output: 0.00 s // Related to precise backup
  Cleaning up the backup stash: 0.00 s // Related to precise backup
<...>
```

### 所有 Gradle 版本都支持惰性创建 Kotlin/JVM 任务
{id=lazy-kotlin-jvm-tasks-creation-for-all-gradle-versions}

对于在 Gradle 7.3 及更高版本上使用 `org.jetbrains.kotlin.gradle.jvm` 插件的项目，Kotlin Gradle 插件不再立即创建和配置 `compileKotlin` 任务。在较低版本的 Gradle 上，插件在试运行时只注册所有任务，不会配置它们。现在 Gradle 7.3 及更高版本也采用相同的行为。

### 为编译任务的 destinationDirectory 指定非默认位置 {id=non-default-location-of-compile-tasks-destinationdirectory}

如果进行了以下任一操作，需要在构建脚本中补充一些代码。

* 更改了 Kotlin/JVM 的 `KotlinJvmCompile`/`KotlinCompile` 任务的 `destinationDirectory` 位置。
* 使用已弃用的 Kotlin/JS/Non-IR [变体](gradle-plugin-variants.md)，并更改了 `Kotlin2JsCompile` 任务的 `destinationDirectory`。

打包 JAR 文件时，需要显式将 `sourceSets.main.kotlin.classesDirectories` 添加到 `sourceSets.main.outputs` 中。

```groovy
tasks.jar(type: Jar) {
    from sourceSets.main.outputs
    from sourceSets.main.kotlin.classesDirectories
}
```

### 可选择不向 HTTP 统计服务报告编译器参数 {id=ability-to-opt-out-from-reporting-compiler-arguments-to-an-http-statistics-service}

现在可以控制 Kotlin Gradle 插件是否在通过 HTTP 发送的[构建报告](gradle-compilation-and-caches.md#build-reports)中包含编译器参数。有时无需报告这些参数。例如，项目包含大量模块时，编译器参数可能占据报告的大量篇幅，却提供不了多少有用信息。现在可以关闭此功能以节省内存。请在 `gradle.properties` 或 `local.properties` 中使用 `kotlin.build.report.include_compiler_arguments=(true|false)` 属性进行设置。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-55323/) 上反馈对该功能的意见。

## 标准库 {id=standard-library}

Kotlin 1.8.20 新增了多项功能，其中一些对 Kotlin/Native 开发尤其有用。

* [支持 AutoCloseable 接口](#support-for-the-autocloseable-interface)
* [支持 Base64 编码和解码](#support-for-base64-encoding)
* [Kotlin/Native 支持 @Volatile](#support-for-volatile-in-kotlin-native)
* [修复 Kotlin/Native 中使用正则表达式时的栈溢出问题](#bug-fix-for-stack-overflow-when-using-regex-in-kotlin-native)

### 支持 AutoCloseable 接口 {id=support-for-the-autocloseable-interface}

> 新的 `AutoCloseable` 接口处于[实验阶段](components-stability.md#stability-levels-explained)，使用前需要通过 `@OptIn(ExperimentalStdlibApi::class)` 或编译器参数 `-opt-in=kotlin.ExperimentalStdlibApi` 选择加入。
>

{style="warning"}

通用标准库新增了 `AutoCloseable` 接口，使你可以通过统一的接口关闭各个库中的资源。在 Kotlin/JVM 中，`AutoCloseable` 接口是 [`java.lang.AutoCloseable`](https://docs.oracle.com/javase/8/docs/api/java/lang/AutoCloseable.html) 的别名。

此外，还新增了扩展函数 `use()`，它对选定的资源执行给定的代码块，无论是否抛出异常，之后都会正确关闭资源。

通用标准库中没有实现 `AutoCloseable` 接口的公开类。在以下示例中，我们定义了 `XMLWriter` 接口，并假设有一个资源实现了该接口。例如，这个资源可以是一个负责打开文件、写入 XML 内容并关闭文件的类。

```kotlin
interface XMLWriter : AutoCloseable {
    fun document(encoding: String, version: String, content: XMLWriter.() -> Unit)
    fun element(name: String, content: XMLWriter.() -> Unit)
    fun attribute(name: String, value: String)
    fun text(value: String)
}

fun writeBooksTo(writer: XMLWriter) {
    writer.use { xml ->
        xml.document(encoding = "UTF-8", version = "1.0") {
            element("bookstore") {
                element("book") {
                    attribute("category", "fiction")
                    element("title") { text("Harry Potter and the Prisoner of Azkaban") }
                    element("author") { text("J. K. Rowling") }
                    element("year") { text("1999") }
                    element("price") { text("29.99") }
                }
                element("book") {
                    attribute("category", "programming")
                    element("title") { text("Kotlin in Action") }
                    element("author") { text("Dmitry Jemerov") }
                    element("author") { text("Svetlana Isakova") }
                    element("year") { text("2017") }
                    element("price") { text("25.19") }
                }
            }
        }
    }
}
```
{validate="false"}

### 支持 Base64 编码 {id=support-for-base64-encoding}

> 新的编码和解码功能处于[实验阶段](components-stability.md#stability-levels-explained)，使用前需要通过 `@OptIn(ExperimentalEncodingApi::class)` 或编译器参数 `-opt-in=kotlin.io.encoding.ExperimentalEncodingApi` 选择加入。
>
{style="warning"}

我们新增了对 Base64 编码和解码的支持，并提供三个实例，各自采用不同的编码方案，行为也有所不同。对于标准的 [Base64 编码方案](https://www.rfc-editor.org/rfc/rfc4648#section-4)，请使用 `Base64.Default` 实例。

对于[适用于 URL 和文件名](https://www.rfc-editor.org/rfc/rfc4648#section-5)的编码方案，请使用 `Base64.UrlSafe` 实例。

对于 [MIME](https://www.rfc-editor.org/rfc/rfc2045#section-6.8) 编码方案，请使用 `Base64.Mime` 实例。使用 `Base64.Mime` 实例时，所有编码函数都会每隔 76 个字符插入一个换行符。解码时会跳过所有非法字符，不会抛出异常。

> `Base64.Default` 实例是 `Base64` 类的伴生对象。因此，可以直接调用 `Base64.encode()` 和 `Base64.decode()`，无需写成 `Base64.Default.encode()` 和 `Base64.Default.decode()`。
>
{style="tip"}

```kotlin
val foBytes = "fo".map { it.code.toByte() }.toByteArray()
Base64.Default.encode(foBytes) // "Zm8="
// Alternatively:
// Base64.encode(foBytes)

val foobarBytes = "foobar".map { it.code.toByte() }.toByteArray()
Base64.UrlSafe.encode(foobarBytes) // "Zm9vYmFy"

Base64.Default.decode("Zm8=") // foBytes
// Alternatively:
// Base64.decode("Zm8=")

Base64.UrlSafe.decode("Zm9vYmFy") // foobarBytes
```
{validate="false"}

还可以使用其他函数将字节编码或解码到已有的缓冲区中，或将编码结果追加到指定的 `Appendable` 类型对象中。

在 Kotlin/JVM 中，我们还添加了扩展函数 `encodingWith()` 和 `decodingWith()`，支持使用输入流和输出流进行 Base64 编码和解码。

### Kotlin/Native 支持 @Volatile {id=support-for-volatile-in-kotlin-native}

> Kotlin/Native 中的 `@Volatile` 处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能移除或更改。使用前需要选择加入（详见下文），请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见。
>
{style="warning"}

如果用 `@Volatile` 标注 `var` 属性，编译器就会标记其幕后字段，使对该字段的每次读写操作都具有原子性，且写入结果始终对其他线程可见。

在 1.8.20 之前，通用标准库已提供 [`kotlin.jvm.Volatile` 注解](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-volatile/)。不过，此注解仅在 JVM 上生效。在 Kotlin/Native 中使用时，它会被忽略，可能导致错误。

在 1.8.20 中，我们引入了通用注解 `kotlin.concurrent.Volatile`，它在 JVM 和 Kotlin/Native 上都能使用。

#### 如何启用 {id=how-to-enable}

要试用此功能，请通过 `@OptIn(ExperimentalStdlibApi::class)` 选择加入，并启用编译器选项 `-language-version 1.9`。在 Gradle 项目中，可以将以下内容添加到 `build.gradle(.kts)` 文件中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks
    .withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask<*>>()
    .configureEach {
        compilerOptions
            .languageVersion
            .set(
                org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
            )
    }
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks
    .withType(org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask.class)
    .configureEach {
        compilerOptions.languageVersion =
            org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9
    }
```

</tab>
</tabs>

### 修复 Kotlin/Native 中使用正则表达式时的栈溢出问题
{id=bug-fix-for-stack-overflow-when-using-regex-in-kotlin-native}

在早期 Kotlin 版本中，如果正则表达式的输入包含大量字符，即便匹配模式很简单，也可能导致崩溃。此问题已在 1.8.20 中解决。详情请参见 [KT-46211](https://youtrack.jetbrains.com/issue/KT-46211)。

## 序列化更新 {id=serialization-updates}

Kotlin 1.8.20 提供了[对 Kotlin K2 编译器的 Alpha 阶段支持](#prototype-serialization-compiler-plugin-for-kotlin-k2-compiler)，并开始[限制通过伴生对象自定义序列化器](#prohibit-implicit-serializer-customization-via-companion-object)。

### 适用于 Kotlin K2 编译器的序列化编译器插件原型 {id=prototype-serialization-compiler-plugin-for-kotlin-k2-compiler}

> K2 对序列化编译器插件的支持处于 [Alpha 阶段](components-stability.md#stability-levels-explained)。要使用这项功能，请[启用 Kotlin K2 编译器](#how-to-enable-the-kotlin-k2-compiler)。
>
{style="warning"}

从 1.8.20 开始，序列化编译器插件可与 Kotlin K2 编译器配合使用。欢迎试用并[向我们反馈意见](#leave-your-feedback-on-the-new-k2-compiler)！

### 禁止通过伴生对象隐式自定义序列化器 {id=prohibit-implicit-serializer-customization-via-companion-object}

目前，可以用 `@Serializable` 注解将类声明为可序列化的，同时在该类的伴生对象上使用 `@Serializer` 注解声明自定义序列化器。

例如，以下代码就采用了这种写法。

```kotlin
import kotlinx.serialization.*

@Serializable
class Foo(val a: Int) {
    @Serializer(Foo::class)
    companion object {
        // Custom implementation of KSerializer<Foo>
    }
}
```

这时，从 `@Serializable` 注解看不出具体使用的是哪个序列化器。实际上，`Foo` 类使用了自定义序列化器。

为避免这种混淆，Kotlin 1.8.20 中的编译器在检测到这种情况时会发出警告，并在警告中提供一种可行的迁移方案。

如果代码中有这种写法，建议按以下方式修改。

```kotlin
import kotlinx.serialization.*

@Serializable(Foo.Companion::class)
class Foo(val a: Int) {
    // Doesn't matter if you use @Serializer(Foo::class) or not
    companion object: KSerializer<Foo> {
        // Custom implementation of KSerializer<Foo>
    }
}
```

这样就可以清楚地看出，`Foo` 类使用的是在伴生对象中声明的自定义序列化器。详情请参见[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-54441)。

> 我们计划在 Kotlin 2.0 中将这一编译器警告升级为错误。如果看到此警告，建议迁移代码。
>
{style="tip"}

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下重要更新。

* [Spring Boot 和 Kotlin 入门](jvm-get-started-spring-boot.md)带你创建一个使用数据库的简单应用，进一步了解 Spring Boot 和 Kotlin 的特性。
* [作用域函数](scope-functions.md)介绍如何使用标准库中的实用作用域函数简化代码。
* [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)介绍如何配置使用 CocoaPods 的环境。

## 安装 Kotlin 1.8.20 {id=install-kotlin-1820}

### 检查 IDE 版本 {id=check-the-ide-version}

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 2022.2 和 2022.3 会自动提示将 Kotlin 插件更新到 1.8.20。IntelliJ IDEA 2023.1 已内置 Kotlin 插件 1.8.20。

Android Studio Flamingo (222) 和 Giraffe (223) 将在后续版本中支持 Kotlin 1.8.20。

可在 [GitHub 发布页面](https://github.com/JetBrains/kotlin/releases/tag/v1.8.20)下载新版命令行编译器。

### 配置 Gradle {id=configure-gradle-settings}

为了正确下载 Kotlin 制品和依赖项，请更新 `settings.gradle(.kts)` 文件以使用 Maven Central 仓库。

```kotlin
pluginManagement {
    repositories {
        mavenCentral()
        gradlePluginPortal()
    }
}
```

如果未指定仓库，Gradle 会使用已经停止服务的 JCenter 仓库，可能导致获取 Kotlin 制品时出现问题。
