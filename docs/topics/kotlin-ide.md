[//]: # (title: 用于 Kotlin 开发的 IDE)

<web-summary>JetBrains 为 IntelliJ IDEA、Android Studio 和 Visual Studio Code 提供官方 Kotlin 支持。</web-summary>

JetBrains 为 [IntelliJ IDEA](#intellij-idea) 和 [Android Studio](#android-studio) 提供官方 Kotlin 支持。你也可以为 [Visual Studio Code](#visual-studio-code) 安装官方扩展 Kotlin by JetBrains，该扩展目前处于 [Alpha 阶段](components-stability.md#stability-levels-explained)。

其他 IDE 和代码编辑器的 Kotlin 插件由社区维护。

## IntelliJ IDEA

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 是专为 Kotlin、Java 等 JVM 语言设计的集成开发环境（IDE）。它通过智能代码补全、静态代码分析和重构等功能减少重复劳动，让你能专注于更有趣的开发工作，提高开发效率。

每个版本的 IntelliJ IDEA 都内置 Kotlin 插件，并通过新功能和改进提升 Kotlin 开发体验。有关 Kotlin 支持的最新变化，请参阅 [IntelliJ IDEA 新特性](https://www.jetbrains.com/idea/whatsnew/)。

更多信息请参阅 IntelliJ IDEA [官方文档](https://www.jetbrains.com/help/idea/discover-intellij-idea.html)。

## Android Studio

[Android Studio](https://developer.android.com/studio) 是基于 [IntelliJ IDEA](https://www.jetbrains.com/idea/) 的 Android 应用开发官方 IDE。它在 IntelliJ 的代码编辑器和开发工具基础上提供了更多专门面向 Android 应用开发的功能，帮助你提高开发效率。

每个版本的 Android Studio 都内置 Kotlin 插件。

更多信息请参阅 Android Studio [官方文档](https://developer.android.com/studio/intro)。

## Visual Studio Code
<primary-label ref="alpha"/>

[Visual Studio Code](https://code.visualstudio.com/) 是一款提供丰富扩展的代码编辑器，其中包括[官方扩展 Kotlin by JetBrains](https://marketplace.visualstudio.com/items?itemName=JetBrains.kotlin-server)。

该扩展通过 Kotlin 语言服务器提供代码补全、导航、调试等 Kotlin 开发功能。

详情请参阅 [Kotlin 语言服务器与 Visual Studio Code](kotlin-lsp.md#kotlin-in-visual-studio-code)。

## 其他 IDE 的支持情况 {id=other-ide-support}

JetBrains 没有为其他 IDE 提供官方 Kotlin 插件。你可以在其他代码编辑器中使用 [Kotlin 语言服务器](kotlin-lsp.md)。

如果你使用的文本编辑器不具备代码格式化、调试、重构等 IDE 功能，可以从 Kotlin 的 [GitHub 发布页](%kotlinLatestUrl%)下载最新版 Kotlin 命令行编译器（`kotlin-compiler-%kotlinVersion%.zip`）并[手动安装](command-line.md#manual-install)。也可以使用 [Homebrew](command-line.md#homebrew)、[SDKMAN!](command-line.md#sdkman) 或 [Snap](command-line.md#snap-package) 等包管理工具安装。

## 与 Kotlin 语言版本的兼容性 {id=compatibility-with-the-kotlin-language-versions}

IntelliJ IDEA 和 Android Studio 的每个版本都内置 Kotlin 插件。Kotlin 发布新版本后，这些工具会自动提示你更新到最新版本。请在 [Kotlin 版本发布记录](releases.md#ide-support)中查看支持的最新语言版本。

## IDE 中的 AI 支持 {id=ai-support-in-ides}

IntelliJ IDEA 和 Android Studio 通过内置 AI 功能和集成的 AI 编程智能体支持 AI 辅助 Kotlin 开发。根据自己的工作流程，你可以直接在 IDE 中使用 AI，接入外部智能体，或让 AI 工具配合 Kotlin 专用指南使用。

有关可用的 AI 工具及其适用场景，请参阅[](ai-for-development.md)。

## 下一步 {id=what-s-next}

* [在 IntelliJ IDEA 中创建控制台应用](jvm-get-started.md)
* [使用 Android Studio 创建你的第一个跨平台移动应用](https://kotlinlang.org/docs/multiplatform/multiplatform-create-first-app.html)
