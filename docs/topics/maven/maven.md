[//]: # (title: Maven)

Maven 是一种构建系统，可帮助你管理纯 Kotlin 项目或 Kotlin 与 Java 混合项目，并自动执行构建流程。对于基于 JVM 的项目，Maven 会下载所需依赖项、编译代码并打包。有关基本概念和用法，请参阅 [Maven 官网](https://maven.apache.org/)。

使用 Maven 构建 Kotlin 项目时，通常按以下步骤操作：

1. [配置 Java 或 Kotlin 项目](maven-configure-project.md)。
2. [声明仓库](maven-set-dependencies.md#declare-repositories)。
3. [设置项目依赖项](maven-set-dependencies.md)。
4. [配置 Kotlin 编译器](maven-kotlin-compiler.md)。
5. [打包应用](maven-compile-package.md)。

也可以跟随以下教程逐步入门：

* [配置 Java 项目以支持 Kotlin](mixing-java-kotlin-intellij.md)。
* [使用 Kotlin 和 JUnit 测试 Java Maven 项目](jvm-test-using-junit.md)。

> 还可以查看公开的[示例项目](https://github.com/kotlin-hands-on/kotlin-junit-sample/tree/main/complete)。这个 Kotlin 与 Java 混合项目已配好 Maven 和 Gradle 构建文件。
>
{style="tip"}

## 下一步 {id=what-s-next}

* 使用 [`power-assert` 插件](power-assert.md#maven)**改进调试体验**。
* 使用 [`kover-maven-plugin`](https://kotlin.github.io/kotlinx-kover/maven-plugin/) **测量测试覆盖率并生成报告**。
* 使用 [kapt 插件](kapt.md#set-up-in-maven)**配置注解处理**。
* 使用 [Dokka 文档引擎](dokka-maven.md)**生成文档**。Dokka 支持混合语言项目，能够输出标准 Javadoc 等多种格式。
* 添加 [`kotlin-osgi-bundle`](kotlin-osgi.md#maven) 以**启用 OSGi 支持**。
* 在 [Kotlin 后端开发常见问题解答](jvm-backend-faq.md)中查找有关多模块构建、测试、打包和发布的**常见问题解答**。
