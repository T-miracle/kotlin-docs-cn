[//]: # (title: 无符号整数类型（Unsigned integer types）)

除了[整数类型](numbers.md#整数类型)之外，Kotlin 还提供了以下用于无符号整数的类型：

| 类型       | 大小（位） | 最小值 | 最大值                                             |
|----------|-------|-----|-------------------------------------------------|
| `UByte`  | 8     | 0   | 255                                             |
| `UShort` | 16    | 0   | 65,535                                          |
| `UInt`   | 32    | 0   | 4,294,967,295 (2<sup>32</sup> - 1)              |
| `ULong`  | 64    | 0   | 18,446,744,073,709,551,615 (2<sup>64</sup> - 1) |

无符号类型支持大多数有符号类型的操作。

> 无符号整数类型通过[内联类](inline-classes.md)实现。每个类只有一个用于存储值的属性，其类型是位宽相同的有符号整数类型。
> 在有符号和无符号整数类型之间切换时，请检查所有相关的函数调用和运算，确保它们支持新类型。
>

{style="note"}

## 无符号数组和区间

> 无符号数组及其操作处于 [Beta 阶段](components-stability.md)，随时可能发生不兼容的变更。使用前需要显式选择加入，具体方式见下文。
>

{style="warning"}

每种无符号整数类型都有对应的数组类型。

* `UByteArray`：无符号字节数组。
* `UShortArray`：无符号短整型数组。
* `UIntArray`：无符号整型数组。
* `ULongArray`：无符号长整型数组。

与有符号整数数组一样，这些数组提供了与 `Array` 类似的 API，同时避免了元素装箱的开销。

使用无符号数组时，编译器会警告你这项功能尚未稳定。你可以根据是否希望调用方也显式接受风险，选择以下方式之一。

* 在使用处添加 `@OptIn(ExperimentalUnsignedTypes::class)`，表示你接受这项实验性 API 的风险。
* 在自己的 API 声明上添加 `@ExperimentalUnsignedTypes`，将选择加入的要求传递给调用方。

依赖无符号数组的 API 可能会受到后续变更的影响。详见[选择加入要求](opt-in-requirements.md)。

`UInt` 和 `ULong` 分别通过 `UIntRange`、`ULongRange` 表示区间，通过 `UIntProgression`、`ULongProgression` 表示数列。与无符号整数类型一样，这些[区间和数列](ranges.md)类已经稳定。

## 无符号整数字面量 {id=无符号整数字面常量}

为了使无符号整数更易于使用，你可以为整数字面量添加后缀来指定特定的无符号类型（类似于 `F` 表示 `Float` 或 `L` 表示 `Long`）：

* `u` 和 `U` 表示无符号字面量，但不指定具体类型。
  如果没有提供预期类型，编译器会根据字面量的大小选择 `UInt` 或 `ULong`：

    ```kotlin
    val b: UByte = 1u  // UByte，提供了预期类型
    val s: UShort = 1u // UShort，提供了预期类型
    val l: ULong = 1u  // ULong，提供了预期类型

    val a1 = 42u // UInt：未提供预期类型，值在 UInt 的范围内
    val a2 = 0xFFFF_FFFF_FFFFu // ULong：未提供预期类型，值超出 UInt 范围
    ```

* `uL` 和 `UL` 显式指定字面量为无符号长整型：

    ```kotlin
    val a = 1UL // ULong，即使未提供预期类型且值在 UInt 的范围内
    ```

## 使用案例

无符号整数可以用全部位来表示非负数。例如，用 32 位 `AARRGGBB` 格式表示颜色时，有些十六进制值超出了 `Int` 的正数范围，却可以用 `UInt` 表示。

```kotlin
data class Color(val representation: UInt)

val yellow = Color(0xFFCC00CCu)
```

你也可以直接用无符号整数字面量初始化无符号字节数组，无需对每个字面量显式调用 `toByte()`。

```kotlin
val byteOrderMarkUtf8 = ubyteArrayOf(0xEFu, 0xBBu, 0xBFu)
```

无符号整数还适用于与原生 API 互操作。将原生声明映射到 Kotlin 时，签名中的无符号整数会保留其无符号语义。

### 非目标 {id=non-goals}

即使业务逻辑要求某个值非负，也不一定适合使用无符号整数。例如，集合大小和索引通常仍使用有符号整数，主要有两个原因。

* 有符号整数有助于发现意外溢出，也可以用负值表示特殊情况。例如，空列表的 [`List.lastIndex`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/last-index.html) 为 `-1`。
* 无符号整数不能被视为有符号整数的范围限定版本，因为它们的值范围不是有符号整数范围的子集。有符号整数和无符号整数都不是彼此的子类型。
