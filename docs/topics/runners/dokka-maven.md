[//]: # (title: Dokka Maven 插件)

对于使用 Maven 构建的项目，可以用 Dokka Maven 插件生成文档。

> 与 [Dokka Gradle 插件](dokka-gradle.md)相比，Maven 插件仅提供基本功能，不支持多模块构建。
> 
{style="note"}

你可以在 [Maven 示例项目](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/examples/maven)中试用 Dokka，了解如何在 Maven 项目中配置它。

## 应用 Dokka {id=apply-dokka}

要应用 Dokka，请将 `dokka-maven-plugin` 添加到 POM 文件的 `plugins` 部分。

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.dokka</groupId>
            <artifactId>dokka-maven-plugin</artifactId>
            <version>%dokkaVersion%</version>
            <executions>
                <execution>
                    <phase>pre-site</phase>
                    <goals>
                        <goal>dokka</goal>
                    </goals>
                </execution>
            </executions>
        </plugin>
    </plugins>
</build>
```

## 生成文档 {id=generate-documentation}

Maven 插件提供以下目标。

| **目标** | **说明** |
|---------------|----------------------------------------------------------------------------------------|
| `dokka:dokka` | 使用已应用的 Dokka 插件生成文档。默认为 [HTML](dokka-html.md) 格式。 |

### 实验性目标 {id=experimental}

| **目标** | **说明** |
|--------------------|---------------------------------------------------------------------------------------------|
| `dokka:javadoc` | 生成 [Javadoc](dokka-javadoc.md) 格式的文档。 |
| `dokka:javadocJar` | 生成包含 [Javadoc](dokka-javadoc.md) 格式文档的 `javadoc.jar` 文件。 |

### 其他输出格式 {id=other-output-formats}

Dokka Maven 插件默认生成 [HTML](dokka-html.md) 格式的文档。

其他输出格式都通过 [Dokka 插件](dokka-plugins.md)实现。要生成指定格式的文档，请在配置中添加相应的 Dokka 插件。

例如，要使用实验性的 [GFM](https://github.com/Kotlin/dokka/tree/master/dokka-subprojects/plugin-gfm#readme) 格式，需要添加 `gfm-plugin` 构件。

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    ...
    <configuration>
        <dokkaPlugins>
            <plugin>
                <groupId>org.jetbrains.dokka</groupId>
                <artifactId>gfm-plugin</artifactId>
                <version>%dokkaVersion%</version>
            </plugin>
        </dokkaPlugins>
    </configuration>
</plugin>
```

使用这项配置后，运行 `dokka:dokka` 目标即可生成 GFM 格式的文档。

详见 [Dokka 插件](dokka-plugins.md)。

## 构建 `javadoc.jar` {id=build-javadocjar}

将库发布到制品仓库时，可能需要提供一个包含库的 API 参考文档的 `javadoc.jar` 文件。

例如，将项目发布到 [Maven Central](https://central.sonatype.org/) 时，[必须](https://central.sonatype.org/publish/requirements/)随项目一起提供 `javadoc.jar`。其他仓库未必有这项要求。

与 [Dokka Gradle 插件](dokka-gradle.md#build-javadoc-jar)不同，Maven 插件自带可直接使用的 `dokka:javadocJar` 目标。默认情况下，该目标在 `target` 目录中生成 [Javadoc](dokka-javadoc.md) 格式的文档包。

如果内置目标无法满足需求，或你想自定义输出，例如改用 [HTML](dokka-html.md) 格式生成文档，可以添加 Maven JAR 插件并按如下方式配置。

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-jar-plugin</artifactId>
    <version>3.3.0</version>
    <executions>
        <execution>
            <goals>
                <goal>test-jar</goal>
            </goals>
        </execution>
        <execution>
            <id>dokka-jar</id>
            <phase>package</phase>
            <goals>
                <goal>jar</goal>
            </goals>
            <configuration>
                <classifier>dokka</classifier>
                <classesDirectory>${project.build.directory}/dokka</classesDirectory>
                <skipIfEmpty>true</skipIfEmpty>
            </configuration>
        </execution>
    </executions>
</plugin>
```

依次运行 `dokka:dokka` 和 `jar:jar@dokka-jar` 目标，即可生成文档及其 `.jar` 归档文件。

```Bash
mvn dokka:dokka jar:jar@dokka-jar
```

> 如果你将库发布到 Maven Central，可以使用 [javadoc.io](https://javadoc.io/) 等服务免费托管库的 API 文档，无需额外配置。这些服务直接从 `javadoc.jar` 中读取文档页面。[这个示例](https://javadoc.io/doc/com.trib3/server/latest/index.html)展示了托管 HTML 格式文档的效果。
>
{style="tip"}

## 配置示例 {id=configuration-example}

可以通过 Maven 的插件配置块配置 Dokka。

下面是一个只修改文档输出位置的基本配置示例。

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    ...
    <configuration>
        <outputDir>${project.basedir}/target/documentation/dokka</outputDir>
    </configuration>
</plugin>
```

## 配置选项 {id=configuration-options}

Dokka 提供了丰富的配置选项，方便你调整文档的生成方式和阅读体验。

下面分别介绍各组配置选项及其用法。页末还有一个包含[全部配置选项](#complete-configuration)的示例。

### 常规配置 {id=general-configuration}

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    <!--  ...  -->
    <configuration>
        <skip>false</skip>
        <moduleName>${project.artifactId}</moduleName>
        <outputDir>${project.basedir}/target/documentation</outputDir>
        <failOnWarning>false</failOnWarning>
        <suppressObviousFunctions>true</suppressObviousFunctions>
        <suppressInheritedMembers>false</suppressInheritedMembers>
        <offlineMode>false</offlineMode>
        <sourceDirectories>
            <dir>${project.basedir}/src</dir>
        </sourceDirectories>
        <documentedVisibilities>
            <visibility>PUBLIC</visibility>
            <visibility>PROTECTED</visibility>
        </documentedVisibilities>
        <reportUndocumented>false</reportUndocumented>
        <skipDeprecated>false</skipDeprecated>
        <skipEmptyPackages>true</skipEmptyPackages>
        <suppressedFiles>
            <file>/path/to/dir</file>
            <file>/path/to/file</file>
        </suppressedFiles>
        <suppressAnnotatedWith>
            <annotation>com.example.SuppressMe</annotation>
        </suppressAnnotatedWith>
        <jdkVersion>8</jdkVersion>
        <languageVersion>1.7</languageVersion>
        <apiVersion>1.7</apiVersion>
        <noStdlibLink>false</noStdlibLink>
        <noJdkLink>false</noJdkLink>
        <includes>
            <include>packages.md</include>
            <include>extra.md</include>
        </includes>
        <classpath>${project.compileClasspathElements}</classpath>
        <samples>
            <dir>${project.basedir}/samples</dir>
        </samples>
        <sourceLinks>
            <!-- Separate section -->
        </sourceLinks>
        <externalDocumentationLinks>
            <!-- Separate section -->
        </externalDocumentationLinks>
        <perPackageOptions>
            <!-- Separate section -->
        </perPackageOptions>
    </configuration>
</plugin>
```

<deflist collapsible="true">
    <def title="skip">
        <p>是否跳过文档生成。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="moduleName">
        <p>项目或模块的显示名称，用于目录、导航和日志等位置。</p>
        <p>默认值为 <code>{project.artifactId}</code></p>
    </def>
    <def title="outputDir">
        <p>文档输出目录，适用于所有格式。</p>
        <p>默认值为 <code>{project.basedir}/target/dokka</code></p>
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
        <p>
            满足以下任一条件的函数会被视为用途显而易见的函数。</p>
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
    <def title="sourceDirectories">
        <p>
            要分析并为其生成文档的源码根路径。可以指定目录，也可以指定单个 <code>.kt</code> 或 <code>.java</code> 文件。
        </p>
        <p>默认值为 <code>{project.compileSourceRoots}</code></p>
    </def>
    <def title="documentedVisibilities">
        <p>指定要为哪些可见性的声明生成文档。</p>
        <p>
            可以包含 <code>protected</code>、<code>internal</code> 和 <code>private</code> 声明，也可以排除 <code>public</code> 声明，只为内部 API 生成文档。
        </p>
        <p>可以按包单独配置。</p>
        <p>默认值为 <code>PUBLIC</code></p>
    </def>
    <def title="reportUndocumented">
        <p>
            对于经过 <code>documentedVisibilities</code> 等过滤条件筛选后仍然可见、但没有 KDoc 的声明，是否发出警告。
        </p>
        <p>此选项适合与 <code>failOnWarning</code> 配合使用。</p>
        <p>可以在包级别覆盖此设置。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="skipDeprecated">
        <p>是否跳过标有 <code>@Deprecated</code> 的声明。</p>
        <p>可以在包级别覆盖此设置。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="skipEmptyPackages">
        <p>
            是否跳过应用所有过滤条件后不包含任何可见声明的包。
        </p>
        <p>
            例如，如果将 <code>skipDeprecated</code> 设为 <code>true</code>，只包含已弃用声明的包就会被视为空包。
        </p>
        <p>默认值为 <code>true</code></p>
    </def>
    <def title="suppressedFiles">
        <p>
            要排除的目录或单个文件。Dokka 不会为其中的声明生成文档。
        </p>
    </def>
    <def title="suppressAnnotatedWith">
        <p>用于排除声明的注解完全限定名（FQN）列表。</p>
        <p>
            如果声明带有列表中的任一注解，生成的文档就不会包含该声明。
        </p>
    </def>
    <def title="jdkVersion">
        <p>为 Java 类型生成外部文档链接时使用的 JDK 版本。</p>
        <p>
            例如，如果公有声明的签名中使用了 <code>java.util.UUID</code>，并且此选项设为 <code>8</code>，Dokka 就会为该类型生成指向 <a href="https://docs.oracle.com/javase/8/docs/api/java/util/UUID.html">JDK 8 Javadoc</a> 的链接。
        </p>
        <p>默认值为 JDK 8</p>
    </def>
    <def title="languageVersion">
        <p>
            配置分析环境和 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">@sample</a> 环境时使用的 <a href="https://kotlinlang.org/docs/compatibility-modes.html">Kotlin 语言版本</a>。
        </p>
        <p>默认使用 Dokka 内嵌编译器支持的最新语言版本。</p>
    </def>
    <def title="apiVersion">
        <p>
            配置分析环境和 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">@sample</a> 环境时使用的 <a href="https://kotlinlang.org/docs/compatibility-modes.html">Kotlin API 版本</a>。
        </p>
        <p>默认根据 <code>languageVersion</code> 推断。</p>
    </def>
    <def title="noStdlibLink">
        <p>
            是否禁用指向 Kotlin 标准库 API 参考文档的外部链接。
        </p>
        <p>注意，<code>noStdLibLink</code> 设为 <code>false</code> 时<b>会生成</b>链接。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="noJdkLink">
    <anchor name="includes"/>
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
    <def title="classpath">
        <p>分析源码和运行交互式示例时使用的类路径。</p>
        <p>
            如果 Dokka 未能自动识别或解析依赖项中的某些类型，可以通过此选项指定 <code>.jar</code> 或 <code>.klib</code> 文件。
        </p>
        <p>默认值为 <code>{project.compileClasspathElements}</code></p>
    </def>
    <def title="samples">
        <p>
            包含示例函数的目录或文件列表。可以通过 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">KDoc 的 @sample 标签</a>引用这些函数。
        </p>
    </def>
</deflist>

### 源码链接配置 {id=source-link-configuration}

使用 `sourceLinks` 配置块，可以为每个声明的签名添加 `source` 链接。链接指向 `url` 指定的位置，并包含具体行号。你可以通过 `lineSuffix` 配置行号的前缀。

读者可以通过这些链接直接查看每个声明的源码。

示例见 `kotlinx.coroutines` 中 [`count()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/count.html) 函数的文档。

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    <!--  ...  -->
    <configuration>
        <sourceLinks>
            <link>
                <path>src</path>
                <url>https://github.com/kotlin/dokka/tree/master/src</url>
                <lineSuffix>#L</lineSuffix>
            </link>
        </sourceLinks>
    </configuration>
</plugin>
```

<deflist collapsible="true">
    <def title="path">
        <p>
            本地源码目录的路径，必须相对于当前模块的根目录。
        </p>
        <p>
            注意，只能使用 Unix 风格的路径。使用 Windows 风格的路径会报错。
        </p>
    </def>
    <def title="url">
        <p>
            读者可以访问的源码托管服务的 URL，例如 GitHub、GitLab 或 Bitbucket 上的地址。Dokka 使用该 URL 生成声明的源码链接。
        </p>
    </def>
    <def title="lineSuffix">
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
    </def>
</deflist>

### 外部文档链接配置 {id=external-documentation-links-configuration}

通过 `externalDocumentationLinks` 配置块，可以为依赖项创建指向外部托管文档的链接。

例如，默认情况下，文档中来自 `kotlinx.serialization` 的类型无法点击，看上去就像未能解析一样。由于 `kotlinx.serialization` 的 API 参考文档由 Dokka 构建并[发布在 kotlinlang.org 上](https://kotlinlang.org/api/kotlinx.serialization/)，你可以为它配置外部文档链接。这样，Dokka 就能解析这些类型并为它们生成可点击的链接。

Dokka 默认已为 Kotlin 标准库和 JDK 配置外部文档链接。

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    <!--  ...  -->
    <configuration>
        <externalDocumentationLinks>
            <link>
                <url>https://kotlinlang.org/api/kotlinx.serialization/</url>
                <packageListUrl>file:/${project.basedir}/serialization.package.list</packageListUrl>
            </link>
        </externalDocumentationLinks>
    </configuration>
</plugin>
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

### 包选项 {id=package-options}

通过 `perPackageOptions` 配置块，可以为匹配 `matchingRegex` 的包单独设置部分选项。

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    <!--  ...  -->
    <configuration>
        <perPackageOptions>
            <packageOptions>
                <matchingRegex>.*api.*</matchingRegex>
                <suppress>false</suppress>
                <reportUndocumented>false</reportUndocumented>
                <skipDeprecated>false</skipDeprecated>
                <documentedVisibilities>
                    <visibility>PUBLIC</visibility>
                    <visibility>PRIVATE</visibility>
                    <visibility>PROTECTED</visibility>
                    <visibility>INTERNAL</visibility>
                    <visibility>PACKAGE</visibility>
                </documentedVisibilities>
            </packageOptions>
        </perPackageOptions>
    </configuration>
</plugin>
```

<deflist collapsible="true">
    <def title="matchingRegex">
        <p>用于匹配包名的正则表达式。</p>
        <p>默认值为 <code>.*</code></p>
 </def>
    <def title="suppress">
        <p>生成文档时是否跳过此包。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="documentedVisibilities">
        <p>指定要为哪些可见性的声明生成文档。</p>
        <p>
            可以包含此包中的 <code>protected</code>、<code>internal</code> 和 <code>private</code> 声明，也可以排除 <code>public</code> 声明，只为内部 API 生成文档。
        </p>
        <p>默认值为 <code>PUBLIC</code></p>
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
        <p>默认值为 <code>false</code></p>
    </def>
</deflist>

### 完整配置 {id=complete-configuration}

以下示例展示了如何同时设置所有可用的配置选项。

```xml
<plugin>
    <groupId>org.jetbrains.dokka</groupId>
    <artifactId>dokka-maven-plugin</artifactId>
    <!--  ...  -->
    <configuration>
        <skip>false</skip>
        <moduleName>${project.artifactId}</moduleName>
        <outputDir>${project.basedir}/target/documentation</outputDir>
        <failOnWarning>false</failOnWarning>
        <suppressObviousFunctions>true</suppressObviousFunctions>
        <suppressInheritedMembers>false</suppressInheritedMembers>
        <offlineMode>false</offlineMode>
        <sourceDirectories>
            <dir>${project.basedir}/src</dir>
        </sourceDirectories>
        <documentedVisibilities>
            <visibility>PUBLIC</visibility>
            <visibility>PRIVATE</visibility>
            <visibility>PROTECTED</visibility>
            <visibility>INTERNAL</visibility>
            <visibility>PACKAGE</visibility>
        </documentedVisibilities>
        <reportUndocumented>false</reportUndocumented>
        <skipDeprecated>false</skipDeprecated>
        <skipEmptyPackages>true</skipEmptyPackages>
        <suppressedFiles>
            <file>/path/to/dir</file>
            <file>/path/to/file</file>
        </suppressedFiles>
        <jdkVersion>8</jdkVersion>
        <languageVersion>1.7</languageVersion>
        <apiVersion>1.7</apiVersion>
        <noStdlibLink>false</noStdlibLink>
        <noJdkLink>false</noJdkLink>
        <includes>
            <include>packages.md</include>
            <include>extra.md</include>
        </includes>
        <classpath>${project.compileClasspathElements}</classpath>
        <samples>
            <dir>${project.basedir}/samples</dir>
        </samples>
        <sourceLinks>
            <link>
                <path>src</path>
                <url>https://github.com/kotlin/dokka/tree/master/src</url>
                <lineSuffix>#L</lineSuffix>
            </link>
        </sourceLinks>
        <externalDocumentationLinks>
            <link>
                <url>https://kotlinlang.org/api/core/kotlin-stdlib/</url>
                <packageListUrl>file:/${project.basedir}/stdlib.package.list</packageListUrl>
            </link>
        </externalDocumentationLinks>
        <perPackageOptions>
            <packageOptions>
                <matchingRegex>.*api.*</matchingRegex>
                <suppress>false</suppress>
                <reportUndocumented>false</reportUndocumented>
                <skipDeprecated>false</skipDeprecated>
                <documentedVisibilities>
                    <visibility>PUBLIC</visibility>
                    <visibility>PRIVATE</visibility>
                    <visibility>PROTECTED</visibility>
                    <visibility>INTERNAL</visibility>
                    <visibility>PACKAGE</visibility>
                </documentedVisibilities>
            </packageOptions>
        </perPackageOptions>
    </configuration>
</plugin>
```
