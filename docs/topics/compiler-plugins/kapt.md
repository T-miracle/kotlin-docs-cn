[//]: # (title: kapt 编译器插件)

<tldr>

* 以下情况请使用 **kapt**：
   * 项目使用 Maven 构建。
   * 项目使用 Gradle 构建，但所需的 Java 注解处理器尚不支持 KSP。[查看支持的库列表](ksp-overview.md#supported-libraries)。
* 以下情况请使用 **[KSP](ksp-overview.md)**：
   * 项目使用 Gradle 构建，且所需的 Java 注解处理器支持 KSP。
   * 你想编写自己的注解处理器。

</tldr>

kapt 编译器插件支持 Maven 和 Gradle，让你可以在 Kotlin 中使用现有的 Java 注解处理器。它会先根据 Kotlin 源码生成存根文件，然后对这些存根运行 Java 注解处理器。

这样就能在 Kotlin 项目中为 [MapStruct](https://mapstruct.org/) 和 [Data Binding](https://developer.android.com/topic/libraries/data-binding/index.html) 等库执行基于 Java 的注解处理。

> IntelliJ 构建系统不支持 kapt。要在 IntelliJ IDEA 中重新运行注解处理，请从 **Maven** 工具窗口启动构建。
>
{style="warning"}

## 设置插件 {id=set-up-the-plugin}

可以为 [Gradle](#set-up-in-gradle) 或 [Maven](#set-up-in-maven) 配置 kapt 插件，也可以在[命令行](#cli)中使用它。

### Gradle {id="set-up-in-gradle"}

在 Gradle 中使用 kapt 的步骤如下：

1. 在构建脚本 `build.gradle(.kts)` 中应用 `kapt` Gradle 插件：

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   plugins {
       kotlin("kapt") version "%kotlinVersion%"
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   plugins {
       id "org.jetbrains.kotlin.kapt" version "%kotlinVersion%"
   }
   ```

   </tab>
   </tabs>

2. 在 `dependencies {}` 代码块中使用 `kapt` 配置添加相应的依赖项：

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   dependencies {
       kapt("groupId:artifactId:version")
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   dependencies {
       kapt 'groupId:artifactId:version'
   }
   ```

   </tab>
   </tabs>

3. 如果之前使用 [Android 提供的注解处理器支持](https://developer.android.com/build/annotation-processors)，请将 `annotationProcessor` 配置替换为 `kapt`。如果项目中包含 Java 类，kapt 插件也会处理它们。

如果对 `androidTest` 或 `test` 源码使用注解处理器，相应的 `kapt` 配置分别名为 `kaptAndroidTest` 和 `kaptTest`。两者都继承自 `kapt`，因此通过 `kapt` 声明的依赖项可以同时用于生产代码和测试代码。

### Maven {id="set-up-in-maven"}

可以使用 [`<extensions>` 选项](#automatic-configuration)简化 kapt 配置，也可以[手动配置](#manual-configuration)以完全控制 kapt 的执行过程。

#### 自动配置 {id=automatic-configuration}

为 Kotlin Maven 插件启用 `<extensions>` 选项可简化 kapt 配置。这样就不必在 kapt 的 `<execution>` 部分手动设置目标或源码目录。

要自动配置 kapt，请在构建文件 `pom.xml` 中将 `kotlin-maven-plugin` 的 `<extensions>` 选项设为 `true`：

```xml
<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    <artifactId>kotlin-maven-plugin</artifactId>
    <version>${kotlin.version}</version>
    <extensions>true</extensions>
    <configuration>
        <annotationProcessorPaths>
            <!-- Specify your annotation processors here -->
            <annotationProcessorPath>
                <groupId>org.mapstruct</groupId>
                <artifactId>mapstruct-processor</artifactId>
                <version>1.6.3</version>
            </annotationProcessorPath>
        </annotationProcessorPaths>
    </configuration>
</plugin>
```

有关 `<extensions>` 选项的详情，请参阅[自动配置](maven-configure-project.md#automatic-configuration)。

#### 手动配置 {id=manual-configuration}

要在 Kotlin Maven 项目中手动设置 kapt，请在 `compile` 执行项之前添加 `kotlin-maven-plugin` 的 `kapt` 目标执行项：

```xml
<execution>
    <id>kapt</id>
    <goals>
        <goal>kapt</goal>
    </goals>
    <configuration>
        <sourceDirs>
            <sourceDir>src/main/kotlin</sourceDir>
            <sourceDir>src/main/java</sourceDir>
        </sourceDirs>
        <annotationProcessorPaths>
            <!-- Specify your annotation processors here -->
            <annotationProcessorPath>
                <groupId>org.mapstruct</groupId>
                <artifactId>mapstruct-processor</artifactId>
                <version>1.6.3</version>
            </annotationProcessorPath>
        </annotationProcessorPaths>
    </configuration>
</execution>
```

要配置注解处理模式，请在 `<configuration>` 代码块中设置 [`aptMode`](#annotation-processor-configuration) 选项。例如：

```xml
<configuration>
   ...
   <aptMode>stubs</aptMode>
</configuration>
```

### CLI

Kotlin 编译器的二进制发行包提供了独立的 kapt 命令行工具。

要在命令行中运行 kapt，请使用：

```bash
kapt <options> <source files>
```

例如：

```bash
kapt -Kapt-mode=stubsAndApt \
  -Kapt-sources=build/kapt/sources \
  -Kapt-classes=build/kapt/classes \
  -Kapt-stubs=build/kapt/stubs \
  -Kapt-classpath=lib/ap.jar \
  -Kapt-classpath=lib/anotherAp.jar \
  src/main/kotlin
```

* 查看 [kapt 专用编译器选项](#compiler-options)的完整列表。
* 还可以传入任何有效的 [Kotlin 编译器选项](compiler-reference.md)。运行 `kotlinc -help` 即可查看。

## 配置注解处理器 {id=configure-annotation-processors}

kapt 提供了多个选项来控制如何发现、组织和运行注解处理器，包括管理处理器类路径、从共享配置继承处理器，以及保持 javac 专用处理器启用。

有关如何向注解处理器和 javac 传递选项等更多设置，请参阅[注解处理器配置](#annotation-processor-configuration)。

### 配置处理器类路径和发现机制 {id=configure-processor-classpath-and-discovery}

可以关闭对 kapt 处理器路径之外的注解处理器的自动发现，以排除编译类路径中不需要的注解处理器。

#### Gradle {id="classpath-discovery-gradle"}

Gradle 使用[编译规避机制](https://docs.gradle.org/current/userguide/java_plugin.html#sec:java_compile_avoidance)，在重新构建项目时跳过不必要的注解处理，从而缩短使用 kapt 时的增量构建时间。具体来说，满足以下条件时可跳过注解处理：

* 项目的源文件未发生变化。
* 依赖项的变化保持了 [ABI](https://en.wikipedia.org/wiki/Application_binary_interface) 兼容性。例如，只修改了函数体。

但对于在编译类路径上发现的注解处理器，无法使用编译规避机制。即使处理器的 ABI 保持不变，只要其内部实现发生变化，就必须运行注解处理任务。

因此，不建议使用编译类路径中的注解处理器。要让 kapt 排除这些处理器，请在 `gradle.properties` 文件中添加 `kapt.include.compile.classpath` 属性：

```none
# gradle.properties
kapt.include.compile.classpath=false
```

将此选项设为 `false` 后，kapt 会排除未包含在处理器路径（`kapt*` 配置）中的注解处理器依赖项。

#### Maven {id="classpath-discovery-maven"}

要排除未包含在 kapt 处理器路径中的注解处理器，请在 kapt 插件的 `<execution>` 部分将 `includeCompileClasspath` 选项设为 `false`：

```xml
<execution>
    <id>kapt</id>
    <goals>
        <goal>kapt</goal>
    </goals>
    <configuration>
        <includeCompileClasspath>false</includeCompileClasspath>
        <sourceDirs>...</sourceDirs>
        <annotationProcessorPaths>...</annotationProcessorPaths>
    </configuration>
</execution>
```

也可以在 `pom.xml` 的 `<properties>` 部分使用 `kapt.include.compile.classpath` 属性：

```xml
<properties>
    <kapt.include.compile.classpath>false</kapt.include.compile.classpath>
</properties>
```

将此选项设为 `false` 后，kapt 会排除未在 `<annotationProcessorPaths>` 中列出的注解处理器。

如果未设置 `includeCompileClasspath`，且 kapt 在编译类路径上发现未在处理器路径中显式声明的注解处理器，就会显示以下弃用警告：

```none
[WARNING] Annotation processors discovery from compile classpath is deprecated.
Set 'kapt.include.compile.classpath=false' to disable discovery.
```

> 要查看未包含在 kapt 类路径中的注解处理器列表，请在运行构建时使用 `--info` 日志级别选项。
>
{style="tip"}

### 从父配置继承注解处理器 {id=inherit-annotation-processors-from-superconfigurations}

可以在独立的 Gradle 配置中定义一组通用注解处理器，将其作为父配置，再让子项目的 kapt 专用配置继承并扩展它。

例如，对于使用 [MapStruct](https://mapstruct.org/) 的子项目，可以在 `build.gradle(.kts)` 文件中添加以下配置：

```kotlin
val commonAnnotationProcessors by configurations.creating
configurations.named("kapt") { extendsFrom(commonAnnotationProcessors) }

dependencies {
    implementation("org.mapstruct:mapstruct:1.6.3")
    commonAnnotationProcessors("org.mapstruct:mapstruct-processor:1.6.3")
}
```

在此示例中，Gradle 配置 `commonAnnotationProcessors` 是所有项目共用的注解处理父配置。使用 [`extendsFrom()`](https://docs.gradle.org/current/dsl/org.gradle.api.artifacts.Configuration.html#org.gradle.api.artifacts.Configuration:extendsFrom) 方法将其添加为父配置后，kapt 会发现 `commonAnnotationProcessors` 依赖 MapStruct 注解处理器，因此会将此处理器纳入自己的注解处理配置。

### 保留 Java 编译器的注解处理器 {id=keep-java-compiler-s-annotation-processors}

默认情况下，kapt 会运行所有注解处理器，并禁用 javac 的注解处理功能。不过，有些注解处理器需要由 javac 运行，例如 [Lombok](https://projectlombok.org/)。

在 Gradle 构建文件中使用 `keepJavacAnnotationProcessors` 选项：

```groovy
kapt {
    keepJavacAnnotationProcessors = true
}
```

如果使用 Maven，请显式配置插件。请参阅[设置 Lombok 编译器插件的示例](lombok.md#using-with-kapt)。

## 优化 kapt 构建 {id=optimize-kapt-builds}

kapt 提供了多种 Gradle 专用策略来缩短注解处理时间，包括并行运行任务、利用构建缓存、缓存处理器的类加载器，以及使用增量注解处理。

有关纠正错误类型、移除存根元数据、扫描编译类路径等影响构建行为的其他选项，请参阅[行为选项](#behavioral-options)。

### 并行运行 kapt 任务 {id=run-kapt-tasks-in-parallel}

kapt 使用 [Gradle Worker API](https://docs.gradle.org/current/userguide/worker_api.html) 运行注解处理任务。这样 Gradle 就能并行运行同一个项目中彼此独立的注解处理任务，在某些情况下可以显著缩短执行时间。

如果在 Kotlin Gradle 插件中设置了[自定义 JDK 版本](gradle-configure-project.md#gradle-java-toolchains-support)，kapt 任务的工作进程只能使用 [`processIsolation()`](https://docs.gradle.org/current/userguide/worker_api.html#step_3_change_the_isolation_mode) 模式。

要为 kapt 工作进程提供额外的 JVM 参数，请使用 `KaptWithoutKotlincTask` 的 `kaptProcessJvmArgs` 输入：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.internal.KaptWithoutKotlincTask>()
    .configureEach {
        kaptProcessJvmArgs.add("-Xmx512m")
    }
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.withType(org.jetbrains.kotlin.gradle.internal.KaptWithoutKotlincTask.class)
    .configureEach {
        kaptProcessJvmArgs.add('-Xmx512m')
    }
```

</tab>
</tabs>

### 安全使用 Gradle 构建缓存 {id=use-gradle-build-cache-safely}

Gradle [默认](https://docs.gradle.org/current/userguide/build_cache_use_cases.html)缓存 kapt 注解处理任务的结果。不过，注解处理器可以运行任意代码，因此可能会对任务输入进行不必要的转换，或访问和修改 Gradle 未跟踪的文件。

如果构建中的注解处理器无法正确使用缓存，可以禁用缓存，避免 kapt 任务错误地命中缓存。请在构建脚本中使用 `useBuildCache` 属性：

```groovy
kapt {
    useBuildCache = false
}
```

### 缓存注解处理器的类加载器 {id=cache-annotation-processors-classloaders}

<primary-label ref="experimental-general"/>

连续运行大量 Gradle 任务时，缓存注解处理器的类加载器可以提高 kapt 的执行速度。

要启用此特性，请在 `gradle.properties` 文件中设置以下属性：

```none
# gradle.properties
#
# Any positive value enables caching
# Use the same value as the number of modules that use kapt
kapt.classloaders.cache.size=5

# Disable for caching to work
kapt.include.compile.classpath=false
```

如果某些注解处理器在使用缓存时出现问题，请对这些处理器禁用缓存：

```none
# Specify annotation processors' full names to disable caching for them
kapt.classloaders.cache.disableForProcessors=[annotation processors full names]
```

> 如果使用此特性时遇到问题，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-28901) 反馈。
>
{style="note"}

### 使用增量注解处理 {id=use-incremental-annotation-processing}

使用 Gradle 时，kapt 默认支持增量注解处理，只重新处理发生变更的文件。

目前，增量注解处理仅在满足以下条件时生效：

* 已启用[增量编译](gradle-compilation-and-caches.md#incremental-compilation)。
* 构建中的所有注解处理器均支持增量处理。

要禁用增量注解处理，请在 `gradle.properties` 文件中添加以下内容：

```none
kapt.incremental.apt=false
```

> 目前，在 Maven 或命令行中使用 kapt 时不支持增量注解处理。
>
{style="note"}

## 分析性能 {id=analyze-performance}

kapt 内置多种诊断功能，帮助你了解注解处理的性能。例如，可以查看每个处理器的执行耗时和生成的文件数量，从而找出未使用的处理器。

有关调试增量处理所需的文件读取历史记录、内存泄漏检测等其他诊断选项，请参阅[诊断和统计选项](#diagnostics-and-statistics-options)。

### 衡量注解处理器的性能 {id=measure-the-performance-of-annotation-processors}

要获取注解处理器的执行性能统计信息，请使用 [`showProcessorStats`](#diagnostics-and-statistics-options) 选项。输出示例如下：

```text
Kapt Annotation Processing performance report:
com.example.processor.TestingProcessor: total: 133 ms, init: 36 ms, 2 round(s): 97 ms, 0 ms
com.example.processor.AnotherProcessor: total: 100 ms, init: 6 ms, 1 round(s): 93 ms
```

使用 [`dumpProcessorStats`](#diagnostics-and-statistics-options) 选项可以将这份报告写入文件。例如，以下命令会运行 kapt 并将统计信息写入 `ap-perf-report.file` 文件：

```bash
kapt -Kapt-mode=stubsAndApt \
  -Kapt-classpath=processor/build/libs/processor.jar \
  -Kapt-dump-processor-stats=ap-perf-report.file \
  sample/src/main/
```

### 跟踪生成的文件数量 {id=track-the-number-of-generated-files}

kapt 插件可以统计每个注解处理器生成的文件数量。

这有助于判断构建中是否包含未使用的注解处理器。可以根据生成的报告找出触发了不必要的注解处理器的模块，并修改这些模块，避免再次触发。

要启用统计报告，请执行以下步骤：

1. 在 Gradle 构建文件中将 `showProcessorStats` 选项设为 `true`：

   ```kotlin
   // build.gradle(.kts)
   kapt {
       showProcessorStats = true
   }
   ```

2. 在 `gradle.properties` 文件中将编译器选项 `verbose` 设为 `true`：

   ```
   # gradle.properties
   kapt.verbose=true
   ```

统计信息会出现在 `info` 级别的日志中。`Annotation processor stats:` 行之后列出每个注解处理器的执行耗时，随后的 `Generated files report:` 行之后列出每个注解处理器生成的文件数量。例如：

```text
[INFO] Annotation processor stats:
[INFO] org.mapstruct.ap.MappingProcessor: total: 290 ms, init: 1 ms, 3 round(s): 289 ms, 0 ms, 0 ms
[INFO] Generated files report:
[INFO] org.mapstruct.ap.MappingProcessor: total sources: 2, sources per round: 2, 0, 0
```

> 目前，在 Maven 或命令行中无法通过 `showProcessorStats` 和 `verbose` 编译器选项跟踪生成的文件数量。
>
{style="note"}

## 生成 Java 存根 {id=generate-java-stubs}
<primary-label ref="experimental-opt-in"/>

生成 Java 存根时，kapt 编译器插件默认使用 JCTree API 作为中间表示。该 API 不保证向后兼容，使得正确生成存根变得更加复杂，尤其是在处理类型时。

kapt 还支持直接写入 Java 源码的存根生成方案。要试用此方案，请将 `stubGenerationScheme` 选项设为 `direct`：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.dsl.KaptStubGenerationScheme

kapt {
    stubGenerationScheme = KaptStubGenerationScheme.DIRECT
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<configuration>
    <stubGenerationScheme>direct</stubGenerationScheme>
</configuration>
```

</tab>
<tab title="CLI" group-key="cli">

```bash
-Kapt-stub-generation-scheme=direct
```

</tab>
</tabs>

此选项处于[实验阶段](components-stability.md#stability-levels-explained)，默认仍使用 JCTree 方案。

## 生成 Kotlin 源码 {id=generate-kotlin-sources}

kapt 可以生成 Kotlin 源码。请将生成的 Kotlin 源文件写入 `processingEnv.options["kapt.kotlin.generated"]` 指定的目录。这些 Kotlin 源文件随后会与主源码一起编译。

> kapt 不支持对生成的 Kotlin 文件执行多轮注解处理。
>
{style="note"}

## 编译器选项 {id=compiler-options}

### 注解处理器配置 {id=annotation-processor-configuration}

<table sticky-header="true">
    <tr>
        <td width="50">选项</td>
        <td width="200">说明</td>
        <td width="200">配置方式</td>
    </tr>
    <tr>
        <td><code>aptMode</code></td>
        <td>
            控制 kapt 工作流程各阶段的执行方式：
            <list>
                <li><code>stubsAndApt</code> 生成存根并执行注解处理（默认）</li>
                <li><code>stubs</code> 仅根据 Kotlin 源码生成 Java 存根</li>
                <li><code>apt</code> 仅运行注解处理器（假定存根已存在）</li>
            </list>
        </td>
        <td>
            <p><b>Gradle:</b> 无法直接设置。Gradle 将生成存根和注解处理作为两个独立任务运行。</p>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<aptMode>stubsAndApt</aptMode>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-mode=stubsAndApt</code></p>
        </td>
    </tr>
    <tr>
        <td><code>classpath</code></td>
        <td>用于查找注解处理器的类路径条目。</td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    dependencies {
                        kapt("com.example:processor:1.0")
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<annotationProcessorPaths>
    <annotationProcessorPath>...</annotationProcessorPath>
</annotationProcessorPaths>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-classpath=lib/my-processor.jar</code></p>
        </td>
    </tr>
    <tr>
        <td><code>processors</code></td>
        <td>指定要运行的处理器的全限定类名，多个类名用逗号分隔。设置后跳过自动发现。</td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        annotationProcessor("com.example.MyProcessor")
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<annotationProcessors>
    <annotationProcessor>com.example.MyProcessor</annotationProcessor>
</annotationProcessors>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-processors=com.example.MyProcessor</code></p>
        </td>
    </tr>
    <tr>
        <td><code>apOption</code></td>
        <td>以键值对形式传给注解处理器的选项。</td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        arguments {
                            arg("room.schemaLocation", "$projectDir/schemas")
                        }
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<annotationProcessorArgs>
    <annotationProcessorArg>room.schemaLocation=/schemas</annotationProcessorArg>
</annotationProcessorArgs>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-options:room.schemaLocation=/schemas</code></p>
        </td>
    </tr>
    <tr>
        <td><code>javacOption</code></td>
        <td>以键值对形式传给 Java 编译器的选项。</td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        javacOptions {
                            option("-source", "11")
                        }
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<javacOptions>
    <javacOption>-source=11</javacOption>
</javacOptions>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-javac-option:-source=11</code></p>
        </td>
    </tr>
    <tr>
        <td><code>processIncrementally</code></td>
        <td>启用增量注解处理，仅重新处理受变更影响的文件。</td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    # gradle.properties
                    kapt.incremental.apt=true
                </code-block>
            <p><b>Maven:</b> 暂不支持</p>
            <p><b>CLI:</b> 暂不支持</p>
        </td>
    </tr>
</table>

### 输出目录选项 {id=output-directory-options}

<table sticky-header="true">
    <tr>
        <td width="50">选项</td>
        <td width="200">说明</td>
        <td width="200">配置方式</td>
    </tr>
    <tr>
        <td><code>sources</code></td>
        <td>注解处理器生成 <code>.java</code> 源文件的目录。</td>
        <td>
            <p><b>Gradle:</b> 自动设为 <code>build/generated/source/kapt/main</code></p>
            <p><b>Maven:</b> 自动设为 <code>target/generated-sources/kapt/</code></p>
            <p><b>CLI:</b> <code>-Kapt-sources=build/kapt/sources</code></p>
        </td>
    </tr>
    <tr>
        <td><code>classes</code></td>
        <td>存放由生成的源码编译而来的 <code>.class</code> 文件的目录。</td>
        <td>
            <p><b>Gradle:</b> 自动管理</p>
            <p><b>Maven:</b> 自动管理</p>
            <p><b>CLI:</b> <code>-Kapt-classes=build/kapt/classes</code></p>
        </td>
    </tr>
    <tr>
        <td><code>stubs</code></td>
        <td>存放根据 Kotlin 源码生成的 Java 存根文件的目录。这些文件用作注解处理器的输入。</td>
        <td>
            <p><b>Gradle:</b> 自动管理</p>
            <p><b>Maven:</b> 自动管理</p>
            <p><b>CLI:</b> <code>-Kapt-stubs=build/kapt/stubs</code></p>
        </td>
    </tr>
    <tr>
        <td><code>incrementalData</code></td>
        <td>存储增量构建的状态。</td>
        <td>
            <p><b>Gradle:</b> 自动管理</p>
            <p><b>Maven:</b> 暂不支持</p>
            <p><b>CLI:</b> 暂不支持</p>
        </td>
    </tr>
</table>

### 行为选项 {id=behavioral-options}

<table sticky-header="true">
    <tr>
        <td width="50">选项</td>
        <td width="200">说明</td>
        <td width="200">配置方式</td>
    </tr>
    <tr>
        <td><code>correctErrorTypes</code></td>
        <td>
            默认情况下，kapt 会将所有未知类型（包括生成的类的类型）替换为 <code>NonExistentClass</code>。
            可以在存根中启用错误类型推断，用生成的源码中的类型替换无法解析的错误类型。
            <p>默认为 <code>false</code></p>
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        correctErrorTypes = true
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<correctErrorTypes>true</correctErrorTypes>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-correct-error-types=true</code></p>
        </td>
    </tr>
    <tr>
        <td><code>dumpDefaultParameterValues</code></td>
        <td>
            在生成的存根中，将参数默认值的初始化表达式用作字段值。
            <p>默认为 <code>false</code></p>
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        dumpDefaultParameterValues = true
                    }
                </code-block>
            <p><b>Maven:</b> 不可用</p>
            <p><b>CLI:</b> <code>-Kapt-dump-default-parameter-values=true</code></p>
        </td>
    </tr>
    <tr>
        <td><code>mapDiagnosticLocations</code></td>
        <td>
            将存根文件中的错误消息映射回原始 Kotlin 源码中的相应位置。
            <p>默认为 <code>false</code></p>
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        mapDiagnosticLocations = true
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<mapDiagnosticLocations>true</mapDiagnosticLocations>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-map-diagnostic-locations=true</code></p>
        </td>
    </tr>
    <tr>
        <td><code>strict</code></td>
        <td>
            将生成存根时的不兼容问题从警告提升为错误。
            <p>默认为 <code>false</code></p>
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        strictMode = true
                    }
                </code-block>
            <p><b>Maven:</b> 不可用</p>
            <p><b>CLI:</b> <code>-Kapt-strict=true</code></p>
        </td>
    </tr>
    <tr>
        <td><code>stripMetadata</code></td>
        <td>
            从生成的存根中移除 <code>@kotlin.Metadata</code> 注解，缩小存根体积，向处理器隐藏 Kotlin 专有信息。
            <p>默认为 <code>false</code></p>
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        stripMetadata = true
                    }
                </code-block>
            <p><b>Maven:</b> 不可用</p>
            <p><b>CLI:</b> <code>-Kapt-strip-metadata=true</code></p>
        </td>
    </tr>
    <tr>
        <td><code>stubGenerationScheme</code></td>
        <td>
            选择<a href="#generate-java-stubs">生成 Java 存根的方案</a>。
            默认使用 JCTree API。直接写入 Java 源码的 <code>direct</code> 方案目前处于实验阶段。
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        stubGenerationScheme = KaptStubGenerationScheme.DIRECT
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<stubGenerationScheme>direct</stubGenerationScheme>
                    ]]>
                </code-block>
            <p><b>CLI:</b> <code>-Kapt-stub-generation-scheme=direct</code></p>
        </td>
    </tr>
    <tr>
        <td><code>verbose</code></td>
        <td>
            启用详细的 kapt 日志。
            <p>默认为 <code>false</code></p>
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    # gradle.properties
                    kapt.verbose=true
                </code-block>
            <p><b>Maven:</b> 暂不支持</p>
            <p><b>CLI:</b> 暂不支持</p>
        </td>
    </tr>
    <tr>
        <td><code>infoAsWarnings</code></td>
        <td>
            将 kapt 的 info 级别消息提升为警告。
            <p>默认为 <code>false</code></p>
        </td>
        <td>
            <p><b>Gradle:</b> 无法直接设置</p>
            <p><b>Maven:</b> 暂不支持</p>
            <p><b>CLI:</b> 暂不支持</p>
        </td>
    </tr>
    <tr>
        <td><code>includeCompileClasspath</code></td>
        <td>
            扫描编译类路径以查找注解处理器。为确保构建可复现，请设为 <code>false</code>。
            <p>默认为 <code>true</code></p>
        </td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        includeCompileClasspath = false
                    }
                </code-block>
            <p><b>Maven:</b></p>
                <code-block lang="xml">
                    <![CDATA[
<includeCompileClasspath>false</includeCompileClasspath>
                    ]]>
                </code-block>
            <p><b>CLI:</b> 暂不支持</p>
        </td>
    </tr>
</table>

### 诊断和统计选项 {id=diagnostics-and-statistics-options}

<table sticky-header="true">
    <tr>
        <td width="50">选项</td>
        <td width="200">说明</td>
        <td width="200">配置方式</td>
    </tr>
    <tr>
        <td><code>showProcessorStats</code></td>
        <td>将每个处理器的执行耗时输出到标准输出。</td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        showProcessorStats = true
                    }
                </code-block>
            <p><b>Maven:</b> 不可用</p>
            <p><b>CLI:</b> <code>-Kapt-show-processor-stats=true</code></p>
        </td>
    </tr>
    <tr>
        <td><code>dumpProcessorStats</code></td>
        <td>将处理器耗时统计信息写入文件。</td>
        <td>
            <p><b>Gradle:</b> 不可用</p>
            <p><b>Maven:</b> 不可用</p>
            <p><b>CLI:</b> <code>-Kapt-dump-processor-stats=build/kapt-stats.txt</code></p>
        </td>
    </tr>
    <tr>
        <td><code>dumpFileReadHistory</code></td>
        <td>将处理器读取过的文件列表写入文件，便于调试增量注解处理器。</td>
        <td>
            <p><b>Gradle:</b> 不可用</p>
            <p><b>Maven:</b> 不可用</p>
            <p><b>CLI:</b> <code>-Kapt-dump-file-read-history=build/kapt-reads.txt</code></p>
        </td>
    </tr>
    <tr>
        <td><code>detectMemoryLeaks</code></td>
        <td>内存泄漏检测模式，可选值为 <code>none</code>、<code>default</code> 或 <code>paranoid</code>。</td>
        <td>
            <p><b>Gradle:</b></p>
                <code-block lang="kotlin">
                    kapt {
                        detectMemoryLeaks = "paranoid"
                    }
                </code-block>
            <p><b>Maven:</b> 暂不支持</p>
            <p><b>CLI:</b> 暂不支持</p>
        </td>
    </tr>
</table>

## 下一步 {id=what-s-next}

* [搭配使用 kapt 和 MapStruct 注解处理器](jvm-annotation-processors.md#use-kapt-with-java-annotation-processors)
* [了解如何从 kapt 迁移到 KSP](ksp-kapt-migration.md)