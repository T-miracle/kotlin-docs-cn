[//]: # (title: Kotlin 2.3.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 2.2 迁移到 Kotlin 2.3 时参考。
本文还介绍了与工具相关的变更。

## 基本术语 {id=basic-terms}

本文从以下几个方面讨论兼容性。

- _源码兼容性_。如果某项变更使原本能顺利编译（没有错误或警告）的代码无法再通过编译，
  就破坏了源码兼容性。
- _二进制兼容性_。如果两个二进制构件可以相互替换而不会导致加载或链接错误，
  就称它们具有二进制兼容性。
- _行为兼容性_。如果同一程序在某项变更前后表现出不同的行为，
  该变更就破坏了行为兼容性。

以上定义仅适用于纯 Kotlin 代码。
从其他语言（例如 Java）调用 Kotlin 代码时的兼容性问题不在本文讨论范围内。

## 语言 {id=language}

### `-language-version` 停止支持 1.8 和 1.9 {id=drop-support-in-language-version-for-1-8-and-1-9}

> **问题** [KT-76343](https://youtrack.jetbrains.com/issue/KT-76343), [KT-76344](https://youtrack.jetbrains.com/issue/KT-76344).
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 2.3 开始，编译器不再支持 [`-language-version=1.8`](compiler-reference.md#language-version-version)。
> 非 JVM 平台也停止支持 `-language-version=1.9`。
>
> **弃用过程**
>
> - 2.2.0 将 `-language-version` 设为 1.8 或 1.9 时发出警告。
> - 2.3.0 在任何平台上将 `-language-version` 设为 1.8，或在非 JVM 平台上将其设为 1.9 时，将警告升级为错误。

### 涉及类型别名的推断类型违反上界约束时报错 {id=report-upper-bound-constraint-violation-errors-for-inferred-types-with-typealiases}

> **问题** [KTLC-287](https://youtrack.jetbrains.com/issue/KTLC-287)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 此前，编译器从不报告推断类型违反上界约束的错误。
> Kotlin 2.3.0 修复了这一问题，现在会对所有类型形参一致地报告此错误。
>
> **弃用过程**
>
> - 2.2.20 隐式类型实参违反上界约束时发出弃用警告。
> - 2.3.0 将隐式类型实参的 `UPPER_BOUND_VIOLATED` 警告升级为错误。

### 禁止在 `inline` 和 `crossinline` lambda 表达式上使用 `@JvmSerializableLambda` 注解 {id=prohibit-jvmserializablelambda-annotation-on-inline-and-crossinline-lambdas}

> **问题** [KTLC-9](https://youtrack.jetbrains.com/issue/KTLC-9)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 不能再将 `@JvmSerializableLambda` 注解应用于 `inline` 或 `crossinline` lambda 表达式。
> 这些 lambda 表达式无法序列化，因此应用 `@JvmSerializableLambda` 并无效果。
>
> **弃用过程**
>
> - 2.1.20 将 `@JvmSerializableLambda` 应用于 `inline` 或 `crossinline` lambda 表达式时发出警告。
> - 2.3.0 将警告升级为错误。可在渐进模式下启用此变更。

### 泛型签名不匹配时禁止将 Kotlin 接口委托给 Java 类 {id=prohibit-delegating-a-kotlin-interface-to-a-java-class-when-the-generic-signatures-don-t-match}

> **问题** [KTLC-267](https://youtrack.jetbrains.com/issue/KTLC-267)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果 Java 类通过非泛型重写来实现泛型接口方法，
> Kotlin 2.3.0 禁止将接口委托给该类。此前，允许这种委托会导致类型不匹配，并在运行时抛出 `ClassCastException`。
> 此变更将报错时机从运行时提前到编译时。
>
> **弃用过程**
>
> - 2.1.20 发出警告。
> - 2.3.0 将警告升级为错误。

### 弃用在未显式声明返回类型的表达式体函数中使用 `return` 的做法 {id=deprecate-use-of-return-in-expression-bodied-functions-without-explicit-return-type}

> **问题** [KTLC-288](https://youtrack.jetbrains.com/issue/KTLC-288)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于未显式声明返回类型的函数，
> Kotlin 现已弃用在其表达式体中使用 `return` 的做法。
>
> **弃用过程**
>
> - 2.3.0 发出警告。
> - 2.5.0 将警告升级为错误。

### 禁止通过类型别名继承可空超类型 {id=prohibit-inheritance-from-nullable-supertypes-introduced-via-typealias}

> **问题** [KTLC-279](https://youtrack.jetbrains.com/issue/KTLC-279)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 尝试通过类型别名继承可空类型时，Kotlin 现在会报错，
> 与直接继承可空超类型时的处理方式一致。
>
> **弃用过程**
>
> - 2.2.0 发出警告。
> - 2.3.0 将警告升级为错误。

### 统一顶层 lambda 表达式和调用实参的泛型签名生成方式 {id=unify-generic-signature-generation-for-top-level-lambdas-and-call-arguments}

> **问题** [KTLC-277](https://youtrack.jetbrains.com/issue/KTLC-277)
>
> **组件** 反射
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin 2.3.0 对顶层 lambda 表达式和作为调用实参传入的 lambda 表达式
> 使用相同的类型检查逻辑，确保两者的泛型签名生成方式一致。
>
> **弃用过程**
>
> - 2.3.0 引入新行为。此变更不适用于渐进模式。

### 禁止将具化类型形参推断为交集类型 {id=prohibit-reified-type-parameters-from-being-inferred-as-intersection-types}

> **问题** [KTLC-13](https://youtrack.jetbrains.com/issue/KTLC-13)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 禁止将具化类型形参推断为交集类型，
> 因为这可能导致运行时行为不正确。
>
> **弃用过程**
>
> - 2.1.0 将具化类型形参推断为交集类型时发出警告。
> - 2.3.0 将警告升级为错误。

### 禁止通过类型形参上界暴露可见性更低的类型 {id=prohibit-exposing-less-visible-types-through-type-parameter-bounds}

> **问题** [KTLC-275](https://youtrack.jetbrains.com/issue/KTLC-275)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 禁止通过类型形参的上界暴露可见性低于函数或声明本身的类型，
> 从而使函数和类遵循相同的规则。
>
> **弃用过程**
>
> - 2.1.0 对存在问题的类型形参上界发出警告。
> - 2.3.0 将警告升级为错误。

## 标准库 {id=standard-library}

### 弃用 Char 与数值类型之间的转换，引入显式获取数字值和字符编码的 API {id=deprecate-char-to-number-conversions-and-introduce-explicit-digit-and-code-apis}

> **问题** [KTLC-321](https://youtrack.jetbrains.com/issue/KTLC-321)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 弃用 `Char.toX()` 和 `X.toChar()` 这两类涉及数值类型的转换，并引入新 API，
> 用于显式获取字符的编码值及其代表的数字值。
>
> **弃用过程**
>
> - 1.4.30 以实验性功能的形式引入新函数。
> - 1.5.0 将新函数提升至稳定状态。使用旧函数时发出警告并建议替代方案。
> - 2.3.0 将警告升级为错误。

### 弃用 `Number.toChar()` 函数 {id=deprecate-numbertochar-function}

> **问题** [KT-56822](https://youtrack.jetbrains.com/issue/KT-56822)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** `Number.toChar()` 函数已弃用，请改用 `toInt().toChar()` 或 `Char` 构造函数。
>
> **弃用过程**
>
> - 1.9.0 使用 `Number.toChar()` 函数时发出警告。
> - 2.3.0 将警告升级为错误。

### 弃用 `String.subSequence(start, end)` 函数 {id=deprecate-stringsubsequence-start-end-function}

> **问题** [KTLC-282](https://youtrack.jetbrains.com/issue/KTLC-282)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** `String.subSequence(start, end)` 函数已弃用，请改用 [`String.subSequence(startIndex, endIndex)`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-string/sub-sequence.html) 函数。
>
> **弃用过程**
>
> - 1.0 使用 `String.subSequence(start, end)` 时发出警告。
> - 2.3.0 将警告升级为错误。

### 弃用 `kotlin.io.createTempDirectory()` 和 `kotlin.io.createTempFile()` 函数 {id=deprecate-kotliniocreatetempdirectory-and-kotliniocreatetempfile-functions}

> **问题** [KTLC-281](https://youtrack.jetbrains.com/issue/KTLC-281)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** `kotlin.io.createTempDirectory()` 和 `kotlin.io.createTempFile()` 函数已弃用。
> 请改用 [`kotlin.io.path.createTempDirectory()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.path/create-temp-directory.html) 和 [`kotlin.io.path.createTempFile()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.path/create-temp-file.html) 函数。
>
> **弃用过程**
>
> - 1.4.20 使用 `kotlin.io.createTempDirectory()` 或 `kotlin.io.createTempFile()` 函数时发出警告。
> - 2.3.0 将警告升级为错误。

### 隐藏 `InputStream.readBytes(Int)` 函数 {id=hide-inputstreamreadbytes-int-function}

> **问题** [KTLC-280](https://youtrack.jetbrains.com/issue/KTLC-280)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** 弃用已久的 `InputStream.readBytes(estimatedSize: Int = DEFAULT_BUFFER_SIZE): ByteArray` 函数现已隐藏。
>
> **弃用过程**
>
> - 1.3.0 发出警告。
> - 1.5.0 将警告升级为错误。
> - 2.3.0 隐藏该函数。

### 统一 Kotlin/Native 与其他平台的堆栈跟踪输出 {id=unify-kotlinnative-stack-trace-printing-with-other-platforms}

> **问题** [KT-81431](https://youtrack.jetbrains.com/issue/KT-81431)
>
> **组件** Kotlin/Native
>
> **不兼容变更类型** 行为
>
> **摘要** 格式化异常堆栈跟踪时，如果某个异常原因已输出过，就不会继续输出其后续原因。
>
> **弃用过程**
>
> - 2.3.20 统一 Kotlin/Native 与其他 Kotlin 平台的异常堆栈跟踪格式。

### 修正 `Iterable<T>.intersect()` 和 `Iterable<T>.subtract()` 的行为 {id=correct-iterable-t-intersect-and-iterable-t-subtract-behavior}

> **问题** [KTLC-268](https://youtrack.jetbrains.com/issue/KTLC-268)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** [`Iterable<T>.intersect()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/intersect.html) 和 [`Iterable<T>.subtract()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/subtract.html) 函数现在会逐个检查
> 接收者的元素是否属于实参集合，再决定是否将其加入结果集。结果集使用 `Any::equals` 比较元素，
> 即使实参集合采用引用相等性（如 `IdentityHashMap.keys`），也能得到正确的结果。
>
> **弃用过程**
>
> - 2.3.0 启用新行为。

## 工具 {id=tools}

### 同时使用 `kotlin-dsl` 和 `kotlin("jvm")` 插件时提示 KGP 版本不受支持 {id=unsupported-kgp-version-warning-when-using-kotlin-dsl-and-kotlin-jvm-plugins}

> **问题** [KT-79851](https://youtrack.jetbrains.com/issue/KT-79851)
>
> **组件** Gradle
>
> **不兼容变更类型** 行为
>
> **摘要** 在 Kotlin 2.3 中，如果在 Gradle 项目中**同时**使用 `kotlin-dsl` 和 `kotlin("jvm")` 插件，
> 可能会收到 Gradle 警告，提示 Kotlin Gradle 插件（KGP）的版本不受支持。
>
> **迁移步骤**
>
> 通常不建议在同一 Gradle 项目中同时使用 `kotlin-dsl` 和 `kotlin("jvm")` 插件。这种配置不受支持。
>
> 对于约定插件、预编译脚本插件或其他任何形式的未发布构建逻辑，有三种选择：
>
> 1. 省略显式应用 `kotlin("jvm")` 插件的步骤，让 `kotlin-dsl` 插件自动提供兼容的 KGP 版本。
> 2. 如果想显式应用 `kotlin("jvm")` 插件，请使用 [`embeddedKotlinVersion`](https://docs.gradle.org/current/kotlin-dsl/gradle/org.gradle.kotlin.dsl/embedded-kotlin-version.html) 常量指定内嵌的 Kotlin 版本。
>
>     要升级内嵌的 Kotlin 版本和语言版本，请更新 Gradle 版本。兼容的 Gradle 版本见 Gradle 的 [Kotlin 兼容性说明](https://docs.gradle.org/current/userguide/compatibility.html#kotlin)。
>
> 3. 停用 `kotlin-dsl` 插件。对于不依赖特定 Gradle 版本的二进制插件，这种方式可能更合适。
>
> 如果以上方法都行不通，可以将项目的语言版本设为 2.1 或更高版本，以覆盖 `kotlin-dsl` 插件中引发冲突的行为。不过，我们强烈建议避免这种做法。
>
> 如果在迁移过程中遇到困难，可以在我们的 [Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up) 的 #gradle 频道寻求帮助。
>
> **弃用过程**
>
> - 2.3.0 新增一项诊断，检测 `kotlin-dsl` 插件是否与编译器的语言版本或 API 版本不兼容。

### 弃用 `kotlin-android` 插件 {id=deprecate-kotlin-android-plugin}

> **问题** [KT-81199](https://youtrack.jetbrains.com/issue/KT-81199), [KT-88622](https://youtrack.jetbrains.com/issue/KT-88622)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 在 Kotlin 2.3.0 中，如果使用 Android Gradle 插件（AGP）9.0.0 或更高版本，`org.jetbrains.kotlin.android` 插件即视为已弃用。
> 从 AGP 9.0.0 开始，[AGP 内置了对 Kotlin 的支持](https://kotl.in/gradle/agp-built-in-kotlin)，因此不再需要 `kotlin-android` 插件。
>
> 从 Kotlin 2.5.0 开始，无论使用哪个 AGP 版本，只要应用
> `org.jetbrains.kotlin.android` 插件，或同时应用 `org.jetbrains.kotlin.multiplatform` 和 `com.android.library` 插件，Kotlin Gradle 插件都会发出弃用警告。
> 迁移时，请[将项目更新到 AGP 9.0 或更高版本](https://kotl.in/agp9-blog)。
>
> **弃用过程**
>
> - 2.3.0 如果同时使用 `kotlin-android` 插件和 AGP 9.0.0 或更高版本，并且 Gradle 属性 `android.builtInKotlin` 和 `android.newDsl` 均设为 `false`，则发出警告。
> - 2.5.0 对所有 AGP 版本发出警告。

### 弃用 `testApi` 配置 {id=deprecate-testapi-configuration}

> **问题** [KT-63285](https://youtrack.jetbrains.com/issue/KT-63285)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 弃用 `testApi` 配置。该配置会向其他模块公开测试依赖项
> 和源代码，但 Gradle 不支持这种行为。
>
> **迁移方案**
> 请将所有 `testApi()` 替换为 `testImplementation()`，并对其他变体进行同样的替换。例如，
> 将 `kotlin.sourceSets.commonTest.dependencies.api()` 替换为 `kotlin.sourceSets.commonTest.dependencies.implementation()`。
>
> 对于 Kotlin/JVM 项目，可以考虑改用 Gradle 的[测试夹具](https://docs.gradle.org/current/userguide/java_testing.html#sec:java_test_fixtures)。
> 如果你希望在多平台项目中使用测试夹具，请在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-63142) 上分享你的使用场景。
>
> **弃用过程**
>
> - 2.3.0 发出警告。

### 弃用 `createTestExecutionSpec()` 函数 {id=deprecate-createtestexecutionspec-function}

> **问题** [KT-75449](https://youtrack.jetbrains.com/issue/KT-75449)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 弃用 `KotlinJsTestFramework` 接口中的 `createTestExecutionSpec()` 函数，
> 因为该函数已不再使用。
>
> **弃用过程**
>
> - 2.2.20 发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除该函数。

### 移除 `closureTo()`、`createResultSet()` 和 `KotlinToolingVersionOrNull()` 函数 {id=remove-closureto-createresultset-and-kotlintoolingversionornull-functions}

> **问题** [KT-64273](https://youtrack.jetbrains.com/issue/KT-64273)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 从 `closure` DSL 中移除了不再使用的 `closureTo()` 和 `createResultSet()` 函数。
> 此外，还移除了 `KotlinToolingVersionOrNull()` 函数，请改用 `KotlinToolingVersion()` 函数。
>
> **弃用过程**
>
> - 1.7.20 报错。
> - 2.3.0 移除这些函数。

### 弃用 `ExtrasProperty` API {id=deprecate-the-extrasproperty-api}

> **问题** [KT-74915](https://youtrack.jetbrains.com/issue/KT-74915)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 自 Kotlin 2.0.0 起已弃用的 `ExtrasProperty` API 在 Kotlin 2.3.0 中已改为内部 API。
> 请改用 Gradle 的 [`ExtraPropertiesExtension`](https://docs.gradle.org/current/dsl/org.gradle.api.plugins.ExtraPropertiesExtension.html) API。
>
> **弃用过程**
>
> - 2.0.0 发出警告。
> - 2.1.0 将警告升级为错误。
> - 2.3.0 将此 API 设为内部 API。

### 弃用 `KotlinCompilation` 中的 `HasKotlinDependencies` {id=deprecate-haskotlindependencies-in-kotlincompilation}

> **问题** [KT-67290](https://youtrack.jetbrains.com/issue/KT-67290)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 弃用 [`KotlinCompilation`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-compilation/) 中的 `HasKotlinDependencies` 接口。
> 与依赖项相关的 API 现改由 [`KotlinSourceSet`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/) 接口提供。
>
> **弃用过程**
>
> - 2.3.0 发出警告。

### 弃用 npm 和 Yarn 包管理器的内部函数和属性 {id=deprecate-npm-and-yarn-package-manager-internal-functions-and-properties}

> **问题** [KT-81009](https://youtrack.jetbrains.com/issue/KT-81009)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 以下与 npm 和 Yarn 包管理器相关的函数和属性已弃用：
>
> * `CompositeDependency.dependencyName`、`CompositeDependency.dependencyVersion`、`CompositeDependency.includedBuildDir`
> * `KotlinNpmInstallTask.Companion.NAME`
> * `LockCopyTask.Companion.STORE_PACKAGE_LOCK_NAME`、`LockCopyTask.Companion.RESTORE_PACKAGE_LOCK_NAME`、`LockCopyTask.Companion.UPGRADE_PACKAGE_LOCK`
> * `Npm.npmExec()`
> * `NpmProject.require()`、`NpmProject.useTool()`
> * `PublicPackageJsonTask.jsIrCompilation`
> * `YarnBasics.yarnExec()`
> * `YarnPlugin.Companion.STORE_YARN_LOCK_NAME`、`YarnPlugin.Companion.RESTORE_YARN_LOCK_NAME`、`YarnPlugin.Companion.UPGRADE_YARN_LOCK`
> * `YarnSetupTask.Companion.NAME`
>
> **弃用过程**
>
> - 2.2.0 和 2.2.20 使用这些函数或属性时发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除这些函数和属性。

### 弃用对 PhantomJS 的支持 {id=deprecate-support-for-phantomjs}

> **问题** [KT-76019](https://youtrack.jetbrains.com/issue/KT-76019)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 由于 PhantomJS 已停止维护，Kotlin 2.3.0 弃用了
> `NpmVersions` API 中的 `karmaPhantomjsLauncher` 属性。
>
> **弃用过程**
>
> - 2.3.0 发出警告。

### 禁止继承用于配置测试运行或 JavaScript 运行时的类 {id=prohibit-subclassing-of-classes-that-set-up-test-runs-or-javascript-runtime}

> **问题** [KT-75869](https://youtrack.jetbrains.com/issue/KT-75869), [KT-81007](https://youtrack.jetbrains.com/issue/KT-81007)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 禁止继承以下类：
> * `KotlinTest`
> * `KotlinNativeTest`
> * `KotlinJsTest`
> * `KotlinJsIrTarget`
> * `KotlinNodeJsIr`
> * `KotlinD8Ir`
> * `KotlinKarma`
> * `KotlinMocha`
> * `KotlinWebpack`
> * `TypeScriptValidationTask`
> * `YarnRootExtension`
>
> 这些类在设计时就没有考虑让其他类继承。目前，Kotlin Gradle 插件 DSL 提供的
> 配置块应已涵盖此前需要创建子类的所有使用场景。
> 如果这些任务的现有 API 无法满足你配置测试运行或 JavaScript 运行时的需求，
> 请在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-75869) 上提供反馈。
>
> **弃用过程**
>
> - 2.2.0 如果代码创建了这些类的子类，则发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除这些 API。

### 弃用 `ExperimentalWasmDsl` 注解类 {id=deprecate-experimentalwasmdsl-annotation-class}

> **问题** [KT-81005](https://youtrack.jetbrains.com/issue/KT-81005)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `ExperimentalWasmDsl` 注解类已弃用，因为其功能已迁移至 `kotlin-plugin-annotations` 模块。
>
> **弃用过程**
>
> - 2.0.20 发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除该注解类。

### 弃用 `ExperimentalDceDsl` 注解类 {id=deprecate-experimentaldcedsl-annotation-class}

> **问题** [KT-81008](https://youtrack.jetbrains.com/issue/KT-81008)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `ExperimentalDceDsl` 注解类已不再使用，因此已弃用。
>
> **弃用过程**
>
> - 2.2.0 发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除该注解类。

### 弃用 JavaScript 实用工具 {id=deprecate-javascript-utilities}

> **问题** [KT-81010](https://youtrack.jetbrains.com/issue/KT-81010)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 以下函数和属性仅供内部使用，现已弃用：
> * `JsIrBinary.generateTs`
> * `KotlinJsIrLink.mode`
> * `NodeJsSetupTask.Companion.NAME`
> * `Appendable.appendConfigsFromDir()`
> * `ByteArray.toHex()`
> * `FileHasher.calculateDirHash()`
> * `String.jsQuoted()`
>
> **弃用过程**
>
> - 2.2.0 使用 `KotlinJsIrLink.mode` 属性时发出警告。
> - 2.2.0 使用 `NodeJsSetupTask.Companion.NAME` 属性和上述函数时发出警告。
> - 2.2.20 使用 `JsIrBinary.generateTs` 属性时发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除这些 API。

### 弃用已迁移的 D8 和 Binaryen 属性 {id=deprecate-migrated-d8-and-binaryen-properties}

> **问题** [KT-81006](https://youtrack.jetbrains.com/issue/KT-81006)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 以下属性已从 `org.jetbrains.kotlin.gradle.targets.js` 包迁移到
> `org.jetbrains.kotlin.gradle.targets.wasm` 包，因此原有属性已弃用：
>
> * `binaryen.BinaryenEnvSpec`
> * `binaryen.BinaryenExtension`
> * `binaryen.BinaryenPlugin`
> * `binaryen.BinaryenRootPlugin`
> * `BinaryenSetupTask.Companion.NAME`
> * `d8.D8EnvSpec`
> * `d8.D8Plugin`
> * `D8SetupTask.Companion.NAME`
>
> **弃用过程**
>
> - 2.2.0 发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除这些属性。

### 弃用 `NodeJsExec` DSL 中的 `create()` 函数 {id=deprecate-create-function-in-nodejsexec-dsl}

> **问题** [KT-81004](https://youtrack.jetbrains.com/issue/KT-81004), [KT-85179](https://youtrack.jetbrains.com/issue/KT-85179)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码、二进制
>
> **摘要** `NodeJsExec` DSL 伴生对象中的 `create()` 函数已弃用。请改用
> `register()` 函数。
>
> **弃用过程**
>
> - 2.1.20 发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 隐藏该函数。
> - 2.5.0 移除该函数。

### 弃用 `kotlinOptions` DSL 中的属性 {id=deprecate-properties-in-kotlinoptions-dsl}

> **问题** [KT-76720](https://youtrack.jetbrains.com/issue/KT-76720)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 2.2.0 开始，通过 `kotlinOptions` DSL 和相关的
> `KotlinCompile<KotlinOptions>` 任务接口配置编译器选项的方式已弃用，请改用新的 `compilerOptions` DSL。
> Kotlin 2.3.0 继续推进 `kotlinOptions` 接口中所有属性的弃用过程。
> 迁移时，请使用 `compilerOptions` DSL 配置编译器选项。详情见[从 `kotlinOptions {}` 迁移到 `compilerOptions {}`](gradle-compiler-options.md#migrate-from-kotlinoptions-to-compileroptions)。
>
> **弃用过程**
>
> - 2.0.0 使用 `kotlinOptions` DSL 时发出警告。
> - 2.2.0 将警告升级为错误，并弃用 `kotlinOptions` 中的所有属性。
> - 2.3.0 对 `kotlinOptions` 中的所有属性，将警告升级为错误。

### 弃用 `kotlinArtifacts` API {id=deprecate-kotlinartifacts-api}

> **问题** [KT-77066](https://youtrack.jetbrains.com/issue/KT-77066)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 实验性 `kotlinArtifacts` API 已弃用。请使用 Kotlin Gradle
> 插件现有的 DSL [构建最终原生二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)。
> 如果这些功能无法满足迁移需求，请在[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-74953)下留言。
>
> **弃用过程**
>
> - 2.2.0 使用 `kotlinArtifacts` API 时发出警告。
> - 2.3.0 将此警告升级为错误。
> - 2.4.0 移除该 API。

### 移除 Gradle 属性 `kotlin.mpp.resourcesResolutionStrategy` {id=remove-kotlinmppresourcesresolutionstrategy-gradle-property}

> **问题** [KT-74955](https://youtrack.jetbrains.com/issue/KT-74955)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Gradle 属性 `kotlin.mpp.resourcesResolutionStrategy` 此前已因不再使用而弃用。
> Kotlin 2.3.0 彻底移除了该属性。
>
> **弃用过程**
>
> - 2.2.0 在配置阶段给出诊断。
> - 2.3.0 移除该 Gradle 属性。

### 弃用旧版多平台 IDE 导入模式 {id=deprecated-old-mode-of-multiplatform-ide-import}

> **问题** [KT-61127](https://youtrack.jetbrains.com/issue/KT-61127)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 之前，IDE 支持多种多平台项目导入模式。旧模式现已弃用，
> 仅保留一种可用模式。以前可以通过设置 Gradle 属性 `kotlin.mpp.import.enableKgpDependencyResolution=false`
> 来启用旧模式，现在使用该属性会触发弃用警告。
>
> **弃用过程**
>
> - 2.3.0 使用 Gradle 属性 `kotlin.mpp.import.enableKgpDependencyResolution=false` 时发出警告。

### 移除用于禁用精确编译备份的属性 {id=remove-properties-to-disable-precise-compilation-backup}

> **问题** [KT-81038](https://youtrack.jetbrains.com/issue/KT-81038)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9.0 为增量编译引入了一项名为“精确编译备份”的实验性优化。
> 测试成功后，Kotlin 2.0.0 默认启用了这项优化。Kotlin 2.3.0
> 移除了 `kotlin.compiler.preciseCompilationResultsBackup` 和 `kotlin.compiler.keepIncrementalCompilationCachesInMemory`
> 这两个用于停用该优化的 Gradle 属性。
>
> **弃用过程**
>
> - 2.1.20 发出警告。
> - 2.3.0 移除这些属性。

### 弃用 `CInteropProcess` 中的 `destinationDir` {id=deprecate-destinationdir-in-cinteropprocess}

> **问题** [KT-74910](https://youtrack.jetbrains.com/issue/KT-74910)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `CInteropProcess` 任务的 `destinationDir` 属性已弃用。
> 请改用 `CInteropProcess.destinationDirectory.set()` 函数。
>
> **弃用过程**
>
> - 2.1.0 使用 `destinationDir` 属性时发出警告。
> - 2.2.0 将此警告升级为错误。
> - 2.3.0 隐藏 `destinationDir` 属性。

### 弃用 `CInteropProcess` 中的 `konanVersion` {id=deprecate-konanversion-in-cinteropprocess}

> **问题** [KT-74911](https://youtrack.jetbrains.com/issue/KT-74911)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `CInteropProcess` 任务的 `konanVersion` 属性已弃用。
> 请改用 `CInteropProcess.kotlinNativeVersion`。
>
> **弃用过程**
>
> - 2.1.0 使用 `konanVersion` 属性时发出警告。
> - 2.2.0 将此警告升级为错误。
> - 2.3.0 隐藏 `konanVersion` 属性。

### 移除 `KotlinCompile.classpathSnapshotProperties` 中的属性 {id=remove-kotlincompileclasspathsnapshotproperties-properties}

> **问题** [KT-76177](https://youtrack.jetbrains.com/issue/KT-76177)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.2.0 已移除 Gradle 属性 `kotlin.incremental.useClasspathSnapshot`。
> Kotlin 2.3.0 还移除了以下属性：
> * `KotlinCompile.classpathSnapshotProperties.useClasspathSnapshot`
> * `KotlinCompile.classpathSnapshotProperties.classpath`
>
> **弃用过程**
>
> - 2.0.20 弃用 `kotlin.incremental.useClasspathSnapshot` 属性，并发出警告。
> - 2.2.0 移除 `kotlin.incremental.useClasspathSnapshot` 属性。
> - 2.3.0 移除 `KotlinCompile.classpathSnapshotProperties.useClasspathSnapshot` 和 `KotlinCompile.classpathSnapshotProperties.classpath` 属性。

### 弃用 `getPluginArtifactForNative()` 函数 {id=deprecate-getpluginartifactfornative-function}

> **问题** [KT-78870](https://youtrack.jetbrains.com/issue/KT-78870)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.2.20 [弃用了 `getPluginArtifactForNative()` 函数](whatsnew2220.md#reduced-size-of-kotlin-native-distribution)。
> 请改用 [`getPluginArtifact()`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-compiler-plugin-support-plugin/get-plugin-artifact.html) 函数。
>
> **弃用过程**
>
> - 2.2.20 发出警告。
> - 2.3.0 将警告升级为错误。
> - 2.4.0 移除该函数。

### 更改注册所有生成源文件的方式 {id=change-the-approach-to-registering-all-generated-sources}

> **问题** [KT-45161](https://youtrack.jetbrains.com/issue/KT-45161)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.0 为这项[实验性功能](components-stability.md#stability-levels-explained) 阶段为 [`KotlinSourceSet`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/) 接口引入了新 API，可用于在 Gradle 项目中[注册生成的
> 源文件](gradle-configure-project.md#register-generated-sources)。以前，你可以通过 [`kotlin`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/kotlin.html) 属性
> 访问所有生成的源文件。从 Kotlin 2.3.0 开始，如果插件或构建逻辑需要访问所有生成的源文件，
> 请改用 [`allKotlinSources`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/all-kotlin-sources.html) 属性。
>
> **迁移建议**
> * 要注册生成的源文件，请使用 [`generatedKotlin`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/generated-kotlin.html) 属性。
> * 要访问所有源文件（包括非生成的源文件），请使用 [`allKotlinSources`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/all-kotlin-sources.html) 属性。

### 弃用 `kotlin.publishJvmEnvironmentAttribute` 属性 {id=deprecate-kotlinpublishjvmenvironmentattribute-property}

> **问题** [KT-83678](https://youtrack.jetbrains.com/issue/KT-83678)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.3.20 弃用 `kotlin.publishJvmEnvironmentAttribute` 属性。
> 该属性以前允许多平台库停用 `org.gradle.jvm.environment` 特性的发布。
> 从 Kotlin 2.0.20 开始，默认发布 `org.gradle.jvm.environment`，以确保按约定解析依赖项。
>
> **弃用过程**
>
> - 2.3.20 发出警告。
> - 2.4.0 移除该属性。

### 弃用 `CleanableStore` 接口和 `CleanDataTask` 类 {id=deprecate-cleanablestore-interface-and-cleandatatask-class}

> **问题** [KT-78104](https://youtrack.jetbrains.com/issue/KT-78104), [KT-77241](https://youtrack.jetbrains.com/issue/KT-77241)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码、二进制、行为
>
> **摘要** `CleanableStore` 接口、`CleanDataTask` 类和 `DownloadableFile` 类
> 已不再使用，因此已弃用。
>
> 以下 Gradle 任务也随之移除：`yarnKotlinClean`、`binaryenKotlinClean`、`d8KotlinClean`、
> `wasmtimeKotlinClean` 和 `nodeKotlinClean`。
>
> **弃用过程**
>
> - 2.3.20 发出警告。
> - 2.4.20 将警告升级为错误。
> - 2.5.0 移除这些类、接口及相关的 Gradle 任务。

### 弃用 `kotlin.kmp.isolated-projects.support` Gradle 属性 {id=deprecate-kotlinkmpisolated-projectssupport-gradle-property}

> **问题** [KT-79257](https://youtrack.jetbrains.com/issue/KT-79257)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 多平台项目默认兼容隔离项目（Isolated Projects），且没有其他选项可供选择，因此
> Gradle 属性 `kotlin.kmp.isolated-projects.support` 已弃用。
>
> **弃用过程**
>
> - 2.3.20 发出警告。

### 弃用 `kotlin.mpp.enableKotlinToolingMetadataArtifact` Gradle 属性 {id=deprecate-kotlinmppenablekotlintoolingmetadataartifact-gradle-property}

> **问题** [KT-79924](https://youtrack.jetbrains.com/issue/KT-79924)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 多平台项目现在总会生成 `kotlin-tooling-metadata.json` 构件，因此
> Gradle 属性 `kotlin.mpp.enableKotlinToolingMetadataArtifact` 已弃用。
>
> **弃用过程**
>
> - 2.3.20 发出警告。
> - 2.4.0 停止支持。

### 弃用 `LanguageSettings.enableLanguageFeature` DSL {id=deprecate-languagesettingsenablelanguagefeature-dsl}

> **问题** [KT-82323](https://youtrack.jetbrains.com/issue/KT-82323), [KT-82847](https://youtrack.jetbrains.com/issue/KT-82847)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `LanguageSettings.enableLanguageFeature` DSL 暴露了仅供 Kotlin 编译器测试使用的内部编译器配置，
> 因此已弃用。
>
> **弃用过程**
>
> - 2.3.20 使用 `LanguageSettings.enableLanguageFeature` 时发出警告。
> - 2.4.0 将警告升级为错误。

### 弃用进程外编译器执行策略 {id=deprecate-out-of-process-compiler-execution-strategy}

> **问题** [KT-83125](https://youtrack.jetbrains.com/issue/KT-83125)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 进程外（out of process）[编译器执行策略](compiler-execution-strategy.md)不受[构建工具 API](build-tools-api.md) 支持，
> 也是所有策略中最慢的一种。Kotlin 2.3.20 弃用了此策略，请改用守护进程（daemon）或进程内（in process）策略。
>
> **弃用过程**
>
> - 2.3.20 发出警告。
> - 2.4.0 移除进程外编译器执行策略。

## 移除构建工具支持 {id=build-tool-removal}

### 停止支持 Ant {id=remove-support-for-ant}

> **问题** [KT-75875](https://youtrack.jetbrains.com/issue/KT-75875)
>
> **组件** Ant
>
> **摘要** Kotlin 2.3.0 不再支持将 Ant 用作构建工具。请改用 [Gradle](gradle.md) 或 [Maven](maven.md)。
>
> **弃用过程**
>
> - 2.2.0 发出警告。
> - 2.3.0 停止支持。
