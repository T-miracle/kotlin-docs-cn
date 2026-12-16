[//]: # (title: 与 JavaScript 的互操作性)

<web-summary>从 Kotlin/Wasm 调用 JavaScript，并将 Kotlin 函数导出到 JavaScript。了解两种语言之间的类型映射以及异常如何跨语言边界传播。</web-summary>

借助 Kotlin/Wasm，既可以在 Kotlin 中使用 JavaScript 代码，也可以在 JavaScript 中使用 Kotlin 代码。

Kotlin/Wasm 编译器与 [Kotlin/JS](js-overview.md) 编译器提供的 JavaScript 互操作机制相似，但也有一些重要区别。

> Kotlin/Wasm 已进入[稳定阶段](components-stability.md)，但 JavaScript 互操作机制的设计仍在演进，未来版本可能有所调整。如果需要变更，我们会提供平滑的迁移路径，让你有时间在兼容性受到影响前更新代码。
>
{style="warning"}

## 在 Kotlin 中使用 JavaScript 代码 {id=use-javascript-code-in-kotlin}

本节介绍如何通过 `external` 声明、包含 JavaScript 代码片段的函数以及 `@JsModule` 注解，在 Kotlin 中使用 JavaScript 代码。

### 外部声明 {id=external-declarations}

默认情况下，Kotlin 无法直接访问外部 JavaScript 代码。要使用这些代码，请通过 `external` 声明描述其 API。

#### JavaScript 函数 {id=javascript-functions}

考虑以下 JavaScript 函数：

```javascript
function greet (name) {
    console.log("Hello, " + name + "!");
}
```

你可以在 Kotlin 中将其声明为 `external` 函数：

```kotlin
external fun greet(name: String)
```

外部函数没有函数体，你可以像调用常规 Kotlin 函数一样调用它：

```kotlin
fun main() {
    greet("Alice")
}
```

#### JavaScript 属性 {id=javascript-properties}

考虑以下全局 JavaScript 变量：

```javascript
let globalCounter = 0;
```

你可以在 Kotlin 中使用外部 `var` 或 `val` 属性来声明它：

```kotlin
external var globalCounter: Int
```

这些属性由外部代码初始化，不能在 Kotlin 代码中通过 `= value` 初始化。

#### JavaScript 类 {id=javascript-classes}

考虑以下 JavaScript 类：

```javascript
class Rectangle {
    constructor (height, width) {
        this.height = height;
        this.width = width;
    }

    area () {
        return this.height * this.width;
    }
}
```

你可以在 Kotlin 中将其作为外部类使用：

```kotlin
external class Rectangle(height: Double, width: Double) : JsAny {
    val height: Double
    val width: Double
    fun area(): Double
}
```

`external` 类中的所有声明都隐式视为外部声明。

#### 外部接口 {id=external-interfaces}

在 Kotlin 中可以描述 JavaScript 对象的结构。以下面的 JavaScript 函数及其返回值为例。

```javascript
function createUser (name, age) {
    return { name: name, age: age };
}
```

在 Kotlin 中，可以使用 `external interface User` 描述返回对象的结构。

```kotlin
external interface User : JsAny {
    val name: String
    val age: Int
}

external fun createUser(name: String, age: Int): User
```

外部接口只在编译时存在，没有运行时类型信息。与普通接口相比，外部接口受到以下限制。
* 不能出现在 `is` 检查的右侧。
* 不能用于类字面量表达式（如 `User::class`）。
* 不能作为具化类型参数的实参传递。
* 使用 `as` 将值强制转换为外部接口类型时，转换总会成功。

#### 外部对象 {id=external-objects}

考虑以下持有对象的 JavaScript 变量：

```javascript
let Counter = {
    value: 0,
    step: 1,
    increment () {
        this.value += this.step;
    }
};
```

你可以在 Kotlin 中将它们作为外部对象使用：

```kotlin
external object Counter : JsAny {
    fun increment()
    val value: Int
    var step: Int
}
```

#### 外部类型层次结构 {id=external-type-hierarchy}

与普通类和接口类似，外部声明可以继承其他外部类并实现外部接口。但在同一类型层次结构中，不能混用外部声明和非外部声明。

#### 使用 `@nativeInvoke` 调用 JavaScript 对象 {id="callable-javascript-objects-with-nativeinvoke"}
<primary-label ref="experimental-opt-in"/>

在 Kotlin 中，可以为 `external` 类或接口的成员函数添加 `@nativeInvoke` 注解，让你可以像调用 JavaScript 函数一样调用该对象。

添加此注解后，Kotlin 中对该成员函数的每次调用都会转换为对 JavaScript 对象的直接调用。

```kotlin
import kotlin.js.nativeInvoke

@OptIn(ExperimentalWasmJsInterop::class)
external class JsAction {
    @nativeInvoke
    operator fun invoke(data: String)
}

fun main() {
    val action = JsAction()
    action("Run task")
}
```

> 在稳定的互操作方案设计完成之前，`@nativeInvoke` 注解只是一种临时方案。目前使用此注解时，编译器会发出警告。
>
> {style="note"}

### Kotlin 函数与 JavaScript 代码 {id=kotlin-functions-with-javascript-code}

将函数体写成 `= js("code")`，即可在 Kotlin/Wasm 代码中嵌入 JavaScript 代码片段。

```kotlin
fun getCurrentURL(): String =
    js("window.location.href")
```

要执行一组 JavaScript 语句，请将代码放在花括号 `{}` 中。

```kotlin
fun setLocalSettings(value: String): Unit = js(
    """{
        localStorage.setItem('settings', value);
}"""
)
```

要返回对象，请在花括号 `{}` 外加上圆括号 `()`。

```kotlin
fun createJsUser(name: String, age: Int): JsAny =
    js("({ name: name, age: age })")
```

Kotlin/Wasm 对 `js()` 调用进行特殊处理。使用时有以下限制。
* 传给 `js()` 的实参必须是字符串字面量。
* `js()` 调用必须是函数体中唯一的表达式。
* 只能在顶层函数中调用 `js()`。
* 必须显式指定函数的返回类型。
* 与 `external fun` 类似，可用的[类型](#type-correspondence)受到限制。

Kotlin 编译器将字符串中的代码放入生成的 JavaScript 文件中的一个函数，再将该函数导入 WebAssembly 模块。编译器不会验证这些 JavaScript 代码片段。如果存在语法错误，只有在运行 JavaScript 代码时才会报错。

> `@JsFun` 注解具有类似功能，可能会被弃用。
>
{style="note"}

### JavaScript 模块 {id=javascript-modules}

默认情况下，外部声明对应 JavaScript 全局作用域。如果为 Kotlin 文件添加[`@JsModule` 注解](js-modules.md#jsmodule-annotation)，则该文件中的所有外部声明都从指定模块导入。

考虑以下 JavaScript 代码示例：

```javascript
// users.mjs
export let maxUsers = 10;

export class User {
    constructor (username) {
        this.username = username;
    }
}
```

在 Kotlin 中使用这些 JavaScript 代码时，加上 `@JsModule` 注解：

```kotlin
// Kotlin
@file:JsModule("./users.mjs")

external val maxUsers: Int

external class User : JsAny {
    constructor(username: String)

    val username: String
}
```

### 数组互操作性 {id=array-interoperability}

可以将 JavaScript 的 `JsArray<T>` 中的元素复制到 Kotlin 原生的 `Array` 或 `List` 中，也可以反向复制。

要在 `JsArray<T>` 与 `Array<T>` 之间进行双向转换，可以使用相应的[适配器函数](https://github.com/Kotlin/kotlinx-browser/blob/dfbdceed314567983c98f1d66e8c2e10d99c5a55/src/wasmJsMain/kotlin/arrayCopy.kt)。

以下示例演示了泛型数组之间的转换。

```kotlin
val list: List<JsString> =
    listOf("Kotlin", "Wasm").map { it.toJsString() }

// 使用 .toJsArray() 将 List 或 Array 转换为 JsArray
val jsArray: JsArray<JsString> = list.toJsArray()

// 使用 .toArray() 和 .toList() 将其转换回 Kotlin 类型
val kotlinArray: Array<JsString> = jsArray.toArray()
val kotlinList: List<JsString> = jsArray.toList()
```

类似的适配器函数也可以在 JavaScript 类型化数组与对应的 Kotlin 数组类型（例如 `Int32Array` 与 `IntArray`）之间进行转换。有关详细信息和实现，请参阅[`kotlinx-browser` 仓库](https://github.com/Kotlin/kotlinx-browser/blob/dfbdceed314567983c98f1d66e8c2e10d99c5a55/src/wasmJsMain/kotlin/arrayCopy.kt)。

下面是类型化数组之间转换的示例：

```kotlin
import org.khronos.webgl.*

    // ...

    val intArray: IntArray = intArrayOf(1, 2, 3)
    
    // 使用 .toInt32Array() 将 Kotlin IntArray 转换为 JavaScript Int32Array
    val jsInt32Array: Int32Array = intArray.toInt32Array()
    
    // 使用 toIntArray() 将 JavaScript Int32Array 转换回 Kotlin IntArray
    val kotlinIntArray: IntArray = jsInt32Array.toIntArray()
```

## 在 JavaScript 中使用 Kotlin 代码 {id=use-kotlin-code-in-javascript}

本节介绍如何通过 `@JsExport` 注解将 Kotlin 代码导出到 JavaScript。

### 带有 @JsExport 注解的函数 {id=functions-with-the-jsexport-annotation}

要使 Kotlin/Wasm 函数对 JavaScript 代码可用，请使用 `@JsExport` 注解：

```kotlin
// Kotlin/Wasm

@JsExport
fun addOne(x: Int): Int = x + 1
```

下面的示例使用提供默认导出的 `.mjs` 模块，标有 `@JsExport` 的函数是默认导出对象的属性。如果模块使用具名导出，可以在 JavaScript 中改用命名空间导入，例如 `import * as exports from "./module.mjs"`。

```javascript
// JavaScript

import exports from "./module.mjs"

exports.addOne(10)
```

Kotlin/Wasm 编译器可以根据 Kotlin 代码中带有 `@JsExport` 注解的声明生成 TypeScript 定义。IDE 和 JavaScript 工具可以利用这些定义提供代码自动补全和类型检查，方便你在 JavaScript 和 TypeScript 中使用 Kotlin 代码。

Kotlin/Wasm 编译器会收集所有标有 `@JsExport` 的顶层函数，自动生成 TypeScript 定义并写入 `.d.ts` 文件。

要生成 TypeScript 定义，请在 `build.gradle.kts` 文件的 `wasmJs {}` 块中调用 `generateTypeScriptDefinitions()`。

```kotlin
kotlin {
    wasmJs {
        binaries.executable()
        browser {
        }
        generateTypeScriptDefinitions()
    }
}
```

> 在 Kotlin/Wasm 中生成 TypeScript 声明文件的功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能被移除或更改。
>
{style="warning"}

## 类型对应关系 {id=type-correspondence}

Kotlin/Wasm 只允许在 JavaScript 互操作声明的签名中使用特定类型。这些限制适用于使用 `external`、`= js("code")` 或 `@JsExport` 的声明。

请查看 Kotlin 类型与 JavaScript 类型的对应关系：

| Kotlin                                                     | JavaScript                        |
|------------------------------------------------------------|-----------------------------------|
| `Byte`、`Short`、`Int`、`Char`、`UByte`、`UShort`、`UInt` | `Number` |
| `Float`、`Double` | `Number` |
| `Long`、`ULong` | `BigInt` |
| `Boolean` | `Boolean` |
| `String` | `String` |
| 作为返回类型的 `Unit` | `undefined` |
| 函数类型，例如 `(String) -> Int` | `Function` |
| `JsAny` 及其子类型 | 任意 JavaScript 值 |
| `JsReference`                                              | 不透明的 Kotlin 对象引用          |
| 其他类型                                                       | 不支持                             |

你也可以使用这些类型的可空版本。

### JsAny 类型 {id=jsany-type}

JavaScript 值在 Kotlin 中使用 `JsAny` 类型及其子类型进行表示。

Kotlin/Wasm 标准库为其中一些类型提供了表示：
* 包 `kotlin.js`：
    * `JsAny`
    * `JsBoolean`、`JsNumber`、`JsString`
    * `JsArray`
    * `Promise`

你也可以通过声明 `external` 接口或类来创建自定义的 `JsAny` 子类型。

### JsReference 类型 {id=jsreference-type}

在 Kotlin 中，可以使用 `JsReference` 类型将 Kotlin 值作为不透明引用传给 JavaScript。

例如，要将以下 Kotlin 类 `User` 的实例提供给 JavaScript 使用：

```kotlin
class User(var name: String)
```

你可以使用 `toJsReference()` 函数创建 `JsReference<User>` 并将其返回给 JavaScript：

```kotlin
@JsExport
fun createUser(name: String): JsReference<User> {
    return User(name).toJsReference()
}
```

在 JavaScript 中，这些引用看起来像已冻结的空对象，无法直接访问其中的值。要操作引用所指的对象，需要向 JavaScript 导出更多 Kotlin 函数，在这些函数中调用 `get()` 获取被引用的值。

```kotlin
@JsExport
fun setUserName(user: JsReference<User>, name: String) {
    user.get().name = name
}
```

现在，可以在 JavaScript 中创建一个用户并修改其姓名。

```javascript
import UserLib from "./userlib.mjs"

let user = UserLib.createUser("Bob");
UserLib.setUserName(user, "Alice");
```

### 类型参数 {id=type-parameters}

JavaScript 互操作声明可以具有类型参数，前提是它们的上界是 `JsAny` 或其子类型。例如：

```kotlin
external fun <T : JsAny> processData(data: JsArray<T>): T
```

## 异常处理 {id=exception-handling}

在 Kotlin/Wasm 代码中，可以使用 Kotlin 的 `try-catch` 表达式捕获 JavaScript 异常。跨语言异常的处理方式如下。

* 从 JavaScript 抛出的异常：在 Kotlin 端可以获取异常的详细信息。如果异常传回 JavaScript，就不会再被包装为 WebAssembly 异常。

* 从 Kotlin 抛出的异常：在 JavaScript 端可以像捕获普通 JavaScript 错误一样捕获它们。

以下示例演示如何在 Kotlin 端捕获 JavaScript 异常。

```kotlin
external object JSON {
    fun <T: JsAny> parse(json: String): T
}

fun main() {
    try {
        JSON.parse("an invalid JSON")
    } catch (e: JsException) {
        println("Thrown value is: ${e.thrownValue}")
        // SyntaxError: Unexpected token 'a', "an invalid JSON" is not valid JSON

        println("Message: ${e.message}")
        // Message: Unexpected token 'a', "an invalid JSON" is not valid JSON

        println("Stacktrace:")
        // Stacktrace:

        // 打印完整的 JavaScript 堆栈跟踪信息
        e.printStackTrace()
    }
}
```

在支持 [`WebAssembly.JSTag`](https://webassembly.github.io/exception-handling/js-api/#dom-webassembly-jstag) 的现代浏览器中，这种异常处理机制会自动生效。以下浏览器版本支持该功能。

* Chrome 115+
* Firefox 129+
* Safari 18.4+

## Kotlin/Wasm 和 Kotlin/JS 互操作性差异

Kotlin/Wasm 和 Kotlin/JS 的互操作机制有许多相似之处，但也存在以下重要区别。

|                         | **Kotlin/Wasm**                                                                                                      | **Kotlin/JS**                                                                                                |
|-------------------------|----------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| **外部枚举** | 不支持外部枚举类。 | 支持外部枚举类。 |
| **继承外部类型** | 非外部类型不能继承外部类型。 | 非外部类型可以继承外部类型。 |
| **`@JsName` 注解** | 仅对外部声明生效。 | 可用于更改普通非外部声明的名称。 |
| **`js()` 函数** | `js("code")` 调用只能用作顶层函数的单表达式函数体。 | 在任何上下文中都可以调用 `js("code")`，返回值类型为 `dynamic`。 |
| **模块系统** | 仅支持 ES 模块，没有与 `@JsNonModule` 等效的注解。上面的示例通过默认导出对象访问顶层函数。 | 支持 ES 模块和传统模块系统，支持 ESM 具名导出，也可导出类和对象。 |
| **类型** | 对所有互操作声明（`external`、`= js("code")` 和 `@JsExport`）施加更严格的类型限制，只允许使用[部分 Kotlin 内置类型和 `JsAny` 的子类型](#type-correspondence)等。 | `external` 声明可以使用所有类型，`@JsExport` 声明可用的[类型受到一定限制](js-to-kotlin-interop.md#kotlin-types-in-javascript)。 |
| **`Long`** | 对应 JavaScript 的 `BigInt`。 | 可以表示为自定义类，也可以配置为使用 `BigInt`。 |
| **数组** | 目前不支持直接互操作，可改用 `JsArray`。 | 实现为 JavaScript 数组。 |
| **其他类型** | 需要通过 `JsReference<T>` 将 Kotlin 对象传给 JavaScript。 | 可在外部声明中使用非外部 Kotlin 类类型。 |
| **异常处理** | 可以用 `JsException` 和 `Throwable` 捕获任意 JavaScript 异常。 | 可以用 `Throwable` 捕获 JavaScript 的 `Error`，用 `dynamic` 捕获任意 JavaScript 异常。 |
| **动态类型** | 不支持 `dynamic`，请改用 `JsAny`。 | 支持 `dynamic`。 |

> 在 Kotlin/JS 中，可以使用[动态类型](dynamic-type.md)与无类型或弱类型对象互操作。Kotlin/Wasm 不支持 `dynamic`，可以改用 `JsAny`。
>
> ```kotlin
> // Kotlin/JS
> fun processUser(user: dynamic, age: Int) {
>     // ...
>     user.profile.updateAge(age)
>     // ...
> }
>
> // Kotlin/Wasm
> private fun updateUserAge(user: JsAny, age: Int): Unit =
>     js("{ user.profile.updateAge(age); }")
>
> fun processUser(user: JsAny, age: Int) {
>     // ...
>     updateUserAge(user, age)
>     // ...
> }
> ```
>
{style="note"}

## 与 Web 相关的浏览器 API {id=web-related-browser-apis}

独立的[`kotlinx-browser` 库](https://github.com/kotlin/kotlinx-browser)提供了以下 JavaScript 浏览器 API。
* 包 `org.khronos.webgl`：
  * 类型化数组，如 `Int8Array`。
  * WebGL 类型。
* 包 `org.w3c.dom.*`：
  * DOM API 类型。
* 包 `kotlinx.browser`：
  * DOM API 全局对象，如 `window` 和 `document`。

要使用 `kotlinx-browser` 库中的声明，请将该库作为依赖项添加到项目的构建配置文件中。

```kotlin
val wasmJsMain by getting {
    dependencies {
        implementation("org.jetbrains.kotlinx:kotlinx-browser:%kotlinxBrowserVersion%")
    }
}
```
