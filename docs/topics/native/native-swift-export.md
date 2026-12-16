[//]: # (title: 通过 Swift 导出与 Swift 互操作)

<primary-label ref="beta"/>

Kotlin 可以通过目前处于 Beta 阶段的 Swift 导出功能与 Swift 互操作。该功能支持直接导出 Kotlin 源码，让你可以按照 Swift 的惯用写法调用 Kotlin 代码，无需 Objective-C 头文件。

Swift 导出简化了面向 Apple 平台的多平台开发。例如，如果 Gradle 项目使用了顶层函数、密封类型层次结构或 `kotlinx.coroutines` 的流，Swift 导出会生成符合 Swift 惯例的 API。各项目的导入语句清晰简洁，避免了 Objective-C 中容易引起混淆的下划线和修饰后的名称。

Swift 导出的主要功能如下。

* **多模块支持**。每个 Gradle 项目都会导出为独立的 Swift 模块，简化函数调用。
* **密封类型层次结构**。Swift 导出会为每个密封类型生成一个 `sealedType()` 函数，让你在 Swift 中可以使用穷尽所有分支的 `switch` 语句。
* **包支持**。导出时显式保留 Kotlin 包，避免生成的 Swift 代码出现命名冲突。
* **SwiftPM 支持**。可以生成供 iOS 项目使用的 Swift 包。
* **类型别名**。Kotlin 类型别名在导出到 Swift 后得以保留，提高代码可读性。
* **改进基本类型的可空性支持**。通过 Objective-C 互操作时，为保留可空性，需要将 `Int?` 等类型装箱为 `KotlinInt` 等包装类。Swift 导出可以直接转换可空性信息。
* **重载**。可以在 Swift 中无歧义地调用 Kotlin 的重载函数。
* **包名折叠规则**。可以使用 `rootPackage` 属性移除所生成 Swift 代码中的公共包名前缀。
* **自定义模块名称**。可以在 Kotlin 项目的 Gradle 配置中自定义生成的 Swift 模块名称。
* **并发支持**。可以在 Swift 中直接调用 Kotlin 挂起代码，并将 `kotlinx.coroutines` 的流导出为 Swift 的 `AsyncSequence`。
* **[跨语言继承](native-swift-export-mappings.md#cross-language-inheritance)**。可以在 Swift 中实现 Kotlin 接口并继承 Kotlin 类，从而支持[反向导入](native-lib-import-stability.md#swift-library-import)模式。

## 在 Swift 导出与 Objective-C 互操作之间做选择 {id="choose-between-swift-export-and-objective-c-interop"}

Swift 导出会编译 Kotlin 代码，为导出的模块生成 Swift API。它会解析导出模块的依赖图，为模块及其依赖项生成 Swift 声明，并生成供 Xcode 使用的 Swift 包或静态库。每个导出的 Gradle 模块都对应一个 Swift 模块。与通过 Objective-C 框架公开 Kotlin 代码的互操作方式不同，Swift 导出将 Kotlin 声明直接映射到 Swift，无需经过 Objective-C 头文件。

在以下情况下，适合选择 Swift 导出。

* 希望每个导出的 Gradle 模块都对应一个独立的 Swift 模块。
* 希望获得原生 Swift API，无需引入 Objective-C 框架。
* 需要直接支持现代 Swift 并发机制、`AsyncSequence` 和跨语言继承。
* 能够满足最低版本要求，包括 Kotlin 2.5.0、Xcode 16，以及 Apple 部署目标版本 iOS 18.0、tvOS 18.0、macOS 15.0 或 watchOS 11.0。

在以下情况下，适合继续使用 Objective-C 互操作。

* 项目仍依赖 CocoaPods 或现有的 Objective-C 框架。
* 应用必须支持早于 iOS 18.0、macOS 15.0、tvOS 18.0 或 watchOS 11.0 的 Apple 系统版本。
* 需要从 Objective-C 代码调用 Kotlin/Native。通过 Objective-C 互操作生成的头文件可供 Objective-C 和 Swift 使用，而 Swift 导出生成的 API 只能从 Swift 调用。
* 尚未准备好改写迁移涉及的所有 Swift 调用点。

Swift 导出和 Objective-C 互操作可以在同一个 Gradle 模块中共存，但请勿将两者的产物链接到同一个 Xcode 目标，否则会嵌入两份 Kotlin 运行时。如果项目面向多个 Apple 目标，请逐个迁移。

<deflist>
    <def title="配置" id="native-swift-export-cards">
        <p>在多平台项目中配置 Swift 导出。</p>
        <p><a href="native-swift-export-setup.md">配置</a></p>
    </def>
    <def title="迁移">
        <p>从 Objective-C 互操作迁移到 Swift 导出。</p>
        <p><a href="native-swift-export-migration-guide.md">迁移</a></p>
    </def>
</deflist>

有关 Kotlin 概念如何映射到 Swift 的详细信息，请参阅[Kotlin 与 Swift 之间的映射](native-swift-export-mappings.md)。还可以运行 [`swift-export-sample`](https://github.com/Kotlin/swift-export-sample) 示例项目，了解 Swift 导出配置以及从 Kotlin 到 Swift 的映射。

## 提供反馈 {id="leave-feedback"}

我们计划在后续 Kotlin 版本中扩展 Swift 导出功能并使其逐步稳定，以改善 Kotlin 与 Swift 之间的互操作性。欢迎通过以下渠道提供反馈。

* [获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)并加入 Kotlin Slack 的 [#swift-export](https://kotlinlang.slack.com/archives/C073GUW6WN9) 频道。
* 在 [YouTrack](https://kotl.in/issue) 中报告问题。

## 后续步骤 {id="what-s-next"}

* [为项目配置 Swift 导出](native-swift-export-setup.md)
* [了解 Kotlin 声明如何映射到 Swift](native-swift-export-mappings.md)
* [从 Objective-C 互操作迁移到 Swift 导出](native-swift-export-migration-guide.md)
