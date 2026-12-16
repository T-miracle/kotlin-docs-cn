[//]: # (title: 原生发行包)

本文介绍如何创建原生发行包，包括为所有受支持的系统生成安装程序和软件包，以及如何在本地使用与发行包相同的设置运行应用。

本文涵盖以下主题。

* [什么是 Compose Multiplatform Gradle 插件？](#gradle-plugin)
* [基本任务](#basic-tasks)（如在本地运行应用）和[高级任务](#minification-and-obfuscation)（如代码压缩与混淆）。
* [如何使用 JDK 模块](#including-jdk-modules)以及如何处理 `ClassNotFoundException` 异常。
* [如何使用 AppCDS 或 AOT 缩短桌面应用的启动时间](#improving-startup-time-with-appcds-and-aot)。
* [如何指定发行包属性](#specifying-distribution-properties)，包括包版本、JDK 版本、输出目录、启动器属性和元数据。
* [如何管理资源](#managing-resources)，包括使用资源库、使用 JVM 资源加载机制和向打包后的应用添加文件。
* [如何自定义源码集](#custom-source-sets)，包括使用 Gradle 源码集、使用 Kotlin JVM 目标和手动配置。
* 了解如何为不同的操作系统[指定应用图标](#application-icon)。
* [平台专属选项](#platform-specific-options)，例如 Linux 包维护者的电子邮件地址、macOS 应用在 Apple App Store 中的类别。
* [macOS 专属配置](#macos-specific-configuration)，包括签名、公证和 `Info.plist` 文件设置。

## Gradle 插件 {id="gradle-plugin"}

本指南主要介绍如何使用 Compose Multiplatform Gradle 插件打包 Compose 应用。`org.jetbrains.compose` 插件提供了用于基本打包、代码混淆和 macOS 代码签名的任务。

插件使用 `jpackage` 命令，简化了将应用打包为原生格式和在本地运行应用的过程。生成的发行包是独立、可安装的二进制文件，包含所有必要的 Java 运行时组件，因此目标系统无须安装 JDK。

为尽量减小发行包体积，Gradle 插件使用 [jlink](https://openjdk.org/jeps/282) 工具，只打包必要的 Java 模块。你仍需在 Gradle 插件配置中指定所需模块。详情请参见 [](#including-jdk-modules)。

也可以使用由第三方开发的 [Conveyor](https://www.hydraulic.software)。它支持在线更新、跨平台构建等功能，非开源项目使用时需要获取[许可证](https://hydraulic.software/pricing.html)。详情请参见 [Conveyor 文档](https://conveyor.hydraulic.dev/latest/tutorial/hare/jvm)。

## 基本任务 {id="basic-tasks"}

Compose Multiplatform Gradle 插件的基本配置单元是 `application`，请勿将其与已弃用的 [Gradle Application 插件](https://docs.gradle.org/current/userguide/application_plugin.html)混淆。

`application` DSL 方法为一组最终二进制文件定义统一配置，可以将一组文件与 JDK 发行版一起打包成多种格式的压缩二进制安装程序。

各操作系统支持的格式如下。

* **macOS**：`.dmg`（`TargetFormat.Dmg`）、`.pkg`（`TargetFormat.Pkg`）
* **Windows 系统**：`.exe`（`TargetFormat.Exe`）、`.msi`（`TargetFormat.Msi`）
* **Linux**：`.deb`（`TargetFormat.Deb`）、`.rpm`（`TargetFormat.Rpm`）

以下是一个包含基本桌面端配置的 `build.gradle.kts` 文件示例：

```kotlin
import org.jetbrains.compose.desktop.application.dsl.TargetFormat

plugins {
    kotlin("jvm")
    id("org.jetbrains.compose")
}

dependencies {
    implementation(compose.desktop.currentOs)
}

compose.desktop {
    application {
        mainClass = "example.MainKt"

        nativeDistributions {
            targetFormats(TargetFormat.Dmg, TargetFormat.Msi, TargetFormat.Exe)
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="compose.desktop { application { mainClass = "}

构建项目时，插件会生成以下任务。

<table>
    <tr>
        <td>Gradle 任务</td>
        <td>描述</td>
    </tr>
    <tr>
        <td><code>package&lt;FormatName&gt;</code></td> 
        <td>将应用打包为 <code>FormatName</code> 指定的二进制格式。目前不支持交叉编译，因此每种格式只能在兼容的操作系统上构建。例如，要生成 <code>.dmg</code> 文件，必须在 macOS 上运行 <code>packageDmg</code> 任务。默认情况下，与当前操作系统不兼容的任务会被跳过。</td>
    </tr>
    <tr>
        <td><code>packageDistributionForCurrentOS</code></td>
        <td>汇总应用的所有打包任务。这是一个<a href="https://docs.gradle.org/current/userguide/more_about_tasks.html#sec:task_categories">生命周期任务</a>。</td>
    </tr>
    <tr>
        <td><code>packageUberJarForCurrentOS</code></td>
        <td>生成一个包含当前操作系统所需全部依赖项的 JAR 文件。此任务要求将 <code>compose.desktop.currentOS</code> 声明为 <code>compile</code>、<code>implementation</code> 或 <code>runtime</code> 依赖项。</td>
    </tr>
    <tr>
        <td><code>run</code></td>
        <td>从 <code>mainClass</code> 指定的入口在本地运行应用。<code>run</code> 任务使用完整的运行时启动未打包的 JVM 应用。与生成只包含必要组件的二进制文件相比，这种方式更快，也更便于调试。要运行最终的二进制文件，请改用 <code>runDistributable</code> 任务。</td>
    </tr>
    <tr>
        <td><code>createDistributable</code></td>
        <td>生成最终的应用镜像，不创建安装程序。</td>
    </tr>
    <tr>
        <td><code>runDistributable</code></td>
        <td>运行预先打包好的应用镜像。</td>
    </tr>
</table>

可以在 Gradle 工具窗口中查看所有可用任务。执行任务后，Gradle 会将生成的二进制文件放在 `${project.buildDir}/compose/binaries` 目录中。

## 添加 JDK 模块 {id="including-jdk-modules"}

为了减小发行包体积，Gradle 插件使用 [jlink](https://openjdk.org/jeps/282) 工具，仅打包必要的 JDK 模块。

目前，Gradle 插件不会自动检测所需的 JDK 模块。缺少必要模块时，项目仍可编译，但运行时可能抛出 `ClassNotFoundException`。

如果在运行已打包的应用或执行 `runDistributable` 任务时遇到了 `ClassNotFoundException` 错误，你可以使用 `modules` DSL 方法来添加额外的 JDK 模块：

```kotlin
compose.desktop {
    application {
        nativeDistributions {
            modules("java.sql")
            // Alternatively: includeAllModules = true
        }
    }
}
```

可以手动指定所需模块，也可以运行 `suggestModules` 命令。`suggestModules` 使用 [jdeps](https://docs.oracle.com/javase/9/tools/jdeps.htm) 静态分析工具查找可能缺少的模块。请注意，结果中可能遗漏必要模块，也可能包含不需要的模块。

如果发行包体积并不重要，可以使用 `includeAllModules` DSL 属性打包所有运行时模块。

## 使用 AppCDS 和 AOT 缩短启动时间 {id="improving-startup-time-with-appcds-and-aot"}

可以使用[应用类数据共享（AppCDS）](https://openjdk.org/jeps/310)或[预先编译（AOT）缓存](https://openjdk.org/jeps/514)来缩短桌面应用的启动时间。基准测试结果请参见 [Compose Multiplatform 1.13.0 发布说明](whats-new-compose-113.md#faster-desktop-startup-with-appcds-or-aot)。

### 选择模式 {id="choose-a-mode"}

请根据是否需要加速首次启动以及所用的 [JDK 版本](#jdk-version)选择模式。

| 模式 | 最低 JDK 版本 | 说明 | 归档与打包 |
|------------------|-------------|-----------------------------------------------------------------------------|------------------------------------------------------------------------------|
| `None`           | —           | 默认行为，未使用 AppCDS 或 AOT 优化。                       | —                                                                            |
| `AppCdsAuto` | 19 | 首次启动可能较慢，后续启动更快。 | 首次退出应用时生成归档文件，因此退出耗时较长。无须训练运行。 |
| `AppCdsPrebuild` | 21 | 从首次启动起即可加速。 | 需要进行一次训练运行，发行包中包含应用归档文件。 |
| `AotPrebuild` | 25 | 从首次启动起即可加速，同时改善链接和 JIT 预热过程。 | 需要进行一次训练运行，发行包中包含应用缓存文件。 |

除 `None` 外，其他模式都会将加速应用启动所需的额外数据打包，从而增大发行包体积。

### 配置启动优化 {id="configure-startup-optimization"}

在选择好模式后，在 `build.gradle.kts` 文件中的 `application {}` 块内，为特定的构建类型添加一个 `aot {}` 块。以下示例配置了 `AotPrebuild` 模式：

```kotlin
import org.jetbrains.compose.desktop.application.dsl.AotMode

compose.desktop {
    application {
        buildTypes.release.aot {
            mode = AotMode.AotPrebuild
            // Enables AOT logging
            logging = true
        }
    }
}
```

### 准备训练运行 {id="prepare-a-training-run"}

在 `AppCdsPrebuild` 和 `AotPrebuild` 模式下，Gradle 会在构建过程中启动应用，以生成归档文件。这次启动称为训练运行。应用退出后，打包过程继续。

如果应用构建是 CI/CD 流程的一部分，构建环境必须为训练运行提供图形环境。

训练运行时，请等待应用显示初始窗口。如果想优化某些功能的首次使用体验，请打开相应界面或使用这些功能，然后关闭应用。归档文件会包含训练运行期间用到的类。

对于自动化构建，请配置应用，让它等待初始窗口出现，执行训练运行需要覆盖的其他操作，然后自动退出。插件会将系统属性 `compose.aot.training-run` 设为 `true`，以便应用识别训练运行。

以下示例在 Compose 应用入口检查该属性，并在训练运行时延迟 10 秒退出。

```kotlin
fun main() = application {
    Window(onCloseRequest = ::exitApplication) {
        App()

        if (System.getProperty("compose.aot.training-run") == "true") {
            LaunchedEffect(Unit) {
                delay(10.seconds)
                exitApplication()
            }
        }
    }
}
```

这里的 10 秒延迟只是为了给应用留出加载时间。要让自动化构建可靠运行，请等到初始界面显示且所有额外操作完成后再调用 `exitApplication()`。

## 指定发行包属性 {id="specifying-distribution-properties"}

### 包版本 {id="package-version"}

原生包必须具有版本号。可以通过以下 DSL 属性指定包版本，优先级从高到低依次为以下各项。

* `nativeDistributions.<os>.<packageFormat>PackageVersion` 用于指定某种包格式的具体版本。
* `nativeDistributions.<os>.packageVersion` 指定目标操作系统的包版本。
* `nativeDistributions.packageVersion` 指定了所有包的版本号。

在 macOS 上，你也可以使用以下 DSL 属性来指定构建版本。这些属性同样是按照优先级从高到低的顺序列出的：

* `nativeDistributions.macOS.<packageFormat>PackageBuildVersion` 用于指定某种包格式的构建版本。
* `nativeDistributions.macOS.packageBuildVersion` 指定了所有 macOS 包的构建版本。

如果没有指定构建版本，Gradle 会使用包版本。有关 macOS 版本管理的详细信息，请参见 [`CFBundleShortVersionString`](https://developer.apple.com/documentation/bundleresources/information_property_list/cfbundleshortversionstring) 和 [`CFBundleVersion`](https://developer.apple.com/documentation/bundleresources/information_property_list/cfbundleversion)。

以下是一个用于按优先级顺序指定包版本的模板：

```kotlin
compose.desktop {
    application {
        nativeDistributions {
            // Version for all packages
            packageVersion = "..." 
          
            macOS {
              // Version for all macOS packages
              packageVersion = "..."
              // Version for the dmg package only
              dmgPackageVersion = "..." 
              // Version for the pkg package only
              pkgPackageVersion = "..." 
              
              // Build version for all macOS packages
              packageBuildVersion = "..."
              // Build version for the dmg package only
              dmgPackageBuildVersion = "..." 
              // Build version for the pkg package only
              pkgPackageBuildVersion = "..." 
            }
            windows {
              // Version for all Windows packages
              packageVersion = "..."  
              // Version for the msi package only
              msiPackageVersion = "..."
              // Version for the exe package only
              exePackageVersion = "..." 
            }
            linux {
              // Version for all Linux packages
              packageVersion = "..."
              // Version for the deb package only
              debPackageVersion = "..."
              // Version for the rpm package only
              rpmPackageVersion = "..."
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="compose.desktop { application { nativeDistributions { packageVersion ="}

要定义一个包的版本号，请遵循以下规则：

<table>
    <tr>
        <td>文件类型</td>
        <td>版本格式</td>
        <td>详细要求</td>
    </tr>
    <tr>
        <td><code>dmg</code>, <code>pkg</code></td>
        <td><code>MAJOR[.MINOR][.PATCH]</code></td>
        <td>
            <ul>
                <li><code>MAJOR</code> 是一个非负整数。</li>
                <li><code>MINOR</code> 是一个可选的非负整数。</li>
                <li><code>PATCH</code> 是一个可选的非负整数。</li>
            </ul>
        </td>
    </tr>
    <tr>
        <td><code>msi</code>, <code>exe</code></td>
        <td><code>MAJOR.MINOR.BUILD</code></td>
        <td>
            <ul>
                <li><code>MAJOR</code> 为不超过 255 的非负整数。</li>
                <li><code>MINOR</code> 为不超过 255 的非负整数。</li>
                <li><code>BUILD</code> 为不超过 65535 的非负整数。</li>
            </ul>
        </td>
    </tr>
    <tr>
        <td><code>deb</code></td>
        <td><code>[EPOCH:]UPSTREAM_VERSION[-DEBIAN_REVISION]</code></td>
        <td>
            <ul>
                <li><code>EPOCH</code> 是一个可选的非负整数。</li>
                <li><code>UPSTREAM_VERSION</code>:
                    <ul>
                        <li>只能包含字母、数字和以下字符：<code>.</code>、<code>+</code>、<code>-</code>、<code>~</code>。</li>
                        <li>必须以数字开头。</li>
                    </ul>
                </li>
                <li><code>DEBIAN_REVISION</code>:
                    <ul>
                        <li>可选。</li>
                        <li>只能包含字母、数字和以下字符：<code>.</code>、<code>+</code>、<code>~</code>。</li>
                    </ul>
                </li>
            </ul>
            详情请参见 <a href="https://www.debian.org/doc/debian-policy/ch-controlfields.html#version">Debian 文档</a>。
        </td>
    </tr>
    <tr>
        <td><code>rpm</code></td>
        <td>任意格式</td>
        <td>版本号不得包含连字符 <code>-</code>。</td>
    </tr>
</table>

### JDK 版本 {id="jdk-version"}

插件使用的 `jpackage` 工具要求 [JDK 17](https://openjdk.java.net/projects/jdk/17/) 或更高版本。请确保至少满足以下一项要求。

* `JAVA_HOME` 环境变量指定了兼容的 JDK 版本。
* `javaHome` 属性是通过 DSL 来设置的：

  ```kotlin
  compose.desktop {
      application {
          javaHome = System.getenv("JDK_17")
      }
  }
  ```

### 输出目录 {id="output-directory"}

要为原生发行包自定义输出目录，请按以下方式配置 `outputBaseDir` 属性。

```kotlin
compose.desktop {
    application {
        nativeDistributions {
            outputBaseDir.set(project.layout.buildDirectory.dir("customOutputDir"))
        }
    }
}
```

### 启动器属性 {id="launcher-properties"}

为了自定义应用启动过程，你可以调整以下设置：

<table>
  <tr>
    <td>属性</td>
    <td>描述</td>
  </tr>
  <tr>
    <td><code>mainClass</code></td>
    <td>包含 <code>main</code> 方法的类的完全限定名。</td>
  </tr>
  <tr>
    <td><code>args</code></td>
    <td>传给应用的 <code>main</code> 方法的参数。</td>
  </tr>
  <tr>
    <td><code>jvmArgs</code></td>
    <td>传给应用所用 JVM 的参数。</td>
  </tr>
</table>

以下是一个配置示例：

```kotlin
compose.desktop {
    application {
        mainClass = "MainKt"
        args += listOf("-customArgument")
        jvmArgs += listOf("-Xmx2G")
    }
}
```

### 元数据 {id="metadata"}

在 `nativeDistributions` DSL 块中，你可以配置以下属性：

<table>
  <tr>
    <td>属性</td>
    <td>描述</td>
    <td>默认值</td>
  </tr>
  <tr>
    <td><code>packageName</code></td>
    <td>应用名称。</td>
    <td>Gradle 项目的<a href="https://docs.gradle.org/current/javadoc/org/gradle/api/Project.html#getName--">名称</a></td>
  </tr>
  <tr>
    <td><code>packageVersion</code></td>
    <td>应用版本。</td>
    <td>Gradle 项目的<a href="https://docs.gradle.org/current/javadoc/org/gradle/api/Project.html#getVersion--">版本</a></td>
  </tr>
  <tr>
    <td><code>description</code></td>
    <td>应用描述。</td>
    <td>无</td>
  </tr>
  <tr>
    <td><code>copyright</code></td>
    <td>应用版权信息。</td>
    <td>无</td>
  </tr>
  <tr>
    <td><code>vendor</code></td>
    <td>应用供应商。</td>
    <td>无</td>
  </tr>
  <tr>
    <td><code>licenseFile</code></td>
    <td>应用的许可证文件。</td>
    <td>无</td>
  </tr>
</table> 

以下是一个配置示例：

```kotlin
compose.desktop {
    application {
        nativeDistributions {
            packageName = "ExampleApp"
            packageVersion = "0.1-SNAPSHOT"
            description = "Compose Multiplatform App"
            copyright = "© 2024 My Name. All rights reserved."
            vendor = "Example vendor"
            licenseFile.set(project.file("LICENSE.txt"))
        }
    }
}
```

## 管理资源 {id="managing-resources"}

为了打包和加载资源，你可以使用 Compose Multiplatform 库、JVM 资源加载机制，或者将文件添加到已打包的应用中。

### 资源库 {id="resources-library"}

配置项目资源最直接的方式是使用资源库。它允许通用代码在所有受支持的平台上访问资源。详情请参见[多平台资源](compose-multiplatform-resources.md)。

### 加载 JVM 资源 {id="jvm-resource-loading"}

Compose Multiplatform 桌面端版本运行在 JVM 平台上，这意味着你可以通过 `java.lang.Class` API 从 `.jar` 文件中加载资源。你还可以通过 [`Class::getResource`](https://docs.oracle.com/en/java/javase/15/docs/api/java.base/java/lang/Class.html#getResource(java.lang.String)) 或 [`Class::getResourceAsStream`](https://docs.oracle.com/en/java/javase/15/docs/api/java.base/java/lang/Class.html#getResourceAsStream(java.lang.String)) 来访问 `src/main/resources` 目录中的文件。

### 将文件添加到已打包的应用中 {id="adding-files-to-packaged-application"}

有时从 `.jar` 文件加载资源并不方便。例如，某些平台专属资源只应包含在 macOS 安装包中，而 Windows 安装包不需要这些资源。

此时可以配置 Gradle 插件，在安装目录中放入额外的资源文件。请使用以下 DSL 指定资源根目录。

```kotlin
compose.desktop {
    application {
        mainClass = "MainKt"
        nativeDistributions {
            targetFormats(TargetFormat.Dmg, TargetFormat.Msi, TargetFormat.Deb)
            packageVersion = "1.0.0"

            appResourcesRootDir.set(project.layout.projectDirectory.dir("resources"))
        }
    }
}
```

在上面的例子中，根资源目录被定义为 `<PROJECT_DIR>/resources`。

Gradle 插件按以下规则打包资源目录下各子目录中的文件。

1. **通用资源**。无论目标操作系统和架构是什么，所有软件包都会包含 `<RESOURCES_ROOT_DIR>/common` 中的文件。

2. **操作系统专属资源**。只有为指定操作系统构建的软件包才会包含 `<RESOURCES_ROOT_DIR>/<OS_NAME>` 中的文件。`<OS_NAME>` 可为 `windows`、`macos` 或 `linux`。

3. **操作系统和架构专属资源**。`<RESOURCES_ROOT_DIR>/<OS_NAME>-<ARCH_NAME>` 中的文件只会打包到面向相应操作系统和 CPU 架构的发行包中。`<ARCH_NAME>` 可取 `x64` 或 `arm64`。例如，`<RESOURCES_ROOT_DIR>/macos-arm64` 中的文件只会打包到面向 Apple 芯片 Mac 的发行包中。

你可以使用 `compose.application.resources.dir` 系统属性来访问这些附带提供的资源：

```kotlin
import java.io.File

val resourcesDir = File(System.getProperty("compose.application.resources.dir"))

fun main() {
    println(resourcesDir.resolve("resource.txt").readText())
}
```

## 自定义源码集 {id="custom-source-sets"}

如果使用 `org.jetbrains.kotlin.jvm` 或 `org.jetbrains.kotlin.multiplatform` 插件，可以直接使用默认配置。

* 使用 `org.jetbrains.kotlin.jvm` 时，默认包含 `main` [源码集](https://docs.gradle.org/current/userguide/java_plugin.html#source_sets)中的内容。
* 使用 `org.jetbrains.kotlin.multiplatform` 时，默认配置适用于唯一的 [JVM 目标](multiplatform-dsl-reference.md#targets)。如果定义了多个 JVM 目标，默认配置会被禁用。这时需要手动配置插件，或指定唯一的 JVM 目标（详见下文）。

如果默认配置存在歧义或无法满足需求，可以通过以下方式自定义配置。

使用 Gradle [源码集](https://docs.gradle.org/current/userguide/java_plugin.html#source_sets)：

``` kotlin
plugins {
    kotlin("jvm")
    id("org.jetbrains.compose")
}
val customSourceSet = sourceSets.create("customSourceSet")
compose.desktop {
    application {
        from(customSourceSet)
    }
}
``` 

使用 Kotlin [JVM 目标](multiplatform-dsl-reference.md#targets)：

``` kotlin
plugins {
    kotlin("multiplatform")
    id("org.jetbrains.compose")
} 
kotlin {
    jvm("customJvmTarget") {}
}
compose.desktop {
    application {
        from(kotlin.targets["customJvmTarget"])
    }
}
```

手动配置

* 使用 `disableDefaultConfiguration` 命令来禁用默认设置。
* 使用 `fromFiles` 来指定需要包含的文件。
* 请指定 `mainJar` 文件属性，使其指向包含主类的 `.jar` 文件。
* 使用 `dependsOn` 为所有插件任务添加依赖关系。
``` kotlin
compose.desktop {
    application {
        disableDefaultConfiguration()
        fromFiles(project.fileTree("libs/") { include("**/*.jar") })
        mainJar.set(project.file("main.jar"))
        dependsOn("mainJarTask")
    }
}
```

## 应用图标 {id="application-icon"}

请按操作系统提供相应格式的应用图标。

* 适用于 macOS 系统的 `.icns` 文件格式
* 适用于 Windows 系统的 `.ico` 文件格式
* 适用于 Linux 系统的 `.png` 格式文件

```kotlin
compose.desktop {
    application {
        nativeDistributions {
            macOS {
                iconFile.set(project.file("icon.icns"))
            }
            windows {
                iconFile.set(project.file("icon.ico"))
            }
            linux {
                iconFile.set(project.file("icon.png"))
            }
        }
    }
}
```

## 平台专属选项 {id="platform-specific-options"}

可以通过相应的 DSL 块来配置平台专属设置：

``` kotlin
compose.desktop {
    application {
        nativeDistributions {
            macOS {
                // Options for macOS
            }
            windows {
                // Options for Windows
            }
            linux {
                // Options for Linux
            }
        }
    }
}
```

下表列出了所有受支持的平台专属选项。**不建议**使用那些未在文档中明确说明的属性。

<table>
    <tr>
        <td>平台</td>
        <td>选项</td>
        <td width="500">描述</td>
    </tr>
    <tr>
        <td rowspan="3">所有平台</td>
        <td><code>iconFile.set(File("PATH_TO_ICON"))</code></td>
        <td>指定平台专属应用图标的路径。详情请参见<a anchor="application-icon">应用图标</a>一节。</td>
    </tr>
    <tr>
        <td><code>packageVersion = "1.0.0"</code></td>
        <td>设置平台专属的包版本。详情请参见<a anchor="package-version">包版本</a>一节。</td>
    </tr>
    <tr>
        <td><code>installationPath = "PATH_TO_INST_DIR"</code></td>
        <td>指定默认安装目录的绝对路径或相对路径。在 Windows 上，还可以设置 <code>dirChooser = true</code>，允许用户在安装时自定义路径。</td>
    </tr>
    <tr>
        <td rowspan="8">Linux</td>
        <td><code>packageName = "custom-package-name"</code></td>
        <td>会覆盖默认的应用名称。</td>
    </tr>
    <tr>
        <td><code>debMaintainer = "maintainer@example.com"</code></td>
        <td>指定了该包的维护者的电子邮件地址。</td>
    </tr>
    <tr>
        <td><code>menuGroup = "my-example-menu-group"</code></td>
        <td>为该应用定义了一个菜单组。</td>
    </tr>
    <tr>
        <td><code>appRelease = "1"</code></td>
        <td>为 rpm 包设置版本号，或为 deb 包设置修订号。</td>
    </tr>
    <tr>
        <td><code>appCategory = "CATEGORY"</code></td>
        <td>指定 RPM 包的 Group 字段或 DEB 包的 Section 字段。</td>
    </tr>
    <tr>
        <td><code>rpmLicenseType = "TYPE_OF_LICENSE"</code></td>
        <td>用于说明该 rpm 包所使用的许可证类型。</td>
    </tr>
    <tr>
        <td><code>debPackageVersion = "DEB_VERSION"</code></td>
        <td>设置 DEB 包的版本。详情请参见<a anchor="package-version">包版本</a>一节。</td>
    </tr>
    <tr>
        <td><code>rpmPackageVersion = "RPM_VERSION"</code></td>
        <td>设置 RPM 包的版本。详情请参见<a anchor="package-version">包版本</a>一节。</td>
    </tr>
    <tr>
        <td rowspan="15">macOS</td>
        <td><code>bundleID</code></td>
        <td>
            指定唯一的应用标识符。仅允许使用字母（<code>A-Z</code>、<code>a-z</code>）、数字（<code>0-9</code>）、连字符（<code>-</code>）和句点（<code>.</code>）。建议采用反向 DNS 命名法，例如 <code>com.mycompany.myapp</code>。
        </td>
    </tr>
    <tr>
        <td><code>packageName</code></td>
        <td>应用名称。</td>
    </tr>
    <tr>
        <td><code>dockName</code></td>
        <td>
            应用在菜单栏、“关于&lt;应用&gt;”菜单项以及程序坞中显示的名称。默认为 <code>packageName</code>。
        </td>
    </tr>
    <tr>
        <td><code>minimumSystemVersion</code></td>
        <td>
            运行应用所需的最低 macOS 版本。详情请参见
            <a href="https://developer.apple.com/documentation/bundleresources/information_property_list/lsminimumsystemversion">
                <code>LSMinimumSystemVersion</code></a>。
        </td>
    </tr>
    <tr>
        <td><code>signing</code>, <code>notarization</code>, <code>provisioningProfile</code>, <code>runtimeProvisioningProfile</code></td>
        <td>
            请参见
            <a href="https://github.com/JetBrains/compose-multiplatform/tree/master/tutorials/Signing_and_notarization_on_macOS">
               在 macOS 上签名和公证</a>教程。
        </td>
    </tr>
    <tr>
        <td><code>appStore = true</code></td>
        <td>指定是否为 Apple App Store 构建应用并签名。至少需要 JDK 17。</td>
    </tr>
    <tr>
        <td><code>appCategory</code></td>
        <td>
            应用在 Apple App Store 中的类别。为 App Store 构建时，默认值为 <code>public.app-category.utilities</code>，其他情况下为 <code>Unknown</code>。有效类别列表请参见
            <a href="https://developer.apple.com/documentation/bundleresources/information_property_list/lsapplicationcategorytype">
                <code>LSApplicationCategoryType</code>
            </a>。
        </td>
    </tr>
    <tr>
        <td><code>entitlementsFile.set(File("PATH_ENT"))</code></td>
        <td>
            指定应用签名所用的授权文件路径。使用自定义文件时，请确保其中包含 Java 应用所需的授权。为 App Store 构建时使用的默认文件见
            <a href="https://github.com/openjdk/jdk/blob/master/src/jdk.jpackage/macosx/classes/jdk/jpackage/internal/resources/sandbox.plist">
                sandbox.plist</a>。该文件可能因 JDK 版本而异。
            如果未指定文件，插件将使用 <code>jpackage</code> 提供的默认授权。详情请参见
            <a href="https://github.com/JetBrains/compose-multiplatform/tree/master/tutorials/Signing_and_notarization_on_macOS">
               在 macOS 上签名和公证</a>教程。
        </td>
    </tr>
    <tr>
        <td><code>runtimeEntitlementsFile.set(File("PATH_R_ENT"))</code></td>
        <td>
            指定 JVM 运行时签名所用的授权文件路径。使用自定义文件时，请确保其中包含 Java 应用所需的授权。为 App Store 构建时使用的默认文件见
            <a href="https://github.com/openjdk/jdk/blob/master/src/jdk.jpackage/macosx/classes/jdk/jpackage/internal/resources/sandbox.plist">
                sandbox.plist</a>。该文件可能因 JDK 版本而异。
            如果未指定文件，插件将使用 <code>jpackage</code> 提供的默认授权。详情请参见
            <a href="https://github.com/JetBrains/compose-multiplatform/tree/master/tutorials/Signing_and_notarization_on_macOS">
               在 macOS 上签名和公证</a>教程。
        </td>
    </tr>
    <tr>
        <td><code>dmgPackageVersion = "DMG_VERSION"</code></td>
        <td>
            设置 DMG 包版本。详情请参见<a anchor="package-version">包版本</a>一节。
        </td>
    </tr>
    <tr>
        <td><code>pkgPackageVersion = "PKG_VERSION"</code></td>
        <td>
            设置 PKG 包版本。详情请参见<a anchor="package-version">包版本</a>一节。
        </td>
    </tr>
    <tr>
        <td><code>packageBuildVersion = "DMG_VERSION"</code></td>
        <td>
            设置包的构建版本。详情请参见<a anchor="package-version">包版本</a>一节。
        </td>
    </tr>
    <tr>
        <td><code>dmgPackageBuildVersion = "DMG_VERSION"</code></td>
        <td>
            设置 DMG 包的构建版本。详情请参见<a anchor="package-version">包版本</a>一节。
        </td>
    </tr>
    <tr>
        <td><code>pkgPackageBuildVersion = "PKG_VERSION"</code></td>
        <td>
            设置 PKG 包的构建版本。详情请参见<a anchor="package-version">包版本</a>一节。
        </td>
    </tr>
    <tr>
        <td><code>infoPlist</code></td>
        <td>请参见<a anchor="information-property-list-on-macos">macOS 上的 <code>Info.plist</code></a> 一节。</td>
    </tr>
        <tr>
            <td rowspan="7">Windows</td>
            <td><code>console = true</code></td>
            <td>为该应用添加了一个控制台启动器。</td>
        </tr>
        <tr>
            <td><code>dirChooser = true</code></td>
            <td>允许在安装过程中自定义安装路径。</td>
        </tr>
        <tr>
            <td><code>perUserInstall = true</code></td>
            <td>允许仅为当前用户安装应用。</td>
        </tr>
        <tr>
            <td><code>menuGroup = "start-menu-group"</code></td>
            <td>将该应用添加到指定的“开始”菜单组中。</td>
        </tr>
        <tr>
            <td><code>upgradeUuid = "UUID"</code></td>
            <td>指定用于应用升级的唯一标识符。安装程序通过该标识符识别已有应用并将其更新到新版本。同一应用的各版本必须使用相同的标识符。详情请参见<a href="https://wixtoolset.org/documentation/manual/v3/howtos/general/generate_guids.html">生成 GUID</a>。</td>
        </tr>
        <tr>
            <td><code>msiPackageVersion = "MSI_VERSION"</code></td>
            <td>设置 MSI 包版本。详情请参见<a anchor="package-version">包版本</a>一节。</td>
        </tr>
        <tr>
            <td><code>exePackageVersion = "EXE_VERSION"</code></td>
            <td>设置 EXE 包版本。详情请参见<a anchor="package-version">包版本</a>一节。</td>
        </tr>
</table>

## macOS 专属配置 {id="macos-specific-configuration"}

### 在 macOS 上签名和公证 {id="signing-and-notarization-on-macos"}

现代版本的 macOS 不允许用户运行从互联网上下载的未签名应用。如果你尝试运行这样的应用，会遇到以下错误提示：“YourApp 已损坏，无法打开。你应该先取出该磁盘镜像文件。”

有关如何为应用签名并进行公证，请参见[教程](https://github.com/JetBrains/compose-multiplatform/blob/master/tutorials/Signing_and_notarization_on_macOS/README.md)。

### macOS 上的信息属性列表 {id="information-property-list-on-macos"}

如果需要指定 DSL 尚未支持的 `Info.plist` 键值对，可以提供原始 XML 片段。插件会将这段 XML 追加到应用的 `Info.plist` 文件中。

#### 示例：深层链接 {id="example-deep-linking"}

1. 在 `build.gradle.kts` 文件中定义一个自定义的 URL 方案：

    ``` kotlin
    compose.desktop {
      application {
          mainClass = "MainKt"
          nativeDistributions {
              targetFormats(TargetFormat.Dmg)
              packageName = "Deep Linking Example App"
              macOS {
                  bundleID = "org.jetbrains.compose.examples.deeplinking"
                  infoPlist {
                      extraKeysRawXml = macExtraPlistKeys
                  }
              }
          }
      }
    }
    
    val macExtraPlistKeys: String
      get() = """
        <key>CFBundleURLTypes</key>
        <array>
          <dict>
            <key>CFBundleURLName</key>
            <string>Example deep link</string>
            <key>CFBundleURLSchemes</key>
            <array>
              <string>compose</string>
            </array>
          </dict>
        </array>
      """
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="infoPlist { extraKeysRawXml = macExtraPlistKeys"}

2. 在 `src/main/main.kt` 文件中，使用 `java.awt.Desktop` 类来设置 URI 处理程序：

    ``` kotlin 
    import androidx.compose.material.MaterialTheme
    import androidx.compose.material.Text
    import androidx.compose.runtime.getValue
    import androidx.compose.runtime.mutableStateOf
    import androidx.compose.runtime.setValue
    import androidx.compose.ui.window.singleWindowApplication
    import java.awt.Desktop
    
    fun main() {
      var text by mutableStateOf("Hello, World!")
    
      try {
          Desktop.getDesktop().setOpenURIHandler { event ->
              text = "Open URI: " + event.uri
          }
      } catch (e: UnsupportedOperationException) {
          println("setOpenURIHandler is unsupported")
      }
    
      singleWindowApplication {
          MaterialTheme {
              Text(text)
          }
      }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="Desktop.getDesktop().setOpenURIHandler { event ->"}

3. 执行 `runDistributable` 任务：`./gradlew runDistributable`。

现在，浏览器可以将 `compose://foo/bar` 等链接重定向到应用。

## 代码压缩与混淆 {id="minification-and-obfuscation"}

Compose Multiplatform Gradle 插件内置了对[ProGuard](https://www.guardsquare.com/proguard)的支持。ProGuard 是一款用于代码压缩和混淆的[开源工具](https://github.com/Guardsquare/proguard)。

对于每个不使用 ProGuard 的*默认*打包任务，Gradle 插件都提供一个使用 ProGuard 的对应*发布版*打包任务。

<table>
  <tr>
    <td width="400">Gradle 任务</td>
    <td>描述</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>createDistributable</code></p>
        <p>发布版任务：<code>createReleaseDistributable</code></p>
    </td>
    <td>创建一个包含了 JDK 及各种资源的应用镜像文件。</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>runDistributable</code></p>
        <p>发布版任务：<code>runReleaseDistributable</code></p>
    </td>
    <td>运行包含 JDK 及各类资源的应用镜像。</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>run</code></p>
        <p>发布版任务：<code>runRelease</code></p>
    </td>
    <td>使用 Gradle 所用的 JDK 运行未打包的应用 <code>.jar</code> 文件。</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>package&lt;FORMAT_NAME&gt;</code></p>
        <p>发布版任务：<code>packageRelease&lt;FORMAT_NAME&gt;</code></p>
    </td>
    <td>将应用镜像打包为 <code>&lt;FORMAT_NAME&gt;</code> 格式的文件。</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>packageDistributionForCurrentOS</code></p>
        <p>发布版任务：<code>packageReleaseDistributionForCurrentOS</code></p>
    </td>
    <td>将应用镜像打包成与当前操作系统兼容的格式。</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>packageUberJarForCurrentOS</code></p>
        <p>发布版任务：<code>packageReleaseUberJarForCurrentOS</code></p>
    </td>
    <td>将应用镜像及所有依赖项打包为单个 `.jar` 文件。</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>notarize&lt;FORMAT_NAME&gt;</code></p>
        <p>发布版任务：<code>notarizeRelease&lt;FORMAT_NAME&gt;</code></p>
    </td>
    <td>上传 <code>&lt;FORMAT_NAME&gt;</code> 格式的应用镜像以进行公证（仅适用于 macOS）。</td>
  </tr>
  <tr>
    <td>
        <p>默认任务：<code>checkNotarizationStatus</code></p>
        <p>发布版任务：<code>checkReleaseNotarizationStatus</code></p>
    </td>
    <td>用于检查公证操作是否成功（仅适用于 macOS 系统）。</td>
  </tr>
</table>

默认配置会启用几条预定义的 ProGuard 规则：

* 压缩应用镜像，移除未使用的类。
* `compose.desktop.application.mainClass` 被用作入口点。
* 添加几条 `keep` 规则，确保 Compose 运行时正常工作。

通常无需额外配置即可生成压缩后的应用。但 ProGuard 可能无法从字节码中检测到某些用法，例如通过反射访问类。如果某个问题仅在 ProGuard 处理之后出现，可能需要添加自定义规则。

在 `buildTypes.release.proguard` 块中，可以通过 Gradle DSL 配置以下 ProGuard 选项。

* `configurationFiles` 用于指定自定义的 ProGuard 配置文件。
    ```kotlin
    compose.desktop {
        application {
            buildTypes.release.proguard {
                configurationFiles.from(project.file("compose-desktop.pro"))
            }
        }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title='configurationFiles.from(project.file("compose-desktop.pro"))'}

* `obfuscate` 控制是否启用代码混淆，默认关闭。
    ```kotlin
    compose.desktop {
        application {
            buildTypes.release.proguard {
                obfuscate.set(true)
            }
        }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="obfuscate.set(true)"}

* `optimize` 控制是否启用 ProGuard 优化，默认开启。
    ```kotlin
    compose.desktop {
        application {
            buildTypes.release.proguard {
                optimize.set(false)
            }
        }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="optimize.set(false)"}

* `joinOutputJars` 将所有输出合并为一个 JAR 文件。默认情况下，ProGuard 为每个输入的 `.jar` 文件生成一个独立的 `.jar` 文件。
    ```kotlin
    compose.desktop {
        application {
            buildTypes.release.proguard {
                joinOutputJars.set(true)
            }
        }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="joinOutputJars.set(true)"}

* `version` 用于指定具体的 ProGuard 版本。JDK 25 至少需要 ProGuard 7.8.0，而从 Compose Multiplatform 1.12.0 开始，这一版本也被设置为默认值。如果你使用的是较早版本的 Compose Multiplatform，并且使用 JDK 25 进行构建，那么需要将这个属性明确设置为 `7.8.0`：
    ```kotlin
    compose.desktop {
        application {
            buildTypes.release.proguard {
                version.set("7.8.0")
            }
        }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title='version.set("7.8.0")'}

有关 ProGuard 规则及配置选项的完整列表，请参阅 Guardsquare 发布的[ProGuard 手册](https://www.guardsquare.com/manual/configuration/usage)。

## 下一步 {id="what-s-next"}

浏览[桌面端组件](https://github.com/JetBrains/compose-multiplatform/tree/master/tutorials#desktop)的教程。
