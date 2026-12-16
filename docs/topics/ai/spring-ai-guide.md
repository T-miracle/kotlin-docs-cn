[//]: # (title: 教程：使用 Spring AI 创建能回答问题的 Kotlin 应用)
<web-summary>了解如何使用 Kotlin、Spring AI、Spring Boot、OpenAI、Qdrant 和检索增强生成（RAG）构建文档问答应用。</web-summary>

<web-summary>学习如何使用 Spring AI 创建能回答问题的 Kotlin 应用。</web-summary>

在本教程中，你将构建一个 Kotlin 应用。它通过 [Spring AI](https://spring.io/projects/spring-ai) 连接大语言模型（LLM），
将文档存入向量数据库，并根据从文档中获取的上下文回答问题。

本教程将使用以下工具。

* [Spring Boot](https://spring.io/projects/spring-boot) 用于配置和运行 Web 应用。
* [Spring AI](https://spring.io/projects/spring-ai) 用于与大语言模型交互，并执行基于上下文的检索。
* [IntelliJ IDEA](https://www.jetbrains.com/idea/) 用于生成项目和实现应用逻辑。
* [Qdrant](https://qdrant.tech/) 是用于相似性搜索的向量数据库。
* [Docker](https://www.docker.com/) 用于在本地运行 Qdrant。
* [OpenAI](https://platform.openai.com) 提供大语言模型。

## 开始之前 {id=before-you-start}

1. 下载并安装最新版本的 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)，并使用 Ultimate 订阅。

    > 如果你没有 IntelliJ IDEA Ultimate 订阅，或者使用其他 IDE，也可以通过
    > [在线项目生成器](https://start.spring.io/#!language=kotlin&type=gradle-project-kotlin)生成 Spring Boot 项目。
    >
    {style="tip"}

2. 在 [OpenAI 平台](https://platform.openai.com/api-keys)创建 OpenAI API 密钥，以便访问 API。
3. 安装 [Docker](https://www.docker.com/)，以便在本地运行 Qdrant 向量数据库。
4. 安装 Docker 后，打开终端并运行以下命令启动容器。

    ```bash
    docker run -p 6333:6333 -p 6334:6334 qdrant/qdrant
    ```

## 创建项目 {id=create-the-project}

> 也可以使用 [Spring Boot 在线项目生成器](https://start.spring.io/)生成项目。
>
{style="note"}

如果有 Ultimate 订阅，请在 IntelliJ IDEA 中按以下步骤创建 Spring Boot 项目。

1. 在 IntelliJ IDEA 中选择 **File** | **New** | **Project**。
2. 在左侧面板中选择 **New Project** | **Spring Boot**。
3. 在 **New Project** 窗口中填写以下字段并设置相应选项。

    * 在 **Name** 中输入 springAIDemo。
    * 将 **Language** 设为 Kotlin。
    * 将 **Type** 设为 Gradle - Kotlin。

      > 该选项指定构建系统和使用的 DSL。
      >
      {style="tip"}

    * 在 **Package name** 中输入 org.example.springaidemo。
    * 在 **JDK** 中选择 Java JDK。

      > 本教程使用 **Oracle OpenJDK 21.0.1**。
      > 如果尚未安装 JDK，可以通过下拉列表下载。
      >
      {style="note"}

    * 将 **Java** 设为 17。

      > 如果尚未安装 Java 17，可以通过 JDK 下拉列表下载。
      >
      {style="tip"}

   ![创建 Spring Boot 项目](create-spring-ai-project.png){width=800}

4. 确认已填写所有字段，然后点击 **Next**。
5. 在 **Spring Boot** 字段中选择最新的 Spring Boot 稳定版。

6. 选择本教程需要的以下依赖项。

    * **Web | Spring Web**
    * **AI | OpenAI**
    * **SQL | Qdrant Vector Database**

   ![配置 Spring Boot 项目](spring-ai-dependencies.png){width=800}

7. 点击 **Create**，生成并配置项目。

   > IDE 会生成并打开新项目。下载和导入项目依赖项可能需要一些时间。
   >
   {style="tip"}

完成后，可以在 **Project** 视图中看到以下结构。

![Spring Boot 项目视图](spring-ai-project-view.png){width=400}

生成的 Gradle 项目采用 Maven 的标准目录布局。

* `main/kotlin` 文件夹下存放应用的包和类。
* 应用的入口是 `SpringAiDemoApplication.kt` 文件中的 `main()` 方法。


## 更新项目配置 {id=update-the-project-configuration}

1. 按照以下内容更新 Gradle 构建文件 `build.gradle.kts`。

    ```kotlin
    plugins {
        kotlin("jvm") version "%kotlinVersion%"
        kotlin("plugin.spring") version "%kotlinVersion%"
        // Rest of the plugins
    }
   ```

2. 将 `springAiVersion` 设为 `2.0.0`。

   ```kotlin
   extra["springAiVersion"] = "2.0.0"
   ```

3. 点击 **Sync Gradle Changes** 按钮，同步 Gradle 文件。
4. 按照以下内容更新 `src/main/resources/application.properties` 文件。

   ```text
   # OpenAI
   spring.ai.openai.api-key=YOUR_OPENAI_API_KEY
   spring.ai.openai.chat.model=gpt-4o-mini
   spring.ai.openai.embedding.model=text-embedding-ada-002
   # Qdrant
   spring.ai.vectorstore.qdrant.host=localhost
   spring.ai.vectorstore.qdrant.port=6334
   spring.ai.vectorstore.qdrant.collection-name=kotlinDocs
   spring.ai.vectorstore.qdrant.initialize-schema=true
   ```

   > 将 `spring.ai.openai.api-key` 属性设为你的 OpenAI API 密钥。请勿将真实密钥提交到版本控制系统。
   >
   {style="note"}

5. 运行 `SpringAiDemoApplication.kt` 文件，启动 Spring Boot 应用。
   应用开始运行后，在浏览器中打开 [Qdrant 集合页面](http://localhost:6333/dashboard#/collections)查看结果。

   ![Qdrant 集合](qdrant-collections.png){width=700}

## 创建加载和搜索文档的控制器 {id=create-a-controller-to-load-and-search-documents}

创建一个 Spring `@RestController`，用于搜索文档并将文档存入 Qdrant 集合。

1. 在 `src/main/kotlin/org/example/springaidemo` 目录中创建 `KotlinSTDController.kt` 文件，添加以下代码。

    ```kotlin
    package org.example.springaidemo

    // Imports the required Spring and utility classes
    import org.slf4j.LoggerFactory
    import org.springframework.ai.document.Document
    import org.springframework.ai.vectorstore.SearchRequest
    import org.springframework.ai.vectorstore.VectorStore
    import org.springframework.web.bind.annotation.GetMapping
    import org.springframework.web.bind.annotation.PostMapping
    import org.springframework.web.bind.annotation.RequestMapping
    import org.springframework.web.bind.annotation.RequestParam
    import org.springframework.web.bind.annotation.RestController
    import org.springframework.web.client.RestTemplate
    import kotlin.uuid.ExperimentalUuidApi
    import kotlin.uuid.Uuid

    @RestController
    @RequestMapping("/kotlin")
    class KotlinSTDController(
        private val restTemplate: RestTemplate,
        private val vectorStore: VectorStore,
    ) {
        private val logger = LoggerFactory.getLogger(this::class.java)

        @OptIn(ExperimentalUuidApi::class)
        @PostMapping("/load-docs")
        fun load() {
            // Loads a list of documents from the Kotlin documentation
            val kotlinStdTopics = listOf(
                "collections-overview", "constructing-collections", "iterators", "ranges", "sequences",
                "collection-operations", "collection-transformations", "collection-filtering", "collection-plus-minus",
                "collection-grouping", "collection-parts", "collection-elements", "collection-ordering",
                "collection-aggregate", "collection-write", "list-operations", "set-operations",
                "map-operations", "read-standard-input", "opt-in-requirements", "scope-functions", "time-measurement",
            )
            // Base URL for the documents
            val url = "https://raw.githubusercontent.com/JetBrains/kotlin-web-site/refs/heads/master/docs/topics/"
            // Retrieves each document from the URL and adds it to the vector store
            kotlinStdTopics.forEach { topic ->
                val data = restTemplate.getForObject("$url$topic.md", String::class.java)
                data?.let { it ->
                    val doc = Document.builder()
                        // Builds a document with a random UUID
                        .id(Uuid.random().toString())
                        .text(it)
                        .metadata("topic", topic)
                        .build()
                    vectorStore.add(listOf(doc))
                    logger.info("Document $topic loaded.")
                } ?: logger.warn("Failed to load document for topic: $topic")
            }
        }

        @GetMapping("docs")
        fun query(
            @RequestParam query: String = "operations, filtering, and transformations",
            @RequestParam topK: Int = 2
        ): List<Document>? {
            val searchRequest = SearchRequest.builder()
                .query(query)
                .topK(topK)
                .build()
            val results = vectorStore.similaritySearch(searchRequest)
            logger.info("Found ${results?.size ?: 0} documents for query: '$query'")
            return results
        }
    }
    ```
   {collapsible="true"}

2. 更新 `SpringAiDemoApplication.kt` 文件，声明一个 `RestTemplate` Bean。

   ```kotlin
   package org.example.springaidemo

   import org.springframework.boot.autoconfigure.SpringBootApplication
   import org.springframework.boot.runApplication
   import org.springframework.context.annotation.Bean
   import org.springframework.web.client.RestTemplate

   @SpringBootApplication
   class SpringAiDemoApplication {
       @Bean
       fun restTemplate(): RestTemplate = RestTemplate()
   }

   fun main(args: Array<String>) {
       runApplication<SpringAiDemoApplication>(*args)
   }
   ```
   {collapsible="true"}

3. 运行应用。
4. 在终端中向 `/kotlin/load-docs` 端点发送 POST 请求，加载文档。

   ```bash
   curl -X POST http://localhost:8080/kotlin/load-docs
   ```

5. 文档加载完毕后，即可通过 GET 请求搜索文档。

   ```Bash
   curl -X GET http://localhost:8080/kotlin/docs
   ```

   ![GET 请求的结果](spring-ai-get-results.png){width="700"}

> 也可以在 [Qdrant 集合页面](http://localhost:6333/dashboard#/collections)查看结果。
>
{style="tip"}

## 实现 AI 聊天端点 {id=implement-an-ai-chat-endpoint}

加载文档后，最后一步是添加一个端点。它借助 Spring AI 的检索增强生成（RAG）功能，根据 Qdrant 中存储的文档回答问题。

1. 打开 `KotlinSTDController.kt` 文件，导入以下类。

   ```kotlin
   import org.springframework.ai.chat.client.ChatClient
   import org.springframework.ai.chat.client.advisor.SimpleLoggerAdvisor
   import org.springframework.ai.chat.client.advisor.vectorstore.QuestionAnswerAdvisor
   import org.springframework.ai.chat.prompt.Prompt
   import org.springframework.ai.chat.prompt.PromptTemplate
   import org.springframework.web.bind.annotation.RequestBody
   ```

2. 定义 `ChatRequest` 数据类。

   ```kotlin
   // Represents the request payload for chat queries
   data class ChatRequest(val query: String, val topK: Int = 3)
   ```

3. 将 `ChatClient.Builder` 添加到控制器的构造函数参数列表中。

   ```kotlin
   class KotlinSTDController(
       // Provides the builder for creating the ChatClient
       private val chatClientBuilder: ChatClient.Builder,

       private val restTemplate: RestTemplate,
       private val vectorStore: VectorStore,
   )
   ```

4. 在控制器类中创建 `ChatClient` 实例。

   ```kotlin
   // Builds the chat client with a simple logging advisor
   private val chatClient = chatClientBuilder.defaultAdvisors(SimpleLoggerAdvisor()).build()
   ```

5. 在 `KotlinSTDController.kt` 文件末尾添加新的 `chatAsk()` 端点，实现以下逻辑。

   ```kotlin
   @PostMapping("/chat/ask")
   fun chatAsk(@RequestBody request: ChatRequest): String? {
       // Defines the prompt template with placeholders
       val promptTemplate = PromptTemplate(
           """
           {query}.
           Please provide a concise answer based on the "Kotlin standard library" documentation.
       """.trimIndent()
       )

       // Creates the prompt by substituting placeholders with actual values
       val prompt: Prompt =
           promptTemplate.create(mapOf("query" to request.query))

       // Configures the retrieval advisor to augment the query with relevant documents
       val retrievalAdvisor = QuestionAnswerAdvisor.builder(vectorStore)
           .searchRequest(
               SearchRequest.builder()
                   .similarityThreshold(0.7)
                   .topK(request.topK)
                   .build()
           )
           .promptTemplate(promptTemplate)
           .build()

       // Sends the prompt to the LLM with the retrieval advisor and retrieves the generated content
       val response = chatClient.prompt(prompt)
           .advisors(retrievalAdvisor)
           .call()
           .content()
       logger.info("Chat response generated for query: '${request.query}'")
       return response
   }
   ```

6. 运行应用。
7. 在终端中向新端点发送 POST 请求，查看结果。

   ```bash
   curl -X POST "http://localhost:8080/kotlin/chat/ask" \
        -H "Content-Type: application/json" \
        -d '{"query": "What are the performance implications of using lazy sequences in Kotlin for large datasets?", "topK": 3}'
   ```

   ![OpenAI 对聊天请求的回答](open-ai-chat-endpoint.png){width="700"}

恭喜你！现在，你的 Kotlin 应用已经可以连接 OpenAI，并根据从 Qdrant
存储的文档中检索到的上下文回答问题。
不妨试试不同的问题，或导入其他文档，探索更多用法。

你可以在 [Spring AI 演示项目的 GitHub 仓库](https://github.com/Kotlin/Kotlin-AI-Examples/tree/master/projects/spring-ai/springAI-demo)中查看完整项目。

## 下一步 {id=what-s-next}

* 在 [Kotlin AI Examples](https://github.com/Kotlin/Kotlin-AI-Examples/tree/master) 中探索其他 Spring AI 示例。
* [使用 Spring Boot 和 Claude 创建任务管理应用](spring-boot-claude.md)。
