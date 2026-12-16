[//]: # (title: Kotlin 1.6.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 1.5 迁移到 Kotlin 1.6 时参考。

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

### 默认要求以枚举、密封类型或 Boolean 为主体的 when 语句穷尽所有情况 {id=make-when-statements-with-enum-sealed-and-boolean-subjects-exhaustive-by-default}

> **问题** [KT-47709](https://youtrack.jetbrains.com/issue/KT-47709)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 对未穷尽所有情况且主体为枚举、密封类型或 Boolean 的 `when` 语句发出警告。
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
> **摘要** Kotlin 1.6 将弃用 `when` 条件表达式中几种容易引起混淆的语法结构。
>
> **弃用过程**
>
> - 1.6.20 对相关表达式发出弃用警告。
> - 1.8.0 将此警告升级为错误。
> - 从 1.8 开始，将部分已弃用的语法结构用于新的语言特性。

### 禁止在伴生对象和嵌套对象调用父类构造函数时访问外层类的成员 {id=prohibit-access-to-class-members-in-the-super-constructor-call-of-its-companion-and-nested-objects}

> **问题** [KT-25289](https://youtrack.jetbrains.com/issue/KT-25289)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在伴生对象或普通对象的父类构造函数调用中，如果实参表达式的接收者指向外层声明，Kotlin 1.6 就会报错。
>
> **弃用过程**
>
> - 1.5.20 对有问题的实参发出警告。
> - 1.6.0 将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitSelfCallsInNestedObjects` 临时恢复到 1.6 之前的行为。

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
> - 从 1.6.20 开始，修正其他受影响场景中的向下转型行为。

### 禁止声明容器注解违反 Java 语言规范的可重复注解类 {id=prohibit-declarations-of-repeatable-annotation-classes-whose-container-annotation-violates-jls}

> **问题** [KT-47928](https://youtrack.jetbrains.com/issue/KT-47928)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 将检查可重复注解的容器注解是否满足 [JLS 9.6.3](https://docs.oracle.com/javase/specs/jls/se16/html/jls-9.html#jls-9.6.3) 对返回数组的 value 方法、保留策略及注解目标的要求。
>
> **弃用过程**
>
> - 1.5.30 对违反 JLS 要求的容器注解声明发出警告，在渐进模式下报错。
> - 1.6.0 将此警告升级为错误。
>   可使用 `-XXLanguage:-RepeatableAnnotationContainerConstraints` 临时停用此错误检查。

### 禁止在可重复注解类中声明名为 Container 的嵌套类 {id=prohibit-declaring-a-nested-class-named-container-in-a-repeatable-annotation-class}

> **问题** [KT-47971](https://youtrack.jetbrains.com/issue/KT-47971)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 将检查在 Kotlin 中声明的可重复注解，确保其中没有使用预定义名称 `Container` 的嵌套类。
>
> **弃用过程**
>
> - 1.5.30 对 Kotlin 可重复注解类中名为 `Container` 的嵌套类发出警告，在渐进模式下报错。
> - 1.6.0 将此警告升级为错误。
>   可使用 `-XXLanguage:-RepeatableAnnotationContainerConstraints` 临时停用此错误检查。

### 禁止用 @JvmField 标记主构造函数中重写接口属性的属性 {id=prohibit-jvmfield-on-a-property-in-the-primary-constructor-that-overrides-an-interface-property}

> **问题** [KT-32753](https://youtrack.jetbrains.com/issue/KT-32753)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 禁止用 `@JvmField` 注解标记在主构造函数中声明且重写接口属性的属性。
>
> **弃用过程**
>
> - 1.5.20 对主构造函数中此类属性上的 `@JvmField` 注解发出警告。
> - 1.6.0 将此警告升级为错误。
>   可使用 `-XXLanguage:-ProhibitJvmFieldOnOverrideFromInterfaceInPrimaryConstructor` 临时停用此错误检查。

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

### 禁止在公开 ABI 的内联函数中使用 super 调用 {id=prohibit-super-calls-from-public-abi-inline-functions}

> **问题** [KT-45379](https://youtrack.jetbrains.com/issue/KT-45379)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 禁止在公有或受保护的内联函数和属性中使用 `super` 限定符调用函数。
>
> **弃用过程**
>
> - 1.5.0 对公有或受保护的内联函数或属性访问器中的 super 调用发出警告。
> - 1.6.0 将此警告升级为错误。
>   可使用 `-XXLanguage:-ProhibitSuperCallsFromPublicInline` 临时停用此错误检查。

### 禁止在公有内联函数中调用受保护的构造函数 {id=prohibit-protected-constructor-calls-from-public-inline-functions}

> **问题** [KT-48860](https://youtrack.jetbrains.com/issue/KT-48860)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 禁止在公有或受保护的内联函数和属性中调用受保护的构造函数。
>
> **弃用过程**
>
> - 1.4.30 对公有或受保护的内联函数或属性访问器中受保护构造函数的调用发出警告。
> - 1.6.0 将此警告升级为错误。
>   可使用 `-XXLanguage:-ProhibitProtectedConstructorCallFromPublicInline` 临时停用此错误检查。

### 禁止文件私有类型暴露私有嵌套类型 {id=prohibit-exposing-private-nested-types-from-private-in-file-types}

> **问题** [KT-20094](https://youtrack.jetbrains.com/issue/KT-20094)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 禁止通过文件私有类型暴露私有嵌套类型和内部类。
>
> **弃用过程**
>
> - 1.5.0 对通过文件私有类型暴露私有类型的情况发出警告。
> - 1.6.0 将此警告升级为错误。
>   可使用 `-XXLanguage:-PrivateInFileEffectiveVisibility` 临时停用此错误检查。

### 部分场景中未检查类型上所用注解的目标 {id=annotation-target-is-not-analyzed-in-several-cases-for-annotations-on-a-type}

> **问题** [KT-28449](https://youtrack.jetbrains.com/issue/KT-28449)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.6 不再允许将不适用于类型的注解用在类型上。
>
> **弃用过程**
>
> - 1.5.20 在渐进模式下报错。
> - 1.6.0 开始报错。
>   可使用 `-XXLanguage:-ProperCheckAnnotationsTargetInTypeUsePositions` 临时停用此错误检查。

### 禁止使用尾随 lambda 表达式调用名为 suspend 的函数 {id=prohibit-calls-to-functions-named-suspend-with-a-trailing-lambda}

> **问题** [KT-22562](https://youtrack.jetbrains.com/issue/KT-22562)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.6 开始，如果名为 `suspend` 的函数只接受一个函数类型的实参，就不能再通过尾随 lambda 表达式传入该实参。
>
> **弃用过程**
>
> - 1.3.0 对此类函数调用发出警告。
> - 1.6.0 将此警告升级为错误。
> - 从 1.7.0 开始，修改语言语法，将 `{` 之前的 `suspend` 解析为关键字。

## 标准库 {id=standard-library}

### 移除 minus、removeAll 和 retainAll 中不可靠的 contains 优化 {id=remove-brittle-contains-optimization-in-minusremoveallretainall}

> **问题** [KT-45438](https://youtrack.jetbrains.com/issue/KT-45438)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** 在使用函数或运算符从集合、可迭代对象、数组或序列中移除多个元素时，Kotlin 1.6 将不再把实参转换为集。
>
> **弃用过程**
>
> - 1.6 之前，某些情况下会将实参转换为集。
> - 1.6.0 中，如果函数实参是集合，不再将其转换为 `Set`。如果不是集合，则可能将其转换为 `List`。
> 在 JVM 上可以通过设置系统属性 `kotlin.collections.convert_arg_to_set_in_removeAll=true` 临时恢复旧行为。
> - 从 1.7 开始，上述系统属性不再生效。

### 更改 Random.nextLong 的数值生成算法 {id=change-value-generation-algorithm-in-randomnextlong}

> **问题** [KT-47304](https://youtrack.jetbrains.com/issue/KT-47304)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin 1.6 更改了 `Random.nextLong` 函数的数值生成算法，以免生成超出指定范围的值。
>
> **弃用过程**
>
> - 1.6.0 直接修正此行为。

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
> - 从 1.7 开始，重新引入相关 API，但返回类型改为非空类型。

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
> - 从 1.7 开始，从公开 API 中隐藏已弃用的函数。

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
> - 从 1.7 开始，从标准库移除已弃用的函数。
> - 从 1.7 开始，将 kotlinx.* 包中的 API 移至独立库。

### Kotlin/JS 中的 Regex.replace 函数不再内联 {id=make-regexreplace-function-not-inline-in-kotlinjs}

> **问题** [KT-27738](https://youtrack.jetbrains.com/issue/KT-27738)
>
> **组件** kotlin-stdlib (JS)
>
> **不兼容变更类型** 源码
>
> **摘要** 在 Kotlin/JS 中，接受函数类型形参 `transform` 的 `Regex.replace` 函数不再内联。
>
> **弃用过程**
>
> - 1.6.0 移除该函数的 `inline` 修饰符。

### 替换字符串包含捕获组引用时，Regex.replace 在 JVM 与 JS 上行为不同 {id=different-behavior-of-the-regexreplace-function-in-jvm-and-js-when-replacement-string-contains-group-reference}

> **问题** [KT-28378](https://youtrack.jetbrains.com/issue/KT-28378)
>
> **组件** kotlin-stdlib (JS)
>
> **不兼容变更类型** 行为
>
> **摘要** 在 Kotlin/JS 中，接受替换模式字符串的 `Regex.replace` 函数将采用与 Kotlin/JVM 相同的替换模式语法。
>
> **弃用过程**
>
> - 1.6.0 更改 Kotlin/JS 标准库中 `Regex.replace` 对替换模式的处理方式。

### 在 JS 的 Regex 中使用 Unicode 大小写折叠 {id=use-the-unicode-case-folding-in-js-regex}

> **问题** [KT-45928](https://youtrack.jetbrains.com/issue/KT-45928)
>
> **组件** kotlin-stdlib (JS)
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin/JS 的 `Regex` 类调用底层 JS 正则表达式引擎时将启用 [`unicode`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/unicode) 标志，按照 Unicode 规则查找和比较字符。
> 这对 JS 环境的版本提出了要求，也会更严格地检查正则表达式模式中多余的转义。
>
> **弃用过程**
>
> - 1.5.0 在 JS 的 `Regex` 类的大多数函数中启用 Unicode 大小写折叠。
> - 1.6.0 在 `Regex.replaceFirst` 函数中启用 Unicode 大小写折叠。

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
> - 1.7.0 将弃用级别提升为错误。
> - 1.8.0 从公开 API 中移除已弃用的函数。

### 在 Kotlin/JS 类的公开 API 中隐藏实现和互操作专用的函数 {id=hide-implementation-and-interop-specific-functions-from-the-public-api-of-classes-in-kotlinjs}

> **问题** [KT-48587](https://youtrack.jetbrains.com/issue/KT-48587)
>
> **组件** kotlin-stdlib (JS)
>
> **不兼容变更类型** 源码、二进制
>
> **摘要** 将 `HashMap.createEntrySet` 和 `AbstractMutableCollection.toJSON` 的可见性改为 internal。
>
> **弃用过程**
>
> - 1.6.0 将这些函数设为 internal，从公开 API 中移除。

## 工具 {id=tools}

### 弃用 KotlinGradleSubplugin 类 {id=deprecate-kotlingradlesubplugin-class}

> **问题** [KT-48830](https://youtrack.jetbrains.com/issue/KT-48830)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 弃用 `KotlinGradleSubplugin` 类，改用 `KotlinCompilerPluginSupportPlugin`。
>
> **弃用过程**
>
> - 1.6.0 将弃用级别提升为错误。
> - 从 1.7.0 开始，移除已弃用的类。

### 移除 kotlin.useFallbackCompilerSearch 构建选项 {id=remove-kotlinusefallbackcompilersearch-build-option}

> **问题** [KT-46719](https://youtrack.jetbrains.com/issue/KT-46719)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除已弃用的 `kotlin.useFallbackCompilerSearch` 构建选项。
>
> **弃用过程**
>
> - 1.5.0 将弃用级别提升为警告。
> - 1.6.0 移除已弃用的选项。

### 移除多个编译器选项 {id=remove-several-compiler-options}

> **问题** [KT-48847](https://youtrack.jetbrains.com/issue/KT-48847)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除已弃用的 `noReflect` 和 `includeRuntime` 编译器选项。
>
> **弃用过程**
>
> - 1.5.0 将弃用级别提升为错误。
> - 1.6.0 移除已弃用的选项。

### 弃用 useIR 编译器选项 {id=deprecate-useir-compiler-option}

> **问题** [KT-48847](https://youtrack.jetbrains.com/issue/KT-48847)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 隐藏已弃用的 `useIR` 编译器选项。
>
> **弃用过程**
>
> - 1.5.0 将弃用级别提升为警告。
> - 1.6.0 隐藏该选项。
> - 从 1.7.0 开始，移除已弃用的选项。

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

### 移除 kotlin.parallel.tasks.in.project Gradle 属性 {id=remove-kotlinparalleltasksinproject-gradle-property}

> **问题** [KT-46406](https://youtrack.jetbrains.com/issue/KT-46406)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除 `kotlin.parallel.tasks.in.project` 属性。
>
> **弃用过程**
>
> - 1.5.20 将弃用级别提升为警告。
> - 1.6.20 移除此属性。

### 弃用 kotlin.experimental.coroutines Gradle DSL 选项和 kotlin.coroutines Gradle 属性 {id=deprecate-kotlinexperimentalcoroutines-gradle-dsl-option-and-kotlincoroutines-gradle-property}

> **问题** [KT-50369](https://youtrack.jetbrains.com/issue/KT-50369)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 弃用 Gradle DSL 选项 `kotlin.experimental.coroutines` 和 `kotlin.coroutines` 属性。
>
> **弃用过程**
>
> - 1.6.20 将弃用级别提升为警告。
> - 从 1.7.0 开始，移除该 DSL 选项和属性。
