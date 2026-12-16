[//]: # (title: Kotlin AI 技能)
<web-summary>了解什么是 Kotlin AI 技能、它们如何帮助 AI 智能体，以及在哪里查找可用的技能。</web-summary>

Kotlin AI 技能是一组可复用的指令，可以帮助 AI 智能体
更可靠地完成 Kotlin 特有的任务。

技能会在 AI 智能体开始执行任务之前提供必要的上下文。
例如，技能可以指明相关 API、列出前提条件，
或逐步说明工作流程。

Kotlin AI 技能可以提高智能体输出结果的准确性，减少你解释任务所需的时间。
对于团队，技能还能为常见任务提供统一的操作方式，使每个人都能获得一致的结果。

<a href="https://github.com/Kotlin/kotlin-agent-skills" as="button" mode="rock" icon="arrow-right" icon-position="right">浏览 Kotlin AI 技能</a>

Kotlin AI 技能遵循 [Agent Skills 标准](https://agentskills.io/home)，可以配合兼容该标准的 AI 智能体使用，
例如 [Junie](https://www.jetbrains.com/junie/)、Claude Code、OpenAI Codex、Google Gemini
和 GitHub Copilot。

## 设置 AI 技能 {id=set-up-ai-skills}

了解如何在以下环境中设置和使用 AI 技能。

* [终端中的智能体](https://github.com/Kotlin/kotlin-agent-skills#installation)
* IDE
  * [IntelliJ IDEA](https://www.jetbrains.com/help/ai-assistant/agent-skills.html)
  * [Android Studio](https://developer.android.com/tools/agents/android-skills)

## 支持的工作流程 {id=supported-workflows}

Kotlin AI 技能适用于多种 Kotlin 开发场景。
下面列出了 AI 技能可以帮助你完成的任务。

<deflist>
    <def title="将 Java 源文件转换为 Kotlin" id="kotlin-ai-skills">
        <p>将 Java 源文件转换为符合 Kotlin 惯用写法和编码约定的代码，同时保持原有行为。<br/>
        详情请参阅<a href="mixing-java-kotlin-intellij.md">教程</a>。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-java-to-kotlin" id="kotlin-tooling-java-to-kotlin">AI 技能</a></p>
    </def>
    <def title="将多平台项目迁移到 AGP 9">
        <p>将 Kotlin Multiplatform 项目迁移到 AGP 9，让 AI 智能体完成必要的项目和 Gradle 配置更改。<br/>
        详情请参阅<a href="https://kotlinlang.org/docs/multiplatform/multiplatform-project-agp-9-migration.html">迁移指南</a>。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-agp9-migration" id="kotlin-tooling-agp9-migration">AI 技能</a></p>
    </def>
    <def title="设计 JPA 实体映射">
        <p>为 Spring Data JPA 和 Hibernate 设计可靠的 Kotlin 实体，涵盖实体标识、关系、约束、数据抓取及常见的 ORM 陷阱。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-backend-jpa-entity-mapping" id="kotlin-backend-jpa-entity-mapping">AI 技能</a></p>
    </def>
    <def title="从 CocoaPods 迁移到 SwiftPM">
        <p>将 Kotlin Multiplatform 项目中的 CocoaPods 依赖项迁移到 Swift Package Manager。<br/>
        详情请参阅<a href="https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-spm-migration-ai.html">迁移指南</a>。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-cocoapods-spm-migration" id="kotlin-tooling-cocoapods-spm-migration">AI 技能</a></p>
    </def>
    <def title="迁移到不可变集合库 0.5.x">
        <p>将项目中的 <code>kotlinx.collections.immutable</code> 库升级到 <code>0.5.x</code> 版，并替换已弃用的持久化集合操作。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-immutable-collections-0-5-x-migration" id="kotlin-tooling-immutable-collections-0-5-x-migration">AI 技能</a></p>
    </def>
    <def title="提高 Kotlin/Native 构建性能">
        <p>诊断 Kotlin/Native 和 iOS 构建缓慢的原因，获取针对编译、链接、缓存、目标平台和 CI 配置的改进建议。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-native-build-performance" id="kotlin-tooling-native-build-performance">AI 技能</a></p>
    </def>
    <def title="从 Objective-C 互操作迁移到 Swift 导出">
        <p>将 Kotlin Multiplatform 项目从通过 Objective-C 框架进行互操作的方式迁移到 Swift 导出。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-native-swift-export-migration" id="kotlin-native-swift-export-migration">AI 技能</a></p>
    </def>
    <def title="将 Gradle 项目迁移到 Kotlin Toolchain">
        <p>将基于 Gradle 的整个 Kotlin 项目迁移到 <a href="https://kotlin-toolchain.org/latest/">Kotlin Toolchain</a>，包括配置、插件和 CI 工作流。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-gradle-to-kotlin-toolchain-project" id="kotlin-tooling-gradle-to-kotlin-toolchain-project">AI 技能</a></p>
    </def>
    <def title="将 Gradle 插件转换为 Kotlin Toolchain 插件">
        <p>将现有 Gradle 插件重新实现为本地 Kotlin Toolchain 插件。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-gradle-to-kotlin-toolchain-plugin" id="kotlin-tooling-gradle-to-kotlin-toolchain-plugin">AI 技能</a></p>
    </def>
    <def title="使用 Kotlin Toolchain 构建项目">
        <p>使用 Kotlin Toolchain 创建、配置、构建、测试和打包 Kotlin 与 Java 项目。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-kotlin-toolchain" id="kotlin-tooling-kotlin-toolchain">AI 技能</a></p>
    </def>
    <def title="创建 Kotlin Toolchain 插件">
        <p>创建本地插件，用于自定义构建任务、代码生成、验证或打包。</p>
        <p><a href="https://github.com/Kotlin/kotlin-agent-skills/tree/main/skills/kotlin-tooling-kotlin-toolchain-plugin-authoring" id="kotlin-tooling-kotlin-toolchain-plugin-authoring">AI 技能</a></p>
    </def>
</deflist>

## 参与贡献并提供反馈 {id=contribute-and-share-feedback}

Kotlin AI 技能是开源的。你可以测试现有技能，并通过[报告问题](https://github.com/Kotlin/kotlin-agent-skills/issues/new)提供反馈。

也可以贡献新技能或改进现有技能。详情请参阅[贡献指南](https://github.com/Kotlin/kotlin-agent-skills/blob/main/CONTRIBUTING.md)。

## 获取支持 {id=get-support}

如果有疑问或遇到问题，可以前往 ![Slack](slack.svg){width=25}{type="joined"} Slack 寻求帮助。[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)后，
在 `#ai` 频道分享你的使用体验。
