[//]: # (title: Kotlin 命令行编译器)

每个 Kotlin 发行版都提供独立编译器。可以手动下载最新版本，也可以通过包管理器安装。

> 使用 Kotlin 并不要求安装命令行编译器。通常可以在提供官方 Kotlin 支持的 IDE 或代码编辑器中编写 Kotlin 应用，例如 [IntelliJ IDEA](https://www.jetbrains.com/idea/) 或 [Android Studio](https://developer.android.com/studio)。它们开箱即用，完整支持 Kotlin。
>
> 了解如何[在 IDE 中开始使用 Kotlin](getting-started.md)。
>
{style="note"}

## 安装编译器 {id=install-the-compiler}

### 手动安装 {id=manual-install}

按以下步骤手动安装 Kotlin 编译器：

1. 从 [GitHub Releases](%kotlinLatestUrl%) 下载最新版本（`kotlin-compiler-%kotlinVersion%.zip`）。
2. 将独立编译器解压到指定目录。也可以将 `kotlinc/bin` 目录添加到系统的 `PATH` 环境变量中。`bin` 目录包含在 Windows、macOS 和 Linux 上编译和运行 Kotlin 代码所需的脚本。

> 在 Windows 上使用 Kotlin 命令行编译器时，建议手动安装。
>
{style="note"}

### SDKMAN!

在 macOS、Linux、Cygwin、FreeBSD 和 Solaris 等基于 UNIX 的系统上，使用 [SDKMAN!](https://sdkman.io) 安装 Kotlin 更方便。它也支持 Bash 和 Zsh。[了解如何安装 SDKMAN!](https://sdkman.io/install)。

要通过 SDKMAN! 安装 Kotlin 编译器，请在终端中运行以下命令：

```bash
sdk install kotlin
```

### Homebrew

在 macOS 上，还可以通过 [Homebrew](https://brew.sh/) 安装编译器：

```bash
brew update
brew install kotlin
```

### Snap 包 {id=snap-package}

在 Ubuntu 16.04 及更高版本上，如果使用 [Snap](https://snapcraft.io/)，可以通过命令行安装编译器：

```bash
sudo snap install --classic kotlin
```

## 创建并运行应用 {id=create-and-run-an-application}

1. 用 Kotlin 创建一个显示 `"Hello, World!"` 的简单 JVM 控制台应用。在代码编辑器中新建 `hello.kt` 文件，输入以下代码：

   ```kotlin
   fun main() {
       println("Hello, World!")
   }
   ```

2. 使用 Kotlin 编译器编译应用：

   ```bash
   kotlinc hello.kt -include-runtime -d hello.jar
   ```

   * `-d` 选项指定生成的类文件的输出路径，可以是目录或 **.jar** 文件。
   * `-include-runtime` 选项会将 Kotlin 运行时库打包到生成的 **.jar** 文件中，使其可以独立运行。

   要查看所有可用选项，请运行：

   ```bash
   kotlinc -help
   ```

3. 运行应用：

   ```bash
   java -jar hello.jar
   ```

> 要编译 Kotlin/Native 应用，请使用 [Kotlin/Native 编译器](native-get-started.md#using-the-command-line-compiler)。
>
{style="note"}

## 编译库 {id=compile-a-library}

如果正在开发供其他 Kotlin 应用使用的库，可以在构建 **.jar** 文件时省略 Kotlin 运行时：

```bash
kotlinc hello.kt -d hello.jar
```

这样编译出的二进制文件依赖 Kotlin 运行时，因此使用该库时，请确保类路径中包含 Kotlin 运行时。

也可以使用 `kotlinr` 脚本运行 Kotlin 编译器生成的二进制文件：

```bash
kotlinr -classpath hello.jar HelloKt
```

`HelloKt` 是 Kotlin 编译器为 `hello.kt` 文件生成的主类名。

> 要编译 Kotlin/Native 库，请使用 [Kotlin/Native 编译器](native-libraries.md#using-kotlin-native-compiler)。
>
{style="note"}

## 运行脚本 {id=run-scripts}

Kotlin 也可以用作脚本语言。Kotlin 脚本是包含顶层可执行代码的 Kotlin 源文件（`.kts`）。

```kotlin
import java.io.File

// Get the passed in path, i.e. "-d some/path" or use the current path.
val path = if (args.contains("-d")) args[1 + args.indexOf("-d")]
           else "."

val folders = File(path).listFiles { file -> file.isDirectory() }
folders?.forEach { folder -> println(folder) }
```

要运行脚本，请将 `-script` 选项及相应的脚本文件传给编译器：

```bash
kotlinc -script list_folders.kts -- -d <path_to_folder_to_inspect>
```

Kotlin 为脚本定制提供了实验性支持，例如添加外部属性、提供静态或动态依赖项等。这些定制由_脚本定义_指定。脚本定义是带有注解且包含相应支持代码的 Kotlin 类。编译器根据脚本文件的扩展名选择相应的定义。详细了解 [Kotlin 自定义脚本](custom-script-deps-tutorial.md)。

将相应的 JAR 文件加入编译类路径后，编译器会自动检测并应用配置正确的脚本定义。也可以通过编译器的 `-script-templates` 选项手动指定定义：

```bash
kotlinc -script-templates org.example.CustomScriptDefinition -script custom.script1.kts
```

更多详情请参阅 [KEEP-75](https://github.com/Kotlin/KEEP/blob/master/proposals/scripting-support.md)。

## 下一步 {id=what-s-next}

[创建基于 Kotlin/JVM 的控制台应用](jvm-get-started.md)。
