[//]: # (title: 为 Spring Boot 项目添加数据类)

<web-summary>为 Spring Boot 项目添加 Kotlin 数据类。</web-summary>

在本节中，你将为应用添加功能，了解数据类等 Kotlin 语言特性。你需要修改 `MessageController` 类，让它返回包含序列化对象集合的 JSON 文档。

## 更新应用 {id=update-your-application}

1. 在 `DemoApplication.kt` 所在的包中新建 `Message.kt` 文件。
2. 在 `Message.kt` 文件中声明一个数据类，包含 `id` 和 `text` 两个属性：

    ```kotlin
    // Message.kt
    package com.example.demo
   
    data class Message(val id: String?, val text: String)
    ```  

   `Message` 类用于传输数据。控制器响应浏览器请求时，会将 `Message` 对象列表序列化为 JSON 文档。

   <deflist collapsible="true">  
       <def title="数据类 – data class Message">  
          <p>在 Kotlin 中，<a href="data-classes.md">数据类</a>主要用于存储数据。为类添加 <code>data</code> 关键字后，编译器会根据类的结构自动生成一些常用的成员函数。</p>
          <p>在这个例子中，<code>Message</code> 的主要用途是存储数据，因此将它声明为数据类。</p>
       </def>  
       <def title="val 和 var 属性">  
          <p>在 Kotlin 中，<a href="properties.md">类的属性</a>可以通过以下方式声明：</p>  
          <list>  
             <li><i>可变</i>，使用 <code>var</code> 关键字</li>  
             <li><i>只读</i>，使用 <code>val</code> 关键字</li>  
          </list>  
          <p><code>Message</code> 类通过 <code>val</code> 关键字声明了两个属性：<code>id</code> 和 <code>text</code>。  
          编译器会自动生成这两个属性的 getter 方法。  
          创建 <code>Message</code> 实例后，不能为这两个属性重新赋值。</p>
       </def>  
       <def title="可空类型 – String?">  
          <p>Kotlin 提供了<a href="null-safety.md#nullable-types-and-non-nullable-types">对可空类型的内置支持</a>。Kotlin 的类型系统区分了可以包含 <code>null</code> 的引用（<i>可空引用</i>）和不能包含 <code>null</code> 的引用（<i>非空引用</i>）。<br/>  
          例如，常规的 <code>String</code> 类型变量不能包含 <code>null</code>。如果需要允许 <code>null</code>，可以通过写作 <code>String?</code> 来声明一个可空字符串变量。</p>  
          <p>在本例中，<code>Message</code> 类的 <code>id</code> 属性被声明为可空类型。  
          因此，可以通过为 <code>id</code> 传递 <code>null</code> 值来创建 <code>Message</code> 类的实例：</p>  
          <code-block lang="kotlin">  
          Message(null, "Hello!")  
          </code-block>  
       </def>  
   </deflist>  
3. 在 `MessageController.kt` 文件中，用 `listMessages()` 函数替换 `index()` 函数，让它返回一个 `Message` 对象列表：

    ```kotlin
    // MessageController.kt
    package com.example.demo
   
    import org.springframework.web.bind.annotation.GetMapping
    import org.springframework.web.bind.annotation.RequestMapping
    import org.springframework.web.bind.annotation.RestController

    @RestController
    @RequestMapping("/")
    class MessageController {
        @GetMapping
        fun listMessages() = listOf(
            Message("1", "Hello!"),
            Message("2", "Bonjour!"),
            Message("3", "Privet!"),
        )
    }
    ```

    <deflist collapsible="true">
       <def title="集合 – listOf()">
          <p>Kotlin 标准库提供了几种基本集合类型的实现，包括集、列表和映射。<br/>每种集合类型都有<i>只读</i>和<i>可变</i>两种接口：</p>
          <list>
              <li><i>只读</i>集合提供访问集合元素的操作。</li>
              <li><i>可变</i>集合还提供添加、移除和更新元素等写操作。</li>
          </list>
          <p>Kotlin 标准库还提供了相应的工厂函数来创建这些集合的实例。</p>
          <p>本教程使用 <a href="https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/list-of.html"><code>listOf()</code></a> 函数创建一个 <code>Message</code> 对象列表。这个工厂函数返回<i>只读</i>列表，不能通过它添加或移除元素。<br/>
          如果需要对列表执行写操作，可以调用 <a href="https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/mutable-list-of.html"><code>mutableListOf()</code></a> 函数来创建一个可变列表实例。</p>
       </def>
       <def title="尾随逗号">
          <p><a href="coding-conventions.md#trailing-commas">尾随逗号</a>指的是一系列元素中最后一个元素后面的逗号：</p>
            <code-block lang="kotlin">
            Message("3", "Privet!"),
            </code-block>
          <p>Kotlin 允许使用尾随逗号，也可以省略它，两种写法都能正常工作。</p>
          <p>在上面的例子中，创建 <code>Message</code> 对象列表时，<code>listOf()</code> 的最后一个实参后面就加了尾随逗号。</p>
       </def>
    </deflist>

`MessageController` 的响应现在将是一个包含 `Message` 对象集合的 JSON 文档。

> 如果类路径中包含 Jackson 库，Spring 应用中的控制器默认会返回 JSON 响应。
> 你在 [`build.gradle.kts` 文件中指定了 `spring-boot-starter-webmvc` 依赖](jvm-create-project-with-spring-boot.md#explore-the-project-gradle-build-file)，因此也会获得 Jackson 这个_传递依赖_。
>
{style="note"}

以下是 `DemoApplication.kt`、`MessageController.kt` 和 `Message.kt` 文件的完整代码：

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
// MessageController.kt
package com.example.demo

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RestController

@RestController
@RequestMapping("/")
class MessageController {
    @GetMapping
    fun listMessages() = listOf(
        Message("1", "Hello!"),
        Message("2", "Bonjour!"),
        Message("3", "Privet!"),
    )
}
```
{initial-collapse-state="collapsed" collapsible="true"}

```kotlin
// Message.kt
package com.example.demo

data class Message(val id: String?, val text: String)
```
{collapsible="true"}

## 运行应用程序 {id=run-the-application}

Spring 应用程序已经准备好运行：

1. 再次运行应用程序。

2. 应用程序启动后，打开以下 URL：

    ```text
    http://localhost:8080
    ```

   浏览器中会显示一个包含消息集合的 JSON 页面：

   ![运行应用程序](messages-in-json-format.png){width=700}

## 下一步 {id=next-step}

在教程的下一部分，你将为项目添加并配置数据库，然后发送 HTTP 请求。

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="jvm-create-project-with-spring-boot.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="jvm-spring-boot-add-db-support.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
