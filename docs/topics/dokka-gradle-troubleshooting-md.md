[//]: # (title: 排查 Gradle 构建中的 Dokka 问题)

本页介绍在 Gradle 构建中使用 Dokka 生成文档时可能遇到的常见问题。

如果这里没有列出你遇到的问题，请到[问题跟踪系统](https://kotl.in/dokka-issues)提交反馈或报告问题，也可以在官方 [Kotlin Slack](https://kotlinlang.slack.com/) 上与 Dokka 社区交流。[获取 Slack 邀请](https://kotl.in/slack)。

## 内存问题 {id=memory-issues}

在大型项目中，Dokka 生成文档时可能占用大量内存，尤其是在处理大量数据时，内存用量可能超出 Gradle 的限制。

如果 Dokka 在生成文档时耗尽内存，构建就会失败。Gradle 可能会抛出 `java.lang.OutOfMemoryError: Metaspace` 等错误。

Dokka 团队正在改进性能，不过部分限制来自 Gradle 本身。

遇到内存问题时，可以尝试以下两种方法。

* [增大堆空间](#increase-heap-space)
* [在 Gradle 进程中运行 Dokka](#run-dokka-within-the-gradle-process)

### 增大堆空间 {id=increase-heap-space}

一种做法是为 Dokka 文档生成进程分配更大的 Java 堆空间。在 `build.gradle.kts` 文件中调整以下配置。

```kotlin
    dokka {
        // Dokka generates a new process managed by Gradle
        dokkaGeneratorIsolation = ProcessIsolation {
            // Configures heap size
            maxHeapSize = "4g"
        }
    }
```

示例将最大堆大小设为 4 GB（`"4g"`）。可以尝试不同的值并进行测试，找出适合你的构建的设置。

如果 Dokka 需要大幅增加堆空间，例如所需内存远高于 Gradle 本身的用量，请[在 Dokka 的 GitHub 仓库提交问题](https://kotl.in/dokka-issues)。

> 每个子项目都需要应用这项配置。建议在所有子项目共用的约定插件中配置 Dokka。
>
{style="note"}

### 在 Gradle 进程中运行 Dokka {id=run-dokka-within-the-gradle-process}

如果 Gradle 构建和 Dokka 文档生成都需要大量内存，分别运行两个进程可能会占用同一台机器上的大量内存。

为了更有效地使用内存，可以让 Dokka 在 Gradle 进程内运行。这样，只需为 Gradle 配置一次内存，无需为两个进程分别分配内存。

在 `build.gradle.kts` 文件中调整以下配置，让 Dokka 在 Gradle 进程中运行。

```kotlin
    dokka {
        // Runs Dokka in the current Gradle process
        dokkaGeneratorIsolation = ClassLoaderIsolation()
    }
```

与[增大堆空间](#increase-heap-space)一样，请通过测试确认此配置适合你的项目。

有关配置 Gradle 的 JVM 内存的详细信息，请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/config_gradle.html#sec:configuring_jvm_memory)。

> 更改 Gradle 的 Java 选项会启动新的 Gradle 守护进程，该进程可能长时间保持运行。你可以[手动停止其他 Gradle 进程](https://docs.gradle.org/current/userguide/gradle_daemon.html#sec:stopping_an_existing_daemon)。
>
> 此外，由于 Gradle 本身的问题，使用 `ClassLoaderIsolation()` 配置可能[导致内存泄漏](https://github.com/gradle/gradle/issues/18313)。
>
{style="note"}
