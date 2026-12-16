[//]: # (title: 配置 Gradle 项目)

要使用 [Gradle](https://docs.gradle.org/current/userguide/userguide.html) 构建 Kotlin 项目，需要在构建脚本 `build.gradle(.kts)` 中[添加 Kotlin Gradle 插件](#apply-the-plugin)并[配置项目依赖项](#configure-dependencies)。

> 有关构建脚本内容的更多信息，请参阅[了解构建脚本](get-started-with-jvm-gradle-project.md#explore-the-build-script)一节。
>
{style="note"}

## 应用插件 {id=apply-the-plugin}

要应用 Kotlin Gradle 插件，请使用 Gradle 插件 DSL 中的 [`plugins{}` 块](https://docs.gradle.org/current/userguide/plugins.html#sec:plugins_block)：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    // Replace `<...>` with the plugin name appropriate for your target environment
    kotlin("<...>") version "%kotlinVersion%"
    // For example, if your target environment is JVM:
    // kotlin("jvm") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    // Replace `<...>` with the plugin name appropriate for your target environment
    id 'org.jetbrains.kotlin.<...>' version '%kotlinVersion%'
    // For example, if your target environment is JVM: 
    // id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
}
```

</tab>
</tabs>

> Kotlin Gradle 插件（KGP）与 Kotlin 使用相同的版本号。
>
{style="note"}

配置项目时，请检查 Kotlin Gradle 插件（KGP）与可用 Gradle 版本的兼容性。下表列出了各版本 KGP **完全支持**的 Gradle 和 Android Gradle 插件（AGP）的最低与最高版本：

| KGP 版本 | Gradle 最低与最高版本 | AGP 最低与最高版本 |
|---------------|---------------------------------------|-----------------------------------------------------|
| 2.5.0         | %minGradleVersion%–%maxGradleVersion% | %minAndroidGradleVersion%–%maxAndroidGradleVersion% |
| 2.4.20–2.4.21 | 7.6.3–9.7.0                           | 8.5.2–9.3.1                                         |
| 2.4.0–2.4.10  | 7.6.3–9.5.0                           | 8.5.2–9.1.0                                         |
| 2.3.20–2.3.21 | 7.6.3–9.3.0                           | 8.2.2–9.0.0                                         |
| 2.3.10        | 7.6.3–9.0.0                           | 8.2.2–9.0.0                                         |
| 2.3.0         | 7.6.3–9.0.0                           | 8.2.2–8.13.0                                        |
| 2.2.20–2.2.21 | 7.6.3–8.14                            | 7.3.1–8.11.1                                        |
| 2.2.0–2.2.10  | 7.6.3–8.14                            | 7.3.1–8.10.0                                        |
| 2.1.20–2.1.21 | 7.6.3–8.12.1                          | 7.3.1–8.7.2                                         |
| 2.1.0–2.1.10  | 7.6.3–8.10*                           | 7.3.1–8.7.2                                         |
| 2.0.20–2.0.21 | 6.8.3–8.8*                            | 7.1.3–8.5                                           |
| 2.0.0         | 6.8.3–8.5                             | 7.1.3–8.3.1                                         |
| 1.9.20–1.9.25 | 6.8.3–8.1.1                           | 4.2.2–8.1.0                                         |

> *Kotlin 2.0.20–2.0.21 和 Kotlin 2.1.0–2.1.10 完全兼容 Gradle 8.6 及之前受支持的版本。对 Gradle 8.7–8.10 的支持只有一个例外。如果使用 Kotlin 多平台 Gradle 插件，且项目在 JVM 目标中调用了 `withJava()` 函数，就可能看到弃用警告。详情请参阅[默认创建 Java 源码集](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#java-source-sets-created-by-default)。
>
{style="warning"}

也可以使用更新的 Gradle 和 AGP 版本，直至最新发行版。不过，你可能会遇到弃用警告，某些新功能也可能无法使用。

例如，使用 %kotlinVersion% 版 Kotlin Gradle 插件和 `kotlin-multiplatform` 插件时，项目至少需要 Gradle %minGradleVersion% 才能编译。

对应的最高完全支持版本为 %maxGradleVersion%。在该版本上，插件不会使用已弃用的 Gradle 方法和属性，并且支持当前所有 Gradle 功能。

### 较早的 KGP 版本 {id=earlier-kgp-versions initial-collapse-state="collapsed" collapsible="true"}

| KGP 版本 | Gradle 最低与最高版本 | AGP 最低与最高版本 |
|---------------|---------------------------------------|-----------------------------------------------------|
| 1.9.0–1.9.10  | 6.8.3–7.6.0                           | 4.2.2–7.4.0                                         |
| 1.8.20–1.8.22 | 6.8.3–7.6.0                           | 4.1.3–7.4.0                                         |
| 1.8.0–1.8.11  | 6.8.3–7.3.3                           | 4.1.3–7.2.1                                         |
| 1.7.20–1.7.22 | 6.7.1–7.1.1                           | 3.6.4–7.0.4                                         |
| 1.7.0–1.7.10  | 6.7.1–7.0.2                           | 3.4.3–7.0.2                                         |
| 1.6.20–1.6.21 | 6.1.1–7.0.2                           | 3.4.3–7.0.2                                         |

### 应用 Kotlin 设置插件 {id=apply-the-kotlin-settings-plugin}

借助适用于 Gradle 的 Kotlin 设置插件，可以在一个位置集中配置 Gradle 根项目及其子项目的设置。

该插件目前仅支持配置实验性的 Node.js 工具链服务。详情请参阅[配置 Node.js 工具链](js-project-setup.md#node-js-toolchain-provisioning)。

要应用 Kotlin 设置插件，请在 `settings.gradle(.kts)` 文件中添加以下内容：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
   id("org.jetbrains.kotlin.ecosystem") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
plugins {
   id('org.jetbrains.kotlin.ecosystem') version '%kotlinVersion%'
}
```

</tab>
</tabs>

### 项目中的 Kotlin Gradle 插件数据 {id=kotlin-gradle-plugin-data-in-a-project}

默认情况下，Kotlin Gradle 插件将需要持久化的项目专属数据保存在项目根目录下的 `.kotlin` 目录中。

> 不要将 `.kotlin` 目录提交到版本控制系统。例如，使用 Git 时，请将 `.kotlin` 添加到项目的 `.gitignore` 文件中。
>
{style="warning"}

可在项目的 `gradle.properties` 文件中添加以下属性来配置这一行为：

| Gradle 属性 | 说明 |
|-----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
| `kotlin.project.persistent.dir` | 设置项目级数据的存储位置，默认为 `<project-root-directory>/.kotlin`。 |
| `kotlin.project.persistent.dir.gradle.disableWrite` | 控制是否禁止将 Kotlin 数据写入 `.gradle` 目录。写入该目录是为了兼容旧版 IntelliJ IDEA。默认值为 `false`。 |

## 面向 JVM 编译 {id=targeting-the-jvm}

要将 JVM 设为目标平台，请应用 Kotlin JVM 插件。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("jvm") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.jvm" version "%kotlinVersion%"
}
```

</tab>
</tabs>

这个块中的 `version` 必须是字面量，不能从其他构建脚本引入。

### Kotlin 和 Java 源代码 {id=kotlin-and-java-sources}

Kotlin 源文件和 Java 源文件可以放在同一目录下，也可以分开存放。

默认约定是将它们放在不同的目录中：

```text
project
    - src
        - main (root)
            - kotlin
            - java
```

> 请勿将 Java 源文件（`.java`）放在 `src/*/kotlin` 目录中，否则这些 `.java` 文件不会被编译。
> 
> 可以将它们放在 `src/main/java` 目录中。
>
{style="warning"} 

如果不使用默认目录布局，请相应地更新 `sourceSets` 属性：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
sourceSets.main {
    java.srcDirs("src/main/myJava", "src/main/myKotlin")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
sourceSets {
    main.kotlin.srcDirs += 'src/main/myKotlin'
    main.java.srcDirs += 'src/main/myJava'
}
```

</tab>
</tabs>

<!-- The following header is used in the Mari link service. If you wish to change it here, change the link there too -->

### 检查相关编译任务的 JVM 目标兼容性 {id=check-for-jvm-target-compatibility-of-related-compile-tasks}

同一个构建模块中可能有相互关联的编译任务，例如：
* `compileKotlin` 和 `compileJava`
* `compileTestKotlin` 和 `compileTestJava`

> `main` 源码集和 `test` 源码集各自的编译任务之间没有这种关联。
>
{style="note"}

对于这些相关任务，Kotlin Gradle 插件会检查 JVM 目标兼容性。如果 `kotlin` 扩展或任务的 [`jvmTarget` 属性](gradle-compiler-options.md#attributes-specific-to-jvm)与 `java` 扩展或任务的 [`targetCompatibility`](https://docs.gradle.org/current/userguide/java_plugin.html#sec:java-extension) 值不同，就会出现 JVM 目标不兼容的问题。例如，`compileKotlin` 任务设置了 `jvmTarget=1.8`，而 `compileJava` 任务设置了（或[继承了](https://docs.gradle.org/current/userguide/java_plugin.html#sec:java-extension)）`targetCompatibility=15`。

要为整个项目配置这项检查，请在 `gradle.properties` 中将 `kotlin.jvm.target.validation.mode` 属性设为以下值之一：

* `error` 让构建失败。这是使用 Gradle 8.0 及更高版本时的默认值。
* `warning` 输出警告消息。这是使用 Gradle 8.0 之前版本时的默认值。
* `ignore` 跳过检查，不输出任何消息。

你也可以在 `build.gradle(.kts)` 文件中单独为任务配置这项检查：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.tasks.KotlinJvmCompile>().configureEach {
    jvmTargetValidationMode.set(org.jetbrains.kotlin.gradle.dsl.jvm.JvmTargetValidationMode.WARNING)
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.withType(org.jetbrains.kotlin.gradle.tasks.KotlinJvmCompile.class).configureEach {
    jvmTargetValidationMode = org.jetbrains.kotlin.gradle.dsl.jvm.JvmTargetValidationMode.WARNING
}
```

</tab>
</tabs>

要避免 JVM 目标不兼容，请[配置工具链](#gradle-java-toolchains-support)或手动对齐 JVM 版本。

#### 目标不兼容可能导致的问题 {id=what-can-go-wrong-if-targets-are-incompatible initial-collapse-state="collapsed" collapsible="true"}

可以通过两种方式为 Kotlin 和 Java 源码集设置 JVM 目标：
* 通过[配置 Java 工具链](#gradle-java-toolchains-support)隐式设置。
* 显式设置 `kotlin` 扩展或任务的 `jvmTarget` 属性，以及 `java` 扩展或任务的 `targetCompatibility` 属性。

以下情况会导致 JVM 目标不兼容：
* 显式将 `jvmTarget` 和 `targetCompatibility` 设为不同的值。
* 使用默认配置，且 JDK 版本不是 `1.8`。

以默认的 JVM 目标配置为例。假设构建脚本中只应用了 Kotlin JVM 插件，没有为 JVM 目标指定额外设置：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("jvm") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.jvm" version "%kotlinVersion%"
}
```

</tab>
</tabs>

如果构建脚本没有显式设置 `jvmTarget`，它的默认值就是 `null`，编译器会将其解释为默认目标版本 `1.8`。而 `targetCompatibility` 的值等于当前运行 Gradle 的 JDK 版本，通常也就是你使用的 JDK 版本（除非配置了 [Java 工具链](gradle-configure-project.md#gradle-java-toolchains-support)）。假设 JDK 版本为 `%jvmLTSVersionSupportedByKotlin%`，发布的库构件就会错误地[声明自己兼容](https://docs.gradle.org/current/userguide/publishing_gradle_module_metadata.html) JDK %jvmLTSVersionSupportedByKotlin% 及更高版本，即 `org.gradle.jvm.version=%jvmLTSVersionSupportedByKotlin%`。这样一来，即使字节码版本是 `1.8`，主项目也必须使用 Java %jvmLTSVersionSupportedByKotlin% 才能添加这个库。可以通过[配置工具链](gradle-configure-project.md#gradle-java-toolchains-support)解决此问题。

### Gradle Java 工具链支持 {id=gradle-java-toolchains-support}

> Android 用户请注意，要使用 Gradle 工具链支持，建议采用 Android Gradle 插件（AGP）8.1.0-alpha09 或更高版本。
> 
> 从 AGP 7.4.0 开始，[可以使用](https://issuetracker.google.com/issues/194113162) Gradle Java 工具链。不过，由于[这个问题](https://issuetracker.google.com/issues/260059413)，直到 8.1.0-alpha09 版，AGP 才开始将 `targetCompatibility` 设置为工具链的 JDK 版本。使用早于 8.1.0-alpha09 的版本时，需要通过 `compileOptions` 手动配置 `targetCompatibility`。请将占位符 `<MAJOR_JDK_VERSION>` 替换为希望使用的 JDK 版本：
>
> ```kotlin
> android {
>     compileOptions {
>         sourceCompatibility = <MAJOR_JDK_VERSION>
>         targetCompatibility = <MAJOR_JDK_VERSION>
>     }
> }
> ```
>
{style="warning"} 

Gradle 6.7 引入了 [Java 工具链支持](https://docs.gradle.org/current/userguide/toolchains.html)。利用这项功能，你可以：
* 使用与运行 Gradle 时不同的 JDK 和 JRE 进行编译、运行测试和执行程序。
* 使用尚未发布的语言版本编译和测试代码。

借助工具链，Gradle 可以自动检测本地 JDK，并安装构建所需但本地缺少的 JDK。这样，即使 Gradle 本身运行在不同的 JDK 上，依赖特定 JDK 主版本的任务仍然可以复用[远程构建缓存](gradle-compilation-and-caches.md#gradle-build-cache-support)。

Kotlin Gradle 插件为 Kotlin/JVM 编译任务提供 Java 工具链支持。JS 和 Native 任务不使用工具链。Kotlin 编译器始终在运行 Gradle 守护进程的 JDK 上运行。
Java 工具链会影响以下设置：
* 设置 JVM 目标可用的 [`-jdk-home` 选项](compiler-reference.md#jdk-home-path)。
* 如果没有显式设置 `jvmTarget` 选项，就将 [`compilerOptions.jvmTarget`](gradle-compiler-options.md#attributes-specific-to-jvm) 设为工具链的 JDK 版本。如果没有配置工具链，`jvmTarget` 字段使用默认值。详情请参阅 [JVM 目标兼容性](#check-for-jvm-target-compatibility-of-related-compile-tasks)。
* 为所有 Java 编译、测试和 Javadoc 任务指定工具链。
* 影响 [`kapt` 工作进程](kapt.md#run-kapt-tasks-in-parallel)使用的 JDK。

使用以下代码设置工具链。将占位符 `<MAJOR_JDK_VERSION>` 替换为希望使用的 JDK 版本：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvmToolchain {
        languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>))
    }
    // Or shorter:
    jvmToolchain(<MAJOR_JDK_VERSION>)
    // For example:
    jvmToolchain(%jvmLTSVersionSupportedByKotlin%)
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvmToolchain {
        languageVersion = JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)
    }
    // Or shorter:
    jvmToolchain(<MAJOR_JDK_VERSION>)
    // For example:
    jvmToolchain(%jvmLTSVersionSupportedByKotlin%)
}
```

</tab>
</tabs>

请注意，通过 `kotlin` 扩展设置工具链也会更新 Java 编译任务使用的工具链。

你还可以通过 `java` 扩展设置工具链，Kotlin 编译任务也会使用它：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
java {
    toolchain {
        languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)) 
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
java {
    toolchain {
        languageVersion = JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)
    }
}
```

</tab>
</tabs>

使用 Gradle 8.0.2 或更高版本时，还需添加[工具链解析器插件](https://docs.gradle.org/current/userguide/toolchains.html#sub:download_repositories)。这类插件负责管理下载工具链所用的仓库。例如，在 `settings.gradle(.kts)` 中添加以下插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    id("org.gradle.toolchains.foojay-resolver-convention") version("%foojayResolver%")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'org.gradle.toolchains.foojay-resolver-convention' version '%foojayResolver%'
}
```

</tab>
</tabs>

请在 [Gradle 网站](https://docs.gradle.org/current/userguide/toolchains.html#sub:download_repositories)上检查 `foojay-resolver-convention` 版本是否与所用的 Gradle 版本匹配。

> 要确定 Gradle 使用了哪个工具链，请用 [`--info` 日志级别](https://docs.gradle.org/current/userguide/logging.html#sec:choosing_a_log_level)运行 Gradle 构建，在输出中查找以 `[KOTLIN] Kotlin compilation 'jdkHome' argument:` 开头的行。冒号后的路径指向工具链所用的 JDK。
>
{style="note"}

要为特定任务指定任意 JDK（包括本地 JDK），请使用[任务 DSL](#set-jdk-version-with-the-task-dsl)。

进一步了解 [Kotlin 插件对 Gradle JVM 工具链的支持](https://blog.jetbrains.com/kotlin/2021/11/gradle-jvm-toolchain-support-in-the-kotlin-plugin/)。

### 使用任务 DSL 设置 JDK 版本 {id=set-jdk-version-with-the-task-dsl}

使用任务 DSL，可以为任何实现了 `UsesKotlinJavaToolchain` 接口的任务指定任意 JDK 版本。目前这类任务包括 `KotlinCompile` 和 `KaptTask`。如果希望 Gradle 按主版本号查找 JDK，请替换构建脚本中的 `<MAJOR_JDK_VERSION>` 占位符：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val service = project.extensions.getByType<JavaToolchainService>()
val customLauncher = service.launcherFor {
    languageVersion.set(JavaLanguageVersion.of(<MAJOR_JDK_VERSION>))
}
project.tasks.withType<UsesKotlinJavaToolchain>().configureEach {
    kotlinJavaToolchain.toolchain.use(customLauncher)
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
JavaToolchainService service = project.getExtensions().getByType(JavaToolchainService.class)
Provider<JavaLauncher> customLauncher = service.launcherFor {
    it.languageVersion = JavaLanguageVersion.of(<MAJOR_JDK_VERSION>)
}
tasks.withType(UsesKotlinJavaToolchain::class).configureEach { task ->
    task.kotlinJavaToolchain.toolchain.use(customLauncher)
}
```

</tab>
</tabs>

也可以指定本地 JDK 路径，并将占位符 `<LOCAL_JDK_VERSION>` 替换为该 JDK 的版本号：

```kotlin
tasks.withType<UsesKotlinJavaToolchain>().configureEach {
    kotlinJavaToolchain.jdk.use(
        "/path/to/local/jdk", // Put a path to your JDK
        JavaVersion.<LOCAL_JDK_VERSION> // For example, JavaVersion.17
    )
}
```

### 关联编译任务 {id=associate-compiler-tasks}

如果一个编译单元需要使用另一个编译单元的输出，就可以将它们 _关联_ 起来。建立关联后，前者可以访问后者的 `internal` 声明。

Kotlin 编译器默认会关联一些编译单元，例如每个目标的 `test` 和 `main`。如果自定义编译单元也有类似的关系，可以自行建立关联。

要让 IDE 根据编译单元之间的关联推断源码集之间的可见性，请在 `build.gradle(.kts)` 中添加以下代码：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
val integrationTestCompilation = kotlin.target.compilations.create("integrationTest") {
    associateWith(kotlin.target.compilations.getByName("main"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
integrationTestCompilation {
    kotlin.target.compilations.create("integrationTest") {
        associateWith(kotlin.target.compilations.getByName("main"))
    }
}
```

</tab>
</tabs>

这里将 `integrationTest` 编译单元与 `main` 编译单元关联起来，使功能测试可以访问主代码中的 `internal` 对象。

### 启用 Java 模块系统（JPMS）时的配置 {id=configure-with-java-modules-jpms-enabled}

要让 Kotlin Gradle 插件与 [Java 模块](https://dev.java/learn/modules/)配合使用，请将以下代码添加到构建脚本中，并将 `YOUR_MODULE_NAME` 替换为 JPMS 模块名，例如 `org.company.module`：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.named("compileJava", JavaCompile::class.java) {
    // Provide compiled Kotlin classes to javac – needed for Java/Kotlin mixed sources to work
    val mainOutput: FileCollection = sourceSets["main"].output
    options.compilerArgumentProviders.add(CommandLineArgumentProvider {
        listOf("--patch-module", "YOUR_MODULE_NAME=${mainOutput.asPath}")
    })
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.named("compileJava", JavaCompile.class) {
    // Provide compiled Kotlin classes to javac – needed for Java/Kotlin mixed sources to work
    FileCollection mainOutput = sourceSets["main"].output
    options.compilerArgumentProviders.add(new CommandLineArgumentProvider() {
        @Override
        Iterable<String> asArguments() {
            return ["--patch-module", "YOUR_MODULE_NAME=${mainOutput.asPath}"]
        }
    })
}
```

</tab>
</tabs>

> 按照惯例，将 `module-info.java` 放入 `src/main/java` 目录。
> 
> 在同一个模块中，Kotlin 文件的包名应与 `module-info.java` 中声明的相应包名一致，否则构建可能失败，并提示“package is empty or does not exist”（包为空或不存在）。
>
{style="note"}

继续了解以下主题：
* [为 Java 模块系统构建模块](https://docs.gradle.org/current/userguide/java_library_plugin.html#sec:java_library_modular)
* [使用 Java 模块系统构建应用](https://docs.gradle.org/current/userguide/application_plugin.html#sec:application_modular)
* [Kotlin 中“模块”的含义](visibility-modifiers.md#modules)

### 其他细节 {id=other-details}

#### 禁止在编译任务中使用构件 {id=disable-use-of-artifact-in-compilation-task}

在少数情况下，构建可能因循环依赖而失败。例如，项目中有多个编译单元，其中一个能访问另一个的所有内部声明，而生成的构件又同时依赖这两个编译任务的输出：

```none
FAILURE: Build failed with an exception.

What went wrong:
Circular dependency between the following tasks:
:lib:compileKotlinJvm
--- :lib:jvmJar
     \--- :lib:compileKotlinJvm (*)
(*) - details omitted (listed previously)
```

为了解决这种循环依赖问题，我们添加了 Gradle 属性 `archivesTaskOutputAsFriendModule`。它控制是否将构件用作编译任务的输入，以及是否因此建立任务依赖关系。

该属性默认为 `true`，用于跟踪任务依赖关系。如果遇到循环依赖错误，可以禁止在编译任务中使用该构件，从而移除这项任务依赖，避免循环依赖。

要禁止在编译任务中使用构件，请在 `gradle.properties` 文件中添加以下配置：

```kotlin
kotlin.build.archivesTaskOutputAsFriendModule=false
```

#### 延迟创建 Kotlin/JVM 任务 {id=lazy-kotlinjvm-task-creation}

从 Kotlin 1.8.20 开始，Kotlin Gradle 插件会注册所有任务，但在试运行（dry run）时不对它们进行配置。

#### 将编译任务的 `destinationDirectory` 设为非默认位置 {id=non-default-location-of-compile-tasks-destinationdirectory}

如果覆盖了 Kotlin/JVM 的 `KotlinJvmCompile` 或 `KotlinCompile` 任务的 `destinationDirectory`，就需要更新构建脚本。打包 JAR 文件时，需要将 `sourceSets.main.kotlin.classesDirectories` 显式添加到 `sourceSets.main.outputs` 中：

```kotlin
tasks.jar(type: Jar) {
    from sourceSets.main.outputs
    from sourceSets.main.kotlin.classesDirectories
}
```

## 面向多个平台编译 {id=targeting-multiple-platforms}

面向[多个平台](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#targets)的项目称为[多平台项目](https://kotlinlang.org/docs/multiplatform/get-started.html)，需要使用 `kotlin-multiplatform` 插件。

> `kotlin-multiplatform` 插件适用于 Gradle %minGradleVersion% 及更高版本。
>
{style="note"}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
}
```

</tab>
</tabs>

进一步了解[面向不同平台的 Kotlin 多平台开发](https://kotlinlang.org/docs/multiplatform/get-started.html)和[面向 iOS 与 Android 的 Kotlin 多平台开发](https://kotlinlang.org/docs/multiplatform/multiplatform-getting-started.html)。

## 面向 Android 编译 {id=targeting-android}

建议使用 Android Studio 创建 Android 应用。[了解如何使用 Android Gradle 插件](https://developer.android.com/studio/releases/gradle-plugin)。

## 面向 Web 编译 {id=targeting-the-web}

Kotlin 多平台提供两种 Web 开发方式：

* 基于 JavaScript（使用 Kotlin/JS 编译器）。
* 基于 WebAssembly（使用 Kotlin/Wasm 编译器）。

两种方式都使用 Kotlin 多平台插件，但适用场景不同。以下各节介绍如何选择目标并在 Gradle 构建中配置它们。

### 面向 JavaScript 编译 {id=targeting-javascript}

如果你的目标是以下任一项，可以使用 Kotlin/JS：

* 与 JavaScript/TypeScript 代码库共享业务逻辑。
* 使用 Kotlin 构建无需跨平台共享代码的 Web 应用。

详情请参阅 [Web 开发](web-overview.md#kotlin-js)。

面向 JavaScript 编译时，请使用 `kotlin-multiplatform` 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
}
```

</tab>
</tabs>

配置 JavaScript 目标时，请指定程序应在浏览器还是 Node.js 环境中运行：

```kotlin
kotlin {
    js().browser {  // or js().nodejs
        /* ... */
    }
}
```

> 进一步了解 [JavaScript 的 Gradle 配置](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#web-targets)以及[如何设置 Kotlin/JS 项目](js-project-setup.md)。
>
{style="note"}

### 面向 WebAssembly 编译 {id=targeting-webassembly}

如果希望在多个平台之间同时共享逻辑和用户界面，可以使用 Kotlin/Wasm。详情请参阅 [Web 开发](web-overview.md#kotlin-wasm)。

与 JavaScript 一样，面向 WebAssembly（Wasm）编译时也使用 `kotlin-multiplatform` 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
}
```

