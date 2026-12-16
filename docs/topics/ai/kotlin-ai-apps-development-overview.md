[//]: # (title: 使用 Kotlin 开发 AI 应用)
<web-summary>了解如何使用 Kotlin 构建 AI 应用，涵盖 Koog、MCP Kotlin SDK、主流大语言模型提供商、RAG 流水线、AI 智能体、Spring AI 和 LangChain4j。</web-summary>

<web-summary>了解 Koog 如何帮助你使用 Kotlin 构建 AI 应用。</web-summary>

Kotlin 为构建 AI 应用提供了现代、实用的开发基础。\
它适用于多种平台，可以与成熟的 AI 框架集成，并支持常见的 AI 开发模式。

## Koog

[Koog](https://koog.ai) 是 JetBrains 推出的开源框架，可用于构建从简单到复杂的各类 AI 智能体。
它支持多平台开发，集成了 Spring Boot 和 Ktor，提供符合 Kotlin 惯用写法的 DSL，
并内置多项可直接用于生产环境的功能。

### 用几行代码创建简单的智能体 {id=create-a-simple-agent-in-a-few-lines}

```kotlin
fun main() {
    runBlocking {
        val agent = AIAgent(
            // Use Anthropic, Google, OpenRouter, or any other provider
            executor = simpleOpenAIExecutor(System.getenv("OPENAI_API_KEY")),
            systemPrompt = "You are a helpful assistant. Answer user questions concisely.",
            llmModel = OpenAIModels.Chat.GPT4o
        )

        val result = agent.run("Hello! How can you help me?")
        println(result)
    }
}
```

<a href="https://docs.koog.ai/quickstart/" as="button" mode="rock" icon="arrow-right" icon-position="right">Koog 入门</a>

### 主要功能 {id=key-features}

* **多平台开发**。可以为 JVM、JavaScript、
    WebAssembly、Android 和 iOS 开发智能体应用。
* **可靠性与容错能力**。Koog 内置重试机制，可用于处理超时或工具错误等故障。
    智能体持久化功能可以恢复包括聊天消息在内的完整智能体状态机。
* **内置长上下文历史记录压缩功能**。Koog 内置多种策略来压缩和
    管理长时间持续的对话，无需额外配置。
* **企业级集成**。Koog 可与 [Spring Boot](https://spring.io/projects/spring-boot) 和 [Ktor](https://ktor.io) 等常用 JVM 框架集成。
* **通过 OpenTelemetry 导出器实现可观测性**。Koog 提供开箱即用的集成方案，可对接
    W&B Weave 和 Langfuse 等常用可观测性平台，用于监控和调试 AI 应用。
* **切换大语言模型并自动适配对话历史**。Koog 允许随时切换到使用另一套工具的大语言模型（LLM），
    同时保留现有的对话历史。
    它还支持在 OpenAI、Anthropic、Google 等多家大语言模型提供商之间切换请求路由。
    借助 Koog 与 Ollama 的集成，可以使用本地模型在本机运行智能体。
* **集成 JVM 和 Kotlin 应用**。Koog 专为 JVM 和 Kotlin 开发者提供类型安全、符合语言习惯的 DSL。
* **集成模型上下文协议（MCP）**。Koog 支持在智能体中使用 MCP 工具。
* **知识检索和记忆**。借助向量嵌入、支持排序的文档存储和智能体共享记忆，
    Koog 可以跨对话保留知识。
* **流式处理**。Koog 支持流式传输和并行工具调用，可实时处理响应。

### 从哪里开始 {id=where-to-start}

* 阅读[概览](https://docs.koog.ai/)，了解 Koog 的功能。
* 按照[快速入门指南](https://docs.koog.ai/quickstart/)构建第一个 Koog 智能体。
* 阅读 [Koog 发行说明](https://github.com/JetBrains/koog/releases)，查看最新变化。
* 通过[示例](https://docs.koog.ai/examples/)学习。

## 模型上下文协议（MCP）Kotlin SDK {id=model-context-protocol-mcp-kotlin-sdk}

[MCP Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) 是模型上下文协议的 Kotlin Multiplatform 实现。
使用该 SDK，可以在 Kotlin 中构建 AI 应用，并在 JVM、WebAssembly 和 iOS 平台上与大语言模型应用集成。

使用 MCP Kotlin SDK 可以完成以下任务。

* 将上下文处理与大语言模型交互分离，以结构化、标准化的方式向模型提供上下文。
* 构建 MCP 客户端，使用现有服务器提供的资源。
* 创建 MCP 服务器，向大语言模型提供提示词、工具和资源。
* 使用 stdio、SSE 和 WebSocket 等标准通信传输方式。
* 处理所有 MCP 协议消息和生命周期事件。

## 探索其他 AI 应用场景 {id=explore-other-ai-powered-application-scenarios}

借助 Java 互操作能力和 Kotlin Multiplatform，可以将 Kotlin 与成熟的 AI SDK 和框架结合使用，
开发后端以及桌面端和移动端界面，并采用检索增强生成（RAG）和智能体工作流等模式。

> 你可以浏览和运行 [Kotlin-AI-Examples](https://github.com/Kotlin/Kotlin-AI-Examples) 仓库中的示例。
> 每个项目都可以独立运行，也可以作为使用 Kotlin 构建 AI 应用的参考或模板。

### 连接主流模型提供商 {id=connect-to-major-model-providers}

可以在 Kotlin 中使用以下 SDK 连接 OpenAI、Anthropic、Google 等主流模型提供商。

* [OpenAI](https://github.com/openai/openai-java) 提供适用于 OpenAI API 的官方 Java SDK，涵盖响应、聊天、图像和音频功能。
* [Anthropic（Claude）](https://github.com/anthropics/anthropic-sdk-java) 提供适用于 Claude Messages API 的官方 Java SDK，包含与 Vertex AI 和 Bedrock 集成的模块。
* [Google AI（Gemini / Vertex AI）](https://github.com/googleapis/java-genai) 提供官方 Java SDK，允许在同一个客户端中切换 Gemini API 和 Vertex AI。
* [Azure OpenAI](https://github.com/Azure/azure-sdk-for-java/tree/main/sdk/openai/azure-ai-openai) 提供适用于 Azure OpenAI 服务的官方 Java 客户端，支持聊天补全和向量嵌入。
* [AWS Bedrock](https://github.com/aws/aws-sdk-kotlin) 提供调用基础模型的官方 SDK，包括适用于 Bedrock 和 Bedrock Runtime 的 Kotlin SDK 和 Java SDK。

### 创建 RAG 流水线和智能体应用 {id=create-rag-pipelines-and-agent-based-apps}

* [Spring AI](https://github.com/spring-projects/spring-ai) 为多家提供商的提示词、聊天、向量嵌入、工具与函数调用以及向量存储提供统一的抽象。
* [LangChain4j](https://docs.langchain4j.dev/tutorials/kotlin/) 是带有 Kotlin 扩展的 JVM 工具包，支持提示词、工具、检索增强生成（RAG）流水线和智能体。

## 下一步 {id=what-s-next}

* 完成[使用 Spring AI 创建能回答问题的 Kotlin 应用](spring-ai-guide.md)教程，
  深入了解如何在 IntelliJ IDEA 中结合使用 Spring AI 和 Kotlin。
* 加入 [Kotlin 社区](https://kotlinlang.org/community/)，与其他使用 Kotlin 构建 AI 应用的开发者交流。
* 了解[可辅助 Kotlin 开发的 AI 工具](ai-for-development.md)。
