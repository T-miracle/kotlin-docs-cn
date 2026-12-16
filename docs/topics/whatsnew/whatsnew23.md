[//]: # (title: Kotlin 2.3.0 新特性)

<web-summary>阅读 Kotlin 2.3.0 版本说明，了解新的语言特性、Kotlin 多平台、JVM、Native、JS 和 Wasm 更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2025 年 12 月 16 日](releases.md#release-history)_

<tldr>
    <p>有关错误修复版本 2.3.10 的详情，请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.10">更新日志</a>。</p>
</tldr>

Kotlin 2.3.0 已发布！本次发布的主要亮点如下：

* **语言**：[更多特性进入稳定阶段或默认启用，新增未使用返回值检查器和显式幕后字段，改进上下文敏感解析](#language)。
* **Kotlin/JVM**：[支持 Java 25](#kotlin-jvm-support-for-java-25)。
* **Kotlin/Native**：[通过 Swift 导出改善互操作性，缩短发布任务的构建时间，C 和 Objective-C 库导入进入 Beta 阶段](#kotlin-native)。
* **Kotlin/Wasm**：[默认启用完全限定名和新的异常处理提案，为 Latin-1 字符引入紧凑存储](#kotlin-wasm)。
* **Kotlin/JS**：[实验性支持导出挂起函数，改进 `LongArray` 的表示，统一伴生对象的访问方式等](#kotlin-js)。
* **Gradle**：[兼容 Gradle 9.0，新增用于注册生成的源文件的 API](#gradle)。
* **Compose 编译器**：[支持经过代码缩减的 Android 应用的堆栈跟踪](#compose-compiler-stack-traces-for-minified-android-applications)。
* **标准库**：[时间跟踪功能进入稳定阶段，改进 UUID 的生成和解析](#standard-library)。

你也可以观看以下视频，了解本次更新的概况：

<video src="https://www.youtube.com/v/_6PSSkqwbp8" title="动手实践 Kotlin 2.3"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

最新版 IntelliJ IDEA 和 Android Studio 已内置支持 2.3.0 的 Kotlin 插件。
你无须更新 IDE 中的 Kotlin 插件，
你只需在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)改为 2.3.0。

详情请参阅[更新到新版本](releases.md#update-to-a-new-kotlin-version)。

## 语言 {id=language}

Kotlin 2.3.0 重点推进了语言特性的稳定化工作，引入了检测未使用返回值的新机制，
并改进了上下文敏感解析。

### 稳定特性 {id=stable-features}

之前的 Kotlin 版本引入了多项处于实验阶段和 Beta 阶段的新语言特性。
以下特性在 Kotlin 2.3.0 中已进入[稳定阶段](components-stability.md#stability-levels-explained)：

* [支持嵌套类型别名](whatsnew22.md#support-for-nested-type-aliases)
* [基于数据流的 `when` 表达式穷尽性检查](whatsnew2220.md#data-flow-based-exhaustiveness-checks-for-when-expressions)

### 默认启用的特性 {id=features-enabled-by-default}

在 Kotlin 2.3.0 中，[在显式声明返回类型的表达式体中使用 `return` 语句](whatsnew2220.md#support-for-return-statements-in-expression-bodies-with-explicit-return-types)
的功能现已默认启用。

[查看 Kotlin 语言特性和提案的完整列表](kotlin-language-features-and-proposals.md)。

### 未使用返回值检查器 {id=unused-return-value-checker}
<primary-label ref="experimental-general"/>

Kotlin 2.3.0 引入了未使用返回值检查器，帮助你避免忽略结果。
如果表达式返回了 `Unit` 或 `Nothing` 以外的值，而该值既未传给函数、
也未用于条件检查或其他用途，检查器就会发出警告。

如果函数调用产生了有意义的结果，但结果被悄然丢弃，就可能导致意外行为或难以追踪的问题。
该检查器可以帮助你发现这些错误。

> 检查器会忽略 `++` 和 `--` 等自增、自减操作的返回值。
>
{style="note"}

请看以下示例：

```kotlin
fun formatGreeting(name: String): String {
    if (name.isBlank()) return "Hello, anonymous user!"
    if (!name.contains(' ')) {
        // The checker reports a warning that this result is ignored
        "Hello, " + name.replaceFirstChar(Char::titlecase) + "!"
    }
    val (first, last) = name.split(' ')
    return "Hello, $first! Or should I call you Dr. $last?"
}
```

在此示例中，创建的字符串从未被使用，因此检查器会报告结果被忽略。

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xreturn-value-checker=check")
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
                    <arg>-Xreturn-value-checker=check</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

使用此选项时，检查器只报告已标记的表达式中被忽略的结果，例如
Kotlin 标准库中的大多数函数的调用结果。

要标记自己的函数，请使用 `@MustUseReturnValues` 注解标记一个作用域，
让检查器报告该作用域中被忽略的返回值。

例如，可以标记整个文件：

```kotlin
// Marks all functions and classes in this file so the checker reports unused return values
@file:MustUseReturnValues

package my.project

fun someFunction(): String
```

也可以标记特定的类：

```kotlin
// Marks all functions in this class so the checker reports unused return values
@MustUseReturnValues
class Greeter {
    fun greet(name: String): String = "Hello, $name"
}

fun someFunction(): Int = ...
```
{validate="false"}

还可以在构建文件中添加以下编译器选项，标记整个项目：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xreturn-value-checker=full")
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
                    <arg>-Xreturn-value-checker=full</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

使用此设置后，Kotlin 会自动将参与编译的文件视为已标注 `@MustUseReturnValues`，
检查器会报告项目中所有函数被忽略的返回值。

可以使用 `@IgnorableReturnValue` 注解标记特定函数，以抑制相应的警告。
对于经常忽略返回值且符合预期的函数（如 `MutableList.add`），可以添加此注解：

```kotlin
@IgnorableReturnValue
fun <T> MutableList<T>.addAndIgnoreResult(element: T): Boolean {
    return add(element)
}
```

你也可以在不将函数本身标记为可忽略的情况下抑制某次警告。
为此，请使用下划线（`_`）将结果赋给一个特殊的匿名变量：

```kotlin
// Non-ignorable function
fun computeValue(): Int = 42

fun main() {
    // Reports a warning: result is ignored
    computeValue()

    // Suppresses the warning only at this call site with a special unused variable
    val _ = computeValue()
}
```

更多信息见该特性的 [KEEP 提案]( https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0412-unused-return-value-checker.md)。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-12719) 上提供反馈。

### 显式幕后字段 {id=explicit-backing-fields}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.3.0 在现有隐式幕后字段的基础上引入了显式幕后字段。使用这一新语法，
你可以显式声明用于存储属性值的底层字段。

你可以观看以下视频了解该特性：

<video src="https://www.youtube.com/v/PU-VdH8HhVA" title="Kotlin 2.3 中的实验性显式幕后字段"/>

当属性的内部类型与对外公开的 API 类型不同时，常见做法是使用幕后属性。新的显式语法简化了
这一模式。例如，你可以在内部使用 `ArrayList`，对外则将其公开为只读的 `List` 或可变的 `MutableList`。
此前，为此还需要额外声明一个私有属性。

使用显式幕后字段后，可以直接在属性的作用域内定义 `field` 的实现类型。
这样既无须单独声明私有属性，还能让编译器在同一私有作用域内
自动将属性智能转换为幕后字段的类型。

之前：

```kotlin
private val _city = MutableStateFlow<String>("")
val city: StateFlow<String> get() = _city

fun updateCity(newCity: String) {
    _city.value = newCity
}
```

现在：

```kotlin
val city: StateFlow<String>
    field = MutableStateFlow("")

fun updateCity(newCity: String) {
    // Smart casting works automatically
    city.value = newCity
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xexplicit-backing-fields")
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
                    <arg>-Xexplicit-backing-fields</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

更多信息见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/explicit-backing-fields/proposals/explicit-backing-fields.md)。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-14663) 上提供反馈。

### 上下文敏感解析的变化 {id=changes-to-context-sensitive-resolution}
<primary-label ref="experimental-general"/>

上下文敏感解析仍处于[实验阶段](components-stability.md#stability-levels-explained)，
我们正在根据用户反馈持续改进这一特性：

* 搜索使用的上下文作用域现在包括当前类型的密封超类型和外层超类型。
  不考虑其他超类型的作用域。设计动机和示例见 YouTrack 问题 [KT-77823](https://youtrack.jetbrains.com/issue/KT-77823)。
* 涉及类型运算符和相等性判断时，如果使用上下文敏感解析
  导致歧义，编译器现在会发出警告。例如，导入存在命名冲突的类声明时就可能出现这种情况。
  设计动机和示例见 YouTrack 问题 [KT-77821](https://youtrack.jetbrains.com/issue/KT-77821)。

当前提案全文见 [KEEP](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0379-context-sensitive-resolution.md)。

## Kotlin/JVM 支持 Java 25 {id=kotlin-jvm-support-for-java-25}

从 Kotlin 2.3.0 开始，编译器可以生成包含 Java 25 字节码的类。

## Kotlin/Native {id=kotlin-native}

Kotlin 2.3.0 改进了 Swift 导出支持以及 C 和 Objective-C 库的导入，
并缩短了发布任务的构建时间。

### 通过 Swift 导出改善互操作性 {id=improved-interop-through-swift-export}
<primary-label ref="experimental-general"/>

Kotlin 2.3.0 通过 Swift 导出进一步改善了 Kotlin 与 Swift 的互操作性，新增对原生枚举
类和可变参数的支持。

此前，Kotlin 枚举会导出为普通的 Swift 类。现在，枚举可以直接映射，
你可以使用常规的原生 Swift 枚举。例如：

```kotlin
// Kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF)
}

val color = Color.RED
```

```Swift
// Swift
public enum Color: Swift.CaseIterable, Swift.LosslessStringConvertible, Swift.RawRepresentable {
    case RED, GREEN, BLUE

    var rgb: Int { get }
}
```

此外，Kotlin 函数的 [`vararg`](functions.md#可变参数数量varargs) 形参现在会直接映射为
Swift 函数的可变参数。

这类函数允许传入数量不定的实参。如果事先不知道实参的数量，
或想在不指定类型的情况下创建或传递集合，这就很有用。例如：

```kotlin
// Kotlin
fun log(vararg messages: String)
```

```Swift
// Swift
public func log(messages: Swift.String...)
```

> 可变参数暂不支持泛型类型。
>
{style="note"}

### C 和 Objective-C 库导入进入 Beta 阶段 {id=c-and-objective-c-library-import-is-in-beta}
<primary-label ref="beta"/>

将 [C](native-c-interop.md) 和 [Objective-C](native-objc-interop.md) 库导入 Kotlin/Native
项目的功能已进入 [Beta 阶段](components-stability.md#stability-levels-explained)。

目前仍无法保证不同版本的 Kotlin、依赖项和 Xcode 完全兼容，但出现二进制兼容性问题时，
编译器现在会提供更清晰的诊断信息。

导入功能尚未稳定。在项目中使用 C 和 Objective-C 库时，
涉及 C 和 Objective-C 互操作的某些功能仍需通过 `@ExperimentalForeignApi` 注解选择加入，包括：

* 使用原生库或操作内存时需要的 `kotlinx.cinterop.*` 包中的部分 API。
* [平台库](native-platform-libs.md)以外的原生库中的所有声明。

为保持兼容性，避免你必须修改源代码，注解名称没有随稳定性阶段的变化
而更改。

更多信息见 [C 和 Objective-C 库导入的稳定性](native-lib-import-stability.md)。

### Objective-C 头文件的块类型默认使用显式形参名 {id=default-explicit-names-in-block-types-for-objective-c-headers}

[Kotlin 2.2.20 引入了](whatsnew2220.md#explicit-names-in-block-types-for-objective-c-headers) Kotlin 函数类型的显式形参名，
现在从 Kotlin/Native 项目导出的 Objective-C 头文件会默认使用这些名称。显式形参名可以改善
Xcode 的自动补全建议，并有助于避免 Clang 警告。

请看以下 Kotlin 代码：

```kotlin
// Kotlin:
fun greetUser(block: (name: String) -> Unit) = block("John")
```

Kotlin 将 Kotlin 函数类型中的形参名传递给 Objective-C 块类型，
让 Xcode 能够在建议中使用它们：

```ObjC
// Objective-C:
greetUserBlock:^(NSString *name) {
    // ...
};
```

如果遇到问题，可以禁用显式形参名。
为此，请在 `gradle.properties` 文件中添加以下[二进制选项](native-binary-options.md)：

```none
kotlin.native.binary.objcExportBlockExplicitParameterNames=false
```

如遇问题，请在 [YouTrack](https://kotl.in/issue) 上报告。

### 缩短发布任务的构建时间 {id=faster-build-time-for-release-tasks}

Kotlin/Native 在 2.3.0 中进行了多项性能改进，缩短了
`linkRelease*` 等发布任务（例如 `linkReleaseFrameworkIosArm64`）的构建时间。

基准测试表明，视项目规模而定，发布构建的速度最多可提升 40%。这些改进
在面向 iOS 的 Kotlin 多平台项目中最为明显。

更多缩短项目编译时间的技巧见[文档](native-improving-compilation-time.md)。

### Apple 目标支持的变化 {id=changes-to-apple-target-support}

Kotlin 2.3.0 提高了 Apple 目标支持的最低系统版本：

* iOS 和 tvOS 从 12.0 提高到 14.0。
* watchOS 从 5.0 提高到 7.0。

公开数据显示，旧版本的使用量已经很少。此变更简化了 Apple 目标的整体维护工作，
也让 Kotlin/Native 有机会支持 [Mac Catalyst](https://developer.apple.com/documentation/uikit/mac-catalyst)。

如果项目必须保留对旧版本的支持，请在构建文件中添加以下内容：

```kotlin
kotlin {
    targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget>().configureEach {
        binaries.configureEach {
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.ios=12.0"
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.tvos=12.0"
        }
    }
}
```

请注意，这种配置不保证能够成功编译，可能导致应用在构建或运行时出错。

本次发布还进一步推进了[基于 Intel 芯片的 Apple 目标的弃用过程](whatsnew2220.md#deprecation-of-x86-64-apple-targets)。

从 Kotlin 2.3.0 开始，`macosX64`、`iosX64`、`tvosX64` 和 `watchosX64` 目标的支持级别降至第 3 级。
这意味着我们不保证在 CI 中测试这些目标，也不一定保证不同编译器版本间的源码和二进制兼容性。我们计划在 Kotlin 2.4.0 中最终移除对 `x86_64` Apple 目标的支持。

更多信息见 [Kotlin/Native 目标支持](native-target-support.md)。

## Kotlin/Wasm {id=kotlin-wasm}

Kotlin 2.3.0 为 Kotlin/Wasm 目标默认启用完全限定名，为 `wasmWasi` 目标默认启用新的异常处理提案，
并为 Latin-1 字符引入紧凑存储。

### 默认启用完全限定名 {id=fully-qualified-names-enabled-by-default}

此前，Kotlin/Wasm 目标在运行时默认不启用完全限定名（FQN）。
要使用完全限定名，必须手动启用对 `KClass.qualifiedName` 属性的支持。

原来只能访问类名（不含包名），这给从 JVM 移植到 Wasm 目标的代码
以及运行时需要完全限定名的库带来了问题。

在 Kotlin 2.3.0 中，Kotlin/Wasm 目标默认启用 `KClass.qualifiedName` 属性。
这意味着无须额外配置即可在运行时使用完全限定名。

默认启用完全限定名提升了代码的可移植性，同时，运行时错误中显示的完全限定名
也能提供更多信息。

此变更不会增大编译后的 Wasm 二进制文件，因为编译器
会采用紧凑格式存储 Latin-1 字符串字面量，减少元数据的占用空间。

### Latin-1 字符的紧凑存储 {id=compact-storage-for-latin-1-characters}

以前，Kotlin/Wasm 原样存储字符串字面量数据，即每个字符都采用 UTF-16 编码。
对于只包含或主要包含 Latin-1 字符的文本，这种方式并不理想。

从 Kotlin 2.3.0 开始，Kotlin/Wasm 编译器以 UTF-8 格式存储仅包含 Latin-1 字符的字符串字面量。

JetBrains 在 [KotlinConf 应用](https://github.com/JetBrains/kotlinconf-app)上进行的实验表明，这项优化可以显著减少元数据的占用空间。
具体效果如下：

* 与未启用这项优化的构建相比，Wasm 二进制文件体积最多可缩小 13%。
* 即使启用完全限定名，与未存储完全限定名的旧版本相比，Wasm 二进制文件体积仍可
  缩小多达 8%。

对于注重下载和启动时间的 Web 环境，紧凑存储非常重要。此外，
此优化还消除了此前阻碍[存储类的完全限定名并默认启用 `KClass.qualifiedName`](#fully-qualified-names-enabled-by-default) 的体积限制。

此变更默认启用，无须额外操作。

### 为 `wasmWasi` 默认启用新的异常处理提案 {id=new-exception-handling-proposal-enabled-by-default-for-wasmwasi}

此前，Kotlin/Wasm 对所有目标都使用[旧版异常处理提案](https://github.com/WebAssembly/exception-handling/blob/master/proposals/exception-handling/legacy/Exceptions.md)，
包括 [`wasmWasi`](wasm-overview.md#kotlin-wasm-and-wasi)。然而，大多数独立的 WebAssembly
虚拟机（VM）都在逐渐采用[新版异常处理提案](https://github.com/WebAssembly/exception-handling/blob/main/proposals/exception-handling/Exceptions.md)。

从 Kotlin 2.3.0 开始，新的 WebAssembly 异常处理提案在
`wasmWasi` 目标上默认启用，以更好地兼容现代 WebAssembly 运行时。

对 `wasmWasi` 目标而言，提前引入此变更是安全的，因为面向该目标的应用通常运行在较为
单一的环境中（往往只在某个特定虚拟机上运行），且运行环境通常由用户控制，
因此出现兼容性问题的风险较低。

[`wasmJs` 目标](wasm-overview.md#compose-multiplatform)仍默认关闭新的异常处理提案。
可以使用编译器选项 `-Xwasm-use-new-exception-proposal` 手动启用。

## Kotlin/JS {id=kotlin-js}

Kotlin 2.3.0 实验性支持向 JavaScript 导出挂起函数，并支持使用 `BigInt64Array` 类型
表示 Kotlin 的 `LongArray` 类型。

本次发布统一了接口中伴生对象的访问方式。现在，你还可以在带有伴生对象的接口中使用 `@JsStatic` 注解，
在单个函数和类上使用 `@JsQualifier` 注解，
并通过新注解 `@JsExport.Default` 实现默认导出。

### 通过 `JsExport` 导出挂起函数 {id=new-export-of-suspend-function-with-jsexport}
<primary-label ref="experimental-opt-in"/>

以前，`@JsExport` 注解不允许将挂起函数（或包含此类函数的类和接口）
导出到 JavaScript。你必须手动包装每个挂起函数，既繁琐又容易出错。

从 Kotlin 2.3.0 开始，可以直接使用 `@JsExport` 注解将挂起函数导出到 JavaScript。

启用挂起函数导出可以减少样板代码，改善 Kotlin/JS 与
JavaScript/TypeScript（JS/TS）的互操作性。现在你可以在 JS/TS 中直接调用 Kotlin 的异步函数，无须额外代码。

要启用此功能，请在 `build.gradle.kts` 文件中添加以下编译器选项：

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xenable-suspend-function-exporting")
    }
}
```

启用后，标有 `@JsExport` 注解的类和函数可以包含挂起函数，
无须额外包装。

你可以像调用普通 JavaScript 异步函数一样调用它们，也可以将其重写为异步函数：

```kotlin
@JsExport
open class Foo {
    suspend fun foo() = "Foo"
}
```

```typescript
class Bar extends Foo {
    override async foo(): Promise<string> {
        return "Bar"
    }
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。欢迎通过我们的问题跟踪器
[YouTrack](https://youtrack.jetbrains.com/issue/KT-56281/KJS-Cant-export-suspend-functions) 提供反馈。

### 使用 `BigInt64Array` 类型表示 Kotlin 的 `LongArray` 类型 {id=usage-of-the-bigint64array-type-to-represent-kotlin-s-longarray-type}
<primary-label ref="experimental-opt-in"/>

此前，Kotlin/JS 使用 JavaScript 的 `Array<bigint>` 表示 `LongArray`。这种方式虽然可行，但在与
要求使用类型化数组的 JavaScript API 互操作时并不理想。

从本次发布开始，编译为 JavaScript 时，Kotlin/JS 使用 JavaScript 内置的 `BigInt64Array` 类型表示 Kotlin 的
`LongArray` 值。

使用 `BigInt64Array` 简化了与使用类型化数组的 JavaScript API 的互操作。对于接受
或返回 `LongArray` 的 API，从 Kotlin 导出到 JavaScript 也更自然。

要启用此功能，请在 `build.gradle.kts` 文件中添加以下编译器选项：

```kotlin
kotlin {
    js {
        // ...
        compilerOptions {
            freeCompilerArgs.add("-Xes-long-as-bigint")
        }
    }
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。欢迎通过我们的问题跟踪器
[YouTrack](https://youtrack.jetbrains.com/issue/KT-79284/Use-BigInt64Array-for-LongArray) 提供反馈。

### 统一不同 JS 模块系统中伴生对象的访问方式 {id=unified-companion-object-access-across-js-module-systems}

此前，使用 `@JsExport` 注解将带有伴生对象的 Kotlin 接口导出到 JavaScript/TypeScript 时，
在 TypeScript 中使用该接口的方式会因采用 ES 模块还是其他模块系统而异。

因此，你必须根据模块系统调整 TypeScript 端使用导出结果的方式。

请看以下 Kotlin 代码：

```kotlin
@JsExport
interface Foo {
    companion object {
        fun bar() = "OK"
    }
}
```

以前，调用方式取决于模块系统：

```kotlin
// Worked for CommonJS, AMD, UMD, and no modules
Foo.bar()

// Worked for ES modules
Foo.getInstance().bar()
```

本次发布统一了 Kotlin 在所有 JavaScript 模块系统中导出伴生对象的方式。

现在，无论使用何种模块系统（ES 模块、CommonJS、AMD、UMD 或不使用模块），都可以通过相同的方式访问
接口中的伴生对象（与访问类中的伴生对象相同）：

```kotlin
// Works for all module systems
Foo.Companion.bar()
```

此项改进也修复了集合的互操作问题。以前，访问集合工厂函数的
方式因模块系统而异：

```kotlin
// Worked for CommonJS, AMD, UMD, and no modules
KtList.fromJsArray([1, 2, 3])

// Worked for ES modules
KtList.getInstance().fromJsArray([1, 2, 3])
```

现在，在所有模块系统中访问集合工厂函数的方式都类似：

```kotlin
// Works for all module systems
KtList.fromJsArray([1, 2, 3])
```

此变更减少了模块系统间的行为差异，有助于避免错误和互操作问题。

此功能默认启用。

### 在带有伴生对象的接口中支持 `@JsStatic` 注解 {id=support-for-jsstatic-annotations-in-interfaces-with-companion-objects}

以前，导出的接口即使带有伴生对象，也不允许在内部使用 `@JsStatic` 注解。

例如，以下代码会报错，因为只有类的伴生对象成员才能
使用 `@JsStatic` 注解：

```kotlin
@JsExport
interface Foo {
    companion object {
        @JsStatic // Error
        fun bar() = "OK"
    }
}
```

在这种情况下，必须移除 `@JsStatic` 注解，并在 JavaScript（JS）中通过以下方式访问伴生对象：

```kotlin
// For all module systems
Foo.Companion.bar()
```

现在，带有伴生对象的接口也支持 `@JsStatic` 注解。
你可以在这些伴生对象中使用该注解，像使用类一样直接从 JS 调用函数：

```kotlin
// For all module systems
Foo.bar()
```

此变更简化了在 JS 中使用 API 的方式，允许在接口中使用静态工厂方法，并消除了
类与接口之间的不一致。

此功能默认启用。

### 允许在单个函数和类上使用 `@JsQualifier` 注解 {id=jsqualifier-annotation-allowed-in-individual-functions-and-classes}

以前，只能在文件级别应用 `@JsQualifier` 注解，因此所有外部 JavaScript（JS）
声明都必须放在单独的文件中。

从 Kotlin 2.3.0 开始，你可以直接将 `@JsQualifier` 注解应用于单个函数和类，
就像使用 `@JsModule` 和 `@JsNonModule` 注解一样。

例如，现在可以将以下外部函数与普通 Kotlin 声明写在同一个文件中：

```kotlin
@JsQualifier("jsPackage")
private external fun jsFun()
```

此变更简化了 Kotlin/JS 互操作，使项目结构更清晰，也让 Kotlin/JS 处理外部声明的方式
与其他平台保持一致。

此功能默认启用。

### 支持 JavaScript 默认导出 {id=support-for-javascript-default-exports}

以前，Kotlin/JS 无法从 Kotlin 代码生成 JavaScript 默认导出，只能生成
具名导出，例如：

```javascript
export { SomeDeclaration };
```

如果需要默认导出，就必须设法绕过编译器的限制，例如使用 `@JsName`
注解，将 `default` 后加一个空格作为实参：

```kotlin
@JsExport
@JsName("default ")
class SomeDeclaration
```

Kotlin/JS 现在通过一个新注解直接支持默认导出：

```kotlin
@JsExport.Default
```

将此注解应用于 Kotlin 声明（类、对象、函数或属性）后，
为 ES 模块生成的 JavaScript 会自动包含一条 `export default` 语句：

```javascript
export default HelloWorker;
```

> 在 ES 模块以外的模块系统中，新的 `@JsExport.Default` 注解与普通的
> `@JsExport` 注解作用类似。
>
{style="note"}

此变更让 Kotlin 代码能够遵循 JavaScript 约定，这对于
Cloudflare Workers 等平台或 `React.lazy` 等框架功能尤为重要。

此功能默认启用。你只需使用 `@JsExport.Default` 注解。

## Gradle

Kotlin 2.3.0 与 Gradle 7.6.3 至 9.0.0 完全兼容。你也可以使用更高版本的 Gradle，直至
最新版本。不过，这样做可能会触发弃用警告，某些新的 Gradle
功能也可能无法正常工作。

此外，Android Gradle 插件支持的最低版本现为 8.2.2，最高版本为 8.13.0。

Kotlin 2.3.0 还引入了用于在 Gradle 项目中注册生成的源文件的新 API。

### 在 Gradle 项目中注册生成的源文件的新 API {id=new-api-for-registering-generated-sources-in-gradle-projects}
<primary-label ref="experimental-general"/>

Kotlin 2.3.0 将一项新的[实验性](components-stability.md#stability-levels-explained) API 引入
[`KotlinSourceSet`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/)
接口，用于在 Gradle 项目中注册生成的源文件。

该 API 让 IDE 可以区分生成的代码和常规源文件，改善开发体验。
IDE 可以在界面中以不同方式突出显示生成的代码，并在项目
导入时触发生成任务。我们正在为 IntelliJ IDEA 添加这一支持。此 API 对于
[KSP](ksp-overview.md)（Kotlin 符号处理）等生成代码的第三方插件或工具也特别有用。

更多信息见[注册生成的源文件](gradle-configure-project.md#register-generated-sources)。

## 标准库 {id=standard-library}

Kotlin 2.3.0 将新的时间跟踪功能 [`kotlin.time.Clock` 和 `kotlin.time.Instant`](whatsnew2120.md#new-time-tracking-functionality) 提升到稳定阶段，
并对实验性 UUID API 进行了多项改进。

### 改进 UUID 的生成和解析 {id=improved-uuid-generation-and-parsing}
<primary-label ref="experimental-opt-in"/>

Kotlin 2.3.0 对 UUID API 进行了多项改进，包括：

* [支持在解析无效 UUID 时返回 `null`](#support-for-returning-null-when-parsing-invalid-uuids)
* [新增生成 v4 和 v7 UUID 的函数](#new-functions-to-generate-v4-and-v7-uuids)
* [支持为指定时间戳生成 v7 UUID](#support-for-generating-v7-uuids-for-specific-timestamps)

标准库对 UUID 的支持仍处于[实验阶段](components-stability.md#stability-levels-explained)，
[未来计划将其提升到稳定阶段](https://youtrack.jetbrains.com/issue/KT-81395)。
要选择加入，请使用 `@OptIn(ExperimentalUuidApi::class)` 注解或在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-opt-in=kotlin.uuid.ExperimentalUuidApi")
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
                    <arg>-opt-in=kotlin.uuid.ExperimentalUuidApi</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-81395) 或
[相关 Slack 频道](https://slack-chats.kotlinlang.org/c/uuid)提供反馈。

#### 支持在解析无效 UUID 时返回 `null` {id=support-for-returning-null-when-parsing-invalid-uuids}

Kotlin 2.3.0 引入了从字符串创建 `Uuid` 实例的新函数。如果字符串不是有效的 UUID，这些函数会返回 `null`，
不会抛出异常。

这些函数包括：

* `Uuid.parseOrNull()` 可解析带连字符和不带连字符的十六进制格式的 UUID。
* `Uuid.parseHexDashOrNull()` 仅解析带连字符的十六进制格式的 UUID，否则返回 `null`。
* `Uuid.parseHexOrNull()` 仅解析纯十六进制格式的 UUID，否则返回 `null`。

例如：

```kotlin
import kotlin.uuid.ExperimentalUuidApi
import kotlin.uuid.Uuid

@OptIn(ExperimentalUuidApi::class)
fun main() {
    val valid = Uuid.parseOrNull("550e8400-e29b-41d4-a716-446655440000")
    println(valid)
    // 550e8400-e29b-41d4-a716-446655440000

    val invalid = Uuid.parseOrNull("not-a-uuid")
    println(invalid)
    // null


    val hexDashValid = Uuid.parseHexDashOrNull("550e8400-e29b-41d4-a716-446655440000")
    println(hexDashValid)
    // 550e8400-e29b-41d4-a716-446655440000


    val hexDashInvalid = Uuid.parseHexDashOrNull("550e8400e29b41d4a716446655440000")
    println(hexDashInvalid)
    // null
}
```
{kotlin-runnable="true"}

#### 新增生成 v4 和 v7 UUID 的函数 {id=new-functions-to-generate-v4-and-v7-uuids}

Kotlin 2.3.0 引入了两个生成 UUID 的新函数，分别为 `Uuid.generateV4()` 和 `Uuid.generateV7()`。

使用 `Uuid.generateV4()` 函数生成版本 4 的 UUID，或使用 `Uuid.generateV7()` 函数生成版本 7 的 UUID。

> `Uuid.random()` 函数保持不变，与 `Uuid.generateV4()` 一样，仍生成版本 4 的 UUID。
>
{style="note"}

例如：

```kotlin
import kotlin.uuid.ExperimentalUuidApi
import kotlin.uuid.Uuid

@OptIn(ExperimentalUuidApi::class)
fun main() {
    // Generates a v4 UUID
    val v4 = Uuid.generateV4()
    println(v4)

    // Generates a v7 UUID
    val v7 = Uuid.generateV7()
    println(v7)

    // Generates a v4 UUID
    val random = Uuid.random()
    println(random)
}
```
{kotlin-runnable="true"}

#### 支持为指定时间戳生成 v7 UUID {id=support-for-generating-v7-uuids-for-specific-timestamps}

Kotlin 2.3.0 引入了新的 `Uuid.generateV7NonMonotonicAt()` 函数，
用于为指定时刻生成版本 7 的 UUID。

> 与 `Uuid.generateV7()` 不同，`Uuid.generateV7NonMonotonicAt()` 不保证单调顺序，
> 因此为同一时间戳生成的多个 UUID 可能并不连续。
>
{style="note"}

当你需要与已知时间戳关联的标识符时，可以使用该函数。例如，重新创建事件 ID，或生成
能反映事件最初发生时间的数据库记录。

例如，要为指定时刻创建版本 7 的 UUID，请使用以下代码：

```kotlin
import kotlin.uuid.ExperimentalUuidApi
import kotlin.uuid.Uuid
import kotlin.time.ExperimentalTime
import kotlin.time.Instant

@OptIn(ExperimentalUuidApi::class, ExperimentalTime::class)
fun main() {
    val timestamp = Instant.fromEpochMilliseconds(1577836800000) // 2020-01-01T00:00:00Z

    // Generates a v7 UUID for the specified timestamp (without monotonicity guarantees)
    val v7AtTimestamp = Uuid.generateV7NonMonotonicAt(timestamp)
    println(v7AtTimestamp)
}
```
{kotlin-runnable="true"}

## Compose 编译器为经过代码缩减的 Android 应用提供堆栈跟踪 {id=compose-compiler-stack-traces-for-minified-android-applications}

从 Kotlin 2.3.0 开始，当 R8 对应用进行代码缩减时，编译器会为 Compose 堆栈跟踪输出 ProGuard 映射。
此前，这项实验性堆栈跟踪功能仅适用于可调试的构建变体。

发布变体的堆栈跟踪包含分组键，无须在运行时记录源代码信息，
即可通过分组键识别经过代码缩减的应用中的可组合函数。要使用分组键堆栈跟踪，
必须使用 Compose 运行时 1.10 或更高版本构建应用。

要启用分组键堆栈跟踪，请在初始化任何 `@Composable` 内容之前添加以下代码：

```kotlin
Composer.setDiagnosticStackTraceMode(ComposeStackTraceMode.GroupKeys)
```

启用后，即使应用经过代码缩减，Compose 运行时也会在组合、
测量或绘制阶段捕获崩溃后附加自己的堆栈跟踪：

```text
java.lang.IllegalStateException: <message>
        at <original trace>
    Suppressed: androidx.compose.runtime.DiagnosticComposeException: Composition stack when thrown:
        at $$compose.m$123(SourceFile:1)
        at $$compose.m$234(SourceFile:1)
        ...
```

在此模式下，Jetpack Compose 1.10 生成的堆栈跟踪仅包含仍需反混淆的分组键。
为解决这一问题，Kotlin 2.3.0 中的 Compose 编译器 Gradle 插件现在会将分组键
条目追加到 R8 生成的 ProGuard 映射文件中。如果编译器无法为某些函数创建映射，
并因此发出新的警告，请通过 [Google IssueTracker](https://issuetracker.google.com/issues/new?component=610764&template=1424126) 报告。

> 由于依赖 R8 映射文件，Compose 编译器 Gradle 插件只有在构建启用了 R8 时，
> 才会为分组键堆栈跟踪创建反混淆映射。
>
{style="note"}

默认情况下，无论是否启用堆栈跟踪，生成映射文件的 Gradle 任务都会运行。如果这些任务引发构建问题，
可以在 Gradle 配置的 `composeCompiler {}` 块中添加以下属性，完全禁用此功能：

```kotlin
composeCompiler {
    includeComposeMappingFile.set(false)
}
```

> 一个已知问题是，Android Gradle 插件提供的项目文件中，部分代码不会出现在堆栈跟踪里，
> 详见 [KT-83099](https://youtrack.jetbrains.com/issue/KT-83099)。
>
{style="warning"}

如遇问题，请通过 [Google IssueTracker](https://issuetracker.google.com/issues/new?component=610764&template=1424126) 报告。

## 破坏性变更和弃用项 {id=breaking-changes-and-deprecations}

本节介绍重要的破坏性变更和弃用项。
完整说明见[兼容性指南](compatibility-guide-23.md)。

* 从 Kotlin 2.3.0 开始，编译器[不再支持 `-language-version=1.8`](compatibility-guide-23.md#drop-support-in-language-version-for-1-8-and-1-9)。
  非 JVM 平台也不再支持 `-language-version=1.9`。
* 除 JVM 平台仍支持 1.9 外，2.0 之前的语言特性集已不再受支持，但语言本身
  仍完全向后兼容 Kotlin 1.0。

  如果在 Gradle 项目中**同时**使用 `kotlin-dsl` 和 `kotlin("jvm")` 插件，可能会收到 Gradle
  警告，提示 Kotlin 插件版本不受支持。迁移步骤见[兼容性指南](compatibility-guide-23.md#unsupported-kgp-version-warning-when-using-kotlin-dsl-and-kotlin-jvm-plugins)。

* Kotlin 多平台现通过 Google 的 [`com.android.kotlin.multiplatform.library` 插件](https://developer.android.com/kotlin/multiplatform/plugin)提供 Android 目标支持。
  请将含有 Android 目标的项目迁移到新插件，并将 `androidTarget` 块重命名为 `android`。

* 如果在 Android Gradle 插件（AGP）
  9.0.0 或更高版本中继续使用 Kotlin 多平台 Gradle 插件来配置 Android 目标，使用 `androidTarget` 块时会出现配置错误，同时会显示
  提供迁移指导的诊断信息。要避免此错误，可以使用 AGP 8.x 并更新到 Kotlin 2.3.10，或迁移到
  [Google 提供的 Android 目标插件](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#migrate-to-google-s-plugin-for-android-targets)。

* AGP 9.0.0 [内置了 Kotlin 支持](https://developer.android.com/build/releases/agp-preview#android-gradle-plugin-built-in-kotlin)。
  从 Kotlin 2.3.0 开始，[同时使用此版本的 AGP 和 `kotlin-android` 插件时会出现配置错误](compatibility-guide-23.md#deprecate-kotlin-android-plugin)，
  因为该插件已无必要。新的诊断信息可以帮助你迁移。
  如果使用较早版本的 AGP，则会看到弃用警告。

* 不再支持 Ant 构建系统。

## 文档更新 {id=documentation-updates}

Kotlin 多平台文档已迁至 kotlinlang.org。现在，你可以在同一个网站上切换 Kotlin 和 KMP 文档。
我们还更新了语言指南的目录，并引入了新的导航方式。

自上次 Kotlin 发布以来，其他值得关注的变化包括：

* [KMP 概览](https://kotlinlang.org/docs/multiplatform/kmp-overview.html)让你在一个页面上了解 Kotlin 多平台
  生态系统。
* [Kotlin 多平台快速入门](https://kotlinlang.org/docs/multiplatform/quickstart.html)介绍了如何使用
  KMP IDE 插件搭建环境。
* [Compose 多平台 1.9.3 新特性](https://kotlinlang.org/docs/multiplatform/whats-new-compose-190.html)
  介绍了最新版本的亮点。
* [Kotlin/JS 入门](js-get-started.md)介绍了如何使用 Kotlin/JavaScript 创建浏览器 Web 应用。
* [类](classes.md)介绍了在 Kotlin 中使用类的基础知识和最佳实践。
* [扩展](extensions.md)介绍了如何在 Kotlin 中扩展类和接口。
* [协程基础](coroutines-basics.md)介绍了协程的核心概念，并带你创建第一个协程。
* [取消与超时](coroutines-cancellation.md)介绍了协程取消的工作原理，以及如何让
  协程响应取消。
* [Kotlin/Native 库](native-libraries.md)介绍了如何生成 `klib` 库构件。
* Kotlin Notebook 概览介绍了如何使用 Kotlin Notebook 插件创建交互式笔记本文档。
* [将 Kotlin 添加到 Java 项目](mixing-java-kotlin-intellij.md)介绍了如何配置 Java 项目，使其同时使用 Kotlin 和 Java。
* [使用 Kotlin 测试 Java 代码](jvm-test-using-junit.md)介绍了如何使用 JUnit 测试混合 Java 和 Kotlin 的项目。
* [新的案例研究页面](https://kotlinlang.org/case-studies/)展示了不同公司如何使用 Kotlin。

## 如何更新到 Kotlin 2.3.0 {id=how-to-update-to-kotlin-230}

IntelliJ IDEA 和 Android Studio 均内置了 Kotlin 插件。

要更新到新版 Kotlin，请在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)改为 2.3.0。
