[//]: # (title: Kotlin 1.9.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 1.8 迁移到 Kotlin 1.9 时参考。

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
> **Incompatible change type**: source
>
> **Short summary**:
>
> **Deprecation cycle**:
>
> - 1.6.20: report a warning
> - 1.8.0: raise the warning to an error
-->

### 移除对语言版本 1.3 的支持 {id=remove-language-version-13}

> **问题** [KT-61111](https://youtrack.jetbrains.com/issue/KT-61111/Remove-language-version-1.3)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9 引入语言版本 1.9，移除对语言版本 1.3 的支持。
>
> **弃用过程**
>
> - 1.6.0 发出警告。
> - 1.9.0 将此警告升级为错误。

### 禁止在父接口类型为函数字面量类型时调用父构造函数 {id=prohibit-super-constructor-call-when-the-super-interface-type-is-a-function-literal}

> **问题** [KT-46344](https://youtrack.jetbrains.com/issue/KT-46344)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果接口继承自函数字面量类型，Kotlin 1.9 禁止调用其父构造函数，因为这种构造函数并不存在。
>
> **弃用过程**
> * 1.7.0 发出警告，在渐进模式下报错。
> * 1.9.0 将此警告升级为错误。

### 禁止注解参数类型形成循环 {id=prohibit-cycles-in-annotation-parameter-types}

> **问题** [KT-47932](https://youtrack.jetbrains.com/issue/KT-47932)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9 禁止直接或间接将注解自身的类型用作其参数类型，以避免产生循环。
> 不过，仍允许使用该注解类型的 `Array` 或 `vararg` 作为参数。
>
> **弃用过程**
> * 1.7.0 对注解参数类型中的循环发出警告，在渐进模式下报错。
> * 1.9.0 将此警告升级为错误。可使用 `-XXLanguage:-ProhibitCyclesInAnnotations` 临时恢复到 1.9 之前的行为。

### 禁止在无参数的函数类型上使用 @ExtensionFunctionType 注解 {id=prohibit-use-of-extensionfunctiontype-annotation-on-function-types-with-no-parameters}

> **问题** [KT-43527](https://youtrack.jetbrains.com/issue/KT-43527)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9 禁止在无参数的函数类型和非函数类型上使用 `@ExtensionFunctionType` 注解。
>
> **弃用过程**
> * 1.7.0 在非函数类型上使用此注解时发出警告，在**无参数的函数类型**上使用时报错。
> * 1.9.0 将相关警告升级为错误。

### 禁止为 Java 字段赋予类型不匹配的值 {id=prohibit-java-field-type-mismatch-on-assignment}

> **问题** [KT-48994](https://youtrack.jetbrains.com/issue/KT-48994)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 如果赋给 Java 字段的值的类型与该字段投影后的类型不匹配，Kotlin 1.9 会报告编译错误。
>
> **弃用过程**
> * 1.6.0 如果 Java 字段投影后的类型与赋值类型不匹配，则发出警告，在渐进模式下报错。
> * 1.9.0 将此警告升级为错误。可使用 `-XXLanguage:-RefineTypeCheckingOnAssignmentsToJavaFields` 临时恢复到 1.9 之前的行为。

### 平台类型的非空断言异常不再包含源代码片段 {id=no-source-code-excerpts-in-platform-type-nullability-assertion-exceptions}

> **问题** [KT-57570](https://youtrack.jetbrains.com/issue/KT-57570)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 在 Kotlin 1.9 中，表达式空值检查产生的异常消息只显示方法名或字段名，不再包含源代码片段。
> 如果表达式既不是方法也不是字段，消息中就不会提供额外信息。
>
> **弃用过程**
>  * 1.9.0 之前，表达式空值检查产生的异常消息包含源代码片段。
>  * 1.9.0 仅包含方法名或字段名。可使用 `-XXLanguage:-NoSourceCodeInNotNullAssertionExceptions` 临时恢复到 1.9 之前的行为。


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
> - 1.7.0 如果 super 调用实际访问了父类的抽象成员，则发出警告。
> - 1.7.0 启用 `-Xjvm-default=all` 或 `-Xjvm-default=all-compatibility` 兼容模式时，所有受影响的情况都会报错，
>   在渐进模式下也会报错。
> - 1.8.0 如果具体类未重写父类的抽象方法，或通过 super 调用父类中被重写为抽象方法的
>   `Any` 方法，则报错。
> - 1.9.0 在所有受影响的情况下报错，包括通过 super 显式调用父类的抽象方法。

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
> 可使用 `-XXLanguage:-ProhibitConfusingSyntaxInWhenBranches` 临时恢复到 1.8 之前的行为。
> - 从 2.1 开始，将部分已弃用的语法结构用于新的语言特性。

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
> - 从 2.0 开始，修正其他受影响场景中的向下转型行为。

### 禁止在泛型类型别名的嵌套类型实参中违反上界约束 {id=prohibit-upper-bound-violation-in-a-generic-type-alias-usage-a-type-parameter-used-in-a-generic-type-argument-of-a-type-argument-of-the-aliased-type}

> **问题** [KT-54066](https://youtrack.jetbrains.com/issue/KT-54066)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 将禁止在使用类型别名时传入违反原类型相应类型形参上界约束的类型实参。
> 此处针对的是将类型别名的类型形参用作原类型的某个类型实参的泛型实参的情况，
> 例如 `typealias Alias<T> = Base<List<T>>`。
>
> **弃用过程**
>
> - 1.8.0 当泛型类型别名的类型实参违反原类型相应类型形参的
>   上界约束时，发出警告。
> - 2.0.0 将此警告升级为错误。

### 在公开签名中近似表示局部类型时保留可空性 {id=keep-nullability-when-approximating-local-types-in-public-signatures}

> **问题** [KT-53982](https://youtrack.jetbrains.com/issue/KT-53982)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码、二进制
>
> **摘要** 如果使用表达式函数体且未显式指定返回类型的函数返回局部类型或匿名类型，
> Kotlin 编译器会根据该类型的已知父类型推断（或近似确定）返回类型。
> 在此过程中，即使函数实际上可能返回空值，编译器也可能推断出非空类型。
>
> **弃用过程**
>
> - 1.8.0 使用灵活的父类型近似表示灵活类型。
> - 1.8.0 如果声明的类型被推断为非空类型但实际应为可空类型，则发出警告，提示用户显式指定类型。
> - 2.0.0 使用可空的父类型近似表示可空类型。
> 可使用 `-XXLanguage:-KeepNullabilityWhenApproximatingLocalType` 临时恢复到 2.0 之前的行为。

### 不再将弃用状态传递给重写成员 {id=do-not-propagate-deprecation-through-overrides}

> **问题** [KT-47902](https://youtrack.jetbrains.com/issue/KT-47902)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.9 开始，父类成员的弃用状态不再自动传递给
> 子类中重写它的成员。这样可以显式弃用父类成员，
> 同时让子类中重写它的成员保持未弃用状态。
>
> **弃用过程**
>
> - 1.6.20 发出警告，说明行为即将改变，并提示用户抑制此警告，
>   或在重写已弃用成员时显式添加 `@Deprecated` 注解。
> - 1.9.0 停止向重写成员传递弃用状态。此变更在渐进模式下也会立即生效。

### 禁止在注解类的参数声明之外使用集合字面量 {id=prohibit-using-collection-literals-in-annotation-classes-anywhere-except-their-parameters-declaration}

> **问题** [KT-39041](https://youtrack.jetbrains.com/issue/KT-39041)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 对集合字面量的使用有所限制。可以用它向注解类的参数传入数组，
> 或为这些参数指定默认值。
> 此前，Kotlin 还允许在注解类内部的其他任意位置使用集合字面量，
> 例如嵌套对象中。从 Kotlin 1.9 开始，注解类内部只有在指定
> 参数默认值时才能使用集合字面量。
>
> **弃用过程**
>
> - 1.7.0 在注解类的嵌套对象中使用数组字面量时发出警告，在渐进模式下报错。
> - 1.9.0 将此警告升级为错误。

### 禁止在默认值表达式中向前引用参数 {id=prohibit-forward-referencing-of-parameters-in-default-value-expressions}

> **问题** [KT-25694](https://youtrack.jetbrains.com/issue/KT-25694)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9 将禁止在某个参数的默认值表达式中引用
> 声明在它之后的带默认值的参数。这样可以确保默认值表达式访问参数时，
> 该参数已有值，要么由调用方传入，要么由它自己的默认值表达式初始化。
>
> **弃用过程**
>
> - 1.7.0 如果在排在前面的参数的默认值表达式中引用后面带默认值的参数，则发出警告，在渐进模式下报错。
> - 1.9.0 将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitIllegalValueParameterUsageInDefaultArguments` 临时恢复到 1.9 之前的行为。

### 禁止对内联函数类型形参调用扩展函数 {id=prohibit-extension-calls-on-inline-functional-parameters}

> **问题** [KT-52502](https://youtrack.jetbrains.com/issue/KT-52502)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 之前允许将内联的函数类型形参作为接收者传给另一个内联函数，
> 但编译这种代码时，编译器总会抛出异常。
> Kotlin 1.9 将禁止这种用法，编译器会报告错误，不再崩溃。
>
> **弃用过程**
>
> - 1.7.20 对内联的函数类型形参调用内联扩展函数时发出警告，在渐进模式下报错。
> - 1.9.0 将此警告升级为错误。

### 禁止向名为 suspend 的中缀函数传入匿名函数实参 {id=prohibit-calls-to-infix-functions-named-suspend-with-an-anonymous-function-argument}

> **问题** [KT-49264](https://youtrack.jetbrains.com/issue/KT-49264)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果名为 `suspend` 的中缀函数只接受一个函数类型的实参，
> Kotlin 1.9 将不再允许通过匿名函数字面量传入该实参。
>
> **弃用过程**
>
> - 1.7.20 使用匿名函数字面量进行 suspend 中缀调用时发出警告。
> - 1.9.0 将此警告升级为错误。
> 可使用 `-XXLanguage:-ModifierNonBuiltinSuspendFunError` 临时恢复到 1.9 之前的行为。
> - 待办项：更改解析器对 `suspend fun` 词法单元序列的解释方式。

### 禁止内部类违反型变规则使用捕获的类型形参 {id=prohibit-using-captured-type-parameters-in-inner-classes-against-their-variance}

> **问题** [KT-50947](https://youtrack.jetbrains.com/issue/KT-50947)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果外部类的类型形参声明了 `in` 或 `out` 型变，Kotlin 1.9 将禁止在其内部类中
> 把该参数用在违反型变规则的位置。
>
> **弃用过程**
>
> - 1.7.0 如果外部类类型形参的使用位置违反了其型变规则，则发出警告，在渐进模式下报错。
> - 1.9.0 将此警告升级为错误。
> 可使用 `-XXLanguage:-ReportTypeVarianceConflictOnQualifierArguments` 临时恢复到 1.9 之前的行为。

### 禁止在复合赋值操作中递归调用未显式声明返回类型的函数 {id=prohibit-recursive-call-of-a-function-without-explicit-return-type-in-compound-assignment-operators}

> **问题** [KT-48546](https://youtrack.jetbrains.com/issue/KT-48546)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于未显式指定返回类型的函数，Kotlin 1.9 将禁止在该函数体内的复合赋值运算符实参中递归调用该函数，
> 这与函数体中其他表达式的现行规则一致。
>
> **弃用过程**
>
> - 1.7.0 如果未显式指定返回类型的函数在其函数体内的复合赋值运算符实参中
>   递归调用自身，则发出警告，在渐进模式下报错。
> - 1.9.0 将此警告升级为错误。

### 禁止向 @NotNull T 传入上界可空的 Kotlin 泛型参数 {id=prohibit-unsound-calls-with-expected-notnull-t-and-given-kotlin-generic-parameter-with-nullable-bound}

> **问题** [KT-36770](https://youtrack.jetbrains.com/issue/KT-36770)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9 将禁止把可能为空的泛型值传给
> Java 方法中标有 `@NotNull` 的参数。
>
> **弃用过程**
>
> - 1.5.20 在要求非空类型的位置传入无约束的泛型类型形参时发出警告。
> - 1.9.0 将上述警告改为类型不匹配错误。
> 可使用 `-XXLanguage:-ProhibitUsingNullableTypeParameterAgainstNotNullAnnotated` 临时恢复到 1.8 之前的行为。

### 禁止在枚举项初始化表达式中访问该枚举类的伴生对象成员 {id=prohibit-access-to-members-of-a-companion-of-an-enum-class-from-entry-initializers-of-this-enum}

> **问题** [KT-49110](https://youtrack.jetbrains.com/issue/KT-49110)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9 禁止在枚举项的初始化表达式中以任何方式访问该枚举类的伴生对象。
>
> **弃用过程**
>
> - 1.6.20 对此类伴生对象成员访问发出警告，在渐进模式下报错。
> - 1.9.0 将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitAccessToEnumCompanionMembersInEnumConstructorCall` 临时恢复到 1.8 之前的行为。

### 弃用并移除 Enum.declaringClass 合成属性 {id=deprecate-and-remove-enumdeclaringclass-synthetic-property}

> **问题** [KT-49653](https://youtrack.jetbrains.com/issue/KT-49653)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 过去，Kotlin 允许在 `Enum` 值上使用合成属性 `declaringClass`。
> 该属性由底层 Java 类 `java.lang.Enum` 的 `getDeclaringClass()` 方法生成，尽管该方法对
> Kotlin 的 `Enum` 类型并不可用。Kotlin 1.9 将禁止使用此属性，建议迁移到
> `declaringJavaClass` instead.
>
> **弃用过程**
>
> - 1.7.0 对使用 `declaringClass` 属性的情况发出警告，在渐进模式下报错，
>   并建议迁移到 `declaringJavaClass` 扩展属性。
> - 1.9.0 将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitEnumDeclaringClass` 临时恢复到 1.9 之前的行为。
> - 2.0.0 移除 `declaringClass` 合成属性。

### 弃用编译器选项 -Xjvm-default 的 enable 和 compatibility 模式 {id=deprecate-enable-and-compatibility-modes-of-the-compiler-option-xjvm-default}

> **问题** [KT-46329](https://youtrack.jetbrains.com/issue/KT-46329), [KT-54746](https://youtrack.jetbrains.com/issue/KT-54746)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.9 禁止使用 `-Xjvm-default` 编译器选项的 `enable` 和 `compatibility` 模式。
>
> **弃用过程**
>
> - 1.6.20 对使用 `-Xjvm-default` 的 `enable` 和 `compatibility` 模式发出警告。
> - 1.9.0 将此警告升级为错误。

### 禁止在构建器推断上下文中隐式将类型变量推断为上界 {id=prohibit-implicit-inferring-a-type-variable-into-an-upper-bound-in-the-builder-inference-context}

> **问题** [KT-47986](https://youtrack.jetbrains.com/issue/KT-47986)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果构建器推断的 lambda 表达式作用域内没有任何来自使用处的类型信息，
> Kotlin 2.0 将禁止把类型变量推断为相应类型形参的上界，与其他上下文的行为保持一致。
>
> **弃用过程**
>
> - 1.7.20 在缺少使用处类型信息时将类型形参推断为其声明的上界，会发出警告，在渐进模式下报错。
> - 2.0.0 将此警告升级为错误。

## 标准库 {id=standard-library}

### 警告区间和数列实现 Collection 后可能发生的重载解析变化 {id=warn-about-potential-overload-resolution-change-when-rangeprogression-starts-implementing-collection}

> **问题** [KT-49276](https://youtrack.jetbrains.com/issue/KT-49276)
>
> **组件** 核心语言 / kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** 计划在 Kotlin 1.9 中让标准数列及其派生的具体区间类型
> 实现 `Collection` 接口。如果某个方法有两个重载，分别接受单个元素和一个集合，
> 这项改动可能导致编译器在重载解析时选择不同的重载。
> 为让用户注意到这种情况，Kotlin 会在调用这类重载方法并传入区间或数列
> 实参时发出警告或报告错误。
>
> **弃用过程**
>
> - 1.6.20 当重载方法的实参是标准数列或其派生区间时，
>   如果该数列或区间实现 `Collection` 接口后会导致调用解析为另一个重载，则发出警告。
> - 1.8.0 将此警告升级为错误。
> - 2.1.0 不再报告该错误。数列实现 `Collection` 接口，
>   受影响的调用会产生不同的重载解析结果。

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
> - 1.8.20 从 JS-IR 目标平台的标准库中移除已弃用的函数。
> - 从 2.0 开始，将 kotlinx.* 包中的 API 移至独立库。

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
> - 1.9.0 将弃用级别提升为错误。
> - 从 2.0 开始，从公开 API 中移除已弃用的函数。

## 工具 {id=tools}

### 从 Gradle 配置中移除 enableEndorsedLibs 标志 {id=remove-enableendorsedlibs-flag-from-gradle-setup}

> **问题** [KT-54098](https://youtrack.jetbrains.com/issue/KT-54098)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Gradle 配置不再支持 `enableEndorsedLibs` 标志。
>
> **弃用过程**
>
> - 1.9.0 之前，Gradle 配置支持 `enableEndorsedLibs` 标志。
> - 1.9.0 中，Gradle 配置**不再**支持 `enableEndorsedLibs` 标志。

### 移除 Gradle 约定 {id=remove-gradle-conventions}

> **问题** [KT-52976](https://youtrack.jetbrains.com/issue/KT-52976)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Gradle 约定（conventions）已在 Gradle 7.1 中弃用，并在 Gradle 8 中移除。
>
> **弃用过程**
>
> - 1.7.20 弃用 Gradle 约定。
> - 1.9.0 移除 Gradle 约定。

### 移除 KotlinCompile 任务的 classpath 属性 {id=remove-classpath-property-of-kotlincompile-task}

> **问题** [KT-53748](https://youtrack.jetbrains.com/issue/KT-53748)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 移除 `KotlinCompile` 任务的 `classpath` 属性。
>
> **弃用过程**
>
> - 1.7.0 弃用 `classpath` 属性。
> - 1.8.0 将弃用级别提升为错误。
> - 1.9.0 从公开 API 中移除已弃用的函数。

### 弃用 kotlin.internal.single.build.metrics.file 属性 {id=deprecate-kotlininternalsinglebuildmetricsfile-property}

> **问题** [KT-53357](https://youtrack.jetbrains.com/issue/KT-53357)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 弃用 `kotlin.internal.single.build.metrics.file` 属性。该属性用于指定存储
> 构建报告的单个文件。
> 请改用 `kotlin.build.report.single_file` 属性，并设置 `kotlin.build.report.output=single_file`。
>
> **弃用过程**
>
> * 1.8.0 将弃用级别提升为警告。
> * 从 1.9 开始，删除此属性。
