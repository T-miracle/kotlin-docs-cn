[//]: # (title: Javadoc)
<primary-label ref="alpha"/>

> 本指南适用于 Dokka Gradle 插件（DGP）的 v2 模式。DGP 已停止支持 v1 模式。
> 如需从 v1 模式升级到 v2 模式，请参阅[迁移指南](dokka-migration.md)。
>
{style="note"}

Dokka 的 Javadoc 输出格式在外观上接近 Java 的 [Javadoc HTML 格式](https://docs.oracle.com/en/java/javase/19/docs/api/index.html)。

这种格式尽量还原 Javadoc 工具生成的 HTML 页面的视觉效果，但采用了独立的实现，细节可能有所不同。

![Javadoc 输出格式示例](javadoc-format-example.png){width=706}

所有 Kotlin 代码和签名都按 Java 调用方看到的形式呈现。这项功能由 [Kotlin as Java 插件](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-kotlin-as-java)提供。选择 Javadoc 输出格式后，Dokka 默认会加载并应用这个随附的插件。

Javadoc 输出格式本身也通过 [Dokka 插件](dokka-plugins.md)实现。这个开源插件由 Dokka 团队维护，你可以在 [GitHub](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-javadoc) 上查看源码。

## 生成 Javadoc 文档 {id=generate-javadoc-documentation}

> 对于多项目构建和 Kotlin Multiplatform 项目，Dokka 不支持 Javadoc 输出格式。
>
{style="tip"}

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

[Dokka Gradle 插件](dokka-gradle.md)自带 Javadoc 输出格式支持。请在项目 `build.gradle.kts` 文件的 `plugins {}` 块中通过相应的插件 ID 应用插件。

```kotlin
plugins {
    id("org.jetbrains.dokka-javadoc") version "%dokkaVersion%"
}
```

应用插件后，可以运行以下任务。

* `dokkaGenerate` 会[根据已应用的插件生成所有可用格式的文档](dokka-gradle.md#configure-documentation-output-format)。
* `dokkaGeneratePublicationJavadoc` 只生成 Javadoc 格式的文档。

也可以单独生成 `javadoc.jar` 文件。详见[构建 `javadoc.jar`](dokka-gradle.md#build-javadoc-jar)。

</tab>
<tab title="Maven" group-key="groovy">

[Dokka Maven 插件](dokka-maven.md)内置了对 Javadoc 输出格式的支持。你可以运行以下目标来生成文档。

| **目标** | **说明** |
|---|---|
| `dokka:javadoc` | 生成 Javadoc 格式的文档。 |
| `dokka:javadocJar` | 生成包含 Javadoc 格式文档的 `javadoc.jar` 文件。 |

</tab>
<tab title="CLI" group-key="cli">

由于 Javadoc 输出格式由 [Dokka 插件](dokka-plugins.md#apply-dokka-plugins)提供，你需要[下载该插件的 JAR 文件](https://repo1.maven.org/maven2/org/jetbrains/dokka/javadoc-plugin/%dokkaVersion%/javadoc-plugin-%dokkaVersion%.jar)。

这种输出格式还依赖以下两个组件，请另外提供它们的 JAR 文件。

* [kotlin-as-java 插件](https://repo1.maven.org/maven2/org/jetbrains/dokka/kotlin-as-java-plugin/%dokkaVersion%/kotlin-as-java-plugin-%dokkaVersion%.jar)
* [korte-jvm](https://repo1.maven.org/maven2/com/soywiz/korlibs/korte/korte-jvm/3.3.0/korte-jvm-3.3.0.jar)

使用[命令行选项](dokka-cli.md#run-with-command-line-options)：

```Bash
java -jar dokka-cli-%dokkaVersion%.jar \
     -pluginsClasspath "./dokka-base-%dokkaVersion%.jar;...;./javadoc-plugin-%dokkaVersion%.jar" \
     ...
```

使用 [JSON 配置](dokka-cli.md#run-with-json-configuration)：

```json
{
  ...
  "pluginsClasspath": [
    "./dokka-base-%dokkaVersion%.jar",
    "...",
    "./kotlin-as-java-plugin-%dokkaVersion%.jar",
    "./korte-jvm-3.3.0.jar",
    "./javadoc-plugin-%dokkaVersion%.jar"
  ],
  ...
}
```

详见命令行运行器文档中的[其他输出格式](dokka-cli.md#other-output-formats)。

</tab>
</tabs>
