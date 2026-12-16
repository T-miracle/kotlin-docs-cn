[//]: # (title: 与 Swift/Objective-C 互操作)

> Objective-C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 Objective-C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}

Kotlin/Native 可通过 Objective-C 与 Swift 间接互操作。本文介绍如何在 Swift/Objective-C 代码中使用 Kotlin 声明，以及如何在 Kotlin 代码中使用 Objective-C 声明。

还可以参考以下资源。

* [Kotlin-Swift interopedia](https://github.com/kotlin-hands-on/kotlin-swift-interopedia) 收录了大量在 Swift 代码中使用 Kotlin 声明的示例。
* [与 Swift/Objective-C ARC 集成](native-arc-integration.md)详细介绍了 Kotlin 的追踪式垃圾回收器与 Objective-C 的自动引用计数（ARC）如何协同工作。

## 将 Swift/Objective-C 库导入 Kotlin {id=importing-swift-objective-c-libraries-to-kotlin}

在构建时正确导入 Objective-C 框架和库后，即可在 Kotlin 代码中使用它们。系统框架默认已导入。详情请参阅以下文档。

* [创建并配置库的定义文件](native-definition-file.md)
* [为原生库配置编译](https://kotlinlang.org/docs/multiplatform/multiplatform-configure-compilations.html#configure-interop-with-native-languages)

如果 Swift 库使用 `@objc` 将 API 导出到 Objective-C，就可以在 Kotlin 代码中使用它。目前还不支持直接导入纯 Swift 模块。

## 在 Swift/Objective-C 中使用 Kotlin {id="using-kotlin-in-swiftobjective-c"}

将 Kotlin 模块编译为框架后，就可以在 Swift/Objective-C 代码中使用它。

* 参阅[构建最终的原生二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html#declare-binaries)，了解如何声明二进制文件。
* 查看[Kotlin Multiplatform 示例项目](https://github.com/Kotlin/kmm-basic-sample)。

### 对 Objective-C 和 Swift 隐藏 Kotlin 声明 {id="hide-kotlin-declarations-from-objective-c-and-swift"}

<primary-label ref="experimental-opt-in"/>

为了让 Kotlin 代码更便于 Swift/Objective-C 使用，可以通过 `@HiddenFromObjC` 注解向 Objective-C 和 Swift 隐藏 Kotlin 声明。该注解会禁止将相应的函数或属性导出到 Objective-C。

也可以使用 `internal` 修饰符，将 Kotlin 声明的可见范围限制在当前编译模块内。如果希望其他 Kotlin 模块仍能访问这些声明，只对 Objective-C 和 Swift 隐藏它们，请使用 `@HiddenFromObjC`。

[查看 Kotlin-Swift interopedia 中的示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/overview/HiddenFromObjC.md)。

### 在 Swift 中优化 API {id="use-refining-in-swift"}

<primary-label ref="experimental-opt-in"/>

`@ShouldRefineInSwift` 便于你用 Swift 编写的封装替代 Kotlin 声明。此注解会在生成的 Objective-C API 中将函数或属性标记为 `swift_private`。这些声明会获得 `__` 前缀，在 Swift 中默认隐藏。

你仍可以在 Swift 代码中使用这些声明，封装出符合 Swift 惯例的 API，但 Xcode 不会在自动补全列表中建议这些声明。

* 有关在 Swift 中优化 Objective-C 声明的更多信息，请参阅[Apple 官方文档](https://developer.apple.com/documentation/swift/improving-objective-c-api-declarations-for-swift)。
* 有关使用 `@ShouldRefineInSwift` 注解的示例，请参阅 [Kotlin-Swift interopedia](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/overview/ShouldRefineInSwift.md)。

### 更改声明名称 {id="change-declaration-names"}

<primary-label ref="experimental-opt-in"/>

如果不想重命名 Kotlin 声明，可以使用 `@ObjCName` 注解。该注解指示 Kotlin 编译器为标注的类、接口或其他 Kotlin 实体使用自定义的 Objective-C 和 Swift 名称。

```kotlin
@ObjCName(swiftName = "MySwiftArray")
class MyKotlinArray {
    @ObjCName("index")
    fun indexOf(@ObjCName("of") element: String): Int = TODO()
}

// Usage with the ObjCName annotations
let array = MySwiftArray()
let index = array.index(of: "element")
```

[查看 Kotlin-Swift interopedia 中的另一个示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/overview/ObjCName.md)。

### 使用 KDoc 注释提供文档 {id="provide-documentation-with-kdoc-comments"}

文档对于理解 API 至关重要。为共享的 Kotlin API 提供文档，可以向用户说明使用方法、注意事项等。

生成 Objective-C 头文件时，Kotlin 代码中的 [KDoc](kotlin-doc.md) 注释会转换为相应的 Objective-C 注释。以下面的 Kotlin 代码及其 KDoc 注释为例。

```kotlin
/**
 * Prints the sum of the arguments.
 * Properly handles the case when the sum doesn't fit in 32-bit integer.
 */
fun printSum(a: Int, b: Int) = println(a.toLong() + b)
```

生成的 Objective-C 头文件会包含相应的注释。

```objc
/**
 * Prints the sum of the arguments.
 * Properly handles the case when the sum doesn't fit in 32-bit integer.
 */
+ (void)printSumA:(int32_t)a b:(int32_t)b __attribute__((swift_name("printSum(a:b:)")));
```

KDoc 注释会嵌入 klib，生成 Apple 框架时再从 klib 中提取。这样，Xcode 等 IDE 的自动补全功能就会显示类和方法的注释。跳转到 `.h` 文件中的函数定义时，还可以看到 `@param`、`@return` 等标签对应的注释。

已知限制如下。

* 只有使用 `-Xexport-kdoc` 选项编译的依赖项才会导出文档。使用此选项编译的库可能与其他编译器版本不兼容。
* 大部分 KDoc 注释会原样导出，但许多 KDoc 块标签（例如 `@property`）尚不受支持。

如有需要，可以在 Gradle 构建文件的 `binaries {}` 块中停用从 klib 向生成的 Apple 框架导出 KDoc 注释的功能。

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

kotlin {
    iosArm64 {
        binaries {
            framework {
                baseName = "sdk"
                @OptIn(ExperimentalKotlinGradlePluginApi::class)
                exportKdoc.set(false)
            }
        }
    }
}
```

## 映射关系 {id="mappings"}

下表列出了 Kotlin 与 Swift/Objective-C 中各个概念之间的双向映射关系。

表中的 `->` 和 `<-` 表示只支持箭头所指的单向映射。

| Kotlin                 | Swift                            | Objective-C                      | 说明                                                                              |
|------------------------|----------------------------------|----------------------------------|------------------------------------------------------------------------------------|
| `class`                | `class`                          | `@interface`                     | [说明](#classes)                                                                   |
| `interface`            | `protocol`                       | `@protocol`                      |                                                                                    |
| `constructor`/`create` | 初始化器 | 初始化器 | [说明](#initializers) |
| 属性 | 属性 | 属性 | [说明 1](#top-level-functions-and-properties)、[说明 2](#setters) |
| 方法 | 方法 | 方法 | [说明 1](#top-level-functions-and-properties)、[说明 2](#method-names-translation) |
| `enum class`           | `class`                          | `@interface`                     | [说明](#enums)                                                                     |
| `suspend` ->           | `completionHandler:`/ `async`    | `completionHandler:`             | [说明 1](#errors-and-exceptions), [说明 2](#suspending-functions)                  |
| `@Throws fun`          | `throws`                         | `error:(NSError**)error`         | [说明](#errors-and-exceptions)                                                     |
| 扩展 | 扩展 | 分类成员 | [说明](#extensions-and-category-members) |
| `companion` 成员 <- | 类方法或类属性 | 类方法或类属性 | |
| `null`                 | `nil`                            | `nil`                            |                                                                                    |
| 单例 | `shared` 或 `companion` 属性 | `shared` 或 `companion` 属性 | [说明](#kotlin-singletons) |
| 基本类型 | 基本类型或 `NSNumber` | | [说明](#primitive-types) |
| `Unit` 返回类型 | `Void` | `void` | |
| `String`               | `String`                         | `NSString`                       | [说明](#strings)                                                                   |
| `String`               | `NSMutableString`                | `NSMutableString`                | [说明](#nsmutablestring)                                                           |
| `List`                 | `Array`                          | `NSArray`                        |                                                                                    |
| `MutableList`          | `NSMutableArray`                 | `NSMutableArray`                 |                                                                                    |
| `Set`                  | `Set`                            | `NSSet`                          |                                                                                    |
| `MutableSet`           | `NSMutableSet`                   | `NSMutableSet`                   | [说明](#collections)                                                               |
| `Map`                  | `Dictionary`                     | `NSDictionary`                   |                                                                                    |
| `MutableMap`           | `NSMutableDictionary`            | `NSMutableDictionary`            | [说明](#collections)                                                               |
| 函数类型 | 函数类型 | 块指针类型 | [说明](#function-types) |
| 内联类 | 不支持 | 不支持 | [说明](#unsupported) |

### 类 {id="classes"}

#### 名称转换 {id="name-translation"}

Objective-C 类导入 Kotlin 时保留原名。协议则导入为接口，名称加上 `Protocol` 后缀。例如，`@protocol Foo` 导入为 `interface FooProtocol`。这些类和接口都位于[构建配置中指定](#importing-swift-objective-c-libraries-to-kotlin)的包中。预配置的系统框架使用 `platform.*` 包。

Kotlin 类和接口导入 Objective-C 时，名称会加上根据框架名称生成的前缀。

Objective-C 不支持在框架中使用包。如果 Kotlin 编译器在同一框架中发现不同包内存在同名的 Kotlin 类，就会重命名这些类。重命名算法尚未稳定，可能随 Kotlin 版本变化。为避免依赖该算法，可以自行重命名框架中存在冲突的 Kotlin 类。

#### 强链接 {id="strong-linking"}

只要在 Kotlin 源码中使用了 Objective-C 类，该类就会被标记为强链接符号。生成的构件会以强外部引用的形式引用相关符号。

这意味着应用启动时会尝试动态链接这些符号。如果某个符号在特定设备或操作系统版本上不可用，即使运行时从未用到它，应用也会崩溃。

为避免出现“Symbol not found”错误，可以编写 Swift 或 Objective-C 封装，在其中检查该类是否确实可用。[查看 Compose Multiplatform 框架如何实现这一变通方案](https://github.com/JetBrains/compose-multiplatform-core/pull/1278/files)。

### 初始化器 {id="initializers"}

Swift/Objective-C 初始化器导入 Kotlin 后，会成为构造函数或名为 `create` 的工厂方法。在 Objective-C 分类或 Swift 扩展中声明的初始化器会采用后一种方式，因为 Kotlin 不支持扩展构造函数。

> 将 Swift 初始化器导入 Kotlin 之前，记得为其添加 `@objc` 注解。
>
{style="tip"}

Kotlin 构造函数导入 Swift/Objective-C 后会成为初始化器。

### Setter {id="setters"}

如果 Objective-C 中的可写属性 `foo` 重写了超类中的只读属性，Kotlin 会通过 `setFoo()` 方法表示其写入操作。将协议中的只读属性实现为可变属性时也遵循同样的规则。

### 顶层函数和属性 {id="top-level-functions-and-properties"}

Kotlin 的顶层函数和属性可以通过特殊类的成员来访问。每个 Kotlin 文件都会转换为这样一个类。例如：

```kotlin
// MyLibraryUtils.kt
package my.library

fun foo() {}
```

在 Swift 中可以这样调用 `foo()` 函数。

```swift
MyLibraryUtilsKt.foo()
```

Kotlin-Swift interopedia 提供了访问 Kotlin 顶层声明的示例。

* [顶层函数](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/overview/Top-level%20functions.md)
* [顶层只读属性](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/functionsandproperties/Top-level%20val%20properties.md)
* [顶层可变属性](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/functionsandproperties/Top-level%20mutable%20var%20properties.md)

### 方法名转换 {id="method-names-translation"}

通常，Swift 的实参标签和 Objective-C 的选择器片段都映射为 Kotlin 形参名。由于这些概念与形参名的语义不同，Swift/Objective-C 方法导入 Kotlin 后有时会发生签名冲突。此时可以在 Kotlin 中使用具名实参来区分这些方法。例如：

```swift
[player moveTo:LEFT byMeters:17]
[player moveTo:UP byInches:42]
```

对应的 Kotlin 调用如下。

```kotlin
player.moveTo(LEFT, byMeters = 17)
player.moveTo(UP, byInches = 42)
```

`kotlin.Any` 中的函数与 Swift/Objective-C 的映射关系如下。

| Kotlin       | Swift          | Objective-C   |
|--------------|----------------|---------------|
| `equals()` | `isEqual(_:)` | `isEqual:` |
| `hashCode()` | `hash`         | `hash`        |
| `toString()` | `description`  | `description` |

[查看 Kotlin-Swift interopedia 中使用数据类的示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/classesandinterfaces/Data%20classes.md)。

借助[`@ObjCName` 注解](#change-declaration-names)，可以为 Swift 或 Objective-C 指定更符合其惯例的名称，同时保留 Kotlin 声明的原名。

### 错误和异常 {id="errors-and-exceptions"}

Kotlin 的所有异常都是非受检异常，编译器不要求调用方显式处理异常。Swift 则会在编译时检查错误处理。因此，如果 Swift 或 Objective-C 代码需要调用可能抛出异常的 Kotlin 方法，应为该方法添加 `@Throws` 注解，列出预期抛出的异常类。

编译为 Swift/Objective-C 框架时，带有或继承了 `@Throws` 注解的非挂起函数，在 Objective-C 中表示为可以产生 `NSError*` 的方法，在 Swift 中表示为带有 `throws` 的方法。对于 `suspend` 函数，完成处理函数中始终包含一个 `NSError*` 或 `Error` 参数。

如果从 Swift/Objective-C 调用的 Kotlin 函数抛出的异常是 `@Throws` 中列出的类或其子类的实例，该异常就会以 `NSError` 的形式传播。其他传播到 Swift/Objective-C 的 Kotlin 异常会被视为未处理异常，导致程序终止。

没有 `@Throws` 注解的 `suspend` 函数只会将 `CancellationException` 作为 `NSError` 传播。没有 `@Throws` 注解的非挂起函数不会传播任何 Kotlin 异常。

注意，目前还没有实现反向转换。可能抛出错误的 Swift/Objective-C 方法导入 Kotlin 后，不会自动转换为抛出异常的方法。

[查看 Kotlin-Swift interopedia 中的示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/overview/Exceptions.md)。

### 枚举 {id="enums"}

Kotlin 枚举导入 Objective-C 时表示为 `@interface`，导入 Swift 时表示为 `class`。每个枚举值都有对应的属性。以下面的 Kotlin 代码为例。

```kotlin
// Kotlin
enum class Colors {
    RED, GREEN, BLUE
}
```

在 Swift 中可以这样访问该枚举类的属性。

```swift
// Swift
Colors.red
Colors.green
Colors.blue
```

要在 Swift 的 `switch` 语句中使用 Kotlin 枚举变量，请提供 `default` 分支，以免编译报错。

```swift
switch color {
    case .red: print("It's red")
    case .green: print("It's green")
    case .blue: print("It's blue")
    default: fatalError("No such color")
}
```

[查看 Kotlin-Swift interopedia 中的另一个示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/classesandinterfaces/Enum%20classes.md)。

### 挂起函数 {id="suspending-functions"}

<primary-label ref="experimental-opt-in"/>

在生成的 Objective-C 头文件中，Kotlin [挂起函数](coroutines-basics.md)（`suspend`）表示为带有回调的函数。这种回调在 Swift/Objective-C 中称为[完成处理函数](https://developer.apple.com/documentation/swift/calling_objective-c_apis_asynchronously)。

从 Swift 5.5 开始，也可以在 Swift 中将 Kotlin 的 `suspend` 函数作为 `async` 函数调用，无需使用完成处理函数。此功能目前仍处于早期实验阶段，存在一些限制。详情请参阅[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-47610)。

* 参阅[Swift 文档中有关 `async`/`await` 机制的介绍](https://docs.swift.org/swift-book/LanguageGuide/Concurrency.html)。
* 在 [Kotlin-Swift interopedia](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/coroutines/Suspend%20functions.md) 中查看示例以及对实现了相同功能的第三方库的建议。

### 扩展和分类成员 {id="extensions-and-category-members"}

Objective-C 分类（category）和 Swift 扩展的成员通常会作为扩展导入 Kotlin。因此，无法在 Kotlin 中重写这些声明，扩展中定义的初始化器也不能用作 Kotlin 构造函数。

> 目前有两个例外。从 Kotlin 1.8.20 开始，如果分类成员与 AppKit 框架的 `NSView` 类或 UIKit 框架的 `UIView` 类声明在同一个头文件中，这些成员就会作为对应类的成员导入。因此，可以在 `NSView` 或 `UIView` 的子类中重写这些方法。
>
{style="note"}

为普通 Kotlin 类定义的扩展导入 Swift 时仍为扩展，导入 Objective-C 时则成为分类成员。为其他类型定义的 Kotlin 扩展会作为带有额外接收者参数的[顶层声明](#top-level-functions-and-properties)处理。这些类型包括以下几种。

* Kotlin 的 `String` 类型
* Kotlin 集合类型及其子类型
* Kotlin 的 `interface` 类型
* Kotlin 基本类型
* Kotlin 的 `inline` 类
* Kotlin 的 `Any` 类型
* Kotlin 函数类型及其子类型
* Objective-C 类和协议

[查看 Kotlin-Swift interopedia 中的一组示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/tree/main/docs/extensions)。

### Kotlin 单例 {id="kotlin-singletons"}

使用 `object` 声明（包括 `companion object` 声明）创建的 Kotlin 单例，导入 Swift/Objective-C 后会成为只有一个实例的类。

可以分别通过 `shared` 和 `companion` 属性访问单例对象和伴生对象的实例。

以下面的 Kotlin 代码为例。

```kotlin
object MyObject {
    val x = "Some value"
}

class MyClass {
    companion object {
        val x = "Some value"
    }
}
```

可以这样访问这些对象：

```swift
MyObject.shared
MyObject.shared.x
MyClass.companion
MyClass.Companion.shared
```

> 在 Objective-C 中通过 `[MySingleton mySingleton]`、在 Swift 中通过 `MySingleton()` 访问对象的方式均已弃用。
> 
{style="note"}

Kotlin-Swift interopedia 中还有更多示例。

* [如何使用 `shared` 访问 Kotlin 对象](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/classesandinterfaces/Objects.md)
* [如何在 Swift 中访问 Kotlin 伴生对象的成员](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/classesandinterfaces/Companion%20objects.md)。

### 基本类型 {id="primitive-types"}

装箱后的 Kotlin 基本类型会映射到专用的 Swift/Objective-C 类。例如，装箱后的 `kotlin.Int` 在 Swift 中表示为 `KotlinInt` 类的实例，在 Objective-C 中则表示为 `${prefix}Int` 的实例，其中 `prefix` 为框架名称前缀。这些类都继承自 `NSNumber`，因此其实例也是 `NSNumber`，支持相应的全部操作。

Swift/Objective-C 中用作形参或返回值类型的 `NSNumber` 不会自动转换为 Kotlin 基本类型。这是因为 `NSNumber` 无法提供有关底层基本类型的充分信息，例如无法静态判断它包装的是 `Byte`、`Boolean` 还是 `Double`。因此，需要[手动在 Kotlin 基本类型值与 `NSNumber` 之间转换](#casting-between-mapped-types)。

### 字符串 {id="strings"}

Kotlin 的 `String` 传给 Swift 时，首先会导出为 Objective-C 对象，之后 Swift 编译器还会复制一次，以便转换为 Swift 字符串。这个过程会带来额外的运行时开销。

要避免这项开销，可以在 Swift 中直接将 Kotlin 字符串作为 Objective-C 的 `NSString` 访问。[查看转换示例](#see-the-conversion-example)。

#### NSMutableString

在 Kotlin 中不能直接使用 Objective-C 的 `NSMutableString` 类。所有 `NSMutableString` 实例传给 Kotlin 时都会被复制。

### 集合 {id="collections"}

#### Kotlin -> Objective-C -> Swift

将 Kotlin 集合传给 Swift 时，首先会将其转换为对应的 Objective-C 集合。然后 Swift 编译器会复制整个集合，按[映射表](#mappings)将其转换为 Swift 原生集合。

最后这步转换会带来性能开销。要避免这项开销，请在 Swift 中使用 Kotlin 集合时，将其显式转换为对应的 Objective-C 类型，即 `NSDictionary`、`NSArray` 或 `NSSet`。

##### 查看转换示例 {id="see-the-conversion-example" initial-collapse-state="collapsed" collapsible="true"}

以下面的 Kotlin 声明为例。

```kotlin
val map: Map<String, String>
```

在 Swift 中，可以这样使用：

```Swift
map[key]?.count ?? 0
```

这里，`map` 隐式转换为 Swift 的 `Dictionary`，其中的字符串值也会映射为 Swift 的 `String`，从而带来性能开销。

要避免转换，请将 `map` 显式转换为 Objective-C 的 `NSDictionary`，并将其中的值作为 `NSString` 访问。

```Swift
let nsMap: NSDictionary = map as NSDictionary
(nsMap[key] as? NSString)?.length ?? 0
```

这样就能确保 Swift 编译器不会执行额外的转换。

#### Swift -> Objective-C -> Kotlin

除了 `NSMutableSet` 和 `NSMutableDictionary` 外，Swift/Objective-C 集合都会按照[映射表](#mappings)中的规则映射到 Kotlin。

`NSMutableSet` 不会转换为 Kotlin 的 `MutableSet`。要向 Kotlin 传入 `MutableSet`，必须显式创建这种 Kotlin 集合。例如，在 Kotlin 中使用 `mutableSetOf()` 函数，在 Swift 中使用 `KotlinMutableSet` 类，或在 Objective-C 中使用 `${prefix}MutableSet` 类（`prefix` 为框架名称前缀）。`MutableMap` 也遵循同样的规则。

[查看 Kotlin-Swift interopedia 中的示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/overview/Collections.md)。

### 函数类型 {id="function-types"}

Kotlin 中具有函数类型的对象（例如 Lambda 表达式）在 Swift 中转换为闭包，在 Objective-C 中转换为块。[查看 Kotlin-Swift interopedia 中使用 Lambda 表达式的 Kotlin 函数示例](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/functionsandproperties/Functions%20returning%20function%20type.md)。

转换函数声明和转换函数类型时，形参类型和返回类型的映射规则有所不同。转换函数类型时，基本类型映射为装箱后的形式，Kotlin 的 `Unit` 返回值在 Swift/Objective-C 中则表示为对应的 `Unit` 单例。该单例的获取方式与其他 Kotlin `object` 相同。请参阅[上表](#mappings)中的单例条目。

以下面的 Kotlin 函数为例。

```kotlin
fun foo(block: (Int) -> Unit) { ... }
```

它在 Swift 中表示如下。

```swift
func foo(block: (KotlinInt) -> KotlinUnit)
```

可以这样调用它：

```swift
foo {
    bar($0 as! Int32)
    return KotlinUnit()
}
```

#### Objective-C 块类型中的显式形参名 {id="explicit-parameter-names-in-objective-c-block-types"}
<primary-label ref="experimental-opt-in"/>

在导出的 Objective-C 头文件中，可以为 Kotlin 函数类型添加显式形参名。这样，在 Objective-C 块中调用 Objective-C 函数时，Xcode 的自动补全功能会建议这些名称。这有助于避免 Clang 对生成的块发出警告。

要启用显式形参名，请在 `gradle.properties` 文件中添加以下[二进制选项](native-binary-options.md)。

```none
kotlin.native.binary.objcExportBlockExplicitParameterNames=true
```

以下面的 Kotlin 代码为例。

```kotlin
// Kotlin:
fun greetUser(block: (name: String) -> Unit) = block("John")
```

Kotlin 会将函数类型中的形参名传递给 Objective-C 块类型，供 Xcode 在补全建议中使用。

```objc
// Objective-C:
greetUserBlock:^(NSString *name) {
    // ...
};
```

> 此选项仅影响 Objective-C 互操作。它适用于在 Xcode 中从 Objective-C 调用生成的 Objective-C 代码的场景，通常不影响来自 Swift 的调用。
>
{style="note"}

### 泛型 {id="generics"}

Objective-C 支持在类上定义“轻量级泛型”，功能相对有限。Swift 可以导入类上定义的泛型，为编译器提供额外的类型信息。

Objective-C、Swift 与 Kotlin 对泛型的支持各有不同，因此转换时难免会丢失一些信息。对于受支持的特性，仍会保留有用的类型信息。

有关在 Swift 中使用 Kotlin 泛型的具体示例，请参阅 [Kotlin-Swift interopedia](https://github.com/kotlin-hands-on/kotlin-swift-interopedia/blob/main/docs/overview/ShouldRefineInSwift.md)。

#### 限制 {id="limitations"}

Objective-C 泛型并未覆盖 Kotlin 或 Swift 泛型的所有功能，因此转换时会丢失部分信息。

只能在类上定义泛型，不能在接口（Objective-C 和 Swift 中的协议）或函数上定义泛型。

#### 可空性 {id="nullability"}

Kotlin 和 Swift 都将可空性作为类型定义的一部分，而 Objective-C 在类型的方法和属性上定义可空性。以下面的 Kotlin 代码为例。

```kotlin
class Sample<T>() {
    fun myVal(): T
}
```

在 Swift 中表示如下。

```swift
class Sample<T>() {
    fun myVal(): T?
}
```

为了支持可能为空的类型，Objective-C 头文件需要将 `myVal` 的返回值声明为可空。

如果泛型类型 _绝不_ 应为 `null`，可以在定义泛型类时添加非空类型约束，避免出现这种情况。

```kotlin
class Sample<T : Any>() {
    fun myVal(): T
}
```

这会强制 Objective-C 头文件将 `myVal` 标记为非空。

#### 型变 {id="variance"}

Objective-C 允许将泛型声明为协变或逆变。Swift 不支持型变。如有需要，可以对来自 Objective-C 的泛型类进行强制类型转换。

```kotlin
data class SomeData(val num: Int = 42) : BaseData()
class GenVarOut<out T : Any>(val arg: T)
```

```swift
let variOut = GenVarOut<SomeData>(arg: sd)
let variOutAny : GenVarOut<BaseData> = variOut as! GenVarOut<BaseData>
```

#### 约束 {id="constraints"}

在 Kotlin 中，可以为泛型类型参数指定上界。Objective-C 也支持上界，但无法处理较复杂的情况。目前 Kotlin 与 Objective-C 的互操作机制尚不支持上界，只有一个例外：非空上界会使对应的 Objective-C 方法返回值和属性不可空。

#### 停用泛型 {id="to-disable"}

如果不希望生成的框架头文件包含泛型，请在构建文件中添加以下编译器选项。

```kotlin
binaries.framework {
    freeCompilerArgs += "-Xno-objc-generics"
}
```

### 前向声明 {id="forward-declarations"}

使用 `objcnames.classes` 和 `objcnames.protocols` 包可以导入前向声明。例如，某个 Objective-C 库的包名为 `library.package`，其中包含 `objcprotocolName` 的前向声明。要导入它，请使用专门的前向声明包，即 `import objcnames.protocols.objcprotocolName`。

假设有两个 Objective-C 互操作库，其中一个使用 `objcnames.protocols.ForwardDeclaredProtocolProtocol`，另一个在不同的包中提供实际实现。

```ObjC
// First objcinterop library
#import <Foundation/Foundation.h>

@protocol ForwardDeclaredProtocol;

NSString* consumeProtocol(id<ForwardDeclaredProtocol> s) {
    return [NSString stringWithUTF8String:"Protocol"];
}
```

```ObjC
// Second objcinterop library
// Header:
#import <Foundation/Foundation.h>
@protocol ForwardDeclaredProtocol
@end
// Implementation:
@interface ForwardDeclaredProtocolImpl : NSObject <ForwardDeclaredProtocol>
@end

id<ForwardDeclaredProtocol> produceProtocol() {
    return [ForwardDeclaredProtocolImpl new];
}
```

要在两个库之间传递对象，请在 Kotlin 代码中使用 `as` 进行显式类型转换。

```kotlin
// Kotlin code:
fun test() {
    consumeProtocol(produceProtocol() as objcnames.protocols.ForwardDeclaredProtocolProtocol)
}
```

> 只有对应的实际类才能转换为 `objcnames.protocols.ForwardDeclaredProtocolProtocol`，否则会报错。
>
{style="note"}

## 在具有映射关系的类型之间转换 {id="casting-between-mapped-types"}

编写 Kotlin 代码时，可能需要将对象从 Kotlin 类型转换为对应的 Swift/Objective-C 类型，或执行反向转换。此时可以使用[`as` 类型转换](typecasts.md#unsafe-cast-operator)。例如：

```kotlin
@file:Suppress("CAST_NEVER_SUCCEEDS")
import platform.Foundation.*

val nsNumber = 42 as NSNumber
val nsArray = listOf(1, 2, 3) as NSArray
val nsString = "Hello" as NSString
val string = nsString as String
```

IDE 可能会误报“This cast can never succeed”警告。此时可以使用 `@Suppress("CAST_NEVER_SUCCEEDS")` 注解。

## 继承 {id="subclassing"}

### 在 Swift/Objective-C 中继承 Kotlin 类和接口 {id="subclassing-kotlin-classes-and-interfaces-from-swiftobjective-c"}

Swift/Objective-C 的类和协议可以继承相应的 Kotlin 类和接口。

### 在 Kotlin 中继承 Swift/Objective-C 类和协议 {id="subclassing-swiftobjective-c-classes-and-protocols-from-kotlin"}

Kotlin 的 `final` 类可以继承 Swift/Objective-C 类并实现协议。目前还不支持非 `final` 的 Kotlin 类继承 Swift/Objective-C 类型，因此无法基于此类类型声明复杂的类层次结构。

可以使用 Kotlin 的 `override` 关键字重写普通方法。重写方法的形参名必须与被重写的方法一致。

有时需要重写初始化器，例如在继承 `UIViewController` 时。对于导入为 Kotlin 构造函数的初始化器，可以使用标有 `@OverrideInit` 注解的 Kotlin 构造函数进行重写。

```swift
class ViewController : UIViewController {
    @OverrideInit constructor(coder: NSCoder) : super(coder)

    ...
}
```

重写构造函数的形参名和类型必须与被重写的构造函数一致。

要重写在 Kotlin 中签名冲突的不同方法，可以为类添加 `@ObjCSignatureOverride` 注解。如果从 Objective-C 类继承的多个函数的形参类型相同但形参名不同，该注解会指示 Kotlin 编译器忽略重载冲突。

默认情况下，Kotlin/Native 编译器不允许通过 `super()` 调用 Objective-C 的非指定初始化器。如果 Objective-C 库未正确标记指定初始化器，这可能会造成不便。要停用这些编译器检查，请在库的[`.def` 文件](native-definition-file.md)中添加 `disableDesignatedInitializerChecks = true`。

## C 语言特性 {id="c-features"}

如果库使用了不安全指针、结构体等纯 C 语言特性，请参阅[与 C 互操作](native-c-interop.md)中的示例。

## 不支持的特性 {id="unsupported"}

Kotlin 的部分语言特性尚未映射到 Objective-C 或 Swift 的对应特性。目前，生成的框架头文件无法正确公开以下内容。

* 内联类（实参映射为底层基本类型或 `id`）。
* 实现 Kotlin 标准集合接口（`List`、`Map`、`Set`）的自定义类及其他特殊类。
* Objective-C 类的 Kotlin 子类。
