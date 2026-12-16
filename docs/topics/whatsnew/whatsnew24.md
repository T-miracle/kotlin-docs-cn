[//]: # (title: Kotlin 2.4.0 新特性)

<show-structure depth="1"/>

<web-summary>阅读 Kotlin 2.4.0 版本说明，了解新增语言特性、Kotlin Multiplatform、JVM、Native、JS 和 Wasm 的更新以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[更新日期：2026 年 7 月 14 日](releases.md#release-history)_

<tldr>
    <p>有关修复版本 2.4.10 的详细信息，请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.10">变更日志</a>。</p>
</tldr>

Kotlin 2.4.0 已发布！主要变化如下：

* **语言**：[上下文参数、显式幕后字段和多项注解使用处目标特性进入稳定阶段](#stable-features)。
* **标准库**：[UUID API 进入稳定阶段](#stable-uuid-api-in-the-common-kotlin-standard-library)，支持[检查排序顺序](#support-for-checking-sorted-order)。
* **Kotlin/JVM**：[支持 Java 26](#support-for-java-26)，[默认将注解写入元数据](#annotations-in-metadata-enabled-by-default)。
* **Kotlin/Native**：[支持将 Swift 包用作依赖，改进 Swift 导出，默认启用 CMS 垃圾回收器](#kotlin-native)。
* **Kotlin/Wasm**：[默认启用增量编译，支持 WebAssembly 组件模型](#kotlin-wasm)。
* **Kotlin/JS**：[支持导出值类，内联 JS 代码时支持 ES2015 特性](#kotlin-js)。
* **Gradle**：[兼容 Gradle 9.5.0](#gradle)。
* **Maven**：[自动统一 Java 和 JVM 的目标版本](#maven)。
* **Kotlin 编译器**：[编译 `.klib` 时内联函数的行为更加一致](#consistent-intra-module-function-inlining-during-klib-compilation)。

你也可以观看以下视频，了解本次更新：

<video src="https://www.youtube.com/v/RI4J0C2_FR8" title="Kotlin 2.4 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 升级到 Kotlin 2.4.0 {id=update-to-kotlin-240}

最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 和 [Android Studio](https://developer.android.com/studio) 均内置最新版 Kotlin。

要升级到 Kotlin 2.4.0，请确保 IDE 已更新至最新版本，并在构建脚本中[将 Kotlin 版本改为](releases.md#update-to-a-new-kotlin-version) 2.4.0。

## 新增稳定特性 {id=new-stable-features}
<primary-label ref="stable"/>

以下特性在先前的 Kotlin 版本中以实验形式推出，现已在 Kotlin 2.4.0 中进入[稳定阶段](components-stability.md#stability-levels-explained)，使用时无需再选择加入：

* [上下文参数](context-parameters.md)，但不包括[上下文实参](#explicit-context-arguments-for-context-parameters)和[可调用引用](https://github.com/Kotlin/KEEP/blob/context-parameters/proposals/context-parameters.md#callable-references)
* [属性的 `@all` 元目标](annotations.md#all-meta-target)
* [注解使用处目标的新默认规则](annotations.md#defaults-when-no-use-site-targets-are-specified)
* [显式幕后字段](properties.md#explicit-backing-fields)
* [通用 Kotlin 标准库中的 UUID API 进入稳定阶段](#stable-uuid-api-in-the-common-kotlin-standard-library)
* [在 JVM 上将无符号整数转换为 `BigInteger` 的新 API](#new-api-for-converting-unsigned-integers-to-biginteger-on-the-jvm)
* [支持检查排序顺序](#support-for-checking-sorted-order)
* [支持将值类导出到 JavaScript/TypeScript](#support-for-value-class-export-to-javascript-typescript)
* [内联 JS 代码时支持 ES2015 特性](#support-for-es2015-features-when-inlining-js-code)
* [Maven 自动统一 Java 和 JVM 的目标版本](#automatic-alignment-between-java-and-jvm-target-versions)
* [支持 Maven Toolchains](#support-for-maven-toolchains)

## 新增实验性特性 {id=new-experimental-features}
<primary-label ref="experimental-exp"/>

* [显式传递上下文实参](#explicit-context-arguments-for-context-parameters)
* [支持集合字面量](#support-for-collection-literals)
* [改进编译期常量](#improved-compile-time-constants)
* [改进高阶函数中未使用结果的检查](#improved-unused-result-checks-for-higher-order-functions)
* [新增 `@IntroducedAt` 注解，按版本为可选参数生成重载](#new-introducedat-annotation-to-generate-version-based-overloads-for-optional-parameters)
* [新增映射回退函数，区分 `null` 值和不存在的键](#new-map-fallback-functions-to-distinguish-null-values-and-missing-keys)
* [导入 Swift 包](#swift-package-import)
* [Swift 导出进入 Alpha 阶段，改进并发支持](#swift-export-goes-alpha-with-improved-concurrency-support)
* [支持 WebAssembly 组件模型](#support-for-the-webassembly-component-model)

## 语言 {id=language}

在 Kotlin 2.4.0 中，上下文参数、显式幕后字段和注解使用处目标的相关特性均已进入[稳定阶段](components-stability.md#stability-levels-explained)。此版本还支持[显式传递上下文实参](#explicit-context-arguments-for-context-parameters)。

### 稳定特性 {id=stable-features}
<secondary-label ref="language"/>

Kotlin 2.2.0 和 2.3.0 引入了一些[实验性](components-stability.md#stability-levels-explained)语言特性。以下特性现已进入[稳定阶段](components-stability.md#stability-levels-explained)：

* [上下文参数](whatsnew22.md#preview-of-context-parameters)，但不包括[上下文实参](#explicit-context-arguments-for-context-parameters)和[可调用引用](https://github.com/Kotlin/KEEP/blob/context-parameters/proposals/context-parameters.md#callable-references)
* [属性的 `@all` 元目标](annotations.md#all-meta-target)
* [注解使用处目标的新默认规则](annotations.md#defaults-when-no-use-site-targets-are-specified)
* [显式幕后字段](properties.md#explicit-backing-fields)

[查看完整的 Kotlin 语言特性与设计提案列表](kotlin-language-features-and-proposals.md)。

### 导入路径的最后一段不再触发弃用警告 {id=no-more-deprecation-warnings-on-the-last-segments-of-imports}
<secondary-label ref="language"/>

在早期版本中，导入已弃用的类时，编译器会在调用处和导入指令处同时报告弃用错误。由于无法单独抑制导入指令上的弃用错误，你可能不得不对整个文件抑制弃用诊断，或使用星号导入。

在大多数情况下，在导入处重复报告被调用符号的弃用信息并无帮助。因此，从 Kotlin 2.4.0 起，如果导入指令仅在路径的最后一段引用了已弃用的符号，编译器就不再为此发出警告。

详情请参阅 [KT-30155](https://youtrack.jetbrains.com/issue/KT-30155)。

### 显式传递上下文实参 {id=explicit-context-arguments-for-context-parameters}
<primary-label ref="experimental-opt-in"/>

<secondary-label ref="language"/>

从 Kotlin 2.4.0 起，可以为[上下文参数](context-parameters.md)显式传递实参。

Kotlin 2.3.20 [更改了上下文参数的重载决议规则](whatsnew2320.md#changes-to-overload-resolution-for-context-parameters)。因此，调用仅上下文参数不同的重载时，可能出现歧义。

现在，可以在调用处显式传递上下文实参来消除歧义。

例如：

```kotlin
class EmailSender
class SmsSender

context(emailSender: EmailSender)
fun sendNotification() {
    println("Sent email notification")
}

context(smsSender: SmsSender)
fun sendNotification() {
    println("Sent SMS notification")
}

context(defaultEmailSender: EmailSender, defaultSmsSender: SmsSender)
fun notifyUser() {

    // Selects the overload with the EmailSender context parameter
    sendNotification(emailSender = defaultEmailSender)

    // Selects the overload with the SmsSender context parameter
    sendNotification(smsSender = defaultSmsSender)
}
```

还可以用显式上下文实参代替 `context()` 函数，减少嵌套，让某些调用更易读。如果多个调用需要相同的上下文实参，建议使用 `context()` 函数。

这项特性仍处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xexplicit-context-arguments")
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
                    <arg>-Xexplicit-context-arguments</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

详情请参阅该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0448-explicit-context-arguments.md)。

### 支持集合字面量 {id=support-for-collection-literals}
<primary-label ref="experimental-opt-in"/>

<secondary-label ref="language"/>

Kotlin 2.4.0 引入了对集合字面量的实验性支持。现在可以用方括号 `[]` 以更简洁的方式创建集合。

例如：

```kotlin
fun main() {
    // Mutable list with explicit type declaration
    // val shapes: MutableList<String> = mutableListOf("triangle", "square", "circle")

    // Mutable list with brackets syntax
    val shapes: MutableList<String> = ["triangle", "square", "circle"]
    println(shapes)
    // [triangle, square, circle]
}
```
{validate="false"}

> 目前不能使用集合字面量构造在 Java 中定义的集合。详情请参阅 [KT-80494](https://youtrack.jetbrains.com/issue/KT-80494)。
>
{style="note"}

如果没有足够的信息来推断集合类型，编译器会默认使用 `List` 类型：

```kotlin
fun main() {
    val fruit = ["apple", "banana", "cherry"]

    println(fruit)
    // [apple, banana, cherry]
}
```
{validate="false"}

你还可以声明自定义的 `operator fun of` 函数，让自己的类型支持方括号语法。假设有以下 `DoubleMatrix` 类：

```kotlin
class DoubleMatrix(vararg val rows: Row) {
    companion object {
        operator fun of(vararg rows: Row) = DoubleMatrix(*rows)
    }
    class Row(vararg val elements: Double) {
        companion object {
            operator fun of(vararg elements: Double) = Row(*elements)
        }
    }
}
```
{validate="false"}

就可以像这样创建名为 `identityMatrix` 的实例：

```kotlin
fun main() {
    val identityMatrix: DoubleMatrix = [
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0],
    ]
}
```
{validate="false"}

编译器将嵌套的集合字面量转换为对相应 `operator fun of` 函数的调用。它会递归解析这些调用，并根据预期类型选择正确的重载。

这项特性仍处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xcollection-literals")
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
                    <arg>-Xcollection-literals</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

详情请参阅该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0416-collection-literals.md)。

### 改进编译期常量 {id=improved-compile-time-constants}
<primary-label ref="experimental-opt-in"/>

<secondary-label ref="language"/>

Kotlin 2.4.0 对[编译期常量](properties.md#编译时常量)进行了实验性改进，使数字和字符串类型的用法更加一致、便捷。新增支持包括：

* 无符号类型的运算。
* 标准库中的字符串函数，例如 `.lowercase()`、`.uppercase()` 和 `.trim()`。
* 在编译期求取[枚举常量](enum-classes.md#working-with-enum-constants)和 [`KCallable` 接口](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-callable/)的 `.name` 属性值。

为了明确哪些函数可以在编译期求值，Kotlin 2.4.0 引入了 `IntrinsicConstEvaluation` 注解。部分可在编译期求值的函数尚未标注，后续版本会补齐。支持的函数列表见 KEEP 的[附录](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0444-improve-compile-time-constants.md#appendix)。

这项特性仍处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xintrinsic-const-evaluation")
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
                    <arg>-Xintrinsic-const-evaluation</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

详情请参阅该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0444-improve-compile-time-constants.md)。

### 改进高阶函数中未使用结果的检查 {id=improved-unused-result-checks-for-higher-order-functions}
<primary-label ref="experimental-opt-in"/>

<secondary-label ref="language"/>

Kotlin 2.4.0 新增了实验性契约 `returnsResultOf()`，改进了[未使用返回值检查器](unused-return-value-checker.md)。

某些高阶函数（如作用域函数 `let`）会返回 Lambda 表达式的结果。借助这一契约，检查器能够区分哪些未使用的结果可以忽略，哪些结果有实际意义。

> Kotlin 契约是一项[实验性](components-stability.md#stability-levels-explained)特性。要选择加入，请在声明带契约的函数时
> 添加 `@OptIn(ExperimentalContracts::class)` 注解。
>
{style="warning"}

要使用这项特性，请将 `returnsResultOf()` 添加到函数契约中：

```kotlin
import kotlin.contracts.ExperimentalContracts
import kotlin.contracts.contract

@OptIn(ExperimentalContracts::class)
inline fun <T, R> T.customLet(block: (T) -> R): R {
    contract {
        returnsResultOf(block)
    }
    return block(this)
}
```

以下示例对可空值使用自定义的 `.customLet()` 函数：

```kotlin
fun handleNullablePackageName(packageName: String?, builder: StringBuilder) {
    // The checker doesn't report a warning
    // because the return value of the append() function can be ignored
    packageName?.customLet { builder.append(it) }

    // The checker reports a warning because the returned string is unused
    packageName?.customLet { "kotlin.$it" }
}
```

未使用返回值检查器仍处于[实验阶段](components-stability.md#stability-levels-explained)，必须启用后才会报告未使用的返回值。有关启用和配置方法，请参阅[未使用返回值检查器](unused-return-value-checker.md#configure-the-unused-return-value-checker)。

#### 启用方法 {id=how-to-enable-unused-return-value-checker}

`returnsResultOf()` 契约是[实验性](components-stability.md#stability-levels-explained)的。请注意，使用它会生成早期 Kotlin 编译器版本无法读取的预发布版二进制文件。要选择加入，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle(.kts)
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xallow-returns-result-of")
    }
}
```

</tab> <tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xallow-returns-result-of</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```
</tab>
</tabs>

### 新增 `@IntroducedAt` 注解，按版本为可选参数生成重载 {id=new-introducedat-annotation-to-generate-version-based-overloads-for-optional-parameters}
<primary-label ref="experimental-opt-in"/>

<secondary-label ref="language"/>

Kotlin 2.4.0 引入 `@IntroducedAt` 注解，让你在向已发布的 API 添加可选参数时保持二进制兼容性。

以前，为函数添加可选参数通常需要使用 `@JvmOverloads`，这可能生成多余的重载。另一种保持二进制兼容性的办法是将旧签名保留为已弃用的隐藏重载。

现在，可以使用 `@IntroducedAt` 注解标明新增可选参数的引入版本。编译器会根据这些信息自动生成相应的隐藏重载。

此注解仍处于[实验阶段](components-stability.md#stability-levels-explained)。要选择加入，请使用 `@OptIn(ExperimentalVersionOverloading::class)` 注解。

例如：

```kotlin
@OptIn(ExperimentalVersionOverloading::class)
fun Button(
    label: String = "",
    color: Color = DefaultColor,
    @IntroducedAt("1.1") borderColor: Color = DefaultBorderColor,
    @IntroducedAt("1.2") borderStyle: Style = DefaultBorderStyle,
    @IntroducedAt("1.2") borderWidth: Int = 1,
    onClick: () -> Unit
) {
    // Function body
}
```

本例中，编译器会为旧版 `Button()` 函数生成隐藏重载。

由于 `@IntroducedAt` 和 `@JvmOverloads` 都会生成重载，同时使用二者可能导致重载冲突。编译器会对此发出警告。如果你抑制该警告，编译器会优先采用 `@IntroducedAt` 生成的重载。

## 标准库 {id=standard-library}

Kotlin 2.4.0 中，通用 Kotlin 标准库的 UUID 支持已进入稳定阶段。此外，还新增了在 JVM 上将无符号整数转换为 `BigInteger` 的扩展函数，以及检查排序顺序的功能。

### 通用 Kotlin 标准库中的 UUID API 进入稳定阶段 {id=stable-uuid-api-in-the-common-kotlin-standard-library}
<secondary-label ref="standard-library"/>

Kotlin 2.0.20 引入了[生成 UUID（通用唯一标识符）的类](whatsnew2020.md#support-for-uuids-in-the-common-kotlin-standard-library)，并支持在 Kotlin 和 Java 的 UUID 之间相互转换。后续版本逐步完善了这项实验性特性，新增了以下支持：

* [使用 `<` 和 `>` 运算符比较 UUID](whatsnew2120.md#changes-in-uuid-parsing-formatting-and-comparability)
* [解析带连字符和不带连字符的十六进制 UUID 字符串](uuids.md#parse-uuids)
* [解析无效 UUID 时返回 `null`](whatsnew23.md#support-for-returning-null-when-parsing-invalid-uuids)

在 Kotlin 2.4.0 中，[`kotlin.uuid.Uuid` API](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/) 已进入[稳定阶段](components-stability.md#stability-levels-explained)，只有[生成版本 4 和版本 7 UUID 的函数](whatsnew23.md#support-for-generating-v7-uuids-for-specific-timestamps)仍处于[实验阶段](components-stability.md#stability-levels-explained)，需要选择加入。

有关 UUID 的用法，请参阅 [UUID](uuids.md)。

### 支持检查排序顺序 {id=support-for-checking-sorted-order}
<secondary-label ref="standard-library"/>

Kotlin 2.4.0 新增了一组扩展函数，用于检查可迭代对象、数组和序列中的元素是否已按指定顺序排列。

具体包括以下扩展函数：

* `.isSorted()`
* `.isSortedDescending()`
* `.isSortedWith(comparator)`
* `.isSortedBy(selector)`
* `.isSortedByDescending(selector)`

这些函数可以检查元素是否已有序，无需重新排序或编写辅助函数。元素按指定顺序排列或元素少于两个时返回 `true`，否则返回 `false`。遇到第一对顺序不符的元素时，函数就会停止检查，因此即使输入量很大，检查也很高效。

下例使用 `.isSorted()` 和 `.isSortedBy()` 检查排序顺序：

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    val numbers = listOf(1, 2, 3, 4)
    println(numbers.isSorted())
    // true

    val users = listOf(
        User("Alice", 24),
        User("Bob", 31),
        User("Charlie", 29),
    )
    println(users.isSortedBy(User::age))
    // false
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4.0-Beta2" id="kotlin-2-4-0-check-sorted-order"}

### 在 JVM 上将无符号整数转换为 `BigInteger` 的新 API {id=new-api-for-converting-unsigned-integers-to-biginteger-on-the-jvm}
<secondary-label ref="standard-library"/>

Kotlin 2.4.0 在 JVM 上引入了 `UInt.toBigInteger()` 和 `ULong.toBigInteger()` 扩展函数。

以前，需要借助字符串或自定义转换逻辑，才能将 `UInt` 和 `ULong` 值转换为 `BigInteger`。从 Kotlin 2.4.0 起，可以通过 `.toBigInteger()` 直接完成转换。

例如：

```kotlin
fun main() {
    //sampleStart
    val unsignedLong = Long.MAX_VALUE.toULong() + 1uL
    val unsignedInt = UInt.MAX_VALUE

    println(unsignedLong.toBigInteger())
    // 9223372036854775808

    println(unsignedInt.toBigInteger())
    // 4294967295
   //sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4.0-Beta2" id="kotlin-2-4-0-convert-unsigned-int"}

### 新增映射回退函数，区分 `null` 值和不存在的键 {id=new-map-fallback-functions-to-distinguish-null-values-and-missing-keys}
<primary-label ref="experimental-opt-in"/>

<secondary-label ref="standard-library"/>

Kotlin 2.4.0 针对值可空的映射，为 [`.getOrElse()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/get-or-else.html) 和 [`.getOrPut()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/get-or-put.html) 这两个[映射扩展函数](map-operations.md)新增了变体。这些函数根据键获取值，并在必要时使用默认值。对于映射中存储的 `null`，你可以选择将其视为键不存在，或视为已有的值。新函数的名称明确体现了两者的区别。

新的扩展函数包括：

* `.getOrElseIfNull(key, defaultValue)` 和 `.getOrPutIfNull(key, defaultValue)` 与原有的 `.getOrElse()` 和 `.getOrPut()` 类似，键不存在或对应值为 `null` 时都会返回默认值。
* `.getOrElseIfMissing(key, defaultValue)` 和 `.getOrPutIfMissing(key, defaultValue)` 仅在映射中没有指定的键时返回默认值。

这些 API 仍处于[实验阶段](components-stability.md#stability-levels-explained)，需要使用 `@OptIn(ExperimentalStdlibApi::class)` 注解选择加入。

以下示例展示了键存在且值为 `null` 时，`.getOrPutIfNull()` 与 `.getOrPutIfMissing()` 的区别：

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
    val mapForNull = mutableMapOf<String, String?>("user" to null)
    val mapForMissing = mutableMapOf<String, String?>("user" to null)

    // Replaces the value if "user" has a null value
    mapForNull.getOrPutIfNull("user") { "default_user" }

    println(mapForNull)
    // {user=default_user}

    // Keeps the null value because "user" exists in the map
    mapForMissing.getOrPutIfMissing("user") { "default_user" }

    println(mapForMissing)
    // {user=null}
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4.0" id="kotlin-2-4-0-getorput-diff"}

`.getOrElseIfMissing()` 和 `.getOrPutIfMissing()` 也适合用于缓存可空值。使用 `.getOrPutIfMissing()` 时，即使 `defaultValue` 返回 `null`，映射也会存储该值，此后查询同一个键时就不会再次调用 `defaultValue`。

例如：

```kotlin
data class Response(val body: String)

class Service {
    var queryCount = 0

    fun query(key: String): Response? {
        queryCount += 1
        return null
    }
}

//sampleStart
@OptIn(ExperimentalStdlibApi::class)
fun main() {
    val service = Service()
    val cache = mutableMapOf<String, Response?>()

    fun getCachedResponseOrQuery(key: String): Response? =
        cache.getOrPutIfMissing(key) { service.query(key) }

    // Stores null because the cache doesn't contain "user"
    getCachedResponseOrQuery("user")

    println(cache)
    // {user=null}

    // Uses the cached null and doesn't query the service again
    getCachedResponseOrQuery("user")

    println(service.queryCount)
    // 1
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4.0" id="kotlin-2-4-0-getorif-missing"}

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-67337) 中反馈使用体验。

## Kotlin/JVM

Kotlin 2.4.0 支持新版 Java，并默认将注解写入元数据。

### 支持 Java 26 {id=support-for-java-26}
<secondary-label ref="jvm"/>

从 Kotlin 2.4.0 起，编译器可以生成包含 Java 26 字节码的类。

### 默认将注解写入元数据 {id=annotations-in-metadata-enabled-by-default}
<secondary-label ref="jvm"/>

Kotlin 2.2.0 中的 Kotlin Metadata JVM 库[新增了读取 Kotlin 元数据中所存注解的功能](whatsnew22.md#support-for-reading-and-writing-annotations-in-kotlin-metadata)。启用后，Kotlin 编译器会在生成 JVM 字节码的同时将注解写入元数据，供该库读取。这样，注解处理器等工具可以直接在元数据层面解析和操作注解，无需借助反射或修改源码。

Kotlin 2.4.0 默认启用这项功能。

## Kotlin/Native {id=kotlin-native}

从 Kotlin 2.4.0 起，[Swift 导出进入 Alpha 阶段](#swift-export-goes-alpha-with-improved-concurrency-support)。此版本还支持[导入 Swift 包](#swift-package-import)和 Xcode 26.4，并改进了内存使用和垃圾回收。

### 垃圾回收器默认启用并发标记 {id=default-concurrent-marking-in-garbage-collector}
<secondary-label ref="native"/>

Kotlin 团队在 Kotlin 2.0.20 中为并发标记清除垃圾回收器（CMS GC）[引入了实验性支持](whatsnew2020.md#concurrent-marking-in-garbage-collector)。处理用户反馈并修复回归问题后，我们从 Kotlin 2.4.0 起默认启用 CMS。

此前，垃圾回收器默认采用并行标记、并发清除（PMCS）的方式，在标记堆中对象时必须暂停应用线程。CMS 则允许标记阶段与应用线程并发执行。

这显著缩短了垃圾回收停顿时间，提高了应用响应速度，对延迟敏感型应用尤其重要。在使用 [Compose Multiplatform](https://blog.jetbrains.com/kotlin/2024/10/compose-multiplatform-1-7-0-released/#performance-improvements-on-ios) 构建的 UI 应用的基准测试中，CMS 已展现出良好效果。

如果遇到问题，可以切换回 PMCS。请在 `gradle.properties` 文件中设置以下[二进制选项](native-binary-options.md)：

```none
kotlin.native.binary.gc=pmcs
```

有关 Kotlin/Native 垃圾回收器的更多信息，请参阅[文档](native-memory-manager.md#garbage-collector)。

### 降低去虚拟化分析的内存占用 {id=reduced-memory-consumption-during-devirtualization-analysis}
<secondary-label ref="native"/>

过去，去虚拟化分析是 Kotlin/Native 编译器中最耗内存的阶段之一。链接发布版的任务会占用过多内存，大型项目尤其如此。

Kotlin 2.4.0 对此进行了改进，降低了发布版链接任务的峰值内存占用。

一位 EAP 用户的基准测试表明，改进后的去虚拟化分析让发布版链接任务的内存占用减半，至少节省了 13 GB。

### 支持 Xcode 26.4 {id=support-for-xcode-264}
<secondary-label ref="native"/>

从 Kotlin 2.4.0 起，Kotlin/Native 编译器支持当时最新的 Xcode 稳定版本之一 Xcode 26.4。

现在可以升级 Xcode，使用最新的 API 继续开发面向 Apple 操作系统的 Kotlin 项目。

### LLVM 升级到 21 版 {id=llvm-update-to-version-21}
<secondary-label ref="native"/>

Kotlin 2.4.0 将 LLVM 从 19 版升级到 21 版。新版 LLVM 带来了性能改进，也让 Kotlin/Native 编译器能跟上 LLVM 的发展。

此次更新预计不会影响你的代码。如果遇到问题，请在[问题跟踪系统](http://kotl.in/issue)中报告。

### Apple 目标支持的变化 {id=changes-to-apple-target-support}
<secondary-label ref="native"/>

Kotlin 2.4.0 提高了各 Apple 目标默认支持的最低系统版本：

* iOS 和 tvOS 从 14.0 提升到 15.0。
* macOS 从 11.0 提升到 12.0。
* watchOS 从 7.0 提升到 8.0。

如果项目需要支持比默认值更低的版本，请在构建文件中使用 `freeCompilerArgs` 选项：

```kotlin
kotlin {
    targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget>().configureEach {
        binaries.configureEach {
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.ios=14.0"
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.macos=11.0"
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.tvos=14.0"
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.watchos=7.0"
        }
    }
}
```

### Swift 导出进入 Alpha 阶段，改进并发支持 {id=swift-export-goes-alpha-with-improved-concurrency-support}
<primary-label ref="alpha"/>

<secondary-label ref="native"/>

从 Kotlin 2.4.0 起，通过 Swift 导出实现的 Kotlin 与 Swift 互操作正式进入 Alpha 阶段。此版本大幅改进了并发支持，Swift 导出现在原生支持结构化并发，还能将 `kotlinx.coroutines` 的流导出到 Swift。

#### 支持结构化并发 {id=support-for-structured-concurrency}
现在可以直接在 Swift 中调用 Kotlin 挂起代码。Kotlin 的[挂起函数](composing-suspending-functions.md)和挂起函数类型会导出为符合 Swift 惯用写法的 `async` 函数和函数类型：

```kotlin
// Kotlin
suspend fun hello(): String {
    delay(1000)
    return "Hello Swift! This is Kotlin."
}
```

```swift
// Swift
let msg = try await hello()
```
#### 将流类型导出到 Swift {id=export-of-flow-types-to-swift}

此版本还支持将 `kotlinx.coroutines` 中的流导出到 Swift。这些流表示可以并发发射和消费的异步数据流，常用于响应式编程，例如监听数据库更新、网络请求或 UI 事件。

以前，只能通过第三方方案向 Swift 公开 [`kotlinx.coroutines.flow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-flow/) 中的 `Flow` 接口。现在可以直接将流导出为 Swift 中对应的 [`AsyncSequence`](https://developer.apple.com/documentation/Swift/AsyncSequence)。

该功能默认启用。你可以将使用 `Flow` 类型的任何公开 API 导出到 Swift，并保留类型信息。例如：

```kotlin
// Kotlin
// Type String is preserved when exporting Flow
fun flowOfStrings(): Flow<String> = flowOf("hello", "any", "world")
```

```Swift
// Swift
var actual: [String] = []

// Type String is correctly inferred from Kotlin
for try await element in flowOfStrings().asAsyncSequence() {
    actual.append(element)
}
```

有关 Swift 导出的更多信息，请参阅[文档](native-swift-export.md)。

### 导入 Swift 包 {id=swift-package-import}
<primary-label ref="experimental-general"/>

<secondary-label ref="native"/>

Kotlin Multiplatform 项目现在可以在 Gradle 配置中将 [Swift 包](https://docs.swift.org/swiftpm/documentation/packagemanagerdocs/)声明为 iOS 应用的依赖：

```kotlin
// build.gradle.kts
kotlin {
    swiftPMDependencies {
        swiftPackage(
            url = url("https://github.com/firebase/firebase-ios-sdk.git"),
            version = from("12.11.0"),
            products = listOf(
                product("FirebaseAI"),
                product("FirebaseAnalytics"),
                // ...
            )
        )
    }
}
```
{validate="false"}

可运行的示例和详细信息见 [SwiftPM 导入](https://kotlinlang.org/docs/multiplatform/multiplatform-spm-import.html)。

如果项目依赖 CocoaPods，可以将现有配置迁移到 Swift 包。KMP 工具支持这一场景，可以帮你自动重新配置项目。详情请参阅 [CocoaPods 迁移指南](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-spm-migration.html)。

## Kotlin/Wasm {id=kotlin-wasm}

Kotlin 2.4.0 为 Kotlin/Wasm 默认启用增量编译，并引入对 WebAssembly 组件模型的支持。

### 默认启用增量编译 {id=incremental-compilation-enabled-by-default}
<secondary-label ref="wasm"/>

Kotlin/Wasm 在 Kotlin 2.1.0 中引入了增量编译。从 Kotlin 2.4.0 起，这项特性进入[稳定阶段](components-stability.md#stability-levels-explained)并默认启用。编译器只重新构建受最近改动影响的文件，从而显著缩短构建时间。

要停用增量编译，请在项目的 `local.properties` 或 `gradle.properties` 文件中添加以下一行：

```none
# gradle.properties
kotlin.incremental.wasm=false
```

如遇问题，请在 [YouTrack](https://kotl.in/issue) 中报告。

### 改进 Chrome 开发者工具中内部变量的显示方式 {id=improved-display-of-internal-variables-in-chrome-devtools}
<secondary-label ref="wasm"/>

Kotlin 2.4.0 改进了在 Chrome 开发者工具中调试 Kotlin/Wasm 的体验，让你更容易将临时变量、合成变量和内部变量与用户定义的变量区分开来。

Kotlin 编译器和 Compose 等编译器插件都可能生成这些变量。现在它们默认使用 `~` 前缀，因此当 Chrome 开发者工具按名称排序时，这些变量会集中显示在列表末尾。

### 支持 WebAssembly 组件模型 {id=support-for-the-webassembly-component-model}
<primary-label ref="experimental-general"/>

<secondary-label ref="wasm"/>

Kotlin 2.4.0 为 Kotlin/Wasm 引入了对 [WebAssembly 组件模型](https://component-model.bytecodealliance.org/)的实验性支持。该提案定义了如何通过标准化的接口和类型将 Wasm 模块构建为组件，帮助 Wasm 从底层二进制指令格式发展为能组合可复用、与语言无关的组件的系统。由此，Kotlin/Wasm 的应用范围得以扩展到浏览器之外。例如，Kotlin 和 WebAssembly 非常适合函数即服务（FaaS，也称无服务器）应用。

要试用这项特性，请查看[用 `wasi:http` 构建的简单服务器](https://github.com/Kotlin/sample-wasi-http-kotlin/)。

<img src="kotlin-wasm-wasi-http.gif" alt="Kotlin/Wasm 与 WebAssembly 组件模型" width="600"/>

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-64569/Kotlin-Wasm-Support-Component-Model) 中分享反馈。

## Kotlin/JS {id=kotlin-js}

Kotlin 2.4.0 进一步改进了向 JavaScript/TypeScript 导出的功能，包括支持导出值类、接口和型变信息，以及在内联 JS 代码时支持 ES2015 特性。

### 支持将值类导出到 JavaScript/TypeScript {id=support-for-value-class-export-to-javascript-typescript}
<secondary-label ref="js"/>

此前只有普通 Kotlin 类能导出到 JavaScript/TypeScript。Kotlin 2.4.0 解除了这一限制。现在可以将 Kotlin 的[内联值类](inline-classes.md)导出为普通 TypeScript 类。

要导出值类，请在 Kotlin 侧用 `@JsExport` 注解标注它：

```Kotlin
// Kotlin
@JsExport
@JvmInline
value class Email(val address: String) {
    init { require(address.contains("@")) { "Invalid email" } }
}

@JsExport
class AuthService {
    suspend fun login(email: Email): String = ...
}
```

在 TypeScript 侧，它看起来就像一个普通类：

```TypeScript
// TypeScript
import { AuthService, Email } from "..."
const auth = new AuthService();

console.log(await auth.login(new Email("jane@example.com")));
// "Welcome, jane@example.com!"
console.log(await auth.login(new Email("not-an-email")));
// "Invalid email"
```

详情请参阅 [`@JsExport` 注解](js-to-kotlin-interop.md#jsexport-annotation)。

### 内联 JS 代码时支持 ES2015 特性 {id=support-for-es2015-features-when-inlining-js-code}
<secondary-label ref="js"/>

从 Kotlin 2.4.0 起，内联 JavaScript 代码时完全支持 [ES2015 特性](js-project-setup.md#set-an-ecmascript-target)。

这既方便与第三方库互操作，也让你能直接控制应用代码的自动生成过程。

现在可以在 [`js()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.js/js.html) 调用中使用现代 JS 特性，包括：

* `const` 和 `let` 变量声明
* ES 类
* 生成器
* Lambda 表达式（[箭头函数](whatsnew21.md#support-for-generating-es2015-arrow-functions)）
* 展开运算符和剩余参数运算符
* 模板字符串

请注意，`js()` 函数的参数应是字符串常量，因为它会在编译期解析，并原样转换为 JavaScript 代码。例如，可以这样内联展开运算符：

```kotlin
fun spreadExample(): dynamic = js("""
    const add = (a, b, c) => a + b + c;

    const nums = [1, 2, 3];
    const sum = add(...nums);

    const a = [1, 2, 3];
    const b = [...a, 4, 5, 6];

    return { sum, b: b };
""")
```

有关内联 JavaScript 代码的更多信息，请参阅[文档](js-interop.md#inline-javascript)。

### 导出到 TypeScript 时保留型变信息 {id=preserve-type-variance-when-exporting-to-typescript}
<secondary-label ref="js"/>

以前，向 TypeScript 导出类型时会丢失 Kotlin 泛型的[型变](generics.md#型变)信息。

从 Kotlin 2.4.0 起，导出时会保留型变标注，并将其映射为 TypeScript 的[型变标注](https://www.typescriptlang.org/docs/handbook/2/generics.html#variance-annotations)。

在 Kotlin 代码中，声明泛型类型形参的型变：

```Kotlin
// Kotlin
// 'out' signals covariance (the interface only produces T)
interface Producer<out T> {
    fun produce(): T
}

// 'in' signals contravariance (the interface only consumes T)
interface Consumer<in T> {
    fun consume(item: T)
}
```

Kotlin 2.4.0 生成的 TypeScript 代码会保留 `in` 和 `out` 关键字：

```TypeScript
// Generated .d.ts
export interface Producer<out T> {
    produce(): T;
}

export interface Consumer<in T> {
    consume(item: T): void;
}
```

### 改进向 JavaScript/TypeScript 导出接口的功能 {id=improved-interface-export-to-javascripttypescript}
<secondary-label ref="js"/>

Kotlin 2.4.0 让向 JavaScript/TypeScript 导出 Kotlin 接口更加方便。

新的 `@JsNoRuntime` 注解可以移除以前实现 Kotlin 接口时必需的元数据，让接口直接映射为普通 TypeScript 接口。这与外部接口现有的默认行为类似。

例如，要在 Kotlin Multiplatform 项目中导出 Kotlin 接口，请在通用代码中用 `@JsNoRuntime` 标注该接口：

```kotlin
// commonMain
import kotlin.js.JsNoRuntime

@JsNoRuntime
expect interface DataProcessor {
    fun process(data: String): Int
}
```

然后在 JS 平台专属源码中提供实际实现：

```kotlin
// jsMain
@JsNoRuntime
actual interface DataProcessor {
    actual fun process(data: String)
}
```

由于移除了实现 Kotlin 接口原先必需的元数据，该接口会映射为普通 TypeScript 接口：

```TypeScript
// Generated .d.ts
export interface DataProcessor {
    process(data: string): void;
}
```

`@JsNoRuntime` 注解仅适用于普通接口，以便 TypeScript 将其视为常规 TypeScript 接口。因此，对这些接口不能执行以下操作：

* 使用 `is` 和 `as` 进行类型检查或转换。
* 使用 [`::class` 语法](js-reflection.md)获取类引用。
* 将接口作为具化类型实参传入。

> 请勿用 `@JsNoRuntime` 标注外部接口，否则编译器会发出警告。
>
{type="note"}

### 放宽导出接口的限制 {id=lifting-restrictions-on-exporting-interfaces}
<primary-label ref="experimental-general"/>

<secondary-label ref="js"/>

Kotlin 2.4.0 改进了 Kotlin 接口的导出方式，让 `@JsExport` 离稳定阶段又近了一步。

现在可以导出带有嵌套类和具名伴生对象的 Kotlin 接口：

```kotlin
@JsExport
interface Identity {
    class Metadata(val tag: String)

    companion object Registry {
        val defaultTag = "GUEST"
    }
}
```

详情请参阅 [`@JsExport` 注解](js-to-kotlin-interop.md#jsexport-annotation)。

## Gradle

Kotlin 2.4.0 完全兼容 Gradle 7.6.3 至 9.5.0。你也可以使用更高版本，直至最新版 Gradle，但可能会遇到弃用警告，部分 Gradle 新功能也可能无法正常工作。Kotlin 2.4.0 还统一了各平台的默认模块名，并将 Kotlin/JVM 的编译器消息写入 Problems API。

### 最低支持的 AGP 版本提高到 8.5.2 {id=minimum-supported-agp-version-bumped-to-852}
<secondary-label ref="gradle"/>

从 Kotlin 2.4.0 起，支持的最低 Android Gradle 插件版本为 8.5.2。

### 统一各平台的模块名 {id=consistent-module-names-across-platforms}
<secondary-label ref="gradle"/>

Kotlin 2.4.0 之前，各平台默认模块名不同，可能导致命名冲突和解析问题。Kotlin 2.4.0 将各平台的默认模块名统一为 `{group}:{project_name}`。

要在 Kotlin/JVM 项目中恢复原来的 JVM 模块名，请在 `build.gradle.kts` 文件中添加以下配置：

```kotlin
kotlin {
    compilerOptions.moduleName(project.name)
}
```

多平台项目请使用以下配置：

```kotlin
kotlin {
    jvm {
        compilerOptions.moduleName(project.name)
    }
}
```

### 将 Kotlin/JVM 编译器消息写入 Problems API {id=compiler-messages-written-to-problems-api-for-kotlin-jvm}
<secondary-label ref="gradle"/>

从 Kotlin 2.2.0 起，Kotlin Gradle 插件（KGP）开始向 [Gradle 的 Problems API](https://docs.gradle.org/current/userguide/reporting_problems.html) 报告诊断信息，让 Gradle 命令行和 IntelliJ IDEA 提供一致的体验。

Kotlin 2.4.0 中，该插件还会将 Kotlin/JVM 的编译器消息写入 Problems API，使其更接近统一提供所有日志和消息的目标。

## Maven

Kotlin 2.4.0 支持 Maven Toolchains，并自动统一 Java 和 JVM 的目标版本，进一步简化了项目配置。

### 自动统一 Java 和 JVM 的目标版本 {id=automatic-alignment-between-java-and-jvm-target-versions}
<secondary-label ref="maven"/>

为简化项目配置并避免兼容性问题，Kotlin Maven 插件现在会根据项目中的 Java 编译器配置自动调整 JVM 目标版本。

这可以确保 Kotlin 和 Java 编译器在 Maven 构建中生成同一版本的字节码，避免 Kotlin 生成的字节码与项目其他部分或预定部署环境不兼容。

启用 `<extensions>` 选项后，无需设置 `kotlin.compiler.jvmTarget` 或 `kotlin.compiler.jdkRelease`。如果两者都未设置，Kotlin Maven 插件会按以下顺序自动确定 JVM 目标版本：

1. 优先使用项目属性或 `maven-compiler-plugin` 配置中指定的 `maven.compiler.release` 版本。

   此时，插件为 Kotlin 编译器同时设置 `jvmTarget` 和 `jdkRelease`，将可用 API 限定在指定的 JDK 版本内。

2. 如果未设置 Maven 的发行版本，则使用 `maven.compiler.target` 指定的版本。该目标版本同样可以在项目属性或 `maven-compiler-plugin` 配置中指定。

   此时，只设置 Kotlin 的 `jvmTarget`，不将 API 限定在特定的 JDK 版本内。

这大幅简化了 Kotlin 项目的配置。`pom.xml` 可以写成这样：

```xml
<properties>
    <maven.compiler.release>17</maven.compiler.release>
    <kotlin.version>%kotlinVersion%</kotlin.version>
</properties>

<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <version>${kotlin.version}</version>
            <extensions>true</extensions>
        </plugin>
    </plugins>
</build>
```

构建时，插件会输出类似以下内容的消息：

```none
[INFO] Using jvmTarget=17 (derived from maven.compiler.release=17)
```

> `<extensions>` 选项只检查项目级属性和 `maven-compiler-plugin` 的全局配置，
> 不检查插件 `<executions>` 部分中的配置。
>
{style="note"}

有关自动配置项目的更多信息，请参阅[文档](maven-configure-project.md#jvm-target-version)。

### 支持 Maven Toolchains {id=support-for-maven-toolchains}
<secondary-label ref="maven"/>

Kotlin 2.4.0 为 Kotlin Maven 插件引入了对 [Maven Toolchains](https://maven.apache.org/guides/mini/guide-using-toolchains.html) 的支持。

这项功能可以帮助管理构建时使用的 JDK 版本。使用 Maven Toolchains，你可以独立于运行 Maven 的 JVM 版本（在 `JAVA_HOME` 中设置），指定编译 Kotlin 时使用的 JDK 版本。只要构建中配置了 `maven-toolchains-plugin`，Kotlin Maven 插件就会像 Maven 编译器插件等其他插件一样，自动采用选定的 JDK 工具链。这样只需配置一套工具链，就能控制构建中所有插件（包括编译 Kotlin 的插件）使用的 JDK：

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-toolchains-plugin</artifactId>
    <version>3.2.0</version>
    <executions>
        <execution>
            <goals>
                <goal>toolchain</goal>
            </goals>
        </execution>
    </executions>
    <configuration>
        <toolchains>
            <jdk>
                <version>21</version>
            </jdk>
        </toolchains>
    </configuration>
</plugin>
```
设置 JDK 版本的不同方式按以下优先级生效：

1. `kotlin-maven-plugin` 配置中的 `jdkHome`。显式设置的 `jdkHome` 始终优先于工具链版本。
2. `maven-toolchains-plugin` 中的 JDK 版本。通过 Maven Toolchains 设置的 JDK 版本会覆盖 `JAVA_HOME` 路径指定的版本。
3. `JAVA_HOME` 指定的路径。

还可以通过插件专属的 `<jdkToolchain>` 选项，直接设置 `kotlin-maven-plugin` 工具链中的 JDK 版本。与 `maven-toolchains-plugin` 不同，此参数只影响 Kotlin 编译，不影响构建中的其他插件。

> 目前，通过 `maven-toolchains-plugin` 指定 JDK 版本不会影响 `kotlin-maven-plugin` 的 `kapt` 和 `test-kapt`
> 目标。作为临时解决方案，可以将 `JAVA_HOME` 指向所需的 JDK 版本。
> 详情请参阅 [KT-79897](https://youtrack.jetbrains.com/issue/KT-79897)。
>
{style="note"}

有关配置 Kotlin Maven 项目的更多信息，请参阅[文档](maven-configure-project.md)。

## 构建工具 API {id=build-tools-api}
<secondary-label ref="bta"/>

Kotlin 2.4.0 对构建工具 API（BTA）进行了多项改进：

* 为大多数 JVM 和通用编译器选项引入类型安全的新抽象。BTA 现在会代替客户端处理这些选项的格式，提供额外的辅助并降低出错风险。这项变更在运行时向后兼容，但可能破坏源码兼容性。
* 增量编译时可以跟踪源码之外的变化，例如改用其他 Kotlin 版本或更改编译器选项。构建系统可以通过 `BaseIncrementalCompilationConfiguration.TRACK_CONFIGURATION_INPUTS` 选项控制此行为。
* 通过 `AbiValidationToolchain` 支持[二进制兼容性验证](gradle-binary-compatibility-validation.md)，让其他构建系统更容易添加这项功能。
* 构建系统可以通过 [`CompilerMessageRenderer`](https://github.com/JetBrains/kotlin/blob/2.4.0/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/CompilerMessageRenderer.kt) 接口和 [`JvmCompilationOperation` 构建器](https://github.com/JetBrains/kotlin/blob/2.4.0/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/jvm/operations/JvmCompilationOperation.kt#L59)自定义编译器消息的显示方式。
* 新增以下选项，用于配置 [Kotlin 守护进程](kotlin-daemon.md)的日志：
  * `LOGS_PATH`：守护进程日志文件的存放目录。
  * `LOGS_FILE_SIZE_LIMIT`：单个日志文件的最大字节数。
  * `LOGS_FILE_COUNT_LIMIT`：最多保留的日志文件数。

  默认限制取决于 Kotlin 编译器版本。若要取消限制，构建工具必须将相应选项设为 `null`。

  构建系统可以在配置[执行策略](https://github.com/JetBrains/kotlin/blob/2.4.0/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/ExecutionPolicy.kt)时设置这些选项：

  ```kotlin
  val executionPolicy = kotlinToolchains.daemonExecutionPolicy {
      set(ExecutionPolicy.WithDaemon.LOGS_PATH, Paths("/var/log/kotlin-daemon"))
      set(ExecutionPolicy.WithDaemon.LOGS_FILE_SIZE_LIMIT, 10_485_760L)
      set(ExecutionPolicy.WithDaemon.LOGS_FILE_COUNT_LIMIT, 10)
  }
  ```

## Kotlin 编译器 {id=kotlin-compiler}

Kotlin 2.4.0 让同一模块内声明的内联函数在 `.klib` 编译期间的行为更加一致。

### 统一 klib 编译期间的模块内函数内联行为 {id=consistent-intra-module-function-inlining-during-klib-compilation}
<secondary-label ref="compiler"/>

此前，不同 Kotlin 平台的[函数内联](inline-functions.md)行为不一致。JetBrains 团队正在各个受支持的平台上统一这一行为，以提供相同的兼容性保障。

Kotlin/JVM 在编译期内联函数。使用 Kotlin/JVM 编译器编译源码时，内联函数的函数体会展开到调用处，因此生成的类文件的字节码中不再包含这些内联函数调用，函数行为在编译时就已确定。

而在 Kotlin/Native、Kotlin/JS 和 Kotlin/Wasm 上，以前将源码编译为 klib 时并不内联函数，只在生成二进制文件时才进行内联。因此，内联函数的行为在编译 `.klib` 时尚未确定，`.klib` 库也无法像 Kotlin/JVM 那样为内联函数提供同等的兼容性保障。

Kotlin 2.4.0 朝统一内联函数行为迈出了第一步，在生成 `.klib` 制品时启用了模块内内联：

```kotlin
// Existing logging.klib library
inline fun logDebug(message: String) {
    println("[DEBUG] $message")
}
```

```kotlin
// Currently compiled App module
inline fun greetUser(name: String) {
    println("Hello, $name!")
}

fun main() {
    logDebug("App started") // Not inlined: declared in another module
    greetUser("Alice")      // Inlined: declared in the same module
}
```

编译为 `.klib` 后，代码大致如下：

```kotlin
// Pseudocode
fun main() {
    logDebug("App started")  // Not inlined, declared in another module
    val tmp0 = "Alice"
    println("Hello, $tmp0!") // Inlined from greetUser()
}
```

这意味着编译 `.klib` 时，只有同一模块中声明的内联函数会在调用处展开。其他内联函数则在生成平台专属二进制文件时才展开。

#### 启用方法 {id=how-to-enable-intra-module-inlining}

从 2.4.0 起，Kotlin/Native、Kotlin/JS 和 Kotlin/Wasm 默认启用模块内内联。

如果遇到意外问题，可以在命令行中使用以下编译器选项停用该功能：

```bash
-Xklib-ir-inliner=disabled
```

下一步是启用跨模块内联，以确保项目中的所有内联函数都以一致的方式展开。此项变更计划在后续 Kotlin 版本中推出，现在就可以通过以下命令行编译器选项试用：

```bash
-Xklib-ir-inliner=full
```

欢迎在 [YouTrack](https://kotl.in/issue) 中提供反馈或报告问题。

### 统一各 Kotlin 编译器对库的部分链接行为 {id=consistent-partial-library-linkage-across-kotlin-compilers}
<secondary-label ref="compiler"/>

Kotlin/Native 和 Kotlin/JS 编译器从 Kotlin 1.9.0 起默认启用库的部分链接，Kotlin/Wasm 则在 Kotlin 2.0.0 中跟进。这让各编译器处理 Kotlin 库链接问题的方式与 Kotlin/JVM 保持一致。

此后，我们没有收到负面反馈，也没发现用户在项目中停用部分链接。因此，从 Kotlin 2.4.0 起，部分链接始终启用，`-Xpartial-linkage` 编译器选项已弃用。

所有 Kotlin 编译器的默认日志级别均为 `SILENT`，编译期间不会报告链接问题。要更改这一行为，请在构建文件中设置 `-Xpartial-linkage-loglevel` 编译器选项：

```kotlin
// build.gradle.kts
kotlin {
    macosX64("native") {
        binaries.executable()

        compilations.configureEach {
            compilerOptions.configure {
                // To report linkage issues with the “info” log level:
                freeCompilerArgs.add("-Xpartial-linkage-loglevel=INFO")

                // To report issues as errors:
                freeCompilerArgs.add("-Xpartial-linkage-loglevel=ERROR")
            }
        }
    }
}
```
{validate="false"}

* `INFO` 以信息级别报告链接问题。
* `WARNING` 在编译期发出警告，并将其写入编译日志。
* `ERROR` 允许在出现链接问题时让编译失败，并将错误写入编译日志。可以用这个选项深入排查链接问题。

如遇问题，请在[问题跟踪系统](https://kotl.in/issue)中报告。

## Kotlin 编译器插件 {id=kotlin-compiler-plugins}

Kotlin 2.4.0 的编译器插件也有重要更新。kapt 插件现在可以排除编译类路径中不必要的注解处理器，Power-assert 插件则通过新的运行时库简化了配置。

### kapt：排除编译类路径中的注解处理器 {id=kapt-exclude-annotation-processors-from-compile-classpath}

Kotlin 2.4.0 支持通过 `includeCompileClasspath` 选项配置注解处理器的发现方式，与 Kotlin Gradle 插件类似。使用这一新选项，可以排除编译类路径中不必要的注解处理器。

请在构建文件中 kapt 插件的 `<execution>` 部分将 `includeCompileClasspath` 设为 `false`：

```xml
<execution>
    <id>kapt</id>
        <goals><goal>kapt</goal></goals>
        <configuration>
            <!-- Add new option -->
            <includeCompileClasspath>false</includeCompileClasspath>
            <sourceDirs>...</sourceDirs>
            <annotationProcessorPaths>...</annotationProcessorPaths>
        </configuration>
</execution>
```

也可以在 `<properties>` 部分通过 `kapt.include.compile.classpath` 进行相同的设置：

```xml
<properties>
    <kapt.include.compile.classpath>false</kapt.include.compile.classpath>
</properties>
```

设置为 `false` 后，kapt 只使用在其配置的 `<annotationProcessorPaths>` 部分列出的注解处理器。

如果未设置 `includeCompileClasspath`，而 kapt 在编译类路径中发现了未在 `<annotationProcessorPaths>` 部分显式声明的注解处理器，就会发出以下弃用警告：

```text
[WARNING] Annotation processors discovery from compile classpath is deprecated. Set 'kapt.include.compile.classpath=false' to disable discovery.
```

有关 kapt 配置的更多信息，请参阅[文档](kapt.md)。

### Power-assert：新增运行时库 {id=power-assert-new-runtime-library}

Kotlin 2.4.0 引入了新的运行时库，让支持 Power-assert 的函数更易于发现和配置。

此前，使用 Power-assert 需要复杂的构建配置，还要遵循函数参数约定。从此版本起，支持 Power-assert 的函数可以通过新运行时库直接接入编译器插件的代码转换流程。

这为插件用户和库作者带来了两项重要改进：

* 新的 `CallExplanation` 数据结构提供调用处的详细信息，方便在断言失败时动态绘制更灵活的图表，也便于集成外部工具。
* 新的 `@PowerAssert` 注解让编译器插件可以直接识别断言函数。这样，你就可以让自己的库开箱即用地支持 Power-assert。

> 可以在我们的[示例集](https://github.com/bnorm/power-assert-examples#power-assert-examples)中试用这些新功能。
>
{style="tip"}

详情请参阅[文档](power-assert.md#use-the-power-assert-plugin)。

## Compose 编译器 {id=compose-compiler}

Kotlin 2.4.0 让 Compose 编译器的增量编译行为更加一致，还推进了多个功能开关的弃用流程。

### 统一内部声明的增量编译行为 {id=consistent-incremental-compilation-for-internal-declarations}
<secondary-label ref="compose-compiler"/>

从 Kotlin 2.4.0 起，Compose 编译器在增量编译时的行为更加一致。现在，跨文件使用的内部类型的稳定性在运行时推断。即使没有重新编译使用这些类的代码，Compose 也能更新推断出的稳定性值。

这可能带来一个副作用：当 `@Composable` 函数使用其他文件中的 `internal` 类作为参数类型时，制品体积可能增大。这是因为稳定性需要在运行时确定，编译器必须同时生成稳定和不稳定两种情况下的执行路径。执行全应用优化的代码压缩工具（如 R8）能够推断并移除不需要的执行路径，从而消除这部分额外开销。

此次更新不影响最终的稳定性判定，因此 `@Composable` 函数的行为保持不变。

### 弃用功能开关 {id=feature-flag-deprecations}
<secondary-label ref="compose-compiler"/>

以下实验性功能现已稳定并默认启用。Kotlin 2.4.0 推进了相应开关的弃用流程：

* `StrongSkipping`、`IntrinsicRemember` 和相关 DSL 属性的弃用级别已提高到 `DeprecationLevel.ERROR`，将在 Kotlin 2.5.0 中移除。
* `OptimizeNonSkippingGroups` 和 `PausableComposition` 现已弃用，计划在 Kotlin 2.6.0 中移除。

## 破坏性变更与弃用项 {id=breaking-changes-and-deprecations}

本节列出重要的破坏性变更与弃用项。完整说明请参阅[兼容性指南](compatibility-guide-24.md)。

* 从 Kotlin 2.4.0 起，编译器不再支持 `-language-version=1.9`，因此也不再支持 K1 编译器。
* Kotlin 2.4.0 简化了 Kotlin Gradle 插件中用于二进制兼容性验证的 DSL，并弃用了其中的部分内容。最新 DSL 见 [Kotlin Gradle 插件中的二进制兼容性验证](gradle-binary-compatibility-validation.md)。
* [已移除通过 `KotlinScriptMojo` Maven 插件执行 Kotlin 脚本的支持](compatibility-guide-22.md#deprecations-to-kotlin-scripting)。

## 文档更新 {id=documentation-updates}
Kotlin 生态系统的文档有以下更新：

* [在 Compose Multiplatform 应用中使用 Liquid Glass](https://kotlinlang.org/docs/multiplatform/ios-liquid-glass.html)。将 iOS 应用从完全由 Compose 驱动的导航迁移到采用 iOS 26 Liquid Glass 样式的原生 SwiftUI 导航。
* [为 KMP 模块添加 Swift 包依赖](https://kotlinlang.org/docs/multiplatform/multiplatform-spm-import.html)。学习如何在 KMP 项目中配置 SwiftPM 依赖。
* [将 Kotlin Multiplatform 项目从 CocoaPods 依赖迁移到 SwiftPM 依赖](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-spm-migration.html)。可以手动迁移，也可以[借助 Junie](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-spm-migration-ai.html) 和 Kotlin AI 技能简化迁移。
* [为 KMP 应用配置 TeamCity](https://kotlinlang.org/docs/multiplatform/configure-teamcity-for-kmp.html)。使用 TeamCity 构建、测试和部署 KMP 应用。
* [Navigation 3 的推荐序列化方案](https://kotlinlang.org/docs/multiplatform/compose-navigation-3.html#recommended-serialization-approaches)。了解如何在 CMP 应用中为 Navigation 3 选择合适的序列化方式。
* [多平台 ViewModel](https://kotlinlang.org/docs/multiplatform/compose-viewmodel.html)。学习如何在多平台项目中配置和使用 ViewModel。
* [使用 Kotlin 进行后端开发](server-overview.md)。探索适用于后端开发的各种框架。
* [使用 Spring Boot 和 Claude 创建任务管理应用](spring-boot-claude.md)。了解 Claude 如何帮助你从头创建 Spring Boot 应用。
* [配置 Maven 项目](maven-configure-project.md)。在现有的 Java Maven 项目或新的 Kotlin Maven 项目中配置 Kotlin 编译。
* [使用 Maven 测试 Kotlin 项目](jvm-test-maven.md)。学习如何用 JUnit 编写测试，并用 Maven 插件运行单元测试和集成测试。
* [在 Kotlin 项目中使用注解处理器](jvm-annotation-processors.md)。在 kapt 和 KSP 之间选择合适的工具，处理后端项目中的注解。
* [Kotlin AI 技能](kotlin-ai-skills.md)。借助智能体技能完成 Kotlin 专属任务。
* [Kotlin 语言服务器](kotlin-lsp.md)。了解 JetBrains 为 Kotlin 提供的官方语言服务器协议（LSP）实现。
* [数字](numbers.md)。了解 Kotlin 的数字类型及其用法。
* [KSP 入门](ksp-quickstart.md)。学习如何为项目添加基于 KSP 的处理器或创建自己的处理器。
* [从 kapt 迁移到 KSP](ksp-kapt-migration.md)。迁移注解处理器，充分利用 Kotlin 的语言特性。
* [Lincheck 概览](lincheck-guide.md)。了解 Lincheck 在 JVM 上测试并发代码的内部原理。
* [Lincheck 入门](lincheck-getting-started.md)。创建项目并用 Lincheck 运行测试。
* [用 Lincheck 测试任意代码](lincheck-testing-arbitrary-code.md)。学习如何使用 Lincheck 测试并发代码。
* [如何用 Lincheck 测试数据结构](lincheck-how-to-test-data-structures.md)。深入了解 Lincheck 测试数据结构的过程。
* [Lincheck 的测试策略](lincheck-testing-strategies.md)。了解模型检查和压力测试两种策略。
* [配置 Lincheck 测试策略](lincheck-testing-strategies-options.md)。探索不同测试策略的配置选项。
* [使用 Dokku 部署 Ktor 应用](https://ktor.io/docs/dokku.html)。了解 Dokku 的部署流程。
