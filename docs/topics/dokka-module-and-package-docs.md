[//]: # (title: 模块和包的文档)

你可以用单独的 Markdown 文件为整个子项目及其包含的包编写文档。

## 文件格式 {id=file-format}

在 Markdown 文件中，子项目的整体说明和各个包的说明都以相应的一级标题开头。标题**必须**采用规定的格式。子项目用 `Module <module name>`，包用 `Package <package qualified name>`。尖括号中的占位符分别代表模块名和包的完全限定名。

一个文件中可以只写子项目文档或只写包文档，也可以两者都写。你甚至可以为每个子项目或每个包单独创建一个 Markdown 文件。

通过 [Markdown 语法](https://www.markdownguide.org/basic-syntax/)，你可以使用以下格式。

* 一级至六级标题
* 粗体或斜体强调
* 链接
* 行内代码
* 代码块
* 块引用

下面的文件同时包含子项目文档和包文档。

```text
# Module kotlin-demo

This content appears under your subproject name.

# Package org.jetbrains.kotlin.demo

This content appears under your package name in the packages list.
It also appears under the first-level heading on your package's page.

## Level 2 heading for package org.jetbrains.kotlin.demo

Content after this heading is also part of documentation for `org.jetbrains.kotlin.demo`

# Package org.jetbrains.kotlin.demo2

This content appears under your package name in the packages list.
It also appears under the first-level heading on your package's page.

## Level 2 heading for package org.jetbrains.kotlin.demo2

Content after this heading is also part of documentation for `org.jetbrains.kotlin.demo2`
```

要查看使用 Gradle 的完整项目，请参阅 [Dokka Gradle 示例](https://github.com/Kotlin/dokka/tree/%dokkaVersion%/examples/gradle/dokka-gradle-example)。

## 将文件传给 Dokka {id=pass-files-to-dokka}

根据运行 Dokka 的方式，在 Gradle、Maven 或命令行界面（CLI）中设置相应的 `includes` 选项。

<tabs group="build-script">
<tab title="Gradle" group-key="gradle">

使用[常规配置](dokka-gradle-configuration-options.md)中的 `includes` 选项。

</tab>

<tab title="Maven" group-key="mvn">

使用[常规配置](dokka-maven.md#general-configuration)中的 `includes` 选项。

</tab>

<tab title="CLI" group-key="cli">

通过命令行参数配置时，使用[源码集选项](dokka-cli.md#source-set-options)中的 `includes`。

通过 JSON 文件配置时，使用[常规配置](dokka-cli.md#general-configuration)中的 `includes`。

</tab>
</tabs>
