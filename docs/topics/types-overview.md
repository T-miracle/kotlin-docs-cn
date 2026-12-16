[//]: # (title: 类型概览)

在 Kotlin 中，你可以像使用对象一样使用任何类型的值，调用它的成员函数或访问它的属性。为了提高效率，数字、字符和布尔值等在运行时可以用原始值表示。在 Kotlin 代码中，你仍然可以像使用普通类的实例一样使用它们。

## 基本类型 {id=basic-types}

| 类别 | 基本类型 | 表示的值 |
|---|---|---|
| [有符号整数](numbers.md#整数类型) | `Byte`、`Short`、`Int`、`Long` | 正整数、负整数和零 |
| [无符号整数](unsigned-integer-types.md) | `UByte`、`UShort`、`UInt`、`ULong` | 非负整数 |
| [浮点数](numbers.md#floating-point-types) | `Float`、`Double` | 可以带小数部分的数 |
| [布尔值](booleans.md) | `Boolean` | 逻辑值 `true` 和 `false` |
| [字符](characters.md) | `Char` | 一个 UTF-16 代码单元 |
| [字符串](strings.md) | `String` | 字符序列 |
| [数组](arrays.md) | `Array<T>` 及各种原始类型数组 | 长度固定的元素序列 |

> 默认情况下，上述类型都不可为空。要允许变量的值为 `null`，请在类型名后加上 `?`，例如 `String?`。详见[空安全](null-safety.md#nullable-types-and-non-nullable-types)。
>
{style="note"}

你还可以在 Kotlin API 参考中了解以下类型。

* [`Any`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-any/) 是 Kotlin 类层次结构的根。
* [`Nothing`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-nothing.html) 没有任何值。
* [`Unit`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-unit/) 只有一个值，也叫 `Unit`。如果函数使用块体且没有显式声明返回类型，编译器就会将其返回类型推断为 `Unit`。详见[返回 Unit 的函数](functions.md#返回Unit的函数)。

## 不可直接表示的类型 {id=non-denotable-types}

有些类型无法用 Kotlin 源代码直接写出，称为不可直接表示的类型（non-denotable types）。编译器在内部使用这些类型来表达比源码语法所允许的更精确的类型信息，例如在与其他语言互操作时。

虽然你无法自行声明这些类型，但可能会在编译器诊断信息、IDE 提示或类型推断结果中看到它们。以下章节介绍了几种常见的情况。

* [平台类型](java-interop.md#null-safety-and-platform-types)
* [交集类型](typecasts.md#intersection-types)
* [整数字面量类型](numbers.md#integer-literal-types)
* [捕获类型](generics.md#captured-types)
* [Kotlin 语言规范中的类型系统](https://kotlinlang.org/spec/type-system.html)

> [了解如何在 Kotlin 中检查和转换类型](typecasts.md)。
>
{style="tip"}
