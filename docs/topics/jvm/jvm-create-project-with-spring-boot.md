[//]: # (title: 使用 Kotlin 创建 Spring Boot 项目)

<web-summary>在 IntelliJ IDEA 中使用 Kotlin 创建 Spring Boot 应用。</web-summary>

本教程的第一部分介绍如何在 IntelliJ IDEA 的项目向导中使用 Gradle 创建 Spring Boot 项目。

> 如果你使用 Maven，也可以按照相同的步骤完成本教程。
> 
{style="note"}

### 开始之前 {id=before-you-start}

下载并安装最新版本的 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)，并使用 Ultimate 订阅。

> 如果没有订阅 IntelliJ IDEA Ultimate，或者使用其他 IDE，也可以通过 [Spring Initializr](https://start.spring.io/#!language=kotlin&type=gradle-project-kotlin) 网站生成 Spring Boot 项目。
> 
{style="tip"}

### 创建一个 Spring Boot 项目 {id=create-a-spring-boot-project}

通过 IntelliJ IDEA 的项目向导创建一个使用 Kotlin 的 Spring Boot 项目：

1. 在 IntelliJ IDEA 中，依次选择 **File** | **New** | **Project**。
2. 在左侧面板的 **Generators** 部分选择 **Spring Boot**。
3. 在 **New Project** 窗口中指定以下字段和选项：
   
   * **Name**: demo
   * **Language**: Kotlin
   * **Type**: Gradle - Kotlin

     > 该选项指定构建系统和 DSL。
     >
     {style="tip"}

   * **Package name**: com.example.demo
   * **JDK**: Java JDK

     > 本教程使用 **Amazon Corretto version 23**。
     > 如果尚未安装 JDK，可以从下拉列表中下载。
     >
     {style="note"}
   
   * **Java**: 17
   
     > 如果尚未安装 Java 17，可以在 JDK 下拉列表中下载。
     >
     {style="tip"}

   ![创建 Spring Boot 项目](create-spring-boot-project.png){width=700}

4. 确保已填写所有字段，然后单击 **Next**。

5. 选择本教程所需的以下依赖项：

   * **Web | Spring Web**
   * **SQL | Spring Data JDBC**
   * **SQL | H2 Database**

   ![设置 Spring Boot 项目](set-up-spring-boot-project.png){width=700}

6. 单击 **Create** 以生成并设置项目。

   > IDE 将生成并打开一个新项目。下载和导入项目依赖项可能需要一些时间。
   >
   {style="tip"}

7. 完成后，在 **Project** 视图中可以看到以下结构：

   ![Spring Boot 项目视图](spring-boot-project-view.png){width=400}

   生成的 Gradle 项目符合 Maven 的标准目录布局：
   * 应用的包和类位于 `src/main/kotlin` 目录下。
   * 应用的入口是 `DemoApplication.kt` 文件中的 `main()` 函数。

### 了解项目的 Gradle 构建文件 {id=explore-the-project-gradle-build-file collapsible="true"}

打开 `build.gradle.kts` 文件。这是使用 Kotlin DSL 编写的 Gradle 构建脚本，其中列出了应用所需的依赖项。

除了 Spring Boot 的标准配置，Gradle 文件还引入了 Kotlin 所需的依赖项和插件，包括 [`kotlin-spring` Gradle 插件](kotlin-spring-plugin.md)，即 `kotlin("plugin.spring")`。

以下是完整的脚本，并对其各部分及依赖项进行了解释：

```kotlin
// build.gradle.kts
plugins {
    kotlin("jvm") version "%springBootSupportedKotlinVersion%" // 要使用的 Kotlin 版本
    kotlin("plugin.spring") version "%springBootSupportedKotlinVersion%" // Kotlin Spring 插件
    id("org.springframework.boot") version "%springBootVersion%"
    id("io.spring.dependency-management") version "1.1.7"
}

group = "com.example"
version = "0.0.1-SNAPSHOT"

java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(17)
    }
}

repositories {
    mavenCentral() // Maven 中央仓库
}

dependencies {
    implementation("org.springframework.boot:spring-boot-h2console")
    implementation("org.springframework.boot:spring-boot-starter-data-jdbc")
    implementation("org.springframework.boot:spring-boot-starter-webmvc")
    implementation("org.jetbrains.kotlin:kotlin-reflect") // Kotlin reflection library, required for working with Spring
    implementation("tools.jackson.module:jackson-module-kotlin") // Jackson extensions for Kotlin for working with JSON
    runtimeOnly("com.h2database:h2")
    testImplementation("org.springframework.boot:spring-boot-starter-data-jdbc-test")
    testImplementation("org.springframework.boot:spring-boot-starter-webmvc-test")
    testImplementation("org.jetbrains.kotlin:kotlin-test-junit5")
    testRuntimeOnly("org.junit.platform:junit-platform-launcher")
}

kotlin {
    compilerOptions {
        freeCompilerArgs.addAll("-Xjsr305=strict", "-Xannotation-default-target=param-property") // `-Xjsr305=strict` enables the strict mode for JSR-305 annotations
    }
}

tasks.withType<Test> {
    useJUnitPlatform() // 使用 JUnit 平台进行测试
}
```

这个 Gradle 构建文件包含以下 Kotlin 相关配置：

1. 在 `plugins` 块中，有两个 Kotlin 插件：

   * `kotlin("jvm")` 指定项目使用的 Kotlin 版本。
   * `kotlin("plugin.spring")` 是 Kotlin Spring 编译器插件，用于为带有特定注解的 Kotlin 类及其成员添加 `open` 修饰符，使它们兼容 Spring 框架。

2. 在 `dependencies` 块中，列出了几个与 Kotlin 相关的模块：

   * `tools.jackson.module:jackson-module-kotlin` 模块支持对 Kotlin 类和数据类进行序列化与反序列化。
   * `org.jetbrains.kotlin:kotlin-reflect` 是 Kotlin 反射库，为[反射功能](reflection.md)提供完整支持。

3. 在依赖项之后是 `kotlin` 插件配置块。你可以在这里向编译器传入额外参数，启用或禁用各种语言特性。

有关 Kotlin 编译器选项的更多信息，请参阅[](gradle-compiler-options.md)。

### 了解生成的 Spring Boot 应用 {id=explore-the-generated-spring-boot-application}

打开 `DemoApplication.kt` 文件：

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

<deflist collapsible="true">
   <def title="声明类 – class DemoApplication">
      <p>包声明和导入语句之后是第一个类声明 <code>class DemoApplication</code>。</p>
      <p>在 Kotlin 中，如果类没有声明任何成员（属性或函数），就可以省略类体（<code>{}</code>）。</p>
   </def>
   <def title="@SpringBootApplication 注解">
      <p><a href="https://docs.spring.io/spring-boot/reference/using/using-the-springbootapplication-annotation.html#using.using-the-springbootapplication-annotation"><code>@SpringBootApplication</code> 注解</a> 是 Spring Boot 应用程序中的便捷注解。
      它启用 Spring Boot 的 <a href="https://docs.spring.io/spring-boot/reference/using/auto-configuration.html#using.auto-configuration">自动配置</a>、<a href="https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/ComponentScan.html">组件扫描</a>，并能够在“应用程序类”中定义额外的配置。</p>
   </def>
   <def title="程序入口点 – main()">
      <p><a href="basic-syntax.md#program-entry-point"><code>main()</code></a> 函数是程序的入口点。</p>
      <p>它在 <code>DemoApplication</code> 类之外声明，是一个<a href="functions.md#function-scope">顶层函数</a>。<code>main()</code> 调用 Spring 的 <code>runApplication(*args)</code> 函数来启动应用。</p>
   </def>
   <def title="可变参数 – args: Array&lt;String&gt;">
      <p>查看 <code>runApplication()</code> 的声明，可以看到参数 <code>vararg args: String</code> 使用了 <a href="functions.md#可变参数数量varargs"><code>vararg</code> 修饰符</a>。这意味着调用该函数时可以传入任意数量的 <code>String</code> 类型的实参。</p>
   </def>
   <def title="展开运算符 – (*args)">
      <p>传给 <code>main()</code> 函数的参数 <code>args</code> 是一个字符串数组。要把数组中的元素逐个传给函数，请在数组名前加上展开运算符，即星号 <code>*</code>。</p>
   </def>
</deflist>


### 创建控制器 {id=create-a-controller}

应用现在已经可以运行。接下来先为它添加一些业务逻辑。

在 Spring 应用中，控制器负责处理 Web 请求。在 `DemoApplication.kt` 所在的包中新建 `MessageController.kt` 文件，并在其中声明 `MessageController` 类：

```kotlin
// MessageController.kt
package com.example.demo

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class MessageController {
    @GetMapping("/")
    fun index(@RequestParam("name") name: String) = "Hello, $name!"
}
```

<deflist collapsible="true">
   <def title="@RestController 注解">
      <p>为 <code>MessageController</code> 添加 <code>@RestController</code> 注解，告诉 Spring 这是一个 REST 控制器。</p>
      <p>这个类与 <code>DemoApplication</code> 位于同一个包中，因此 Spring 扫描组件时可以通过该注解识别它。</p>
   </def>
   <def title="@GetMapping 注解">
      <p><code>@GetMapping</code> 将 HTTP GET 请求映射到 REST 控制器中的相应函数：</p>
      <code-block lang="kotlin">
      @GetMapping("/")
      fun index(@RequestParam("name") name: String) = "Hello, $name!"
      </code-block>
   </def>
   <def title="@RequestParam 注解">
      <p>函数参数 <code>name</code> 被 <code>@RequestParam</code> 注解标记。这个注解表示方法参数应该绑定到 Web 请求的参数。</p>
      <p>因此，如果访问应用的根路径并提供名为 <code>name</code> 的请求参数，例如 <code>/?name=&lt;your-value&gt;</code>，Spring 就会将该参数值传给 <code>index()</code> 函数。</p>
   </def>
   <def title="单表达式函数 – index()">
      <p>由于 <code>index()</code> 的函数体只有一个表达式，可以将它声明为<a href="functions.md#single-expression-functions">单表达式函数</a>。</p>
      <p>这样就可以省略花括号，直接将函数体写在等号 <code>=</code> 后。</p>
   </def>
   <def title="函数返回类型的类型推断">
      <p><code>index()</code> 没有显式声明返回类型。编译器会根据等号 <code>=</code> 右侧表达式的类型推断返回类型。</p>
      <p><code>Hello, $name!</code> 表达式的类型是 <code>String</code>，因此函数的返回类型也是 <code>String</code>。</p>
   </def>
   <def title="字符串模板 – $name">
      <p><code>Hello, $name!</code> 表达式在 Kotlin 中称为 <a href="strings.md#string-templates"><i>字符串模板</i></a>。</p>
      <p>字符串模板是包含嵌入式表达式的字符串字面量。</p>
      <p>使用字符串模板可以省去手动拼接字符串的步骤。</p>
   </def>
</deflist>

## 运行应用程序 {id=run-the-application}

Spring 应用程序现在已经准备好运行：

1. 打开 `DemoApplication.kt` 文件，点击 `main()` 函数旁编辑器边栏中的绿色 **Run** 图标：

    ![运行 Spring Boot 应用](run-spring-boot-application.png){width=700}

   > 也可以在终端中运行 `./gradlew bootRun` 命令。
    >
    {style="tip"}

   这会在你的计算机上启动本地服务器。

2. 一旦应用程序启动，打开以下 URL：

    ```text
    http://localhost:8080?name=John
    ```

   你应该会看到响应内容为 `Hello, John!`：

   ![Spring 应用的响应](spring-application-response.png){width=700}

## 下一步 {id=next-step}

教程的下一部分将介绍 Kotlin 数据类，以及如何在应用中使用它们。

<list id="tour-nav">
  <li>
    <a as="button" href="jvm-spring-boot-add-data-class.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
