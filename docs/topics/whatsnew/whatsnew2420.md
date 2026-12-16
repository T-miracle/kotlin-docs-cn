[//]: # (title: Kotlin 2.4.20 新特性)

<show-structure depth="1"/>

<web-summary>阅读 Kotlin 2.4.20 版本说明，了解新的实验性特性以及标准库、
Native、Wasm、JS、Gradle、BTA 和 Kotlin 编译器的更新。</web-summary>

_[发布日期：2026 年 9 月 7 日](releases.md#release-history)_

<tldr>
    <p>有关错误修复版本 2.4.21 的详情，请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.21">更新日志</a>。</p>
</tldr>

Kotlin 2.4.20 已发布！本次发布的主要亮点如下：

* **标准库**：[支持恢复协程堆栈跟踪，新增检查集合元素相等性和唯一性的函数，为 `kotlin.test` 断言函数新增重载](#standard-library)
* **Kotlin/Native**：[新增 Swift 导出功能，改进增量编译，为 SwiftPM 依赖项自动生成 `Package.swift` 文件](#kotlin-native)
* **Kotlin/Wasm**：[调整 `@JsFun` 声明中顶层 `require()` 调用的处理方式，改进伴生对象的初始化顺序，Kotlin Gradle 插件支持 Wasmtime，新增编译模式，缩小函数式接口的二进制体积](#kotlin-wasm)
* **Kotlin/JS**：[新增浏览器测试 DSL，支持将挂起 lambda 表达式导出为异步函数，改进数据类导出支持](#kotlin-js)
* **Gradle**：[支持 Gradle 9.7.0，改进 Problems API 的报告方式](#gradle)
* **构建工具 API**：[支持新目标 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据](#build-tools-api)
* **Kotlin 编译器**：[`kotlinr` 运行命令和独立的原生镜像](#kotlin-compiler)

你也可以观看以下视频，了解本次更新的概况：

<video src="https://www.youtube.com/v/UhRfN7fx5rs" title="Kotlin 2.4.20 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 更新到 Kotlin 2.4.20 {id=update-to-kotlin-2420}

最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)
和 [Android Studio](https://developer.android.com/studio) 已内置最新版 Kotlin。

要更新到新版 Kotlin，请确保 IDE 已更新到最新版本，并在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)
改为 2.4.20。

## 新的稳定特性 {id=new-stable-features}
<primary-label ref="stable"/>

Kotlin 2.2.20 在 JVM 21 及更高版本上引入了使用 `invokedynamic` 编译 `when` 表达式的实验性支持。

在 Kotlin 2.4.20 中，该功能已进入[稳定阶段](components-stability.md#stability-levels-explained)并
默认启用。

更多信息见[文档](control-flow.md#bytecode-generation-on-the-jvm)。

## 尚未稳定的新特性 {id=new-experimental-features}
<primary-label ref="experimental-exp"/>

此版本提供以下尚未稳定的特性，
涵盖 [Beta](components-stability.md#stability-levels-explained)、[Alpha](components-stability.md#stability-levels-explained) 和[实验阶段](components-stability.md#stability-levels-explained)：

* [标准库：支持恢复协程堆栈跟踪](#support-for-coroutine-stack-trace-recovery)
* [标准库：新增检查集合元素相等性和唯一性的函数](#new-functions-to-check-collection-elements-for-equality-and-uniqueness)
* [标准库：为 `kotlin.test` 断言函数新增重载](#new-overloads-for-kotlin-test-assertion-functions)
* [Kotlin/Native：新增 Swift 导出功能](#new-swift-export-features)
* [Kotlin/Native：改进 `klib` 构件的增量编译](#improved-incremental-compilation-of-klib-artifacts)
* [Kotlin/JS：新增浏览器测试 DSL](#a-new-dsl-for-browser-testing)
* [Kotlin/JS：支持将挂起 lambda 表达式导出为异步函数](#support-for-exporting-suspending-lambdas-as-async-functions)
* [构建工具 API：支持 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据](#support-for-kotlin-js-kotlin-wasm-and-kotlin-metadata)
* [Kotlin 编译器：独立的原生镜像](#native-image)

## 标准库 {id=standard-library}

Kotlin 2.4.20 支持恢复协程堆栈跟踪，新增了检查集合元素
相等性和唯一性的函数，还为 `kotlin.test` 断言函数新增了重载。

### 支持恢复协程堆栈跟踪 {id=support-for-coroutine-stack-trace-recovery}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

Kotlin 2.4.20 将 [`StackTraceRecoverable`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines.debug/-stack-trace-recoverable/)
接口加入标准库，改善了与 `kotlinx.coroutines` 库的集成。现在，你可以
定义如何为恢复堆栈跟踪创建新的异常实例，无须添加对 `kotlinx.coroutines` 的依赖。

当一个协程抛出异常而另一个协程重新抛出该异常时，恢复堆栈跟踪有助于调试。
你可以看到异常最初的抛出位置，以及另一个协程重新抛出它的位置。

`kotlinx.coroutines` 库会创建新的异常实例，并附加协程堆栈跟踪信息，
从而恢复堆栈跟踪。如果异常的构造函数只接受异常消息、只接受异常原因、
同时接受两者，或不接受任何实参，这一过程会自动完成。

如果异常构造函数还有其他必填实参，例如行号或错误码，请实现
`StackTraceRecoverable` 接口，指定 `kotlinx.coroutines` 库如何创建该异常的新实例。

要实现此接口，请重写 [`copyForStackTraceRecovery()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines.debug/-stack-trace-recoverable/copy-for-stack-trace-recovery.html)
函数。在重写的函数中返回用于恢复堆栈跟踪的新异常实例。如果不希望
`kotlinx.coroutines` 库复制该异常，则返回 `null`。

> `StackTraceRecoverable` 接口适用于所有目标，但 `kotlinx.coroutines`
> 库仅在 JVM 上使用此接口恢复堆栈跟踪。
>
{style="note"}

这些 API 处于[实验阶段](components-stability.md#stability-levels-explained)，需要使用
`@OptIn(ExperimentalStdlibCoroutineSupportApi::class)` 注解选择加入。

以下自定义异常示例在为恢复堆栈跟踪而创建新实例时保留了
`line` 属性：

```kotlin
import kotlin.coroutines.ExperimentalStdlibCoroutineSupportApi
import kotlin.coroutines.debug.StackTraceRecoverable

@OptIn(ExperimentalStdlibCoroutineSupportApi::class)
class FileEditException
// The implementation requires a private constructor
// to pass the cause to the IllegalStateException constructor
private constructor(
    val line: Int,
    private val detail: String,
    cause: Throwable?,
) : IllegalStateException("When editing line $line: $detail", cause),
    // Implements StackTraceRecoverable for stack trace recovery
    StackTraceRecoverable<FileEditException> {

    constructor(line: Int, detail: String) : this(line, detail, null)

    // Copies the line number and message details
    override fun copyForStackTraceRecovery(): FileEditException =
        FileEditException(line, detail, this)
    }

fun main() {
    val original = FileEditException(15, "Unexpected token")

    // Normally, you don't need to call this function directly unless you're testing its behavior
    // The kotlinx.coroutines library invokes it automatically during stack trace recovery
    val copy = original.copyForStackTraceRecovery()

    println(copy.message)
    // When editing line 15: Unexpected token

    println(copy.cause == original)
    // true
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4.20"}

更多信息见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/stdlib/KEEP-0461-stacktrace-recoverable.md)。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-86595) 上提供反馈。

### 新增检查集合元素相等性和唯一性的函数 {id=new-functions-to-check-collection-elements-for-equality-and-uniqueness}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

在 Kotlin 2.4.20 之前，要检查集合中的元素是否各不相同或全部相等，只能采用
效率较低的写法。

为此，Kotlin 2.4.20 引入了以下实验性函数：

| 函数 | 检查内容 |
|------------------------------------------------------------------------------------------------------------|------------------------------------------------------------|
| [`allDistinct()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/all-distinct.html) | 集合中的值是否各不相同。 |
| [`allDistinctBy()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/all-distinct-by.html) | 各个对象的指定属性值是否各不相同。 |
| [`allEqual()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/all-equal.html) | 集合中的值是否全部相等。 |
| [`allEqualBy()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/all-equal-by.html) | 各个对象的指定属性值是否全部相等。 |

这些函数可用于集合、序列和数组。与其他集合操作一样，它们根据结构相等性
比较元素。

这些函数处于[实验阶段](components-stability.md#stability-levels-explained)，需要使用
`@OptIn(ExperimentalStdlibApi::class)` 注解或编译器选项 `-opt-in=kotlin.ExperimentalStdlibApi` 选择加入：

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
    data class Response(
        val participantId: String,
        val answer: String,
        val responseDate: String
    )

    val responses = listOf(
        Response("P001", "Yes", "2026-07-21"),
        Response("P002", "Maybe", "2026-07-21"),
        Response("P003", "No", "2026-07-21")
    )

    // Checks if all participants gave the same answer
    println(responses.allEqualBy { it.answer })
    // false

    // Checks for duplicate participants
    println(responses.allDistinctBy { it.participantId })
    // true

    // Checks if all responses were submitted on the same date
    println(responses.allEqualBy { it.responseDate })
    // true

    val answers = responses.map { it.answer }

    // Checks if answers are identical
    println(answers.allEqual())
    // false

    // Checks if answers are distinct
    println(answers.allDistinct())
    // true
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4.20"}

欢迎在 [KEEP 提案](https://github.com/Kotlin/KEEP/discussions/495)中提供反馈。

### 为 `kotlin.test` 断言函数新增重载 {id=new-overloads-for-kotlin-test-assertion-functions}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

Kotlin 2.4.20 为 `kotlin.test` 断言函数新增了重载。这些重载接受一个 lambda 表达式，
仅在断言失败时才生成错误消息。

以前，`kotlin.test` 中的 `assertTrue()` 和 `assertEquals()` 等断言函数只接受预先格式化的错误
消息。每次断言都要构建消息，即使断言成功、实际并未使用消息也是如此。

新的重载与 JUnit 5 保持一致，允许通过 lambda 表达式按需提供消息，无须预先传入
字符串。这样可以提高性能，尤其是在使用 [Power-assert 编译器插件](power-assert.md)时，
该插件会为断言生成详细的错误消息。

以下断言函数提供了新重载：

| 函数 | 说明 |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| [`assertTrue()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-true.html) / [`assertFalse()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-false.html) | 检查值是 `true` 还是 `false`。 |
| [`assertEquals()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-equals.html) / [`assertNotEquals()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-not-equals.html) | 检查两个值是否相等。 |
| [`assertSame()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-same.html) / [`assertNotSame()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-not-same.html) | 检查两个值是否指向同一实例。 |
| [`assertIs()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-is.html) / [`assertIsNot()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-is-not.html) | 检查值是否为指定类型。`assertIs()` 还会将值智能转换为该类型。 |
| [`assertNull()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-null.html) | 检查值是否为 `null`。 |
| [`assertContains()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-contains.html) | 检查集合、数组、序列、区间或映射中是否存在指定元素（键、字符、子字符串或正则表达式匹配项）。 |
| [`assertContentEquals()`](https://kotlinlang.org/api/core/kotlin-test/kotlin.test/assert-content-equals.html) | 检查集合、序列或数组是否按相同顺序包含相等的元素。 |

要使用新 API，请通过 `@OptIn(ExperimentalKotlinTestApi::class)` 注解显式选择加入：

```kotlin
import kotlin.test.ExperimentalKotlinTestApi
import kotlin.test.assertEquals
import kotlin.test.assertTrue

@OptIn(ExperimentalKotlinTestApi::class)
fun testValues(actual: Int, expected: Int, items: List<String>) {
    // The message is built only if the assertion fails
    assertTrue(actual > 0) { "Expected a positive value but got $actual" }

    // Avoids formatting the list unless the assertion fails
    assertEquals(expected, actual) { "Unexpected value for items: ${items.joinToString()}" }
}
```

更多信息见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/stdlib/KEEP-0465-kotlin.test-lazy-assertion-messages.md)。

## Kotlin/Native {id=kotlin-native}

Kotlin 2.4.20 可以在 Kotlin 多平台项目中为 SwiftPM 依赖项自动生成 `Package.swift` 文件，
还新增了对密封类和跨语言继承等 Swift 导出功能的支持，并改进了
增量编译。

### 为 SwiftPM 依赖项生成 `Package.swift` {id=generated-packageswift-for-swiftpm-dependencies}
<secondary-label ref="native"/>

导出依赖 SwiftPM 包的 XCFramework 时，必须发布生成的 SwiftPM 包，
以便正确解析依赖项。为此，Gradle 任务 `assembleSharedXCFramework` 现在会生成 `Package.swift` 文件，
供你随 XCFramework 一起分发。

详情见 [SwiftPM 导出页面](https://kotlinlang.org/docs/multiplatform/multiplatform-spm-export.html)。

### 新增 Swift 导出功能 {id=new-swift-export-features}
<primary-label ref="alpha"/>
<secondary-label ref="native"/>

#### 密封类 {id=sealed-classes}

Kotlin 2.4.20 为 Swift 导出新增了对密封类和密封接口的支持。

以前，对密封类型使用 `switch` 语句时，必须为每个语句编写 `default` 分支。
现在，Kotlin 中定义的密封层次结构会映射为 Swift 枚举，因此可以编写穷尽所有情况的 `switch`
语句，并在 Xcode 中获得完整的自动补全支持。

Swift 导出会为每个密封类型生成 `sealedType()` 方法。该方法返回一个 Swift 枚举，其成员对应
密封层次结构的直接子类。可以嵌套调用该方法，匹配更深层级的子类。

例如，在 Kotlin 中声明一个密封接口及其类层次结构：

```kotlin
// Kotlin
sealed interface Shape

class Circle : Shape {
    override fun toString(): String = "Circle"
}

class Rectangle : Shape {
    override fun toString(): String = "Rectangle"
}

fun createCircle(): Shape = Circle()
```

在 Swift 端，可以使用不含 `default` 分支的穷尽式 `switch`：

```swift
// Swift
let shape = createCircle()

let name = switch shape.sealedType() {
    case let .circle(type): "It's a \(type.value)"
    case let .rectangle(type): "It's a \(type.value)"
}
// name == "It's a Circle"
```

由于 `switch` 必须穷尽所有情况，向密封层次结构中添加新子类后，编译器会提醒你，
方便你立即处理新情况，避免依赖 `default` 分支。

#### Swift 导出中的跨语言继承 {id=cross-language-inheritance-in-swift-export}

Kotlin 2.4.20 为 Swift 导出引入了跨语言继承支持。

该功能的常见用法是[反向导入](native-lib-import-stability.md#swift-library-import)模式，
即在 Kotlin 中定义契约，在 Swift 端提供平台专属实现。当你需要使用
无法直接导入 Kotlin 的纯 Swift 库时，这种方式尤其有用。

要实现这种模式，请在 Kotlin 中声明一个供 Swift 实现继承的超类和一个接口。
然后在 Swift 中实现该接口，并将 Swift 对象传给接受此接口的 Kotlin 函数。
以 CryptoKit 库为例：

1. 在 Kotlin 端，声明一个接口、一个接受该接口的函数以及一个 `open` 基类：

   ```kotlin
   // Kotlin
   interface CryptoProvider {
       fun hashMD5(input: String): String
   }

   fun processHash(provider: CryptoProvider, input: String): String = provider.hashMD5(input)

   open class SwiftBase
   ```

2. 在 Swift 端，继承导出的 `SwiftBase` 类，使用纯 Swift 库实现接口，
   再将对象传回 Kotlin：

   ```swift
   // Swift
   import CryptoKit

   final class IosCryptoProvider: SwiftBase, CryptoProvider {
       func hashMD5(input: String) -> String {
           guard let data = input.data(using: .utf8) else { return "failed" }
           return Insecure.MD5.hash(data: data).description
       }
   }

   let provider = IosCryptoProvider()

   // Calls the Kotlin function, which calls hashMD5() back in Swift
   print(processHash(provider: provider, input: "Hello, world!"))
   ```

当 Kotlin 收到 Swift 对象时，会像处理普通接口的实现一样处理该对象，直接调用 Swift 代码。

有关 Swift 导出的更多细节，请参阅[文档](native-swift-export.md)。

### 改进 `klib` 构件的增量编译 {id=improved-incremental-compilation-of-klib-artifacts}
<primary-label ref="beta"/>
<secondary-label ref="native"/>

Kotlin 2.4.20 提高了 `klib` 构件增量编译的稳定性，此功能现已[进入 Beta 阶段](components-stability.md#kotlin-native)。

这项优化最早在 [Kotlin 1.9.20](whatsnew1920.md#incremental-compilation-of-klib-artifacts) 中引入，
实践表明它可以大幅缩短调试构建的编译时间。此后，我们修复了多个问题，并提高了性能。

要试用增量编译，请在 `gradle.properties` 文件中添加以下选项：

```properties
kotlin.incremental.native=true
```

我们正在积极收集反馈，计划在后续 Kotlin 版本中为所有项目默认启用
增量编译。如遇问题，请通过[问题跟踪器](https://kotl.in/issue)报告。

## Kotlin/Wasm {id=kotlin-wasm}

Kotlin 2.4.20 更改了 Kotlin/Wasm 处理 `@JsFun` 声明中顶层 `require()` 调用的方式，统一了伴生
对象与 JVM 上的初始化顺序，减小了函数式接口的二进制体积，引入了新的编译
模式，还在 Kotlin Gradle 插件中支持了将 Wasmtime 用作 `wasmWasi` 目标的运行时。

### `@JsFun` 声明中顶层 `require()` 调用的变化 {id=changes-to-top-level-require-calls-in-jsfun-declarations}
<secondary-label ref="wasm"/>

如果 [`@JsFun`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-js-fun/) 声明使用顶层 `require()` 函数，Kotlin/Wasm 现在会报错。

以前，编译器会在 `import-object.mjs` 文件中生成 `require` 变量，使 `@JsFun` 声明
可以调用 `require()`。

这种行为无意中暴露了编译器的实现细节。为帮助用户迁移，Kotlin/Wasm
不再生成 `require` 声明，编译器也会报告此类调用错误。例如：

```kotlin
// Reports an error
@JsFun("(mod) => require(mod)")
external fun loadModule(mod: String): JsAny
```

要适应此变更，请将 `@JsFun` 声明中的顶层 `require()` 调用替换为 [`@JsModule`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.js/-js-module/) 注解：

```kotlin
@JsModule("module")
external val module: Module

external interface Module {
    // Defines the expected module members
}
```

如需动态加载模块，请改用 `import()` 表达式。
添加 `/* webpackIgnore: true */` 魔法注释，可以防止 webpack 解析动态导入：

```kotlin
@JsFun("""
    ((module) => () => module)(
        await import(/* webpackIgnore: true */ "module")
    )
""")
private external fun loadModuleDynamically(): JsAny?
```

也可以有条件地使用 `import()` 表达式。例如，仅在 Node.js 中运行时加载某个模块：

```kotlin
@JsFun("""
    ((module) => () => module)(
        ((typeof process !== "undefined") && (process.release.name === "node"))
            ? await import(/* webpackIgnore: true */ "module")
            : null
    )
""")
private external fun loadNodeModule(): JsAny?
```

如果项目的依赖项需要顶层 `require()` 函数，可以暂时将它添加为 `globalThis` 的属性：

```kotlin
@JsFun("""
    ((module) => {
        globalThis.require = module.default.createRequire(import.meta.url)
        return () => {}
    })(await import("node:module"))
""")
external fun defineRequire()
```

如遇问题，请通过[问题跟踪器](https://youtrack.jetbrains.com/issue/KT-86192)反馈。

### 改进伴生对象的初始化顺序 {id=improved-companion-object-initialization-order}
<secondary-label ref="wasm"/>

Kotlin/Wasm 现在先初始化超类的伴生对象，再初始化子类的伴生对象，与 JVM 的行为一致。
以前，初始化顺序可能颠倒，导致不同平台上的行为不一致。

此更新提升了跨平台一致性，减少了类初始化行为的平台差异。
在较深的继承层次结构中，伴生对象的初始化也能得到正确处理，即使
中间的类没有声明伴生对象也是如此。

### Kotlin Gradle 插件支持 Wasmtime {id=support-for-wasmtime-in-the-kotlin-gradle-plugin}
<secondary-label ref="wasm"/>

Kotlin 2.4.20 在 Kotlin Gradle 插件中引入了将 [Wasmtime](https://docs.wasmtime.dev/) 用作 `wasmWasi` 目标
运行时的支持。

此前，`wasmWasi` 目标仅支持 Node.js 运行时，需要使用 JavaScript 引导程序来运行 WASI
应用。有了 Wasmtime 支持，现在可以在独立的 WebAssembly 运行时上运行 Kotlin/Wasm 应用。

要使用 Wasmtime 作为 `wasmWasi` 目标的运行时，请在 Gradle 构建文件中添加 `wasmtime()`：

```kotlin
kotlin {
    wasmWasi {
        wasmtime()
    }
}
```

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-86633) 上提供反馈。

### 新增编译模式 {id=new-compilation-modes}
<secondary-label ref="wasm"/>

Kotlin 2.4.20 支持选择 Kotlin/Wasm 编译模式，包括新增的多模块模式。此前，
编译器使用单体编译模式，将项目及其依赖项一起编译，生成
单个二进制文件。这让编译器能够执行死代码消除，将输出体积降至最小。

现在可以选择以下编译模式：

| 编译模式 | 编译方式 | 输出 | 优化行为 |
|----------------------------|----------------------------------------------------------------------------------|------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| `monolith`（默认） | 将项目及其依赖项一起编译。 | 单个二进制文件 | 移除不可达声明，对包括依赖项在内的整个程序进行优化。 |
| `multimodule-open-world` | 单独编译各模块，仅重新编译发生变化的模块。 | 每个模块生成一个独立的二进制文件 | 不执行跨模块优化，因此二进制文件较大。 |
| `multimodule-closed-world` | 一次调用处理所有模块，仅重新编译发生变化的模块。 | 多个相互依赖的二进制文件 | 移除不可达声明，但分别优化各个 Wasm 二进制文件。 |

要选择编译模式，请在 `gradle.properties` 文件中添加 `kotlin.wasm.compilationMode` 属性：

```properties
kotlin.wasm.compilationMode=multimodule-open-world
```

还可以将 Kotlin/Wasm 配置为在开发构建时使用封闭世界多模块编译，在生产构建时使用单体
编译。这样既能缩短开发期间的重新编译时间，又能将生产构建的输出体积
降至最小。

要使用这一配置，请在 `gradle.properties` 文件中添加以下属性：

```properties
kotlin.wasm.compilationMode=multimodule-closed-world-only-in-dev
```

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-86919) 上提供反馈。

### 减小 lambda 表达式和函数式接口的二进制体积 {id=reduced-binary-size-for-lambdas-and-functional-interfaces}
<secondary-label ref="wasm"/>

Kotlin 2.4.20 更改了 Kotlin/Wasm 编译 lambda 表达式和函数式接口的方式。
编译器现在会生成函数并使用共享基类，无须再分别生成匿名类。

使用 [KotlinConf 应用](https://github.com/JetBrains/kotlinconf-app)进行的测试显示，此变更可使 Wasm
二进制文件的体积缩小约 5% 至 10%。

由于引入了更多动态调用，此变更可能影响运行时性能。
如遇问题，请通过[问题跟踪器](https://youtrack.jetbrains.com/issue/KT-83159)报告。

## Kotlin/JS {id=kotlin-js}

Kotlin 2.4.20 改进了数据类的导出支持，引入了新的实验性浏览器测试 DSL，并新增了
将挂起 lambda 表达式导出为 JavaScript 异步函数的功能。

### 统一导出数据类时合成函数的导出规则 {id=consistent-exportability-of-synthetic-functions-on-exported-data-classes}
<secondary-label ref="js"/>

Kotlin 2.4.20 修复了 `@JsExport.Ignore` 注解无法正确应用于数据类
属性的问题。

以前，即使使用 `@JsExport` 注解标记数据类，编译器仍可能因为
自动生成的 `copy()` 和 `componentN()` 函数而对数据类的可导出性发出警告。即使
已使用 `@JsExport.Ignore` 显式标记要忽略构造函数和属性，也会出现这种情况。

例如，考虑一个导出到 JavaScript 的 `Session` 数据类，它还引用了不应导出的内部类型
`DatabaseConnection`：

```kotlin
// Kotlin
// An internal type that isn't exported to JavaScript
class DatabaseConnection

@JsExport
data class Session @JsExport.Ignore constructor(
    val userId: String,
    @JsExport.Ignore val connection: DatabaseConnection,
)
```

问题修复后，编译器会考虑 `@JsExport.Ignore` 注解，因此 `Session` 的合成函数 `copy()`
和 `componentN()` 不再触发与未导出类型 `DatabaseConnection` 有关的警告。这与
[`@ConsistentCopyVisibility` 和 `@ExposedCopyVisibility` 注解](whatsnew2020.md#data-class-copy-function-to-have-the-same-visibility-as-constructor)引入的可见性规则一致。

### 新增浏览器测试 DSL {id=a-new-dsl-for-browser-testing}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="js"/>

Kotlin 2.4.20 引入了新的实验性 DSL，用于在浏览器环境中运行 Kotlin/JS 测试。

目前，Kotlin Gradle 插件使用 [Karma](https://github.com/karma-runner/karma) 启动浏览器，在
不同的浏览器中运行 JavaScript 测试。Karma 项目已弃用两年，因此我们正在
探索支持浏览器测试的替代方案。

新 DSL 旨在取代 Karma，负责管理底层的不同工具，包括：

* [Playwright](https://playwright.dev/) 作为浏览器驱动程序和发行版管理器，支持 Chromium、Firefox
  和 WebKit（Safari）浏览器引擎。
* [Mocha](https://mochajs.org/) 作为测试运行器。
* [webpack](https://webpack.js.org/) 作为打包工具（计划改用 [Vite](https://vite.dev/)，见[后续版本计划](https://youtrack.jetbrains.com/issue/KT-48308/)）。

要试用新的浏览器测试 DSL，请在 Kotlin/JS 目标的 `browser {}` 中添加选择加入的 `test {}` 块：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalJsTestDsl
import kotlin.time.Duration.Companion.seconds

kotlin {
    js {
        browser {
            // Add and configure the new test {} block
            @OptIn(ExperimentalJsTestDsl::class)
            test {
                // Configure default timeout for all runners
                timeout = 2.seconds
                // Configure headless mode using Gradle providers
                headless = providers
                    .environmentVariable("IS_IN_CI")
                    .map { it.toBoolean() }
                    .orElse(false)
                // Enable and configure Chromium test runner
                chromium {
                    // Override the common timeout option
                    timeout = 5.seconds
                    // Add extra launch arguments
                    launchArgs.add("--no-sandbox")
                }
                // Enable Firefox test runner
                firefox()
                // Enable WebKit test runner
                webkit()
                // Enable and configure an additional WebKit test runner
                webkit("noheadless") {
                    // Set up custom options
                    headless = false
                }
            }
        }
    }
}
```

新的浏览器测试 DSL 正在积极开发中，欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-66897) 上提供反馈。

更多信息见[在 Kotlin/JS 中运行测试](js-running-tests.md)。

### 支持将挂起 lambda 表达式导出为异步函数 {id=support-for-exporting-suspending-lambdas-as-async-functions}
<primary-label ref="experimental-general"/>
<secondary-label ref="js"/>

在 Kotlin 2.4.20 中，可以将挂起 [lambda 表达式](lambdas.md#lambda-expressions-and-anonymous-functions)
导出为 JavaScript 的 `async` 函数。

以前，无法从 Kotlin/JS 库导出包含挂起 lambda 表达式的声明。现在，Kotlin
编译器会自动处理 Kotlin 的 `suspend` 函数与 JavaScript 原生 [`async`/`await`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function)
模型之间的桥接，这对混合使用 Kotlin 和 TypeScript 的代码库很有帮助。

要启用此功能，请在 `build.gradle.kts` 文件中添加以下编译器选项：

```kotlin
kotlin {
    js {
        compilations.all {
            compileTaskProvider.configure {
                compilerOptions {
                    freeCompilerArgs.add("-Xsuspend-lambda-exporting")
                }
            }
        }
    }
}
```

然后，用 `@JsExport` 标记相关声明：

```kotlin
// Kotlin
@JsExport
class TaskRunner {
    suspend fun runTask(task: suspend () -> String): String {
        return task()
    }
}
```

在 TypeScript 端，挂起 lambda 表达式表现为普通的 `async` 函数：

```typescript
// TypeScript
import { TaskRunner } from "..."

const runner = new TaskRunner();
const result = await runner.runTask(async () => "done");
console.log(result); // "done"
```

有关 `@JsExport` 注解的更多信息，请参阅[文档](js-to-kotlin-interop.md#jsexport-annotation)。

## Gradle

Kotlin 2.4.20 与 Gradle 7.6.3 至 9.7.0 完全兼容。你也可以使用更高版本的 Gradle，直至最新
版本。不过，这样做可能会触发弃用警告，且某些新的 Gradle 功能可能无法正常工作。

Kotlin 2.4.20 还改进了与 Problems API 的集成。

### 改进 Problems API 的报告方式 {id=improved-reporting-in-problems-api}
<secondary-label ref="gradle"/>

Kotlin 2.2.0 首次[在 Kotlin Gradle 插件（KGP）中集成了 Gradle 的 Problems API](whatsnew22.md#integration-of-problems-api-within-kgp-diagnostics)。
Kotlin 2.4.0 新增了[将 Kotlin/JVM 的编译器消息写入 Problems API](whatsnew24.md#compiler-messages-written-to-problems-api-for-kotlin-jvm) 的支持。

从 Kotlin 2.4.20 开始，编译器传递给 [Problems API](https://docs.gradle.org/current/kotlin-dsl/gradle/org.gradle.api.problems/index.html) 的信息包含编译器诊断 ID。
编译器还会按这些 ID 对诊断进行分组，方便查找编译问题的来源。

从 Gradle 8.6 开始，KGP 默认启用此集成。由于 API 仍在演进，建议使用最新版本的
Gradle 以获得最新改进。

## 构建工具 API {id=build-tools-api}

Kotlin 2.4.20 为构建工具 API 添加了对 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据的实验性支持。

### 支持 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据 {id=support-for-kotlin-js-kotlin-wasm-and-kotlin-metadata}
<primary-label ref="experimental-general"/>
<secondary-label ref="bta"/>

从 [Kotlin 2.2.0](whatsnew22.md#new-experimental-build-tools-api) 开始，构建工具 API（BTA）可用于
Kotlin/JVM。Kotlin 2.4.20 新增了对 Kotlin/JS、
Kotlin/Wasm 和 Kotlin 元数据这些目标的支持，让 BTA 离稳定阶段更近一步。

这让 Kotlin Gradle 插件与编译器的交互更加一致。在某些情况下，编译速度也会
更快，稳定性更高。

BTA 是一套通用 API，在构建系统与 Kotlin 编译器生态系统之间提供抽象层。
它有助于现有构建工具支持 Kotlin 特性并保持与 Kotlin 编译器的兼容性。

在 Kotlin 2.4.20 中，新目标可以选择加入 BTA。要试用此功能，请将相应属性添加到
`gradle.properties` 文件中：

```properties
kotlin.wasm.runViaBuildToolsApi=true
kotlin.js.runViaBuildToolsApi=true
kotlin.metadata.runViaBuildToolsApi=true
```

我们计划从 Kotlin 2.5.0 开始为 Kotlin/JS、Kotlin/Wasm 和 Kotlin 元数据默认启用 BTA。

如果对 BTA 提案感兴趣或希望提供反馈，请参阅这份 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/build-tools-api/proposals/extensions/build-tools-api.md)。

## Kotlin 编译器 {id=kotlin-compiler}

Kotlin 2.4.20 介绍了 Kotlin 运行命令改为 `kotlinr` 的变化，并引入了实验性的
Kotlin 编译器原生镜像。

### Kotlin 运行命令从 `kotlin` 改为 `kotlinr` {id=changed-the-kotlin-runner-command-from-kotlin-to-kotlinr}
<secondary-label ref="compiler"/>

Kotlin 运行命令由 `kotlin` 改为 `kotlinr`，以避免与 `kotlin` 命令发生命名冲突。后者属于
[Kotlin 工具链](https://kotlin-toolchain.org/latest/)。使用 `kotlin` 命令时，Kotlin 运行器也会发出警告，
并建议改用 `kotlinr`。

### 原生镜像 {id=native-image}
<primary-label ref="experimental-general"/>
<secondary-label ref="compiler"/>

Kotlin 2.4.20 首次发布了 Kotlin 编译器原生镜像的[实验性](components-stability.md#stability-levels-explained)版本。
原生镜像可以直接替代标准的 `kotlinc` 命令行工具，
同时提供更快的启动速度和更高的性能。

要试用原生镜像，请从 [GitHub Releases](https://github.com/JetBrains/kotlin/releases/tag/v2.4.20) 下载构建产物。

原生镜像还内置以下编译器插件，可以通过命令行选项 `-Xplugin` 或 `-Xcompiler-plugin` 使用：

* [序列化](serialization.md)
* [Compose 编译器](compose-compiler-options.md)
* [All-open](all-open-plugin.md)
* [`no-arg`](no-arg-plugin.md)
* [带接收者的 SAM](sam-with-receiver-plugin.md)
* [Assignment](https://plugins.gradle.org/plugin/org.jetbrains.kotlin.plugin.assignment)
* [Lombok](lombok.md)
* [Power-assert](power-assert.md)

有关 Kotlin 编译器原生镜像的更多信息，请参阅其 [README](https://github.com/JetBrains/kotlin/blob/master/prepare/compiler-native-image/README.md)。

## 破坏性变更和弃用项 {id=breaking-changes-and-deprecations}

本节介绍重要的破坏性变更和弃用项。完整说明见[兼容性指南](compatibility-guide-24.md)。

* 由于 Apple 正在停止支持 32 位 watchOS 目标，[Kotlin/Native](native-target-support.md) 的 `watchosArm32`
  目标现已弃用。为确保与 Xcode 27 兼容，计划在 Kotlin 2.5.0 中移除该目标。
* 从 Kotlin 2.4.20 开始，Kotlin/Native 编译器禁止在 `public` 内联函数中或
  从其他文件调用的 `internal` 内联函数中使用 AtomicFU 原子操作。
* Kotlin 2.4.20 将 webpack 的 npm 依赖项版本更新到 5.108.1。这可能在两方面影响你的项目：
  * webpack 已将内置的代码压缩工具依赖项从 `terser-webpack-plugin` 改为适用范围更广的 [`minimizer-webpack-plugin`](https://www.npmjs.com/package/minimizer-webpack-plugin)。
    Terser 仍是默认的 JavaScript 代码压缩工具，但如果项目直接配置或依赖 `terser-webpack-plugin`，
    可能需要更新相关配置。
  * webpack 判断 JavaScript 文件的模块类型时不再忽略 `import.meta`。如果文件中出现 `import.meta`，
    webpack 会将其视为 ES 模块，可能导致同时使用 CommonJS 结构的文件出错。对于 Kotlin/JS，
    可以[通过 Gradle DSL 的 `useEsModules()` 将目标配置为使用 ES 模块](js-modules.md#choose-the-target-module-system)。
    Kotlin/Wasm 在大多数情况下无须额外配置。如果使用 Kotlin/Wasm 时遇到 `import.meta` 错误，
    请检查项目源码、直接依赖项或传递依赖项是否使用了 `import.meta`。根据需要
    更新自己的代码。如果问题源于依赖项，请将其更新到可用的兼容版本，
    或向库维护者报告问题。
* 从 Kotlin 2.4.20 开始，Kotlin/Wasm 弃用生成的 JavaScript `wasmExports` API。编译器禁止
  访问除 `wasmExports.memory` 之外的所有导出项。后者仍可暂时使用，但会发出警告。请改用
  `kotlin.wasm.unsafe.wasmMemory` 属性访问模块的 `WebAssembly.Memory` 对象。

## 文档更新 {id=documentation-updates}

自上次发布以来，我们为 Kotlin 生态系统文档新增了页面和教程，并改版了现有内容：

* [配置 iOS 交付流水线](https://kotlinlang.org/docs/multiplatform/ios-ci-cd-teamcity.html)介绍了如何使用 TeamCity
  为 Kotlin 多平台 iOS 应用设置持续交付。
* Compose 多平台更新：
  * [弹出窗口](https://kotlinlang.org/docs/multiplatform/compose-popups.html)介绍了如何在 Compose 多平台中创建和配置
    弹出窗口。
  * [窗口与对话框 API v2](https://kotlinlang.org/docs/multiplatform/compose-desktop-top-level-windows-management.html#window-and-dialog-api-v2)
    介绍了 Compose 多平台中用于管理桌面窗口和对话框的新 API。
  * [系统托盘与通知](https://kotlinlang.org/docs/multiplatform/compose-desktop-tray.html)介绍了如何在面向桌面的 Compose 多平台中将应用图标
    添加到系统托盘并发送系统通知。
  * [菜单栏](https://kotlinlang.org/docs/multiplatform/compose-desktop-menu-bar.html)介绍了如何为面向桌面的 Compose 多平台中的
    特定窗口创建菜单栏。
  * [拖放](https://kotlinlang.org/docs/multiplatform/compose-drag-drop.html#platform-specific-data-handling)
    介绍了如何在 Compose 多平台中实现拖放时处理平台专属数据。
  * [使用 UIKit 实现 Liquid Glass 的替代方案](https://kotlinlang.org/docs/multiplatform/ios-liquid-glass.html#alternative-skip-swiftui-and-drive-uikit-from-kotlin)
    介绍了如何用 UIKit 导航取代 SwiftUI 来实现 Liquid Glass。
  * [面向 AI 智能体的 MCP 服务器](https://kotlinlang.org/docs/multiplatform/compose-hot-reload.html#mcp-server-for-ai-agents)
    介绍了如何使用 Compose 热重载中的 MCP 服务器将 AI 智能体接入开发工作流。
* [使用 Spring 缓存](https://spring.io/guides/gs/caching)通过新的 Kotlin 示例介绍了如何为 Spring 应用
  添加缓存。
* [Exposed IntelliJ IDEA 插件](https://www.jetbrains.com/help/idea/exposed.html)介绍了如何在
  IntelliJ IDEA 中使用代码补全、感知数据库的代码检查和实时模板来开发 Exposed 项目。
* [Kotlin 序列化](serialization.md)介绍了如何序列化 Kotlin 数据、自定义 JSON 结构和类型
  表示，以及处理更复杂的序列化场景。
* [流](coroutines-flow.md)和[流运算符](coroutines-flow-operators.md)介绍了如何创建和收集冷流
  与热流、处理异常，以及使用多种流运算符。
* [调试协程](coroutines-debugging.md)介绍了如何使用调试模式、堆栈跟踪
  恢复和调试代理在 JVM 上调试协程。
* Lincheck 文档介绍了[模型检查](lincheck-testing-strategies.md#model-checking)在 Lincheck 中的工作原理、如何使用[操作执行选项](lincheck-operation-execution-options.md)，
  以及如何[验证](lincheck-results-validation.md)测试结果。
* [kapt 编译器插件](kapt.md)介绍了如何在 Gradle、Maven 和命令行
  编译器中配置 kapt 编译器插件。
* [Kotlin 项目中的代码质量工具](jvm-code-analysis.md)介绍了用于分析 JVM 字节码和 Kotlin 代码的工具。
* [在 Maven 中使用 Power-assert 插件](jvm-test-maven.md#get-detailed-failure-messages)介绍了如何使用 Power-assert
  插件获取更详细的测试失败消息。
* [KSP 多轮处理](ksp-multi-round.md)介绍了 KSP 如何跨多个处理轮次工作，
  涉及生成的文件、延迟处理的符号和验证。
* 不可指称类型介绍了 Kotlin 中的[平台类型](java-interop.md#null-safety-and-platform-types)、[捕获类型](generics.md#captured-types)
  和[交集类型](typecasts.md#intersection-types)。
* [类型别名](type-aliases.md)介绍了类型别名的作用域和可见性。
* [this 表达式](this-expressions.md)介绍了隐式 `this` 的解析方式，以及何时应显式使用 `this`
  引用接收者。
* [字符串](strings.md)介绍了字符串模板、常见字符串操作、构建字符串和类型转换。
* [包与导入](packages.md)介绍了如何使用包和导入组织 Kotlin 代码。
