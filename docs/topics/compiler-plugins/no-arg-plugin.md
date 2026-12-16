[//]: # (title: No-arg 编译器插件)

`no-arg` 编译器插件为带有指定注解的类生成无参构造函数。

生成的构造函数带有级别为 `HIDDEN` 的 `@Deprecated` 注解，因此可以从 Java 调用，但不能从 Kotlin 调用。框架可以通过反射调用它。

例如，这样一来，使用 Java 持久化 API（JPA）的框架就能实例化没有声明无参构造函数的 Kotlin 类。

> 使用 Kotlin 编写 JPA 实体时，可以使用 [`kotlin-jpa` 编译器插件](kotlin-jpa-plugin.md)。它会自动指定 `@Entity`、`@Embeddable` 和 `@MappedSuperclass` 等 JPA 注解。
>
{style="note"}

## 声明注解 {id=declare-an-annotation}

`no-arg` 插件只处理带有已在插件配置中注册的注解的类。因此，启用插件前，请先声明一个注解，用来标记需要无参构造函数的类。例如，声明 `NoArgAnnotation`：

```kotlin
package com.example

annotation class NoArgAnnotation
```

## 应用插件 {id=apply-the-plugin}

### Gradle

在 `build.gradle(.kts)` 文件的 `plugins {}` 代码块中添加 `no-arg` 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("jvm") version "%kotlinVersion%"  // The version of Kotlin to use
    kotlin("plugin.noarg") version "%kotlinVersion%" // The Kotlin no-arg plugin
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.jvm" version "%kotlinVersion%"
    id "org.jetbrains.kotlin.plugin.noarg" version "%kotlinVersion%"
}
```

</tab>
</tabs>

然后指定先前声明的注解（例如 `com.example.NoArgAnnotation`），为带有该注解的类生成无参构造函数：

```groovy
noArg {
    annotation("com.example.NoArgAnnotation")
}
```

如果希望生成的构造函数执行类的初始化逻辑，请启用 `invokeInitializers` 选项。此选项默认关闭：

```groovy
noArg {
    invokeInitializers = true
}
```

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
            <plugin>no-arg</plugin>
        </compilerPlugins>

        <pluginOptions>
            <option>no-arg:annotation=com.example.NoArgAnnotation</option>
            <!-- Call instance initializers in the generated constructor -->
            <!-- <option>no-arg:invokeInitializers=true</option> -->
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

## 使用 `no-arg` 插件 {id=use-the-no-arg-plugin}

应用插件后，编译器会在编译时为带有已注册注解的类生成无参构造函数，无需手动声明：

```kotlin
package com.example

// The no-arg plugin generates a zero-argument constructor for this class
@NoArgAnnotation
class MyEntity(val id: Int)
```

<!--
## 命令行编译器 {id=command-line-compiler}

将插件的 JAR 文件加入编译器插件类路径，并指定注解或预设：

```bash
-Xplugin=$KOTLIN_HOME/lib/noarg-compiler-plugin.jar
-P plugin:org.jetbrains.kotlin.noarg:annotation=com.my.Annotation
-P plugin:org.jetbrains.kotlin.noarg:preset=jpa
```
-->

## 下一步 {id=what-s-next}

* 对于 JPA 实体，可以使用 [`kotlin-jpa` 插件](kotlin-jpa-plugin.md)。它会为 `no-arg` 和 `all-open` 插件配置 `@Entity`、`@Embeddable` 和 `@MappedSuperclass` 等 JPA 注解。
* 查看 [`no-arg` 编译器插件](https://github.com/JetBrains/kotlin/tree/master/plugins/noarg)的源码。