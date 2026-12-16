[//]: # (title: Kotlin 与 Swift 之间的映射)
<primary-label ref="beta"/>

<show-structure depth="1"/>

Swift 导出会将 Kotlin 声明和类型映射到对应的 Swift 声明和类型。下表列出了各个 Kotlin 概念在 Swift 中的表示方式。

| Kotlin                                                            | Swift                          |
|-------------------------------------------------------------------|-------------------------------------------------------------|
| [`class`](#classes)                                               | `class`                        |
| [`object`](#objects) | 带有 `shared` 属性的 `class` |
| [`enum class`](#enums)                                            | `enum`                         |
| [`sealed` 类型层次结构](#sealed-classes-and-interfaces) | 通过各个密封类型的 `sealedType()` 方法生成的 `enum` |
| [`typealias`](#type-aliases)                                      | `typealias`                    |
| [`interface`](#interfaces)                                        | `protocol`                     |
| [函数](#functions) | 函数 |
| [`vararg`](#functions) | 可变数量参数 |
| [值类](#functions) | 包装类 |
| [扩展](#extensions) | Swift 扩展或静态函数 |
| [`suspend fun`](#suspending-functions)                            | `async`                        |
| [`kotlinx.coroutines` 中的流](#flows) | `AsyncSequence` |
| [`Throwable`](#error-handling)                                    | `Swift.Error`                  |
| [属性](#properties) | 属性 |
| [构造函数](#constructors) | 初始化器 |
| [包](#packages) | 嵌套枚举 |
| [`String`](#primitive-types-and-strings)                           | `String`                       |
| [`List`, `Set`, `Map`](#collections)                              | `[T]`, `Set<T>`, `[K: V]`       |
| [`T?`](#nullability)                                              | `T?`                           |
| [注解](#annotations) | Swift 特性和 DocC 文档 |
| `Boolean`                                                         | `Bool`                         |
| `Char`                                                            | `Unicode.UTF16.CodeUnit`       |
| `Byte`                                                            | `Int8`                         |
| `Short`                                                           | `Int16`                        |
| `Int`                                                             | `Int32`                        |
| `Long`                                                            | `Int64`                        |
| `UByte`                                                           | `UInt8`                        |
| `UShort`                                                          | `UInt16`                       |
| `UInt`                                                            | `UInt32`                       |
| `ULong`                                                           | `UInt64`                       |
| `Float`                                                           | `Float`                        |
| `Double`                                                          | `Double`                       |
| `Any`                                                             | `any _KotlinBridgeable`        |
| `Unit`                                                            | `Void`                         |
| [`Nothing`](#kotlin-nothing)                                      | `Never`                        |
| KDoc | DocC 的 `///` 注释 |

我们的 [`swift-export-sample`](https://github.com/Kotlin/swift-export-sample) 项目是一个可运行的 Kotlin Multiplatform 示例，演示了本页介绍的映射关系。以下各节提供了指向 Kotlin 声明及使用这些声明的 Swift 代码的链接。

## 声明 {id="declarations"}

### 类 {id="classes"}

直接继承 `Any` 的 Kotlin `final` 类（例如 `class Foo()`）会转换为继承特殊基类 `KotlinBase` 的 Swift 类。

```kotlin
// Kotlin
class MyClass {
    val property: Int = 0

    fun method() {}
}
```

```swift
// Swift
public class MyClass : KotlinRuntime.KotlinBase {
    public var property: Swift.Int32 {
        get {
            // ...
        }
    }
    public override init() {
        // ...
    }
    public func method() -> Swift.Void {
        // ...
    }
}
```

继承自 Objective-C 类的 Kotlin 类不会导出。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| Kotlin 类 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |

### 接口 {id="interfaces"}

Kotlin 接口会导出为 Swift 协议。需要存放具体类型可能不同的值时，可以使用 `any Repository` 等存在类型。要在 Swift 中实现导出的 Kotlin 接口，请继承 `KotlinBase` 并遵循相应的协议。Swift 的结构体和枚举无法实现 Kotlin 接口。

```kotlin
// Kotlin
interface Repository {
    fun load(id: String): String
}
```

```swift
// Swift
let repository: any Repository

final class SwiftRepository: KotlinBase, Repository {
    func load(id: String) -> String { "loaded \(id)" }
}
```

Kotlin 的 `fun interface` 声明也会转换为协议。Swift 导出提供一个以小写字母开头的工厂函数，接受一个闭包来创建接口实现。

```kotlin
// Kotlin
fun interface StringHandler {
    fun handle(value: String): String
}
```

```swift
// Swift
let handler = stringHandler { value in value.uppercased() }
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| Kotlin 接口 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Interfaces.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/InterfacesView.swift) |
| 在 Swift 中实现 Kotlin 接口 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/SwiftImplementation.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/SwiftImplementationView.swift) |

有关完整用法，请参阅[跨语言继承](#cross-language-inheritance)。

### 开放类和抽象类 {id="open-and-abstract-classes"}

Kotlin 的 `open` 和 `abstract` 类会导出为 Swift 的开放类。可以在 Swift 中继承它们，重写 Kotlin 的 `open` 成员后，相应调用会分派到 Swift 实现。Swift 不强制要求重写 Kotlin 抽象成员。即使子类通过编译，调用未实现的成员仍会在运行时失败。重写未标记为 `open` 的 Kotlin 成员也可能导致运行时错误。此外，Swift 无法访问 Kotlin 的 `protected` 成员。

```kotlin
// Kotlin
open class Base {
    fun fixed(): String = "fixed"
    open fun overridable(): String = "Kotlin"
    protected val hidden: String = "protected"
}

abstract class AbstractBase {
    abstract fun required(): String
}
```

```swift
// Swift
class SwiftBase: Base {
    override func overridable() -> String { "Swift" }
}

class SwiftAbstractBase: AbstractBase {}
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| Kotlin 开放类和抽象类 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |

有关完整用法，请参阅[跨语言继承](#cross-language-inheritance)。

### 数据类 {id="data-classes"}

Kotlin 数据类会导出为 Swift 类。`toString()`、`equals()` 和 `hashCode()` 成员分别映射为 `description`、`isEqual(_:)`（以及 Swift 的相等性判断）和 `hash`。调用生成的 `copy` 方法时，必须传入所有构造函数实参，省略实参时不会沿用 Kotlin 的默认值。Kotlin 的 `componentN()` 函数不会导出。

```kotlin
// Kotlin
data class Person(val name: String, val age: Int)
```

```swift
// Swift
let updated = person.copy(name: "Ada", age: 37)
print(updated.description)
print(updated.isEqual(person))
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 数据类 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |

### 对象 {id="objects"}

对象会转换为带有私有 `init` 和静态 `shared` 访问器的 Swift 类。

```kotlin
// Kotlin
object O
```

```swift
// Swift
public class O : KotlinRuntime.KotlinBase {
    public static var shared: O {
        get {
            // ...
        }
    }
    private override init() {
        // ...
    }
}
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 对象 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |

### 伴生对象 {id="companion-objects"}

Kotlin 伴生对象会导出为单例对象，可以通过伴生对象类型的 `shared` 属性访问。

```kotlin
// Kotlin
class CompanionObjectClass {
    companion object {
        const val CONST_VAL_EXAMPLE = "123"
    }
}
```

```swift
// Swift
let value = classesandinterfaces.CompanionObjectClass.Companion.shared.CONST_VAL_EXAMPLE
```

具名伴生对象保留声明时的名称。`object` 也可以是密封类型层次结构中的子类型。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 伴生对象 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |

### 类型别名 {id="type-aliases"}

Kotlin 类型别名会按原样导出。

```kotlin
// Kotlin
typealias MyInt = Int
```

```swift
// Swift
public typealias MyInt = Swift.Int32
```

### 枚举 {id="enums"}

Kotlin 的 `enum class` 声明会导出为普通的 Swift 原生 `enum` 类型。

```kotlin
// Kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF)
}

val color = Color.RED
```

```swift
// Swift
public enum Color: Swift.CaseIterable, Swift.LosslessStringConvertible, Swift.RawRepresentable {
    case RED, GREEN, BLUE

    public var rgb: Swift.Int32 { get }
}
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 枚举类 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Enums.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/EnumsView.swift) |

### 密封类和密封接口 {id="sealed-classes-and-interfaces"}

Kotlin 中定义的密封类型层次结构会映射为 Swift 枚举，从而支持穷尽所有分支的 `switch` 语句。

Swift 导出会为每个密封类型生成一个 `sealedType()` 方法。该方法返回一个 Swift 枚举，其中的枚举项与该密封类型的直接子类一一对应。可以嵌套调用这些方法，匹配层次结构中更深层的子类型。

例如，在 Kotlin 中声明一个密封接口和相应的类层次结构。

```kotlin
// Kotlin
sealed interface Shape

class Circle : Shape {
    override fun toString(): String = "Circle"
}

class Rectangle : Shape {
    override fun toString(): String = "Rectangle"
}

fun createCircle(): Shape = Circle()
```

在 Swift 端，可以使用穷尽所有分支的 `switch`，无需提供 `default` 分支。

```swift
// Swift
let shape = createCircle()

let name = switch shape.sealedType() {
    case let .circle(type): "It's a \(type.value)"
    case let .rectangle(type): "It's a \(type.value)"
}
// name == "It's a Circle"
```

由于 `switch` 穷尽了所有分支，向密封类型层次结构添加新子类时，编译器会提醒你。这样就能及时处理新类型，避免依赖 `switch` 的 `default` 分支。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 密封类和密封接口 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/SealedTypes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/SealedTypesView.swift) |

### 内部类和嵌套类 {id="inner-and-nested-classes"}

Kotlin 嵌套类可以通过外层 Swift 类型访问，例如 `Outer.Nested()`。Kotlin 的 `inner` 类还需要外部类的实例。Swift 导出将其公开为初始化器参数 `outer__`。

```kotlin
// Kotlin
class Outer(val value: String) {
    class Nested
    inner class Inner
}
```

```swift
// Swift
let nested = Outer.Nested()
let inner = Outer.Inner(outer__: Outer(value: "example"))
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 内部类和嵌套类 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |

### 函数 {id="functions"}

Swift 导出会保留 Kotlin 函数名，并使用 Kotlin 形参名作为 Swift 实参标签。Kotlin 类型映射为对应的 Swift 类型。

```kotlin
// Kotlin
fun foo(a: Short, b: Bar) {}

fun baz(): Long = 0
```

```swift
// Swift
public func foo(a: Swift.Int16, b: Bar) -> Swift.Void {
    // ...
}

public func baz() -> Swift.Int64 {
    // ...
}
```

对于在根包之外声明的扩展函数，接收者会成为 Swift 的第一个实参。有关根包内的映射，请参阅[扩展](#extensions)。

Swift 导出不会在 Swift 端应用 Kotlin 形参的默认值。必须传入所有实参，包括有默认值的形参对应的实参，否则代码无法通过编译。要以更少的实参调用函数，请在 Kotlin 中提供重载。重载会保留 Kotlin 中的名称和标签，因此可能需要在 Swift 中显式转换数值字面量的类型以消除歧义。

```kotlin
// Kotlin
fun greet(name: String, times: Int = 1) {}
fun choose(value: Int) {}
fun choose(value: String) {}
```

```swift
// Swift
greet(name: "Kotlin", times: 1)
choose(value: 2 as Int32)
choose(value: "Kotlin")
```

Kotlin 值类导出后会保留为包装类，不会擦除为底层值。以下面的 Kotlin 声明为例，Swift 代码向工厂函数传入 `String`，得到一个 `Email` 包装对象。

```kotlin
// Kotlin
value class Email(val value: String) {
    val domain: String get() = value.substringAfter('@')
}

fun email(value: String): Email = Email(value)
```

```swift
// Swift
let address = email(value: "kotlin@jetbrains.com")
print(address.domain)
```

如果 Kotlin 函数要求传入 `Email`，请在 Swift 中传递 `Email` 包装对象，避免直接传入原始 `String`。

Kotlin 的 Lambda 形参会导出为 Swift 的 `@escaping` 闭包。可以在实参列表中直接传入闭包，也可以使用尾随闭包语法。返回函数类型的函数在 Swift 中会返回闭包。对于带接收者的 Lambda 表达式，Kotlin 接收者会成为闭包的第一个形参。

```kotlin
// Kotlin
fun transform(action: (String) -> String): String = action("Kotlin")
fun configure(block: StringBuilder.() -> Unit) {}
```

```swift
// Swift
let result = transform { value in "Hello, \(value)" }
configure { builder in builder.append("Swift") }
```

Kotlin 的 [`vararg`](functions.md#可变参数数量varargs) 形参会映射为 Swift 的可变数量参数。

```kotlin
// Kotlin
fun log(vararg messages: String)
```

```swift
// Swift
log(messages: "one", "two")
```

在 Swift 支持相应运算符的情况下，Kotlin 运算符会映射到 Swift 运算符。例如，`plus` 可以写成 `a + b`，`get` 可以写成 `a[index]`，`invoke` 可以写成 `a()`。有关 Kotlin 声明规则的更多信息，请参阅[运算符重载](operator-overloading.md)。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 顶层函数、重载、`vararg` 和默认实参 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Basics.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/BasicsView.swift) |
| 函数类型和 Lambda 表达式 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/FunctionTypes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/FunctionTypesView.swift) |
| 带接收者的 Lambda 表达式 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/ReceiverLambdas.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ReceiverLambdasView.swift) |
| 内联函数和 `crossinline` Lambda 表达式 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/InlineFunctions.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/InlineFunctionsView.swift) |
| 运算符函数 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Operators.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/OperatorsView.swift) |
| 上下文参数 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/ContextParameters.kt) | — |

### 属性 {id="properties"}

Kotlin 属性会转换为 Swift 属性。

```kotlin
// Kotlin
val a: Int = 0

var b: Short = 15

const val c: Int = 0
```

```swift
// Swift
public var a: Swift.Int32 {
    get {
        // ...
    }
}
public var b: Swift.Int16 {
    get {
        // ...
    }
    set {
        // ...
    }
}
public var c: Swift.Int32 {
    get {
        // ...
    }
}
```

带有 `private set` 的 Kotlin 属性在 Swift 中是只读的。与顶层函数一样，顶层属性可以通过所属包的命名空间访问。

> 为避免与继承自 `NSObject` 的成员冲突，名为 `description`、`debugDescription`、`hash` 或 `hashValue` 的成员属性会被省略。请注意，Swift 导出不会发出警告。访问这些名称的 Swift 代码仍能通过编译，但实际调用的是继承自 `NSObject` 的成员。可以重命名 Kotlin 属性，或使用 `@ObjCName(swiftName = "...")` 为导出的属性指定其他 Swift 名称。
>
{style="note"}

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 顶层属性 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Basics.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/BasicsView.swift) |
| 成员属性，包括 `private set` 和 `lateinit` | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |

### 构造函数 {id="constructors"}

构造函数会转换为 Swift 初始化器。

```kotlin
// Kotlin
class Foo(val prop: Int)
```

```swift
// Swift
public class Foo : KotlinRuntime.KotlinBase {
    public init(
        prop: Swift.Int32
    ) {
        // ...
    }
}
```

在 Swift 中调用初始化器时不会应用 Kotlin 的形参默认值，因此必须传入所有实参。标有 `@Throws` 的构造函数会导出为可抛出错误的初始化器，调用时需要使用 `try`。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 主构造函数、次构造函数和值类构造函数 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Classes.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ClassesView.swift) |
| 抛出异常的构造函数 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Exceptions.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ExceptionsView.swift) |

### 扩展 {id="extensions"}

在根包或 `rootPackage` 指定的包中声明的扩展会转换为 Swift 扩展。在其他 Kotlin 包中声明的扩展会导出为相应包命名空间内的静态函数，接收者成为第一个实参。这条规则同时适用于扩展函数和扩展属性，涵盖为普通 Kotlin 类、`String` 等平台类以及伴生对象定义的扩展。对于根包以外的扩展，需要通过包命名空间调用相应的静态函数或 getter。

```kotlin
// Kotlin, in the rootPackage
fun String.shout(): String = uppercase()
```

```kotlin
// Kotlin, in the com.example.extensions package
package com.example.extensions

fun String.whisper(): String = lowercase()
```

```swift
// Swift, the "com.example" rootPackage
let loud = "hello".shout()
let quiet = extensions.whisper("HELLO")
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 扩展 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Extensions.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ExtensionsView.swift) |

### 注解 {id="annotations"}

| Kotlin 注解 | Swift 导出 |
| ----------------------------| --------------------------------------------------------------------------------------------------------------------------------|
| `@ObjCName(name, swiftName)` | 重命名导出的声明，优先使用 `swiftName`。 |
| `@HiddenFromObjC` | 对 Swift 导出隐藏声明，对这些声明的引用可能转换为不可用的存根。 |
| `@ShouldRefineInSwift` | 忽略此注解，按常规名称导出声明，不在 Swift 中进一步调整。 |
| `@Deprecated` | `WARNING` 添加弃用标记，`ERROR` 将声明标为不可用，`HIDDEN` 则省略该声明。 |
| `@RequiresOptIn` | 使用 `@_spi(Marker)` 导出需要选择加入的公共 API。导入时使用 `@_spi(Marker) import Shared`。非公开的标记不会导出。 |
| `@Throws` | 添加 Swift 的 `throws`，用于[错误处理](#error-handling)。 |

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 注解和 KDoc | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Annotations.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/AnnotationsView.swift) |

### 可见性 {id="visibility"}

导出的 Swift API 只包含公共声明。Swift 无法访问 Kotlin 的 `internal` 和 `private` 声明。`protected` 成员在 Swift 中也不可见，包括在 Swift 子类中。

## 类型 {id="types"}

### 基本类型和字符串 {id="primitive-types-and-strings"}

Kotlin 基本类型映射到 Swift 中对应的类型。Kotlin 的 `Int` 对应 Swift 的 `Int32`。从 Swift 调用 Kotlin 函数时，请先将 Swift 的 `Int` 值转换为 `Int32`。Kotlin 的 `Char` 对应 `Unicode.UTF16.CodeUnit`，与 Swift 的 `Character` 不同。Kotlin 无符号类型在 Swift 中仍映射为相应的无符号类型。

| Kotlin | Swift |
|---|---|
| `Boolean` | `Bool` |
| `Byte`, `Short`, `Int`, `Long` | `Int8`, `Int16`, `Int32`, `Int64` |
| `UByte`, `UShort`, `UInt`, `ULong` | `UInt8`, `UInt16`, `UInt32`, `UInt64` |
| `Float`, `Double` | `Float`, `Double` |
| `Char` | `Unicode.UTF16.CodeUnit` |
| `String` | `String` |

```kotlin
// Kotlin
fun acceptInt(value: Int) {}
fun acceptChar(value: Char) {}
```

```swift
// Swift
acceptInt(value: Int32(42))
acceptChar(value: ("A" as NSString).character(at: 0))
```

Swift 和 Kotlin 之间传递字符串时会复制内容，不能依赖两端的对象标识相同。Kotlin 的 `Any` 映射为 `any _KotlinBridgeable`。基本类型值、字符串、集合和 Kotlin 对象都支持该桥接协议。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 基本类型、字符串和 `Any` | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Basics.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/BasicsView.swift) |

### 可空性 {id="nullability"}

Kotlin 可空类型直接映射到 Swift 可选类型。Swift 导出不会将可空基本类型装箱到包装类型中。例如，`Int?` 表示为 Swift 可选类型 `Int32?`，可空协议值则可以写成 `(any Repo)?`。

```kotlin
// Kotlin
fun accept(value: Int?): String? = value?.toString()
```

```swift
// Swift
let result: String? = accept(value: Optional<Int32>.some(42))
```

本例使用显式的 `Optional<Int32>.some(42)` 语法来展示跨语言边界传递的确切值。在普通 Swift 代码中，如果能推断出可选类型，可以直接写 `42`。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 可空性 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Basics.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/BasicsView.swift) |

### 集合 {id="collections"}

Kotlin 只读集合类型映射为 Swift 原生集合。Swift 导出会在跨语言边界传递集合时复制其中的值。

| Kotlin | Swift |
| -----------------------| ------------------------------------------|
| `List<T>` | `[T]` |
| `Set<T>` | `Set<T>` |
| `Map<K, V>` | `[K: V]` |
| `IntRange`, `LongRange` | `ClosedRange<Int32>`, `ClosedRange<Int64>` |
| `OpenEndRange<Int>` | `Range<Int32>` |

例如，`List<Int>` 转换为 `[Int32]`。`Map<Any, V>` 的键使用 `AnyHashable` 类型。Kotlin 的 `Array<T>` 和基本类型数组映射为不透明的 `ExportedKotlinPackages.kotlin.Array` 类型，无法从 Swift 构造此类对象。

> 不支持 `MutableList`、`MutableSet` 和 `MutableMap`。继承 `List`、`Set` 或 `Map` 的类型在导出时会被忽略（[KT-80416](https://youtrack.jetbrains.com/issue/KT-80416)），在 Swift 端也无法实例化（[KT-80417](https://youtrack.jetbrains.com/issue/KT-80417)）。
>
{style="warning"}

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 集合、区间和数组 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Collections.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/CollectionsView.swift) |

### 泛型 {id="generics"}

Swift 导出会擦除 Kotlin 泛型类型参数。生成的 Swift API 不保留 Kotlin 类型实参，需要将泛型结果强制转换回预期的 Swift 类型。没有显式上界的 `T` 表示为 `(any _KotlinBridgeable)?`，具有上界的类型参数则用其上界表示。例如，上界为 `Shape` 的参数可以接受 `Shape` 的实现，而 Swift 会拒绝无关的类型。

```kotlin
// Kotlin
class Box<T>(val value: T)
fun <T> convert(value: T): T = value
class Bounded<T : Shape>(val value: T)
```

```swift
// Swift
let box = Box(value: "text")
let value = box.value as! String
let converted = convert(value: 12) as! Int
```

Kotlin 的星投影和型变不会引入 Swift 泛型实参。Swift 使用擦除后的类型，在不同型变形式之间转换不会改变这一类型。

有些泛型声明完全不会导出。

* 带具化类型参数的函数。
* 具有递归类型上界（F-bound）或多个上界的泛型声明。
* 形参类型为使用具体类型实参实例化的泛型类（例如 `Box<String>`）的函数。以此类类型的集合作为形参也可能导致构建失败。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 泛型类和函数 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Generics.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/GenericsView.swift) |
| 带具化类型参数的函数和具体类型的包装类 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/InlineFunctions.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/InlineFunctionsView.swift) |
| 泛型类型的非泛型封装 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/GenericWrappers.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/GenericWrappersView.swift) |

### kotlin.Nothing {id=kotlin-nothing}

Kotlin 的 `Nothing` 类型会转换为 `Never` 类型。`Unit` 值映射到 Swift 的空元组 `()`。无法构造 `Nothing` 或 `Never` 类型的值。

```kotlin
// Kotlin
fun foo(): Nothing = TODO()

fun baz(input: Nothing) {}
```

```swift
// Swift
public func foo() -> Swift.Never {
    // ...
}

public func baz(input: Swift.Never) -> Void {
    // ...
}
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| `kotlin.Nothing` | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Basics.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/BasicsView.swift) |

### 平台类型和 cinterop 类型 {id="platform-and-cinterop-types"}

Foundation 和 UIKit 类型保留其 Swift 名称，例如 `NSDate` 和 `UIViewController`。生成的模块会导入相应的框架。Objective-C 协议保留其 Objective-C/Swift 名称，例如 `any NSCopying`。

Swift 导出不支持 C 结构体、C 枚举、`NSTimeInterval` 等平台类型别名，以及 POSIX 或 Darwin 类型。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 平台专用的 `expect` 声明 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Platform.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/PlatformView.swift) |

## 包 {id="packages"}

Kotlin 包会转换为嵌套的 Swift 枚举，以避免命名冲突。

```kotlin
// Kotlin
// bar.kt file in foo.bar package
fun callMeMaybe() {}
```

```kotlin
// Kotlin
// baz.kt file in foo.baz package
fun callMeMaybe() {}
```

```swift
// Swift
public extension foo.bar {
    public static func callMeMaybe() {}
}

public extension foo.baz {
    public static func callMeMaybe() {}
}

public enum foo {
    public enum bar {}

    public enum baz {}
}
```

顶层函数和属性会成为所在包对应枚举的静态成员。Swift 导出不会生成 `FileNameKt` 类。包命名空间由 `ExportedKotlinPackages` 提供。由于它通常会被重新导出，可以直接写 `foo.bar.callMeMaybe()`。当包名与 Swift 类型、模块或局部变量冲突时，请使用包含 `ExportedKotlinPackages` 的完全限定名。

设置 `rootPackage = "com.example"` 后，正好位于该包中的声明也可以在模块级别直接访问。其子包则可作为命名空间使用，例如 `feature.Foo`。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 使用 `rootPackage` 的顶层声明 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Basics.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/BasicsView.swift) |
| 从多个 Gradle 模块导出的声明 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Modules.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ModulesView.swift) |

## 并发 {id="concurrency"}

### 挂起函数 {id="suspending-functions"}

可以在 Swift 中调用 Kotlin 挂起代码。Kotlin 的[挂起函数](coroutines-basics.md#suspending-functions)和挂起函数类型会导出为对应的 Swift `async` 函数和函数类型。

```kotlin
// Kotlin
suspend fun hello(): String {
    delay(1000)
    return "Hello Swift! This is Kotlin."
}
```

```swift
// Swift
let msg = try await hello()
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 挂起函数 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Coroutines.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/CoroutinesView.swift) |

### 流 {id="flows"}

可以将 `kotlinx.coroutines` 中的流导出为 Swift 的 [`AsyncSequence`](https://developer.apple.com/documentation/Swift/AsyncSequence)。

```kotlin
// Kotlin
// Preserves the String type when exporting Flow
fun flowOfStrings(): Flow<String> = flowOf("hello", "any", "world")
```

```swift
// Swift
var actual: [String] = []

// Infers the String type from Kotlin
for try await element in flowOfStrings().asAsyncSequence() {
    actual.append(element)
}
```

对于 `Flow<T>`，Swift 导出还提供具有明确类型的 `any KotlinTypedFlow<T>` 封装。也可以使用更底层的 API，调用 `collect(collector:)` 并传入 Swift 实现的 `FlowCollector`，其 `emit` 方法需声明为 `async throws`。

`StateFlow<T>` 以 `KotlinTypedStateFlow<T>` 形式公开，具有类型明确的 `.value` 属性。`SharedFlow` 通过 `KotlinTypedSharedFlow` 封装公开，具有类型明确的 `replayCache`。`MutableStateFlow<T>` 公开可读写的 `.value` 和 `compareAndSet`，`MutableSharedFlow` 则公开 `emit(value:)` 和 `tryEmit(value:)`。Swift 无法直接创建 Kotlin 流。可以在 Kotlin 端公开一个创建并返回流的构建器，例如让它返回 `MutableStateFlow<String>`，再从 Swift 设置其 `.value`。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 流，包括 `StateFlow` 和 `SharedFlow` | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Coroutines.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/CoroutinesView.swift) |
| 在 Swift 中实现 Kotlin 流 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/SwiftImplementation.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/SwiftImplementationView.swift) |

### 取消 {id="cancellation"}

取消调用挂起函数或收集流的 Swift `Task` 时，Kotlin 协程也会被取消。Kotlin 挂起函数导出为 `async throws`，因此请使用 `try await` 调用。取消操作会以 `CancellationError` 的形式报告给 Swift。

使用 `asAsyncSequence()` 收集流时，会启动一个执行 `Flow.collect` 的 Kotlin `Job`。取消外层 Swift `Task` 也会取消收集操作。取消后，Swift 导出生成的代码不会等待 Kotlin `Job` 结束。因此，Kotlin 的 `finally` 块中的清理操作可能并发执行，甚至在 Swift `Task` 结束后仍继续运行。

```swift
// Swift
let task = Task {
    for try await tick in ticks().asAsyncSequence() {
        print("tick \(tick)")
    }
}

task.cancel()
_ = await task.result
// The Swift Task has finished, but Kotlin cleanup may still be running.
```

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 取消挂起函数和流的收集 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Coroutines.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/CoroutinesView.swift) |

### 协程调度器 {id="coroutine-dispatchers"}

默认情况下，从 Swift 调用 Kotlin 挂起函数或使用 `asAsyncSequence` 函数时，Kotlin 会创建一个使用 [`Dispatchers.Default`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-default.html) 调度器的协程上下文，并在其中执行导出的代码。

要在[其他调度器](coroutines-basics.md#coroutine-dispatchers)上运行导出的代码，请在 Kotlin 中使用 `withContext()` 函数切换协程上下文。例如：

```kotlin
suspend fun runOnMain(): Int = withContext(Dispatchers.Main) {
    delay(10L)
    42
}
```

## 错误处理 {id="error-handling"}

标有 `@Throws` 的函数和构造函数会导出为 Swift 的 `throws` 声明。在 `do` 块中使用 `try` 调用它们。由于 `kotlin.Throwable` 遵循 `Swift.Error` 协议，可以按具体类型捕获导出的 Kotlin 异常。

```kotlin
// Kotlin
@Throws(MyException::class)
fun save() {
    throw MyException()
}
```

```swift
// Swift
do {
    try save()
} catch let error as MyException {
    print(error.message)
} catch {
    print(error)
}
```

请注意以下几点。

* 如果抛出的 Kotlin 异常类型未导出，Swift 会以 `KotlinRuntimeSupport.KotlinError` 类型接收该异常。
* 如果非挂起函数会抛出异常但没有 `@Throws` 注解，调用时无需使用 `try`。然而，任何未捕获的异常都会终止进程，因此请尽量通过 `@Throws` 声明每种预期的异常。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| 异常和 `@Throws` | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/Exceptions.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/ExceptionsView.swift) |

## 跨语言继承 {id="cross-language-inheritance"}

Swift 导出支持跨语言继承。一个常见的使用场景是[反向导入](native-lib-import-stability.md#swift-library-import)模式，即在 Kotlin 中定义契约，在 Swift 端提供平台专用实现。当需要使用无法直接导入 Kotlin 的纯 Swift 库时，这种方式尤其有用。

要实现这种模式，请在 Kotlin 中声明一个接口和一个接受该接口实例的函数。在 Swift 端创建一个直接继承 Kotlin 运行时的 `KotlinBase` 类并遵循所导出协议的类。使用纯 Swift 库实现该接口，并将对象传回 Kotlin。下面以 CryptoKit 库为例。

1. 在 Kotlin 端声明一个接口和一个接受该接口实例的函数。

    ```kotlin
    // Kotlin
    interface CryptoProvider {
        fun hashMD5(input: String): String
    }

    fun processHash(provider: CryptoProvider, input: String): String = provider.hashMD5(input)
    ```

2. 在 Swift 端继承 `KotlinBase`，使用纯 Swift 库实现该接口，并将对象传回 Kotlin。

    ```swift
    // Swift
    import CryptoKit
    import Shared
    import KotlinRuntime

    final class IosCryptoProvider: KotlinBase, CryptoProvider {
        func hashMD5(input: String) -> String {
            guard let data = input.data(using: .utf8) else { return "failed" }
            return Insecure.MD5.hash(data: data).description
        }
    }

    let provider = IosCryptoProvider()

    // Calls the Kotlin function, which calls hashMD5() back in Swift
    print(processHash(provider: provider, input: "Hello, world!"))
    ```

Kotlin 收到 Swift 对象后，会将它当作普通的 Kotlin 接口实现，直接调用 Swift 代码。

参阅 Swift 导出示例项目中的相关代码。

| 示例 | Kotlin 端 | Swift 端 |
|---|---|---|
| Kotlin 端的契约 | [Kotlin 端](https://github.com/Kotlin/swift-export-sample/blob/master/shared/src/commonMain/kotlin/com/github/jetbrains/swiftexport/SwiftImplementation.kt) | [Swift 端](https://github.com/Kotlin/swift-export-sample/blob/master/appleApp/appleApp/Features/SwiftImplementationView.swift) |

## 后续步骤 {id="what-s-next"}

* [为项目配置 Swift 导出](native-swift-export-setup.md)
* [从 Objective-C 互操作迁移到 Swift 导出](native-swift-export-migration-guide.md)
