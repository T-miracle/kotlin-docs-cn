[//]: # (title: Kotlin 1.7.0 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 1.6 迁移到 Kotlin 1.7 时参考。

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

<!--
### Title

> **Issue**: [KT-NNNNN](https://youtrack.jetbrains.com/issue/KT-NNNNN)
>
> **Component**: Core language
>
> **不兼容变更类型** 源码
>
> **Short summary**:
>
> **Deprecation cycle**:
>
> - 1.5.20: warning
> - 1.7.0: report an error
-->

### 安全调用的结果类型始终可空 {id=make-safe-call-result-always-nullable}

> **问题** [KT-46860](https://youtrack.jetbrains.com/issue/KT-46860)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.7 开始，即使安全调用的接收者不可为空，安全调用的结果类型也始终可空。
>
> **弃用过程**
>
> - 1.3 之前，对非空接收者上多余的安全调用发出警告。
> - 1.6.20 额外警告用户，多余的安全调用的结果类型将在下一版发生变化。
> - 1.7.0 将安全调用的结果类型改为可空类型。
> 可使用 `-XXLanguage:-SafeCallsAreAlwaysNullable` 临时恢复到 1.7 之前的行为。

### 禁止将 super 调用委托给父类的抽象成员 {id=prohibit-the-delegation-of-super-calls-to-an-abstract-superclass-member}

> **问题** [KT-45508](https://youtrack.jetbrains.com/issue/KT-45508), [KT-49017](https://youtrack.jetbrains.com/issue/KT-49017), [KT-38078](https://youtrack.jetbrains.com/issue/KT-38078)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果显式或隐式的 super 调用被委托给父类的
> _抽象_成员，即使父接口中提供了默认实现，Kotlin 也会报告编译错误。
>
> **弃用过程**
>
> - 1.5.20 对使用未重写所有抽象成员的非抽象类的情况发出警告。
> - 1.7.0 如果 super 调用实际访问了父类的抽象成员，则报错。
> - 1.7.0 启用 `-Xjvm-default=all` 或 `-Xjvm-default=all-compatibility` 兼容模式时会报错，
>   在渐进模式下也会报错。
> - 从 1.8.0 开始，所有情况下均报错。

### 禁止通过非公开主构造函数中声明的公开属性暴露非公开类型 {id=prohibit-exposing-non-public-types-through-public-properties-declared-in-a-non-public-primary-constructor}

> **问题** [KT-28078](https://youtrack.jetbrains.com/issue/KT-28078)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 将禁止在私有主构造函数中声明类型不公开的公开属性。
> 从其他包访问这种属性可能导致 `IllegalAccessError`。
>
> **弃用过程**
>
> - 1.3.20 对在非公开构造函数中声明且类型不公开的公开属性发出警告。
> - 1.6.20 在渐进模式下将此警告升级为错误。
> - 1.7.0 将此警告升级为错误。

### 禁止使用枚举名限定的方式访问尚未初始化的枚举项 {id=prohibit-access-to-uninitialized-enum-entries-qualified-with-the-enum-name}

> **问题** [KT-41124](https://youtrack.jetbrains.com/issue/KT-41124)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.7 禁止在枚举的静态初始化块中
> 通过枚举名限定的方式访问尚未初始化的枚举项。
>
> **弃用过程**
>
> - 1.7.0 在枚举的静态初始化块中访问尚未初始化的枚举项时会报错。

### 禁止在 when 分支条件和循环条件中计算复杂布尔表达式的常量值 {id=prohibit-computing-constant-values-of-complex-boolean-expressions-in-when-condition-branches-and-conditions-of-loops}

> **问题** [KT-39883](https://youtrack.jetbrains.com/issue/KT-39883)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 除字面量 `true` 和 `false` 外，Kotlin 不再根据
> 常量布尔表达式推断分支是否穷尽所有情况或控制流是否可达。
>
> **弃用过程**
>
> - 1.5.30 如果根据 `when` 分支或循环条件中的复杂常量布尔表达式
>   判断 `when` 是否穷尽所有情况或控制流是否可达，则发出警告。
> - 1.7.0 将此警告升级为错误。

### 默认要求以枚举、密封类型或 Boolean 为主体的 when 语句穷尽所有情况 {id=make-when-statements-with-enum-sealed-and-boolean-subjects-exhaustive-by-default}

> **问题** [KT-47709](https://youtrack.jetbrains.com/issue/KT-47709)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.7 对未穷尽所有情况且主体为枚举、密封类型或 Boolean 的 `when` 语句报错。
>
> **弃用过程**
>
> - 1.6.0 对此类未穷尽所有情况的 `when` 语句发出警告，在渐进模式下报错。
> - 1.7.0 将此警告升级为错误。

### 弃用带主体的 when 中容易引起混淆的语法 {id=deprecate-confusing-grammar-in-when-with-subject}

> **问题** [KT-48385](https://youtrack.jetbrains.com/issue/KT-48385)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 弃用了 `when` 条件表达式中几种容易引起混淆的语法结构。
>
> **弃用过程**
>
> - 1.6.20 对相关表达式发出弃用警告。
> - 1.8.0 将此警告升级为错误。
> - 从 1.8 开始，将部分已弃用的语法结构用于新的语言特性。

### 改进类型可空性增强机制 {id=type-nullability-enhancement-improvements}

> **问题** [KT-48623](https://youtrack.jetbrains.com/issue/KT-48623)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.7 将更改加载和解释 Java 代码中类型可空性注解的方式。
>
> **弃用过程**
>
> - 1.4.30 当更精确的类型可空性可能导致错误时发出警告。
> - 1.7.0 更精确地推断 Java 类型的可空性。
> 可使用 `-XXLanguage:-TypeEnhancementImprovementsInStrictMode` 临时恢复到 1.7 之前的行为。

### 避免不同数值类型之间的隐式强制转换 {id=prevent-implicit-coercions-between-different-numeric-types}

> **问题** [KT-48645](https://youtrack.jetbrains.com/issue/KT-48645)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 如果语义上只需要向下转型为某个原始数值类型，Kotlin 将不再自动执行数值转换。
>
> **弃用过程**
>
> - 1.5.30 之前，所有受影响的情况都沿用旧行为。
> - 1.5.30 修正生成的委托属性访问器中的向下转型行为。
>   可使用 `-Xuse-old-backend` 临时恢复到 1.5.30 修复之前的行为。
> - 从 1.7.20 开始，修正其他受影响场景中的向下转型行为。

### 弃用编译器选项 -Xjvm-default 的 enable 和 compatibility 模式 {id=deprecate-the-enable-and-the-compatibility-modes-of-the-compiler-option-xjvm-default}

> **问题** [KT-46329](https://youtrack.jetbrains.com/issue/KT-46329)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 在 Kotlin 1.6.20 中，使用 `-Xjvm-default` 编译器选项的 `enable` 和 `compatibility` 模式会触发警告。
>
> **弃用过程**
>
> - 1.6.20 对使用 `-Xjvm-default` 的 `enable` 和 `compatibility` 模式发出警告。
> - 从 1.8.0 开始，将此警告升级为错误。

### 禁止使用尾随 lambda 表达式调用名为 suspend 的函数 {id=prohibit-calls-to-functions-named-suspend-with-a-trailing-lambda}

> **问题** [KT-22562](https://youtrack.jetbrains.com/issue/KT-22562)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.6 开始，如果用户定义的 `suspend` 函数只接受一个函数类型的实参，就不能再通过尾随 lambda 表达式传入该实参。
>
> **弃用过程**
>
> - 1.3.0 对此类函数调用发出警告。
> - 1.6.0 将此警告升级为错误。
> - 1.7.0 修改语言语法，将 `{` 之前的 `suspend` 解析为关键字。

### 禁止对其他模块中基类的属性进行智能转换 {id=prohibit-smart-cast-on-a-base-class-property-if-the-base-class-is-from-another-module}

> **问题** [KT-52629](https://youtrack.jetbrains.com/issue/KT-52629)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.7 开始，如果父类位于其他模块，
> 就不允许对该父类的属性进行智能转换。
>
> **弃用过程**
>
> - 1.6.0 对其他模块中父类声明的属性进行智能转换时发出警告。
> - 1.7.0 将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitSmartcastsOnPropertyFromAlienBaseClass` 临时恢复到 1.7 之前的行为。

### 在类型推断期间保留有效约束 {id=do-not-neglect-meaningful-constraints-during-type-inference}

> **问题** [KT-52668](https://youtrack.jetbrains.com/issue/KT-52668)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 由于一项错误的优化，Kotlin 1.4 至 1.6 在类型推断过程中忽略了部分类型约束。
> 这可能使不安全的代码通过编译，并在运行时引发 `ClassCastException`。
> Kotlin 1.7 会考虑这些约束，从而阻止此类不安全的代码通过编译。
>
> **弃用过程**
>
> - 1.5.20 如果考虑全部类型推断约束会导致表达式出现类型不匹配，则对该表达式发出警告。
> - 1.7.0 考虑全部约束，将此警告升级为错误。
> 可使用 `-XXLanguage:-ProperTypeInferenceConstraintsProcessing` 临时恢复到 1.7 之前的行为。


## 标准库 {id=standard-library}

### 逐步将集合的 min 和 max 函数的返回类型改为非空类型 {id=gradually-change-the-return-type-of-collection-min-and-max-functions-to-non-nullable}

> **问题** [KT-38854](https://youtrack.jetbrains.com/issue/KT-38854)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.7 将集合的 `min` 和 `max` 函数的返回类型改为非空类型。
>
> **弃用过程**
>
> - 1.4.0 引入同义的 `...OrNull` 函数，并弃用受影响的 API，详见相关问题。
> - 1.5.0 将受影响 API 的弃用级别提升为错误。
> - 1.6.0 从公开 API 中隐藏已弃用的函数。
> - 1.7.0 重新引入受影响的 API，但返回类型改为非空类型。

### 弃用浮点数数组的 contains、indexOf 和 lastIndexOf 函数 {id=deprecate-floating-point-array-functions-contains-indexof-lastindexof}

> **问题** [KT-28753](https://youtrack.jetbrains.com/issue/KT-28753)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 弃用浮点数数组的 `contains`、`indexOf` 和 `lastIndexOf` 函数，因为它们按 IEEE 754 规则比较值，未采用全序关系。
>
> **弃用过程**
>
> - 1.4.0 弃用相关函数并发出警告。
> - 1.6.0 将弃用级别提升为错误。
> - 1.7.0 从公开 API 中隐藏已弃用的函数。

### 将 kotlin.dom 和 kotlin.browser 包中的声明迁移到 kotlinx.* {id=migrate-declarations-from-kotlindom-and-kotlinbrowser-packages-to-kotlinx}

> **问题** [KT-39330](https://youtrack.jetbrains.com/issue/KT-39330)
>
> **组件** kotlin-stdlib (JS)
>
> **不兼容变更类型** 源码
>
> **摘要** 为将来从标准库中提取这些声明作准备，`kotlin.dom` 和 `kotlin.browser` 包中的声明移到了相应的 `kotlinx.*` 包中。
>
> **弃用过程**
>
> - 1.4.0 在 `kotlinx.dom` 和 `kotlinx.browser` 包中引入替代 API。
> - 1.4.0 弃用 `kotlin.dom` 和 `kotlin.browser` 包中的 API，建议改用上述新 API。
> - 1.6.0 将弃用级别提升为错误。
> - 从 1.8 开始，从标准库移除已弃用的函数。
> - 从 1.8 开始，将 kotlinx.* 包中的 API 移至独立库。


### 弃用部分 JS 专用 API {id=deprecate-some-js-only-api}

> **问题** [KT-48587](https://youtrack.jetbrains.com/issue/KT-48587)
>
> **组件** kotlin-stdlib (JS)
>
> **不兼容变更类型** 源码
>
> **摘要** 标准库中若干 JS 专用函数已弃用，计划后续移除。包括 `String.concat(String)`、`String.match(regex: String)`、`String.matches(regex: String)`，以及接受比较函数的数组 `sort` 函数，例如 `Array<out T>.sort(comparison: (a: T, b: T) -> Int)`。
>
> **弃用过程**
>
> - 1.6.0 弃用相关函数并发出警告。
> - 1.8.0 将弃用级别提升为错误。
> - 1.9.0 从公开 API 中移除已弃用的函数。


## 工具 {id=tools}

### 移除 KotlinGradleSubplugin 类 {id=remove-kotlingradlesubplugin-class}

> **问题** [KT-48831](https://youtrack.jetbrains.com/issue/KT-48831)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除 `KotlinGradleSubplugin` 类。请改用 `KotlinCompilerPluginSupportPlugin` 类。
>
> **弃用过程**
>
> - 1.6.0 将弃用级别提升为错误。
> - 1.7.0 移除已弃用的类。

### 移除 useIR 编译器选项 {id=remove-useir-compiler-option}

> **问题** [KT-48847](https://youtrack.jetbrains.com/issue/KT-48847)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除已弃用并隐藏的 `useIR` 编译器选项。
>
> **弃用过程**
>
> - 1.5.0 将弃用级别提升为警告。
> - 1.6.0 隐藏此选项。
> - 1.7.0 移除已弃用的选项。

### 弃用 kapt.use.worker.api Gradle 属性 {id=deprecate-kaptuseworkerapi-gradle-property}

> **问题** [KT-48826](https://youtrack.jetbrains.com/issue/KT-48826)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 弃用 `kapt.use.worker.api` 属性。该属性控制是否通过 Gradle Workers API 运行 kapt，默认为 true。
>
> **弃用过程**
>
> - 1.6.20 将弃用级别提升为警告。
> - 从 1.8.0 开始，移除此属性。

### 移除 kotlin.experimental.coroutines Gradle DSL 选项和 kotlin.coroutines Gradle 属性 {id=remove-kotlinexperimentalcoroutines-gradle-dsl-option-and-kotlincoroutines-gradle-property}

> **问题** [KT-50494](https://youtrack.jetbrains.com/issue/KT-50494)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除 Gradle DSL 选项 `kotlin.experimental.coroutines` 和 `kotlin.coroutines` 属性。
>
> **弃用过程**
>
> - 1.6.20 将弃用级别提升为警告。
> - 1.7.0 移除该 DSL 选项、包含它的 `experimental` 代码块以及该属性。

### 弃用 useExperimentalAnnotation 编译器选项 {id=deprecate-useexperimentalannotation-compiler-option}

> **问题** [KT-47763](https://youtrack.jetbrains.com/issue/KT-47763)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除已隐藏的 Gradle 函数 `useExperimentalAnnotation()`。该函数用于在模块中选择加入某个 API。
> 可以改用 `optIn()` 函数。
>
> **弃用过程**
>
> - 1.6.0 隐藏已弃用的选项。
> - 1.7.0 移除已弃用的选项。

### 弃用 kotlin.compiler.execution.strategy 系统属性 {id=deprecate-kotlincompilerexecutionstrategy-system-property}

> **问题** [KT-51830](https://youtrack.jetbrains.com/issue/KT-51830)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 弃用用于选择编译器执行策略的系统属性 `kotlin.compiler.execution.strategy`。
> 请改用 Gradle 属性 `kotlin.compiler.execution.strategy` 或编译任务属性 `compilerExecutionStrategy`。
>
> **弃用过程**
>
> - 1.7.0 将弃用级别提升为警告。
> - 在 1.7.0 之后移除此属性。

### 移除 kotlinOptions.jdkHome 编译器选项 {id=remove-kotlinoptionsjdkhome-compiler-option}

> **问题** [KT-46541](https://youtrack.jetbrains.com/issue/KT-46541)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除 `kotlinOptions.jdkHome` 编译器选项。该选项用于将指定位置的自定义 JDK 加入类路径，
> 替代默认的 `JAVA_HOME`。请改用 [Java 工具链](gradle-configure-project.md#gradle-java-toolchains-support)。
>
> **弃用过程**
>
> - 1.5.30 将弃用级别提升为警告。
> - 在 1.7.0 之后移除此选项。

### 移除 noStdlib 编译器选项 {id=remove-nostdlib-compiler-option}

> **问题** [KT-49011](https://youtrack.jetbrains.com/issue/KT-49011)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除 `noStdlib` 编译器选项。Gradle 插件通过 `kotlin.stdlib.default.dependency=true` 属性控制是否引入 Kotlin 标准库。
>
> **弃用过程**
>
> - 1.5.0 将弃用级别提升为警告。
> - 1.7.0 移除此选项。

### 移除 kotlin2js 和 kotlin-dce-plugin 插件 {id=remove-kotlin2js-and-kotlin-dce-plugin-plugins}

> **问题** [KT-48276](https://youtrack.jetbrains.com/issue/KT-48276)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除 `kotlin2js` 和 `kotlin-dce-plugin` 插件。请使用新的 `org.jetbrains.kotlin.js` 插件替代 `kotlin2js`。
> 正确配置 Kotlin/JS Gradle 插件后即可启用死代码消除（DCE）。

>
> **弃用过程**
>
> - 1.4.0 将弃用级别提升为警告。
> - 1.7.0 移除这些插件。

### 编译任务的变化 {id=changes-in-compile-tasks}

> **问题** [KT-32805](https://youtrack.jetbrains.com/issue/KT-32805)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 编译任务不再继承 Gradle 的 `AbstractCompile` 任务，因此
> Kotlin 用户的脚本不再能使用 `sourceCompatibility` 和 `targetCompatibility` 输入。
> `SourceTask.stableSources` 输入也不再可用。`sourceFilesExtensions` 输入已移除。
> 已弃用的 `Gradle destinationDir: File` 输出已被 `destinationDirectory: DirectoryProperty` 输出替代。
> `KotlinCompile` 任务的 `classpath` 属性已弃用。
>
> **弃用过程**
>
> - 1.7.0 相关输入不再可用，输出被替换，`classpath` 属性已弃用。
