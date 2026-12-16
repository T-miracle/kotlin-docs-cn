[//]: # (title: Kotlin/Native 入门)

本教程介绍如何创建 Kotlin/Native 应用。可以根据自己的工作习惯选择以下工具。

* **[集成开发环境](#in-ide)**。从版本控制系统克隆项目模板，在 IntelliJ IDEA 中开发。
* **[Gradle 构建系统](#using-gradle)**。手动创建项目构建文件，深入了解底层工作原理。
* **[命令行工具](#using-the-command-line-compiler)**。使用 Kotlin/Native 编译器直接在命令行中创建应用。

  命令行编译简单直接，但对于包含数百个文件和库的大型项目，建议使用集成开发环境或构建系统。

Kotlin/Native 可以面向 Linux、macOS 和 Windows 等[不同目标平台](native-target-support.md)编译。虽然它支持交叉编译（在一个平台上为另一个平台编译），但本教程使用的目标平台与构建主机平台相同。

> 如果使用 Mac 并希望为 macOS 或其他 Apple 目标平台创建和运行应用，还需要先安装[Xcode 命令行工具](https://developer.apple.com/download/)，启动 Xcode 并接受许可条款。
>
{style="note"}

## 使用集成开发环境 {id=in-ide}

本节介绍如何使用 IntelliJ IDEA 创建 Kotlin/Native 应用。

### 创建项目 {id=create-the-project}

1. 下载并安装最新版本的 [IntelliJ IDEA](https://www.jetbrains.com/idea/)。
2. 在 IntelliJ IDEA 中选择 **File** | **New** | **Project from Version Control**，使用以下 URL 克隆[项目模板](https://github.com/Kotlin/kmp-native-wizard)。

   ```none
   https://github.com/Kotlin/kmp-native-wizard
   ```

3. 打开项目依赖项的版本目录文件 `gradle/libs.versions.toml`。创建 Kotlin/Native 应用需要使用与 Kotlin 版本一致的 Kotlin Multiplatform Gradle 插件。确保使用最新版 Kotlin。

   ```toml
   [versions]
   kotlin = "%kotlinVersion%"
   ```

4. 按照提示重新加载 Gradle 文件：

   ![加载 Gradle 更改按钮](load-gradle-changes.png){width=295}

有关这些设置的更多信息，请参阅[多平台 Gradle DSL 参考](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)。

### 构建并运行应用 {id=build-and-run-the-application}

打开 `src/nativeMain/kotlin/` 目录中的 `Main.kt` 文件：

* `src` 目录包含 Kotlin 源文件。
* `Main.kt` 文件中的代码调用 [`println()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/println.html) 函数输出 `Hello, Kotlin/Native!`。

单击编辑器左侧的绿色图标运行代码。

![运行应用](native-run-gutter.png){width=450}

IntelliJ IDEA 会通过 Gradle 任务运行代码，并在 **Run** 选项卡中显示输出结果。

![应用输出](native-output-gutter-1.png){width=450}

首次运行后，IDE 会在顶部创建对应的运行配置：

![Gradle 运行配置](native-run-config.png){width=500}

> 如果订阅了 IntelliJ IDEA Ultimate，可以安装 [Native Debugging Support](https://plugins.jetbrains.com/plugin/12775-native-debugging-support) 插件。它支持调试编译后的原生可执行文件，并会自动为导入的 Kotlin/Native 项目创建运行配置。

可以按以下步骤[配置 IntelliJ IDEA](https://www.jetbrains.com/help/idea/compiling-applications.html#auto-build)，启用自动构建。

1. 进入 **Settings | Build, Execution, Deployment | Compiler**。
2. 在 **Compiler** 页面中勾选 **Build project automatically**。
3. 应用更改。

从现在起，每当你修改类文件或保存文件（<shortcut>Ctrl + S</shortcut>/<shortcut>Cmd + S</shortcut>）时，IntelliJ IDEA 都会自动对项目执行增量构建。

### 更新应用 {id=update-the-application}

接下来，为应用添加统计姓名中字母数量的功能。

1. 在 `Main.kt` 文件中调用 [`readln()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/readln.html) 函数，将读取的输入值赋给变量 `name`。

   ```kotlin
   fun main() {
       // 读取输入值
       println("Hello, enter your name:")
       val name = readln()
   }
   ```

2. 要在 Gradle 中运行此应用，需在 `build.gradle.kts` 文件中指定 `System.in` 作为输入源并重新加载 Gradle 变更：

   ```kotlin
   kotlin {
       //...
       targets.withType<KotlinNativeTarget>().configureEach {
           binaries {
               executable {
                   entryPoint = "main"
                   runTaskProvider?.configure { standardInput = System.`in` }
               }
           }
       }
       //...
   }
   ```
   {collapsible="true" collapsed-title="runTaskProvider?.configure { standardInput = System.`in` }"}

3. 去除空格并统计字母数：

   * 使用 [`replace()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/replace.html) 函数去除姓名中的空格。
   * 通过作用域函数 [`let`](scope-functions.md#let) 在对象的上下文中执行操作。
   * 使用[字符串模板](strings.md#string-templates) `${it.length}` 将姓名长度插入字符串。其中 `it` 是[Lambda 形参](coding-conventions.md#lambda-parameters)的默认名称。

   ```kotlin
   fun main() {
       // 读取输入值
       println("Hello, enter your name:")
       val name = readln()
       // 统计姓名字母数
       name.replace(" ", "").let {
           println("Your name contains ${it.length} letters")
       }
   }
   ```

4. 运行应用。
5. 输入姓名查看结果：

   ![应用输出](native-output-gutter-2.png){width=500}

接下来，试着只统计姓名中不同字母的数量。

1. 在 `Main.kt` 文件中为 `String` 声明新的[扩展函数](extensions.md#extension-functions) `.countDistinctCharacters()`。

   * 使用 [`.lowercase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/lowercase.html) 函数将姓名转换为小写。
   * 使用 [`toList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-list.html) 函数将输入字符串转换为字符列表。
   * 使用 [`distinct()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/distinct.html) 函数去除重复的字符。
   * 使用 [`count()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/count.html) 函数统计不同字符的数量。

   ```kotlin
   fun String.countDistinctCharacters() = lowercase().toList().distinct().count()
   ```

2. 使用 `.countDistinctCharacters()` 函数统计姓名中不同字母的数量。

   ```kotlin
   fun String.countDistinctCharacters() = lowercase().toList().distinct().count()

   fun main() {
       // 读取输入值
       println("Hello, enter your name:")
       val name = readln()
       // 统计字母
       name.replace(" ", "").let {
           println("Your name contains ${it.length} letters")
           // 输出唯一字母数
           println("Your name contains ${it.countDistinctCharacters()} unique letters")
       }
   }
   ```

3. 运行应用。
4. 输入姓名并查看结果。

   ![应用输出](native-output-gutter-3.png){width=500}

## 使用 Gradle {id=using-gradle}

本节介绍如何使用 [Gradle](https://gradle.org) 手动创建 Kotlin/Native 应用。Gradle 是 Kotlin/Native 和 Kotlin Multiplatform 项目的默认构建系统，在 Java、Android 等生态系统中也广泛使用。

构建 Kotlin/Native 项目时，Kotlin Gradle 插件会下载以下构件。

* Kotlin/Native 主发行包，其中包含 `konanc`、`cinterop` 和 `jsinterop` 等工具。默认情况下，主发行包作为普通的 Gradle 依赖项从 [Maven Central](https://repo1.maven.org/maven2/org/jetbrains/kotlin/kotlin-native-prebuilt/) 仓库下载。
* `konanc` 自身所需的依赖项，例如 `llvm`。插件会通过自定义逻辑从 JetBrains CDN 下载这些依赖项。

可以在 Gradle 构建脚本的 `repositories {}` 块中更改主发行包的下载源。

### 创建项目文件 {id=create-project-files}

1. 安装兼容版本的 [Gradle](https://gradle.org/install/)。请查看[兼容性表](gradle-configure-project.md#apply-the-plugin)，确认 Kotlin Gradle 插件（KGP）支持哪些 Gradle 版本。
2. 创建空项目目录，在其中创建包含以下内容的 `build.gradle(.kts)` 文件：

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   // build.gradle.kts
   import org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget

   plugins {
       kotlin("multiplatform") version "%kotlinVersion%"
   }

   repositories {
       // Specify the source to download the main bundle
       // Maven Central is used by default
       mavenCentral()
   }

   kotlin {
       macosArm64()    // on macOS
       // linuxArm64() // on Linux
       // mingwX64()   // on Windows

       targets.withType<KotlinNativeTarget>().configureEach {
           binaries {
               executable()
           }
       }
   }

   tasks.withType<Wrapper> {
       gradleVersion = "%gradleVersion%"
       distributionType = Wrapper.DistributionType.BIN
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   // build.gradle
   import org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget

   plugins {
       id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
   }

   repositories {
       // Specify the source to download the main bundle
       // Maven Central is used by default
       mavenCentral()
   }

   kotlin {
       macosArm64()    // on macOS
       // linuxArm64() // on Linux
       // mingwX64()   // on Windows

       targets.withType(KotlinNativeTarget).configureEach {
           binaries {
               executable()
           }
       }
   }

   wrapper {
       gradleVersion = '%gradleVersion%'
       distributionType = 'BIN'
   }
   ```

   </tab>
   </tabs>

   目标名称用于生成项目中的源文件路径和任务名称。

3. 在项目目录中创建空的 `settings.gradle(.kts)` 文件。
4. 创建 `src/nativeMain/kotlin` 目录，并在其中放置包含以下内容的 `hello.kt` 文件：

   ```kotlin
   fun main() {
       println("Hello, Kotlin/Native!")
   }
   ```

按照约定，所有源文件都应位于 `src/<目标名称>[Main|Test]/kotlin` 目录中。`Main` 用于应用源码，`Test` 用于测试代码。`<目标名称>` 对应构建文件中指定的目标名称（本例为 `native`）。

### 构建并运行项目 {id=build-and-run-the-project}

1. 在项目根目录中，为你的目标平台运行 `<yourTargetName>Binaries` 构建命令，例如：

   ```bash
   ./gradlew macosArm64Binaries
   ```

   该命令会在 `build/bin/<yourTargetName>` 目录下生成两个子目录：`debugExecutable` 和
   `releaseExecutable`，其中包含相应的二进制文件。

   默认情况下，二进制文件名与项目目录名相同。

2. 要运行项目，请执行对应目标的 `build/bin/<yourTargetName>/debugExecutable/<project_name>.kexe` 命令，例如：

   ```bash
   build/bin/macosArm64/DebugExecutable/hello.kexe
   ```

终端将输出 "Hello, Kotlin/Native!"。

### 在 IDE 中打开项目 {id=open-the-project-in-ide}

可以在任何支持 Gradle 的 IDE 中打开项目。在 IntelliJ IDEA 中，步骤如下。

1. 选择 **File** | **Open**。
2. 选择项目目录并单击 **Open**。
   IntelliJ IDEA 会自动判断项目是否为 Kotlin/Native 项目。

如果项目存在问题，IntelliJ IDEA 会在 **Build** 选项卡中显示错误消息。

## 使用命令行编译器 {id=using-the-command-line-compiler}

本节介绍如何使用命令行编译器创建 Kotlin/Native 应用。

### 下载并安装编译器 {id=download-and-install-the-compiler}

请按以下步骤安装编译器。

1. 打开 Kotlin 的[GitHub 发布页面](%kotlinLatestUrl%)，向下滚动至 **Assets** 部分。
2. 查找文件名中含有 `kotlin-native` 的文件，下载适用于你的操作系统的版本，例如 `kotlin-native-prebuilt-linux-x86_64-%kotlinVersion%.tar.gz`。
3. 将压缩包解压到你选择的目录。
4. 打开 shell 配置文件，将编译器的 `/bin` 目录路径添加到 `PATH` 环境变量中。

   ```bash
   export PATH="/<编译器路径>/kotlin-native/bin:$PATH"
   ```

> Kotlin/Native 生成的原生二进制文件无需 Java 运行时或 JVM。但编译器本身需要 [JDK 17 或更高版本](https://www.oracle.com/java/technologies/downloads/)。
>
{style="note"}

### 创建程序 {id=create-the-program}

选择工作目录并创建名为 `hello.kt` 的文件，添加以下代码：

```kotlin
fun main() {
    println("Hello, Kotlin/Native!")
}
```

### 从控制台编译代码 {id=compile-the-code-from-the-console}

使用下载的编译器运行以下命令，编译应用。

```bash
kotlinc-native hello.kt -o hello
```

`-o` 选项的值指定输出文件名，此命令将在 macOS 和 Linux 上生成 `hello.kexe` 二进制文件（在 Windows 上生成 `hello.exe`）。

完整选项列表请参阅 [Kotlin 编译器选项](compiler-reference.md)。

### 运行程序 {id=run-the-program}

在命令行工具中，导航至包含二进制文件的目录并执行以下命令来运行程序：

<tabs>
<tab title="macOS 和 Linux">

```none
./hello.kexe
```

</tab>
<tab title="Windows">

```none
./hello.exe
```

</tab>
</tabs>

应用会将 `Hello, Kotlin/Native!` 打印到标准输出。

## 后续步骤 {id=whats-next}

* 完成[使用 C 互操作和 libcurl 创建应用](native-app-with-c-and-libcurl.md)教程，学习如何创建原生 HTTP 客户端并与 C 库互操作。
* 了解如何[为实际的 Kotlin/Native 项目编写 Gradle 构建脚本](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)。
* 参阅[文档](gradle.md)，深入了解 Gradle 构建系统。
