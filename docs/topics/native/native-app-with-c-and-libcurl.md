[//]: # (title: 使用 C 互操作和 libcurl 创建应用)

> C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}

本教程演示如何使用 IntelliJ IDEA 创建命令行应用。你将使用 Kotlin/Native 和 libcurl 库创建一个简单的 HTTP 客户端，让它可以在指定平台上原生运行。

最终会生成一个可执行的命令行应用，可以在 macOS 和 Linux 上运行并发送简单的 HTTP GET 请求。

可以直接在命令行中生成 Kotlin 库，也可以使用脚本文件（例如 `.sh` 或 `.bat`）来完成。但对包含数百个文件和库的大型项目而言，这种方法难以维护。使用构建系统可以简化这一过程。它可以下载并缓存 Kotlin/Native 编译器二进制文件、库及其传递依赖项，还可以运行编译器和测试。Kotlin/Native 支持使用 [Gradle](https://gradle.org) 构建系统，具体通过[Kotlin Multiplatform 插件](gradle-configure-project.md#targeting-multiple-platforms)实现。

## 开始之前 {id="before-you-start"}

1. 下载并安装最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/)。
2. 在 IntelliJ IDEA 中选择 **File** | **New** | **Project from Version Control**，使用以下 URL 克隆[项目模板](https://github.com/Kotlin/kmp-native-wizard)。

   ```none
   https://github.com/Kotlin/kmp-native-wizard
   ```

3. 查看项目结构。

   ![原生应用项目结构](native-project-structure.png){width=700}

   模板项目包含入门所需的文件和文件夹。只要代码不依赖特定平台，Kotlin/Native 应用就可以面向多个平台编译。应用代码存放在 `nativeMain` 目录中，对应的测试位于 `nativeTest` 目录。本教程沿用现有目录结构。

4. 打开包含项目设置的构建脚本 `build.gradle.kts`。请特别留意以下内容。

    ```kotlin
    import org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget

    kotlin {
        macosArm64()
        linuxArm64()
        linuxX64()
        mingwX64()

        targets.withType<KotlinNativeTarget>().configureEach {
            binaries {
                executable {
                    entryPoint = "main"
                }
            }
        }
    }
    ```

   * 目标平台通过 `macosArm64`、`linuxArm64`、`linuxX64` 和 `mingwX64` 定义，涵盖 macOS、Linux 和 Windows。查看[受支持平台](native-target-support.md)的完整列表。
   * `binaries {}` 块定义二进制文件的生成方式和应用入口点。这里可以保留默认值。
   * C 互操作配置为额外的构建步骤。默认情况下，所有来自 C 的符号都会导入 `interop` 包。可以在 `.kt` 文件中导入整个包。深入了解[配置方式](gradle-configure-project.md#targeting-multiple-platforms)。

## 创建定义文件 {id="create-a-definition-file"}

编写原生应用时，经常需要使用[Kotlin 标准库](https://kotlinlang.org/api/latest/jvm/stdlib/)未提供的功能，例如发送 HTTP 请求、读写磁盘等。

Kotlin/Native 支持使用标准 C 库，因此可以利用丰富的 C 库生态系统实现所需的各种功能。Kotlin/Native 还随附了一组预构建的[平台库](native-platform-libs.md)，为标准库补充了一些常用功能。

理想情况下，调用 C 函数应该和调用 Kotlin 函数一样，使用相同的签名形式并遵循相同的约定。cinterop 工具正是为此设计的。它根据 C 库生成对应的 Kotlin 绑定，让你可以像使用 Kotlin 代码一样使用这个库。

要生成这些绑定，每个库都需要一个定义文件，文件名通常与库名相同。这个属性文件详细说明了如何使用该库。

本应用需要借助 libcurl 库发送 HTTP 请求。请按以下步骤创建它的定义文件。

1. 选择 `src` 文件夹，通过 **File | New | Directory** 新建目录。
2. 将新目录命名为 **nativeInterop/cinterop**。这是头文件的默认存放位置。要使用其他位置，可以在 `build.gradle.kts` 文件中覆盖此设置。
3. 选择新建的子目录，通过 **File | New | File** 新建 `libcurl.def` 文件。
4. 将文件内容更新为以下代码。

    ```c
    headers = curl/curl.h
    headerFilter = curl/*
    
    compilerOpts.linux = -I/usr/include -I/usr/include/x86_64-linux-gnu
    linkerOpts.osx = -L/opt/local/lib -L/usr/local/opt/curl/lib -lcurl
    linkerOpts.linux = -L/usr/lib/x86_64-linux-gnu -lcurl
    ```

   * `headers` 列出需要为其生成 Kotlin 存根的头文件。可以指定多个文件，用空格分隔。本例中只有 `curl.h`。请确保在指定路径（本例为 `/usr/include/curl`）下可以找到引用的文件。
   * `headerFilter` 指定实际要包含的头文件。在 C 中，使用 `#include` 指令引用其他文件时，也会一并引入被引用文件所包含的头文件。如果不需要全部引入，可以设置此参数，[使用 glob 模式](https://en.wikipedia.org/wiki/Glob_(programming)进行筛选。

     如果不想将外部依赖项（例如系统头文件 `stdint.h`）引入互操作库，可以使用 `headerFilter`。它还可以帮助减小库的体积，并解决系统与 Kotlin/Native 提供的编译环境之间可能存在的冲突。

   * 要针对特定平台调整行为，可以使用 `compilerOpts.osx` 或 `compilerOpts.linux` 等形式为选项指定平台专用值。本例使用后缀 `.osx` 和 `.linux` 分别指定 macOS 和 Linux 的设置。也可以省略后缀（如 `linkerOpts=`），使配置适用于所有平台。

   有关完整的可用选项列表，请参阅[定义文件](native-definition-file.md#properties)。

> 运行示例需要系统已安装 `curl` 库的二进制文件。macOS 和 Linux 通常已自带这些文件。在 Windows 上，可以从[源码](https://curl.se/download.html)构建该库（需要 Microsoft Visual Studio 或 Windows SDK 命令行工具）。详情请参阅[相关博文](https://jonnyzzz.com/blog/2018/10/29/kn-libcurl-windows/)。也可以考虑使用 [MinGW/MSYS2](https://www.msys2.org/) 提供的 `curl` 二进制文件。
>
{style="note"}

## 将互操作步骤加入构建流程 {id="add-interoperability-to-the-build-process"}

要使用头文件，请确保构建流程会根据头文件生成绑定。为此，请将以下 `compilations {}` 块添加到 `build.gradle.kts` 文件中。

```kotlin
targets.withType<KotlinNativeTarget>().configureEach {
    compilations.getByName("main") {
        cinterops {
            val libcurl by creating
        }
    }
    binaries {
        executable {
            entryPoint = "main"
        }
    }
}
```

首先添加 `cinterops`，然后为定义文件添加一个条目。默认使用文件名，也可以通过额外的参数覆盖默认设置。

```kotlin
cinterops {
    val libcurl by creating {
        definitionFile.set(project.file("src/nativeInterop/cinterop/libcurl.def"))
        packageName("com.jetbrains.handson.http")
        compilerOpts("-I/path")
        includeDirs.allHeaders("path")
    }
}
```

## 编写应用代码 {id="write-the-application-code"}

有了库和对应的 Kotlin 存根，就可以在应用中使用它们了。本教程将把 [simple.c](https://curl.se/libcurl/c/simple.html) 示例改写为 Kotlin。

将 `src/nativeMain/kotlin/` 文件夹中的 `Main.kt` 文件更新为以下代码。

```kotlin
import kotlinx.cinterop.*
import libcurl.*

@OptIn(ExperimentalForeignApi::class)
fun main(args: Array<String>) {
    val curl = curl_easy_init()
    if (curl != null) {
        curl_easy_setopt(curl, CURLOPT_URL, "https://example.com")
        curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L)
        val res = curl_easy_perform(curl)
        if (res != CURLE_OK) {
            println("curl_easy_perform() failed ${curl_easy_strerror(res)?.toKString()}")
        }
        curl_easy_cleanup(curl)
    }
}
```

Kotlin 版本省去了显式的变量类型声明，其余部分与 C 版本基本相同。libcurl 库提供的各项调用在 Kotlin 版本中同样可用。

> 这里逐行直译了 C 代码。也可以改用更符合 Kotlin 惯例的写法。
>
{style="tip"}

## 编译并运行应用 {id="compile-and-run-the-application"}

1. 要编译应用，请在任务列表中执行 Gradle 任务 `runDebugExecutable<YourTargetName>`，或在终端中运行相应命令。例如：
 
   ```bash
   ./gradlew runDebugExecutableMacosArm64
   ```

   此时，构建会自动包含 cinterop 工具生成的代码。

2. 如果编译没有报错，请单击 `main()` 函数左侧的绿色 **Run** 图标，或按 <shortcut>Shift + Cmd + R</shortcut>/<shortcut>Shift + F10</shortcut>。

   IntelliJ IDEA 会打开 **Run** 选项卡，显示程序输出，也就是 [example.com](https://example.com/) 的页面内容。

   ![应用输出的 HTML 代码](native-output.png){width=700}

之所以能看到实际输出，是因为 `curl_easy_perform` 调用会将结果写入标准输出。可以使用 `curl_easy_setopt` 更改这一行为，隐藏输出。

> 可以在我们的[GitHub 仓库](https://github.com/kotlin-hands-on/intro-kotlin-native)中获取完整的项目代码。
>
{style="note"}

## 后续步骤 {id="what-s-next"}

深入了解[Kotlin 与 C 的互操作](native-c-interop.md)。
