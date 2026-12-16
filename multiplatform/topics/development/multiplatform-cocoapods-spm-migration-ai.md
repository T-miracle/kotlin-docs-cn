[//]: # (title: 使用 Junie 将 Kotlin Multiplatform 项目从 CocoaPods 依赖项迁移到 SwiftPM 依赖项)
<primary-label ref="alpha"/>

如果你的 KMP 模块依赖 CocoaPods，并希望通过 [SwiftPM 导入功能](multiplatform-spm-import.md)改用 Swift 包，可以借助 AI 完成迁移。本指南介绍如何使用 Junie 和 Kotlin AI 技能简化这一过程。

> 虽然本指南使用 Junie，但任何支持 [Kotlin AI 技能](https://kotlinlang.org/docs/kotlin-ai-skills.html)的 AI 工具都可以完成迁移。
> 
{style="tip"}

与所有 AI 工具一样，Junie 也可能出错。如果你更愿意手动迁移，请参阅[将 Kotlin Multiplatform 项目从 CocoaPods 依赖项迁移到 SwiftPM 依赖项](multiplatform-cocoapods-spm-migration.md)。

## 设置 Junie CLI {id=set-up-junie-cli}

在终端中安装 Junie CLI：

```bash
curl -fsSL https://junie.jetbrains.com/install.sh | bash
```

首次启动 Junie CLI 时，登录 JetBrains 账号或使用外部大语言模型（LLM）：

```bash
junie
```

![Junie CLI 登录提示](cocoapods-spm-junie-login.png){width="500"}

请参阅 Junie 文档，详细了解[身份验证选项](https://junie.jetbrains.com/docs/junie-cli.html#step-3-authenticate)。

## 安装 AI 技能 {id=install-the-ai-skill}

在终端中进入项目目录，安装相应的 Kotlin AI 技能：
<!-- Stable Junie CLI will support extensions soon https://junie.jetbrains.com/docs/junie-cli-extensions.html -->

```shell
npx skills add Kotlin/kotlin-agent-skills
```

> 此命令要求 npm 5.2.0 或更高版本。
> 
{style="note"}

在对话框中选择 `kotlin-tooling-cocoapods-spm-migration` 技能，并选择 Junie 作为要安装此技能的智能体。系统询问作用范围时，选择 `Project`，将该技能的作用范围限制在当前项目内。

## 开始迁移 {id=start-the-migration}

开始之前，请确保项目使用 Git 等版本控制系统（VCS）。这样你就可以对照初始状态审查改动，也可以在每轮迭代后检查变更。

1. 打开终端，进入项目目录。
2. 输入以下命令，以交互模式启动 Junie：

    ```shell
    junie
    ```

3. 输入以下提示词：

    ```text
    Migrate <project-name> from CocoaPods to SwiftPM
    ```
   
Junie 会识别出你安装的技能适用于此任务，并开始迁移。

## 审查并测试变更 {id=review-and-test-the-changes}

在项目的 Git 历史记录中审查 Junie 所做的所有改动。使用 Git 客户端的并排差异视图可以更轻松地查看变更。例如，在 IntelliJ IDEA 中：

![并排对比依赖 CocoaPods 的代码在修改前后的差异](cocoapods-spm-junie-diff.png)

迁移成功后，应能看到以下改动：
* 在依赖 CocoaPods 的模块的 `build.gradle.kts` 文件中，`cocoapods {}` 块已替换为
  `swiftPMDependencies {}` 块。
* 在原来导入 CocoaPods API 的 Kotlin 文件中，相应的导入指令已改为导入 SwiftPM API。

测试项目能否像迁移前一样运行。如果遇到问题，请检查日志中的错误消息，并让 Junie 解决问题。如果仍无法自行解决，可以在 [Slack](https://kotlinlang.slack.com/archives/C8CFFCVAB) 中寻求帮助。

> 要监控配额用量，请在 Junie 的交互模式下运行 `/usage` 命令。
> 
{style="tip"}

## 下一步 {id=what-s-next}

* 查看以下示例项目。它们的 `main` 分支使用 CocoaPods，`spm-import` 分支使用 SwiftPM：
    * [Firebase 示例](https://github.com/Kotlin/kmp-with-cocoapods-firebase-sample/)
    * [Compose Multiplatform 示例](https://github.com/Kotlin/kmp-with-cocoapods-compose-sample/)
* 了解以下主题：
    * [配置 Swift 包导出](multiplatform-spm-export.md)
    * [将 Swift 包作为依赖项添加到 KMP 模块](multiplatform-spm-import.md)
* 探索其他 [Kotlin AI 技能](https://kotlinlang.org/docs/kotlin-ai-skills.html)。
