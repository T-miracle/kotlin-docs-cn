[//]: # (title: 将 Kotlin/Native 用作 Apple 框架)

> Objective-C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 Objective-C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}

Kotlin/Native 支持与 Swift/Objective-C 双向互操作。你既可以在 Kotlin 代码中使用 Objective-C 框架和库，也可以在 Swift/Objective-C 代码中使用 Kotlin 模块。

Kotlin/Native 预先导入了一组系统框架。你也可以自行导入现有框架，在 Kotlin 中使用它们。本教程介绍如何创建自己的框架，以及如何在 macOS 和 iOS 上的 Swift/Objective-C 应用中使用 Kotlin/Native 代码。

你将学习以下内容。

* [创建 Kotlin 库并将其编译为框架](#create-a-kotlin-library)
* [查看生成的 Swift/Objective-C API 代码](#generated-framework-headers)
* [在 Objective-C 中使用框架](#use-code-from-objective-c)
* [在 Swift 中使用框架](#use-code-from-swift)

可以直接在命令行中生成 Kotlin 框架，也可以使用脚本文件（例如 `.sh` 或 `.bat`）来完成。但对包含数百个文件和库的大型项目而言，这种方法难以维护。使用构建系统可以简化这一过程。它可以下载并缓存 Kotlin/Native 编译器二进制文件、库及其传递依赖项，还可以运行编译器和测试。Kotlin/Native 支持使用 [Gradle](https://gradle.org) 构建系统，具体通过[Kotlin Multiplatform 插件](gradle-configure-project.md#targeting-multiple-platforms)实现。

> 如果使用 Mac 并希望为 iOS 或其他 Apple 目标平台创建和运行应用，还需要先安装[Xcode 命令行工具](https://developer.apple.com/download/)，启动 Xcode 并接受许可条款。
>
{style="note"}

## 创建 Kotlin 库 {id="create-a-kotlin-library"}

> 有关详细的入门步骤，以及如何创建 Kotlin/Native 项目并在 IntelliJ IDEA 中打开它，请参阅[Kotlin/Native 入门](native-get-started.md#using-gradle)教程。
>
{style="tip"}

Kotlin/Native 编译器可以根据 Kotlin 代码为 macOS 和 iOS 生成框架。生成的框架包含供 Swift/Objective-C 使用所需的全部声明和二进制文件。

首先创建一个 Kotlin 库。

1. 在 `src/nativeMain/kotlin` 目录下创建 `lib.kt` 文件，并写入以下库代码。

   ```kotlin
   package example
    
   object Object {
       val field = "A"
   }
    
   interface Interface {
       fun iMember() {}
   }
    
   class Clazz : Interface {
       fun member(p: Int): ULong? = 42UL
   }
    
   fun forIntegers(b: Byte, s: UShort, i: Int, l: ULong?) { }
   fun forFloats(f: Float, d: Double?) { }
    
   fun strings(str: String?) : String {
       return "That is '$str' from C"
   }
    
   fun acceptFun(f: (String) -> String?) = f("Kotlin/Native rocks!")
   fun supplyFun() : (String) -> String? = { "$it is cool!" }
   ```

2. 将 Gradle 构建文件 `build.gradle(.kts)` 更新为以下内容。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">
    
    ```kotlin
    import org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget

    plugins {
        kotlin("multiplatform") version "%kotlinVersion%"
    }
    
    repositories {
        mavenCentral()
    }
    
    kotlin {
        iosArm64()
        // macosArm64()
        // iosSimulatorArm64()

        targets.withType<KotlinNativeTarget>().configureEach {
            binaries {
                framework {
                    baseName = "Demo"
                }
            }
        }
    }
    
    tasks.wrapper {
        gradleVersion = "%gradleVersion%"
        distributionType = Wrapper.DistributionType.ALL
    }
    ```
    
    </tab>
    <tab title="Groovy" group-key="groovy">
    
    ```groovy
    import org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget

    plugins {
        id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
    }
    
    repositories {
        mavenCentral()
    }
    
    kotlin {
        iosArm64()
        // macosArm64()
        // iosSimulatorArm64()

        targets.withType(KotlinNativeTarget).configureEach {
            binaries {
                framework {
                    baseName = "Demo"
                }
            }
        }
    }
    
    wrapper {
        gradleVersion = "%gradleVersion%"
        distributionType = "ALL"
    }
    ```
    
    </tab>
    </tabs>

    `binaries {}` 块将项目配置为生成动态库（也称共享库）。

    对于 iOS，Kotlin/Native 支持 `iosArm64` 和 `iosSimulatorArm64` 目标。对于 macOS，则支持 `macosArm64` 目标。可以根据目标平台将 `iosArm64()` 替换为下表中相应的 Gradle 函数。

    | 目标平台或设备 | Gradle 函数 |
    |------------------------|-----------------------|
    | macOS ARM64            | `macosArm64()`        |
    | iOS ARM64              | `iosArm64()`          |
    | iOS 模拟器（ARM64） | `iosSimulatorArm64()` |

    有关其他受支持的 Apple 目标平台，请参阅[Kotlin/Native 支持的目标平台和主机](native-target-support.md)。

3. 要构建框架，请在 IDE 中执行 Gradle 任务 `linkDebugFramework<YourTargetName>`，或在终端中运行相应命令。例如：

   ```bash
   ./gradlew linkDebugFrameworkIosArm64
   ```

构建完成后，生成的框架位于 `build/bin/<yourTargetName>/debugFramework` 目录中。

> 也可以使用通用的 Gradle 任务 `link<YourTargetName>`，同时生成框架的 `debug` 和 `release` 两个变体。
>
{style="tip"}

## 生成的框架头文件 {id="generated-framework-headers"}

每个框架变体都包含一个与目标平台无关的头文件。其中既有对应 Kotlin 代码的定义，也有一些 Kotlin 通用声明。下面查看具体内容。

### Kotlin/Native 运行时声明 {id="kotlinnative-runtime-declarations"}

打开 `build/bin/<yourTargetName>/debugFramework/Demo.framework/Headers` 目录下的头文件 `Demo.h`，查看其中的 Kotlin 运行时声明。

```objc
NS_ASSUME_NONNULL_BEGIN
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wunknown-warning-option"
#pragma clang diagnostic ignored "-Wincompatible-property-type"
#pragma clang diagnostic ignored "-Wnullability"

#pragma push_macro("_Nullable_result")
#if !__has_feature(nullability_nullable_result)
#undef _Nullable_result
#define _Nullable_result _Nullable
#endif

__attribute__((swift_name("KotlinBase")))
@interface DemoBase : NSObject
- (instancetype)init __attribute__((unavailable));
+ (instancetype)new __attribute__((unavailable));
+ (void)initialize __attribute__((objc_requires_super));
@end

@interface DemoBase (DemoBaseCopying) <NSCopying>
@end

__attribute__((swift_name("KotlinMutableSet")))
@interface DemoMutableSet<ObjectType> : NSMutableSet<ObjectType>
@end

__attribute__((swift_name("KotlinMutableDictionary")))
@interface DemoMutableDictionary<KeyType, ObjectType> : NSMutableDictionary<KeyType, ObjectType>
@end

@interface NSError (NSErrorDemoKotlinException)
@property (readonly) id _Nullable kotlinException;
@end
```

Kotlin 类在 Swift/Objective-C 中有一个继承自 `NSObject` 的基类，Swift 将其称为 `KotlinBase`。此外，还提供了集合和异常的包装类型。大多数集合类型都会映射到 Swift/Objective-C 中类似的集合类型。

| Kotlin      | Swift               | Objective-C         |
|-------------|---------------------|---------------------|
| List        | Array               | NSArray             |
| MutableList | NSMutableArray      | NSMutableArray      |
| Set         | Set                 | NSSet               |
| MutableSet  | NSMutableSet        | NSMutableSet        |
| Map         | Dictionary          | NSDictionary        |
| MutableMap  | NSMutableDictionary | NSMutableDictionary |

### Kotlin 数值类型与 NSNumber {id="kotlin-numbers-and-nsnumber"}

`Demo.h` 文件的下一部分包含 Kotlin/Native 数值类型与 `NSNumber` 之间的类型映射。基类继承自 `NSNumber`，在 Objective-C 中名为 `DemoNumber`，在 Swift 中名为 `KotlinNumber`。

每种 Kotlin 数值类型都有一个对应的预定义子类。

| Kotlin    | Swift           | Objective-C        | 基本类型          |
|-----------|-----------------|--------------------|----------------------|
| `-`       | `KotlinNumber`  | `<Package>Number`  | `-`                  |
| `Byte`    | `KotlinByte`    | `<Package>Byte`    | `char`               |
| `UByte`   | `KotlinUByte`   | `<Package>UByte`   | `unsigned char`      |
| `Short`   | `KotlinShort`   | `<Package>Short`   | `short`              |
| `UShort`  | `KotlinUShort`  | `<Package>UShort`  | `unsigned short`     |
| `Int`     | `KotlinInt`     | `<Package>Int`     | `int`                |
| `UInt`    | `KotlinUInt`    | `<Package>UInt`    | `unsigned int`       |
| `Long`    | `KotlinLong`    | `<Package>Long`    | `long long`          |
| `ULong`   | `KotlinULong`   | `<Package>ULong`   | `unsigned long long` |
| `Float`   | `KotlinFloat`   | `<Package>Float`   | `float`              |
| `Double`  | `KotlinDouble`  | `<Package>Double`  | `double`             |
| `Boolean` | `KotlinBoolean` | `<Package>Boolean` | `BOOL/Bool`          |

每个数值类型都提供一个类方法，用于从对应的基本类型创建实例，还有一个实例方法，用于取回基本类型的值。这些声明的基本形式如下。

```objc
__attribute__((swift_name("Kotlin__TYPE__")))
@interface Demo__TYPE__ : DemoNumber
- (instancetype)initWith__TYPE__:(__CTYPE__)value;
+ (instancetype)numberWith__TYPE__:(__CTYPE__)value;
@end;
```

这里，`__TYPE__` 表示某个基本类型的名称，`__CTYPE__` 表示对应的 Objective-C 类型，例如 `initWithChar(char)`。

这些类型用于将装箱后的 Kotlin 数值类型映射到 Swift/Objective-C。在 Swift 中，可以调用构造器创建实例，例如 `KotlinLong(value: 42)`。

### Kotlin 中的类和对象 {id="classes-and-objects-from-kotlin"}

下面看看 `class` 和 `object` 如何映射到 Swift/Objective-C。生成的 `Demo.h` 文件中包含 `Clazz`、`Interface` 和 `Object` 的完整定义。

```objc
__attribute__((swift_name("Interface")))
@protocol DemoInterface
@required
- (void)iMember __attribute__((swift_name("iMember()")));
@end

__attribute__((objc_subclassing_restricted))
__attribute__((swift_name("Clazz")))
@interface DemoClazz : DemoBase <DemoInterface>
- (instancetype)init __attribute__((swift_name("init()"))) __attribute__((objc_designated_initializer));
+ (instancetype)new __attribute__((availability(swift, unavailable, message="use object initializers instead")));
- (DemoULong * _Nullable)memberP:(int32_t)p __attribute__((swift_name("member(p:)")));
@end

__attribute__((objc_subclassing_restricted))
__attribute__((swift_name("Object")))
@interface DemoObject : DemoBase
+ (instancetype)alloc __attribute__((unavailable));
+ (instancetype)allocWithZone:(struct _NSZone *)zone __attribute__((unavailable));
+ (instancetype)object __attribute__((swift_name("init()")));
@property (class, readonly, getter=shared) DemoObject *shared __attribute__((swift_name("shared")));
@property (readonly) NSString *field __attribute__((swift_name("field")));
@end
```

代码中的 Objective-C 特性标记让 Swift 和 Objective-C 都能方便地使用该框架。`Interface`、`Clazz` 和 `Object` 分别对应 `DemoInterface`、`DemoClazz` 和 `DemoObject`。

`Interface` 转换为 `@protocol`，而 `class` 和 `object` 都用 `@interface` 表示。前缀 `Demo` 来自框架名称。可空返回类型 `ULong?` 在 Objective-C 中转换为 `DemoULong`。

### Kotlin 中的全局声明 {id="global-declarations-from-kotlin"}

Kotlin 源文件中的所有全局函数在 Objective-C 中都归入 `DemoLibKt` 类，在 Swift 中则归入 `LibKt` 类。其中，`Demo` 是通过 `kotlinc-native` 的 `-output` 参数指定的框架名称。

```objc
__attribute__((objc_subclassing_restricted))
__attribute__((swift_name("LibKt")))
@interface DemoLibKt : DemoBase
+ (NSString * _Nullable)acceptFunF:(NSString * _Nullable (^)(NSString *))f __attribute__((swift_name("acceptFun(f:)")));
+ (void)forFloatsF:(float)f d:(DemoDouble * _Nullable)d __attribute__((swift_name("forFloats(f:d:)")));
+ (void)forIntegersB:(int8_t)b s:(uint16_t)s i:(int32_t)i l:(DemoULong * _Nullable)l __attribute__((swift_name("forIntegers(b:s:i:l:)")));
+ (NSString *)stringsStr:(NSString * _Nullable)str __attribute__((swift_name("strings(str:)")));
+ (NSString * _Nullable (^)(NSString *))supplyFun __attribute__((swift_name("supplyFun()")));
@end
```

Kotlin 的 `String` 和 Objective-C 的 `NSString*` 之间会自动转换。同样，Kotlin 的 `Unit` 映射为 `void`。非空基本类型直接映射，可空基本类型则映射为[表格](#kotlin-numbers-and-nsnumber)所示的 `Kotlin<TYPE>*` 类型。两个高阶函数也包含在内，其中 `acceptFunF` 接受一个 Objective-C 块，`supplyFun` 则返回一个块。

有关类型映射的更多信息，请参阅[与 Swift/Objective-C 互操作](native-objc-interop.md#mappings)。

## 垃圾回收与引用计数 {id="garbage-collection-and-reference-counting"}

Swift 和 Objective-C 使用自动引用计数（ARC）。Kotlin/Native 有自己的[垃圾回收器](native-memory-manager.md#garbage-collector)，并且已[与 Swift/Objective-C 的 ARC 集成](native-arc-integration.md)。

不再使用的 Kotlin 对象会自动回收。你无需在 Swift 或 Objective-C 中额外管理 Kotlin/Native 实例的生命周期。

## 在 Objective-C 中使用代码 {id="use-code-from-objective-c"}

接下来，从 Objective-C 调用框架。在框架目录中创建 `main.m` 文件，并写入以下代码。

```objc 
#import <Foundation/Foundation.h>
#import <Demo/Demo.h>

int main(int argc, const char * argv[]) {
    @autoreleasepool {
        [DemoObject.shared field];
        
        DemoClazz* clazz = [[ DemoClazz alloc] init];
        [clazz memberP:42];
        
        [DemoLibKt forIntegersB:1 s:1 i:3 l:[DemoULong numberWithUnsignedLongLong:4]];
        [DemoLibKt forIntegersB:1 s:1 i:3 l:nil];
        
        [DemoLibKt forFloatsF:2.71 d:[DemoDouble numberWithDouble:2.71]];
        [DemoLibKt forFloatsF:2.71 d:nil];
        
        NSString* ret = [DemoLibKt acceptFunF:^NSString * _Nullable(NSString * it) {
            return [it stringByAppendingString:@" Kotlin is fun"];
        }];
        
        NSLog(@"%@", ret);
        return 0;
    }
}
```

这里直接在 Objective-C 代码中调用 Kotlin 类。对于 Kotlin 对象，可以通过类属性 `<对象名>.shared` 获取该对象的唯一实例，并调用其实例方法。

创建 `Clazz` 实例时，采用了 Objective-C 中常见的 `[[ DemoClazz alloc] init]` 写法。对于无参构造器，也可以使用 `[DemoClazz new]`。

Kotlin 源文件中的全局声明在 Objective-C 中都位于 `DemoLibKt` 类的作用域内。所有顶层函数都转换为该类的类方法。

`strings` 函数在 Objective-C 中转换为 `DemoLibKt.stringsStr` 方法。可以直接传入 `NSString`，其返回值也表示为 `NSString`。

## 在 Swift 中使用代码 {id="use-code-from-swift"}

生成的框架包含一些辅助特性标记，方便在 Swift 中使用。现在，将[上面的 Objective-C 示例](#use-code-from-objective-c)改写为 Swift。

在框架目录中创建 `main.swift` 文件，并写入以下代码。

```swift
import Foundation
import Demo

let kotlinObject = Object.shared

let field = Object.shared.field

let clazz = Clazz()
clazz.member(p: 42)

LibKt.forIntegers(b: 1, s: 2, i: 3, l: 4)
LibKt.forFloats(f: 2.71, d: nil)

let ret = LibKt.acceptFun { "\($0) Kotlin is fun" }
if (ret != nil) {
    print(ret!)
}
``` 

原始 Kotlin 代码与 Swift 版本有一些细微差异。Kotlin 中的每个对象声明都只有一个实例。在 Swift 中，使用 `Object.shared` 语法访问这个唯一实例。

Kotlin 函数名和属性名保持不变。Kotlin 的 `String` 转换为 Swift 的 `String`。Swift 还会隐藏 `NSNumber*` 的装箱过程。可以将 Swift 闭包传给 Kotlin，也可以从 Swift 调用 Kotlin Lambda 表达式。

有关类型映射的更多信息，请参阅[与 Swift/Objective-C 互操作](native-objc-interop.md#mappings)。

## 将框架接入 iOS 项目 {id="connect-the-framework-to-your-ios-project"}

现在可以将生成的框架作为依赖项接入 iOS 项目。有多种方式可以配置并自动执行这一过程，请选择适合你的方式。

<a href="https://kotlinlang.org/docs/multiplatform/multiplatform-ios-integration-overview.html" as="button" mode="rock" icon="arrow-right" icon-position="right">选择 iOS 集成方式</a>

## 后续步骤 {id="what-s-next"}

* [深入了解与 Objective-C 的互操作](native-objc-interop.md)
* [了解 Kotlin 如何实现与 C 的互操作](native-c-interop.md)
* [查看将 Kotlin/Native 用作动态库的教程](native-dynamic-libraries.md)
