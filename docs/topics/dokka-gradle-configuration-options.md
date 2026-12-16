[//]: # (title: Dokka Gradle 配置选项)

Dokka 提供了丰富的配置选项，方便你调整文档的生成方式和阅读体验。

下面逐一介绍各组配置选项并给出示例。你也可以直接查看包含[全部配置选项](#complete-configuration)的示例。

有关如何在单项目构建和多项目构建中使用配置块，请参阅[配置示例](dokka-gradle.md#configuration-examples)。

### 常规配置 {id=general-configuration}

下面的示例展示了 Dokka Gradle 插件的常规配置。

* 使用顶层 `dokka {}` DSL 进行配置。
* 在 DGP 中，通过 `dokkaPublications {}` 块声明 Dokka 发布物的配置。
* 默认发布物为 [`html`](dokka-html.md) 和 [`javadoc`](dokka-javadoc.md)。

* Gradle 的 Kotlin DSL 使用类型安全的访问器，因此 `build.gradle.kts` 文件的语法与普通 `.kt` 文件（例如用 Kotlin 编写自定义插件的文件）有所不同。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
plugins {
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}

dokka {
    dokkaPublications.html {
        moduleName.set(project.name)
        moduleVersion.set(project.version.toString())
        // Standard output directory for HTML documentation
        outputDirectory.set(layout.buildDirectory.dir("dokka/html"))
        failOnWarning.set(false)
        suppressInheritedMembers.set(false)
        suppressObviousFunctions.set(true)
        offlineMode.set(false)
        includes.from("packages.md", "extra.md")

        // Output directory for additional files
        // Use this block instead of the standard when you
        // want to change the output directory and include extra files
        outputDirectory.set(rootDir.resolve("docs/api/0.x"))

        // Use fileTree to add multiple files
        includes.from(
            fileTree("docs") {
                include("**/*.md")
            }
        )
    }
}
```

有关文件操作的详细信息，请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/working_with_files.html#sec:file_trees)。

</tab>
<tab title="Kotlin 自定义插件" group-key="kotlin custom">

```kotlin
// CustomPlugin.kt

import org.gradle.api.Plugin
import org.gradle.api.Project
import org.jetbrains.dokka.gradle.DokkaExtension

abstract class CustomPlugin : Plugin<Project> {
    override fun apply(project: Project) {
        project.plugins.apply("org.jetbrains.dokka")

        project.extensions.configure(DokkaExtension::class.java) { dokka ->

            dokka.moduleName.set(project.name)
            dokka.moduleVersion.set(project.version.toString())

            dokka.dokkaPublications.named("html") { publication ->
                // Standard output directory for HTML documentation
                publication.outputDirectory.set(project.layout.buildDirectory.dir("dokka/html"))
                publication.failOnWarning.set(true)
                publication.suppressInheritedMembers.set(true)
                publication.offlineMode.set(false)
                publication.suppressObviousFunctions.set(true)
                publication.includes.from("packages.md", "extra.md")

                // Output directory for additional files
                // Use this instead of the standard block when you
                // want to change the output directory and include extra files
                html.outputDirectory.set(project.rootDir.resolve("docs/api/0.x"))
            }
        }
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.dokka' version '%dokkaVersion%'
}

dokka {
    dokkaPublications {
        html {
            // Sets general module information
            moduleName.set(project.name)
            moduleVersion.set(project.version.toString())

            // Standard output directory for HTML documentation
            outputDirectory.set(layout.buildDirectory.dir("dokka/html"))

            // Core Dokka options
            failOnWarning.set(false)
            suppressInheritedMembers.set(false)
            suppressObviousFunctions.set(true)
            offlineMode.set(false)
            includes.from(files("packages.md", "extra.md"))

            // Output directory for additional files
            // Use this block instead of the standard when you want to
            // change the output directory and include extra files
            outputDirectory.set(file("$rootDir/docs/api/0.x"))
        }
    }
}
```

</tab>
</tabs>

<deflist collapsible="true">
    <def title="moduleName">
        <p>
           项目文档的显示名称，出现在目录、导航、页眉和日志消息中。对于多项目构建，汇总文档中各子项目对应的章节标题取自该子项目的 <code>moduleName</code>。
        </p>
        <p>默认使用 Gradle 项目名称。</p>
    </def>
    <def title="moduleVersion">
        <p>
            生成的文档中显示的子项目版本。单项目构建将它用作项目版本。多项目构建在汇总文档时使用各个子项目的 <code>moduleVersion</code>。
        </p>
        <p>默认使用 Gradle 项目版本。</p>
    </def>
    <def title="outputDirectory">
        <p>生成的文档的存放目录。</p>
        <p>此设置适用于 <code>dokkaGenerate</code> 任务生成的所有文档格式，包括 HTML、Javadoc 等。</p>
        <p>默认值为 <code>build/dokka/html</code></p>
        <p><b>附加文件的输出目录</b></p>
        <p>单项目构建和多项目构建都可以指定输出目录并引入附加文件。对于多项目构建，请在根项目的配置中设置输出目录并引入附加文件。
        </p>
    </def>
    <def title="failOnWarning">
        <p>
            生成文档时如果出现警告，是否让构建失败。Dokka 会先输出所有错误和警告再结束任务。
        </p>
        <p>此选项适合与 <code>reportUndocumented</code> 配合使用。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="suppressInheritedMembers">
        <p>是否省略当前类中未显式重写的继承成员。</p>
        <p>
            此选项可以省略继承的 <code>equals</code>、<code>hashCode</code> 和 <code>toString</code> 等函数。要省略 <code>dataClass.componentN</code> 和 <code>dataClass.copy</code> 等合成函数，请使用 <code>suppressObviousFunctions</code>。
        </p>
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
    <def title="offlineMode">
        <p>是否启用离线模式，停止通过网络解析远程文件和链接。</p>
        <p>
            受影响的资源包括用于生成外部文档链接的包列表。例如，Dokka 借助包列表为标准库中的类生成可点击的链接。
        </p>
        <p>
            设为 <code>true</code> 有时可以显著缩短构建时间，但也可能影响文档质量和阅读体验。例如，Dokka 可能无法解析标准库等依赖项中的类和成员的链接。
        </p>
        <p>你可以在本地缓存下载的文件，并将本地路径提供给 Dokka。详见 <code><a href="#external-documentation-links-configuration">externalDocumentationLinks</a></code> 部分。</p>
        <p>默认值为 <code>false</code></p>
    </def>
     <def title="includes">
        <p>
            包含<a href="dokka-module-and-package-docs.md">子项目和包文档</a>的 Markdown 文件列表。这些文件必须符合<a href="dokka-module-and-package-docs.md#file-format">规定的格式</a>。
        </p>
        <p>Dokka 会解析指定文件的内容，将其作为子项目和包的说明嵌入文档。</p>
        <p>
            有关配置方式和使用示例，请参阅 <a href="https://github.com/Kotlin/dokka/blob/master/examples/gradle-v2/basic-gradle-example/build.gradle.kts">Dokka Gradle 示例</a>。
        </p>
    </def>
</deflist>

### 源码集配置 {id=source-set-configuration}

Dokka 允许你为 [Kotlin 源码集](https://kotlinlang.org/docs/multiplatform-discover-project.html#source-sets)单独配置部分选项。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
import org.jetbrains.dokka.gradle.engine.parameters.VisibilityModifier

dokka {
    // ..
    // General configuration section
    // ..

    // Source sets configuration
    dokkaSourceSets {
        // Example: Configuration exclusive to the 'linux' source set
        named("linux") {
            dependentSourceSets{named("native")}
            sourceRoots.from(file("linux/src"))
        }

        configureEach {
            suppress.set(false)
            displayName.set(name)
            documentedVisibilities.set(setOf(VisibilityModifier.Public)) // OR documentedVisibilities(VisibilityModifier.Public)
            reportUndocumented.set(false)
            skipEmptyPackages.set(true)
            skipDeprecated.set(false)
            suppressGeneratedFiles.set(true)
            jdkVersion.set(8)
            languageVersion.set("1.7")
            apiVersion.set("1.7")
            sourceRoots.from(file("src"))
            classpath.from(file("libs/dependency.jar"))
            samples.from("samples/Basic.kt", "samples/Advanced.kt")

            sourceLink {
                // Source link section
            }
            perPackageOption {
                // Package options section
            }
            externalDocumentationLinks {
                // External documentation links section
            }
        }
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
import org.jetbrains.dokka.gradle.engine.parameters.VisibilityModifier

dokka {
    // ..
    // General configuration section
    // ..

    // Source sets configuration
    dokkaSourceSets {
        // Example: Configuration exclusive to the 'linux' source set
        named("linux") {
            dependentSourceSets { named("native") }
            sourceRoots.from(file("linux/src"))
        }

        configureEach {
            suppress.set(false)
            displayName.set(name)
            documentedVisibilities.set([VisibilityModifier.Public] as Set) // OR documentedVisibilities(VisibilityModifier.Public)
            reportUndocumented.set(false)
            skipEmptyPackages.set(true)
            skipDeprecated.set(false)
            suppressGeneratedFiles.set(true)
            jdkVersion.set(8)
            languageVersion.set("1.7")
            apiVersion.set("1.7")
            sourceRoots.from(file("src"))
            classpath.from(file("libs/dependency.jar"))
            samples.from("samples/Basic.kt", "samples/Advanced.kt")

            sourceLink {
                // Source link section
            }
            perPackageOption {
                // Package options section
            }
            externalDocumentationLinks {
                // External documentation links section
            }
        }
    }
}
```

</tab>
</tabs>

<deflist collapsible="true">
    <def title="suppress">
        <p>生成文档时是否跳过此源码集。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="displayName">
        <p>此源码集的显示名称。</p>
        <p>
            该名称既会对外显示，例如读者能在文档中看到源码集名称，也会在内部使用，例如出现在 <code>reportUndocumented</code> 的日志消息中。
        </p>
        <p>默认根据 Kotlin Gradle 插件提供的信息推断。</p>
    </def>
    <def title="documentedVisibilities">
        <p>指定要为哪些可见性的声明生成文档。</p>
        <p>
            可以包含 <code>protected</code>、<code>internal</code> 和 <code>private</code> 声明，也可以排除 <code>public</code> 声明，只为内部 API 生成文档。
        </p>
        <p>
            还可以使用 Dokka 的 <a href="https://github.com/Kotlin/dokka/blob/v2.3.1/dokka-runners/dokka-gradle-plugin/src/main/kotlin/engine/parameters/HasConfigurableVisibilityModifiers.kt"><code>documentedVisibilities()</code> 函数</a>添加要包含的可见性级别。
        </p>
        <p>可以按包单独配置。</p>
        <p>默认值为 <code>VisibilityModifier.Public</code></p>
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
        <p>默认值为 <code>true</code></p>
    </def>
    <def title="skipDeprecated">
        <p>是否跳过标有 <code>@Deprecated</code> 的声明。</p>
        <p>可以按包单独配置。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="suppressGeneratedFiles">
        <p>生成文档时是否排除自动生成的文件。</p>
        <p>
            Dokka 假定自动生成的文件位于 <code>{project}/{buildDir}/generated</code> 目录下。
        </p>
        <p>
            设为 <code>true</code> 相当于将该目录下的所有文件添加到 <code>suppressedFiles</code> 中。你也可以手动配置此选项。
        </p>
        <p>默认值为 <code>true</code></p>
    </def>
    <def title="suppressAnnotatedWith">
        <p>用于排除声明的注解完全限定名（FQN）集合。</p>
        <p>
            如果声明带有列表中的任一注解，生成的文档就不会包含该声明。
        </p>
    </def>
    <def title="jdkVersion">
        <p>为 Java 类型生成外部文档链接时使用的 JDK 版本。</p>
        <p>
            例如，如果公有声明的签名中使用了 <code>java.util.UUID</code>，并且此选项设为 <code>8</code>，Dokka 就会为该类型生成指向 <a href="https://docs.oracle.com/javase/8/docs/api/java/util/UUID.html">JDK 8 Javadoc</a> 的链接。
        </p>
        <p>默认值为 `8`</p>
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
    <def title="sourceRoots">
        <p>
            要分析并为其生成文档的源码根路径。可以指定目录，也可以指定单个 <code>.kt</code> 或 <code>.java</code> 文件。
        </p>
        <p>默认根据 Kotlin Gradle 插件提供的信息推断源码根路径。</p>
    </def>
    <def title="classpath">
        <p>分析源码和运行交互式示例时使用的类路径。</p>
        <p>如果 Dokka 未能自动识别或解析依赖项中的某些类型，可以设置此选项。</p>
        <p>支持 <code>.jar</code> 和 <code>.klib</code> 文件。</p>
        <p>默认根据 Kotlin Gradle 插件提供的信息推断类路径。</p>
    </def>
    <def title="samples">
        <p>
            包含示例函数的目录或文件列表。可以通过 <a href="https://kotlinlang.org/docs/kotlin-doc.html#sample-identifier">KDoc 的 @sample 标签</a>引用这些函数。
        </p>
    </def>
</deflist>

### 源码链接配置 {id=source-link-configuration}

在 `dokkaSourceSets.main {}` 块中配置源码链接，方便读者在远程仓库中找到每个声明的源码。

使用 `sourceLinks {}` 配置块，可以为每个声明的签名添加 `source` 链接。链接指向 `remoteUrl` 指定的位置，并包含具体行号。你可以通过 `remoteLineSuffix` 配置行号的前缀。


示例见 `kotlinx.coroutines` 中 [`count()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/count.html) 函数的文档。

Gradle 的 Kotlin DSL 使用类型安全的访问器，因此 `build.gradle.kts` 文件的语法与普通 `.kt` 文件（例如自定义 Gradle 插件的源文件）有所不同。

<tabs group="dokka-configuration">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
// build.gradle.kts

dokka {
    dokkaSourceSets.main {
        sourceLink {
            localDirectory.set(file("src/main/kotlin"))
            remoteUrl("https://github.com/your-repo")
            remoteLineSuffix.set("#L")
        }
    }
}
```

</tab>
<tab title="Kotlin 自定义插件" group-key="kotlin custom">

```kotlin
// CustomPlugin.kt

import org.gradle.api.Plugin
import org.gradle.api.Project
import org.jetbrains.dokka.gradle.DokkaExtension

abstract class CustomPlugin : Plugin<Project> {
    override fun apply(project: Project) {
        project.plugins.apply("org.jetbrains.dokka")
        project.extensions.configure(DokkaExtension::class.java) { dokka ->
            dokka.dokkaSourceSets.named("main") { dss ->
                dss.includes.from("README.md")
                dss.sourceLink {
                    it.localDirectory.set(project.file("src/main/kotlin"))
                    it.remoteUrl("https://example.com/src")
                    it.remoteLineSuffix.set("#L")
                }
            }
        }
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
dokka {
    dokkaSourceSets {
        main {
            sourceLink {
                localDirectory.set(file("src/main/kotlin"))
                remoteUrl.set(new URI("https://github.com/your-repo"))
                remoteLineSuffix.set("#L")
            }
        }
    }
}
```

</tab>
</tabs>

<deflist collapsible="true">
    <def title="localDirectory">
        <p>
            本地源码目录的路径，必须相对于当前项目的根目录。
        </p>
    </def>
    <def title="remoteUrl">
        <p>
            读者可以访问的源码托管服务的 URL，例如 GitHub、GitLab、Bitbucket 或其他能为源文件提供稳定 URL 的托管服务上的地址。Dokka 使用该 URL 生成声明的源码链接。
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
        <p>默认值为 <code>#L</code></p>
    </def>
</deflist>

### 包选项 {id=package-options}

通过 `perPackageOption` 配置块，可以为匹配 `matchingRegex` 的包单独设置部分选项。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
import org.jetbrains.dokka.gradle.engine.parameters.VisibilityModifier

dokka {
    dokkaPublications.html {
        dokkaSourceSets.configureEach {
            perPackageOption {
                matchingRegex.set(".*api.*")
                suppress.set(false)
                skipDeprecated.set(false)
                reportUndocumented.set(false)
                documentedVisibilities.set(setOf(VisibilityModifier.Public)) // OR documentedVisibilities(VisibilityModifier.Public)
            }
        }
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
import org.jetbrains.dokka.gradle.engine.parameters.VisibilityModifier

dokka {
    dokkaPublications {
        html {
            dokkaSourceSets.configureEach {
                perPackageOption {
                    matchingRegex.set(".*api.*")
                    suppress.set(false)
                    skipDeprecated.set(false)
                    reportUndocumented.set(false)
                    documentedVisibilities.set([VisibilityModifier.Public] as Set)
                }
            }
        }
    }
}
```

</tab>
</tabs>

<deflist collapsible="true">
    <def title="matchingRegex">
        <p>用于匹配包名的正则表达式。</p>
        <p>默认值为 <code>.*</code></p>
    </def>
    <def title="suppress">
        <p>生成文档时是否跳过此包。</p>
        <p>默认值为 <code>false</code></p>
    </def>
    <def title="skipDeprecated">
        <p>是否跳过标有 <code>@Deprecated</code> 的声明。</p>
        <p>可在源码集级别配置此选项。</p>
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
        <p>
            还可以使用 Dokka 的 <a href="https://github.com/Kotlin/dokka/blob/v2.0.0/dokka-runners/dokka-gradle-plugin/src/main/kotlin/engine/parameters/HasConfigurableVisibilityModifiers.kt#L14-L16"><code>documentedVisibilities()</code> 函数</a>添加要包含的可见性级别。
        </p>
        <p>可在源码集级别配置此选项。</p>
        <p>默认值为 <code>VisibilityModifier.Public</code></p>
    </def>
</deflist>

### 外部文档链接配置 {id=external-documentation-links-configuration}

通过 `externalDocumentationLinks {}` 配置块，可以为依赖项创建指向外部托管文档的链接。

例如，默认情况下，文档中来自 `kotlinx.serialization` 的类型无法点击，看上去就像未能解析一样。由于 `kotlinx.serialization` 的 API 参考文档由 Dokka 构建并[发布在 kotlinlang.org 上](https://kotlinlang.org/api/kotlinx.serialization/)，你可以为它配置外部文档链接。这样，Dokka 就能解析这些类型并为它们生成可点击的链接。

Dokka 默认已为 Kotlin 标准库、JDK、Android SDK 和 AndroidX 配置外部文档链接。

请使用 `register()` 方法逐个注册外部文档链接。`externalDocumentationLinks` API 采用这种方式来遵循 Gradle DSL 的约定。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
dokka {
    dokkaSourceSets.configureEach {
        externalDocumentationLinks.register("example-docs") {
            url("https://example.com/docs/")
            packageListUrl("https://example.com/docs/package-list")
        }
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
dokka {
    dokkaSourceSets.configureEach {
        externalDocumentationLinks.register("example-docs") {
            url.set(new URI("https://example.com/docs/"))
            packageListUrl.set(new URI("https://example.com/docs/package-list"))
        }
    }
}
```

</tab>
</tabs>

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
            包列表包含文档和项目本身的信息，例如子项目名和包名。
        </p>
        <p>也可以指定本地缓存的文件，避免发起网络请求。</p>
    </def>
</deflist>

### 完整配置 {id=complete-configuration}

以下示例展示了如何同时设置所有可用的配置选项。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
import org.jetbrains.dokka.gradle.engine.parameters.VisibilityModifier

plugins {
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}

dokka {
    dokkaPublications.html {
        moduleName.set(project.name)
        moduleVersion.set(project.version.toString())
        outputDirectory.set(layout.buildDirectory.dir("dokka/html"))
        failOnWarning.set(false)
        suppressInheritedMembers.set(false)
        suppressObviousFunctions.set(true)
        offlineMode.set(false)
        includes.from("packages.md", "extra.md")
   }

    dokkaSourceSets {
        // Example: Configuration exclusive to the 'linux' source set
        named("linux") {
            dependentSourceSets{named("native")}
            sourceRoots.from(file("linux/src"))
        }

        configureEach {
            suppress.set(false)
            displayName.set(name)
            documentedVisibilities.set(setOf(VisibilityModifier.Public)) // OR documentedVisibilities(VisibilityModifier.Public)
            reportUndocumented.set(false)
            skipEmptyPackages.set(true)
            skipDeprecated.set(false)
            suppressGeneratedFiles.set(true)
            jdkVersion.set(8)
            languageVersion.set("1.7")
            apiVersion.set("1.7")
            sourceRoots.from(file("src"))
            classpath.from(file("libs/dependency.jar"))
            samples.from("samples/Basic.kt", "samples/Advanced.kt")

            sourceLink {
                localDirectory.set(file("src/main/kotlin"))
                remoteUrl("https://example.com/src")
                remoteLineSuffix.set("#L")
            }

            externalDocumentationLinks {
                url = URL("https://example.com/docs/")
                packageListUrl = File("/path/to/package-list").toURI().toURL()
            }

            perPackageOption {
                matchingRegex.set(".*api.*")
                suppress.set(false)
                skipDeprecated.set(false)
                reportUndocumented.set(false)
                documentedVisibilities.set(
                    setOf(
                        VisibilityModifier.Public,
                        VisibilityModifier.Private,
                        VisibilityModifier.Protected,
                        VisibilityModifier.Internal,
                        VisibilityModifier.Package
                    )
                )
            }
        }
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
import org.jetbrains.dokka.gradle.engine.parameters.VisibilityModifier

plugins {
    id 'org.jetbrains.dokka' version '%dokkaVersion%'
}

dokka {
    dokkaPublications {
        html {
            moduleName.set(project.name)
            moduleVersion.set(project.version.toString())
            outputDirectory.set(layout.buildDirectory.dir("dokka/html"))
            failOnWarning.set(false)
            suppressInheritedMembers.set(false)
            suppressObviousFunctions.set(true)
            offlineMode.set(false)
            includes.from("packages.md", "extra.md")
        }
    }

    dokkaSourceSets {
        // Example: Configuration exclusive to the 'linux' source set
        named("linux") {
            dependentSourceSets { named("native") }
            sourceRoots.from(file("linux/src"))
        }

        configureEach {
            suppress.set(false)
            displayName.set(name)
            documentedVisibilities.set([VisibilityModifier.Public] as Set)
            reportUndocumented.set(false)
            skipEmptyPackages.set(true)
            skipDeprecated.set(false)
            suppressGeneratedFiles.set(true)
            jdkVersion.set(8)
            languageVersion.set("1.7")
            apiVersion.set("1.7")
            sourceRoots.from(file("src"))
            classpath.from(file("libs/dependency.jar"))
            samples.from("samples/Basic.kt", "samples/Advanced.kt")

            sourceLink {
                localDirectory.set(file("src/main/kotlin"))
                remoteUrl.set(new URI("https://example.com/src"))
                remoteLineSuffix.set("#L")
            }

            externalDocumentationLinks {
                url.set(new URI("https://example.com/docs/"))
                packageListUrl.set(new File("/path/to/package-list").toURI().toURL())
            }

            perPackageOption {
                matchingRegex.set(".*api.*")
                suppress.set(false)
                skipDeprecated.set(false)
                reportUndocumented.set(false)
                documentedVisibilities.set([
                        VisibilityModifier.Public,
                        VisibilityModifier.Private,
                        VisibilityModifier.Protected,
                        VisibilityModifier.Internal,
                        VisibilityModifier.Package
                ] as Set)
            }
        }
    }
}
```

</tab>
</tabs>
