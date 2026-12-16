[//]: # (title: 调试 Kotlin/Native)

Kotlin/Native 编译器可以生成包含调试信息的二进制文件，也可以创建用于[符号化崩溃报告](#debug-ios-applications)的调试符号文件。

调试信息兼容 [DWARF 2](https://dwarfstd.org/download.html) 规范，因此 LLDB 和 GDB 等现代调试器可以执行以下操作。

* [设置断点](#set-breakpoints)
* [单步执行](#use-stepping)
* [检查变量和类型信息](#inspect-variables)

> 由于 DWARF 5 之前的规范没有为 Kotlin 语言定义标识符，调试器在使用 DWARF 2 规范时会将 Kotlin 识别为 C89。
>
{style="note"}

## 生成包含调试信息的二进制文件 {id="generate-binaries-with-debug-information"}

在 IntelliJ IDEA、Android Studio 或 Xcode 中调试时，除非另有构建配置，否则会自动生成包含调试信息的二进制文件。

也可以通过以下方式手动启用调试，生成包含调试信息的二进制文件。

* **使用 Gradle 任务**。要获取调试版二进制文件，请执行 `linkDebug*` Gradle 任务。例如：

  ```bash
  ./gradlew linkDebugFrameworkNative
  ```

  任务名取决于二进制文件类型（例如 `linkDebugSharedNative`）或目标平台（例如 `linkDebugExecutableMacosArm64`）。

* **使用命令行编译器**。在命令行中编译 Kotlin/Native 二进制文件时添加 `-g` 选项。

  ```bash
  kotlinc-native hello.kt -g -o terminator
  ```

然后启动调试器。例如：

```bash
lldb terminator.kexe
```

调试器的输出如下。

```bash
$ cat - > hello.kt
fun main(args: Array<String>) {
  println("Hello world")
  println("I need your clothes, your boots and your motorcycle")
}
$ dist/bin/konanc -g hello.kt -o terminator
KtFile: hello.kt
$ lldb terminator.kexe
(lldb) target create "terminator.kexe"
Current executable set to 'terminator.kexe' (x86_64).
(lldb) b kfun:main(kotlin.Array<kotlin.String>)
Breakpoint 1: where = terminator.kexe`kfun:main(kotlin.Array<kotlin.String>) + 4 at hello.kt:2, address = 0x00000001000012e4
(lldb) r
Process 28473 launched: '/Users/minamoto/ws/.git-trees/debugger-fixes/terminator.kexe' (x86_64)
Process 28473 stopped
* thread #1, queue = 'com.apple.main-thread', stop reason = breakpoint 1.1
    frame #0: 0x00000001000012e4 terminator.kexe`kfun:main(kotlin.Array<kotlin.String>) at hello.kt:2
   1    fun main(args: Array<String>) {
-> 2      println("Hello world")
   3      println("I need your clothes, your boots and your motorcycle")
   4    }
(lldb) n
Hello world
Process 28473 stopped
* thread #1, queue = 'com.apple.main-thread', stop reason = step over
    frame #0: 0x00000001000012f0 terminator.kexe`kfun:main(kotlin.Array<kotlin.String>) at hello.kt:3
   1    fun main(args: Array<String>) {
   2      println("Hello world")
-> 3      println("I need your clothes, your boots and your motorcycle")
   4    }
(lldb)
```

## 设置断点 {id="set-breakpoints"}

现代调试器提供了多种设置断点的方式。下面按调试器分别介绍。

### LLDB

* 按名称设置：

  ```bash
  (lldb) b -n kfun:main(kotlin.Array<kotlin.String>)
  Breakpoint 4: where = terminator.kexe`kfun:main(kotlin.Array<kotlin.String>) + 4 at hello.kt:2, address = 0x00000001000012e4
  ```

  `-n` 是可选参数，默认使用该选项。

* 按位置设置（文件名和行号）：

  ```bash
  (lldb) b -f hello.kt -l 1
  Breakpoint 1: where = terminator.kexe`kfun:main(kotlin.Array<kotlin.String>) + 4 at hello.kt:2, address = 0x00000001000012e4
  ```

* 按地址设置：

  ```bash
  (lldb) b -a 0x00000001000012e4
  Breakpoint 2: address = 0x00000001000012e4
  ```

* 按正则表达式设置。这种方式适合调试编译器生成的代码，例如名称中包含 `#` 符号的 Lambda 表达式。

  ```bash
  (lldb) b -r main\(
  3: regex = 'main\(', locations = 1
    3.1: where = terminator.kexe`kfun:main(kotlin.Array<kotlin.String>) + 4 at hello.kt:2, address = terminator.kexe[0x00000001000012e4], unresolved, hit count = 0
  ```

### GDB

* 按正则表达式设置：

  ```bash
  (gdb) rbreak main(
  Breakpoint 1 at 0x1000109b4
  struct ktype:kotlin.Unit &kfun:main(kotlin.Array<kotlin.String>);
  ```

* _无法_ 按名称设置，因为按位置设置断点时使用 `:` 作为分隔符。

  ```bash
  (gdb) b kfun:main(kotlin.Array<kotlin.String>)
  No source file named kfun.
  Make breakpoint pending on future shared library load? (y or [n]) y
  Breakpoint 1 (kfun:main(kotlin.Array<kotlin.String>)) pending
  ```

* 按位置设置：

  ```bash
  (gdb) b hello.kt:1
  Breakpoint 2 at 0x100001704: file /Users/minamoto/ws/.git-trees/hello.kt, line 1.
  ```

* 按地址设置：

  ```bash
  (gdb) b *0x100001704
  Note: breakpoint 2 also set at pc 0x100001704.
  Breakpoint 3 at 0x100001704: file /Users/minamoto/ws/.git-trees/hello.kt, line 2.
  ```

## 单步执行 {id="use-stepping"}

单步执行函数的方式与调试 C/C++ 程序基本相同。

## 检查变量 {id="inspect-variables"}

无论是基本类型还是非基本类型，都可以直接检查用 `var` 声明的变量。

```bash
$ cat -n main.kt
     1  fun main(args: Array<String>) {
     2      var x = 1
     3      var y = 2
     4      var p = Point(x, y)
     5      println("p = $p")
     6  }
     7 
     8  data class Point(val x: Int, val y: Int)

$ lldb ./program.kexe -o 'b main.kt:5' -o
(lldb) target create "./program.kexe"
Current executable set to './program.kexe' (x86_64).
(lldb) b main.kt:5
Breakpoint 1: where = program.kexe`kfun:main(kotlin.Array<kotlin.String>) + 289 at main.kt:5
(lldb) r
Process 4985 stopped
* thread #1, name = 'program.kexe', stop reason = breakpoint 1.1
    frame #0: program.kexe`kfun:main(kotlin.Array<kotlin.String>) at main.kt:5
   2        var x = 1
   3        var y = 2
   4        var p = Point(x, y)
-> 5        println("p = $p")
   6    }
   7   
   8    data class Point(val x: Int, val y: Int)

Process 4985 launched: './program.kexe' (x86_64)
(lldb) fr var
(int) x = 1
(int) y = 2
(ObjHeader *) p = Point(x=1, y=2)

(lldb) v p->x
(int32_t) p->x = 1
```

## 调试 iOS 应用 {id="debug-ios-applications"}

调试 iOS 应用有时需要详细分析崩溃报告。崩溃报告通常需要进行符号化，即将内存地址转换为可读的源码位置。

要对 Kotlin 代码的地址进行符号化（例如处理堆栈跟踪中对应 Kotlin 代码的条目），需要专用的调试符号文件（`.dSYM`）。该文件将崩溃报告中的内存地址映射到实际的源码位置，例如函数名或行号。

在 Apple 平台上，Kotlin/Native 编译器默认会为发布版（经过优化的）二进制文件生成 `.dSYM` 文件。使用 Xcode 构建时，IDE 会在标准位置查找 `.dSYM` 文件，并自动用它们进行符号化。对于通过 IntelliJ IDEA 模板创建的项目，Xcode 也会自动检测其中的 `.dSYM` 文件。

在其他平台上，可以使用编译器选项 `-Xadd-light-debug` 将调试信息添加到生成的二进制文件中，但这会增大文件体积。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget> {
        binaries.all {
            freeCompilerArgs += "-Xadd-light-debug=enable"
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    targets.withType(org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget) {
        binaries.all {
            freeCompilerArgs += "-Xadd-light-debug=enable"
        }
    }
}
```

</tab>
</tabs>

有关崩溃报告的更多信息，请参阅[Apple 文档](https://developer.apple.com/documentation/xcode/diagnosing-issues-using-crash-reports-and-device-logs)。

## 已知问题 {id="known-issues"}

* Python 绑定存在性能问题。
* 调试器不支持表达式求值，目前也没有实现此功能的计划。

## 后续步骤 {id="what-s-next"}

[了解如何改进 iOS 代码中未处理的 Kotlin 异常的崩溃报告](native-faq.md#how-do-i-get-better-crash-reports-for-ios)