</tab>
</tabs>

根据需求，可以选择以下目标：

* **`wasmJs`** 用于在浏览器或 Node.js 中运行。
* **`wasmWasi`** 用于在支持 [WASI（WebAssembly 系统接口）](https://wasi.dev/)的 Wasm 环境中运行，例如 Wasmtime、WasmEdge 等。

要在浏览器或 Node.js 中运行，请配置 `wasmJs` 目标：

```kotlin
kotlin {
    wasmJs {
        browser { // or nodejs
            /* ... */
        }
    }
}
```

对于 WASI 环境，请配置 `wasmWasi` 目标，选择 Node.js 或 Wasmtime：

```kotlin
kotlin {
    wasmWasi {
        nodejs { // or wasmtime
            /* ... */
        }
    }
}
```

> [进一步了解 Wasm 的 Gradle 配置](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#web-targets)。
>
{style="note"}

### Web 目标的 Kotlin 和 Java 源文件 {id=kotlin-and-java-sources-for-the-web-target}

KGP 只处理 Kotlin 文件，因此如果项目包含 Java 文件，建议将 Kotlin 文件和 Java 文件分开存放。如果没有分开存放，请在 `sourceSets{}` 块中指定源文件目录：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets["main"].apply {
        kotlin.srcDir("src/main/myKotlin")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        main.kotlin.srcDirs += 'src/main/myKotlin'
    }
}
```

</tab>
</tabs>

## 使用 `KotlinBasePlugin` 接口触发配置操作 {id=triggering-configuration-actions-with-the-kotlinbaseplugin-interface}

如果希望每次应用任意 Kotlin Gradle 插件（如 JVM、JS、多平台或 Native 插件）时都触发某项配置操作，可以使用所有 Kotlin 插件都继承的 `KotlinBasePlugin` 接口：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.plugin.KotlinBasePlugin

// ...

project.plugins.withType<KotlinBasePlugin>() {
    // Configure your action here
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.plugin.KotlinBasePlugin

// ...

project.plugins.withType(KotlinBasePlugin.class) {
    // Configure your action here
}
```

</tab>
</tabs>

## 配置依赖项 {id=configure-dependencies}

要添加对某个库的依赖，请在源码集 DSL 的 `dependencies{}` 块中声明所需[类型](#dependency-types)的依赖项，例如 `implementation`。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        commonMain.dependencies {
            implementation("com.example:my-library:1.0")
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        commonMain {
            dependencies {
                implementation 'com.example:my-library:1.0'
            }
        }
    }
}
```

</tab>
</tabs>

### 在顶层配置依赖项 {id=configure-dependencies-at-the-top-level}
<primary-label ref="experimental-opt-in"/>

在多平台项目中，可以使用顶层 `dependencies {}` 块配置通用依赖项。在这里声明依赖项，与将其添加到 `commonMain` 或 `commonTest` 源码集的效果相同。

要使用顶层 `dependencies {}` 块，请在该块之前添加 `@OptIn(ExperimentalKotlinGradlePluginApi::class)` 注解，显式选择启用这项功能：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    @OptIn(ExperimentalKotlinGradlePluginApi::class)
    dependencies {
        implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    dependencies {
        implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
    }
}
```

