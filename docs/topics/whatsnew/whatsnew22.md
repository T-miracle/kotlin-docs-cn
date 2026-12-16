[//]: # (title: Kotlin 2.2.0 新特性)

<web-summary>阅读 Kotlin 2.2.0 版本说明，了解新的语言特性、Kotlin 多平台、JVM、Native、JS 和 Wasm 更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2025 年 6 月 23 日](releases.md#release-history)_

Kotlin 2.2.0 已发布！本次发布的主要亮点如下：

* **语言**：提供包括[上下文形参](#preview-of-context-parameters)在内的新语言特性预览。
  多项
  [原先处于实验阶段的特性现已稳定](#stable-features-guard-conditions-non-local-break-and-continue-and-multi-dollar-interpolation)，
  例如守卫条件、非局部 break 和 continue，以及多美元符号插值。
* **Kotlin 编译器**：[统一管理编译器警告](#kotlin-compiler-unified-management-of-compiler-warnings)。
* **Kotlin/JVM**：[更改接口函数的默认方法生成方式](#changes-to-default-method-generation-for-interface-functions)。
* **Kotlin/Native**：[LLVM 19 以及跟踪和调整内存消耗的新功能](#kotlin-native)。
* **Kotlin/Wasm**：[独立的 Wasm 目标](#build-infrastructure-for-wasm-target-separated-from-javascript-target)，支持[按项目配置 Binaryen](#per-project-binaryen-configuration)。
* **Kotlin/JS**：[修复为 `@JsPlainObject` 接口生成的 `copy()` 方法](#fix-for-copy-in-jsplainobject-interfaces)。
* **Gradle**：[在 Kotlin Gradle 插件中验证二进制兼容性](#binary-compatibility-validation-included-in-kotlin-gradle-plugin)。
* **标准库**：[Base64 和 HexFormat API 进入稳定阶段](#stable-base64-encoding-and-decoding)。
* **文档**：[Kotlin 文档的重要改进](#documentation-updates)。

你还可以观看以下视频，听 Kotlin 语言演进团队讨论新特性并解答问题：

<video src="https://www.youtube.com/watch?v=jne3923lWtw" title="Kotlin 2.2.0 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

最新版 IntelliJ IDEA 和 Android Studio 已内置支持 2.2.0 的 Kotlin 插件。
你无须更新 IDE 中的 Kotlin 插件，
你只需
在构建脚本中[将 Kotlin 版本](configure-build-for-eap.md#adjust-the-kotlin-version)改为 2.2.0。

详情请参阅[更新到新版本](releases.md#update-to-a-new-kotlin-version)。

## 语言 {id=language}

本次发布[提升了多项特性的稳定性级别](#stable-features-guard-conditions-non-local-break-and-continue-and-multi-dollar-interpolation)。守卫条件、
非局部 `break` 和 `continue`
以及多美元符号插值均已[稳定](components-stability.md#stability-levels-explained)。
此外，多项特性
（例如[上下文形参](#preview-of-context-parameters)和[上下文敏感解析](#preview-of-context-sensitive-resolution)）
已可预览。

### 上下文形参预览 {id=preview-of-context-parameters}
<primary-label ref="experimental-general"/> 

上下文形参允许函数和属性声明
可从周围上下文隐式获取的依赖项。

使用上下文形参后，无须在多次函数调用间手动传递
共享且很少变化的值，例如服务或依赖项。

上下文形参取代了先前称为上下文接收者的实验性功能。从上下文接收者迁移到上下文
形参时，可以使用 IntelliJ IDEA 提供的辅助功能，具体方法见
[博客文章](https://blog.jetbrains.com/kotlin/2025/04/update-on-context-parameters/)。

两者的主要区别在于，上下文形参不会作为接收者引入函数体。因此，
你需要通过上下文形参的名称访问其成员，而使用上下文接收者时，
上下文成员可以隐式访问。

Kotlin 的上下文形参简化了依赖注入，改进了 DSL 设计，并支持限定作用域的操作，
使依赖管理更加方便。更多信息见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/context-parameters/proposals/context-parameters.md)。

#### 如何声明上下文形参 {id=how-to-declare-context-parameters}

可以使用 `context` 关键字为属性和函数声明上下文形参，
关键字后跟形参列表，每个形参的格式为 `name: Type`。以下示例依赖于 `UserService` 接口：

```kotlin
// UserService defines the dependency required in the context 
interface UserService {
    fun log(message: String)
    fun findUserById(id: Int): String
}

// Declares a function with a context parameter
context(users: UserService)
fun outputMessage(message: String) {
    // Uses log from the context
    users.log("Log: $message")
}

// Declares a property with a context parameter
context(users: UserService)
val firstUser: String
    // Uses findUserById from the context    
    get() = users.findUserById(1)
```

可以使用 `_` 作为上下文形参名。此时，编译器仍可以使用形参值进行解析，但在代码块中
无法按名称访问该形参：

```kotlin
// Uses "_" as context parameter name
context(_: UserService)
fun logWelcome() {
    // Finds the appropriate log function from UserService
    outputMessage("Welcome!")
}
```

#### 如何启用上下文形参 {id=how-to-enable-context-parameters}

要在项目中启用上下文形参，请在命令行中使用以下编译器选项：

```Bash
-Xcontext-parameters
```

或将其添加到 Gradle 构建文件的 `compilerOptions {}` 块中：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xcontext-parameters")
    }
}
```

> 同时指定 `-Xcontext-receivers` 和 `-Xcontext-parameters` 编译器选项会导致错误。
>
{style="warning"}

#### 提供反馈 {id=leave-your-feedback}

我们计划在未来的 Kotlin 版本中进一步改进此功能，并将其提升至稳定阶段。
欢迎在我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-10468/Context-Parameters-expanding-extension-receivers-to-work-with-scopes) 中提供反馈。

### 上下文敏感解析预览 {id=preview-of-context-sensitive-resolution}
<primary-label ref="experimental-general"/> 

Kotlin 2.2.0 引入了上下文敏感解析的预览实现。

你可以观看以下视频了解该特性：

<video src="https://www.youtube.com/v/aF8RYQrJI8Q" title="Kotlin 2.2.0 中的上下文敏感解析"/>

以前，即使能从上下文推断出类型，也必须写出枚举项或密封类成员的完整名称。
例如：

```kotlin
enum class Problem {
    CONNECTION, AUTHENTICATION, DATABASE, UNKNOWN
}

fun message(problem: Problem): String = when (problem) {
    Problem.CONNECTION -> "connection"
    Problem.AUTHENTICATION -> "authentication"
    Problem.DATABASE -> "database"
    Problem.UNKNOWN -> "unknown"
}
```

现在，借助上下文敏感解析，你可以在预期类型已知的上下文中省略类型名：

```kotlin
enum class Problem {
    CONNECTION, AUTHENTICATION, DATABASE, UNKNOWN
}

// Resolves enum entries based on the known type of problem
fun message(problem: Problem): String = when (problem) {
    CONNECTION -> "connection"
    AUTHENTICATION -> "authentication"
    DATABASE -> "database"
    UNKNOWN -> "unknown"
}
```

编译器会根据上下文中的类型信息解析出正确的成员。这些信息包括但不限于：

* `when` 表达式的主体
* 显式指定的返回类型
* 声明的变量类型
* 类型检查（`is`）和类型转换（`as`）
* 密封类层次结构中的已知类型
* 声明的形参类型

> 上下文敏感解析不适用于函数、带有形参的属性或带有接收者的扩展属性。
>
{style="note"}

要在项目中试用上下文敏感解析，请在命令行中使用以下编译器选项：

```bash
-Xcontext-sensitive-resolution
```

或将其添加到 Gradle 构建文件的 `compilerOptions {}` 块中：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xcontext-sensitive-resolution")
    }
}
```

我们计划在未来的 Kotlin 版本中进一步改进此功能并将其提升至稳定阶段。欢迎通过我们的
问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-16768/Context-sensitive-resolution) 提供反馈。

### 注解使用处目标的新功能预览 {id=preview-of-features-for-annotation-use-site-targets}
<primary-label ref="experimental-general"/>

Kotlin 2.2.0 引入了两项新功能，让注解使用处目标的使用更加方便。

#### 属性的 `@all` 元目标 {id=all-meta-target-for-properties}
<primary-label ref="experimental-general"/>

Kotlin 允许将注解应用于声明的特定部分，这些部分称为[使用处目标](annotations.md#annotation-use-site-targets)。
不过，逐个为目标添加注解既繁琐又容易出错：

```kotlin
data class User(
    val username: String,

    @param:Email      // Constructor parameter
    @field:Email      // Backing field
    @get:Email        // Getter method
    @property:Email   // Kotlin property reference
    val email: String,
) {
    @field:Email
    @get:Email
    @property:Email
    val secondaryEmail: String? = null
}
```

为了简化操作，Kotlin 为属性引入了新的 `@all` 元目标。
它告诉编译器将注解应用于属性的所有相关部分。
使用 `@all` 时，编译器会尝试将注解应用于以下目标：

* **`param`**：构造函数形参，前提是该属性在主构造函数中声明。

* **`property`**：Kotlin 属性本身。

* **`field`**：幕后字段（如果存在）。

* **`get`**：getter 方法。

* **`setparam`**：setter 方法的形参，前提是该属性定义为 `var`。

* **`RECORD_COMPONENT`**：如果类标有 `@JvmRecord`，注解会应用于 [Java 记录组件](#improved-support-for-annotating-jvm-records)。这与 Java 处理记录组件注解的方式一致。

编译器只会将注解应用于给定属性具有的目标。

在以下示例中，`@Email` 注解应用于每个属性的所有相关目标：

```kotlin
data class User(
    val username: String,

    // Applies @Email to param, property, field,
    // get, and setparam (if var)
    @all:Email val email: String,
) {
    // Applies @Email to property, field, and get
    // (no param since it's not in the constructor)
    @all:Email val secondaryEmail: String? = null
}
```

无论属性位于主构造函数内部还是外部，都可以使用 `@all` 元目标。不过，
不能将 `@all` 元目标与[多个注解](https://kotlinlang.org/spec/syntax-and-grammar.html#grammar-rule-annotation)一起使用。

此功能简化了语法，确保了行为一致，并改善了与 Java 记录的互操作性。

要在项目中启用 `@all` 元目标，请在命令行中使用以下编译器选项：

```Bash
-Xannotation-target-all
```

或将其添加到 Gradle 构建文件的 `compilerOptions {}` 块中：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xannotation-target-all")
    }
}
```

此功能处于预览阶段。如遇问题，请通过我们的问题跟踪器 [YouTrack](https://kotl.in/issue) 报告。
有关 `@all` 元目标的更多信息，请参阅这份 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/annotation-target-in-properties.md)。

#### 注解使用处目标的新默认规则 {id=new-defaulting-rules-for-use-site-annotation-targets}
<primary-label ref="experimental-general"/>

Kotlin 2.2.0 引入了将注解传播到形参、字段和属性的新默认规则。
此前，注解默认只应用于 `param`、`property` 或 `field` 中的一个目标。
现在的默认行为更符合对注解的预期。

如果有多个适用目标，则按以下规则选择一个或多个：

* 如果构造函数形参目标（`param`）适用，则选用它。
* 如果属性目标（`property`）适用，则选用它。
* 如果字段目标（`field`）适用而 `property` 不适用，则选用 `field`。

如果有多个目标，但 `param`、`property` 和 `field` 均不适用，则使用该注解会报错。

要启用此功能，请在 Gradle 构建文件的 `compilerOptions {}` 块中添加以下选项：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xannotation-default-target=param-property")
    }
}
```

或在命令行中向编译器传递以下实参：

```Bash
-Xannotation-default-target=param-property
```

如需沿用旧行为，可以采用以下方式：

* 在特定位置显式指定所需的目标，例如将 `@Annotation` 改为 `@param:Annotation`。
* 若要在整个项目中沿用旧行为，请在 Gradle 构建文件中使用以下标志：

    ```kotlin
    // build.gradle.kts
    kotlin {
        compilerOptions {
            freeCompilerArgs.add("-Xannotation-default-target=first-only")
        }
    }
    ```

此功能处于预览阶段。如遇问题，请通过我们的问题跟踪器 [YouTrack](https://kotl.in/issue) 报告。
有关注解使用处目标新默认规则的更多信息，请参阅这份 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/annotation-target-in-properties.md)。

### 支持嵌套类型别名 {id=support-for-nested-type-aliases}
<primary-label ref="beta"/>

Kotlin 2.2.0 支持在其他声明内部定义类型别名。

你可以观看以下视频了解该特性：

<video src="https://www.youtube.com/v/1W6d45IOwWk" title="Kotlin 2.2.0 中的嵌套类型别名"/>

以前，只能在 Kotlin 文件的顶层声明[类型别名](type-aliases.md)。
这意味着即使是内部使用或特定领域的类型别名，
也必须放在使用它们的类之外。

从 2.2.0 开始，可以在其他声明内部定义类型别名，只要它们
不捕获外部类的类型形参：

```kotlin
class Dijkstra {
    typealias VisitedNodes = Set<Node>

    private fun step(visited: VisitedNodes, ...) = ...
}
```

嵌套类型别名还受到一些额外限制，例如不能引用外部类的类型形参。完整规则见[文档](type-aliases.md#nested-type-aliases)。

嵌套类型别名增强了封装性，减少了包级声明，
并简化了内部实现，让代码更清晰、更易维护。

#### 如何启用嵌套类型别名 {id=how-to-enable-nested-type-aliases}

要在项目中启用嵌套类型别名，请在命令行中使用以下编译器选项：

```bash
-Xnested-type-aliases
```

或将其添加到 Gradle 构建文件的 `compilerOptions {}` 块中：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xnested-type-aliases")
    }
}
```

#### 提供反馈 {id=share-your-feedback}

嵌套类型别名目前处于 [Beta 阶段](components-stability.md#stability-levels-explained)。如有问题，请通过
我们的问题跟踪器 [YouTrack](https://kotl.in/issue) 报告。有关该特性的更多信息，
请参阅这份 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/nested-typealias.md)。

### 稳定特性：守卫条件、非局部 `break` 和 `continue` 以及多美元符号插值 {id=stable-features-guard-conditions-non-local-break-and-continue-and-multi-dollar-interpolation}

Kotlin 2.1.0 引入了多项新语言特性的预览版本。
在本次发布中，以下语言特性已进入
[稳定阶段](components-stability.md#stability-levels-explained)：

* [带主体的 `when` 中的守卫条件](control-flow.md#guard-conditions-in-when-expressions)
* [非局部 `break` 和 `continue`](inline-functions.md#break-and-continue)
* [多美元符号插值：改进字符串字面量中 `$` 的处理方式](strings.md#multi-dollar-string-interpolation)

[查看 Kotlin 语言设计特性和提案的完整列表](kotlin-language-features-and-proposals.md)。

## Kotlin 编译器统一管理编译器警告 {id=kotlin-compiler-unified-management-of-compiler-warnings}
<primary-label ref="experimental-general"/>

Kotlin 2.2.0 引入了新的编译器选项 `-Xwarning-level`，让你可以用统一的方式管理
Kotlin 项目中的编译器警告。

此前，只能针对整个模块应用通用规则，例如通过
`-nowarn` 关闭所有警告、通过 `-Werror` 将所有警告升级为编译错误，或通过 `-Wextra` 启用额外的编译器检查。
如果要针对某个警告单独调整规则，唯一的选择是使用 `-Xsuppress-warning` 选项。

使用新选项后，你可以用一致的方式覆盖通用规则，并排除特定诊断。

### 如何应用 {id=how-to-apply}

新的编译器选项采用以下语法：

```bash
-Xwarning-level=DIAGNOSTIC_NAME:(error|warning|disabled)
```

* `error`：将指定的警告升级为错误。
* `warning`：发出警告，默认启用。
* `disabled`：在整个模块中完全抑制指定的警告。

请注意，新的编译器选项只能配置_警告_的严重级别。

### 使用场景 {id=use-cases}

使用新选项后，可以将通用规则与特定规则结合起来，更精细地控制项目中的警告报告方式。
请根据需要选择以下场景：

#### 抑制警告 {id=suppress-warnings}

| 命令 | 说明 |
|---------------------------------------------------|--------------------------------------------------------|
| [`-nowarn`](compiler-reference.md#nowarn) | 抑制编译期间的所有警告。 |
| `-Xwarning-level=DIAGNOSTIC_NAME:disabled` | 仅抑制指定的警告。 |
| `-nowarn -Xwarning-level=DIAGNOSTIC_NAME:warning` | 抑制除指定警告之外的所有警告。 |

#### 将警告升级为错误 {id=raise-warnings-to-errors}

| 命令 | 说明 |
|---------------------------------------------------|--------------------------------------------------------------|
| [`-Werror`](compiler-reference.md#werror) | 将所有警告升级为编译错误。 |
| `-Xwarning-level=DIAGNOSTIC_NAME:error` | 仅将指定的警告升级为错误。 |
| `-Werror -Xwarning-level=DIAGNOSTIC_NAME:warning` | 将除指定警告之外的所有警告升级为错误。 |

#### 启用额外的编译器警告 {id=enable-additional-compiler-warnings}

| 命令 | 说明 |
|----------------------------------------------------|------------------------------------------------------------------------------------------------------|
| [`-Wextra`](compiler-reference.md#wextra) | 启用所有额外的声明、表达式和类型检查，检测到相应情况时发出警告。 |
| `-Xwarning-level=DIAGNOSTIC_NAME:warning` | 仅启用指定的额外编译器检查。 |
| `-Wextra -Xwarning-level=DIAGNOSTIC_NAME:disabled` | 启用除指定检查之外的所有额外检查。 |

#### 警告列表 {id=warning-lists}

如果有许多警告需要从通用规则中排除，可以通过 [`@argfile`](compiler-reference.md#argfile) 将它们列在单独的文件中。

### 提供反馈 {id=leave-feedback}

新的编译器选项仍处于[实验阶段](components-stability.md#stability-levels-explained)。如遇问题，
请通过我们的问题跟踪器 [YouTrack](https://kotl.in/issue) 报告。

## Kotlin/JVM

Kotlin 2.2.0 为 JVM 带来了多项更新。编译器现在支持 Java 24 字节码，并更改了
接口函数的默认方法生成方式。此版本还简化了对 Kotlin 元数据中注解的处理，
改进了内联值类与 Java 的互操作性，并增强了对 JVM 记录注解的支持。

### 更改接口函数的默认方法生成方式 {id=changes-to-default-method-generation-for-interface-functions}

从 Kotlin 2.2.0 开始，除非另行配置，否则接口中声明的函数会编译为 JVM 默认方法。
这一变更会影响带有实现的 Kotlin 接口函数编译为字节码的方式。

此行为由新的稳定版编译器选项 `-jvm-default` 控制，该选项取代了已弃用的 `-Xjvm-default` 选项。

可以使用以下值控制 `-jvm-default` 选项的行为：

* `enable`（默认）：在接口中生成默认实现，在子类
   和 `DefaultImpls` 类中包含桥接函数。要与旧版 Kotlin 保持二进制兼容，请使用此模式。
* `no-compatibility`：仅在接口中生成默认实现。此模式跳过兼容性桥接函数
   和 `DefaultImpls` 类，适合新代码。
* `disable`：禁用接口中的默认实现。只生成桥接函数和 `DefaultImpls` 类，
   与 Kotlin 2.2.0 之前的行为一致。

要配置 `-jvm-default` 编译器选项，请在 Gradle Kotlin DSL 中设置 `jvmDefault` 属性：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        jvmDefault = JvmDefaultMode.NO_COMPATIBILITY
    }
}
```

### 支持读写 Kotlin 元数据中的注解 {id=support-for-reading-and-writing-annotations-in-kotlin-metadata}
<primary-label ref="experimental-general"/>

以前，需要使用反射或字节码分析从已编译的 JVM 类文件中读取注解，再
按签名手动将注解与元数据条目匹配。
这一过程容易出错，处理重载函数时尤其如此。

在 Kotlin 2.2.0 中，[](metadata-jvm.md) 新增了读取 Kotlin 元数据中存储的注解的功能。

要将注解写入编译后文件的元数据，请添加以下编译器选项：

```kotlin
-Xannotations-in-metadata
```

也可以将其添加到 Gradle 构建文件的 `compilerOptions {}` 块中：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xannotations-in-metadata")
    }
}
```

启用此选项后，Kotlin 编译器会在生成 JVM 字节码的同时将注解写入元数据，
以便 `kotlin-metadata-jvm` 库访问。

该库提供了以下用于访问注解的 API：

* `KmClass.annotations`
* `KmFunction.annotations`
* `KmProperty.annotations`
* `KmConstructor.annotations`
* `KmPropertyAccessorAttributes.annotations`
* `KmValueParameter.annotations`
* `KmFunction.extensionReceiverAnnotations`
* `KmProperty.extensionReceiverAnnotations`
* `KmProperty.backingFieldAnnotations`
* `KmProperty.delegateFieldAnnotations`
* `KmEnumEntry.annotations`

这些 API 处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请使用 `@OptIn(ExperimentalAnnotationsInMetadata::class)` 注解。

以下示例展示了如何从 Kotlin 元数据中读取注解：

```kotlin
@file:OptIn(ExperimentalAnnotationsInMetadata::class)

import kotlin.metadata.ExperimentalAnnotationsInMetadata
import kotlin.metadata.jvm.KotlinClassMetadata

annotation class Label(val value: String)

@Label("Message class")
class Message

fun main() {
    val metadata = Message::class.java.getAnnotation(Metadata::class.java)
    val kmClass = (KotlinClassMetadata.readStrict(metadata) as KotlinClassMetadata.Class).kmClass
    println(kmClass.annotations)
    // [@Label(value = StringValue("Message class"))]
}
```

> 如果项目使用了 `kotlin-metadata-jvm` 库，建议测试并更新代码以支持注解。
> 否则，当未来的 Kotlin 版本[默认启用](https://youtrack.jetbrains.com/issue/KT-75736)元数据中的注解后，项目可能会
> 生成无效或不完整的元数据。
>
> 如遇问题，请通过[问题跟踪器](https://youtrack.jetbrains.com/issue/KT-31857)报告。
>
{style="warning"}

### 改进内联值类与 Java 的互操作性 {id=improved-java-interop-with-inline-value-classes}
<primary-label ref="experimental-general"/>

Kotlin 2.2.0 引入了实验性注解 [`@JvmExposeBoxed`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.jvm/-jvm-expose-boxed/)，简化了从 Java 使用[内联值类](inline-classes.md)的过程。

你可以观看以下视频了解该特性：

<video src="https://www.youtube.com/v/KSvq7jHr1lo" title="在 Kotlin 2.2.0 中向 Java 公开内联值类"/>

默认情况下，Kotlin 编译内联值类时会采用**未装箱表示**。这种表示性能更好，但通常很难
从 Java 中使用，甚至无法使用。例如：

```kotlin
@JvmInline value class PositiveInt(val number: Int) {
    init { require(number >= 0) }
}
```

在这种情况下，由于该类未装箱，Java 没有可调用的构造函数。Java 也无法
触发 `init` 块来确保 `number` 为正数。

为类添加 `@JvmExposeBoxed` 注解后，Kotlin 会生成 Java 可以直接调用的公开构造函数，
确保 `init` 块也能执行。

可在类、构造函数或函数级别应用 `@JvmExposeBoxed` 注解，精细控制
向 Java 公开的内容。

例如，在以下代码中，Java **无法**访问扩展函数 `.timesTwoBoxed()`：

```kotlin
@JvmInline
value class MyInt(val value: Int)

fun MyInt.timesTwoBoxed(): MyInt = MyInt(this.value * 2)
```

要在 Java 代码中创建 `MyInt` 类的实例并调用 `.timesTwoBoxed()` 函数，
请为类和函数都添加 `@JvmExposeBoxed` 注解：

```kotlin
@JvmExposeBoxed
@JvmInline
value class MyInt(val value: Int)

@JvmExposeBoxed
fun MyInt.timesTwoBoxed(): MyInt = MyInt(this.value * 2)
```

添加这些注解后，Kotlin 编译器会为 `MyInt` 类生成 Java 可访问的构造函数，并为扩展函数生成
一个使用值类装箱形式的重载。这样，以下 Java 代码就能成功运行：

```java
MyInt input = new MyInt(5);
MyInt output = ExampleKt.timesTwoBoxed(input);
```

如果不想为内联值类中要公开的每个部分逐一添加注解，也可以
将这一行为应用于整个模块。为此，请在编译模块时使用 `-Xjvm-expose-boxed` 选项。
启用该选项的效果相当于为模块中的所有声明添加 `@JvmExposeBoxed` 注解。

新注解不会改变 Kotlin 在内部编译或使用值类的方式，已经编译的代码
仍然有效。它只为改善 Java 互操作性增添了新能力，不影响使用值类的 Kotlin 代码的性能。

如果库作者希望公开成员函数的装箱变体，并接收装箱的返回类型，
就可以使用 `@JvmExposeBoxed` 注解。这样无须在内联值类（高效，但仅限 Kotlin）
和数据类（兼容 Java，但始终装箱）之间取舍。

如需进一步了解 `@JvmExposeBoxed` 注解的工作原理及其解决的问题，
请参阅这份 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/jvm-expose-boxed/proposals/jvm-expose-boxed.md)。

### 改进对 JVM 记录注解的支持 {id=improved-support-for-annotating-jvm-records}

Kotlin 从 1.5.0 开始支持 [JVM 记录](jvm-records.md)。Kotlin 2.2.0 改进了对
记录组件上注解的处理，特别是与 Java 的 [`RECORD_COMPONENT`](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/annotation/ElementType.html#RECORD_COMPONENT) 目标有关的部分。

首先，如果要将 `RECORD_COMPONENT` 用作注解目标，必须手动添加 Kotlin
（`@Target`）和 Java 的注解，因为 Kotlin 的 `@Target` 注解不支持 `RECORD_COMPONENT`。例如：

```kotlin
@Target(AnnotationTarget.CLASS, AnnotationTarget.PROPERTY)
@java.lang.annotation.Target(ElementType.CLASS, ElementType.RECORD_COMPONENT)
annotation class exampleClass
```

手动维护两份列表容易出错，因此从 Kotlin 2.2.0 开始，如果 Kotlin 与
Java 的目标不匹配，编译器会发出警告。例如，如果 Java 目标列表遗漏了 `ElementType.CLASS`，编译器会报告：

```
Incompatible annotation targets: Java target 'CLASS' missing, corresponding to Kotlin targets 'CLASS'.
```

其次，Kotlin 与 Java 在记录中的注解传播行为不同。在 Java 中，
记录组件上的注解会自动应用到幕后字段、getter 和构造函数形参。
Kotlin 默认不会这样做，但现在可以使用 [`@all:` 使用处目标](#all-meta-target-for-properties)获得相同的行为。

例如：

```kotlin
@JvmRecord
data class Person(val name: String, @all:Positive val age: Int)
```

同时使用 `@JvmRecord` 和 `@all:` 时，Kotlin 现在会执行以下操作：

* 将注解传播到属性、幕后字段、构造函数形参和 getter。
* 如果注解支持 Java 的 `RECORD_COMPONENT` 目标，还会将其应用于记录组件。

## Kotlin/Native {id=kotlin-native}

从 2.2.0 开始，Kotlin/Native 使用 LLVM 19。此版本还带来了多项用于
跟踪和调整内存消耗的实验性功能。

### 按对象分配内存 {id=per-object-memory-allocation}
<primary-label ref="experimental-opt-in"/>

Kotlin/Native 的[内存分配器](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/runtime/src/alloc/custom/README.md)
现在可以按对象预留内存。在某些情况下，这有助于满足严格的内存限制，
或降低应用启动时的内存消耗。

此功能旨在取代 `-Xallocator=std` 编译器选项。该选项会改用系统内存分配器
替代默认分配器。现在，无须切换内存分配器，即可禁用缓冲（分页分配）。

此功能目前处于[实验阶段](components-stability.md#stability-levels-explained)。
要启用此功能，请在 `gradle.properties` 文件中设置以下选项：

```none
kotlin.native.binary.pagedAllocator=false
```

如遇问题，请通过我们的问题跟踪器 [YouTrack](https://kotl.in/issue) 报告。

### 运行时支持 Latin-1 编码的字符串 {id=support-for-latin-1-encoded-strings-at-runtime}
<primary-label ref="experimental-opt-in"/>

与 [JVM](https://openjdk.org/jeps/254) 类似，Kotlin 现在支持 Latin-1 编码的字符串。这有助于
减小应用二进制文件的体积，并调整内存消耗。

默认情况下，Kotlin 使用 UTF-16 编码存储字符串，每个字符占两个字节。
有时，这会导致字符串在二进制文件中占用的空间是源码中的两倍，
读取简单 ASCII 文件所需的内存也可能达到该文件磁盘占用空间的两倍。

[Latin-1（ISO 8859-1）](https://en.wikipedia.org/wiki/ISO/IEC_8859-1)编码只需一个字节就能表示
前 256 个 Unicode 字符中的任意一个。启用 Latin-1 支持后，只要字符串中的所有字符都在其范围内，
就使用 Latin-1 编码存储。否则，使用默认的 UTF-16 编码。

#### 如何启用 Latin-1 支持 {id=how-to-enable-latin-1-support}

此功能目前处于[实验阶段](components-stability.md#stability-levels-explained)。
要启用此功能，请在 `gradle.properties` 文件中设置以下选项：

```none
kotlin.native.binary.latin1Strings=true
```
#### 已知问题 {id=known-issues}

在此功能的实验阶段，cinterop 扩展函数 [`String.pin`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/pin.html)、[`String.usePinned`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/use-pinned.html) 和 [`String.refTo`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/ref-to.html) 的效率会有所降低。每次调用都可能触发字符串自动转换为 UTF-16。

Kotlin 团队非常感谢 Google 的同事，特别是 [Sonya Valchuk](https://github.com/pyos)，
感谢他们实现了这一功能。

有关 Kotlin 内存消耗的更多信息，请参阅[文档](native-memory-manager.md#memory-consumption)。

### 改进 Apple 平台的内存消耗跟踪 {id=improved-tracking-of-memory-consumption-on-apple-platforms}

从 Kotlin 2.2.0 开始，Kotlin 代码分配的内存会带上标记，帮助你在 Apple 平台上调试内存问题。

分析应用内存占用过高的问题时，现在可以确定 Kotlin 代码预留了多少内存。
Kotlin 占用的内存带有标识符，可以通过 Xcode Instruments 中的 VM Tracker 等工具跟踪。

此功能默认启用，但仅在使用 Kotlin/Native 默认内存分配器且_同时_满足
以下条件时可用：

* **已启用标记**。内存必须带有有效的标识符。Apple 建议使用 240 至 255 之间的数字，
  默认值为 246。

  如果设置 Gradle 属性 `kotlin.native.binary.mmapTag=0`，则会禁用标记。

* **通过 mmap 分配内存**。分配器必须使用 `mmap` 系统调用将文件映射到内存。

  如果设置 Gradle 属性 `kotlin.native.binary.disableMmap=true`，默认分配器将改用 `malloc`，不再使用 `mmap`。

* **已启用分页**。必须启用分页分配（缓冲）。

  如果设置 Gradle 属性 [`kotlin.native.binary.pagedAllocator=false`](#per-object-memory-allocation)，则会改为
  按对象预留内存。

有关 Kotlin 内存消耗的更多信息，请参阅[文档](native-memory-manager.md#memory-consumption)。

### LLVM 从 16 更新至 19 {id=llvm-update-from-16-to-19}

在 Kotlin 2.2.0 中，我们将 LLVM 从版本 16 更新到了 19。
新版本包含性能改进、错误修复和安全更新。

此次更新应该不会影响你的代码。如遇问题，请通过[问题跟踪器](http://kotl.in/issue)报告。

### 弃用 Windows 7 目标 {id=windows-7-target-deprecated}

从 Kotlin 2.2.0 开始，支持的最低 Windows 版本从 Windows 7 提高到 Windows 10。由于
Microsoft 在 2025 年 1 月停止支持 Windows 7，我们也决定弃用这一旧目标。

更多信息见 [](native-target-support.md)。

## Kotlin/Wasm

在此版本中，[Wasm 目标的构建基础设施已与 JavaScript 目标分离](#build-infrastructure-for-wasm-target-separated-from-javascript-target)。此外，你现在可以
[按项目或模块配置 Binaryen 工具](#per-project-binaryen-configuration)。

### 将 Wasm 目标的构建基础设施与 JavaScript 目标分离 {id=build-infrastructure-for-wasm-target-separated-from-javascript-target}

此前，`wasmJs` 目标和 `js` 目标共用基础设施。因此，两个目标都使用同一
目录（`build/js`），并共用相同的 npm 任务和配置。

现在，`wasmJs` 目标的基础设施独立于 `js` 目标，
因而可以将 Wasm 的任务和类型与 JavaScript 的区分开来，分别进行配置。

此外，与 Wasm 相关的项目文件和 npm 依赖项现在存储在独立的 `build/wasm` 目录中。

我们为 Wasm 新增了与 npm 相关的任务，原有的 JavaScript 任务现在专用于 JavaScript：

| **Wasm 任务** | **JavaScript 任务** |
|------------------------|----------------------|
| `kotlinWasmNpmInstall` | `kotlinNpmInstall`   |
| `wasmRootPackageJson`  | `rootPackageJson`    |

同样，我们也添加了 Wasm 专用的声明：

| **Wasm 声明** | **JavaScript 声明** |
|---------------------------|-----------------------------|
| `WasmNodeJsRootPlugin`    | `NodeJsRootPlugin`          |
| `WasmNodeJsPlugin`        | `NodeJsPlugin`              |
| `WasmYarnPlugin`          | `YarnPlugin`                |
| `WasmNodeJsRootExtension` | `NodeJsRootExtension`       |
| `WasmNodeJsEnvSpec`       | `NodeJsEnvSpec`             |
| `WasmYarnRootEnvSpec`     | `YarnRootEnvSpec`           |

现在，你可以独立于 JavaScript 目标来处理 Wasm 目标，配置过程更加简单。

此变更默认启用，无须额外设置。

### 按项目配置 Binaryen {id=per-project-binaryen-configuration}

以前，Kotlin/Wasm 中用于[优化生产构建](whatsnew20.md#optimized-production-builds-by-default-using-binaryen)的 Binaryen 工具
只需在根项目中配置一次。

现在，可以按项目或模块配置 Binaryen 工具。这项变更符合 Gradle 最佳实践，
也能更好地支持[项目隔离](https://docs.gradle.org/current/userguide/isolated_projects.html)等功能，
从而提升复杂构建的性能和可靠性。

如有需要，现在还可以为不同模块配置不同版本的 Binaryen。

此功能默认启用。不过，如果你有自定义的 Binaryen 配置，
现在需要将其应用到各个项目，不能只在根项目中配置。

## Kotlin/JS

本次发布改进了 [`@JsPlainObject` 接口的 `copy()` 函数](#fix-for-copy-in-jsplainobject-interfaces)、
[带有 `@JsModule` 注解的文件中的类型别名](#support-for-type-aliases-in-files-with-jsmodule-annotation)等 Kotlin/JS 功能。

### 修复 `@JsPlainObject` 接口中的 `copy()` {id=fix-for-copy-in-jsplainobject-interfaces}

Kotlin/JS 的实验性插件 `js-plain-objects` 为标有 `@JsPlainObject` 的接口引入了 `copy()` 函数。
你可以使用 `copy()` 函数操作对象。

但是，最初的 `copy()` 实现与继承不兼容，
这导致 `@JsPlainObject` 接口扩展其他接口时出现问题。

为避免对普通对象施加限制，`copy()` 函数已从对象本身移至其伴生对象：

```kotlin
@JsPlainObject
external interface User {
    val name: String
    val age: Int
}

fun main() {
    val user = User(name = "SomeUser", age = 21)
    // This syntax is not valid anymore
    val copy = user.copy(age = 35)      
    // This is the correct syntax
    val copy = User.copy(user, age = 35)
}
```

此变更解决了继承层次结构中的冲突，消除了歧义。
从 Kotlin 2.2.0 开始，此变更默认启用。

### 支持在带有 `@JsModule` 注解的文件中声明类型别名 {id=support-for-type-aliases-in-files-with-jsmodule-annotation}

以前，使用 `@JsModule` 注解从 JavaScript 模块导入声明的文件
只能包含外部声明，因此不能在这类文件中声明 `typealias`。

从 Kotlin 2.2.0 开始，可以在标有 `@JsModule` 的文件中声明类型别名：

```kotlin
@file:JsModule("somepackage")
package somepackage
typealias SomeClass = Any
```

此变更减少了 Kotlin/JS 互操作的一项限制，未来版本还计划进行更多改进。

在带有 `@JsModule` 的文件中使用类型别名的功能默认启用。

### 多平台 `expect` 声明支持 `@JsExport` {id=support-for-jsexport-in-multiplatform-expect-declarations}

以前，在 Kotlin 多平台项目中使用 [`expect/actual` 机制](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)时，
无法将 `@JsExport` 注解用于公共代码中的 `expect` 声明。

从此版本开始，可以直接将 `@JsExport` 应用于 `expect` 声明：

```kotlin
// commonMain

// Produced error, but now works correctly 
@JsExport
expect class WindowManager {
    fun close()
}

@JsExport
fun acceptWindowManager(manager: WindowManager) {
    ...
}

// jsMain

@JsExport
actual class WindowManager {
    fun close() {
        window.close()
    }
}
```

你还必须为 JavaScript 源码集中对应的 `actual` 实现添加 `@JsExport` 注解，
且该实现只能使用可导出的类型。

此修复让 `commonMain` 中定义的共享代码可以正确导出到 JavaScript。现在，你可以直接向
JavaScript 用户公开多平台代码，无须手动变通。

此变更默认启用。

### 支持将 `@JsExport` 用于 `Promise<Unit>` 类型 {id=ability-to-use-jsexport-with-the-promise-unit-type}

此前，尝试使用 `@JsExport` 注解导出返回 `Promise<Unit>` 类型的函数时，
Kotlin 编译器会报错。

`Promise<Int>` 等返回类型可以正常使用，但使用 `Promise<Unit>` 会触发“类型不可导出”的警告，
即使该类型能够正确映射为 TypeScript 中的 `Promise<void>`。

此限制已移除。以下代码现在可以顺利编译：

```kotlin
// Worked correctly before
@JsExport
fun fooInt(): Promise<Int> = GlobalScope.promise {
    delay(100)
    return@promise 42
}

// Produced error, but now works correctly
@JsExport
fun fooUnit(): Promise<Unit> = GlobalScope.promise {
    delay(100)
}
```

此变更移除了 Kotlin/JS 互操作模型中一项不必要的限制。该修复默认启用。

## Gradle

Kotlin 2.2.0 与 Gradle 7.6.3 至 8.14 完全兼容。你也可以使用更高版本的 Gradle，直至最新
版本。不过，这样做可能会触发弃用警告，且某些新的 Gradle 功能可能无法正常工作。

在此版本中，Kotlin Gradle 插件对诊断功能进行了多项改进。
该插件还实验性集成了[二进制兼容性验证](#binary-compatibility-validation-included-in-kotlin-gradle-plugin)，让库开发更加方便。

### Kotlin Gradle 插件集成二进制兼容性验证 {id=binary-compatibility-validation-included-in-kotlin-gradle-plugin}
<primary-label ref="experimental-general"/>

为了方便检查库的不同版本之间的二进制兼容性，我们正在尝试将
[二进制兼容性验证器](https://github.com/Kotlin/binary-compatibility-validator)的功能移入 Kotlin Gradle 插件（KGP）。
可以在练习项目中试用此功能，但目前还不建议在生产环境中使用。

在实验阶段，我们会继续维护原有的[二进制兼容性验证器](https://github.com/Kotlin/binary-compatibility-validator)。

Kotlin 库支持两种二进制格式，即 JVM 类文件和 `klib`。由于这两种格式互不兼容，
KGP 会分别处理它们。

要启用二进制兼容性验证功能，请在 `build.gradle.kts` 文件的 `kotlin{}` 块中添加以下内容：

```kotlin
// build.gradle.kts
kotlin {
    @OptIn(org.jetbrains.kotlin.gradle.dsl.abi.ExperimentalAbiValidation::class)
    abiValidation {
        // Use the set() function to ensure compatibility with older Gradle versions
        enabled.set(true)
    }
}
```

如果项目中有多个模块需要检查二进制兼容性，请分别在每个
模块中配置该功能。每个模块都可以有自己的自定义配置。

启用后，运行 Gradle 任务 `checkLegacyAbi` 检查二进制兼容性问题。可以在
IntelliJ IDEA 中运行该任务，也可以在项目目录中通过命令行执行：

```kotlin
./gradlew checkLegacyAbi
```

该任务从当前代码生成应用二进制接口（ABI）转储，并保存为 UTF-8 文本文件。
然后将新转储与上一发布版本的转储进行比较。如果发现任何差异，
便将其报告为错误。检查错误后，如果你认为这些变更可以接受，就可以运行
Gradle 任务 `updateLegacyAbi` 来更新作为基准的 ABI 转储。

#### 筛选类 {id=filter-classes}

此功能允许筛选 ABI 转储中的类。可以按完整类名、部分类名、
类上的注解或注解的部分名称显式包含或排除相应的类。

例如，以下示例排除了 `com.company` 包中的所有类：

```kotlin
// build.gradle.kts
kotlin {
    @OptIn(org.jetbrains.kotlin.gradle.dsl.abi.ExperimentalAbiValidation::class)
    abiValidation {
        filters.excluded.byNames.add("com.company.**")
    }
}
```

有关如何配置二进制兼容性验证器的更多信息，请参阅 [KGP API 参考](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.dsl.abi/)。

#### 多平台项目的限制 {id=multiplatform-limitations}

在多平台项目中，如果主机无法为所有目标执行交叉编译，KGP 会尝试检查
其他目标的 ABI 转储，推断不受支持目标的 ABI 变更。如果之后切换到**能够**
编译所有目标的主机，这样做有助于避免验证误报。

可以更改这一默认行为，让 KGP 不再为不受支持的目标推断 ABI 变更。为此，
请在 `build.gradle.kts` 文件中添加以下内容：

```kotlin
// build.gradle.kts
kotlin {
    @OptIn(org.jetbrains.kotlin.gradle.dsl.abi.ExperimentalAbiValidation::class)
    abiValidation {
        klib {
            keepUnsupportedTargets = false
        }
    }
}
```

不过，如果项目包含不受支持的目标，运行 `checkLegacyAbi` 任务就会失败，因为该任务
无法创建 ABI 转储。如果你宁可让检查失败，也不愿由于从其他目标推断 ABI 变更
而漏掉不兼容的变更，可以选择这种行为。

### Kotlin Gradle 插件支持在控制台输出富文本 {id=support-for-rich-output-in-console-for-kotlin-gradle-plugin}

在 Kotlin 2.2.0 中，Gradle 构建期间的控制台输出支持颜色等丰富格式，
让报告的诊断信息更易阅读和理解。

此功能适用于 Linux 和 macOS 上受支持的终端模拟器，我们也在开发 Windows 支持。

![Gradle 控制台](gradle-console-rich-output.png){width=600}

此功能默认启用。如需更改默认设置，请在 `gradle.properties` 文件中添加以下 Gradle 属性：

```
org.gradle.console=plain
```

有关此属性及其选项的更多信息，请参阅 Gradle 文档中的[自定义日志格式](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:command_line_customizing_log_format)。

### KGP 诊断集成 Problems API {id=integration-of-problems-api-within-kgp-diagnostics}

以前，Kotlin Gradle 插件（KGP）只能以纯文本形式向控制台或日志输出警告和错误等诊断信息。

从 2.2.0 开始，KGP 新增了另一种报告机制，即使用 [Gradle 的 Problems API](https://docs.gradle.org/current/kotlin-dsl/gradle/org.gradle.api.problems/index.html)，
在构建过程中以标准化方式报告内容丰富、结构清晰的问题信息。

现在，KGP 诊断更易阅读，在 Gradle CLI 和 IntelliJ IDEA 等不同界面中的显示也更一致。

从 Gradle 8.6 开始，此集成默认启用。
由于 API 仍在演进，建议使用最新版本的 Gradle 以获得最新改进。

### KGP 兼容 `--warning-mode` {id=kgp-compatibility-with-warning-mode}

以前，Kotlin Gradle 插件（KGP）使用固定的严重级别报告问题，
因此 Gradle 的 [`--warning-mode` 命令行选项](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:command_line_warnings)不会影响 KGP 显示错误的方式。

现在，KGP 诊断兼容 `--warning-mode` 选项，提供了更灵活的控制方式。例如，
可以将所有警告转换为错误，也可以完全禁用警告。

有了此变更，KGP 诊断会根据所选的警告模式调整输出：

* 设置 `--warning-mode=fail` 时，级别为 `Severity.Warning` 的诊断将提升至 `Severity.Error`。
* 设置 `--warning-mode=none` 时，不记录级别为 `Severity.Warning` 的诊断。

从 2.2.0 开始，此行为默认启用。

要忽略 `--warning-mode` 选项，请在 `gradle.properties` 文件中设置以下 Gradle 属性：

```
kotlin.internal.diagnostics.ignoreWarningMode=true
```

## 新的实验性构建工具 API {id=new-experimental-build-tools-api}
<primary-label ref="experimental-general"/>

Kotlin 可与 Gradle、Maven、Amper 等多种构建系统配合使用。不过，要在每个系统中集成 Kotlin，
支持增量编译以及与 Kotlin 编译器插件、
守护进程和 Kotlin 多平台的兼容性等全部功能，需要投入大量精力。

为简化这一过程，Kotlin 2.2.0 引入了新的实验性构建工具 API（BTA）。BTA 是一套通用 API，
在构建系统和 Kotlin 编译器生态系统之间提供抽象层。这样，每个
构建系统只需支持一个 BTA 入口。

目前，BTA 仅支持 Kotlin/JVM。JetBrains 的 Kotlin 团队已在 Kotlin Gradle 插件
（KGP）和 `kotlin-maven-plugin` 中使用它。你可以通过这些插件试用 BTA，但该 API 尚不适合
在自己的构建工具集成中广泛使用。如果对 BTA 提案感兴趣，或想提供反馈，
请参阅这份 [KEEP 提案](https://github.com/Kotlin/KEEP/issues/421)。

在不同工具中试用 BTA 的方法如下：

* KGP：在 `gradle.properties` 文件中添加以下属性：

```kotlin
kotlin.compiler.runViaBuildToolsApi=true
```   

* Maven：默认启用，无须任何操作。

目前，BTA 尚未给 Maven 插件带来直接好处，但它为更快地交付新功能奠定了基础，
例如[支持 Kotlin 守护进程](https://youtrack.jetbrains.com/issue/KT-77587/Maven-Introduce-Kotlin-daemon-support-and-make-it-enabled-by-default)和[将增量编译提升至稳定阶段](https://youtrack.jetbrains.com/issue/KT-77086/Stabilize-incremental-compilation-in-Maven)。

对 KGP 而言，使用 BTA 已经带来了以下好处：

* [改进进程内编译器执行策略](#improved-in-process-compiler-execution-strategy)
* [更灵活地配置与 Kotlin 插件版本不同的编译器版本](#flexibility-to-configure-different-compiler-versions-from-kotlin)

### 改进进程内编译器执行策略 {id=improved-in-process-compiler-execution-strategy}

KGP 支持三种 [Kotlin 编译器执行策略](compiler-execution-strategy.md)。
其中，进程内（in process）策略会在
Gradle 守护进程中运行编译器，以前不支持增量编译。

现在，借助 BTA，进程内策略**已支持**增量编译。要使用该策略，请在
`gradle.properties` 文件中添加以下属性：

```kotlin
kotlin.compiler.execution.strategy=in-process
```

### 灵活配置与 Kotlin 插件版本不同的编译器版本 {id=flexibility-to-configure-different-compiler-versions-from-kotlin}

有时，你可能希望在代码中使用新版 Kotlin 编译器，同时保留旧版
KGP，例如在仍需处理构建脚本中弃用项的同时试用新语言特性。或者，
你可能想更新 KGP 版本，同时保留旧版 Kotlin 编译器。

BTA 使这些做法成为可能。以下是在 `build.gradle.kts` 文件中的配置方式：

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.buildtools.api.ExperimentalBuildToolsApi
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins { 
    kotlin("jvm") version "2.2.0"
}

group = "org.jetbrains.example"
version = "1.0-SNAPSHOT"

repositories { 
    mavenCentral()
}

kotlin { 
    jvmToolchain(8)
    @OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class) 
    compilerVersion.set("2.1.21") // Different version than 2.2.0
}

```

BTA 支持将 KGP 与之前三个大版本及之后一个大版本的 Kotlin 编译器搭配使用。
例如，KGP 2.2.0 支持 Kotlin 编译器 2.1.x、2.0.x 和 1.9.25。
KGP 2.2.0 还兼容未来发布的 Kotlin 编译器 2.2.x 和 2.3.x 版本。

不过，请注意，将不同版本的编译器与编译器插件配合使用可能导致 Kotlin 编译器
抛出异常。Kotlin 团队计划在未来版本中解决这类问题。

欢迎通过这些插件试用 BTA，并在 [KGP](https://youtrack.jetbrains.com/issue/KT-56574) 和 [Maven 插件](https://youtrack.jetbrains.com/issue/KT-73012)各自的 YouTrack 专项问题中提供反馈。

## 标准库 {id=standard-library}

在 Kotlin 2.2.0 中，[`Base64` API](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/) 和 [`HexFormat` API](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/-hex-format/) 均已进入[稳定阶段](components-stability.md#stability-levels-explained)。

### Base64 编码和解码进入稳定阶段 {id=stable-base64-encoding-and-decoding}

Kotlin 1.8.20 引入了[对 Base64 编码和解码的实验性支持](whatsnew1820.md#support-for-base64-encoding)。
在 Kotlin 2.2.0 中，[Base64 API](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/) 已经[稳定](components-stability.md#stability-levels-explained)，
包含四种编码方案，其中 `Base64.Pem` 是本次发布新增的方案：

* [`Base64.Default`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/-default/) 使用标准的 [Base64 编码方案](https://www.rfc-editor.org/rfc/rfc4648#section-4)。

  > `Base64.Default` 是 `Base64` 类的伴生对象。
  > 因此，可以使用 `Base64.encode()` 和 `Base64.decode()` 调用其函数，无须写成 `Base64.Default.encode()` 和 `Base64.Default.decode()`。
  >
  {style="tip"}

* [`Base64.UrlSafe`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/-default/-url-safe.html) 使用[适用于 URL 和文件名](https://www.rfc-editor.org/rfc/rfc4648#section-5)的安全编码方案。
* [`Base64.Mime`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/-default/-mime.html) 使用 [MIME](https://www.rfc-editor.org/rfc/rfc2045#section-6.8)
  编码方案，编码时每 76 个字符插入一个换行符，解码时跳过非法字符。
* `Base64.Pem` 的编码方式与 `Base64.Mime` 类似，但每行最多 64 个字符。

可以使用 Base64 API 将二进制数据编码为 Base64 字符串，再将其解码为字节。

例如：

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

在 JVM 上，可以使用 `.encodingWith()` 和 `.decodingWith()` 扩展函数，通过输入流和输出流进行 Base64 编解码：

```kotlin
import kotlin.io.encoding.*
import java.io.ByteArrayOutputStream

fun main() {
    val output = ByteArrayOutputStream()
    val base64Output = output.encodingWith(Base64.Default)

    base64Output.use { stream ->
        stream.write("Hello World!!".encodeToByteArray()) 
    }

    println(output.toString())
    // SGVsbG8gV29ybGQhIQ==
}
```

### 使用 `HexFormat` API 解析和格式化十六进制数据的功能进入稳定阶段 {id=stable-hexadecimal-parsing-and-formatting-with-the-hexformat-api}

[`HexFormat` API](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/-hex-format/) 在 [Kotlin 1.9.0](whatsnew19.md#new-hexformat-class-to-format-and-parse-hexadecimals) 中引入，现在已进入[稳定阶段](components-stability.md#stability-levels-explained)。
可以用它在数值与十六进制字符串之间转换。

例如：

```kotlin
fun main() {
    //sampleStart
    println(93.toHexString())
    //sampleEnd
}
```
{kotlin-runnable="true"}

更多信息见[用于格式化和解析十六进制数据的新 HexFormat 类](whatsnew19.md#new-hexformat-class-to-format-and-parse-hexadecimals)。

## Compose 编译器 {id=compose-compiler}

本次发布的 Compose 编译器支持可组合函数引用，并更改了多个功能标志的默认值。

### 支持 `@Composable` 函数引用 {id=support-for-composable-function-references}

从 Kotlin 2.2.0 开始，Compose 编译器支持声明和使用可组合函数引用：

```kotlin
val content: @Composable (String) -> Unit = ::Text

@Composable fun App() {
    content("My App")
}
```

可组合函数引用与可组合 lambda 对象的运行时行为略有不同。具体而言，
可组合 lambda 表达式通过继承 `ComposableLambda` 类更精细地控制跳过行为。函数引用需要实现 `KCallable` 接口，因此无法应用同样的优化。

### 默认启用 `PausableComposition` 功能标志 {id=pausablecomposition-feature-flag-enabled-by-default}

从 Kotlin 2.2.0 开始，默认启用 `PausableComposition` 功能标志。该标志会调整
Compose 编译器为可重启函数生成的代码，允许运行时强制执行跳过操作，从而
通过逐个跳过函数来暂停组合。这样可以将耗时较长的组合分散到多个帧中，
未来版本的预取功能将使用这一机制。

要禁用此功能标志，请在 Gradle 配置中添加以下内容：

```kotlin
// build.gradle.kts
composeCompiler {
    featureFlag = setOf(ComposeFeatureFlag.PausableComposition.disabled())
}
```

### 默认启用 `OptimizeNonSkippingGroups` 功能标志 {id=optimizenonskippinggroups-feature-flag-enabled-by-default}

从 Kotlin 2.2.0 开始，默认启用 `OptimizeNonSkippingGroups` 功能标志。此优化
通过移除为不可跳过的可组合函数生成的分组调用来提高运行时性能。
这一改动应不会导致可观察到的运行时行为变化。

如遇问题，可以禁用该功能标志，验证问题是否由此变更引起。
请通过 [Jetpack Compose 问题跟踪器](https://issuetracker.google.com/issues/new?component=610764&template=1424126)报告问题。

要禁用 `OptimizeNonSkippingGroups` 标志，请在 Gradle 配置中添加以下内容：

```kotlin
composeCompiler {
    featureFlag = setOf(ComposeFeatureFlag.OptimizeNonSkippingGroups.disabled())
}
```

### 已弃用的功能标志 {id=deprecated-feature-flags}

`StrongSkipping` 和 `IntrinsicRemember` 功能标志现已弃用，将在未来版本中移除。
如果你因遇到问题而不得不禁用这些功能标志，请通过 [Jetpack Compose 问题跟踪器](https://issuetracker.google.com/issues/new?component=610764&template=1424126)报告。

## 破坏性变更和弃用项 {id=breaking-changes-and-deprecations}

本节介绍值得关注的破坏性变更和弃用项。请参阅[兼容性指南](compatibility-guide-22.md)，
了解本次发布中所有破坏性变更和弃用项的完整情况。

* 从 Kotlin 2.2.0 开始，编译器[不再支持 `-language-version=1.6` 或 `-language-version=1.7`](compatibility-guide-22.md#drop-support-in-language-version-for-1-6-and-1-7)。
  1.8 之前的语言特性集不再受支持，但语言本身仍完全向后兼容 Kotlin 1.0。
* 已弃用对 Ant 构建系统的支持。Kotlin 对 Ant 的支持已长期
  处于非活跃开发状态，且由于用户较少，未计划继续维护。
  我们计划在 2.3.0 中移除 Ant 支持。
* Kotlin 2.2.0 将 [Gradle 中 `kotlinOptions{}` 块的弃用级别提升为错误](compatibility-guide-22.md#deprecate-kotlinoptions-dsl)。
  请改用 `compilerOptions{}` 块。有关更新构建脚本的指南，请参阅[从 `kotlinOptions{}` 迁移到 `compilerOptions{}`](gradle-compiler-options.md#migrate-from-kotlinoptions-to-compileroptions)。
* Kotlin 脚本仍是 Kotlin 生态系统的重要组成部分，不过，为了改善使用体验，我们正将工作重点放在
  自定义脚本、`gradle.kts` 和 `main.kts` 脚本等特定场景上。
  详情见更新后的[博客文章](https://blog.jetbrains.com/kotlin/2024/11/state-of-kotlin-scripting-2024/)。因此，Kotlin 2.2.0 弃用对以下功能的支持：
  * REPL
  * JSR-223：由于此 [JSR](https://jcp.org/en/jsr/detail?id=223) 已处于**已撤回**状态，JSR-223
    实现仍可在语言版本 1.9 下使用，但未来不会迁移到 K2 编译器。
  * `KotlinScriptMojo` Maven 插件：该插件的使用者较少。继续使用时，编译器会发出警告。
* 在 Kotlin 2.2.0 中，[`setSource()`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compile-tool/set-source.html#) 函数在 [`KotlinCompileTool`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compile-tool/#) 中的行为已从追加源文件改为[替换已配置的源文件](compatibility-guide-22.md#correct-setsource-function-in-kotlincompiletool-to-replace-sources)。
  如果想保留现有源文件并添加新的源文件，请使用 [`source()`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compile-tool/source.html#) 函数。
* `BaseKapt` 的 [`annotationProcessorOptionProviders`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-base-kapt/annotation-processor-option-providers.html#) 类型已[从 `MutableList<Any>` 改为 `MutableList<CommandLineArgumentProvider>`](compatibility-guide-22.md#deprecate-basekapt-annotationprocessoroptionproviders-property)。如果代码将整个列表作为单个元素添加，请将 `add()` 函数替换为 `addAll()` 函数。
* 旧版 Kotlin/JS 后端使用的死代码消除（DCE）工具弃用后，
  Kotlin Gradle 插件现在已移除其余与 DCE 相关的 DSL：
  * `org.jetbrains.kotlin.gradle.dsl.KotlinJsDce` 接口
  * `org.jetbrains.kotlin.gradle.targets.js.dsl.KotlinJsBrowserDsl.dceTask(body: Action<KotlinJsDce>)` 函数
  * `org.jetbrains.kotlin.gradle.dsl.KotlinJsDceCompilerToolOptions` 接口
  * `org.jetbrains.kotlin.gradle.dsl.KotlinJsDceOptions` 接口

  当前的 [JS IR 编译器](js-ir-compiler.md)内置 DCE 支持，可以使用 [`@JsExport`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/-js-export/) 注解指定执行 DCE 时要保留的 Kotlin 函数和类。

* 已弃用的 `kotlin-android-extensions` 插件在 [Kotlin 2.2.0 中已移除](compatibility-guide-22.md#deprecate-kotlin-android-extensions-plugin)。
  请改用 `kotlin-parcelize` 插件生成 `Parcelable` 实现，使用 Android Jetpack 的[视图绑定](https://developer.android.com/topic/libraries/view-binding)替代合成视图。
* 实验性 `kotlinArtifacts` API 在 [Kotlin 2.2.0 中已弃用](compatibility-guide-22.md#deprecate-kotlinartifacts-api)。
  请使用 Kotlin Gradle 插件现有的 DSL [构建最终原生二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)。如果这些功能无法满足迁移需求，请在[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-74953)下留言。
* 自 Kotlin 1.9.0 起已弃用的 `KotlinCompilation.source` 现已[从 Kotlin Gradle 插件中移除](compatibility-guide-22.md#deprecate-kotlincompilation-source-api)。
* 实验性公共化模式的参数在 [Kotlin 2.2.0 中已弃用](compatibility-guide-22.md#deprecate-commonization-parameters)。
  请清除公共化缓存，删除无效的编译构件。
* 已弃用的 `konanVersion` 属性现已[从 `CInteropProcess` 任务中移除](compatibility-guide-22.md#deprecate-konanversion-in-cinteropprocess)。
  请改用 `CInteropProcess.kotlinNativeVersion`。
* 使用已弃用的 `destinationDir` 属性现在会[导致错误](compatibility-guide-22.md#deprecate-destinationdir-in-cinteropprocess)。
  请改用 `CInteropProcess.destinationDirectory.set()`。

## 文档更新 {id=documentation-updates}

本次发布带来了多项重要的文档变更，包括将 Kotlin 多平台文档迁移到 [KMP 门户](https://kotlinlang.org/docs/multiplatform/get-started.html)。

此外，我们创建了新页面和教程，并改版了现有内容。

### 新增和改版的教程 {id=new-and-revamped-tutorials}

* [Kotlin 进阶之旅](kotlin-tour-welcome.md)带你进一步学习 Kotlin，了解何时使用扩展函数、接口、类等。
* [构建使用 Spring AI 的 Kotlin 应用](spring-ai-guide.md)介绍了如何创建使用 OpenAI 和向量数据库回答问题的 Kotlin 应用。
* [](jvm-create-project-with-spring-boot.md) 介绍了如何使用 IntelliJ IDEA 的 **New Project** 向导创建基于 Gradle 的 Spring Boot 项目。
* [Kotlin 与 C 映射教程系列](mapping-primitive-data-types-from-c.md)介绍了 Kotlin 和 C 中各种类型与语言结构之间的映射。
* [使用 C 互操作和 libcurl 创建应用](native-app-with-c-and-libcurl.md)介绍了如何借助 libcurl C 库创建可原生运行的简单 HTTP 客户端。
* [创建 Kotlin 多平台库](https://kotlinlang.org/docs/multiplatform/create-kotlin-multiplatform-library.html)介绍了如何使用 IntelliJ IDEA 创建并发布多平台库。
* [使用 Ktor 和 Kotlin 多平台构建全栈应用](https://ktor.io/docs/full-stack-development-with-kotlin-multiplatform.html)教程现在改用 IntelliJ IDEA 取代 Fleet，并使用 Material 3 和最新版本的 Ktor 与 Kotlin。
* [管理 Compose 多平台应用的本地资源环境](https://kotlinlang.org/docs/multiplatform/compose-resource-environment.html)介绍了如何管理应用内主题、语言等资源环境。

### 新增和改版的页面 {id=new-and-revamped-pages}

* [Kotlin 与 AI 概览](kotlin-ai-apps-development-overview.md)介绍了使用 Kotlin 开发 AI 应用的能力。
* [Dokka 迁移指南](https://kotlinlang.org/docs/dokka-migration.html)介绍了如何迁移到 Dokka Gradle 插件 v2。
* [](metadata-jvm.md) 介绍了如何读取、修改和生成面向 JVM 编译的 Kotlin 类的元数据。
* [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)通过教程和示例项目介绍了如何设置环境、添加 Pod 依赖项，或将 Kotlin 项目用作 CocoaPod 依赖项。
* 为支持 Compose 多平台 iOS 稳定版而新增的页面包括：
    * [导航](https://kotlinlang.org/docs/multiplatform/compose-navigation.html)，尤其是[深层链接](https://kotlinlang.org/docs/multiplatform/compose-navigation-deep-links.html)。
    * [在 Compose 中实现布局](https://kotlinlang.org/docs/multiplatform/compose-layout.html)。
    * [字符串本地化](https://kotlinlang.org/docs/multiplatform/compose-localize-strings.html)及其他国际化页面，例如对从右到左（RTL）语言的支持。
* [Compose 热重载](https://kotlinlang.org/docs/multiplatform/compose-hot-reload.html)介绍了如何在桌面目标中使用 Compose 热重载，以及如何将其添加到现有项目。
* [Exposed 迁移](https://www.jetbrains.com/help/exposed/migrations.html)介绍了 Exposed 为管理数据库架构变更提供的工具。

## 如何更新到 Kotlin 2.2.0 {id=how-to-update-to-kotlin-220}

IntelliJ IDEA 和 Android Studio 均内置了 Kotlin 插件。

要更新到新版 Kotlin，请在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)
改为 2.2.0。
