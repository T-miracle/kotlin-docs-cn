[//]: # (title: Kotlin/Native 内存管理)

Kotlin/Native 采用现代内存管理器，与 JVM、Go 等主流技术使用的内存管理器类似，具有以下特性。

* 对象存储在共享堆上，任何线程都可以访问。
* 定期执行追踪式垃圾回收，回收从局部变量、全局变量等“根”出发无法到达的对象。

## 垃圾回收器 {id="garbage-collector"}

Kotlin/Native 的垃圾回收（GC）算法在不断演进。目前使用的是并发标记清除（CMS）回收器，不对堆进行分代。

GC 在独立线程上执行，根据内存压力的启发式判断或计时器触发。也可以[手动触发](#enable-garbage-collection-manually)。

GC 使用多个线程并行处理标记队列，包括应用线程、GC 线程以及可选的标记线程。应用线程和至少一个 GC 线程会参与标记过程。默认情况下，标记阶段与应用线程并发执行，以缩短 GC 暂停时间。可以通过[GC 日志](#monitor-gc-performance)监控 GC 性能。

> 使用编译器选项 `kotlin.native.binary.gcMarkSingleThreaded=true` 可以停用标记阶段的并行处理。不过，当堆较大时，这可能延长 GC 暂停时间。
>
{style="tip"}

标记阶段结束后，GC 会处理弱引用，将指向未标记对象的弱引用置空。默认情况下，弱引用会并发处理，以缩短 GC 暂停时间。

如果使用 CMS 时遇到问题，可以切回并行标记、并发清除（PMCS）模式。为此，请在 `gradle.properties` 文件中设置以下[二进制选项](native-binary-options.md)。

```none
kotlin.native.binary.gc=pmcs
```

### 手动触发垃圾回收 {id="enable-garbage-collection-manually"}

要强制启动垃圾回收器，请调用 `kotlin.native.internal.GC.collect()`。此方法会触发新一轮垃圾回收并等待其完成。

### 监控 GC 性能 {id="monitor-gc-performance"}

可以通过查看日志监控 GC 性能并诊断问题。要启用日志记录，请在 Gradle 构建脚本中设置以下编译器选项。

```none
-Xruntime-logs=gc=info
```

目前，日志仅输出到 `stderr`。

在 Apple 平台上，可以使用 Xcode Instruments 工具集分析 iOS 应用的性能。垃圾回收器通过 Instruments 中的标记事件（signpost）报告暂停情况。借助这些事件，可以在应用中记录自定义日志，检查应用卡顿是否与 GC 暂停发生在同一时间。

要跟踪应用中与 GC 相关的暂停，请执行以下步骤。

1. 在 `gradle.properties` 文件中设置以下编译器选项，启用此功能。
  
   ```none
   kotlin.native.binary.enableSafepointSignposts=true
   ```

2. 打开 Xcode，选择 **Product** | **Profile** 或按 <shortcut>Cmd + I</shortcut>。此操作会编译应用并启动 Instruments。
3. 在模板选择界面中选择 **os_signpost**。
4. 将 **subsystem** 设为 `org.kotlinlang.native.runtime`，将 **category** 设为 `safepoint`。
5. 单击红色录制按钮，运行应用并开始记录标记事件。

   ![使用标记事件跟踪 GC 暂停](native-gc-signposts.png){width=700}

   最下方图表中的每个蓝色块代表一次独立的标记事件，也就是一次 GC 暂停。

### 停用垃圾回收 {id="disable-garbage-collection"}

建议保持 GC 启用。不过，在特定情况下，例如进行测试，或程序运行时间很短且遇到 GC 问题时，可以停用 GC。请在 `gradle.properties` 文件中设置以下二进制选项。

```none
kotlin.native.binary.gc=noop
```

> 启用此选项后，GC 不再回收 Kotlin 对象，因此只要程序仍在运行，内存消耗就会持续增长。请注意避免耗尽系统内存。
>
{style="warning"}

## 内存消耗 {id="memory-consumption"}

Kotlin/Native 使用自己的[内存分配器](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/runtime/src/alloc/custom/README.md)。它将系统内存划分为多个页，可以按顺序逐页独立清扫。每次分配会在页内形成一个内存块，页会记录各个块的大小。不同类型的页针对不同大小的分配进行了优化。内存块连续排列，便于高效遍历所有已分配的块。

线程分配内存时，会根据所需内存的大小查找合适的页。每个线程针对不同的大小类别维护一组页。通常，对应大小类别的当前页足以满足分配请求。如果空间不足，线程会从共享分配空间中请求另一页。该页可能已经可用，也可能需要先清扫或新建。

Kotlin/Native 内存分配器内置了应对内存分配量突增的保护机制。如果应用线程在短时间内产生大量垃圾，GC 线程可能来不及回收，导致内存占用不断增长。此时，GC 会强制暂停所有应用线程（stop-the-world），直到本轮回收结束。

你可以自行监控内存消耗，检查内存泄漏并调整内存用量。

### 监控内存消耗 {id="monitor-memory-consumption"}

排查内存问题时，可以查看内存管理器的指标。在 Apple 平台上，还可以跟踪 Kotlin 的内存消耗。

#### 检查内存泄漏 {id="check-for-memory-leaks"}

调用 `kotlin.native.internal.GC.lastGCInfo()` 可以获取内存管理器的指标。该方法返回最近一次垃圾回收的统计信息，可用于以下场景。

* 排查使用全局变量时出现的内存泄漏。
* 运行测试时检查内存泄漏。

```kotlin
import kotlin.native.internal.*
import kotlin.test.*

class Resource

val global = mutableListOf<Resource>()

@OptIn(ExperimentalStdlibApi::class)
fun getUsage(): Long {
    GC.collect()
    return GC.lastGCInfo!!.memoryUsageAfter["heap"]!!.totalObjectsSizeBytes
}

fun run() {
    global.add(Resource())
    // The test will fail if you remove the next line
    global.clear()
}

@Test
fun test() {
    val before = getUsage()
    // A separate function is used to ensure that all temporary objects are cleared
    run()
    val after = getUsage()
    assertEquals(before, after)
}
```

#### 在 Apple 平台上跟踪内存消耗 {id="track-memory-consumption-on-apple-platforms"}

在 Apple 平台上排查内存问题时，可以查看 Kotlin 代码预留了多少内存。Kotlin 使用的内存带有标识符，可以通过 Xcode Instruments 中的 VM Tracker 等工具跟踪。

只有在使用 Kotlin/Native 默认内存分配器且 _同时_ 满足以下条件时，此功能才可用。

* **启用标记**。内存必须带有有效的标识符。Apple 建议使用 240 到 255 之间的数字，默认值为 246。

  设置 Gradle 属性 `kotlin.native.binary.mmapTag=0` 会停用标记。

* **使用 mmap 分配内存**。分配器应使用 `mmap` 系统调用将文件映射到内存中。

  如果设置 Gradle 属性 `kotlin.native.binary.disableMmap=true`，默认分配器会改用 `malloc`，不再使用 `mmap`。

* **启用分页**。必须启用内存分配的分页（缓冲）机制。

  如果设置 Gradle 属性 [`kotlin.native.binary.pagedAllocator=false`](#disable-allocator-paging)，分配器会改为按对象逐个预留内存。

### 调整内存消耗 {id="adjust-memory-consumption"}

如果内存消耗超出预期，可以尝试以下方法。

#### 更新 Kotlin {id="update-kotlin"}

将 Kotlin 更新至最新版本。我们在不断改进内存管理器，因此仅更新编译器就可能减少内存消耗。

#### 停用分配器分页 {id="disable-allocator-paging"}
<primary-label ref="experimental-opt-in"/>

可以停用内存分配的分页（缓冲）机制，让分配器按对象逐个预留内存。在某些情况下，这有助于满足严格的内存限制，或减少应用启动时的内存消耗。

为此，请在 `gradle.properties` 文件中设置以下选项。

```none
kotlin.native.binary.pagedAllocator=false
```

> 停用分配器分页后，就无法[在 Apple 平台上跟踪内存消耗](#track-memory-consumption-on-apple-platforms)。
> 
{style="note"}

#### 启用对 Latin-1 字符串的支持 {id="enable-support-for-latin-1-strings"}
<primary-label ref="experimental-opt-in"/>

默认情况下，Kotlin 使用 UTF-16 编码存储字符串，每个编码单元占两个字节。在某些情况下，字符串在二进制文件中占用的空间可能是源码中的两倍，读取数据时占用的内存也可能翻倍。

要减小应用二进制文件的体积并调整内存消耗，可以启用对 Latin-1 编码字符串的支持。[Latin-1 (ISO 8859-1)](https://en.wikipedia.org/wiki/ISO/IEC_8859-1) 编码仅需一个字节就能表示前 256 个 Unicode 字符中的任意一个。

要启用此功能，请在 `gradle.properties` 文件中设置以下选项。

```none
kotlin.native.binary.latin1Strings=true
```

启用 Latin-1 支持后，如果字符串中的所有字符都在 Latin-1 编码范围内，就使用 Latin-1 存储该字符串。否则，仍使用默认的 UTF-16 编码。

> 在此功能的实验阶段，cinterop 扩展函数 [`String.pin`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/pin.html)、[`String.usePinned`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/use-pinned.html) 和 [`String.refTo`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/ref-to.html) 的效率会有所降低。每次调用这些函数都可能触发字符串到 UTF-16 的自动转换。
> 
{style="note"}

如果以上方法都未能解决问题，请在 [YouTrack](https://kotl.in/issue) 中提交问题。

## 在后台运行单元测试 {id="unit-tests-in-the-background"}

单元测试中没有机制处理主线程队列，因此请勿使用未经模拟的 `Dispatchers.Main`。可以调用 `kotlinx-coroutines-test` 中的 `Dispatchers.setMain` 来模拟主调度器。

如果项目不依赖 `kotlinx.coroutines`，或由于某些原因无法使用 `Dispatchers.setMain`，可以尝试使用以下变通方案实现测试启动器。

```kotlin
package testlauncher

import platform.CoreFoundation.*
import kotlin.native.concurrent.*
import kotlin.native.internal.test.*
import kotlin.system.*

@OptIn(ObsoleteWorkersApi::class)
fun mainBackground(args: Array<String>): Unit = withWorker("main-background") {
    executeAfter(0L) {
        @OptIn(kotlin.experimental.ExperimentalNativeApi::class)
        val result = testLauncherEntryPoint(args)
        exitProcess(result)
    }
    CFRunLoopRun()
    error("CFRunLoopRun should never return")
}
```
{initial-collapse-state="collapsed" collapsible="true"}

然后，使用编译器选项 `-e testlauncher.mainBackground` 编译测试二进制文件。

## 后续步骤 {id="what-s-next"}

* [从旧版内存管理器迁移](native-migration-guide.md)
* [了解与 Swift/Objective-C ARC 集成的细节](native-arc-integration.md)
