[//]: # (title: Kotlin/Native 库)

## 编译库 {id="library-compilation"}

可以使用项目构建文件或 Kotlin/Native 编译器为库生成 `*.klib` 构件。

### 使用 Gradle 构建文件 {id="using-gradle-build-file"}

在 Gradle 构建文件中指定[Kotlin/Native 目标平台](native-target-support.md)，即可将库编译为 `*.klib` 构件。

1. 在 `build.gradle(.kts)` 文件中声明至少一个 Kotlin/Native 目标平台。例如：

   ```kotlin
   // build.gradle.kts
   plugins {
       kotlin("multiplatform") version "%kotlinVersion%"
   }
 
   kotlin {
       macosArm64()    // on macOS
       // linuxArm64() // on Linux
       // mingwX64()   // on Windows
   }
   ```

2. 运行 `<target>Klib` 任务。例如：

   ```bash
   ./gradlew macosArm64Klib
   ```

Gradle 会自动为该目标平台编译源文件，并在项目的 `build/libs` 目录中生成 `.klib` 构件。

### 使用 Kotlin/Native 编译器 {id=using-kotlin-native-compiler}

要使用 Kotlin/Native 编译器生成库，请执行以下步骤。

1. [下载并安装 Kotlin/Native 编译器](native-get-started.md#download-and-install-the-compiler)。
2. 使用 `-produce library` 或 `-p library` 选项将 Kotlin/Native 源文件编译为库。

   ```bash
   kotlinc-native foo.kt -p library -o bar
   ```

   此命令将 `foo.kt` 文件的内容编译为名为 `bar` 的库，生成 `bar.klib` 构件。

3. 要将另一个文件链接到该库，请使用 `-library <name>` 或 `-l <name>` 选项。例如：

   ```bash
   kotlinc-native qux.kt -l bar
   ```
   
   此命令编译 `qux.kt` 源文件并链接 `bar.klib` 库，最终生成二进制可执行文件 `program.kexe`。

## klib 工具 {id="klib-utility"}

使用 **klib** 库管理工具可以查看库的内容，语法如下。

```bash
klib <command> <library path> [<option>]
```

目前可以使用以下命令。

| 命令 | 说明 |
|---|---|
| `info` | 显示库的基本信息。 |
| `dump-abi` | 输出库的 ABI 快照。快照中的每一行对应一条声明。如果某条声明发生了不兼容的 ABI 变更，就会反映在快照的对应行中。 |
| `dump-ir` | 输出库中各声明的中间表示（IR）。仅用于调试。 |
| `dump-ir-signatures` | 分别列出库中所有非私有声明和库所使用的所有非私有声明的 IR 签名。此命令仅依赖 IR 中的数据。 |
| `dump-ir-inlinable-functions` | 输出库中可内联函数的 IR。仅用于调试。 |
| `dump-metadata` | 输出库中所有声明的元数据。仅用于调试。 |
| `dump-metadata-signatures` | 根据库的元数据输出库中所有非私有声明的 IR 签名。通常，输出与根据 IR 生成签名的 `dump-ir-signatures` 命令相同。但如果编译时使用了会转换 IR 的编译器插件（如 Compose），经插件修改的声明可能具有不同的签名。 |

上面所有以 `dump-` 开头的命令都接受额外的 `-signature-version {N}` 实参，用于指定 klib 工具输出的 IR 签名版本。如果未指定，则使用库支持的最新版本。例如：

```bash
klib dump-metadata-signatures mylib.klib -signature-version 1
```

此外，`dump-metadata` 命令还接受 `-print-signatures {true|false}` 实参，用于指定 klib 工具是否在输出中显示每条声明的 IR 签名。

## 创建并使用库 {id="creating-and-using-a-library"}

1. 创建一个库，将以下源码写入 `kotlinizer.kt`。

   ```kotlin
   package kotlinizer

   val String.kotlinized
       get() = "Kotlin $this"
   ```

2. 将库编译为 `.klib` 文件。

   ```bash
   kotlinc-native kotlinizer.kt -p library -o kotlinizer
   ```

3. 在当前目录中检查生成的库文件。

   ```bash
   ls kotlinizer.klib
   ```

4. 查看库的基本信息。

   ```bash
   klib info kotlinizer.klib
   ```

5. 在 `use.kt` 文件中编写一个简短的程序。

   ```kotlin
   import kotlinizer.*

   fun main(args: Array<String>) {
       println("Hello, ${"world".kotlinized}!")
   }
   ```

6. 编译程序，将源文件 `use.kt` 链接到刚才创建的库。

   ```bash
   kotlinc-native use.kt -l kotlinizer -o kohello
   ```

7. 运行程序。

   ```bash
   ./kohello.kexe
   ```

输出中应显示 `Hello, Kotlin world!`。

## 库的查找顺序 {id="library-search-sequence"}

> 库的查找机制即将发生变化。请留意本节的更新，避免依赖已弃用的选项。
> 
{style="note"}

指定 `-library foo` 选项后，编译器会按以下顺序查找 `foo` 库。

1. 当前编译目录或指定的绝对路径。
2. 默认仓库中安装的库。

   > 默认仓库为 `~/.konan`。可以通过设置 Gradle 属性 `konan.data.dir` 更改此位置。
   > 
   > 也可以在使用 `cinterop` 和 `konanc` 工具时，通过编译器选项 `-Xkonan-data-dir` 自定义目录路径。
   > 
   {style="note"}

3. 安装在 `$installation/klib` 目录中的库。

## 库格式 {id="library-format"}

Kotlin/Native 库是具有预定义目录结构的 ZIP 文件。

将 `foo.klib` 解压到 `foo/` 后，目录结构如下。

```text
- foo/
  - $component_name/
    - ir/
      - Serialized Kotlin IR.
    - targets/
      - $platform/
        - kotlin/
          - Kotlin compiled to LLVM bitcode.
        - native/
          - Bitcode files of additional native objects.
      - $another_platform/
        - There can be several platform specific kotlin and native pairs.
    - linkdata/
      - A set of ProtoBuf files with serialized linkage metadata.
    - resources/
      - General resources such as images. (Not used yet).
    - manifest - A file in the java property format describing the library.
```

可以在 Kotlin/Native 编译器安装目录下的 `klib/common/stdlib` 中查看一个实际示例。

## 在 klib 中使用相对路径 {id="using-relative-paths-in-klibs"}

源文件序列化后的 IR 是 `klib` 库的[组成部分](#library-format)。其中包含生成正确的调试信息所需的文件路径。默认情况下，保存的是绝对路径。

使用编译器选项 `-Xklib-relative-path-base` 可以更改路径格式，让构件中只保存相对路径。要使用此选项，请传入一个或多个源文件的基准路径。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named<KotlinCompilationTask<*>>("compileKotlin").configure {
    // $base is a base path of source files
    compilerOptions.freeCompilerArgs.add("-Xklib-relative-path-base=$base")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named('compileKotlin', KotlinCompilationTask) {
    compilerOptions {
        // $base is a base path of source files
        freeCompilerArgs.add("-Xklib-relative-path-base=$base")
    }
}
``` 

</tab>
</tabs>

## 后续步骤 {id="what-s-next"}

[了解如何使用 cinterop 工具生成 `*.klib` 构件](native-definition-file.md)
