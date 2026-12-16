[//]: # (title: Kotlin 1.7.20 新特性)

<web-summary>阅读 Kotlin 1.7.20 发布说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native、JS 的更新，以及对 Gradle 和 Maven 的支持。</web-summary>

<tldr>
   <p>IntelliJ IDEA 2021.3、2022.1 和 2022.2 支持 Kotlin 1.7.20。</p>
</tldr>

_[发布日期：2022 年 9 月 29 日](releases.md#release-history)_

Kotlin 1.7.20 现已发布！主要更新如下：

* [新一代 Kotlin K2 编译器支持 `all-open`、SAM with receiver、Lombok 等编译器插件](#support-for-kotlin-k2-compiler-plugins)。
* [预览用于创建左闭右开区间的 `..<` 运算符](#preview-of-the-operator-for-creating-open-ended-ranges)。
* [默认启用新的 Kotlin/Native 内存管理器](#the-new-kotlin-native-memory-manager-enabled-by-default)。
* [JVM 新增实验性功能：支持底层类型为泛型的内联类](#generic-inline-classes)。

也可以通过这段视频快速了解本次更新：

<video src="https://www.youtube.com/v/OG9npowJgE8" title="Kotlin 1.7.20 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## Kotlin K2 编译器的插件支持 {id=support-for-kotlin-k2-compiler-plugins}

Kotlin 团队继续提升 K2 编译器的稳定性。如 [Kotlin 1.7.0 发布说明](whatsnew17.md#new-kotlin-k2-compiler-for-the-jvm-in-alpha)所述，K2 仍处于 **Alpha** 阶段，但现在已经支持多个编译器插件。你可以关注[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-52604)，跟踪 Kotlin 团队发布的新编译器动态。

从 1.7.20 起，Kotlin K2 编译器支持以下插件：

* [`all-open`](all-open-plugin.md)
* [`no-arg`](no-arg-plugin.md)
* [带接收者的 SAM](sam-with-receiver-plugin.md)
* [Lombok](lombok.md)
* AtomicFU
* `jvm-abi-gen`

> 新版 K2 编译器的 Alpha 版仅适用于 JVM 项目，尚不支持 Kotlin/JS、Kotlin/Native 或其他多平台项目。
>
{style="warning"}

观看以下视频，了解新编译器及其优势：
* [迈向新一代 Kotlin 编译器之路](https://www.youtube.com/watch?v=iTdJJq_LyoY)
* [自顶向下看 K2 编译器](https://www.youtube.com/watch?v=db19VFLZqJM)

### 如何启用 Kotlin K2 编译器 {id=how-to-enable-the-kotlin-k2-compiler}

使用以下编译器选项启用并测试 Kotlin K2 编译器：

```bash
-Xuse-k2
```

可以在 `build.gradle(.kts)` 文件中指定该选项：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.withType<KotlinCompile> {
    kotlinOptions.useK2 = true
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
compileKotlin {
    kotlinOptions.useK2 = true
}
```
</tab>
</tabs>

试试你的 JVM 项目能获得多大的性能提升，并与旧编译器的结果进行比较。

### 反馈新版 K2 编译器的使用体验 {id=leave-your-feedback-on-the-new-k2-compiler}

我们欢迎各种形式的反馈：
* 在 Kotlin Slack 中直接向 K2 开发者反馈：[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)并加入 [#k2-early-adopters](https://kotlinlang.slack.com/archives/C03PK0PE257) 频道。
* 在[问题跟踪系统](https://kotl.in/issue)中报告使用新版 K2 编译器时遇到的任何问题。
* [启用 **Send usage statistics** 选项](https://www.jetbrains.com/help/idea/settings-usage-statistics.html)，允许 JetBrains 收集有关 K2 使用情况的匿名数据。

## 语言 {id=language}

Kotlin 1.7.20 提供了多项语言新特性的预览版，并对构建器类型推断施加了一些限制：

* [预览用于创建左闭右开区间的 ..< 运算符](#preview-of-the-operator-for-creating-open-ended-ranges)
* [新增数据对象声明](#improved-string-representations-for-singletons-and-sealed-class-hierarchies-with-data-objects)
* [构建器类型推断的限制](#new-builder-type-inference-restrictions)

### 预览用于创建左闭右开区间的 ..< 运算符 {id=preview-of-the-operator-for-creating-open-ended-ranges}

> 新运算符处于[实验阶段](components-stability.md#stability-levels-explained)，IDE 对它的支持有限。
>
{style="warning"}

本版引入了新的 `..<` 运算符。Kotlin 已有的 `..` 运算符可以表示一个值区间。新的 `..<` 运算符与 `until` 函数作用相同，用于定义左闭右开区间。

<video src="https://www.youtube.com/watch?v=v0AHdAIBnbs" title="左闭右开区间的新运算符"/>

我们的研究表明，新运算符能更直观地表达左闭右开区间，让人一眼看出区间不包含上界。

下面是在 `when` 表达式中使用 `..<` 运算符的示例：

```kotlin
when (value) {
    in 0.0..<0.25 -> // First quarter
    in 0.25..<0.5 -> // Second quarter
    in 0.5..<0.75 -> // Third quarter
    in 0.75..1.0 ->  // Last quarter  <- Note closed range here
}
```
{validate="false"}

#### 标准库 API 变更 {id=standard-library-api-changes}

Kotlin 通用标准库的 `kotlin.ranges` 包将引入以下类型和操作：

##### 新增 OpenEndRange&lt;T&gt; 接口 {id=new-openendrange-t-interface}

表示左闭右开区间的新接口与现有的 `ClosedRange<T>` 接口非常相似：

```kotlin
interface OpenEndRange<T : Comparable<T>> {
    // Lower bound
    val start: T
    // Upper bound, not included in the range
    val endExclusive: T
    operator fun contains(value: T): Boolean = value >= start && value < endExclusive
    fun isEmpty(): Boolean = start >= endExclusive
}
```
{validate="false"}

##### 让现有可迭代区间实现 OpenEndRange {id=implementing-openendrange-in-the-existing-iterable-ranges}

目前，开发者需要排除上界时，会使用 `until` 函数生成一个包含相同元素的可迭代闭区间。为了让接受 `OpenEndRange<T>` 的新 API 也能使用这些区间，我们计划让现有可迭代区间 `IntRange`、`LongRange`、`CharRange`、`UIntRange` 和 `ULongRange` 实现该接口。这样，它们就会同时实现 `ClosedRange<T>` 和 `OpenEndRange<T>`。

```kotlin
class IntRange : IntProgression(...), ClosedRange<Int>, OpenEndRange<Int> {
    override val start: Int
    override val endInclusive: Int
    override val endExclusive: Int
}
```
{validate="false"}

##### 标准类型的 rangeUntil 运算符 {id=rangeuntil-operators-for-the-standard-types}

`rangeUntil` 运算符支持的类型及组合将与现有的 `rangeTo` 运算符一致。原型阶段以扩展函数形式提供这些运算符。为保持一致性，我们计划在左闭右开区间 API 稳定前将它们改为成员函数。

#### 如何启用 ..&lt; 运算符 {id=how-to-enable-the-operator}

要使用 `..<` 运算符，或为自定义类型实现相应的运算符约定，请启用 `-language-version 1.8` 编译器选项。

为标准类型的左闭右开区间新增的 API 与其他实验性标准库 API 一样，需要通过 `@OptIn(ExperimentalStdlibApi::class)` 选择加入。也可以使用 `-opt-in=kotlin.ExperimentalStdlibApi` 编译器选项。

[阅读这份 KEEP 文档，了解新运算符的更多信息](https://github.com/kotlin/KEEP/blob/open-ended-ranges/proposals/open-ended-ranges.md)。

### 使用数据对象改进单例和密封类层次结构的字符串表示 {id=improved-string-representations-for-singletons-and-sealed-class-hierarchies-with-data-objects}

> 数据对象处于[实验阶段](components-stability.md#stability-levels-explained)，IDE 目前对它的支持有限。
>
{style="warning"}

本版引入了一种新的 `object` 声明形式：`data object`。[数据对象](https://youtrack.jetbrains.com/issue/KT-4107)在概念上与常规 `object` 声明的行为一致，同时默认提供简洁的 `toString` 表示。

<video src="https://www.youtube.com/v/ovAqcwFhEGc" title="Kotlin 1.7.20 中的数据对象"/>

```kotlin
package org.example
object MyObject
data object MyDataObject

fun main() {
    println(MyObject) // org.example.MyObject@1f32e575
    println(MyDataObject) // MyDataObject
}
```

因此，`data object` 特别适合在密封类层次结构中与 `data class` 搭配使用。下例将 `EndOfFile` 声明为 `data object`，这样无需手动重写 `toString` 就能得到清晰的字符串表示，与其他 `data class` 声明保持一致：

```kotlin
sealed class ReadResult {
    data class Number(val value: Int) : ReadResult()
    data class Text(val value: String) : ReadResult()
    data object EndOfFile : ReadResult()
}

fun main() {
    println(ReadResult.Number(1)) // Number(value=1)
    println(ReadResult.Text("Foo")) // Text(value=Foo)
    println(ReadResult.EndOfFile) // EndOfFile
}
```

#### 如何启用数据对象 {id=how-to-enable-data-objects}

要在代码中使用数据对象声明，请启用 `-language-version 1.9` 编译器选项。在 Gradle 项目中，可以将以下内容添加到 `build.gradle(.kts)`：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.tasks.KotlinCompile>().configureEach {
    // ...
    kotlinOptions.languageVersion = "1.9"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
compileKotlin {
    // ...
    kotlinOptions.languageVersion = '1.9'
}
```
</tab>
</tabs>

阅读[相应的 KEEP 文档](https://github.com/Kotlin/KEEP/pull/316)，进一步了解数据对象，并就其实现提供反馈。

### 构建器类型推断的新限制 {id=new-builder-type-inference-restrictions}

Kotlin 1.7.20 对[构建器类型推断的使用](using-builders-with-builder-inference.md)增加了几项重要限制，可能会影响你的代码。如果构建器 Lambda 中将某个参数用作实参，而不分析 Lambda 本身就无法推断这个参数的类型，编译器现在一律报错并要求显式指定类型。

这是一项破坏性变更，但研究表明这类情况非常少见，通常不会影响你的代码。若遇到问题，请对照以下情况：

* 构建器推断涉及遮蔽成员的扩展。

  如果代码中有同名扩展函数，且构建器推断会用到它，编译器就会报错：

    ```kotlin
    class Data {
        fun doSmth() {} // 1
    }
    
    fun <T> T.doSmth() {} // 2
    
    fun test() {
        buildList {
            this.add(Data())
            this.get(0).doSmth() // Resolves to 2 and leads to error
        }
    }
    ```
    {validate="false"} 
  
  要修复代码，请显式指定类型：

    ```kotlin
    class Data {
        fun doSmth() {} // 1
    }
    
    fun <T> T.doSmth() {} // 2
    
    fun test() {
        buildList<Data> { // Type argument!
            this.add(Data())
            this.get(0).doSmth() // Resolves to 1
        }
    }
    ```

* 构建器推断涉及多个 Lambda 表达式，且未显式指定类型实参。

  如果构建器推断涉及两个或更多 Lambda 块，它们都会影响推断出的类型。为了避免出错，编译器要求你指定类型：

    ```kotlin
    fun <T: Any> buildList(
        first: MutableList<T>.() -> Unit, 
        second: MutableList<T>.() -> Unit
    ): List<T> {
        val list = mutableListOf<T>()
        list.first()
        list.second()
        return list 
    }
    
    fun main() {
        buildList(
            first = { // this: MutableList<String>
                add("")
            },
            second = { // this: MutableList<Int> 
                val i: Int = get(0)
                println(i)
            }
        )
    }
    ```
    {validate="false"}

  要解决这个错误，请显式指定类型，并修复类型不匹配的问题：

    ```kotlin
    fun main() {
        buildList<Int>(
            first = { // this: MutableList<Int>
                add(0)
            },
            second = { // this: MutableList<Int>
                val i: Int = get(0)
                println(i)
            }
        )
    }
    ```

如果你的情况不在上述示例之列，请向团队[提交问题](https://kotl.in/issue)。

有关此次构建器推断更新的更多信息，请参阅[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-53797)。

## Kotlin/JVM

Kotlin 1.7.20 引入泛型内联类，针对更多委托属性场景优化字节码，并在 kapt 存根生成任务中支持 IR，让你可以配合 kapt 使用最新的 Kotlin 特性：

* [泛型内联类](#generic-inline-classes)
* [优化更多委托属性场景](#more-optimized-cases-of-delegated-properties)
* [kapt 存根生成任务支持 JVM IR 后端](#support-for-the-jvm-ir-backend-in-kapt-stub-generating-task)

### 泛型内联类 {id=generic-inline-classes}

> 泛型内联类是[实验性功能](components-stability.md#stability-levels-explained)，可能随时移除或更改。你需要显式选择加入（详见下文），且应仅用于评估。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-52994) 中反馈。
>
{style="warning"}

Kotlin 1.7.20 允许将类型形参用作 JVM 内联类的底层类型。编译器会将其映射到 `Any?`，更一般地说，是映射到该类型形参的上界。

<video src="https://www.youtube.com/v/0JRPA0tt9og" title="Kotlin 1.7.20 中的泛型内联类"/>

请看以下示例：

```kotlin
@JvmInline
value class UserId<T>(val value: T)

fun compute(s: UserId<String>) {} // Compiler generates fun compute-<hashcode>(s: Any?)
```

这个函数接受内联类作为参数。编译器将该参数映射到类型形参的上界，而非具体的类型实参。

要启用此功能，请使用 `-language-version 1.8` 编译器选项。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-52994) 中反馈此功能的使用体验。

### 优化更多委托属性场景 {id=more-optimized-cases-of-delegated-properties}

Kotlin 1.6.0 优化了委托给另一个属性的场景，省略 `$delegate` 字段，并[生成直接访问所引用属性的代码](whatsnew16.md#optimize-delegated-properties-which-call-get-set-on-the-given-kproperty-instance)。1.7.20 将这种优化扩展到更多场景。现在，如果委托是以下任意一种，就会省略 `$delegate` 字段：

* 具名对象（`object`）：

  ```kotlin
  object NamedObject {
      operator fun getValue(thisRef: Any?, property: KProperty<*>): String = ...
  }
  
  val s: String by NamedObject
  ```
  {validate="false"}

* 同一模块中带有[幕后字段](properties.md#backing-fields)和默认 getter 的 `final val` 属性：

  ```kotlin
  val impl: ReadOnlyProperty<Any?, String> = ...
  
  class A {
      val s: String by impl
  }
  ```
  {validate="false"}

* 常量表达式、枚举项、`this` 或 `null`。下面以 `this` 为例：

  ```kotlin
  class A {
      operator fun getValue(thisRef: Any?, property: KProperty<*>) ...
   
      val s by this
  }
  ```
  {validate="false"}

详细了解[委托属性](delegated-properties.md)。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-23397) 中反馈此功能的使用体验。

### kapt 存根生成任务支持 JVM IR 后端 {id=support-for-the-jvm-ir-backend-in-kapt-stub-generating-task}

> kapt 存根生成任务对 JVM IR 后端的支持仍是[实验性功能](components-stability.md)，可能随时更改。你需要显式选择加入（详见下文），且应仅用于评估。
>
{style="warning"}

1.7.20 之前，kapt 存根生成任务使用旧后端，[可重复注解](annotations.md#repeatable-annotations)无法配合 [kapt](kapt.md) 使用。Kotlin 1.7.20 为该任务增加了对 [JVM IR 后端](whatsnew15.md#stable-jvm-ir-backend)的支持，因此你可以配合 kapt 使用包括可重复注解在内的所有最新 Kotlin 特性。

要在 kapt 中使用 IR 后端，请将以下选项添加到 `gradle.properties` 文件中：

```none
kapt.use.jvm.ir=true
```

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-49682) 中反馈此功能的使用体验。

## Kotlin/Native

Kotlin 1.7.20 默认启用新的 Kotlin/Native 内存管理器，并允许你自定义 `Info.plist` 文件：

* [新的默认内存管理器](#the-new-kotlin-native-memory-manager-enabled-by-default)
* [自定义 Info.plist 文件](#customizing-the-info-plist-file)

### 默认启用新的 Kotlin/Native 内存管理器
{id=the-new-kotlin-native-memory-manager-enabled-by-default}

本版进一步提升了新内存管理器的稳定性和性能，使其进入 [Beta 阶段](components-stability.md)。

旧内存管理器增加了编写并发和异步代码的难度，`kotlinx.coroutines` 库的实现也受到影响。并发限制使得在 iOS 和 Android 之间共享 Kotlin 代码变得困难，阻碍了 Kotlin Multiplatform Mobile 的普及。新内存管理器为 [Kotlin Multiplatform Mobile 进入 Beta 阶段](https://blog.jetbrains.com/kotlin/2022/05/kotlin-multiplatform-mobile-beta-roadmap-update/)扫清了障碍。

新内存管理器还支持编译器缓存，使编译耗时与先前版本相当。要了解新内存管理器的更多优势，请阅读最初介绍预览版的[博文](https://blog.jetbrains.com/kotlin/2021/08/try-the-new-kotlin-native-memory-manager-development-preview/)。更多技术细节见[文档](native-memory-manager.md)。

#### 设置与配置 {id=configuration-and-setup}

从 Kotlin 1.7.20 起，默认使用新内存管理器，几乎无需额外配置。

如果此前已手动启用，可以移除 `gradle.properties` 中的 `kotlin.native.binary.memoryModel=experimental` 选项，或 `build.gradle(.kts)` 中的 `binaryOptions["memoryModel"] = "experimental"`。

如有必要，可以在 `gradle.properties` 中使用 `kotlin.native.binary.memoryModel=strict` 选项切换回旧内存管理器。不过，旧内存管理器不再支持编译器缓存，因此编译可能变慢。

#### 冻结 {id=freezing}

新内存管理器已弃用冻结机制。只有当代码仍需兼容要求冻结的旧内存管理器时，才应使用该机制。例如，库作者可能需要继续支持旧内存管理器，开发者也可能希望在新内存管理器出现问题时保留回退方案。

在这些情况下，代码可以暂时同时支持两种内存管理器。要忽略弃用警告，请采用以下任一方式：

* 在使用已弃用 API 的地方添加 `@OptIn(FreezingIsDeprecated::class)` 注解。
* 在 Gradle 中对所有 Kotlin 源码集应用 `languageSettings.optIn("kotlin.native.FreezingIsDeprecated")`。
* 传入编译器选项 `-opt-in=kotlin.native.FreezingIsDeprecated`。

#### 从 Swift 或 Objective-C 调用 Kotlin 挂起函数 {id=calling-kotlin-suspending-functions-from-swiftobjective-c}

新内存管理器仍限制 Swift 和 Objective-C 在主线程以外的线程上调用 Kotlin `suspend` 函数，但现在可以通过新的 Gradle 选项解除限制。

旧内存管理器最初引入这一限制，是因为有些代码会将续体调度回原线程恢复执行。如果这个线程没有受支持的事件循环，任务就永远不会运行，协程也无法恢复。

在某些情况下，已无需这项限制，但要检查所有必要条件并不容易。因此，我们在新内存管理器中保留了这项限制，同时提供了停用它的选项。要解除限制，请在 `gradle.properties` 中添加以下选项：

```none
kotlin.native.binary.objcExportSuspendFunctionLaunchThreadRestriction=none
```

> 如果你使用的是 `kotlinx.coroutines` 的 `native-mt` 版本，或其他采用相同的“调度回原线程”方式的库，请勿添加此选项。
>
{style="warning"}

Kotlin 团队非常感谢 [Ahmed El-Helw](https://github.com/ahmedre) 实现了这一选项。

#### 提供反馈 {id=leave-your-feedback}

这是 Kotlin 生态系统的一次重大变更。欢迎提供反馈，帮助我们继续改进。

请在项目中试用新内存管理器，并[在问题跟踪系统 YouTrack 中分享反馈](https://youtrack.jetbrains.com/issue/KT-48525)。

### 自定义 Info.plist 文件 {id=customizing-the-info-plist-file}

生成框架时，Kotlin/Native 编译器会生成信息属性列表文件 `Info.plist`。此前，自定义文件内容比较繁琐。现在，Kotlin 1.7.20 允许直接设置以下属性：

| 属性 | 二进制选项 |
|------------------------------|----------------------------|
| `CFBundleIdentifier`         | `bundleId`                 |
| `CFBundleShortVersionString` | `bundleShortVersionString` |
| `CFBundleVersion`            | `bundleVersion`            |

请使用对应的二进制选项。你可以传入编译器选项 `-Xbinary=$option=$value`，也可以在 Gradle DSL 中为目标框架设置 `binaryOption(option, value)`。

Kotlin 团队非常感谢 Mads Ager 实现了这项功能。

## Kotlin/JS

Kotlin/JS 在开发体验和性能方面有以下改进：

* 依赖项加载效率提高，因此无论增量构建还是全新构建，生成 klib 的速度都更快。
* 重新设计了[开发版二进制文件的增量编译机制](js-ir-compiler.md#incremental-compilation-for-development-binaries)，显著改善了全新构建场景，加快了增量构建速度，并修复了稳定性问题。
* 改进了嵌套对象、密封类以及构造函数中带默认值的参数的 `.d.ts` 文件生成。

## Gradle {id=gradle}

Kotlin Gradle 插件的更新主要涉及与 Gradle 新功能及最新版本的兼容性。

Kotlin 1.7.20 为支持 Gradle 7.1 移除或替换了已弃用的方法和属性，减少了 Kotlin Gradle 插件产生的弃用警告，也为将来支持 Gradle 8.0 扫清了障碍。

不过，以下变更可能会影响兼容性，需要特别留意。

### 目标配置 {id=target-configuration}

* `org.jetbrains.kotlin.gradle.dsl.SingleTargetExtension` 现在有了泛型参数，声明为 `SingleTargetExtension<T : KotlinTarget>`。
* 已弃用 `kotlin.targets.fromPreset()` 约定。你仍可使用 `kotlin.targets { fromPreset() }`，但我们建议[显式设置目标](https://kotlinlang.org/docs/multiplatform/multiplatform-discover-project.html#targets)。
* 在 `kotlin.targets { }` 块中无法再使用 Gradle 自动生成的目标访问器。请改用 `findByName("targetName")` 方法。

  请注意，仍可通过 `kotlin.targets` 使用这些访问器，例如 `kotlin.targets.linuxX64`。

### 源码目录配置 {id=source-directories-configuration}

Kotlin Gradle 插件现在将 Kotlin 的 `SourceDirectorySet` 作为 `kotlin` 扩展添加到 Java 的 `SourceSet` 中。这样就能在 `build.gradle.kts` 文件中配置源码目录，方式与 [Java、Groovy 和 Scala](https://docs.gradle.org/7.1/release-notes.html#easier-source-set-configuration-in-kotlin-dsl) 类似。

```kotlin
sourceSets {
    main {
        kotlin {
            java.setSrcDirs(listOf("src/java"))
            kotlin.setSrcDirs(listOf("src/kotlin"))
        }
    }
}
```

指定 Kotlin 源码目录时，无需再使用已弃用的 Gradle 约定。

还可以通过 `kotlin` 扩展访问 `KotlinSourceSet`。

```kotlin
kotlin {
    sourceSets {
        main {
        // ...
        }
    }
}
```

### 配置 JVM 工具链的新方法 {id=new-method-for-jvm-toolchain-configuration}

此版本提供了新的 `jvmToolchain()` 方法来启用 [JVM 工具链功能](gradle-configure-project.md#gradle-java-toolchains-support)。如果不需要 `implementation` 或 `vendor` 等额外的[配置字段](https://docs.gradle.org/current/javadoc/org/gradle/jvm/toolchain/JavaToolchainSpec.html)，可以在 Kotlin 扩展中调用此方法。

```kotlin
kotlin {
    jvmToolchain(17)
}
```

这样就简化了 Kotlin 项目的设置，无需额外配置。在此之前，只能按以下方式指定 JDK 版本。

```kotlin
kotlin {
    jvmToolchain {
        languageVersion.set(JavaLanguageVersion.of(17))
    }
}
```

## 标准库 {id=standard-library}

Kotlin 1.7.20 为 `java.nio.file.Path` 类提供了新的[扩展函数](extensions.md#extension-functions)，可用于遍历文件树。

* `walk()` 惰性遍历以指定路径为根的文件树。
* `fileVisitor()` 可单独创建一个 `FileVisitor`。`FileVisitor` 定义了遍历目录和文件时要执行的操作。
* `visitFileTree(fileVisitor: FileVisitor, ...)` 接受现有的 `FileVisitor`，底层调用 `java.nio.file.Files.walkFileTree()`。
* `visitFileTree(..., builderAction: FileVisitorBuilder.() -> Unit)` 使用 `builderAction` 创建 `FileVisitor`，然后调用 `visitFileTree(fileVisitor, ...)` 函数。
* `FileVisitor` 中各方法的返回类型为 `FileVisitResult`，默认值 `CONTINUE` 表示继续处理文件。

> `java.nio.file.Path` 的新扩展函数处于[实验阶段](components-stability.md)，随时可能发生变化。使用前需要选择加入（详见下文），且建议仅用于评估。
>
{style="warning"}

下面列举了这些新扩展函数的几种用法。

* 显式创建 `FileVisitor`，然后使用它。

  ```kotlin
  val cleanVisitor = fileVisitor {
      onPreVisitDirectory { directory, attributes ->
          // Some logic on visiting directories
          FileVisitResult.CONTINUE
      }
  
      onVisitFile { file, attributes ->
          // Some logic on visiting files
          FileVisitResult.CONTINUE
      }
  }
  
  // Some logic may go here
  
  projectDirectory.visitFileTree(cleanVisitor)
  ```

* 使用 `builderAction` 创建 `FileVisitor` 并立即使用。

  ```kotlin
  projectDirectory.visitFileTree {
  // Definition of the builderAction:
      onPreVisitDirectory { directory, attributes ->
          // Some logic on visiting directories
          FileVisitResult.CONTINUE
      }
  
      onVisitFile { file, attributes ->
          // Some logic on visiting files
          FileVisitResult.CONTINUE
      }
  }
  ```

* 使用 `walk()` 函数遍历以指定路径为根的文件树。

  ```kotlin
  @OptIn(kotlin.io.path.ExperimentalPathApi::class)
  fun traverseFileTree() {
      val cleanVisitor = fileVisitor {
          onPreVisitDirectory { directory, _ ->
              if (directory.name == "build") {
                  directory.toFile().deleteRecursively()
                  FileVisitResult.SKIP_SUBTREE
              } else {
                  FileVisitResult.CONTINUE
              }
          }
  
          onVisitFile { file, _ ->
              if (file.extension == "class") {
                  file.deleteExisting()
              }
              FileVisitResult.CONTINUE
          }
      }
  
      val rootDirectory = createTempDirectory("Project")
  
      rootDirectory.resolve("src").let { srcDirectory ->
          srcDirectory.createDirectory()
          srcDirectory.resolve("A.kt").createFile()
          srcDirectory.resolve("A.class").createFile()
      }
  
      rootDirectory.resolve("build").let { buildDirectory ->
          buildDirectory.createDirectory()
          buildDirectory.resolve("Project.jar").createFile()
      }
  
   
  // Use walk function:
      val directoryStructure = rootDirectory.walk(PathWalkOption.INCLUDE_DIRECTORIES)
          .map { it.relativeTo(rootDirectory).toString() }
          .toList().sorted()
      assertPrints(directoryStructure, "[, build, build/Project.jar, src, src/A.class, src/A.kt]")
  
      rootDirectory.visitFileTree(cleanVisitor)
  
      val directoryStructureAfterClean = rootDirectory.walk(PathWalkOption.INCLUDE_DIRECTORIES)
          .map { it.relativeTo(rootDirectory).toString() }
          .toList().sorted()
      assertPrints(directoryStructureAfterClean, "[, src, src/A.kt]")
  //sampleEnd
  }
  ```

与其他实验性 API 一样，使用这些新扩展也需要通过 `@OptIn(kotlin.io.path.ExperimentalPathApi::class)` 或 `@kotlin.io.path.ExperimentalPathApi` 选择加入。也可以使用编译器选项 `-opt-in=kotlin.io.path.ExperimentalPathApi`。

欢迎在 YouTrack 上反馈你对 [`walk()` 函数](https://youtrack.jetbrains.com/issue/KT-52909)和[访问文件树的扩展函数](https://youtrack.jetbrains.com/issue/KT-52910)的意见。

## 文档更新 {id=documentation-updates}

自上一版本发布以来，Kotlin 文档有以下重要更新。

### 重新编排和改进的页面 {id=revamped-and-improved-pages}

* [基本类型概览](types-overview.md)介绍 Kotlin 中的基本类型，包括数字、布尔值、字符、字符串、数组和无符号整数。
* [用于 Kotlin 开发的 IDE](kotlin-ide.md)列出了官方支持 Kotlin 的 IDE 和提供社区支持插件的工具。

### Kotlin Multiplatform 专栏新文章 {id=new-articles-in-the-kotlin-multiplatform-journal}

* [原生应用开发和跨平台应用开发该如何选择？](https://kotlinlang.org/docs/multiplatform/native-and-cross-platform.html)概述了这两种开发方式及其各自的优势。
* [六大跨平台应用开发框架](https://kotlinlang.org/docs/multiplatform/cross-platform-frameworks.html)介绍了为跨平台项目选择合适框架时应考虑的关键因素。

### 新增和更新的教程 {id=new-and-updated-tutorials}

* [Kotlin Multiplatform 入门](https://kotlinlang.org/docs/multiplatform/multiplatform-create-first-app.html)介绍了如何使用 Kotlin 进行跨平台移动开发，带你创建可在 Android 和 iOS 上运行的应用。
* [使用 React 和 Kotlin/JS 构建 Web 应用](js-react.md)带你创建浏览器应用，探索 Kotlin 的 DSL 和典型 React 程序的特性。

### 发布文档的变化 {id=changes-in-release-documentation}

我们不再为每个版本提供推荐使用的 kotlinx 库列表。此前的列表只包含经过 Kotlin 本身测试并推荐使用的版本，没有考虑库之间的依赖关系。有些库依赖特定版本的 kotlinx 库，而这些版本可能与 Kotlin 推荐的版本不同。

我们正在探索如何呈现各个库之间的关联和依赖关系，以便你在升级项目中的 Kotlin 版本时，能明确知道应使用哪个版本的 kotlinx 库。

## 安装 Kotlin 1.7.20 {id=install-kotlin-1720}

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 2021.3、2022.1 和 2022.2 会自动提示将 Kotlin 插件更新到 1.7.20。

> 对于 Android Studio Dolphin (213)、Electric Eel (221) 和 Flamingo (222)，Kotlin 插件 1.7.20 将随 Android Studio 后续更新提供。
>
{style="note"}

可在 [GitHub 发布页面](https://github.com/JetBrains/kotlin/releases/tag/v1.7.20)下载新版命令行编译器。

### Kotlin 1.7.20 兼容性指南 {id=compatibility-guide-for-kotlin-1720}

尽管 Kotlin 1.7.20 是增量版本，但为了限制 Kotlin 1.7.0 引入的问题的影响范围，我们仍不得不做出一些不兼容的变更。

完整的变更列表见 [Kotlin 1.7.20 兼容性指南](compatibility-guide-1720.md)。
