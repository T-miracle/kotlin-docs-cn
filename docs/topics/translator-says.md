# 译者说

## 注意

中文文档的更新可能稍晚于上游。如需确认最新内容，请以 [Kotlin 官方文档](https://kotlinlang.org/docs) 为准。

如果你发现译文有误或难以理解，欢迎[提交问题](https://github.com/T-miracle/kotlin-docs-cn/issues)。

## 如何启动

在 IntelliJ IDEA 中安装 Writerside 插件，克隆[本项目](https://github.com/T-miracle/kotlin-docs-cn) 并打开项目根目录，即可编辑和预览文档。

## 如何使用 `Writerside`

请参阅 [Writerside 官方文档](https://www.jetbrains.com/help/writerside/discover-writerside.html)。

## 当前同步官方提交记录 {id=current-commit-id}

本站独立维护中文译文，文档来自以下 7 个官方仓库。在目录上方选择「语言」或「多平台」，即可切换文档和目录。

我们用 `git fetch` 拉取各仓库的更新，逐项检查上游变更，将与文档有关的改动应用到本站。下表记录每个仓库已同步到的提交。同步进度与翻译进度可能不同，新增或重写的内容可能暂时保留英文。部分多平台文档使用本地模型辅助翻译，专业术语和技术细节仍在校对中。

| 仓库 | 分支 | 已同步的提交 | 文档 |
| --- | --- | --- | --- |
| [`kotlin-web-site`](https://github.com/JetBrains/kotlin-web-site.git) | `master` | `%commitId%` | Kotlin 主文档 |
| [`kotlinx.coroutines`](https://github.com/Kotlin/kotlinx.coroutines.git) | `master` | `%coroutinesCommitId%` | [协程](coroutines-guide.md) |
| [`lincheck`](https://github.com/JetBrains/lincheck.git) | `master` | `%lincheckCommitId%` | [Lincheck](lincheck-guide.md) |
| [`api-guidelines`](https://github.com/Kotlin/api-guidelines.git) | `main` | `%apiGuidelinesCommitId%` | [库作者指南](api-guidelines-introduction.md) |
| [`dokka`](https://github.com/Kotlin/dokka.git) | `master` | `%dokkaCommitId%` | [Dokka](dokka-introduction.md) |
| [`kotlinx.serialization`](https://github.com/Kotlin/kotlinx.serialization.git) | `master` | `%serializationCommitId%` | [序列化](serialization.md) |
| [`kotlin-multiplatform-dev-docs`](https://github.com/JetBrains/kotlin-multiplatform-dev-docs.git) | `master` | `%multiplatformCommitId%` | [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) |
