[//]: # (title: Kotlin 2.5.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。
本文汇总了这些变更，供从 Kotlin 2.4 迁移到 Kotlin 2.5 时参考。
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
> - 2.4.0: report a warning
> - 2.5.0: raise the warning to an error
-->

### 报告明确非空类型和灵活类型中的型变冲突 {id=report-type-variance-conflicts-in-definitely-non-nullable-and-flexible-types}

> **问题** [KTLC-392](https://youtrack.jetbrains.com/issue/KTLC-392)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果类型形参在某个位置的使用与声明的型变冲突，
> 而该位置位于[明确非空类型](generics.md#definitely-non-nullable-types)（如 `T & Any`）中，编译器现在会报告型变冲突错误。
> 对于灵活类型（如从 Java 调用推断出的 `T!` 类型）中的型变冲突，编译器也会报告此错误。
> 以前，编译器不会检查这些类型，因此可能在无意间违反型变限制。
>
> **弃用过程**
>
> - 2.5.0 明确非空类型和灵活类型中出现型变冲突时报错。

### 报告继承的 `toString()`、`equals()` 或 `hashCode()` 函数的实现冲突 {id=report-conflicting-inherited-implementations-of-functions-named-tostring-equals-or-hashcode}

> **问题** [KTLC-415](https://youtrack.jetbrains.com/issue/KTLC-415)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 当一个类通过多个委托接口从共同的父接口继承同一个函数时，
> 编译器会报错，因为该类拥有这个函数的多个实现。
> 此前，如果名为 `toString()`、`equals()` 或 `hashCode()` 的函数还带有
> 扩展接收者或上下文形参，编译器会将它们视为 `Any` 的对应函数，因此不会报错。
> 迁移时，请在类中显式重写该函数。
>
> **弃用过程**
>
> - 2.5.0 继承的此类函数实现发生冲突时报错。

### 禁用相等性检查后不可靠的非空智能转换 {id=disable-unsound-non-null-smart-casts-after-equality-checks}

> **问题** [KTLC-410](https://youtrack.jetbrains.com/issue/KTLC-410)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 执行相等性（`==`）或同一性（`===`）检查后，如果一个操作数的类型是
> 上界可空的类型形参或来自 Java 的灵活类型，编译器可能会将另一个可空操作数智能转换为非空类型。
> 这种智能转换并不可靠，可能导致运行时抛出 `NullPointerException`。
>
> 现在，只有具有非空上界的类型形参才被视为非空，而灵活类型
> 则被视为可空。因此，依赖这些智能转换的代码无法再通过编译。迁移时，请显式
> 检查空值，或为相关 Java 声明添加 `@NotNull` 注解。
>
> **弃用过程**
>
> - 2.5.0 禁用这些不可靠的智能转换。

### 报告解析 `expect` 和 `actual` 注解后表达式上的重复注解 {id=report-repeated-annotations-on-expressions-after-expect-and-actual-annotation-resolution}

> **问题** [KTLC-409](https://youtrack.jetbrains.com/issue/KTLC-409)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在多平台项目中，如果同一表达式上的两个注解在某个平台上解析为
> 同一个不可重复的注解类，编译器现在会报告 `REPEATED_ANNOTATION` 错误。例如，
> 如果通过 `typealias` 声明将 `expect annotation class` 实现为另一个注解类，而后者已经应用于
> 同一表达式，就会出现这种情况。
>
> **弃用过程**
>
> - 2.5.0 解析 `expect` 和 `actual` 注解后，如果表达式上的注解出现重复，则报错。

### 更改无界具化类型形参的类字面量类型 {id=change-the-type-of-class-literals-for-unbounded-reified-type-parameters}

> **问题** [KTLC-360](https://youtrack.jetbrains.com/issue/KTLC-360)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于没有非空上界的具化类型形参 `T`，表达式 `T::class` 的类型
> 从 `KClass<T>` 改为 `KClass<T & Any>`。原类型违反了 `KClass` 的
> 类型形参上界约束。[`.java`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.jvm/java.html)
> 扩展属性的签名也改为 `KClass<T & Any>.java: Class<T>`。
>
> `T::class` 的行为没有变化，但在极少数情况下，新类型可能导致类型不匹配，或使
> 编译器选择其他重载。例如，将 `T::class.java` 赋给未显式指定类型的变量时，
> 变量类型会从 `Class<T>` 变为 `Class<T & Any>`。迁移时，请显式指定预期类型，
> 如 `val c: Class<T> = T::class.java`，或显式指定被调用函数的类型实参。
>
> **弃用过程**
>
> - 2.5.0 为无界具化类型形参的类字面量引入新类型。

### 在 `!!` 运算后保留交集类型的上界 {id=preserve-upper-bounds-of-intersection-types-after-the-operator}

> **问题** [KTLC-405](https://youtrack.jetbrains.com/issue/KTLC-405)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码、二进制
>
> **摘要** Kotlin 修正了带有[非空断言运算符 `!!`](null-safety.md#not-null-assertion-operator) 且类型为
> 有上界的交集类型的表达式的类型推断。此前，编译器不会保留上界，因此对于
> `fun <T : Number> select(vararg t: T): T?`，`select(1.0, 1L)!!` 的类型会近似为 `Any`，而正确结果应为 `Number`。
>
> 现在，未显式指定类型的声明可能获得更精确的类型。这可能使
> 现有代码出现类型不匹配，也可能在重新编译后改变公开声明的签名。要保留原来的类型，
> 请显式指定该类型。
>
> **弃用过程**
>
> - 2.5.0 启用新行为。

### 将局部声明前的 `error` 解析为修饰符 {id=parse-error-before-local-declarations-as-a-modifier}

> **问题** [KTLC-420](https://youtrack.jetbrains.com/issue/KTLC-420)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** [富错误提案（Rich errors）](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0462-rich-errors.md)
> 引入了用作修饰符的软关键字 `error`。
> 从 Kotlin 2.5.0 开始，如果独立的 `error` 表达式后紧跟局部类或局部函数
> 声明，解析器会将 `error` 视为该声明的修饰符，例如 `error class NoData`。
> 因此，在局部声明前使用独立 `error` 表达式的代码无法再通过编译。
>
> **弃用过程**
>
> - 2.5.0 将局部声明前的 `error` 解析为修饰符。

### 规范化编译期常量求值产生的 NaN 值 {id=normalize-nan-values-produced-by-compile-time-constant-evaluation}

> **问题** [KTLC-419](https://youtrack.jetbrains.com/issue/KTLC-419)
>
> **组件** 核心语言
>
> **不兼容变更类型** 行为
>
> **摘要** 当编译器将常量表达式求值为 `NaN` 时，例如在
> `const val` 属性初始化器或注解实参中，现在总会生成标准的 `Float.NaN` 或 `Double.NaN`
> 位模式。此前，此类 `NaN` 值的位模式取决于编译代码的平台。
> 此变更仅影响依赖 `NaN` 值精确位模式的代码，例如调用 `.toRawBits()`
> 函数检查位模式的代码。
>
> 若要沿用原来的行为，请添加编译器选项 `-Xdo-not-normalize-nan-values-in-const-context`。
>
> **弃用过程**
>
> - 2.5.0 启用新行为。

### 禁止在构造函数调用中隐式使用不可访问的类型 {id=prohibit-implicit-usages-of-inaccessible-types-in-constructor-calls}

> **问题** [KTLC-398](https://youtrack.jetbrains.com/issue/KTLC-398)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 如果构造函数调用隐式使用了来自间接依赖项且编译器无法访问的类型，
> 编译器现在会报错。例如，如果 `Middle` 类继承了 `Missing` 类，而当前模块
> 不依赖声明 `Missing` 的模块，则调用 `Middle()` 时会报错。此前，此类代码可能通过编译，
> 但推断类型取决于传递依赖项是否存在，因此可能出现不一致。
> 迁移时，请显式添加对声明该不可访问类型的模块的依赖。
>
> 此前，其他隐式引用不可访问类型的情况也有过类似变更。更多信息见 [KTLC-384](compatibility-guide-24.md#forbid-implicit-references-to-inaccessible-types)。
>
> **弃用过程**
>
> - 2.2.0 在构造函数调用中隐式使用不可访问的类型时发出警告。
> - 2.5.0 将警告升级为错误。

### 报告类型运算符和类型形参上界中违反上界约束的情况 {id=report-upper-bound-violations-in-type-operators-and-type-parameter-bounds}

> **问题** [KTLC-358](https://youtrack.jetbrains.com/issue/KTLC-358)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对于 `as` 和 `is` 类型运算符以及类型形参上界（包括 `where` 子句）
> 中违反上界约束的类型，编译器现在会报告 `UPPER_BOUND_VIOLATED` 错误。此前，编译器不会报告这些问题，
> 可能导致无效类型和 `ClassCastException` 等运行时异常。例如，对于
> `interface Consumer<T : Consumer<T>>`，转换 `Impl() as Consumer<Any>` 现在会报错，因为 `Any`
> 不是 `Consumer<Any>` 的子类型。
>
> **弃用过程**
>
> - 2.3.0 类型运算符和类型形参上界中出现违反上界约束的情况时发出警告。
> - 2.5.0 将警告升级为错误。

### 禁止对枚举项和主构造函数属性使用 `external` 修饰符 {id=forbid-external-modifier-on-enum-entries-and-primary-constructor-properties}

> **问题** [KTLC-389](https://youtrack.jetbrains.com/issue/KTLC-389)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 在任何平台上都不支持 `external` 属性。但编译器曾允许
> 在枚举项和主构造函数中声明的属性上使用 `external` 修饰符。
> 这样写可能导致运行失败，也可能使 `external` 修饰符被忽略。现在，在这些情况下
> 使用 `external` 修饰符时编译器会报错。迁移时，请移除 `external` 修饰符。
>
> **弃用过程**
>
> - 2.4.0 对枚举项和主构造函数属性使用 `external` 修饰符时发出警告。
> - 2.5.0 将警告升级为错误。

### 禁止在可调用引用左侧使用冲突的投影 {id=prohibit-conflicting-projections-in-the-left-hand-side-of-callable-references}

> **问题** [KTLC-393](https://youtrack.jetbrains.com/issue/KTLC-393)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 编译器现在以检查类型引用中投影的方式检查可调用引用左侧的投影。
> 如果投影与相应类型形参声明的型变冲突，编译器会报错。
> 例如，对于 `interface Out<out X>`，引用 `Out<in CharSequence>::func` 会报错。
> 此前，此类代码可能通过前端检查，但在编译器后端失败或产生错误类型。迁移时，
> 请移除投影或将其替换为 `*`。
>
> **弃用过程**
>
> - 2.4.0 对可调用引用左侧的冗余投影发出警告，
>   对冲突的投影发出弃用警告。
> - 2.5.0 将冲突投影的弃用警告升级为错误。

### 在导入时报告外部类的弃用信息 {id=report-deprecations-of-outer-classes-in-imports}

> **问题** [KTLC-397](https://youtrack.jetbrains.com/issue/KTLC-397)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 导入嵌套声明时，编译器现在会报告其外部类的弃用信息。
> 例如，如果 `C` 类已弃用，编译器会在 `import my.C.Companion.a` 处报告弃用信息。
> 此前，编译器在此类情况下不会报告弃用信息。
>
> **弃用过程**
>
> - 2.4.20 补报遗漏的弃用信息。对于 `ERROR` 或 `HIDDEN` 级别的弃用项，发出警告。
> - 2.5.0 对 `ERROR` 和 `HIDDEN` 级别的弃用项报错。

### 禁止在限定符的包名部分使用注解、类型实参和圆括号 {id=prohibit-annotations-type-arguments-and-parentheses-on-package-parts-of-qualifiers}

> **问题** [KTLC-396](https://youtrack.jetbrains.com/issue/KTLC-396)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在限定表达式的包名部分使用注解、类型实参或圆括号时，
> 编译器现在会报错，例如 `part1<Int>.part2.foo()` 或 `(@MyAnnotation part1.part2).foo()`。
> 包不能带有类型实参或注解，也不能用作表达式，因此这些写法以前并无效果。
> 迁移时，请移除它们。
>
> **弃用过程**
>
> - 2.4.20 在限定符的包名部分使用注解、类型实参和圆括号时发出警告。
> - 2.5.0 将警告升级为错误。

### 禁止通过类型形参上界形成递归的内联值类 {id=prohibit-recursive-inline-value-classes-through-type-parameter-upper-bounds}

> **问题** [KTLC-401](https://youtrack.jetbrains.com/issue/KTLC-401)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 已经禁止底层类型递归的内联值类，
> 例如 `value class Rec(val x: Rec)`。
> 现在，通过类型形参上界形成递归时，编译器也会报错，
> 例如 `value class V<T : V<T>>(val value: T)`。此前，这些声明的行为因
> 后端而异。在 JVM 上可以正常工作，在 Kotlin/Native 上却会导致编译无法终止。
>
> **弃用过程**
>
> - 2.4.20 内联值类通过类型形参上界形成递归时发出警告。
> - 2.5.0 将警告升级为错误。

### 报告委托、复合赋值和可调用引用中访问伴生对象时的弃用和选择加入错误 {id=report-deprecation-and-opt-in-errors-for-companion-object-access-in-delegates-augmented-assignments-and-callable-references}

> **问题** [KTLC-408](https://youtrack.jetbrains.com/issue/KTLC-408)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 当类名隐式指向其伴生对象时，如果伴生对象已弃用或要求选择加入，
> 编译器会报告相应的弃用或选择加入错误。
>
> 此前，如果这种访问出现在属性委托（如 `val x by C`）、
> 复合赋值的左侧（如 `C += ""`）或某些可调用引用的左侧
> （如 `C::foo`），编译器就不会报告这些错误。
>
> **弃用过程**
>
> - 2.4.20 以这些方式访问伴生对象时发出弃用警告。
> - 2.5.0 报告弃用和选择加入错误。

### 停止支持 `-language-version=2.0` {id=drop-support-for-language-version-2-0}

> **问题** [KT-86132](https://youtrack.jetbrains.com/issue/KT-86132)
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.5.0 移除了对编译器选项 `-language-version=2.0` 的支持。
>
> **弃用过程**
>
> - 2.3.0 将 `-language-version` 设为 2.0 时发出警告。
> - 2.5.0 将警告升级为错误。

### 停止支持 `-language-version=2.1` {id=drop-support-for-language-version-21}

> **问题** [KT-86132](https://youtrack.jetbrains.com/issue/KT-86132)
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.5.0 移除了对编译器选项 `-language-version=2.1` 的支持。
>
> **弃用过程**
>
> - 2.4.0 将 `-language-version` 设为 2.1 时发出警告。
> - 2.5.0 将警告升级为错误。

### 开始弃用 `-language-version=2.2` {id=drop-support-for-language-version-22}
>
> **问题** [KT-86131](https://youtrack.jetbrains.com/issue/KT-86131)
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin 2.5.0 开始弃用编译器选项 `-language-version=2.2`。
>
> **弃用过程**
>
> - 2.5.0 将 `-language-version` 设为 2.2 时发出警告。

### 对带有 `@Unmodifiable` 和 `@UnmodifiableView` 注解的 Java 声明强制使用只读集合类型 {id=enforce-read-only-collection-types-for-java-declarations-annotated-with-unmodifiable-and-unmodifiableview}

> **问题** [KTLC-377](https://youtrack.jetbrains.com/issue/KTLC-377)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 对于标有 `org.jetbrains.annotations.Unmodifiable` 或
> `org.jetbrains.annotations.UnmodifiableView` 的 Java 声明，Kotlin 现在会将其集合类型视为只读类型，例如将 `MutableList` 视为 `List`。
> 因此，如果将这种集合传给要求可变集合的形参，或对它调用修改集合的函数，
> 编译器会报错。此前，这种代码可以通过编译，但可能在运行时抛出异常。
>
> **弃用过程**
>
> - 2.3.20 根据 `@Unmodifiable` 和 `@UnmodifiableView` 注解检测到可变性不匹配时发出警告。
> - 2.5.0 将警告升级为错误。

### 弃用 Kotlin/Native 中的 `-generate-worker-test-runner` {id=deprecate-generate-worker-test-runner-in-kotlinnative}

> **问题** [KT-61582](https://youtrack.jetbrains.com/issue/KT-61582)
>
> **组件** Kotlin/Native
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin/Native 编译器选项 `-generate-worker-test-runner`（或 `-trw`）用于在
> 独立工作线程上代替主线程运行 `kotlin.test` 测试，现已弃用。迁移时，请移除该选项，
> 使用默认的主线程测试运行器。如果测试必须在独立线程上执行，
> 也可直接使用已过时的 `Worker` API。
>
> **弃用过程**
>
> - 2.5.0 使用 `-generate-worker-test-runner`（`-trw`）时发出警告。

### 移除 Kotlin/Native 中 `GlobalData` 的提前初始化 {id=remove-eager-globaldata-initialization-in-kotlinnative}

> **问题** [KT-80005](https://youtrack.jetbrains.com/issue/KT-80005)
>
> **组件** Kotlin/Native
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin/Native 运行时不再支持提前初始化 `GlobalData`（即在程序启动时就初始化运行时，
> 无须等到首次访问 Kotlin），用于启用该功能的二进制选项也已弃用。
> 迁移时，请从项目配置中移除该选项。
>
> **弃用过程**
>
> - 2.3.0 将该选项设为 `true` 时发出警告。
> - 2.5.0 将警告升级为错误。

### 弃用 Android NDK 目标 {id=deprecate-android-ndk-targets}

> **问题** [KT-87873](https://youtrack.jetbrains.com/issue/KT-87873)
>
> **组件** Kotlin/Native
>
> **不兼容变更类型** 源码
>
> **摘要** Android NDK 目标（`androidNativeArm32`、`androidNativeArm64`、`androidNativeX86` 和 `androidNativeX64`）
> 已不再积极维护，因此已弃用。
>
> **弃用过程**
>
> - 2.5.0 声明 Android NDK 目标时发出警告。

## 标准库 {id=standard-library}

### 使区间与数列的相等性比较满足对称性 {id=make-equality-of-ranges-and-progressions-symmetric}

> **问题** [KTLC-421](https://youtrack.jetbrains.com/issue/KTLC-421), [KT-48530](https://youtrack.jetbrains.com/issue/KT-48530)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 行为
>
> **摘要** 此前，将区间与边界相同、步长为 1 的数列进行比较时，
> 操作数顺序会影响比较结果。`1..2 == 1..2 step 1` 返回 `false`，而
> `1..2 step 1 == 1..2` 返回 `true`。
>
> 从 Kotlin 2.5.0 开始，可迭代区间（`CharRange`、`IntRange`、`LongRange`、`UIntRange` 和 `ULongRange`）
> 使用其数列父类的 `equals()` 和 `hashCode()` 实现，因此两种比较都返回 `true`。
> 这可能改变同时包含区间和数列的集合和映射的内容。
> 区间的 `hashCode()` 值也会发生变化。
>
> **弃用过程**
>
> - 2.5.0 启用新行为。

### 弃用 `StringBuilder.append(obj: Any?)` 扩展函数 {id=deprecate-stringbuilderappend-obj-any-extension-function}

> **问题** [KTLC-395](https://youtrack.jetbrains.com/issue/KTLC-395)
>
> **组件** kotlin-stdlib
>
> **不兼容变更类型** 源码
>
> **摘要** `StringBuilder.append(obj: Any?)` 扩展函数已弃用，请改用 `StringBuilder.append(value: Any?)`
> 成员函数。此变更仅影响显式指定形参名的调用，如
> `.append(obj = value)`，因为未使用具名实参的调用本来就会解析为成员函数。
> 迁移时，请移除调用中的形参名。
>
> **弃用过程**
>
> - 1.3.70 使用 `StringBuilder.append(obj: Any?)` 扩展函数时发出警告。
> - 2.5.0 将警告升级为错误。

## 工具 {id=tools}

### 将运行时 JDK 的最低版本要求提高到 JDK 17 {id=raise-the-minimum-required-runtime-jdk-version-to-jdk-17-or-later}

> **问题** [KT-88173](https://youtrack.jetbrains.com/issue/KT-88173)
>
> **组件** 编译器
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 2.5.0 开始，运行 Kotlin 编译器
> （包括 `kotlinc` 以及 Gradle 和 Maven 构建中的 Kotlin 编译任务）所需的最低 JDK 版本从 JDK 8 提升至 JDK 17。
>
> 迁移时，请使用 JDK 17 或更高版本运行构建工具或编译器：
> * Gradle：设置 `org.gradle.java.home` 属性（通过 `-Dorg.gradle.java.home` 或 `gradle.properties`）、设置 `JAVA_HOME`，
>   或将 JDK 17 添加到 `PATH`。注意，`jvmToolchain()` 仅配置 `-jdk-home` 和默认的 `-jvm-target`，
>   不会设置运行 Gradle 守护进程的 JDK。
> * Maven：设置 `JAVA_HOME` 或将 JDK 17 添加到 `PATH`。注意，`jdkToolchain` 和 `maven-toolchains-plugin` 不会
>   更改 Maven 进程使用的运行时 JDK。
> * 命令行（`kotlinc`）：设置 `JAVA_HOME` 或将 JDK 17 添加到 `PATH`。
>
> 升级运行时 JDK 不会影响生成的字节码版本（`jvmTarget` / `-jvm-target`）或编译
> 类路径（`-jdk-home`）。
>
> 现在，在低于 17 的 JDK 上运行编译器会出现编译错误。暂时可以通过传递
> 编译器选项 `-Xallow-pre-17-runtime-jdk` 来抑制该错误。对于 Gradle，请将它添加到 `compilerOptions.freeCompilerArgs`，
> 对于 Maven，请将它添加到 `<args>`，或直接将它传给 `kotlinc`。
>
> **弃用过程**
>
> - 2.5.0-Beta1 在低于 17 的 JDK 上运行 Kotlin 编译器时发出警告。
> - 2.5.0-Beta2 将警告升级为错误（可用 `-Xallow-pre-17-runtime-jdk` 暂时抑制）。
> - 2.5.20-Beta1 要求使用 JDK 17 或更高版本作为运行时，并弃用 `-Xallow-pre-17-runtime-jdk`。

### 弃用 `kotlin.mpp.freeCompilerArgsForSourceSet` Gradle 属性 {id=deprecate-kotlinmppfreecompilerargsforsourceset-gradle-property}

> **问题** [KT-86611](https://youtrack.jetbrains.com/issue/KT-86611)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Gradle 属性 `kotlin.mpp.freeCompilerArgsForSourceSet.<source-set-name>` 用于将 Kotlin
> 编译器实参以字符串形式传给指定的 Kotlin 多平台源码集，现已弃用。
> 请改用 [`compilerOptions.freeCompilerArgs`](gradle-compiler-options.md) DSL。如果需要通过 Gradle 属性配置编译器实参，
> 请在构建脚本中将自定义属性连接到 `compilerOptions.freeCompilerArgs` DSL。
>
> **弃用过程**
>
> - 2.5.0 使用 Gradle 属性 `kotlin.mpp.freeCompilerArgsForSourceSet` 时发出警告。

### 从 Wasm JS 目标声明中移除 `ExperimentalWasmDsl` 注解 {id=remove-the-experimentalwasmdsl-annotation-from-wasm-js-target-declarations}

> **问题** [KT-87562](https://youtrack.jetbrains.com/issue/KT-87562)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 随着 Kotlin/Wasm 趋于稳定，Kotlin Gradle 插件中与 `wasmJs`
> 目标相关的声明不再带有 `@ExperimentalWasmDsl` 注解。使用这些声明无须再选择加入。
>
> **弃用过程**
>
> - 2.5.0 从与 `wasmJs` 目标相关的声明中移除 `@ExperimentalWasmDsl` 注解。

### 多次加载 Kotlin Gradle 插件时报错 {id=report-an-error-when-the-kotlin-gradle-plugin-is-loaded-multiple-times}

> **问题** [KT-30276](https://youtrack.jetbrains.com/issue/KT-30276), [KT-61225](https://youtrack.jetbrains.com/issue/KT-61225)
>
> **组件** Gradle
>
> **不兼容变更类型** 行为
>
> **摘要** 如果构建期间多个子项目或类加载器重复加载 Kotlin Gradle 插件，
> 该插件现在会报错并使构建失败。
>
> 要避免该错误，请确保插件仅在共同的父类加载器中加载一次。例如，在根项目的 `plugins {}` 块中
> （或在 `buildSrc` 或约定插件中）声明插件，指定版本和 `apply false`，
> 并在子项目中省略显式插件版本。
>
> **弃用过程**
>
> - 1.3.30 多次加载 Kotlin Gradle 插件时发出警告。
> - 2.5.0 将警告升级为错误。

### 弃用 `implementationMetadataConfigurationName` 属性 {id=deprecate-implementationmetadataconfigurationname-property}

> **问题** [KT-55312](https://youtrack.jetbrains.com/issue/KT-55312), [KT-80897](https://youtrack.jetbrains.com/issue/KT-80897)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `KotlinSourceSet` 接口中的 `implementationMetadataConfigurationName` 属性已弃用。
>
> **弃用过程**
>
> - 1.8.20 使用 `implementationMetadataConfigurationName` 属性时发出警告。
> - 2.2.0 将警告升级为错误。
> - 2.3.0 隐藏该属性。
> - 2.5.0 移除该属性。

### 弃用 `wasm()` 目标 {id=deprecate-wasm-target}

> **问题** [KT-89510](https://youtrack.jetbrains.com/issue/KT-89510)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `wasm()` 目标函数已弃用。请改用 `wasmJs()` 目标。
>
> **弃用过程**
>
> - 2.0.0 使用 `wasm()` 目标时发出警告。
> - 2.2.0 将警告升级为错误。
> - 2.5.0 移除 `wasm()` 目标函数。

### 弃用 `NodeJsRootExtension` 中的属性 {id=deprecate-properties-in-nodejsrootextension}

> **问题** [KT-89508](https://youtrack.jetbrains.com/issue/KT-89508)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `NodeJsRootExtension` 扩展中的属性已弃用。请改用 `NodeJsEnvSpec` 和
> `WasmNodeJsEnvSpec` 扩展。`NodeJsRootExtension` 在根项目中配置，
> 而这两个扩展分别在各项目中配置。
>
> **弃用过程**
>
> - 2.0.0 使用 `NodeJsRootExtension` 属性时发出警告。
> - 2.2.0 将警告升级为错误。
> - 2.5.0 移除已弃用的属性。

### 弃用 Binaryen 声明 {id=deprecate-binaryen-declarations}

> **问题** [KT-89509](https://youtrack.jetbrains.com/issue/KT-89509), [KT-84258](https://youtrack.jetbrains.com/issue/KT-84258)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** Kotlin Gradle 插件中以下与 Binaryen 相关的声明已弃用：
>
> * `inputFileProperty`
> * `outputFileName`
> * `outputFileProperty`
> * `binaryenArgs`
>
> 请改用按项目配置的 `BinaryenEnvSpec` 扩展。
>
> **弃用过程**
>
> - 2.0.0 使用 Binaryen 声明时发出警告。
> - 2.2.0 将警告升级为错误。
> - 2.5.0 移除已弃用的声明。

### 弃用 `KotlinJsIrTarget` 的公开构造函数 {id=deprecate-public-kotlinjsirtarget-constructor}

> **问题** [KT-86112](https://youtrack.jetbrains.com/issue/KT-86112)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** 公开构造函数 `KotlinJsIrTarget(project: Project, platformType: KotlinPlatformType, isMpp: Boolean)`
> 已弃用。Kotlin Gradle 插件会在内部创建 `KotlinJsIrTarget` 的实例，
> 因此你无须自行创建。
>
> **弃用过程**
>
> - 2.4.20 使用 `KotlinJsIrTarget` 的公开构造函数时发出警告。
> - 2.5.0 将警告升级为错误。

### 弃用接受 `services` 形参的 `resolveRootProject()` 函数 {id=deprecate-resolverootproject-function-with-the-services-parameter}

> **问题** [KT-84740](https://youtrack.jetbrains.com/issue/KT-84740)
>
> **组件** Gradle
>
> **不兼容变更类型** 源码
>
> **摘要** `NpmApiExecution` 接口中有一个 `resolveRootProject()` 函数重载带有未使用的 `services: ServiceRegistry` 形参，
> 该重载现已弃用。迁移时，请改用弃用注解的 `ReplaceWith` 实参所建议的
> `resolveRootProject(logger, nodeJs, packageManagerEnvironment, cliArgs)` 重载。
>
> **弃用过程**
>
> - 2.4.0 使用带有 `services` 形参的 `resolveRootProject()` 时发出警告。
> - 2.5.0 将警告升级为错误。

### 移除不使用构建工具 API 的旧版 Kotlin/JVM 编译模式 {id=remove-the-legacy-mode-for-kotlinjvm-compilation-without-the-build-tools-api}

> **问题** [KT-85434](https://youtrack.jetbrains.com/issue/KT-85434)
>
> **组件** Gradle
>
> **不兼容变更类型** 行为
>
> **摘要** Kotlin Gradle 插件继续迁移到[构建工具 API](build-tools-api.md)，逐步移除
> 调用 Kotlin 编译器的旧方式。该插件现在通过构建工具 API 执行所有 Kotlin/JVM 编译。
> Gradle 属性 `kotlin.compiler.runViaBuildToolsApi` 已不再生效，可从
> `gradle.properties` 文件中移除。此变更应不会对构建产生其他影响。
>
> **弃用过程**
>
> - 2.4.0 发出警告。
> - 2.5.0 移除不使用构建工具 API 的旧版 Kotlin/JVM 编译模式。

### 弃用构建工具 API 编译器实参类的 `contains()` 函数 {id=deprecate-contains-function-in-build-tools-api-compiler-arguments}

> **问题** [KT-85448](https://youtrack.jetbrains.com/issue/KT-85448)
>
> **组件** 构建工具 API
>
> **不兼容变更类型** 源码、行为
>
> **摘要** 在[构建工具 API](build-tools-api.md) 的编译器实参类（如 `JvmCompilerArguments`）上调用
> `contains()` 函数的做法已弃用。自 Kotlin 2.3.20 起，所有编译器实参都有默认值，
> 因此该函数始终返回 `true`，无须检查实参是否存在。
> 迁移时，请移除对该函数的调用。
>
> **弃用过程**
>
> - 2.4.0 使用 `contains()` 函数时发出警告。
> - 2.5.0 将警告升级为错误。

### 禁止向 `applyArgumentStrings()` 和 `applyCommandLineArguments()` 传递不受支持的编译器实参 {id=prohibit-unsupported-compiler-arguments-in-applyargumentstrings-and-applycommandlinearguments}

> **问题** [KT-85439](https://youtrack.jetbrains.com/issue/KT-85439), [KT-85464](https://youtrack.jetbrains.com/issue/KT-85464)
>
> **组件** 构建工具 API
>
> **不兼容变更类型** 行为
>
> **摘要** 构建工具 API 不再允许通过 `applyArgumentStrings()`
> 函数传递某些 Kotlin 编译器实参。用于替换 `applyArgumentStrings()` 的 `applyCommandLineArguments()` 函数也有相同限制。
> 这些实参要么与构建工具 API 自行管理的配置冲突，要么对应
> 构建工具 API 不支持的功能：
>
> * `-Xenable-incremental-compilation`
> * `-Xrepl`
> * `-d`
> * `-expression` 及其缩写 `-e`
> * `-include-runtime`
> * `-Xbuild-file` 及其已弃用的旧名称 `-module`
>
> 将这些实参中的任何一个传递给 `applyArgumentStrings()` 都会导致编译失败。根据编译器版本
> 和实参验证时机的不同，构建工具 API 会抛出 `CompilerArgumentsParseException` 或在
> 执行编译时报告解析错误。此变更仅影响构建工具 API。Kotlin 命令行编译器中
> 仍可使用对应选项。
>
> 迁移步骤如下：
>
> * 将 `-Xenable-incremental-compilation` 替换为配置选项
>   `JvmCompilationOperation.INCREMENTAL_COMPILATION`。
> * 将 `-d` 替换为 `JvmPlatformToolchain.jvmCompilationOperationBuilder()`
>   函数的 `destinationDirectory` 形参。
> * 从 `applyArgumentStrings()` 调用中移除 `-Xrepl`、`-expression`（`-e`）、`-include-runtime` 和 `-Xbuild-file`（`-module`），
>   因为构建工具 API 不支持这些功能。
>
> **弃用过程**
>
> - 2.4.0 将这些实参传递给 `applyArgumentStrings()` 时发出警告。
> - 2.5.0 将警告升级为错误。

### 从 `JvmSnapshotBasedIncrementalCompilationConfiguration` 中移除 `MONOTONOUS_INCREMENTAL_COMPILE_SET_EXPANSION` 选项 {id=remove-monotonous-incremental-compile-set-expansion-option-from-jvmsnapshotbasedincrementalcompilationconfiguration}

> **问题** [KT-88776](https://youtrack.jetbrains.com/issue/KT-88776)
>
> **组件** 构建工具 API
>
> **不兼容变更类型** 源码、行为
>
> **摘要** 实验性选项 `JvmSnapshotBasedIncrementalCompilationConfiguration.MONOTONOUS_INCREMENTAL_COMPILE_SET_EXPANSION`
> 已弃用并移除。请改用 `BaseIncrementalCompilationConfiguration.MONOTONOUS_INCREMENTAL_COMPILE_SET_EXPANSION`。
>
> **弃用过程**
>
> - 2.4.0 使用 `JvmSnapshotBasedIncrementalCompilationConfiguration.MONOTONOUS_INCREMENTAL_COMPILE_SET_EXPANSION` 时发出警告。
> - 2.5.0 移除此选项。

### 弃用 `applyArgumentStrings()` 函数 {id=deprecate-applyargumentstrings-function}

> **问题** [KT-86169](https://youtrack.jetbrains.com/issue/KT-86169)
>
> **组件** 构建工具 API
>
> **不兼容变更类型** 源码
>
> **摘要** 构建工具 API 中的 `applyArgumentStrings()` 函数已弃用，因为
> 它会在没有提示的情况下将先前设置的值重置为默认值，这种行为既不安全，也不符合直觉。
> 请改用新的 `applyCommandLineArguments()` 函数。该函数仅设置显式指定的值，
> 不影响其他选项。
>
> **弃用过程**
>
> - 2.5.0 使用 `applyArgumentStrings()` 函数时发出警告。
