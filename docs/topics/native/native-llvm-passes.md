[//]: # (title: 自定义 LLVM 后端的技巧)
<primary-label ref="advanced"/>

Kotlin/Native 编译器使用 [LLVM](https://llvm.org/) 为不同目标平台优化并生成二进制可执行文件。LLVM 处理过程占用了相当一部分编译时间，对大型应用而言，这段时间可能长到难以接受。

你可以自定义 Kotlin/Native 使用 LLVM 的方式，调整要执行的优化步骤（optimization pass）列表。

## 查看构建日志 {id="examine-the-build-log"}

要了解 LLVM 各个优化步骤占用的编译时间，可以按以下步骤查看构建日志。

1. 运行 `linkRelease*` Gradle 任务时传入 `-Pkotlin.internal.compiler.arguments.log.level=warning` 选项，让 Gradle 输出分析 LLVM 性能所需的信息。例如：

   ```bash
   ./gradlew linkReleaseExecutableMacosArm64 -Pkotlin.internal.compiler.arguments.log.level=warning
   ```

   任务执行时会输出所需的编译器实参。例如：

   ```none
   > Task :linkReleaseExecutableMacosArm64
   Run in-process tool "konanc"
   Entry point method = org.jetbrains.kotlin.cli.utilities.MainKt.daemonMain
   Classpath = [
           /Users/user/.konan/kotlin-native-prebuilt-macos-aarch64-2.2.0/konan/lib/kotlin-native-compiler-embeddable.jar
           /Users/user/.konan/kotlin-native-prebuilt-macos-aarch64-2.2.0/konan/lib/trove4j.jar
   ]
   Arguments = [
           -Xinclude=...
           -library
           /Users/user/.konan/kotlin-native-prebuilt-macos-aarch64-2.2.0/klib/common/stdlib
           -no-endorsed-libs
           -nostdlib
           ...
   ]
   ```

2. 使用刚才输出的实参运行命令行编译器，并额外传入 `-Xprofile-phases`。例如：

   ```bash
   /Users/user/.konan/kotlin-native-prebuilt-macos-aarch64-2.2.0/bin/kotlinc-native \
   -Xinclude=... \
   -library /Users/user/.konan/kotlin-native-prebuilt-macos-aarch64-2.2.0/klib/common/stdlib \
   ... \
   -Xprofile-phases
   ```

3. 在构建日志中查看生成的输出。日志可能有数万行，LLVM 性能分析结果位于末尾。

以下是对一个简单的 Kotlin/Native 程序执行上述操作后得到的日志片段。

```none
Frontend: 275 msec
PsiToIr: 1186 msec
...
... 30k lines
...
LinkBitcodeDependencies: 476 msec
StackProtectorPhase: 0 msec
MandatoryBitcodeLLVMPostprocessingPhase: 2 msec
===-------------------------------------------------------------------------===
                          Pass execution timing report
===-------------------------------------------------------------------------===
  Total Execution Time: 6.7726 seconds (6.7192 wall clock)

   ---User Time---   --System Time--   --User+System--   ---Wall Time---  --- Name ---
   0.9778 ( 22.4%)   0.5043 ( 21.0%)   1.4821 ( 21.9%)   1.4628 ( 21.8%)  InstCombinePass
   0.3827 (  8.8%)   0.2497 ( 10.4%)   0.6323 (  9.3%)   0.6283 (  9.4%)  InlinerPass
   0.2815 (  6.4%)   0.1792 (  7.5%)   0.4608 (  6.8%)   0.4555 (  6.8%)  SimplifyCFGPass
...
   0.6444 (100.0%)   0.5474 (100.0%)   1.1917 (100.0%)   1.1870 (100.0%)  Total

ModuleBitcodeOptimization: 8118 msec
...
LTOBitcodeOptimization: 1399 msec
...
```

Kotlin/Native 编译器会执行两组独立的 LLVM 优化步骤，分别对应模块优化和链接时优化。常规编译中，这两条流水线依次执行，主要区别在于各自运行的 LLVM 优化步骤不同。

在上面的日志中，两组 LLVM 优化分别为 `ModuleBitcodeOptimization` 和 `LTOBitcodeOptimization`。各组优化输出的表格列出了每个步骤的耗时。

## 自定义 LLVM 优化步骤 {id="customize-llvm-optimization-passes"}

如果某个步骤耗时异常长，可以跳过它。但这可能影响运行时性能，因此调整后应通过基准测试检查性能变化。

目前无法直接[停用某个优化步骤](https://youtrack.jetbrains.com/issue/KT-69212)，但可以使用以下编译器选项指定一份新的优化步骤列表。

| **选项** | **发布版二进制文件的默认值** |
|------------------------|--------------------------------------|
| `-Xllvm-module-passes` | `"default<O3>"`                      |
| `-Xllvm-lto-passes`    | `"internalize,globaldce,lto<O3>"`    |

默认值会展开为一长串实际执行的优化步骤。你需要从中移除不需要的部分。

要获取实际的优化步骤列表，请运行 [`opt`](https://llvm.org/docs/CommandGuide/opt.html) 工具。该工具会随 LLVM 发行版一起自动下载到 `~/.konan/dependencies/llvm-{VERSION}-{ARCH}-{OS}-dev-{BUILD}/bin` 目录中。

例如，要获取链接时优化步骤列表，请运行以下命令。

```bash
opt -print-pipeline-passes -passes="internalize,globaldce,lto<O3>" < /dev/null
```

该命令会输出一条警告和一长串优化步骤，具体内容取决于 LLVM 版本。

`opt` 工具列出的优化步骤与 Kotlin/Native 编译器实际执行的优化步骤有两处差异。

* 由于 `opt` 是调试工具，它会包含一个或多个 `verify` 步骤，而常规编译通常不执行这些验证步骤。
* Kotlin 编译器本身已经执行了去虚拟化优化，因此 Kotlin/Native 会停用 `devirt` 步骤。

每次停用优化步骤后，都应重新运行性能测试，检查运行时性能下降的幅度是否可接受。
