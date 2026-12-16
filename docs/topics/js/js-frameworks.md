[//]: # (title: Kotlin/JS 框架)

Kotlin/JavaScript 框架可以简化 Web 开发。这些框架提供现成的组件、路由、状态管理等工具，方便你构建现代 Web 应用。

本页介绍社区提供的一些 Kotlin/JS Web 框架。

## Kobweb

[Kobweb](https://kobweb.varabyte.com/) 是一个 Kotlin 框架，用于通过 [Compose HTML](https://github.com/JetBrains/compose-multiplatform?tab=readme-ov-file#compose-html) 创建网站和 Web 应用。它支持实时重新加载，便于快速开发。受 [Next.js](https://nextjs.org/) 启发，Kobweb 推荐使用统一的项目结构来添加控件、布局和页面。

Kobweb 内置页面路由、浅色和深色模式、CSS 样式、Markdown 支持、后端 API 等功能，还包含 [Silk](https://silk-ui.netlify.app/) UI 库，为现代用户界面提供多种通用控件。

Kobweb 支持通过生成页面快照来导出站点，方便搜索引擎优化（SEO）和自动建立搜索索引。它还支持构建基于 DOM 的界面，可以在状态变化时高效更新界面。

更多信息和示例请参阅 [Kobweb 文档](https://kobweb.varabyte.com/docs/getting-started/what-is-kobweb)。

要了解框架动态或参与讨论，请加入 [#kobweb](https://kotlinlang.slack.com/archives/C04RTD72RQ8) 和 [#compose-web](https://kotlinlang.slack.com/archives/C01F2HV7868) 频道。它们都位于 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)。

## Kilua

[Kilua](https://kilua.dev/) 是基于 [Compose Runtime](https://developer.android.com/jetpack/androidx/releases/compose-runtime) 构建的可组合 Web 框架，与 [compose-html](https://github.com/JetBrains/compose-multiplatform#compose-html) 库类似。Kilua 同时支持 Kotlin/Wasm 和 Kotlin/JS 两个目标平台。

Kilua 提供模块化的 API，用于创建声明式 UI 组件并管理组件状态。它还为 Web 应用中的常见场景提供了现成的组件。

Kilua 是 [KVision](https://kvision.io) 框架的后继项目。它兼顾两类用户的使用习惯。Compose 用户可以使用 `@Composable` 函数、状态管理以及协程与流集成，KVision 用户则可以使用基于组件的 API，以命令式方式与部分 UI 组件交互。

更多信息和示例请参阅 [Kilua 文档](https://kilua.dev/introduction)。

要了解框架动态或参与讨论，请加入 [#kilua](https://kotlinlang.slack.com/archives/C06UAH52PA7) 频道，该频道位于 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)。

## Summon

[Summon](https://summon.yousef.codes/) 是一个 Kotlin 多平台前端框架，可用于构建在 JVM、Kotlin/JS 和 Kotlin/Wasm 上运行的高性能应用。它支持基于组件的 UI 开发，内置支持 HTML 流式传输的服务端渲染（SSR），还可以将通过修饰符定义的样式编译为简洁的 CSS。

Summon 还提供能感知运行环境的组件，用于实现无障碍功能和更复杂的交互行为，同时让多个平台共用一套代码。

更多信息和示例请参阅 [Summon 文档](https://summon.yousef.codes/docs)。

## Kinetica

[Kinetica](https://kinetica.heapy.io/) 是面向 Web 应用的 Kotlin UI 框架。它通过服务端渲染加快首屏加载，生成便于搜索引擎索引的 HTML，并在页面加载后平滑地切换到可交互的客户端界面。它还支持无头测试，团队无需依赖完整的浏览器环境，就能快速、可靠地测试界面行为。

Kinetica 内置路由、表单和持久化模块，便于快速实现常用功能。状态变化时，它只对 DOM 做必要的修改，让交互保持流畅。统一的响应式模型也有助于减少大型应用中的意外行为。

更多信息和示例请参阅 [Kinetica 文档](https://kinetica.heapy.io/docs/getting-started)。

## Kotlin React

[React](https://react.dev/) 是一个基于组件的库，广泛用于构建 Web 和原生用户界面。它拥有丰富的组件和学习资料，以及活跃的社区。

[Kotlin React](https://github.com/JetBrains/kotlin-wrappers/blob/e874e48396217cbe4d4f3b706ee4e4441724a6ba/docs/guide/react.md) 是 React 的 Kotlin 封装，让你既能利用 React 生态系统，又能享受 Kotlin 的类型安全性和表达能力。

要了解库的动态或参与讨论，请加入 [#react](https://kotlinlang.slack.com/messages/react) 和 [#javascript](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道。它们都位于 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)。

## KVision

[KVision](https://kvision.io) 是一个面向对象的 Web 框架，提供了许多现成的 UI 组件，可以用它们组合出 Kotlin/JS 应用的用户界面。

使用这个框架时，可以用响应式和命令式两种编程模型构建前端。还可以通过 Ktor、Spring Boot 等框架的连接器与后端应用集成，并利用 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 共享代码。

更多信息、教程和示例请参阅 [KVision 文档](https://kvision.gitbook.io/kvision-guide)。

要了解框架动态或参与讨论，请加入 [#kvision](https://kotlinlang.slack.com/messages/kvision) 和 [#javascript](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道。它们都位于 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)。

## fritz2

[fritz2](https://www.fritz2.dev) 是一个用于构建响应式 Web 用户界面的独立框架。它提供类型安全的专用 DSL 来构建和渲染 HTML 元素，并通过 Kotlin 协程与流定义组件及其数据绑定。

fritz2 内置状态管理、验证和路由等功能，也可以集成到 Kotlin 多平台项目中。

更多信息、教程和示例请参阅 [fritz2 文档](https://www.fritz2.dev/docs/)。

要了解框架动态或参与讨论，请加入 [#fritz2](https://kotlinlang.slack.com/messages/fritz2) 和 [#javascript](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道。它们都位于 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)。

## Doodle

[Doodle](https://nacular.github.io/doodle/) 是一个面向 Kotlin/JS 的矢量图形 UI 框架。Doodle 应用利用浏览器的图形能力直接绘制用户界面，无需依赖 DOM、CSS 或 JavaScript 来构建界面。通过这种方式，可以自行控制任意 UI 元素、矢量图形、渐变和自定义可视化内容的渲染。

更多信息、教程和示例请参阅 [Doodle 文档](https://nacular.github.io/doodle/docs/introduction/)。

要了解框架动态或参与讨论，请加入 [#doodle](https://kotlinlang.slack.com/messages/doodle) 和 [#javascript](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道。它们都位于 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)。
