[//]: # (title: Dokka 入门)

选择项目使用的构建工具，按照下面的步骤生成第一份文档。

<tabs group="build-script">
<tab title="Gradle Kotlin DSL" group-key="kotlin">

> 本指南适用于 Dokka Gradle 插件（DGP）的 v2 模式。DGP 已停止支持 v1 模式。
> 如需从 v1 模式升级到 v2 模式，请参阅[迁移指南](dokka-migration.md)。
>
{style="note"}

**应用 Dokka Gradle 插件**

在项目的根构建脚本中应用 Dokka Gradle 插件（DGP）。

```kotlin
plugins {
    id("org.jetbrains.dokka") version "%dokkaVersion%"
}
```

**为多项目构建生成文档**

为[多项目构建](https://docs.gradle.org/current/userguide/multi_project_builds.html)生成文档时，需要在每个要生成文档的子项目中应用插件。可以选择以下方式之一，让多个子项目使用相同的 Dokka 配置。

* 使用约定插件。
* 如果没有使用约定插件，就在各个子项目中直接配置。

有关如何在多项目构建中共享 Dokka 配置，请参阅[多项目配置](dokka-gradle.md#multi-project-configuration)。

**生成文档**

运行以下 Gradle 任务生成文档。

```bash
./gradlew :dokkaGenerate
```

这个任务既适用于单项目构建，也适用于多项目构建。

要在负责汇总文档的项目中运行 `dokkaGenerate`，请在任务名前加上以 `:` 开头的项目路径。例如：

```bash
./gradlew :dokkaGenerate

// OR

./gradlew :aggregatingProject:dokkaGenerate
```

请使用 `./gradlew :dokkaGenerate` 或 `./gradlew :aggregatingProject:dokkaGenerate`。如果直接运行 `./gradlew dokkaGenerate`，由于任务名前没有项目路径，Gradle 会尝试运行整个构建中的所有 `dokkaGenerate` 任务，可能产生不必要的工作。

你可以选择不同的任务来生成 [HTML](dokka-html.md)、[Javadoc](dokka-javadoc.md)，或[同时生成 HTML 和 Javadoc](dokka-gradle.md#configure-documentation-output-format)。

> 有关如何在 Gradle 中使用 Dokka 的详细信息，请参阅 [Gradle](dokka-gradle.md)。
{style="tip"}

</tab>
<tab title="Gradle Groovy DSL" group-key="groovy">

> 本指南适用于 Dokka Gradle 插件（DGP）的 v2 模式。DGP 已停止支持 v1 模式。
> 如需从 v1 模式升级到 v2 模式，请参阅[迁移指南](dokka-migration.md)。
>
{style="note"}

**应用 Dokka Gradle 插件**

在项目的根构建脚本中应用 Dokka Gradle 插件（DGP）。

```groovy
plugins {
    id 'org.jetbrains.dokka' version '%dokkaVersion%'
}
```

**为多项目构建生成文档**

为[多项目构建](https://docs.gradle.org/current/userguide/multi_project_builds.html)生成文档时，需要在每个要生成文档的子项目中应用插件。可以选择以下方式之一，让多个子项目使用相同的 Dokka 配置。

* 使用约定插件。
* 如果没有使用约定插件，就在各个子项目中直接配置。

有关如何在多项目构建中共享 Dokka 配置，请参阅[多项目配置](dokka-gradle.md#multi-project-configuration)。

**生成文档**

运行以下 Gradle 任务生成文档。

```bash
./gradlew :dokkaGenerate
```

这个任务既适用于单项目构建，也适用于多项目构建。

要在负责汇总文档的项目中运行 `dokkaGenerate`，请在任务名前加上以 `:` 开头的项目路径。例如：

```bash
./gradlew :dokkaGenerate

// OR

./gradlew :aggregatingProject:dokkaGenerate
```

请使用 `./gradlew :dokkaGenerate` 或 `./gradlew :aggregatingProject:dokkaGenerate`。如果直接运行 `./gradlew dokkaGenerate`，由于任务名前没有项目路径，Gradle 会尝试运行整个构建中的所有 `dokkaGenerate` 任务，可能产生不必要的工作。

你可以选择不同的任务来生成 [HTML](dokka-html.md)、[Javadoc](dokka-javadoc.md)，或[同时生成 HTML 和 Javadoc](dokka-gradle.md#configure-documentation-output-format)。

> 有关如何在 Gradle 中使用 Dokka 的详细信息，请参阅 [Gradle](dokka-gradle.md)。
{style="tip"}

</tab>
<tab title="Maven" group-key="mvn">

在 POM 文件的 `plugins` 部分添加 Dokka 的 Maven 插件。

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

运行 `dokka:dokka` 目标即可生成文档。

默认输出目录为 `target/dokka`。

有关如何在 Maven 中使用 Dokka 的详细信息，请参阅 [Maven](dokka-maven.md)。

</tab>
</tabs>
