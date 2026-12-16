[//]: # (title: 常见问题)

## Kotlin Multiplatform {id=kotlin-multiplatform}

### 什么是 Kotlin Multiplatform？ {id=what-is-kotlin-multiplatform}

[Kotlin Multiplatform](https://www.jetbrains.com/kotlin-multiplatform/)（KMP）是 JetBrains 推出的开源技术，为跨平台开发提供了灵活的方案。你可以为多个平台创建应用并在平台间高效复用代码，同时保留原生编程的优势。Kotlin Multiplatform 可用于开发 Android、iOS、桌面、Web、服务器端等平台的应用。

### 使用 Kotlin Multiplatform 可以共享界面代码吗？ {id=can-i-share-ui-code-using-kotlin-multiplatform}

可以。[Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/) 是 JetBrains 基于 Kotlin 和 [Jetpack Compose](https://developer.android.com/jetpack/compose) 开发的声明式界面框架，支持为 iOS、Android、桌面和 Web 等平台创建共享界面组件，让应用在不同设备和平台上的界面保持一致。

详情请参见 [Compose Multiplatform](#compose-multiplatform) 一节。

### Kotlin Multiplatform 支持哪些平台？ {id=what-platforms-does-kotlin-multiplatform-support}

Kotlin Multiplatform 支持 Android、iOS、桌面、Web、服务器端等平台。进一步了解[支持的平台](supported-platforms.md)。

### 开发跨平台应用应该使用哪款 IDE？ {id=in-which-ide-should-i-work-on-my-cross-platform-app}

建议使用 IntelliJ IDEA 或 Android Studio 开发 Kotlin Multiplatform 项目。

如果 Kotlin Multiplatform 项目的目标平台包含 iOS，你需要在计算机上安装 [Xcode](https://developer.apple.com/xcode/)，以便编写 iOS 专属代码并运行 iOS 应用。

### 如何创建 Kotlin Multiplatform 项目？ {id=how-do-i-create-a-new-kotlin-multiplatform-project}

[创建 Kotlin Multiplatform 应用](get-started.topic)系列教程将分步指导你创建 Kotlin Multiplatform 项目。你可以自行决定只共享逻辑，还是同时共享逻辑和界面。

### 如何将现有的 Android 应用迁移到 Kotlin Multiplatform？ {id=i-have-an-existing-android-application-how-can-i-migrate-it-to-kotlin-multiplatform}

[让 Android 应用也能在 iOS 上运行](multiplatform-integrate-in-existing-app.md)这篇教程将逐步介绍如何让 Android 应用以原生界面在 iOS 上运行。

[将 Jetpack Compose 应用迁移到 Kotlin Multiplatform](migrate-from-android.md) 是一篇进阶教程，完整展示了如何将复杂的 Android 应用迁移到多平台，包括如何将界面迁移到 Compose Multiplatform。

### 哪里可以找到能动手尝试的完整示例？ {id=where-can-i-get-complete-examples-to-play-with}

请查看这份[实际项目示例列表](multiplatform-samples.md)。

### 哪里可以找到使用 Kotlin Multiplatform 开发的实际应用？哪些公司在生产环境中使用 KMP？ {id=where-can-i-find-a-list-of-real-life-kotlin-multiplatform-applications-what-companies-use-kmp-in-production}

请查看[案例研究列表](https://kotlinlang.org/case-studies/?type=multiplatform)，借鉴已在生产环境中采用 Kotlin Multiplatform 的企业的经验。

### 可以在哪些操作系统上使用 Kotlin Multiplatform？ {id=which-operating-systems-can-work-with-kotlin-multiplatform}

如果要编写共享代码，或编写 iOS 以外其他平台的专属代码，可以使用 IDE 支持的任何操作系统。

如果要编写 iOS 专属代码并在模拟器或真机上运行 iOS 应用，请使用运行 macOS 的 Mac。根据 Apple 的要求，iOS 模拟器只能在 macOS 上运行，无法在 Microsoft Windows 或 Linux 等其他操作系统上运行。

进一步了解[推荐的 IDE](recommended-ides.md)。

### 如何在 Kotlin Multiplatform 项目中编写并发代码？ {id=how-can-i-write-concurrent-code-in-kotlin-multiplatform-projects}

你仍然可以在 Kotlin Multiplatform 项目中使用协程和流来编写异步代码。如何调用这些代码取决于调用方。有关如何在 Kotlin 中调用挂起函数和使用流，已有大量文档，尤其是针对 Android 开发的文档。[从 Swift 调用它们](https://kotlinlang.org/docs/native-arc-integration.html#completion-handlers)则需要多做一些工作，详情请参见 [KT-47610](https://youtrack.jetbrains.com/issue/KT-47610)。

目前，从 Swift 调用挂起函数和使用流的最佳做法是将 [KMP-NativeCoroutines](https://github.com/rickclephas/KMP-NativeCoroutines) 等插件和库与 Swift 的 `async`/`await` 或 Combine、RxSwift 等库配合使用。

目前，KMP-NativeCoroutines 经过了更充分的实践检验，支持 `async`/`await`、Combine 和 RxSwift 这些并发方案。SKIE 的配置可能更简单，所需的代码也更少。例如，它可以直接将 Kotlin 的 `Flow` 映射为 Swift 的 `AsyncSequence`。这两个库都支持正确取消协程。

用法请参见 [](multiplatform-upgrade-app.md) 教程。

### 什么是 Kotlin/Native？它与 Kotlin Multiplatform 有什么关系？ {id=what-is-kotlin-native-and-how-does-it-relate-to-kotlin-multiplatform}

[Kotlin/Native](https://kotlinlang.org/docs/native-overview.html) 是将 Kotlin 代码编译为原生二进制文件的技术，生成的文件无需虚拟机即可运行。它包含一个[基于 LLVM](https://llvm.org/) 的 Kotlin 编译器后端和 Kotlin 标准库的原生实现。

Kotlin/Native 主要面向不宜或无法使用虚拟机的平台，例如嵌入式设备和 iOS。如果需要生成无需额外运行时或虚拟机即可独立运行的程序，Kotlin/Native 尤其适合。

例如，在移动应用中，同一份用 Kotlin 编写的共享代码，在 Android 上通过 Kotlin/JVM 编译为 JVM 字节码，在 iOS 上则通过 Kotlin/Native 编译为原生二进制文件。这样，两个平台都能顺利集成 Kotlin Multiplatform。

![Kotlin/Native 和 Kotlin/JVM 二进制文件](kotlin-native-and-jvm-binaries.png){width=350}

### 如何加快 Kotlin Multiplatform 模块在原生平台（iOS、macOS、Linux）上的编译速度？ {id=how-can-i-speed-up-my-kotlin-multiplatform-module-compilation-for-native-platforms-ios-macos-linux}

请参见[缩短 Kotlin/Native 编译时间的技巧](https://kotlinlang.org/docs/native-improving-compilation-time.html)。

## Compose Multiplatform {id=compose-multiplatform}

### 什么是 Compose Multiplatform？ {id=what-is-compose-multiplatform}

[Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/) 是 JetBrains 开发的现代声明式响应式界面框架，只需少量 Kotlin 代码即可轻松构建用户界面。编写一次界面，就能在所有受支持的平台上运行，包括 iOS、Android、桌面（Windows、macOS、Linux）和 Web。

### 它与 Android 的 Jetpack Compose 有什么关系？ {id=how-does-it-relate-to-jetpack-compose-for-android}

Compose Multiplatform 与 Google 开发的 Android 界面框架 [Jetpack Compose](https://developer.android.com/jetpack/compose) 共享大部分 API。实际上，使用 Compose Multiplatform 开发 Android 应用时，应用就是在 Jetpack Compose 上运行的。其他平台上的底层实现细节可能与 Android 的 Jetpack Compose 有所不同，但提供的 API 仍然相同。

详情请参见[两个框架之间的关系概览](compose-multiplatform-and-jetpack-compose.md)。

### 可以在哪些平台之间共享界面？ {id=between-which-platforms-can-i-share-my-ui}

我们希望你能够在 Android、iOS、桌面（Linux、macOS、Windows）和 Web（基于 Wasm）这些主流平台的任意组合之间共享界面。目前，Compose Multiplatform 对 Android、iOS 和桌面平台的支持已进入稳定阶段。详情请参见[支持的平台](supported-platforms.md)。

### 可以在生产环境中使用 Compose Multiplatform 吗？ {id=can-i-use-compose-multiplatform-in-production}

Compose Multiplatform 的 Android、iOS 和桌面目标已进入稳定阶段，可以用于生产环境。

基于 WebAssembly 的 Compose Multiplatform Web 版处于 Beta 阶段，意味着它已接近完成。你可以使用它，但仍可能遇到迁移问题。它提供的界面与 Compose Multiplatform 的 iOS、Android 和桌面版本一致。

### 如何创建 Compose Multiplatform 项目？ {id=how-do-i-create-a-new-compose-multiplatform-project}

[创建共享逻辑和界面的 Compose Multiplatform 应用](compose-multiplatform-new-project.md)教程会逐步指导你使用 Compose Multiplatform 创建面向 Android、iOS 和桌面的 Kotlin Multiplatform 项目。还可以在 YouTube 上观看 Kotlin 开发者布道师 Sebastian Aigner 制作的[视频教程](https://www.youtube.com/watch?v=5_W5YKPShZ4)。

### 使用 Compose Multiplatform 构建应用时应该选择哪款 IDE？ {id=what-ide-should-i-use-for-building-apps-with-compose-multiplatform}

建议使用安装了 [KMP IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform/)的 IntelliJ IDEA 或 Android Studio。

详情请参见[推荐的 IDE 和代码编辑器](recommended-ides.md)。

### 有可以试用的演示应用吗？在哪里能找到？ {id=can-i-play-with-a-demo-application-where-can-i-find-it}

你可以试试我们的[示例应用](multiplatform-samples.md)。

### Compose Multiplatform 自带界面组件吗？ {id=does-compose-multiplatform-come-with-widgets}

是的，Compose Multiplatform 全面支持 [Material 3](https://m3.material.io/) 组件。

### Material 组件的外观可以自定义到什么程度？ {id=to-what-extent-can-i-customize-the-appearance-of-material-widgets}

可以使用 Material 的主题功能自定义颜色、字体和内边距。如果想实现独特的设计，可以创建自定义组件和布局。

### 能在现有的 Kotlin Multiplatform 应用中共享界面吗？ {id=can-i-share-the-ui-in-my-existing-kotlin-multiplatform-app}

如果应用像大多数应用一样使用原生 API 构建界面，可以借助 Compose Multiplatform 的互操作能力，逐步用它重写部分界面。具体来说，可以使用专门的互操作视图来封装用 Compose 编写的共享界面，再用这个视图替换原生界面。

### 现有的 Android 应用使用了 Jetpack Compose，如何迁移到其他平台？ {id=i-have-an-existing-android-application-that-uses-jetpack-compose-what-should-i-do-to-migrate-it-to-other-platforms}

应用迁移分为界面迁移和逻辑迁移两部分。迁移难度取决于应用的复杂程度以及使用了多少 Android 专属库。

有关复杂应用的迁移示例，请参见 [](migrate-from-android.md) 指南。

大多数界面都可以直接迁移到 Compose Multiplatform，无须修改。Compose Multiplatform 支持所有 Jetpack Compose 组件。不过，部分 API 是 Android 专属的，或尚未移植到其他平台，因此只能在 Android 目标上使用。例如，原有的资源处理方式是 Android 专属的，因此需要迁移到 [Compose Multiplatform 资源库](compose-multiplatform-resources.md)或采用社区方案。有关仅适用于 Android 的组件，请参见当前的 [Android 专属 API 列表](compose-android-only-components.md)。

你还需要[将业务逻辑迁移到 Kotlin Multiplatform](multiplatform-integrate-in-existing-app.md)。把代码移到共享模块时，使用 Android 专属依赖项的部分将无法编译，需要重写。

* 可以将使用 Android 专属依赖项的代码改为使用多平台库。某些库可能已支持 Kotlin Multiplatform，无须改动。请查看 [klibs.io](https://klibs.io/) 目录或 [KMP-awesome](https://github.com/terrakok/kmp-awesome) 库列表。
* 也可以将通用代码与平台专属逻辑分离，并[提供通用接口](multiplatform-connect-to-apis.md)，由各平台分别实现。在 Android 上可以复用现有功能，而在 iOS 等其他平台上则需要为通用接口提供新的实现。

### 可以将 Compose 界面集成到现有的 iOS 应用中吗？ {id=can-i-integrate-compose-screens-into-an-existing-ios-app}

可以。Compose Multiplatform 支持多种集成场景。有关如何与 iOS 界面框架集成，请参见[与 SwiftUI 集成](compose-swiftui-integration.md)和[与 UIKit 集成](compose-uikit-integration.md)。

### 可以将 UIKit 或 SwiftUI 组件集成到 Compose 界面中吗？ {id=can-i-integrate-uikit-or-swiftui-components-into-a-compose-screen}

可以。请参见[与 SwiftUI 集成](compose-swiftui-integration.md)和[与 UIKit 集成](compose-uikit-integration.md)。

<!-- 待修订
### 移动操作系统更新并引入新平台功能后，会怎么样？ {id=what-happens-when-my-mobile-os-updates-and-introduces-new-platform-capabilities}

在 Kotlin 支持这些新功能后，即可在平台专属代码中使用它们。我们会尽力在下一个 Kotlin 版本中提供支持。Android 的所有新功能都会提供 Kotlin 或 Java API，而 iOS API 的包装器会自动生成。
-->

### 如果移动操作系统更新后更改了系统组件的外观或行为，会怎么样？ {id=what-happens-when-my-mobile-os-updates-and-changes-the-visual-style-of-the-system-components-or-their-behavior}

由于所有组件都绘制在画布上，操作系统更新后界面会保持不变。如果在界面中嵌入了原生 iOS 组件，更新可能会影响这些组件的外观。

## 未来计划 {id=future-plans}

### Kotlin Multiplatform 未来有哪些发展计划？ {id=what-are-the-plans-for-the-kotlin-multiplatform-evolution}

JetBrains 正在投入大量资源，力求改善多平台开发体验，解决用户在实际开发中遇到的问题。我们计划改进 Kotlin Multiplatform 核心技术、与 Apple 生态系统的集成、开发工具以及 Compose Multiplatform 界面框架。请参见 [Kotlin 路线图中的多平台部分](https://kotlinlang.org/docs/roadmap.html#kotlin-roadmap-by-subsystem)。

### Compose Multiplatform 何时进入稳定阶段？ {id=when-will-compose-multiplatform-become-stable}

Compose Multiplatform 对 Android、iOS 和桌面平台的支持已进入稳定阶段，基于 Wasm 的 Web 支持则处于 Beta 阶段。我们正在推进 Web 平台稳定版的发布，具体日期将另行公布。

有关稳定性状态的详细信息，请参见[支持的平台](supported-platforms.md)。

### Kotlin 和 Compose Multiplatform 未来会如何支持 Web 目标？ {id=what-about-future-support-for-web-targets-in-kotlin-and-compose-multiplatform}

目前，我们正将资源集中在很有潜力的 WebAssembly（Wasm）上。你可以试用新的 [Kotlin/Wasm 后端](https://kotlinlang.org/docs/wasm-overview.html)以及基于 Wasm 的 [Compose Multiplatform Web 版](https://kotl.in/wasm-compose-example)。

至于 JS 目标，Kotlin/JS 后端已进入稳定阶段。在 Compose Multiplatform 中，由于资源有限，我们已将工作重点从 JS Canvas 转向我们认为更有前景的 Wasm。

我们还提供 Compose HTML，原名为 Compose Multiplatform for web。这个附加库专用于在 Kotlin/JS 中操作 DOM，不适用于跨平台共享界面。

### 是否计划改进多平台开发工具？ {id=are-there-any-plans-to-improve-tooling-for-multiplatform-development}

是的。我们很清楚多平台开发工具目前面临的挑战，正在积极推进多方面的改进。

### 会提供与 Swift 的互操作支持吗？ {id=are-you-going-to-provide-swift-interoperability}

会的。我们正在研究多种与 Swift 直接互操作的方案，重点是将 Kotlin 代码导出到 Swift。
