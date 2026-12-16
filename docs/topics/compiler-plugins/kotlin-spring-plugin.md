[//]: # (title: Kotlin-spring 编译器插件)

`kotlin-spring` 编译器插件为 Kotlin 项目配置 Spring 支持，在编译时自动将带有特定 Spring 注解的类及其成员设为 `open`。

此插件封装并预先配置了 [`all-open` 插件](all-open-plugin.md)，工作方式与之相同。如果类带有指定的 Spring 注解，它就会将类及其成员设为 `open`。同一个项目可以同时使用 `all-open` 和 `kotlin-spring`。

> 使用 [start.spring.io](https://start.spring.io/#!language=kotlin) 生成的项目模板默认启用 `kotlin-spring` 插件。
>
{style="note"}

## 支持的 Spring 注解 {id=supported-spring-annotations}

如果类带有以下任一 Spring 注解，插件就会将该类及其成员设为 `open`：
* [`@Component`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/stereotype/Component.html)
* [`@Async`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/scheduling/annotation/Async.html)
* [`@Transactional`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/annotation/Transactional.html)
* [`@Cacheable`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/cache/annotation/Cacheable.html)
* [`@SpringBootTest`](https://docs.spring.io/spring-boot/api/java/org/springframework/boot/test/context/SpringBootTest.html)

插件也支持元注解。带有 [`@Configuration`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/context/annotation/Configuration.html)、[`@Controller`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/stereotype/Controller.html)、[`@RestController`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/web/bind/annotation/RestController.html)、[`@Service`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/stereotype/Service.html) 或 [`@Repository`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/stereotype/Repository.html) 注解的类同样会变为 `open`，因为 Spring 使用 [`@Component`](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/stereotype/Component.html) 作为这些注解的元注解。

## 应用插件 {id=apply-the-plugin}

### Gradle

在 `build.gradle(.kts)` 文件的 `plugins {}` 代码块中添加 `kotlin-spring` 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("jvm") version "%springBootSupportedKotlinVersion%"  // The version of Kotlin to use
    kotlin("plugin.spring") version "%springBootSupportedKotlinVersion%" // The Kotlin Spring plugin
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.jvm" version "%springBootSupportedKotlinVersion%"
    id "org.jetbrains.kotlin.plugin.spring" version "%springBootSupportedKotlinVersion%"
}
```

</tab>
</tabs>

### Maven

在 Maven 中，`kotlin-maven-allopen` 插件提供对 `kotlin-spring` 的支持。请将其添加到 `pom.xml` 文件中：

```xml
<properties>
    <kotlin.version>%springBootSupportedKotlinVersion%</kotlin.version>
</properties>

<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    <artifactId>kotlin-maven-plugin</artifactId>
    <version>${kotlin.version}</version>
    <configuration>
        <args>
            <arg>-Xjsr305=strict</arg>
        </args>
        <compilerPlugins>
            <plugin>spring</plugin>
        </compilerPlugins>
    </configuration>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-allopen</artifactId>
            <version>${kotlin.version}</version>
        </dependency>
    </dependencies>
</plugin>
```

## 使用 `kotlin-spring` 插件 {id=use-the-kotlin-spring-plugin}

应用插件后，编译器会在编译时将带有常用 Spring 注解的类视为 `open`。编写这些类时无需添加 `open` 关键字：

```kotlin
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestMapping
import org.springframework.web.bind.annotation.RestController

@RestController
@RequestMapping("/")
class MessageController {
    // This class and all its members are open
    @GetMapping
    fun listMessages() = listOf(
        Message("1", "Hello!"),
        Message("2", "Bonjour!"),
        Message("3", "Privet!"),
    )
}
```

## 下一步 {id=what-s-next}

* 如果 JPA 实体需要无参构造函数，可以使用 [`kotlin-jpa` 插件](kotlin-jpa-plugin.md)。它会为 `no-arg` 插件配置 `@Entity`、`@Embeddable` 和 `@MappedSuperclass` 等 JPA 注解。
* 跟随 [Spring Boot 与 Kotlin 入门](jvm-get-started-spring-boot.md)教程创建你的第一个 Spring Boot 应用。