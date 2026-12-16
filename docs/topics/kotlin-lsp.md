[//]: # (title: Kotlin 语言服务器)
<primary-label ref="alpha"/>

<web-summary>Kotlin 语言服务器是 JetBrains 为 Kotlin 提供的官方 LSP 实现，支持 VS Code，提供代码补全、诊断、格式化和重构等功能。</web-summary>

[Kotlin 语言服务器](https://github.com/Kotlin/kotlin-lsp)是 JetBrains 为 Kotlin 提供的官方[语言服务器协议（LSP）](https://microsoft.github.io/language-server-protocol/)实现。

该服务器基于 IntelliJ IDEA、IntelliJ IDEA 的 Kotlin 插件、JetBrains AIR 和 Fleet 构建，旨在与任何支持 LSP 的代码编辑器配合使用。

> [IntelliJ IDEA](https://www.jetbrains.com/idea/) 和 [Android Studio](https://developer.android.com/studio) 能提供最佳的 Kotlin 开发体验。
>
{style="note"}

## 在 Visual Studio Code 中使用 Kotlin {id=kotlin-in-visual-studio-code}

Kotlin 语言服务器为 [Visual Studio Code](https://code.visualstudio.com/) 提供官方 Kotlin 语言支持。

如果你使用 Visual Studio Code 开发 Kotlin 项目，请从 Visual Studio Marketplace 安装官方扩展 [Kotlin by JetBrains](https://marketplace.visualstudio.com/items?itemName=JetBrains.kotlin-server)。

如果使用 Cursor、VSCodium 等兼容 VS Code 的编辑器，请从 [Open VSX Registry](https://open-vsx.org/extension/JetBrains/kotlin-server) 安装该扩展。

要激活 **Kotlin by JetBrains** 扩展，请在 Visual Studio Code 中打开 Kotlin 项目，再打开任意 Kotlin 文件。

## 支持的功能 {id=supported-features}

Kotlin 语言服务器提供以下核心功能：

* 支持最新的 Kotlin 语言版本
* 由 IntelliJ 提供的代码补全
* 由 IntelliJ 提供的 Kotlin 和 `kotlinx.*` 库诊断及快速修复
* 支持 JVM 项目使用的 Gradle 和 Maven 构建系统，并为 Android Gradle 插件提供实验性支持

 > 对 Kotlin Multiplatform 项目的支持仍在开发中。
  >
 {style="tip"}

* 语义高亮
* 整理导入
* 重命名重构
* 代码格式化
* 跳转到文档和悬停查看文档
* 查看调用层次结构
* 代码折叠

## 反馈 {id=feedback}

Kotlin 语言服务器正在积极开发中，Alpha 阶段尤其需要你的反馈。

如果遇到问题或有改进建议，请在 [Kotlin LSP 仓库](https://github.com/Kotlin/kotlin-lsp)中提交。

## 下一步 {id=what-s-next}

* 浏览 GitHub 上的 [Kotlin 语言服务器仓库](https://github.com/Kotlin/kotlin-lsp)。
