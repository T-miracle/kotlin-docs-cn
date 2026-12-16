[//]: # (title: 使用 Spring Data 的 CrudRepository 访问数据库)

<web-summary>在用 Kotlin 编写的 Spring Boot 项目中使用 Spring Data 接口。</web-summary>

在本节中，你将修改服务层，改用 [Spring Data](https://docs.spring.io/spring-data/commons/docs/current/api/org/springframework/data/repository/CrudRepository.html) 的 `CrudRepository` 接口来访问数据库。`CrudRepository` 为指定类型的实体提供通用的[增删改查（CRUD）](https://en.wikipedia.org/wiki/Create,_read,_update_and_delete)操作，内置了多种与数据库交互的方法。

## 更新应用 {id=update-your-application}

首先，你需要调整 `Message` 类以便与 `CrudRepository` API 配合使用：

1. 在 `Message` 类上添加 `@Table` 注解，用于声明和数据库表的映射关系。
   在 `id` 字段前添加 `@Id` 注解。

   > 这些注解还需要额外的导入。
   >
   {style="note"}

    ```kotlin
    // Message.kt
    package com.example.demo
   
    import org.springframework.data.annotation.Id
    import org.springframework.data.relational.core.mapping.Table
    
    @Table("MESSAGES")
    data class Message(@Id val id: String?, val text: String)
    ```

   为了更符合 Kotlin 的惯用写法，还可以将 `id` 的默认值设为 `null`，并调整数据类中各属性的顺序：

    ```kotlin
    @Table("MESSAGES")
    data class Message(val text: String, @Id val id: String? = null)
    ```

   现在，创建 `Message` 实例时只需传入 `text` 的值：

    ```kotlin
    val message = Message("Hello") // id 为 null
    ```

2. 为 `Message` 数据类声明一个继承自 `CrudRepository` 的接口。创建 `MessageRepository.kt` 文件并添加以下代码：

    ```kotlin
    // MessageRepository.kt
    package com.example.demo
   
    import org.springframework.data.repository.CrudRepository
    
    interface MessageRepository : CrudRepository<Message, String>
    ```

3. 更新 `MessageService` 类，让它通过 `MessageRepository` 访问数据，无需直接执行 SQL 查询：

    ```kotlin
    // MessageService.kt
    package com.example.demo

    import org.springframework.data.repository.findByIdOrNull
    import org.springframework.stereotype.Service
    
    @Service
    class MessageService(private val db: MessageRepository) {
        fun findMessages(): List<Message> = db.findAll().toList()
    
        fun findMessageById(id: String): Message? = db.findByIdOrNull(id)
    
        fun save(message: Message): Message = db.save(message)
    }
    ```

    <deflist collapsible="true">
       <def title="扩展函数">
          <p><code>findByIdOrNull()</code> 函数是一个 <a href="extensions.md#extension-functions">扩展函数</a>，用于 Spring Data JDBC 中的 <code>CrudRepository</code> 接口。</p>
       </def>
       <def title="CrudRepository save() 函数">
          <p>在本例中，<a href="https://docs.spring.io/spring-data/relational/reference/#jdbc.entity-persistence">保存操作</a>通过 ID 判断对象是否为新对象，因此插入新对象时，<b>id 应为 null</b>。</p>
          <p>如果 <code>id</code> 不为 <code>null</code>，<code>CrudRepository</code> 就会认为该对象已存在于数据库中，执行<i>更新</i>操作。插入新对象时，数据库会生成 <code>id</code>。示例中的 <code>id</code> 是只读属性，因此应使用 <code>save()</code> 返回的 <code>Message</code> 实例获取生成的 ID。</p>
          <p></p>
       </def>
    </deflist>


4. 更新 `messages` 表的定义，让数据库在插入记录时生成 ID。由于 `id` 是字符串，可以使用 `RANDOM_UUID()` 函数生成默认值：

    ```sql
    -- schema.sql 
    CREATE TABLE IF NOT EXISTS messages (
        id      VARCHAR(60)  DEFAULT RANDOM_UUID() PRIMARY KEY,
        text    VARCHAR      NOT NULL
    );
    ```

5. 更新位于 `src/main/resources` 文件夹中的 `application.properties` 文件中的数据库名称：

   ```none
   spring.application.name=demo
   spring.datasource.driver-class-name=org.h2.Driver
   spring.datasource.url=jdbc:h2:file:./data/testdb2
   spring.datasource.username=name
   spring.datasource.password=password
   spring.sql.init.schema-locations=classpath:schema.sql
   spring.sql.init.mode=always
   ```

这是应用程序的完整代码：

```kotlin
// DemoApplication.kt
package com.example.demo

import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.boot.runApplication

@SpringBootApplication
class DemoApplication

fun main(args: Array<String>) {
    runApplication<DemoApplication>(*args)
}
```
{initial-collapse-state="collapsed" collapsible="true"}

```kotlin
// Message.kt
package com.example.demo

import org.springframework.data.annotation.Id
import org.springframework.data.relational.core.mapping.Table

@Table("MESSAGES")
data class Message(val text: String, @Id val id: String? = null)
```
{initial-collapse-state="collapsed" collapsible="true"}

```kotlin
// MessageRepository.kt
package com.example.demo

import org.springframework.data.repository.CrudRepository

interface MessageRepository : CrudRepository<Message, String>
```
{initial-collapse-state="collapsed" collapsible="true"}

```kotlin
// MessageService.kt
package com.example.demo

import org.springframework.data.repository.findByIdOrNull
import org.springframework.stereotype.Service

@Service
class MessageService(private val db: MessageRepository) {
    fun findMessages(): List<Message> = db.findAll().toList()

    fun findMessageById(id: String): Message? = db.findByIdOrNull(id)

    fun save(message: Message): Message = db.save(message)
}
```
{initial-collapse-state="collapsed" collapsible="true"}

```kotlin
// MessageController.kt
package com.example.demo

import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PathVariable
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RestController
import java.net.URI

@RestController
@RequestMapping("/")
class MessageController(private val service: MessageService) {
    @GetMapping
    fun listMessages() = ResponseEntity.ok(service.findMessages())

    @PostMapping
    fun post(@RequestBody message: Message): ResponseEntity<Message> {
        val savedMessage = service.save(message)
        return ResponseEntity.created(URI("/${savedMessage.id}")).body(savedMessage)
    }

    @GetMapping("/{id}")
    fun getMessage(@PathVariable id: String): ResponseEntity<Message> =
        service.findMessageById(id).toResponseEntity()

    private fun Message?.toResponseEntity(): ResponseEntity<Message> =
        // 如果消息为空（未找到），则将响应代码设置为 404
        this?.let { ResponseEntity.ok(it) } ?: ResponseEntity.notFound().build()
}
```
{collapsible="true"}

## 运行应用程序 {id=run-the-application}

现在可以再次运行应用了。将 `JdbcTemplate` 替换为 `CrudRepository` 后，应用的功能保持不变。

你可以在 `requests.http` 文件中[执行 HTTP POST 和 GET 请求](jvm-spring-boot-add-db-support.md#add-messages-to-database-via-http-request)，得到与之前相同的结果。

<list id="tour-nav">
  <li>
    <a as="button" href="jvm-spring-boot-add-db-support.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
</list>

## 下一步 {id=whats-next}

获取 Kotlin 语言特性地图，浏览各项特性并跟踪学习进度：

<a as="button" href="https://resources.jetbrains.com/storage/products/kotlin/docs/Kotlin_Language_Features_Map.pdf" mode="rock" icon="arrow-right" icon-position="right">获取 Kotlin 语言特性地图</a>

* 查阅 [Spring 框架](https://docs.spring.io/spring-framework/reference/)文档。
* 跟随[保护 Web 应用](https://spring.io/guides/gs/securing-web)教程，创建一个包含受保护资源的简单 Web 应用。
* 完成[使用 Spring Boot 和 Kotlin 构建 Web 应用](https://spring.io/guides/tutorials/spring-boot-kotlin)教程。
