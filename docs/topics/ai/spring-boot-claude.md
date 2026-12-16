[//]: # (title: 使用 Spring Boot 和 Claude 创建任务管理应用)

<web-summary>学习如何使用 Claude 和 Spring Boot 创建 Kotlin 应用。</web-summary>

在本教程中，你将学习如何使用 [Claude](https://claude.com/product/overview) 创建管理任务的 Kotlin 应用。我们将使用 Spring Boot
管理后端基础设施，由 Claude 规划并开发应用。

如果你希望独立开发应用，可以按照[使用 Kotlin 和 Spring Boot 创建 Web 应用](jvm-get-started-spring-boot.md)教程操作。

> 和其他 AI 工具一样，Claude 也可能出错。请仔细审查 Claude 所作的修改，并只在你信任的代码上使用它。
> 有关 Claude 安全策略的详细信息，请参阅 [Claude Code 文档](https://code.claude.com/docs/en/security)。
>
{style="note"}

## 设置环境 {id=set-up-the-environment}

> 本教程通过 JetBrains AI Assistant 使用 Claude。你也可以在终端中使用
> Claude Code 完成本教程的步骤。
>
{style="tip"}

1. 下载并安装最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)。
2. 安装 [JetBrains AI Assistant](https://plugins.jetbrains.com/plugin/22282-jetbrains-ai-assistant)。
3. 通过以下任一方式激活 Claude Agent。
   * [使用 JetBrains AI 订阅](https://www.jetbrains.com/help/ai-assistant/activate-agents.html#activate-claude-agent-with-jbai-subscription)
   * [使用 API 密钥](https://www.jetbrains.com/help/ai-assistant/activate-agents.html#activate-claude-agent-with-api-key)
   * [使用 Anthropic Console](https://www.jetbrains.com/help/ai-assistant/activate-agents.html#activate-agent-with-provider-specific-method)

## 创建项目 {id=create-a-project}

> 也可以使用 [Spring 在线项目生成器](https://start.spring.io/#!language=kotlin&type=gradle-project-kotlin)创建 Spring Boot 项目。
>
{style="tip"}

在 IntelliJ IDEA 中创建 Spring Boot 项目的步骤如下。

1. 在 IntelliJ IDEA 中选择 **File** | **New** | **Project**。
2. 在左侧面板中选择 **New Project** | **Spring Boot**。
3. 在 **New Project** 窗口中填写以下字段并设置相应选项。

   * 在 **Name** 中输入 task-manager-demo。
   * 将 **Language** 设为 Kotlin。
   * 将 **Type** 设为 Gradle - Kotlin。

     > 该选项指定构建系统和使用的 DSL。
     >
     {style="tip"}

   * 在 **Package name** 中输入 org.jetbrains.kotlin.taskmanagerdemo。
   * 将 **JDK** 设为 jbr-21。
   * 将 **Java** 设为 17。

     > 如果尚未安装相应版本的 Java 和 JDK，可以通过下拉列表下载。
     >
     {style="tip"}

   ![创建 Spring Boot 项目](create-spring-claude-project.png){width=800}

4. 确认已填写所有字段，然后点击 **Next**。
5. 在 **Spring Boot** 字段中选择最新的 Spring Boot 稳定版。
6. 选择 **Web | Spring Web** 依赖项。

   ![配置 Spring Boot 项目](spring-claude-dependency.png){width=800}

7. 点击 **Create**，生成并配置项目。

   IDE 会生成并打开新项目。下载和导入项目依赖项可能需要一些时间。

## 制订开发计划 {id=create-a-development-plan}

在项目中执行以下步骤。

1. 打开 ![AI Chat](toolWindowChat@20x20.svg){width=20} **AI Chat** 工具窗口。默认选中的是 **Chat** 模式，请切换到 **Claude Agent**。

   ![选择 Claude Agent](select-claude-agent.png){width=300}

2. 点击 **Mode: Default** ![操作模式](app-client.expui.general.chevronDownLarge.svg){width=20}{type="joined"}，然后选择 **Mode: Plan Mode**。
   在此模式下，Claude Agent 会制订计划，暂不执行操作。

   ![选择计划模式](claude-plan-mode.png){width=400}

   > 各操作模式的详细说明见[选择操作模式](https://www.jetbrains.com/help/ai-assistant/claude-agent.html#select-operation-mode)。
   >
   {style="tip"}

3. 编写提示词，请 Claude 创建任务管理应用，并说明需要哪些功能。下面的提示词要求应用支持分类、截止日期、优先级和状态跟踪，并让 Claude 分阶段提交改动，方便事后审查。

   ```text
   I'd like to create a task manager application for managing tasks, such as a grocery list.
   It should have a basic UI and include categories, due dates, priorities, and status tracking.

   Use VCS while working. Work step by step and create commits at each stage so I can review the changes afterward.
   ```

   > 有关如何设计提示词的建议，请参阅 [Claude Code 最佳实践](https://code.claude.com/docs/en/best-practices)。
   >
   {style="tip"}

   Claude 会查看现有项目结构并提出计划。

4. 继续之前，请仔细审阅计划。若要调整计划，请选择 **No, keep planning** 并提出补充意见。
5. 准备开始开发时，请根据你希望保留的审批权限，选择合适的 **Yes ...** 选项。

   ![准备开始编写代码](ready-to-code.png){width=600}

   > 有关各选项的详细信息，请参阅 [Claude Code 权限模式](https://code.claude.com/docs/en/best-practices)。
   >
   {style="tip"}

6. Claude 会退出 **Plan Mode** 并开始工作。等待它完成任务。

## 审查提交 {id=review-the-commits}

运行应用前，请仔细审查生成的改动。

1. 打开 **Git** 工具窗口，查看提交列表。
2. 选择一次提交，逐个双击修改过的文件，在 IntelliJ IDEA 的并排视图中查看差异。

![并排查看差异](side-by-side-viewer.png){width=800}

## 运行应用 {id=run-the-app}

确认改动符合预期后，按以下步骤运行应用。

1. 运行 Gradle 的 `bootRun` 任务，或在终端中输入以下命令。

   ```bash
   ./gradlew bootRun
   ```

2. 在浏览器中打开本地地址。默认地址通常如下。

   ```text
   http://localhost:8080
   ```

   现在应该可以看到 Claude 创建的基本界面。

   ![运行应用](run-spring-claude-app.png){width=800}

   > 由于界面由 Claude 设计，你看到的界面可能与本教程中的版本不同。
   >
   {style="tip"}

## 测试应用 {id=test-the-app}

接下来，请测试应用。

### 手动测试界面 {id=test-the-ui-manually}

先尝试以下简单操作，检查界面各项功能。

1. 创建任务并测试表单字段。
2. 编辑任务，确认修改已保存。
3. 更改任务状态。
4. 删除任务。
5. 更改任务分类。

如果某项操作无法正常完成，请向 Claude 发送新的提示词，让它排查并修复问题。

### 运行单元测试 {id=run-unit-tests}

Claude 还会自动创建一些测试。运行以下命令，检查所有测试是否通过。

   ```bash
   ./gradlew test
   ```

也可以在 `src/test` 目录中打开某个测试，点击编辑器边栏中的运行图标 ![运行图标](app-client.expui.run.run.svg){width=20}。测试通过时会显示
![运行成功图标](app-client.expui.gutter.runSuccess.svg){width=20}。

如果有测试未能通过，请向 Claude 发送新的提示词，让它排查并修复问题。

## 改进应用 {id=make-refinements}

初始任务完成后，可以继续改进应用。例如，可以调整界面，让用户直接在列表中
编辑任务。

以下提示词要求用户无需离开当前视图，就能编辑标题、优先级、截止日期和状态。

```text
As a next step, allow users to edit tasks inline. For example, let users click on a task title to edit it directly in the list,
and update fields like priority, due date, or status without leaving the current view.
This change should make the app feel faster and more intuitive to use.
```

和之前一样，Claude 会查看现有项目结构并提出计划。
接受计划后，请等待 Claude 完成工作，审查改动，然后重新运行应用。

<img src="make-refinements-claude.gif" alt="使用 Claude 改进 Spring Boot 应用" width="600"/>

恭喜你！你已直接在 IntelliJ IDEA 中使用 Claude 完成了 Kotlin Spring Boot 应用的规划、开发、测试和改进。

## 下一步 {id=what-s-next}

* 了解 [](kotlin-ai-skills.md)。
* 阅读[在 Junie 中使用 Kotlin AI 技能](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-spm-migration-ai.html)教程。
