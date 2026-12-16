[//]: # (title: 运算符重载)

Kotlin 允许你为自己的类型重载一组预定义的运算符。运算符的符号（如 `+` 或 `*`）和优先级由语言规定。要为某个类型实现运算符，请按约定的名称定义[成员函数](functions.md#成员函数)或[扩展函数](extensions.md)。

在相应的函数声明前加上 `operator` 修饰符，即可重载运算符。

```kotlin
interface IndexedContainer {
    operator fun get(index: Int)
}
```

重写已有的运算符函数时，可以省略 `operator`。

```kotlin
class OrdersList: IndexedContainer {
    override fun get(index: Int) { /*...*/ }   
}
```

## 一元运算符 {id=unary-operations}

### 一元前缀运算符 {id=unary-prefix-operators}

| 表达式  | 转换为              |
|------|------------------|
| `+a` | `a.unaryPlus()`  |
| `-a` | `a.unaryMinus()` |
| `!a` | `a.not()`        |

以 `+a` 为例，编译器会按以下步骤解析表中的表达式。

- 确定 `a` 的类型，假设为 `T`。
- 为类型为 `T` 的接收者查找不带参数且标有 `operator` 的 `unaryPlus()` 成员函数或扩展函数。
- 如果找不到适用的函数，或无法唯一确定要调用的函数，编译器就会报错。
- 如果函数存在且其返回类型为 `R`，则表达式 `+a` 的类型为 `R`。

> 编译器会针对[基本类型](types-overview.md)优化这些运算及其他运算，避免额外的函数调用开销。
>
{style="note"}

以下是重载一元减号运算符的示例：

```kotlin
data class Point(val x: Int, val y: Int)

operator fun Point.unaryMinus() = Point(-x, -y)

val point = Point(10, 20)

fun main() {
   println(-point)  // 输出 "Point(x=-10, y=-20)"
}
```

{kotlin-runnable="true"}

### 自增和自减运算符 {id=increments-and-decrements}

| 表达式   | 转换为              |
|-------|------------------|
| `a++` | 调用 `a.inc()` 并重新赋值，详见下文 |
| `a--` | 调用 `a.dec()` 并重新赋值，详见下文 |

`inc()` 和 `dec()` 必须返回一个新值，供 `++` 或 `--` 赋回原变量。它们不应直接修改接收者对象。

编译器按以下步骤解析**后缀**形式的运算符（以 `a++` 为例）。

- 确定 `a` 的类型，假设为 `T`。
- 查找具有 `operator` 修饰符且没有参数的 `inc()` 函数，适用于类型为 `T` 的接收者。
- 检查函数的返回类型是否是 `T` 的子类型。

计算表达式的效果如下：

- 将 `a` 的原值保存在临时变量 `a0` 中。
- 将 `a0.inc()` 的结果赋给 `a`。
- 将 `a0` 作为表达式的结果返回。

`a--` 的处理方式相同，只需将 `inc()` 换成 `dec()`。

**前缀**形式 `++a` 和 `--a` 的解析规则相同，但表达式的结果是更新后的值。以 `++a` 为例：

- 将 `a.inc()` 的结果赋给 `a`。
- 将 `a` 的新值作为表达式的结果返回。

## 二元运算符 {id=binary-operations}

### 算术运算符 {id=arithmetic-operators}

| 表达式     | 转换为               |
|---------|-------------------|
| `a + b` | `a.plus(b)`       |
| `a - b` | `a.minus(b)`      |
| `a * b` | `a.times(b)`      |
| `a / b` | `a.div(b)`        |
| `a % b` | `a.rem(b)`        |
| `a..b`  | `a.rangeTo(b)`    |
| `a..<b` | `a.rangeUntil(b)` |

对于上表中的运算，编译器会将左列的表达式直接解析为右列的函数调用。

下面的 `Counter` 类从指定值开始计数，通过重载 `+` 运算符来增加计数。

```kotlin
data class Counter(val dayIndex: Int) {
    operator fun plus(increment: Int): Counter {
        return Counter(dayIndex + increment)
    }
}
```

### `in` 运算符 {id=in-operator}

| 表达式       | 转换为              |
|-----------|------------------|
| `a in b`  | `b.contains(a)`  |
| `a !in b` | `!b.contains(a)` |

对于 `in` 和 `!in`，右操作数是 `contains()` 的接收者，左操作数作为实参传入。

### 索引访问运算符 {id=indexed-access-operator}

| 表达式 | 转换为 |
|-------------------------|---------------------------|
| `a[i]`                  | `a.get(i)`                |
| `a[i, j]`               | `a.get(i, j)`             |
| `a[i_1, ...,  i_n]`     | `a.get(i_1, ...,  i_n)`   |
| `a[i] = b`              | `a.set(i, b)`             |
| `a[i, j] = b`           | `a.set(i, j, b)`          |
| `a[i_1, ...,  i_n] = b` | `a.set(i_1, ..., i_n, b)` |

通过方括号读取元素时，编译器会将各个索引传给 `get()`。写入元素时，编译器会将索引和待写入的值依次传给 `set()`。

### 调用运算符 {id=invoke-operator}

| 表达式 | 转换为 |
|---------------------|----------------------------|
| `a()`               | `a.invoke()`               |
| `a(i)`              | `a.invoke(i)`              |
| `a(i, j)`           | `a.invoke(i, j)`           |
| `a(i_1, ...,  i_n)` | `a.invoke(i_1, ...,  i_n)` |

在对象后加上圆括号，相当于调用该对象的 `invoke()`，括号内的实参会依次传给这个函数。

### 复合赋值运算符 {id=augmented-assignments}

| 表达式      | 转换为                |
|----------|--------------------|
| `a += b` | `a.plusAssign(b)`  |
| `a -= b` | `a.minusAssign(b)` |
| `a *= b` | `a.timesAssign(b)` |
| `a /= b` | `a.divAssign(b)`   |
| `a %= b` | `a.remAssign(b)`   |

以 `a += b` 为例，编译器按以下步骤解析复合赋值。

- 如果存在适用的 `plusAssign()` 函数：
  - 如果相应的二元运算符函数 `plus()` 也适用，且 `a` 可以重新赋值、`plus()` 的返回类型是 `a` 的类型的子类型，则两种解释都成立，编译器会报告歧义。
  - 检查 `plusAssign()` 的返回类型是否为 `Unit`，否则报错。
    - 生成 `a.plusAssign(b)` 的代码。
- 如果没有适用的 `plusAssign()`，则尝试生成 `a = a + b` 对应的代码，并检查 `a + b` 的结果是否能赋给 `a`。

> Kotlin 中的赋值操作 **不是** 表达式。
>
{style="note"}

### 相等性和不等性运算符 {id=equality-and-inequality-operators}

| 表达式      | 转换为                               |
|----------|-----------------------------------|
| `a == b` | `a?.equals(b) ?: (b === null)`    |
| `a != b` | `!(a?.equals(b) ?: (b === null))` |

这两个运算符只使用 [`equals(other: Any?): Boolean`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-any/equals.html) 这一签名的函数。你可以重写它，自定义相等性判断。其他同名函数（例如 `equals(other: Foo)`）不会参与此判断。

对于 `==` 表达式，除直接与 `null` 比较和两个操作数的静态类型均为浮点类型的情况外，Kotlin 通常会调用 `equals()`。直接与 `null` 比较时使用 `===`。比较两个静态类型已知的非空浮点值时，按数值比较。

> 判断引用是否相同的 `===` 和 `!==` 不能重载，因此没有对应的运算符函数。
>
{style="note"}

### 比较运算符 {id=comparison-operators}

| 表达式      | 转换为                   |
|----------|-----------------------|
| `a > b`  | `a.compareTo(b) > 0`  |
| `a < b`  | `a.compareTo(b) < 0`  |
| `a >= b` | `a.compareTo(b) >= 0` |
| `a <= b` | `a.compareTo(b) <= 0` |

这些比较运算都会调用 `compareTo()`，再将返回的 `Int` 值与零比较。

### 属性委托运算符 {id=property-delegation-operators}

有关 `provideDelegate`、`getValue` 和 `setValue` 运算符函数的详细说明，请参阅[委托属性](delegated-properties.md)。

## 命名函数的中缀调用 {id=infix-calls-for-named-functions}

你可以通过[中缀函数调用](functions.md#infix-notation)模拟自定义的中缀运算。
