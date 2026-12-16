[//]: # (title: 使用 Kotlin 进行后端开发)

<web-summary>使用 Spring、Ktor 等后端框架和 Kotlin 构建服务端应用。</web-summary>

Kotlin 非常适合开发服务端应用程序。你可以编写简洁、富有表现力的代码，同时保持与现有 Java 技术栈的完全兼容性。

## 快速入门 {id=get-started}

Kotlin 支持将大型 Java 代码库逐步迁移到 Kotlin。你可以先使用 Kotlin 编写测试或新的生产代码，项目的其他部分继续使用 Java。

配置 Java 项目以支持 Kotlin，并使用 IntelliJ IDEA 内置的 Java 到 Kotlin 自动转换器：

<a href="mixing-java-kotlin-intellij.md" as="button" mode="rock" icon="arrow-right" icon-position="right">向 Java 项目引入 Kotlin</a>

## 了解后端框架 {id=explore-frameworks}

Kotlin 与基于 Java 的框架完全兼容，让你在沿用熟悉的技术栈的同时享受 Kotlin 语法带来的便利。除了完善的 IDE 支持，Kotlin 还提供了针对特定框架的工具。例如，订阅 IntelliJ IDEA Ultimate 后，就可以使用针对 Spring 和 Ktor 的开发支持。

### Spring {id=spring}

[Spring](https://spring.io) 利用 Kotlin 的语言特性提供更简洁的 API。借助[在线项目生成器](https://start.spring.io/#!language=kotlin)，可以快速生成新的 Kotlin 项目。

<a href="jvm-get-started-spring-boot.md" as="button" mode="rock" icon="arrow-right" icon-position="right">Spring Boot 和 Kotlin 入门</a>

### Ktor {id=ktor}

[Ktor](https://github.com/kotlin/ktor) 是 JetBrains 开发的框架，用于在 Kotlin 中创建 Web 应用。它利用协程实现高可扩展性，并提供易用且符合 Kotlin 习惯的 API。

<a href="https://ktor.io/docs/server-create-a-new-project.html" as="button" mode="rock" icon="arrow-right" icon-position="right">创建 Ktor 项目</a>

### 其他框架 {id=other-frameworks}

以下是一些同样适用于 Kotlin 后端开发的框架和工具：

| 框架 | 说明 |
|--------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Quarkus](https://quarkus.io/guides/kotlin) | 从设计之初就面向 Kubernetes 的开源框架，为 Kotlin 提供一流支持。它整合了数百个优秀的库，形成统一的全栈框架，支持的库还在不断增加。 |
| [Vert.x](https://vertx.io) | 在 JVM 上构建响应式 Web 应用的框架。Vert.x 为 Kotlin 提供[专门支持](https://github.com/vert-x3/vertx-lang-kotlin)，包括[集成 Kotlin 协程](https://vertx.io/docs/vertx-lang-kotlin-coroutines/kotlin/)。 |
| [kotlinx.html](https://github.com/kotlin/kotlinx.html) | 在 Web 应用中构建 HTML 的 DSL，可替代 JSP 和 FreeMarker 等传统模板系统。 |
| [Micronaut](https://micronaut.io/) | 基于 JVM 的现代全栈框架，适合构建模块化、易于测试的微服务和无服务器应用。可以观看网络研讨会[使用 Kotlin 和 Micronaut 构建微服务](https://micronaut.io/2020/12/03/webinar-micronaut-for-microservices-with-kotlin/)，或阅读[详细指南](https://guides.micronaut.io/latest/micronaut-kotlin-extension-fns.html)，了解如何在 Micronaut 框架中使用 [Kotlin 扩展函数](extensions.md#extension-functions)。 |
| [http4k](https://http4k.org/) | 以纯 Kotlin 编写的轻量级函数式工具包，用于开发 Kotlin HTTP 应用。http4k 提供[支持命令行的工具箱](https://toolbox.http4k.org)来生成完整的项目模板，还提供在线[项目向导](https://toolbox.http4k.org/project)，让你根据选定的后端、模块和构建工具创建可运行的 http4k 应用。 |
| [Javalin](https://javalin.io) | 适用于 Kotlin 和 Java 的轻量级 Web 框架，支持 WebSocket、HTTP/2 和异步请求。 |

## 部署应用 {id=deploy-your-applications}

Kotlin 应用可以部署到任何支持 Java Web 应用的托管平台，包括 Amazon Web Services（AWS）和 Google Cloud Platform（GCP）等。

* **AWS** 提供了专门的 [Kotlin SDK](https://docs.aws.amazon.com/sdk-for-kotlin/latest/developer-guide/home.html)，用于与其服务交互。有关无服务器部署，请参阅 [AWS Lambda 的 Kotlin 代码示例](https://docs.aws.amazon.com/sdk-for-kotlin/latest/developer-guide/kotlin_lambda_code_examples.html)。
* **Ktor** 支持将 Kotlin 应用发布到多个云平台。例如，可以按照 Ktor 教程了解如何部署到 [Google App Engine](https://ktor.io/docs/google-app-engine.html) 等服务。
* **Spring** 应用也兼容大多数主流云平台。有关如何将 Spring Boot 应用部署到云端，请参阅 [Spring 官方文档](https://docs.spring.io/spring-boot/how-to/deployment/cloud.html)。

## 加入社区 {id=join-the-community}

* ![Slack](slack.svg){width=25}{type="joined"} **Kotlin Slack**。先[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，再加入 [#spring](https://kotlinlang.slack.com/archives/C0B8ZTWE4) 和 [#server](https://kotlinlang.slack.com/archives/C0B8RC352) 频道。
* ![Stack Overflow](stackoverflow.svg){width=25}{type="joined"} **Stack Overflow**。订阅 [kotlin](https://stackoverflow.com/questions/tagged/kotlin)、[spring-kotlin](https://stackoverflow.com/questions/tagged/spring-kotlin) 或 [ktor](https://stackoverflow.com/questions/tagged/ktor) 标签。
* ![YouTube](youtube.svg){width=25}{type="joined"} **Kotlin YouTube 频道**。订阅频道并观看[结合使用 Kotlin 和 Spring](https://www.youtube.com/playlist?list=PLlFc5cFwUnmxOJL0GSSZ1Vot4KL2Vwe7x) 的视频。

## 下一步

* [学习如何使用 Kotlin 和 JUnit 测试 Java Maven 项目](jvm-test-using-junit.md)
* [了解如何使用 Ktor 构建异步服务端应用](https://ktor.io/docs/server-create-a-new-project.html)
* [查阅 Kotlin 后端开发常见问题解答](jvm-backend-faq.md)
