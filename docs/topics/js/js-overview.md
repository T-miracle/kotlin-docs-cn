[//]: # (title: Kotlin/JavaScript)

Kotlin/JavaScript（Kotlin/JS）可以将 Kotlin 代码、Kotlin 标准库和兼容的依赖项转译为 JavaScript。这样，Kotlin 应用就能在任何支持 JavaScript 的环境中运行。

通过[Kotlin Multiplatform Gradle plugin](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)（`kotlin.multiplatform`）使用 Kotlin/JS，可以集中配置和管理以 JavaScript 为目标平台的 Kotlin 项目。

该插件支持控制应用的打包方式、直接从 npm 添加 JavaScript 依赖项等。有关可用配置选项的概览，请参阅[配置 Kotlin/JS 项目](js-project-setup.md)。

> 当前的 Kotlin/JS 实现支持以 [ES5](https://www.ecma-international.org/ecma-262/5.1/)、[ES2015](https://262.ecma-international.org/6.0/) 和 [ES2020](https://262.ecma-international.org/11.0/) 标准为目标。
>
{style="tip"}


## Kotlin/JS 的应用场景 {id=use-cases-for-kotlin-js}

以下是 Kotlin/JS 的一些常见用途。

*  **在前端与 JVM 后端之间共享通用逻辑**

   如果后端使用 Kotlin 或其他兼容 JVM 的语言编写，就可以在 Web 应用与后端之间共享代码，例如数据传输对象（DTO）、验证和身份认证规则，以及 REST API 端点的抽象等。

*  **在 Android、iOS 和 Web 客户端之间共享通用逻辑**

   Web 界面与 Android 和 iOS 移动应用可以共享业务逻辑，同时保留各自的原生用户界面。这样就无需重复实现 REST API 抽象、用户身份认证、表单验证和领域模型等通用功能。

* **使用 Kotlin/JS 构建 Web 前端应用**

     使用 Kotlin 开发传统 Web 前端时，可以集成现有工具和库。

     * 如果你熟悉 Android 开发，可以使用基于 Compose 的框架（如 [Kobweb](https://kobweb.varabyte.com/) 或 [Kilua](https://kilua.dev/)）构建 Web 应用。
     * 借助 JetBrains 提供的[常用 JavaScript 库的 Kotlin 封装](https://github.com/JetBrains/kotlin-wrappers)，可以使用 Kotlin/JS 构建完全类型安全的 React 应用。这些封装（`kotlin-wrappers`）为 React 和其他 JavaScript 框架提供了抽象和集成支持。
       
       这些封装还支持 [React Redux](https://react-redux.js.org/)、[React Router](https://reactrouter.com/) 和 [styled-components](https://styled-components.com/) 等配套库。通过与 JavaScript 生态系统互操作，还可以使用第三方 React 组件和组件库。
  
     * 使用[Kotlin/JS 框架](js-frameworks.md)。这些框架与 Kotlin 生态系统集成，让你能够编写简洁且富有表现力的代码。

*  **构建支持旧版浏览器的多平台应用**

      借助 Compose Multiplatform，你可以使用 Kotlin 构建应用，并在 Web 项目中复用移动端和桌面端的用户界面。这种场景下的首选目标平台是 [Kotlin/Wasm](wasm-overview.md)。同时面向 Kotlin/JS 编译还能支持旧版浏览器。

* **使用 Kotlin/JS 构建服务端和无服务器应用**

  借助 Kotlin/JS 的 Node.js 目标平台，你可以为服务端或无服务器环境开发基于 JavaScript 运行时的应用。这类应用启动快，内存占用低。通过 [`kotlinx-nodejs`](https://github.com/Kotlin/kotlinx-nodejs) 库，可以在 Kotlin 中以类型安全的方式访问 [Node.js API](https://nodejs.org/docs/latest/api/)。

根据应用场景，Kotlin/JS 项目可以使用 Kotlin 生态系统中的兼容库，以及 JavaScript 和 TypeScript 生态系统中的第三方库。

要在 Kotlin 代码中使用第三方库，可以自行编写类型安全的封装，也可以使用社区维护的封装。还可以使用 Kotlin/JS 的[动态类型](dynamic-type.md)，省去严格的类型声明和库封装，代价是失去类型安全保障。

Kotlin/JS 还兼容最常见的模块系统，包括 [ESM](https://tc39.es/ecma262/#sec-modules)、[CommonJS](https://nodejs.org/api/modules.html#modules-commonjs-modules)、[UMD](https://github.com/umdjs/umd) 和 [AMD](https://github.com/amdjs/amdjs-api)。因此，你可以[生成和使用模块](js-modules.md)，有组织地与 JavaScript 生态系统集成。

### 分享你的应用场景 {id="share-your-use-cases"}

[Kotlin/JS 的应用场景](#use-cases-for-kotlin-js)仅列举了部分用途。欢迎尝试不同的方法，找到最适合你项目的方案。

欢迎在 [#javascript](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道（位于 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)）与 Kotlin/JS 社区分享你的应用场景、经验和问题。

## Kotlin/JS 入门 {id="get-started-with-kotlinjs"}

可以从以下几个方面了解 Kotlin/JS 的基础知识并开始实践。

* 如果你刚接触 Kotlin，可以先了解[基本语法](basic-syntax.md)，并开启[Kotlin 之旅](kotlin-tour-welcome.md)。
* 浏览[Kotlin/JS 示例项目](#sample-projects-for-kotlin-js)，从中获取灵感。这些示例提供了实用的代码片段和编程模式，帮助你着手开发自己的项目。
* 如果你刚接触 Kotlin/JS，建议先阅读[配置指南](js-project-setup.md)，再探索进阶主题。

想亲手试试 Kotlin/JS 吗？

<a href="js-get-started.md" as="button" mode="rock" icon="arrow-right" icon-position="right">Kotlin/JS 入门</a>

## Kotlin/JS 示例项目 {id=sample-projects-for-kotlin-js}

下表中的示例项目展示了 Kotlin/JS 的不同应用场景、架构和代码共享策略。

| 项目 | 说明 |
|---|---|
| [在 Spring 和 Angular 之间共享代码的 Petclinic](https://github.com/Kotlin/kmp-spring-petclinic/#readme) | 展示如何在企业应用中共享数据传输对象、验证和身份认证规则以及 REST API 端点的抽象，避免重复编写代码。示例中的 [Spring Boot](https://spring.io/projects/spring-boot) 后端与 [Angular](https://angular.dev/) 前端共享这些代码。 |
| [全栈会议内容管理系统](https://github.com/Kotlin/kmp-fullstack-conference-cms/#readme) | 展示 [Ktor](https://ktor.io/)、[Jetpack Compose](https://developer.android.com/compose) 和 [Vue.js](https://vuejs.org/) 应用之间共享代码的多种方式，从最简单的共享到全面共享。 |
| [使用基于 Compose HTML 的 Kobweb 框架构建待办事项应用](https://github.com/varabyte/kobweb-templates/tree/main/examples/todo/#readme) | 展示如何沿用 Android 开发者熟悉的方法，基于[Kobweb 框架](https://kobweb.varabyte.com/)构建待办事项应用的客户端界面。 |
| [在 Android、iOS 和 Web 之间共享简单逻辑](https://github.com/Kotlin/kmp-logic-sharing-simple-example/#readme) | 提供一个项目模板，用 Kotlin 编写通用逻辑，供 Android（[Jetpack Compose](https://developer.android.com/compose)）、iOS（[SwiftUI](https://developer.apple.com/tutorials/swiftui/)）和 Web（[React](https://react.dev/)）的原生界面应用使用。 |
| [全栈协作式待办事项列表](https://github.com/kotlin-hands-on/jvm-js-fullstack/#readme) | 展示如何使用面向 JS 和 JVM 的 Kotlin Multiplatform 构建协作式待办事项应用。后端使用 [Ktor](https://ktor.io/)，前端使用 Kotlin/JS 和 React。 |

## Kotlin/JS 框架 {id="kotlinjs-frameworks"}

Kotlin/JS 框架提供开箱即用的组件、路由、状态管理等现代 Web 应用开发工具，简化 Web 开发。

[查看不同作者编写的 Kotlin/JS 框架](js-frameworks.md)。

## 加入 Kotlin/JS 社区 {id="join-the-kotlinjs-community"}

欢迎加入 [#javascript](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道（位于官方 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)），与社区成员和 Kotlin/JS 团队交流。

## 后续步骤 {id="what-s-next"}

* [配置 Kotlin/JS 项目](js-project-setup.md)
* [运行 Kotlin/JS 项目](running-kotlin-js.md)
* [调试 Kotlin/JS 代码](js-debugging.md)
* [在 Kotlin/JS 中运行测试](js-running-tests.md)
