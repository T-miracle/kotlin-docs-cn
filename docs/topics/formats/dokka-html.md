[//]: # (title: HTML)

> 本指南适用于 Dokka Gradle 插件（DGP）的 v2 模式。DGP 已停止支持 v1 模式。
> 如需从 v1 模式升级到 v2 模式，请参阅[迁移指南](dokka-migration.md)。
>
{style="note"}

HTML 是 Dokka 默认且推荐的输出格式。它支持 Kotlin Multiplatform、Android 和 Java 项目，既可用于单项目构建，也可用于多项目构建。

以下项目的文档展示了 HTML 格式的输出效果。

* [kotlinx.coroutines](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/)
* [Bitmovin](https://cdn.bitmovin.com/player/android/3/docs/index.html)
* [Hexagon](https://hexagontk.com/stable/api/)
* [Ktor](https://api.ktor.io/)
* [OkHttp](https://square.github.io/okhttp/5.x/okhttp/okhttp3/)
* [Gradle](https://docs.gradle.org/current/kotlin-dsl/index.html)

## 生成 HTML 文档 {id=generate-html-documentation}

所有 Dokka 运行器都支持 HTML 输出。请根据使用的构建工具或运行器选择相应的步骤。

* 使用 [Gradle](dokka-gradle.md#generate-documentation) 时，可以运行以下任务。
  * `dokkaGenerate` 会[根据已应用的插件生成所有可用格式的文档](dokka-gradle.md#configure-documentation-output-format)。建议大多数用户选择这个任务。在 IntelliJ IDEA 中运行时，日志会显示可点击的链接，方便你打开生成的文档。
  * `dokkaGeneratePublicationHtml` 只生成 HTML 文档。它使用 `@OutputDirectory` 标注输出目录，方便其他 Gradle 任务使用生成的文件，例如将文件上传到服务器、移入 GitHub Pages 目录或打包成 `javadoc.jar`。由于这个任务一般只在特定场景下使用，因此没有列在 Gradle 任务组中。

    > 在 IntelliJ IDEA 中，你可能还会看到名为 `dokkaGenerateHtml` 的 Gradle 任务。它是 `dokkaGeneratePublicationHtml` 的别名，两者执行的操作完全相同。
    >
    {style="tip"}

* 使用 [Maven](dokka-maven.md#generate-documentation) 时，运行 `dokka:dokka` 目标。
* 使用[命令行运行器](dokka-cli.md#generate-documentation)时，配置 HTML 格式所需的依赖项后再运行。

> 要让生成的 HTML 页面完整、正确地呈现，请通过 Web 服务器访问这些页面。
>
> 可以使用任意免费的静态网站托管服务，例如 [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)。
>
> 在本地，可以使用 [IntelliJ 内置的 Web 服务器](https://www.jetbrains.com/help/idea/php-built-in-web-server.html)。
>
{style="note"}

## 配置 {id=configuration}

HTML 是 Dokka 的基础格式。可以按以下方式配置。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
// build.gradle.kts

dokka {
    pluginsConfiguration.html {
        customAssets.from("logo.png")
        customStyleSheets.from("styles.css")
        footerMessage.set("(c) Your Company")
        separateInheritedMembers.set(false)
        templatesDir.set(file("dokka/templates"))
        mergeImplicitExpectActualDeclarations.set(false)
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
// build.gradle

dokka {
    pluginsConfiguration {
        html {
            customAssets.from("logo.png")
            customStyleSheets.from("styles.css")
            footerMessage.set("(c) Your Company")
            separateInheritedMembers.set(false)
            templatesDir.set(file("dokka/templates"))
            mergeImplicitExpectActualDeclarations.set(false)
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
                <separateInheritedMembers>false</separateInheritedMembers>
                <templatesDir>${project.basedir}/dokka/templates</templatesDir>
                <mergeImplicitExpectActualDeclarations>false</mergeImplicitExpectActualDeclarations>
            </org.jetbrains.dokka.base.DokkaBase>
        </pluginsConfiguration>
    </configuration>
</plugin>
```

</tab>
<tab title="CLI" group-key="cli">

使用[命令行选项](dokka-cli.md#run-with-command-line-options)：

```Bash
java -jar dokka-cli-%dokkaVersion%.jar \
     ...
     -pluginsConfiguration "org.jetbrains.dokka.base.DokkaBase={\"customAssets\": [\"my-image.png\"], \"customStyleSheets\": [\"my-styles.css\"], \"footerMessage\": \"(c) 2022 MyOrg\", \"separateInheritedMembers\": false, \"templatesDir\": \"dokka/templates\", \"mergeImplicitExpectActualDeclarations\": false}
"
```

使用 [JSON 配置](dokka-cli.md#run-with-json-configuration)：

```json
{
  "moduleName": "Dokka Example",
  "pluginsConfiguration": [
    {
      "fqPluginName": "org.jetbrains.dokka.base.DokkaBase",
      "serializationFormat": "JSON",
      "values": "{\"customAssets\": [\"my-image.png\"], \"customStyleSheets\": [\"my-styles.css\"], \"footerMessage\": \"(c) 2022 MyOrg\", \"separateInheritedMembers\": false, \"templatesDir\": \"dokka/templates\", \"mergeImplicitExpectActualDeclarations\": false}"
    }
  ]
}
```

</tab>
</tabs>

### 配置选项 {id=configuration-options}

下表列出了全部配置选项及其用途。

| **选项** | **说明** |
|---|---|
| `customAssets` | 随文档打包的图片资源路径列表。图片文件的扩展名不限。详见[自定义资源](#customize-assets)。 |
| `customStyleSheets` | 随文档打包并用于渲染页面的 `.css` 样式表路径列表。详见[自定义样式](#customize-styles)。 |
| `templatesDir` | 自定义 HTML 模板所在目录的路径。详见[模板](#templates)。 |
| `footerMessage` | 页脚中显示的文字。 |
| `separateInheritedMembers` | 布尔选项。设为 `true` 时，Dokka 将当前类型声明的属性和函数与继承的属性和函数分开展示。默认关闭。 |
| `mergeImplicitExpectActualDeclarations` | 布尔选项。设为 `true` 时，Dokka 会合并完全限定名相同、但未标为 [`expect` 或 `actual`](https://kotlinlang.org/docs/multiplatform-connect-to-apis.html) 的声明。处理旧代码库时可能很有用。默认关闭。 |

有关 Dokka 插件配置的详细信息，请参阅[配置 Dokka 插件](dokka-plugins.md#configure-dokka-plugins)。

## 自定义外观 {id=customization}

HTML 格式提供了多种自定义选项，让你可以调整文档的外观和使用体验。

### 自定义样式 {id=customize-styles}

通过 `customStyleSheets` [配置选项](#configuration)指定自己的样式表。这些样式表会应用于每个页面。

还可以提供同名文件来覆盖 Dokka 的默认样式表。

| **样式表名称** | **说明** |
|---|---|
| `style.css` | 主样式表，包含各页共用的大部分样式。 |
| `logo-styles.css` | 页眉中的徽标样式。 |
| `prism.css` | [PrismJS](https://prismjs.com/) 语法高亮样式。 |

Dokka 所有样式表的源码都可以在 [GitHub](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-base/src/main/resources/dokka/styles) 上查看。

### 自定义资源 {id=customize-assets}

通过 `customAssets` [配置选项](#configuration)指定要随文档打包的图片。

这些文件会被复制到 `<output>/images` 目录。

`customAssets` 属性可以接收文件集合（[`FileCollection`](https://docs.gradle.org/8.10/userguide/lazy_configuration.html#working_with_files_in_lazy_properties)）。

```kotlin
customAssets.from("example.png", "example2.png")
```

提供同名文件即可替换 Dokka 自带的图片和图标。最常需要替换的是页眉中的徽标 `logo-icon.svg`，其余文件大多是图标。

你可以在 [GitHub](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-base/src/main/resources/dokka/images) 上查看 Dokka 使用的所有图片。

### 更换徽标 {id=change-the-logo}

更换徽标时，可以先[提供自己的图片资源](#customize-assets)，替换 `logo-icon.svg`。

如果想调整显示效果，或改用 `.png` 文件替代默认的 `.svg` 文件，可以[覆盖 `logo-styles.css` 样式表](#customize-styles)。

有关具体做法，请参阅[自定义格式示例项目](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/examples/gradle/dokka-customFormat-example)。

徽标最大宽度为 120 像素，最大高度为 36 像素。超过这一尺寸的图片会自动缩放。

### 修改页脚 {id=modify-the-footer}

使用 `footerMessage` [配置选项](#configuration)修改页脚文字。

### 模板 {id=templates}

Dokka 允许你修改生成文档页面时使用的 [FreeMarker](https://freemarker.apache.org/) 模板。

你可以重新设计整个页眉，添加自己的横幅、菜单和搜索功能，加载访问分析工具，调整正文样式等。

Dokka 使用以下模板。

| **模板** | **说明** |
|---|---|
| `base.ftl` | 定义所有待渲染页面的整体布局。 |
| `includes/header.ftl` | 页眉，默认包含徽标、版本、源码集选择器、明暗主题切换开关和搜索框。 |
| `includes/footer.ftl` | 页脚，包含 `footerMessage` [配置选项](#configuration)指定的文字和版权信息。 |
| `includes/page_metadata.ftl` | `<head>` 元素中的元数据。 |
| `includes/source_set_selector.ftl` | 页眉中的[源码集](https://kotlinlang.org/docs/multiplatform-discover-project.html#source-sets)选择器。 |

基础模板 `base.ftl` 会引入表中列出的其余模板。你可以在 [GitHub](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-base/src/main/resources/dokka/templates) 上查看 Dokka 所有模板的源码。

通过 `templatesDir` [配置选项](#configuration)可以覆盖任意模板。Dokka 会在指定目录中查找名称完全匹配的模板文件，找不到对应的自定义模板时就使用默认模板。

#### 变量 {id=variables}

所有模板都可以使用以下变量。

| **变量** | **说明** |
|---|---|
| `${pageName}` | 页面名称。 |
| `${footerMessage}` | `footerMessage` [配置选项](#configuration)指定的文字。 |
| `${sourceSets}` | 多平台页面的[源码集](https://kotlinlang.org/docs/multiplatform-discover-project.html#source-sets)列表，可以为 `null`。每一项都有 `name`、`platform` 和 `filter` 属性。 |
| `${projectName}` | 项目名称，仅在 `template_cmd` 指令中可用。 |
| `${pathToRoot}` | 从当前页面到根目录的路径，可用于定位资源。仅在 `template_cmd` 指令中可用。 |

`projectName` 和 `pathToRoot` 需要更多上下文信息，必须等到后续阶段才能解析，因此只能在 `template_cmd` 指令中使用。

```html
<@template_cmd name="projectName">
    <span>${projectName}</span>
</@template_cmd>
```

#### 指令 {id=directives}

你还可以使用 Dokka 定义的以下[指令](https://freemarker.apache.org/docs/ref_directive_userDefined.html)。

| **指令** | **说明** |
|---|---|
| `<@content/>` | 页面正文。 |
| `<@resources/>` | 脚本和样式表等资源。 |
| `<@version/>` | 配置中指定的子项目版本。如果应用了[版本管理插件](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/dokka-subprojects/plugin-versioning)，此处会改为显示版本导航器。 |
