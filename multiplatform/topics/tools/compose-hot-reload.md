[//]: # (title: Compose 热重载)

开发 Compose Multiplatform 项目时，Compose 热重载（Compose Hot Reload）可以帮助你直观地查看和尝试界面修改。常规的 [Compose 预览](compose-previews.md)适合使用测试数据单独查看组件，而 Compose 热重载会将代码更改直接应用到正在运行的应用中。

内置的 Compose 热重载 Gradle 插件要求使用 Kotlin 2.1.20 或更高版本，且 JVM 目标必须兼容 Java 21 或更早版本。要使用 Compose 热重载的全部功能，建议安装 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)。IntelliJ IDEA 从 2025.2.2 版起、Android Studio 从 Otter 2025.2.1 版起支持该插件。

我们正在探索如何支持其他目标。在此期间，你可以将桌面应用作为试验环境，快速尝试通用代码中的界面更改，无需中断开发流程。

<img src="KotlinConf-hot-reload.animated.gif" alt="Compose 热重载" width="600" preview-src="KotlinConf-hot-reload.png"/>

## 在项目中添加 Compose 热重载 {id=add-compose-hot-reload-to-your-project}

可以通过以下两种方式添加 Compose 热重载：

* [在 IntelliJ IDEA 或 Android Studio 中从头创建项目](#from-scratch)
* [为现有项目添加 Gradle 插件](#to-an-existing-project)

### 从头创建项目 {id=from-scratch}

本节介绍如何在 IntelliJ IDEA 或 Android Studio 中创建包含桌面目标的多平台项目。项目创建时会自动添加 Compose 热重载。

1. 按照[快速入门指南](quickstart.md)中的说明，[设置 Kotlin Multiplatform 开发环境](quickstart.md#set-up-the-environment)。
2. 在 IDE 中，选择 **File** | **New** | **Project**。
3. 在左侧面板中选择 **Kotlin Multiplatform**。
4. 在 **New Project** 窗口中填写 **Name**、**Group** 和 **Artifact** 字段。
5. 选择 **Desktop** 目标，点击 **Create**。
   ![创建包含桌面目标的多平台项目](create-desktop-project.png){width=600 style="block"}

### 添加到现有项目 {id=to-an-existing-project}

从 Compose Multiplatform 1.10.0 开始，Compose 热重载插件已[内置](whats-new-compose-110.md#compose-hot-reload-integration)，并在所有包含**桌面目标**的项目中默认启用。

如果项目已经包含桌面目标，将 Compose Multiplatform 升级到 1.10.0 或更高版本即可直接使用 Compose 热重载。

虽然插件默认启用，但仍可显式声明 Compose 热重载插件，以使用指定的较早版本。

#### 较早版本的 Compose Multiplatform {id=earlier-versions-of-compose-multiplatform initial-collapse-state="collapsed" collapsible="true"}

对于使用 1.10.0 之前版本的 Compose Multiplatform 的多平台项目，必须先配置桌面目标，再显式添加 Compose 热重载插件。以下步骤以[快速入门](quickstart.md)教程中的项目为例。

1. 添加桌面目标。创建 `desktopApp` 目录，定义 `main()` 函数，
   并提供 `actual` 实现。如果项目已包含桌面目标，可跳过此步骤。示例请参阅[添加 JVM 入口点](migrate-from-android.md#add-a-jvm-entry-point)。
 
2. 在版本目录中添加最新版 Compose 热重载（参阅 [Releases](https://github.com/JetBrains/compose-hot-reload/releases)）。
   在 `gradle/libs.versions.toml` 中添加以下代码：
   ```toml
   composeHotReload = { id = "org.jetbrains.compose.hot-reload", version.ref = "composeHotReload"}
   ```

   > 有关如何使用版本目录集中管理整个项目的依赖项，请参阅 [Gradle 最佳实践](https://kotlinlang.org/gradle-best-practices.html)。

3. 在父项目的 `build.gradle.kts` 文件（`ComposeDemo/build.gradle.kts`）中，将以下代码添加到 `plugins {}` 块：
   ```kotlin
   plugins {
       alias(libs.plugins.composeHotReload) apply false
   }
   ```
   这样可以避免在各子项目中重复加载 Compose 热重载插件。

4. 在包含多平台应用的子项目的 `build.gradle.kts` 文件（`ComposeDemo/sharedUI/build.gradle.kts`）中，将以下代码添加到 `plugins {}` 块：
   ```kotlin
   plugins { 
       alias(libs.plugins.composeHotReload)
   }
   ```

5. 项目必须在 [JetBrains Runtime](https://github.com/JetBrains/JetBrainsRuntime)（JBR）上运行。它是支持增强类重定义的 OpenJDK 分支。
   Compose 热重载可以自动为项目安装兼容的 JBR。

   > 最新版 JetBrains Runtime 仅支持 Java 21。
   > 如果为仅兼容 Java 22 或更高版本的项目添加 Compose 热重载，
   > 运行项目时会出现链接错误。
   > 
   {style="warning"}

   要启用自动安装，请将以下 Gradle 插件添加到 `settings.gradle.kts` 文件中：

   ```kotlin
   plugins {
       id("org.gradle.toolchains.foojay-resolver-convention") version "%foojayResolverConventionVersion%"
   }
   ```

6. 点击 **Sync Gradle Changes** 按钮，同步 Gradle 文件：![同步 Gradle 文件](gradle-sync.png){width=50}

## 使用 Compose 热重载 {id=use-compose-hot-reload}

1. 在 `desktopApp` 源码集中打开 `main.kt` 文件，更新 `main()` 函数：
   ```kotlin
   fun main() = application {
       Window(
           onCloseRequest = ::exitApplication,
           alwaysOnTop = true,
           title = "composedemo",
       ) {
           App()
       }
   }
   ```
   将 `alwaysOnTop` 变量设为 `true` 后，生成的桌面应用将始终显示在所有窗口的最前面，便于你一边编辑代码，一边实时查看更改效果。

2. 打开 `App.kt` 文件，更新 `Button` 可组合函数：
   ```kotlin
   Button(onClick = { showContent = !showContent }) {
       Column {
           Text(Greeting().greet())
       }
   }
   ```
   现在，按钮文本由 `greet()` 函数控制。

3. 打开 `Greeting.kt` 文件，更新 `greet()` 函数：
   ```kotlin
    fun greet(): String {
        return "Hello!"
    }
   ```

4. 打开 `main.kt` 文件，点击编辑器左侧边栏中的 **Run** 图标。
    选择 **Run 'desktopApp' with Compose Hot Reload**。

    ![从编辑器左侧边栏运行 Compose 热重载](compose-hot-reload-gutter-run.png){width=350 border-effect="line"}

    ![首次在桌面应用中运行 Compose 热重载](compose-hot-reload-hello.png){width=500 border-effect="line"}

5. 修改 `greet()` 函数返回的字符串，然后保存所有文件（<shortcut>⌘ S</shortcut> / <shortcut>Ctrl+S</shortcut>），
   即可看到桌面应用自动更新。

   ![Compose 热重载](compose-hot-reload.animated.gif){width=500 preview-src="compose-hot-reload.png"}

   也可以按指定的快捷键或点击 **Reload UI** 按钮手动触发重载。你可以在 **Settings | Tools | Compose Hot Reload** 页面上修改触发方式。

你已经体验了 Compose 热重载！现在可以尝试修改文本、图片、格式、界面结构等内容，无需每次修改后都重新启动桌面端运行配置。

## 供 AI 智能体使用的 MCP 服务器 {id=mcp-server-for-ai-agents}
<primary-label ref="Experimental"/>

从 Compose Multiplatform 1.12.0 开始，Compose 热重载内置了[模型上下文协议（MCP）](https://modelcontextprotocol.io/)服务器。借助这台服务器，AI 编程智能体可以与正在运行的 Compose 应用交互，触发 Compose 热重载、查看渲染后的界面、检查语义结构、模拟用户输入和读取运行时日志。如果应用包含多个窗口，智能体还可以列出窗口并选择其中任意一个进行操作。

这样，AI 智能体在编辑 Compose 代码时就能直接获取反馈，自主迭代代码并验证每次更改，无需你在每次编辑后手动检查结果。

### 连接 AI 智能体 {id=connect-an-ai-agent}

要连接 AI 智能体，请配置 MCP 客户端，让它运行 Gradle 的 `hotMcpServer` 任务。例如，在 `.mcp.json` 中：

```json
{
  "mcpServers": {
    "compose-hot-reload": {
      "command": "./gradlew",
      "args": [
        "--no-daemon",
        "--quiet",
        "--console=plain",
        "hotMcpServer"
      ]
    }
  }
}
```

Gradle 会在所有子项目中搜索任务，将短名称 `hotMcpServer` 与 `hotMcpServerJvm` 或 `hotMcpServerDesktop` 等目标专属变体匹配。

如果模块定义了多个 JVM 目标，请指定完全限定的任务名 `:<module>:hotMcpServer<Target>` 来避免歧义，例如 `:app:hotMcpServerDesktop` 或 `:composeApp:hotMcpServerJvm`。

### 可用的 MCP 工具 {id=available-mcp-tools}

MCP 服务器提供了多种可供智能体调用的工具，包括：

* `reload`：重新编译项目并热重载已更改的类。
* `take_screenshot`：截取应用窗口当前的画面。
* `get_semantic_tree`：返回 Compose 的[语义树](compose-accessibility.md#semantic-properties)，
   以便智能体理解界面结构。
* `get_logs`：返回正在运行的应用最近输出的日志，包括运行时异常。
* `click`、`type_text` 和 `scroll`：模拟用户输入以测试交互流程。

有关 MCP 工具及其参数的完整列表，请参阅 [Compose Hot Reload README](https://github.com/JetBrains/compose-hot-reload#mcp-server-for-ai-agents)。

## 获取帮助 {id=get-help}

如果在使用 Compose 热重载时遇到任何问题，请[创建 GitHub 议题](https://github.com/JetBrains/compose-hot-reload/issues)告诉我们。