</tab>
</tabs>

平台专属的依赖项应添加到相应目标的 `sourceSets {}` 块中。

你可以在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-76446) 上反馈这项功能的使用体验。

### 依赖类型 {id=dependency-types}

请根据需求选择依赖类型。

<table>
    <tr>
        <th>类型</th>
        <th>说明</th>
        <th>适用场景</th>
    </tr>
    <tr>
        <td><code>api</code></td>
        <td>编译和运行时均可用，也会导出给库的使用者。</td>
        <td>如果当前模块的公开 API 使用了某个依赖项中的类型，请将该依赖项声明为 <code>api</code>。
        </td>
    </tr>
    <tr>
        <td><code>implementation</code></td>
        <td>当前模块在编译和运行时均可使用。依赖当前模块的其他模块在编译时无法直接访问该依赖项。</td>
        <td>
            <p>适用于模块内部逻辑所需的依赖项。</p>
            <p>如果模块是最终应用，无需作为库发布，请使用 <code>implementation</code> 依赖项，避免使用 <code>api</code> 依赖项。</p>
        </td>
    </tr>
    <tr>
        <td><code>compileOnly</code></td>
        <td>仅在编译当前模块时可用，运行时和编译其他模块时均不可用。</td>
        <td>适用于在运行时由第三方提供实现的 API。</td>
    </tr>
    <tr>
        <td><code>runtimeOnly</code></td>
        <td>仅在运行时可用，编译任何模块时均不可见。</td>
        <td></td>
    </tr>
