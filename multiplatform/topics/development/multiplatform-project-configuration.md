[//]: # (title: 为 Kotlin Multiplatform 项目选择配置)

<web-summary>了解如何为 Kotlin Multiplatform 项目选择模块、仓库、依赖项和 iOS 集成配置。</web-summary>

无论是在现有项目中引入 Kotlin Multiplatform，还是新建项目，都有多种组织代码的方式。通常，你会创建一个或多个 Kotlin Multiplatform 共享模块，供 Android 和 iOS 应用使用。

要选择最适合你的方案，请考虑以下问题：

* [iOS 应用如何使用 Kotlin Multiplatform 模块生成的 iOS 框架？](#connect-a-kotlin-multiplatform-module-to-an-ios-app)
  是直接集成，还是通过 CocoaPods 或 Swift 包管理器（SwiftPM）集成？
* [项目中有一个还是多个 Kotlin Multiplatform 共享模块？](#module-configurations)
  如果有多个共享模块，应该用哪个模块来聚合它们？
* [所有代码是存放在单一仓库中，还是分散在多个仓库中？](#repository-configurations)
* [将 Kotlin Multiplatform 模块生成的框架用作本地依赖项还是远程依赖项？](#code-sharing-workflow)
* [如果多个团队共同开发供 iOS 应用使用的共享代码，聚合模块应该放在哪里？](#umbrella-module-placement)

回答这些问题有助于你为项目选择最合适的配置。

## 将 Kotlin Multiplatform 模块接入 iOS 应用 {id=connect-a-kotlin-multiplatform-module-to-an-ios-app}

要在 iOS 应用中使用 Kotlin Multiplatform 共享模块，首先需要用该模块生成 [iOS 框架](https://developer.apple.com/library/archive/documentation/MacOSX/Conceptual/BPFrameworks/Concepts/WhatAreFrameworks.html)，然后将框架作为依赖项添加到 iOS 项目中。

通常有两种方式，实现各不相同：

* 本地依赖项。Kotlin 构建过程直接与 iOS 构建过程交互。
* 远程依赖项。先通过 Kotlin 构建生成 iOS 框架，再使用包管理器将其接入 iOS 项目。

有关所有可用的 iOS 集成方式，请参阅 [](multiplatform-ios-integration-overview.md)。

## 模块配置 {id=module-configurations}

你可以将所有共享代码放在一个 Kotlin Multiplatform 模块中，也可以按功能拆分为多个模块。

单模块是最简单的设计，非常适合作为起点。随着共享代码的增长，将其拆分为多个功能模块可以让项目结构更清晰，也更容易扩展。

即使有多个模块，iOS 应用仍然只使用一个框架。你可以创建一个依赖所有功能模块的_聚合模块（umbrella module）_，再由它生成一个_聚合框架（umbrella framework）_。在同一个 iOS 应用中引入多个 Kotlin 框架会导致重复打包 Kotlin 运行时以及各框架共用的依赖项，效率较低。

有关各方案的优缺点和聚合框架的详情，请参阅 [](multiplatform-project-module-configurations.md)。

## 仓库配置 {id=repository-configurations}

你可以将应用和共享代码存放在同一个仓库中，也可以分散到多个仓库：

* **单一仓库（monorepo）**。Android 应用、iOS 应用和共享模块都在同一个仓库中。
* **两个仓库**。Android 应用和共享模块放在一个仓库中，iOS 应用放在另一个仓库中。
* **三个仓库**。Android 应用、iOS 应用和共享模块各自使用独立的仓库。
* **多个仓库**。将共享代码拆分到多个库仓库中，
  各库独立管理版本，供应用使用。

有关各配置的详情，请参阅 [](multiplatform-project-repository-configurations.md)。

## 代码共享工作流 {id=code-sharing-workflow}

应用可以将 Kotlin Multiplatform 共享模块的代码用作_本地_依赖项，在构建应用时从源码构建该模块。也可以将其用作_远程_依赖项，像其他第三方包一样发布和使用。

本地分发便于整个团队参与共享代码的开发。远程分发可以保留应用团队原有的工作流，但共享代码的更改需要更长时间才能应用到各个应用。许多团队会结合使用两种方式，默认使用远程依赖项，开发期间则切换到本地依赖项。

有关各工作流的优缺点以及如何结合使用，请参阅 [](multiplatform-project-code-sharing-workflow.md)。

## 聚合模块的存放位置 {id=umbrella-module-placement}

当共享代码被拆分为多个独立管理版本的库，并由多个团队维护时，聚合模块的存放位置决定了每次更新需要投入多少精力协调。

例如，如果从独立仓库发布预构建的聚合框架，所有库的更新都必须通过同一个构件分发。对于多个团队协作的项目，更好的方案可能是在每个 iOS 应用的仓库中分别放置聚合模块。这样，各个应用可以独立接收库更新，并自行选择所需的库及其版本。

有关各方案的对比及推荐配置，请参阅 [](multiplatform-ios-umbrella-module-placement.md)。
