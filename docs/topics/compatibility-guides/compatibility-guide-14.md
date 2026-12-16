[//]: # (title: Kotlin 1.4.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 1.3 迁移到 Kotlin 1.4 时参考。

## 基本术语 {id=basic-terms}

本文从以下几个方面讨论兼容性。

- _源码兼容性_。如果某项变更使原本能顺利编译（没有错误或警告）的代码无法再通过编译，就破坏了源码兼容性。
- _二进制兼容性_。如果两个二进制构件可以相互替换而不会导致加载或链接错误，就称它们具有二进制兼容性。
- _行为兼容性_。如果同一程序在某项变更前后表现出不同的行为，该变更就破坏了行为兼容性。

以上定义仅适用于纯 Kotlin 代码。从其他语言（例如 Java）调用 Kotlin 代码时的兼容性问题
不在本文讨论范围内。

## 语言和标准库 {id=language-and-stdlib}

### 中缀运算符 in 与 ConcurrentHashMap 配合使用时的意外行为 {id=unexpected-behavior-with-in-infix-operator-and-concurrenthashmap}

> **问题** [KT-18053](https://youtrack.jetbrains.com/issue/KT-18053)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.4 将禁止把用 Java 编写的 `java.util.Map` 实现类中的 `contains` 方法自动视为运算符。
>
> **弃用过程**
>
> - 1.4 之前在有问题的运算符调用处发出警告。
> - 从 1.4 开始将警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitConcurrentHashMapContains` 临时恢复到 1.4 之前的行为。

### 禁止在公开内联成员中访问受保护成员 {id=prohibit-access-to-protected-members-inside-public-inline-members}

> **问题** [KT-21178](https://youtrack.jetbrains.com/issue/KT-21178)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.4 将禁止在公开内联成员中访问受保护成员。
>
> **弃用过程**
>
> - 1.4 之前在有问题的调用处发出警告。
> - 1.4 将此警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitProtectedCallFromInline` 临时恢复到 1.4 之前的行为。

### 使用隐式接收者调用函数时的契约 {id=contracts-on-calls-with-implicit-receivers}

> **问题** [KT-28672](https://youtrack.jetbrains.com/issue/KT-28672)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 从 1.4 开始，使用隐式接收者调用函数时也可以应用基于契约的智能转换。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-ContractsOnCallsWithImplicitReceiver` 临时恢复到 1.4 之前的行为。

### 浮点数比较的行为不一致 {id=inconsistent-behavior-of-floating-point-number-comparisons}

> **问题** [KT-22723](https://youtrack.jetbrains.com/issue/KT-22723)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，Kotlin 编译器将按照 IEEE 754 标准比较浮点数。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-ProperIeee754Comparisons` 临时恢复到 1.4 之前的行为。

### 泛型 lambda 表达式中的最后一个表达式未应用智能转换 {id=no-smart-cast-on-the-last-expression-in-a-generic-lambda}

> **问题** [KT-15020](https://youtrack.jetbrains.com/issue/KT-15020)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 从 1.4 开始，lambda 表达式中的最后一个表达式将正确应用智能转换。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 将结果强制转换为 Unit 时不再依赖 lambda 实参的顺序 {id=do-not-depend-on-the-order-of-lambda-arguments-to-coerce-result-to-unit}

> **问题** [KT-36045](https://youtrack.jetbrains.com/issue/KT-36045)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，各 lambda 实参将独立解析，结果不会隐式强制转换为 `Unit`。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 原生类型与整数字面量类型的公共超类型计算错误，导致代码不安全 {id=wrong-common-supertype-between-raw-and-integer-literal-type-leads-to-unsound-code}

> **问题** [KT-35681](https://youtrack.jetbrains.com/issue/KT-35681)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，原生类型 `Comparable` 与整数字面量类型的公共超类型将更加具体。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 用不同类型实例化相等的类型变量引发类型安全问题 {id=type-safety-problem-because-several-equal-type-variables-are-instantiated-with-a-different-types}

> **问题** [KT-35679](https://youtrack.jetbrains.com/issue/KT-35679)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，Kotlin 编译器将禁止用不同类型实例化相等的类型变量。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 交集类型的子类型关系判断错误引发类型安全问题 {id=type-safety-problem-because-of-incorrect-subtyping-for-intersection-types}

> **问题** [KT-22474](https://youtrack.jetbrains.com/issue/KT-22474)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.4 将改进交集类型的子类型关系判断，使其更加准确。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### lambda 表达式中的空 when 表达式未引发类型不匹配错误 {id=no-type-mismatch-with-an-empty-when-expression-inside-lambda}

> **问题** [KT-17995](https://youtrack.jetbrains.com/issue/KT-17995)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，如果 lambda 表达式中的最后一个表达式是空的 `when` 表达式，则会报告类型不匹配。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 提前返回且可能返回整数字面量的 lambda 表达式的返回类型被推断为 Any {id=return-type-any-inferred-for-lambda-with-early-return-with-integer-literal-in-one-of-possible-return-values}

> **问题** [KT-20226](https://youtrack.jetbrains.com/issue/KT-20226)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，对于包含提前返回的 lambda 表达式，推断出的整数返回类型将更加具体。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 正确捕获递归类型中的星投影 {id=proper-capturing-of-star-projections-with-recursive-types}

> **问题** [KT-33012](https://youtrack.jetbrains.com/issue/KT-33012)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，递归类型的捕获更加准确，因此会有更多候选项适用。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 尚未确定的类型与灵活类型的公共超类型计算错误 {id=common-supertype-calculation-with-non-proper-type-and-flexible-one-leads-to-incorrect-results}

> **问题** [KT-37054](https://youtrack.jetbrains.com/issue/KT-37054)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，灵活类型之间的公共超类型将更加具体，从而避免运行时错误。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 未对可空类型实参执行捕获转换导致类型安全问题 {id=type-safety-problem-because-of-lack-of-captured-conversion-against-nullable-type-argument}

> **问题** [KT-35487](https://youtrack.jetbrains.com/issue/KT-35487)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，对捕获类型和可空类型之间子类型关系的判断更加准确，从而避免运行时错误。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 对协变类型进行未经检查的类型转换后保留交集类型 {id=preserve-intersection-type-for-covariant-types-after-unchecked-cast}
> **问题** [KT-37280](https://youtrack.jetbrains.com/issue/KT-37280)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，对协变类型执行未经检查的类型转换后，智能转换将使用交集类型，
> 不再直接使用未经检查的转换的目标类型。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 使用 this 表达式导致构建器推断中的类型变量泄漏 {id=type-variable-leaks-from-builder-inference-because-of-using-this-expression}
> **问题** [KT-32126](https://youtrack.jetbrains.com/issue/KT-32126)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，如果没有其他适当的约束，将禁止在 `sequence {}` 等构建器函数中使用 `this`。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 带有可空类型实参的逆变类型的重载解析错误 {id=wrong-overload-resolution-for-contravariant-types-with-nullable-type-arguments}
> **问题** [KT-31670](https://youtrack.jetbrains.com/issue/KT-31670)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，如果接受逆变类型实参的函数有两个重载，二者
> 仅在类型的可空性上有所区别（如 `In<T>` 和 `In<T?>`），则将带有可空类型实参的类型视为更具体的类型。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 存在非嵌套递归约束时的构建器推断 {id=builder-inference-with-non-nested-recursive-constraints}
> **问题** [KT-34975](https://youtrack.jetbrains.com/issue/KT-34975)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，如果 `sequence {}` 等构建器函数的类型依赖于传入的 lambda 表达式内部的
> 递归约束，则会出现编译错误。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 过早确定类型变量导致约束系统出现矛盾 {id=eager-type-variable-fixation-leads-to-a-contradictory-constraint-system}
> **问题** [KT-25175](https://youtrack.jetbrains.com/issue/KT-25175)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，类型推断在某些情况下会推迟确定类型变量，
> 以便找到不矛盾的约束系统。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NewInference` 临时恢复到 1.4 之前的行为。
> 请注意，此标志还会禁用多项新语言特性。

### 禁止对 open 函数使用 tailrec 修饰符 {id=prohibit-tailrec-modifier-on-open-functions}

> **问题** [KT-18541](https://youtrack.jetbrains.com/issue/KT-18541)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，函数不能同时使用 `open` 和 `tailrec` 修饰符。
>
> **弃用过程**
>
> - 1.4 之前，对同时带有 `open` 和 `tailrec` 修饰符的函数发出警告（在渐进模式下报错）。
> - 从 1.4 开始将警告升级为错误。

### 伴生对象的 INSTANCE 字段的可见性高于伴生对象类本身 {id=the-instance-field-of-a-companion-object-more-visible-than-the-companion-object-class-itself}

> **问题** [KT-11567](https://youtrack.jetbrains.com/issue/KT-11567)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，如果伴生对象是私有的，其 `INSTANCE` 字段也将是私有的。
>
> **弃用过程**
>
> - 1.4 之前，编译器为对象生成带有弃用标记的 `INSTANCE` 字段。
> - 从 1.4 开始，伴生对象的 `INSTANCE` 字段具有正确的可见性。

### 在 return 前插入的外层 finally 块未排除在不带 finally 的内层 try 块的异常捕获范围之外 {id=outer-finally-block-inserted-before-return-is-not-excluded-from-the-catch-interval-of-the-inner-try-block-without-finally}

> **问题** [KT-31923](https://youtrack.jetbrains.com/issue/KT-31923)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，将正确计算嵌套 `try/catch` 块的异常捕获范围。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-ProperFinally` 临时恢复到 1.4 之前的行为。

### 协变重写和泛型特化重写使用装箱后的内联类作为返回类型 {id=use-the-boxed-version-of-an-inline-class-in-return-type-position-for-covariant-and-generic-specialized-overrides}

> **问题** [KT-30419](https://youtrack.jetbrains.com/issue/KT-30419)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，采用协变重写或泛型特化重写的函数将返回装箱后的内联类值。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。

### 使用 Kotlin 接口委托时不在 JVM 字节码中声明受检异常 {id=do-not-declare-checked-exceptions-in-jvm-bytecode-when-using-delegation-to-kotlin-interfaces}

> **问题** [KT-35834](https://youtrack.jetbrains.com/issue/KT-35834)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.4 将不再为 Kotlin 接口委托生成受检异常声明。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-DoNotGenerateThrowsForDelegatedKotlinMembers` 临时恢复到 1.4 之前的行为。

### 更改对仅有一个可变参数的方法进行签名多态调用的行为，避免将实参再包装到一个数组中 {id=changed-behavior-of-signature-polymorphic-calls-to-methods-with-a-single-vararg-parameter-to-avoid-wrapping-the-argument-into-another-array}

> **问题** [KT-35469](https://youtrack.jetbrains.com/issue/KT-35469)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 在签名多态调用中，Kotlin 1.4 将不再把实参包装到另一个数组中。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。

### 在注解中将 KClass 用作泛型参数时生成的泛型签名不正确 {id=incorrect-generic-signature-in-annotations-when-kclass-is-used-as-a-generic-parameter}

> **问题** [KT-35207](https://youtrack.jetbrains.com/issue/KT-35207)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.4 将修正在注解中将 KClass 用作泛型参数时的类型映射错误。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。

### 禁止在签名多态调用中使用展开运算符 {id=forbid-spread-operator-in-signature-polymorphic-calls}

> **问题** [KT-35226](https://youtrack.jetbrains.com/issue/KT-35226)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 1.4 将禁止在签名多态调用中使用展开运算符（`*`）。
>
> **弃用过程**
>
> - 1.4 之前，在签名多态调用中使用展开运算符时发出警告。
> - 从 1.5 开始将警告升级为错误。
> 可使用 `-XXLanguage:-ProhibitSpreadOnSignaturePolymorphicCall` 临时恢复到 1.4 之前的行为。

### 更改经过尾递归优化的函数中默认值的初始化顺序 {id=change-initialization-order-of-default-values-for-tail-recursive-optimized-functions}

> **问题** [KT-31540](https://youtrack.jetbrains.com/issue/KT-31540)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，尾递归函数与普通函数的默认值初始化顺序将保持一致。
>
> **弃用过程**
>
> - 1.4 之前，在有问题的函数声明处发出警告。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-ProperComputationOrderOfTailrecDefaultParameters` 临时恢复到 1.4 之前的行为。

### 不为未标记为 const 的 val 生成 ConstantValue 属性 {id=do-not-generate-constantvalue-attribute-for-non-const-vals}

> **问题** [KT-16615](https://youtrack.jetbrains.com/issue/KT-16615)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，编译器将不再为未标记为 `const` 的 `val` 生成 `ConstantValue` 属性。
>
> **弃用过程**
>
> - 1.4 之前，通过 IntelliJ IDEA 代码检查发出警告。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-NoConstantValueAttributeForNonConstVals` 临时恢复到 1.4 之前的行为。

### 为带有 @JvmOverloads 的 open 方法生成的重载应为 final {id=generated-overloads-for-jvmoverloads-on-open-methods-should-be-final}

> **问题** [KT-33240](https://youtrack.jetbrains.com/issue/KT-33240)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 为带有 `@JvmOverloads` 的函数生成的重载将标记为 `final`。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。
> 可使用 `-XXLanguage:-GenerateJvmOverloadsAsFinal` 临时恢复到 1.4 之前的行为。

### 返回 kotlin.Result 的 lambda 表达式改为返回装箱后的值 {id=lambdas-returning-kotlinresult-now-return-boxed-value-instead-of-unboxed}

> **问题** [KT-39198](https://youtrack.jetbrains.com/issue/KT-39198)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，返回 `kotlin.Result` 类型值的 lambda 表达式会将返回值装箱。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。

### 统一空值检查抛出的异常 {id=unify-exceptions-from-null-checks}

> **问题** [KT-22275](https://youtrack.jetbrains.com/issue/KT-22275)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，所有运行时空值检查失败时都将抛出 `java.lang.NullPointerException`。
>
> **弃用过程**
>
> - 1.4 之前，运行时空值检查会抛出不同的异常，例如 `KotlinNullPointerException`、`IllegalStateException`、
> `IllegalArgumentException` 和 `TypeCastException`。
> - 从 1.4 开始，所有运行时空值检查失败时都将抛出 `java.lang.NullPointerException`。
> 可使用 `-Xno-unified-null-checks` 临时恢复到 1.4 之前的行为。

### 数组和列表的 contains、indexOf、lastIndexOf 操作按 IEEE 754 还是全序比较浮点值 {id=comparing-floating-point-values-in-arraylist-operations-contains-indexof-lastindexof-ieee-754-or-total-order}

> **问题** [KT-28753](https://youtrack.jetbrains.com/issue/KT-28753)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 行为
>
> **摘要** `Double/FloatArray.asList()` 返回的 `List` 实现将在 `contains`、`indexOf` 和 `lastIndexOf` 中使用全序定义的相等性。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。

### 逐步将集合的 min 和 max 函数的返回类型改为非空类型 {id=gradually-change-the-return-type-of-collection-min-and-max-functions-to-non-nullable}

> **问题** [KT-38854](https://youtrack.jetbrains.com/issue/KT-38854)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 源码
>
> **摘要** 在 1.6 中，集合函数 `min` 和 `max` 的返回类型将改为非空类型。
>
> **弃用过程**
>
> - 1.4 引入行为相同的 `...OrNull` 函数，并弃用相关 API（详见相关问题）。
> - 1.5.x 将相关 API 的弃用级别提升为错误。
> - 从 1.6 开始重新引入相关 API，返回类型改为非空类型。

### 弃用 appendln，改用 appendLine {id=deprecate-appendln-in-favor-of-appendline}

> **问题** [KT-38754](https://youtrack.jetbrains.com/issue/KT-38754)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 源码
>
> **摘要** `StringBuilder.appendln()` 将被弃用，请改用 `StringBuilder.appendLine()`。
>
> **弃用过程**
>
> - 1.4 引入 `appendLine` 函数来替代 `appendln`，并弃用 `appendln`。
> - 从 1.5 开始将弃用级别提升为错误。

### 弃用从浮点类型到 Short 和 Byte 的转换 {id=deprecate-conversions-of-floating-point-types-to-short-and-byte}

> **问题** [KT-30360](https://youtrack.jetbrains.com/issue/KT-30360)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，将弃用从浮点类型到 `Short` 和 `Byte` 的转换。
>
> **弃用过程**
>
> - 1.4 弃用 `Double.toShort()/toByte()` 和 `Float.toShort()/toByte()`，并建议替代方案。
> - 从 1.5 开始将弃用级别提升为错误。

### 在 Regex.findAll 中检测到无效的 startIndex 时立即失败 {id=fail-fast-in-regexfindall-on-an-invalid-startindex}

> **问题** [KT-28356](https://youtrack.jetbrains.com/issue/KT-28356)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.4 开始，进入 `findAll` 函数时就会检查 `startIndex` 是否在输入字符序列的有效位置索引范围内，超出范围时会抛出 `IndexOutOfBoundsException`。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。

### 移除已弃用的 kotlin.coroutines.experimental {id=remove-deprecated-kotlincoroutinesexperimental}

> **问题** [KT-36083](https://youtrack.jetbrains.com/issue/KT-36083)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，标准库将移除已弃用的 `kotlin.coroutines.experimental` API。
>
> **弃用过程**
>
> - 1.4 之前，`kotlin.coroutines.experimental` 的弃用级别为 `ERROR`。
> - 从 1.4 开始，从标准库中移除 `kotlin.coroutines.experimental`。JVM 上提供单独的兼容性构件（详见相关问题）。

### 移除已弃用的 mod 运算符 {id=remove-deprecated-mod-operator}

> **问题** [KT-26654](https://youtrack.jetbrains.com/issue/KT-26654)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.4 开始，标准库将移除数值类型的 `mod` 运算符。
>
> **弃用过程**
>
> - 1.4 之前，`mod` 的弃用级别为 `ERROR`。
> - 从 1.4 开始，从标准库中移除 `mod`。

### 隐藏 Throwable.addSuppressed 成员并优先使用扩展函数 {id=hide-throwableaddsuppressed-member-and-prefer-extension-instead}

> **问题** [KT-38777](https://youtrack.jetbrains.com/issue/KT-38777)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** `Throwable.addSuppressed()` 扩展函数的优先级现在高于 `Throwable.addSuppressed()` 成员函数。
>
> **弃用过程**
>
> - 1.4 之前沿用旧行为（详见相关问题）。
> - 从 1.4 开始采用新行为。

### capitalize 应将双字母组合转换为标题形式 {id=capitalize-should-convert-digraphs-to-title-case}

> **问题** [KT-38817](https://youtrack.jetbrains.com/issue/KT-38817)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** `String.capitalize()` 函数现在会将[塞尔维亚-克罗地亚语盖伊拉丁字母表](https://en.wikipedia.org/wiki/Gaj%27s_Latin_alphabet)中的双字母组合
> 转换为标题形式（`ǅ`，而非 `Ǆ`）。
>
> **弃用过程**
>
> - 1.4 之前，将双字母组合转换为全大写形式（`Ǆ`）。
> - 从 1.4 开始，将双字母组合转换为标题形式（`ǅ`）。

## 工具 {id=tools}

### 在 Windows 上传递包含分隔符的编译器实参时必须使用双引号 {id=compiler-arguments-with-delimiter-characters-must-be-passed-in-double-quotes-on-windows}

> **问题** [KT-41309](https://youtrack.jetbrains.com/issue/KT-41309)
>
> **组件** CLI
>
> **不兼容变更类型** 行为
>
> **摘要** 在 Windows 上，传递包含分隔符（空白字符、`=`、`;`、`,`）的 `kotlinc.bat` 实参时，
> 现在必须使用双引号（`"`）。
>
> **弃用过程**
>
> - 1.4 之前，传递所有编译器实参时均无须使用引号。
> - 从 1.4 开始，包含分隔符（空白字符、`=`、`;`、`,`）的编译器实参必须用双引号（`"`）括起来。

### KAPT 为属性生成的合成 $annotations() 方法名称变更 {id=kapt-names-of-synthetic-annotations-methods-for-properties-have-changed}

> **问题** [KT-36926](https://youtrack.jetbrains.com/issue/KT-36926)
>
> **组件** KAPT
>
> **不兼容变更类型** 行为
>
> **摘要** 在 1.4 中，KAPT 为属性生成的合成 `$annotations()` 方法的名称发生变化。
>
> **弃用过程**
>
> - 1.4 之前，属性的合成 `$annotations()` 方法采用 `<propertyName>@annotations()` 命名格式。
> - 从 1.4 开始，属性的合成 `$annotations()` 方法名包含 `get` 前缀，格式为 `get<PropertyName>@annotations()`。
