[//]: # (title: 布尔值（Booleans）)
<web-summary>了解如何在 Kotlin 中声明布尔变量、使用逻辑运算符，以及在条件中使用布尔值。</web-summary>

<show-structure depth="1"/>

[`Boolean`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-boolean/) 类型表示两个逻辑值：`true` 和 `false`。

如果函数要回答“是或否”的问题，可以让它返回 `Boolean` 值。你也可以在 `while`、`if` 和 `when` 的条件中使用布尔值。


## 声明 `Boolean` 变量 {id="declare-a-boolean-variable"}

声明 `Boolean` 变量时，可以用 `true` 或 `false` 初始化变量。

你可以显式指定 `Boolean` 类型，也可以让 Kotlin 根据初始值推断类型：

```kotlin
val isTrue: Boolean = true
val isFalse = false // Kotlin infers Boolean
```

如果值可能为 `null`，请使用 `Boolean?`：

```kotlin
val isEnabled: Boolean? = null
```

> 不能将整数赋给 `Boolean` 变量。
> 在 Kotlin 中，`0` 和 `1` 都不是 `Boolean` 值。
>
{style="note"}

## 获取 `Boolean` 值 {id="produce-boolean-values"}

比较表达式和函数都可以产生 `Boolean` 值：

```kotlin
fun main() {
//sampleStart
    val number = 10
    val isPositive = number > 0
    println(isPositive)
    // true

    val language = "Kotlin"
    val isEmpty = language.isEmpty()
    println(isEmpty)
    // false
//sampleEnd
}
```
{kotlin-runnable="true"}

你还可以在条件和其他表达式中使用这些结果：

```kotlin
fun main() {
//sampleStart
    val number = 10
    val isPositive = number > 0 // true

    if (isPositive) {
        println("The number is positive.")
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

## `Boolean` 运算 {id="boolean-operations"}

Kotlin 提供了用于处理 `Boolean` 值的运算符和中缀函数。
你可以用它们对单个 `Boolean` 值取反，也可以将多个 `Boolean` 值组合成一个结果。

### 逻辑非（NOT） {id="negation-not"}

逻辑非运算符会将 `Boolean` 值取反。

要执行逻辑非运算，请将 `!` 放在 `Boolean` 值前：


```kotlin
val isOn = true
val isOff = !isOn // isOff is false
```

### 逻辑与（AND） {id="logical-and"}

只有当两个操作数都为 `true` 时，逻辑与运算符才返回 `true`。

要执行逻辑与运算，请在两个操作数之间写上 `&&`：

```kotlin
val a = false && false // false
val b = false && true // false
val c = true && false // false
val d = true && true  // true
```

> 如果第一个操作数为 `false`，`&&` 就会跳过第二个操作数的求值。
> 如果需要对两个操作数都求值，请使用 `and` [中缀函数](functions.md#infix-notation)。
>
{style="note"}

### 逻辑或（OR） {id="logical-or"}

只要有一个操作数为 `true`，逻辑或运算符就返回 `true`。

要执行逻辑或运算，请在两个操作数之间写上 `||`：

```kotlin
val a = false || false // false
val b = false || true  // true
val c = true || false  // true
val d = true || true   // true
```

> 如果第一个操作数为 `true`，`||` 就会跳过第二个操作数的求值。
> 如果需要对两个操作数都求值，请使用 `or` [中缀函数](functions.md#infix-notation)。
>
{style="note"}

### 异或（XOR） {id="exclusive-or-xor"}

当两个操作数的值不同时，异或（XOR）运算返回 `true`。

要执行异或运算，请在两个操作数之间写上 `xor`：

```kotlin
val a = false xor false // false
val b = false xor true  // true
val c = true xor false  // true
val d = true xor true   // false
```

> `xor` 是[中缀函数](functions.md#infix-notation)，不是运算符。
>
> 有关 `Boolean` 函数的更多信息，请参阅 [API 参考](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-boolean/)。
>
{style="note"}

## 运算符优先级 {id="operator-precedence"}

如果表达式中包含多种逻辑运算，且没有用括号指定运算顺序，Kotlin 就会根据优先级规则确定运算顺序。优先级高的运算先执行。

本节介绍的 `Boolean` 运算按优先级从高到低排列如下：

1. `!`
2. `xor`（以及其他中缀函数）
3. `&&`
4. `||`

在下面的示例中，`&&` 的优先级高于 `||`：

```kotlin
fun main() {
//sampleStart
    val result = true || false && false
    println(result)
    // true
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}

可以用括号明确指定运算顺序：

```kotlin
fun main() {
//sampleStart
    val result = (true || false) && false
    println(result)
    // false
//sampleEnd
}
```
{kotlin-runnable="true" validate="false"}


## 在条件中使用 `Boolean` {id="boolean-in-conditions"}

[`if`](control-flow.md#if-expression)、[`when`](control-flow.md#when-expressions-and-statements) 和 [`while`](control-flow.md#while-loops) 根据 `Boolean` 表达式的求值结果控制程序流程。

### `if` 表达式 {id="if-expressions"}

```kotlin
fun main() {
//sampleStart
    val number = 4
    val isEven = number % 2 == 0

    // Condition already has the `Boolean` type
    // You do not need to compare it to `true` or `false`
    if (isEven) {
        println("The number is even.")
    } else {
        println("The number is odd.")
    }
//sampleEnd
}
```
{kotlin-runnable="true"}


### `when` 表达式 {id="when-expressions"}

```kotlin
fun main() {
//sampleStart
    val number = 3

    when {
        number > 0 -> println("The number is positive.")
        number < 0 -> println("The number is negative.")
        else -> println("The number is zero.")
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

### `while` 循环 {id="while-loops"}

```kotlin
fun main() {
//sampleStart
    var isCalculating = true

    while (isCalculating) {
        println("Calculating...")
        isCalculating = false
    }
//sampleEnd
}
```
{kotlin-runnable="true"}
