[//]: # (title: Kotlin 1.7.0 新特性)

<web-summary>阅读 Kotlin 1.7.0 发布说明，了解语言新特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 的支持。</web-summary>

<tldr>
   <p>IntelliJ IDEA 2021.2、2021.3 和 2022.1 支持 Kotlin 1.7.0。</p>
</tldr>

_[发布日期：2022 年 6 月 9 日](releases.md#release-history)_

Kotlin 1.7.0 现已发布。此版本推出了全新 Kotlin/JVM K2 编译器的 Alpha 版，让多项语言特性进入稳定阶段，并提升了 JVM、JS 和 Native 平台的性能。

本次发布的主要更新如下：

* [全新 Kotlin K2 编译器进入 Alpha 阶段](#new-kotlin-k2-compiler-for-the-jvm-in-alpha)，性能大幅提升。它仅适用于 JVM，暂不支持任何编译器插件，包括 kapt。
* [Gradle 增量编译的新方案](#a-new-approach-to-incremental-compilation)。现在，非 Kotlin 依赖模块内部的变更也支持增量编译，且与 Gradle 兼容。
* [选择加入要求注解](#stable-opt-in-requirements)、[绝对非空类型](#stable-definitely-non-nullable-types)和[构建器推断](#stable-builder-inference)进入稳定阶段。
* [为类型实参引入下划线运算符](#underscore-operator-for-type-arguments)。显式指定其他类型时，可以让编译器自动推断某个类型实参。
* [允许将接口实现委托给内联类的内联值](#allow-implementation-by-delegation-to-an-inlined-value-of-an-inline-class)。现在可以创建通常无需分配内存的轻量级包装类。

也可以通过这段视频快速了解本次更新：

<video src="https://www.youtube.com/v/54WEfLKtCGk" title="Kotlin 1.7.0 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 面向 JVM 的新一代 Kotlin K2 编译器进入 Alpha 阶段 {id=new-kotlin-k2-compiler-for-the-jvm-in-alpha}

本次发布推出了新一代 Kotlin K2 编译器的 **Alpha** 版。新编译器旨在加快语言新特性的开发，统一 Kotlin 支持的各个平台的编译器实现，提升性能，并为编译器扩展提供 API。

我们已发布以下文章，详细介绍新编译器及其优势：

* [迈向新一代 Kotlin 编译器之路](https://www.youtube.com/watch?v=iTdJJq_LyoY)
* [自顶向下看 K2 编译器](https://www.youtube.com/watch?v=db19VFLZqJM)

请注意，K2 编译器的 Alpha 版主要着眼于性能提升，仅适用于 JVM 项目。它尚不支持 Kotlin/JS、Kotlin/Native 或其他多平台项目，也无法使用包括 [kapt](kapt.md) 在内的任何编译器插件。

在内部项目上进行的基准测试显示，性能提升显著：

| 项目 | 现有 Kotlin 编译器性能 | 新版 Kotlin K2 编译器性能 | 提速倍数 |
|---------------|-------------------------------------|------------------------------------|-------------------|
| Kotlin        | 2.2 KLOC/s                          | 4.8 KLOC/s                         | ~ x2.2            |
| YouTrack      | 1.8 KLOC/s                          | 4.2 KLOC/s                         | ~ x2.3            |
| IntelliJ IDEA | 1.8 KLOC/s                          | 3.9 KLOC/s                         | ~ x2.2            |
| Space         | 1.2 KLOC/s                          | 2.8 KLOC/s                         | ~ x2.3            |

> KLOC/s 表示编译器每秒处理的代码行数，以千行为单位。
>
> {style="tip"}

你可以在自己的 JVM 项目上测试性能提升幅度，并与旧编译器的结果进行比较。使用以下编译器选项启用 Kotlin K2 编译器：

```bash
-Xuse-k2
```

K2 编译器还[修复了多个问题](https://youtrack.jetbrains.com/issues/KT?q=tag:%20FIR-preview-qa%20%23Resolved)。请注意，即使列表中的问题仍显示为 **State: Open**，实际上也已在 K2 中修复。

后续 Kotlin 版本将继续提升 K2 编译器的稳定性并提供更多功能，敬请期待！

如果你在使用 Kotlin K2 编译器时遇到性能问题，请[在问题跟踪系统中报告](https://kotl.in/issue)。

## 语言 {id=language}

Kotlin 1.7.0 支持将实现委托给内联值，并为类型实参引入下划线运算符。此前以预览形式发布的多项语言特性也已进入稳定阶段：

* [将实现委托给内联类的内联值](#allow-implementation-by-delegation-to-an-inlined-value-of-an-inline-class)
* [类型实参的下划线运算符](#underscore-operator-for-type-arguments)
* [构建器推断进入稳定阶段](#stable-builder-inference)
* [选择加入要求进入稳定阶段](#stable-opt-in-requirements)
* [绝对非空类型进入稳定阶段](#stable-definitely-non-nullable-types)

### 允许将实现委托给内联类的内联值 {id=allow-implementation-by-delegation-to-an-inlined-value-of-an-inline-class}

为值或类实例创建轻量级包装类时，往往需要手动实现接口的所有方法。委托实现可以解决这个问题，但在 1.7.0 之前不适用于内联类。现在这项限制已解除，你可以创建在大多数情况下无需分配内存的轻量级包装类。

```kotlin
interface Bar {
    fun foo() = "foo"
}

@JvmInline
value class BarWrapper(val bar: Bar): Bar by bar

fun main() {
    val bw = BarWrapper(object: Bar {})
    println(bw.foo())
}
```

### 类型实参的下划线运算符 {id=underscore-operator-for-type-arguments}

Kotlin 1.7.0 为类型实参引入下划线运算符 `_`。显式指定其他类型时，可以用它自动推断某个类型实参：

```kotlin
abstract class SomeClass<T> {
    abstract fun execute(): T
}

class SomeImplementation : SomeClass<String>() {
    override fun execute(): String = "Test"
}

class OtherImplementation : SomeClass<Int>() {
    override fun execute(): Int = 42
}

object Runner {
    inline fun <reified S: SomeClass<T>, T> run(): T {
        return S::class.java.getDeclaredConstructor().newInstance().execute()
    }
}

fun main() {
    // T is inferred as String because SomeImplementation derives from SomeClass<String>
    val s = Runner.run<SomeImplementation, _>()
    assert(s == "Test")

    // T is inferred as Int because OtherImplementation derives from SomeClass<Int>
    val n = Runner.run<OtherImplementation, _>()
    assert(n == 42)
}
```

> 可以在类型实参列表的任意位置使用下划线运算符，让编译器推断该位置的类型实参。
>
{style="note"}

### 构建器推断进入稳定阶段 {id=stable-builder-inference}

构建器推断是一种特殊的类型推断方式，适用于调用泛型构建器函数的场景。编译器可以根据传入的 Lambda 表达式内部其他调用提供的类型信息，推断构建器调用的类型实参。

从 1.7.0 起，如果常规类型推断无法获得足够的类型信息，编译器就会自动启用构建器推断，无需指定 [1.6.0 引入的](whatsnew16.md#changes-to-builder-inference) `-Xenable-builder-inference` 编译器选项。

[了解如何编写自定义泛型构建器](using-builders-with-builder-inference.md)。

### 选择加入要求进入稳定阶段 {id=stable-opt-in-requirements}

[选择加入要求](opt-in-requirements.md)现已[稳定](components-stability.md)，无需额外配置编译器。

在 1.7.0 之前，选择加入机制本身需要指定 `-opt-in=kotlin.RequiresOptIn` 参数才能避免警告。现在已无需该参数，但仍可以通过 `-opt-in` 编译器参数为[整个模块](opt-in-requirements.md#opt-in-a-module)选择加入其他注解所标记的 API。

### 绝对非空类型进入稳定阶段 {id=stable-definitely-non-nullable-types}

在 Kotlin 1.7.0 中，绝对非空类型已进入[稳定阶段](components-stability.md)。它们改善了继承 Java 泛型类和接口时的互操作性。

可以在使用处通过新语法 `T & Any` 将泛型类型形参标记为绝对非空。这种语法源自[交集类型](https://en.wikipedia.org/wiki/Intersection_type)的表示法。目前，`&` 左侧只能是上界可空的类型形参，右侧只能是非空的 `Any`：

```kotlin
fun <T> elvisLike(x: T, y: T & Any): T & Any = x ?: y

fun main() {
    // OK
    elvisLike<String>("", "").length
    // Error: 'null' cannot be a value of a non-null type
    elvisLike<String>("", null).length

    // OK
    elvisLike<String?>(null, "").length
    // Error: 'null' cannot be a value of a non-null type
    elvisLike<String?>(null, null).length
}
```

有关绝对非空类型的更多信息，请参阅[这份 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/definitely-non-nullable-types.md)。

## Kotlin/JVM

本版提升了 Kotlin/JVM 编译器的性能，引入了新的编译器选项，对函数式接口构造函数的可调用引用也已稳定。请注意，从 1.7.0 起，Kotlin/JVM 的默认编译目标版本为 `1.8`。

* [编译器性能优化](#compiler-performance-optimizations)
* [新的编译器选项 `-Xjdk-release`](#new-compiler-option-xjdk-release)
* [对函数式接口构造函数的可调用引用进入稳定阶段](#stable-callable-references-to-functional-interface-constructors)
* [移除 JVM 目标版本 1.6](#removed-jvm-target-version-1-6)

### 编译器性能优化 {id=compiler-performance-optimizations}

Kotlin 1.7.0 提升了 Kotlin/JVM 编译器的性能。基准测试表明，与 Kotlin 1.6.0 相比，编译时间[平均缩短了 10%](https://youtrack.jetbrains.com/issue/KT-48233/Switching-to-JVM-IR-backend-increases-compilation-time-by-more-t#focus=Comments-27-6114542.0-0)。得益于字节码后处理的改进，大量使用内联函数的项目（如[使用 `kotlinx.html` 的项目](https://youtrack.jetbrains.com/issue/KT-51416/Compilation-of-kotlinx-html-DSL-should-still-be-faster)）编译速度会更快。

### 新的编译器选项 -Xjdk-release {id=new-compiler-option-xjdk-release}

Kotlin 1.7.0 引入了新的编译器选项 `-Xjdk-release`，类似于 [javac 的 `--release` 命令行选项](http://openjdk.java.net/jeps/247)。`-Xjdk-release` 控制目标字节码版本，并将类路径中可用的 JDK API 限定为指定 Java 版本的 API。例如，即使依赖的是 JDK 9 或更高版本，`kotlinc -Xjdk-release=1.8` 也不允许引用 `java.lang.Module`。

> [不保证](https://youtrack.jetbrains.com/issue/KT-29974)该选项在所有 JDK 发行版上均有效。
>
{style="note"}

请在[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-29974/Add-a-compiler-option-Xjdk-release-similar-to-javac-s-release-to)中提供反馈。

### 对函数式接口构造函数的可调用引用进入稳定阶段 {id=stable-callable-references-to-functional-interface-constructors}

对函数式接口构造函数的[可调用引用](fun-interfaces.md#pass-callable-references-to-sam-parameters)现已[稳定](components-stability.md)。了解如何利用可调用引用，将带有构造函数式工厂函数的接口[迁移](fun-interfaces.md#从带构造函数的接口迁移到函数式接口)为函数式接口。

如发现问题，请在 [YouTrack](https://youtrack.jetbrains.com/newissue?project=kt) 中报告。

### 移除 JVM 目标版本 1.6 {id=removed-jvm-target-version-1-6}

Kotlin/JVM 的默认编译目标版本为 `1.8`。目标版本 `1.6` 已移除。

请迁移到 JVM 目标版本 1.8 或更高版本。了解如何在以下工具中更新 JVM 目标版本：

* [Gradle](gradle-compiler-options.md#attributes-specific-to-jvm)
* [Maven](maven-kotlin-compiler.md#attributes-specific-to-jvm)
* [命令行编译器](compiler-reference.md#jvm-target-version)

## Kotlin/Native

Kotlin 1.7.0 改进了与 Objective-C 和 Swift 的互操作性，并让此前引入的多项功能进入稳定阶段。此版本还提升了新内存管理器的性能，具体更新如下：

* [新内存管理器的性能改进](#performance-improvements-for-the-new-memory-manager)
* [与 JVM 和 JS IR 后端统一编译器插件 ABI](#unified-compiler-plugin-abi-with-jvm-and-js-ir-backends)
* [支持独立的 Android 可执行文件](#support-for-standalone-android-executables)
* [与 Swift async/await 互操作：返回 `Void` 取代 `KotlinUnit`](#interop-with-swift-async-await-returning-void-instead-of-kotlinunit)
* [禁止通过 Objective-C 桥接传递未声明的异常](#prohibited-undeclared-exceptions-through-objective-c-bridges)
* [改进 CocoaPods 集成](#improved-cocoapods-integration)
* [覆盖 Kotlin/Native 编译器下载地址](#overriding-the-kotlin-native-compiler-download-url)

### 新内存管理器的性能改进 {id=performance-improvements-for-the-new-memory-manager}

> 新的 Kotlin/Native 内存管理器处于 [Alpha 阶段](components-stability.md)。未来可能引入不兼容变更，需要手动迁移。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48525) 中提供反馈。
>
{style="note"}

新内存管理器虽然仍处于 Alpha 阶段，但正在迈向[稳定阶段](components-stability.md)。本版显著提升了新内存管理器的性能，尤其是垃圾回收（GC）性能。其中，[1.6.20 引入的](whatsnew1620.md)清扫阶段并发实现现已默认启用，有助于缩短应用因 GC 而暂停的时间。新的 GC 调度器能够更合理地选择回收频率，尤其是在堆较大时。

我们还专门优化了调试版二进制文件，确保内存管理器的实现代码使用适当的优化级别并启用链接时优化。基准测试中，调试版二进制文件的执行时间因此缩短了约 30%。

欢迎在项目中试用新内存管理器，并在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48525) 中分享反馈。

### 与 JVM 和 JS IR 后端统一编译器插件 ABI {id=unified-compiler-plugin-abi-with-jvm-and-js-ir-backends}

从 Kotlin 1.7.0 起，Kotlin Multiplatform Gradle 插件默认对 Kotlin/Native 使用可嵌入的编译器 JAR。[这项功能在 1.6.0 发布时](whatsnew16.md#unified-compiler-plugin-abi-with-jvm-and-js-ir-backends)仍处于实验阶段，现在已稳定，可以正式使用。

这项改进简化了编译器插件的开发，对库作者尤其有用。此前，你需要为 Kotlin/Native 提供单独的构件。现在，Native 与其他受支持的平台可以共用同一套编译器插件构件。

> 插件开发者可能需要迁移现有插件才能使用这项功能。
>
> 请参阅[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-48595)，了解如何为插件升级做好准备。
>
{style="warning"}

### 支持独立的 Android 可执行文件 {id=support-for-standalone-android-executables}

Kotlin 1.7.0 全面支持为 Android Native 目标生成标准可执行文件。该功能于 [1.6.20 引入](whatsnew1620.md#support-for-standalone-android-executables)，现已默认启用。

要恢复 Kotlin/Native 以前生成共享库的行为，请使用以下设置：

```kotlin
binaryOptions["androidProgramType"] = "nativeActivity"
```

### 与 Swift async/await 互操作：返回 Void 取代 KotlinUnit {id=interop-with-swift-async-await-returning-void-instead-of-kotlinunit}

得益于与 Swift `async`/`await` 互操作性的改进，Kotlin 的 `suspend` 函数在 Swift 中的返回类型从 `KotlinUnit` 变为 `Void`。该功能于 [1.6.20 引入](whatsnew1620.md#interop-with-swift-async-await-returning-void-instead-of-kotlinunit)，此版本默认启用该行为。

现在无需再设置 `kotlin.native.binary.unitSuspendFunctionObjCExport=proper`，这些函数就能返回正确的类型。

### 禁止通过 Objective-C 桥接传递未声明的异常 {id=prohibited-undeclared-exceptions-through-objective-c-bridges}

从 Swift 或 Objective-C 调用 Kotlin 代码（反之亦然）时，如果被调用的代码抛出异常，应当在发生异常的一侧处理。只有在你明确允许异常经适当转换后跨语言传递时（例如使用 `@Throws` 注解），才能将异常转发到另一侧。

此前，Kotlin 在某些情况下会意外地让未声明的异常从一种语言泄漏到另一种语言。Kotlin 1.7.0 修复了这个问题，现在遇到这种情况程序会终止。

例如，从 Swift 调用 Kotlin 中的 `{ throw Exception() }` Lambda 表达式时，在 Kotlin 1.7.0 中，程序会在异常到达 Swift 代码时立即终止。在旧版 Kotlin 中，这类异常可能泄漏到 Swift 代码。

`@Throws` 注解的行为保持不变。

### 改进 CocoaPods 集成 {id=improved-cocoapods-integration}

从 Kotlin 1.7.0 起，在项目中集成 CocoaPods 无需再安装 `cocoapods-generate` 插件。

此前，使用 CocoaPods 时需要同时安装 CocoaPods 依赖管理器和 `cocoapods-generate` 插件。例如，在 Kotlin Multiplatform Mobile 项目中管理 [iOS 依赖项](https://kotlinlang.org/docs/multiplatform/multiplatform-ios-dependencies.html#with-cocoapods)时就需要这样做。

现在，配置 CocoaPods 集成更加简单。我们也解决了 Ruby 3 及更高版本无法安装 `cocoapods-generate` 的问题，因此可以使用在 Apple M1 上运行得更好的新版 Ruby。

了解如何[首次配置 CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html#set-up-an-environment-to-work-with-cocoapods)。

### 覆盖 Kotlin/Native 编译器下载地址 {id=overriding-the-kotlin-native-compiler-download-url}

从 Kotlin 1.7.0 起，你可以自定义 Kotlin/Native 编译器的下载地址。这在 CI 环境禁止访问外部链接时很有用。

要覆盖默认的基础 URL `https://download.jetbrains.com/kotlin/native/builds`，请使用以下 Gradle 属性：

```none
kotlin.native.distribution.baseDownloadUrl=https://example.com
```

> 下载器会将 Native 版本和目标操作系统追加到基础 URL 后，以便下载对应的编译器发行包。
>
{style="note"}

## Kotlin/JS

Kotlin/JS 进一步改进了 [JS IR 编译器后端](js-ir-compiler.md)，还带来以下提升开发体验的更新：

* [新 IR 后端的性能改进](#performance-improvements-for-the-new-ir-backend)
* [使用 IR 时缩短成员名称](#minification-for-member-names-when-using-ir)
* [IR 后端通过 polyfill 支持旧版浏览器](#support-for-older-browsers-via-polyfills-in-the-ir-backend)
* [从 js 表达式动态加载 JavaScript 模块](#dynamically-load-javascript-modules-from-js-expressions)
* [为 JavaScript 测试运行器指定环境变量](#specify-environment-variables-for-javascript-test-runners)

### 新 IR 后端的性能改进 {id=performance-improvements-for-the-new-ir-backend}

本版通过以下重要更新改进开发体验：

* Kotlin/JS 的增量编译性能大幅提升，构建 JS 项目耗时更短。现在，许多场景下增量重新构建的速度应当已与旧后端相当。
* 我们显著缩小了最终构件的体积，因此 Kotlin/JS 的最终打包文件占用的空间更小。根据实测，在一些大型项目中，生产环境的打包文件比使用旧后端时最多缩小了 20%。
* 接口类型检查的速度提升了几个数量级。
* Kotlin 生成的 JS 代码质量更高。

### 使用 IR 时缩短成员名称 {id=minification-for-member-names-when-using-ir}

Kotlin/JS IR 编译器现在利用其掌握的 Kotlin 类和函数之间的关系，更高效地缩短函数、属性和类的名称，从而减小应用打包后的体积。

在生产模式下构建 Kotlin/JS 应用时，默认会自动缩短成员名称。要停用此功能，请使用 `-Xir-minimized-member-names` 编译器选项：

```kotlin
kotlin {
    js(IR) {
        compilations.all {
            compileKotlinTask.kotlinOptions.freeCompilerArgs += listOf("-Xir-minimized-member-names=false")
        }
    }
}
```

### IR 后端通过 polyfill 支持旧版浏览器 {id=support-for-older-browsers-via-polyfills-in-the-ir-backend}

Kotlin/JS IR 编译器后端现已包含与旧后端相同的兼容性补丁（polyfill）。即使旧版浏览器未实现 Kotlin 标准库所用的全部 ES2015 方法，也能运行新编译器生成的代码。最终打包时只会包含项目实际用到的 polyfill，尽量减小对文件体积的影响。

使用 IR 编译器时，此功能默认启用，无需配置。

### 从 js 表达式动态加载 JavaScript 模块 {id=dynamically-load-javascript-modules-from-js-expressions}

大多数应用通过静态导入使用 JavaScript 模块，具体用法见 [JavaScript 模块集成](js-modules.md)。但此前 Kotlin/JS 缺少在应用运行时动态加载 JavaScript 模块的机制。

从 Kotlin 1.7.0 起，`js` 块支持 JavaScript 的 `import` 语法，可以在应用运行时动态引入包：

```kotlin
val myPackage = js("import('my-package')")
```

### 为 JavaScript 测试运行器指定环境变量 {id=specify-environment-variables-for-javascript-test-runners}

现在可以为 JavaScript 测试运行器指定环境变量，以调整 Node.js 的包解析行为，或将外部信息传给 Node.js 测试。在构建脚本的 `testTask` 块中调用 `environment()` 函数并传入键值对，即可定义环境变量：

```kotlin
kotlin {
    js {
        nodejs {
            testTask {
                environment("key", "value")
            }
        }
    }
}
```

## 标准库 {id=standard-library}

Kotlin 1.7.0 对标准库做了多项改进，引入新功能，让一些实验性功能进入稳定阶段，并统一了 Native、JS 和 JVM 对具名捕获组的支持：

* [集合函数 min() 和 max() 以非空返回类型回归](#min-and-max-collection-functions-return-as-non-nullable)
* [从指定索引开始匹配正则表达式](#regular-expression-matching-at-specific-indices)
* [扩大对旧版语言和 API 的支持范围](#extended-support-for-previous-language-and-api-versions)
* [通过反射访问注解](#access-to-annotations-via-reflection)
* [深递归函数进入稳定阶段](#stable-deep-recursive-functions)
* [默认时间源使用基于内联类的时间标记](#time-marks-based-on-inline-classes-for-default-time-source)
* [为 Java Optional 新增实验性扩展函数](#new-experimental-extension-functions-for-java-optionals)
* [JS 和 Native 支持具名捕获组](#support-for-named-capturing-groups-in-js-and-native)

### 集合函数 min() 和 max() 以非空返回类型回归 {id=min-and-max-collection-functions-return-as-non-nullable}

在 [Kotlin 1.4.0](whatsnew14.md) 中，我们将集合函数 `min()` 和 `max()` 重命名为 `minOrNull()` 和 `maxOrNull()`。新名称更准确地反映了它们的行为：接收者集合为空时返回 `null`。这些函数的命名也因此与 Kotlin 集合 API 的通用约定保持一致。

同理，Kotlin 1.4.0 为 `minBy()`、`maxBy()`、`minWith()` 和 `maxWith()` 都提供了以 `OrNull()` 结尾的等效函数。受影响的旧函数随后逐步弃用。

Kotlin 1.7.0 重新启用了原来的函数名，但返回类型改为非空。新的 `min()`、`max()`、`minBy()`、`maxBy()`、`minWith()` 和 `maxWith()` 要么返回集合中的元素，要么抛出异常。

```kotlin
fun main() {
    val numbers = listOf<Int>()
    println(numbers.maxOrNull()) // "null"
    println(numbers.max()) // "Exception in... Collection is empty."
}
```

### 从指定索引开始匹配正则表达式 {id=regular-expression-matching-at-specific-indices}

[在 1.5.30 中引入的](whatsnew1530.md#matching-with-regex-at-a-particular-position) `Regex.matchAt()` 和 `Regex.matchesAt()` 函数现已稳定。可以用它们检查正则表达式能否恰好从 `String` 或 `CharSequence` 中的指定位置开始匹配。

`matchesAt()` 检查是否匹配，返回布尔值：

```kotlin
fun main() {
    val releaseText = "Kotlin 1.7.0 is on its way!"
    // regular expression: one digit, dot, one digit, dot, one or more digits
    val versionRegex = "\\d[.]\\d[.]\\d+".toRegex()

    println(versionRegex.matchesAt(releaseText, 0)) // "false"
    println(versionRegex.matchesAt(releaseText, 7)) // "true"
}
```

`matchAt()` 在匹配成功时返回匹配结果，否则返回 `null`：

```kotlin
fun main() {
    val releaseText = "Kotlin 1.7.0 is on its way!"
    val versionRegex = "\\d[.]\\d[.]\\d+".toRegex()

    println(versionRegex.matchAt(releaseText, 0)) // "null"
    println(versionRegex.matchAt(releaseText, 7)?.value) // "1.7.0"
}
```

欢迎在[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-34021)中提出反馈。

### 扩大对旧版语言和 API 的支持范围 {id=extended-support-for-previous-language-and-api-versions}

为了方便库作者开发能在更多旧版 Kotlin 中使用的库，同时适应 Kotlin 大版本发布频率的提高，我们扩大了对旧版语言和 API 的支持范围。

Kotlin 1.7.0 支持之前三个版本的语言和 API，此前只支持两个版本。这意味着使用 Kotlin 1.7.0 可以开发最低兼容 Kotlin 1.4.0 的库。有关向后兼容性的更多信息，请参阅[兼容性选项](kotlin-evolution-principles.md#compatibility-options)。

### 通过反射访问注解 {id=access-to-annotations-via-reflection}

[`KAnnotatedElement.findAnnotations()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.full/find-annotations.html) 扩展函数于 [1.6.0 首次引入](whatsnew16.md#repeatable-annotations-with-runtime-retention-for-1-8-jvm-target)，现已[稳定](components-stability.md)。这个[反射](reflection.md)函数返回元素上指定类型的所有注解，包括单独应用的注解和重复注解。

```kotlin
@Repeatable
annotation class Tag(val name: String)

@Tag("First Tag")
@Tag("Second Tag")
fun taggedFunction() {
    println("I'm a tagged function!")
}

fun main() {
    val x = ::taggedFunction
    val foo = x as KAnnotatedElement
    println(foo.findAnnotations<Tag>()) // [@Tag(name=First Tag), @Tag(name=Second Tag)]
}
```

### 深递归函数进入稳定阶段 {id=stable-deep-recursive-functions}

深递归函数自 [Kotlin 1.4.0](https://blog.jetbrains.com/kotlin/2020/07/kotlin-1-4-rc-debugging-coroutines/#Defining_deep_recursive_functions_using_coroutines) 起作为实验性功能提供，在 Kotlin 1.7.0 中已[稳定](components-stability.md)。使用 `DeepRecursiveFunction` 可以定义一个将栈保存在堆上的函数，避免使用实际调用栈，从而执行层次极深的递归计算。调用深递归函数时，使用其 `invoke` 运算符即可。

下例使用深递归函数递归计算二叉树深度。即使函数递归调用自身 100,000 次，也不会抛出 `StackOverflowError`：

```kotlin
class Tree(val left: Tree?, val right: Tree?)

val calculateDepth = DeepRecursiveFunction<Tree?, Int> { t ->
    if (t == null) 0 else maxOf(
        callRecursive(t.left),
        callRecursive(t.right)
    ) + 1
}

fun main() {
    // Generate a tree with a depth of 100_000
    val deepTree = generateSequence(Tree(null, null)) { prev ->
        Tree(prev, null)
    }.take(100_000).last()

    println(calculateDepth(deepTree)) // 100000
}
```

如果递归深度超过 1,000 次调用，可以考虑使用深递归函数。

### 默认时间源使用基于内联类的时间标记 {id=time-marks-based-on-inline-classes-for-default-time-source}

Kotlin 1.7.0 将 `TimeSource.Monotonic` 返回的时间标记改为内联值类，提升了时间测量的性能。这意味着调用 `markNow()`、`elapsedNow()`、`measureTime()` 和 `measureTimedValue()` 等函数时，无需为 `TimeMark` 实例分配包装对象。测量频繁执行的代码时，这尤其有助于降低测量本身的性能开销：

```kotlin
@OptIn(ExperimentalTime::class)
fun main() {
    val mark = TimeSource.Monotonic.markNow() // Returned `TimeMark` is inline class
    val elapsedDuration = mark.elapsedNow()
}
```

> 只有静态确定 `TimeMark` 来源为 `TimeSource.Monotonic` 时，这项优化才会生效。
>
{style="note"}

### 为 Java Optional 新增实验性扩展函数 {id=new-experimental-extension-functions-for-java-optionals}

Kotlin 1.7.0 新增了几个便捷函数，简化了 Java `Optional` 类的使用。在 JVM 上，可以用这些函数提取和转换可选对象中的值，让调用 Java API 的代码更简洁。

如果 `Optional` 包含值，扩展函数 `getOrNull()`、`getOrDefault()` 和 `getOrElse()` 都能取出该值。否则，它们分别返回 `null`、默认值或给定函数的返回值：

```kotlin
val presentOptional = Optional.of("I'm here!")

println(presentOptional.getOrNull())
// "I'm here!"

val absentOptional = Optional.empty<String>()

println(absentOptional.getOrNull())
// null
println(absentOptional.getOrDefault("Nobody here!"))
// "Nobody here!"
println(absentOptional.getOrElse {
    println("Optional was absent!")
    "Default value!"
})
// "Optional was absent!"
// "Default value!"
```

`toList()`、`toSet()` 和 `asSequence()` 扩展函数将 `Optional` 中的值转换为列表、集合或序列。若不存在值，则返回对应的空集合或空序列。`toCollection()` 扩展函数将 `Optional` 中的值追加到已有目标集合中：

```kotlin
val presentOptional = Optional.of("I'm here!")
val absentOptional = Optional.empty<String>()
println(presentOptional.toList() + "," + absentOptional.toList())
// ["I'm here!"], []
println(presentOptional.toSet() + "," + absentOptional.toSet())
// ["I'm here!"], []
val myCollection = mutableListOf<String>()
absentOptional.toCollection(myCollection)
println(myCollection)
// []
presentOptional.toCollection(myCollection)
println(myCollection)
// ["I'm here!"]
val list = listOf(presentOptional, absentOptional).flatMap { it.asSequence() }
println(list)
// ["I'm here!"]
```

这些扩展函数在 Kotlin 1.7.0 中作为实验性功能引入。有关 `Optional` 扩展的更多信息，请参阅[这份 KEEP 提案](https://github.com/Kotlin/KEEP/pull/291)。欢迎在 [Kotlin 问题跟踪系统](https://kotl.in/issue)中反馈。

### JS 和 Native 支持具名捕获组 {id=support-for-named-capturing-groups-in-js-and-native}

从 Kotlin 1.7.0 起，除 JVM 外，JS 和 Native 平台也支持具名捕获组。

在正则表达式中使用 `(?<name>group)` 语法为捕获组命名。要获取某个组匹配的文本，请调用新引入的 [`MatchGroupCollection.get()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/get.html) 函数并传入组名。

#### 按名称获取匹配组的值 {id=retrieve-matched-group-value-by-name}

下面以匹配城市坐标为例。通过 [`groups`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-match-result/groups.html) 获取正则表达式匹配的组集合。对比以下两种用 `value` 获取组内容的方式，一种按编号（索引）查找，另一种按名称查找：

```kotlin
fun main() {
    val regex = "\\b(?<city>[A-Za-z\\s]+),\\s(?<state>[A-Z]{2}):\\s(?<areaCode>[0-9]{3})\\b".toRegex()
    val input = "Coordinates: Austin, TX: 123"
    val match = regex.find(input)!!
    println(match.groups["city"]?.value) // "Austin" — by name
    println(match.groups[2]?.value) // "TX" — by number
}
```

#### 具名反向引用 {id=named-backreferencing}

现在，反向引用捕获组时也可以使用组名。反向引用会匹配与捕获组此前匹配的文本相同的内容。为此，请在正则表达式中使用 `\k<name>` 语法：

```kotlin
fun backRef() {
    val regex = "(?<title>\\w+), yes \\k<title>".toRegex()
    val match = regex.find("Do you copy? Sir, yes Sir!")!!
    println(match.value) // "Sir, yes Sir"
    println(match.groups["title"]?.value) // "Sir"
}
```

#### 替换表达式中的具名组 {id=named-groups-in-replacement-expressions}

替换表达式也可以按名称引用捕获组。以 [`replace()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-regex/replace.html) 和 [`replaceFirst()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-regex/replace-first.html) 为例，前者用替换表达式替换输入中所有与指定正则表达式匹配的内容，后者只替换第一次匹配的内容。

替换字符串中的 `${name}` 会被替换为指定名称的捕获组所匹配的子序列。下面对比按名称和按索引引用组的替换方式：

```kotlin
fun dateReplace() {
    val dateRegex = Regex("(?<dd>\\d{2})-(?<mm>\\d{2})-(?<yyyy>\\d{4})")
    val input = "Date of birth: 27-04-2022"
    println(dateRegex.replace(input, "\${yyyy}-\${mm}-\${dd}")) // "Date of birth: 2022-04-27" — by name
    println(dateRegex.replace(input, "\$3-\$2-\$1")) // "Date of birth: 2022-04-27" — by number
}
```

## Gradle

本版新增了构建报告、Gradle 插件变体支持、kapt 统计信息等功能：

* [新的增量编译方案](#a-new-approach-to-incremental-compilation)
* [用于跟踪编译器性能的新构建报告](#build-reports-for-kotlin-compiler-tasks)
* [Gradle 和 Android Gradle 插件最低支持版本的变更](#bumping-minimum-supported-versions)
* [支持 Gradle 插件变体](#support-for-gradle-plugin-variants)
* [Kotlin Gradle 插件 API 更新](#updates-in-the-kotlin-gradle-plugin-api)
* [通过 plugins API 使用 sam-with-receiver 插件](#the-sam-with-receiver-plugin-is-available-via-the-plugins-api)
* [编译任务的变化](#changes-in-compile-tasks)
* [kapt 新增各注解处理器生成的文件统计信息](#statistics-of-generated-files-by-each-annotation-processor-in-kapt)
* [弃用 kotlin.compiler.execution.strategy 系统属性](#deprecation-of-the-kotlin-compiler-execution-strategy-system-property)
* [移除已弃用的选项、方法和插件](#removal-of-deprecated-options-methods-and-plugins)

### 新的增量编译方案 {id=a-new-approach-to-incremental-compilation}

> 新的增量编译方案处于[实验阶段](components-stability.md)，可能随时移除或变更，需要显式选择加入（详见下文）。建议仅用于评估，欢迎在 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 中提供反馈。
>
{style="warning"}

Kotlin 1.7.0 重新设计了处理跨模块变更的增量编译机制。现在，非 Kotlin 依赖模块内部的变更也支持增量编译，并与 [Gradle 构建缓存](https://docs.gradle.org/current/userguide/build_cache.html)兼容。我们还改进了对编译规避机制的支持。

如果你使用构建缓存或经常修改非 Kotlin 的 Gradle 模块，新方案带来的收益可能最显著。在 Kotlin 项目的 `kotlin-gradle-plugin` 模块上进行的测试显示，缓存命中后再进行修改，构建性能提升了 80% 以上。

要试用新方案，请在 `gradle.properties` 中设置以下选项：

```none
kotlin.incremental.useClasspathSnapshot=true
```

> 新的增量编译方案目前仅适用于 Gradle 构建系统中的 JVM 后端。
>
{style="note"}

阅读[这篇博文](https://blog.jetbrains.com/kotlin/2022/07/a-new-approach-to-incremental-compilation-in-kotlin/)了解新方案的底层实现。

我们计划让这项技术进入稳定阶段，并支持其他后端（如 JS）和构建系统。如果遇到问题或异常行为，请在 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 中报告。谢谢！

Kotlin 团队非常感谢 [Ivan Gavrilovic](https://github.com/gavra0)、[Hung Nguyen](https://github.com/hungvietnguyen)、[Cédric Champeau](https://github.com/melix) 和其他外部贡献者的帮助。

### Kotlin 编译器任务的构建报告 {id=build-reports-for-kotlin-compiler-tasks}

> Kotlin 构建报告目前为[实验性功能](components-stability.md)，可能随时移除或变更。你需要显式选择加入（详见下文）。请仅用于评估。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 中提供反馈。
>
{style="warning"}

Kotlin 1.7.0 引入了构建报告，帮助跟踪编译器性能。报告包含各编译阶段的耗时和无法执行增量编译的原因。

排查编译器任务的问题时，构建报告很有用，例如：

* Gradle 构建耗时过长，需要查找性能不佳的根本原因。
* 同一项目的编译时间不一致，有时只需几秒，有时却要几分钟。

要启用构建报告，请在 `gradle.properties` 中声明报告的输出位置：

```none
kotlin.build.report.output=file
```

可使用以下值或其组合：

* `file` 将构建报告保存到本地文件。
* `build_scan` 将构建报告保存到[构建扫描](https://scans.gradle.com/)的 `custom values` 部分。

  > Gradle Enterprise 插件限制了自定义值的数量和长度。大型项目中的部分值可能会丢失。
  >
  {style="note"}

* `http` 通过 HTTP(S) 发送构建报告。POST 方法以 JSON 格式发送指标。数据可能随版本变化。你可以在 [Kotlin 仓库](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/report/data/GradleCompileStatisticsData.kt)中查看当前版本发送的数据。

编译耗时过长时，分析构建报告有助于解决两类常见问题：

* 构建未采用增量编译。请分析原因并解决根本问题。
* 构建采用了增量编译，但仍耗时过长。可以尝试重新组织源文件，例如拆分大文件、将不同的类放入不同文件、重构大型类或将顶层函数分散到不同文件中。

阅读[这篇博文](https://blog.jetbrains.com/kotlin/2022/06/introducing-kotlin-build-reports/)了解新构建报告的更多信息。

欢迎在自己的基础设施中试用构建报告。如有反馈、问题或改进建议，请在[问题跟踪系统](https://youtrack.jetbrains.com/newIssue)中提交。谢谢！

### 提高最低支持版本 {id=bumping-minimum-supported-versions}

从 Kotlin 1.7.0 起，[最低支持的 Gradle 版本已提高到](https://youtrack.jetbrains.com/issue/KT-49733/Bump-minimal-supported-Gradle-version-to-6-7-1) 6.7.1。为了支持 [Gradle 插件变体](#support-for-gradle-plugin-variants)和新版 Gradle API，我们必须提高最低支持版本。借助 Gradle 插件变体，今后应该无需再频繁提高最低支持版本。

Android Gradle 插件的最低支持版本也已提高到 3.6.4。

### 支持 Gradle 插件变体 {id=support-for-gradle-plugin-variants}

Gradle 7.0 为插件作者引入了[带变体的插件](https://docs.gradle.org/7.0/userguide/implementing_gradle_plugins.html#plugin-with-variants)。借助这项功能，可以更轻松地支持 Gradle 的新功能，同时保持与 7.1 之前版本的兼容性。了解 [Gradle 如何选择变体](https://docs.gradle.org/current/userguide/variant_model.html)。

借助 Gradle 插件变体，我们可以针对不同 Gradle 版本发布不同的 Kotlin Gradle 插件变体。`main` 变体对应受支持的最早 Gradle 版本，目标是支持基本的 Kotlin 编译。每个变体会实现对应版本的 Gradle 功能，最新变体支持的功能最全面。这样，我们可以延长对旧版 Gradle 的支持，但只提供部分功能。

Kotlin Gradle 插件目前只有两个变体：

* `main` 适用于 Gradle 6.7.1 至 6.9.3。
* `gradle70` 适用于 Gradle 7.0 及更高版本。

未来的 Kotlin 版本中可能会加入更多变体。

要查看构建所用的变体，请启用 [`--info` 日志级别](https://docs.gradle.org/current/userguide/logging.html#sec:choosing_a_log_level)，查找输出中以 `Using Kotlin Gradle plugin` 开头的字符串，例如 `Using Kotlin Gradle plugin main variant`。

> 以下是 Gradle 选择变体时一些已知问题的解决办法：[pluginManagement 中的 ResolutionStrategy 对多变体插件无效](https://github.com/gradle/gradle/issues/20545)、[将插件添加为 `buildSrc` 的通用依赖项时插件变体被忽略](https://github.com/gradle/gradle/issues/20847)。
>
{style="note"}

请在[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-49227/Support-Gradle-plugins-variants)中提供反馈。

### Kotlin Gradle 插件 API 更新 {id=updates-in-the-kotlin-gradle-plugin-api}

Kotlin Gradle 插件的 API 构件有以下改进：

* 为允许用户配置输入的 Kotlin/JVM 和 Kotlin/kapt 任务新增了接口。
* 新增 `KotlinBasePlugin` 接口，所有 Kotlin 插件都继承自该接口。若想在应用任意 Kotlin Gradle 插件（JVM、JS、Multiplatform、Native 等）时触发配置操作，可以使用这个接口：

  ```kotlin
  project.plugins.withType<org.jetbrains.kotlin.gradle.plugin.KotlinBasePlugin>() {
      // Configure your action here
  }
  ```
  欢迎在[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-48008/Consider-offering-a-KotlinBasePlugin)中反馈 `KotlinBasePlugin` 的使用体验。

* 我们为 Android Gradle 插件自行配置 Kotlin 编译打下了基础，届时你将无需再向构建中添加 Kotlin Android Gradle 插件。请关注 [Android Gradle 插件发布公告](https://developer.android.com/studio/releases/gradle-plugin)，了解相关支持并试用！

### 通过 plugins API 使用 sam-with-receiver 插件 {id=the-sam-with-receiver-plugin-is-available-via-the-plugins-api}

使用 [sam-with-receiver 编译器插件](sam-with-receiver-plugin.md) 时可以通过 [Gradle plugins DSL](https://docs.gradle.org/current/userguide/plugins.html#sec:plugins_block) 进行配置：

```kotlin
plugins {
    id("org.jetbrains.kotlin.plugin.sam.with.receiver") version "$kotlin_version"
}
```

### 编译任务的变化 {id=changes-in-compile-tasks}

本版对编译任务做了多项调整：

* Kotlin 编译任务不再继承 Gradle 的 `AbstractCompile` 任务，只继承 `DefaultTask`。
* `sourceCompatibility` 和 `targetCompatibility` 是 `AbstractCompile` 任务的输入。由于不再继承该任务，Kotlin 用户的脚本中也不再提供这些输入。
* `SourceTask.stableSources` 输入不再可用，请改用 `sources` 输入。`setSource(...)` 方法仍然可用。
* 所有编译任务现在都通过 `libraries` 输入指定编译所需的库列表。`KotlinCompile` 任务仍保留已弃用的 Kotlin 属性 `classpath`，将在后续版本移除。
* 编译任务仍实现 `PatternFilterable` 接口，可用来筛选 Kotlin 源文件。`sourceFilesExtensions` 输入已移除，请改用 `PatternFilterable` 的方法。
* 已弃用的 Gradle 输出 `destinationDir: File` 已替换为 `destinationDirectory: DirectoryProperty`。
* Kotlin/Native 的 `AbstractNativeCompile` 任务现在继承 `AbstractKotlinCompileTool` 基类。这是将 Kotlin/Native 构建工具与其他工具集成的第一步。

请在[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-32805)中提供反馈。

### kapt 按注解处理器统计生成的文件 {id=statistics-of-generated-files-by-each-annotation-processor-in-kapt}

`kotlin-kapt` Gradle 插件已能[报告各处理器的性能统计信息](https://github.com/JetBrains/kotlin/pull/4280)。从 Kotlin 1.7.0 起，它还能报告每个注解处理器生成的文件数量。

这有助于发现构建中未实际使用的注解处理器。你可以利用报告找出触发了不必要的注解处理器的模块，并调整这些模块，避免再次触发。

按以下两步启用统计功能：

* 在 `build.gradle.kts` 中将 `showProcessorStats` 标志设为 `true`：

  ```kotlin
  kapt {
      showProcessorStats = true
  }
  ```

* 在 `gradle.properties` 中将 Gradle 属性 `kapt.verbose` 设为 `true`：
  
  ```none
  kapt.verbose=true
  ```

> 也可以使用[命令行选项 `verbose`](kapt.md#cli) 启用详细输出。
>
{style="note"}

统计信息会出现在 `info` 级别的日志中。`Annotation processor stats:` 行后列出每个注解处理器的执行时间。接下来是 `Generated files report:` 行及各注解处理器生成的文件数量。例如：

```text
[INFO] Annotation processor stats:
[INFO] org.mapstruct.ap.MappingProcessor: total: 290 ms, init: 1 ms, 3 round(s): 289 ms, 0 ms, 0 ms
[INFO] Generated files report:
[INFO] org.mapstruct.ap.MappingProcessor: total sources: 2, sources per round: 2, 0, 0
```

请在[这张 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-51132/KAPT-Support-reporting-the-number-of-generated-files-by-each-ann)中提供反馈。

### 弃用 kotlin.compiler.execution.strategy 系统属性 {id=deprecation-of-the-kotlin-compiler-execution-strategy-system-property}

Kotlin 1.6.20 引入了[用于指定 Kotlin 编译器执行策略的新属性](whatsnew1620.md#properties-for-defining-kotlin-compiler-execution-strategy)。从 Kotlin 1.7.0 起，旧系统属性 `kotlin.compiler.execution.strategy` 进入弃用周期，建议改用新属性。

使用 `kotlin.compiler.execution.strategy` 系统属性时，你会收到警告。该属性将在后续版本中移除。要保留原有行为，请将系统属性替换为同名 Gradle 属性。例如，可以在 `gradle.properties` 中进行设置：

```none
kotlin.compiler.execution.strategy=out-of-process
```

你还可以使用编译任务的 `compilerExecutionStrategy` 属性。详情请参阅[编译器执行策略](compiler-execution-strategy.md)。

### 移除已弃用的选项、方法和插件 {id=removal-of-deprecated-options-methods-and-plugins}

#### 移除 useExperimentalAnnotation 方法 {id=removal-of-the-useexperimentalannotation-method}

Kotlin 1.7.0 完成了 Gradle 方法 `useExperimentalAnnotation` 的弃用周期。要在模块中选择加入 API，请改用 `optIn()`。

例如，对于多平台 Gradle 模块：

```kotlin
sourceSets {
    all {
        languageSettings.optIn("org.mylibrary.OptInAnnotation")
    }
}
```

了解 Kotlin 中的[选择加入要求](opt-in-requirements.md)。

#### 移除已弃用的编译器选项 {id=removal-of-deprecated-compiler-options}

以下编译器选项的弃用周期已结束：

* `kotlinOptions.jdkHome` 在 1.5.30 中弃用，本版已移除。包含该选项的 Gradle 构建现在会失败。建议改用 Kotlin 1.5.30 起就已支持的 [Java 工具链](whatsnew1530.md#support-for-java-toolchains)。
* 已弃用的 `noStdlib` 编译器选项也已移除。Gradle 插件通过 `kotlin.stdlib.default.dependency=true` 属性控制是否引入 Kotlin 标准库。

> 编译器参数 `-jdkHome` 和 `-no-stdlib` 仍然可用。
>
{style="note"}

#### 移除已弃用的插件 {id=removal-of-deprecated-plugins}

Kotlin 1.4.0 弃用的 `kotlin2js` 和 `kotlin-dce-plugin` 插件已在本版移除。请使用新的 `org.jetbrains.kotlin.js` 插件替代 `kotlin2js`。正确配置 Kotlin/JS Gradle 插件后，死代码消除（DCE）就会生效。

在 Kotlin 1.6.0 中，我们将 `KotlinGradleSubplugin` 类的弃用级别改为 `ERROR`。开发者以往使用这个类编写编译器插件。[本版已将其移除](https://youtrack.jetbrains.com/issue/KT-48831/)，请改用 `KotlinCompilerPluginSupportPlugin` 类。

> 建议在整个项目中统一使用 1.7.0 或更高版本的 Kotlin 插件。
>
{style="tip"}

#### 移除已弃用的协程 DSL 选项和属性 {id=removal-of-the-deprecated-coroutines-dsl-option-and-property}

我们移除了已弃用的 Gradle DSL 选项 `kotlin.experimental.coroutines` 和 `gradle.properties` 中的 `kotlin.coroutines` 属性。现在可以直接使用_[挂起函数](coroutines-basics.md)_，或在构建脚本中[添加 `kotlinx.coroutines` 依赖项](gradle-configure-project.md#set-a-dependency-on-a-kotlinx-library)。

详情请参阅[协程指南](coroutines-guide.md)。

#### 移除工具链扩展方法中的类型转换 {id=removal-of-the-type-cast-in-the-toolchain-extension-method}

在 Kotlin 1.7.0 之前，使用 Kotlin DSL 配置 Gradle 工具链时，必须显式转换为 `JavaToolchainSpec` 类型：

```kotlin
kotlin {
    jvmToolchain {
        (this as JavaToolchainSpec).languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)
    }
}
```

现在可以省略 `(this as JavaToolchainSpec)` 部分：

```kotlin
kotlin {
    jvmToolchain {
        languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)
    }
}
```

## 迁移到 Kotlin 1.7.0 {id=migrating-to-kotlin-170}

### 安装 Kotlin 1.7.0 {id=install-kotlin-170}

IntelliJ IDEA 2022.1 和 Android Studio Chipmunk（212）会自动提示你将 Kotlin 插件更新到 1.7.0。

> 对于 IntelliJ IDEA 2022.2、Android Studio Dolphin（213）和 Android Studio Electric Eel（221），Kotlin 插件 1.7.0 将随后续的 IDE 更新提供。
> 
{style="note"}

可从 [GitHub 发布页](https://github.com/JetBrains/kotlin/releases/tag/v1.7.0)下载新版命令行编译器。

### 迁移现有项目或使用 Kotlin 1.7.0 创建新项目 {id=migrate-existing-or-start-a-new-project-with-kotlin-170}

* 要将现有项目迁移到 Kotlin 1.7.0，请将 Kotlin 版本改为 `1.7.0`，然后重新导入 Gradle 或 Maven 项目。[了解如何升级到 Kotlin 1.7.0](releases.md#update-to-a-new-kotlin-version)。

* 要使用 Kotlin 1.7.0 创建新项目，请先更新 Kotlin 插件，再通过 **File** | **New** | **Project** 启动项目向导。

### Kotlin 1.7.0 兼容性指南 {id=compatibility-guide-for-kotlin-170}

Kotlin 1.7.0 是功能版本，可能引入与早期语言版本编写的代码不兼容的变更。详细变更列表见 [Kotlin 1.7.0 兼容性指南](compatibility-guide-17.md)。
