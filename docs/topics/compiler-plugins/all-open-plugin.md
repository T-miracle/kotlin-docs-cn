[//]: # (title: All-open 编译器插件)

在 Kotlin 中，类及其成员默认为 `final`。依赖子类化和运行时代理的框架或库通常要求类为 `open`，因此可能遇到问题。

使用 `all-open` 编译器插件，可以在编译时将类及其成员设为 `open`，无需显式添加 `open` 关键字。只需创建一个注解，将其添加到插件选项，然后用该注解标记要开放的类：

```kotlin
@YourAnnotation
class MyService {
    // This class and all its members are open now
    fun doWork() { /* ... */ }
}
```

只要类本身或任一父类带有配置中指定的注解，该类及其成员就会变为 `open`。

> 使用 Kotlin 开发 Spring 应用时，可以使用 [`kotlin-spring` 编译器插件](kotlin-spring-plugin.md)。它会将带有相应 Spring 注解的类及其成员设为 `open`。
>
{style="note"}

## 声明注解 {id=declare-an-annotation}

`all-open` 插件只处理带有已在插件配置中注册的注解的类。因此，启用插件前，请先声明一个注解，用来标记要开放的类。例如，声明 `AllOpenMarker`：

```kotlin
package com.example

annotation class AllOpenMarker
```

## 应用插件 {id=apply-the-plugin}

### Gradle

要启用插件，请将其添加到 `build.gradle(.kts)` 文件的 `plugins {}` 代码块中：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
plugins {
    kotlin("jvm") version "%kotlinVersion%"
    kotlin("plugin.allopen") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
plugins {
    id "org.jetbrains.kotlin.jvm" version "%kotlinVersion%"
    id "org.jetbrains.kotlin.plugin.allopen" version "%kotlinVersion%"
}
```

</tab>
</tabs>

然后指定先前声明的注解（例如 `com.example.AllOpenMarker`），或者列出一组能使类变为 `open` 的注解：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
allOpen {
    annotation("com.example.AllOpenMarker")
    // You can specify multiple annotations:
    // annotations("com.example.AllOpenMarker", "com.anotherPackage.OtherAnnotation")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
allOpen {
    annotation("com.example.AllOpenMarker")
    // You can specify multiple annotations:
    // annotations("com.example.AllOpenMarker", "com.anotherPackage.OtherAnnotation")
}
```

</tab>
</tabs>

### Maven

在 `pom.xml` 文件中添加该插件：

```xml
<properties>
    <kotlin.version>%kotlinVersion%</kotlin.version>
</properties>

<plugin>
    <artifactId>kotlin-maven-plugin</artifactId>
    <groupId>org.jetbrains.kotlin</groupId>
    <version>${kotlin.version}</version>

    <configuration>
        <compilerPlugins>
            <plugin>all-open</plugin>
        </compilerPlugins>

        <pluginOptions>
            <!-- Add multiple lines for multiple annotations -->
            <option>all-open:annotation=com.example.AllOpenMarker</option>
            <option>all-open:annotation=com.anotherPackage.OtherAnnotation</option>
        </pluginOptions>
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

## 使用 `all-open` 插件 {id=use-the-all-open-plugin}

如果类本身或任一父类带有你创建的 `com.example.AllOpenMarker` 注解，该类及其所有成员都会变为 `open`：

```kotlin
package com.example

@AllOpenMarker
class TestClass {
    // This class and all its members are open
}
```

此插件也支持元注解。如果用 `@AllOpenMarker` 标记另一个注解，则带有该注解的所有类及其成员都会变为 `open`：

```kotlin
package com.example

// An annotation marked with a previously created annotation
@AllOpenMarker
annotation class AnotherAllOpenMarker

@AllOpenMarker
class NewClass {
    // This class and all its members are open
}

@AnotherAllOpenMarker
class AnotherClass {
    // This class and all its members are open as well
}
```

<!--
## 命令行编译器 {id=command-line-compiler}

Kotlin 编译器的二进制发行包中包含 `all-open` 编译器插件的 JAR 文件。可以通过 `kotlinc` 的 `-Xplugin` 选项指定 JAR 文件的路径来加载插件：

```bash
-Xplugin=$KOTLIN_HOME/lib/allopen-compiler-plugin.jar
```

可以使用插件的 `annotation` 选项直接指定 `all-open` 要处理的注解，也可以启用_预设_：

```bash
# The plugin option format is: "-P plugin:<plugin id>:<key>=<value>".
# Options can be repeated.

-P plugin:org.jetbrains.kotlin.allopen:annotation=com.my.Annotation
-P plugin:org.jetbrains.kotlin.allopen:preset=spring
```

`all-open` 插件提供三种预设：`spring`、`micronaut` 和 `quarkus`。
-->

## 下一步 {id=what-s-next}

* 开发 Spring 应用时，可以使用预先配置好的 [`kotlin-spring` 封装插件](kotlin-spring-plugin.md)，将带有 Spring 注解的类设为 `open`。
* 对于 JPA 实体，可以使用 [`kotlin-jpa` 插件](kotlin-jpa-plugin.md)将实体类设为 `open` 并为其生成无参构造函数。
* 查看 [`all-open` 编译器插件](https://github.com/JetBrains/kotlin/tree/master/plugins/allopen)的源码。