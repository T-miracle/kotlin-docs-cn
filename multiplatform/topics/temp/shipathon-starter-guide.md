[//]: # (title: Kotlin Multiplatform 入门指南)

## 从哪里开始呢？ {id="where-to-start"}

1. 了解 Kotlin Multiplatform (KMP) 与 Compose Multiplatform (CMP)：[它们是什么、各自的优势以及适用场景](kmp-overview.md)。
2. [可以在示例项目中试用 KMP](quickstart.md)，看看它的结构是怎样的，以及它在不同平台上是如何运行的。

## 学习 KMP 的基本原理 {id="learn-kmp-basics"}

基本内容包括：

* [了解 KMP 项目的组织结构与运作方式](multiplatform-discover-project.md)。这包括以下内容：
    * 共享模块中同时包含通用代码与平台专属代码。
    * 针对特定平台的声明。
* [为 KMP 项目添加依赖项](multiplatform-add-dependencies.md)。
    * 关于多平台环境以及平台专属依赖项的组织方式，具体的实例可参见我们的[示例](https://github.com/kotlin-hands-on/get-started-with-kmp/tree/main)。
    * 引导该示例达到最终状态的教程可以在[文档中找到](multiplatform-upgrade-app.md)。
* 如果你已经熟悉 KMP 了，那么请确保你了解针对普通项目而言的[推荐项目结构](multiplatform-project-recommended-structure.md)。该结构考虑到了 Android Gradle 插件 9.0 的发布对 KMP 项目要求所带来的影响，涵盖了以下内容：
    * 模块结构（独立的应用模块，其中共享代码模块被用作库）。
    * 创建新的应用模块，并从之前使用 AGP 8 时的旧结构进行转换。
* [关于项目结构的推荐视频](https://www.youtube.com/watch?v=Atvl0l7fm1Y)，该视频由 JetBrains 的一位开发专家录制。

<!-- ## \[AI Agents scenario tools TODO\] -->

## 共享代码 {id="share-code"}

在 KMP 项目中，有多种共享代码的方法，其中某些方法会受到特定平台的影响：

* 关于如何从应用模块中调用通用代码的基本示例，在入门教程中已有介绍：
    * [用于原生用户界面及共享逻辑](multiplatform-upgrade-app.md)
    * [用于共享用户界面与逻辑功能](compose-multiplatform-new-project.md)
* [如何访问平台专属的 API](multiplatform-connect-to-apis.md)：
    * 在可能的情况下，使用跨平台库。
    * 当没有合适的跨平台库可用时，可以使用 `expect`/`actual` 这种机制。
* 虽然从 Android 平台调用 Kotlin 代码相对简单直接，但实现 iOS 平台上的互操作性则需要一些额外的了解和配置：
    * 一般来说，互操作性越低越好。因此，为了获得更加流畅的使用体验，我们建议使用 Compose Multiplatform 来为所有平台构建大部分用户界面。
    * [了解如何将你的共享代码集成到 iOS 应用中](multiplatform-ios-integration-overview.md#local-integration)（本文档中提到的所有示例都包含了关于如何将共享代码集成到 iOS 应用中的具体步骤）。
      > CocoaPods 包管理器正在逐渐被 Swift 包管理器取代，因此我们不建议在新项目中使用 CocoaPods。
      >
      {style="note"}   
    * 请查看[示例和教程](multiplatform-upgrade-app.md)，其中介绍了如何让 Kotlin 协程在 iOS 上正常运行。
    * 请参阅有关如何使用现有的 [你所在的 iOS 应用中的 KMP 包](multiplatform-spm-import.md) 的指南。
    * 请阅读[关于如何从 Kotlin 调用 Swift/ObjC 以及反之操作的详细说明](https://kotlinlang.org/docs/native-objc-interop.html)。
    * 了解更为简单的[Swift 导出功能](https://kotlinlang.org/docs/native-swift-export.html)吧（该功能目前仍处于测试阶段）。
    

## 探索这个生态系统吧 {id="discover-the-ecosystem"}

一个包含多种平台库的综合性目录可以在[klibs.io](https://klibs.io/)上找到：

* 对于最常见的一些场景，已经存在成熟的解决方案，而且通常还有其他可供选择的选项：对于数据库来说，有[SQLDelight](https://sqldelight.github.io/sqldelight/)和[Room](https://developer.android.com/kotlin/multiplatform/room)；对于网络编程而言，有[Ktor](https://ktor.io/)和[OkHttp](https://square.github.io/okhttp/)；而对于图片加载功能，则有[Coil](https://coil-kt.github.io/coil/)等等。
* 已经开发出了适用于大多数常见使用场景的应用样本，这些应用样本采用了跨平台库进行开发：
    * [Kotlin / Ktor / kotlinx-serialization / Koin](https://github.com/kotlin-hands-on/kmp-networking-and-data-storage/tree/final)，以及相应的[教程](multiplatform-ktor-sqldelight.md)。
    * [这个跨平台运行的 Jetcaster 应用](https://github.com/kotlin-hands-on/jetcaster-kmp-migration)是根据[最初的 Android 示例代码](https://github.com/android/compose-samples/tree/main/Jetcaster)改编而来的。

## 创建 KMP 库 {id="create-a-kmp-library"}

如果你决定将你的共享代码打包成一个跨平台的库，那么可以参考这些文档页面：

* [基础库使用教程](create-kotlin-multiplatform-library.md)
* [KMP 库的发布配置](multiplatform-publish-lib-setup.md)
* 关于如何将制品发布到 [Maven Central](multiplatform-publish-libraries-to-maven.md) 和 [npm](multiplatform-publish-libraries-to-npm.md)的教程

## 发布制品 {id="publish-the-artifacts"}

* 请阅读[关于发布 KMP 应用的一般性说明](multiplatform-publish-apps.md)。
* 别忘了 App Store 要求提交的[隐私清单](multiplatform-privacy-manifest.md)。

## 使用 AI 开发 KMP 应用 {id="using-ai-for-kmp-development"}

### 开始之前 {id="before-you-start"}

#### 免费试用 Junie {id="use-the-free-junie-access"}

Junie 是 JetBrains 开发的一款 AI 助手。对于参与 Shipaton 项目的用户，JetBrains 提供了 Junie CLI 助手的 EAP 版本，允许他们免费使用。你也可以通过[JetBrains IDE 中的 AI 聊天功能](https://www.jetbrains.com/ai-ides/#getstarted)来使用 Junie 助手。

<a as="button" href="https://surveys.jetbrains.com/s3/Build-with-Junie-at-Shipaton-2026-Application-Form" mode="classic" icon="arrow-right" icon-position="right">获取 Junie 访问权限</a>

#### 创建并提交 AGENTS.md 文件 {id="set-up-and-commit-agents-md"}

当 AI 智能体在探索不熟悉的代码库时，它们会严重依赖 AGENTS.md 文件；因此，准确且全面的上下文信息显然能够显著提升它们生成的分析结果和代码的质量。例如，仅仅说明你的项目使用了 Kotlin Multiplatform，就能帮助避免许多跨平台相关的问题。

如需了解相关格式并查看示例，请访问[AGENTS.md](https://agents.md/)网站。

#### 配置常用的 MCP 服务器 {id="configure-useful-mcp-servers"}

用 AI 智能体开发 KMP 应用时，以下 MCP 服务器很有用：

* [klibs.io](https://github.com/JetBrains/klibs-io/blob/master/integrations/mcp/README.md) 可以帮助智能体查找多平台库。
* [Compose 热重载](compose-hot-reload.md#mcp-server-for-ai-agents) 让智能体能快速迭代界面。

### 构建功能模块 {id="build-features"}

#### 使用规划模式 {id="use-planning-mode"}

对于规模较大的任务或分布式工作，大多数代理都支持**规划模式**。这种模式可以帮助将任务分解为具体的步骤，并生成清晰的操作指南，让你在正式开始代码生成之前就能先对这些指导进行核对。

花时间回顾并完善在规划模式下完成的工作成果，通常会使得后续的实施过程取得显著更好的效果：
* 从零开始开发面向用户的功能
* 结构上的变化
* 库集成功能
* 大规模的代码重构。

#### 验证 AI 生成的更改 {id="validate-ai-generated-changes"}

除了 AI 技术本身所具有的非确定性之外，Kotlin Multiplatform 还引入了多种复杂的上下文因素，这些因素很难被全面理解。例如，很多时候某些修改在某个平台上能够正常运行，但在另一个平台上却会引发问题。

为了解决这个问题，制定具体的验收标准是一个不错的办法：

* 在做出任何更改后，只要存在针对该目标而设计的测试，就立即进行这些测试。
* 在认为任务已经完成之前，必须确认所有已配置的 KMP 目标都已经成功构建完毕。
* 检查是否存在平台专属 API 被误加入到通用代码中的情况：这种情况可能会导致智能体或人类用户在后续开发过程中使用这些 API。 

#### 使用 Kotlin AI 技能 {id="use-kotlin-ai-skills"}

Kotlin 团队开发并维护面向 Kotlin 任务的 AI 技能。请访问[技能仓库](https://github.com/Kotlin/kotlin-agent-skills)，为智能体安装所需的技能。

#### 使用 Swift Package Manager 集成 iOS 原生库 {id="use-swift-package-manager-to-integrate-native-ios-libraries"}

对于那些目前还没有对应的多平台库来支持的 iOS 功能，你可能需要集成原生 iOS 库。我们建议使用 SwiftPM 包以及[相应的 DSL 技术](multiplatform-spm-import.md)来配置这些依赖关系。

Kotlin 团队维护着一个[从 CocoaPods 迁移到 SwiftPM 的 AI 技能](https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-cocoapods-spm-migration)，这个资源对于从零开始配置 SwiftPM 集成也非常有帮助。 

#### 配置智能体编排 {id="set-up-agent-orchestration"}

JetBrains Air 支持智能体编排，可协调多个智能体并行处理项目的不同部分。

<a as="button" href="https://air.dev/" mode="classic" icon="arrow-right" icon-position="right">试用 Air</a>

### 迭代界面设计 {id="iterate-on-ui"}

#### 使用 Figma 进行 UI 设计，并利用 Compose 生成相应的代码 {id="use-figma-to-generate-ui-designs-and-compose-code"}

[Figma MCP 服务器](https://help.figma.com/hc/en-us/articles/32132100833559-Guide-to-the-Figma-MCP-server)能够帮助将设计文件转换为 Compose 代码。

如果想要从零开始创建 UI 设计，可以考虑使用[Google Stitch](https://stitch.withgoogle.com/)或[Figma Make](https://www.figma.com/make/)。

#### 使用 Gemini CLI 作为 Compose UI 任务的智能体 {id="use-gemini-cli-as-the-agent-for-compose-ui-tasks"}

我们使用 Google 提供的模型来生成 Compose 代码时，始终获得了良好的结果，包括那些属于[Flash 系列](https://ai.google.dev/gemini-api/docs/models#gemini-3-stable)的模型。该模型在生成速度、Token 用量以及用户界面质量三个方面都达到了良好的平衡。

#### 使用 Compose 热重载迭代界面 {id="use-compose-hot-reload-to-iterate-on-ui"}

[Compose 热重载功能](compose-hot-reload.md)能够实现近乎实时的用户界面更新，这些更新会即时反映你或你的智能体在 Compose 代码中所做的修改。

为了帮助智能体与用户界面进行交互，你可以在智能体的配置中添加[Compose 热重载 MCP 服务器](compose-hot-reload.md#mcp-server-for-ai-agents)。该功能使智能体能够直接触发页面重载、截取屏幕截图，甚至与用户界面进行交互。

## 学习资源目录 {id="learning-resources-catalog"}

所有上述资源，以及更多深入的指南和第三方内容，都被收录在[学习资源](kmp-learning-resources.md)页面中。