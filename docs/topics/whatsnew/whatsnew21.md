[//]: # (title: Kotlin 2.1.0 新特性)

<web-summary>阅读 Kotlin 2.1.0 版本说明，了解新的语言特性、Kotlin 多平台、JVM、Native、JS 和 Wasm 更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2024 年 11 月 27 日](releases.md#release-history)_

Kotlin 2.1.0 已发布！本次发布的主要亮点如下：

* **语言新特性预览**：[带主体的 `when` 中的守卫条件](#guard-conditions-in-when-with-a-subject)、
  [非局部 `break` 和 `continue`](#non-local-break-and-continue)，以及[多美元符号字符串插值](#multi-dollar-string-interpolation)。
* **K2 编译器更新**：[更灵活的编译器检查](#extra-compiler-checks)和[改进的 kapt 实现](#improved-k2-kapt-implementation)。
* **Kotlin 多平台**：引入了 [Swift 导出的基本支持](#basic-support-for-swift-export)、
  [用于配置编译器选项的稳定版 Gradle DSL](#new-gradle-dsl-for-compiler-options-in-multiplatform-projects-promoted-to-stable) 等。
* **Kotlin/Native**：[改进了对 `iosArm64` 的支持](#iosarm64-promoted-to-tier-1)等。
* **Kotlin/Wasm**：多项更新，包括[支持增量编译](#support-for-incremental-compilation)。
* **Gradle 支持**：[改善了与新版 Gradle 和 Android Gradle 插件的兼容性](#gradle-improvements)，
  并[更新了 Kotlin Gradle 插件 API](#new-api-for-kotlin-gradle-plugin-extensions)。
* **文档**：[Kotlin 文档的重要改进](#documentation-updates)。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

最新版 IntelliJ IDEA 和 Android Studio 已内置支持 2.1.0 的 Kotlin 插件。
你无须更新 IDE 中的 Kotlin 插件，
你只需将构建脚本中的 Kotlin 版本改为 2.1.0。

详情请参阅[更新到新版 Kotlin](releases.md#update-to-a-new-kotlin-version)。

## 语言 {id=language}

在发布采用 K2 编译器的 Kotlin 2.0.0 后，JetBrains 团队将重点转向通过新特性改进语言。
本次发布对语言设计进行了多项改进。

以下特性已可预览，欢迎试用并提供反馈：

* [带主体的 `when` 中的守卫条件](#guard-conditions-in-when-with-a-subject)
* [非局部 `break` 和 `continue`](#non-local-break-and-continue)
* [多美元符号插值：改进字符串字面量中 `$` 的处理方式](#multi-dollar-string-interpolation)

> 在最新版 IntelliJ IDEA 2024.3 中启用 K2 模式后，IDE 即可支持以上所有特性。
>
> 更多信息见 [IntelliJ IDEA 2024.3 博客文章](https://blog.jetbrains.com/idea/2024/11/intellij-idea-2024-3/)。
>
{style="tip"}

[查看 Kotlin 语言设计特性和提案的完整列表](kotlin-language-features-and-proposals.md)。

本次发布还包含以下语言更新：

* [](#support-for-requiring-opt-in-to-extend-apis)
* [](#improved-overload-resolution-for-functions-with-generic-types)
* [](#improved-exhaustiveness-checks-for-when-expressions-with-sealed-classes)

### 带主体的 when 中的守卫条件 {id=guard-conditions-in-when-with-a-subject}

> 此特性处于[预览阶段](kotlin-evolution-principles.md#pre-stable-features)，
> 需要选择加入（详见下文）。
> 
> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-71140) 上提供反馈。
>
{style="warning"}

从 2.1.0 开始，你可以在带主体的 `when` 表达式或语句中使用守卫条件。

守卫条件允许为 `when` 表达式的分支指定多个条件，
使复杂的控制流更加清晰、简洁，并减少代码嵌套。

要为分支添加守卫条件，请将其放在主条件之后，并用 `if` 分隔：

```kotlin
sealed interface Animal {
    data class Cat(val mouseHunter: Boolean) : Animal {
        fun feedCat() {}
    }

    data class Dog(val breed: String) : Animal {
        fun feedDog() {}
    }
}

fun feedAnimal(animal: Animal) {
    when (animal) {
        // Branch with only the primary condition. Calls `feedDog()` when `animal` is `Dog`
        is Animal.Dog -> animal.feedDog()
        // Branch with both primary and guard conditions. Calls `feedCat()` when `animal` is `Cat` and is not `mouseHunter`
        is Animal.Cat if !animal.mouseHunter -> animal.feedCat()
        // Prints "Unknown animal" if none of the above conditions match
        else -> println("Unknown animal")
    }
}
```

在同一个 `when` 表达式中，可以混合使用带守卫条件和不带守卫条件的分支。
对于带守卫条件的分支，仅当主条件和守卫条件均为 `true` 时才会执行分支中的代码。
如果主条件不匹配，就不会对守卫条件求值。
此外，守卫条件也支持 `else if`。

要在项目中启用守卫条件，请在命令行使用以下编译器选项：

```bash
kotlinc -Xwhen-guards main.kt
```

或将其添加到 Gradle 构建文件的 `compilerOptions {}` 块中：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xwhen-guards")
    }
}
```

### 非局部 break 和 continue {id=non-local-break-and-continue}

> 此特性处于[预览阶段](kotlin-evolution-principles.md#pre-stable-features)，
> 需要选择加入（详见下文）。
> 
> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-1436) 上提供反馈。
>
{style="warning"}

Kotlin 2.1.0 还提供了另一项期待已久的功能预览，即非局部 `break` 和 `continue`。
这项功能让内联函数作用域中的控制流更加灵活，并减少了项目中的样板代码。

此前，你只能使用非局部返回。
现在，Kotlin 也支持非局部使用 `break` 和 `continue` [跳转表达式](returns.md)。
这意味着在循环内调用内联函数时，可以在作为实参传入的 lambda 表达式中使用它们：

```kotlin
fun processList(elements: List<Int>): Boolean {
    for (element in elements) {
        val variable = element.nullableMethod() ?: run {
            log.warning("Element is null or invalid, continuing...")
            continue
        }
        if (variable == 0) return true // If variable is zero, return true
    }
    return false
}
```

要在项目中试用此功能，请在命令行中使用编译器选项 `-Xnon-local-break-continue`：

```bash
kotlinc -Xnon-local-break-continue main.kt
```

或将其添加到 Gradle 构建文件的 `compilerOptions {}` 块中：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xnon-local-break-continue")
    }
}
```

我们计划在未来的 Kotlin 版本中将此特性提升到稳定阶段。
如果在使用非局部 `break` 和 `continue` 时遇到问题，
请通过[问题跟踪器](https://youtrack.jetbrains.com/issue/KT-1436)报告。

### 多美元符号字符串插值 {id=multi-dollar-string-interpolation}

> 此特性处于[预览阶段](kotlin-evolution-principles.md#pre-stable-features)，
> 需要选择加入（详见下文）。
> 
> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-2425) 上提供反馈。
>
{style="warning"}

Kotlin 2.1.0 引入了多美元符号字符串插值，
改进了字符串字面量中美元符号（`$`）的处理方式。
对于需要使用多个美元符号的场景，
例如模板引擎、JSON Schema 或其他数据格式，这项功能尤其有用。

Kotlin 的字符串插值使用单个美元符号。
然而，在金融数据和模板系统中，经常需要在字符串中保留美元符号本身，
此前必须使用 `${'$'}` 等写法。
启用多美元符号插值后，可以指定触发插值所需的美元符号数量，
数量不足时，美元符号会被当作普通字符处理。

以下示例展示了如何生成以 `$` 标识占位符的 JSON Schema 多行字符串：

```kotlin
val KClass<*>.jsonSchema : String
    get() = $$"""
    {
      "$schema": "https://json-schema.org/draft/2020-12/schema",
      "$id": "https://example.com/product.schema.json",
      "$dynamicAnchor": "meta"
      "title": "$${simpleName ?: qualifiedName ?: "unknown"}",
      "type": "object"
    }
    """
```

在此示例中，开头的 `$$` 表示需要**两个美元符号**（`$$`）才能触发插值。
这样可以防止 `$schema`、`$id` 和 `$dynamicAnchor` 被解释为插值标记。

当系统使用美元符号标识占位符时，这种做法尤其有用。

要启用此功能，请在命令行中使用以下编译器选项：

```bash
kotlinc -Xmulti-dollar-interpolation main.kt
```

也可以更新 Gradle 构建文件中的 `compilerOptions {}` 块：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xmulti-dollar-interpolation")
    }
}
```

如果现有代码已经使用单个美元符号进行标准字符串插值，则无须修改。
当字符串需要包含美元符号本身时，可以使用 `$$`。

### 支持要求用户在扩展 API 前选择加入 {id=support-for-requiring-opt-in-to-extend-apis}

Kotlin 2.1.0 引入了 [`@SubclassOptInRequired`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-subclass-opt-in-required/) 注解，
允许库作者要求用户在实现实验性接口或继承实验性类之前显式选择加入。

有些库 API 已足够稳定，可以使用，但将来可能会新增抽象函数，
因此从继承的角度看还不稳定。此时就可以使用这项功能。

要为 API 元素添加选择加入要求，请使用 `@SubclassOptInRequired`
注解，并传入对注解类的引用：

```kotlin
@RequiresOptIn(
level = RequiresOptIn.Level.WARNING,
message = "Interfaces in this library are experimental"
)
annotation class UnstableApi()

@SubclassOptInRequired(UnstableApi::class)
interface CoreLibraryApi
```

在此示例中，用户必须先选择加入，才能实现 `CoreLibraryApi` 接口。
可以按如下方式选择加入：

```kotlin
@OptIn(UnstableApi::class)
interface MyImplementation: CoreLibraryApi
```

> 使用 `@SubclassOptInRequired` 注解要求选择加入时，
> 该要求不会传播到任何[内部类或嵌套类](nested-classes.md)。
>
{style="note"}

想了解如何在实际 API 中使用 `@SubclassOptInRequired` 注解，
可以查看 `kotlinx.coroutines` 库中的 [`SharedFlow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-shared-flow/)
接口。

### 改进泛型函数的重载解析 {id=improved-overload-resolution-for-functions-with-generic-types}

此前，如果函数有多个重载，其中一些在某个位置的值形参是泛型类型，
另一些在相同位置使用函数类型，重载解析的行为有时会不一致。

具体表现为成员函数和扩展函数的重载解析结果可能不同。
例如：

```kotlin
class KeyValueStore<K, V> {
    fun store(key: K, value: V) {} // 1
    fun store(key: K, lazyValue: () -> V) {} // 2
}

fun <K, V> KeyValueStore<K, V>.storeExtension(key: K, value: V) {} // 1 
fun <K, V> KeyValueStore<K, V>.storeExtension(key: K, lazyValue: () -> V) {} // 2

fun test(kvs: KeyValueStore<String, Int>) {
    // Member functions
    kvs.store("", 1)    // Resolves to 1
    kvs.store("") { 1 } // Resolves to 2

    // Extension functions
    kvs.storeExtension("", 1)    // Resolves to 1
    kvs.storeExtension("") { 1 } // Doesn't resolve
}
```

在此示例中，`KeyValueStore` 类的 `store()` 函数有两个重载。
一个重载接受类型为 `K` 和 `V` 的泛型形参，
另一个重载接受返回泛型类型 `V` 的 lambda 表达式。
类似地，扩展函数 `storeExtension()` 也有两个重载。

调用 `store()` 函数时，无论是否传入 lambda 表达式，
编译器都能正确解析重载。
然而，调用扩展函数 `storeExtension()` 并传入 lambda 表达式时，
编译器却错误地认为两个重载都适用，因此未能解析出正确的重载。

为解决此问题，我们引入了一条新的启发式规则。如果编译器根据另一个实参的信息判断出
某个泛型形参无法接受 lambda 表达式，就可以排除对应的重载。
这一变更统一了成员函数和扩展函数的行为，
并在 Kotlin 2.1.0 中默认启用。

### 改进涉及密封类的 when 表达式的穷尽性检查 {id=improved-exhaustiveness-checks-for-when-expressions-with-sealed-classes}

在旧版 Kotlin 中，针对上界为密封类型的类型形参编写 `when` 表达式时，
即使覆盖了 `sealed class` 层次结构中的所有情况，编译器仍要求提供 `else` 分支。
Kotlin 2.1.0 改进了这一行为，
让穷尽性检查更强大，允许移除多余的 `else` 分支，
使 `when` 表达式更简洁、直观。

以下示例展示了这一变化：

```kotlin
sealed class Result
object Error: Result()
class Success(val value: String): Result()

fun <T : Result> render(result: T) = when (result) {
    Error -> "Error!"
    is Success -> result.value
    // Requires no else branch
}
```

## Kotlin K2 编译器 {id=kotlin-k2-compiler}

Kotlin 2.1.0 中的 K2 编译器让你更灵活地处理[编译器检查](#extra-compiler-checks)
和[警告](#global-warning-suppression)，还[改进了对 kapt 插件的支持](#improved-k2-kapt-implementation)。

### 额外的编译器检查 {id=extra-compiler-checks}

从 Kotlin 2.1.0 开始，你可以在 K2 编译器中启用额外的检查。
这些额外的声明、表达式和类型检查通常并非编译所必需，
但有助于检查以下情况：

| 检查类型 | 说明 |
|-------------------------------------------------------|------------------------------------------------------------------------------------------|
| `REDUNDANT_NULLABLE` | 使用了 `Boolean??`，可改用 `Boolean?` |
| `PLATFORM_CLASS_MAPPED_TO_KOTLIN` | 使用了 `java.lang.String`，可改用 `kotlin.String` |
| `ARRAY_EQUALITY_OPERATOR_CAN_BE_REPLACED_WITH_EQUALS` | 使用了 `arrayOf("") == arrayOf("")`，可改用 `arrayOf("").contentEquals(arrayOf(""))` |
| `REDUNDANT_CALL_OF_CONVERSION_METHOD` | 使用了 `42.toInt()`，可改用 `42` |
| `USELESS_CALL_ON_NOT_NULL` | 使用了 `"".orEmpty()`，可改用 `""` |
| `REDUNDANT_SINGLE_EXPRESSION_STRING_TEMPLATE` | 使用了 `"$string"`，可改用 `string` |
| `UNUSED_ANONYMOUS_PARAMETER` | lambda 表达式中传入的形参从未被使用 |
| `REDUNDANT_VISIBILITY_MODIFIER` | 使用了 `public class Klass`，可改用 `class Klass` |
| `REDUNDANT_MODALITY_MODIFIER` | 使用了 `final class Klass`，可改用 `class Klass` |
| `REDUNDANT_SETTER_PARAMETER_TYPE` | 使用了 `set(value: Int)`，可改用 `set(value)` |
| `CAN_BE_VAL` | 定义了 `var local = 0`，但从未重新赋值，因此可改用 `val` 声明，如 `val local = 42` |
| `ASSIGNED_VALUE_IS_NEVER_READ` | 定义了 `val local = 42`，但之后从未使用该值 |
| `UNUSED_VARIABLE` | 定义了 `val local = 0`，但代码中从未使用该变量 |
| `REDUNDANT_RETURN_UNIT_TYPE` | 使用了 `fun foo(): Unit {}`，可改用 `fun foo() {}` |
| `UNREACHABLE_CODE` | 代码中存在永远不会执行的语句 |

如果检测到这些情况，编译器会发出警告并建议如何修复问题。

额外检查默认关闭。
要启用它们，请在命令行中使用编译器选项 `-Wextra`，或在
Gradle 构建文件的 `compilerOptions {}` 块中指定 `extraWarnings`：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        extraWarnings.set(true)
    }
}
```

有关如何定义和使用编译器选项的更多信息，
请参阅 [Kotlin Gradle 插件中的编译器选项](gradle-compiler-options.md)。

### 全局抑制警告 {id=global-warning-suppression}

Kotlin 2.1.0 的编译器新增了一项呼声很高的功能，即在全局范围内抑制警告。

现在，你可以在命令行中使用 `-Xsuppress-warning=WARNING_NAME` 语法，
或使用构建文件中 `compilerOptions {}` 块的 `freeCompilerArgs` 属性，在整个项目中抑制特定警告。

例如，如果已在项目中启用[额外的编译器检查](#extra-compiler-checks)，但想抑制其中一项检查发出的警告，请使用：

```kotlin
// build.gradle.kts
kotlin {
    compilerOptions {
        extraWarnings.set(true)
        freeCompilerArgs.add("-Xsuppress-warning=CAN_BE_VAL")
    }
}
```

如果想抑制某个警告但不知道它的名称，请选择相应元素并点击灯泡图标（或按 <shortcut>Cmd + Enter</shortcut>/<shortcut>Alt + Enter</shortcut>）：

![显示警告名称的意图操作](warning-name-intention.png){width=500}

新的编译器选项目前处于[实验阶段](components-stability.md#stability-levels-explained)。
还需注意以下几点：

* 不能抑制错误。
* 传入未知的警告名称会导致编译错误。
* 可以一次指定多个警告：
  
   <tabs>
   <tab title="命令行">

   ```bash
   kotlinc -Xsuppress-warning=NOTHING_TO_INLINE -Xsuppress-warning=NO_TAIL_CALLS_FOUND main.kt
   ```

   </tab>
   <tab title="构建文件">

   ```kotlin
   // build.gradle.kts
   kotlin {
       compilerOptions {
           freeCompilerArgs.addAll(
               listOf(
                   "-Xsuppress-warning=NOTHING_TO_INLINE",
                   "-Xsuppress-warning=NO_TAIL_CALLS_FOUND"
               )
           )
       }
   }
   ```

   </tab>
   </tabs>

### 改进 K2 kapt 实现 {id=improved-k2-kapt-implementation}

> K2 编译器的 kapt 插件（K2 kapt）处于 [Alpha 阶段](components-stability.md#stability-levels-explained)。
> 该插件可能随时发生变化。
> 
> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-71439/K2-kapt-feedback) 上提供反馈。
>
{style="warning"}

目前，使用 [kapt](kapt.md) 插件的项目默认使用 K1 编译器，
最高支持 Kotlin 1.9。

在 Kotlin 1.9.20 中，我们推出了基于 K2 编译器的 kapt 插件实验性实现（K2 kapt）。
现在，我们改进了 K2 kapt 的内部实现，以缓解技术和性能问题。

新版 K2 kapt 实现没有引入新功能，
但相比之前的 K2 kapt 实现，性能已有显著提升。
此外，K2 kapt 插件的行为现在也更接近 K1 kapt。

新版 K2 kapt 插件实现的启用方式与之前的 K2 kapt 插件相同。
在项目的 `gradle.properties` 文件中添加以下选项：

```kotlin
kapt.use.k2=true
```

在后续版本中，K2 kapt 实现将取代 K1 kapt，成为默认实现，
届时你将无须再手动启用。

在新实现进入稳定阶段之前，欢迎[提供反馈](https://youtrack.jetbrains.com/issue/KT-71439/K2-kapt-feedback)。

### 解决无符号类型与非原始类型之间的重载解析冲突 {id=resolution-for-overload-conflicts-between-unsigned-and-non-primitive-types}

此版本解决了旧版本中可能出现的重载解析冲突。
如果函数分别针对无符号类型和非原始类型定义了重载，就可能出现这种冲突，
如以下示例所示：

#### 扩展函数的重载 {id=overloaded-extension-functions}

```kotlin
fun Any.doStuff() = "Any"
fun UByte.doStuff() = "UByte"

fun main() {
    val uByte: UByte = UByte.MIN_VALUE
    uByte.doStuff() // Overload resolution ambiguity before Kotlin 2.1.0
}
```

以前，调用 `uByte.doStuff()` 时会产生歧义，因为 `Any` 和 `UByte` 的扩展函数都适用。

#### 顶层函数的重载 {id=overloaded-top-level-functions}

```kotlin
fun doStuff(value: Any) = "Any"
fun doStuff(value: UByte) = "UByte"

fun main() {
    val uByte: UByte = UByte.MIN_VALUE
    doStuff(uByte) // Overload resolution ambiguity before Kotlin 2.1.0
}
```

同样，调用 `doStuff(uByte)` 也会产生歧义，因为编译器无法确定应使用 `Any` 还是 `UByte` 版本。
从 2.1.0 开始，编译器会优先选择更具体的类型来消除歧义，
在本例中即 `UByte`。

## Kotlin/JVM

从 2.1.0 开始，编译器可以生成包含 Java 23 字节码的类。

### 将 JSpecify 可空性不匹配的诊断改为严格模式 {id=change-of-jspecify-nullability-mismatch-diagnostics-severity-to-strict}

Kotlin 2.1.0 严格遵循 `org.jspecify.annotations` 中的可空性注解，
提高了与 Java 互操作时的类型安全性。

受影响的可空性注解包括：

* `org.jspecify.annotations.Nullable`
* `org.jspecify.annotations.NonNull`
* `org.jspecify.annotations.NullMarked`
* `org.jspecify.nullness` 中的旧版注解（JSpecify 0.2 及更早版本）

从 Kotlin 2.1.0 开始，可空性不匹配的诊断默认从警告升级为错误。
这确保了类型检查严格遵守 `@NonNull` 和 `@Nullable` 等注解，
防止在运行时出现意外的可空性问题。

`@NullMarked` 注解也会影响其作用域内所有成员的可空性，
让带注解的 Java 代码的行为更容易预测。

以下示例展示了新的默认行为：

```java
// Java
import org.jspecify.annotations.*;
public class SomeJavaClass {
    @NonNull
    public String foo() { //...
    }

    @Nullable
    public String bar() { //...
    }
}
```

```kotlin
// Kotlin
fun test(sjc: SomeJavaClass) {
    // Accesses a non-null result, which is allowed
    sjc.foo().length

    // Raises an error in the default strict mode because the result is nullable
    // To avoid the error, use ?.length instead
    sjc.bar().length
}
```

你可以手动控制这些注解的诊断级别。
为此，请使用编译器选项 `-Xnullability-annotations` 选择模式：

* `ignore`：忽略可空性不匹配。
* `warning`：可空性不匹配时发出警告。
* `strict`：可空性不匹配时报错（默认模式）。

更多信息见[可空性注解](java-interop.md#nullability-annotations)。

## Kotlin 多平台 {id=kotlin-multiplatform}

Kotlin 2.1.0 引入了 [Swift 导出的基本支持](#basic-support-for-swift-export)，并
[简化了 Kotlin 多平台库的发布](#ability-to-publish-kotlin-libraries-from-any-host)。
Gradle 方面的重点改进包括将[用于配置编译器选项的新 DSL](#new-gradle-dsl-for-compiler-options-in-multiplatform-projects-promoted-to-stable) 提升至稳定阶段，
以及提供[隔离项目功能预览](#preview-gradle-s-isolated-projects-in-kotlin-multiplatform)。

### 多平台项目中用于配置编译器选项的新 Gradle DSL 进入稳定阶段 {id=new-gradle-dsl-for-compiler-options-in-multiplatform-projects-promoted-to-stable}

在 Kotlin 2.0.0 中，[我们引入了新的实验性 Gradle DSL](whatsnew20.md#new-gradle-dsl-for-compiler-options-in-multiplatform-projects)，
简化了多平台项目中编译器选项的配置。
这一 DSL 在 Kotlin 2.1.0 中已进入稳定阶段。

现在，整个项目的配置分为三个层级。最高层是扩展级，
其次是目标级，最低层是编译单元级（通常对应某个编译任务）：

![Kotlin 编译器选项的配置层级](compiler-options-levels.svg){width=700}

有关不同层级及如何跨层级配置编译器选项的更多信息，
请参阅[编译器选项](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#compiler-options)。

### 在 Kotlin 多平台中预览 Gradle 的隔离项目功能 {id=preview-gradle-s-isolated-projects-in-kotlin-multiplatform}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，在 Gradle 中目前处于 pre-Alpha 阶段。
> 请仅在 Gradle 8.10 中使用，且仅用于评估。此功能可能随时移除或更改。
> 
> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-57279/Support-Gradle-Project-Isolation-Feature-for-Kotlin-Multiplatform) 上提供反馈。
> 需要选择加入（详见下文）。
>
{style="warning"}

在 Kotlin 2.1.0 中，
你可以在多平台项目中预览 Gradle 的[隔离项目（Isolated Projects）](https://docs.gradle.org/current/userguide/isolated_projects.html)
功能。

Gradle 的隔离项目功能将各个 Gradle 项目的配置
相互隔离，从而提升构建性能。
每个项目的构建逻辑都无法直接访问其他项目的可变状态，
因此可以安全地并行运行。
为支持此功能，我们对 Kotlin Gradle 插件的模型进行了一些修改，
期待听到你在预览阶段的使用体验。

有两种方式可以启用 Kotlin Gradle 插件的新模型：

* **方式一：在不启用隔离项目功能的情况下测试兼容性。**
  如果想在不启用隔离项目功能的情况下测试项目与 Kotlin Gradle 插件新模型的兼容性，
  请在项目的 `gradle.properties` 文件中添加以下 Gradle 属性：

  ```none
  # gradle.properties
  kotlin.kmp.isolated-projects.support=enable
  ```

* **方式二：启用隔离项目功能后测试。**
  在 Gradle 中启用隔离项目功能会自动将 Kotlin Gradle 插件配置为使用新模型。
  要启用隔离项目功能，请[设置系统属性](https://docs.gradle.org/current/userguide/isolated_projects.html#how_do_i_use_it)。
  在这种情况下，无须在项目中添加 Kotlin Gradle 插件对应的 Gradle 属性。

### Swift 导出的基本支持 {id=basic-support-for-swift-export}

> 此功能仍处于开发早期，可能随时移除或更改。
> 需要选择加入（详见下文），且仅应用于评估。
> 欢迎在 [YouTrack](https://kotl.in/issue) 上提供反馈。
> 
{style="warning"}

2.1.0 迈出了 Kotlin 支持 Swift 导出的第一步，
允许将 Kotlin 源代码直接导出为 Swift 接口，无须使用 Objective-C 头文件。
这有助于简化面向 Apple 目标的多平台开发。

目前提供的基本支持包括：

* 将多个 Gradle 模块从 Kotlin 直接导出到 Swift。
* 通过 `moduleName` 属性自定义 Swift 模块名称。
* 通过 `flattenPackage` 属性设置包结构的折叠规则。

可以参考以下构建文件，在项目中开始配置 Swift 导出：

```kotlin
// build.gradle.kts 
kotlin {

    iosX64()
    iosArm64()
    iosSimulatorArm64()

    @OptIn(ExperimentalSwiftExportDsl::class)
    swiftExport {
        // Root module name
        moduleName = "Shared"

        // Collapse rule
        // Removes package prefix from generated Swift code
        flattenPackage = "com.example.sandbox"

        // Export external modules
        export(project(":subproject")) {
            // Exported module name
            moduleName = "Subproject"
            // Collapse exported dependency rule
            flattenPackage = "com.subproject.library"
        }
    }
}
```

也可以克隆我们已配置好 Swift 导出的[公开示例项目](https://github.com/Kotlin/swift-export-sample)。

编译器会自动生成所有必要文件（包括 `swiftmodule` 文件、
`a` 静态库、头文件和 `modulemap` 文件），并将其复制到应用的构建目录，
你可以从 Xcode 访问该目录。

#### 如何启用 Swift 导出 {id=how-to-enable-swift-export}

请注意，此功能仍处于开发早期。

Swift 导出目前适用于通过
[直接集成](https://kotlinlang.org/docs/multiplatform/multiplatform-direct-integration.html)将 iOS 框架接入 Xcode 项目的工程。
这是在 Android Studio 中或通过 [Web 向导](https://kmp.jetbrains.com/)创建 Kotlin 多平台项目时的标准配置。

要在项目中试用 Swift 导出，请按以下步骤操作：

1. 在 `gradle.properties` 文件中添加以下 Gradle 选项：

   ```none
   # gradle.properties
   kotlin.experimental.swift-export.enabled=true
   ```

2. 在 Xcode 中打开项目设置。
3. 在 **Build Phases** 选项卡中，找到包含 `embedAndSignAppleFrameworkForXcode` 任务的 **Run Script** 阶段。
4. 调整脚本，在运行脚本阶段改用 `embedSwiftExportForXcode` 任务：

   ```bash
   ./gradlew :<Shared module name>:embedSwiftExportForXcode
   ```

   ![添加 Swift 导出脚本](xcode-swift-export-run-script-phase.png){width=700}

#### 提供 Swift 导出反馈 {id=leave-feedback-on-swift-export}

我们计划在未来的 Kotlin 版本中扩大 Swift 导出的支持范围，并将其提升到稳定阶段。
请在[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-64572)中提供反馈。

### 从任意主机发布 Kotlin 库 {id=ability-to-publish-kotlin-libraries-from-any-host}

> 此功能目前处于[实验阶段](components-stability.md#stability-levels-explained)。
> 需要选择加入（详见下文），且仅应用于评估。
> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-71290) 上提供反馈。
>
{style="warning"}

Kotlin 编译器生成 `.klib` 构件，供发布 Kotlin 库使用。
此前，除了必须使用 Mac 的 Apple 平台目标外，其他目标都可以从任意主机获取所需构件。
这一限制影响了面向 iOS、macOS、tvOS 和 watchOS 的 Kotlin 多平台项目。

Kotlin 2.1.0 通过支持交叉编译解除了这项限制。
现在，你可以使用任意[受支持的主机](native-target-support.md#hosts)生成 `.klib` 构件，
大大简化了 Kotlin 库和 Kotlin 多平台库的发布流程。

#### 如何启用从任意主机发布库的功能 {id=how-to-enable-publishing-libraries-from-any-host}

要在项目中试用交叉编译，请在 `gradle.properties` 文件中添加以下二进制选项：

```none
# gradle.properties
kotlin.native.enableKlibsCrossCompilation=true
```

此功能仍处于实验阶段，存在一些限制。以下情况仍需使用 Mac：

* 你的库包含 [cinterop 依赖项](native-c-interop.md)。
* 项目配置了 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)。
* 需要为 Apple 目标构建或测试[最终二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)。

#### 提供从任意主机发布库的反馈 {id=leave-feedback-on-publishing-libraries-from-any-host}

我们计划在未来的 Kotlin 版本中将此功能提升至稳定阶段，并进一步改进库发布流程。
请在我们的问题跟踪器 [YouTrack](https://youtrack.jetbrains.com/issue/KT-71290) 中提供反馈。

更多信息见[发布多平台库](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-lib-setup.html)。

### 支持未打包的 klib {id=support-for-non-packed-klibs}

Kotlin 2.1.0 允许生成未打包的 `.klib` 构件。
你可以直接配置对 klib 的依赖，无须先解包。

此变更还有助于提升性能，
缩短 Kotlin/Wasm、Kotlin/JS 和 Kotlin/Native 项目的编译和链接时间。

例如，
我们在一个包含 1 个链接任务和 10 个编译任务的项目上进行基准测试，总构建时间缩短了约 3%
（该项目构建一个原生可执行二进制文件，依赖 9 个简化的项目）。
不过，实际效果取决于子项目的数量和各自的规模。

#### 如何配置项目 {id=how-to-set-up-your-project}

Kotlin 编译和链接任务现在默认使用新的未打包构件。

如果你为解析 klib 配置了自定义构建逻辑，并希望使用新的未打包构件，
则需要在 Gradle 构建文件中显式指定解析 klib 包时优先使用的变体：

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.plugin.attributes.KlibPackaging
// ...
val resolvableConfiguration = configurations.resolvable("resolvable") {

    // For the new non-packed configuration:
    attributes.attribute(KlibPackaging.ATTRIBUTE, project.objects.named(KlibPackaging.NON_PACKED))

    // For the previous packed configuration:
    attributes.attribute(KlibPackaging.ATTRIBUTE, project.objects.named(KlibPackaging.PACKED))
}
```

未打包的 `.klib` 文件生成在项目构建目录下原先存放已打包文件的位置。
已打包的 klib 则改放在 `build/libs` 目录中。

如果未指定特性，则使用已打包的变体。
可以通过以下控制台命令查看可用的特性和变体列表：

```shell
./gradlew outgoingVariants
```

欢迎在 [YouTrack](https://kotl.in/issue) 上提供有关此功能的反馈。

### 进一步弃用旧版 `android` 目标 {id=further-deprecation-of-old-android-target}

在 Kotlin 2.1.0 中，使用旧目标名称 `android` 的弃用警告已升级为错误。

目前，我们建议面向 Android 的 Kotlin 多平台项目使用 `androidTarget` 选项。
这是一项临时措施，目的是为 Google 即将推出的 Android/KMP 插件腾出 `android` 名称。

新插件发布后，我们会提供进一步的迁移说明。
届时，Google 的新 DSL 将成为 Kotlin 多平台支持 Android 目标的首选方式。

更多信息
见 [Kotlin 多平台兼容性指南](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#rename-of-android-target-to-androidtarget)。

### 停止支持声明多个相同类型的目标 {id=dropped-support-for-declaring-multiple-targets-of-the-same-type}

在 Kotlin 2.1.0 之前，可以在多平台项目中声明多个相同类型的目标。
但这样很难区分各个目标，也难以有效支持共享源码集。
在大多数情况下，采用更简单的设置（例如使用独立的 Gradle 项目）效果更好。
迁移的详细指南和示例
请参阅[声明多个相似的目标](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#declaring-several-similar-targets)，
该章节位于 Kotlin 多平台兼容性指南中。

从 Kotlin 1.9.20 开始，在多平台项目中声明多个相同类型的目标会触发弃用警告。
在 Kotlin 2.1.0 中，除 Kotlin/JS 目标外，所有目标的这项弃用警告均已升级为错误。
关于 Kotlin/JS 目标不受此限制的原因，
请参阅 [YouTrack](https://youtrack.jetbrains.com/issue/KT-47038/KJS-MPP-Split-JS-target-into-JsBrowser-and-JsNode) 中的相关问题。

## Kotlin/Native

Kotlin 2.1.0 [提高了 `iosArm64` 目标的支持级别](#iosarm64-promoted-to-tier-1)，
[改进了 cinterop 缓存流程](#changes-to-caching-in-cinterop)，并带来了其他更新。

### iosArm64 提升至第 1 级 {id=iosarm64-promoted-to-tier-1}

对 [Kotlin 多平台](https://kotlinlang.org/docs/multiplatform/get-started.html)开发至关重要的 `iosArm64` 目标
已提升至第 1 级。这是 Kotlin/Native 编译器的最高支持级别。

这意味着 CI 流水线会定期测试该目标，确保它能编译和运行。
对于该目标，我们也保证不同编译器版本之间的源码和二进制兼容性。

有关目标支持级别的更多信息，请参阅 [Kotlin/Native 目标支持](native-target-support.md)。

### LLVM 从 11.1.0 更新至 16.0.0 {id=llvm-update-from-1110-to-1600}

在 Kotlin 2.1.0 中，我们将 LLVM 从 11.1.0 更新到了 16.0.0。
新版本包含错误修复和安全更新。
在某些情况下，新版本还会提供编译器优化并提升编译速度。

如果项目包含 Linux 目标，
请注意，Kotlin/Native 编译器现在对所有 Linux 目标默认使用 `lld` 链接器。

此次更新应该不会影响你的代码。如遇问题，请通过[问题跟踪器](http://kotl.in/issue)报告。

### cinterop 缓存的变化 {id=changes-to-caching-in-cinterop}

在 Kotlin 2.1.0 中，我们调整了 cinterop 的缓存流程，不再使用
[`CacheableTask`](https://docs.gradle.org/current/javadoc/org/gradle/api/tasks/CacheableTask.html) 注解。
现在推荐使用 [`cacheIf`](https://docs.gradle.org/current/kotlin-dsl/gradle/org.gradle.api.tasks/-task-outputs/cache-if.html)
输出类型来缓存任务结果。

此前，`UP-TO-DATE` 检查可能无法检测到
[定义文件](native-definition-file.md)中指定的头文件发生了变化，
导致构建系统没有重新编译代码。此变更应能解决该问题。

### 弃用 mimalloc 内存分配器 {id=deprecation-of-the-mimalloc-memory-allocator}

我们在 Kotlin 1.9.0 中引入了新的内存分配器，并在 Kotlin 1.9.20 中默认启用。
新分配器旨在提高垃圾回收效率，
并改善 Kotlin/Native 内存管理器的运行时性能。

新内存分配器取代了之前的默认分配器 [mimalloc](https://github.com/microsoft/mimalloc)。
现在，Kotlin/Native 编译器将弃用 mimalloc。

你可以从构建脚本中移除编译器选项 `-Xallocator=mimalloc`。
如遇问题，请通过[问题跟踪器](http://kotl.in/issue)报告。

有关 Kotlin 中内存分配器和垃圾回收的更多信息，
请参阅 [Kotlin/Native 内存管理](native-memory-manager.md)。

## Kotlin/Wasm

Kotlin/Wasm 新增了[增量编译支持](#support-for-incremental-compilation)，并带来了多项更新。

### 支持增量编译 {id=support-for-incremental-compilation}

以前，修改 Kotlin 代码后，Kotlin/Wasm 工具链必须重新编译整个代码库。

从 2.1.0 开始，Wasm 目标支持增量编译。
执行开发任务时，编译器现在只重新编译与上次编译以来的改动相关的文件，
显著缩短了编译时间。

这项变更目前已使编译速度提高到原来的两倍，未来版本还计划进一步改进。

目前，Wasm 目标的增量编译默认关闭。
要启用增量编译，请在项目的 `local.properties` 或 `gradle.properties` 文件中添加以下内容：

```none
# gradle.properties
kotlin.incremental.wasm=true
```

欢迎试用 Kotlin/Wasm 增量编译
并[分享反馈](https://youtrack.jetbrains.com/issue/KT-72158/Kotlin-Wasm-incremental-compilation-feedback)。
你的建议将帮助我们尽早让此功能进入稳定阶段并默认启用。

### 将浏览器 API 移至独立的 kotlinx-browser 库 {id=browser-apis-moved-to-the-kotlinx-browser-stand-alone-library}

此前，Web API 和相关目标实用工具的声明都包含在 Kotlin/Wasm 标准库中。

此版本将 `org.w3c.*`
声明从 Kotlin/Wasm 标准库移到了新的 [kotlinx-browser 库](https://github.com/kotlin/kotlinx-browser)中。
该库还包含其他与 Web 相关的包，如 `org.khronos.webgl`、`kotlin.dom` 和 `kotlinx.browser`。

拆分后，Web 相关 API 成为独立模块，可以在 Kotlin 发布周期之外单独更新。
此外，Kotlin/Wasm 标准库现在只包含在所有 JavaScript 环境中都可用的声明。

要使用已迁移的包中的声明，
请在项目的构建配置文件中添加 `kotlinx-browser` 依赖项：

```kotlin
// build.gradle.kts
val wasmJsMain by getting {
    dependencies {
        implementation("org.jetbrains.kotlinx:kotlinx-browser:0.3")
    }
}
```

### 改善 Kotlin/Wasm 调试体验 {id=improved-debugging-experience-for-kotlin-wasm}

以前，在浏览器中调试 Kotlin/Wasm 代码时，调试界面可能会
以底层表示形式显示变量值，
这往往让你难以跟踪应用的当前状态。

![旧版 Kotlin/Wasm 调试器](wasm-old-debugger.png){width=700}

为改善这一体验，我们在变量视图中加入了自定义格式化器。
这一实现使用了[自定义格式化器 API](https://firefox-source-docs.mozilla.org/devtools-user/custom_formatters/index.html)，
Firefox 和基于 Chromium 的浏览器等主流浏览器都支持该 API。

现在，你可以更直观地查看和定位变量值。

![改进后的 Kotlin/Wasm 调试器](wasm-debugger-improved.png){width=700}

要试用新的调试体验，请按以下步骤操作：

1. 将以下编译器选项添加到 `wasmJs {}` 的编译器选项中：

   ```kotlin
   // build.gradle.kts
   kotlin {
       wasmJs {
           // ...
   
           compilerOptions {
               freeCompilerArgs.add("-Xwasm-debugger-custom-formatters")
           }
       }
   }
   ```

2. 在浏览器中启用自定义格式化器：

   * 在 Chrome DevTools 中，打开 **Settings | Preferences | Console**：

     ![在 Chrome 中启用自定义格式化器](wasm-custom-formatters-chrome.png){width=700}

   * 在 Firefox DevTools 中，打开 **Settings | Advanced settings**：

     ![在 Firefox 中启用自定义格式化器](wasm-custom-formatters-firefox.png){width=700}

### 缩小 Kotlin/Wasm 二进制文件的体积 {id=reduced-size-of-kotlinwasm-binaries}

生产构建生成的 Wasm 二进制文件体积最多可缩小 30%，
性能也可能有所提升。
这是因为 Binaryen 的 `--closed-world`、`--type-ssa` 和 `--type-merging`
选项现已确认可以在所有 Kotlin/Wasm 项目中安全使用，并且默认启用。

### 改进 Kotlin/Wasm 中的 JavaScript 数组互操作性 {id=improved-javascript-array-interoperability-in-kotlinwasm}

Kotlin/Wasm 标准库为 JavaScript 数组提供了 `JsArray<T>` 类型，
但此前无法将 `JsArray<T>` 直接转换为 Kotlin 原生的 `Array` 或 `List` 类型。

开发者必须自行编写数组转换函数，增加了 Kotlin 与 JavaScript 代码互操作的复杂度。

本次发布引入了一个适配函数，可自动将 `JsArray<T>` 转换为 `Array<T>`，也可反向转换，
从而简化了数组操作。

以下示例展示了泛型类型之间的转换，即将 Kotlin 的 `List<T>` 和 `Array<T>` 转换为 JavaScript 的 `JsArray<T>`。

```kotlin
val list: List<JsString> =
    listOf("Kotlin", "Wasm").map { it.toJsString() }

// Uses .toJsArray() to convert List or Array to JsArray
val jsArray: JsArray<JsString> = list.toJsArray()

// Uses .toArray() and .toList() to convert it back to Kotlin types 
val kotlinArray: Array<JsString> = jsArray.toArray()
val kotlinList: List<JsString> = jsArray.toList()
```

类型化数组与对应的 Kotlin 类型
（例如 `IntArray` 和 `Int32Array`）之间也有类似的转换方法。详情和实现
见 [`kotlinx-browser` 仓库]( https://github.com/Kotlin/kotlinx-browser/blob/dfbdceed314567983c98f1d66e8c2e10d99c5a55/src/wasmJsMain/kotlin/arrayCopy.kt)。

以下示例展示了类型化数组之间的转换，即将 Kotlin 的 `IntArray` 转换为 JavaScript 的 `Int32Array`。

```kotlin
import org.khronos.webgl.*

    // ...

    val intArray: IntArray = intArrayOf(1, 2, 3)
    
    // Uses .toInt32Array() to convert Kotlin IntArray to JavaScript Int32Array
    val jsInt32Array: Int32Array = intArray.toInt32Array()
    
    // Uses toIntArray() to convert JavaScript Int32Array back to Kotlin IntArray
    val kotlinIntArray: IntArray = jsInt32Array.toIntArray()
```

### 支持在 Kotlin/Wasm 中访问 JavaScript 异常详情 {id=support-for-accessing-javascript-exception-details-in-kotlinwasm}

以前，在 Kotlin/Wasm 中发生 JavaScript 异常时，
`JsException` 类型只会提供通用消息，不包含原始 JavaScript 错误的详细信息。

从 Kotlin 2.1.0 开始，你可以启用特定编译器选项，
让 `JsException` 包含原始错误消息和堆栈跟踪。
这有助于获取更多上下文信息，诊断源自 JavaScript 的问题。

此行为依赖 `WebAssembly.JSTag` API，目前只有部分浏览器支持：

* **Chrome**：从版本 115 开始支持
* **Firefox**：从版本 129 开始支持
* **Safari**：暂不支持

此功能默认关闭。要启用该功能，
请在 `build.gradle.kts` 文件中添加以下编译器选项：

```kotlin
// build.gradle.kts
kotlin {
    wasmJs {
        compilerOptions {
            freeCompilerArgs.add("-Xwasm-attach-js-exception")
        }
    }
}
```

以下示例展示了新行为：

```kotlin
external object JSON {
    fun <T: JsAny> parse(json: String): T
}

fun main() {
    try {
        JSON.parse("an invalid JSON")
    } catch (e: JsException) {
        println("Thrown value is: ${e.thrownValue}")
        // SyntaxError: Unexpected token 'a', "an invalid JSON" is not valid JSON

        println("Message: ${e.message}")
        // Message: Unexpected token 'a', "an invalid JSON" is not valid JSON

        println("Stacktrace:")
        // Stacktrace:

        // Prints the full JavaScript stack trace 
        e.printStackTrace()
    }
}
```

启用 `-Xwasm-attach-js-exception` 选项后，`JsException` 会提供 JavaScript 错误的详细信息。
如果不启用此选项，`JsException` 只包含一条通用消息，说明执行 JavaScript 代码时抛出了异常。

### 弃用默认导出 {id=deprecation-of-default-exports}

作为迁移到具名导出的一部分，
此前在 JavaScript 中使用默认导入来访问 Kotlin/Wasm 导出的实体时，控制台会输出错误信息。

在 2.1.0 中，为全面支持具名导出，默认导入已彻底移除。

现在，为 Kotlin/Wasm 目标编写 JavaScript 代码时，需用相应的具名导入替换默认导入。

这一变更标志着迁移到具名导出的弃用过程已进入最后阶段：

**2.0.0 版本**：在控制台输出警告，说明通过默认导出导出实体的方式已弃用。

**2.0.20 版本**：报错并要求使用相应的具名导入。

**2.1.0 版本**：彻底移除默认导入。

### 为各子项目单独配置 Node.js {id=subproject-specific-nodejs-settings}

你可以为 `rootProject` 定义 `NodeJsRootPlugin` 类的属性，为整个项目配置 Node.js。
在 2.1.0 中，还可以使用新类 `NodeJsPlugin` 为各个子项目分别配置。
以下示例展示了如何为子项目指定 Node.js 版本：

```kotlin
// build.gradle.kts
project.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsPlugin> {
    project.the<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsEnvSpec>().version = "22.0.0"
}
```

要在整个项目中使用新类，请将相同代码添加到 `allprojects {}` 块中：

```kotlin
// build.gradle.kts
allprojects {
    project.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsPlugin> {
        project.the<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsEnvSpec>().version = "your Node.js version"
    }
}
```

还可以使用 Gradle 约定插件，将设置应用于指定的一组子项目。

## Kotlin/JS

### 属性名支持非标识符字符 {id=support-for-non-identifier-characters-in-properties}

以前，Kotlin/JS 不允许使用反引号括起含有空格的[测试方法名](coding-conventions.md#names-for-test-methods)。

同样，无法访问名称中包含 Kotlin 标识符不允许使用的字符
（如连字符或空格）的 JavaScript 对象属性：

```kotlin
external interface Headers {
    var accept: String?

    // Invalid Kotlin identifier due to hyphen
    var `content-length`: String?
}

val headers: Headers = TODO("value provided by a JS library")
val accept = headers.accept
// Causes error due to the hyphen in property name
val length = headers.`content-length`
```

这与 JavaScript 和 TypeScript 的行为不同，它们都允许访问名称中包含非标识符字符的属性。

从 Kotlin 2.1.0 开始，该功能默认启用。
Kotlin/JS 现在允许使用反引号（``）和 `@JsName` 注解
访问含有非标识符字符的 JavaScript 属性，以及为测试方法命名。

此外，
还可以使用 `@JsName` 和 `@JsQualifier` 注解将 Kotlin 属性名映射到相应的 JavaScript 名称：

```kotlin
object Bar {
    val `property example`: String = "bar"
}

@JsQualifier("fooNamespace")
external object Foo {
    val `property example`: String
}

@JsExport
object Baz {
    val `property example`: String = "bar"
}

fun main() {
    // In JavaScript, this is compiled into Bar.property_example_HASH
    println(Bar.`property example`)
    // In JavaScript, this is compiled into fooNamespace["property example"]
    println(Foo.`property example`)
    // In JavaScript, this is compiled into Baz["property example"]
    println(Baz.`property example`)
}
```

### 支持生成 ES2015 箭头函数 {id=support-for-generating-es2015-arrow-functions}

Kotlin 2.1.0 中的 Kotlin/JS 支持生成 ES2015 箭头函数，
例如用 `(a, b) => expression` 取代匿名函数。

使用箭头函数可以减小项目的打包体积，
尤其是在使用实验性 `-Xir-generate-inline-anonymous-functions` 模式时。
这也能让生成的代码更符合现代 JS 的写法。

以 ES2015 为目标时，该功能默认启用。
你也可以使用命令行实参 `-Xes-arrow-functions` 启用它。

更多信息见[官方文档中的 ES2015（ECMAScript 2015、ES6）介绍](https://262.ecma-international.org/6.0/)。

## Gradle 改进 {id=gradle-improvements}

Kotlin 2.1.0 与 Gradle 7.6.3 至 8.6 完全兼容。
Gradle 8.7 至 8.10 也受支持，仅有一个例外。
如果你使用 Kotlin 多平台 Gradle 插件，
在多平台项目的 JVM 目标中调用 `withJava()` 函数时，可能会看到弃用警告。
我们计划尽快修复此问题。

更多信息
见 [YouTrack](https://youtrack.jetbrains.com/issue/KT-66542) 中的相关问题。

你也可以使用更高版本的 Gradle，直至最新版本，
但这样做可能会触发弃用警告，某些新的 Gradle 功能也可能无法正常工作。

### 支持的最低 AGP 版本提高到 7.3.1 {id=minimum-supported-agp-version-bumped-to-731}

从 Kotlin 2.1.0 开始，支持的最低 Android Gradle 插件版本为 7.3.1。

### 支持的最低 Gradle 版本提高到 7.6.3 {id=minimum-supported-gradle-version-bumped-to-763}

从 Kotlin 2.1.0 开始，支持的最低 Gradle 版本为 7.6.3。

### Kotlin Gradle 插件扩展的新 API {id=new-api-for-kotlin-gradle-plugin-extensions}

Kotlin 2.1.0 引入了新 API，让你更容易创建用于配置 Kotlin Gradle 插件的自定义插件。
这项变更弃用了 `KotlinTopLevelExtension` 和 `KotlinTopLevelExtensionConfig`
接口，并为插件作者引入以下接口：

| 名称 | 说明 |
|--------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `KotlinBaseExtension` | 插件 DSL 扩展类型，用于为整个项目配置 Kotlin JVM、Android 和多平台插件的公共选项，涉及以下插件：<list><li>`org.jetbrains.kotlin.jvm`</li><li>`org.jetbrains.kotlin.android`</li><li>`org.jetbrains.kotlin.multiplatform`</li></list> |
| `KotlinJvmExtension` | 插件 DSL 扩展类型，用于为整个项目配置 Kotlin **JVM** 插件选项。 |
| `KotlinAndroidExtension` | 插件 DSL 扩展类型，用于为整个项目配置 Kotlin **Android** 插件选项。 |

例如，要同时配置 JVM 和 Android 项目的编译器选项，请使用 `KotlinBaseExtension`：

```kotlin
configure<KotlinBaseExtension> {
    if (this is HasConfigurableKotlinCompilerOptions<*>) {
        with(compilerOptions) {
            if (this is KotlinJvmCompilerOptions) {
                jvmTarget.set(JvmTarget.JVM_17)
            }
        }
    }
}
```

这样会将 JVM 和 Android 项目的 JVM 目标版本都设为 17。

要单独配置 JVM 项目的编译器选项，请使用 `KotlinJvmExtension`：

```kotlin
configure<KotlinJvmExtension> {
    compilerOptions {
        jvmTarget.set(JvmTarget.JVM_17)
    }

    target.mavenPublication {
        groupId = "com.example"
        artifactId = "example-project"
        version = "1.0-SNAPSHOT"
    }
}
```

此示例同样将 JVM 项目的 JVM 目标版本设为 17，
并为该项目配置 Maven 发布，使项目输出可以发布到 Maven 仓库。

`KotlinAndroidExtension` 的使用方式完全相同。

### 从 Kotlin Gradle 插件 API 中隐藏编译器符号 {id=compiler-symbols-hidden-from-the-kotlin-gradle-plugin-api}

此前，KGP 的运行时依赖项包含 `org.jetbrains.kotlin:kotlin-compiler-embeddable`，
因此构建脚本的类路径上可以访问内部编译器符号。
这些符号仅供内部使用。

从 Kotlin 2.1.0 开始，KGP 仅在其 JAR 文件中打包 `org.jetbrains.kotlin:kotlin-compiler-embeddable` 的部分类文件，并将逐步移除它们。
此变更旨在避免兼容性问题并简化 KGP 的维护。

如果其他构建逻辑（例如 `kotlinter` 等插件）依赖的 `org.jetbrains.kotlin:kotlin-compiler-embeddable` 版本
与 KGP 随附的版本不同，就可能发生冲突和运行时异常。

为避免此类问题，如果构建类路径同时包含 `org.jetbrains.kotlin:kotlin-compiler-embeddable` 和 KGP，KGP 现在会发出警告。

从长远来看，如果你是插件作者，需要使用 `org.jetbrains.kotlin:kotlin-compiler-embeddable` 中的类，建议在隔离的类加载器中运行它们。
例如，可以通过 [Gradle Workers API](https://docs.gradle.org/current/userguide/worker_api.html) 使用类加载器隔离或进程隔离。

#### 使用 Gradle Workers API {id=using-the-gradle-workers-api}

此示例展示了如何在生成 Gradle 插件的项目中安全地使用 Kotlin 编译器。
首先，在构建脚本中添加仅编译时依赖项。
这样，相关符号就只在编译时可用：

```kotlin
// build.gradle.kts
dependencies {
    compileOnly("org.jetbrains.kotlin:kotlin-compiler-embeddable:%kotlinVersion%")
}
```

接下来，定义一个 Gradle 工作操作来输出 Kotlin 编译器版本：

```kotlin
import org.gradle.workers.WorkAction
import org.gradle.workers.WorkParameters
import org.jetbrains.kotlin.config.KotlinCompilerVersion
abstract class ActionUsingKotlinCompiler : WorkAction<WorkParameters.None> {
    override fun execute() {
        println("Kotlin compiler version: ${KotlinCompilerVersion.getVersion()}")
    }
}
```

现在，创建一个任务，使用类加载器隔离将此操作提交给工作执行器：

```kotlin
import org.gradle.api.DefaultTask
import org.gradle.api.file.ConfigurableFileCollection
import org.gradle.api.tasks.Classpath
import org.gradle.api.tasks.TaskAction
import org.gradle.workers.WorkerExecutor
import javax.inject.Inject
abstract class TaskUsingKotlinCompiler: DefaultTask() {
    @get:Inject
    abstract val executor: WorkerExecutor

    @get:Classpath
    abstract val kotlinCompiler: ConfigurableFileCollection

    @TaskAction
    fun compile() {
        val workQueue = executor.classLoaderIsolation {
            classpath.from(kotlinCompiler)
        }
        workQueue.submit(ActionUsingKotlinCompiler::class.java) {}
    }
}
```

最后，在 Gradle 插件中配置 Kotlin 编译器的类路径：

```kotlin
import org.gradle.api.Plugin
import org.gradle.api.Project
abstract class MyPlugin: Plugin<Project> {
    override fun apply(target: Project) {
        val myDependencyScope = target.configurations.create("myDependencyScope")
        target.dependencies.add(myDependencyScope.name, "$KOTLIN_COMPILER_EMBEDDABLE:$KOTLIN_COMPILER_VERSION")
        val myResolvableConfiguration = target.configurations.create("myResolvable") {
            extendsFrom(myDependencyScope)
        }
        target.tasks.register("myTask", TaskUsingKotlinCompiler::class.java) {
            kotlinCompiler.from(myResolvableConfiguration)
        }
    }

    companion object {
        const val KOTLIN_COMPILER_EMBEDDABLE = "org.jetbrains.kotlin:kotlin-compiler-embeddable"
        const val KOTLIN_COMPILER_VERSION = "%kotlinVersion%"
    }
}
```

## Compose 编译器更新 {id=compose-compiler-updates}

### 支持多个稳定性配置文件 {id=support-for-multiple-stability-configuration-files}

Compose 编译器可以解析多个稳定性配置文件，
但 Compose 编译器 Gradle 插件的 `stabilityConfigurationFile` 选项此前只允许
指定一个文件。
Kotlin 2.1.0 重新设计了这一功能，允许在一个模块中使用多个稳定性配置文件：

* `stabilityConfigurationFile` 选项已弃用。
* 新增了类型为 `ListProperty<RegularFile>` 的 `stabilityConfigurationFiles` 选项。

以下示例展示了如何使用新选项向 Compose 编译器传递多个文件：

```kotlin
// build.gradle.kt
composeCompiler {
    stabilityConfigurationFiles.addAll(
        project.layout.projectDirectory.file("configuration-file1.conf"),
        project.layout.projectDirectory.file("configuration-file2.conf"),
    )
}
```

### 可暂停组合 {id=pausable-composition}

可暂停组合是一项新的实验性功能，改变了编译器生成可跳过函数的方式。
启用该功能后，可以在运行时的跳过点暂停组合，
将耗时较长的组合过程分散到多个帧中。
在惰性列表等对性能要求较高的组件中，可暂停组合可用于预取内容，
避免以阻塞方式执行时可能出现的掉帧。

要试用可暂停组合，请在 Compose 编译器的 Gradle 配置中添加以下功能标志：

```kotlin
// build.gradle.kts
composeCompiler {
    featureFlags = setOf(
        ComposeFeatureFlag.PausableComposition
    )
}
```

> `androidx.compose.runtime` 从 1.8.0-alpha02 版本开始提供此功能的运行时支持。
> 使用更早版本的运行时时，此功能标志不起作用。
>
{style="note"}

### open 和重写的 @Composable 函数的变化 {id=changes-to-open-and-overridden-composable-functions}

虚函数（开放、抽象和重写的函数）如果带有 `@Composable` 注解，就不再支持重启。
这是因为可重启组的代码生成逻辑生成的调用在继承场景下[无法正常工作](https://issuetracker.google.com/329477544)，
导致运行时崩溃。

这意味着虚函数既不会重启，也不会跳过。
每当它们的状态失效时，运行时都会改为重组其父级可组合函数。
如果代码对重组敏感，你可能会注意到运行时行为的变化。

### 性能改进 {id=performance-improvements}

以前，Compose 编译器为了转换 `@Composable` 类型，会完整复制模块的 IR。
这样会复制与 Compose 无关的元素，增加内存消耗，
还会在[某些边界情况](https://issuetracker.google.com/365066530)下导致下游编译器插件失效。

目前已移除该复制操作，编译速度可能因此提升。

## 标准库 {id=standard-library}

### 标准库 API 弃用级别的变化 {id=changes-to-the-deprecation-severity-of-standard-library-apis}

在 Kotlin 2.1.0 中，我们将多个标准库 API 的弃用级别从警告提升为错误。
如果代码依赖这些 API，需要更新代码以确保兼容。
值得关注的主要变更包括：

* **弃用 `Char` 和 `String` 中依赖区域设置的大小写转换函数。**
  `Char.toLowerCase()`、`Char.toUpperCase()`、`String.toUpperCase()`
  和 `String.toLowerCase()` 等函数现已弃用，使用时会报错。
  请改用与区域设置无关的替代函数或其他大小写转换方式。
  如果希望继续使用默认区域设置，请将 `String.toLowerCase()` 等调用
  替换为 `String.lowercase(Locale.getDefault())`，显式指定区域设置。
  如需与区域设置无关的转换，请改用 `String.lowercase()`，该函数默认使用固定的区域设置。

* **弃用 Kotlin/Native 冻结 API。**
  使用此前标有 `@FreezingIsDeprecated` 注解的冻结相关声明时，现在会报错。
  这一变更源于 Kotlin/Native 已改用新内存管理器。
  旧版内存管理器要求先冻结对象，才能在线程间共享。
  有关在新内存模型下如何迁移使用冻结相关 API 的代码，
  请参阅 [Kotlin/Native 迁移指南](native-migration-guide.md#update-your-code)。
  更多信息见[弃用冻结功能的公告](whatsnew1720.md#freezing)。

* **弃用 `appendln()`，改用 `appendLine()`。**
  `StringBuilder.appendln()` 和 `Appendable.appendln()` 函数现已弃用，使用时会报错。
  请改用 `StringBuilder.appendLine()` 或 `Appendable.appendLine()` 函数。
  弃用 `appendln()` 的原因在于，它在 Kotlin/JVM 上使用 `line.separator` 系统属性，
  而此属性的默认值因操作系统而异。在 Kotlin/JVM 上，Windows 中默认为 `\r\n`（CR LF），其他系统中默认为 `\n`（LF）。
  相比之下，`appendLine()` 始终使用 `\n`（LF）作为行分隔符，确保跨平台行为一致。

本次发布中受影响的 API 完整列表见 YouTrack 问题 [KT-71628](https://youtrack.jetbrains.com/issue/KT-71628)。

### java.nio.file.Path 的文件树遍历扩展进入稳定阶段 {id=stable-file-tree-traversal-extensions-for-javaniofilepath}

Kotlin 1.7.20 为 `java.nio.file.Path` 类引入了实验性[扩展函数](extensions.md#extension-functions)，
允许遍历文件树。
在 Kotlin 2.1.0 中，以下文件树遍历扩展已进入[稳定阶段](components-stability.md#stability-levels-explained)：

* `walk()` 惰性遍历以指定路径为根的文件树。
* `fileVisitor()` 允许单独创建 `FileVisitor`。
  `FileVisitor` 指定遍历目录和文件时要执行的操作。
* `visitFileTree(fileVisitor: FileVisitor, ...)` 遍历文件树，
  对遇到的每一项调用指定的 `FileVisitor`，底层使用 `java.nio.file.Files.walkFileTree()` 函数。
* `visitFileTree(..., builderAction: FileVisitorBuilder.() -> Unit)` 使用给定的 `builderAction` 创建 `FileVisitor`，
  然后调用 `visitFileTree(fileVisitor, ...)` 函数。
* `sealed interface FileVisitorBuilder` 允许定义自定义的 `FileVisitor` 实现。
* `enum class PathWalkOption` 为 `Path.walk()` 函数提供遍历选项。

下面的示例展示了如何使用这些文件遍历 API 自定义 `FileVisitor` 的行为，
从而指定访问文件和目录时要执行的操作。

例如，可以先显式创建 `FileVisitor`，稍后再使用：

```kotlin
val cleanVisitor = fileVisitor {
    onPreVisitDirectory { directory, attributes ->
        // Placeholder: Add logic on visiting directories
        FileVisitResult.CONTINUE
    }

    onVisitFile { file, attributes ->
        // Placeholder: Add logic on visiting files
        FileVisitResult.CONTINUE
    }
}

// Placeholder: Add logic here for general setup before traversal
projectDirectory.visitFileTree(cleanVisitor)
```

也可以使用 `builderAction` 创建 `FileVisitor`，并立即用于遍历：

```kotlin
projectDirectory.visitFileTree {
    // Defines the builderAction:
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

此外，还可以使用 `walk()` 函数遍历以指定路径为根的文件树：

```kotlin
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

        // Deletes files with the .class extension
        onVisitFile { file, _ ->
            if (file.extension == "class") {
                file.deleteExisting()
            }
            FileVisitResult.CONTINUE
        }
    }

    // Sets up the root directory and files
    val rootDirectory = createTempDirectory("Project")

    // Creates the src directory with A.kt and A.class files
    rootDirectory.resolve("src").let { srcDirectory ->
        srcDirectory.createDirectory()
        srcDirectory.resolve("A.kt").createFile()
        srcDirectory.resolve("A.class").createFile()
    }

    // Creates the build directory with a Project.jar file
    rootDirectory.resolve("build").let { buildDirectory ->
        buildDirectory.createDirectory()
        buildDirectory.resolve("Project.jar").createFile()
    }

    // Uses the walk() function:
    val directoryStructure = rootDirectory.walk(PathWalkOption.INCLUDE_DIRECTORIES)
        .map { it.relativeTo(rootDirectory).toString() }
        .toList().sorted()
    println(directoryStructure)
    // "[, build, build/Project.jar, src, src/A.class, src/A.kt]"
  
    // Traverses the file tree with cleanVisitor, applying the rootDirectory.visitFileTree(cleanVisitor) cleanup rules
    val directoryStructureAfterClean = rootDirectory.walk(PathWalkOption.INCLUDE_DIRECTORIES)
        .map { it.relativeTo(rootDirectory).toString() }
        .toList().sorted()
    println(directoryStructureAfterClean)
    // "[, src, src/A.kt]"
}
```

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下值得关注的变化：

### 语言概念 {id=language-concepts}

* 改进了[空安全](null-safety.md)页面，介绍如何在代码中安全地处理 `null` 值。
* 改进了[对象声明与表达式](object-declarations.md)页面，
  介绍如何一步完成类的定义和实例创建。
* 改进了 [when 表达式和语句](control-flow.md#when-expressions-and-statements)一节，
  介绍 `when` 条件结构及其用法。
* 更新了 [Kotlin 路线图](roadmap.md)、[Kotlin 演进原则](kotlin-evolution-principles.md)
  和 [Kotlin 语言特性与提案](kotlin-language-features-and-proposals.md)页面，
  介绍 Kotlin 的未来计划、开发进展和指导原则。

### Compose 编译器 {id=compose-compiler}

* [Compose 编译器文档](compose-compiler-migration-guide.md)现已移至“编译器和插件”部分，
  介绍 Compose 编译器、编译器选项和迁移步骤。

### API 参考 {id=api-references}

* 新增 [Kotlin Gradle 插件 API 参考](https://kotlinlang.org/api/kotlin-gradle-plugin)，
  介绍 Kotlin Gradle 插件和 Compose 编译器 Gradle 插件的 API。

### 多平台开发 {id=multiplatform-development}

* 新增[构建 Kotlin 多平台库](https://kotlinlang.org/docs/api-guidelines-build-for-multiplatform.html)页面，
  介绍如何为 Kotlin 多平台设计 Kotlin 库。
* 新增 [Kotlin 多平台简介](https://kotlinlang.org/docs/multiplatform/get-started.html)页面，介绍 Kotlin 多平台的核心概念、依赖项、库等。
* 新增 [iOS 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-ios-integration-overview.html)一节，介绍如何将 Kotlin 多平台共享模块集成到 iOS 应用中。
* 新增 [Kotlin/Native 定义文件](native-definition-file.md)页面，介绍如何创建定义文件来使用 C 和 Objective-C 库。
* [WASI 入门](wasm-wasi.md)
  介绍如何使用 WASI 在各种 WebAssembly 虚拟机中运行简单的 Kotlin/Wasm 应用。

### 工具 {id=tooling}

* [新的 Dokka 迁移指南](dokka-migration.md)介绍了如何迁移到 Dokka Gradle 插件 v2。

## Kotlin 2.1.0 兼容性指南 {id=compatibility-guide-for-kotlin-210}

Kotlin 2.1.0 是一个功能版本，
因此可能包含与针对旧版语言编写的代码不兼容的变更。
详细变更列表见 [Kotlin 2.1.0 兼容性指南](compatibility-guide-21.md)。

## 安装 Kotlin 2.1.0 {id=install-kotlin-210}

从 IntelliJ IDEA 2023.3 和 Android Studio Iguana (2023.2.1) Canary 15 开始，Kotlin 插件
随 IDE 一同发布。这意味着你无法再从 JetBrains Marketplace 安装该插件。

要更新到新版 Kotlin，请在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)
改为 2.1.0。
