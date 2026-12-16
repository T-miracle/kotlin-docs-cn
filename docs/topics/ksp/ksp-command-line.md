[//]: # (title: 通过命令行运行 KSP)

<web-summary>了解如何在不使用 KSP Gradle 插件的情况下通过命令行运行 KSP。</web-summary>

大多数项目通过 [KSP Gradle 插件](https://central.sonatype.com/artifact/com.google.devtools.ksp/com.google.devtools.ksp.gradle.plugin)使用 KSP，
由插件在编译时自动运行 KSP。也可以通过命令行运行 KSP。
这在将 KSP 与其他构建系统集成、开发处理器或测试和调试代码时很有用。

KSP 是 JVM 应用程序，因此可以通过命令行使用 `java` 命令启动它。
启动时需要提供类路径和必要的参数。

```bash
java -cp <classpath> <mainclass> <options> <processor>
```

| 参数 | 说明 |
|---------------|---------------------------------------------------------------------------|
| `<classpath>` | [KSP 运行时 JAR 文件](#classpath)及其依赖项的路径。 |
| `<mainclass>` | 平台专用的 KSP [入口点](#main-class)。 |
| `<options>` | KSP 的命令行[选项](#options)。 |
| `<processor>` | 处理器 JAR 文件的路径。 |

## 类路径 {id=classpath}

KSP Gradle 插件可以自动解析依赖项，而 `java` 命令不会。你必须将
KSP 运行时 JAR 文件及其依赖项添加到类路径中。

从 GitHub 的 [KSP 发行页面](https://github.com/google/ksp/releases/tag/%kspVersion%)下载 `artifacts.zip`。
该压缩包包含所需的 KSP JAR 文件。

* `symbol-processing-aa-%kspVersion%.jar`
* `symbol-processing-common-deps-%kspVersion%.jar`
* `symbol-processing-api-%kspVersion%.jar`

还必须从 Maven 仓库获取并添加以下运行时依赖项。

* [`kotlin-stdlib-%kotlinVersion%.jar`](https://mvnrepository.com/artifact/org.jetbrains.kotlin/kotlin-stdlib)
* [`kotlinx-coroutines-core-jvm-%coroutinesVersion%.jar`](https://mvnrepository.com/artifact/org.jetbrains.kotlinx/kotlinx-coroutines-core-jvm)

## 主类 {id=main-class}

KSP 是 JVM 应用程序，启动时必须指定主类。KSP 为每个受支持的平台
提供不同的入口点。

| 入口点 | 适用平台 |
| ----------------- | --------------------------------------------------------------- |
| `KSPJvmMain` | Kotlin/JVM 和 Android |
| `KSPJsMain`       | Kotlin/JS                                                       |
| `KSPNativeMain` | iOS、macOS、Linux 和 Windows 等 Kotlin/Native 目标平台 |
| `KSPCommonMain` | Kotlin Multiplatform 项目中通用代码的编译 |

使用 `java` 启动 KSP 时，请指定完全限定类名。示例如下。

```bash
java -cp <classpath> com.google.devtools.ksp.cmdline.KSPJvmMain <options> <processor>
```

以下示例使用 `KSPJvmMain` 为 JVM 目标平台运行 KSP。

```bash
java -cp \
symbol-processing-aa-%kspVersion%.jar:\
symbol-processing-common-deps-%kspVersion%.jar:\
symbol-processing-api-%kspVersion%.jar:\
kotlin-stdlib-%kotlinVersion%.jar:\
kotlinx-coroutines-core-jvm-%coroutinesVersion%.jar \
com.google.devtools.ksp.cmdline.KSPJvmMain \
-language-version=%languageVersion% \
-api-version=%apiVersion% \
-jvm-target=11 \
-module-name=main \
-source-roots=project_dir/src/kotlin/main \
-project-base-dir=project_dir/ \
-output-base-dir=project_dir/build/ \
-caches-dir=project_dir/build/caches/ \
-class-output-dir=project_dir/build/out/main/classes \
-kotlin-output-dir=project_dir/build/out/main/kotlin/ \
-java-output-dir=project_dir/build/out/main/java/ \
-resource-output-dir=project_dir/build/out/main/res/ \
path/to/processor.jar
```

## 选项 {id=options}

`KSPJvmMain` 入口点需要以下选项。

| 选项 | 说明 |
|-------------------------------|----------------------------------------------------------------------------------------------------|
| `-language-version=<version>` | 项目使用的 [Kotlin 语言版本](compiler-reference.md#language-version-version)。 |
| `-api-version=<version>` | [Kotlin API 版本](compiler-reference.md#api-version-version)。 |
| `-jvm-target=<version>` | 目标 JVM 版本。 |
| `-module-name=<name>` | 模块名。 |
| `-source-roots=<paths>` | 源码根目录。多个目录用冒号分隔。 |
| `-project-base-dir=<path>` | 项目根目录。 |
| `-output-base-dir=<path>` | KSP 输出的基准目录。 |
| `-caches-dir=<path>` | KSP 缓存目录。 |
| `-java-output-dir=<path>` | 生成的 Java 文件所在目录。 |
| `-class-output-dir=<path>` | 生成的类文件所在目录。 |
| `-kotlin-output-dir=<path>` | 生成的 Kotlin 文件所在目录。 |
| `-resource-output-dir=<path>` | 生成的资源文件所在目录。 |
| `<processor>` | 处理器的类路径。 |

其他入口点使用的选项有所不同。要查看某个入口点的完整选项列表，请运行
以下命令。

```bash
java -cp <classpath> <mainclass> -h
```

### 其他选项 {id=other-options}

* `-libraries=<path>` 指定用于解析源文件所引用依赖项的类路径，通常是
  模块的编译类路径。
* `-jdk-home=<path>` 指定 JDK 主目录。处理器解析 Java 符号时如果需要访问
  Java 标准库，请使用此选项。
* `-friends=<path>` 指定当前模块的友元模块的类路径。详情请参阅 Kotlin Gradle 插件 API 参考中的
  [`friendPaths` 属性](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-base-kotlin-compile/friend-paths.html)。
* `-processor-options=<options>` 指定以 `key=value` 键值对形式传给处理器的选项。处理器从
  `SymbolProcessorEnvironment.options` 读取这些选项。

  <tabs>
  <tab title="macOS 和 Linux">

  ```bash
  -processor-options=key1=value1:key2=value2
  ```

  </tab>
  <tab title="Windows">

  ```none
  "-processor-options=key1=value1;key2=value2"
  ```

  </tab>
  </tabs>

  在命令行中使用此选项相当于在 Gradle 的 `ksp {}` 代码块中调用 `arg()`。
  详情请参阅[向处理器传递选项](ksp-quickstart.md#pass-options-to-processors)。


> 还可以使用 JVM 系统属性 `-Dksp.logging` 设置日志级别。有效值为 `error`、
> `warn`（或 `warning`）、`info` 和 `debug`。其他值均按 `warn` 处理。默认值为 `warn`。
>
{style="note"}

## 另请参阅 {id=see-also}

* 了解[增量处理](ksp-incremental.md)的工作原理以及如何通过命令行调试它。
* 了解如何通过 Gradle [在 Kotlin Multiplatform 项目中使用 KSP](ksp-multiplatform.md)。
