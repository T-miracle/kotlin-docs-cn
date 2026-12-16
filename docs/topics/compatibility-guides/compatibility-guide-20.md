[//]: # (title: Kotlin 2.0.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 1.9 迁移到 Kotlin 2.0 时参考。

> Kotlin 2.0 引入了 Kotlin K2 编译器。有关新编译器的优势、迁移期间可能遇到的变化
> 以及如何回退到旧编译器，请参阅 [K2 编译器迁移指南](k2-compiler-migration-guide.md)。
>
{style="note"}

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

### 弃用在投影类型的接收者上使用合成 setter 的方式 {id=deprecate-use-of-a-synthetic-setter-on-a-projected-receiver}

> **问题** [KT-54309](https://youtrack.jetbrains.com/issue/KT-54309)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果通过 Java 类的合成 setter 赋值，而值的类型与该类
> 投影后的类型冲突，就会报错。
>
> **弃用过程**
>
> - 1.8.20 如果合成属性的 setter 在逆变位置使用了投影参数类型，
>   导致调用处的实参类型不兼容，则发出警告。
> - 2.0.0 将此警告升级为错误。

### 修正调用在 Java 子类中重载且具有内联类参数的函数时的名称修饰 {id=correct-mangling-when-calling-functions-with-inline-class-parameters-that-are-overloaded-in-a-java-subclass}

> **问题** [KT-56545](https://youtrack.jetbrains.com/issue/KT-56545)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 2.0.0 在调用函数时使用正确的名称修饰方式。要恢复旧行为，
>   请使用 `-XXLanguage:-MangleCallsToJavaMethodsWithValueClasses` 编译器选项。

### 修正逆变捕获类型的类型近似算法 {id=correct-type-approximation-algorithm-for-contravariant-captured-types}

> **问题** [KT-49404](https://youtrack.jetbrains.com/issue/KT-49404)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.8.20 对有问题的调用发出警告。
> - 2.0.0 将此警告升级为错误。

### 禁止在属性初始化之前访问其值 {id=prohibit-accessing-property-value-before-property-initialization}

> **问题** [KT-56408](https://youtrack.jetbrains.com/issue/KT-56408)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 在受影响的上下文中，如果在属性初始化之前访问它，则报错。

### 导入同名类导致歧义时报错 {id=report-error-when-there-s-ambiguity-in-imported-classes-with-the-same-name}

> **问题** [KT-57750](https://youtrack.jetbrains.com/issue/KT-57750)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 如果多个通过星号导入的包都包含同名类，则在解析该类名时报错。

### 默认通过 invokedynamic 和 LambdaMetafactory 生成 Kotlin lambda 表达式 {id=generate-kotlin-lambdas-via-invokedynamic-and-lambdametafactory-by-default}

> **问题** [KT-45375](https://youtrack.jetbrains.com/issue/KT-45375)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 2.0.0 默认使用 `invokedynamic` 和 `LambdaMetafactory` 生成 lambda 表达式。

### 禁止在需要表达式的位置使用只有一个分支的 if {id=forbid-if-condition-with-one-branch-when-an-expression-is-required}

> **问题** [KT-57871](https://youtrack.jetbrains.com/issue/KT-57871)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 如果用作表达式的 `if` 只有一个分支，则报错。

### 禁止通过传入泛型类型的星投影违反自引用上界约束 {id=prohibit-violation-of-self-upper-bounds-by-passing-a-star-projection-of-a-generic-type}

> **问题** [KT-61718](https://youtrack.jetbrains.com/issue/KT-61718)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 如果传入泛型类型的星投影导致违反自引用上界约束，则报错。

### 在私有内联函数的返回类型中近似表示匿名类型 {id=approximate-anonymous-types-in-private-inline-functions-return-type}

> **问题** [KT-54862](https://youtrack.jetbrains.com/issue/KT-54862)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.9.0 如果私有内联函数推断出的返回类型包含匿名类型，则发出警告。
> - 2.0.0 将此类私有内联函数的返回类型近似为父类型。

### 更改重载解析行为，优先调用局部扩展函数，再考虑局部函数类型属性的 invoke 约定 {id=change-overload-resolution-behavior-to-prioritize-local-extension-function-calls-over-invoke-conventions-of-local-functional-type-properties}

> **问题** [KT-37592](https://youtrack.jetbrains.com/issue/KT-37592)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 2.0.0 采用新的重载解析规则，统一优先考虑函数调用，再考虑 invoke 约定。

### 二进制依赖项中的父类型变更导致继承成员冲突时报错 {id=report-error-when-an-inherited-member-conflict-occurs-due-to-a-change-in-a-supertype-from-binary-dependency}

> **问题** [KT-51194](https://youtrack.jetbrains.com/issue/KT-51194)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.7.0 如果二进制依赖项中的父类型出现继承成员冲突，
>   则对相关声明发出 CONFLICTING_INHERITED_MEMBERS_WARNING 警告。
> - 2.0.0 将该警告升级为 CONFLICTING_INHERITED_MEMBERS 错误。

### 忽略不变类型中参数上的 @UnsafeVariance 注解 {id=ignore-unsafevariance-annotations-on-parameters-in-invariant-types}

> **问题** [KT-57609](https://youtrack.jetbrains.com/issue/KT-57609)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 报告逆变参数的类型不匹配错误时，
>   忽略 `@UnsafeVariance` 注解。

### 更改调用之外对伴生对象成员的引用类型 {id=change-type-for-out-of-call-references-to-a-companion-object-s-member}

> **问题** [KT-54316](https://youtrack.jetbrains.com/issue/KT-54316)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.8.20 如果对伴生对象函数的引用被推断为未绑定引用，则发出警告。
> - 2.0.0 在所有使用场景中都将伴生对象函数引用推断为绑定引用。

### 禁止私有内联函数暴露匿名类型 {id=prohibit-exposure-of-anonymous-types-from-private-inline-functions}

> **问题** [KT-33917](https://youtrack.jetbrains.com/issue/KT-33917)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.3.0 对调用私有内联函数所返回匿名对象自身成员的代码发出警告。
> - 2.0.0 将此类私有内联函数的返回类型近似为父类型，不再解析对匿名对象自身成员的调用。

### 对跳出 while 循环后的不安全智能转换报错 {id=report-error-for-an-unsound-smart-cast-after-a-while-loop-break}

> **问题** [KT-22379](https://youtrack.jetbrains.com/issue/KT-22379)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 采用新行为。可以切换到语言版本 1.9 来恢复旧行为。

### 为交集类型变量赋值时，如果值的类型不是该交集类型的子类型，则报错 {id=report-error-when-a-variable-of-an-intersection-type-is-assigned-a-value-that-is-not-a-subtype-of-that-intersection-type}

> **问题** [KT-53752](https://youtrack.jetbrains.com/issue/KT-53752)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 为交集类型变量赋值时，如果所赋值的类型不是该交集类型的
>   子类型，则报错。

### 如果接口中含有要求选择加入的方法，则使用 SAM 构造函数创建实例时也必须选择加入 {id=require-opt-in-when-an-interface-constructed-with-a-sam-constructor-contains-a-method-that-requires-an-opt-in}

> **问题** [KT-52628](https://youtrack.jetbrains.com/issue/KT-52628)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.7.20 对通过 SAM 构造函数使用需要 `OptIn` 的 API 发出警告。
> - 2.0.0 将此警告升级为错误。如果 `OptIn`
>   标记的严重级别为警告，则仍发出警告。

### 禁止在类型别名的构造函数中违反上界约束 {id=prohibit-upper-bound-violation-in-typealias-constructors}

> **问题** [KT-54066](https://youtrack.jetbrains.com/issue/KT-54066)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.8.0 在类型别名的构造函数中违反上界约束时发出警告。
> - 2.0.0 在 K2 编译器中将此警告升级为错误。

### 确保解构变量的实际类型与显式指定的类型一致 {id=make-the-real-type-of-a-destructuring-variable-consistent-with-the-explicit-type-when-specified}

> **问题** [KT-57011](https://youtrack.jetbrains.com/issue/KT-57011)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 如果显式指定了解构变量的类型，
>   其实际类型就与指定的类型一致。

### 调用构造函数时，带默认值的参数类型要求选择加入也需满足该要求 {id=require-opt-in-when-calling-a-constructor-that-has-parameter-types-with-default-values-that-require-an-opt-in}

> **问题** [KT-55111](https://youtrack.jetbrains.com/issue/KT-55111)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.8.20 调用含有需要选择加入的参数类型的构造函数时发出警告。
> - 2.0.0 将此警告升级为错误。如果 `OptIn` 标记的严重级别为警告，则仍发出警告。

### 报告同一作用域层级中同名属性与枚举项之间的歧义 {id=report-ambiguity-between-a-property-and-an-enum-entry-with-the-same-name-at-the-same-scope-level}

> **问题** [KT-52802](https://youtrack.jetbrains.com/issue/KT-52802)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.7.20 当编译器将名称解析为属性而非同层级的枚举项时，发出警告。
> - 2.0.0 当同一作用域层级中同时存在同名属性和枚举项时，K2 编译器
>   会报告歧义，旧编译器仍发出警告。

### 更改限定符解析规则，优先选择伴生对象属性，再考虑枚举项 {id=change-qualifier-resolution-behavior-to-prefer-companion-property-over-enum-entry}

> **问题** [KT-47310](https://youtrack.jetbrains.com/issue/KT-47310)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 采用新解析规则，伴生对象属性优先于枚举项。

### 按照去除语法糖后的形式解析 invoke 调用的接收者类型和 invoke 函数类型 {id=resolve-invoke-call-receiver-type-and-the-invoke-function-type-as-if-written-in-desugared-form}

> **问题** [KT-58260](https://youtrack.jetbrains.com/issue/KT-58260)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 分别解析 invoke 调用的接收者类型和 invoke 函数类型，
>   如同显式写出了去除语法糖后的形式。

### 禁止通过非私有内联函数暴露私有类的成员 {id=prohibit-exposing-private-class-members-through-non-private-inline-functions}

> **问题** [KT-55179](https://youtrack.jetbrains.com/issue/KT-55179)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.9.0 从 internal 内联函数调用私有类的伴生对象成员时，
>   发出 `PRIVATE_CLASS_MEMBER_FROM_INLINE_WARNING` 警告。
> - 2.0.0 将此警告升级为 `PRIVATE_CLASS_MEMBER_FROM_INLINE` 错误。

### 修正泛型投影类型中明确非空类型的可空性 {id=correct-nullability-of-definitely-non-null-types-in-projected-generic-types}

> **问题** [KT-54663](https://youtrack.jetbrains.com/issue/KT-54663)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 投影类型会考虑所有在使用处指定的非空类型。

### 前缀自增表达式的推断类型改为与 getter 的返回类型一致 {id=change-inferred-type-of-prefix-increment-to-match-getter-s-return-type-instead-of-inc-operator-s-return-type}

> **问题** [KT-57178](https://youtrack.jetbrains.com/issue/KT-57178)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 前缀自增表达式的推断类型改为与 getter 的返回类型一致，
>   不再采用 `inc()` 运算符的返回类型。

### 内部类继承父类中声明的泛型内部类时强制检查类型边界 {id=enforce-bound-checks-when-inheriting-inner-classes-from-generic-inner-classes-declared-in-superclasses}

> **问题** [KT-61749](https://youtrack.jetbrains.com/issue/KT-61749)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 如果违反泛型内部父类的类型形参上界约束，则报错。

### 预期类型为带函数类型形参的函数类型时，禁止赋予具有 SAM 类型的可调用引用 {id=forbid-assigning-callable-references-with-sam-types-when-the-expected-type-is-a-function-type-with-a-function-type-parameter}

> **问题** [KT-64342](https://youtrack.jetbrains.com/issue/KT-64342)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 当预期类型为一个函数类型且其参数也是函数类型时，
>   对具有 SAM 类型的可调用引用报告编译错误。

### 解析伴生对象上的注解时考虑伴生对象的作用域 {id=consider-companion-object-scope-for-annotation-resolution-on-companion-objects}

> **问题** [KT-64299](https://youtrack.jetbrains.com/issue/KT-64299)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 2.0.0 解析伴生对象上的注解时不再忽略伴生对象的作用域。

### 更改安全调用与约定运算符组合使用时的求值语义 {id=change-evaluation-semantics-for-combination-of-safe-calls-and-convention-operators}

> **问题** [KT-41034](https://youtrack.jetbrains.com/issue/KT-41034)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 1.4.0 对每个错误调用发出警告。
> - 2.0.0 采用新的解析行为。

### 要求立即初始化同时具有幕后字段和自定义 setter 的属性 {id=require-properties-with-backing-field-and-a-custom-setter-to-be-immediately-initialized}

> **问题** [KT-58589](https://youtrack.jetbrains.com/issue/KT-58589)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 1.9.20 如果没有主构造函数，则发出 `MUST_BE_INITIALIZED` 警告。
> - 2.0.0 将此警告升级为错误。

### 禁止在按 invoke 运算符约定进行的调用中对任意表达式应用 Unit 转换 {id=prohibit-unit-conversion-on-arbitrary-expressions-in-invoke-operator-convention-call}

> **问题** [KT-61182](https://youtrack.jetbrains.com/issue/KT-61182)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 2.0.0 在解析变量和 invoke 调用时，如果对任意表达式应用 Unit 转换，则报错。
> 要让受影响的表达式保持原有行为，请使用编译器选项
> `-XXLanguage:+UnitConversionsOnArbitraryExpressions`。

### 禁止通过安全调用向非空 Java 字段赋予可空值 {id=forbid-nullable-assignment-to-non-null-java-field-when-the-field-is-accessed-with-a-safe-call}

> **问题** [KT-62998](https://youtrack.jetbrains.com/issue/KT-62998)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 如果将可空值赋给非空 Java 字段，则报错。

### 重写含有原生类型形参的 Java 方法时要求使用星投影类型 {id=require-star-projected-type-when-overriding-a-java-method-containing-a-raw-type-parameter}

> **问题** [KT-57600](https://youtrack.jetbrains.com/issue/KT-57600)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 不再允许使用原生类型（raw type）作为参数类型进行重写。

### 更改 V 具有伴生对象时对 (V)::foo 引用的解析方式 {id=change-v-foo-reference-resolution-when-v-has-a-companion}

> **问题** [KT-47313](https://youtrack.jetbrains.com/issue/KT-47313)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **弃用过程**
>
> - 1.6.0 对当前绑定到伴生对象实例的可调用引用发出警告。
> - 2.0.0 在类型两侧加上圆括号，不再使其成为对该类型
>   伴生对象实例的引用。

### 禁止在实际可见性为公有的内联函数中隐式访问非公开 API {id=forbid-implicit-non-public-api-access-in-effectively-public-inline-functions}

> **问题** [KT-54997](https://youtrack.jetbrains.com/issue/KT-54997)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.8.20 在公有内联函数中隐式访问非公开 API 时发出编译警告。
> - 2.0.0 将此警告升级为错误。

### 禁止在属性 getter 上使用以 get 为使用处目标的注解 {id=prohibit-use-site-get-annotations-on-property-getters}

> **问题** [KT-57422](https://youtrack.jetbrains.com/issue/KT-57422)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.9.0 在 getter 上使用以 `get` 为使用处目标的注解时发出警告，在渐进模式下报错。
> - 2.0.0 将此警告升级为 `INAPPLICABLE_TARGET_ON_PROPERTY` 错误。
>   可使用 `-XXLanguage:-ProhibitUseSiteGetTargetAnnotations` 将其恢复为警告。

### 防止在构建器推断的 lambda 表达式中隐式将类型形参推断为上界 {id=prevent-implicit-inference-of-type-parameters-into-upper-bounds-in-builder-inference-lambda-functions}

> **问题** [KT-47986](https://youtrack.jetbrains.com/issue/KT-47986)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.7.20 如果无法将类型实参对应的类型形参
>   推断为声明的上界，则发出警告，在渐进模式下报错。
> - 2.0.0 将此警告升级为错误。

### 在公开签名中近似表示局部类型时保留可空性 {id=keep-nullability-when-approximating-local-types-in-public-signatures}

> **问题** [KT-53982](https://youtrack.jetbrains.com/issue/KT-53982)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.8.0 使用灵活的父类型近似表示灵活类型。如果本应为可空类型的声明被推断为
>   非空类型，则发出警告，提示显式指定类型以避免空指针异常。
> - 2.0.0 使用可空的父类型近似表示可空类型。

### 不再为智能转换特殊处理 false && ... 和 false || ... {id=remove-special-handling-for-false-and-false-for-the-purposes-of-smart-casting}

> **问题** [KT-65776](https://youtrack.jetbrains.com/issue/KT-65776)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 2.0.0 不再对 `false && ...` 和 `false || ...` 进行特殊处理。

### 禁止在枚举中声明可重写的内联函数 {id=forbid-inline-open-functions-in-enums}

> **问题** [KT-34372](https://youtrack.jetbrains.com/issue/KT-34372)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **弃用过程**
>
> - 1.8.0 对枚举中同时标有 inline 和 open 的函数发出警告。
> - 2.0.0 将此警告升级为错误。

## 工具 {id=tools}

### Gradle 中的可见性变化 {id=visibility-changes-in-gradle}

> **问题** [KT-64653](https://youtrack.jetbrains.com/issue/KT-64653)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 过去，某些只适用于特定 DSL 上下文的 Kotlin DSL 函数和属性
> 在其他 DSL 上下文中也意外可见。为此，我们添加了 `@KotlinGradlePluginDsl` 注解，
> 防止 Kotlin Gradle 插件的 DSL 函数和属性暴露给不应使用它们的
> 层级。以下层级彼此隔离。
> * Kotlin 扩展
> * Kotlin 目标平台
> * Kotlin 编译单元
> * Kotlin 编译任务
>
> **弃用过程**
>
> - 2.0.0 如果构建脚本配置错误，编译器会在最常见的情况下发出警告并给出修复建议，
>   其他情况下则会报错。

### 弃用 kotlinOptions DSL {id=deprecate-kotlinoptions-dsl}

> **问题** [KT-63419](https://youtrack.jetbrains.com/issue/KT-63419)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 通过 `kotlinOptions` DSL 配置编译器选项的方式及相关的
> `KotlinCompile<KotlinOptions>` 任务接口均已弃用。
>
> **弃用过程**
>
> - 2.0.0 发出警告。

### 弃用 KotlinCompilation DSL 中的 compilerOptions {id=deprecate-compileroptions-in-kotlincompilation-dsl}

> **问题** [KT-65568](https://youtrack.jetbrains.com/issue/KT-65568)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 在 `KotlinCompilation` DSL 中配置 `compilerOptions` 属性的方式已弃用。
>
> **弃用过程**
>
> - 2.0.0 发出警告。

### 弃用处理 CInteropProcess 的旧方式 {id=deprecate-old-ways-of-cinteropprocess-handling}

> **问题** [KT-62795](https://youtrack.jetbrains.com/issue/KT-62795)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `CInteropProcess` 任务和 `CInteropSettings` 类现在使用 `definitionFile` 属性
> 替代 `defFile` 和 `defFileProperty`。
>
> 这样，动态生成 `defFile` 时，就无需在 `CInteropProcess` 任务和
> 生成 `defFile` 的任务之间额外添加 `dependsOn` 关系。
>
> 在 Kotlin/Native 项目中，Gradle 现在会延迟检查 `definitionFile` 属性是否存在，
> 直到构建过程中关联的任务运行完毕。
>
> **弃用过程**
>
> - 2.0.0 弃用 `defFile` 和 `defFileProperty` 参数。
> - 2.4.0 [使用已弃用的 `defFile` 属性时报错](compatibility-guide-24.md#report-errors-for-obsolete-kotlin-native-gradle-task-apis)。

### 移除 kotlin.useK2 Gradle 属性 {id=remove-kotlinusek2-gradle-property}

> **问题** [KT-64379](https://youtrack.jetbrains.com/issue/KT-64379)
>
> **组件** Gradle
>
> **不兼容变更类型** 行为
>
> **摘要** 移除 Gradle 属性 `kotlin.useK2`。在 Kotlin 1.9.* 中，可以用它启用
> K2 编译器。从 Kotlin 2.0.0 开始，默认启用 K2 编译器，因此该属性不再生效，
> 也不能用它切换回旧编译器。
>
> **弃用过程**
>
> - 1.8.20 弃用 Gradle 属性 `kotlin.useK2`。
> - 2.0.0 移除 Gradle 属性 `kotlin.useK2`。

### 移除已弃用的平台插件 ID {id=remove-deprecated-platform-plugin-ids}

> **问题** [KT-65187](https://youtrack.jetbrains.com/issue/KT-65187)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 不再支持以下平台插件 ID。
> * `kotlin-platform-android`
> * `kotlin-platform-jvm`
> * `kotlin-platform-js`
> * `org.jetbrains.kotlin.platform.android`
> * `org.jetbrains.kotlin.platform.jvm`
> * `org.jetbrains.kotlin.platform.js`
>
> **弃用过程**
>
> - 1.3 弃用这些平台插件 ID。
> - 2.0.0 不再支持这些平台插件 ID。

### 移除 JavaScript 编译器选项 outputFile {id=remove-outputfile-javascript-compiler-option}

> **问题** [KT-61116](https://youtrack.jetbrains.com/issue/KT-61116)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** JavaScript 编译器选项 `outputFile` 已移除。现在可以使用
> `Kotlin2JsCompile` 任务的 `destinationDirectory` 属性指定编译生成的 JavaScript 文件
> 的输出目录。
>
> **弃用过程**
>
> - 1.9.25 弃用 `outputFile` 编译器选项。
> - 2.0.0 移除 `outputFile` 编译器选项。
