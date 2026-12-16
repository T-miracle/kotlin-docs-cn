[//]: # (title: 在 JavaScript 中使用 Kotlin 代码)

Kotlin/JS 编译器生成的内容因所选的[JavaScript 模块](js-modules.md)系统而异。一般来说，编译器会生成普通的 JavaScript 类、函数和属性，你可以在 JavaScript 代码中自由使用它们。不过，有些细节需要留意。

## 在 plain 模式下将声明隔离到独立的 JavaScript 对象中 {id="isolating-declarations-in-a-separate-javascript-object-in-plain-mode"}

如果显式将模块类型设为 `plain`，Kotlin 会创建一个对象来存放当前模块中的所有 Kotlin 声明，以免污染全局对象。例如，对于模块 `myModule`，JavaScript 可以通过 `myModule` 对象访问其中的所有声明。以下面的函数为例。

```kotlin
fun foo() = "Hello"
```

在 JavaScript 中可以这样调用此函数。

```javascript
alert(myModule.foo());
```

如果将 Kotlin 模块编译为 [UMD](https://github.com/umdjs/umd)（`browser` 和 `nodejs` 目标平台的默认设置）、[ESM](https://tc39.es/ecma262/#sec-modules)、[CommonJS](https://nodejs.org/api/modules.html#modules-commonjs-modules) 或 [AMD](https://github.com/amdjs/amdjs-api/wiki/AMD) 等 JavaScript 模块，就不能按上述方式直接调用函数。声明会按照所选 JavaScript 模块系统的规则公开。例如，使用 UMD、ESM 或 CommonJS 时，调用处的代码如下。

```javascript
alert(require('myModule').foo());
```

有关 JavaScript 模块系统的更多信息，请参阅[JavaScript 模块](js-modules.md)。

## 包结构 {id="package-structure"}

对于大多数模块系统（CommonJS、Plain 和 UMD），Kotlin 会向 JavaScript 公开包结构。除非声明位于根包中，否则在 JavaScript 中必须使用完全限定名。以下面的声明为例。

```kotlin
package my.qualified.packagename

fun foo() = "Hello"
```

使用 UMD 或 CommonJS 时，可以这样调用。

```javascript
alert(require('myModule').my.qualified.packagename.foo())
```

将模块系统设为 `plain` 时，调用方式如下。

```javascript
alert(myModule.my.qualified.packagename.foo());
```

以 ECMAScript 模块（ESM）为目标时，为了减小应用包体积并符合 ESM 包的常见布局，编译器会省略包信息。此时在 ES 模块中可以这样使用 Kotlin 声明。

```javascript
import { foo } from 'myModule';

alert(foo());
```

### `@JsName` 注解 {id="jsname-annotation"}

在某些情况下（例如为了支持重载），Kotlin 编译器会对生成的 JavaScript 代码中的函数名和属性名进行名称修饰。可以使用 `@JsName` 注解控制生成的名称。

```kotlin
// Module 'kjs'
class Person(val name: String) {
    fun hello() {
        println("Hello $name!")
    }

    @JsName("helloWithGreeting")
    fun hello(greeting: String) {
        println("$greeting $name!")
    }
}
```

现在可以在 JavaScript 中这样使用这个类。

```javascript
// If necessary, import 'kjs' according to chosen module system
var person = new kjs.Person("Dmitry");   // refers to module 'kjs'
person.hello();                          // prints "Hello Dmitry!"
person.helloWithGreeting("Servus");      // prints "Servus Dmitry!"
```

如果未指定 `@JsName` 注解，相应的函数名就会带有根据函数签名计算出的后缀，例如 `hello_61zpoe$`。

在以下情况下，Kotlin 编译器不会进行名称修饰。
- 对于 `external` 声明，保留原名。
- 非 `external` 类继承 `external` 类时，其中重写的函数保留原名。

传给 `@JsName` 的实参必须是常量字符串字面量，且内容必须是合法的标识符。传入不符合标识符规则的字符串会导致编译器报错。以下示例会产生编译时错误。

```kotlin
@JsName("new C()")   // error here
external fun newC()
```

### `@JsExport` 注解 {id="jsexport-annotation"}
<primary-label ref="experimental-general"/>

将 `@JsExport` 注解应用于顶层声明（如类、接口或函数），即可在 JavaScript 或 TypeScript 中访问这些 Kotlin 声明。此注解还会按 Kotlin 中的原名导出所有嵌套声明。

以下示例展示如何导出包含嵌套类和具名伴生对象的 Kotlin 接口。

```kotlin
@JsExport
interface Identity {
     class Metadata(val tag: String)

    companion object Registry {
        val defaultTag = "GUEST"
    }
}
```

目前，要从 Kotlin 导出函数供外部使用，只能使用 `@JsExport` 注解。

`@JsExport` 注解还支持以下用法。

* 在多平台项目的通用代码中使用。它仅在面向 JavaScript 编译时生效，也能导出与特定平台无关的 Kotlin 声明。
* 与[`@JsName` 注解](#jsname-annotation)配合使用，为生成并导出的函数指定名称。这有助于消除导出时的歧义，例如同名函数重载造成的歧义。
* 使用 `@file:JsExport` 将注解应用于整个文件。

#### 导出值类 {id="export-value-classes"}

可以将 Kotlin 的[内联值类](inline-classes.md)导出为普通的 TypeScript 类。

要导出值类，请在 Kotlin 端为其添加 `@JsExport` 注解。

```kotlin
// Kotlin
@JsExport
@JvmInline
value class Email(val address: String) {
    init { require(address.contains("@")) { "Invalid email" } }
}

@JsExport
class AuthService {
    suspend fun login(email: Email): String = ...
}
```

在 TypeScript 端，它看起来就像普通的类。

```typescript
// TypeScript
import { AuthService, Email } from "..."
const auth = new AuthService();

console.log(await auth.login(new Email("jane@example.com")));
// "Welcome, jane@example.com!"
console.log(await auth.login(new Email("not-an-email")));
// "Invalid email"
```

#### 导出挂起 Lambda 表达式 {id="export-suspending-lambdas"}

可以将 Kotlin 的[挂起 Lambda 表达式](lambdas.md#lambda-expressions-and-anonymous-functions)导出为 JavaScript [异步函数](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function)。

1. 要启用此功能，请将以下编译器选项添加到 `build.gradle.kts` 文件中。

    ```kotlin
    kotlin {
        js {
            compilations.all {
                compileTaskProvider.configure {
                    compilerOptions {
                        freeCompilerArgs.add("-Xsuspend-lambda-exporting")
                    }
                }
            }
        }
    }
    ```

2. 为相关的 Kotlin 声明添加 `@JsExport` 注解。

    ```kotlin
    // Kotlin
    @JsExport
    class TaskRunner {
        suspend fun runTask(task: suspend () -> String): String {
            return task()
        }
    }
    ```

3. 在 TypeScript 端，`suspend` Lambda 表达式会映射为普通的 `async` 函数。

    ```typescript
    // TypeScript
    import { TaskRunner } from "..."

    const runner = new TaskRunner();
    const result = await runner.runTask(async () => "done");
    console.log(result); // "done"
    ```

#### 导出类型别名 {id="export-type-aliases"}

如果 Kotlin [类型别名](type-aliases.md)所指的类型可以导出，就可以将该别名导出到 TypeScript。编译器会生成相应的 TypeScript 类型别名。

要导出类型别名，请在 Kotlin 端为其添加 `@JsExport` 注解。

```kotlin
// Kotlin
@JsExport
class Product(val id: String, val title: String)

@JsExport
typealias Catalog = Array<Product>

@JsExport
fun firstProduct(catalog: Catalog): Product = catalog.first()
```

在 TypeScript 端，`Catalog` 类型别名保留原名。

```typescript
// TypeScript
declare type Catalog = Array<Product>;
declare function firstProduct(catalog: Catalog): Product;
```

### `@JsNoRuntime` 注解 {id="jsnoruntime-annotation"}

可以使用 `@JsNoRuntime` 注解将 Kotlin 接口导出到 JavaScript/TypeScript，直接映射为普通的 TypeScript 接口。

例如，要从 Kotlin Multiplatform 项目中导出 Kotlin 接口，可以按以下步骤操作。

1. 在通用代码中为 Kotlin 接口添加 `@JsNoRuntime` 注解。

    ```kotlin
    // commonMain
    import kotlin.js.JsNoRuntime

    @JsNoRuntime
    expect interface DataProcessor {
        fun process(data: String): Int
    }
    ```

2. 在 JS 专用源码中提供带有 `@JsNoRuntime` 注解的实际实现。

    ```kotlin
    // jsMain
    import kotlin.js.JsNoRuntime

    @JsNoRuntime
    actual interface DataProcessor {
        actual fun process(data: String): Int
    }
    ```

3. 在 TypeScript 端，该接口会映射为普通的 TypeScript 接口。

    ```typescript
    // Generated .d.ts
    export interface DataProcessor {
        process(data: string): number;
    }
    ```

Kotlin Multiplatform 项目需要遵守以下通用规则。

* `expect` 和 `actual` 接口声明都必须添加 `@JsNoRuntime` 注解。唯一的例外是平台专用代码中 `actual` 端的 `external` 实现，它无需此注解。
* 在通用代码的 `expect` 端禁止声明 `external` 接口。请使用带有 `@JsNoRuntime` 注解的普通接口。

使用 `@JsNoRuntime` 导出 Kotlin 接口有一些限制。以下情况不能使用此注解。

* `external` 接口。其默认行为已等同于带有 `@JsNoRuntime` 注解，重复添加会引发编译器警告。
* 使用 `is` 检查类型或使用 `as` 转换类型。
* 采用[`::class` 语法](js-reflection.md)的类引用。
* 将接口作为[具化类型参数的实参](inline-functions.md#reified-type-parameters)传递。

### `@JsStatic` {id="jsstatic"}
<primary-label ref="experimental-general"/>

`@JsStatic` 注解指示编译器为目标声明额外生成静态方法，方便在 JavaScript 中直接使用 Kotlin 代码中的静态成员。

可以将 `@JsStatic` 注解应用于具名对象中的函数，也可以应用于类或接口的伴生对象中的函数。使用此注解后，编译器既会生成静态方法，也会在对象本身中生成实例方法。例如：

```kotlin
// Kotlin
class C {
    companion object {
        @JsStatic
        fun callStatic() {}
        fun callNonStatic() {}
    }
}
```

现在，在 JavaScript 中，`callStatic()` 是静态方法，`callNonStatic()` 是实例方法。

```javascript
// JavaScript
C.callStatic();              // Works, accessing the static function
C.callNonStatic();           // Error, not a static function in the generated JavaScript
C.Companion.callStatic();    // Instance method remains
C.Companion.callNonStatic(); // The only way it works
```

也可以将 `@JsStatic` 注解应用于对象或伴生对象的属性，使其 getter 和 setter 成为该对象或包含该伴生对象的类的静态成员。

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。欢迎通过问题跟踪系统 [YouTrack](https://youtrack.jetbrains.com/issue/KT-18891/JS-provide-a-way-to-declare-static-members-JsStatic) 提供反馈。

### 使用 `BigInt` 类型表示 Kotlin 的 `Long` 类型 {id="use-bigint-type-to-represent-kotlin-s-long-type"}
<primary-label ref="experimental-general"/>

编译为现代 JavaScript（ES2020）时，Kotlin/JS 使用 JavaScript 内置的 `BigInt` 类型表示 Kotlin 的 `Long` 值。

要启用对 `BigInt` 类型的支持，请将以下编译器选项添加到 `build.gradle(.kts)` 文件中。

```kotlin
// build.gradle.kts
kotlin {
    js {
        ...
        compilerOptions {
            freeCompilerArgs.add("-Xes-long-as-bigint")
        }
    }
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。欢迎通过问题跟踪系统 [YouTrack](https://youtrack.jetbrains.com/issue/KT-57128/KJS-Use-BigInt-to-represent-Long-values-in-ES6-mode) 提供反馈。

#### 在导出的声明中使用 `Long` {id="use-long-in-exported-declarations"}

由于 Kotlin 的 `Long` 类型可以编译为 JavaScript 的 `BigInt` 类型，Kotlin/JS 支持将 `Long` 值导出到 JavaScript。

要启用此功能，请执行以下步骤。

1. 允许在 Kotlin/JS 中导出 `Long`。将以下编译器选项添加到 `build.gradle(.kts)` 文件的 `freeCompilerArgs` 属性中。

     ```kotlin
    // build.gradle.kts
    kotlin {
        js {
            ...
            compilerOptions {
                freeCompilerArgs.add("-XXLanguage:+JsAllowLongInExportedDeclarations")
            }
        }
    }
    ```

2. 启用 `BigInt` 类型。具体步骤请参阅[使用 `BigInt` 类型表示 Kotlin 的 `Long` 类型](#use-bigint-type-to-represent-kotlin-s-long-type)。

### 使用 `BigInt64Array` 类型表示 Kotlin 的 `LongArray` 类型 {id="use-bigint64array-type-to-represent-kotlin-s-longarray-type"}
<primary-label ref="experimental-general"/>

编译为 JavaScript 时，Kotlin/JS 可以使用 JavaScript 内置的 `BigInt64Array` 类型表示 Kotlin 的 `LongArray` 值。

要启用对 `BigInt64Array` 类型的支持，请将以下编译器选项添加到 `build.gradle(.kts)` 文件中。

```kotlin
// build.gradle.kts
kotlin {
    js {
        ...
        compilerOptions {
            freeCompilerArgs.add("-Xes-long-as-bigint")
        }
    }
}
```

此功能处于[实验阶段](components-stability.md#stability-levels-explained)。欢迎通过问题跟踪系统 [YouTrack](https://youtrack.jetbrains.com/issue/KT-79284/Use-BigInt64Array-for-LongArray) 提供反馈。

## 实现挂起函数接口 {id="implement-suspend-function-interfaces"}

Kotlin/JS 对实现挂起函数接口（如 `suspend () -> Unit`）的类支持尚不完整。编译器会对此类发出警告。

直接调用实例时，行为符合预期。但如果将实例向上转型为挂起函数接口，JavaScript 就会将其视为普通函数，调用时会在运行期抛出 `TypeError`。

```kotlin
class BackgroundTask : suspend () -> Unit {
    override suspend fun invoke() {
        println("Running")
    }
}

suspend fun execute(task: suspend () -> Unit) {
    // Throws TypeError: task is not a function
    task()
}

suspend fun main() {
    val task = BackgroundTask()
    task()                     // Works correctly
    execute(BackgroundTask())  // Fails, upcasts to suspend () -> Unit
}
```

建议改用带有常规方法的普通类或挂起 Lambda 表达式。如果代码中绝不会对该实例进行向上转型，可以抑制此警告。

```kotlin
@Suppress("IMPLEMENTING_SUSPEND_FUNCTION_INTERFACE")
class BackgroundTask : suspend () -> Unit {
    override suspend fun invoke() {
        println("Running")
    }
}
```

## JavaScript 中的 Kotlin 类型 {id="kotlin-types-in-javascript"}

下表列出了 Kotlin 类型与 JavaScript 类型的映射关系。

| Kotlin | JavaScript | 说明 |
|------------------------------------------------------------------|---------------------------|----------------------------------------------------------------------------------------------------------------|
| `Byte`, `Short`, `Int`, `Float`, `Double`                        | `Number`                  |                                                                                                                |
| `Char` | `Number` | 该数值表示字符的编码。 |
| `Long` | `BigInt` | 设置 [`target = "es2020"`](js-project-setup.md#set-an-ecmascript-target) 或配置[`-Xes-long-as-bigint` 编译器选项](compiler-reference.md#xes-long-as-bigint)。 |
| `Boolean`                                                        | `Boolean`                 |                                                                                                                |
| `String`                                                         | `String`                  |                                                                                                                |
| `Array`                                                          | `Array`                   |                                                                                                                |
| `ByteArray`                                                      | `Int8Array`               |                                                                                                                |
| `ShortArray`                                                     | `Int16Array`              |                                                                                                                |
| `IntArray`                                                       | `Int32Array`              |                                                                                                                |
| `CharArray` | `Uint16Array` | 带有 `$type$ == "CharArray"` 属性。 |
| `FloatArray`                                                     | `Float32Array`            |                                                                                                                |
| `DoubleArray`                                                    | `Float64Array`            |                                                                                                                |
| `LongArray` | `BigInt64Array` | 设置 [`target = "es2020"`](js-project-setup.md#set-an-ecmascript-target) 或配置[`-Xes-long-as-bigint` 编译器选项](compiler-reference.md#xes-long-as-bigint)。 |
| `BooleanArray` | `Int8Array` | 带有 `$type$ == "BooleanArray"` 属性。 |
| `List`、`MutableList` | `KtList`、`KtMutableList` | 通过 `KtList.asJsReadonlyArrayView` 或 `KtMutableList.asJsArrayView` 公开 `Array`。 |
| `Map`、`MutableMap` | `KtMap`、`KtMutableMap` | 通过 `KtMap.asJsReadonlyMapView` 或 `KtMutableMap.asJsMapView` 公开 ES2015 的 `Map`。 |
| `Set`、`MutableSet` | `KtSet`、`KtMutableSet` | 通过 `KtSet.asJsReadonlySetView` 或 `KtMutableSet.asJsSetView` 公开 ES2015 的 `Set`。 |
| `Unit` | `undefined` | 用作返回类型时可以导出，用作形参类型时无法导出。 |
| `Any`                                                            | `Object`                  |                                                                                                                |
| `Throwable`                                                      | `Error`                   |                                                                                                                |
| `enum class Type` | `Type` | 枚举项作为类的静态属性（`Type.ENTRY`）公开。 |
| 可空类型 `Type?` | `Type`、`null` 或 `undefined` | |
| 除标有 `@JsExport` 的类型外的所有其他 Kotlin 类型 | 不支持 | 包括 Kotlin 的[无符号整数类型](unsigned-integer-types.md)。 |

还需注意以下几点。

* Kotlin 保留 `kotlin.Int`、`kotlin.Byte`、`kotlin.Short`、`kotlin.Char` 和 `kotlin.Long` 的溢出语义。
* Kotlin 在运行时无法区分数值类型（`kotlin.Long` 除外），因此以下代码可以正常运行。
  
  ```kotlin
  fun f() {
      val x: Int = 23
      val y: Any = x
      println(y as Float)
  }
  ```

* Kotlin 在 JavaScript 中保留对象的延迟初始化行为。
