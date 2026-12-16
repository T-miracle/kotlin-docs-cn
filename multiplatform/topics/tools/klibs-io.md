[//]: # (title: klibs.io：Kotlin Multiplatform 库目录)

[klibs.io](https://klibs.io) 帮你查找发布在 GitHub 和 Maven Central 上的 Kotlin Multiplatform 库。网站为库建立索引、添加标签，并按支持的平台分类，方便你快速筛选搜索结果，找到适合自己需求的库。

每个库的页面都会呈现项目的 README，并补充依赖该库的项目数量、项目活跃度和许可证等信息。

<a as="button" href="https://klibs.io" mode="classic" icon="arrow-right" icon-position="right">浏览多平台库</a>

## 在 AI 工作流中使用 klibs.io {id=klibs-io-in-your-ai-workflow}

通过 klibs.io 提供的 MCP 接口和现成的智能体指令，你可以将它集成到 AI 工作流中：

* 该服务的开发团队发布了智能体技能 [kmp-libraries-expert](https://github.com/JetBrains/klibs-io/blob/master/skills/README.md)，
  可以让智能体专注于寻找合适的库。
* 专用的 [klibs.io MCP 服务器](https://github.com/JetBrains/klibs-io/tree/master/integrations/mcp)
  让智能体能够直接访问库索引，并使用更精细的工具筛选搜索结果。
* 要为智能体设置通用指南，可以将以下内容添加到 [AGENTS.md](https://agents.md/) 文件中：

    ```markdown
    ## Kotlin Multiplatform library selection
    
    When choosing or recommending Kotlin Multiplatform dependencies,
    use the klibs.io MCP server (https://api.klibs.io/mcp)
    to access and filter a catalog of multiplatform libraries.
    
    The agent can use the server to verify dependency metadata and gauge suitability:
    
    * supported targets,
    * Maven coordinates,
    * latest versions or latest stable versions,
    * license,
    * maintenance and activity signals,
    * comparable alternatives.
    ```
  
## 另请参阅 {id=see-also}

请参阅 [klibs.io 常见问题解答](https://klibs.io/faq)，了解：
* 如何为库建立索引和排名。
* 如何确保你的项目被收录。
* 未来有哪些计划。

如需报告问题或提出改进建议，请在 [klibs.io 的 GitHub 仓库](https://github.com/JetBrains/klibs-io/issues)中提交议题。

要参与讨论或寻求帮助，请加入 Kotlin 公共 Slack 工作区。[申请邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)并加入 [#klibs-io 频道](https://kotlinlang.slack.com/archives/C081AF4JK70)。
