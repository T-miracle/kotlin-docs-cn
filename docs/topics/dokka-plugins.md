[//]: # (title: Dokka 插件)

> 本指南适用于 Dokka Gradle 插件（DGP）的 v2 模式。DGP 已停止支持 v1 模式。
> 如需从 v1 模式升级到 v2 模式，请参阅[迁移指南](dokka-migration.md)。
>
{style="note"}

Dokka 从设计之初就注重易于扩展和灵活定制。对于尚未内置的功能或特定场景下的需求，社区可以通过开发插件来满足。

Dokka 插件可以支持其他编程语言的源码，也可以生成少见的输出格式。你可以添加对自定义 KDoc 标签或注解的支持，让 Dokka 渲染 KDoc 说明中使用的各种 DSL，重新设计文档页面以融入公司网站的视觉风格，或将 Dokka 与其他工具集成。

要了解如何创建 Dokka 插件，请参阅[开发者指南](https://kotlin.github.io/dokka/%dokkaVersion%/developer_guide/introduction/)。

## 应用 Dokka 插件 {id=apply-dokka-plugins}

Dokka 插件以独立构件的形式发布。只需将插件添加为依赖项，插件就会自动扩展 Dokka 的功能，无需额外操作。

> 使用相同扩展点或工作方式相近的插件可能会互相干扰，导致页面显示异常、行为不确定，甚至构建失败。不过，由于 Dokka 不会暴露可变的数据结构或对象，通常不会因此产生并发问题。
>
> 如果遇到这类问题，建议检查项目应用了哪些插件，以及各个插件的作用。
>
{style="note"}

下面以 [MathJax 插件](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-mathjax)为例，介绍如何在项目中应用插件。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
plugins {
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}

dependencies {
    dokkaPlugin("org.jetbrains.dokka:mathjax-plugin")
}
```

> * HTML 和 Javadoc 等内置插件会自动应用。你只需配置它们，无需声明对它们的依赖。
>
> * 为多模块项目（多项目构建）生成文档时，需要[在各子项目之间共享 Dokka 配置和插件](dokka-gradle.md#multi-project-configuration)。
>
{style="note"}

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.dokka' version '%dokkaVersion%'
}

dependencies {
    dokkaPlugin 'org.jetbrains.dokka:mathjax-plugin'
}
```

> 为[多项目构建](dokka-gradle.md#multi-project-configuration)生成文档时，需要[在各子项目之间共享 Dokka 配置和插件](dokka-gradle.md#multi-project-configuration)。
>
{style="note"}

</tab>
<tab title="Maven" group-key="mvn">

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    ...
    <configuration>
        <dokkaPlugins>
            <plugin>
                <groupId>org.jetbrains.dokka</groupId>
                <artifactId>mathjax-plugin</artifactId>
                <version>%dokkaVersion%</version>
            </plugin>
        </dokkaPlugins>
    </configuration>
</plugin>
```

</tab>
<tab title="CLI" group-key="cli">

如果通过[命令行选项](dokka-cli.md#run-with-command-line-options)配置 [CLI 运行器](dokka-cli.md)，请将 Dokka 插件的 `.jar` 文件路径传给 `-pluginsClasspath`。

```Shell
java -jar dokka-cli-%dokkaVersion%.jar \
     -pluginsClasspath "./dokka-base-%dokkaVersion%.jar;...;./mathjax-plugin-%dokkaVersion%.jar" \
     ...
```

如果使用 [JSON 配置](dokka-cli.md#run-with-json-configuration)，请在 `pluginsClasspath` 中指定 Dokka 插件。

```json
{
  ...
  "pluginsClasspath": [
    "./dokka-base-%dokkaVersion%.jar",
    "...",
    "./mathjax-plugin-%dokkaVersion%.jar"
  ],
  ...
}
```

</tab>
</tabs>

## 配置 Dokka 插件 {id=configure-dokka-plugins}

Dokka 插件可以提供自己的配置选项。要了解某个插件有哪些可用选项，请查阅该插件的文档。

下面的示例演示如何配置内置 HTML 插件。通过 `customAssets` 添加自定义图片，通过 `customStyleSheets` 添加自定义样式表，再通过 `footerMessage` 修改页脚文字。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

要以类型安全的方式配置 Dokka 插件，请使用 `dokka.pluginsConfiguration {}` 块。

```kotlin
dokka {
    pluginsConfiguration.html {
        customAssets.from("logo.png")
        customStyleSheets.from("styles.css")
        footerMessage.set("(c) Your Company")
    }
}
```

有关配置示例，请参阅 [Dokka 版本管理插件](https://github.com/Kotlin/dokka/tree/master/examples/gradle-v2/versioning-multimodule-example)。

你还可以通过[配置自定义插件](https://github.com/Kotlin/dokka/blob/v2.3.1/examples/gradle-v2/custom-dokka-plugin-example/demo-library/build.gradle.kts)扩展 Dokka 的功能，调整文档生成过程。

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
dokka {
    pluginsConfiguration {
        html {
            customAssets.from("logo.png")
            customStyleSheets.from("styles.css")
            footerMessage.set("(c) Your Company")
        }
    }
}
```

</tab>
<tab title="Maven" group-key="mvn">

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    ...
    <configuration>
        <pluginsConfiguration>
            <!-- Fully qualified plugin name -->
            <org.jetbrains.dokka.base.DokkaBase>
                <!-- Options by name -->
                <customAssets>
                    <asset>${project.basedir}/my-image.png</asset>
                </customAssets>
                <customStyleSheets>
                    <stylesheet>${project.basedir}/my-styles.css</stylesheet>
                </customStyleSheets>
                <footerMessage>(c) MyOrg 2022 Maven</footerMessage>
            </org.jetbrains.dokka.base.DokkaBase>
        </pluginsConfiguration>
    </configuration>
</plugin>
```

</tab>
<tab title="CLI" group-key="cli">

如果通过[命令行选项](dokka-cli.md#run-with-command-line-options)配置 [CLI 运行器](dokka-cli.md)，请使用 `-pluginsConfiguration` 选项，以 `fullyQualifiedPluginName=json` 的形式传入插件的完全限定名和 JSON 配置。

如果要配置多个插件，请用 `^^` 分隔各个配置值。

```Bash
java -jar dokka-cli-%dokkaVersion%.jar \
     ...
     -pluginsConfiguration "org.jetbrains.dokka.base.DokkaBase={\"customAssets\": [\"my-image.png\"], \"customStyleSheets\": [\"my-styles.css\"], \"footerMessage\": \"(c) 2022 MyOrg CLI\"}"
```

如果使用 [JSON 配置](dokka-cli.md#run-with-json-configuration)，可以通过 `pluginsConfiguration` 数组完成类似的设置，在各个元素的 `values` 中提供 JSON 配置。

```json
{
  "moduleName": "Dokka Example",
  "pluginsConfiguration": [
    {
      "fqPluginName": "org.jetbrains.dokka.base.DokkaBase",
      "serializationFormat": "JSON",
      "values": "{\"customAssets\": [\"my-image.png\"], \"customStyleSheets\": [\"my-styles.css\"], \"footerMessage\": \"(c) 2022 MyOrg\"}"
    }
  ]
}
```

</tab>
</tabs>

## 常用插件 {id=notable-plugins}

下面列出了一些可能对你有用的 Dokka 插件。

| **名称** | **说明** |
|---|---|
| [Android 文档插件](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-android-documentation) | 改善 Android 项目的文档体验。 |
| [版本管理插件](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-versioning) | 添加版本选择器，方便整理应用或库的各个版本的文档。 |
| [MermaidJS HTML 插件](https://github.com/glureau/dokka-mermaid) | 渲染 KDoc 中的 [MermaidJS](https://mermaid-js.github.io/mermaid/#/) 图表和可视化内容。 |
| [MathJax HTML 插件](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-mathjax) | 为 KDoc 中的数学公式排版。 |
| [Kotlin as Java 插件](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-kotlin-as-java) | 按 Java 调用方看到的形式呈现 Kotlin 签名。 |
| [GFM 插件](https://github.com/Kotlin/dokka/tree/master/dokka-subprojects/plugin-gfm) | 支持生成 GitHub 风格的 Markdown 文档。 |
| [Jekyll 插件](https://github.com/Kotlin/dokka/tree/master/dokka-subprojects/plugin-jekyll) | 支持生成 Jekyll 风格的 Markdown 文档。 |

如果你是 Dokka 插件作者，希望将自己的插件加入此列表，请通过 [Slack](dokka-introduction.md#community) 或 [GitHub](https://github.com/Kotlin/dokka/) 联系维护者。
