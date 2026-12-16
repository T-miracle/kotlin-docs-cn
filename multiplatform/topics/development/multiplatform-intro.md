[//]: # (title: Kotlin Multiplatform 简介)

支持多平台编程是 Kotlin 的主要优势之一。你可以减少为[不同平台](multiplatform-dsl-reference.md#targets)重复编写和维护相同代码的时间，同时保留原生编程的灵活性和其他优势。

![Kotlin Multiplatform](kotlin-multiplatform.svg){width=700}

## 了解核心概念 {id=learn-key-concepts}

使用 Kotlin Multiplatform，可以在移动端、Web 和桌面端等不同平台之间共享代码。_目标（target）_列表指定了代码将编译到哪些平台。

每个目标都有相应的*源码集*，即一组拥有自己的依赖项和编译器选项的源文件。平台专属源码集（如 JVM 的 `jvmMain`）可以使用平台专属的库和 API。

要在部分目标之间共享代码，可以使用中间源码集。例如，`appleMain` 源码集包含所有 Apple 平台共享的代码。所有平台共享且会编译到全部已声明目标的代码则有专门的源码集 `commonMain`。其中的代码不能使用平台专属 API，但可以使用多平台库。

为某个目标编译时，Kotlin 会将通用源码集、相关的中间源码集和该目标专属的源码集合并起来。

详情请参阅：

* [Kotlin Multiplatform 项目结构基础](multiplatform-discover-project.md)
* [多平台项目结构的进阶概念](multiplatform-advanced-project-structure.md)

## 使用代码共享机制 {id=use-code-sharing-mechanisms}

有时，在部分相似目标之间共享代码更方便。Kotlin Multiplatform 提供了*默认层次结构模板*，简化了创建共享源码集的过程。该模板预定义了一组中间源码集，系统会根据项目中指定的目标创建相应的源码集。

要在共享代码中访问平台专属 API，可以使用 Kotlin 的另一种机制，即*预期声明与实际声明*。在通用代码中，用 `expect` 声明预期由平台提供的 API，再用 `actual` 为每个目标平台分别提供实现。这种机制适用于函数、类、接口等多种 Kotlin 结构。例如，你可以在通用代码中声明一个函数，然后在相应的源码集中使用平台专属库来实现它。

详情请参阅：

* [在不同平台间共享代码](multiplatform-share-on-platforms.md)
* [预期声明与实际声明](multiplatform-expect-actual.md)
* [分层项目结构](multiplatform-hierarchy.md)

## 添加依赖项 {id=add-dependencies}

Kotlin Multiplatform 项目可以依赖外部库和其他多平台项目。对于通用代码，可以在通用源码集中添加对多平台库的依赖。Kotlin 会自动解析相应的平台专属部分，并将其添加到其他源码集。如果只需要某个平台专属的 API，请将依赖项添加到对应的源码集。

在 Kotlin Multiplatform 项目中添加 Android 专属依赖项的方式与纯 Android 项目类似。对于 iOS 专属依赖项，无需额外配置即可集成 Apple SDK 框架。要使用外部库和框架，Kotlin 提供了与 Objective-C 和 Swift 互操作的能力。

详情请参阅：

* [添加对多平台库的依赖](multiplatform-add-dependencies.md)
* [添加对 Android 库的依赖](multiplatform-android-dependencies.md)
* [添加对 iOS 库的依赖](multiplatform-ios-dependencies.md)

## 配置与 iOS 的集成 {id=set-up-integration-with-ios}

如果多平台项目面向 iOS，可以将 Kotlin Multiplatform 共享模块集成到 iOS 应用中。

为此，请先生成 iOS 框架，然后将其作为本地或远程依赖项添加到 iOS 项目中：

* **本地集成**：使用专用脚本直接连接多平台项目和 Xcode 项目。如果涉及本地 Pod 依赖项，
  可以使用 CocoaPods 依赖管理器。
* **远程集成**：使用 XCFramework 配置 SwiftPM 依赖项，或通过 CocoaPods 分发共享模块。

详情请参阅 [iOS 集成方式](multiplatform-ios-integration-overview.md)。

## 配置编译单元 {id=configure-compilations}

每个目标可以有多个用途不同的编译单元，通常分别用于生产代码和测试代码。你也可以自定义编译单元。

使用 Kotlin Multiplatform，你可以统一配置项目中的所有编译单元，也可以配置某个目标中的特定编译单元，甚至单独创建编译单元。配置时，你可以修改编译器选项、管理依赖项，或配置与原生语言的互操作。

详情请参阅[配置编译单元](multiplatform-configure-compilations.md)。

## 构建最终二进制文件 {id=build-final-binaries}

默认情况下，Kotlin/Native 目标会编译为 `.klib` 构件。Kotlin/Native 本身可以将其用作依赖项，但该构件无法直接执行或用作原生库。为此，Kotlin Multiplatform 还提供了构建最终原生二进制文件的机制。

你可以创建可执行文件、共享库、静态库或 Objective-C 框架，并分别为不同的构建类型进行配置。Kotlin 还支持构建通用框架（fat framework）和 XCFramework，用于集成到 iOS 项目中。

详情请参阅[构建原生二进制文件](multiplatform-build-native-binaries.md)。

## 创建多平台库 {id=create-multiplatform-libraries}

你可以创建一个多平台库，其中既包含通用代码，也包含面向 JVM、Web 和原生平台的专属实现。

发布 Kotlin Multiplatform 库需要在 Gradle 构建脚本中进行特定配置。你可以使用 Maven 仓库和 `maven-publish` 插件发布库。发布后，其他跨平台项目就可以将该库用作依赖项。

详情请参阅[发布多平台库](multiplatform-publish-lib-setup.md)。

## 参考资料 {id=reference}

* [Kotlin Multiplatform Gradle 插件 DSL 参考](multiplatform-dsl-reference.md)
* [Kotlin Multiplatform 兼容性指南](multiplatform-compatibility-guide.md)
