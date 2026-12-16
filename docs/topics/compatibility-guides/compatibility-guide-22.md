[//]: # (title: Kotlin 2.2.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 2.1 迁移到 Kotlin 2.2 时参考。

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

### `-language-version` 停止支持 1.6 和 1.7 {id=drop-support-in-language-version-for-1-6-and-1-7}

> **问题** [KT-71793](https://youtrack.jetbrains.com/issue/KT-71793)
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 2.2 开始，编译器不再支持 [`-language-version=1.6`](compiler-reference.md#language-version-version) 或 `-language-version=1.7`。
> 这意味着你不能再选择 1.8 之前版本的语言特性集。不过，Kotlin 语言本身
> 仍完全向后兼容 Kotlin 1.0。
>
> **弃用过程**
>
> - 2.1.0 将 `-language-version` 设为 1.6 或 1.7 时发出警告。
> - 2.2.0 将 `-language-version` 设为 1.8 或 1.9 时发出警告，设为 1.6 或 1.7 时改为报错。

### 默认为带注解的 lambda 表达式启用 invokedynamic {id=enable-invokedynamic-for-annotated-lambdas-by-default}

> **问题** [KTLC-278](https://youtrack.jetbrains.com/issue/KTLC-278)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 带注解的 lambda 表达式现在默认通过 `LambdaMetafactory` 使用 `invokedynamic`，与 Java lambda 表达式的行为一致。
> 这会影响依赖反射从生成的 lambda 类中获取注解的代码。
> 要恢复原来的行为，请使用编译器选项 `-Xindy-allow-annotated-lambdas=false`。
>
> **弃用过程**
>
> - 2.2.0 默认为带注解的 lambda 表达式启用 `invokedynamic`。

### K2 禁止通过展开后带有型变修饰符的类型别名调用构造函数或继承类型 {id=prohibit-constructor-call-and-inheritance-on-type-aliases-with-variance-in-expanded-types-in-k2}

> **问题** [KTLC-4](https://youtrack.jetbrains.com/issue/KTLC-4)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果类型别名展开后的类型使用了 `out` 等型变修饰符，K2 编译器不再支持通过该别名调用构造函数或继承该类型。
> 此前，直接使用原始类型时不允许的操作，通过类型别名却可以执行。本次变更消除了这种不一致。
> 迁移时，请在需要的地方显式使用原始类型。
>
> **弃用过程**
>
> - 2.0.0 如果类型别名展开后的类型带有型变修饰符，通过该别名调用构造函数或将其用作超类型时发出警告。
> - 2.2.0 将此警告升级为错误。

### 禁止从 Kotlin getter 生成合成属性 {id=prohibit-synthetic-properties-from-kotlin-getters}

> **问题** [KTLC-272](https://youtrack.jetbrains.com/issue/KTLC-272)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于 Kotlin 中定义的 getter，不再允许使用对应的合成属性。
> 这一变更会影响 Java 类继承 Kotlin 类的情况，也会影响 `java.util.LinkedHashSet` 等映射类型的使用。
> 迁移时，请将属性访问改为直接调用相应的 getter 函数。
>
> **弃用过程**
>
> - 2.0.0 访问从 Kotlin getter 生成的合成属性时发出警告。
> - 2.2.0 将此警告升级为错误。

### 更改 JVM 上接口函数的默认方法生成方式 {id=change-default-method-generation-for-interface-functions-on-jvm}

> **问题** [KTLC-269](https://youtrack.jetbrains.com/issue/KTLC-269)
>
> **组件** 核心语言
>
> **不兼容变更类型** 二进制
>
> **摘要** 除非另行配置，否则接口中声明的函数现在会编译为 JVM 默认方法。
> 如果互不相关的超类型定义了相互冲突的实现，Java 代码可能出现编译错误。
> 此行为由已稳定的编译器选项 `-jvm-default` 控制，该选项取代了已弃用的 `-Xjvm-default` 选项。
> 要恢复先前的行为，仅在 `DefaultImpls` 类和子类中生成默认实现，请使用 `-jvm-default=disable`。
>
> **弃用过程**
>
> - 2.2.0 编译器选项 `-jvm-default` 的默认值改为 `enable`。

### 禁止在注解类的属性上使用以字段为目标的注解 {id=forbid-field-targeted-annotations-on-annotation-properties}

> **问题** [KTLC-7](https://youtrack.jetbrains.com/issue/KTLC-7)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 注解类的属性上不再允许使用以字段为目标的注解。
> 尽管这些注解并未产生可观察到的效果，此变更仍可能影响依赖它们的自定义 IR 插件。
> 迁移时，请从属性上移除以字段为目标的注解。
>
> **弃用过程**
>
> - 2.1.0 弃用在注解类的属性上使用 `@JvmField` 的做法，并发出警告。
> - 2.1.20 在注解类的属性上使用任何以字段为目标的注解时均发出警告。
> - 2.2.0 将此警告升级为错误。

### 禁止在类型别名中使用具化类型形参 {id=forbid-reified-type-parameters-in-type-aliases}

> **问题** [KTLC-5](https://youtrack.jetbrains.com/issue/KTLC-5)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 类型别名的类型形参不再允许使用 `reified` 修饰符。
> 具化类型形参仅在内联函数中有效，因此在类型别名中使用它们并无效果。
> 迁移时，请从 `typealias` 声明中移除 `reified` 修饰符。
>
> **弃用过程**
>
> - 2.1.0 在类型别名中使用具化类型形参时发出警告。
> - 2.2.0 将此警告升级为错误。

### 修正内联值类针对 `Number` 和 `Comparable` 的类型检查 {id=correct-type-checks-on-inline-value-classes-for-number-and-comparable}

> **问题** [KTLC-21](https://youtrack.jetbrains.com/issue/KTLC-21)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 在 `is` 和 `as` 检查中，内联值类不再被视为 `java.lang.Number` 或 `java.lang.Comparable` 的实现类。
> 此前，对装箱后的内联类执行这些检查会得到错误结果。
> 现在，这项优化仅适用于原始类型及其包装类。
>
> **弃用过程**
>
> - 2.2.0 启用新行为。

### 禁止使用间接依赖项中不可访问的泛型类型 {id=prohibit-inaccessible-generic-types-from-indirect-dependencies}

> **问题** [KTLC-3](https://youtrack.jetbrains.com/issue/KTLC-3)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 使用来自间接依赖项且对编译器不可见的类型时，K2 编译器现在会报错。
> 例如，lambda 形参或泛型类型实参引用的类型可能因缺少依赖项而不可用。
>
> **弃用过程**
>
> - 2.0.0 在 lambda 表达式中使用不可访问的泛型类型，或在特定情况下使用不可访问的泛型类型实参时，编译器会报错。在 lambda 表达式中使用不可访问的非泛型类型，或在表达式类型和超类型中使用不可访问的类型实参时，编译器会发出警告。
> - 2.1.0 在 lambda 表达式中使用不可访问的非泛型类型时，将警告升级为错误。
> - 2.2.0 在表达式类型中使用不可访问的类型实参时，将警告升级为错误。

### 强制检查类型形参上界的可见性 {id=enforce-visibility-checks-on-type-parameter-bounds}

> **问题** [KTLC-274](https://youtrack.jetbrains.com/issue/KTLC-274)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 函数和属性的类型形参上界的可见性不得低于声明本身的可见性。
> 这可以防止间接暴露不可访问的类型。以前，这种写法可以通过编译，但在某些情况下会导致运行失败或 IR 验证错误。
>
> **弃用过程**
>
> - 2.1.0 如果在声明的可见范围内无法访问类型形参的上界，则发出警告。
> - 2.2.0 将此警告升级为错误。

### 在非私有内联函数中暴露私有类型时报错 {id=report-errors-when-exposing-private-types-in-non-private-inline-functions}

> **问题** [KT-70916](https://youtrack.jetbrains.com/issue/KT-70916)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 非私有内联函数不再允许访问私有类型、函数或属性。
> 迁移时，可以避免引用私有实体、将函数设为私有，或移除 `inline` 修饰符。
> 请注意，移除 `inline` 会破坏二进制兼容性。
>
> **弃用过程**
>
> - 2.2.0 在非私有内联函数中访问私有类型或成员时报错。

### 禁止在用作形参默认值的 lambda 表达式中使用非局部返回 {id=forbid-non-local-returns-in-lambdas-used-as-parameter-s-default-value}

> **问题** [KTLC-286](https://youtrack.jetbrains.com/issue/KTLC-286)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 用作形参默认值的 lambda 表达式中不再允许使用非局部返回语句。
> 此前，这种写法可以通过编译，但会在运行时崩溃。迁移时，请重写 lambda 表达式以避免非局部返回，或将相关逻辑移到默认值之外。
>
> **弃用过程**
>
> - 2.2.0 在用作形参默认值的 lambda 表达式中使用非局部返回时报错。

## 标准库 {id=standard-library}

### 弃用 `kotlin.native.Throws` {id=deprecate-kotlinnativethrows}

> **问题** [KT-72137](https://youtrack.jetbrains.com/issue/KT-72137)
>
> **组件** Kotlin/Native
>
> **不兼容变更类型** 源码
>
> **摘要** `kotlin.native.Throws` 已弃用，请改用公共注解 [`kotlin.Throws`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-throws/)。
>
> **弃用过程**
>
> - 1.9.0 使用 `kotlin.native.Throws` 时发出警告。
> - 2.2.0 将此警告升级为错误。

### 弃用 `AbstractDoubleTimeSource` {id=deprecate-abstractdoubletimesource}

> **问题** [KT-72137](https://youtrack.jetbrains.com/issue/KT-72137)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** `AbstractDoubleTimeSource` 已弃用，请改用 [`AbstractLongTimeSource`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.time/-abstract-long-time-source/)。
>
> **弃用过程**
>
> - 1.8.20 使用 `AbstractDoubleTimeSource` 时发出警告。
> - 2.2.0 将此警告升级为错误。

## 工具 {id=tools}

### 修正 `KotlinCompileTool` 的 `setSource()` 函数以替换源文件 {id=correct-setsource-function-in-kotlincompiletool-to-replace-sources}

> **问题** [KT-59632](https://youtrack.jetbrains.com/issue/KT-59632)
>
> **组件** Gradle
>
> **不兼容变更类型** 行为
>
> **摘要** [`setSource()`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compile-tool/set-source.html#) 函数现在会替换 [`KotlinCompileTool`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compile-tool/#) 接口中已配置的源文件，之前的行为是追加源文件。
> 如果要保留现有源文件并添加新的源文件，请使用 [`source()`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compile-tool/source.html#) 函数。
>
> **弃用过程**
>
> - 2.2.0 启用新行为。

### 弃用 `KotlinCompilationOutput#resourcesDirProvider` 属性 {id=deprecate-kotlincompilationoutput-resourcesdirprovider-property}

> **问题** [KT-70620](https://youtrack.jetbrains.com/issue/KT-70620)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `KotlinCompilationOutput#resourcesDirProvider` 属性已弃用。
> 请在 Gradle 构建脚本中改用 [`KotlinSourceSet.resources`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/resources.html) 添加额外的资源目录。
>
> **弃用过程**
>
> - 2.1.0 弃用 `KotlinCompilationOutput#resourcesDirProvider`，并发出警告。
> - 2.2.0 将此警告升级为错误。

### 弃用 `BaseKapt.annotationProcessorOptionProviders` 属性 {id=deprecate-basekapt-annotationprocessoroptionproviders-property}

> **问题** [KT-58009](https://youtrack.jetbrains.com/issue/KT-58009)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** [`BaseKapt.annotationProcessorOptionProviders`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-base-kapt/annotation-processor-option-providers.html#) 属性已弃用，请改用
> `BaseKapt.annotationProcessorOptionsProviders`。新属性接受的类型从 `MutableList<Any>` 改为 `ListProperty<CommandLineArgumentProvider>`。
> 这样就明确了预期的元素类型，可避免因添加错误的元素（如嵌套列表）而在运行时出错。
> 如果现有代码将整个列表作为单个元素添加，请将 `add()` 函数替换为 `addAll()` 函数。
>
> **弃用过程**
>
> - 2.2.0 强制 API 使用新类型。

### 弃用 `kotlin-android-extensions` 插件 {id=deprecate-kotlin-android-extensions-plugin}

> **问题** [KT-72341](https://youtrack.jetbrains.com/issue/KT-72341/)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `kotlin-android-extensions` 插件已弃用。请改用独立的 [`kotlin-parcelize`](https://plugins.gradle.org/plugin/org.jetbrains.kotlin.plugin.parcelize) 插件
> 生成 `Parcelable` 实现，并使用 Android Jetpack 的[视图绑定](https://developer.android.com/topic/libraries/view-binding)
> 替代合成视图。
>
> **弃用过程**
>
> - 1.4.20 弃用该插件。
> - 2.1.20 使用该插件会出现配置错误，且不会执行任何插件代码。
> - 2.2.0 移除插件代码。
> - 2.4.0 移除插件 ID。

### 弃用 `kotlinOptions` DSL {id=deprecate-kotlinoptions-dsl}

> **问题** [KT-54110](https://youtrack.jetbrains.com/issue/KT-54110)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 通过 `kotlinOptions` DSL 和相关的
> `KotlinCompile<KotlinOptions>` 任务接口配置编译器选项的方式已弃用，请改用新的 `compilerOptions` DSL。
> `kotlinOptions` 接口中的每个属性现在也都单独标记为已弃用。
> 迁移时，请使用 `compilerOptions` DSL 配置编译器选项。详情见[从 `kotlinOptions {}` 迁移到 `compilerOptions {}`](gradle-compiler-options.md#migrate-from-kotlinoptions-to-compileroptions)。
>
> **弃用过程**
>
> - 2.0.0 使用 `kotlinOptions` DSL 时发出警告。
> - 2.2.0 将警告升级为错误，并弃用 `kotlinOptions` 中的所有属性。

### 移除 `kotlin.incremental.useClasspathSnapshot` 属性 {id=remove-kotlinincrementaluseclasspathsnapshot-property}

> **问题** [KT-62963](https://youtrack.jetbrains.com/issue/KT-62963)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Gradle 属性 `kotlin.incremental.useClasspathSnapshot` 已移除。
> 该属性用于控制已弃用的基于历史记录的 JVM 增量编译模式。自 Kotlin 1.8.20 起，默认启用的基于类路径的增量编译已取代这一模式。
>
> **弃用过程**
>
> - 2.0.20 弃用 `kotlin.incremental.useClasspathSnapshot` 属性，并发出警告。
> - 2.2.0 移除此属性。

### Kotlin 脚本的弃用项 {id=deprecations-to-kotlin-scripting}

> **问题** [KT-71685](https://youtrack.jetbrains.com/issue/KT-71685), [KT-75632](https://youtrack.jetbrains.com/issue/KT-75632/), [KT-76196](https://youtrack.jetbrains.com/issue/KT-76196/).
>
> **组件** 脚本
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.2.0 弃用对以下功能的支持：
>   * REPL
>   * JSR-223。相关 [JSR](https://jcp.org/en/jsr/detail?id=223) 已处于**已撤回**状态。JSR-223 实现仍可在语言版本 1.9 下运行，但未来没有迁移到 K2 编译器的计划。
>   * `KotlinScriptMojo` Maven 插件。继续使用该插件会收到编译器警告。
>
> 更多信息见我们的[博客文章](https://blog.jetbrains.com/kotlin/2024/11/state-of-kotlin-scripting-2024/)。
>
> **弃用过程**
>
> - 2.1.0 弃用在 `kotlinc` 中使用 REPL 的方式，并发出警告。
> - 2.2.0 弃用 JSR-223，可切换至语言版本 1.9 恢复支持。同时弃用 `KotlinScriptMojo` Maven 插件。
> - 2.4.0 移除通过 `KotlinScriptMojo` Maven 插件执行 Kotlin 脚本的功能。

### 弃用消歧标识符属性 {id=deprecate-disambiguation-classifier-properties}

> **问题** [KT-58231](https://youtrack.jetbrains.com/issue/KT-58231)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 以前用于控制 Kotlin Gradle 插件如何消除源码集名称和
> IDE 导入歧义的选项已过时。因此，`KotlinTarget` 接口中的以下属性现已弃用：
>
> * `useDisambiguationClassifierAsSourceSetNamePrefix`
> * `overrideDisambiguationClassifierOnIdeImport`
>
> **弃用过程**
>
> - 2.0.0 使用这些 Gradle 属性时发出警告。
> - 2.1.0 将此警告升级为错误。
> - 2.2.0 移除这些 Gradle 属性。

### 弃用公共化参数 {id=deprecate-commonization-parameters}

> **问题** [KT-75161](https://youtrack.jetbrains.com/issue/KT-75161)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin Gradle 插件已弃用实验性公共化模式的参数。
> 这些参数可能导致无效的编译构件生成并被缓存。请按以下步骤删除受影响的构件：
>
> 1. 从 `gradle.properties` 文件中移除以下选项：
>
>    ```none
>    kotlin.mpp.enableOptimisticNumberCommonization
>    kotlin.mpp.enablePlatformIntegerCommonization
>    ```
>
> 2. 清除 `~/.konan/*/klib/commonized` 目录中的公共化缓存，或运行以下命令：
>
>    ```bash
>    ./gradlew cleanNativeDistributionCommonization
>    ```
>
> **弃用过程**
>
> - 2.2.0 弃用公共化参数，使用时报错。
> - 2.2.20 移除公共化参数。

### 弃用对旧版元数据编译的支持 {id=deprecate-support-for-legacy-metadata-compilation}

> **问题** [KT-61817](https://youtrack.jetbrains.com/issue/KT-61817)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 此前用于设置层次结构以及在公共源码集与中间源码集之间
> 创建中间源码集的选项已过时。
> 以下编译器选项已移除：
>
> * `isCompatibilityMetadataVariantEnabled`
> * `withGranularMetadata`
> * `isKotlinGranularMetadataEnabled`
>
> **弃用过程**
>
> - 2.2.0 从 Kotlin Gradle 插件中移除这些编译器选项。

### 弃用 `KotlinCompilation.source` API {id=deprecate-kotlincompilation-source-api}

> **问题** [KT-64991](https://youtrack.jetbrains.com/issue/KT-64991)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 以前可以通过 `KotlinCompilation.source` API 将 Kotlin 源码集直接添加到
> Kotlin 编译中。这种用法现已弃用。
>
> **弃用过程**
>
> - 1.9.0 使用 `KotlinCompilation.source` 时发出警告。
> - 1.9.20 将此警告升级为错误。
> - 2.2.0 从 Kotlin Gradle 插件中移除 `KotlinCompilation.source`。尝试使用该 API 会导致构建脚本在编译时
> 出现“无法解析的引用”（unresolved reference）错误。

### 弃用目标预设 API {id=deprecate-target-presets-apis}

> **问题** [KT-71698](https://youtrack.jetbrains.com/issue/KT-71698)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 多平台的目标预设已过时。现在，`jvm()`
> 和 `iosSimulatorArm64()` 等目标 DSL 函数已能满足相同需求。所有与预设相关的 API 均已弃用：
>
> * `org.jetbrains.kotlin.gradle.dsl.KotlinMultiplatformExtension` 中的 `presets` 属性
> * `org.jetbrains.kotlin.gradle.plugin.KotlinTargetPreset` 接口及其所有派生类型
> * `fromPreset` 的各个重载
>
> **弃用过程**
>
> - 1.9.20 每当使用预设相关 API 时发出警告。
> - 2.0.0 将此警告升级为错误。
> - 2.2.0 从 Kotlin Gradle 插件的公开 API 中移除预设相关 API。仍使用这些 API 的源代码会因
> “无法解析的引用”（unresolved reference）错误而无法编译。二进制文件（如 Gradle 插件）可能会出现链接错误，
> 除非使用最新版本的 Kotlin Gradle 插件重新编译它们。

### 弃用 Apple 目标的快捷函数 {id=deprecate-apple-target-shortcuts}

> **问题** [KT-70615](https://youtrack.jetbrains.com/issue/KT-70615)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 多平台 DSL 中的目标快捷函数 `ios()`、`watchos()` 和 `tvos()` 已弃用。
> 这些快捷函数用于为 Apple 目标创建部分源码集层次结构。Kotlin 多平台 Gradle
> 插件现在提供了内置的层次结构模板。请直接指定目标列表，插件会
> 自动为这些目标设置中间源码集。
>
> **弃用过程**
>
> - 1.9.20 使用目标快捷函数时发出警告，默认启用默认层次结构模板。
> - 2.1.0 使用目标快捷函数时报错。
> - 2.2.0 从 Kotlin 多平台 Gradle 插件中移除目标快捷函数 DSL。

### 弃用 `publishAllLibraryVariants()` 函数 {id=deprecate-publishalllibraryvariants-function}

> **问题** [KT-60623](https://youtrack.jetbrains.com/issue/KT-60623)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `publishAllLibraryVariants()` 函数已弃用。它原本用于发布 Android 目标的所有
> 构建变体。由于这种方式可能导致变体解析问题，尤其是在使用
> 多种产品风味和构建类型时，因此已不再推荐。请改用 `publishLibraryVariants()` 函数
> 指定要发布的构建变体。
>
> **弃用过程**
>
> - 2.2.0 弃用 `publishAllLibraryVariants()`。

### 弃用 `android` 目标 {id=deprecate-android-target}

> **问题** [KT-71608](https://youtrack.jetbrains.com/issue/KT-71608)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 当前 Kotlin DSL 已弃用 `android` 目标名称。请改用 `androidTarget`。
>
> **弃用过程**
>
> - 1.9.0 在 Kotlin 多平台项目中使用 `android` 名称时发出弃用警告。
> - 2.1.0 将此警告升级为错误。
> - 2.2.0 从 Kotlin 多平台 Gradle 插件中移除 `android` 目标 DSL。

### 弃用 `CInteropProcess` 中的 `konanVersion` {id=deprecate-konanversion-in-cinteropprocess}

> **问题** [KT-71069](https://youtrack.jetbrains.com/issue/KT-71069)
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
> - 2.3.0 从 Kotlin Gradle 插件中移除 `konanVersion` 属性。

### 弃用 `CInteropProcess` 中的 `destinationDir` {id=deprecate-destinationdir-in-cinteropprocess}

> **问题** [KT-71068](https://youtrack.jetbrains.com/issue/KT-71068)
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
> - 2.3.0 从 Kotlin Gradle 插件中移除 `destinationDir` 属性。

### 弃用 `kotlinArtifacts` API {id=deprecate-kotlinartifacts-api}

> **问题** [KT-74953](https://youtrack.jetbrains.com/issue/KT-74953)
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
