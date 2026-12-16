[//]: # (title: 在项目中配置 Swift 导出)
<primary-label ref="beta"/>

在构建文件中使用 `export { swift {} }` DSL 配置 Swift 导出。它描述如何将模块导出到 Swift，例如指定 Swift 模块名和包名折叠规则。请使用 `@OptIn(ExperimentalSwiftExportDsl::class)` 选择加入此 DSL。

可以通过以下两种方式将 Swift 导出的产物接入 Xcode。

* [直接集成 Xcode](#direct-integration)。Gradle 在 Xcode 的一个构建阶段中运行，将生成的 Swift 模块放入应用的构建目录。
* [生成 Swift 包](#swift-package-generation)。Gradle 生成一个自包含的 Swift 包，可以将其作为依赖项添加到 Xcode 项目或其他 Swift 包，无需在 Xcode 中单独配置构建阶段。

> 也可以克隆已配置好 Swift 导出的[公开示例](https://github.com/Kotlin/swift-export-sample)。其中包含配置示例、一个实际使用该包的项目以及已知限制的说明。
>
{style="tip"}

## 直接集成 {id="direct-integration"}

将 iOS 框架连接到 Xcode 项目的[直接集成方式](https://kotlinlang.org/docs/multiplatform/multiplatform-direct-integration.html)，是通过 IntelliJ IDEA 中的 Kotlin Multiplatform 插件或[网页向导](https://kmp.jetbrains.com/)创建 Kotlin Multiplatform 项目时的标准配置。

### 配置 Kotlin 项目 {id="configure-kotlin-project"}

要直接集成 Xcode，请配置共享模块的 `build.gradle.kts` 文件。必须调用 `xcodeIntegration()`，让 Xcode 可以使用 Swift 导出结果。该调用会完成以下配置。

* 注册[`embedSwiftExportForXcode` 任务](#configure-xcode-project)，供 Xcode 在 **Run Script** 构建阶段执行。
* 添加 Gradle 配置和任务，用于解析导出模块的依赖图、为模块及其依赖项生成 Swift 代码，并将其编译为 Xcode 可用的形式。

导出模块声明的依赖项会自动导出。

* 直接的 `api` 依赖项会完整导出，即其所有公开 API 在 Swift 中均可用。
* 直接的 `implementation` 依赖项和传递依赖项采用传递导出方式。Swift 只能访问其中通过导出模块的公开 API 暴露出来的那部分 API。

可以参考以下构建文件，为项目配置 Swift 导出。

```kotlin
// subproject/build.gradle.kts
import org.jetbrains.kotlin.gradle.swiftexport.ExperimentalSwiftExportDsl

kotlin {

    iosArm64()
    iosSimulatorArm64()

    // This configuration is used when exporting ":subproject"
    // as a dependency of ":shared"
    export {
        @OptIn(ExperimentalSwiftExportDsl::class)
        swift {
            // Sets the root module name
            moduleName = "Subproject"

            // Sets the collapse rule
            // Removes package prefix from generated Swift code
            rootPackage = "com.subproject.library"
        }
    }
}
```

```kotlin
// shared/build.gradle.kts
import org.jetbrains.kotlin.gradle.swiftexport.ExperimentalSwiftExportDsl

kotlin {

    iosArm64()
    iosSimulatorArm64()

    export {
        @OptIn(ExperimentalSwiftExportDsl::class)
        swift {
            // Sets the root module name
            moduleName = "Shared"

            // Sets the collapse rule
            // Removes package prefix from generated Swift code
            rootPackage = "com.example.sandbox"

            // Enables Xcode integration for this module
            xcodeIntegration {
                // Configures external module export
                configure(libs.utils) {
                    // Optional: overrides the exported module name
                    moduleName = "Utils"
                    // Optional: overrides the collapse rule of the exported dependency
                    rootPackage = "com.example.utils"
                }
            }
        }
    }

    sourceSets {
        commonMain {
            dependencies {
                // These dependencies are automatically
                // included in Swift export
                api(project(":subproject"))
                api(libs.utils)
            }
        }
    }
}
```

直接集成会自动生成所有必要文件，包括 `swiftmodule` 文件、静态库 `.a`、头文件和 `modulemap` 文件，并将它们复制到 Xcode 的构建目录。

可以通过以下两种方式覆盖导出的依赖项的默认 `moduleName` 和 `rootPackage` 值。

* 在依赖项自身的构建文件中使用 `export { swift {} }` 块。
* 在使用该依赖项的模块的构建文件中，在 `xcodeIntegration {}` 块内调用 `configure()`。此函数接受项目依赖项、外部依赖项和版本目录访问器。

如果存在多个值，Swift 导出会按以下顺序采用第一个可用的值。

1. 使用依赖项的模块在 `xcodeIntegration {}` 块中设置的值。
2. 依赖项在自身构建文件中声明的值。
3. 根据依赖项坐标推导出的默认值。

依赖项自身声明的配置可以随库发布。如果库作者为库提供了覆盖默认设置的选项，Gradle 会在 Swift 导出时自动读取并应用这些选项。在 `xcodeIntegration {}` 块中指定的覆盖选项仅对本地构建生效，不会发布。

> 如果对导出依赖图之外的依赖项调用 `configure()`，或两个导出的依赖项使用相同的 Swift 模块名，构建将失败。
>
{style="warning"}

### 配置 Xcode 项目 {id="configure-xcode-project"}

要在 Xcode 项目中集成 Swift 导出，请按以下步骤配置。

1. 在 Xcode 中打开项目设置。
2. 在 **Build Phases** 选项卡中，找到包含 `embedAndSignAppleFrameworkForXcode` 任务的 **Run Script** 阶段。
3. 修改该阶段的脚本，改为运行 `embedSwiftExportForXcode` 任务。以[上面的示例](#configure-kotlin-project)为例：

   ```bash
   ./gradlew :shared:embedSwiftExportForXcode
   ```

   ![添加 Swift 导出脚本](xcode-swift-export-run-script-phase.png){width=700}

4. 构建项目。

构建会在输出目录中生成 Swift 模块。

## 生成 Swift 包 {id="swift-package-generation"}

除直接集成外，Swift 导出还可以生成 Swift 包，其中包含 Swift API 源码、桥接和运行时头文件，以及一个包含已编译 Kotlin 库的 XCFramework。

这样就可以在 Xcode 项目中直接使用 Swift 包。Swift 源码由 Xcode 编译，无需添加 Gradle 构建阶段。请在已安装 Xcode 的 macOS 上生成包，并将 iOS 应用的部署目标设为 **iOS 18.0** 或更高版本。

在共享模块中启用 `swiftPackageIntegration`，替换[直接集成](#configure-kotlin-project)使用的 `xcodeIntegration`。如果从直接集成切换过来，还要在 Xcode 中移除 `embedSwiftExportForXcode` 运行脚本。

```kotlin
// shared/build.gradle.kts
import org.jetbrains.kotlin.gradle.swiftexport.ExperimentalSwiftExportDsl

kotlin {
    iosArm64()
    iosSimulatorArm64()

    export {
        @OptIn(ExperimentalSwiftExportDsl::class)
        swift {
            moduleName = "Shared"
            rootPackage = "com.example.sandbox"

            swiftPackageIntegration {
                // Optional: specify the package output directory
                outputDirectory.set(
                    layout.projectDirectory.dir("SwiftPackage")
                )
            }
        }
    }
}
```

`outputDirectory` 是可选项，默认指向模块构建脚本所在目录下的 `SwiftPackage` 目录。包中包含已配置的 Apple 目标平台，本例为 iOS 真机和模拟器。如需自定义依赖项的导出方式，可参照直接集成的示例，在 `swiftPackageIntegration` 中调用 `configure()`。

以下是一组示例步骤。

1. 在 `shared/src/commonMain/kotlin/Greeting.kt` 中声明一个函数。

    ```kotlin
    package com.example.sandbox

    fun greeting(): String = "Hello from Kotlin"
    ```

2. 根据所需的 Kotlin 二进制配置，运行对应的导出任务。

    ```bash
    # Generates shared/SwiftPackage/Debug
    ./gradlew :shared:exportDebugSwiftPackage

    # Generates shared/SwiftPackage/Release
    ./gradlew :shared:exportReleaseSwiftPackage
    ```

3. 在 Xcode 中选择 **File | Add Package Dependencies | Add Local**，然后选择 `shared/SwiftPackage/Debug` 或 `shared/SwiftPackage/Release`。请勿选择它们的父目录。

4. 将 **SharedLibrary** 产品添加到应用目标。其名称由配置中的 `moduleName` 加上后缀 `Library` 组成。Swift 的 `import` 语句中只需使用 `Shared`。

5. 在 Swift 中导入模块并调用导出的函数。由于已在 `rootPackage` 中指定包名，因此可以直接调用 `greeting()`。

    ```swift
    import Shared

    print(greeting())
    ```

更改 Kotlin 代码或导出配置后，请重新运行导出任务，再重新构建应用。切换 Xcode 的构建配置不会切换包目录。依赖 `Debug` 包时，仍然使用调试版 Kotlin 二进制文件。需要发布版二进制文件时，请选择 `Release` 包。

生成 Swift 包存在以下已知问题。

* 目前不支持通过 `swiftPMDependencies` 导入的依赖项。
* 如果使用生成的包时 SwiftUI 预览崩溃，请尝试选择 **Editor | Canvas | Use Legacy Previews Execution**，或将包的产品改为动态库（参阅 [KT-91412](https://youtrack.jetbrains.com/issue/KT-91412)）。

## 当前限制 {id="current-limitations"}

Swift 导出还存在以下通用问题。

* Swift 导出 DSL 没有提供传递编译器实参的 API，包括传给链接任务的实参。请改在 _模块级_ 的 `compilerOptions {}` 块中设置所需选项。如果项目必须通过 Swift 导出 DSL 传递编译器实参，请在 [YouTrack](https://kotl.in/issue) 中描述你的使用场景。
* 如果使用了需要选择加入的声明，请在执行导出的模块的 Gradle 构建文件中显式添加 `optIn` 编译器选项。以下示例使用 `kotlinx.datetime` 库。

  ```kotlin
  export {
      swift {
          moduleName = "Shared"

          xcodeIntegration {
              configure("org.jetbrains.kotlinx:kotlinx-datetime:%dateTimeVersion%") {
                  moduleName = "KotlinDateTime"
                  rootPackage = "kotlinx.datetime"
              }
          }
      }
  }

  // Add a separate opt-in block at the module level
  compilerOptions {
      optIn.add("kotlin.time.ExperimentalTime")
  }
  ```

## 后续步骤 {id="what-s-next"}

* [了解 Kotlin 声明如何映射到 Swift](native-swift-export-mappings.md)
* [从 Objective-C 互操作迁移到 Swift 导出](native-swift-export-migration-guide.md)
* [深入了解 iOS 集成方式](https://kotlinlang.org/docs/multiplatform/multiplatform-ios-integration-overview.html)
