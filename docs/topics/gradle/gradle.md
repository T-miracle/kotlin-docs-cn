[//]: # (title: Gradle)

Gradle 是用于自动执行和管理构建流程的构建系统。它可以下载所需的依赖项、准备编译所需的文件并打包代码。要了解 Gradle 的基础知识和具体用法，请访问 [Gradle 网站](https://docs.gradle.org/current/userguide/userguide.html)。

你可以按照[项目配置说明](gradle-configure-project.md)为不同平台配置项目，也可以跟着[分步教程](get-started-with-jvm-gradle-project.md)，用 Kotlin 创建一个简单的“Hello World”后端应用。

> 有关 Kotlin、Gradle 和 Android Gradle 插件各版本之间的兼容性，请参阅[版本兼容性说明](gradle-configure-project.md#apply-the-plugin)。
> 
{style="tip"}

本章还将介绍以下主题：
* [编译器选项及其传递方式](gradle-compiler-options.md)。
* [增量编译、缓存支持、构建报告和 Kotlin 守护进程](gradle-compilation-and-caches.md)。
* [Gradle 插件变体支持](gradle-plugin-variants.md)。

## 下一步 {id=what-s-next}

你还可以继续了解以下主题：
* **Gradle Kotlin DSL**。[Gradle Kotlin DSL](https://docs.gradle.org/current/userguide/kotlin_dsl.html) 是一种领域特定语言，可用于快速、高效地编写构建脚本。
* **注解处理**。Kotlin 通过 [Kotlin 符号处理 API](ksp-reference.md) 支持注解处理。
* **生成文档**。使用 [Dokka](https://github.com/Kotlin/dokka) 为 Kotlin 项目生成文档。配置说明请参阅 [Dokka 的 README 文件](https://github.com/Kotlin/dokka/blob/master/README.md#using-the-gradle-plugin)。Dokka 支持混合语言项目，可以生成多种格式的文档，包括标准 Javadoc。
* **OSGi**。有关 OSGi 支持的信息，请参阅 [Kotlin OSGi 页面](kotlin-osgi.md)。