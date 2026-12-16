[//]: # (title: Dokka Gradle 插件)

> 本指南适用于 Dokka Gradle 插件（DGP）的 v2 模式。DGP 已停止支持 v1 模式。
> 如需从 v1 模式升级到 v2 模式，请参阅[迁移指南](dokka-migration.md)。
>
{style="note"}

对于使用 Gradle 构建的项目，可以用 [Dokka Gradle 插件](https://plugins.gradle.org/plugin/org.jetbrains.dokka)生成文档。

Dokka Gradle 插件（DGP）会自动完成项目的基本配置，提供生成文档的 [Gradle 任务](#generate-documentation)，并允许你通过[配置选项](dokka-gradle-configuration-options.md)自定义输出。

你可以在 [Gradle 示例项目](https://github.com/Kotlin/dokka/tree/2.0.0/examples/gradle-v2)中试用 Dokka，了解如何为不同类型的项目配置它。

## 支持的版本 {id=supported-versions}

请确保项目满足以下最低版本要求。

| **工具** | **版本** |
|-----------------------------------------------------------------------------------|---------------|
| [Gradle](https://docs.gradle.org/current/userguide/upgrading_version_8.html) | 7.6 或更高版本 |
| [Android Gradle 插件](https://developer.android.com/build/agp-upgrade-assistant) | 7.0 或更高版本 |
| [Kotlin Gradle 插件](https://kotlinlang.org/docs/gradle-configure-project.html) | 1.9 或更高版本 |

## 应用 Dokka {id=apply-dokka}

建议通过[插件块](https://docs.gradle.org/current/userguide/plugins.html#sec:plugins_block)应用 Dokka Gradle 插件。在项目的 `build.gradle.kts` 文件中，将插件添加到 `plugins {}` 块中。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
plugins {
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.dokka' version '%dokkaVersion%'
}
```

</tab>
</tabs>

在多项目构建中，需要为每个要生成文档的子项目显式应用该插件。可以在各个子项目中直接配置 Dokka，也可以使用约定插件在子项目之间共享配置。详见[单项目构建](#single-project-configuration)和[多项目构建](#multi-project-configuration)的配置说明。

> * Dokka 在内部使用 [Kotlin Gradle 插件](https://kotlinlang.org/docs/gradle-configure-project.html#apply-the-plugin)自动配置要生成文档的[源码集](https://kotlinlang.org/docs/multiplatform-discover-project.html#source-sets)。请确保已应用 Kotlin Gradle 插件，或[手动配置源码集](dokka-gradle-configuration-options.md#source-set-configuration)。
>
> * 如果在[预编译脚本插件](https://docs.gradle.org/current/userguide/custom_plugins.html#sec:precompiled_plugins)中使用 Dokka，请将 [Kotlin Gradle 插件](https://kotlinlang.org/docs/gradle-configure-project.html#apply-the-plugin)添加为依赖项，以确保 Dokka 正常工作。
>
{style="tip"}

## 启用构建缓存和配置缓存 {id=enable-build-cache-and-configuration-cache}

DGP 支持 Gradle 的构建缓存和配置缓存，可提高构建性能。

* 要启用构建缓存，请按照 [Gradle 构建缓存文档](https://docs.gradle.org/current/userguide/build_cache.html#sec:build_cache_enable)中的说明操作。
* 要启用配置缓存，请按照 [Gradle 配置缓存文档](https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:usage:enable)中的说明操作。

## 生成文档 {id=generate-documentation}

Dokka Gradle 插件内置了对 [HTML](dokka-html.md) 和 [Javadoc](dokka-javadoc.md) 输出格式的支持。

运行以下 Gradle 任务生成文档。

```shell
./gradlew :dokkaGenerate
```

Gradle 任务 `dokkaGenerate` 的主要行为如下。

* 支持为[单项目构建](#single-project-configuration)和[多项目构建](#multi-project-configuration)生成文档。
* 默认生成 HTML 文档。通过[添加相应的插件](#configure-documentation-output-format)，你也可以生成 Javadoc 文档，或同时生成 HTML 和 Javadoc 文档。
* 单项目构建和多项目构建生成的 HTML 文档默认都保存在 `build/dokka/html` 目录中。你可以[通过 `outputDirectory` 更改输出目录](dokka-gradle-configuration-options.md#general-configuration)。

### 配置文档输出格式 {id=configure-documentation-output-format}

> Javadoc 输出格式处于 [Alpha 阶段](https://kotlinlang.org/docs/components-stability.html#stability-levels-explained)。使用时可能遇到缺陷或迁移问题。Dokka 无法保证生成的文档能与接收 Javadoc 作为输入的工具顺利集成。请自行评估使用风险。
>
{style="warning"}

你可以选择生成 HTML 或 Javadoc 格式的 API 文档，也可以同时生成两种格式。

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
   |-------------|-------------------------------------------|----------------------------------------------|-----------------------------------|
   | 插件 `id` | `id("org.jetbrains.dokka")` | `id("org.jetbrains.dokka-javadoc")` | 同时应用 HTML 和 Javadoc 插件 |
   | Gradle 任务 | `./gradlew :dokkaGeneratePublicationHtml` | `./gradlew :dokkaGeneratePublicationJavadoc` | `./gradlew :dokkaGenerate` |

   > `dokkaGenerate` 会根据已应用的插件生成所有可用格式的文档。同时应用 HTML 和 Javadoc 插件时，仍可运行 `dokkaGeneratePublicationHtml` 只生成 HTML 文档，或运行 `dokkaGeneratePublicationJavadoc` 只生成 Javadoc 文档。
    >
    {style="tip"}

在 IntelliJ IDEA 中，你可能还会看到名为 `dokkaGenerateHtml` 的 Gradle 任务。它是 `dokkaGeneratePublicationHtml` 的别名，两者执行的操作完全相同。

### 在多项目构建中汇总文档 {id=aggregate-documentation-output-in-multi-project-builds}

Dokka 可以将多个子项目的文档汇总成一份输出或一个发布物。

汇总之前，必须为所有要生成文档的子项目[应用 Dokka 插件](#apply-the-convention-plugin-to-your-subprojects)。

要汇总多个子项目的文档，请在根项目的 `build.gradle.kts` 文件中添加以下 `dependencies {}` 块。

```kotlin
dependencies {
    dokka(project(":childProjectA:"))
    dokka(project(":childProjectB:"))
}
```

假设项目结构如下。

```text
.
└── parentProject/
    ├── childProjectA/
    │   └── demo/
    │       └── ChildProjectAClass.kt
    └── childProjectB/
        └── demo/
            └── ChildProjectBClass.kt
```

生成的文档会按下图所示的方式汇总。

![汇总多个子项目后的文档页面](dokkaHtmlMultiModule-example.png){width=600}

详见[多项目示例](https://github.com/Kotlin/dokka/tree/2.0.0/examples/gradle-v2/multimodule-example)。

#### 汇总文档的目录结构 {id=directory-of-aggregated-documentation}

DGP 汇总文档时会保留完整的项目结构，确保每个子项目在汇总后的文档中都有独立的子目录。

例如，在 `:turbo-lib` 项目中汇总文档时，嵌套子项目 `:turbo-lib:maths` 的文档会生成到以下目录。

```text
turbo-lib/build/dokka/html/turbo-lib/maths/
```

你也可以手动指定子项目目录来改变这一行为。在每个子项目的 `build.gradle.kts` 文件中添加以下配置。

```kotlin
// /turbo-lib/maths/build.gradle.kts

plugins {
    id("org.jetbrains.dokka")
}

dokka {
    // Overrides the subproject directory
    modulePath.set("maths")
}
```

应用这项配置后，`:turbo-lib:maths` 模块的文档将生成到 `turbo-lib/build/dokka/html/maths/`。

## 构建 `javadoc.jar` {id=build-javadoc-jar}

将库发布到制品仓库时，可能需要提供一个包含库的 API 参考文档的 `javadoc.jar` 文件。

例如，将项目发布到 [Maven Central](https://central.sonatype.org/) 时，[必须](https://central.sonatype.org/publish/requirements/)随项目一起提供 `javadoc.jar`。其他仓库未必有这项要求。

Dokka Gradle 插件没有内置打包任务，但可以通过自定义 Gradle 任务来实现。以下两个任务分别用于打包 [HTML](dokka-html.md) 和 [Javadoc](dokka-javadoc.md) 格式的文档。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
// To generate documentation in HTML
val dokkaHtmlJar by tasks.registering(Jar::class) {
    description = "A HTML Documentation JAR containing Dokka HTML"
    from(tasks.dokkaGeneratePublicationHtml.flatMap { it.outputDirectory })
    archiveClassifier.set("html-doc")
}

// To generate documentation in Javadoc
val dokkaJavadocJar by tasks.registering(Jar::class) {
    description = "A Javadoc JAR containing Dokka Javadoc"
    from(tasks.dokkaGeneratePublicationJavadoc.flatMap { it.outputDirectory })
    archiveClassifier.set("javadoc")
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

```groovy
// To generate documentation in HTML
tasks.register('dokkaHtmlJar', Jar) {
    description = 'A HTML Documentation JAR containing Dokka HTML'
    from(tasks.named('dokkaGeneratePublicationHtml').flatMap { it.outputDirectory })
    archiveClassifier.set('html-doc')
}

// To generate documentation in Javadoc
tasks.register('dokkaJavadocJar', Jar) {
    description = 'A Javadoc JAR containing Dokka Javadoc'
    from(tasks.named('dokkaGeneratePublicationJavadoc').flatMap { it.outputDirectory })
    archiveClassifier.set('javadoc')
}
```

</tab>
</tabs>

> 如果你将库发布到 Maven Central，可以使用 [javadoc.io](https://javadoc.io/) 等服务免费托管库的 API 文档，无需额外配置。这些服务直接从 `javadoc.jar` 中读取文档页面。[这个示例](https://javadoc.io/doc/com.trib3/server/latest/index.html)展示了托管 HTML 格式文档的效果。
>
{style="tip"}

## 配置示例 {id=configuration-examples}

不同类型的项目在应用和配置 Dokka 时略有差异，但可用的[配置选项](dokka-gradle-configuration-options.md)相同。

如果项目结构简单，只有根目录中的一个 `build.gradle.kts` 或 `build.gradle` 文件，请参阅[单项目配置](#single-project-configuration)。

如果构建包含多个子项目，不同层级的目录中都有 `build.gradle.kts` 或 `build.gradle` 文件，请参阅[多项目配置](#multi-project-configuration)。

### 单项目配置 {id=single-project-configuration}

单项目构建通常只有根目录中的一个 `build.gradle.kts` 或 `build.gradle` 文件。项目既可以面向单个平台，也可以面向多个平台。典型结构如下。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

单平台项目：

```text
.
├── build.gradle.kts
└── src/
    └── main/
        └── kotlin/
            └── HelloWorld.kt
```

多平台项目：

```text
.
├── build.gradle.kts
└── src/
    ├── commonMain/
    │   └── kotlin/
    │       └── Common.kt
    ├── jvmMain/
    │   └── kotlin/
    │       └── JvmUtils.kt
    └── nativeMain/
        └── kotlin/
            └── NativeUtils.kt
```

</tab>
<tab title="Groovy" group-key="groovy">

单平台项目：

```text
.
├── build.gradle
└── src/
    └── main/
        └── kotlin/
            └── HelloWorld.kt
```

多平台项目：

```text
.
├── build.gradle
└── src/
    ├── commonMain/
    │   └── kotlin/
    │       └── Common.kt
    ├── jvmMain/
    │   └── kotlin/
    │       └── JvmUtils.kt
    └── nativeMain/
        └── kotlin/
            └── NativeUtils.kt
```

</tab>
</tabs>

在根目录的 `build.gradle.kts` 文件中应用 Dokka Gradle 插件，并通过顶层 `dokka {}` DSL 进行配置。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

```kotlin
plugins {
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}

dokka {
    dokkaPublications.html {
        moduleName.set("MyProject")
        outputDirectory.set(layout.buildDirectory.dir("documentation/html"))
        includes.from("README.md")
   }

    dokkaSourceSets.main {
        sourceLink {
            localDirectory.set(file("src/main/kotlin"))
            remoteUrl.set(URI("https://github.com/your-repo"))
            remoteLineSuffix.set("#L")
        }
    }
}
```

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

在 `./build.gradle` 中添加以下内容。

```groovy
plugins {
    id 'org.jetbrains.dokka' version '%dokkaVersion%'
}

dokka {
    dokkaPublications {
        html {
            moduleName.set("MyProject")
            outputDirectory.set(layout.buildDirectory.dir("documentation/html"))
            includes.from("README.md")
        }
    }

    dokkaSourceSets {
        named("main") {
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

此配置会为项目应用 Dokka，设置文档输出目录并定义主源码集。你还可以在同一个 `dokka {}` 块中添加自定义资源、可见性过滤规则或插件配置。详见[配置选项](dokka-gradle-configuration-options.md)。

### 多项目配置 {id=multi-project-configuration}

[多项目构建](https://docs.gradle.org/current/userguide/multi_project_builds.html)通常在不同层级的目录中包含多个 `build.gradle.kts` 文件，结构类似于下面的示例。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```text
.
├── build.gradle.kts
├── settings.gradle.kts
├── subproject-A/
│   ├── build.gradle.kts
│   └── src/
│       └── main/
│           └── kotlin/
│               └── HelloFromA.kt
└── subproject-B/
    ├── build.gradle.kts
    └── src/
        └── main/
            └── kotlin/
                └── HelloFromB.kt
```

</tab>
<tab title="Groovy" group-key="groovy">

```text
.
├── build.gradle
├── settings.gradle
├── subproject-A/
│   ├── build.gradle
│   └── src/
│       └── main/
│           └── kotlin/
│               └── HelloFromA.kt
└── subproject-B/
    ├── build.gradle
    └── src/
        └── main/
            └── kotlin/
                └── HelloFromB.kt
```

</tab>
</tabs>

单项目构建和多项目构建采用相同的[配置模型，都使用顶层 `dokka {}` DSL](#single-project-configuration)。

在多项目构建中，有两种方式可以配置 Dokka。

* **[通过约定插件共享配置](#shared-configuration-via-a-convention-plugin)（推荐）**。定义一个约定插件并将它应用于所有子项目，以便集中管理 Dokka 设置。

* **[手动配置](#manual-configuration)**。在每个子项目中应用 Dokka 插件并重复编写相同的 `dokka {}` 块。此方法无需使用约定插件。

配置好各个子项目后，可以将多个子项目的文档汇总成一份输出。详见[在多项目构建中汇总文档](#aggregate-documentation-output-in-multi-project-builds)。

> 如需查看多项目示例，请访问 [Dokka 的 GitHub 仓库](https://github.com/Kotlin/dokka/tree/master/examples/gradle-v2/multimodule-example)。
>
{style="tip"}

#### 通过约定插件共享配置 {id=shared-configuration-via-a-convention-plugin}

按以下步骤设置约定插件，并将它应用于各个子项目。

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

设置好 `buildSrc` 目录后，就可以设置 Dokka 约定插件了。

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

   在 `dokka {}` 块中添加所有子项目共用的 Dokka [配置](dokka-gradle-configuration-options.md)。这里无需指定 Dokka 版本，因为已经在 `buildSrc/build.gradle.kts` 文件中设置了版本。

##### 将约定插件应用于子项目 {id=apply-the-convention-plugin-to-your-subprojects}

将以下内容添加到每个子项目的 `build.gradle.kts` 文件中，应用 Dokka 约定插件。

```kotlin
plugins {
    id("dokka-convention")
}
```

#### 手动配置 {id=manual-configuration}

如果项目没有使用约定插件，可以手动将同一个 `dokka {}` 块复制到各个子项目中，复用相同的 Dokka 配置。

1. 在每个子项目的 `build.gradle.kts` 文件中应用 Dokka 插件。

   ```kotlin
   plugins {
       id("org.jetbrains.dokka") version "%dokkaVersion%"
   }
   ```

2. 在每个子项目的 `dokka {}` 块中声明共享配置。由于没有约定插件集中管理配置，需要在各个子项目中重复填写所有共用的选项。详见[配置选项](dokka-gradle-configuration-options.md)。

#### 父项目配置 {id=parent-project-configuration}

在多项目构建中，可以在根项目中统一设置适用于整份文档的选项，包括输出格式、输出目录、文档中的子项目名称、如何汇总所有子项目的文档以及其他[配置选项](dokka-gradle-configuration-options.md)。

```kotlin
plugins {
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}

dokka {
    // Sets properties for the whole project
    dokkaPublications.html {
        moduleName.set("My Project")
        outputDirectory.set(layout.buildDirectory.dir("docs/html"))
        includes.from("README.md")
    }

    dokkaSourceSets.configureEach {
        documentedVisibilities.set(setOf(VisibilityModifier.Public)) // OR documentedVisibilities(VisibilityModifier.Public)
    }
}

// Aggregates subproject documentation
dependencies {
    dokka(project(":childProjectA"))
    dokka(project(":childProjectB"))
}
```

此外，需要自定义配置的子项目可以有自己的 `dokka {}` 块。下面的子项目应用了 Dokka 插件，自定义了子项目名称，还引入了自身 `README.md` 文件中的补充文档。

```kotlin
// subproject/build.gradle.kts
plugins {
    id("org.jetbrains.dokka")
}

dokka {
    dokkaPublications.html {
        moduleName.set("Child Project A")
        includes.from("README.md")
    }
}
```
