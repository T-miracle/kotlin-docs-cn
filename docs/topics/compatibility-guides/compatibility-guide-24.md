[//]: # (title: Kotlin 2.4.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 2.3 迁移到 Kotlin 2.4 时参考。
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

### 停止支持 `-language-version=1.9` 和 K1 编译器 {id=drop-support-for-language-version-19-and-the-k1-compiler}

> **问题** [KT-80590](https://youtrack.jetbrains.com/issue/KT-80590)
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 2.4 开始，编译器不再支持 [`-language-version=1.9`](compiler-reference.md#language-version-version)。
> 因此，K1 编译器也不再受支持。
>
> **弃用过程**
>
> - 2.2.0 将 `-language-version` 设为 1.9 时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止将 Java 类型的显式可空类型实参视为灵活类型 {id=prohibit-flexible-explicit-nullable-type-arguments-for-java-types}

> **问题** [KTLC-284](https://youtrack.jetbrains.com/issue/KTLC-284)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 以前，从 Kotlin 调用 Java API 时，编译器可能会将显式指定的可空类型实参视为灵活类型实参。
> 从 Kotlin 2.4.0 起，编译器不再这样处理可空类型实参，因此会对可能破坏类型安全或在运行时出错的代码报错。
>
> **弃用过程**
>
> - 2.2.0 显式指定的可空类型实参被视为灵活类型时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止对明确不兼容的类型执行结果恒为假的 `is` 检查 {id=prohibit-always-false-is-checks-for-definitely-incompatible-types}

> **问题** [KTLC-365](https://youtrack.jetbrains.com/issue/KTLC-365)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果类型明确不兼容，`is` 检查的结果就总为假。编译器现在禁止执行这种无意义的检查。
> 这一行为与涉及不兼容类型的其他操作保持一致。
>
> **弃用过程**
>
> - 2.0.0 对明确不兼容的类型执行 `is` 检查时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止在内联函数中暴露可见性更低的类型和声明 {id=prohibit-exposing-types-and-declarations-with-lower-visibility-in-inline-functions}

> **问题** [KTLC-283](https://youtrack.jetbrains.com/issue/KTLC-283)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 编译器现在禁止内联函数暴露可见性低于该函数本身的类型和声明。
>
> **弃用过程**
>
> - 2.3.0 在内联函数中暴露可见性更低的类型和声明时发出警告。
> - 2.4.0 将警告升级为错误。

### 更改注解默认使用处目标的选择规则 {id=change-default-use-site-target-selection-for-annotations}

> **问题** [KTLC-391](https://youtrack.jetbrains.com/issue/KTLC-391)
>
> **组件** 核心语言
>
> **不兼容变更类型** 二进制
>
> **摘要** Kotlin 2.4.0 更新了将注解传播到形参、属性和字段的默认规则。
> 重新编译后，注解处理、反射和二进制元数据可能会受到影响。
> 如果未指定使用处目标，编译器现在会选用所有适用的 `param` 和 `property` 目标，仅当 `property` 不适用时才考虑 `field`。
>
> 你可以显式指定使用处目标，例如将 `@Annotation` 改为 `@param:Annotation`。
> 若要在整个项目中沿用原来的默认规则，请在构建文件中添加 `-Xannotation-default-target=first-only`。
>
> **弃用过程**
>
> - 2.2.0 新的默认规则会改变所选的使用处目标时发出警告。
> - 2.4.0 启用新的默认规则。

### 禁止隐式引用不可访问的类型 {id=forbid-implicit-references-to-inaccessible-types}

> **问题** [KTLC-384](https://youtrack.jetbrains.com/issue/KTLC-384)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果声明隐式引用了间接依赖项中不可访问的类型，使用该声明时现在会报错。
>
> 迁移时，请显式添加对声明该类型的模块的依赖，或更新中间层 API，使其不再暴露该类型。
>
> **弃用过程**
>
> - 2.3.0 隐式引用不可访问的类型时发出警告。
> - 2.4.0 将警告升级为错误。

### 强制遵守 Jakarta 可空性注解 {id=enforce-jakarta-nullability-annotations}

> **问题** [KTLC-285](https://youtrack.jetbrains.com/issue/KTLC-285)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于使用 [`jakarta.annotation.Nullable`](https://jakarta.ee/specifications/annotations/2.1/apidocs/jakarta.annotation/jakarta/annotation/nullable) 或 [`jakarta.annotation.Nonnull`](https://jakarta.ee/specifications/annotations/2.1/apidocs/jakarta.annotation/jakarta/annotation/nonnull) 的 Java 声明，编译器现在要求 Kotlin 代码遵守其声明的可空性。
> 如果将这些注解标记为可空的 Java 声明的值赋给非空 Kotlin 类型的变量，编译器会报错。
>
> **弃用过程**
>
> - 2.2.0 带有 Jakarta 可空性注解的 Java 声明出现可空性不匹配时发出警告。
> - 2.4.0 将警告升级为错误。

### 报告可调用引用限定符中位置错误的类型实参 {id=report-misplaced-type-arguments-in-callable-reference-qualifiers}

> **问题** [KTLC-388](https://youtrack.jetbrains.com/issue/KTLC-388)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 编译器现在会检查可调用引用的左侧。如果内部类的类型实参出现在限定符的错误位置，编译器就会报错。
>
> 迁移时，请调整引用，让每个类型实参都对应到声明相应类型形参的类。
> 例如，将 `Inner<String, Int>::toString` 改写为包含完整类型的 `Outer<Int>.Inner<String>::toString`。
>
> **弃用过程**
>
> - 2.4.0 如果可调用引用左侧的类型实参应属于限定符的另一部分，则发出警告。
> - 2.5.0 将警告升级为错误。

### 对上界可空的具化类型形参使用类字面量时报错 {id=report-errors-for-class-literals-from-reified-type-parameters-with-nullable-upper-bounds}

> **问题** [KTLC-370](https://youtrack.jetbrains.com/issue/KTLC-370)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果表达式的类型来自上界可空的具化类型形参，对该表达式使用 `::class` 时，编译器现在会报错。
> 在此类表达式上使用 `::class` 之前，请先显式检查空值或使用 `!!` 运算符确保值非空。
>
> **弃用过程**
>
> - 2.3.0 对类型来自上界可空的具化类型形参的表达式使用 `::class` 时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止在匿名对象中先初始化属性再声明 {id=prohibit-initialization-before-declarations-in-anonymous-objects}

> **问题** [KTLC-290](https://youtrack.jetbrains.com/issue/KTLC-290)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在匿名对象的 `init` 块中初始化尚未声明的属性时，Kotlin 现在会报错。
>
> **弃用过程**
>
> - 2.2.20 在匿名对象的 `init` 块中初始化尚未声明的属性时发出警告。
> - 2.4.0 将警告升级为错误。

### 对非抽象 Java 密封类的 `when` 表达式强制执行穷尽性检查 {id=enforce-exhaustiveness-for-when-expressions-with-non-abstract-java-sealed-classes}

> **问题** [KTLC-366](https://youtrack.jetbrains.com/issue/KTLC-366)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 现在会更严格地检查穷尽性。对非抽象 Java 密封类使用 `when` 表达式时，必须提供 `else` 分支或能匹配密封类本身的分支。
> 此前，即使 Java 密封类本身可以直接实例化，Kotlin 也可能将缺少这些分支的 `when` 表达式视为已穷尽所有情况。
>
> **弃用过程**
>
> - 2.3.0 对非抽象 Java 密封类使用未穷尽所有情况的 `when` 表达式时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止对形参过多的 `getValue()` 和 `setValue()` 函数使用 `operator` 修饰符 {id=prohibit-operator-modifier-on-getvalue-and-setvalue-functions-with-too-many-parameters}

> **问题** [KTLC-289](https://youtrack.jetbrains.com/issue/KTLC-289)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 使用 `operator` 修饰 [`getValue()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.properties/-read-only-property/get-value.html) 或 [`setValue()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.properties/-read-write-property/set-value.html) 函数时，编译器现在会检查值形参数量是否符合要求。
> `getValue()` 必须恰好有两个值形参，`setValue()` 必须恰好有三个。
> 迁移时，请移除 `operator` 修饰符或更改函数签名。
>
> **弃用过程**
>
> - 2.2.20 带有 `operator` 修饰符的 `getValue()` 或 `setValue()` 函数的值形参过多时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止在泛型调用中使用不一致的类型实参 {id=prohibit-inconsistent-type-arguments-in-generic-calls}

> **问题** [KTLC-373](https://youtrack.jetbrains.com/issue/KTLC-373)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在泛型调用中指定类型实参时，如果某个类型实参违反了依赖另一类型实参的上界约束，编译器现在会报错。
> 如果类型形参相互依赖，请使用符合约束的类型实参，例如将 `Container<Alpha, BetaKey>()` 改为 `Container<Alpha, AlphaKey>()`。
>
> **弃用过程**
>
> - 2.3.0 泛型调用中的显式类型实参违反类型形参间的上界约束时发出警告。
> - 2.4.0 将警告升级为错误。

### 弃用对 `javaClass` 属性的引用 {id=deprecate-references-to-the-javaclass-property}

> **问题** [KTLC-375](https://youtrack.jetbrains.com/issue/KTLC-375)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 为避免与 `::class.java` 混淆，Kotlin 2.4.0 弃用对 [`javaClass`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.jvm/java-class.html) 的属性引用。
> 请使用 `.javaClass` 获取对象在运行时的 Java 类，或使用 `::class.java` 获取 Java 类引用。
>
> **弃用过程**
>
> - 2.4.0 使用对 `javaClass` 的属性引用时发出警告。

### 隐式调用需要选择加入的枚举构造函数时报错 {id=report-errors-for-implicit-enum-constructor-calls-that-require-opt-in}

> **问题** [KTLC-359](https://youtrack.jetbrains.com/issue/KTLC-359)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果枚举项隐式调用了需要选择加入的枚举主构造函数，Kotlin 现在会报错。
> 迁移时，请在枚举类或调用该构造函数的每个枚举项上添加 `@OptIn`。
>
> **弃用过程**
>
> - 2.2.20 枚举项隐式调用需要选择加入的枚举主构造函数时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止对枚举项使用 `inline` 修饰符 {id=forbid-inline-modifier-on-enum-entries}

> **问题** [KTLC-361](https://youtrack.jetbrains.com/issue/KTLC-361)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对枚举项使用 `inline` 修饰符时，Kotlin 现在会报错。
>
> **弃用过程**
>
> - 2.3.0 对枚举项使用 `inline` 修饰符时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止在注解调用和注解形参默认值之外使用数组字面量 {id=prohibit-array-literals-outside-annotation-calls-and-parameter-defaults}

> **问题** [KTLC-369](https://youtrack.jetbrains.com/issue/KTLC-369)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 现在，除注解调用和注解形参的默认值外，在其他位置使用数组字面量都会报错。
> 迁移时，请使用 `arrayOf(...)`，例如将 `Roles(["admin", "user"])` 改为 `Roles(arrayOf("admin", "user"))`。
>
> **弃用过程**
>
> - 2.3.0 在注解调用和注解形参默认值之外使用数组字面量时发出警告。
> - 2.4.0 将警告升级为错误。

### 禁止在命令行编译器模式下使用 `_root_ide_package_` {id=prohibit-root-ide-package-in-cli-compiler-mode}

> **问题** [KTLC-378](https://youtrack.jetbrains.com/issue/KTLC-378)
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** 在命令行编译器模式下使用 IDE 专用的 `_root_ide_package_` 限定符时，现在会报错。
>
> **弃用过程**
>
> - 2.3.20 在命令行编译器模式下引用 `_root_ide_package_` 时发出警告。
> - 2.4.0 将警告升级为错误。

### 修正涉及可变参数转换的函数引用的相等性判断 {id=correct-equality-for-function-references-with-vararg-conversions}

> **问题** [KTLC-385](https://youtrack.jetbrains.com/issue/KTLC-385)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin/JVM 现在将采用不同转换方式的函数引用视为不相等。
> 此前，如果同一函数引用还涉及其他转换，Kotlin/JVM 会在相等性检查时忽略可变参数转换。因此，即使只有一侧使用了可变参数转换，`getDefault(::foo) == getDefaultAndVararg(::foo)` 也可能返回 `true`。
>
> **弃用过程**
>
> - 2.4.0 引入新行为。

### 访问伴生对象时强制检查是否已选择加入 {id=enforce-opt-in-for-companion-object-access}

> **问题** [KTLC-386](https://youtrack.jetbrains.com/issue/KTLC-386)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果对类名的引用解析为需要选择加入的伴生对象，Kotlin 现在会在未选择加入时报错。
> 例如，如果 `C` 解析为带有选择加入注解的伴生对象，`val p = C` 就需要选择加入。
>
> **弃用过程**
>
> - 2.3.20 访问需要选择加入的伴生对象时发出警告。
> - 2.4.0 对于 `ERROR` 级别的选择加入要求，将警告升级为错误。

### 报告具有嵌套泛型实参的超类型引起的类型不匹配 {id=report-type-mismatches-from-supertypes-with-nested-generic-arguments}

> **问题** [KTLC-372](https://youtrack.jetbrains.com/issue/KTLC-372)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果编译器检测到涉及具有嵌套泛型实参的超类型的类型不匹配，Kotlin 现在会报错。
> 此前，编译器可能会漏掉这种不匹配，进而在运行时抛出 `ClassCastException`。
> 迁移时，请使用与接收者的泛型类型相匹配的类型实参，或移除显式类型实参，让编译器自行推断。
>
> **弃用过程**
>
> - 2.4.0 对涉及具有嵌套泛型实参的超类型的类型不匹配报错。

### 禁止使用包含不可访问声明的推断类型 {id=prohibit-inferred-types-with-inaccessible-declarations}

> **问题** [KTLC-363](https://youtrack.jetbrains.com/issue/KTLC-363)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果推断类型包含当前作用域内不可访问的声明，使用该类型时现在会报错。
>
> **弃用过程**
>
> - 2.3.0 推断类型包含当前作用域内不可访问的声明时发出警告。
> - 2.4.0 将警告升级为错误。

## 标准库 {id=standard-library}

### 弃用 `kotlin.io.readLine()` 函数 {id=deprecate-kotlinioreadline-function}

> **问题** [KTLC-394](https://youtrack.jetbrains.com/issue/KTLC-394)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** [`kotlin.io.readLine()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io/read-line.html) 函数已弃用。
> 请用 [`readln()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io/readln.html) 替换 `readLine()!!`，用 [`readlnOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io/readln-or-null.html) 替换 `readLine()`。
>
> **弃用过程**
>
> - 2.4.0 使用 `kotlin.io.readLine()` 时发出警告。

### 弃用 `AbstractCoroutineContextKey` 及相关 API {id=deprecate-abstractcoroutinecontextkey-and-related-apis}

> **问题** [KT-84970](https://youtrack.jetbrains.com/issue/KT-84970)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** [`AbstractCoroutineContextKey`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines/-abstract-coroutine-context-key/) 类及相关 API 自 Kotlin 1.3 起一直处于实验阶段，实践表明它们很容易被误用。
> 因此，该类及相关的 [`getPolymorphicElement()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines/get-polymorphic-element.html) 和 [`minusPolymorphicKey()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines/minus-polymorphic-key.html) 函数已弃用。
>
> **弃用过程**
>
> - 2.4.0 使用已弃用的 API 时发出警告。

### 更改 `Random.nextDouble()` 关于无穷边界的契约 {id=change-randomnextdouble-contract-for-infinite-bounds}

> **问题** [KT-84368](https://youtrack.jetbrains.com/issue/KT-84368)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** [`Random.nextDouble(until)`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.random/-random/next-double.html) 的文档契约现在要求上界 `until` 为有限值。
> 请改用有限的上界。
>
> **弃用过程**
>
> - 2.4.0 启用新行为。

## 工具 {id=tools}

### 弃用选择旧版 Kotlin/JS 编译器类型的 API {id=deprecate-legacy-kotlinjs-compiler-type-selection-apis}

> **问题** [KT-64275](https://youtrack.jetbrains.com/issue/KT-64275), [KT-84753](https://youtrack.jetbrains.com/issue/KT-84753)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.4.0 移除了与选择旧版 Kotlin/JS 编译器类型相关的已弃用 Gradle API。
>
> 此外，`KotlinJsCompilerType` 枚举以及接受编译器类型形参的 `KotlinProjectExtension.js()` 重载均已弃用。
> 迁移时，请从 `js()` 目标声明中移除编译器类型实参，改用 `js {}` 块。
>
> **弃用过程**
>
> - 1.8.0 弃用旧版 Kotlin/JS 编译器类型常量。
> - 2.4.0 移除已弃用的旧版编译器类型 API。使用 `KotlinJsCompilerType` 或接受编译器类型形参的 `KotlinProjectExtension.js()` 重载时发出警告。

### 弃用 Kotlin Android 扩展中的 `sourceSets` {id=deprecate-sourcesets-in-the-kotlin-android-extension}

> **问题** [KT-74451](https://youtrack.jetbrains.com/issue/KT-74451), [KT-88380](https://youtrack.jetbrains.com/issue/KT-88380)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `KotlinAndroidExtension` 接口和 `KotlinAndroidProjectExtension` 类中的 `sourceSets` 属性已弃用。
> 迁移时，请改用 Android Gradle 插件的 `android { sourceSets { ... } }` 块配置源码集。
> `KotlinAndroidProjectExtension` 中的 `sourceSets {}` 函数也已弃用，弃用级别为 `ERROR`。
> 迁移时，请使用 [Android Gradle 插件内置的 Kotlin 支持](https://developer.android.com/build/migrate-to-built-in-kotlin)。
>
> **弃用过程**
>
> - 2.4.0 从 `KotlinAndroidProjectExtension` 访问 `sourceSets` 时发出警告。
> - 2.5.0 将警告升级为错误。

### 移除 Kotlin/Native Apple 框架的可消费配置 {id=remove-consumable-configurations-for-kotlinnative-apple-frameworks}

> **问题** [KT-74503](https://youtrack.jetbrains.com/issue/KT-74503), [KT-82230](https://youtrack.jetbrains.com/issue/KT-82230)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.4.0 移除了自动生成的可消费 Gradle 配置。这些配置曾将 Kotlin/Native Apple 框架作为输出构件公开。
>
> **弃用过程**
>
> - 2.4.0 移除 Kotlin/Native Apple 框架的可消费配置。

### 从 Kotlin Gradle 插件中移除已弃用的任务、编译和 DSL API {id=remove-deprecated-task-compilation-and-dsl-apis-from-the-kotlin-gradle-plugin}

> **问题** [KT-85509](https://youtrack.jetbrains.com/issue/KT-85509)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.4.0 移除了 Kotlin Gradle 插件中以下已弃用的 API：
>
> 编译任务配置 API：
>   * `KotlinJvmCompile.parentKotlinOptions`
>   * `KotlinJvmCompile.moduleName`
>   * `KotlinJvmFactory.createKotlinJvmOptions()`
>   * `KotlinCompile` 和 `Kotlin2JsCompile` 任务中的 `BaseKotlinCompile.moduleName`
>
> Kotlin 多平台层次结构和目标 API：
>   * `DeprecatedKotlinTargetHierarchyDsl`
>   * `KotlinMultiplatformExtension.targetHierarchy`
>   * `KotlinTargetComponent.sourcesArtifacts`
>   * `KotlinTarget.sourceSets`
>   * `KotlinHierarchyBuilder.withoutCompilations()`
>   * `KotlinHierarchyBuilder.filterCompilations()`
>   * `KotlinHierarchyBuilder.withWasm()`
>   * `KotlinCompilation.defaultSourceSetName`
>
> Kotlin 编译任务 API：
>   * `KotlinCompilation.compileKotlinTaskProvider`
>   * `KotlinCompilation.compileKotlinTask`
>
> Kotlin 依赖项处理程序 API：
>   * `KotlinDependencyHandler.enforcedPlatform()`
>   * `KotlinDependencyHandler.platform()`
> 其他已弃用的任务和扩展 API：
>   * `KaptExtension.processors`
>   * `KotlinTest.excludes`
>   * `KotlinTest.fileResolver`
>   * `KotlinTest.execHandleFactory`
>   * `IncrementalSyncTask.destinationDir`
>
> 迁移时，请移除对这些 API 的调用，改用弃用诊断中建议的替代方案。
>
> **弃用过程**
>
> - 2.4.0 移除已弃用的 API。

### 弃用显式配置精简类路径快照的方式 {id=deprecate-explicit-shrunk-classpath-snapshot-configuration}

> **问题** [KT-75837](https://youtrack.jetbrains.com/issue/KT-75837), [KT-83937](https://youtrack.jetbrains.com/issue/KT-83937)
>
> **组件** 构建工具 API
>
> **不兼容变更类型** 源码、行为
>
> **摘要** `JvmSnapshotBasedIncrementalCompilationConfiguration` 中的 `shrunkClasspathSnapshot` 配置参数
> 已弃用。精简类路径快照属于内部增量编译缓存，因此编译器现在会在
> 增量编译器元数据的 `workingDirectory` 目录下自动创建和管理该快照。
> 迁移时，请使用自动管理的快照文件，无须再为 `shrunkClasspathSnapshot` 属性传值。
> 具体做法是选用不接受 `shrunkClasspathSnapshot` 的 `snapshotBasedIcConfigurationBuilder()` 或 `.snapshotBasedIcConfiguration()` 重载。
>
> **弃用过程**
>
> - 2.4.0 使用 `shrunkClasspathSnapshot` 时发出警告。
> - 2.5.0 将警告升级为错误。提供或访问 `shrunkClasspathSnapshot` 的代码无法再通过编译。

### 移除 ABI 验证 Gradle DSL 中的冗余元素 {id=remove-redundant-abi-validation-gradle-dsl-elements}

> **问题** [KT-80685](https://youtrack.jetbrains.com/issue/KT-80685)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.4.0 简化了 [ABI 验证](gradle-binary-compatibility-validation.md) Gradle DSL，移除了冗余配置项。
> 迁移时，请将报告设置从 `abiValidation { legacyDump { ... } }` 移到 `abiValidation {}` 中直接配置，移除 `abiValidation { klib { enabled = ... } }`，并用 `keepLocallyUnsupportedTargets` 替换 `klib.keepUnsupportedTargets`。
>
> **弃用过程**
>
> - 2.4.0 移除 ABI 验证 DSL 中的冗余元素。

### 弃用 Compose 编译器 Gradle 插件的过时选项 {id=deprecate-obsolete-compose-compiler-gradle-plugin-options}

> **问题** [KT-85343](https://youtrack.jetbrains.com/issue/KT-85343), [KT-85345](https://youtrack.jetbrains.com/issue/KT-85345)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码、二进制
>
> **摘要** 在 Kotlin 2.4.0 中，使用以下已弃用的 Compose 编译器 Gradle 插件选项时会报错：
>
> * `generateFunctionKeyMetaClasses`
> * `enableIntrinsicRemember`
> * `enableNonSkippingGroupOptimization`
> * `enableStrongSkippingMode`
> * `stabilityConfigurationFile`
> * `ComposeFeatureFlag.StrongSkipping`
> * `ComposeFeatureFlag.IntrinsicRemember`
>
> 请用 `featureFlags` 替换已弃用的功能选项，用 `stabilityConfigurationFiles` 替换 `stabilityConfigurationFile`。
> 请移除 `ComposeFeatureFlag.StrongSkipping` 和 `ComposeFeatureFlag.IntrinsicRemember` 选项，
> 因为这些功能已默认启用。
>
> **弃用过程**
>
> - 2.0.20 使用 `enableIntrinsicRemember`、`enableNonSkippingGroupOptimization` 和 `enableStrongSkippingMode` 时发出警告。
> - 2.1.0 使用 `stabilityConfigurationFile` 时发出警告。
> - 2.4.0 将警告升级为错误。
> - 2.5.0 移除 `ComposeFeatureFlag.StrongSkipping` 和 `ComposeFeatureFlag.IntrinsicRemember` 选项。

### 弃用 `ComposeFeatureFlag.OptimizeNonSkippingGroups` 和 `ComposeFeatureFlag.PausableComposition` 选项 {id=deprecate-the-composefeatureflagoptimizenonskippinggroups-and-composefeatureflagpausablecomposition-options}

> **问题** [KT-85343](https://youtrack.jetbrains.com/issue/KT-85343), [KT-85345](https://youtrack.jetbrains.com/issue/KT-85345)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码、二进制
>
> **摘要** Compose 编译器 Gradle 插件的 `ComposeFeatureFlag.OptimizeNonSkippingGroups` 和 `ComposeFeatureFlag.PausableComposition` 选项
> 已弃用，因为这些功能默认启用。请从配置中移除这两个选项。
>
> **弃用过程**
>
> - 2.4.0 使用 `ComposeFeatureFlag.OptimizeNonSkippingGroups` 和 `ComposeFeatureFlag.PausableComposition` 时发出警告。
> - 2.5.0 将警告升级为错误。

### 使用过时的 Kotlin/Native Gradle 任务 API 时报错 {id=report-errors-for-obsolete-kotlin-native-gradle-task-apis}

> **问题** [KT-85510](https://youtrack.jetbrains.com/issue/KT-85510), [KT-88813](https://youtrack.jetbrains.com/issue/KT-88813)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码、二进制
>
> **摘要** 使用以下已弃用的 Kotlin/Native Gradle 任务 API 时，现在会报错：
>
> `AbstractKotlinNativeCompile` 的属性：
>
> * `additionalCompilerOptions`
> * `languageSettings`
> * `progressiveMode`
>
> `KotlinNativeCompile` 的属性：
>
> * `moduleName`
> * `konanDataDir`
> * `konanHome`
> * `languageVersion`
> * `apiVersion`
> * `enabledLanguageFeatures`
> * `optInAnnotationsInUse`
> * `additionalCompilerOptions`
>
> `CInteropProcess` 的属性：
>
> * `outputFile`
> * `konanDataDir`
> * `konanHome`
> * `defFile`
>
> `KotlinNativeLink` 的属性：
>
> * `languageSettings`
> * `additionalCompilerOptions`
> * `konanDataDir`
> * `konanHome`
>
> 此外，`KotlinNativeLink.compilation` 属性已移除。
>
> **弃用过程**
>
> - 2.4.0 使用已弃用的 Kotlin/Native Gradle 任务 API 时报错，并移除 `KotlinNativeLink.compilation` 属性。
> - 2.5.0 移除已弃用的 Kotlin/Native Gradle 任务 API。如有 `ReplaceWith` 建议，请按建议替换。

### 编译器实参值大小写不匹配时发出警告 {id=report-warnings-for-case-mismatches-in-compiler-argument-values}

> **问题** [KT-86059](https://youtrack.jetbrains.com/issue/KT-86059)
>
> **组件** 构建工具 API
>
> **不兼容变更类型** 源码
>
> **摘要** 过去，对于取值范围固定的编译器实参，大小写的处理方式并不一致。
> 有些实参接受任意大小写，有些则要求完全匹配。
> [构建工具 API](build-tools-api.md) 现在接受这些值的任意大小写形式，但会发出警告，例如 `Case mismatch for -module-kind: expected 'commonjs', got 'CommonJS'`。
> 迁移时，请使用[编译器参考文档](compiler-reference.md)中为该实参列出的大小写形式。
>
> **弃用过程**
>
> - 2.4.20 编译器实参值的大小写与预期值不匹配时发出警告。
