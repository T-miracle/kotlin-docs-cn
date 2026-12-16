[//]: # (title: Dokka 简介)

Dokka 是面向 Kotlin 的 API 文档生成工具。

与 Kotlin 一样，Dokka 支持混合语言项目。它既能解析 Kotlin 的 [KDoc 注释](https://kotlinlang.org/docs/kotlin-doc.html#kdoc-syntax)，也能解析 Java 的 [Javadoc 注释](https://www.oracle.com/technical-resources/articles/java/javadoc-tool.html)。

Dokka 支持多种输出格式，包括自带的现代 [HTML 格式](dokka-html.md)、Java 的 [Javadoc HTML 格式](dokka-javadoc.md)，以及 Markdown 的两种变体 [GFM](https://github.com/Kotlin/dokka/blob/master/dokka-subprojects/plugin-gfm/README.md) 和 [Jekyll](https://github.com/Kotlin/dokka/blob/master/dokka-subprojects/plugin-jekyll/README.md)。

以下项目都使用 Dokka 生成 API 参考文档。

* [kotlinx.coroutines](https://kotlinlang.org/api/kotlinx.coroutines/)
* [Bitmovin](https://cdn.bitmovin.com/player/android/3/docs/index.html)
* [Hexagon](https://hexagontk.com/stable/api/)
* [Ktor](https://api.ktor.io/)
* [OkHttp](https://lysine.dev/okhttp/5.x/okhttp/okhttp3/)

你可以通过 [Gradle](dokka-gradle.md)、[Maven](dokka-maven.md) 或[命令行](dokka-cli.md)运行 Dokka，也可以[使用插件扩展其功能](dokka-plugins.md)。

首次使用时，请参阅 [Dokka 入门](dokka-get-started.md)。

## 社区 {id=community}

[Kotlin 社区 Slack](https://kotl.in/slack) 设有专门的 `#dokka` 频道。你可以在这里讨论 Dokka 及其插件、交流插件开发经验，也可以直接联系维护者。
