[//]: # (title: Kotlin 1.9.20 新特性)

<web-summary>阅读 Kotlin 1.9.20 发布说明，了解语言新特性、Kotlin Multiplatform、JVM、Native、JS 和 Wasm 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2023 年 11 月 1 日](releases.md#release-history)_

Kotlin 1.9.20 已发布，[所有目标的 K2 编译器都已进入 Beta 阶段](#new-kotlin-k2-compiler-updates)，[Kotlin Multiplatform 也已稳定](#kotlin-multiplatform-is-stable)。其他主要亮点如下：

* [为多平台项目配置提供新的默认层次结构模板](#template-for-configuring-multiplatform-projects)
* [Kotlin Multiplatform 全面支持 Gradle 配置缓存](#full-support-for-the-gradle-configuration-cache-in-kotlin-multiplatform)
* [Kotlin/Native 默认启用自定义内存分配器](#custom-memory-allocator-enabled-by-default)
* [提升 Kotlin/Native 垃圾回收器的性能](#performance-improvements-for-the-garbage-collector)
* [Kotlin/Wasm 新增目标并重命名现有目标](#new-wasm-wasi-target-and-the-renaming-of-the-wasm-target-to-wasm-js)
* [Kotlin/Wasm 标准库支持 WASI API](#support-for-the-wasi-api-in-the-standard-library)

以下视频简要介绍了这些更新：

<video src="https://www.youtube.com/v/Ol_96CHKqg8" title="Kotlin 1.9.20 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

以下 IDE 可使用支持 Kotlin 1.9.20 的插件：

| IDE | 支持的版本 |
|----------------|----------------------------------------|
| IntelliJ IDEA  | 2023.1.x, 2023.2.x, 2023.x             |
| Android Studio | Hedgehog (2023.1.1), Iguana (2023.2.1) |

> 从 IntelliJ IDEA 2023.3.x 和 Android Studio Iguana（2023.2.1）Canary 15 起，IDE 会自动内置并更新 Kotlin 插件。你只需更新项目中的 Kotlin 版本即可。
>
{style="note"}

## 新版 Kotlin K2 编译器的改进 {id=new-kotlin-k2-compiler-updates}

JetBrains 的 Kotlin 团队继续推动新版 K2 编译器走向稳定。它将显著提升性能，加快语言新特性的开发，统一 Kotlin 支持的各个平台，并为多平台项目提供更好的架构。

K2 在所有目标上均已进入 **Beta** 阶段。[阅读发布博文了解详情](https://blog.jetbrains.com/kotlin/2023/11/kotlin-1-9-20-released/)。

### 支持 Kotlin/Wasm {id=support-for-kotlinwasm}

从这一版本起，Kotlin/Wasm 支持新版 K2 编译器。[了解如何在项目中启用它](#how-to-enable-the-kotlin-k2-compiler)。

### 预览支持 K2 的 kapt 编译器插件 {id=preview-kapt-compiler-plugin-with-k2}

> kapt 编译器插件对 K2 的支持仍处于[实验阶段](components-stability.md)。
> 需要选择加入（详见下文），且仅供评估。
>
{style="warning"}

在 1.9.20 中，可以尝试将 [kapt 编译器插件](kapt.md)与 K2 编译器配合使用。
要在项目中使用 K2 编译器，请将以下选项添加到 `gradle.properties` 文件：

```text
kotlin.experimental.tryK2=true
kapt.use.k2=true
```

也可以按照以下步骤为 kapt 启用 K2：
1. 在 `build.gradle.kts` 文件中，将[语言版本](gradle-compiler-options.md#example-of-setting-languageversion)设为 `2.0`。
2. 在 `gradle.properties` 文件中添加 `kapt.use.k2=true`。

如果在搭配使用 kapt 和 K2 编译器时遇到问题，请在[问题跟踪系统](http://kotl.in/issue)中报告。

### 如何启用 Kotlin K2 编译器 {id=how-to-enable-the-kotlin-k2-compiler}

#### 在 Gradle 中启用 K2 {id=enable-k2-in-gradle}

要启用并测试 Kotlin K2 编译器，请通过以下编译器选项使用新的语言版本：

```bash
-language-version 2.0
```

你可以在 `build.gradle.kts` 文件中指定该选项：

```kotlin
kotlin {
    sourceSets.all {
        languageSettings {
            languageVersion = "2.0"
        }
    }
}
```

#### 在 Maven 中启用 K2 {id=enable-k2-in-maven}

要启用并测试 Kotlin K2 编译器，请更新 `pom.xml` 文件的 `<project/>` 部分：

```xml
<properties>
    <kotlin.compiler.languageVersion>2.0</kotlin.compiler.languageVersion>
</properties>
```

#### 在 IntelliJ IDEA 中启用 K2 {id=enable-k2-in-intellij-idea}

要在 IntelliJ IDEA 中启用并测试 Kotlin K2 编译器，请转到 **Settings** | **Build, Execution, Deployment** |
**Compiler** | **Kotlin Compiler**，将 **Language Version** 字段改为 `2.0 (experimental)`。

### 反馈新版 K2 编译器的使用体验 {id=leave-your-feedback-on-the-new-k2-compiler}

欢迎提供反馈！

* 在 Kotlin Slack 中直接向 K2 开发者反馈。
  先[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up?_gl=1*ju6cbn*_ga*MTA3MTk5NDkzMC4xNjQ2MDY3MDU4*_ga_9J976DJZ68*MTY1ODMzNzA3OS4xMDAuMS4xNjU4MzQwODEwLjYw)，
  然后加入 [#k2-early-adopters](https://kotlinlang.slack.com/archives/C03PK0PE257) 频道。
* 如果使用新版 K2 编译器时遇到问题，
  请在[问题跟踪系统](https://kotl.in/issue)中报告。
* [启用 Send usage statistics 选项](https://www.jetbrains.com/help/idea/settings-usage-statistics.html)，
  允许 JetBrains 收集匿名的 K2 使用数据。

## Kotlin/JVM

从 1.9.20 起，编译器可以生成包含 Java 21 字节码的类。

## Kotlin/Native

Kotlin 1.9.20 提供了稳定版内存管理器，默认启用新的内存分配器，改进了垃圾回收器的性能，还有以下多项更新：

* [默认启用自定义内存分配器](#custom-memory-allocator-enabled-by-default)
* [提升垃圾回收器的性能](#performance-improvements-for-the-garbage-collector)
* [增量编译 `klib` 构件](#incremental-compilation-of-klib-artifacts)
* [处理库链接问题](#managing-library-linkage-issues)
* [调用类构造函数时初始化伴生对象](#companion-object-initialization-on-class-constructor-calls)
* [所有 cinterop 声明都需要选择加入](#opt-in-requirement-for-all-cinterop-declarations)
* [自定义链接器错误消息](#custom-message-for-linker-errors)
* [移除旧版内存管理器](#removal-of-the-legacy-memory-manager)
* [调整目标分级政策](#change-to-our-target-tiers-policy)

### 默认启用自定义内存分配器 {id=custom-memory-allocator-enabled-by-default}

Kotlin 1.9.20 默认启用新的内存分配器，取代原先的默认分配器 `mimalloc`，以提高垃圾回收效率并改善 [Kotlin/Native 内存管理器](native-memory-manager.md)的运行时性能。

新的自定义分配器将系统内存划分为页，每页可以独立地按顺序清扫。
每次分配得到页内的一个内存块，页会记录块大小。
不同类型的页针对不同的分配大小进行了优化。
内存块连续排列，便于高效遍历所有已分配的块。

线程分配内存时，会根据所需大小查找合适的页。
每个线程都为不同的大小类别维护一组页。
通常，相应类别的当前页就能满足分配请求。
否则，线程会向共享分配空间请求另一页。
这一页可能已就绪，可能需要先清扫，也可能需要新建。

新分配器允许多个独立的分配空间同时存在，便于 Kotlin 团队尝试不同的页布局，进一步提升性能。

#### 如何启用自定义内存分配器 {id=how-to-enable-the-custom-memory-allocator}

从 Kotlin 1.9.20 起，新的内存分配器默认启用，无需额外配置。

如果发现内存占用过高，可以在 Gradle 构建脚本中用 `-Xallocator=mimalloc` 或 `-Xallocator=std` 切换回 `mimalloc` 或系统分配器。请在 [YouTrack](https://kotl.in/issue) 上报告此类问题，帮助我们改进新分配器。

新分配器的设计细节见 [README](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/runtime/src/alloc/custom/README.md)。

### 提升垃圾回收器的性能 {id=performance-improvements-for-the-garbage-collector}

Kotlin 团队持续改进新版 Kotlin/Native 内存管理器的性能和稳定性。
1.9.20 对垃圾回收器（GC）做了多项重要调整，亮点如下：

* [](#full-parallel-mark-to-reduce-the-pause-time-for-the-gc)
* [](#tracking-memory-in-big-chunks-to-improve-the-allocation-performance)

#### 通过完全并行标记缩短 GC 暂停时间 {id=full-parallel-mark-to-reduce-the-pause-time-for-the-gc}

以前，默认垃圾回收器只采用部分并行标记。在应用线程（mutator）暂停时，它会从自己的根（如线程局部变量和调用栈）开始标记。
与此同时，独立的 GC 线程负责从全局根开始标记，还负责处理那些正在执行原生代码、因而未暂停的应用线程的根。

当全局对象较少、应用线程大部分时间处于可运行状态并执行 Kotlin 代码时，这种方式效果不错。但典型的 iOS 应用并不符合这些条件。

现在，GC 采用完全并行标记，让已暂停的应用线程、GC 线程和可选的标记线程一起处理标记队列。默认情况下，以下线程参与标记：

* 已暂停的应用线程。处理完自己的根后，这些线程会继续参与整个标记过程，避免空闲等待。
* GC 线程。这确保至少有一个线程在执行标记。

这种新方式提高了标记效率，缩短了 GC 暂停时间。

#### 按大块内存跟踪分配以提高性能 {id=tracking-memory-in-big-chunks-to-improve-the-allocation-performance}

以前，GC 调度器会逐个跟踪对象的分配。但新的默认自定义分配器和 `mimalloc` 都会为多个对象一次性分配较大的内存区域，无需为每个对象单独分配存储空间。

Kotlin 1.9.20 改为按区域跟踪内存。这样每次分配时需要执行的任务更少，既能加快小对象的分配速度，又有助于降低垃圾回收器本身的内存占用。

### 增量编译 klib 构件 {id=incremental-compilation-of-klib-artifacts}

> 此功能仍处于[实验阶段](components-stability.md#stability-levels-explained)。
> 它可能随时更改或移除。使用前需选择加入（详见下文）。
> 仅供评估。欢迎在 [YouTrack](https://kotl.in/issue) 上提供反馈。
>
{style="warning"}

Kotlin 1.9.20 进一步缩短了 Kotlin/Native 的编译时间。
现在，将 `klib` 构件编译为原生代码时，部分步骤支持增量编译。

在调试模式下将 Kotlin 源码编译为原生二进制文件分为两个阶段：

1. 将源码编译为 `klib` 构件。
2. 将 `klib` 构件及其依赖项一起编译为二进制文件。

为了缩短第二阶段的编译时间，团队之前已为依赖项实现了编译器缓存。
依赖项只需编译为原生代码一次，之后每次编译二进制文件时都可以复用结果。
但只要项目有改动，从项目源码构建的 `klib` 构件就需要全部重新编译为原生代码。

采用新的增量编译方式后，如果修改项目模块只需将部分源码重新编译为 `klib` 构件，那么在下一阶段也只需将 `klib` 的相应部分重新编译为二进制文件。

要启用增量编译，请将以下选项添加到 `gradle.properties` 文件中：

```none
kotlin.incremental.native=true
```

如果遇到问题，请在 [YouTrack](https://kotl.in/issue) 中提交报告。

### 处理库链接问题 {id=managing-library-linkage-issues}

此版本改进了 Kotlin/Native 编译器处理 Kotlin 库链接问题的方式。错误消息现在使用签名名称代替哈希值，声明更易读，便于你定位和解决问题。例如：

```text
No function found for symbol 'org.samples/MyClass.removedFunction|removedFunction(kotlin.Int;kotlin.String){}[0]'
```
Kotlin/Native 编译器会检测第三方 Kotlin 库之间的链接问题，并在运行时报错。
例如，如果一个第三方 Kotlin 库的作者对实验性 API 做了不兼容的修改，
而另一个第三方 Kotlin 库使用了这些 API，就可能出现这类问题。

从 Kotlin 1.9.20 开始，编译器默认以静默模式检测链接问题。你可以在项目中调整此设置：

* 要在编译日志中记录这些问题，请使用编译器选项 `-Xpartial-linkage-loglevel=WARNING` 启用警告。
* 也可以使用 `-Xpartial-linkage-loglevel=ERROR` 将警告提升为编译错误。
此时编译会失败，编译日志会列出所有错误。你可以用此选项详细排查链接问题。

```kotlin
// An example of passing compiler options in a Gradle build file:
kotlin {
    macosX64("native") {
        binaries.executable()

        compilations.configureEach {
            compilerOptions.configure {
                // To report linkage issues as warnings:
                freeCompilerArgs.add("-Xpartial-linkage-loglevel=WARNING")

                // To raise linkage warnings to errors:
                freeCompilerArgs.add("-Xpartial-linkage-loglevel=ERROR")
            }
        }
    }
}
```

如果此功能引发意外问题，可以随时使用编译器选项 `-Xpartial-linkage=disable` 将其禁用。欢迎在[问题跟踪系统](https://kotl.in/issue)中反馈。

### 调用类构造函数时初始化伴生对象 {id=companion-object-initialization-on-class-constructor-calls}

从 Kotlin 1.9.20 开始，Kotlin/Native 后端会在类的构造函数中调用伴生对象的静态初始化器：

```kotlin
class Greeting {
    companion object {
        init {
            print("Hello, Kotlin!") 
        }
    }
}

fun main() {
    val start = Greeting() // Prints "Hello, Kotlin!"
}
```

这一行为现在与 Kotlin/JVM 一致。在 Kotlin/JVM 中，伴生对象在加载（解析）对应的类时初始化，符合 Java 静态初始化器的语义。

现在，各平台对这项功能的实现更加一致，
在 Kotlin Multiplatform 项目中共享代码也就更容易了。

### 所有 cinterop 声明均需选择加入 {id=opt-in-requirement-for-all-cinterop-declarations}

从 Kotlin 1.9.20 开始，`cinterop` 工具从 C 和 Objective-C 库（如 libcurl 和 libxml）生成的所有 Kotlin 声明都带有 `@ExperimentalForeignApi` 标记。如果缺少选择加入注解，代码将无法编译。

这是因为导入 C 和 Objective-C 库的功能仍处于[实验阶段](components-stability.md#stability-levels-explained)。我们建议只在项目的特定区域使用该功能，以便我们开始推进这项功能的稳定化工作时，你能更轻松地迁移。

> 对于 Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX），只有部分
> API 需要使用 `@ExperimentalForeignApi` 选择加入。使用这些 API 时，你会收到提示选择加入的警告。
>
{style="note"}

### 自定义链接器错误消息 {id=custom-message-for-linker-errors}

如果你是库作者，现在可以自定义错误消息，帮助用户解决链接器错误。

如果你的 Kotlin 库依赖 C 或 Objective-C 库（例如通过 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)引入），用户需要在本机安装这些依赖库，或在项目的构建脚本中显式配置它们。
以前，如果用户没有这样做，就会看到令人困惑的“Framework not found”消息。

现在，你可以在编译失败的消息中提供具体说明或链接。为此，请向 `cinterop` 传递编译器选项 `-Xuser-setup-hint`，或在 `.def` 文件中添加 `userSetupHint=message` 属性。

### 移除旧版内存管理器 {id=removal-of-the-legacy-memory-manager}

Kotlin 1.6.20 引入了[新版内存管理器](native-memory-manager.md)，并从 1.7.20 开始默认使用。
此后，新版内存管理器不断更新，性能持续改进，现已进入稳定阶段。

旧版内存管理器的弃用周期现已结束，我们将其移除。如果你仍在使用它，请从 `gradle.properties` 中移除 `kotlin.native.binary.memoryModel=strict` 选项，并按照[迁移指南](native-migration-guide.md)进行必要的修改。

### 调整目标平台分级策略 {id=change-to-our-target-tiers-policy}

我们提高了[一级支持](native-target-support.md#tier-1)的要求。对于符合一级标准的目标平台，Kotlin 团队现在承诺在不同的编译器版本之间保持源码兼容性和二进制兼容性。还必须定期使用持续集成（CI）工具测试这些目标平台，确保代码可以编译和运行。目前，macOS 主机上的一级目标平台包括：

* `macosX64`
* `macosArm64`
* `iosSimulatorArm64`
* `iosX64`

在 Kotlin 1.9.20 中，我们还移除了以下已弃用的目标平台：

* `iosArm32`
* `watchosX86`
* `wasm32`
* `mingwX86`
* `linuxMips32`
* `linuxMipsel32`

查看当前[支持的目标平台](native-target-support.md)的完整列表。

## Kotlin Multiplatform

Kotlin 1.9.20 的重点是让 Kotlin Multiplatform 进入稳定阶段。新版项目向导和其他重要功能也进一步改善了开发体验：

* [Kotlin Multiplatform 进入稳定阶段](#kotlin-multiplatform-is-stable)
* [多平台项目配置模板](#template-for-configuring-multiplatform-projects)
* [新版项目向导](#new-project-wizard)
* [全面支持 Gradle 配置缓存](#full-support-for-the-gradle-configuration-cache-in-kotlin-multiplatform)
* [在 Gradle 中更轻松地配置新版标准库](#easier-configuration-of-new-standard-library-versions-in-gradle)
* [默认支持第三方 cinterop 库](#default-support-for-third-party-cinterop-libraries)
* [Compose Multiplatform 项目支持 Kotlin/Native 编译缓存](#support-for-kotlin-native-compilation-caches-in-compose-multiplatform-projects)
* [兼容性指南](#compatibility-guidelines)

### Kotlin Multiplatform 进入稳定阶段 {id=kotlin-multiplatform-is-stable}

1.9.20 版本是 Kotlin 发展历程中的一座重要里程碑。[Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 终于进入稳定阶段，已经完全可以用于生产环境，你可以放心地在项目中使用这项技术。这也意味着 Kotlin Multiplatform 的后续开发将严格遵循我们的[向后兼容性规则](https://kotlinfoundation.org/language-committee-guidelines/)。

请注意，Kotlin Multiplatform 的部分高级功能仍在演进。使用这些功能时，你会收到警告，说明该功能当前的稳定性级别。要在 IntelliJ IDEA 中使用实验性功能，
需先在 **Settings** | **Advanced Settings** | **Kotlin** | **Experimental Multiplatform** 中显式启用。

* 访问 [Kotlin 博客](https://blog.jetbrains.com/kotlin/2023/11/kotlin-multiplatform-stable/)，详细了解 Kotlin Multiplatform 如何走向稳定以及未来的计划。
* 查阅[多平台兼容性指南](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html)，了解进入稳定阶段前所做的重大变更。
* 了解[预期声明与实际声明的机制](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)。这是 Kotlin Multiplatform 的重要组成部分，其中部分功能也已在此版本中进入稳定阶段。

### 多平台项目配置模板 {id=template-for-configuring-multiplatform-projects}

从 Kotlin 1.9.20 开始，Kotlin Gradle 插件会为常见的多平台开发场景自动创建共享源码集。
如果你的项目属于这些场景之一，就无需手动配置源码集层次结构，
只需显式指定项目所需的目标平台。

Kotlin Gradle 插件新增的默认层次结构模板简化了配置。
这是插件内置的预定义源码集层次结构模板，
其中包含 Kotlin 会根据你声明的目标平台自动创建的中间源码集。[查看完整模板](#see-the-full-hierarchy-template)。

#### 更轻松地创建项目 {id=create-your-project-easier}

假设你在搭载 Apple 芯片的 MacBook 上开发一个面向 Android 设备和 iPhone 的多平台项目。
下面对比不同 Kotlin 版本中该项目的配置方式：

<table>
   <tr>
       <td>Kotlin 1.9.0 及更早版本（典型配置）</td>
       <td>Kotlin 1.9.20</td>
   </tr>
   <tr>
<td>

```kotlin
kotlin {
    androidTarget()
    iosArm64()
    iosSimulatorArm64()

    sourceSets {
        val commonMain by getting

        val iosMain by creating {
            dependsOn(commonMain)
        }

        val iosArm64Main by getting {
            dependsOn(iosMain)
        }

        val iosSimulatorArm64Main by getting {
            dependsOn(iosMain)
        }
    }
}
```

</td>
<td>

```kotlin
kotlin {
    androidTarget()
    iosArm64()
    iosSimulatorArm64()

    // The iosMain source set is created automatically
}
```

</td>
</tr>
</table>

可以看到，使用默认层次结构模板能大幅减少配置项目所需的样板代码。

在代码中声明 `androidTarget`、`iosArm64` 和 `iosSimulatorArm64` 目标平台后，Kotlin Gradle 插件会从模板中找到合适的共享源码集并为你创建。生成的层次结构如下：

![默认目标层次结构的使用示例](default-hierarchy-example.svg){thumbnail="true" width="350" thumbnail-same-file="true"}

绿色表示实际创建并纳入项目的源码集，灰色表示默认模板中被忽略的源码集。

#### 使用源码集补全功能 {id=use-completion-for-source-sets}

为了方便你使用生成的项目结构，IntelliJ IDEA 现在支持补全通过默认层次结构模板创建的源码集：

<img src="multiplatform-hierarchy-completion.animated.gif" alt="IDE 自动补全源码集名称" width="350" preview-src="multiplatform-hierarchy-completion.png"/>

如果你没有声明某个目标平台，却尝试访问因此未创建的源码集，Kotlin 也会发出警告。
下面的示例中没有 JVM 目标平台（仅有 `androidTarget`，两者并不相同）。试着使用 `jvmMain` 源码集，看看会发生什么：

```kotlin
kotlin {
    androidTarget()
    iosArm64()
    iosSimulatorArm64()

    sourceSets {
        jvmMain {
        }
    }
}
```

此时 Kotlin 会在构建日志中发出警告：

```none
w: Accessed 'source set jvmMain' without registering the jvm target:
  kotlin {
      jvm() /* <- register the 'jvm' target */

      sourceSets.jvmMain.dependencies {

      }
  }
```

#### 设置目标平台层次结构 {id=set-up-the-target-hierarchy}

从 Kotlin 1.9.20 开始，默认层次结构模板会自动启用。大多数情况下无需额外配置。

不过，迁移 1.9.20 之前创建的项目时，如果曾通过调用 `dependsOn()` 手动引入中间源码集，你可能会收到警告。请根据具体情况按以下方式解决：

* 如果默认层次结构模板已涵盖你的中间源码集，请移除所有手动添加的 `dependsOn()`
  调用以及使用 `by creating` 创建的源码集。

  要查看所有默认源码集，请参阅[完整的层次结构模板](#see-the-full-hierarchy-template)。

* 如果你需要默认层次结构模板未提供的额外源码集，例如用于在 macOS 和 JVM 目标平台之间共享代码的源码集，
  可以调用 `applyDefaultHierarchyTemplate()` 显式重新应用模板来调整层次结构，
  再像往常一样使用 `dependsOn()` 手动配置额外的源码集：

  ```kotlin
  kotlin {
      jvm()
      macosArm64()
      iosArm64()
      iosSimulatorArm64()

      // Apply the default hierarchy explicitly. It'll create, for example, the iosMain source set:
      applyDefaultHierarchyTemplate()

      sourceSets {
          // Create an additional jvmAndMacos source set
          val jvmAndMacos by creating {
              dependsOn(commonMain.get())
          }

          macosArm64Main.get().dependsOn(jvmAndMacos)
          jvmMain.get().dependsOn(jvmAndMacos)
      }
  }
  ```

* 如果项目中的某些源码集与模板生成的源码集同名，
  但共享这些源码集的目标平台组合不同，目前还无法修改模板中各源码集之间
  默认的 `dependsOn` 关系。

  你可以从默认层次结构模板或手动创建的源码集中
  另选能满足需求的源码集，也可以完全禁用该模板。

  要禁用模板，请在 `gradle.properties` 中添加 `kotlin.mpp.applyDefaultHierarchyTemplate=false`，
  然后手动配置所有其他源码集。

  我们正在开发一个用于创建自定义层次结构模板的 API，以简化此类场景中的配置。

#### 查看完整的层次结构模板 {id=see-the-full-hierarchy-template collapsible="true"}

声明项目的编译目标平台后，插件会从模板中选取相应的共享源码集，在项目中创建它们。

![默认层次结构模板](full-template-hierarchy.svg)

> 此示例仅展示项目中的生产代码，省略了 `Main` 后缀（例如，用 `common` 表示 `commonMain`）。`*Test` 测试源码的层次结构完全相同。
>
{style="tip"}

### 新版项目向导 {id=new-project-wizard}

JetBrains 团队推出了一种创建跨平台项目的新方式——[Kotlin Multiplatform 网页向导](https://kmp.jetbrains.com)。

新版 Kotlin Multiplatform 向导的首个版本涵盖了最常见的 Kotlin Multiplatform 使用场景。我们综合考虑了用户对以往项目模板的所有反馈，力求让架构尽可能健壮可靠。

新向导采用分布式架构，多个前端可以共用一个后端。网页版是第一步。未来我们还会考虑开发 IDE 版和命令行工具。使用网页版时，你总能用上最新版向导，而在 IDE 中则需要等待下一个版本发布。

新向导进一步简化了项目配置。你可以根据移动端、服务端和桌面端的开发需求选择目标平台，定制项目。我们还计划在后续版本中加入对 Web 开发的支持。

<img src="multiplatform-web-wizard.png" alt="Kotlin Multiplatform 网页向导" width="400"/>

我们现在推荐使用新版项目向导创建 Kotlin 跨平台项目。从 1.9.20 开始，Kotlin 插件不再在 IntelliJ IDEA 中提供 **Kotlin Multiplatform** 项目向导。

新向导会引导你完成初始配置，让你更轻松地上手。
如果遇到问题，请在 [YouTrack](https://kotl.in/issue) 中反馈，帮助我们改善向导的使用体验。

<a href="https://kmp.jetbrains.com">
   <img src="multiplatform-create-project-button.png" alt="创建项目按钮" style="block"/>
</a>

### Kotlin Multiplatform 全面支持 Gradle 配置缓存 {id=full-support-for-the-gradle-configuration-cache-in-kotlin-multiplatform}

此前，我们已为 Kotlin 多平台库提供了 Gradle 配置缓存的[预览版](whatsnew19.md#preview-of-the-gradle-configuration-cache)。在 1.9.20 中，Kotlin Multiplatform 插件进一步扩展了支持范围。

现在，[Kotlin CocoaPods Gradle 插件](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-dsl-reference.html)以及 Xcode 构建所需的集成任务（如 `embedAndSignAppleFrameworkForXcode`）都支持 Gradle 配置缓存。

现在所有多平台项目都能借此缩短构建时间。
Gradle 配置缓存在后续构建中复用配置阶段的结果，从而加快构建速度。
有关详情和配置说明，请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:usage)。

### 在 Gradle 中更轻松地配置新版标准库 {id=easier-configuration-of-new-standard-library-versions-in-gradle}

创建多平台项目时，每个源码集都会自动添加对标准库（`stdlib`）的依赖。这是开始开发多平台项目最简单的方式。

以前，如果你想手动配置标准库依赖，就必须为每个源码集单独配置。从 `kotlin-stdlib:1.9.20` 开始，只需在根源码集 `commonMain` 中配置**一次**：

<table>
   <tr>
       <td>标准库 1.9.10 及更早版本</td>
       <td>标准库 1.9.20</td>
   </tr>
   <tr>
<td>

```kotlin
kotlin {
    sourceSets {
        // For the common source set
        val commonMain by getting {
            dependencies {
                implementation("org.jetbrains.kotlin:kotlin-stdlib-common:1.9.10")
            }
        }

        // For the JVM source set
        val jvmMain by getting {
            dependencies {
                implementation("org.jetbrains.kotlin:kotlin-stdlib:1.9.10")
            }
        }

        // For the JS source set
        val jsMain by getting {
            dependencies {
                implementation("org.jetbrains.kotlin:kotlin-stdlib-js:1.9.10")
            }
        }
    }
}
```

</td>
<td>

```kotlin
kotlin {
    sourceSets {
        commonMain {
            dependencies {
                implementation("org.jetbrains.kotlin:kotlin-stdlib:1.9.20")
            }
        }
    }
}
```

</td>
</tr>
</table>

标准库的 Gradle 元数据中新增了一些信息，
使 Gradle 能够自动为其他源码集解析出正确的标准库构件。

### 默认支持第三方 cinterop 库 {id=default-support-for-third-party-cinterop-libraries}

从 Kotlin 1.9.20 开始，应用了 [Kotlin CocoaPods Gradle](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html) 插件的项目默认支持所有 cinterop 依赖项，无需选择加入。

这意味着你可以共享更多原生代码，摆脱平台专属依赖项的限制。例如，现在可以向 `iosMain` 共享源码集添加[对 Pod 库的依赖](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-libraries.html)。

以前，只有 Kotlin/Native 发行版随附的[平台专属库](native-platform-libs.md)（如 Foundation、UIKit 和 POSIX）支持这种用法。现在，所有第三方 Pod 库在共享源码集中默认可用，无需再单独指定 Gradle 属性。

### Compose Multiplatform 项目支持 Kotlin/Native 编译缓存
{id=support-for-kotlin-native-compilation-caches-in-compose-multiplatform-projects}

此版本解决了与 Compose Multiplatform 编译器插件的兼容性问题。该问题主要影响
面向 iOS 的 Compose Multiplatform 项目。

以前，要绕过此问题，必须使用 Gradle 属性 `kotlin.native.cacheKind=none` 禁用缓存。但这样做会影响性能，因为 Kotlin/Native 编译器无法使用缓存，编译时间就会变长。

现在该问题已修复，你可以从 `gradle.properties` 文件中移除 `kotlin.native.cacheKind=none`，缩短 Compose Multiplatform 项目的编译时间。

有关缩短编译时间的更多技巧，请参阅 [Kotlin/Native 文档](native-improving-compilation-time.md)。

### 兼容性指南 {id=compatibility-guidelines}

配置项目时，请检查 Kotlin Multiplatform Gradle 插件与各版本 Gradle、Xcode 和 Android Gradle 插件（AGP）的兼容性：

| Kotlin Multiplatform Gradle 插件 | Gradle | Android Gradle 插件 | Xcode |
|---------------------------|------|----|----|
| 1.9.20        | 7.5 及更高版本 | 7.4.2–8.2 | 15.0，详见下文 |

从此版本开始，我们推荐使用 Xcode 15.0。Kotlin 完全支持 Xcode 15.0 随附的库，你可以在 Kotlin 代码的任何位置访问这些库。

不过，在大多数情况下，Xcode 14.3 应该仍可正常工作。请注意，如果本机使用的是 14.3 版，你可以看到 Xcode 15 随附的库，但无法访问它们。

## Kotlin/Wasm

在 1.9.20 中，Kotlin/Wasm 进入了 [Alpha 阶段](components-stability.md)。

* [兼容 Wasm GC 第 4 阶段及最终版操作码](#compatibility-with-wasm-gc-phase-4-and-final-opcodes)
* [新增 `wasm-wasi` 目标平台，并将 `wasm` 更名为 `wasm-js`](#new-wasm-wasi-target-and-the-renaming-of-the-wasm-target-to-wasm-js)
* [标准库支持 WASI API](#support-for-the-wasi-api-in-the-standard-library)
* [Kotlin/Wasm API 改进](#kotlin-wasm-api-improvements)

> Kotlin/Wasm 处于 [Alpha 阶段](components-stability.md)。
> 它随时可能发生变化，请仅用于评估。
>
> 欢迎在 [YouTrack](https://kotl.in/issue) 中反馈使用体验。
>
{style="note"}

### 兼容 Wasm GC 第 4 阶段及最终版操作码 {id=compatibility-with-wasm-gc-phase-4-and-final-opcodes}

随着 Wasm GC 进入最后阶段，操作码（二进制表示中使用的数值常量）也需要更新。
Kotlin 1.9.20 支持最新操作码，因此我们强烈建议将 Wasm 项目更新到最新版 Kotlin。
我们还建议使用配备 Wasm 环境的最新版浏览器：
* Chrome 及基于 Chromium 的浏览器需使用 119 或更高版本。
* Firefox 需使用 119 或更高版本。请注意，在 Firefox 119 中需要[手动启用 Wasm GC](wasm-faq.md)。

### 新增 wasm-wasi 目标平台，并将 wasm 更名为 wasm-js {id=new-wasm-wasi-target-and-the-renaming-of-the-wasm-target-to-wasm-js}

此版本为 Kotlin/Wasm 新增了 `wasm-wasi` 目标平台，并将 `wasm` 目标平台更名为 `wasm-js`。
在 Gradle DSL 中，这两个目标平台分别对应 `wasmWasi {}` 和 `wasmJs {}`。

要在项目中使用这些目标平台，请更新 `build.gradle.kts` 文件：

```kotlin
kotlin {
    wasmWasi {
        // ...
    }
    wasmJs {
        // ...
    }
}
```

之前引入的 `wasm {}` 块已弃用，请改用 `wasmJs {}`。

请按以下步骤迁移现有的 Kotlin/Wasm 项目：
* 在 `build.gradle.kts` 文件中，将 `wasm {}` 块更名为 `wasmJs {}`。
* 在项目结构中，将 `wasmMain` 目录更名为 `wasmJsMain`。

### 标准库支持 WASI API {id=support-for-the-wasi-api-in-the-standard-library}

此版本新增了对 Wasm 平台系统接口 [WASI](https://github.com/WebAssembly/WASI) 的支持。
WASI 提供一组用于访问系统资源的标准化 API，让你更轻松地在浏览器以外的环境（如服务端应用）中使用 Kotlin/Wasm。此外，WASI 还提供基于能力的安全机制，为访问外部资源提供额外保护。

要运行 Kotlin/Wasm 应用，你需要支持 Wasm 垃圾回收（GC）的虚拟机，例如 Node.js 或 Deno 提供的虚拟机。
Wasmtime、WasmEdge 等运行时仍在推进对 Wasm GC 的全面支持。

要导入 WASI 函数，请使用 `@WasmImport` 注解：

```kotlin
import kotlin.wasm.WasmImport

@WasmImport("wasi_snapshot_preview1", "clock_time_get")
private external fun wasiRawClockTimeGet(clockId: Int, precision: Long, resultPtr: Int): Int
```

[在我们的 GitHub 仓库中查看完整示例](https://github.com/Kotlin/kotlin-wasm-examples/tree/main/wasi-example)。

> 以 `wasmWasi` 为目标平台时，无法[与 JavaScript 互操作](wasm-js-interop.md)。
>
{style="note"}

### Kotlin/Wasm API 改进 {id=kotlin-wasm-api-improvements}

此版本改进了 Kotlin/Wasm API 的多处细节，使其更易用。
例如，DOM 事件监听器不再需要返回值：

<table>
   <tr>
       <td>1.9.20 之前</td>
       <td>1.9.20 中</td>
   </tr>
   <tr>
<td>

```kotlin
fun main() {
    window.onload = {
        document.body?.sayHello()
        null
    }
}
```

</td>
<td>

```kotlin
fun main() {
    window.onload = { document.body?.sayHello() }
}
```

</td>
</tr>
</table>

## Gradle

Kotlin 1.9.20 完全兼容 Gradle 6.8.3 至 8.1。你也可以使用更新的 Gradle 版本，最高可用到最新版，但可能会看到弃用警告，或遇到部分 Gradle 新功能无法正常工作的情况。

此版本包含以下变更：
* [测试夹具可以访问内部声明](#support-for-test-fixtures-to-access-internal-declarations)
* [新增配置 Konan 目录路径的属性](#new-property-to-configure-paths-to-konan-directories)
* [为 Kotlin/Native 任务新增构建报告指标](#new-build-report-metrics-for-kotlin-native-tasks)

### 测试夹具可以访问内部声明 {id=support-for-test-fixtures-to-access-internal-declarations}

在 Kotlin 1.9.20 中，如果使用 Gradle 的 `java-test-fixtures` 插件，[测试夹具](https://docs.gradle.org/current/userguide/java_testing.html#sec:java_test_fixtures)现在可以访问主源码集中类的 `internal` 声明。另外，所有测试源码也都可以访问测试夹具类中的所有 `internal` 声明。

### 新增配置 Konan 目录路径的属性 {id=new-property-to-configure-paths-to-konan-directories}

在 Kotlin 1.9.20 中，可以使用 Gradle 属性 `konan.data.dir` 自定义 `~/.konan` 目录的路径，无需通过环境变量 `KONAN_DATA_DIR` 进行配置。

你也可以在使用 `cinterop` 和 `konanc` 工具时，通过编译器选项 `-Xkonan-data-dir` 自定义 `~/.konan` 目录的路径。

### 为 Kotlin/Native 任务新增构建报告指标
{id=new-build-report-metrics-for-kotlin-native-tasks}

在 Kotlin 1.9.20 中，Gradle 构建报告新增了 Kotlin/Native 任务的指标。下面是一份包含这些指标的构建报告示例：

```none
Total time for Kotlin tasks: 20.81 s (93.1 % of all tasks time)
Time   |% of Kotlin time|Task                            
15.24 s|73.2 %          |:compileCommonMainKotlinMetadata
5.57 s |26.8 %          |:compileNativeMainKotlinMetadata

Task ':compileCommonMainKotlinMetadata' finished in 15.24 s
Task info:
  Kotlin language version: 2.0
Time metrics:
  Total Gradle task time: 15.24 s
  Spent time before task action: 0.16 s
  Task action before worker execution: 0.21 s
  Run native in process: 2.70 s
    Run entry point: 2.64 s
Size metrics:
  Start time of task action: 2023-07-27T11:04:17

Task ':compileNativeMainKotlinMetadata' finished in 5.57 s
Task info:
  Kotlin language version: 2.0
Time metrics:
  Total Gradle task time: 5.57 s
  Spent time before task action: 0.04 s
  Task action before worker execution: 0.02 s
  Run native in process: 1.48 s
    Run entry point: 1.47 s
Size metrics:
  Start time of task action: 2023-07-27T11:04:32
```

此外，`kotlin.experimental.tryK2` 构建报告现在还会列出所有已编译的 Kotlin/Native 任务及其使用的语言版本：

```none
##### 'kotlin.experimental.tryK2' results #####
:lib:compileCommonMainKotlinMetadata: 2.0 language version
:lib:compileKotlinJvm: 2.0 language version
:lib:compileKotlinIosArm64: 2.0 language version
:lib:compileKotlinIosSimulatorArm64: 2.0 language version
:lib:compileKotlinLinuxX64: 2.0 language version
:lib:compileTestKotlinJvm: 2.0 language version
:lib:compileTestKotlinIosSimulatorArm64: 2.0 language version
:lib:compileTestKotlinLinuxX64: 2.0 language version
##### 100% (8/8) tasks have been compiled with Kotlin 2.0 #####
```

> 如果你使用 Gradle 8.0，构建报告可能会出现一些问题，尤其是在启用 Gradle 配置缓存的情况下。这是已知问题，Gradle 8.1 及更高版本已修复。
>
{style="note"}

## 标准库 {id=standard-library}

在 Kotlin 1.9.20 中，[Kotlin/Native 标准库进入稳定阶段](#the-kotlin-native-standard-library-becomes-stable)，同时还带来了以下新功能：
* [用于替代 enumValues 的新泛型函数](#replacement-of-the-enum-class-values-generic-function)
* [提升 Kotlin/JS 中 HashMap 操作的性能](#improved-performance-of-hashmap-operations-in-kotlin-js)

### 用于替代 enumValues 的新泛型函数 {id=replacement-of-the-enum-class-values-generic-function}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能被移除或更改。
> 使用时需选择加入（详见下文）。请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 中反馈使用体验。
>
{style="warning"}

枚举类的 `entries` 属性在 Kotlin 1.9.0 中进入稳定阶段。它提供了一种更现代、更高效的方式来替代编译器合成的 `values()` 函数。Kotlin 1.9.20 又引入了 `enumEntries<T>()`，用于替代泛型函数 `enumValues<T>()`。

> 目前仍支持 `enumValues<T>()` 函数，但我们建议改用开销更小的 `enumEntries<T>()` 函数。每次调用 `enumValues<T>()` 都会创建新数组，而 `enumEntries<T>()` 每次都返回同一个列表，效率高得多。
>
{style="tip"}

例如：

```kotlin
enum class RGB { RED, GREEN, BLUE }

@OptIn(ExperimentalStdlibApi::class)
inline fun <reified T : Enum<T>> printAllValues() {
    print(enumEntries<T>().joinToString { it.name })
}

printAllValues<RGB>()
// RED, GREEN, BLUE
```

#### 如何启用 enumEntries 函数 {id=how-to-enable-the-enumentries-function}

要试用此功能，请使用 `@OptIn(ExperimentalStdlibApi::class)` 选择加入，并使用 1.9 或更高的语言版本。如果使用最新版 Kotlin Gradle 插件，无需指定语言版本即可试用此功能。

### Kotlin/Native 标准库进入稳定阶段
{id=the-kotlin-native-standard-library-becomes-stable}

在 Kotlin 1.9.0 中，我们[介绍了](whatsnew19.md#the-kotlin-native-standard-library-s-journey-towards-stabilization)为推动 Kotlin/Native 标准库走向稳定所采取的措施。到 Kotlin 1.9.20，我们终于完成了这项工作，Kotlin/Native 标准库正式进入稳定阶段。此版本的重要变更包括：

* 将 [`Vector128`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlinx.cinterop/-vector128/) 类从 `kotlin.native` 包移到了 `kotlinx.cinterop` 包。
* 将 Kotlin 1.9.0 引入的 `ExperimentalNativeApi` 和 `NativeRuntimeApi` 注解的选择加入要求级别从 `WARNING` 提升至 `ERROR`。
* Kotlin/Native 中的集合（如 [`ArrayList`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-array-list/) 和 [`HashMap`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-hash-map/)）现在可以检测并发修改。
* `Throwable` 类的 [`printStackTrace()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-throwable/print-stack-trace.html) 函数现在将内容输出到 `STDERR`，原先输出到 `STDOUT`。
  > `printStackTrace()` 的输出格式尚未稳定，可能会更改。
  >
  {style="warning"}

#### 原子操作 API 改进 {id=improvements-to-the-atomics-api}

在 Kotlin 1.9.0 中，我们曾提到，原子操作 API 将随 Kotlin/Native 标准库一起
进入稳定阶段。Kotlin 1.9.20 还引入了以下变更：

* 引入实验性的 `AtomicIntArray`、`AtomicLongArray` 和 `AtomicArray<T>` 类。这些新类在设计上特意与 Java 的原子数组保持一致，以便日后纳入通用标准库。
  > `AtomicIntArray`、`AtomicLongArray` 和 `AtomicArray<T>` 类处于
  > [实验阶段](components-stability.md#stability-levels-explained)，随时可能被移除或更改。
  > 如需试用，请使用 `@OptIn(ExperimentalStdlibApi::class)` 选择加入。请仅用于评估。
  > 欢迎在 [YouTrack](https://kotl.in/issue) 中反馈使用体验。
  >
  {style="warning"}
* `kotlin.native.concurrent` 包中在 Kotlin 1.9.0 中以 `WARNING` 级别弃用的原子操作 API，其弃用级别现已提升至 `ERROR`。
* 移除了 `kotlin.concurrent` 包中 [`AtomicInt`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.concurrent/-atomic-int/index.html) 和 [`AtomicLong`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.concurrent/-atomic-long/index.html) 类里弃用级别为 `ERROR` 的成员函数。
* `AtomicReference` 类的所有[成员函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.concurrent/-atomic-reference/#functions)现在都使用原子操作内建函数。

有关 Kotlin 1.9.20 中所有相关变更的更多信息，请参阅 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-61028/Behavioural-changes-to-the-Native-stdlib-API)。

### 提升 Kotlin/JS 中 HashMap 操作的性能
{id=improved-performance-of-hashmap-operations-in-kotlin-js}

Kotlin 1.9.20 提升了 Kotlin/JS 中 `HashMap` 操作的性能，并减少了内存占用。
Kotlin/JS 的内部实现改用了开放寻址法，因此以下操作的性能应有所提升：
* 向 `HashMap` 插入新元素。
* 在 `HashMap` 中查找已有元素。
* 遍历 `HashMap` 中的键或值。

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下重要更新：
* [JVM 元数据](https://kotlinlang.org/api/kotlinx-metadata-jvm/) API 参考——探索如何使用 Kotlin/JVM 解析元数据。
* [时间测量指南](time-measurement.md)——学习如何在 Kotlin 中计算和测量时间。
* 改进了 [Kotlin 之旅](kotlin-tour-welcome.md)中的集合章节——通过理论与实践相结合的章节学习 Kotlin 编程语言的基础知识。
* [绝对非空类型](generics.md#definitely-non-nullable-types)——了解绝对非空的泛型类型。
* 改进了[数组页面](arrays.md)——了解数组及其适用场景。
* [Kotlin Multiplatform 中的预期声明与实际声明](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)——了解 Kotlin Multiplatform 中的预期声明与实际声明机制。

## 安装 Kotlin 1.9.20 {id=install-kotlin-1920}

### 检查 IDE 版本 {id=check-the-ide-version}

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 2023.1.x 和 2023.2.x 会自动提示将 Kotlin 插件更新到 1.9.20 版。IntelliJ IDEA 2023.3 将内置 Kotlin 1.9.20 插件。

Android Studio Hedgehog（231）和 Iguana（232）将在后续版本中支持 Kotlin 1.9.20。

可以在 [GitHub 发布页面](https://github.com/JetBrains/kotlin/releases/tag/v1.9.20)下载新版命令行编译器。

### 配置 Gradle 设置 {id=configure-gradle-settings}

要下载 Kotlin 构件和依赖项，请更新 `settings.gradle(.kts)` 文件以使用 Maven Central 仓库：

```kotlin
pluginManagement {
    repositories {
        mavenCentral()
        gradlePluginPortal()
    }
}
```
{validate="false"}

如果不指定仓库，Gradle 会使用已停止维护的 JCenter 仓库，这可能导致 Kotlin 构件出现问题。
