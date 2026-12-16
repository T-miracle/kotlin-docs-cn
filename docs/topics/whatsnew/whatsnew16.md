[//]: # (title: Kotlin 1.6.0 新特性)

<web-summary>阅读 Kotlin 1.6.0 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2021 年 11 月 16 日](releases.md#release-history)_

Kotlin 1.6.0 引入了新的语言特性，优化并改进了现有功能，还对 Kotlin 标准库做了大量改进。

也可以阅读[发布公告](https://blog.jetbrains.com/kotlin/2021/11/kotlin-1-6-0-is-released/)了解主要变更。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 语言 {id=language}

在 Kotlin 1.6.0 中，上一版本 1.5.30 提供预览的多项语言特性已进入稳定阶段：
* [对枚举、密封类型和布尔类型的 when 语句进行穷尽性检查](#stable-exhaustive-when-statements-for-enum-sealed-and-boolean-subjects)
* [将挂起函数类型用作超类型](#stable-suspending-functions-as-supertypes)
* [挂起转换](#stable-suspend-conversions)
* [实例化注解类](#stable-instantiation-of-annotation-classes)

此外，还改进了类型推断，并支持在类的类型形参上使用注解：
* [改进递归泛型类型的类型推断](#improved-type-inference-for-recursive-generic-types)
* [构建器推断变更](#changes-to-builder-inference)
* [支持在类的类型形参上使用注解](#support-for-annotations-on-class-type-parameters)

### 枚举、密封类型和布尔类型的 when 语句穷尽性检查进入稳定阶段 {id=stable-exhaustive-when-statements-for-enum-sealed-and-boolean-subjects}

_穷尽式_ [`when`](control-flow.md#when-expressions-and-statements) 语句的分支覆盖主体表达式所有可能的类型或值，也可以只列出部分类型，再用 `else` 分支覆盖其余情况。这样就能处理所有可能的情况，提高代码的安全性。

我们即将禁止不穷尽的 `when` 语句，使其行为与 `when` 表达式一致。为了平稳迁移，Kotlin 1.6.0 会在以枚举、密封类型或布尔值为判断对象的 `when` 语句未覆盖所有情况时发出警告。这些警告将在后续版本中提升为错误。

```kotlin
sealed class Contact {
    data class PhoneCall(val number: String) : Contact()
    data class TextMessage(val number: String) : Contact()
}

fun Contact.messageCost(): Int =
    when(this) { // Error: 'when' expression must be exhaustive
        is Contact.PhoneCall -> 42
    }

fun sendMessage(contact: Contact, message: String) {
    // Starting with 1.6.0

    // Warning: Non exhaustive 'when' statements on Boolean will be
    // prohibited in 1.7, add 'false' branch or 'else' branch instead 
    when(message.isEmpty()) {
        true -> return
    }
    // Warning: Non exhaustive 'when' statements on sealed class/interface will be
    // prohibited in 1.7, add 'is TextMessage' branch or 'else' branch instead
    when(contact) {
        is Contact.PhoneCall -> TODO()
    }
}
```

有关此项变更及其影响的详细说明，请参阅[这条 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-47709)。

### 将挂起函数类型用作超类型的功能进入稳定阶段 {id=stable-suspending-functions-as-supertypes}

实现挂起函数类型的功能在 Kotlin 1.6.0 中已[稳定](components-stability.md)。此前，[1.5.30](whatsnew1530.md#suspending-functions-as-supertypes) 提供了此功能的预览版。

设计使用 Kotlin 协程且接受挂起函数类型的 API 时，此功能非常有用。现在可以将所需行为封装在实现挂起函数类型的独立类中，简化代码。

```kotlin
class MyClickAction : suspend () -> Unit {
    override suspend fun invoke() { TODO() }
}

fun launchOnClick(action: suspend () -> Unit) {}
```

在以前只能使用 lambda 表达式和挂起函数引用的位置，现在也可以使用此类的实例，例如 `launchOnClick(MyClickAction())`。

受实现方式限制，目前有两点需要注意：
* 超类型列表中不能混用普通函数类型和挂起函数类型。
* 不能同时使用多个挂起函数类型作为超类型。

### 挂起转换进入稳定阶段 {id=stable-suspend-conversions}

从普通函数类型转换为挂起函数类型的功能已在 Kotlin 1.6.0 中[稳定](components-stability.md)。从 1.4.0 开始，此功能已支持函数字面量和可调用引用。在 1.6.0 中，所有形式的表达式都支持这种转换。调用函数时，如果形参要求挂起函数类型，现在可以传入任何具有合适普通函数类型的表达式，编译器会自动执行隐式转换。

```kotlin
fun getSuspending(suspending: suspend () -> Unit) {}

fun suspending() {}

fun test(regular: () -> Unit) {
    getSuspending { }           // OK
    getSuspending(::suspending) // OK
    getSuspending(regular)      // OK
}
```

### 注解类实例化进入稳定阶段 {id=stable-instantiation-of-annotation-classes}

Kotlin 1.5.30 在 JVM 平台上[引入了](whatsnew1530.md#instantiation-of-annotation-classes)实例化注解类的实验性支持。从 1.6.0 开始，Kotlin/JVM 和 Kotlin/JS 都默认启用此特性。

在[这份 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/annotation-instantiation.md)中详细了解注解类的实例化。

### 改进递归泛型类型的类型推断 {id=improved-type-inference-for-recursive-generic-types}

Kotlin 1.5.30 改进了递归泛型类型的类型推断，允许仅根据相应类型形参的上界推断出类型实参。此前需要通过编译器选项启用此项改进。从 1.6.0 开始，默认启用。

```kotlin
// Before 1.5.30
val containerA = PostgreSQLContainer<Nothing>(DockerImageName.parse("postgres:13-alpine")).apply {
  withDatabaseName("db")
  withUsername("user")
  withPassword("password")
  withInitScript("sql/schema.sql")
}

// With compiler option in 1.5.30 or by default starting with 1.6.0
val containerB = PostgreSQLContainer(DockerImageName.parse("postgres:13-alpine"))
  .withDatabaseName("db")
  .withUsername("user")
  .withPassword("password")
  .withInitScript("sql/schema.sql")
```

### 构建器推断变更 {id=changes-to-builder-inference}

构建器推断是一种适用于泛型构建器函数调用的类型推断方式。它能根据 lambda 实参内部调用提供的类型信息，推断外层调用的类型实参。

我们做了多项调整，使构建器推断更接近全面稳定。从 1.6.0 开始：
* 在构建器 lambda 表达式中，可以调用返回尚未推断出的类型实例的函数，无需再指定 [1.5.30 引入的](whatsnew1530.md#eliminating-builder-inference-restrictions) `-Xunrestricted-builder-inference` 编译器选项。
* 启用 `-Xenable-builder-inference` 后，编写自定义构建器时可以省略 [`@BuilderInference`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-builder-inference/) 注解。

    > 请注意，这些构建器的使用方也必须指定同一个编译器选项 `-Xenable-builder-inference`。
    >
    {style="warning"}

* 启用 `-Xenable-builder-inference` 后，如果常规类型推断无法获取足够的类型信息，就会自动启用构建器推断。

[了解如何编写自定义泛型构建器](using-builders-with-builder-inference.md)。

### 支持在类的类型形参上使用注解 {id=support-for-annotations-on-class-type-parameters}

现在可以在类的类型形参上使用注解，例如：

```kotlin
@Target(AnnotationTarget.TYPE_PARAMETER)
annotation class BoxContent

class Box<@BoxContent T> {}
```

所有类型形参上的注解都会写入 JVM 字节码，以便注解处理器使用。

有关促成此项变更的使用场景，请参阅这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-43714)。

详细了解[注解](annotations.md)。

## 延长对旧版 API 的支持周期 {id=supporting-previous-api-versions-for-a-longer-period}

从 Kotlin 1.6.0 开始，除了当前稳定版 API，我们支持的旧版 API 数量也从两个增加到三个。目前支持的版本为 1.3、1.4、1.5 和 1.6。

## Kotlin/JVM

从 1.6.0 开始，Kotlin/JVM 编译器可以生成字节码版本对应 JVM 17 的类。新版语言还实现了路线图中规划的可重复注解支持和委托属性优化：
* [JVM 1.8 目标支持保留至运行时的可重复注解](#repeatable-annotations-with-runtime-retention-for-1-8-jvm-target)
* [优化在指定 KProperty 实例上调用 get/set 的委托属性](#optimize-delegated-properties-which-call-get-set-on-the-given-kproperty-instance)

### JVM 1.8 目标支持保留至运行时的可重复注解 {id=repeatable-annotations-with-runtime-retention-for-1-8-jvm-target}

Java 8 引入的[可重复注解](https://docs.oracle.com/javase/tutorial/java/annotations/repeating.html)可以在同一个代码元素上应用多次。在 Java 代码中，需要声明两种注解：带有 [`@java.lang.annotation.Repeatable`](https://docs.oracle.com/javase/8/docs/api/java/lang/annotation/Repeatable.html) 标记的可重复注解本身，以及用于保存其多个值的容器注解。

Kotlin 也支持可重复注解，只需在注解声明上添加 [`@kotlin.annotation.Repeatable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-repeatable/)。在 1.6.0 之前，此功能仅支持 `SOURCE` 保留策略，也不兼容 Java 的可重复注解。Kotlin 1.6.0 取消了这些限制。现在，`@kotlin.annotation.Repeatable` 支持任意保留策略，并使注解在 Kotlin 和 Java 中均可重复使用。Kotlin 现在也支持 Java 的可重复注解。

可以自行声明容器注解，也可以由编译器自动生成。例如：
* 如果注解 `@Tag` 带有 `@kotlin.annotation.Repeatable` 标记，Kotlin 编译器会自动生成名为 `@Tag.Container` 的容器注解类：

    ```kotlin
    @Repeatable 
    annotation class Tag(val name: String)

    // The compiler generates @Tag.Container containing annotation
    ```

* 要为容器注解指定自定义名称，请使用 [`@kotlin.jvm.JvmRepeatable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvmrepeatable/) 元注解，并将显式声明的容器注解类作为实参传入：

    ```kotlin
    @JvmRepeatable(Tags::class)
    annotation class Tag(val name: String)
    
    annotation class Tags(val value: Array<Tag>)
    ```

Kotlin 反射现在通过新函数 [`KAnnotatedElement.findAnnotations()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.full/find-annotations.html) 同时支持 Kotlin 和 Java 的可重复注解。

在[这份 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/repeatable-annotations.md)中详细了解 Kotlin 的可重复注解。

### 优化在指定 KProperty 实例上调用 get/set 的委托属性 {id=optimize-delegated-properties-which-call-get-set-on-the-given-kproperty-instance}

我们优化了生成的 JVM 字节码，省去了 `$delegate` 字段，改为直接访问被引用的属性。

例如，请看以下代码：

```kotlin
class Box<T> {
    private var impl: T = ...

    var content: T by ::impl
}
```

Kotlin 不再生成 `content$delegate` 字段。`content` 的属性访问器会直接访问 `impl`，跳过委托属性的 `getValue` 和 `setValue` 运算符，因此无需创建 [`KProperty`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-property/index.html) 类型的属性引用对象。

感谢 Google 的同事实现了这项优化！

详细了解[委托属性](delegated-properties.md)。

## Kotlin/Native

Kotlin/Native 获得了多项改进和组件更新，其中一些仍处于预览阶段：
* [新内存管理器预览](#preview-of-the-new-memory-manager)
* [支持 Xcode 13](#support-for-xcode-13)
* [在任意受支持的主机上编译 Windows 目标](#compilation-of-windows-targets-on-any-host)
* [LLVM 与链接器更新](#llvm-and-linker-updates)
* [性能改进](#performance-improvements)
* [与 JVM 和 JS IR 后端统一编译器插件 ABI](#unified-compiler-plugin-abi-with-jvm-and-js-ir-backends)
* [为 klib 链接失败提供详细错误消息](#detailed-error-messages-for-klib-linkage-failures)
* [重新设计未捕获异常的处理 API](#reworked-unhandled-exception-handling-api)

### 新内存管理器预览 {id=preview-of-the-new-memory-manager}

> 新的 Kotlin/Native 内存管理器处于[实验阶段](components-stability.md)，随时可能更改或移除。此功能需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48525) 反馈。
>
{style="warning"}

在 Kotlin 1.6.0 中，可以试用新版 Kotlin/Native 内存管理器的开发者预览版。它进一步缩小了 JVM 和 Native 平台之间的差异，让多平台项目的开发体验更加一致。

其中一项显著变化是，顶层属性与 Kotlin/JVM 一样采用惰性初始化。首次访问同一文件中的某个顶层属性或函数时，才会初始化该文件中的顶层属性。此模式还包含全局过程间优化（仅对发行版二进制文件启用），用于移除多余的初始化检查。

我们最近发布了一篇介绍新内存管理器的[博客文章](https://blog.jetbrains.com/kotlin/2021/08/try-the-new-kotlin-native-memory-manager-development-preview/)，其中介绍了当前进展，并提供了几个演示项目。也可以直接按照[迁移说明](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/NEW_MM.md)试用。请在自己的项目中测试新内存管理器，并通过问题跟踪系统 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48525) 反馈。

### 支持 Xcode 13 {id=support-for-xcode-13}

Kotlin/Native 1.6.0 支持当时最新的 Xcode 13。你可以升级 Xcode，继续开发面向 Apple 操作系统的 Kotlin 项目。

> Kotlin 1.6.0 尚不支持 Xcode 13 新增的库。我们计划在后续版本中增加支持。
>
{style="note"}

### 在任意受支持的主机上编译 Windows 目标 {id=compilation-of-windows-targets-on-any-host}

从 1.6.0 开始，编译 Windows 目标 `mingwX64` 和 `mingwX86` 无需使用 Windows 主机。任何支持 Kotlin/Native 的主机都可以编译它们。

### LLVM 与链接器更新 {id=llvm-and-linker-updates}

我们调整了 Kotlin/Native 底层使用的 LLVM 依赖项，带来了以下改进：
* 将 LLVM 更新至 11.1.0。
* 减小了依赖项体积。例如，在 macOS 上，体积从上一版本的约 1200 MB 减小至约 300 MB。
* [移除了对 `ncurses5` 库的依赖](https://youtrack.jetbrains.com/issue/KT-42693)，因为现代 Linux 发行版中已不再提供该库。

除了更新 LLVM，Kotlin/Native 现在还为 MinGW 目标使用 LLVM 项目中的 [LLD](https://lld.llvm.org/) 链接器。与之前的 ld.bfd 相比，LLD 具有多项优势，有助于我们提高生成的二进制文件的运行时性能，并为 MinGW 目标提供编译器缓存支持。请注意，LLD [在链接 DLL 时需要导入库](whatsnew1530.md#deprecation-of-linkage-against-dlls-without-import-libraries-for-mingw-targets)。详情请参阅[这条 Stack Overflow 讨论](https://stackoverflow.com/questions/3573475/how-does-the-import-library-work-details/3573527/#3573527)。

### 性能改进 {id=performance-improvements}

Kotlin/Native 1.6.0 带来了以下性能改进：

* 编译时间：默认对 `linuxX64` 和 `iosArm64` 目标启用编译器缓存，加快调试模式下除首次编译外的大部分编译。测试项目的测量结果显示速度提升了约 200%。从 Kotlin 1.5.0 开始，这些目标就可以通过[额外的 Gradle 属性](whatsnew15.md#performance-improvements)启用编译器缓存。现在可以移除这些属性。
* 运行时：得益于生成的 LLVM 代码的优化，使用 `for` 循环遍历数组的速度最高提升了 12%。

### 与 JVM 和 JS IR 后端统一编译器插件 ABI {id=unified-compiler-plugin-abi-with-jvm-and-js-ir-backends}

> Kotlin/Native 使用通用 IR 编译器插件 ABI 的选项处于[实验阶段](components-stability.md)，随时可能更改或移除。此选项需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-48595) 反馈。
>
{style="warning"}

在早期版本中，由于 ABI 不同，编译器插件作者必须为 Kotlin/Native 单独提供构件。

从 1.6.0 开始，Kotlin Multiplatform Gradle 插件可以为 Kotlin/Native 使用与 JVM 和 JS IR 后端相同的可嵌入式编译器 JAR 文件。现在，Native 和其他受支持的平台可以共用同一编译器插件构件，编译器插件的开发体验也因此更加统一。

此功能仍处于预览阶段，需要显式启用。要为 Kotlin/Native 使用通用编译器插件构件，请在 `gradle.properties` 中添加 `kotlin.native.useEmbeddableCompilerJar=true`。

我们计划让 Kotlin/Native 默认使用可嵌入式编译器 JAR 文件，因此很希望了解预览版的实际使用效果。

如果你是编译器插件作者，请试用此模式并检查插件是否正常工作。根据插件的结构，可能需要执行一些迁移步骤。请参阅[这条 YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-48595)中的迁移说明，并在评论中反馈意见。

### 为 klib 链接失败提供详细错误消息 {id=detailed-error-messages-for-klib-linkage-failures}

Kotlin/Native 编译器现在会为 klib 链接错误提供详细的错误消息，清楚地描述问题，并说明可能的原因和解决方法。

例如：
* 1.5.30:

    ```text
    e: java.lang.IllegalStateException: IrTypeAliasSymbol expected: Unbound public symbol for public kotlinx.coroutines/CancellationException|null[0]
    <stack trace>
    ```

* 1.6.0:

    ```text
    e: The symbol of unexpected type encountered during IR deserialization: IrClassPublicSymbolImpl, kotlinx.coroutines/CancellationException|null[0].
    IrTypeAliasSymbol is expected.
    
    This could happen if there are two libraries, where one library was compiled against the different version of the other library than the one currently used in the project.
    Please check that the project configuration is correct and has consistent versions of dependencies.
    
    The list of libraries that depend on "org.jetbrains.kotlinx:kotlinx-coroutines-core (org.jetbrains.kotlinx:kotlinx-coroutines-core-macosx64)" and may lead to conflicts:
    <list of libraries and potential version mismatches>
    
    Project dependencies:
    <dependencies tree>
    ```

### 重新设计未捕获异常的处理 API {id=reworked-unhandled-exception-handling-api}

我们统一了 Kotlin/Native 运行时对未捕获异常的处理方式，并通过 `processUnhandledException(throwable: Throwable)` 函数公开默认处理逻辑，供 `kotlinx.coroutines` 等自定义执行环境使用。使用新的[内存管理器](#preview-of-the-new-memory-manager)时，`Worker.executeAfter()` 的操作中未被捕获的异常也会按此方式处理。

API 改进还涉及通过 `setUnhandledExceptionHook()` 设置的钩子。以前，Kotlin/Native 运行时将未捕获异常传给钩子并调用后，钩子就会重置，程序也会立即终止。现在，钩子可以多次调用。如果希望程序每次遇到未捕获异常时都终止，可以不调用 `setUnhandledExceptionHook()` 设置钩子，或者确保在钩子末尾调用 `terminateWithUnhandledException()`。这样就能先将异常发送到第三方崩溃报告服务（如 Firebase Crashlytics），再终止程序。不过，对于从 `main()` 传播出来或跨越互操作边界的异常，即使钩子没有调用 `terminateWithUnhandledException()`，程序也一定会终止。

## Kotlin/JS

我们继续完善 Kotlin/JS 编译器的 IR 后端，推动其进入稳定阶段。Kotlin/JS 现已提供[禁用 Node.js 和 Yarn 下载的选项](#option-to-use-pre-installed-node-js-and-yarn)。

### 可选择使用预装的 Node.js 和 Yarn {id=option-to-use-pre-installed-node-js-and-yarn}

构建 Kotlin/JS 项目时，现在可以禁用 Node.js 和 Yarn 的下载，直接使用主机上已安装的版本。在无法联网的服务器（例如 CI 服务器）上构建项目时，此功能尤其有用。

要禁用外部组件下载，请在 `build.gradle(.kts)` 中添加以下内容：

* Yarn:

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">
    
    ```kotlin
    rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin> {
        rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension>().download = false // or true for default behavior
    }
    ```
    
    </tab>
    <tab title="Groovy" group-key="groovy">
    
    ```groovy
    rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin) {
        rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).download = false
    }
    ```
    
    </tab>
    </tabs>

* Node.js:

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">
    
    ```kotlin
    rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsRootPlugin> {
        rootProject.the<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsRootExtension>().download = false // or true for default behavior
    }
     
    ```
    
    </tab>
    <tab title="Groovy" group-key="groovy">
    
    ```groovy
    rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsRootPlugin) {
        rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsRootExtension).download = false
    }
    ```
    
    </tab>
    </tabs>

## Kotlin Gradle 插件 {id=kotlin-gradle-plugin}

在 Kotlin 1.6.0 中，用于编写编译器插件的 `KotlinGradleSubplugin` 类的弃用级别已提升为 `ERROR`。我们将在后续版本中移除此类。请改用 `KotlinCompilerPluginSupportPlugin` 类。

我们移除了 `kotlin.useFallbackCompilerSearch` 构建选项以及 `noReflect` 和 `includeRuntime` 编译器选项。`useIR` 编译器选项已隐藏，将在后续版本中移除。

详细了解 Kotlin Gradle 插件[目前支持的编译器选项](gradle-compiler-options.md)。

## 标准库 {id=standard-library}

1.6.0 版标准库将部分实验性特性提升至稳定阶段，引入了新功能，并统一了跨平台行为：

* [新增按行读取输入的函数](#new-readline-functions)
* [typeOf() 进入稳定阶段](#stable-typeof)
* [集合构建器进入稳定阶段](#stable-collection-builders)
* [Duration API 进入稳定阶段](#stable-duration-api)
* [使用正则表达式将字符串拆分为序列](#splitting-regex-into-a-sequence)
* [整数的循环移位操作](#bit-rotation-operations-on-integers)
* [JS 中 replace() 和 replaceFirst() 的变更](#changes-for-replace-and-replacefirst-in-js)
* [现有 API 改进](#improvements-to-the-existing-api)
* [弃用项](#deprecations)

### 新增按行读取输入的函数 {id=new-readline-functions}

Kotlin 1.6.0 提供了处理标准输入的新函数 [`readln()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/readln.html) 和 [`readlnOrNull()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/readln-or-null.html)。

> 目前，这些新函数仅适用于 JVM 和 Native 目标平台。
>
{style="note"}

|**早期版本**|**1.6.0 中的替代方案**|**用法**|
| --- | --- | --- |
|`readLine()!!`|`readln()`|从标准输入读取并返回一行。如果已到达文件末尾（EOF），则抛出 `RuntimeException`。|
|`readLine()`|`readlnOrNull()`|从标准输入读取并返回一行。如果已到达文件末尾（EOF），则返回 `null`。|

读取一行输入时无需使用 `!!`，有助于降低新手的学习门槛，也让 Kotlin 教学更简单。为了与对应的输出函数 `println()` 保持一致，新函数名将表示“行”的部分缩写为 `ln`。

```kotlin
println("What is your nickname?")
val nickname = readln()
println("Hello, $nickname!")
```

```kotlin
fun main() {
//sampleStart
    var sum = 0
    while (true) {
        val nextLine = readlnOrNull().takeUnless { 
            it.isNullOrEmpty() 
        } ?: break
        sum += nextLine.toInt()
    }
    println(sum)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.6"}

在 IDE 代码补全中，原有的 `readLine()` 函数的优先级会低于 `readln()` 和 `readlnOrNull()`。IDE 代码检查也会建议使用新函数来替代旧的 `readLine()`。

我们计划在后续版本中逐步弃用 `readLine()` 函数。

### typeOf() 进入稳定阶段 {id=stable-typeof}

1.6.0 发布了[稳定版](components-stability.md)的 [`typeOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/type-of.html) 函数，完成了[路线图上的一项重要任务](https://youtrack.jetbrains.com/issue/KT-45396)。

[从 1.3.40 开始](https://blog.jetbrains.com/kotlin/2019/06/kotlin-1-3-40-released/)，JVM 平台就以实验性 API 的形式提供了 `typeOf()`。现在可以在任何 Kotlin 平台上使用它，获取编译器能够推断出的任意 Kotlin 类型的 [`KType`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-type/#kotlin.reflect.KType) 表示：

```kotlin
inline fun <reified T> renderType(): String {
    val type = typeOf<T>()
    return type.toString()
}

fun main() {
    val fromExplicitType = typeOf<Int>()
    val fromReifiedType = renderType<List<Int>>()
}
```

### 集合构建器进入稳定阶段 {id=stable-collection-builders}

在 Kotlin 1.6.0 中，集合构建器函数已进入[稳定阶段](components-stability.md)。集合构建器返回的集合现在可以在只读状态下序列化。

现在无需添加选择加入注解，即可使用 [`buildMap()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-map.html)、[`buildList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-list.html) 和 [`buildSet()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-set.html)：

```kotlin
fun main() {
//sampleStart
    val x = listOf('b', 'c')
    val y = buildList {
        add('a')
        addAll(x)
        add('d')
    }
    println(y)  // [a, b, c, d]
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}

### Duration API 进入稳定阶段 {id=stable-duration-api}

用于以不同时间单位表示时长的 [Duration](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/) 类已进入[稳定阶段](components-stability.md)。1.6.0 中的 Duration API 有以下变化：

* [`toComponents()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/to-components.html) 函数将时长分解为天、小时、分钟、秒和纳秒。现在，第一个分量的类型从 `Int` 改为 `Long`。以前，超出 `Int` 范围的值会被限制在该范围内。使用 `Long` 后，可以分解整个时长取值范围内的任意值，超出 `Int` 范围的值也不会被截断。

* `DurationUnit` 现在是独立的枚举类，在 JVM 上不再是 `java.util.concurrent.TimeUnit` 的类型别名。我们没有找到 `typealias DurationUnit = TimeUnit` 明显有用的场景，而且通过类型别名暴露 `TimeUnit` API 可能会让 `DurationUnit` 用户感到困惑。

* 根据社区反馈，我们恢复了 `Int.seconds` 等扩展属性。为了限制其适用范围，我们将它们放在 `Duration` 类的伴生对象中。IDE 仍然可以在代码补全中推荐这些扩展，并自动从伴生对象导入。今后我们计划仅在预期类型为 `Duration` 时提供这种补全。

  ```kotlin
  import kotlin.time.Duration.Companion.seconds
  
  fun main() {
  //sampleStart
      val duration = 10000
      println("There are ${duration.seconds.inWholeMinutes} minutes in $duration seconds")
      // There are 166 minutes in 10000 seconds
  //sampleEnd
  }
  ```
  {kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}
  
  对于以前引入的 `Duration.seconds(Int)` 等伴生对象函数，以及已弃用的 `Int.seconds` 等顶层扩展，建议改用 `Duration.Companion` 中的新扩展。

  > 替换时，旧的顶层扩展与新的伴生对象扩展之间可能产生歧义。执行自动迁移前，请确保使用通配符导入 kotlin.time 包，即 `import kotlin.time.*`。
  >
  {style="note"}


### 使用正则表达式将字符串拆分为序列 {id=splitting-regex-into-a-sequence}

`Regex.splitToSequence(CharSequence)` 和 `CharSequence.splitToSequence(Regex)` 函数已进入[稳定阶段](components-stability.md)。它们以给定正则表达式的匹配项为分隔符拆分字符串，以[序列（Sequence）](sequences.md)的形式返回结果，因此后续操作可以惰性执行：

```kotlin
fun main() {
//sampleStart
    val colorsText = "green, red, brown&blue, orange, pink&green"
    val regex = "[,\\s]+".toRegex()
    val mixedColor = regex.splitToSequence(colorsText)
    // or
    // val mixedColor = colorsText.splitToSequence(regex)
        .onEach { println(it) }
        .firstOrNull { it.contains('&') }
    println(mixedColor) // "brown&blue"
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5" validate="false"}

### 整数的循环移位操作 {id=bit-rotation-operations-on-integers}

Kotlin 1.6.0 中，位运算函数 `rotateLeft()` 和 `rotateRight()` 已进入[稳定阶段](components-stability.md)。这两个函数分别将数字的二进制表示向左或向右循环移动指定位数：

```kotlin
fun main() {
//sampleStart
    val number: Short = 0b10001
    println(number
        .rotateRight(2)
        .toString(radix = 2)) // 100000000000100
    println(number
        .rotateLeft(2)
        .toString(radix = 2))  // 1000100
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.6"}

### JS 中 replace() 和 replaceFirst() 的变更 {id=changes-for-replace-and-replacefirst-in-js}

在 Kotlin 1.6.0 之前，当替换字符串包含捕获组引用时，正则表达式函数 [`replace()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-regex/replace.html) 和 [`replaceFirst()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-regex/replace-first.html) 在 Java 和 JS 中的行为不同。为了统一各个目标平台上的行为，我们修改了这两个函数在 JS 中的实现。

替换字符串中出现的 `${name}` 或 `$index` 会被替换为具有指定名称或索引的捕获组匹配到的子序列：
* `$index`：`$` 后的第一个数字始终视为组引用的一部分。后续数字只有在加入后仍能构成有效的组引用时，才会计入 `index`。只有字符 `0` 至 `9` 可以作为组引用中的数字。捕获组的索引从 1 开始，索引 0 表示整个匹配结果。
* `${name}`：`name` 可以包含拉丁字母 `a` 至 `z`、`A` 至 `Z` 或数字 `0` 至 `9`，首字符必须为字母。

    > 目前只有 JVM 支持在替换模式中使用命名捕获组。
    >
    {style="note"}

* 要将替换字符串中的下一个字符按字面值处理，请使用反斜杠 `\`：

    ```kotlin
    fun main() {
    //sampleStart
        println(Regex("(.+)").replace("Kotlin", """\$ $1""")) // $ Kotlin
        println(Regex("(.+)").replaceFirst("1.6.0", """\\ $1""")) // \ 1.6.0
    //sampleEnd
    }
    ```
    {kotlin-runnable="true" kotlin-min-compiler-version="1.6"}

    如果整个替换字符串都需要按字面值处理，可以使用 [`Regex.escapeReplacement()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-regex/escape-replacement.html)。

### 现有 API 改进 {id=improvements-to-the-existing-api}

* 1.6.0 为 `Comparable.compareTo()` 添加了中缀扩展函数。现在可以用中缀形式比较两个对象的顺序：

    ```kotlin
     class WrappedText(val text: String) : Comparable<WrappedText> {
         override fun compareTo(other: WrappedText): Int =
             this.text compareTo other.text
    }
    ```

* 为统一所有平台上的实现，JS 中的 `Regex.replace()` 也不再内联。
* `String` 的 `compareTo()` 和 `equals()` 函数以及 `CharSequence` 的 `isBlank()` 函数在 JS 和 JVM 上的行为现在完全一致。此前，处理非 ASCII 字符时会有差异。

### 弃用项 {id=deprecations}

Kotlin 1.6.0 开始逐步弃用部分仅适用于 JS 的标准库 API，目前使用时会发出警告。

#### 字符串函数 concat()、match() 和 matches() {id=concat-match-and-matches-string-functions}

* 要将字符串与另一对象的字符串表示拼接起来，请用 `plus()` 替代 `concat()`。
* 要在输入中查找正则表达式的所有匹配项，请用 `Regex` 类的 `findAll()` 替代 `String.match(regex: String)`。
* 要检查正则表达式是否匹配整个输入，请用 `Regex` 类的 `matches()` 替代 `String.matches(regex: String)`。

#### 接受比较函数的数组 sort() 函数 {id=sort-on-arrays-taking-comparison-functions}

我们弃用了根据传入的比较函数对数组排序的 `Array<out T>.sort()` 函数以及 `ByteArray.sort()`、`ShortArray.sort()`、`IntArray.sort()`、`LongArray.sort()`、`FloatArray.sort()`、`DoubleArray.sort()` 和 `CharArray.sort()` 内联函数。请改用标准库中的其他数组排序函数。

详情请参阅[集合排序](collection-ordering.md)一节。

## 工具 {id=tools}

### Kotlin 代码覆盖率工具 Kover {id=kover-a-code-coverage-tool-for-kotlin}

> Kover Gradle 插件处于实验阶段。欢迎在 [GitHub](https://github.com/Kotlin/kotlinx-kover/issues) 上反馈。
>
{style="warning"}

Kotlin 1.6.0 推出了 Kover，这是一个用于 [IntelliJ](https://github.com/JetBrains/intellij-coverage) 和 [JaCoCo](https://github.com/jacoco/jacoco) Kotlin 代码覆盖率代理的 Gradle 插件，支持包括内联函数在内的所有语言结构。

可以访问 Kover 的 [GitHub 仓库](https://github.com/Kotlin/kotlinx-kover)或观看以下视频了解详情：

<video src="https://www.youtube.com/v/jNu5LY9HIbw" title="Kover 代码覆盖率插件"/>

## 协程 1.6.0-RC {id=coroutines-160-rc}

`kotlinx.coroutines` [1.6.0-RC](https://github.com/Kotlin/kotlinx.coroutines/releases/tag/1.6.0-RC) 带来了多项新特性和改进：

* 支持[新版 Kotlin/Native 内存管理器](#preview-of-the-new-memory-manager)
* 引入调度器_视图_ API，可以在不创建额外线程的情况下限制并行度
* 目标版本从 Java 6 升级至 Java 8
* `kotlinx-coroutines-test` 提供重新设计的 API 并支持多平台
* 引入 [`CopyableThreadContextElement`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-copyable-thread-context-element/index.html)，使协程可以线程安全地写入 [`ThreadLocal`](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/lang/ThreadLocal.html) 变量

详情请参阅[变更日志](https://github.com/Kotlin/kotlinx.coroutines/releases/tag/1.6.0-RC)。

## 迁移到 Kotlin 1.6.0 {id=migrating-to-kotlin-160}

Kotlin 插件 1.6.0 可用后，IntelliJ IDEA 和 Android Studio 会提示你更新插件。

要将现有项目迁移到 Kotlin 1.6.0，请将 Kotlin 版本改为 `1.6.0`，然后重新导入 Gradle 或 Maven 项目。[了解如何更新到 Kotlin 1.6.0](releases.md#update-to-a-new-kotlin-version)。

要使用 Kotlin 1.6.0 创建新项目，请更新 Kotlin 插件，然后通过 **File** | **New** | **Project** 启动项目向导。

可以从 [GitHub 发布页面](https://github.com/JetBrains/kotlin/releases/tag/v1.6.0)下载新版命令行编译器。

Kotlin 1.6.0 是一个功能版本，可能引入与早期语言版本编写的代码不兼容的变更。详细列表请参阅 [Kotlin 1.6 兼容性指南](compatibility-guide-16.md)。
