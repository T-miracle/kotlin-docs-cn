[//]: # (title: Kotlin 开发中的 AI 工具)
<web-summary>了解如何借助 AI Assistant、Junie、JetBrains Air、Kotlin AI 技能、编程智能体和 IDE 集成来编写、测试、审查和重构 Kotlin 代码，提高开发效率。</web-summary>

AI 工具可以协助完成多种 Kotlin 开发任务，包括生成和解释代码、实现功能、
编写测试、审查改动、重构现有代码，以及自动执行重复性的开发任务。

Kotlin 生态系统提供了支持交互式开发、AI 智能体和大规模智能体编排的工具。
你可以根据自己的工作流程选择以下方式。

* [](#develop-in-the-ide)。直接在 IntelliJ IDEA、Android Studio 等 IDE 中使用 AI 功能。
* [与 AI 智能体协作](#use-ai-agents)。选择 Junie 或第三方智能体，借助 Kotlin AI 技能
  增强它处理 Kotlin 开发任务的能力。
* [管理和扩展 AI 辅助开发](#manage-ai-agents)。协调交互式和自动化的智能体工作流程。

```mermaid
graph LR
    DefineTask["**Define the task**
        AI agent"]
    Guide["**Guide the AI tool**
        Kotlin AI skills"]
    Connect["**Connect to the IDE**
        ACP, MCP server"]
    Implement["**Develop**
        AI agent"]
    Review["**Review and refine**
        AI agent"]
    Automate["**Automate and manage**
        JetBrains Air"]

    DefineTask --> Guide --> Connect --> Implement --> Review --> Automate

    classDef largeNode font-size:18px;
    class DefineTask,Guide,Connect,Implement,Review,Automate largeNode;
```

本页介绍不同工具之间的区别，以及它们在开发流程的各个阶段能提供哪些帮助。

## 在 IDE 中开发 {id=develop-in-the-ide}

IDE 可以直接在开发环境中提供 AI 功能。你无需离开 IDE 即可编写、修改和审查
Kotlin 代码。

### Air in IDEs

[Air in IDEs](https://www.jetbrains.com/air/ides/) 插件在 JetBrains IDE 中提供与编程智能体协作的环境。
你可以跨项目启动智能体会话、跟踪进度，并借助代码导航和检查等 IDE 功能审查改动。
还可以直接在差异视图中添加评论，请智能体据此修改代码。

Air 支持连接本机已安装的兼容智能体，也可以从 [ACP 注册表](https://agentclientprotocol.com/get-started/registry)中选择智能体。
你可以在本地运行任务，也可以通过 [Air Teams](https://air.jetbrains.cloud/) 将耗时较长的任务委托给云端智能体。

详细了解 [JetBrains IDE 中的 Air](https://www.jetbrains.com/air/ides/)。

### AI Assistant

[AI Assistant](https://plugins.jetbrains.com/plugin/22282-jetbrains-ai-assistant) 可以直接在
[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 等 JetBrains IDE 以及 [Android Studio](https://developer.android.com/studio) 中提供 AI 辅助功能。
如果你希望在交互式开发过程中自行控制每项修改，可以使用它。

AI Assistant 提供以下功能。

* 接入 [Junie](https://www.jetbrains.com/junie/)、Claude Code、OpenAI Codex 以及任何支持智能体客户端协议
  （Agent Client Protocol，ACP）的第三方智能体。
* 使用 Gemini、GPT 和 Claude 等云端模型或自己的本地模型，进行能够感知上下文的 AI 对话。
* AI 辅助代码补全和下一步编辑建议。

详细了解 [AI Assistant 与 JetBrains IDE 的集成](https://www.jetbrains.com/help/ai-assistant/about-ai-assistant.html)。

## 使用 AI 智能体 {id=use-ai-agents}

相比交互式 AI 助手，AI 智能体完成开发任务时所需的直接指导更少。例如，
它们可以探索项目、规划实现步骤、修改多个文件，或运行命令和测试。

> 如果不确定该选用哪个 AI 智能体，可以查看 [Kotlin Benchmark](https://kotlinlang.org/benchmark/)，比较不同智能体在 Kotlin
> 开发任务中的表现。
>
{style="tip"}

### Air Gateway

[Air Gateway](https://www.jetbrains.com/air/gateway/) 是一个命令行工具，可通过 JetBrains 账号使用 JetBrains AI 点数来运行 Claude Code、Codex
和 Junie CLI 等终端智能体。你可以沿用原来的终端工作流程，
同时通过 JetBrains Console 集中管理智能体和模型的访问权限。

详细了解 [Air Gateway](https://www.jetbrains.com/air/gateway/)。

### Air Context

[Air Context](https://www.jetbrains.com/air/context/) 是一项提供命令行接口的代码库索引服务。它为仓库构建语义索引，
帮助编程智能体查找相关代码、API、依赖项、测试和实现模式。

如果智能体需要探索大型代码库，或查找现有实现和项目约定，可以使用 Air Context。它支持
Claude Code、Codex CLI 和 Junie CLI 等智能体，也可以在 IDE 和其他受支持的编辑器中使用。

详细了解 [Air Context](https://www.jetbrains.com/air/context/)。

### Junie

[Junie](https://junie.jetbrains.com/) 是 JetBrains 推出的 AI 智能体。你可以[在 JetBrains IDE 和 Android Studio 中](https://plugins.jetbrains.com/plugin/26104-junie-the-ai-coding-agent-by-jetbrains)使用 Junie，
也可以[在终端中](https://junie.jetbrains.com/docs/junie-cli.html)使用，或在 CI/CD 流水线中[以无头模式运行](https://junie.jetbrains.com/docs/junie-headless.html)。
还可以将 Junie 集成到 [GitHub 工作流](https://junie.jetbrains.com/docs/junie-on-github.html)中。

Junie 适合一次代码建议或单轮对话无法解决的任务。你可以用 Junie 处理
涉及多个文件或需要规划和执行的开发任务，例如实现功能、跨文件更新代码、
添加测试或执行维护工作。

Junie 在 IDE 中运行时，还可以使用项目索引、代码导航、检查、重构、调试
以及结合框架特性分析项目等 IDE 功能。

详细了解 [Junie](https://junie.jetbrains.com/docs/get-started-with-junie.html)。

### 第三方 AI 智能体 {id=third-party-ai-agents}

许多第三方 AI 开发工具都支持 Kotlin。这些工具以 IDE 扩展、独立编辑器、命令行工具
和云端开发环境等形式提供，例如以下几种。

* GitHub Copilot
* Google Gemini
* Claude Code
* OpenAI Codex

如果某个第三方工具与你偏好的开发环境兼容，或提供符合工作流程需求的功能，就可以选择它。
很多此类工具都支持生成和解释 Kotlin 代码、创建测试及重构代码。

你可以单独使用第三方工具，也可以通过 ACP 将兼容的智能体接入 JetBrains IDE。

### MCP 服务器 {id=mcp-servers}

模型上下文协议（MCP）将 AI 模型连接到外部数据源、工具和系统。
JetBrains 维护的以下 MCP 服务器和相关工具可以提高 Kotlin 开发效率。

* [JetBrains IDE MCP 服务器](https://plugins.jetbrains.com/plugin/26071-mcp-server)向智能体开放 IDE 的功能。
  通过该服务器，AI 智能体可以使用项目索引、代码导航、重构、检查和执行构建等 IDE 功能。
  这有助于智能体更好地理解 Kotlin 项目，更高效地生成和评估代码。
* [MCP Kotlin SDK](kotlin-ai-apps-development-overview.md#model-context-protocol-mcp-kotlin-sdk) 是基于 Kotlin Multiplatform 的 MCP 实现，可以帮助你用 Kotlin 构建 AI 应用，
  并在 JVM、WebAssembly 和 iOS 平台上与大语言模型应用集成。
* 对于 Kotlin Multiplatform 项目，[klibs.io MCP 服务器](https://github.com/JetBrains/klibs-io/blob/master/integrations/mcp/README.md)
  可帮助智能体查阅多平台库目录，更快地找到现成的解决方案。
* 对于 Compose Multiplatform 项目，[Compose Hot Reload MCP 服务器](https://kotlinlang.org/docs/multiplatform/compose-hot-reload.html#mcp-server-for-ai-agents)
  允许智能体直接与支持热重载的应用交互，例如触发重载、截取屏幕或读取语义树。

### Kotlin AI 技能 {id=kotlin-ai-skills}

Kotlin AI 技能是指导 AI 智能体完成 Kotlin 开发任务的可复用指令，
有助于智能体以更一致的方式完成任务。

如果希望智能体遵循 Kotlin 惯用写法、编码约定以及项目的具体要求，可以使用 Kotlin AI 技能。
技能能够帮助 AI 智能体编写 Kotlin 代码、解释语言特性、
生成文档、创建测试、审查代码或按照迁移指南进行操作。

Kotlin AI 技能适用于不同的智能体和工作流程，包括 IDE 中的智能体、
命令行智能体和支持可复用指令的外部 AI 工具。

详细了解 [](kotlin-ai-skills.md)。

### Kotlin 项目的验收标准 {id=kotlin-specific-acceptance-criteria}

Kotlin Multiplatform 项目尤其复杂，智能体可能难以全面掌握整个项目的结构，
也容易忽略特定改动的影响。

为了帮助智能体，你可以将以下示例写入通用验收标准（[AGENTS.md](https://agents.md/)），
或用作特定任务的验收标准。

* 如果目标平台有专用测试，请在修改后运行这些测试。
* 将任务标记为完成前，请确认所有已配置的 KMP 目标平台都能成功构建。
* 检查实现中是否有平台专用 API 泄漏到通用代码中，
  避免智能体或开发者日后在通用代码中误用这些 API。

## 管理 AI 智能体 {id=manage-ai-agents}

开发团队可能需要多个 AI 智能体来自动执行重复性任务，也可能需要监控智能体的活动，或在采用工具前评估多种方案。
以下工具可用于管理跨会话的 AI 辅助开发工作。

### Air Teams

[Air Teams](https://www.jetbrains.com/air/) 允许团队在共享项目和专用云环境中协作处理智能体任务。
团队可以为各个项目配置机器资源、网络访问权限、变量和密钥，还可以连接 MCP 服务器，
让团队成员和智能体使用相同的外部工具。

当项目需要共享智能体环境和会话来开展协作和审查时，可以使用 Air Teams。

详细了解 [Air Teams](https://www.jetbrains.com/air/)，或[访问 Air Teams](https://air.jetbrains.cloud/)。

### Air Governance

[Air Governance](https://www.jetbrains.com/air/governance/) 为 AI 辅助开发和智能体驱动的开发提供组织级管控。
管理员可以控制开发者能使用哪些智能体、模型和 MCP 服务器，并设置 AI 点数使用上限。策略可以面向整个组织，
也可以针对特定团队或个人定制。通过用量分析，你可以了解团队使用了哪些工具，并决定在哪些方面投入资源。

当组织需要跨 AI 工具和提供商管理访问权限与费用时，可以使用 Air Governance。
你可以使用 JetBrains AI，也可以提供组织自己的模型提供商 API 密钥，同时集中管理用量。

详细了解 [Air Governance](https://www.jetbrains.com/air/governance/)。
