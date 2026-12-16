[//]: # (title: 什么是 Kotlin Multiplatform)
[//]: # (description: Kotlin Multiplatform 是 JetBrains 推出的开源技术，支持在 Android、iOS、桌面、Web 和服务器端之间共享代码。)

Kotlin Multiplatform（KMP）是 JetBrains 推出的开源技术。借助 KMP，你可以在 Android、iOS、桌面、Web 和服务器端之间共享代码，同时保留原生开发的优势。

借助 Compose Multiplatform，还能在多个平台之间共享界面代码，尽可能复用已有代码。

## 企业为什么选择 KMP {id=why-companies-choose-kmp}

### 降低成本，加快交付 {id=cost-efficiency-and-faster-delivery}

Kotlin Multiplatform 既能简化开发流程，也有助于改善团队协作。

* 在各平台间共享逻辑和界面代码，可以减少重复代码，降低维护成本，还能让多个平台同时发布新功能。
* 共享代码让团队成员都能查阅统一的业务逻辑，便于交流经验，也减少了各平台团队之间的重复工作。

除了缩短产品上市时间，采用 KMP 还带来了其他好处。在 2024 年第二季度的 KMP 调查中，**55%** 的用户表示团队协作有所改善，**65%** 的团队表示性能和质量有所提升。

从初创公司到跨国企业，各种规模的组织都在生产环境中使用 KMP。Google、Duolingo、福布斯、飞利浦、麦当劳、Bolt、H&M、百度、快手和哔哩哔哩等企业选择 KMP，看重的是它的灵活性、原生性能和原生用户体验，以及成本效益和逐步引入的便利性。[了解更多采用 KMP 的企业](https://kotlinlang.org/case-studies/?type=multiplatform)。

### 灵活选择共享哪些代码 {id=flexibility-of-code-sharing}

你可以先共享网络或存储等独立模块，再逐步扩大共享范围。也可以共享全部业务逻辑，保留原生界面，或使用 Compose Multiplatform 逐步迁移界面。

![逐步采用 KMP 的示例，依次为仅共享部分逻辑、共享全部逻辑但不共享界面、同时共享逻辑和界面](kmp-graphic.png){width="700"}

### iOS 上的原生体验 {id=native-feel-on-ios}

你可以完全使用 SwiftUI 或 UIKit 构建界面，也可以用 Compose Multiplatform 在 Android 和 iOS 上提供一致的体验，或根据需要混用原生和共享界面代码。

无论采用哪种方式，都可以让应用在各个平台上呈现原生体验。

<video src="https://www.youtube.com/watch?v=LB5a2FRrT94" width="700"/>

### 原生性能 {id=native-performance}

在 iOS 等不宜或无法使用虚拟机的平台上，Kotlin Multiplatform 借助 [Kotlin/Native](https://kotlinlang.org/docs/native-overview.html) 生成原生二进制文件，并直接访问平台 API。

这样，即使编写的是与平台无关的代码，也能获得接近原生的性能。

![性能对比图显示，Compose Multiplatform 和 SwiftUI 在 iPhone 13 和 iPhone 16 上的表现相近](cmp-ios-performance.png){width="700"}

### 集成开发工具 {id=seamless-tooling}

IntelliJ IDEA 和 Android Studio 通过 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)为 KMP 提供智能开发支持，包括共享界面预览、[Compose 热重载](compose-hot-reload.md)等让开发更便捷的功能。

<video src="https://youtu.be/ACmerPEQAWA" width="700"/>

### AI 辅助开发 {id=ai-powered-development}

将 KMP 开发任务交给 JetBrains 的 AI 编程智能体 [Junie](https://jetbrains.com/junie)，帮助团队加快开发进度。

## 探索 Kotlin Multiplatform 的应用场景 {id=discover-kotlin-multiplatform-use-cases}

看看其他企业和开发者如何从共享 Kotlin 代码中获益。

* 在[案例研究页面](https://kotlinlang.org/case-studies/?type=multiplatform)了解企业如何在现有代码库中成功引入 KMP。
* 在[精选示例列表](multiplatform-samples.md)以及 GitHub 的 [kotlin-multiplatform-sample](https://github.com/topics/kotlin-multiplatform-sample) 主题下浏览各类示例应用。

## 学习基础知识 {id=learn-the-basics}

想快速体验 KMP，可以跟随[快速入门指南](quickstart.md)设置开发环境，并在不同平台上运行示例应用。

选择应用场景
: * 要创建在平台间共享界面和业务逻辑代码的应用，请学习[共享逻辑和界面教程](compose-multiplatform-new-project.md)。
  * 要了解如何将 Android 应用改造成多平台应用，请参阅[迁移教程](multiplatform-integrate-in-existing-app.md)。
  * 要了解如何在保留各平台界面实现的同时共享部分代码，请学习[共享逻辑教程](multiplatform-upgrade-app.md)。

深入了解技术细节
: * 从[基本项目结构](multiplatform-discover-project.md)开始。
  * 了解可用的[代码共享机制](multiplatform-share-on-platforms.md)。
  * 了解 KMP 项目中[依赖项的工作原理](multiplatform-add-dependencies.md)。
  * 比较不同的 [iOS 集成方式](multiplatform-ios-integration-overview.md)。
  * 了解 KMP 如何针对不同目标[编译代码](multiplatform-configure-compilations.md)和[构建二进制文件](multiplatform-build-native-binaries.md)。
  * 阅读有关[发布多平台应用](multiplatform-publish-apps.md)或[多平台库](multiplatform-publish-lib-setup.md)的说明。

## 探索 Kotlin Multiplatform 库生态系统 {id=explore-the-kotlin-mutliplatform-library-ecosystem}

数以千计的多平台库可用于网络、存储、依赖注入、测试、界面、序列化等场景。

可以在 JetBrains 维护的搜索平台 [klibs.io](https://klibs.io) 上浏览这些库。

## 大规模采用 Kotlin Multiplatform {id=adopt-kotlin-multiplatform-at-scale}

在团队中引入跨平台框架可能会遇到挑战。以下几篇跨平台开发概览文章介绍了这样做的优势以及潜在问题的解决方案。

* [](cross-platform-mobile-development.topic)概述了开发跨平台应用的不同方法和实现方式。
* [](multiplatform-introduce-your-team.md)介绍了在团队中引入跨平台开发的策略。
* [](multiplatform-reasons-to-try.md)列出了选择 Kotlin Multiplatform 作为跨平台解决方案的理由。
