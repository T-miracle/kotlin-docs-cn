[//]: # (title: 配置多平台库的发布方式)

你可以将多平台库发布到以下位置：

* [本地 Maven 仓库](#publishing-to-a-local-maven-repository)
* Maven Central 仓库。请参阅[发布教程](multiplatform-publish-libraries-to-maven.md)，了解如何设置账号凭据、自定义库元数据和配置发布插件。
* GitHub 仓库。详情请参阅 [GitHub Packages 文档](https://docs.github.com/en/packages)。

## 发布到本地 Maven 仓库 {id="publishing-to-a-local-maven-repository"}

你可以使用 Gradle 的 `maven-publish` 插件将多平台库发布到本地 Maven 仓库：

1. 在 `shared/build.gradle.kts` 文件中添加 [`maven-publish` Gradle 插件](https://docs.gradle.org/current/userguide/publishing_maven.html)。
2. 指定库的组名、版本以及要发布到的[仓库](https://docs.gradle.org/current/userguide/publishing_maven.html#publishing_maven:repositories)的地址：

   ```kotlin
   plugins {
       // ...
       id("maven-publish")
   }

   group = "com.example"
   version = "1.0"

   publishing {
       repositories {
           maven {
               //...
           }
       }
   }
   ```

与 `maven-publish` 配合使用时，Kotlin 插件会为当前主机上可以构建的每个目标自动创建发布项。Android 目标除外，发布时需要[额外配置](#publish-an-android-library)。

## 发布项的结构 {id="structure-of-publications"}

Kotlin Multiplatform 库包含多个 Maven 发布项，每个目标对应一个发布项。此外，还有一个名为 `kotlinMultiplatform` 的顶层发布项，代表整个库。

将根发布项作为[依赖项](multiplatform-add-dependencies.md)添加到通用源码集后，构建系统会自动将它解析为相应的平台专属构件。

### 目标专属发布项和根发布项 {id="target-specific-and-root-publications"}

Kotlin Multiplatform Gradle 插件会为每个目标分别配置发布项。请看以下项目配置：

```kotlin
// projectName = "lib"
group = "test"
version = "1.0"

kotlin {
    jvm()
    iosArm64()
}
```

这种配置会生成以下 Maven 发布项：

**目标专属发布项**

* `jvm` 目标：`test:lib-jvm:1.0`
* `iosArm64` 目标：`test:lib-iosarm64:1.0`

每个目标专属发布项都可以独立发布。例如，运行 `publishJvmPublicationTo<MavenRepositoryName>` 时，只会发布 JVM 模块。

**根发布项**

`kotlinMultiplatform` 根发布项的坐标为 `test:lib:1.0`。

根发布项是整个库的入口，引用所有目标专属构件。它包含元数据构件，其中记录了各平台构件的预期 URL 和坐标，以便正确解析依赖项。

* Maven Central 等仓库要求根模块包含一个不带分类器的 JAR 构件，例如 `kotlinMultiplatform-1.0.jar`。Kotlin Multiplatform 插件会自动生成包含所需元数据的构件，因此你无需向库的根模块添加空构件。

  > 了解如何使用 [Gradle](multiplatform-configure-compilations.md#compilation-for-jvm) 或 [Maven](https://kotlinlang.org/docs/maven-compile-package.html#create-jar-files) 构建系统生成 JAR 构件。
  >
  {style="tip"}

* 某些仓库还要求 `kotlinMultiplatform` 发布项包含源码构件和文档构件。此时，请在发布项配置中使用 [`artifact()`](https://docs.gradle.org/current/javadoc/org/gradle/api/publish/maven/MavenPublication.html#artifact-java.lang.Object-) 函数。

### 发布完整的库 {id="publishing-a-complete-library"}

要一次性发布所有必要的构件，请使用 `publishAllPublicationsTo<MavenRepositoryName>` 聚合任务。例如：

```bash
./gradlew publishAllPublicationsToGithubPackagesRepository
```

发布到本地 Maven 仓库时，可以使用专用任务：

```bash
./gradlew publishToMavenLocal
```

这些任务会将所有目标专属发布项与根发布项一并发布，确保依赖解析时能找到完整的库。

也可以分别执行发布任务。首先运行根发布项的发布任务：

```bash
./gradlew publishKotlinMultiplatformPublicationToMavenLocal
```

此任务会发布一个 `*.module` 文件，其中包含各目标专属发布项的信息，但不会发布目标专属构件本身。要完成发布，还需要逐个发布各目标专属发布项：

```bash
./gradlew publish<TargetName>PublicationToMavenLocal
```

这样可以确保所有构件均可用，且引用关系正确。

## 发布格式 {id="publication-format"}
<primary-label ref="Experimental"/>

默认情况下，Kotlin Multiplatform 为各个平台分别生成构件。除了 JVM 和 Android 构件外，你也可以将各平台的构件合并成一个 `.kar` 归档文件发布。`.kar` 文件是经过 XZ 压缩的 ZIP 文件。

这种格式可以减少发布文件的数量并缩小其体积，帮助库满足 [Maven Central 对发布大小的限制](https://central.sonatype.org/publish/maven-central-publishing-limits/)。添加目标不再产生额外的文件，因此最终发布的文件甚至可能比以前仅为一个目标发布的文件更小。

要为特定模块启用 `.kar` 发布格式，请在该模块的构建脚本中进行配置：

```kotlin
kotlin {
    publishing {
        publicationFormat.set(KotlinPublicationFormat.KOTLIN_ARCHIVE)
    }
}
```

要为项目中的所有模块启用此功能，请在 `gradle.properties` 文件中添加以下配置：

```properties
kotlin.publicationFormat=KOTLIN_ARCHIVE
```

> 以 `.kar` 格式发布仍处于[实验阶段](supported-platforms.md#compose-multiplatform-ui-framework-stability-levels)，但所有项目都已经可以使用这种格式的构件。
>
{style="note"}

## 主机要求 {id="host-requirements"}

Kotlin/Native 支持交叉编译，因此可以在任意主机上生成所需的 `.klib` 构件。不过，仍需注意以下限制。

### 为 Apple 目标编译 {id="compilation-for-apple-targets"}

你可以在任意主机上为面向 Apple 平台的项目生成构件。不过，以下情况仍需要 Mac：

* 库或其依赖的模块包含 [cinterop 依赖项](https://kotlinlang.org/docs/native-c-interop.html)。
* 项目配置了 [CocoaPods 集成](multiplatform-cocoapods-overview.md)。
* 需要为 Apple 目标构建或测试[最终二进制文件](multiplatform-build-native-binaries.md)。

### 避免重复发布 {id="duplicating-publications"}

为避免仓库中出现重复构件，请从同一台主机发布所有构件。例如，Maven Central 明确禁止重复发布构件，重复发布会导致发布失败。

## 发布 Android 库 {id="publish-an-android-library"}

发布 Android 库需要额外配置。默认情况下，不会发布任何 Android 库构件。

> 本节假设你使用的是 Android Gradle 库插件。要了解如何配置该插件，或如何从旧版 `com.android.library` 插件迁移，请参阅 Android 文档中的[配置 Android Gradle 库插件](https://developer.android.com/kotlin/multiplatform/plugin#migrate)。
> 
{style="note"}

要发布这些构件，请在 `shared/build.gradle.kts` 文件中添加 `androidLibrary {}` 块，并使用 KMP DSL 配置发布项。例如：

```kotlin
kotlin {
    androidLibrary {
        namespace = "org.example.library"
        compileSdk = libs.versions.android.compileSdk.get().toInt()
        minSdk = libs.versions.android.minSdk.get().toInt()

        // Enables Java compilation support.
        // This improves build times when Java compilation is not needed
        withJava()

        compilations.configureEach {
            compilerOptions.configure {
                jvmTarget.set(
                    JvmTarget.JVM_11
                )
            }
        }
    }
}
```

请注意，Android Gradle 库插件不支持产品风味（product flavor）和构建变体，因而配置更简单。但创建测试源码集和相关配置时，需要手动启用相应选项。例如：

```kotlin
kotlin {
    androidLibrary {
        // ...

        // Opt in to enable and configure host-side (unit) tests
        withHostTestBuilder {}.configure {}

        // Opt in to enable device tests, specifying the source set name
        withDeviceTestBuilder {
            sourceSetTreeName = "test"
        }

        // ...
    }
}
```

以前，通过 GitHub Actions 运行测试时，需要分别指定调试版和发布版：

```yaml
- target: testDebugUnitTest
  os: ubuntu-latest
- target: testReleaseUnitTest
  os: ubuntu-latest
```

使用 Android Gradle 库插件时，只需指定名称中包含相应源码集名称的目标：

```yaml
- target: testAndroidHostTest
  os: ubuntu-latest
```

## 禁用源码发布 {id="disable-sources-publication"}

默认情况下，Kotlin Multiplatform Gradle 插件会为所有指定的目标发布源码。你可以在 `shared/build.gradle.kts` 文件中使用 `withSourcesJar()` API 控制是否发布源码：

* 对所有目标禁用源码发布：

  ```kotlin
  kotlin {
      withSourcesJar(publish = false)

      jvm()
      linuxX64()
  }
  ```

* 仅对指定目标禁用源码发布：

  ```kotlin
  kotlin {
       // Disable sources publication only for JVM:
      jvm {
          withSourcesJar(publish = false)
      }
      linuxX64()
  }
  ```

* 对指定目标以外的所有目标禁用源码发布：

  ```kotlin
  kotlin {
      // Disable sources publication for all targets except for JVM:
      withSourcesJar(publish = false)

      jvm {
          withSourcesJar(publish = true)
      }
      linuxX64()
  }
  ```

## 推广你的库 {id="promote-your-library"}

你的库可以收录到 [JetBrains 的 Kotlin Multiplatform 库目录](https://klibs.io/)中，用户可以在这里按目标平台查找 Kotlin Multiplatform 库。

符合条件的库会被自动收录。要了解如何确保自己的库出现在目录中，请参阅[常见问题解答](https://klibs.io/faq)。

## 下一步 {id="what-s-next"}

* [了解如何将你的 Kotlin Multiplatform 库发布到 Maven Central 仓库](multiplatform-publish-libraries-to-maven.md)
* [阅读库作者指南，了解为 Kotlin Multiplatform 设计库的最佳实践和建议](https://kotlinlang.org/docs/api-guidelines-build-for-multiplatform.html)
