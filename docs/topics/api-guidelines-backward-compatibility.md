[//]: # (title: 库作者的向后兼容性指南)

开发库最常见的目的是让更多人能够使用某项功能。这些人可能来自同一个团队、同一家公司、某个行业，或是某个技术平台的用户。无论受众是谁，向后兼容性都很重要。用户群越广，你就越难了解每位用户的具体情况和限制，向后兼容性也就越重要。

向后兼容性可以从二进制、源码和行为三个层面来考察。本节将分别介绍它们的含义。

有两点需要特别注意。

* 一项变更可能破坏二进制兼容性，却仍然保持源码兼容性，反过来也一样。
* 保持源码兼容性很有价值，但很难做出保证。作为库作者，你需要考虑用户调用函数或实例化类型的所有可能方式。因此，源码兼容性通常是努力实现的目标，很难成为无条件的承诺。

下面介绍可以帮助你保持各类兼容性的做法和工具。

## 兼容性的类型 {id=compatibility-types initial-collapse-state="collapsed" collapsible="true"}

**二进制兼容性**是指可以直接用新版库替换已编译的旧版库。所有基于旧版库编译的软件都应能继续正常工作，无需重新编译。

> 有关二进制兼容性的详细信息，请参阅[二进制兼容性验证器的 README](https://github.com/Kotlin/binary-compatibility-validator?tab=readme-ov-file#what-makes-an-incompatible-change-to-the-public-binary-api) 或[基于 Java 的 API 演进指南](https://github.com/eclipse-platform/eclipse.platform/blob/master/docs/Evolving-Java-based-APIs-2.md)。
>
{style="tip"}

**源码兼容性**是指使用库的代码无需修改源码就能改用新版库。不过，调用方原有的编译产物可能已经无法与新版库的编译产物配合使用。如果新版库与原有二进制文件不兼容，就需要基于新版库重新编译调用方代码。

**行为兼容性**是指除修复缺陷外，新版库不会改变现有功能。这些功能的语义保持不变。

## 选择兼容的语言版本和 API 版本 {id=choose-compatible-language-and-api-versions}

发布库时，要同时考虑编译期和运行时的兼容性。

* [语言版本](compiler-reference.md#language-version-version)决定哪些版本的 Kotlin 编译器能编译直接使用你的库的代码。
* [API 版本](compiler-reference.md#api-version-version)决定运行时所需的 Kotlin 标准库最低版本。

大多数情况下，建议将语言版本和 API 版本设为同一版本。

提高库的语言版本也会提高对使用方 Kotlin 编译器版本的要求。

* 在 JVM 上，使用方可以使用与上一个语言版本对应的编译器或更新版本。例如，如果库使用语言版本 2.2，使用方可以使用 2.1.x、2.2.x 或更高版本的编译器。
* 在其他平台上，使用方的编译器版本必须等于或高于库配置的语言版本。如果使用方无法立即升级编译器，就可能需要推迟升级你的库。

使用方还需确保 Kotlin 标准库的版本不低于你的库所配置的 API 版本。如果使用方无法控制运行环境，很难提供更新的标准库，升级就会更加困难。Gradle 插件和 IDE 插件就可能遇到这种情况。

请根据库的使用场景和依赖它的用户数量选择合适的语言版本和 API 版本。较新的版本让你能采用 Kotlin 的新特性，较旧的版本则让更多人能够使用你的库。

## 使用二进制兼容性验证器 {id=use-the-binary-compatibility-validator}

JetBrains 提供了[二进制兼容性验证器](https://github.com/Kotlin/binary-compatibility-validator)，帮助你检查不同版本的 API 是否保持二进制兼容。

这个工具以 Gradle 插件的形式提供，会为构建添加两个任务。

* `apiDump` 生成便于阅读的 `.api` 文件，描述库的 API。
* `apiCheck` 将已保存的 API 描述与本次构建编译出的类进行比较。

构建时，Gradle 的标准 `check` 任务会调用 `apiCheck`。如果检测到兼容性遭到破坏，构建就会失败。此时应手动运行 `apiDump`，比较新旧版本的差异。确认这些变更符合预期后，就可以更新版本控制系统中的 `.api` 文件。

验证器还为多平台库生成的 KLib 提供了[实验性的兼容性验证支持](https://github.com/Kotlin/binary-compatibility-validator?tab=readme-ov-file#experimental-klib-abi-validation-support)。

### Kotlin Gradle 插件中的二进制兼容性验证 {id=binary-compatibility-validation-in-the-kotlin-gradle-plugin}

<primary-label ref="experimental-general"/>

从 2.2.0 版开始，Kotlin Gradle 插件支持二进制兼容性验证。详见 [Kotlin Gradle 插件中的二进制兼容性验证](gradle-binary-compatibility-validation.md)。

## 显式指定返回类型 {id=specify-return-types-explicitly}

如 [Kotlin 编码规范](coding-conventions.md#coding-conventions-for-libraries)所述，API 中的函数返回类型和属性类型都应显式指定。另请参阅[显式 API 模式](api-guidelines-simplicity.md#use-explicit-api-mode)。

在下面的示例中，库作者创建了一个 `JsonDeserializer`，为了方便使用，又为 `Int` 定义了一个返回该反序列化器的扩展函数。

```kotlin
class JsonDeserializer<T>(private val fromJson: (String) -> T) {
    fun deserialize(input: String): T {
        ...
    }
}

fun Int.defaultDeserializer() = JsonDeserializer { ... }
```

假设作者随后将实现换成了 `JsonOrXmlDeserializer`。

```kotlin
class JsonOrXmlDeserializer<T>(
    private val fromJson: (String) -> T,
    private val fromXML: (String) -> T
) {
    fun deserialize(input: String): T {
        ...
    }
}

fun Int.defaultDeserializer() = JsonOrXmlDeserializer({ ... }, { ... })
```

原有功能仍然可用，还增加了反序列化 XML 的能力。但编译器推断出的函数返回类型随实现一起发生了变化，破坏了二进制兼容性。

## 避免向现有 API 函数添加参数 {id=avoid-adding-arguments-to-existing-api-functions}

向公开 API 添加没有默认值的参数，会同时破坏二进制兼容性和源码兼容性，因为用户在调用时必须提供更多信息。即使添加的是[带默认值的参数](functions.md#parameters-with-default-values)，也可能破坏兼容性。

假设 `lib.kt` 中有以下函数。

```kotlin
fun fib() = … // Returns zero
```

`client.kt` 中则有以下函数。

```kotlin
fun main() {
    println(fib()) // Prints zero
}
```

在 JVM 上编译这两个文件会生成 `LibKt.class` 和 `ClientKt.class`。

现在重新实现 `fib` 函数，让它返回斐波那契数列中的指定项，例如 `fib(3)` 返回 2，`fib(4)` 返回 3，依此类推。为了保留原来的无参调用行为，你将新参数的默认值设为零。

```kotlin
fun fib(input: Int = 0) = … // Returns Fibonacci member
```

你需要重新编译 `lib.kt`。你可能以为无需重新编译 `client.kt`，直接运行原来的类文件即可。

```shell
$ kotlin ClientKt.class
```

但这样做会出现 `NoSuchMethodError`。

```text
Exception in thread "main" java.lang.NoSuchMethodError: 'int LibKt.fib()'
       at LibKt.main(fib.kt:2)
       at LibKt.main(fib.kt)
       …
```

这是因为 Kotlin/JVM 编译器生成的字节码中，方法签名已经改变，破坏了二进制兼容性。

源码兼容性依然得以保留。如果重新编译这两个文件，程序就能像以前一样运行。

### 通过重载保持二进制兼容性 {id=use-overloads-to-preserve-binary-compatibility initial-collapse-state="collapsed" collapsible="true"}

向已发布的 API 添加可选参数时，可以使用 [`@IntroducedAt`](java-to-kotlin-interop.md#overloads-generation) 注解保持二进制兼容性。

为每个新增的可选参数添加这个注解，注明首次引入该参数的版本。例如：

```kotlin
fun fib(@IntroducedAt("1.1") input: Int = 0) = …
```

编译器会根据这些信息生成相应的隐藏重载。

为 JVM 编写 Kotlin 代码时，也可以在带有默认参数值的函数上使用 [`@JvmOverloads`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-overloads/) 注解来生成重载。

> `@JvmOverloads` 注解不能保证 Kotlin 调用方的二进制兼容性。修改已发布的 API 时，请使用 `@IntroducedAt` 注解或手动添加重载。
>
{style="warning"}

你也可以手动编写多个重载。例如，要让 `fib()` 接受一个 `Int` 参数，可以保留原来的无参函数，另加一个重载。

```kotlin
fun fib() = … 
fun fib(input: Int) = …
```

## 避免扩大或缩小返回类型的范围 {id=avoid-widening-or-narrowing-return-types}

在 API 演进过程中，你可能想调整函数返回类型的范围。例如，在下个版本中将返回类型从 `List` 改为 `Collection`，或从 `Collection` 改为 `List`。

如果用户希望按索引访问元素，你可能想将返回类型缩小到 `List`。反过来，如果发现数据没有自然顺序，你可能想将返回类型扩大到 `Collection`。

扩大返回类型的范围为什么会破坏兼容性很容易理解。例如，将 `List` 改为 `Collection` 会使所有依赖列表索引访问的代码无法继续使用。

缩小返回类型的范围，例如从 `Collection` 改为 `List`，看起来似乎更安全。虽然上面的改动可以保持源码兼容性，却仍然会破坏二进制兼容性。

假设 `Library.kt` 中有一个 `demo` 函数。

```kotlin
public fun demo(): Number = 3
```

`Client.kt` 中有调用这个函数的代码。

```kotlin
fun main() {
    println(demo()) // Prints 3
}
```

现在修改 `demo` 的返回类型，并且只重新编译 `Library.kt`。

```kotlin
fun demo(): Int = 3
```

在 JVM 上再次运行调用方程序时，就会出现以下错误。

```text
Exception in thread "main" java.lang.NoSuchMethodError: 'java.lang.Number Library.demo()'
        at ClientKt.main(call.kt:2)
        at ClientKt.main(call.kt)
        …
```

原因在于 `main` 方法的字节码中有这样一条指令。

```text
0: invokestatic  #12 // Method Library.demo:()Ljava/lang/Number;
```

JVM 试图调用一个名为 `demo`、返回 `Number` 的静态方法。这个签名的方法已经不存在了，因此二进制兼容性遭到破坏。

## 避免在 API 中使用数据类 {id=avoid-using-data-classes-in-your-api}

在日常开发中，编译器为数据类自动生成的函数非常方便。但在设计 API 时，这些函数会给兼容性带来额外的约束。

假设你的 API 使用了下面的数据类。

```kotlin
data class User(
    val name: String,
    val email: String
)
```

后来，你想添加一个名为 `active` 的属性。

```kotlin
data class User(
    val name: String,
    val email: String,
    val active: Boolean = true
)
```

这个改动会从两个方面破坏二进制兼容性。首先，生成的构造函数签名变了。其次，自动生成的 `copy` 方法的签名也变了。

在 Kotlin/JVM 上，`copy` 原来的签名如下。

```text
public final User copy(java.lang.String, java.lang.String)
```

添加 `active` 属性后，签名变为：

```text
public final User copy(java.lang.String, java.lang.String, boolean)
```

与构造函数一样，`copy` 签名的变化也破坏了二进制兼容性。

为了保留旧签名，可以手动编写次构造函数，并为 `copy` 提供与旧签名匹配的重载。这些额外工作会抵消数据类带来的便利。

另一个问题是，改变构造函数参数的顺序会影响编译器为解构声明生成的 `componentX` 方法。即便二进制兼容性没有受到影响，解构后各个值的含义也会改变，从而破坏行为兼容性。

## 避免更改注解目标 {id=avoid-changing-annotation-targets}

如果库公开了某个注解，请尽量避免在发布后修改该注解允许的目标。否则，用户重新编译原有代码时，同样的注解可能会应用到不同的元素上。

例如，如果注解只声明了 `AnnotationTarget.FIELD`，那么在属性上使用该注解时，若未显式指定使用处目标，注解就会应用到属性的幕后字段上。

```kotlin
@Target(AnnotationTarget.FIELD)
annotation class Example

class User {
    @Example
    val name: String = ""
}
```

如果后来增加了 `AnnotationTarget.PROPERTY`，同样的注解就会改为应用到属性本身。

```kotlin
@Target(AnnotationTarget.PROPERTY, AnnotationTarget.FIELD)
annotation class Example

class User {
    @Example
    val name: String = ""
}
```

这是因为 [Kotlin 编译器优先选择 `property` 目标，其次才是 `field` 目标](annotations.md#defaults-when-no-use-site-targets-are-specified)。只有在 `property` 不适用时，才会选择 `field`。

如果工具或框架期望在特定的生成元素上找到注解，这种变化就可能破坏兼容性。尤其要注意，Java 看不到以 `property` 为目标的注解。如果 Java 反射或 Java 注解处理器需要在幕后字段上找到注解，用户就必须显式指定 `field` 作为使用处目标。

```kotlin
class User {
    @field:Example
    val name: String = ""
}
```

## 使用 PublishedApi 注解的注意事项 {id=considerations-for-using-the-publishedapi-annotation}

Kotlin 允许库将内联函数作为公开 API 的一部分。对这些函数的调用会被内联到用户的代码中。为避免由此产生兼容性问题，公开的内联函数不能直接调用不属于公开 API 的声明。

如果需要从公开的内联函数调用库的内部 API，可以用 [`@PublishedApi`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-published-api/) 标注相应的内部声明。由于编译后的调用方代码中会包含对它的引用，这个声明实际上就成了公开 API 的一部分。修改它时必须像修改公有声明一样谨慎，因为改动可能影响二进制兼容性。

## 稳妥地推进 API 演进 {id=evolve-apis-pragmatically}

随着库的发展，有时需要删除或修改现有声明，即使这样做会破坏兼容性。下面介绍如何处理这种情况。

用户升级库后，项目源码中不应突然出现无法解析的 API 引用。计划移除公开 API 时，请先经过一个弃用周期，给用户留出迁移到替代方案的时间。

在旧声明上添加 [`@Deprecated`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-deprecated/) 注解，表明它将被替代。通过注解的参数提供重要的弃用信息。

* `message` 应说明改动的内容和原因。
* 尽量使用 `replaceWith` 参数，让工具能自动将调用迁移到新 API。
* 使用弃用级别分阶段弃用 API。详见 Kotlin 文档中的 [Deprecated](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-deprecated/)。

通常，使用已弃用的声明时，编译器起初应发出警告，之后再报错，最后才隐藏声明。这个过程应跨越多个次版本，让用户有时间调整项目。移除 API 等破坏性变更应只在发布主版本时进行。库也可以采用其他版本管理和弃用策略，但必须明确告知用户，让他们知道可以期待哪些兼容性保证。

更多信息请参阅 [Kotlin 演进原则](kotlin-evolution-principles.md#libraries)，或观看 Leonid Startsev 在 KotlinConf 2023 上的演讲[如何让客户端平稳适应 Kotlin API 的演进](https://www.youtube.com/watch?v=cCgXtpVPO-o&t=1468s)。

## 使用 RequiresOptIn 机制 {id=use-the-requiresoptin-mechanism}

Kotlin 标准库提供了[选择加入机制](opt-in-requirements.md)，让你可以要求用户在使用某部分 API 之前明确表示接受相关条件。要使用这个机制，需要定义标记注解，并用 [`@RequiresOptIn`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-requires-opt-in/) 标注这些标记注解。

借助这一机制，可以让用户了解 API 在源码兼容性和行为兼容性方面提供哪些保证。向库中引入新 API 时，这一点尤其重要。

如果决定使用这一机制，建议遵循以下做法。

* 为 API 的不同部分提供不同的保证。例如，可以将功能标记为预览版（_Preview_）、实验性（_Experimental_）或需谨慎使用（_Delicate_）。请在文档和 [KDoc 注释](kotlin-doc.md)中明确解释每个类别的含义，并提供恰当的警告消息。
* 如果库使用了实验性 API，请[将注解传递给你的用户](opt-in-requirements.md#propagate-opt-in-requirements)，让他们知道库所依赖的某些 API 仍在演进。
* 避免用选择加入机制弃用已有声明。请按[稳妥地推进 API 演进](#evolve-apis-pragmatically)一节所述使用 `@Deprecated`。

## 接下来读什么 {id=what-s-next}

如果还没有读过以下章节，可以继续了解这些主题。

* [降低认知负担](api-guidelines-minimizing-mental-complexity.md)介绍如何让用户更容易理解和使用 API。
* [编写实用的文档](api-guidelines-informative-documentation.md)系统介绍了编写文档的有效做法。