</table>

### 对标准库的依赖 {id=dependency-on-the-standard-library}

Kotlin Gradle 插件会自动为每个源码集添加对标准库（`stdlib`）的依赖，标准库版本与插件版本相同。

平台专属源码集使用对应平台的标准库变体，其他源码集使用通用标准库。Kotlin Gradle 插件会根据 Gradle 构建脚本中的 `compilerOptions.jvmTarget` [编译器选项](gradle-compiler-options.md)选择合适的 JVM 标准库。

如果显式声明了标准库依赖项（例如需要使用其他版本时），Kotlin Gradle 插件就不会覆盖它，也不会再添加另一份标准库。

如果完全不需要标准库，可以将以下 Gradle 属性添加到 `gradle.properties` 文件中：

```none
kotlin.stdlib.default.dependency=false
```

#### 对齐传递依赖项的版本 {id=versions-alignment-of-transitive-dependencies}

从 Kotlin 标准库 1.9.20 版开始，Gradle 会使用标准库中的元数据，自动对齐传递依赖项 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 的版本。

如果添加了 1.8.0 至 1.9.10 之间任意版本的 Kotlin 标准库依赖项，例如 `implementation("org.jetbrains.kotlin:kotlin-stdlib:1.8.0")`，Kotlin Gradle 插件就会为传递依赖项 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 使用同一个 Kotlin 版本，从而避免不同标准库版本引入重复的类。[了解将 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 合并到 `kotlin-stdlib` 的详情](whatsnew18.md#updated-jvm-compilation-target)。
可以在 `gradle.properties` 文件中设置 Gradle 属性 `kotlin.stdlib.jdk.variants.version.alignment`，禁用这一行为：

```none
kotlin.stdlib.jdk.variants.version.alignment=false
```

##### 对齐版本的其他方式 {id=other-ways-to-align-versions initial-collapse-state="collapsed" collapsible="true"}

* 如果遇到版本对齐问题，可以使用 Kotlin [BOM](https://docs.gradle.org/current/userguide/platforms.html#sub:bom_import) 统一对齐所有版本。在构建脚本中声明对 `kotlin-bom` 的平台依赖：

  <tabs group="build-script">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  implementation(platform("org.jetbrains.kotlin:kotlin-bom:%kotlinVersion%"))
  ```

  </tab>
  <tab title="Groovy" group-key="groovy">

  ```groovy
  implementation platform('org.jetbrains.kotlin:kotlin-bom:%kotlinVersion%')
  ```

  </tab>
  </tabs>

* 如果没有显式声明标准库的版本，而两个不同的依赖项又分别间接引入了不同的 Kotlin 标准库旧版本，可以显式要求这些传递依赖项都使用 `%kotlinVersion%` 版本：

  <tabs group="build-script">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  dependencies {
      constraints {
          add("implementation", "org.jetbrains.kotlin:kotlin-stdlib-jdk7") {
              version {
                  require("%kotlinVersion%")
              }
          }
          add("implementation", "org.jetbrains.kotlin:kotlin-stdlib-jdk8") {
              version {
                  require("%kotlinVersion%")
              }
          }
      }
  }
  ```

  </tab>
  <tab title="Groovy" group-key="groovy">

  ```groovy
  dependencies {
      constraints {
          add("implementation", "org.jetbrains.kotlin:kotlin-stdlib-jdk7") {
              version {
                  require("%kotlinVersion%")
              }
          }
          add("implementation", "org.jetbrains.kotlin:kotlin-stdlib-jdk8") {
              version {
                  require("%kotlinVersion%")
              }
          }
      }
  }
  ```

  </tab>
  </tabs>
  
* 如果添加了对 `%kotlinVersion%` 版 Kotlin 标准库的依赖 `implementation("org.jetbrains.kotlin:kotlin-stdlib:%kotlinVersion%")`，但 Kotlin Gradle 插件的版本早于 `1.8.0`，请更新 Kotlin Gradle 插件，使其版本与标准库一致：

  
  <tabs group="build-script">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  plugins {
      // replace `<...>` with the plugin name
      kotlin("<...>") version "%kotlinVersion%"
  }
  ```

  </tab>
  <tab title="Groovy" group-key="groovy">

  ```groovy
  plugins {
      // replace `<...>` with the plugin name
      id "org.jetbrains.kotlin.<...>" version "%kotlinVersion%"
  }
  ```

  </tab>
  </tabs>

* 如果直接依赖早于 `1.8.0` 的 `kotlin-stdlib-jdk7` 或 `kotlin-stdlib-jdk8`，例如 `implementation("org.jetbrains.kotlin:kotlin-stdlib-jdk7:SOME_OLD_KOTLIN_VERSION")`，同时又有其他依赖项间接引入 `kotlin-stdlib:1.8+`，可以[将 `kotlin-stdlib-jdk<7/8>:SOME_OLD_KOTLIN_VERSION` 替换为 `kotlin-stdlib-jdk*:%kotlinVersion%`](whatsnew18.md#updated-jvm-compilation-target)，或者从引入该依赖项的库中[排除](https://docs.gradle.org/current/userguide/dependency_downgrade_and_exclude.html#sec:excluding-transitive-deps)传递依赖项 `kotlin-stdlib:1.8+`：

  <tabs group="build-script">
  <tab title="Kotlin" group-key="kotlin">

  ```kotlin
  dependencies {
      implementation("com.example:lib:1.0") {
          exclude(group = "org.jetbrains.kotlin", module = "kotlin-stdlib")
      }
  }
  ```

  </tab>
  <tab title="Groovy" group-key="groovy">

  ```groovy
  dependencies {
      implementation("com.example:lib:1.0") {
          exclude group: "org.jetbrains.kotlin", module: "kotlin-stdlib"
      }
  }
  ```

  </tab>
  </tabs>

### 设置测试库依赖 {id=set-dependencies-on-test-libraries}

在所有受支持的平台上都可以使用 [`kotlin.test`](https://kotlinlang.org/api/latest/kotlin.test/) API 测试 Kotlin 项目。将 `kotlin-test` 依赖项添加到 `commonTest` 源码集，Gradle 插件就可以为各个测试源码集推断出相应的测试依赖项。

Kotlin/Native 目标内置了 `kotlin.test` API 的实现，无需额外添加测试依赖项。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        commonTest.dependencies {
            implementation(kotlin("test")) // This brings all the platform dependencies automatically
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        commonTest {
            dependencies {
                implementation kotlin("test") // This brings all the platform dependencies automatically
            }
        }
    }
}
```

</tab>
</tabs>

> 可以用简写形式声明对 Kotlin 模块的依赖。例如，用 `kotlin("test")` 表示 `"org.jetbrains.kotlin:kotlin-test"`。
>
{style="note"}

也可以在任意共享源码集或平台专属源码集中使用 `kotlin-test` 依赖项。

#### `kotlin-test` 的 JVM 变体 {id=jvm-variants-of-kotlin-test}

对于 Kotlin/JVM，Gradle 默认使用 JUnit 4。因此，`kotlin("test")` 依赖项默认会解析为适用于 JUnit 4 的变体，即 `kotlin-test-junit`。

在构建脚本的测试任务中调用 [`useJUnitPlatform()`]( https://docs.gradle.org/current/javadoc/org/gradle/api/tasks/testing/Test.html#useJUnitPlatform) 或 [`useTestNG()`](https://docs.gradle.org/current/javadoc/org/gradle/api/tasks/testing/Test.html#useTestNG)，可以分别选择 JUnit 5 或 TestNG。以下示例适用于 Kotlin 多平台项目：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        testRuns["test"].executionTask.configure {
            useJUnitPlatform()
        }
    }
    sourceSets {
        commonTest.dependencies {
            implementation(kotlin("test"))
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvm {
        testRuns["test"].executionTask.configure {
            useJUnitPlatform()
        }
    }
    sourceSets {
        commonTest {
            dependencies {
                implementation kotlin("test")
            }
        }
    }
}
```

</tab>
</tabs>

以下示例适用于 JVM 项目：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    testImplementation(kotlin("test"))
}

tasks {
    test {
        useTestNG()
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    testImplementation 'org.jetbrains.kotlin:kotlin-test'
}

test {
    useTestNG()
}
```

</tab>
</tabs>

[了解如何在 JVM 上使用 JUnit 测试代码](jvm-test-using-junit.md)。

自动解析 JVM 变体有时会导致配置问题。此时可以显式指定所需的框架，并在项目的 `gradle.properties` 文件中添加以下设置来禁用自动解析：

```text
kotlin.test.infer.jvm.variant=false
```

如果构建脚本中显式指定了 `kotlin("test")` 的某个变体，且项目因兼容性冲突而无法构建，请参阅[兼容性指南中关于此问题的说明](compatibility-guide-15.md#do-not-mix-several-jvm-variants-of-kotlin-test-in-a-single-project)。

### 设置对 kotlinx 库的依赖 {id=set-a-dependency-on-a-kotlinx-library}

如果你使用多平台库并且需要依赖其中的共享代码，只需在共享源码集中声明一次依赖。请使用库的基础构件名，例如 `kotlinx-coroutines-core` 或 `ktor-client-core`：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        commonMain.dependencies {
            implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        commonMain {
            dependencies {
                implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
            }
        }
    }
}
```

</tab>
</tabs>

如果仅在特定平台上依赖某个 kotlinx 库，仍然可以在对应平台的源码集中使用该库的基础构件名：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        jvmMain.dependencies {
            implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        jvmMain {
            dependencies {
                implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
            }
        }
    }
}
```

</tab>
</tabs>

## 声明仓库 {id=declare-repositories}

要使用公共仓库中的开源依赖项，请在 `repositories{}` 块中指定仓库名称：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
    mavenCentral()
}
```
</tab>
<tab title="Groovy" group-key="groovy">

```groovy
repositories {
    mavenCentral()
}
```
</tab>
</tabs>

常用的仓库包括 [Maven 中央仓库](https://central.sonatype.com/)和 [Google 的 Maven 仓库](https://maven.google.com/web/index.html)。

> 如果你还使用 Maven 项目，建议避免将 `mavenLocal()` 添加为仓库，以免在 Gradle 和 Maven 项目间切换时出现问题。如果确实需要使用 `mavenLocal()`，请将它放在 `repositories{}` 块的最后。详情请参阅[何时使用 mavenLocal()](https://docs.gradle.org/current/userguide/declaring_repositories.html#sec:case-for-maven-local)。
> 
{style="warning"}

如果多个子项目需要声明相同的仓库，请在 `settings.gradle(.kts)` 文件的 `dependencyResolutionManagement{}` 块中集中声明仓库：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencyResolutionManagement {
    repositories {
        mavenCentral()
    }
}
```
</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
dependencyResolutionManagement {
    repositories {
        mavenCentral()
    }
}
```
</tab>
</tabs>

默认情况下，子项目中声明的仓库会覆盖集中声明的仓库。有关控制这一行为的方法及可用选项，请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/declaring_repositories.html#sub:centralized-repository-declaration)。

## 注册生成的源文件 {id=register-generated-sources}
<primary-label ref="experimental-general"/>

注册生成的源文件可以帮助 IDE、第三方插件和其他工具区分生成的代码与常规源文件。这样，IDE 等工具就可以用不同的样式突出显示生成的代码，并在导入项目时触发代码生成任务。请使用 [`KotlinSourceSet`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/) 接口注册生成的源文件。

要注册包含 Kotlin 文件的目录，请在 `build.gradle.kts` 文件中使用 [`generatedKotlin`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/generated-kotlin.html) 属性，该属性的类型为 [`SourceDirectorySet`](https://docs.gradle.org/current/kotlin-dsl/gradle/org.gradle.api.file/-source-directory-set/index.html)。例如：

```kotlin
val generatorTask = project.tasks.register("generator") {
    val outputDirectory = project.layout.projectDirectory.dir("src/main/kotlinGen")
    outputs.dir(outputDirectory)
    doLast {
        outputDirectory.file("generated.kt").asFile.writeText(
            // language=kotlin
            """
            fun printHello() {
                println("hello")
            }
            """.trimIndent()
        )
    }
}

kotlin.sourceSets.getByName("main").generatedKotlin.srcDir(generatorTask)
```

这个示例创建了一个新任务 `generator`，输出目录为 `"src/main/kotlinGen"`。任务运行时，`doLast {}` 任务操作会在输出目录中创建 `generated.kt` 文件。最后，示例将任务输出注册为生成的源文件。

如果你正在开发 Gradle 插件，可以使用 [`allKotlinSources`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/all-kotlin-sources.html) 属性访问通过 [`KotlinSourceSet.kotlin`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.plugin/-kotlin-source-set/kotlin.html) 和 `KotlinSourceSet.generatedKotlin` 属性注册的所有源文件。

## 下一步 {id=what-s-next}

继续了解以下主题：
* [编译器选项及其传递方式](gradle-compiler-options.md)。
* [增量编译、缓存支持、构建报告和 Kotlin 守护进程](gradle-compilation-and-caches.md)。
* [Gradle 基础知识和具体用法](https://docs.gradle.org/current/userguide/userguide.html)。
* [Gradle 插件变体支持](gradle-plugin-variants.md)。
