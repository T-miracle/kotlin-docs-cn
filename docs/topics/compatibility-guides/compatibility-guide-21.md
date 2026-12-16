[//]: # (title: Kotlin 2.1.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 2.0 迁移到 Kotlin 2.1 时参考。

## 基本术语 {id=basic-terms}

本文从以下几个方面讨论兼容性。

- _源码兼容性_。如果某项变更使原本能顺利编译（没有错误或警告）的代码无法再通过编译，
  就破坏了源码兼容性。
- _二进制兼容性_。如果两个二进制构件可以相互替换而不会导致加载或链接错误，
  就称它们具有二进制兼容性。
- _行为兼容性_。如果同一程序在某项变更前后表现出不同的行为，
  该变更就破坏了行为兼容性。

以上定义仅适用于纯 Kotlin 代码。
从其他语言（例如 Java）调用 Kotlin 代码时的兼容性问题
不在本文讨论范围内。

## 语言 {id=language}

### 移除语言版本 1.4 和 1.5 {id=remove-language-versions-14-and-15}

> **问题** [KT-60521](https://youtrack.jetbrains.com/issue/KT-60521)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.1 引入了语言版本 2.1，并停止支持语言版本 1.4 和 1.5。
> 语言版本 1.6 和 1.7 已弃用。
>
> **弃用过程**
>
> - 1.6.0 使用语言版本 1.4 时发出警告。
> - 1.9.0 使用语言版本 1.5 时发出警告。
> - 2.1.0 使用语言版本 1.6 或 1.7 时发出警告，使用语言版本 1.4 或 1.5 时改为报错。

### 更改 Kotlin/Native 上 typeOf() 函数的行为 {id=change-the-typeof-function-behavior-on-kotlinnative}

> **问题** [KT-70754](https://youtrack.jetbrains.com/issue/KT-70754)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin/Native 上 `typeOf()` 函数的行为现已与 Kotlin/JVM 一致，
> 从而确保跨平台行为一致。
>
> **弃用过程**
>
> - 2.1.0 调整 Kotlin/Native 上 `typeOf()` 函数的行为。

### 禁止通过类型形参的上界暴露类型 {id=prohibit-exposing-types-through-type-parameters-bounds}

> **问题** [KT-69653](https://youtrack.jetbrains.com/issue/KT-69653)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 现在禁止通过类型形参的上界暴露可见性更低的类型，
> 解决了类型可见性规则不一致的问题。
> 类型形参的上界现在与类遵循相同的可见性规则，可避免 JVM 上的 IR 验证错误等问题。
>
> **弃用过程**
>
> - 2.1.0 通过类型形参的上界暴露可见性更低的类型时发出警告。
> - 2.2.0 将此警告升级为错误。

### 禁止同时继承同名的抽象 var 属性和 val 属性 {id=prohibit-inheriting-an-abstract-var-property-and-a-val-property-with-the-same-name}

> **问题** [KT-58659](https://youtrack.jetbrains.com/issue/KT-58659)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果类从接口继承了抽象 `var` 属性，又从超类继承了同名的 `val` 属性，
> 现在会出现编译错误。这解决了此类情况下因缺少 setter 而导致运行时崩溃的问题。
>
> **弃用过程**
>
> - 2.1.0 如果类从接口继承抽象 `var` 属性，又从超类继承同名的 `val` 属性，则发出警告（在渐进模式下报错）。
> - 2.2.0 将此警告升级为错误。

### 访问未初始化的枚举项时报错 {id=report-error-when-accessing-uninitialized-enum-entries}

> **问题** [KT-68451](https://youtrack.jetbrains.com/issue/KT-68451)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在初始化枚举类或枚举项期间访问未初始化的枚举项时，编译器现在会报错。
> 这一行为与成员属性的初始化规则保持一致，可避免运行时异常。
>
> **弃用过程**
>
> - 2.1.0 访问未初始化的枚举项时报错。

### K2 智能转换的传播方式变更 {id=changes-in-k2-smart-cast-propagation}

> **问题** [KTLC-34](https://youtrack.jetbrains.com/issue/KTLC-34)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** K2 编译器改变了智能转换的传播方式。对于通过类型推断确定类型的变量
> （如 `val x = y`），类型信息会双向传播。对于显式指定类型的变量（如 `val x: T = y`），
> 类型信息不再传播，从而更严格地遵循声明的类型。
>
> **弃用过程**
>
> - 2.1.0 启用新行为。

### 修正 Java 子类中成员扩展属性的重写处理方式 {id=correct-the-handling-of-member-extension-property-overrides-in-java-subclasses}

> **问题** [KTLC-35](https://youtrack.jetbrains.com/issue/KTLC-35)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 对于 Java 子类重写的成员扩展属性，其 getter 现在会在子类的作用域内隐藏，
> 与普通 Kotlin 属性的行为保持一致。
>
> **弃用过程**
>
> - 2.1.0 启用新行为。

### 统一重写 protected val 的 var 属性的 getter 和 setter 可见性 {id=correct-visibility-alignment-for-getters-and-setters-of-var-properties-overriding-a-protected-val}

> **问题** [KTLC-36](https://youtrack.jetbrains.com/issue/KTLC-36)
>
> **组件** 核心语言
>
> **不兼容变更类型** 二进制
>
> **摘要** 当 `var` 属性重写 `protected val` 属性时，getter 和 setter 现在都继承被重写的 `val` 属性的可见性。
>
> **弃用过程**
>
> - 2.1.0 K2 要求 getter 和 setter 的可见性一致，K1 不受影响。

### 将 JSpecify 可空性不匹配的诊断级别提升为错误 {id=raise-severity-of-jspecify-nullability-mismatch-diagnostics-to-errors}

> **问题** [KTLC-11](https://youtrack.jetbrains.com/issue/KTLC-11)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果可空性与 `org.jspecify.annotations` 中的注解（如 `@NonNull`、`@Nullable` 和 `@NullMarked`）不匹配，编译器现在会将警告升级为错误，
> 从而在与 Java 互操作时更严格地保证类型安全。可使用编译器选项 `-Xnullability-annotations` 调整这些诊断的严重级别。
>
> **弃用过程**
>
> - 1.6.0 对潜在的可空性不匹配发出警告。
> - 1.8.20 将警告范围扩展到特定的 JSpecify 注解，包括 `@Nullable`、`@NullnessUnspecified`、`@NullMarked` 以及 `org.jspecify.nullness` 中的旧注解（JSpecify 0.2 及更早版本）。
> - 2.0.0 新增对 `@NonNull` 注解的支持。
> - 2.1.0 将 JSpecify 注解的默认模式改为 `strict`，把警告升级为错误。可以使用 `-Xnullability-annotations=@org.jspecify.annotations:warning` 或 `-Xnullability-annotations=@org.jspecify.annotations:ignore` 覆盖默认行为。

### 重载解析出现歧义时优先选择扩展函数而非 invoke 调用 {id=change-overload-resolution-to-prioritize-extension-functions-over-invoke-calls-in-ambiguous-cases}

> **问题** [KTLC-37](https://youtrack.jetbrains.com/issue/KTLC-37)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 重载解析出现歧义时，现在一律优先选择扩展函数，其次才考虑 invoke 调用。
> 这解决了局部函数和属性的解析逻辑不一致的问题。此变更仅在重新编译后生效，不影响已编译的二进制文件。
>
> **弃用过程**
>
> - 2.1.0 修改重载解析逻辑，始终优先选择签名匹配的扩展函数，其次才考虑 `invoke` 调用。此变更仅在重新编译后生效，不影响已编译的二进制文件。

### 禁止在 JDK 函数式接口的 SAM 构造函数中使用返回可空值的 lambda 表达式 {id=prohibit-returning-nullable-values-from-lambdas-in-sam-constructors-of-jdk-function-interfaces}

> **问题** [KTLC-42](https://youtrack.jetbrains.com/issue/KTLC-42)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于 JDK 函数式接口的 SAM 构造函数，如果指定的类型实参不可空，而 lambda 表达式返回可空值，现在会出现编译错误。
> 这解决了可空性不匹配可能引发运行时异常的问题，进一步保障了类型安全。
>
> **弃用过程**
>
> - 2.0.0 在 JDK 函数式接口的 SAM 构造函数中返回可空值时发出弃用警告。
> - 2.1.0 默认启用新行为。

### 修正 Kotlin/Native 中私有成员与公开成员冲突时的处理方式 {id=correct-handling-of-private-members-conflicting-with-public-members-in-kotlinnative}

> **问题** [KTLC-43](https://youtrack.jetbrains.com/issue/KTLC-43)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 在 Kotlin/Native 中，私有成员不再重写超类的公开成员，也不再与其冲突，与 Kotlin/JVM 的行为一致。
> 这解决了重写解析不一致的问题，也消除了单独编译导致的意外行为。
>
> **弃用过程**
>
> - 2.1.0 Kotlin/Native 中的私有函数和属性不再重写或影响超类中的公开成员，与 JVM 的行为保持一致。

### 禁止在公开内联函数中访问私有运算符函数 {id=forbid-access-to-private-operator-functions-in-public-inline-functions}

> **问题** [KTLC-71](https://youtrack.jetbrains.com/issue/KTLC-71)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 公开内联函数不能再访问 `getValue()`、`setValue()`、`provideDelegate()`、`hasNext()` 和 `next()` 等私有运算符函数。
>
> **弃用过程**
>
> - 2.0.0 在公开内联函数中访问私有运算符函数时发出弃用警告。
> - 2.1.0 将此警告升级为错误。

### 禁止向标有 @UnsafeVariance 的不变型形参传递无效实参 {id=prohibit-passing-invalid-arguments-to-invariant-parameters-annotated-with-unsafevariance}

> **问题** [KTLC-72](https://youtrack.jetbrains.com/issue/KTLC-72)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 编译器在类型检查期间现在会忽略 `@UnsafeVariance` 注解，对不变型类型形参实施更严格的类型安全检查。
> 这可以防止无效调用借助 `@UnsafeVariance` 绕过预期的类型检查。
>
> **弃用过程**
>
> - 2.1.0 启用新行为。

### 对警告级别的 Java 类型中的错误级别可空类型实参报告可空性错误 {id=report-nullability-errors-for-error-level-nullable-arguments-of-warning-level-java-types}

> **问题** [KTLC-100](https://youtrack.jetbrains.com/issue/KTLC-100)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于 Java 方法，如果警告级别的可空类型包含
> 可空性检查更严格、达到错误级别的类型实参，编译器现在能够检测出其中的可空性不匹配。
> 此前被忽略的类型实参错误现在会得到正确报告。
>
> **弃用过程**
>
> - 2.0.0 如果 Java 方法的类型实参受更严格的检查且可空性不匹配，则发出弃用警告。
> - 2.1.0 将此警告升级为错误。

### 报告对不可访问类型的隐式使用 {id=report-implicit-usages-of-inaccessible-types}

> **问题** [KTLC-3](https://youtrack.jetbrains.com/issue/KTLC-3)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 现在，在函数字面量和类型实参中使用不可访问的类型时，编译器会给出诊断，
> 防止因类型信息不完整而导致编译或运行失败。
>
> **弃用过程**
>
> - 2.0.0 如果函数字面量的形参或接收者具有不可访问的非泛型类型，或某个类型含有不可访问的类型实参，则发出警告。如果
> 函数字面量的形参或接收者具有不可访问的泛型类型，或在特定场景下某个类型含有不可访问的泛型类型实参，则报错。
> - 2.1.0 对于形参或接收者具有不可访问的非泛型类型的函数字面量，将警告升级为错误。
> - 2.2.0 对于含有不可访问的类型实参的类型，将警告升级为错误。

## 标准库 {id=standard-library}

### 弃用 Char 和 String 中依赖区域设置的大小写转换函数 {id=deprecate-locale-sensitive-case-conversion-functions-for-char-and-string}

> **问题** [KT-43023](https://youtrack.jetbrains.com/issue/KT-43023)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 标准库弃用了一批 API，其中包括 `Char` 和 `String` 中依赖区域设置的大小写转换函数，如 `Char.toUpperCase()` 和 `String.toLowerCase()`。
> 请改用 `String.lowercase()` 等与区域设置无关的函数。如果需要根据区域设置转换大小写，请显式指定区域设置，如 `String.lowercase(Locale.getDefault())`。
>
> Kotlin 2.1.0 中弃用的 Kotlin 标准库 API 完整列表见 [KT-71628](https://youtrack.jetbrains.com/issue/KT-71628)。
>
> **弃用过程**
>
> - 1.4.30 以实验性 API 的形式引入与区域设置无关的替代函数。
> - 1.5.0 弃用依赖区域设置的大小写转换函数，并发出警告。
> - 2.1.0 将此警告升级为错误。

### 移除 kotlin-stdlib-common JAR 构件 {id=remove-kotlin-stdlib-common-jar-artifact}

> **问题** [KT-62159](https://youtrack.jetbrains.com/issue/KT-62159)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 二进制
>
> **摘要** 之前用于存放旧版多平台声明元数据的 `kotlin-stdlib-common.jar` 构件已弃用，多平台公共声明元数据的标准格式已改为 `.klib` 文件。
> 此变更不影响主要构件 `kotlin-stdlib.jar` 和 `kotlin-stdlib-all.jar`。
>
> **弃用过程**
>
> - 2.1.0 弃用并移除 `kotlin-stdlib-common.jar` 构件。

### 弃用 appendln()，改用 appendLine() {id=deprecate-appendln-in-favor-of-appendline}

> **问题** [KTLC-27](https://youtrack.jetbrains.com/issue/KTLC-27)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** `StringBuilder.appendln()` 已弃用，请改用 `StringBuilder.appendLine()`。
>
> **弃用过程**
>
> - 1.4.0 弃用 `appendln()` 函数，使用时发出警告。
> - 2.1.0 将此警告升级为错误。

### 弃用 Kotlin/Native 中与冻结相关的 API {id=deprecate-freezing-related-apis-in-kotlinnative}

> **问题** [KT-69545](https://youtrack.jetbrains.com/issue/KT-69545)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin/Native 中此前标有 `@FreezingIsDeprecated` 注解的冻结相关 API 现已弃用。
> 引入新内存管理器后，在线程间共享对象时已无须冻结对象。
> 迁移详情见 [Kotlin/Native 迁移指南](native-migration-guide.md#update-your-code)。
>
> **弃用过程**
>
> - 1.7.20 弃用与冻结相关的 API，并发出警告。
> - 2.1.0 将此警告升级为错误。

### 在映射结构发生变化后访问 Map.Entry 时快速失败 {id=change-mapentry-behavior-to-fail-fast-on-structural-modification}

> **问题** [KTLC-23](https://youtrack.jetbrains.com/issue/KTLC-23)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** 如果映射的结构发生变化，再访问其 `Map.Entry` 键值对时，现在会抛出 `ConcurrentModificationException`。
>
> **弃用过程**
>
> - 2.1.0 检测到映射结构发生变化时抛出异常。

## 工具 {id=tools}

### 弃用 KotlinCompilationOutput#resourcesDirProvider {id=deprecate-kotlincompilationoutput-resourcesdirprovider}

> **问题** [KT-69255](https://youtrack.jetbrains.com/issue/KT-69255)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `KotlinCompilationOutput#resourcesDirProvider` 字段已弃用。
> 请在 Gradle 构建脚本中改用 `KotlinSourceSet.resources` 添加额外的资源目录。
>
> **弃用过程**
>
> - 2.1.0 弃用 `KotlinCompilationOutput#resourcesDirProvider`。

### 弃用 registerKotlinJvmCompileTask(taskName, moduleName) 函数 {id=deprecate-registerkotlinjvmcompiletask-taskname-modulename-function}

> **问题** [KT-69927](https://youtrack.jetbrains.com/issue/KT-69927)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `registerKotlinJvmCompileTask(taskName, moduleName)` 函数已弃用，
> 请改用新的 `registerKotlinJvmCompileTask(taskName, compilerOptions, explicitApiMode)` 函数。新函数接受 `KotlinJvmCompilerOptions`。
> 你可以传入一个 `compilerOptions` 实例（通常取自扩展或目标），将其中的值用作任务选项的约定值。
>
> **弃用过程**
>
> - 2.1.0 弃用 `registerKotlinJvmCompileTask(taskName, moduleName)` 函数。

### 弃用 registerKaptGenerateStubsTask(taskName) 函数 {id=deprecate-registerkaptgeneratestubstask-taskname-function}

> **问题** [KT-70383](https://youtrack.jetbrains.com/issue/KT-70383)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `registerKaptGenerateStubsTask(taskName)` 函数已弃用。
> 请改用新的 `registerKaptGenerateStubsTask(compileTask, kaptExtension, explicitApiMode)` 函数。
> 新版本允许将相关 `KotlinJvmCompile` 任务的选项值关联为约定值，确保两个任务使用同一组选项。
>
> **弃用过程**
>
> - 2.1.0 弃用 `registerKaptGenerateStubsTask(taskName)` 函数。

### 弃用 KotlinTopLevelExtension 和 KotlinTopLevelExtensionConfig 接口 {id=deprecate-kotlintoplevelextension-and-kotlintoplevelextensionconfig-interfaces}

> **问题** [KT-71602](https://youtrack.jetbrains.com/issue/KT-71602)
>
> **组件** Gradle
>
> **不兼容变更类型** 行为
>
> **摘要** `KotlinTopLevelExtension` 和 `KotlinTopLevelExtensionConfig` 接口已弃用，请改用新的 `KotlinTopLevelExtension` 接口。
> 新接口合并了 `KotlinTopLevelExtensionConfig`、`KotlinTopLevelExtension` 和 `KotlinProjectExtension`，
> 简化了 API 层次结构，并提供了访问 JVM 工具链和编译器属性的官方途径。
>
> **弃用过程**
>
> - 2.1.0 弃用 `KotlinTopLevelExtension` 和 `KotlinTopLevelExtensionConfig` 接口。

### 从构建运行时依赖项中移除 kotlin-compiler-embeddable {id=remove-kotlin-compiler-embeddable-from-build-runtime-dependencies}

> **问题** [KT-61706](https://youtrack.jetbrains.com/issue/KT-61706)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin Gradle 插件（KGP）已从运行时依赖项中移除 `kotlin-compiler-embeddable`。
> 所需模块现在直接包含在 KGP 构件中。为兼容 Gradle 8.2 之前版本中的 Kotlin 运行时，Kotlin 语言版本限定为 2.0。
>
> **弃用过程**
>
> - 2.1.0 使用 `kotlin-compiler-embeddable` 时发出警告。
> - 2.2.0 将此警告升级为错误。

### 从 Kotlin Gradle 插件 API 中隐藏编译器符号 {id=hide-compiler-symbols-from-the-kotlin-gradle-plugin-api}

> **问题** [KT-70251](https://youtrack.jetbrains.com/issue/KT-70251)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin Gradle 插件（KGP）随附的编译器模块符号（如 `KotlinCompilerVersion`）
> 现已从公开 API 中隐藏，以防构建脚本意外访问这些符号。
>
> **弃用过程**
>
> - 2.1.0 访问这些符号时发出警告。
> - 2.2.0 将此警告升级为错误。

### 支持多个稳定性配置文件 {id=add-support-for-multiple-stability-configuration-files}

> **问题** [KT-68345](https://youtrack.jetbrains.com/issue/KT-68345)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Compose 扩展中的 `stabilityConfigurationFile` 属性已弃用，
> 请改用新的 `stabilityConfigurationFiles` 属性，该属性支持指定多个配置文件。
>
> **弃用过程**
>
> - 2.1.0 弃用 `stabilityConfigurationFile` 属性。

### 移除已弃用的平台插件 ID {id=remove-deprecated-platform-plugin-ids}

> **问题** [KT-65565](https://youtrack.jetbrains.com/issue/KT-65565)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 已停止支持以下平台插件 ID：
> * `kotlin-platform-common`
> * `org.jetbrains.kotlin.platform.common`
>
> **弃用过程**
>
> - 1.3 弃用这些平台插件 ID。
> - 2.1.0 停止支持这些平台插件 ID。
