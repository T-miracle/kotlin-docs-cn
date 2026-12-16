[//]: # (title: Kotlin 1.5.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 1.4 迁移到 Kotlin 1.5 时参考。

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

## 语言和标准库 {id=language-and-stdlib}

### 禁止在签名多态调用中使用展开运算符 {id=forbid-spread-operator-in-signature-polymorphic-calls}

> **问题** [KT-35226](https://youtrack.jetbrains.com/issue/KT-35226)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.5 禁止在签名多态调用中使用展开运算符（`*`）。
>
> **弃用过程**
>
> - 1.5 之前的版本 对此类调用处的运算符发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitSpreadOnSignaturePolymorphicCall` 临时恢复到 1.5 之前的行为。

### 禁止非抽象类包含自身不可见的抽象成员 {id=forbid-non-abstract-classes-containing-abstract-members-invisible-from-that-classes-internalpackage-private}

> **问题** [KT-27825](https://youtrack.jetbrains.com/issue/KT-27825)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.5 禁止非抽象类包含对该类不可见的抽象成员，例如其他模块的 internal 成员或其他包的包私有成员。
>
> **弃用过程**
>
> - 1.5 之前的版本 对此类类发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitInvisibleAbstractMethodsInSuperclasses` 临时恢复到 1.5 之前的行为。

### JVM 上禁止将基于非具化类型形参的数组用作具化类型实参 {id=forbid-using-array-based-on-non-reified-type-parameters-as-reified-type-arguments-on-jvm}

> **问题** [KT-31227](https://youtrack.jetbrains.com/issue/KT-31227)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在 JVM 上，Kotlin 1.5 禁止将元素类型为非具化类型形参的数组传给具化类型形参。
>
> **弃用过程**
>
> - 1.5 之前的版本 对此类调用发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitNonReifiedArraysAsReifiedTypeArguments` 临时恢复到 1.5 之前的行为。

### 禁止枚举类的次构造函数不委托给主构造函数 {id=forbid-secondary-enum-class-constructors-which-do-not-delegate-to-the-primary-constructor}

> **问题** [KT-35870](https://youtrack.jetbrains.com/issue/KT-35870)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.5 开始，枚举类的次构造函数必须委托给主构造函数。
>
> **弃用过程**
>
> - 1.5 之前的版本 对此类构造函数发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-RequiredPrimaryConstructorDelegationCallInEnums` 临时恢复到 1.5 之前的行为。

### 禁止私有内联函数暴露匿名类型 {id=forbid-exposing-anonymous-types-from-private-inline-functions}

> **问题** [KT-33917](https://youtrack.jetbrains.com/issue/KT-33917)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.5 禁止通过私有内联函数暴露匿名类型。
>
> **弃用过程**
>
> - 1.5 之前的版本 对此类函数发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-ApproximateAnonymousReturnTypesInPrivateInlineFunctions` 临时恢复到 1.5 之前的行为。

### 禁止在经过 SAM 转换的实参之后传入未展开的数组 {id=forbid-passing-non-spread-arrays-after-arguments-with-sam-conversion}

> **问题** [KT-35224](https://youtrack.jetbrains.com/issue/KT-35224)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.5 禁止在经过 SAM 转换的实参之后传入未使用展开运算符的数组。
>
> **弃用过程**
>
> - 1.3.70 对此类调用发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitVarargAsArrayAfterSamArgument` 临时恢复到 1.5 之前的行为。

### 为以下划线命名的 catch 块参数赋予特殊语义 {id=support-special-semantics-for-underscore-named-catch-block-parameters}

> **问题** [KT-31567](https://youtrack.jetbrains.com/issue/KT-31567)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果使用下划线（`_`）省略 catch 块中的异常参数名，Kotlin 1.5 禁止引用该下划线。
>
> **弃用过程**
>
> - 1.4.20 对此类引用发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-ForbidReferencingToUnderscoreNamedParameterOfCatchBlock` 临时恢复到 1.5 之前的行为。

### 将 SAM 转换的实现从匿名类改为 invokedynamic {id=change-implementation-strategy-of-sam-conversion-from-anonymous-class-based-to-invokedynamic}

> **问题** [KT-44912](https://youtrack.jetbrains.com/issue/KT-44912)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.5 开始，SAM（单一抽象方法）转换改用 JVM 的 `invokedynamic` 指令实现，无需生成匿名类。
>
> **弃用过程**
>
> - 1.5 更改 SAM 转换的实现方式。
> 可使用 `-Xsam-conversions=class` 恢复原有实现。

### 基于 IR 的 JVM 后端的性能问题 {id=performance-issues-with-the-jvm-ir-based-backend}

> **问题** [KT-48233](https://youtrack.jetbrains.com/issue/KT-48233)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin 1.5 的 Kotlin/JVM 编译器默认使用[基于 IR 的后端](https://blog.jetbrains.com/kotlin/2021/02/the-jvm-backend-is-in-beta-let-s-make-it-stable-together/)。
> 较早的语言版本仍然默认使用旧后端。
>
> 在 Kotlin 1.5 中使用新编译器时，部分场景下的性能可能下降。我们正在
> 修复这些问题。
>
> **弃用过程**
>
> - 1.5 之前的版本默认使用旧 JVM 后端。
> - 从 1.5 开始，默认使用基于 IR 的后端。如果需要在 Kotlin 1.5 中使用旧后端，
> 请在项目配置文件中添加以下内容，临时恢复到 1.5 之前的行为。
>
> Gradle 配置如下。
>
> <tabs>
>
> ```kotlin
> tasks.withType<org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile> {
>   kotlinOptions.useOldBackend = true
> }
> ```
>
> ```groovy
> tasks.withType(org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile) {
>   kotlinOptions.useOldBackend = true
> }
> ```
>
> </tabs>
>
> Maven 配置如下。
>
> ```xml
> <configuration>
>     <args>
>         <arg>-Xuse-old-backend</arg>
>     </args>
> </configuration>
> ```
>
> 未来版本将移除对此选项的支持。

### 基于 IR 的 JVM 后端采用新的字段排序方式 {id=new-field-sorting-in-the-jvm-ir-based-backend}

> **问题** [KT-46378](https://youtrack.jetbrains.com/issue/KT-46378)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 1.5 开始，Kotlin 使用[基于 IR 的后端](https://blog.jetbrains.com/kotlin/2021/02/the-jvm-backend-is-in-beta-let-s-make-it-stable-together/)。
> 它生成 JVM 字节码时，先生成构造函数中声明的字段，再生成类体中声明的字段，
> 与旧后端的顺序相反。使用依赖字段顺序的序列化框架（例如 Java 序列化）时，
> 新的排序方式可能会改变程序行为。
>
> **弃用过程**
>
> - 1.5 之前的版本默认使用旧 JVM 后端，类体中声明的字段排在
> 构造函数中声明的字段之前。
> - 从 1.5 开始，默认使用基于 IR 的新后端，构造函数中声明的字段排在
> 类体中声明的字段之前。作为变通方法，在 Kotlin 1.5 中可以临时切换到旧后端。
> 为此，请在项目配置文件中添加以下内容。
>
> Gradle 配置如下。
>
> <tabs>
>
> ```kotlin
> tasks.withType<org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile> {
>   kotlinOptions.useOldBackend = true
> }
> ```
>
> ```groovy
> tasks.withType(org.jetbrains.kotlin.gradle.dsl.KotlinJvmCompile) {
>   kotlinOptions.useOldBackend = true
> }
> ```
>
> </tabs>
>
> Maven 配置如下。
>
> ```xml
> <configuration>
>     <args>
>         <arg>-Xuse-old-backend</arg>
>     </args>
> </configuration>
> ```
>
> 未来版本将移除对此选项的支持。

### 为委托表达式中含泛型调用的委托属性生成非空断言 {id=generate-nullability-assertion-for-delegated-properties-with-a-generic-call-in-the-delegate-expression}

> **问题** [KT-44304](https://youtrack.jetbrains.com/issue/KT-44304)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.5 开始，对于委托表达式中包含泛型调用的委托属性，编译器会生成非空断言。
>
> **弃用过程**
>
> - 1.5 为委托属性生成非空断言，详见相关问题。
> 可使用 `-Xuse-old-backend` 或 `-language-version 1.4` 临时恢复到 1.5 之前的行为。

### 将类型形参标有 @OnlyInputTypes 的调用警告升级为错误 {id=turn-warnings-into-errors-for-calls-with-type-parameters-annotated-by-onlyinputtypes}

> **问题** [KT-45861](https://youtrack.jetbrains.com/issue/KT-45861)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 为提高类型安全性，Kotlin 1.5 禁止向 `contains`、`indexOf`、`assertEquals` 等函数传入类型明显不合理的实参。
>
> **弃用过程**
>
> - 1.4.0 对此类调用发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-StrictOnlyInputTypesChecks` 临时恢复到 1.5 之前的行为。

### 修正具名可变参数调用中的实参求值顺序 {id=use-the-correct-order-of-arguments-execution-in-calls-with-named-vararg}

> **问题** [KT-17691](https://youtrack.jetbrains.com/issue/KT-17691)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin 1.5 更改了以具名方式传递可变参数时各实参的求值顺序。
>
> **弃用过程**
>
> - 1.5 之前的版本 对此类调用发出警告。
> - 从 1.5 开始，将此警告升级为错误。
> 可使用 `-XXLanguage:-UseCorrectExecutionOrderForVarargArguments` 临时恢复到 1.5 之前的行为。

### 运算符函数调用采用参数默认值 {id=use-default-value-of-the-parameter-in-operator-functional-calls}

> **问题** [KT-42064](https://youtrack.jetbrains.com/issue/KT-42064)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin 1.5 在运算符调用中使用参数的默认值。
>
> **弃用过程**
>
> - 1.5 之前的版本沿用旧行为，详见相关问题。
> - 从 1.5 开始，行为发生变化。
> 可使用 `-XXLanguage:-JvmIrEnabledByDefault` 临时恢复到 1.5 之前的行为。

### 在 for 循环中反转空数列仍得到空数列 {id=produce-empty-reversed-progressions-in-for-loops-if-regular-progression-is-also-empty}

> **问题** [KT-42533](https://youtrack.jetbrains.com/issue/KT-42533)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.5 开始，如果 for 循环中的原数列为空，反转后得到的数列也为空。
>
> **弃用过程**
>
> - 1.5 之前的版本沿用旧行为，详见相关问题。
> - 从 1.5 开始，行为发生变化。
> 可使用 `-XXLanguage:-JvmIrEnabledByDefault` 临时恢复到 1.5 之前的行为。

### 理清 Char 到字符编码和数字的转换 {id=straighten-char-to-code-and-char-to-digit-conversions-out}

> **问题** [KT-23451](https://youtrack.jetbrains.com/issue/KT-23451)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.5 开始，弃用将 Char 转换为数值类型的操作。
>
> **弃用过程**
>
> - 1.5 弃用 `Char.toInt()/toShort()/toLong()/toByte()/toDouble()/toFloat()` 及 `Long.toChar()` 等反向转换函数，并提供替代方案。

### 修正 kotlin.text 函数中忽略大小写比较字符时的不一致行为 {id=inconsistent-case-insensitive-comparison-of-characters-in-kotlintext-functions}

> **问题** [KT-45496](https://youtrack.jetbrains.com/issue/KT-45496)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.5 开始，`Char.equals` 在忽略大小写时先比较两个字符的大写形式，如果不相等，再将这两个大写形式转为小写进行比较，不再直接将原字符转为小写。
>
> **弃用过程**
>
> - 1.5 之前的版本沿用旧行为，详见相关问题。
> - 1.5 更改了 `Char.equals` 函数的行为。

### 移除依赖默认区域设置的大小写转换 API {id=remove-default-locale-sensitive-case-conversion-api}

> **问题** [KT-43023](https://youtrack.jetbrains.com/issue/KT-43023)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.5 开始，弃用 `String.toUpperCase()` 等依赖默认区域设置的大小写转换函数。
>
> **弃用过程**
>
> - 1.5 弃用使用默认区域设置的大小写转换函数，并提供替代方案，详见相关问题。

### 逐步将集合的 min 和 max 函数的返回类型改为非空类型 {id=gradually-change-the-return-type-of-collection-min-and-max-functions-to-non-nullable}

> **问题** [KT-38854](https://youtrack.jetbrains.com/issue/KT-38854)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 源码
>
> **摘要** 集合的 `min` 和 `max` 函数的返回类型将在 1.6 中改为非空类型。
>
> **弃用过程**
>
> - 1.4 引入同义的 `...OrNull` 函数，并弃用受影响的 API，详见相关问题。
> - 1.5.0 将受影响 API 的弃用级别提升为错误。
> - 从 1.6 开始，重新引入相关 API，但返回类型改为非空类型。

### 提高浮点数转换为 Short 和 Byte 操作的弃用级别 {id=raise-the-deprecation-level-of-conversions-of-floating-point-types-to-short-and-byte}

> **问题** [KT-30360](https://youtrack.jetbrains.com/issue/KT-30360)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 源码
>
> **摘要** 在 Kotlin 1.4 中，将浮点类型转换为 `Short` 和 `Byte` 的操作已被弃用，弃用级别为 `WARNING`。
> 从 Kotlin 1.5.0 开始，这些操作会导致编译错误。
>
> **弃用过程**
>
> - 1.4 弃用 `Double.toShort()/toByte()` 和 `Float.toShort()/toByte()`，并提供替代方案。
> - 1.5.0 将弃用级别提升为错误。

## 工具 {id=tools}

### 不要在同一项目中混用 kotlin-test 的多个 JVM 变体 {id=do-not-mix-several-jvm-variants-of-kotlin-test-in-a-single-project}

> **问题** [KT-40225](https://youtrack.jetbrains.com/issue/KT-40225)
>
> **组件** Gradle
>
> **不兼容变更类型** 行为
>
> **摘要** 过去，传递依赖可能会引入额外的 `kotlin-test` 变体，使项目中同时存在多个
> 针对不同测试框架且相互排斥的变体。从 1.5.0 开始，Gradle 不再允许在同一个项目中使用这些互斥的 `kotlin-test`
> 变体。
>
> **弃用过程**
>
> - 1.5 之前的版本允许为不同测试框架使用多个互斥的 `kotlin-test` 变体。
> - 从 1.5 开始，行为发生变化。
> Gradle 会抛出类似 “Cannot select module with conflict on capability...” 的异常。可以尝试以下解决方案。
>    * 使用传递依赖所引入的 `kotlin-test` 变体和相应的测试框架。
>    * 选择该依赖项的其他变体，避免通过传递依赖引入 `kotlin-test` 变体，以便使用你希望使用的测试框架。
>    * 选择该依赖项的其他变体，使其通过传递依赖引入的 `kotlin-test` 变体使用你所需的测试框架。
>    * 排除通过传递依赖引入的测试框架。以下示例排除了 JUnit 4。
>      ```groovy
>      configurations { 
>          testImplementation.get().exclude("org.jetbrains.kotlin", "kotlin-test-junit")
>      }
>      ```
>      排除该测试框架后，请测试应用。如果应用不再正常工作，请撤销排除操作，
> 改用与库相同的测试框架，并排除你原来使用的测试框架。
