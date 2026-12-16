[//]: # (title: Kotlin 1.3.x 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

大多数语言变更此前已通过版本更新日志或编译器警告等渠道公布。本文汇总了这些变更，供从 Kotlin 1.2 迁移到 Kotlin 1.3 时参考。

## 基本术语 {id=basic-terms}

本文从以下几个方面讨论兼容性。

- *源码兼容性*。如果某项变更使原本能顺利编译（没有错误或警告）的代码无法再通过编译，就破坏了源码兼容性。
- *二进制兼容性*。如果两个二进制构件可以相互替换而不会导致加载或链接错误，就称它们具有二进制兼容性。
- *行为兼容性*。如果同一程序在某项变更前后表现出不同的行为，该变更就破坏了行为兼容性。

以上定义仅适用于纯 Kotlin 代码。
从其他语言（例如 Java）调用 Kotlin 代码时的兼容性问题不在本文讨论范围内。

## 不兼容变更 {id=incompatible-changes}

### 构造函数实参求值与 &lt;clinit&gt; 调用的先后顺序 {id=evaluation-order-of-constructor-arguments-regarding-clinit-call}

> **问题** [KT-19532](https://youtrack.jetbrains.com/issue/KT-19532)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 1.3 更改了构造函数实参求值与类初始化的先后顺序。
>
> **弃用过程**
>
> - 1.3 之前沿用旧行为，详见相关问题。
> - 从 1.3 开始，行为发生变化。
> 可使用 `-Xnormalize-constructor-calls=disable` 临时恢复到 1.3 之前的行为。下一个主版本将移除对此选项的支持。

### 注解构造函数参数上以 getter 为目标的注解缺失 {id=missing-getter-targeted-annotations-on-annotation-constructor-parameters}

> **问题** [KT-25287](https://youtrack.jetbrains.com/issue/KT-25287)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 1.3 会将注解构造函数参数上以 getter 为目标的注解正确写入类文件。
>
> **弃用过程**
>
> - 1.3 之前，此类注解不生效。
> - 从 1.3 开始，此类注解会正确生效并写入生成的代码。

### 类构造函数中的 @get: 注解错误未被报告 {id=missing-errors-in-class-constructor-s-get-annotations}

> **问题** [KT-19628](https://youtrack.jetbrains.com/issue/KT-19628)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 1.3 会正确报告以 getter 为目标的注解中的错误。
>
> **弃用过程**
>
> - 1.2 之前，此类注解中的编译错误不会被报告，错误代码也能通过编译。
> - 1.2.x 中，只有开发工具会报告错误，编译器仍能编译此类代码，且不发出警告。
> - 从 1.3 开始，编译器也会报告错误，拒绝编译错误代码。

### 访问标有 @NotNull 的 Java 类型时的非空断言 {id=nullability-assertions-on-access-to-java-types-annotated-with-notnull}

> **问题** [KT-20830](https://youtrack.jetbrains.com/issue/KT-20830)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 行为
>
> **摘要** 编译器会在更多场合为标有非空注解的 Java 类型生成非空断言，让错误传入 `null` 的代码更早失败。
>
> **弃用过程**
>
> - 1.3 之前，涉及类型推断时，编译器可能遗漏此类断言，导致基于二进制依赖项编译的代码中可能传播 `null`，详见相关问题。
> - 从 1.3 开始，编译器会补上遗漏的断言，使错误传入 `null` 的代码更早失败。
> 可使用 `-XXLanguage:-StrictJavaNullabilityAssertions` 临时恢复到 1.3 之前的行为。下一个主版本将移除对此选项的支持。

### 枚举成员的不安全智能转换 {id=unsound-smartcasts-on-enum-members}

> **问题** [KT-20772](https://youtrack.jetbrains.com/issue/KT-20772)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 对某个枚举项成员的智能转换将只应用于该枚举项。
>
> **弃用过程**
>
> - 1.3 之前，对某个枚举项成员的智能转换可能导致其他枚举项的同名成员发生不安全的智能转换。
> - 从 1.3 开始，智能转换只应用于对应枚举项的成员。
> 可使用 `-XXLanguage:-SoundSmartcastForEnumEntries` 临时恢复旧行为。下一个主版本将移除对此选项的支持。

### 在 getter 中为 val 属性的幕后字段重新赋值 {id=val-backing-field-reassignment-in-getter}

> **问题** [KT-16681](https://youtrack.jetbrains.com/issue/KT-16681)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 现在禁止在 `val` 属性的 getter 中为其幕后字段重新赋值。
>
> **弃用过程**
>
> - 1.2 之前，Kotlin 编译器允许在 `val` 的 getter 中修改其幕后字段。这既违反 Kotlin 的语义，也会生成行为异常的 JVM 字节码，对 `final` 字段重新赋值。
> - 1.2.x 对重新赋值给 `val` 幕后字段的代码发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### 在进入 for 循环前捕获待遍历的数组 {id=array-capturing-before-the-for-loop-where-it-is-iterated}

> **问题** [KT-21354](https://youtrack.jetbrains.com/issue/KT-21354)
>
> **组件** Kotlin/JVM
>
> **不兼容变更类型** 源码
>
> **摘要** 如果 for 循环遍历的是局部变量引用的数组，在循环体中对该变量重新赋值会影响循环执行。这与遍历区间、字符序列和集合等其他容器时的行为不一致。
>
> **弃用过程**
>
> - 1.2 之前，此类代码可以通过编译，但更新局部变量会影响循环执行。
> - 1.2.x 中，如果 for 循环的范围表达式是数组类型的局部变量，且在循环体中对它赋值，就会发出弃用警告。
> - 1.3 更改了这种行为，使其与其他容器一致。

### 枚举项中的嵌套分类器 {id=nested-classifiers-in-enum-entries}

> **问题** [KT-16310](https://youtrack.jetbrains.com/issue/KT-16310)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，禁止在枚举项中嵌套声明分类器（类、对象、接口、注解类和枚举类）。
>
> **弃用过程**
>
> - 1.2 之前，枚举项中的嵌套分类器可以通过编译，但在运行时可能抛出异常。
> - 1.2.x 对这类嵌套分类器发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### 数据类重写 copy {id=data-class-overriding-copy}

> **问题** [KT-19618](https://youtrack.jetbrains.com/issue/KT-19618)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，禁止数据类重写 `copy()`。
>
> **弃用过程**
>
> - 1.2 之前，重写 `copy()` 的数据类可以通过编译，但可能在运行时失败或表现异常。
> - 1.2.x 对重写 `copy()` 的数据类发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### 继承 Throwable 且捕获外部类泛型参数的内部类 {id=inner-classes-inheriting-throwable-that-capture-generic-parameters-from-the-outer-class}

> **问题** [KT-17981](https://youtrack.jetbrains.com/issue/KT-17981)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，内部类不得继承 `Throwable`。
>
> **弃用过程**
>
> - 1.2 之前，继承 `Throwable` 的内部类可以通过编译。如果这样的内部类捕获了泛型参数，某些特殊写法可能导致运行时失败。
> - 1.2.x 对继承 `Throwable` 的内部类发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### 含伴生对象的复杂类层次结构的可见性规则 {id=visibility-rules-regarding-complex-class-hierarchies-with-companion-objects}

> **问题** [KT-21515](https://youtrack.jetbrains.com/issue/KT-21515), [KT-25333](https://youtrack.jetbrains.com/issue/KT-25333)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，在涉及伴生对象和嵌套分类器的复杂类层次结构中，通过短名称访问声明的可见性规则更加严格。
>
> **弃用过程**
>
> - 1.2 之前使用旧的可见性规则，详见相关问题。
> - 1.2.x 对即将无法访问的短名称发出弃用警告。开发工具提供自动补全限定名的迁移建议。
> - 从 1.3 开始，将弃用警告升级为错误。请改用完全限定名或显式导入。

### 向注解的可变参数传入非常量 {id=non-constant-vararg-annotation-parameters}

> **问题** [KT-23153](https://youtrack.jetbrains.com/issue/KT-23153)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，禁止向注解的可变参数传入非常量值。
>
> **弃用过程**
>
> - 1.2 之前，编译器允许向注解的可变参数传入非常量值，但在生成字节码时会丢弃该值，导致行为难以预料。
> - 1.2.x 对此类代码发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### 局部注解类 {id=local-annotation-classes}

> **问题** [KT-23277](https://youtrack.jetbrains.com/issue/KT-23277)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，不再支持局部注解类。
>
> **弃用过程**
>
> - 1.2 之前，局部注解类可以通过编译。
> - 1.2.x 对局部注解类发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### 对局部委托属性进行智能转换 {id=smartcasts-on-local-delegated-properties}

> **问题** [KT-22517](https://youtrack.jetbrains.com/issue/KT-22517)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，禁止对局部委托属性进行智能转换。
>
> **弃用过程**
>
> - 1.2 之前，编译器允许这种智能转换。当委托行为异常时，转换可能不安全。
> - 1.2.x 弃用这种智能转换，并发出编译器警告。
> - 从 1.3 开始，将警告升级为错误。

### mod 运算符约定 {id=mod-operator-convention}

> **问题** [KT-24197](https://youtrack.jetbrains.com/issue/KT-24197)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，禁止声明 `mod` 运算符，也禁止解析为此类声明的调用。
>
> **弃用过程**
>
> - 1.1.x 和 1.2.x 对 `operator mod` 声明以及解析为该声明的调用发出警告。
> - 1.3.x 将警告升级为错误，但仍允许将调用解析为 `operator mod` 声明。
> - 1.4.x 不再将调用解析为 `operator mod` 声明。

### 以具名方式向可变参数传入单个元素 {id=passing-single-element-to-vararg-in-named-form}

> **问题** [KT-20588](https://youtrack.jetbrains.com/issue/KT-20588), [KT-20589](https://youtrack.jetbrains.com/issue/KT-20589)。另见 [KT-20171](https://youtrack.jetbrains.com/issue/KT-20171)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 在 Kotlin 1.3 中，以具名方式向可变参数传入单个元素的写法已弃用。请改为构造数组后使用展开运算符。
>
> **弃用过程**
>
> - 1.2 之前，这种写法可以通过编译，传入的值会被视为数组中的*单个*元素，因此传入数组时的行为可能出乎意料。
> - 1.2.x 对这种写法发出弃用警告，建议改为构造数组后将其展开。
> - 1.3.x 将警告升级为错误。
> - 从 1.4 开始，更改以具名方式传入单个元素的语义，传入数组等同于传入展开后的数组。

### 以 EXPRESSION 为目标的注解的保留策略 {id=retention-of-annotations-with-target-expression}

> **问题** [KT-13762](https://youtrack.jetbrains.com/issue/KT-13762)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，以 `EXPRESSION` 为目标的注解只允许使用 `SOURCE` 保留策略。
>
> **弃用过程**
>
> - 1.2 之前，允许以 `EXPRESSION` 为目标的注解使用 `SOURCE` 以外的保留策略，但会在使用处静默忽略它们。
> - 1.2.x 对此类注解声明发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### 不应将以 PARAMETER 为目标的注解应用于参数类型 {id=annotations-with-target-parameter-shouldn-t-be-applicable-to-parameter-s-type}

> **问题** [KT-9580](https://youtrack.jetbrains.com/issue/KT-9580)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要** 从 Kotlin 1.3 开始，将以 `PARAMETER` 为目标的注解应用于参数类型时，编译器会正确报告注解目标错误。
>
> **弃用过程**
>
> - 1.2 之前，此类代码可以通过编译，但注解会被静默忽略，不会写入字节码。
> - 1.2.x 对此类用法发出弃用警告。
> - 从 1.3 开始，将警告升级为错误。

### Array.copyOfRange 在索引越界时抛出异常，不再扩充返回的数组 {id=arraycopyofrange-throws-an-exception-when-indices-are-out-of-bounds-instead-of-enlarging-the-returned-array}

> **问题** [KT-19489](https://youtrack.jetbrains.com/issue/KT-19489)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.3 开始，`Array.copyOfRange` 会检查复制区间的上界（不包含该位置）`toIndex` 是否超过数组大小。若超出，则抛出 `IllegalArgumentException`。
>
> **弃用过程**
>
> - 1.3 之前，如果调用 `Array.copyOfRange` 时 `toIndex` 超过数组大小，会用 `null` 填充区间中缺失的元素，破坏 Kotlin 类型系统的可靠性。
> - 从 1.3 开始，检查 `toIndex` 是否越界，越界时抛出异常。

### 禁止创建以 Int.MIN_VALUE 或 Long.MIN_VALUE 为步长的整数数列 {id=progressions-of-ints-and-longs-with-a-step-of-intmin-value-and-longmin-value-are-outlawed-and-won-t-be-allowed-to-be-instantiated}

> **问题** [KT-17176](https://youtrack.jetbrains.com/issue/KT-17176)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.3 开始，禁止将整数数列的步长设为对应整数类型（`Long` 或 `Int`）的最小负值。例如，调用 `IntProgression.fromClosedRange(0, 1, step = Int.MIN_VALUE)` 会抛出 `IllegalArgumentException`。
>
> **弃用过程**
>
> - 1.3 之前，可以创建步长为 `Int.MIN_VALUE` 的 `IntProgression`。上例会产生两个值 `[0, -2147483648]`，这一结果难以预料。
> - 从 1.3 开始，如果步长为对应整数类型的最小负值，就会抛出 `IllegalArgumentException`。

### 对超长序列执行操作时检查索引溢出 {id=check-for-index-overflow-in-operations-on-very-long-sequences}

> **问题** [KT-16097](https://youtrack.jetbrains.com/issue/KT-16097)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.3 开始，`index`、`count` 等方法会检查超长序列引起的溢出。受影响方法的完整列表见相关问题。
>
> **弃用过程**
>
> - 1.3 之前，对超长序列调用这些方法可能因整数溢出而产生负数结果。
> - 从 1.3 开始，这些方法会检测溢出并立即抛出异常。

### 统一各平台按能匹配空串的正则表达式拆分字符串的行为 {id=unify-split-by-an-empty-match-regex-result-across-the-platforms}

> **问题** [KT-21049](https://youtrack.jetbrains.com/issue/KT-21049)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 行为
>
> **摘要** 从 Kotlin 1.3 开始，所有平台在使用可匹配空串的正则表达式调用 `split` 时的行为保持一致。
>
> **弃用过程**
>
> - 1.3 之前，JS、JRE 6、JRE 7 上此类调用的行为与 JRE 8 及更高版本不同。
> - 从 1.3 开始，统一各平台的行为。

### 停止提供编译器发行包中已弃用的构件 {id=discontinued-deprecated-artifacts-in-the-compiler-distribution}

> **问题** [KT-23799](https://youtrack.jetbrains.com/issue/KT-23799)
>
> **组件** 其他
>
> **不兼容变更类型** 二进制
>
> **摘要** Kotlin 1.3 停止提供以下已弃用的二进制构件。
> - 将 `kotlin-runtime` 替换为 `kotlin-stdlib`。
> - 将 `kotlin-stdlib-jre7/8` 替换为 `kotlin-stdlib-jdk7/8`。
> - 将编译器发行包中的 `kotlin-jslib` 替换为 `kotlin-stdlib-js`。
>
> **弃用过程**
>
> - 1.2.x 将这些构件标记为已弃用，编译器会在使用时发出警告。
> - 从 1.3 开始，停止提供这些构件。

### 标准库中的注解 {id=annotations-in-stdlib}

> **问题** [KT-21784](https://youtrack.jetbrains.com/issue/KT-21784)
>
> **组件** kotlin-stdlib (JVM)
>
> **不兼容变更类型** 二进制
>
> **摘要** Kotlin 1.3 将 `org.jetbrains.annotations` 包中的注解从标准库移至随编译器分发的独立构件 `annotations-13.0.jar` 和 `mutability-annotations-compat.jar`。
>
> **弃用过程**
>
> - 1.3 之前，注解随标准库构件一起分发。
> - 从 1.3 开始，注解通过独立构件分发。
