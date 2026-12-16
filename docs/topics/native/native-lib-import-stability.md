[//]: # (title: 导入 C、Objective-C 和 Swift 库)

Kotlin/Native 支持导入[C 库](native-c-interop.md)和[Objective-C 库](native-objc-interop.md)。还可以通过变通方式在 Kotlin/Native 项目中使用纯[Swift 库](#swift-library-import)。

## 导入 C 和 Objective-C 库的稳定性 {id="stability-of-c-and-objective-c-library-import"}
<primary-label ref="beta"/>

导入 C 和 Objective-C 库的功能目前处于[Beta 阶段](components-stability.md#kotlin-native)。

该功能仍处于 Beta 阶段的主要原因之一是，使用 C 和 Objective-C 库可能影响代码与不同版本的 Kotlin、依赖项和 Xcode 之间的兼容性。本指南既介绍实践中常见的兼容性问题，也涵盖仅在特定情况下出现的问题以及理论上可能发生的问题。

为便于说明，本文将 C 和 Objective-C 库统称为 _原生库_，并将其分为两类。

* [平台库](#platform-libraries)，由 Kotlin 默认提供，用于访问各平台的系统原生库。
* [第三方库](#third-party-libraries)，即需要额外配置才能在 Kotlin 中使用的其他原生库。

这两类原生库各有不同的兼容性注意事项。

### 平台库 {id="platform-libraries"}

[_平台库_](native-platform-libs.md)随 Kotlin/Native 编译器一起分发。因此，项目使用不同版本的 Kotlin 时，也会获得不同版本的平台库。对于 iOS 等 Apple 目标平台，平台库根据相应编译器版本所支持的 Xcode 版本生成。

Xcode SDK 随附的原生库 API 在每个 Xcode 版本中都会发生变化。受互操作机制实现方式的影响，即使这些变化在原生语言中保持源码兼容和二进制兼容，在 Kotlin 中也可能破坏兼容性。

因此，更新项目使用的 Kotlin 版本可能会引入破坏平台库兼容性的变更。需要关注以下两种情况。

* 平台库发生破坏源码兼容性的变更，影响项目源码的编译。此类问题通常容易修复。
* 平台库发生破坏二进制兼容性的变更，影响项目的某些依赖项。此时通常没有简单的变通方案，需要等待库开发者在其项目中修复问题，例如更新 Kotlin 版本。

  > 此类二进制不兼容问题表现为链接警告和运行时异常。如果希望在编译时发现问题，可以使用 [`-Xpartial-linkage-loglevel=ERROR`](whatsnew19.md#library-linkage-in-kotlin-native) 编译器选项将警告提升为错误。
  >
  {style="note"}

JetBrains 团队更新生成平台库所用的 Xcode 版本时，会尽量避免破坏平台库的兼容性。如果某项变更可能破坏兼容性，团队会分析其影响，再决定是否忽略这项变更（例如受影响的 API 很少有人使用），或采取针对性的修复措施。

将原生 API 转换为 Kotlin 的算法发生变化时，也可能破坏平台库的兼容性。JetBrains 团队同样会尽量避免此类问题。

#### 使用平台库中新增的 Objective-C 类 {id="using-new-objective-c-classes-from-platform-libraries"}

即使某个 Objective-C 类在项目指定的最低部署版本上不可用，Kotlin 编译器也不会阻止你使用它。

例如，如果部署目标为 iOS 17.0，而你使用了 iOS 18.0 才引入的类，编译器不会发出警告，但应用在 iOS 17.0 设备上启动时可能崩溃。即使程序从未执行到使用该类的代码，也可能发生崩溃，因此只在调用前检查系统版本并不足以避免问题。

详情请参阅[强链接](native-objc-interop.md#strong-linking)。

### 第三方库 {id="third-party-libraries"}

除系统平台库外，Kotlin/Native 还支持导入第三方原生库。例如，可以使用[CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)，也可以设置[`cinterops` 配置](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#cinterops)。

#### 使用不匹配的 Xcode 版本导入库 {id="importing-libraries-with-mismatched-xcode-version"}

导入第三方原生库时，不同的 Xcode 版本可能引发兼容性问题。

处理原生库时，编译器通常会使用本机所安装 Xcode 中的头文件，因为几乎所有原生库的头文件都会导入 Xcode 随附的标准头文件（例如 `stdint.h`）。

因此，Xcode 版本会影响原生库导入 Kotlin 的过程。这也是使用第三方原生库时仍无法[在非 Mac 主机上为 Apple 目标平台交叉编译](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-lib-setup.html#compilation-for-apple-targets)的原因之一。

每个 Kotlin 版本都有一个与之最兼容的 Xcode 版本。推荐使用该版本，因为它与相应 Kotlin 版本搭配时经过了最充分的测试。可在[兼容性表](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#version-compatibility)中查看与特定 Xcode 版本的兼容情况。

通常也可以使用比推荐版本更新或更旧的 Xcode，但可能遇到问题，主要影响第三方原生库的导入。

##### Xcode 版本高于推荐版本 {id="xcode-version-is-newer-than-recommended"}

使用高于推荐版本的 Xcode 可能导致某些 Kotlin 功能失效。其中，导入第三方原生库的功能受影响最大，在不受支持的 Xcode 版本中常常完全无法使用。

##### Xcode 版本低于推荐版本 {id="xcode-version-is-older-than-recommended"}

Kotlin 通常能与较旧版本的 Xcode 正常配合使用。偶尔出现的问题主要有以下两种。

* Kotlin API 引用了不存在的类型，例如 [KT-71694](https://youtrack.jetbrains.com/issue/KT-71694) 所述的情况。
* 系统库中的类型被纳入原生库的 Kotlin API。项目可以成功编译，但原生库对应的包中会多出一个系统原生类型。例如，你可能会在 IDE 的自动补全列表中意外看到这个类型。

如果 Kotlin 库能使用较旧的 Xcode 版本成功编译，通常就可以放心发布，除非你[在 Kotlin 库的 API 中使用了第三方库的类型](#using-native-types-in-library-api)。

#### 使用传递引入的第三方原生依赖项 {id="using-a-transitive-third-party-native-dependency"}

如果项目依赖的 Kotlin 库在其内部实现中导入了第三方原生库，项目也可以访问该原生库。这是因为 Kotlin/Native 在处理原生库时不区分 `api` 和 `implementation` 依赖类型，原生库最终都会成为 `api` 依赖项。

使用此类传递引入的原生依赖项，更容易出现兼容性问题。例如，Kotlin 库开发者所做的更改可能导致原生库在 Kotlin 中的表示不再兼容，从而在你更新 Kotlin 库时引发问题。

因此，建议直接为同一个原生库配置互操作，避免依赖传递引入的库。请为原生库指定不同的包名，具体做法见[使用自定义包名](#use-custom-package-name)。

#### 在库的 API 中使用原生类型 {id="using-native-types-in-library-api"}

如果你要发布 Kotlin 库，请谨慎在库的 API 中使用原生类型。为解决兼容性等问题，未来的变更可能会破坏这些用法，进而影响库的用户。

有些库的用途决定了它们必须在 API 中使用原生类型，例如主要为原生库提供扩展的 Kotlin 库。如果没有这类需求，请避免或尽量减少在库的 API 中使用原生类型。

这条建议仅适用于库的 API。应用代码和库的内部实现不受此限制。例如：

```kotlin
// Be extra careful! Native types are used in the library API:
public fun createUIView(): UIView
public fun handleThirdPartyNativeType(c: ThirdPartyNativeType)

// Be careful as usual; native types are not used in the library API:
internal fun createUIViewController(): UIViewController
public fun getDate(): String = NSDate().toString()
```

#### 发布使用第三方库的库 {id="publishing-a-library-that-uses-third-party-library"}

发布使用第三方原生库的 Kotlin 库时，可以采取以下措施避免兼容性问题。

##### 使用自定义包名 {id="use-custom-package-name"}

为第三方原生库使用自定义包名，有助于避免兼容性问题。

原生库导入 Kotlin 时会获得一个 Kotlin 包名。如果包名不唯一，库用户就可能遇到冲突。例如，用户项目中的其他位置或其他依赖项以相同的包名导入原生库时，两次导入就会发生冲突。

发生冲突时，编译可能失败并报告 `Linking globals named '...': symbol multiply defined!` 错误。也可能出现其他错误，甚至可能编译成功。

可以通过以下方式为第三方原生库自定义包名。

* 通过 CocoaPods 集成导入原生库时，在 Gradle 构建脚本的 `pod {}` 块中使用 [`packageName`](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-dsl-reference.html#pod-function) 属性。
* 通过 `cinterops` 配置导入原生库时，在对应的配置块中使用 [`packageName`](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#cinterops) 属性。

##### 检查与旧版 Kotlin 的兼容性 {id="check-compatibility-with-older-kotlin-versions"}

发布 Kotlin 库时，使用第三方原生库可能会影响该库与其他 Kotlin 版本的兼容性，具体如下。

* Kotlin Multiplatform 库不保证向前兼容，即不保证旧版编译器能够使用新版编译器编译的库。

  实际上，这种用法在某些情况下可行，但使用原生库可能会进一步限制向前兼容性。

* Kotlin Multiplatform 库提供向后兼容性，即新版编译器可以使用旧版编译器生成的库。

  在 Kotlin 库中使用原生库通常不会影响向后兼容性，但可能会遇到更多影响兼容性的编译器缺陷。

##### 避免嵌入静态库 {id="avoid-embedding-static-libraries"}

导入原生库时，可以通过编译器选项 `-staticLibrary` 或 `.def` 文件中的 `staticLibraries` 属性，将关联的[静态库](native-definition-file.md#include-a-static-library)（`.a` 文件）一并包含进来。这样，库用户就无需处理原生依赖项和链接器选项。

但嵌入静态库后，就无法再配置其使用方式，既不能排除也不能替换。如果其他 Kotlin 库也嵌入了相同的静态库，用户就无法解决潜在冲突，也无法调整静态库版本。

### 原生库支持的演进 {id="evolution-of-native-library-support"}

目前，在 Kotlin 项目中使用 C 和 Objective-C 可能会引发兼容性问题，本指南列出了其中一部分。为了修复这些问题，未来可能不得不引入一些破坏兼容性的变更，这本身也会增加兼容性方面的挑战。

## 导入 Swift 库 {id="swift-library-import"}

Kotlin/Native 不支持直接导入纯 Swift 库。不过，可以采用以下几种变通方式。

一种方法是手动通过 Objective-C 桥接。你需要自行编写 Objective-C 封装和 `.def` 文件，再通过 cinterop 使用这些封装。

在大多数情况下，我们建议采用 _反向导入_ 方式。先在 Kotlin 端定义预期行为，再在 Swift 端实现实际功能，并将实现传回 Kotlin。

可以采用以下方式定义预期行为。

* 创建接口。基于接口的方式更适合包含多个函数的场景，也更便于测试。
* 使用 Swift 闭包。这种方式很适合快速制作原型，但也有局限，例如这里的写法不会保存状态。
* 使用[Swift 导出](native-swift-export.md)。你可以直接在 Swift 中实现 Kotlin 接口，并将 Swift 对象传回 Kotlin，无需通过 Objective-C 桥接。

以下示例演示如何将 Swift 库 [CryptoKit](https://developer.apple.com/documentation/cryptokit/) 反向导入 Kotlin 项目。

<tabs>
<tab title="接口">

1. 在 Kotlin 端创建接口，描述 Kotlin 期望 Swift 提供的功能。

   ```kotlin
   // CryptoProvider.kt
   interface CryptoProvider {
       fun hashMD5(input: String): String
   }
   ```

2. 在 Kotlin 端，将平台专用实现作为参数从 `MainViewController` 传给 `App` 可组合函数，并在需要的地方使用它。

   ```kotlin
   // App.kt
   @Composable
   fun App(cryptoProvider: CryptoProvider) {
       // Example usage inside your UI
       val hashed = cryptoProvider.hashMD5("Hello, world!")
       androidx.compose.material3.Text("Compose: $hashed")
   }
   ```

   ```kotlin
   // MainViewController.kt
   fun MainViewController(cryptoProvider: CryptoProvider) = ComposeUIViewController {
       App(cryptoProvider)
   }
   ```

3. 在 Swift 端，使用纯 Swift 库 CryptoKit 实现 MD5 哈希计算功能。

   ```swift
   // iosApp/ContentView.swift
   import CryptoKit

   class IosCryptoProvider: CryptoProvider {
       func hashMD5(input: String) -> String {
           guard let data = input.data(using: .utf8) else { return "failed" }
           return Insecure.MD5.hash(data: data).description
       }
   }
   ```

4. 将 Swift 实现传给 Kotlin 组件。

   ```swift
   // iosApp/ContentView.swift
   struct ComposeView: UIViewControllerRepresentable {
       func makeUIViewController(context: Context) -> UIViewController {
           // Inject the Swift implementation into the Kotlin UI entry point
           MainViewControllerKt.MainViewController(cryptoProvider: IosCryptoProvider())
       }

       func updateUIViewController(_ uiViewController: UIViewController, context: Context) {}
   }
   ```

</tab>
<tab title="Swift 闭包">

1. 在 Kotlin 端声明一个函数类型的形参，并在需要的地方使用它。

    ```kotlin
    // App.kt
    @Composable
    fun App(md5Hasher: (String) -> String) {
        // Example usage inside your UI
        val hashed = md5Hasher("Hello, world!")
        androidx.compose.material3.Text("Compose: $hashed")
    }
    ```

    ```kotlin
    // MainViewController.kt
    fun MainViewController(md5Hasher: (String) -> String) = ComposeUIViewController {
        App(md5Hasher)
    }
    ```

2. 在 Swift 端，使用 CryptoKit 库构建 MD5 哈希计算器，并将其作为闭包传入。

    ```swift
    // iosApp/ContentView.swift
    import CryptoKit
    import SwiftUI

    struct ComposeView: UIViewControllerRepresentable {
        func makeUIViewController(context: Context) -> UIViewController {
            MainViewControllerKt.MainViewController(md5Hasher: { input in
                guard let data = input.data(using: .utf8) else { return "failed" }
                return Insecure.MD5.hash(data: data).description
            })
        }

        func updateUIViewController(_ uiViewController: UIViewController, context: Context) {}
    }
    ```

</tab>
<tab title="Swift 导出">

Swift 导出允许 Swift 类直接实现 Kotlin 接口。该 Swift 类继承 Kotlin 运行时的 `KotlinBase` 类。下面以 CryptoKit 库为例。

1. 在 Kotlin 端声明一个接口，以及一个接受该接口实例的函数。

   ```kotlin
   // CryptoProvider.kt
   interface CryptoProvider {
       fun hashMD5(input: String): String
   }

   fun processHash(provider: CryptoProvider, input: String): String = provider.hashMD5(input)
   ```

2. 在 Swift 端继承 `KotlinBase`，使用纯 Swift 库 CryptoKit 实现该接口，再将对象传回 Kotlin。

   ```swift
   // iosApp/ContentView.swift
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

</tab>
</tabs>

在较复杂的项目中，使用依赖注入将 Swift 实现传回 Kotlin 更方便。详情请参阅[依赖注入框架](https://kotlinlang.org/docs/multiplatform/multiplatform-connect-to-apis.html#dependency-injection-framework)或[Koin 框架](https://insert-koin.io/docs/reference/koin-mp/kmp/)文档。
