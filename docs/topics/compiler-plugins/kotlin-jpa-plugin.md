[//]: # (title: Kotlin-jpa 编译器插件)

`kotlin-jpa` 编译器插件为 Kotlin 项目配置 Java 持久化 API（JPA）支持。JPA 有两项要求与 Kotlin 的默认行为冲突：

* **无参构造函数**。JPA 通过反射实例化实体并填充数据（这一过程称为_水合_），这需要无参构造函数。Kotlin 类默认不一定提供无参构造函数。
* **类不能为 `final`**。JPA 提供程序会为实体创建代理子类以支持延迟加载，例如延迟加载 `@ManyToOne` 和 `@OneToOne` 关联。Kotlin 类及其成员默认为 `final`，这会阻止创建代理子类。如果实体类不是 `open`，延迟加载就无法生效。

`kotlin-jpa` 封装并预先配置了以下两个插件，分别满足上述要求：

* [`no-arg` 插件](no-arg-plugin.md)为带有 JPA 注解的类生成无参构造函数。
* [`all-open` 插件](all-open-plugin.md)将带有 JPA 注解的类及其成员设为 `open`。

生成的构造函数带有级别为 `HIDDEN` 的 `@Deprecated` 注解，因此可以从 Java 调用，但不能从 Kotlin 调用。JPA 可以通过反射调用它。

> 使用 [start.spring.io](https://start.spring.io/#!language=kotlin) 生成项目模板时，如果添加了 JPA 依赖项，默认就会启用 `kotlin-jpa` 插件。
>
{style="note"}

## 支持的 JPA 注解 {id=supported-jpa-annotations}

JPA 注解有两个包命名空间，分别是旧版的 `javax.persistence`（Java EE）和新版的 `jakarta.persistence`（从 Jakarta EE 9 开始引入，Spring Boot 3.x 及更高版本使用此命名空间）。`kotlin-jpa` 插件能识别这两个命名空间，并为底层的 `no-arg` 和 `all-open` 插件自动指定以下注解：

* `javax.persistence.Entity` 和 `jakarta.persistence.Entity`
* `javax.persistence.Embeddable` 和 `jakarta.persistence.Embeddable`
* `javax.persistence.MappedSuperclass` 和 `jakarta.persistence.MappedSuperclass`

请使用与框架版本匹配的命名空间中的注解。插件默认启用这两个命名空间，无需额外配置。

## 应用插件 {id=apply-the-plugin}

### Gradle

在 `build.gradle(.kts)` 文件的 `plugins {}` 代码块中添加 `kotlin-jpa` 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("jvm") version "%kotlinVersion%"  // The version of Kotlin to use
    kotlin("plugin.jpa") version "%kotlinVersion%" // The Kotlin JPA plugin
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.jvm" version "%kotlinVersion%"
    id "org.jetbrains.kotlin.plugin.jpa" version "%kotlinVersion%"
}
```

</tab>
</tabs>

### Maven

在 Maven 中，`kotlin-maven-noarg` 插件提供对 `kotlin-jpa` 的支持。请将其添加到 `pom.xml` 文件中：

```xml
<properties>
    <kotlin.version>%kotlinVersion%</kotlin.version>
</properties>

<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    <artifactId>kotlin-maven-plugin</artifactId>
    <version>${kotlin.version}</version>
    <configuration>
        <compilerPlugins>
            <plugin>jpa</plugin>
        </compilerPlugins>
    </configuration>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-noarg</artifactId>
            <version>${kotlin.version}</version>
        </dependency>
    </dependencies>
</plugin>
```

> 从 Kotlin 2.3.20 开始，`kotlin-maven-noarg` 隐式包含 `kotlin-maven-allopen`，无需再显式添加 `all-open` 依赖项。
>
{style="note"}

## 使用 `kotlin-jpa` 插件 {id=use-the-kotlin-jpa-plugin}

应用插件后，编译器会在编译时将带有常用 JPA 注解的类设为 `open`，并为其生成无参构造函数。可以像编写普通类一样编写实体，无需手动添加 `open` 关键字或声明无参构造函数。

以下示例使用 `jakarta.persistence` 命名空间。如果框架仍使用 Java EE，请改为从 `javax.persistence` 导入同名注解。插件支持这两种方式：

```kotlin
import jakarta.persistence.Entity
import jakarta.persistence.GeneratedValue
import jakarta.persistence.Id

@Entity
class Message(
    var text: String,
) {
    // The kotlin-jpa plugin makes this class open and generates a
    // zero-argument constructor that JPA uses to instantiate it
    @Id
    @GeneratedValue
    var id: Long? = null
}
```

## JPA 实体最佳实践 {id=best-practices-for-jpa-entities}

应用插件后，实体类会变为 `open` 并获得无参构造函数，但一些 Kotlin 惯用法仍与 JPA 提供程序管理实体的方式冲突。遵循以下建议可以避免常见问题：

* **使用普通类建模实体**。数据类（`data class`）通常使用只读的 `val` 属性，并根据主构造函数中的所有属性生成 `equals()`、`hashCode()` 和 `toString()`。对实体而言，这可能破坏代理机制，调用 `toString()` 或 `equals()` 还可能对延迟加载的关联触发额外查询。建议用普通类表示实体（插件会将其设为 `open`），用数据类表示数据传输对象（DTO）和查询结果。
* **将映射属性声明为 `var`**。JPA 在填充实体时需要设置字段，因此映射属性必须可变。
* **将自动生成的标识符声明为可空且可变的属性**。带有 `@GeneratedValue` 注解的标识符在实体持久化之前为 `null`，因此可声明为 `var id: Long? = null`。

  > Kotlin 中的基本类型不能使用 `lateinit`。
  >
  {style="note"}

* **仅根据标识符和类型实现 `equals()` 和 `hashCode()`**。这样可使其行为在实体的整个生命周期内保持稳定，也能避免加载延迟加载的字段。

有关这些问题的详细讨论，请参阅博客文章[如何避免使用 JPA 和 Kotlin 时的常见陷阱](https://blog.jetbrains.com/idea/2026/01/how-to-avoid-common-pitfalls-with-jpa-and-kotlin/)。

## 处理没有 JPA 注解的类 {id=cover-classes-without-jpa-annotations}

`kotlin-jpa` 插件只配置[受支持的 JPA 注解](#supported-jpa-annotations)。如果类没有 JPA 注解，但仍需要生成无参构造函数或将类设为 `open`，可以声明自己的注解并将其注册到底层的 `no-arg` 和 `all-open` 插件中：

1. 声明自己的注解：

   ```kotlin
   package com.example

   annotation class OpenNoArgAnnotation
   ```

2. 在构建文件中向底层插件注册该注解：

   <tabs group="build-script">
   <tab title="Gradle (Kotlin)" group-key="kotlin">

   在 `build.gradle.kts` 文件中，使用 `kotlin-jpa` 插件提供的 `noArg {}` 和 `allOpen {}` 代码块注册注解：

   ```kotlin
   plugins {
       kotlin("jvm") version "%kotlinVersion%"
       kotlin("plugin.jpa") version "%kotlinVersion%"
   }

   noArg {
       annotation("com.example.OpenNoArgAnnotation")
   }

   allOpen {
       annotation("com.example.OpenNoArgAnnotation")
   }
   ```

   </tab>
   <tab title="Gradle (Groovy)" group-key="groovy">

   在 `build.gradle` 文件中，使用 `kotlin-jpa` 插件提供的 `noArg {}` 和 `allOpen {}` 代码块注册注解：

   ```groovy
   plugins {
       id "org.jetbrains.kotlin.jvm" version "%kotlinVersion%"
       id "org.jetbrains.kotlin.plugin.jpa" version "%kotlinVersion%"
   }

   noArg {
       annotation("com.example.OpenNoArgAnnotation")
   }

   allOpen {
       annotation("com.example.OpenNoArgAnnotation")
   }
   ```

   </tab>
   <tab title="Maven" group-key="maven">

   在 `pom.xml` 文件中，向 `kotlin-maven-plugin` 配置添加 `no-arg:annotation` 和 `all-open:annotation` 选项：

   ```xml
   <properties>
       <kotlin.version>%kotlinVersion%</kotlin.version>
   </properties>

   <plugin>
       <groupId>org.jetbrains.kotlin</groupId>
       <artifactId>kotlin-maven-plugin</artifactId>
       <version>${kotlin.version}</version>
       <configuration>
           <compilerPlugins>
               <plugin>jpa</plugin>
           </compilerPlugins>

           <pluginOptions>
               <!-- Add multiple lines for multiple annotations -->
               <option>no-arg:annotation=com.example.OpenNoArgAnnotation</option>
               <option>all-open:annotation=com.example.OpenNoArgAnnotation</option>
           </pluginOptions>
       </configuration>
       <dependencies>
           <dependency>
               <groupId>org.jetbrains.kotlin</groupId>
               <artifactId>kotlin-maven-noarg</artifactId>
               <version>${kotlin.version}</version>
           </dependency>
       </dependencies>
   </plugin>
   ```

   </tab>
   </tabs>

3. 标记没有 JPA 注解的类：

   ```kotlin
   package com.example

   import jakarta.persistence.Entity
   import jakarta.persistence.GeneratedValue
   import jakarta.persistence.Id

   // Automatically covered by the kotlin-jpa plugin
   @Entity
   class Message(
       var text: String,
   ) {
       @Id
       @GeneratedValue
       var id: Long? = null
   }

   // The custom annotation makes the class open
   // and generates a zero-argument constructor
   @OpenNoArgAnnotation
   class MessageMetadata(
       var author: String,
   )
   ```

详情请参阅 [`no-arg`](no-arg-plugin.md) 和 [`all-open`](all-open-plugin.md)。

## 下一步 {id=what-s-next}

* 阅读介绍[如何避免常见实体映射问题](https://blog.jetbrains.com/idea/2026/01/how-to-avoid-common-pitfalls-with-jpa-and-kotlin/)的博客文章。
* 如果 Spring 应用要求类为 `open`，可以使用 [`kotlin-spring` 插件](kotlin-spring-plugin.md)。它会为 `all-open` 插件配置 `@Component`、`@Transactional` 和 `@Configuration` 等 Spring 注解。
* 跟随 [Spring Boot 与 Kotlin 入门](jvm-get-started-spring-boot.md)教程创建你的第一个 Spring Boot 应用。