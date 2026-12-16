[//]: # (title: 将 Swift 包作为依赖项添加到 KMP 模块)
<primary-label ref="alpha"/>

<tldr>
   <p>Swift 包管理器（SwiftPM）与 CocoaPods 的作用相同，
   可以统一管理 iOS 应用的原生依赖项。</p>
   <p>本文将介绍如何在 KMP 项目中配置 SwiftPM 依赖项，
   以及如何在需要时将 KMP 项目从 CocoaPods 迁移到 SwiftPM。</p>
</tldr>

> 此功能处于 [Alpha 阶段](https://kotlinlang.org/docs/components-stability.html#stability-levels-explained)。如有问题或反馈，请在 Kotlin Slack 的专用频道 [#kmp-swift-package-manager](https://kotlinlang.slack.com/archives/C09TW68099C) 中分享。
>
{style="note"}

集成了 SwiftPM 导入功能的 Kotlin Gradle 插件，可以通过为 Apple 目标声明的 SwiftPM 依赖项，从 Objective-C 和 Swift 代码中导入 Objective-C API。

对于传递依赖（即某个项目依赖使用了 SwiftPM 导入功能的项目），Kotlin Gradle 插件会自动提供 SwiftPM 依赖项中所需的机器码。例如，运行 Kotlin/Native 测试或链接框架时，无需任何额外配置。

> 目前尚不支持将使用了 SwiftPM 导入功能的 KMP 模块本身[导出](multiplatform-spm-export.md)为 Swift 包，尝试这样做可能无法正常工作。详情请参阅这个 [YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-84420)，也欢迎告诉我们你的使用场景。
>
{style="note"}

请按以下步骤配置项目：

1. [设置开发环境](#set-the-kotlin-multiplatform-gradle-plugin-version)
2. [在 KMP 模块中添加并使用 SwiftPM 依赖项](#add-and-use-swiftpm-dependencies)

## 设置 Kotlin Multiplatform Gradle 插件版本 {id=set-the-kotlin-multiplatform-gradle-plugin-version}

要试用 SwiftPM 导入功能，请确保使用 **%kotlinEapVersion%** 版 Kotlin Multiplatform Gradle 插件。以下是 `gradle/libs.versions.toml` 文件的示例：

```toml
[versions]
kotlin = "%kotlinEapVersion%"

[plugins]
kotlin-multiplatform = { id = "org.jetbrains.kotlin.multiplatform", version.ref = "kotlin" }
```

## 添加并使用 SwiftPM 依赖项 {id=add-and-use-swiftpm-dependencies}

> 请参阅以下可运行的示例项目：
> 
> * [SwiftUI 和 Firebase 示例应用](https://github.com/Kotlin/kmp-with-swiftpm-firebase-sample)。`master` 分支使用 SwiftPM，`cocoapods` 分支使用 CocoaPods。
> * [Compose Multiplatform iOS 示例应用](https://github.com/Kotlin/kmp-with-cocoapods-compose-sample/tree/spm_import)。`master` 分支使用 CocoaPods，`spm_import` 分支使用 SwiftPM。
>
{type="tip"}

### 配置构建 {id=configure-the-build}

在声明 Apple 目标的 `build.gradle.kts` 文件中，可以通过 `swiftPMDependencies {}` 块添加具体的 SwiftPM 依赖项。例如，以下是 Firebase 的配置：

```kotlin
kotlin {
    iosArm64()
    iosSimulatorArm64()

    swiftPMDependencies {
        // Import FirebaseAnalytics into your Kotlin code
        swiftPackage(
            url = url("https://github.com/firebase/firebase-ios-sdk.git"),
            version = from("12.5.0"),
            products = listOf(product("FirebaseAnalytics")),
        )
        // swift-protobuf is a transitive Firebase dependency,
        // so you only need to include it
        // if you want to use a specific version
        swiftPackage(
            url = url("https://github.com/apple/swift-protobuf.git"),
            version = exact("1.32.0"),
            products = listOf(),
        )
    }
}
```

SwiftPM 集成基于 Clang 模块的导入。默认情况下，导入机制会自动查找指定 Swift 包中的 Clang 模块，并让 Kotlin 代码可以访问所有可用模块。这与 Swift 和 Objective-C 的 API 可见性机制类似。
<!-- TODO link to where it is explained? -->

要关闭这种默认的自动模块发现行为，请将 `discoverClangModulesImplicitly` 设为 `false`。禁用模块发现后，SwiftPM 导入功能会将产品名称用作 Clang 模块名称。

要导入名称与产品名称不同的 Clang 模块，请使用 `importedClangModules` 参数，例如：

```kotlin
kotlin {
    swiftPMDependencies {
        // If 'discoverClangModulesImplicitly' was set to 'true',
        // the 'importedClangModules' parameter below would be ignored
        discoverClangModulesImplicitly = false

        // Imported packages, their products, and Clang modules
        swiftPackage(
            url = url("https://github.com/firebase/firebase-ios-sdk.git"),
            version = from("12.5.0"),
            products = listOf(
                product("FirebaseAnalytics"),
                product("FirebaseFirestore")
            ),
            importedClangModules = listOf(
                "FirebaseAnalytics", 
                // Objective-C APIs of FirebaseFirestore are located
                // in the 'FirebaseFirestoreInternal' Clang module
                "FirebaseFirestoreInternal"
            ),
        )
    }
}
```

### 设置平台限制 {id=set-platform-constraints}

某些 SwiftPM 依赖项可能无法为构建脚本中的所有目标编译，或无法为所有目标提供可用的 API。例如，Google Maps SDK 目前仅支持 iOS 目标。

如果项目只面向 iOS，就无需显式声明平台。但只要添加了另一个目标（如 macOS），就需要为每个依赖项指定平台限制。

为确保仅在相关编译单元中使用某个依赖项，请在 `product` 配置的 `platforms` 参数中指定正确的目标：

```kotlin
kotlin {
    iosArm64()
    iosSimulatorArm64()
    macosArm64()

    swiftPMDependencies {
        swiftPackage(
            url = url("https://github.com/googlemaps/ios-maps-sdk.git"),
            version = exact("10.3.0"),
            products = listOf(
                product(
                    "GoogleMaps", 
                    platforms = setOf(
                        // The `GoogleMaps` package will be visible
                        // only to iOS compilations
                        iOS()
                    )
                )
            )
        ) 
    }
}
```

### 运行 SwiftPM 集成任务 {id=run-the-swiftpm-integration-task}

SwiftPM 导入工具会生成一个中间包来跟踪当前的 SwiftPM 依赖项列表。首次向项目添加 SwiftPM 依赖项时，需要将 Xcode 项目与生成的包关联起来。

为此，请在项目目录中运行以下命令，执行专用的 Gradle 任务：

```shell
XCODEPROJ_PATH='/path/to/project/iosApp/iosApp.xcodeproj' ./gradlew :kotlin-library:integrateLinkagePackage
```

该命令会生成 SwiftPM 包，并对 Xcode 项目做必要的修改。请务必将生成的包和更新后的 Xcode 项目一同提交到仓库。

完成初始集成后，每次更改 SwiftPM 依赖项或其版本时，系统都会自动更新这个合成包。

### 使用导入的 API {id=use-imported-apis}

导入的 Objective-C API 位于以 `swiftPMImport` 为前缀、以项目的 Gradle 组名和项目名为后缀的命名空间中。

例如，假设 Kotlin 构建脚本按如下方式指定组名：

```kotlin
// subproject/build.gradle.kts
group = "groupName"
```

这里，`groupName` 是项目的 Gradle 组名，`subproject` 是项目名。现在，你可以在该模块的 `iosMain` 源码集中导入 Firebase API，例如：

```kotlin
// subproject/src/iosMain/kotlin/useFirebaseAnalytics.kt
import swiftPMImport.groupName.subproject.FIRAnalytics
import swiftPMImport.groupName.subproject.FIRApp
```

## 生成的 `Package.resolved` 文件 {id=generated-package-resolved-files}

为了提高依赖 Swift 包的构建的稳定性，SwiftPM 导入工具引入了基于 `Package.resolved` 文件的锁定机制。首次解析包时，系统会为每个子项目生成此文件。

默认情况下，这些文件会合并为一个 `Package.resolved` 文件，存放在 `.swiftpm-locks/default/swiftImport` 目录中的合成包内。构建项目时会使用这个共享锁文件，确保所有子项目使用相同版本的 Swift 包。你可以通过[对子项目分组或将其排除在同步范围之外](#customize-aggregation-of-swift-package-versions)来自定义锁文件的合并行为。

应将锁文件提交到仓库，确保每次构建都使用相同的依赖项。为简化文件管理，也可以将整个 `.swiftpm-locks` 目录提交到仓库。虽然同步依赖项只需要 `Package.resolved` 文件，但保留整个目录可以加快首次构建时的解析速度。

在构建脚本中更改 SwiftPM 依赖项或其版本时，锁文件会自动更新。你也可以[手动强制更新锁文件](#force-an-update-of-the-lock-file)。

### 自定义 Swift 包版本的汇总方式 {id=customize-aggregation-of-swift-package-versions}

除了让所有子项目使用 `default` 组，你也可以自定义分组，为每个组生成单独的 `Package.resolved` 锁文件。

合并行为由 `swiftDependencies {}` 块中的 `packageResolvedSynchronization` 选项控制：

```kotlin
kotlin {
    swiftDependencies {
        // When no value is set for `packageResolvedSynchronization`, 
        // the subproject is assigned a default group identifier
        // as if it were set like this: 
        // packageResolvedSynchronization = identifier("default")
    }
}
```

要自定义合并行为，可以为子项目分配非默认的组标识符。在以下示例中，子项目 `one` 和 `two` 使用 `custom` 组的同一套包版本，而子项目 `three` 使用默认组的版本：

<tabs>
<tab title="子项目 &quot;one&quot;">

```kotlin
// one/build.gradle.kts

kotlin {
    swiftDependencies {
        packageResolvedSynchronization = identifier("custom"),
        ...
    }
}
```
</tab>

<tab title="子项目 &quot;two&quot;">

```kotlin
// two/build.gradle.kts

kotlin {
    swiftDependencies {
        packageResolvedSynchronization = identifier("custom"),
        ...
    }
}
```

</tab>

<tab title="子项目 &quot;three&quot;">

```kotlin
// three/build.gradle.kts

kotlin {
    swiftDependencies {
        // The default identifier is used, as if the following is set:
        // packageResolvedSynchronization = identifier("default")
        ...
    }
}
```

</tab>

</tabs>

要为某个子项目完全禁用同步机制，请改用 `noSynchronization()` 调用替代 `identifier()`：

```kotlin
kotlin {
    swiftDependencies { 
        // The Package.resolved file for this subproject
        // won't be merged with any other
        packageResolvedSynchronization = noSynchronization()
    }
}
```

禁用同步的子项目会使用独立的 `Package.resolved` 锁文件，该文件位于子项目目录中，与 `build.gradle.kts` 文件同级。

与默认同步方式一样，自定义同步设置的子项目的所有 `Package.resolved` 文件也应提交到仓库。

### 强制更新锁文件 {id=force-an-update-of-the-lock-file}

要手动强制更新锁文件，请执行以下操作：

1. 对于每个需要更新锁文件的子项目，删除其 `build` 目录。
2. 移除现有的 `Package.resolved` 文件：
   * 对于未指定同步配置的子项目，删除 `.swiftpm-locks/default/` 目录。
   * 对于使用[自定义同步组](#customize-aggregation-of-swift-package-versions)的子项目，找到并删除 `.swiftpm-locks/<group-name>/` 目录。
   * 对于设置了 `noSynchronization()` 的子项目，找到并删除子项目目录中的 `Package.resolved` 文件。
3. 再次运行依赖解析任务：`./gradlew :yourModuleName:fetchSyntheticImportProjectPackages`。

## 其他导入选项 {id=additional-import-options}

### 导入本地 Swift 包 {id=importing-local-swift-packages}

SwiftPM 导入机制也允许从本地文件系统导入 Swift 包。

假设 `/path/to/ExamplePackage` 目录中有一个 Swift 包，其清单如下：

```swift
// /path/to/ExamplePackage/Package.swift
let package = Package(
  name: "ExamplePackage",
  platforms: [.iOS("15.0")],
  products: [
    .library(name: "ExamplePackage", targets: ["ExamplePackage"]),
  ],
  dependencies: [
    .package(url: "https://github.com/grpc/grpc-swift.git", exact: "1.27.0",),
  ],
  targets: [
    // This target can be implemented in Swift with @objc API or in Objective-C
    .target(name: "ExamplePackage", dependencies: [.product(name: "GRPC", package: "grpc-swift")]),
  ]
)
```
{collapsible="true" collapsed-title-line-number="3"}

要在 Kotlin 构建脚本中导入该包，请使用 `localSwiftPackage` API：

```kotlin
// <projectDir>/shared/build.gradle.kts
kotlin {
    swiftPMDependencies {
        localSwiftPackage(
            directory = project.layout.projectDirectory.dir("/path/to/ExamplePackage/"),
            products = listOf("ExamplePackage")
        )
    }
}
```

同步 Gradle 文件以执行 SwiftPM 导入，然后在 Kotlin 代码中使用导入的 API：

```kotlin
// /path/to/shared/src/appleMain/kotlin/useExamplePackage.kt

@OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)
fun useExamplePackage() {
    // If the Swift package is successfully imported,
    // the IDE suggests the correct import for the class
    HelloFromExamplePackage().hello()
}
```

### 指定部署版本 {id=specific-deployment-versions}

如果依赖项要求更高的[部署版本](https://developer.apple.com/documentation/packagedescription/supportedplatform)，请在 `*MinimumDeploymentTarget` 参数中指定。例如，针对 iOS：

```kotlin
kotlin {
    swiftPMDependencies {
        iosMinimumDeploymentTarget.set("16.0")
    }
}
```

### Swift 包的位置和版本 {id=location-and-version-of-swift-packages}

与 `Package.swift` 清单文件类似，你可以在 `swiftPackage()` 调用中指定 Swift 包的位置和版本。两者都提供了多种互斥的选项。

要设置位置，可以使用 URL 或 [SwiftPM 注册表 ID](https://docs.swift.org/swiftpm/documentation/packagemanagerdocs/usingswiftpackageregistry)：

```kotlin
swiftPackage(
    // Option 1, URL string
    // Points to the Git repository of the package
    url = url("https://github.com/firebase/firebase-ios-sdk.git")

    // Option 2, Swift Package Registry ID
    // See Apple documentation on using a package registry linked above  
    repository = id("...")
)
```

要指定版本，可以使用以下 Gradle 风格或 Git 风格的版本格式：

```kotlin
swiftPackage(
    // Similar to the Gradle 'require' version constraint,
    // starting with the specified version
    version = from("1.0")

    // Similar to the Gradle 'strict' version constraint,
    // exactly matching the specified version
    version = exact("2.0")

    // Git-specific version specification,
    // matching the specified branch or revision
    version = branch("master")
    // Or
    version = revision("e74b07278b926c9ec6f9643455ea00d1ce04a021")
)
```

## Kotlin/Native 动态框架的已知限制 {id=known-limitations-with-dynamic-kotlin-native-frameworks}

目前，SwiftPM 导入集成尚无法处理生成 Kotlin/Native 动态框架时可能出现的所有特殊情况。你可能会在 Xcode 构建期间遇到问题，或在运行时看到警告，例如：

* `Undefined symbols for architecture ...: "...", referenced from: ld: symbol(s) not found ...`
* `dyld: Symbol not found: ...`
* `objc[...]: Class _Foo is implemented in both /path/to/Shared and /path/to/Bar. This may cause spurious casting failures and mysterious crashes. One of the duplicates must be removed or renamed.`

解决这类问题的一种常用方法是将 `isStatic` 属性设为 `true`，更改框架的链接方式：

```kotlin
// shared/build.gradle.kts
kotlin {
    listOf(
        iosArm64(),
        iosSimulatorArm64()
    ).forEach { iosTarget ->
        iosTarget.binaries.framework {
            baseName = "Shared"

            // Set this property to "true"
            isStatic = true
        }
    }
}
```

如果遇到上述问题、需要保留 `isStatic=false` 设置，或者更改此属性后仍然构建失败，请在 Slack 频道中告诉我们。[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)并加入 [#kmp-swift-package-manager](https://kotlinlang.slack.com/archives/C09TW68099C)。

## 下一步 {id=what-s-next}

详细了解[如何将 KMP 项目从 CocoaPods 依赖项迁移到 SwiftPM 依赖项](multiplatform-cocoapods-spm-migration.md)。
