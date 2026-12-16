[//]: # (title: iOS 集成方式)

<web-summary>比较将 Kotlin Multiplatform 框架集成到 iOS 应用中的本地和远程方式，选择适合团队的工作流。</web-summary>

你可以将 Kotlin Multiplatform 共享模块集成到 iOS 应用中。为此，请先用共享模块生成 [iOS 框架](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPFrameworks/Concepts/WhatAreFrameworks.html)，再将其作为依赖项添加到 iOS 项目中：

![iOS 集成示意图](ios-integration-scheme.svg)

该框架可以用作本地或远程依赖项。如果你希望完全掌控整个代码库，并让通用代码的更改立即反映在最终应用中，请选择本地集成。

如果希望明确分离最终应用的代码库与通用代码库，请配置远程集成。这样，共享代码就会像普通的第三方依赖项一样集成到最终应用中。

有关各工作流对整个团队的利弊，请参阅 [](multiplatform-project-code-sharing-workflow.md)。

## 本地集成与远程集成对 iOS 开发者的影响 {id=what-local-and-remote-integration-mean-for-ios-developers}

从 iOS 开发者的角度来看，本地集成与远程集成各有以下特点。

### 使用本地集成 {id=with-local-integration}

采用本地分发时，构建 iOS 应用会触发 iOS 框架的生成。这意味着 iOS 开发者可以立即看到对 Kotlin Multiplatform 代码所做的更改：

![本地源码分发](local-source-distribution.svg){width=700}

iOS 开发者需要安装 IntelliJ IDEA 或 Android Studio，并掌握 Kotlin 和 Gradle 的基础知识。

### 使用远程集成 {id=with-remote-integration}

远程集成不会显著改变 iOS 开发者的工作流和构建过程。

<table>
  <tr>
     <th>优点</th>
     <th>缺点</th>
  </tr>
  <tr>
  <td>不参与共享代码开发的 iOS 团队成员无需编写 Kotlin 代码，也无需学习如何使用 IntelliJ IDEA、Android Studio 或 Gradle 等工具。
      这大大降低了团队的上手门槛。</td>
<td>
  <list>
   <li>在 iOS 上调试共享 Kotlin 代码较为困难。</li>
   <li>iOS 团队成员参与共享代码开发的可能性大幅降低。</li>
   <li>如果将多个模块作为一个预构建的聚合框架发布，任何模块的每次更改都需要重新发布
       聚合框架。如果集中发布多项更改，iOS 开发者就必须一次性接收多个模块的改动。</li>
  </list>
</td>
</tr>
</table>

刚开始时，可以使用 TouchLab 提供的第三方工具 [KMMBridge](https://touchlab.co/trykmmbridge) 来简化远程分发工作流。

你也可以自行配置类似的工作流：

![远程构件分发](remote-artifact-distribution.svg){width=700}

## 本地集成 {id=local-integration}

本地集成主要有两种方式。你可以通过专用脚本直接集成，让 Kotlin 构建成为 iOS 构建的一部分。如果 Kotlin Multiplatform 项目包含 Pod 依赖项，则应采用 CocoaPods 集成方式。

### 直接集成 {id=direct-integration}

通过向 Xcode 项目添加专用脚本，可以直接接入 Kotlin Multiplatform 项目生成的 iOS 框架。该脚本会集成到项目构建设置中的构建阶段。

如果 Kotlin Multiplatform 项目**没有**导入 CocoaPods 依赖项，可以采用这种集成方式。

如果使用 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)，默认采用直接集成。

详情请参阅[直接集成](multiplatform-direct-integration.md)。

### 使用本地包进行 SwiftPM 集成 {id=swiftpm-integration-with-a-local-package}

KMP 生成的 iOS 框架可以通过 [Swift 包管理器](https://docs.swift.org/swiftpm/documentation/packagemanagerdocs/)依赖本地 Swift 包。

这种集成方式适用于以下情况：

* 你采用单一仓库，其中的 iOS 项目使用 Swift 包。
* 你的 Kotlin Multiplatform 项目中没有无法替代的 CocoaPods 依赖项。

要了解如何为项目添加本地 Swift 包依赖项，请参阅[将 Swift 包添加为依赖项](multiplatform-spm-import.md#importing-local-swift-packages)。

### 使用本地 podspec 进行 CocoaPods 集成 {id=cocoapods-integration-with-a-local-podspec}

你可以通过 [CocoaPods](https://cocoapods.org/) 接入 Kotlin Multiplatform 项目生成的 iOS 框架。CocoaPods 是 Swift 和 Objective-C 项目中常用的依赖管理器。

这种集成方式适用于以下情况：

* 你采用单一仓库，其中的 iOS 项目使用 CocoaPods。
* 你在 Kotlin Multiplatform 项目中导入了 CocoaPods 依赖项。

要了解如何配置使用本地 CocoaPods 依赖项的工作流，请参阅 [CocoaPods 概览与配置](multiplatform-cocoapods-overview.md)。

## 远程集成 {id=remote-integration}

采用远程集成时，项目可以使用 Swift 包管理器（SwiftPM）或 CocoaPods 依赖管理器来接入 Kotlin Multiplatform 项目生成的 iOS 框架。

### 结合使用 SwiftPM 和 XCFramework {id=swiftpm-with-xcframeworks}

你既可以从 Kotlin Multiplatform 项目导出 XCFramework，也可以将远程 Swift 包作为依赖项导入 KMP 项目：
* 有关如何将 XCFramework 制作成 Swift 包并分发，请参阅[配置 Swift 包导出](multiplatform-spm-export.md)。
* 有关如何将 Swift 包添加为依赖项，请参阅 [SwiftPM 导入文档](multiplatform-spm-import.md)。

### 使用 XCFramework 进行 CocoaPods 集成 {id=cocoapods-integration-with-xcframeworks}

你可以使用 Kotlin CocoaPods Gradle 插件构建 XCFramework，然后通过 CocoaPods 独立于移动应用分发项目的共享部分。

详情请参阅[构建最终原生二进制文件](multiplatform-build-native-binaries.md#build-xcframeworks)。

## 本地开发时直接依赖，发布时远程依赖 {id=direct-dependency-for-local-development-remote-for-publishing}

引入 Kotlin Multiplatform 时，许多团队选择远程集成工作流，以保持 iOS 开发者原有的开发流程。但这会让 Kotlin Multiplatform 代码的开发更加繁琐。一种解决方案是为本地开发另设一套工作流，让 iOS 应用直接依赖 Kotlin Multiplatform 模块生成的框架。

使用本地工作流时，重新构建通用 Kotlin 代码后，就能立即在 iOS 上看到改动。功能开发完成后，开发者可以切回远程工作流来发布改动。先发布共享模块，再发布已更新依赖项的应用。

远程集成时使用 Swift 包管理器，本地集成时直接接入框架。

<!-- 本教程 [TODO] 介绍如何在 Xcode 中选择相应的方案来切换工作流：
[TODO screenshot] -->

## 多个共享模块的集成方式：聚合框架 {id=umbrella-frameworks-when-there-are-several-shared-modules}

如果有多个共享库（例如分别由不同团队开发），可以采用聚合框架来简化集成。

采用这种方式时，Kotlin Multiplatform 库作为普通的 Kotlin 构件远程发布。iOS 聚合框架在 iOS 应用的仓库中构建，它依赖所有这些 Kotlin 构件，并将它们合并为一个框架供 iOS 应用使用。在这种配置中，iOS 开发者无需编辑 Kotlin 代码，但 iOS 构建过程会运行 Gradle 任务来生成聚合框架。

有关此配置的详情，请参阅 [](multiplatform-ios-umbrella-module-placement.md)。
