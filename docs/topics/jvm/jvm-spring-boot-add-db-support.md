[//]: # (title: 为 Spring Boot 项目添加数据库支持)

<web-summary>使用 JdbcTemplate 为 Kotlin 编写的 Spring Boot 项目添加数据库支持。</web-summary>

在本节中，你将使用 _Java 数据库连接_（JDBC）为项目添加并配置数据库。JVM 应用程序通过 JDBC 与数据库交互。Spring 框架提供的 `JdbcTemplate` 类简化了 JDBC 操作，也有助于避免常见错误。

## 添加数据库支持 {id=add-database-support}

在基于 Spring 的应用中，数据库访问逻辑通常由处理业务逻辑的 _服务层_ 负责。可以用 `@Service` 注解标明某个类属于应用的服务层。在本例中，你将创建 `MessageService` 类来访问数据库。

在相同的包中，创建 `MessageService.kt` 文件，并实现 `MessageService` 类，如下所示：

```kotlin
// MessageService.kt
package com.example.demo

import org.springframework.stereotype.Service
import org.springframework.jdbc.core.JdbcTemplate

@Service
class MessageService(private val db: JdbcTemplate) {
    fun findMessages(): List<Message> = db.query("select * from messages") { response, _ ->
        Message(response.getString("id"), response.getString("text"))
    }

    fun save(message: Message): Message {
        db.update(
            "insert into messages values ( ?, ? )",
            message.id, message.text
        )
        return message
    }
}
```

<deflist collapsible="true">  
   <def title="构造函数参数和依赖注入 – (private val db: JdbcTemplate)">  
      <p>Kotlin 类可以有一个主构造函数，也可以有一个或多个<a href="classes.md#secondary-constructors">次构造函数</a>。
      <i>主构造函数</i>是类头的一部分，位于类名和可选的类型参数之后。本例中的主构造函数为 <code>(private val db: JdbcTemplate)</code>。</p>
      <p>Spring 通过构造参数 <code>private val db: JdbcTemplate</code> 注入 <code>JdbcTemplate</code> 实例：</p>
      <code-block lang="kotlin">  
      @Service  
      class MessageService(private val db: JdbcTemplate)  
      </code-block>  
  </def>  
   <def title="尾随 Lambda 表达式和 SAM 转换">
      <p><code>findMessages()</code> 函数调用了 <code>JdbcTemplate</code> 类的 <code>query()</code> 函数。  
      <code>query()</code> 函数接受两个参数：一个 SQL 查询字符串和一个回调，用于将每一行映射为一个对象：</p>  
      <code-block lang="sql">  
      db.query("...", RowMapper { ... } )  
      </code-block><br/>  
      <p><code>RowMapper</code> 接口只有一个抽象方法，因此可以用 Lambda 表达式实现它，并省略接口名。编译器可以根据函数参数的类型推断 Lambda 表达式应转换为哪个接口。这称为 <a href="java-interop.md#sam-conversions">Kotlin 中的 SAM 转换</a>：</p>
      <code-block lang="sql">  
      db.query("...", { ... } )  
      </code-block><br/>  
      <p>这里传给 <code>query()</code> 的第一个实参是字符串，最后一个实参是 Lambda 表达式。按照 Kotlin 的约定，可以把最后一个 Lambda 表达式写在圆括号外。这种写法称为<a href="lambdas.md#passing-trailing-lambdas">尾随 Lambda 表达式</a>：</p>
      <code-block lang="sql">  
      db.query("...") { ... }  
      </code-block>  
   </def>  
   <def title="用下划线忽略未使用的 Lambda 参数">
      <p>如果 Lambda 表达式有多个参数，可以用下划线 <code>_</code> 代替未使用的参数名。</p>
      <p>因此，最终可以这样调用 <code>query()</code> 函数：</p>
      <code-block lang="kotlin">  
      db.query("select * from messages") { response, _ ->  
          Message(response.getString("id"), response.getString("text"))  
      }  
      </code-block>  
   </def>  
</deflist>

## 更新 MessageController 类 {id=update-the-messagecontroller-class}

更新 `MessageController.kt` 以使用新的 `MessageService` 类：

```kotlin
// MessageController.kt
package com.example.demo

import org.springframework.http.ResponseEntity
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RestController
import java.net.URI

@RestController
@RequestMapping("/")
class MessageController(private val service: MessageService) {
    @GetMapping
    fun listMessages() = service.findMessages()

    @PostMapping
    fun post(@RequestBody message: Message): ResponseEntity<Message> {
        val savedMessage = service.save(message)
        return ResponseEntity.created(URI("/${savedMessage.id}")).body(savedMessage)
    }
}
```

<deflist collapsible="true">  
   <def title="@PostMapping 注解">  
      <p>为处理 HTTP POST 请求的方法添加 <code>@PostMapping</code> 注解，再为方法参数添加 <code>@RequestBody</code> 注解。由于应用的类路径中已经包含 Jackson 库，Spring 会自动将 HTTP 请求体中的 JSON 转换为对象。</p>
   </def>  
   <def title="ResponseEntity">  
      <p><code>ResponseEntity</code> 表示完整的 HTTP 响应，包括状态码、响应头和响应体。</p>
      <p><code>created()</code> 方法将响应状态码设为 201，并用 <code>Location</code> 响应头指明新建资源的地址。</p>
   </def>  
</deflist>  

## 更新 MessageService 类 {id=update-the-messageservice-class}

`Message` 类的 `id` 属性被声明为可空字符串：

```kotlin
data class Message(val id: String?, val text: String)
```

但是，数据库中的 `id` 不能为 `null`，因此需要处理这种情况。

更新 `MessageService.kt` 中的代码，使应用在保存消息时为值为 `null` 的 `id` 生成新值：

```kotlin
// MessageService.kt
package com.example.demo

import org.springframework.stereotype.Service
import org.springframework.jdbc.core.JdbcTemplate
import java.util.UUID

@Service
class MessageService(private val db: JdbcTemplate) {
    fun findMessages(): List<Message> = db.query("select * from messages") { response, _ ->
        Message(response.getString("id"), response.getString("text"))
    }

    fun save(message: Message): Message {
        val id = message.id ?: UUID.randomUUID().toString() // Generate new id if it is null
        db.update(
            "insert into messages values ( ?, ? )",
            id, message.text
        )
        return message.copy(id = id) // Return a copy of the message with the new id
    }
}
```

<deflist collapsible="true">  
   <def title="Elvis 运算符 – ?:">
      <p>表达式 <code>message.id ?: UUID.randomUUID().toString()</code> 使用了 <a href="null-safety.md#elvis-operator">Elvis 运算符 <code>?:</code></a>。如果左侧的值不为 <code>null</code>，就直接返回该值。只有当左侧的值为 <code>null</code> 时，才会对右侧表达式求值并返回其结果。</p>
   </def>  
</deflist>  

至此，应用已具备访问数据库的能力。接下来配置数据源。

## 配置数据库 {id=configure-the-database}

在应用程序中配置数据库：

1. 在 `src/main/resources` 目录下创建 `schema.sql` 文件。该文件将存储数据库对象定义：

   ![创建数据库模式](create-database-schema.png){width=350}

2. 用以下代码更新 `src/main/resources/schema.sql` 文件：

   ```sql
   -- schema.sql
   CREATE TABLE IF NOT EXISTS messages (
   id       VARCHAR(60)  PRIMARY KEY,
   text     VARCHAR      NOT NULL
   );
   ```

   这会创建一个 `messages` 表，包含 `id` 和 `text` 两列。表结构与 `Message` 类的结构匹配。

3. 打开位于 `src/main/resources` 文件夹中的 `application.properties` 文件，并添加以下应用程序属性：

   ```none
   spring.application.name=demo
   spring.datasource.driver-class-name=org.h2.Driver
   spring.datasource.url=jdbc:h2:file:./data/testdb
   spring.datasource.username=name
   spring.datasource.password=password
   spring.sql.init.schema-locations=classpath:schema.sql
   spring.sql.init.mode=always
   ```

   这些设置启用 Spring Boot 应用程序的数据库连接。  
   请参阅 [Spring 文档](https://docs.spring.io/spring-boot/appendix/application-properties/index.html) 了解常见应用程序属性的完整列表。

## 通过 HTTP 请求将消息添加到数据库 {id=add-messages-to-database-via-http-request}

使用 HTTP 客户端可以向刚创建的端点发送请求。下面以 IntelliJ IDEA 内置的 HTTP 客户端为例：

1. 运行应用。启动后，就可以发送 POST 请求将消息存入数据库。

2. 在项目根目录创建 `requests.http` 文件，并添加以下 HTTP 请求：

   ```http request
   ### 发送 "Hello!"
   POST http://localhost:8080/
   Content-Type: application/json
   
   {
     "text": "Hello!"
   }
   
   ### 发送 "Bonjour!"
   
   POST http://localhost:8080/
   Content-Type: application/json
   
   {
     "text": "Bonjour!"
   }
   
   ### 发送 "Privet!"
   
   POST http://localhost:8080/
   Content-Type: application/json
   
   {
     "text": "Privet!"
   }
   
   ### 获取所有消息
   GET http://localhost:8080/
   ```

3. 执行所有 POST 请求。使用请求声明旁边的绿色 **Run** 图标来执行请求。  
   这些请求将文本消息写入数据库：

   ![执行 POST 请求](execute-post-requests.png){width=700}

4. 执行 GET 请求，并在 **Run** 工具窗口中查看结果：

   ![执行 GET 请求](execute-get-requests.png){width=700}

### 执行请求的另一种方式 {id=alternative-way-to-execute-requests collapsible="true"}

还可以使用其他 HTTP 客户端或 curl 命令行工具。例如，在终端中运行以下命令可以得到相同的结果：

```bash
curl -X POST --location "http://localhost:8080" -H "Content-Type: application/json" -d "{ \"text\": \"Hello!\" }"

curl -X POST --location "http://localhost:8080" -H "Content-Type: application/json" -d "{ \"text\": \"Bonjour!\" }"

curl -X POST --location "http://localhost:8080" -H "Content-Type: application/json" -d "{ \"text\": \"Privet!\" }"

curl -X GET --location "http://localhost:8080"
```

## 按 ID 查询消息 {id=retrieve-messages-by-id}

接下来扩展应用功能，让它可以按 ID 查询单条消息。

1. 在 `MessageService` 类中添加 `findMessageById(id: String)` 函数，按 ID 查询单条消息：

    ```kotlin
    // MessageService.kt
    package com.example.demo

    import org.springframework.stereotype.Service
    import org.springframework.jdbc.core.JdbcTemplate
    import org.springframework.jdbc.core.query
    import java.util.*
    
    @Service
    class MessageService(private val db: JdbcTemplate) {
        fun findMessages(): List<Message> = db.query("select * from messages") { response, _ ->
            Message(response.getString("id"), response.getString("text"))
        }
    
        fun findMessageById(id: String): Message? = db.query("select * from messages where id = ?", id) { response, _ ->
            Message(response.getString("id"), response.getString("text"))
        }.singleOrNull()
    
        fun save(message: Message): Message {
            val id = message.id ?: UUID.randomUUID().toString() // 如果 id 为 null，则生成新 id
            db.update(
                "insert into messages values ( ?, ? )",
                id, message.text
            )
            return message.copy(id = id) // 返回带有新 id 的消息副本
        }
    }
    ```
<deflist collapsible="true">
    <def title="可变参数在参数列表中的位置">
        <p><code>query()</code> 函数接收三个实参：</p>
        <list>
            <li>需要传入参数才能执行的 SQL 查询字符串。</li>
            <li>字符串类型的查询参数 <code>id</code>。</li>
            <li>通过 Lambda 表达式实现的 <code>RowMapper</code> 实例。</li>
        </list>
        <p><code>query()</code> 函数的第二个形参是<i>可变参数</i>（<code>vararg</code>）。在 Kotlin 中，可变参数不必位于参数列表的末尾。</p>
    </def>
    <def title="singleOrNull() 函数">
       <p>当查询结果恰好包含一个元素时，<a href="https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/single-or-null.html"><code>singleOrNull()</code></a> 函数返回该元素。如果结果为空或包含多个元素，则返回 <code>null</code>。</p>
    </def>
   </deflist>
   > 这里用于按 ID 查询消息的 `.query()` 是 Spring 框架提供的 [Kotlin 扩展函数](extensions.md#extension-functions)，需要像上面的代码那样添加 `import org.springframework.jdbc.core.query`。
   >
   {style="warning"}

2. 在 `MessageController` 类中添加接收 `id` 参数的 `getMessage()` 函数：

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
            // 如果消息为 null（未找到），则设置响应代码为 404
            this?.let { ResponseEntity.ok(it) } ?: ResponseEntity.notFound().build() 
    }
    ```

    <deflist collapsible="true">
    <def title="从请求路径中提取值">
       <p>新函数使用了 <code>@GetMapping(&quot;/{id}&quot;)</code> 注解，因此 Spring 会从请求路径中提取消息的 <code>id</code>。为函数参数添加 <code>@PathVariable</code> 注解，告诉 Spring 将提取出的值传给这个参数。新函数随后调用 <code>MessageService</code>，按 ID 获取单条消息。</p>
    </def>
    <def title="带可空接收者的扩展函数">
         <p>扩展函数的接收者类型可以为空。接收者为 <code>null</code> 时，<code>this</code> 也为 <code>null</code>。因此，定义带有可空接收者的扩展函数时，建议在函数体内检查 <code>this == null</code>。</p>
         <p>也可以像上面的 <code>toResponseEntity()</code> 函数那样，使用安全调用运算符（<code>?.</code>）检查空值：</p>
         <code-block lang="kotlin">
         this?.let { ResponseEntity.ok(it) }
         </code-block>
      </def>
      <def title="ResponseEntity">
         <p><code>ResponseEntity</code> 封装了 HTTP 响应的状态码、响应头和响应体。你可以用它自定义要返回给客户端的响应。</p>
      </def>
   </deflist>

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

data class Message(val id: String?, val text: String)
```
{initial-collapse-state="collapsed" collapsible="true"}

```kotlin
// MessageService.kt
package com.example.demo

import org.springframework.stereotype.Service
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.jdbc.core.query
import java.util.*

@Service
class MessageService(private val db: JdbcTemplate) {
    fun findMessages(): List<Message> = db.query("select * from messages") { response, _ ->
        Message(response.getString("id"), response.getString("text"))
    }

    fun findMessageById(id: String): Message? = db.query("select * from messages where id = ?", id) { response, _ ->
        Message(response.getString("id"), response.getString("text"))
    }.singleOrNull()

    fun save(message: Message): Message {
        val id = message.id ?: UUID.randomUUID().toString()
        db.update(
            "insert into messages values ( ?, ? )",
            id, message.text
        )
        return message.copy(id = id)
    }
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
        this?.let { ResponseEntity.ok(it) } ?: ResponseEntity.notFound().build()
}
```
{collapsible="true"}

## 运行应用程序 {id=run-the-application}

Spring 应用程序已经准备好运行：

1. 再次运行应用程序。

2. 打开 `requests.http` 文件并添加新的 GET 请求：

    ```http request
    ### 通过 id 获取消息
    GET http://localhost:8080/id
    ```

3. 执行 GET 请求，从数据库中检索所有消息。

4. 在 **Run** 工具窗口中复制其中一个 id，并将其添加到请求中，如下所示：

    ```http request
    ### 通过 id 获取消息
    GET http://localhost:8080/f910aa7e-11ee-4215-93ed-1aeeac822707
    ```

    > 将示例中的 ID 替换为你实际复制的消息 ID。
    >
    {style="note"}

5. 执行 GET 请求并在 **Run** 工具窗口中查看结果：

   ![通过 id 检索消息](retrieve-message-by-its-id.png){width=700}

## 下一步 {id=next-step}

在最后一步，你将学习如何使用另一种常用的数据库访问方式，即 Spring Data。

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="jvm-spring-boot-add-data-class.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="jvm-spring-boot-using-crudrepository.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
