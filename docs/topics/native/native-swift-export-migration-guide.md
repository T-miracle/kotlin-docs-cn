[//]: # (title: 从 Objective-C 互操作迁移到 Swift 导出)
<primary-label ref="beta"/>

以前，Swift 只能通过[Objective-C 框架](native-objc-interop.md)间接访问 Kotlin 代码。[Swift 导出](native-swift-export.md)可以直接根据 Kotlin 源码生成原生 Swift API，无需 Objective-C 中间层。

本指南比较这两种方式，并介绍如何将现有 Kotlin Multiplatform 项目从 Objective-C 框架迁移到 Swift 导出。

1. [更新 Gradle 构建配置](#update-the-gradle-configuration)，将 `binaries.framework {}` 替换为 `export { swift {} }` 块。
2. [更新 Xcode 项目](#update-the-xcode-project)，改用直接集成或 Swift 包集成。
3. [准备要导出的 Kotlin API](#prepare-the-kotlin-api)，控制 Swift 导出会公开哪些公共声明和依赖项。
4. [改写 Swift 代码](#update-the-swift-code)，因为几乎所有 Kotlin 声明在 Swift 中的表示方式都发生了变化。

> 可以先查看已配置好 Swift 导出的[公开示例项目](https://github.com/Kotlin/swift-export-sample)。
>
> 也可以使用我们[准备好的技能](https://github.com/Kotlin/kotlin-agent-skills/blob/main/skills/kotlin-native-swift-export-migration/SKILL.md)将迁移交给你选择的 AI 智能体。请注意，AI 处理结果并非完全可预测。
>
{style="tip"}

## 检查迁移要求 {id="check-the-requirements"}

Swift 导出处于 [Beta](components-stability.md#stability-levels-explained) 阶段，要求比通过 Objective-C 互操作更严格。开始迁移之前，请逐项检查以下要求。

| 要求 | 详情 |
|---|---|
| Kotlin | 2.5.0 或更高版本。编译器插件和 KSP 处理器的版本必须与该 Kotlin 版本兼容。早期版本使用现已弃用的 `swiftExport {}` DSL。 |
| 构建工具 | Gradle 8.14 或更高版本。如果项目包含 Android 目标，还需使用 Android Gradle 插件 8.8.2 或更高版本。 |
| 部署目标 | iOS 18.0、macOS 15.0、tvOS 18.0、watchOS 11.0 或更高版本。生成的并发支持代码依赖较新的 Apple 运行时 API。部署目标低于上述版本时，构建会失败。 |
| Xcode | Xcode 16 或更高版本，并且将 `ENABLE_USER_SCRIPT_SANDBOXING` 设为 `NO`。 |
| Xcode 集成方式 | 不支持[CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)。请先将项目改为[Swift 包集成](https://kotlinlang.org/docs/multiplatform/multiplatform-spm-export.html)或[直接集成](https://kotlinlang.org/docs/multiplatform/multiplatform-direct-integration.html)，再开始迁移。 |

如果项目暂时无法满足其中某项要求，例如应用必须支持较早版本的 iOS，请推迟迁移，避免只执行部分迁移步骤。

> Swift 导出和 Objective-C 互操作可以在同一个 Gradle 模块中共存，但请勿将两者的产物链接到同一个 Xcode 目标，否则会嵌入两份 Kotlin 运行时。如果项目面向多个 Apple 目标，请逐个迁移。
>
{style="note"}

## 检查当前配置 {id="review-your-current-setup"}

在进行任何更改之前，请收集以下项目信息。

* Apple 应用使用的 Kotlin 聚合模块、框架的 `baseName`，以及 `export()` 中列出的依赖项。
* 链接该框架的 Xcode 项目和目标、相应的构建阶段和构建设置，以及采用的集成方式，例如直接集成、CocoaPods 或通过自定义 XCFramework 配置生成的 Swift 包。
* 参与 Objective-C 导出的 Kotlin 依赖项和编译器插件，尤其是 [SKIE](https://skie.touchlab.co/) 和 KMP-NativeCoroutines。
* Objective-C 互操作专用的 Kotlin 注解，包括 `@ObjCName`、`@HiddenFromObjC`、`@ShouldRefineInSwift` 和 `@Throws`，以及 `@NativeCoroutines` 等 KMP-NativeCoroutines 注解。
* Swift 代码中沿用的 Objective-C 惯用写法，例如 `FooKt.` 文件门面类、`KotlinInt` 等装箱类型、`companion`、`doCopy()`、完成处理函数，以及 `onEnum(of:)` 等 SKIE 辅助函数。

开始前先构建一次项目，确认构建正常，方便判断后续故障是否由迁移引起。

## 更新 Gradle 配置 {id="update-the-gradle-configuration"}

将聚合模块中的框架声明替换为 `kotlin {}` 扩展中的 `export {}` 块。

<compare first-title="迁移前" second-title="迁移后">
    <code-block lang="kotlin">
        kotlin {
            listOf(iosArm64(), iosSimulatorArm64()).forEach {
                it.binaries.framework {
                    baseName = "Shared"
                    isStatic = true
                    export(project(":models"))
                }
            }
        }
    </code-block>
    <code-block lang="kotlin">
        kotlin {
            iosArm64()
            iosSimulatorArm64()
            export {
                swift {
                    // Keeps the old framework name for this module; exported dependencies have their own Swift module names
                    moduleName = "Shared"
                    // Removes the package prefix from the generated Swift code
                    rootPackage = "com.example.shared"
                    // Enables the Xcode integration for this module
                    xcodeIntegration {
                        // Optional: overrides the options of an exported dependency
                        configure(project(":models")) {
                            moduleName = "Models"
                            rootPackage = "com.example.models"
                        }
                    }
                }
            }
            sourceSets {
                commonMain.dependencies {
                    // Direct api dependencies are exported fully
                    api(project(":models"))
                }
            }
        }
    </code-block>
</compare>

每个导出的 Gradle 项目都对应一个独立的 Swift 模块。保留原框架名称只能让该模块自身声明的导入语句保持不变。对于多模块应用，还需将来自导出依赖项的声明的导入语句更新为使用新模块名。

改写构建文件时，请注意以下区别。

* Swift 导出会自行构建静态库，因此不再需要 `binaries.framework {}` 块。除非其他使用方仍依赖 Objective-C 框架，否则请移除该块。`baseName`、`isStatic`、`export()`、`transitiveExport` 和 `linkerOpts` 选项对 Swift 导出均不生效。
* 不再使用 `export()` 列表。直接的 `api` 依赖项会完整导出。对于 `implementation` 依赖项和传递依赖项，只导出通过已导出的公共 API 可达的部分。在 `xcodeIntegration {}` 或 `swiftPackageIntegration {}` 块中调用 `configure()`，可以覆盖依赖项的选项，或通过 `SwiftExportVisibility.HIDDEN` 排除该依赖项。
* 聚合模块必须声明所用的集成方式。`xcodeIntegration()` 为直接集成注册 `embedSwiftExportForXcode` 任务，`swiftPackageIntegration()` 为 Swift 包集成注册 `export<BuildType>SwiftPackage` 任务。两者都不调用就不会注册任何集成任务。如果不同使用方需要不同的输出，可以同时声明两种集成方式。
* 不要同时使用 `export { swift {} }` 块和已弃用的 `swiftExport {}` 块，否则会导致构建错误。`rootPackage` 对应旧版 DSL 中的 `flattenPackage`。
* 在常规的 `compilerOptions {}` 块中设置编译器实参。默认会导出 KDoc 注释，因此无需指定 `-Xexport-kdoc`。

### 移除 Objective-C 相关工具 {id="remove-the-tooling-related-to-objective-c"}

大多数用于绕过 Objective-C 互操作限制的工具，在 Swift 导出中都有相应的替代方案。

<deflist type="medium">
    <def title="CocoaPods 插件">
        <p>移除 <code>kotlin("native.cocoapods")</code> 插件、<code>cocoapods {}</code> 块以及 <code>Podfile</code> 中的 pod。Swift 导出不支持 CocoaPods，因此请在迁移前先单独将项目改为使用本地 Swift 包，再使用 Swift 包集成。</p>
    </def>
    <def title="SKIE">
        <p>移除插件和 <code>skie {}</code> 块。Swift 导出原生支持 SKIE 的主要功能。密封类型层次结构会通过 <code>sealedType()</code> 函数转换为 Swift 的 <code>enum</code> 类型，挂起函数转换为 <code>async</code> 函数，流转换为 <code>AsyncSequence</code>。</p>
    </def>
    <def title="KMP-NativeCoroutines">
        <p>迁移期间，保留 Gradle 插件、KSP 处理器和相应的注解，使用它们的 Swift 导出兼容模式。这样，现有的 Swift 调用点可以继续工作，代码改动也会少得多。等调用点都直接使用生成的 Swift 导出 API 后，再清理这些工具和注解。</p>
    </def>
    <def title="XCFramework 和 Swift 包分发">
        <p>使用 <code>swift {}</code> 块中的 <code>swiftPackageIntegration()</code> 函数启用内置的 Swift 包集成，替换自定义的 XCFramework 发布流程、KMMBridge 或 <code>multiplatform-swiftpackage</code> 插件。</p>
    </def>
    <def title="遗留的 Gradle 属性">
        <p>移除 <code>kotlin.native.cocoapods.*</code> 及 SKIE 专用属性等设置。</p>
    </def>
</deflist>

如果依赖图中包含 `kotlinx.coroutines`，Swift 导出会自动启用协程支持。

## 更新 Xcode 项目 {id="update-the-xcode-project"}

Swift 导出支持两种集成方式。所需的 Xcode 更改取决于你选择的方式。

* [直接集成](#migrate-to-the-direct-integration)保留 **Run Script** 构建阶段，每次构建时都会调用 Gradle。
* [Swift 包集成](#migrate-to-the-swift-package-integration)生成一个本地 Swift 包，供 Xcode 项目作为包依赖项使用。

请根据 Xcode 项目当前使用 Kotlin 代码的方式选择 Swift 导出的集成方式。

<deflist type="medium">
    <def title="直接集成">
        <p>继续使用直接集成。这种方式与你的现有配置最接近，迁移只会影响运行脚本阶段和构建设置。</p>
    </def>
    <def title="CocoaPods">
        <p>CocoaPods 集成已弃用，Swift 导出也不支持 CocoaPods。请先将项目从 CocoaPods 迁移到本地 Swift 包，再迁移到 Swift 导出。这两个步骤分别修改项目的不同部分，请分开执行。</p>
        <p>迁移后，从 `Podfile` 中移除相应的 pod。</p>
    </def>
    <def title="XCFramework">
        <p>先将 XCFramework 封装为 Swift 包，建立远程集成，再切换到 Swift 导出。也可以同时完成这两步，因为 Swift 导出内置的 Swift 包生成功能可以替代自定义打包流程。</p>
        <p>迁移后，从 Xcode 项目中移除自定义的 XCFramework 依赖项。</p>
    </def>
</deflist>

### 迁移到直接集成 {id="migrate-to-the-direct-integration"}

对于每个链接了 Kotlin 框架的应用或扩展目标，请执行以下操作。

1. 在 **Build Phases** 选项卡中，将 **Run Script** 阶段的 `embedAndSignAppleFrameworkForXcode` 任务替换为 `embedSwiftExportForXcode` 任务。

   ```bash
   cd "$SRCROOT/.."
   ./gradlew :shared:embedSwiftExportForXcode
   ```

   该阶段仍须在 **Compile Sources** 阶段之前运行。
2. 在 `Debug` 和 `Release` 两套配置中更新以下构建设置。

   | 设置 | 值 |
   |---|---|
   | `IPHONEOS_DEPLOYMENT_TARGET` | `18.0` 或更高版本。其他平台请使用相应的设置，macOS 为 `15.0`，tvOS 为 `18.0`，watchOS 为 `11.0`。同时提高本地 `Package.swift` 文件中的 `platforms` 版本。 |
   | `ENABLE_USER_SCRIPT_SANDBOXING` | `NO` |
   | `OTHER_LDFLAGS` | 移除 `-framework <baseName>` 标志。生成的库会自动链接。只有在链接失败时才添加系统库，例如 `-lsqlite3`。 |
   | `FRAMEWORK_SEARCH_PATHS` | 移除指向 Kotlin 模块的 `build/xcode-frameworks` 目录的路径。 |

3. 项目中不再有代码使用 SKIE 后，移除其 Swift 包。项目使用 KMP-NativeCoroutines 的 Swift 导出兼容模式期间，可以保留该包，待后续完成相应清理后再移除。

构建输出位于 `BUILT_PRODUCTS_DIR` 目录中，包括静态库 `lib<Module>.a`、每个导出模块对应的 `.swiftmodule` 文件，以及 `KotlinRuntime`、`KotlinRuntimeSupport` 和 `KotlinCoroutineSupport` 模块。

> 使用直接集成时，只有在 Xcode 环境变量可用时才会注册 Swift 导出任务。请通过 Xcode 或 `xcodebuild` 构建项目，避免直接调用 Gradle。
>
{style="note"}

### 迁移到 Swift 包集成 {id="migrate-to-the-swift-package-integration"}

Swift 导出也可以生成本地 Swift 包，这种方式无需依赖 Xcode 构建阶段。请在 `swift {}` 块中添加 `swiftPackageIntegration()` 调用。

```kotlin
export {
    swift {
        moduleName = "Shared"

        swiftPackageIntegration {
            // Optional: the default is the SwiftPackage directory of the module
            outputDirectory = layout.projectDirectory.dir("SwiftPackage")
        }
    }
}
```

然后更新 Xcode 项目。

1. 使用所需构建类型对应的导出任务生成包。

   ```bash
   ./gradlew :shared:exportReleaseSwiftPackage
   ```

   与直接集成不同，此任务不需要 Xcode 环境变量，因此可以在命令行或 CI 中运行。每次更改 Kotlin 代码后都需重新运行此任务。
2. 在 Xcode 中移除 **Run Script** 阶段以及 pod 或 XCFramework 依赖项。然后选择 **File** | **Add Package Dependencies** | **Add Local**，选择输出目录中与构建类型对应的子目录，例如 `SwiftPackage/Debug`。将 `<Module>Library` 产品链接到应用目标。

   如果应用已有 `Package.swift` 清单文件，请改在该文件中声明依赖项。

   ```swift
   dependencies: [
       .package(name: "Shared", path: "../shared/SwiftPackage/Release")
   ],
   targets: [
       .target(name: "App", dependencies: [.product(name: "SharedLibrary", package: "Shared")])
   ]
   ```

3. 按照[直接集成](#migrate-to-the-direct-integration)中的说明更新部署目标和 `OTHER_LDFLAGS` 构建设置。
4. 项目中不再有代码使用 SKIE 后，移除其 Swift 包。项目使用 KMP-NativeCoroutines 的 Swift 导出兼容模式期间，可以保留该包，待后续完成相应清理后再移除。

两种集成方式分别配置。如果两者都保留，请在 `swiftPackageIntegration {}` 块中也为各个依赖项重复相应的 `configure()` 覆盖设置。

> 请将依赖项指向构建类型对应的子目录，避免直接指向输出目录。导出任务会删除该子目录中无法识别的文件，因此请勿将自己的文件放在其中，并将该子目录排除在版本控制之外。所有 Apple 目标平台必须导出相同的一组模块。
>
{style="warning"}

## 准备 Kotlin API {id="prepare-the-kotlin-api"}

每个导出的 Gradle 项目都可以在其 Gradle 构建文件中定义自己的 `export.swift {}` 块，设置 `moduleName` 和 `rootPackage`。请用它们为导出模块命名，否则 Swift 导出会根据 Gradle 坐标生成很长的模块名。

Swift 导出会导出目标模块中的所有公共声明，以及从这些声明可达的依赖项内容。直接的 `api` 依赖项会完整导出。对于 `kotlinx.coroutines`、SQLDelight、Koin 和 `kotlinx.serialization` 等常用库，完整导出往往会导致构建失败或非常缓慢，因此不要将它们声明为供 Swift 使用的模块的直接 `api` 依赖项。建议先创建一个精简的聚合模块，仅公开面向应用的 API，避免在公共签名中使用库类型。

与 Objective-C 互操作一样，Swift 导出不会剔除 Swift 从未引用的声明。过大的公共 API 会拖慢构建、生成大量代码，也会让 Swift API 难以理解，因此值得精简。

* 将 Swift 从不调用的代码设为 `internal`，例如依赖注入模块、HTTP 客户端、仓库实现、映射器和工具类扩展。
* 考虑在导出模块中启用 `explicitApi()`，要求显式选择要公开的声明，并为其指定返回类型。
* 尽量避免在公共签名中使用第三方库的类型。可以公开接口和顶层工厂函数，将实现保持为 `internal`，使用 `internal` 构造函数，并让面向 Swift 的入口点返回 `Unit` 或自定义类型。
* 保持聚合模块精简。对于常用库，优先使用 `implementation`。公开自己的接口、工厂函数、数据类型和 `StateFlow` 或 `Flow` 属性，避免直接公开库类型。如果应用需要某个依赖项的类型，请在 Swift 中显式导入为该依赖项生成的模块。
* 将仅在内部使用的依赖项标为 `implementation`，避免使用 `api`。如果其类型仍出现在导出的公共 API 中，请使用 `xcodeIntegration { configure(libs.example, SwiftExportVisibility.HIDDEN) }` 隐藏该依赖项。隐藏模块只会生成浅层声明，既不会导致构建失败，也不会给 Swift API 引入多余的内容。

> 更改导出 Kotlin 模块中的可见性会影响使用该模块的所有平台。除了 Apple 目标平台，更改后还要重新构建 Android、JVM 等其他 Kotlin Multiplatform 目标平台。
>
{style="note"}

### 在 Swift 中使用 Kotlin 类 {id="use-kotlin-classes-from-swift"}

Kotlin 的 `final` 类会生成为 Swift 的 `final` 类。`open` 和 `abstract` 类也受支持，它们会生成为 Swift 的 `open` 类，可以在 Swift 中继承。实现 Kotlin 接口或继承 Kotlin 类的 Swift 类，必须直接或通过生成的 Kotlin 类间接继承 `KotlinBase`。生成的 `<Module>.swift` 文件导入 `KotlinRuntime` 时未使用 `@_exported`，因此请在每个直接引用 `KotlinBase` 名称的 Swift 文件中显式添加 `import KotlinRuntime`。

对于所有需要在 Swift 中自定义的 Kotlin `open` 成员，请逐一重写。尤其要注意，遗漏抽象成员的重写可能仍能通过编译，却在运行时报错。验证时请实际运行每个 Swift 子类的代码。

### 调整不受支持的结构 {id="adjust-unsupported-constructs"}

某些 Kotlin 结构无法顺利转换。使用它们的声明可能不会出现在生成的 Swift 代码中，或导致构建失败。请按下表更新 Kotlin 代码。

| Kotlin 写法 | 问题 | 处理方式 |
|---|---|---|
| `MutableList`、`MutableSet` 和 `MutableMap` 形参 | 不支持可变集合类型 | 改用只读的 `List`、`Set` 和 `Map` 形参。 |
| 继承 `List`、`Set` 或 `Map` 的自定义类型 | 生成的桥接代码能通过编译，但 Swift 无法实例化该类型 | 公开包装类型，或使用只读集合超类型。 |
| 形参类型是带具体类型实参的泛型类，例如 `Box<String>` | 函数不会导出 | 使用上界或星投影，或引入非泛型的包装类型。 |
| 面向 Swift 的 API 中的泛型类、泛型接口和泛型密封类型层次结构 | 类型实参被擦除，导致 Swift 代码中出现大量强制类型转换 | 在 Kotlin 中完成映射并公开非泛型封装，例如密封的 `ProfileState` 层次结构或 `ProfileRepository` 接口。 |
| 形参默认值 | 不会导出 | 根据 Swift 的调用方式添加显式重载或次构造函数。 |
| 带具化类型参数的 `inline fun` | 不会导出 | 添加接受 `KClass` 形参的变体。 |
| `protected` 成员 | 在 Swift 中不可见，包括 Swift 子类 | 改为公开成员，或添加公共访问器。 |
| 与 [NSObject](https://developer.apple.com/documentation/objectivec/nsobject-swift.class) 成员同名的声明，如 `hash` 或 `description` | Swift 会将其解析为继承自 `NSObject` 的成员，因此导出时会忽略这些声明（[KT-90497](https://youtrack.jetbrains.com/issue/KT-90497)） | 在 Kotlin 中重命名，或使用 `@ObjCName(swiftName = "...")`。 |
| 与 Swift 或 SwiftUI 类型同名的声明，如 `Shape`、`Color` 或 `Result` | 在同时导入 SwiftUI 或 Foundation 的 Swift 文件中出现歧义 | 在 Kotlin 中重命名，或在 Swift 中用模块名限定名称。 |
| 非挂起函数抛出的异常 | 传播到 Swift 时导致应用终止 | 为函数添加 `@Throws` 注解。 |

还可以移除以下仅为适应 Objective-C 互操作而采用的变通写法。
* 仅用于强制将某个类型加入生成的头文件的 `@Throws` 函数。
* 仅用于解决 Objective-C 名称修饰问题的 `@ObjCName` 注解。
* 为避开 `doInit` 前缀所做的重命名。

`@HiddenFromObjC` 仍能使 Swift 导出忽略相应的声明，`@ObjCName(swiftName = "...")` 也仍能重命名声明。

## 更新 Swift 代码 {id="update-the-swift-code"}

构建项目，然后逐个文件处理编译错误。先处理导入语句、文件门面类和装箱类型等可以按固定规则替换的内容，再处理协程、密封类型层次结构等涉及语义变化的部分。

### 名称和命名空间 {id="names-and-namespaces"}

| Objective-C 互操作 | Swift 导出 |
|-----------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `import shared` | 使用 `import Shared` 导入聚合模块中的声明。每个导出的 Gradle 模块都有自己的 Swift 模块名，请导入声明所属的模块。对于使用 `KotlinBase` 的文件，还需添加 `import KotlinRuntime`。生成的模块会导入运行时模块，但不会将其重新导出给你的 Swift 文件。 |
| 对所有包都使用 `Item` | 只有 `rootPackage` 中的声明可直接使用 `Item`。其他包需要使用 `packageName.Declaration` 或 `ExportedKotlinPackages.packageName.Declaration`。 |
| `PlatformKt.platformName()` | 根包中使用 `platformName()`，其他包使用 `packageName.platformName()`。 |
| `UiStateSuccess` | `UiState.Success`，保留类型的嵌套关系。 |
| `doInit()`、`doCopy()`、`doSomething()` | 使用原始 Kotlin 名称，即 `init()`、`copy()` 和 `something()`。 |
| `MyObject()`                            | `MyObject.shared`                                                                                                                                                           |
| `Foo.companion.bar`                     | `Foo.Companion.shared.bar`                                                                                                                                                  |

### 类型和函数 {id="types-and-functions"}

| Objective-C 互操作 | Swift 导出 |
|----------------------------------------------------------------|---------------------------------------------------------------------------------------------------------|
| `KotlinInt(value: 1)`、`[KotlinInt]`、`KotlinBoolean(bool: b)` | `Int32(1)`、`[Int32]`、`b`。可选值按原样传递，例如 `Int32?`。 |
| `KotlinUnit()`, `KotlinNothing`                                | `()`, `Never`                                                                                           |
| `NSString`、`NSNumber`、`NSArray` 和 `NSDictionary` 包装类型 | 普通 Swift 值。 |
| `MyEnum.entryOne`、`.name`、`.ordinal`、`values()` | 与 Kotlin 原名完全一致的 `MyEnum.ENTRY_ONE`，以及 `.description`、`.rawValue`、`allCases`。 |
| `Box<NSString>(value:)`、`Repository<User>` | 生成的 `Box(value:)` 和 `Repository` 类型不带泛型，读取类型被擦除的值时用 `as!` 强制转换。 |
| 对重载函数使用 `f(param_: 2.0)` | 使用实际的参数标签，例如 `f(param: 2.0 as Float)`。 |
| `a.plus(other: b)`, `a.get(index: i)`                          | `a + b`, `a[i]`                                                                                         |
| 对所有包都使用 `receiver.extensionFunction()` | 根包中的扩展使用 `receiver.extensionFunction()`，其他包中的扩展使用 `pkg.extensionFunction(receiver)`。 |
| `catch let error as NSError` | `catch let error as MyKotlinException`，因为 `kotlin.Throwable` 遵循 `Swift.Error` 协议。 |

### 协程 {id="coroutines"}

挂起函数不再有接受完成处理函数的变体。生成的 Swift 导出 API 直接支持挂起函数，无需第三方增强工具。如果保留 KMP-NativeCoroutines 并启用其 Swift 导出兼容模式，原有的 KMP-NativeCoroutines 调用点在迁移期间仍可正常工作。可以逐步将它们改为以下直接调用形式。

```swift
// Before, with the Objective-C completion handler
repository.loadItem(id: 1) { item, error in /* ... */ }

// Before, with KMP-NativeCoroutines
let item = try await asyncFunction(for: repository.loadItem(id: 1))

// After
Task {
    do {
        let item = try await repository.loadItem(id: 1)
    } catch is CancellationError {
        // The Swift task was cancelled, which also cancels the coroutine
    } catch {
        print(error)
    }
}
```

流会转换为具有明确元素类型的 `AsyncSequence` 实例。通过 `value` 属性可以访问 `StateFlow` 的当前值。与挂起函数一样，请逐步将使用 KMP-NativeCoroutines 的流调用点迁移到以下直接调用形式。

```swift
// Before, with the Objective-C collector
try await repository.numbers().collect(collector: NumberCollector())

// Before, with SKIE
for await value in repository.numbers() { print(value) }

// After
for try await value in repository.numbers().asAsyncSequence() { print(value) }

let current = viewModel.state.value
```

### 密封类型层次结构 {id="sealed-hierarchies"}

使用 `sealedType()` 函数替换连续的 `as?` 类型转换和 SKIE 的 `onEnum(of:)` 函数。该函数返回 Swift 的 `enum`，允许使用穷尽所有分支的 `switch` 语句。

```swift
// Before
if let success = state as? UiStateSuccess {
    // ...
} else if let error = state as? UiStateError {
    // ...
}

// After
switch state.sealedType() {
    case .success(let success): print(success.value.items)
    case .error(let error): print(error.value.message)
    case .loading: break
}
```

请留意 `value` 属性。每个枚举项都包装了相应的 Kotlin 实例。

泛型密封接口没有 `sealedType()` 函数。可以继续使用嵌套的 Swift 类型名进行强制转换，或从 Kotlin 公开非泛型的类型层次结构。

## 验证迁移结果 {id="verify-the-migration"}

完成迁移步骤后，请检查各项功能是否正常。部分问题只有在运行时才会出现，因此仅通过编译还不够。请按以下步骤验证迁移结果。

1. 通过 Xcode 或 `xcodebuild` 构建项目。请检查有关类型转换始终失败或不起作用的警告，这些警告通常预示着运行时崩溃。使用 Swift 包集成时，请先重新运行 `export<BuildType>SwiftPackage` 任务，确保包中包含当前的 Kotlin 代码。
2. 在模拟器中运行应用，逐一访问所有使用 Kotlin 代码的界面。留意是否存在未重写的抽象成员、失败的 `as!` 强制转换，以及未声明的 Kotlin 异常。
3. 构建使用该框架的其他 Apple 目标，以及 Android 和 JVM 目标。Kotlin 代码中的可见性更改也会影响这些目标。

### 故障排查 {id="troubleshooting"}

| 问题 | 解决方法 |
|----------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `Task 'embedSwiftExportForXcode' not found` | 在模块的 `export { swift {} }` 块中添加 `xcodeIntegration()`。 |
| `swiftExport {}` 与 `export { swift {} }` 块冲突，导致构建失败 | 移除已弃用的 `swiftExport {}` 块。 |
| `Swift export needs IPHONEOS_DEPLOYMENT_TARGET to be 18.0 or newer` | 提高 Xcode 目标的最低部署版本。 |
| 两个导出的模块解析为相同的 Swift 模块名 | 使用 `configure(dependency) { moduleName = "..." }` 重命名其中一个模块。 |
| 自有模块中生成的 Kotlin 桥接代码编译失败 | 有声明使用了不受支持的结构。请调整 Kotlin 签名或隐藏声明，并向 [YouTrack](https://kotl.in/issue) 报告此类问题，帮助我们修复。 |
| 依赖项中生成的代码导致构建失败 | 使用 `configure(dependency, SwiftExportVisibility.HIDDEN)` 隐藏依赖项，仅从自有模块中公开 Swift 代码需要的封装。 |
| 生成的 Swift 代码中缺少某条声明，或该声明被标记为不可用 | 对照[当前限制](native-swift-export-setup.md#current-limitations)检查并调整 Kotlin 签名。 |
| 模块中的函数在运行时出现致命错误 | 该声明引用了隐藏依赖项中的类型。请改用不公开该类型的封装。 |
| Swift 导出工作进程耗尽内存 | 缩小导出的 API 范围，或使用 Gradle 属性 `kotlin.native.swiftExportWorkerJvmArgs=-Xmx4g` 提高内存上限。工作进程的默认堆大小为 `-Xmx1g`。 |
| Apple 目标导出的模块集合不同，导致 Swift 包导出失败 | 确保所有 Apple 目标都导出相同的一组模块，因为一个 Swift 包只能包含一组模块。 |

## 后续步骤 {id="what-s-next"}

* [为项目配置 Swift 导出](native-swift-export-setup.md)
* [了解 Kotlin 声明如何映射到 Swift](native-swift-export-mappings.md)
* [对比 Objective-C 互操作的映射关系](native-objc-interop.md#mappings)
* [深入了解 Swift 包导出配置](https://kotlinlang.org/docs/multiplatform/multiplatform-spm-export.html)
* [探索已配置好 Swift 导出的示例项目](https://github.com/Kotlin/swift-export-sample)
