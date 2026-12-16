[//]: # (title: 使用 TeamCity 对 Kotlin 项目进行持续集成)

本文介绍如何配置 [TeamCity](https://www.jetbrains.com/teamcity/) 来构建 Kotlin 应用。
有关 TeamCity 的安装和基本设置，请参阅 [TeamCity 文档](https://www.jetbrains.com/teamcity/documentation/)。

Kotlin 可以直接与 Gradle、Maven 等标准构建工具集成，因此在 TeamCity 中配置 Kotlin 项目构建的流程与其他项目相同。如果使用 IntelliJ IDEA 构建系统编译项目，TeamCity 也提供了专用的构建运行器。

## Gradle 和 Maven {id=gradle-and-maven}

使用 Gradle 或 Maven 构建时，构建配置文件（`build.gradle.kts` 或 `pom.xml`）中已经声明了 Kotlin 依赖项和编译器插件。无需在 TeamCity 中额外配置 Kotlin。

使用 Gradle 时，在构建配置中添加 Gradle 构建步骤，在 **Step name** 中填写步骤名称，并在 **Gradle tasks** 中指定要运行的任务。

<img src="teamcity-gradle.png" alt="TeamCity 中的 Gradle 构建步骤" width="700" border-effect="line"/>

同样，使用 Maven 时，添加 Maven 构建步骤，在 **Step name** 中填写步骤名称，并在 **Goals** 中指定要执行的目标。

## IntelliJ IDEA 构建系统 {id=intellij-idea-build-system}

如果通过 IntelliJ IDEA 项目文件构建项目，TeamCity 中的 Kotlin 版本必须与 IDE 项目中配置的版本一致。
你可以使用 TeamCity 的配方（recipe）自动下载和配置 Kotlin 编译器。配方由元运行器（meta-runner）演变而来，用途相同，还支持 YAML，便于在 [JetBrains Marketplace](https://plugins.jetbrains.com/teamcity_recipe) 上分享。

1. 下载并导入配方。
   * 从 [GitHub](https://github.com/JetBrains/Kotlin.TeamCity) 下载 Kotlin 元运行器文件。
   * 将该文件作为新配方导入 TeamCity。详情请参阅[使用配方](https://www.jetbrains.com/help/teamcity/working-with-meta-runner.html)。

  <img src="teamcity-add-recipe.png" alt="在 TeamCity 中导入配方" width="700" border-effect="line"/>

2. 添加获取 Kotlin 编译器的步骤。
   * 使用刚导入的运行器添加构建步骤。
   * 填写步骤名称（**Step name**），并指定所需的 Kotlin 版本（**Kotlin Version**）。

  <img src="teamcity-step-name.png" alt="配置 Kotlin 编译器的构建步骤" width="700" border-effect="line"/>

   > 运行构建前，请在构建配置中添加系统参数 `system.path.macro.KOTLIN.BUNDLED`。
   > 你可以指定任意占位值，运行器会在构建时将它替换为解析出的编译器路径。
  >
  > {style="note"}

3. 添加编译步骤。
   在获取编译器的步骤之后，添加使用 IntelliJ IDEA Project 运行器的步骤，编译项目并生成构建制品。

  <img src="teamcity-intellij-step.png" alt="IntelliJ IDEA Project 运行器的配置" width="500" border-effect="line"/>

## 其他持续集成服务器 {id=other-ci-servers}

如果使用其他持续集成（CI）系统，请在流水线脚本中直接调用标准的 Gradle 或 Maven 命令。

## 下一步 {id=what-s-next}

* 了解如何[为 Kotlin Multiplatform 应用配置 TeamCity](https://kotlinlang.org/docs/multiplatform/configure-teamcity-for-kmp.html)，以构建、测试和部署应用。
* 按照教程在托管的 macOS 构建代理上[为 Kotlin Multiplatform 项目配置 iOS 交付流水线](https://kotlinlang.org/docs/multiplatform/ios-ci-cd-teamcity.html)，自动部署到 TestFlight。
* 了解如何[将项目设置纳入版本控制](https://www.jetbrains.com/help/teamcity/storing-project-settings-in-version-control.html)，并使用 Kotlin DSL 以代码形式管理流水线。
