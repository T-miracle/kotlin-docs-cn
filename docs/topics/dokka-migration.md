[//]: # (title: 迁移到 Dokka Gradle 插件 v2)

> 本页适用于正在使用 DGP v1 并准备迁移到 DGP v2 的项目。从 Dokka 2.1.0 开始，DGP v2 已默认启用。如果你使用的是 Dokka 2.1.0 或更高版本，可以直接阅读 [Dokka Gradle 插件文档](dokka-gradle.md)。
>
{style="note"}

Dokka Gradle 插件（DGP）可以为使用 Gradle 构建的 Kotlin 项目生成完整的 API 文档。

DGP 可以同时处理 Kotlin 的 KDoc 注释和 Java 的 Javadoc 注释，从中提取信息并生成结构化的 [HTML 或 Javadoc](#select-documentation-output-format) 文档。

Dokka Gradle 插件默认启用 v2 模式。这一模式遵循 Gradle 的推荐做法。

* 采用 Gradle 提供的类型，提高性能。
* 使用直观的顶层 DSL 配置，省去逐个配置底层任务的步骤，让构建脚本更简洁易读。
* 采用声明式方式汇总文档，方便管理多项目构建的文档。
* 使用类型安全的插件配置，提高构建脚本的可靠性和可维护性。
* 完整支持 Gradle 的[配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html)和[构建缓存](https://docs.gradle.org/current/userguide/build_cache.html)，提高性能，简化构建工作。

本指南介绍 DGP v2 的变化，以及如何从 v1 模式迁移到 v2 模式。

## 开始之前 {id=before-you-start}

迁移前，请先完成以下准备工作。

### 检查版本要求 {id=verify-supported-versions}

请确保项目满足以下最低版本要求。

| **工具** | **版本** |
|-----------------------------------------------------------------------------------|---------------|
| [Gradle](https://docs.gradle.org/current/userguide/upgrading_version_8.html) | 7.6 或更高版本 |
| [Android Gradle 插件](https://developer.android.com/build/agp-upgrade-assistant) | 7.0 或更高版本 |
| [Kotlin Gradle 插件](https://kotlinlang.org/docs/gradle-configure-project.html) | 1.9 或更高版本 |

### 启用 DGP v2 {id=enable-dgp-v2}

在项目 `build.gradle.kts` 文件的 `plugins {}` 块中，将 Dokka 版本更新为 %dokkaVersion%。

```kotlin
plugins {
    kotlin("jvm") version "2.1.10"
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}
```

也可以通过[版本目录](https://docs.gradle.org/current/userguide/platforms.html#sub:version-catalog)启用 Dokka Gradle 插件 v2。

> DGP v2 默认生成 HTML 文档。要生成 Javadoc 文档或同时生成两种格式的文档，请添加相应的插件。详见[选择文档输出格式](#select-documentation-output-format)。
>
{style="tip"}

### 启用迁移辅助功能 {id=enable-migration-helpers}

在项目的 `gradle.properties` 文件中设置以下 Gradle 属性，同时启用 DGP v2 和迁移辅助功能。

```text
org.jetbrains.dokka.experimental.gradle.pluginMode=V2EnabledWithHelpers
```

> 如果项目还没有 `gradle.properties` 文件，请在项目根目录中创建一个。
>
{style="tip"}

启用这项辅助功能后，即使构建脚本仍然引用 DGP v2 已移除的 v1 任务，也不会因此出现编译错误。

> 迁移辅助功能只负责在你改用新 API 期间维持构建脚本的可用性。具体的迁移工作仍需你自行完成。
>
{style="note"}

迁移完成后，请[关闭迁移辅助功能](#set-the-opt-in-flag)。

### 将项目与 Gradle 同步 {id=sync-your-project-with-gradle}

启用 DGP v2 和迁移辅助功能后，将项目与 Gradle 同步，确保 DGP v2 正确应用。

* 在 IntelliJ IDEA 中，点击 Gradle 工具窗口中的 **Reload All Gradle Projects** ![重新加载按钮](gradle-reload-button.png){width=30}{type="joined"} 按钮。
* 在 Android Studio 中，选择 **File** | **Sync Project with Gradle Files**。

## 迁移项目 {id=migrate-your-project}

将 Dokka Gradle 插件更新到 v2 后，请根据项目情况执行以下迁移步骤。

### 调整配置选项 {id=adjust-configuration-options}

DGP v2 调整了部分 [Gradle 配置选项](dokka-gradle-configuration-options.md)。请根据项目的实际情况修改 `build.gradle.kts` 文件中的配置。

#### DGP v2 中的顶层 DSL 配置 {id=top-level-dsl-configuration-in-dgp-v2}

将 DGP v1 的配置语法替换为 DGP v2 的顶层 `dokka {}` DSL 配置。

DGP v1 中的配置：

```kotlin
tasks.withType<DokkaTask>().configureEach {
    suppressInheritedMembers.set(true)
    failOnWarning.set(true)
    dokkaSourceSets {
        named("main") {
            moduleName.set("Project Name")
            includes.from("README.md")
            sourceLink {
                localDirectory.set(file("src/main/kotlin"))
                remoteUrl.set(URL("https://example.com/src"))
                remoteLineSuffix.set("#L")
            }
        }
    }
}

tasks.dokkaHtml {
    pluginConfiguration<DokkaBase, DokkaBaseConfiguration> {
        customStyleSheets.set(listOf("styles.css"))
        customAssets.set(listOf("logo.png"))
        footerMessage.set("(c) Your Company")
    }
}
```

DGP v2 中的配置：

Gradle 的 Kotlin DSL 使用类型安全的访问器，因此 `build.gradle.kts` 文件的语法与普通 `.kt` 文件（例如自定义 Gradle 插件的源文件）有所不同。

<tabs group="dokka-configuration">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
// build.gradle.kts

dokka {
    moduleName.set("Project Name")
    dokkaPublications.html {
        suppressInheritedMembers.set(true)
        failOnWarning.set(true)
    }
    dokkaSourceSets.main {
        includes.from("README.md")
        sourceLink {
            localDirectory.set(file("src/main/kotlin"))
            remoteUrl("https://example.com/src")
            remoteLineSuffix.set("#L")
        }
    }
    pluginsConfiguration.html {
        customStyleSheets.from("styles.css")
        customAssets.from("logo.png")
        footerMessage.set("(c) Your Company")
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
import org.jetbrains.dokka.gradle.engine.plugins.DokkaHtmlPluginParameters

abstract class CustomPlugin : Plugin<Project> {
    override fun apply(project: Project) {
        project.plugins.apply("org.jetbrains.dokka")

        project.extensions.configure(DokkaExtension::class.java) { dokka ->

            dokka.dokkaPublications.named("html") { publication ->
                publication.suppressInheritedMembers.set(true)
                publication.failOnWarning.set(true)
            }

            dokka.dokkaSourceSets.named("main") { dss ->
                dss.includes.from("README.md")
                dss.sourceLink {
                    it.localDirectory.set(project.file("src/main/kotlin"))
                    it.remoteUrl("https://example.com/src")
                    it.remoteLineSuffix.set("#L")
                }
            }

            dokka.pluginsConfiguration.named("html", DokkaHtmlPluginParameters::class.java) { html ->
                html.customStyleSheets.from("styles.css")
                html.customAssets.from("logo.png")
                html.footerMessage.set("(c) Your Company")
            }
        }
    }
}
```

</tab>
</tabs>

#### 可见性设置 {id=visibility-settings}

将 `documentedVisibilities` 属性中的 `Visibility.PUBLIC` 改为 `VisibilityModifier.Public`。

DGP v1 中的配置：

```kotlin
import org.jetbrains.dokka.DokkaConfiguration.Visibility

// ...
documentedVisibilities.set(
    setOf(Visibility.PUBLIC)
) 
```

DGP v2 中的配置：

```kotlin
import org.jetbrains.dokka.gradle.engine.parameters.VisibilityModifier

// ...
documentedVisibilities.set(
    setOf(VisibilityModifier.Public)
)

// OR

documentedVisibilities(VisibilityModifier.Public)
```

此外，还可以使用 DGP v2 的[实用函数](https://github.com/Kotlin/dokka/blob/v2.3.1/dokka-runners/dokka-gradle-plugin/src/main/kotlin/engine/parameters/HasConfigurableVisibilityModifiers.kt#L14-L16)添加要包含在文档中的可见性级别。

```kotlin
fun documentedVisibilities(vararg visibilities: VisibilityModifier): Unit =
    documentedVisibilities.set(visibilities.asList()) 
```

#### 源码链接 {id=source-links}

在 `dokkaSourceSets.main {}` 块中配置源码链接，让读者能从生成的文档跳转到远程仓库中对应的源码。

DGP v1 中的配置：

```kotlin
tasks.withType<DokkaTask>().configureEach {
    dokkaSourceSets {
        named("main") {
            sourceLink {
                localDirectory.set(file("src/main/kotlin"))
                remoteUrl.set(URL("https://github.com/your-repo"))
                remoteLineSuffix.set("#L")
            }
        }
    }
}
```

DGP v2 中的配置：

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
</tabs>

由于源码链接的配置方式[发生了变化](https://docs.gradle.org/current/userguide/upgrading_version_8.html#deprecated_invalid_url_decoding)，现在请用 `URI` 类代替 `URL` 类来指定远程 URL。

DGP v1 中的配置：

```kotlin
remoteUrl.set(URL("https://github.com/your-repo"))
```

DGP v2 中的配置：

```kotlin
remoteUrl.set(URI("https://github.com/your-repo"))

// or

remoteUrl("https://github.com/your-repo")
```

DGP v2 还提供了两个用于设置 URL 的[实用函数](https://github.com/Kotlin/dokka/blob/220922378e6c68eb148fda2ec80528a1b81478c9/dokka-runners/dokka-gradle-plugin/src/main/kotlin/engine/parameters/DokkaSourceLinkSpec.kt#L82-L96)。

```kotlin
fun remoteUrl(@Language("http-url-reference") value: String): Unit =
    remoteUrl.set(URI(value))

// and

fun remoteUrl(value: Provider<String>): Unit =
    remoteUrl.set(value.map(::URI))
```

#### 外部文档链接 {id=external-documentation-links}

使用 `register()` 方法逐个注册外部文档链接。`externalDocumentationLinks` API 采用这种方式来遵循 Gradle DSL 的约定。

DGP v1 中的配置：

```kotlin
tasks.dokkaHtml {
    dokkaSourceSets {
        configureEach {
            externalDocumentationLink {
                url = URL("https://example.com/docs/")
                packageListUrl = File("/path/to/package-list").toURI().toURL()
            }
        }
    }
}
```

DGP v2 中的配置：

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

#### 自定义资源 {id=custom-assets}

将 [`customAssets`](dokka-html.md#customize-assets) 属性的类型从列表（`var List<File>`）改为文件集合（[`FileCollection`](https://docs.gradle.org/8.10/userguide/lazy_configuration.html#working_with_files_in_lazy_properties)）。

DGP v1 中的配置：

```kotlin
customAssets = listOf(file("example.png"), file("example2.png"))
```

DGP v2 中的配置：

```kotlin
customAssets.from("example.png", "example2.png")
```

#### 输出目录 {id=output-directory}

在 `dokka {}` 块中指定 Dokka 生成的文档的输出目录。

DGP v1 中的配置：

```kotlin
tasks.dokkaHtml {
    outputDirectory.set(layout.buildDirectory.dir("dokkaDir"))
}
```

DGP v2 中的配置：

```kotlin
dokka {
    dokkaPublications.html {
        outputDirectory.set(layout.buildDirectory.dir("dokkaDir"))
    }
}
```

#### 附加文件的输出目录 {id=output-directory-for-additional-files}

单模块和多模块项目都可以在 `dokka {}` 块中指定输出目录并引入附加文件。

DGP v2 统一了单模块和多模块项目的配置方式。现在只需在 `dokka {}` 块内的 `dokkaPublications.html {}` 中指定设置，无需分别配置 `dokkaHtml` 和 `dokkaHtmlMultiModule` 任务。

对于多模块项目，请在根项目的配置中设置输出目录并引入 `README.md` 等附加文件。

DGP v1 中的配置：

```kotlin
tasks.dokkaHtmlMultiModule {
    outputDirectory.set(rootDir.resolve("docs/api/0.x"))
    includes.from(project.layout.projectDirectory.file("README.md"))
}
```

DGP v2 中的配置：

Gradle 的 Kotlin DSL 使用类型安全的访问器，因此 `build.gradle.kts` 文件的语法与普通 `.kt` 文件（例如自定义 Gradle 插件的源文件）有所不同。

<tabs group="dokka-configuration">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
// build.gradle.kts

dokka {
    dokkaPublications.html {
        outputDirectory.set(rootDir.resolve("docs/api/0.x"))
        includes.from(project.layout.projectDirectory.file("README.md"))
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
            dokka.dokkaPublications.named("html") { html ->
                html.outputDirectory.set(project.rootDir.resolve("docs/api/0.x"))
                html.includes.from(project.layout.projectDirectory.file("README.md"))
            }
        }
    }
}
```

</tab>
</tabs>

### 配置 Dokka 插件 {id=configure-dokka-plugins}

使用 JSON 配置内置 Dokka 插件的方式已弃用，请改用类型安全的 DSL。此变更提高了与 Gradle 增量构建系统的兼容性，也改善了对任务输入的跟踪。

DGP v1 中的配置：

DGP v1 需要通过 JSON 手动配置 Dokka 插件。这种方式在为 Gradle 的最新状态检查[注册任务输入](https://docs.gradle.org/current/userguide/incremental_build.html)时会遇到问题。

以下示例展示了[版本管理插件](https://kotl.in/dokka-versioning-plugin)已经弃用的 JSON 配置方式。

```kotlin
tasks.dokkaHtmlMultiModule {
    pluginsMapConfiguration.set(
        mapOf(
            "org.jetbrains.dokka.versioning.VersioningPlugin" to """
                { "version": "1.2", "olderVersionsDir": "$projectDir/dokka-docs" }
                """.trimIndent()
        )
    )
}
```

DGP v2 中的配置：

DGP v2 使用类型安全的 DSL 配置 Dokka 插件。请将配置放在 `pluginsConfiguration {}` 块中。

```kotlin
dokka {
    pluginsConfiguration {
        versioning {
            version.set("1.2")
            olderVersionsDir.set(projectDir.resolve("dokka-docs"))
        }
    }
}
```

有关 DGP v2 的配置示例，请参阅 [Dokka 版本管理插件](https://github.com/Kotlin/dokka/tree/master/examples/gradle-v2/versioning-multimodule-example)。

你可以通过[配置自定义插件](https://github.com/Kotlin/dokka/blob/ae3840edb4e4afd7b3e3768a5fddfe8ec0e08f31/examples/gradle-v2/custom-dokka-plugin-example/demo-library/build.gradle.kts)扩展 DGP v2 的功能，在生成文档时执行额外的处理或调整生成过程。

### 在子项目之间共享 Dokka 配置 {id=share-dokka-configuration-across-subprojects}

DGP v2 不再建议使用 `subprojects {}` 或 `allprojects {}` 在子项目之间共享配置。未来的 Gradle 版本中，这些做法将[导致错误](https://docs.gradle.org/current/userguide/isolated_projects.html)。

根据多模块项目[已有约定插件](#multi-module-projects-with-convention-plugins)还是[尚未使用约定插件](#multi-module-projects-without-convention-plugins)，按照以下步骤共享 Dokka 配置。

共享配置后，可以将多个子项目的文档汇总成一份输出。详见[更新多模块项目的文档汇总方式](#update-documentation-aggregation-in-multi-module-projects)。

> 如需查看多模块项目示例，请访问 [Dokka 的 GitHub 仓库](https://github.com/Kotlin/dokka/tree/master/examples/gradle-v2/multimodule-example)。
>
{style="tip"}

#### 尚未使用约定插件的多模块项目 {id=multi-module-projects-without-convention-plugins}

如果项目没有使用约定插件，可以直接在每个子项目的 `build.gradle.kts` 文件中手动填写相同的配置。这种方式不便于集中管理，但无需额外设置约定插件。

如果希望集中管理配置，也可以在 `buildSrc` 目录中创建一个约定插件，再将它应用到各个子项目。

##### 设置 `buildSrc` 目录 {id=set-up-the-buildsrc-directory}

1. 在项目根目录下创建 `buildSrc` 目录，并在其中创建两个文件。

   * `settings.gradle.kts`
   * `build.gradle.kts`

2. 在 `buildSrc/settings.gradle.kts` 文件中添加以下代码。

   ```kotlin
   rootProject.name = "buildSrc"
   ```

3. 在 `buildSrc/build.gradle.kts` 文件中添加以下代码。

    ```kotlin
    plugins {
        `kotlin-dsl`
    }
    
    repositories {
        mavenCentral()
        gradlePluginPortal()
    }
    
    dependencies {
        implementation("org.jetbrains.dokka:dokka-gradle-plugin:%dokkaVersion%")
    }   
    ```

##### 设置 Dokka 约定插件 {id=set-up-the-dokka-convention-plugin}

设置好 `buildSrc` 目录后，按以下步骤操作。

1. 创建 `buildSrc/src/main/kotlin/dokka-convention.gradle.kts` 文件，用于定义[约定插件](https://docs.gradle.org/current/userguide/custom_plugins.html#sec:convention_plugins)。
2. 在 `dokka-convention.gradle.kts` 文件中添加以下代码。

    ```kotlin
    plugins {
        id("org.jetbrains.dokka") 
    }

    dokka {
        // The shared configuration goes here
    }
    ```

   在 `dokka {}` 块中添加所有子项目共用的 Dokka [配置](#adjust-configuration-options)。这里无需指定 Dokka 版本，因为已经在 `buildSrc/build.gradle.kts` 文件中设置了版本。

##### 将约定插件应用于子项目 {id=apply-the-convention-plugin-to-your-subprojects}

将以下内容添加到每个子项目的 `build.gradle.kts` 文件中，应用 Dokka 约定插件。

```kotlin
plugins {
    id("dokka-convention")
}
```

#### 已有约定插件的多模块项目 {id=multi-module-projects-with-convention-plugins}

如果已经在使用约定插件，请按照 [Gradle 文档](https://docs.gradle.org/current/userguide/custom_plugins.html#sec:convention_plugins)创建一个专用于 Dokka 的约定插件。

然后按步骤[设置 Dokka 约定插件](#set-up-the-dokka-convention-plugin)并[将它应用于各个子项目](#apply-the-convention-plugin-to-your-subprojects)。

### 更新多模块项目的文档汇总方式 {id=update-documentation-aggregation-in-multi-module-projects}

Dokka 可以将多个子项目的文档汇总成一份输出或一个发布物。

如[前文所述](#apply-the-convention-plugin-to-your-subprojects)，汇总之前，必须为所有要生成文档的子项目应用 Dokka 插件。

DGP v2 使用 `dependencies {}` 块代替任务来配置文档汇总。你可以在任意 `build.gradle.kts` 文件中添加这个块。

DGP v1 默认在根项目中隐式配置文档汇总。要在 DGP v2 中实现相同的效果，请在根项目的 `build.gradle.kts` 文件中添加 `dependencies {}` 块。

DGP v1 中的汇总配置：

```kotlin
    tasks.dokkaHtmlMultiModule {
        // ...
    }
```

DGP v2 中的汇总配置：

```kotlin
dependencies {
    dokka(project(":some-subproject:"))
    dokka(project(":another-subproject:"))
}
```

### 更改汇总文档的目录 {id=change-directory-of-aggregated-documentation}

DGP 汇总文档时，会为每个子项目创建单独的子目录。

为了更好地遵循 Gradle 约定，DGP v2 调整了文档汇总机制。现在会保留完整的子项目目录结构，避免在不同位置汇总文档时发生冲突。

DGP v1 中的汇总目录：

DGP v1 会压缩汇总文档的目录层级。例如，在 `:turbo-lib` 项目中汇总文档时，嵌套子项目 `:turbo-lib:maths` 的文档会生成到以下目录。

```text
turbo-lib/build/dokka/html/maths/
```

DGP v2 中的汇总目录：

DGP v2 保留完整的项目结构，确保每个子项目都有唯一的目录。同一份汇总文档现在采用以下结构。

```text
turbo-lib/build/dokka/html/turbo-lib/maths/
```

这项变更避免了同名子项目之间的冲突。不过，目录结构发生变化后，原有的外部链接可能失效，导致 `404` 错误。

#### 恢复 DGP v1 的目录结构 {id=revert-to-the-dgp-v1-directory-behavior}

如果项目依赖 DGP v1 的目录结构，可以手动指定子项目目录来恢复原有行为。请在每个子项目的 `build.gradle.kts` 文件中添加以下配置。

```kotlin
// /turbo-lib/maths/build.gradle.kts

plugins {
    id("org.jetbrains.dokka")
}

dokka {
    // Overrides the subproject directory to match the V1 structure
    modulePath.set("maths")
}
```

### 使用更新后的任务生成文档 {id=generate-documentation-with-the-updated-task}

DGP v2 重命名了用于生成 API 文档的 Gradle 任务。

DGP v1 中的任务：

```text
./gradlew dokkaHtml

// or

./gradlew dokkaHtmlMultiModule
```

DGP v2 中的任务：

```text
./gradlew :dokkaGenerate
```

`dokkaGenerate` 任务会在 `build/dokka/` 目录下生成 API 文档。

在 DGP v2 中，单模块和多模块项目都使用 `dokkaGenerate` 任务。你还可以通过不同的任务生成 HTML、Javadoc 或两种格式的文档。详见[选择文档输出格式](#select-documentation-output-format)。

### 选择文档输出格式 {id=select-documentation-output-format}

> Javadoc 输出格式处于 [Alpha 阶段](https://kotlinlang.org/docs/components-stability.html#stability-levels-explained)。使用时可能遇到缺陷或迁移问题。Dokka 无法保证生成的文档能与接收 Javadoc 作为输入的工具顺利集成。请自行评估使用风险。
>
{style="warning"}

DGP v2 默认输出 HTML 文档。你可以选择生成 HTML 或 Javadoc 格式的 API 文档，也可以同时生成两种格式。

1. 在项目的 `build.gradle.kts` 文件中，将相应的插件 `id` 添加到 `plugins {}` 块中。

   ```kotlin
   plugins {
       // Generates HTML documentation
       id("org.jetbrains.dokka") version "%dokkaVersion%"

       // Generates Javadoc documentation
       id("org.jetbrains.dokka-javadoc") version "%dokkaVersion%"

       // Keeping both plugin IDs generates both formats
   }
   ```

2. 运行相应的 Gradle 任务。

下表列出了各输出格式对应的插件 `id` 和 Gradle 任务。

| | **HTML** | **Javadoc** | **两种格式** |
|-------------|--------------------------------|-------------------------------------|-----------------------------------|
| 插件 `id` | `id("org.jetbrains.dokka")` | `id("org.jetbrains.dokka-javadoc")` | 同时应用 HTML 和 Javadoc 插件 |
| Gradle 任务 | `./gradlew :dokkaGeneratePublicationHtml` | `./gradlew :dokkaGeneratePublicationJavadoc` | `./gradlew :dokkaGenerate` |

> `dokkaGenerate` 会根据已应用的插件生成所有可用格式的文档。同时应用 HTML 和 Javadoc 插件时，仍可运行 `dokkaGeneratePublicationHtml` 只生成 HTML 文档，或运行 `dokkaGeneratePublicationJavadoc` 只生成 Javadoc 文档。
> 
{style="tip"}

在 IntelliJ IDEA 中，你可能还会看到名为 `dokkaGenerateHtml` 的 Gradle 任务。它是 `dokkaGeneratePublicationHtml` 的别名，两者执行的操作完全相同。

### 处理已弃用和已移除的功能 {id=address-deprecations-and-removals}

* **输出格式支持**。DGP v2 仅支持 HTML 和 Javadoc 输出，不再支持 Markdown 和 Jekyll 等实验性格式。
* **收集任务**。`DokkaCollectorTask` 已移除。现在需要分别为各个子项目生成文档，再根据需要[汇总文档](#update-documentation-aggregation-in-multi-module-projects)。

## 完成迁移 {id=finalize-your-migration}

项目迁移后，请执行以下收尾步骤以改善构建性能。

### 设置选择加入标志 {id=set-the-opt-in-flag}

迁移成功后，在项目的 `gradle.properties` 文件中设置以下标志，关闭迁移辅助功能。

```text
org.jetbrains.dokka.experimental.gradle.pluginMode=V2Enabled
```

如果已经移除对 DGP v2 不再提供的 v1 任务的引用，就不应再看到相关的编译错误。

## 启用构建缓存和配置缓存 {id=enable-build-cache-and-configuration-cache}

DGP v2 支持 Gradle 的构建缓存和配置缓存，可提高构建性能。

* 要启用构建缓存，请按照 [Gradle 构建缓存文档](https://docs.gradle.org/current/userguide/build_cache.html#sec:build_cache_enable)中的说明操作。
* 要启用配置缓存，请按照 [Gradle 配置缓存文档](https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:usage:enable)中的说明操作。

## 接下来读什么 {id=what-s-next}

* [查看更多 DGP v2 项目示例](https://github.com/Kotlin/dokka/tree/master/examples/gradle-v2)。
* [开始使用 Dokka](dokka-get-started.md)。
* [深入了解 Dokka 插件](dokka-plugins.md)。
