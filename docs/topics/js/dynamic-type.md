[//]: # (title: 动态类型)

> 以 JVM 为目标平台的代码不支持动态类型。
>
{style="note"}

Kotlin 是一门静态类型语言，但也需要与无类型或弱类型环境（例如 JavaScript 生态系统）互操作。为此，Kotlin 提供了 `dynamic` 类型。

```kotlin
val dyn: dynamic = ...
```

对于 `dynamic` 类型的值，Kotlin 基本上会跳过类型检查。

- 可以将 `dynamic` 类型的值赋给任意变量，也可以将它作为任意类型的实参传递。
- 可以将任意值赋给 `dynamic` 类型的变量，也可以将任意值传给形参类型为 `dynamic` 的函数。
- 对 `dynamic` 类型的值不进行 `null` 检查。

`dynamic` 的特别之处在于，可以访问变量上的**任意**属性，也可以用任意实参调用其上的任意函数。

```kotlin
dyn.whatever(1, "foo", dyn) // 'whatever' is not defined anywhere
dyn.whatever(*arrayOf(1, 2, 3))
```

在 JavaScript 平台上，这段代码会按原样编译。例如，Kotlin 中的 `dyn.whatever(1)` 在生成的 JavaScript 代码中仍是 `dyn.whatever(1)`。

在 `dynamic` 类型的值上调用由 Kotlin 编写的函数时，需要注意 Kotlin/JS 编译器会进行名称修饰。你可能需要使用 [`@JsName` 注解](js-to-kotlin-interop.md#jsname-annotation)为要调用的函数指定明确的名称。

动态调用的返回类型始终为 `dynamic`，因此可以自由地链式调用。

```kotlin
dyn.foo().bar.baz()
```

将 Lambda 表达式传给动态调用时，它的所有参数默认都是 `dynamic` 类型。

```kotlin
dyn.foo {
    x -> x.bar() // x is dynamic
}
```

使用 `dynamic` 类型值的表达式会直接按原样转换为 JavaScript，不采用 Kotlin 的运算符约定。支持以下运算符。

* 二元运算符：`+`、`-`、`*`、`/`、`%`、`>`、`<`、`>=`、`<=`、`==`、`!=`、`===`、`!==`、`&&`、`||`
* 一元运算符
    * 前缀运算符：`-`、`+`、`!`
    * 前缀和后缀运算符：`++`、`--`
* 复合赋值运算符：`+=`、`-=`、`*=`、`/=`、`%=`
* 索引访问
    * 读取：`d[a]`，提供多个实参会报错。
    * 写入：`d[a1] = a2`，在 `[]` 中提供多个实参会报错。

不能对 `dynamic` 类型的值使用 `in`、`!in` 和 `..` 运算符。

技术细节请参阅[规范文档](https://github.com/JetBrains/kotlin/blob/master/spec-docs/dynamic-types.md)。
