[//]: # (title: 构建工具 API)

<primary-label ref="beta"/>

<tldr>BTA 支持 Kotlin/JVM、Kotlin/JS 和 Kotlin/Wasm。<p/>目前尚不支持 Kotlin/Native。</tldr>

Kotlin 提供了构建工具 API（Build tools API，简称 BTA），便于构建系统集成 Kotlin 编译器。

要让构建系统全面支持 Kotlin，需要投入大量精力来适配增量编译、Kotlin 编译器插件、守护进程和 Kotlin Multiplatform 等功能。BTA 在构建系统与 Kotlin 编译器生态系统之间提供统一的 API，以简化这些工作。

BTA 定义了一个统一入口，构建系统只需实现该入口，无需深入了解编译器的内部实现。

BTA 的稳定性级别因目标平台而异。Kotlin/JVM 处于 Beta 阶段，Kotlin/JS 和 Kotlin/Wasm 处于 Alpha 阶段。详情请参阅[](components-stability.md#build-tools-api-bta)。使用 BTA 时必须通过 `@OptIn(ExperimentalBuildToolsApi::class)` 显式选择加入。

> 如果你对提案感兴趣或想提供反馈，请参阅 [KEEP](https://github.com/Kotlin/KEEP/blob/build-tools-api/proposals/extensions/build-tools-api.md)。
> 可以在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-76255) 上跟踪实现进度。
> 
{style="note"}

## 与 Gradle 集成 {id=integration-with-gradle}

Kotlin Gradle 插件（KGP）在编译以下目标或内容时默认使用 BTA：

* Kotlin/JVM
* Kotlin/JS
* Kotlin 元数据
* Kotlin/Wasm

> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-56574) 上反馈你使用 KGP 的体验。
> 
{style="note"}

### 配置不同版本的编译器 {id=configure-different-compiler-versions}

借助 BTA，你可以指定与 KGP 默认使用的版本不同的 Kotlin 编译器版本。这在以下情况下很有用：

* 希望试用 Kotlin 的新功能，但还没有更新构建脚本。
* 需要插件的最新修复，但暂时希望继续使用旧版编译器。

#### Kotlin 编译器与 KGP 的版本兼容性 {id=compatible-kotlin-compiler-and-kgp-versions}

除与 KGP 对应的 Kotlin 版本系列外，BTA 还支持：

* 之前的三个 Kotlin 版本系列。
* 之后的一个 Kotlin 版本系列。

例如，使用 KGP 2.4.0 时，支持以下 Kotlin 版本系列：

* 2.1.x
* 2.2.x
* 2.3.x
* 2.4.x
* 2.5.x

#### 配置 Kotlin 编译器版本 {id=configure-the-kotlin-compiler-version}

<tabs group="kotlin-projects">
<tab title="Kotlin/JVM" group-key="kotlin-jvm">

对于 Kotlin/JVM 项目，请在 `build.gradle.kts` 中设置 `compilerVersion` 属性：

```kotlin
import org.jetbrains.kotlin.buildtools.api.ExperimentalBuildToolsApi
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins {
    kotlin("jvm") version "2.5.0"
}

group = "org.jetbrains.example"
version = "1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

kotlin {
    jvmToolchain(17)
    @OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
    compilerVersion.set("2.4.21") // different version than 2.5.0
}
```

</tab>
<tab title="Kotlin/JS 和 Kotlin/Wasm" group-key="kotlin-js-wasm">

对于包含 Kotlin/JS 或 Kotlin/Wasm 目标的项目，请在 `build.gradle.kts` 中将 `compilerVersion` 和 [`coreLibrariesVersion`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.dsl/-kotlin-top-level-extension-config/core-libraries-version.html) 属性设为同一版本。下例仅包含 Kotlin/JS 目标，但同样的配置也适用于 Kotlin/Wasm 目标：

```kotlin
import org.jetbrains.kotlin.buildtools.api.ExperimentalBuildToolsApi
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins {
    kotlin("multiplatform") version "2.5.0"
}

group = "org.jetbrains.example"
version = "1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

// Keep the compiler and core libraries on the same version
val kotlinCompilerVersion = "2.4.21"

kotlin {
    js {
        browser()
    }

    @OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
    compilerVersion.set(kotlinCompilerVersion) // different version
                                               // than 2.5.0

    // Aligns kotlin-stdlib and dependencies declared with kotlin()
    coreLibrariesVersion = kotlinCompilerVersion

    sourceSets {
        commonTest.dependencies {
            // coreLibrariesVersion sets the version for kotlin("test")
            implementation(kotlin("test"))
        }
    }
}
```

> 如果已在版本目录等位置显式声明依赖版本，`coreLibrariesVersion` 属性不会覆盖这些版本。请将这些依赖的版本设为与 `compilerVersion` 一致。
>
{style="note"}

</tab>
</tabs>

#### 限制 {id=limitations}

如果编译器与编译器插件的版本不同，Kotlin 编译器可能会抛出异常。你可能需要单独统一它们的版本。下例针对名称以 `kotlinCompilerPluginClasspath` 开头的所有 Gradle 配置，将其中所有 `org.jetbrains.kotlin` 依赖的版本设为与 `compilerVersion` 一致：

```kotlin
import org.jetbrains.kotlin.buildtools.api.ExperimentalBuildToolsApi
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins {
    kotlin("jvm") version "2.4.20"
}

group = "org.jetbrains.example"
version = "1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

kotlin {
    jvmToolchain(17)
    @OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
    compilerVersion.set("2.3.21") // different version
                                  // than 2.4.20
}

@OptIn(ExperimentalBuildToolsApi::class, ExperimentalKotlinGradlePluginApi::class)
configurations
    .matching { it.name.startsWith("kotlinCompilerPluginClasspath") }
    .configureEach {
        resolutionStrategy.eachDependency {
            // Aligns each dependency with the Kotlin compiler version
            if (requested.group == "org.jetbrains.kotlin") {
                useVersion(kotlin.compilerVersion.get())
            }
        }
    }
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="示例"}

Kotlin 团队计划在后续版本中解决这个问题。

### 使用进程内策略启用增量编译 {id=enable-incremental-compilation-with-in-process-strategy}

KGP 支持三种[编译器执行策略](compiler-execution-strategy.md)。通常，进程内策略会在 Gradle 守护进程中运行编译器，不支持增量编译。

借助 BTA，进程内策略也可以使用增量编译。要启用它，请在 `gradle.properties` 文件中添加以下属性：

```kotlin
kotlin.compiler.execution.strategy=in-process
```

## 与 Maven 集成 {id=integration-with-maven}

借助 BTA，[`kotlin-maven-plugin`](maven.md) 可以使用 [Kotlin 守护进程](kotlin-daemon.md)，这也是默认的[编译器执行策略](maven-kotlin-compiler.md#choose-execution-strategy)。`kotlin-maven-plugin` 默认使用 BTA，无需额外配置。

BTA 也为后续改进创造了条件，例如[让增量编译进入稳定阶段](https://youtrack.jetbrains.com/issue/KT-77086)。
