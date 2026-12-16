[//]: # (title: Kotlin 与 Java 的比较)

## Kotlin 如何解决 Java 中的一些常见问题 {id=some-java-issues-addressed-in-kotlin}

Kotlin 通过以下设计解决 Java 开发中常见的一些问题：

* 通过[类型系统控制空引用](null-safety.md)。
* 不允许直接使用 Java 泛型的[原始类型（raw type）](java-interop.md#java-generics-in-kotlin)。
* Kotlin 的[数组类型具有不变性](arrays.md)，例如 `Array<String>` 不是 `Array<Any>` 的子类型。
* 内置[函数类型](lambdas.md#function-types)，无需依赖 Java 的单一抽象方法（SAM）转换来表示函数。
* 借助[使用处型变](generics.md#use-site-variance-type-projections)，无需通配符。
* 没有受检[异常](exceptions.md)。
* [区分只读集合与可变集合](collections-overview.md)。
* 提供[性能更好、使用更方便的 `Enum.values()` 替代方案](enum-classes.md#find-enum-constants)。

## Java 中有而 Kotlin 中没有的特性 {id=what-java-has-that-kotlin-does-not}

* [受检异常](exceptions.md)
* 独立于类的[基本类型（primitive type）](types-overview.md)。Kotlin 编译器会尽量在字节码中使用 JVM 原始类型，但在 Kotlin 源码中不能显式指定这种表示形式。
* [静态成员](classes.md)。Kotlin 提供了[伴生对象](object-declarations.md#companion-objects)、[顶层函数](functions.md)、[扩展函数](extensions.md#extension-functions)和 [`@JvmStatic`](java-to-kotlin-interop.md#static-methods)。
* [通配符类型](generics.md)。Kotlin 改用[声明处型变](generics.md#declaration-site-variance)和[类型投影](generics.md#type-projections)。
* [三元运算符 `a ? b : c`](control-flow.md#if-expression)。Kotlin 使用 [`if` 表达式](control-flow.md#if-expression)。
* [记录类](https://openjdk.org/jeps/395)
* [包私有可见性](visibility-modifiers.md)。

> Kotlin 没有与 Java 相同的模式匹配语法，但 [Kotlin 的智能转换](typecasts.md#smart-casts)可以实现类似 [Java 模式匹配](https://openjdk.org/projects/amber/design-notes/patterns/pattern-matching-for-java)的效果。
>
> 详情请观看 [Kotlin by JetBrains 官方频道的这段视频](https://www.youtube.com/watch?v=yJDoa42X-wQ)。
>
{style="note"}

## Kotlin 中有而 Java 中没有的特性 {id=what-kotlin-has-that-java-does-not}

* 结合使用 [Lambda 表达式](lambdas.md)和[内联函数](inline-functions.md)，构建高效的自定义控制结构
* [扩展函数](extensions.md)
* [空安全](null-safety.md)
* [字符串模板](strings.md)
* [属性](properties.md)
* [主构造函数](classes.md)
* [语言内置的委托机制](delegation.md)
* [变量和属性的类型推断](types-overview.md)（**Java 10** 引入了[局部变量类型推断](https://openjdk.org/jeps/286)）
* [单例](object-declarations.md)
* [声明处型变和类型投影](generics.md)
* [区间表达式](ranges.md)
* [运算符重载](operator-overloading.md)
* [伴生对象](classes.md#companion-objects)
* [数据类](data-classes.md)
* [协程](coroutines-overview.md)
* [顶层函数](functions.md)
* [带默认值的参数](functions.md#parameters-with-default-values)
* [具名实参](functions.md#named-arguments)
* [中缀函数](functions.md#infix-notation)
* [`expect` 和 `actual` 声明](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)
* [显式 API 模式](whatsnew14.md#explicit-api-mode-for-library-authors)以及[更精细地控制对外公开的 API](opt-in-requirements.md)的能力

> Java 没有智能转换，但[模式匹配](https://openjdk.org/projects/amber/design-notes/patterns/pattern-matching-for-java)可以实现类似 [Kotlin 智能转换](typecasts.md#smart-casts)的效果。
>
> 详情请观看 [Kotlin by JetBrains 官方频道的这段视频](https://www.youtube.com/watch?v=yJDoa42X-wQ)。
>
{style="note"}

## 下一步 {id=whats-next}

对比 Java 和 Kotlin 完成常见任务的方式：
* [处理字符串](java-to-kotlin-idioms-strings.md)。
* [操作集合](java-to-kotlin-collections-guide.md)。
* [处理可空性](java-to-kotlin-nullability-guide.md)。
