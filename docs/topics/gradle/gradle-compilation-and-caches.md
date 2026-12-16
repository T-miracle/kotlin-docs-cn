[//]: # (title: Kotlin Gradle 插件中的编译与缓存)

本页介绍以下主题：
* [增量编译](#incremental-compilation)
* [Gradle 构建缓存支持](#gradle-build-cache-support)
* [Gradle 配置缓存支持](#gradle-configuration-cache-support)
* [在 Gradle 中使用 Kotlin 守护进程](#the-kotlin-daemon-and-how-to-use-it-with-gradle)
* [回退到旧版编译器](#rolling-back-to-the-previous-compiler)
* [设置 Kotlin 编译器执行策略](compiler-execution-strategy.md)
* [Kotlin 编译器回退策略](compiler-execution-strategy.md#fallback-strategy)
* [试用最新语言版本](#trying-the-latest-language-version)
* [构建报告](#build-reports)

## 增量编译 {id=incremental-compilation}

Kotlin Gradle 插件支持增量编译，并在 Kotlin/JVM 和 Kotlin/JS 项目中默认启用该功能。增量编译会跟踪两次构建之间类路径中文件的变化，只编译受这些变化影响的文件。它可以与 [Gradle 构建缓存](#gradle-build-cache-support)配合使用，并支持[编译规避](https://docs.gradle.org/current/userguide/java_plugin.html#sec:java_compile_avoidance)。

对于 Kotlin/JVM，增量编译依赖类路径快照。快照记录模块的 API 结构，用于判断何时需要重新编译。为了优化整个编译流程，Kotlin 编译器使用两种类路径快照：

* **细粒度快照**包含属性、函数等类成员的详细信息。检测到成员级别的变更时，Kotlin 编译器只重新编译依赖已修改成员的类。为了保证性能，Kotlin Gradle 插件会为 Gradle 缓存中的 `.jar` 文件创建粗粒度快照。
* **粗粒度快照**只包含类的 [ABI](https://en.wikipedia.org/wiki/Application_binary_interface) 哈希值。如果某个类的 ABI 发生变化，Kotlin 编译器会重新编译依赖该类的所有类。这种方式适合不常变化的类，例如外部库中的类。

> Kotlin/JS 项目采用另一种基于历史文件的增量编译方式。
>
{style="note"}

有几种方式可以禁用增量编译：

* 对于 Kotlin/JVM 项目，设置 `kotlin.incremental=false`。
* 对于 Kotlin/JS 项目，设置 `kotlin.incremental.js=false`。
* 在命令行中传入 `-Pkotlin.incremental=false` 或 `-Pkotlin.incremental.js=false`。

  如果后续构建也要禁用增量编译，每次都需要传入该参数。

禁用增量编译后，增量缓存会在构建结束时失效。首次构建始终是全量构建。

> 增量编译中的问题有时要经过几轮构建才会显现。可以通过[构建报告](#build-reports)跟踪变更和编译历史，以便在报告问题时提供可复现的步骤。
>
{style="tip"}

要了解当前增量编译方式的工作原理及其与旧方式的区别，请参阅[这篇博文](https://blog.jetbrains.com/kotlin/2022/07/a-new-approach-to-incremental-compilation-in-kotlin/)。

## Gradle 构建缓存支持 {id=gradle-build-cache-support}

Kotlin 插件使用 [Gradle 构建缓存](https://docs.gradle.org/current/userguide/build_cache.html)保存构建输出，供后续构建复用。

要为所有 Kotlin 任务禁用缓存，请将系统属性 `kotlin.caching.enabled` 设为 `false`，即在运行构建时传入参数 `-Dkotlin.caching.enabled=false`。

## Gradle 配置缓存支持 {id=gradle-configuration-cache-support}

Kotlin 插件使用 [Gradle 配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html)，通过在后续构建中复用配置阶段的结果来加快构建速度。

启用配置缓存的方法请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:usage)。启用后，Kotlin Gradle 插件会自动使用该功能。

## 在 Gradle 中使用 Kotlin 守护进程 {id=the-kotlin-daemon-and-how-to-use-it-with-gradle}

[Kotlin 守护进程](kotlin-daemon.md)的运行方式取决于所用的构建系统：
* 使用 Gradle 构建时，它与 Gradle 守护进程配合编译项目。
* 使用 IntelliJ IDEA 内置构建系统编译项目时，它独立于 Gradle 守护进程运行。

在 Gradle 的[执行阶段](https://docs.gradle.org/current/userguide/build_lifecycle.html#sec:build_phases)，当某个 Kotlin 编译任务开始编译源代码时，Kotlin 守护进程就会启动。它会随 Gradle 守护进程一同停止，或在连续两小时没有执行 Kotlin 编译任务后自行停止。

Kotlin 守护进程与 Gradle 守护进程使用相同的 JDK。

### 设置 Kotlin 守护进程的 JVM 参数 {id=setting-kotlin-daemon-s-jvm-arguments}

可以通过以下方式设置参数。列表中靠后的设置会覆盖靠前的设置：
* [继承 Gradle 守护进程的参数](#gradle-daemon-arguments-inheritance)
* [`kotlin.daemon.jvm.options` 系统属性](#kotlin-daemon-jvm-options-system-property)
* [`kotlin.daemon.jvmargs` 属性](#kotlin-daemon-jvmargs-property)
* [`kotlin` 扩展](#kotlin-extension)
* [特定任务的定义](#specific-task-definition)

#### 继承 Gradle 守护进程的参数 {id=gradle-daemon-arguments-inheritance}

默认情况下，Kotlin 守护进程会从 Gradle 守护进程继承一组特定参数。直接为 Kotlin 守护进程指定的 JVM 参数会覆盖继承来的相应参数。例如，在 `gradle.properties` 文件中添加以下 JVM 参数：

```none
org.gradle.jvmargs=-Xmx1500m -Xms500m -XX:MaxMetaspaceSize=1g
```

Kotlin 守护进程的 JVM 参数中就会添加以下内容：

```none
-Xmx1500m -XX:ReservedCodeCacheSize=320m -XX:MaxMetaspaceSize=1g -XX:UseParallelGC -ea -XX:+UseCodeCacheFlushing -XX:+HeapDumpOnOutOfMemoryError -Djava.awt.headless=true -Djava.rmi.server.hostname=127.0.0.1 --add-exports=java.base/sun.nio.ch=ALL-UNNAMED
```

> 有关 Kotlin 守护进程处理 JVM 参数的默认行为，请参阅 [Kotlin 守护进程如何处理 JVM 参数](#kotlin-daemon-s-behavior-with-jvm-arguments)。
>
{style="note"}

#### `kotlin.daemon.jvm.options` 系统属性 {id=kotlin-daemon-jvm-options-system-property}

要通过 Gradle 守护进程的 JVM 参数传入 `kotlin.daemon.jvm.options` 系统属性，请在 `gradle.properties` 文件中进行如下设置：

```none
org.gradle.jvmargs=-Dkotlin.daemon.jvm.options=-Xmx1500m,Xms500m
```

传入参数时，请遵循以下规则：
* **只在** `Xmx`、`XX:MaxMetaspaceSize` 和 `XX:ReservedCodeCacheSize` 参数前加上减号 `-`。
* 用逗号（`,`）分隔参数，_不要_ 加空格。空格后的参数会传给 Gradle 守护进程，Kotlin 守护进程不会收到它们。

#### `kotlin.daemon.jvmargs` 属性 {id=kotlin-daemon-jvmargs-property}

你可以在 `gradle.properties` 文件中添加 `kotlin.daemon.jvmargs` 属性：

```none
kotlin.daemon.jvmargs=-Xmx1500m -Xms500m
```

如果这里和 Gradle 的 JVM 参数中都未指定 `ReservedCodeCacheSize`，Kotlin Gradle 插件会使用默认值 `320m`：

```none
-Xmx1500m -XX:ReservedCodeCacheSize=320m -Xms500m
```

#### `kotlin` 扩展 {id=kotlin-extension}

可以在 `kotlin` 扩展中指定参数：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    kotlinDaemonJvmArgs = listOf("-Xmx486m", "-Xms256m", "-XX:+UseParallelGC")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    kotlinDaemonJvmArgs = ["-Xmx486m", "-Xms256m", "-XX:+UseParallelGC"]
}
```

</tab>
</tabs>

#### 特定任务的定义 {id=specific-task-definition}

可以单独为某个任务指定参数：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.withType<CompileUsingKotlinDaemon>().configureEach {
    kotlinDaemonJvmArguments.set(listOf("-Xmx486m", "-Xms256m", "-XX:+UseParallelGC"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.withType(CompileUsingKotlinDaemon).configureEach { task ->
    task.kotlinDaemonJvmArguments = ["-Xmx1g", "-Xms512m"]
}
```

</tab>
</tabs>

> 在这种情况下，执行任务时可能会启动一个新的 Kotlin 守护进程实例。详见 [Kotlin 守护进程如何处理 JVM 参数](#kotlin-daemon-s-behavior-with-jvm-arguments)。
>
{style="note"}

### Kotlin 守护进程如何处理 JVM 参数 {id=kotlin-daemon-s-behavior-with-jvm-arguments}

配置 Kotlin 守护进程的 JVM 参数时，请注意以下几点：

* 如果不同子项目或任务使用不同的 JVM 参数组合，同时运行多个 Kotlin 守护进程实例是正常现象。
* 只有当 Gradle 运行相应的编译任务，而现有 Kotlin 守护进程中没有使用相同 JVM 参数组合的实例时，才可能启动新实例。
  假设项目有许多子项目，其中大多数对 Kotlin 守护进程的堆内存要求不高，只有一个很少编译的模块需要大量堆内存。这时应为该模块单独指定一组 JVM 参数。这样，只有需要编译该模块的开发者才会启动堆内存更大的 Kotlin 守护进程。
  > 如果已有 Kotlin 守护进程的堆内存足以完成当前编译请求，即使其他 JVM 参数与请求的参数不同，也会复用该进程，无需启动新实例。
  >
  {style="note"}

如果未显式指定以下参数，Kotlin 守护进程会从 Gradle 守护进程继承它们：

* `-Xmx`
* `-XX:MaxMetaspaceSize`
* `-XX:ReservedCodeCacheSize`。如果既未显式指定，也未继承，默认值为 `320m`。

Kotlin 守护进程默认使用以下 JVM 参数：
* `-XX:UseParallelGC`。仅在未指定其他垃圾收集器时使用此参数。
* `-ea`
* `-XX:+UseCodeCacheFlushing`
* `-Djava.awt.headless=true`
* `-D{java.servername.property}={localhostip}`
* `--add-exports=java.base/sun.nio.ch=ALL-UNNAMED`

> Kotlin 守护进程的默认 JVM 参数列表可能随版本变化。可以使用 [VisualVM](https://visualvm.github.io/) 等工具查看正在运行的 JVM 进程（如 Kotlin 守护进程）的实际配置。
>
{style="note"}

## 回退到旧版编译器 {id=rolling-back-to-the-previous-compiler}

从 Kotlin 2.0.0 开始，默认使用 K2 编译器。

在 Kotlin 2.0.0 至 2.3.21 中，可以通过以下任一方式使用旧版编译器：

* 在 `build.gradle.kts` 文件中，将[语言版本](gradle-compiler-options.md#example-of-setting-languageversion)设为 `1.9`。

  或者
* 使用编译器选项 `-language-version 1.9`。

从 Kotlin 2.4.0 开始，无法再回退到旧版编译器。

要了解 K2 编译器的优势，请参阅 [K2 编译器迁移指南](k2-compiler-migration-guide.md)。

## 试用最新语言版本 {id=trying-the-latest-language-version}

从 Kotlin 2.0.0 开始，可以在 `gradle.properties` 文件中设置 `kotlin.experimental.tryNext` 属性，试用最新语言版本。启用此属性后，Kotlin Gradle 插件会将语言版本设为当前 Kotlin 版本所用默认语言版本的下一个版本。例如，Kotlin 2.0.0 的默认语言版本为 2.0，启用该属性后使用的语言版本为 2.1。

也可以运行以下命令：

```shell
./gradlew assemble -Pkotlin.experimental.tryNext=true
``` 

在[构建报告](#build-reports)中，可以查看每个编译任务使用的语言版本。

## 构建报告 {id=build-reports}

构建报告记录了各编译阶段的耗时，以及无法进行增量编译的原因。如果编译耗时过长，或者同一项目多次编译的耗时相差很大，可以通过构建报告排查性能问题。

[Gradle 构建扫描](https://scans.gradle.com/)以单个 Gradle 任务为最小分析单位。Kotlin 构建报告提供了更详细的信息，有助于更快地定位构建性能问题。

分析耗时较长的编译任务的构建报告，通常能帮助解决两类问题：
* 构建没有使用增量编译。分析报告中记录的原因，解决根本问题。
* 构建使用了增量编译，但耗时仍然过长。尝试重新组织源文件，例如拆分大文件，将不同的类保存在不同的文件中，重构大型类，或将顶层函数分散到多个文件中。

构建报告还会显示项目使用的 Kotlin 版本。此外，从 Kotlin 1.9.0 开始，你还可以在 [Gradle 构建扫描](https://scans.gradle.com/)中查看编译代码所用的编译器。

了解[如何阅读构建报告](https://blog.jetbrains.com/kotlin/2022/06/introducing-kotlin-build-reports/#how_to_read_build_reports)以及 [JetBrains 如何使用构建报告](https://blog.jetbrains.com/kotlin/2022/06/introducing-kotlin-build-reports/#how_we_use_build_reports_in_jetbrains)。

### 启用构建报告 {id=enabling-build-reports}

要启用构建报告，请在 `gradle.properties` 中声明报告的输出位置：

```none
kotlin.build.report.output=file
```

可以单独或组合使用以下输出选项：

| 选项 | 说明 |
|---------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `file` | 将构建报告以便于阅读的格式保存到本地文件。默认路径为 `${project_folder}/build/reports/kotlin-build/${project_name}-timestamp.txt`。 |
| `single_file` | 将构建报告以对象形式保存到指定的本地文件。 |
| `build_scan` | 将构建报告保存到[构建扫描](https://scans.gradle.com/)的 `custom values` 部分。Gradle Enterprise 插件会限制自定义值的数量和长度，大型项目中可能会丢失部分值。 |
| `http` | 通过 HTTP(S) 提交构建报告。使用 POST 方法发送 JSON 格式的指标。可以在 [Kotlin 仓库](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/report/data/GradleCompileStatisticsData.kt)中查看当前版本发送的数据结构，在[这篇博文](https://blog.jetbrains.com/kotlin/2022/06/introducing-kotlin-build-reports/#enable_build_reports)中查看 HTTP 端点示例。 |
| `json` | 将构建报告以 JSON 格式保存到本地文件。默认路径为 `${project_folder}/build/reports/kotlin-build/${project_name}-build-<date-time>-<index>.json`。 |

`kotlin.build.report` 支持以下选项：

```none
# Required outputs. Any combination is allowed
kotlin.build.report.output=file,single_file,http,build_scan,json

# Mandatory if single_file output is used. Where to put reports 
# Use instead of the deprecated `kotlin.internal.single.build.metrics.file` property
kotlin.build.report.single_file=my/directory/path/some_filename

# Optional. Output directory for file-based or JSON reports. Default: build/reports/kotlin-build/
kotlin.build.report.file.output_dir=kotlin-reports

# Optional. Label for marking your build report (for example, debug parameters)
kotlin.build.report.label=some_label
```

以下选项仅适用于 HTTP：

```none
# Mandatory. Where to post HTTP(S)-based reports
kotlin.build.report.http.url=http://127.0.0.1:8080

# Optional. User and password if the HTTP endpoint requires authentication
kotlin.build.report.http.user=someUser
kotlin.build.report.http.password=somePassword

# Optional. Add a Git branch name of a build to a build report
kotlin.build.report.http.include_git_branch.name=true|false

# Optional. Add compiler arguments to a build report
# If a project contains many modules, its compiler arguments in the report can be very heavy and not that helpful
kotlin.build.report.include_compiler_arguments=true|false
```

### 自定义值的数量限制 {id=limit-of-custom-values}

Kotlin 构建报告通过 [Gradle 自定义值](https://docs.gradle.com/enterprise/tutorials/extending-build-scans/)收集构建扫描统计信息。你和各种 Gradle 插件都可以写入自定义值。自定义值的数量有上限，当前上限请参阅[构建扫描插件文档](https://docs.gradle.com/enterprise/gradle-plugin/#adding_custom_values)。

在大型项目中，自定义值可能非常多。如果数量超过上限，日志中就会出现以下消息：

```text
Maximum number of custom values (1,000) exceeded
```

要减少 Kotlin 插件生成的自定义值数量，可以在 `gradle.properties` 中设置以下属性：

```none
kotlin.build.report.build_scan.custom_values_limit=500
```

### 停止收集项目属性和系统属性 {id=switching-off-collecting-project-and-system-properties}

通过 HTTP 发送的构建统计日志可能包含部分项目属性和系统属性。这些属性会影响构建行为，因此记录它们有助于分析构建。不过，这些属性也可能包含敏感数据，例如密码或项目的完整路径。

要停止收集这些统计信息，请在 `gradle.properties` 中添加 `kotlin.build.report.http.verbose_environment` 属性。

> JetBrains 不会收集这些统计信息。[报告的保存位置](#enabling-build-reports)由你自行选择。
> 
{style="note"}

## 下一步 {id=what-s-next}

继续了解以下主题：
* [Gradle 基础知识和具体用法](https://docs.gradle.org/current/userguide/userguide.html)。
* [Gradle 插件变体支持](gradle-plugin-variants.md)。
* [编译器执行策略](compiler-execution-strategy.md)
