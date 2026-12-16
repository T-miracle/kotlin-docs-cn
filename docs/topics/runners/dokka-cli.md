[//]: # (title: Dokka 命令行界面（CLI）)

如果无法使用 [Gradle](dokka-gradle.md) 或 [Maven](dokka-maven.md) 等构建工具，可以通过 Dokka 的命令行（CLI）运行器生成文档。

命令行运行器提供的功能至少与 Dokka Gradle 插件一样丰富。不过，由于缺少自动配置，设置过程复杂得多，尤其是在多平台和多模块项目中。

## 入门 {id=get-started}

CLI 运行器作为独立的可执行构件发布到 Maven Central。

你可以在 [Maven Central](https://central.sonatype.com/artifact/org.jetbrains.dokka/dokka-cli) 上找到它，也可以[直接下载](https://repo1.maven.org/maven2/org/jetbrains/dokka/dokka-cli/%dokkaVersion%/dokka-cli-%dokkaVersion%.jar)。

将 `dokka-cli-%dokkaVersion%.jar` 保存到本地后，带上 `-help` 选项运行它，即可查看所有可用的配置选项及其说明。

```Bash
java -jar dokka-cli-%dokkaVersion%.jar -help
```

部分嵌套选项也支持查看帮助，例如 `-sourceSet`。

```Bash
java -jar dokka-cli-%dokkaVersion%.jar -sourceSet -help
```

## 生成文档 {id=generate-documentation}

### 前提条件 {id=prerequisites}

由于没有构建工具管理依赖项，你需要自行提供各个依赖项的 `.jar` 文件。

所有输出格式都需要以下依赖项。

| **组** | **构件** | **版本** | **链接** |
|-----------------------|-------------------------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| `org.jetbrains.dokka` | `dokka-base` | %dokkaVersion% | [下载](https://repo1.maven.org/maven2/org/jetbrains/dokka/dokka-base/%dokkaVersion%/dokka-base-%dokkaVersion%.jar) |
| `org.jetbrains.dokka` | `analysis-kotlin-symbols` | %dokkaVersion% | [下载](https://repo1.maven.org/maven2/org/jetbrains/dokka/analysis-kotlin-symbols/%dokkaVersion%/analysis-kotlin-symbols-%dokkaVersion%.jar) |

生成 [HTML](dokka-html.md) 文档还需要以下依赖项。

| **组** | **构件** | **版本** | **链接** |
|-------------------------|--------------------|-------------|--------------------------------------------------------------------------------------------------------------------|
| `org.jetbrains.kotlinx` | `kotlinx-html-jvm` | 0.8.0 | [下载](https://repo1.maven.org/maven2/org/jetbrains/kotlinx/kotlinx-html-jvm/0.8.0/kotlinx-html-jvm-0.8.0.jar) |
| `org.freemarker` | `freemarker` | 2.3.31 | [下载](https://repo1.maven.org/maven2/org/freemarker/freemarker/2.3.31/freemarker-2.3.31.jar) |


### 使用命令行选项运行 {id=run-with-command-line-options}

可以通过传入命令行选项来配置 CLI 运行器。

至少需要提供以下选项。

* `-pluginsClasspath` 指定已下载的依赖项的绝对路径或相对路径，多个路径用分号 `;` 分隔。
* `-sourceSet` 指定要生成文档的源码的绝对路径。
* `-outputDir` 指定文档输出目录的绝对路径或相对路径。

```Bash
java -jar dokka-cli-%dokkaVersion%.jar \
     -pluginsClasspath "./dokka-base-%dokkaVersion%.jar;./analysis-kotlin-symbols-%dokkaVersion%.jar;./kotlinx-html-jvm-0.8.0.jar;./freemarker-2.3.31.jar" \
     -sourceSet "-src /home/myCoolProject/src/main/kotlin" \
     -outputDir "./dokka/html"
```

运行上面的示例会生成 [HTML](dokka-html.md) 格式的文档。

更多配置细节见[命令行选项](#command-line-options)。

### 使用 JSON 配置运行 {id=run-with-json-configuration}

也可以通过 JSON 配置 CLI 运行器。此时只需传入一个参数，即 JSON 配置文件的绝对路径或相对路径。运行器会从该文件中读取所有其他配置选项。

```Bash
java -jar dokka-cli-%dokkaVersion%.jar dokka-configuration.json
```

JSON 配置文件至少需要包含以下内容。

```json
{
  "outputDir": "./dokka/html",
  "sourceSets": [
    {
      "sourceSetID": {
        "scopeId": "moduleName",
        "sourceSetName": "main"
      },
      "sourceRoots": [
        "/home/myCoolProject/src/main/kotlin"
      ]
    }
  ],
  "pluginsClasspath": [
    "./dokka-base-%dokkaVersion%.jar",
    "./kotlinx-html-jvm-0.8.0.jar",
    "./analysis-kotlin-symbols-%dokkaVersion%.jar",
    "./freemarker-2.3.31.jar"
  ]
}
```

详见 [JSON 配置选项](#json-configuration)。

### 其他输出格式 {id=other-output-formats}

默认情况下，`dokka-base` 构件只包含 [HTML](dokka-html.md) 输出格式。

其他输出格式都通过 [Dokka 插件](dokka-plugins.md)实现。要使用它们，请将相应的插件添加到插件类路径中。

例如，要生成实验性的 [GFM](https://github.com/Kotlin/dokka/blob/master/dokka-subprojects/plugin-gfm/README.md) 格式文档，请[下载](https://repo1.maven.org/maven2/org/jetbrains/dokka/gfm-plugin/%dokkaVersion%/gfm-plugin-%dokkaVersion%.jar) `gfm-plugin` 的 JAR 文件，并将其路径添加到 `pluginsClasspath` 配置选项中。

使用命令行选项：

```Shell
java -jar dokka-cli-%dokkaVersion%.jar \
     -pluginsClasspath "./dokka-base-%dokkaVersion%.jar;...;./gfm-plugin-%dokkaVersion%.jar" \
     ...
```

使用 JSON 配置：

```json
{
  ...
  "pluginsClasspath": [
    "./dokka-base-%dokkaVersion%.jar",
    "...",
    "./gfm-plugin-%dokkaVersion%.jar"
  ],
  ...
}
```

将 GFM 插件添加到 `pluginsClasspath` 后，CLI 运行器就会生成 GFM 格式的文档。

详见 [GFM](https://github.com/Kotlin/dokka/blob/8e5c63d035ef44a269b8c43430f43f5c8eebfb63/dokka-subprojects/plugin-gfm/README.md) 和 [Javadoc](dokka-javadoc.md#generate-javadoc-documentation)。

## 命令行选项 {id=command-line-options}

运行以下命令，查看全部命令行选项及其详细说明。

```Bash
java -jar dokka-cli-%dokkaVersion%.jar -help
```

各选项的用途概述如下。

| 选项 | 说明 |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `moduleName` | 项目或模块的名称。 |
| `moduleVersion` | 文档对应的项目版本。 |
| `outputDir` | 输出目录路径，默认为 `./dokka`。 |
| `sourceSet` | Dokka 源码集配置，包含嵌套的配置选项。 |
| `pluginsConfiguration` | Dokka 插件配置。 |
| `pluginsClasspath` | Dokka 插件及其依赖项的 JAR 文件列表。多个路径用分号分隔。 |
| `offlineMode` | 是否启用离线模式，停止通过网络解析远程文件和链接。 |
| `failOnWarning` | Dokka 发出警告或错误时，是否将文档生成任务标记为失败。 |
| `delayTemplateSubstitution` | 是否推迟替换部分模板元素，用于多模块项目的增量构建。 |
| `noSuppressObviousFunctions` | 是否保留用途显而易见的函数，例如从 `kotlin.Any` 和 `java.lang.Object` 继承的函数。 |
| `includes` | 包含模块和包文档的 Markdown 文件。多个值用分号分隔。 |
| `suppressInheritedMembers` | 是否省略当前类中未显式重写的继承成员。 |
| `globalPackageOptions` | 全局包配置选项列表，格式为 `"matchingRegex,-deprecated,-privateApi,+warnUndocumented,+suppress;+visibility:PUBLIC;..."`。多个值用分号分隔。 |
| `globalLinks` | 全局外部文档链接，格式为 `{url}^{packageListUrl}`。多个值用 `^^` 分隔。 |
| `globalSrcLink` | 源码目录与在线源码浏览服务之间的全局映射。多个路径用分号分隔。 |
| `helpSourceSet` | 打印 `-sourceSet` 嵌套配置的帮助信息。 |
| `loggingLevel` | 日志级别，可选值为 `DEBUG`、`PROGRESS`、`INFO`、`WARN` 和 `ERROR`。 |
| `help, h` | 显示用法说明。 |

#### 源码集选项 {id=source-set-options}

运行以下命令，查看 `-sourceSet` 嵌套配置的命令行选项。

```Bash
java -jar dokka-cli-%dokkaVersion%.jar -sourceSet -help
```

各选项的用途概述如下。

| 选项 | 说明 |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `sourceSetName` | 源码集名称。 |
| `displayName` | 源码集在内部和外部使用的显示名称。 |
| `classpath` | 分析源码和运行交互式示例时使用的类路径。多个路径用分号分隔。 |
| `src` | 要分析并为其生成文档的源码根路径。多个路径用分号分隔。 |
| `dependentSourceSets` | 当前源码集依赖的源码集名称，格式为 `moduleName/sourceSetName`。多个值用分号分隔。 |
| `samples` | 包含示例函数的目录或文件列表。多个路径用分号分隔。 <anchor name="includes-cli"/> |
| `includes` | 包含[模块和包文档](dokka-module-and-package-docs.md)的 Markdown 文件。多个路径用分号分隔。 |
| `documentedVisibilities` | 要生成文档的声明的可见性。多个值用分号分隔。可选值为 `PUBLIC`、`PRIVATE`、`PROTECTED`、`INTERNAL` 和 `PACKAGE`。 |
| `reportUndocumented` | 是否报告缺少文档的声明。 |
| `noSkipEmptyPackages` | 是否为空包创建页面。 |
| `skipDeprecated` | 是否跳过已弃用的声明。 |
| `jdkVersion` | 生成 JDK Javadoc 链接时使用的 JDK 版本。 |
| `languageVersion` | 配置分析和示例环境时使用的 Kotlin 语言版本。 |
| `apiVersion` | 配置分析和示例环境时使用的 Kotlin API 版本。 |
| `noStdlibLink` | 是否禁用指向 Kotlin 标准库的链接。 |
| `noJdkLink` | 是否禁用指向 JDK Javadoc 的链接。 |
| `suppressedFiles` | 要排除的文件的路径。多个路径用分号分隔。 |
| `suppressAnnotatedWith` | 用于排除声明的注解完全限定名（FQN）。多个值用分号分隔。 |
| `analysisPlatform` | 配置分析环境时使用的目标平台。 |
| `perPackageOptions` | 源码集中按包设置的配置列表，格式为 `matchingRegexp,-deprecated,-privateApi,+warnUndocumented,+suppress;...`。多个值用分号分隔。 |
| `externalDocumentationLinks` | 外部文档链接，格式为 `{url}^{packageListUrl}`。多个值用 `^^` 分隔。 |
| `srcLink` | 源码目录与在线源码浏览服务之间的映射。多个路径用分号分隔。 |

## JSON 配置 {id=json-configuration}

下面分别介绍各组配置选项及其用法。页末还有一个包含[全部配置选项](#complete-configuration)的示例。

### 常规配置 {id=general-configuration}

```json
{
  "moduleName": "Dokka Example",
  "moduleVersion": null,
  "outputDir": "./build/dokka/html",
  "failOnWarning": false,
  "suppressObviousFunctions": true,
  "suppressInheritedMembers": false,
  "offlineMode": false,
  "includes": [
    "module.md"
  ],
  "sourceLinks":  [
    { "_comment": "Options are described in a separate section" }
  ],
  "perPackageOptions": [
    { "_comment": "Options are described in a separate section" }
  ],
  "externalDocumentationLinks":  [
    { "_comment": "Options are described in a separate section" }
  ],
  "sourceSets": [
    { "_comment": "Options are described in a separate section" }
  ],
  "pluginsClasspath": [
    "./dokka-base-%dokkaVersion%.jar",
    "./kotlinx-html-jvm-0.8.0.jar",
    "./analysis-kotlin-symbols-%dokkaVersion%.jar",
    "./freemarker-2.3.31.jar"
  ]
}
```

<deflist collapsible="true">
    <def title="moduleName">
        <p>模块的显示名称，用于目录、导航和日志等位置。</p>
        <p>默认值为 <code>root</code></p>
    </def>
    <def title="moduleVersion">
        <p>模块版本。</p>
        <p>默认为空。</p>
    </def>
    <def title="outputDirectory">
        <p>文档输出目录，适用于所有格式。</p>
        <p>默认值为 <code>./dokka</code></p>
    </def>
    <def title="failOnWarning">
        <p>
            Dokka 发出警告或错误时，是否将文档生成任务标记为失败。任务会先输出所有错误和警告再结束。
        </p>
        <p>此选项适合与 <code>reportUndocumented</code> 配合使用。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="suppressObviousFunctions">
        <p>是否省略用途显而易见的函数。</p>
            满足以下任一条件的函数会被视为用途显而易见的函数。
            <list>
                <li>
                    从 <code>kotlin.Any</code>、<code>kotlin.Enum</code>、<code>java.lang.Object</code> 或 <code>java.lang.Enum</code> 继承的函数，例如 <code>equals</code>、<code>hashCode</code> 和 <code>toString</code>。
                </li>
                <li>
                    由编译器合成且没有文档的函数，例如 <code>dataClass.componentN</code> 和 <code>dataClass.copy</code>。
                </li>
            </list>
        <p>默认值为 <code>true</code></p>
    </def>
    <def title="suppressInheritedMembers">
        <p>是否省略当前类中未显式重写的继承成员。</p>
        <p>
            此选项可以省略继承的 <code>equals</code>、<code>hashCode</code> 和 <code>toString</code> 等函数。要省略 <code>dataClass.componentN</code> 和 <code>dataClass.copy</code> 等合成函数，请使用 <code>suppressObviousFunctions</code>。
        </p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="offlineMode">
        <anchor name="includes-json"/>
        <p>是否启用离线模式，停止通过网络解析远程文件和链接。</p>
        <p>
            受影响的资源包括用于生成外部文档链接的包列表。例如，Dokka 借助包列表为标准库中的类生成可点击的链接。
        </p>
        <p>
            设为 <code>true</code> 有时可以显著缩短构建时间，但也可能影响文档质量和阅读体验。例如，Dokka 可能无法解析标准库等依赖项中的类和成员的链接。
        </p>
        <p>
            你可以在本地缓存下载的文件，并将本地路径提供给 Dokka。详见 <code>externalDocumentationLinks</code> 部分。
        </p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="includes">
        <p>
            包含<a href="dokka-module-and-package-docs.md">模块和包文档</a>的 Markdown 文件列表。
        </p>
        <p>Dokka 会解析指定文件的内容，将其作为模块和包的说明嵌入文档。</p>
        <p>可以按包单独配置。</p>
    </def>
    <def title="sourceSets">
        <p>
          为 Kotlin <a href="https://kotlinlang.org/docs/multiplatform-discover-project.html#source-sets">源码集</a>单独指定的附加配置。
        </p>
        <p>可用选项见<a href="#source-set-configuration">源码集配置</a>。</p>
    </def>
    <def title="sourceLinks">
        <p>适用于所有源码集的全局源码链接配置。</p>
        <p>可用选项见<a href="#source-link-configuration">源码链接配置</a>。</p>
    </def>
    <def title="perPackageOptions">
        <p>针对匹配包的全局配置，适用于所有源码集。</p>
        <p>可用选项见<a href="#per-package-configuration">按包配置</a>。</p>
    </def>
    <def title="externalDocumentationLinks">
        <p>适用于所有源码集的全局外部文档链接配置。</p>
        <p>可用选项见<a href="#external-documentation-links-configuration">外部文档链接配置</a>。</p>
    </def>
    <def title="pluginsClasspath">
        <p>Dokka 插件及其依赖项的 JAR 文件列表。</p>
    </def>
</deflist>

### 源码集配置 {id=source-set-configuration}

可以按以下方式配置 Kotlin [源码集](https://kotlinlang.org/docs/multiplatform-discover-project.html#source-sets)。

```json
{
  "sourceSets": [
    {
      "displayName": "jvm",
      "sourceSetID": {
        "scopeId": "moduleName",
        "sourceSetName": "main"
      },
      "dependentSourceSets": [
        {
          "scopeId": "dependentSourceSetScopeId",
          "sourceSetName": "dependentSourceSetName"
        }
      ],
      "documentedVisibilities": ["PUBLIC", "PRIVATE", "PROTECTED", "INTERNAL", "PACKAGE"],
      "reportUndocumented": false,
      "skipEmptyPackages": true,
      "skipDeprecated": false,
      "jdkVersion": 8,
      "languageVersion": "1.7",
      "apiVersion": "1.7",
      "noStdlibLink": false,
      "noJdkLink": false,
      "includes": [
        "module.md"
      ],
      "analysisPlatform": "jvm",
      "sourceRoots": [
        "/home/ignat/IdeaProjects/dokka-debug-mvn/src/main/kotlin"
      ],
      "classpath": [
        "libs/kotlin-stdlib-%dokkaKotlinVersion%.jar",
        "libs/kotlin-stdlib-common-%dokkaKotlinVersion%.jar"
      ],
      "samples": [
        "samples/basic.kt"
      ],
      "suppressedFiles": [
        "src/main/kotlin/org/jetbrains/dokka/Suppressed.kt"
      ],
      "suppressAnnotatedWith": [
        "com.example.SuppressMe"
      ],
      "sourceLinks":  [
        { "_comment": "Options are described in a separate section" }
      ],
      "perPackageOptions": [
        { "_comment": "Options are described in a separate section" }
      ],
      "externalDocumentationLinks":  [
        { "_comment": "Options are described in a separate section" }
      ]
    }
  ]
}
```

<deflist collapsible="true">
    <def title="displayName">
        <p>此源码集的显示名称。</p>
        <p>
            该名称既会对外显示，例如读者能在文档中看到源码集名称，也会在内部使用，例如出现在 <code>reportUndocumented</code> 的日志消息中。
        </p>
        <p>如果没有更合适的名称，可以使用平台名称。</p>
    </def>
    <def title="sourceSetID">
        <p>源码集的标识符。</p>
    </def>
    <def title="documentedVisibilities">
        <p>指定要为哪些可见性的声明生成文档。</p>
        <p>
            可以包含 <code>protected</code>、<code>internal</code> 和 <code>private</code> 声明，也可以排除 <code>public</code> 声明，只为内部 API 生成文档。
        </p>
        <p>可以按包单独配置。</p>
        <p>
            可选值如下。</p>
            <list>
                <li><code>PUBLIC</code></li>
                <li><code>PRIVATE</code></li>
                <li><code>PROTECTED</code></li>
                <li><code>INTERNAL</code></li>
                <li><code>PACKAGE</code></li>
            </list>
        <p>默认值为 <code>PUBLIC</code></p>
    </def>
    <def title="reportUndocumented">
        <p>
            对于经过 <code>documentedVisibilities</code> 等过滤条件筛选后仍然可见、但没有 KDoc 的声明，是否发出警告。
        </p>
        <p>此选项适合与 <code>failOnWarning</code> 配合使用。</p>
        <p>可以按包单独配置。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="skipEmptyPackages">
        <p>
            是否跳过应用所有过滤条件后不包含任何可见声明的包。
        </p>
        <p>
            例如，如果将 <code>skipDeprecated</code> 设为 <code>true</code>，只包含已弃用声明的包就会被视为空包。
        </p>
        <p>CLI 运行器的默认值为 <code>false</code>。</p>
    </def>
    <def title="skipDeprecated">
        <p>是否跳过标有 <code>@Deprecated</code> 的声明。</p>
        <p>可以按包单独配置。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="jdkVersion">
        <p>为 Java 类型生成外部文档链接时使用的 JDK 版本。</p>
        <p>
            例如，如果公有声明的签名中使用了 <code>java.util.UUID</code>，并且此选项设为 <code>8</code>，Dokka 就会为该类型生成指向 <a href="https://docs.oracle.com/javase/8/docs/api/java/util/UUID.html">JDK 8 Javadoc</a> 的链接。
        </p>
    </def>
    <def title="languageVersion">
        <p>
            配置分析环境和 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">@sample</a> 环境时使用的 <a href="https://kotlinlang.org/docs/compatibility-modes.html">Kotlin 语言版本</a>。
        </p>
    </def>
    <def title="apiVersion">
        <p>
            配置分析环境和 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">@sample</a> 环境时使用的 <a href="https://kotlinlang.org/docs/compatibility-modes.html">Kotlin API 版本</a>。
        </p>
    </def>
    <def title="noStdlibLink">
        <p>
            是否禁用指向 Kotlin 标准库 API 参考文档的外部链接。
        </p>
        <p>注意，<code>noStdLibLink</code> 设为 <code>false</code> 时<b>会生成</b>链接。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="noJdkLink">
        <p>是否禁用指向 JDK Javadoc 的外部链接。</p>
        <p>JDK 文档版本由 <code>jdkVersion</code> 选项决定。</p>
        <p>注意，<code>noJdkLink</code> 设为 <code>false</code> 时<b>会生成</b>链接。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="includes">
        <p>
            包含<a href="dokka-module-and-package-docs.md">模块和包文档</a>的 Markdown 文件列表。
        </p>
        <p>Dokka 会解析指定文件的内容，将其作为模块和包的说明嵌入文档。</p>
    </def>
    <def title="analysisPlatform">
        <p>
            配置代码分析环境和 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">@sample</a> 环境时使用的平台。
        </p>
        <p>
            可选值如下。</p>
            <list>
                <li><code>jvm</code></li>
                <li><code>common</code></li>
                <li><code>js</code></li>
                <li><code>native</code></li>
            </list>
    </def>
    <def title="sourceRoots">
        <p>
            要分析并为其生成文档的源码根路径。可以指定目录，也可以指定单个 <code>.kt</code> 或 <code>.java</code> 文件。
        </p>
    </def>
    <def title="classpath">
        <p>分析源码和运行交互式示例时使用的类路径。</p>
        <p>如果 Dokka 未能自动识别或解析依赖项中的某些类型，可以设置此选项。</p>
        <p>支持 <code>.jar</code> 和 <code>.klib</code> 文件。</p>
    </def>
    <def title="samples">
        <p>
            包含示例函数的目录或文件列表。可以通过 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">KDoc 的 @sample 标签</a>引用这些函数。
        </p>
    </def>
    <def title="suppressedFiles">
        <p>生成文档时要排除的文件。</p>
    </def>
    <def title="suppressAnnotatedWith">
        <p>用于排除声明的注解完全限定名（FQN）列表。</p>
        <p>
            如果声明带有列表中的任一注解，生成的文档就不会包含该声明。
        </p>
    </def>
    <def title="sourceLinks">
        <p>仅适用于此源码集的源码链接参数。</p>
        <p>可用选项见<a href="#source-link-configuration">源码链接配置</a>。</p>
    </def>
    <def title="perPackageOptions">
        <p>仅适用于此源码集中匹配的包的参数。</p>
        <p>可用选项见<a href="#per-package-configuration">按包配置</a>。</p>
    </def>
    <def title="externalDocumentationLinks">
        <p>仅适用于此源码集的外部文档链接参数。</p>
        <p>可用选项见<a href="#external-documentation-links-configuration">外部文档链接配置</a>。</p>
    </def>
</deflist>

### 源码链接配置 {id=source-link-configuration}

使用 `sourceLinks` 配置块，可以为每个声明的签名添加 `source` 链接。链接指向 `remoteUrl` 指定的位置，并包含具体行号。你可以通过 `remoteLineSuffix` 配置行号的前缀。

读者可以通过这些链接直接查看每个声明的源码。

示例见 `kotlinx.coroutines` 中 [`count()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/count.html) 函数的文档。

可以为所有源码集统一配置源码链接，也可以[分别配置](#source-set-configuration)。

```json
{
  "sourceLinks": [
    {
      "localDirectory": "src/main/kotlin",
      "remoteUrl": "https://github.com/Kotlin/dokka/tree/master/src/main/kotlin",
      "remoteLineSuffix": "#L"
    }
  ]
}
```

<deflist collapsible="true">
    <def title="localDirectory">
        <p>本地源码目录的路径。</p>
    </def>
    <def title="remoteUrl">
        <p>
            读者可以访问的源码托管服务的 URL，例如 GitHub、GitLab 或 Bitbucket 上的地址。Dokka 使用该 URL 生成声明的源码链接。
        </p>
    </def>
    <def title="remoteLineSuffix">
        <p>
            将源码行号附加到 URL 时使用的后缀，让读者可以直接跳到文件中声明所在的行。
        </p>
        <p>
            行号会追加到指定后缀的末尾。例如，若将此选项设为 <code>#L</code>，行号为 10，则最终的 URL 后缀为 <code>#L10</code>。
        </p>
        <p>
            常见源码托管服务使用的后缀如下。</p>
            <list>
                <li>GitHub: <code>#L</code></li>
                <li>GitLab: <code>#L</code></li>
                <li>Bitbucket: <code>#lines-</code></li>
            </list>
        <p>默认为空（无后缀）。</p>
    </def>
</deflist>

### 按包配置 {id=per-package-configuration}

通过 `perPackageOptions` 配置块，可以为匹配 `matchingRegex` 的包单独设置部分选项。

可以为所有源码集统一添加包配置，也可以[分别配置](#source-set-configuration)。

```json
{
  "perPackageOptions": [
    {
      "matchingRegex": ".*internal.*",
      "suppress": false,
      "skipDeprecated": false,
      "reportUndocumented": false,
      "documentedVisibilities": ["PUBLIC", "PRIVATE", "PROTECTED", "INTERNAL", "PACKAGE"]
    }
  ]
}
```

<deflist collapsible="true">
    <def title="matchingRegex">
        <p>用于匹配包名的正则表达式。</p>
    </def>
    <def title="suppress">
        <p>生成文档时是否跳过此包。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="skipDeprecated">
        <p>是否跳过标有 <code>@Deprecated</code> 的声明。</p>
        <p>可以在项目或模块级别设置此选项。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="reportUndocumented">
        <p>
            对于经过 <code>documentedVisibilities</code> 等过滤条件筛选后仍然可见、但没有 KDoc 的声明，是否发出警告。
        </p>
        <p>此选项适合与 <code>failOnWarning</code> 配合使用。</p>
        <p>可在源码集级别配置此选项。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="documentedVisibilities">
        <p>指定要为哪些可见性的声明生成文档。</p>
        <p>
            可以包含此包中的 <code>protected</code>、<code>internal</code> 和 <code>private</code> 声明，也可以排除 <code>public</code> 声明，只为内部 API 生成文档。
        </p>
        <p>可在源码集级别配置此选项。</p>
        <p>默认值为 <code>PUBLIC</code></p>
    </def>
</deflist>

### 外部文档链接配置 {id=external-documentation-links-configuration}

通过 `externalDocumentationLinks` 配置块，可以为依赖项创建指向外部托管文档的链接。

例如，默认情况下，文档中来自 `kotlinx.serialization` 的类型无法点击，看上去就像未能解析一样。由于 `kotlinx.serialization` 的 API 参考文档由 Dokka 构建并[发布在 kotlinlang.org 上](https://kotlinlang.org/api/kotlinx.serialization/)，你可以为它配置外部文档链接。这样，Dokka 就能解析这些类型并为它们生成可点击的链接。

可以为所有源码集统一配置外部文档链接，也可以[分别配置](#source-set-configuration)。

```json
{
  "externalDocumentationLinks": [
    {
      "url": "https://kotlinlang.org/api/kotlinx.serialization/",
      "packageListUrl": "https://kotlinlang.org/api/kotlinx.serialization/package-list"
    }
  ]
}
```

<deflist collapsible="true">
    <def title="url">
        <p>目标文档的根 URL，末尾<b>必须</b>带斜杠。</p>
        <p>
            Dokka 会尝试自动查找指定 URL 对应的 <code>package-list</code>，并在相关声明之间建立链接。
        </p>
        <p>
            如果自动解析失败，或你希望使用本地缓存的文件，可以设置 <code>packageListUrl</code> 选项。
        </p>
    </def>
    <def title="packageListUrl">
        <p>
            指定 <code>package-list</code> 的确切位置，这样就无需依赖 Dokka 自动解析。
        </p>
        <p>
            包列表包含文档和项目本身的信息，例如模块名和包名。
        </p>
        <p>也可以指定本地缓存的文件，避免发起网络请求。</p>
    </def>
</deflist>

### 完整配置 {id=complete-configuration}

以下示例展示了如何同时设置所有可用的配置选项。

```json
{
  "moduleName": "Dokka Example",
  "moduleVersion": null,
  "outputDir": "./build/dokka/html",
  "failOnWarning": false,
  "suppressObviousFunctions": true,
  "suppressInheritedMembers": false,
  "offlineMode": false,
  "sourceLinks": [
    {
      "localDirectory": "src/main/kotlin",
      "remoteUrl": "https://github.com/Kotlin/dokka/tree/master/src/main/kotlin",
      "remoteLineSuffix": "#L"
    }
  ],
  "externalDocumentationLinks": [
    {
      "url": "https://docs.oracle.com/javase/8/docs/api/",
      "packageListUrl": "https://docs.oracle.com/javase/8/docs/api/package-list"
    },
    {
      "url": "https://kotlinlang.org/api/core/kotlin-stdlib/",
      "packageListUrl": "https://kotlinlang.org/api/core/kotlin-stdlib/package-list"
    }
  ],
  "perPackageOptions": [
    {
      "matchingRegex": ".*internal.*",
      "suppress": false,
      "reportUndocumented": false,
      "skipDeprecated": false,
      "documentedVisibilities": ["PUBLIC", "PRIVATE", "PROTECTED", "INTERNAL", "PACKAGE"]
    }
  ],
  "sourceSets": [
    {
      "displayName": "jvm",
      "sourceSetID": {
        "scopeId": "moduleName",
        "sourceSetName": "main"
      },
      "dependentSourceSets": [
        {
          "scopeId": "dependentSourceSetScopeId",
          "sourceSetName": "dependentSourceSetName"
        }
      ],
      "documentedVisibilities": ["PUBLIC", "PRIVATE", "PROTECTED", "INTERNAL", "PACKAGE"],
      "reportUndocumented": false,
      "skipEmptyPackages": true,
      "skipDeprecated": false,
      "jdkVersion": 8,
      "languageVersion": "1.7",
      "apiVersion": "1.7",
      "noStdlibLink": false,
      "noJdkLink": false,
      "includes": [
        "module.md"
      ],
      "analysisPlatform": "jvm",
      "sourceRoots": [
        "/home/ignat/IdeaProjects/dokka-debug-mvn/src/main/kotlin"
      ],
      "classpath": [
        "libs/kotlin-stdlib-%dokkaKotlinVersion%.jar",
        "libs/kotlin-stdlib-common-%dokkaKotlinVersion%.jar"
      ],
      "samples": [
        "samples/basic.kt"
      ],
      "suppressedFiles": [
        "src/main/kotlin/org/jetbrains/dokka/Suppressed.kt"
      ],
      "suppressAnnotatedWith": [
        "com.example.SuppressMe"
      ],
      "sourceLinks": [
        {
          "localDirectory": "src/main/kotlin",
          "remoteUrl": "https://github.com/Kotlin/dokka/tree/master/src/main/kotlin",
          "remoteLineSuffix": "#L"
        }
      ],
      "externalDocumentationLinks": [
        {
          "url": "https://docs.oracle.com/javase/8/docs/api/",
          "packageListUrl": "https://docs.oracle.com/javase/8/docs/api/package-list"
        },
        {
          "url": "https://kotlinlang.org/api/core/kotlin-stdlib/",
          "packageListUrl": "https://kotlinlang.org/api/core/kotlin-stdlib/package-list"
        }
      ],
      "perPackageOptions": [
        {
          "matchingRegex": ".*internal.*",
          "suppress": false,
          "reportUndocumented": false,
          "skipDeprecated": false,
          "documentedVisibilities": ["PUBLIC", "PRIVATE", "PROTECTED", "INTERNAL", "PACKAGE"]
        }
      ]
    }
  ],
  "pluginsClasspath": [
    "./dokka-base-%dokkaVersion%.jar",
    "./kotlinx-html-jvm-0.8.0.jar",
    "./analysis-kotlin-symbols-%dokkaVersion%.jar",
    "./freemarker-2.3.31.jar"
  ],
  "pluginsConfiguration": [
    {
      "fqPluginName": "org.jetbrains.dokka.base.DokkaBase",
      "serializationFormat": "JSON",
      "values": "{\"separateInheritedMembers\":false,\"footerMessage\":\"© 2021 pretty good Copyright\"}"
    }
  ],
  "includes": [
    "module.md"
  ]
}
```
