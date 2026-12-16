[//]: # (title: 在 Kotlin 中使用 JavaScript 代码)

Kotlin 在设计之初就考虑了与 Java 平台的互操作。在 Kotlin 看来，Java 类与 Kotlin 类一样。在 Java 看来，Kotlin 类也与 Java 类一样。

JavaScript 是动态类型语言，编译时不检查类型。在 Kotlin 中可以通过 [`dynamic`](dynamic-type.md) 类型自由地与 JavaScript 交互。要充分利用 Kotlin 的类型系统，可以为 JavaScript 库编写外部声明，让 Kotlin 编译器及配套工具能够理解这些库。

## 内联 JavaScript {id="inline-javascript"}

使用 [`js()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/js.html) 函数可以在 Kotlin 代码中内联 JavaScript 代码。

```kotlin
fun jsTypeOf(o: Any): String {
    return js("typeof o")
}
```

内联 JavaScript 代码时，完整支持 [ES2015 特性](js-project-setup.md#set-an-ecmascript-target)，包括以下各项。

* 使用 `const` 和 `let` 声明变量
* ES 类
* 生成器
* Lambda 表达式（[箭头函数](whatsnew21.md#support-for-generating-es2015-arrow-functions)）
* 展开语法和剩余参数语法
* 模板字符串

编译器会在编译时解析 `js` 的参数，并将其原样转换为 JavaScript 代码，因此该参数必须是字符串常量。以下代码的写法有误。

```kotlin
fun jsTypeOf(o: Any): String {
    return js(getTypeof() + " o") // Error: Argument must be a string constant
    // The compiler cannot evaluate string concatenations
}

fun getTypeof() = "typeof"
```

例如，要内联使用剩余参数语法的代码，请使用字符串常量。

```kotlin
fun runSumExample() {
    val sum = js("(...nums) => nums.reduce((a, b) => a + b, 0)")
    println(sum(1, 2, 3, 4))
}
```

> 调用 `js()` 会返回 [`dynamic`](dynamic-type.md) 类型的结果，无法提供编译期类型安全保证。
>
{style="note"}

## `external` 修饰符 {id="external-modifier"}

如果某个声明的实现完全由 JavaScript 编写，请用 `external` 修饰符标记它。编译器看到这样的声明后，就会认为相应的类、函数或属性由外部提供实现（由开发者提供，或来自 [npm 依赖](js-project-setup.md#npm-dependencies)），因此不会为声明生成 JavaScript 代码。这也是 `external` 声明不能包含实现代码的原因。

```kotlin
external fun alert(message: Any?): Unit

external class Node {
    val firstChild: Node

    fun append(child: Node): Node

    fun removeChild(child: Node): Node

    // etc
}

external val window: Window
```

嵌套声明会继承 `external` 修饰符。因此，上例中的 `Node` 类无需在成员函数和属性前再次写出 `external`。

只有包级声明可以显式使用 `external` 修饰符。不能在未标记为 `external` 的类中声明 `external` 成员。

### 声明类的成员和静态成员 {id="declare-static-members-of-a-class"}

在 JavaScript 中，可以在原型或类本身上定义成员。

``` javascript
function MyClass() { ... }
MyClass.sharedMember = function() { /* implementation */ };
MyClass.prototype.ownMember = function() { /* implementation */ };
```

Kotlin 没有相同的语法，但可以使用[伴生对象](object-declarations.md#companion-objects)。对于 `external` 类，Kotlin 会将伴生对象的成员视为类本身的成员，无需 JavaScript 实际提供一个伴生对象。上例的 `MyClass` 可以这样声明。

```kotlin
external class MyClass {
    companion object {
        fun sharedMember()
    }

    fun ownMember()
}
```

### 声明带默认值的参数 {id="declare-parameters-with-default-values"}

如果 JavaScript 函数有带默认值的参数，请在编写外部声明时使用 `definedExternally`，让 JavaScript 函数自己决定参数的默认值。

```kotlin
external fun myFunWithOptionalArgs(
    x: Int,
    y: String = definedExternally,
    z: String = definedExternally
)
```

使用这个外部声明后，调用 `myFunWithOptionalArgs` 时需要提供一个必填实参，另外两个实参可选。参数默认值由 `myFunWithOptionalArgs` 的 JavaScript 实现计算。

### 继承 JavaScript 类 {id="extend-javascript-classes"}

可以像继承 Kotlin 类一样继承 JavaScript 类。先声明一个 `external open` 类，再让一个未标记为 `external` 的类继承它。

```kotlin
open external class Foo {
    open fun run()
    fun stop()
}

class Bar : Foo() {
    override fun run() {
        window.alert("Running!")
    }

    fun restart() {
        window.alert("Restarting")
    }
}
```

使用时有以下限制。

- 如果外部基类的某个函数存在不同签名的重载，就不能在派生类中重写该函数。
- 不能重写带默认参数值的函数。
- 外部类不能继承非外部类。

### 外部接口 {id="external-interfaces"}

JavaScript 没有接口的概念。如果某个函数要求参数具有 `foo` 和 `bar` 两个方法，传入一个确实具有这两个方法的对象即可。

在采用静态类型的 Kotlin 中，可以通过接口表达这种要求。

```kotlin
external interface HasFooAndBar {
    fun foo()

    fun bar()
}

external fun myFunction(p: HasFooAndBar)
```

外部接口的一个典型用途是描述配置对象。

```kotlin
external interface JQueryAjaxSettings {
    var async: Boolean

    var cache: Boolean

    var complete: (JQueryXHR, String) -> Unit

    // etc
}

fun JQueryAjaxSettings(): JQueryAjaxSettings = js("{}")

external class JQuery {
    companion object {
        fun get(settings: JQueryAjaxSettings): JQueryXHR
    }
}

fun sendQuery() {
    JQuery.get(JQueryAjaxSettings().apply {
        complete = { (xhr, data) ->
            window.alert("Request complete")
        }
    })
}
```

外部接口有以下限制。

- 不能用在 `is` 检查的右侧。
- 不能作为具化类型参数的实参。
- 不能用在类字面量表达式中，例如 `I::class`。
- 用 `as` 转换为外部接口总会成功。
    转换为外部接口会产生编译警告 “Unchecked cast to external interface”。可以使用 `@Suppress("UNCHECKED_CAST_TO_EXTERNAL_INTERFACE")` 注解抑制这条警告。

    IntelliJ IDEA 也可以自动生成 `@Suppress` 注解。点击灯泡图标或按 Alt+Enter 打开意图操作菜单，再点击 “Unchecked cast to external interface” 检查项旁的小箭头。选择要抑制警告的范围后，IDE 会在文件中添加相应的注解。

### 类型转换 {id="casts"}

除了在无法转换时抛出 `ClassCastException` 的[不安全类型转换运算符](typecasts.md#unsafe-cast-operator) `as`，Kotlin/JS 还提供 [`unsafeCast<T>()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/unsafe-cast.html)。使用 `unsafeCast` 时，运行时 _完全不进行类型检查_。以下面两个方法为例。

```kotlin
fun usingUnsafeCast(s: Any) = s.unsafeCast<String>()
fun usingAsOperator(s: Any) = s as String
```

编译后会得到以下代码。

```javascript
function usingUnsafeCast(s) {
    return s;
}

function usingAsOperator(s) {
    var tmp$;
    return typeof (tmp$ = s) === 'string' ? tmp$ : throwCCE();
}
```

## 相等性 {id="equality"}

Kotlin/JS 的相等性检查语义与其他平台略有不同。

在 Kotlin/JS 中，Kotlin 的[引用相等](equality.md#referential-equality)运算符（`===`）始终会转换为 JavaScript 的[严格相等](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality)运算符（`===`）。

JavaScript 的 `===` 运算符比较两个值时，还会检查它们的类型是否相同。

```kotlin
fun main() {
    val name = "kotlin"
    val value1 = name.substring(0, 1)
    val value2 = name.substring(0, 1)

    println(value1 === value2)
    // Prints 'true' on Kotlin/JS
    // Prints 'false' on other platforms
}
```

此外，在 Kotlin/JS 中，[`Byte`、`Short`、`Int`、`Float` 和 `Double`](js-to-kotlin-interop.md#kotlin-types-in-javascript) 这五种数值类型在运行时都由 JavaScript 的 `Number` 类型表示，因此无法仅凭运行时的值区分它们。

```kotlin
fun main() {
    println(1.0 as Any === 1 as Any)
    // Prints 'true' on Kotlin/JS
    // Prints 'false' on other platforms
}
```

> 有关 Kotlin 相等性检查的更多信息，请参阅[相等性](equality.md)。
> 
{style="tip"}
