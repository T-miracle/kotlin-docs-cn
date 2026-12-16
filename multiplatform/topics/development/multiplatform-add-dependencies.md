[//]: # (title: 添加多平台库依赖项)

程序通常需要借助一组库才能运行。Kotlin Multiplatform 项目可以依赖支持多个目标的多平台库、平台专属库以及其他多平台项目。

如果你开发过 Android 应用，就会发现为多平台项目添加依赖项与为普通 Android 项目添加 Gradle 依赖项的过程很相似。主要区别在于，多平台项目需要为特定源码集声明依赖项，作用范围不一定涵盖整个模块。

本页面介绍了在多平台项目中管理依赖关系的整体方法。如需了解特定平台的详细信息，请参阅[](multiplatform-android-dependencies.md)和[](multiplatform-ios-dependencies.md)。

## 依赖项类型 {id="dependency-types"}

Kotlin Multiplatform 项目支持两种依赖项：

* _多平台依赖项_。这类库支持多个目标，可以在共享源码集中使用。

  许多现代 Android 库已经支持多平台，例如 [Koin](https://insert-koin.io/)、[Coil](https://coil-kt.github.io/coil/) 和 [SQLDelight](https://sqldelight.github.io/sqldelight/latest/)。
  
  你可以在 [klibs.io](https://klibs.io/) 上查找更多已发布的 Kotlin Multiplatform 库。

* _原生依赖项_。这类库来自各平台的生态系统。原生项目通常使用各自平台的工具来管理这些库，例如 Android 项目使用 Gradle，iOS 项目使用 Swift Package Manager。

  开发多平台项目模块时，通常仍需通过原生依赖项访问安全存储、系统调用等平台 API。请在构建脚本中为相应的源码集（如 `androidMain` 和 `iosMain`）配置原生依赖项。

这两类依赖项都可以来自本地或外部仓库。

## Gradle 版本目录 {id="gradle-version-catalogs"}

在使用 Gradle 时，我们建议使用[版本目录](https://docs.gradle.org/current/userguide/version_catalogs.html)来管理依赖关系。

版本目录可以集中定义构件名称和版本号，供构建脚本引用。

例如，这是一个基本的目录文件：

```toml
# libs.versions.toml, a default catalog file
[versions]
my-library = "1.0"

[libraries]
my-library = {module = "com.example:my-library", version.ref = "my-library"}
```

下面是一个使用该目录来添加依赖项的示例：

```kotlin
// build.gradle.kts
dependencies {
    // 'libs' is the first part of the catalog file name
    // 'my.library' is the name of the artifact without
    // the namespace and dots instead of dashes
    implementation(libs.my.library)
}
```

## Kotlin 核心库依赖项 {id="dependencies-on-core-kotlin-libraries"}

### 标准库 {id="standard-library"}

Kotlin Multiplatform 项目的每个源码集都会自动依赖 Kotlin 标准库（`kotlin-stdlib`）。标准库的版本与项目使用的 [Kotlin Multiplatform Gradle 插件](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#id-and-version)版本一致。

Gradle 会为平台专属源码集自动选择相应平台的标准库，并为其他目标添加通用标准库。对于基于 JVM 的目标，Kotlin Gradle 插件会根据 Gradle 构建脚本中的 `compilerOptions.jvmTarget` [编译选项](https://kotlinlang.org/docs/gradle-compiler-options.html)选择合适的 JVM 标准库。

了解如何[更改默认的 `kotlin-stdlib` 依赖项解析方式](https://kotlinlang.org/docs/gradle-configure-project.html#dependency-on-the-standard-library)。

### 测试库 {id="testing-libraries"}

你可以使用 [`kotlin.test` API](https://kotlinlang.org/api/latest/kotlin.test/) 编写多平台测试。由于它是多平台库，只需为 `commonTest` 源码集声明一次依赖项，即可将测试依赖项添加到所有测试源码集：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        // Makes kotlin.test classes available in all test source sets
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
    //...
    sourceSets {
        // Makes kotlin.test classes available in all test source sets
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

### `kotlinx` 库 {id="kotlinx-libraries"}

`kotlinx` 系列多平台库由 JetBrains 的 Kotlin 核心团队维护，典型示例包括 [kotlinx.serialization](https://github.com/kotlin/kotlinx.serialization) 和 [kotlinx.coroutines](https://github.com/Kotlin/kotlinx.coroutines)。

与其他多平台库一样，只需在相应源码集中引用所需的构件即可添加依赖项。

> 某些 `kotlinx` 库的配置较为复杂，尤其是在面向 Web 目标时。具体步骤请参阅相应库的文档。
{style="note"}

## Kotlin Multiplatform 库依赖项 {id="dependencies-on-kotlin-multiplatform-libraries"}


你可以将通过 Kotlin Multiplatform 开发的库（如 [SQLDelight](https://github.com/cashapp/sqldelight)）添加为依赖项。库作者通常会提供将库添加到项目中的说明。

<a as="button" href="https://klibs.io/" mode="classic" icon="arrow-right" icon-position="right">在 klibs.io 上查找 Kotlin Multiplatform 库</a>

### Gradle 版本目录示例 {id="sample-gradle-version-catalog"}

使用 Gradle 时，建议通过[版本目录](#gradle-version-catalogs)管理依赖项。以下版本目录定义了后续示例用到的所有库：

```toml
[versions]
ktor = "%ktorVersion%"
kotlinx-coroutines = "%coroutinesVersion%"
sqlDelight = "%sqlDelightVersion%"

[libraries]
ktor-clientCore = { module = "io.ktor:ktor-client-core", version.ref = "%ktorVersion%" }
kotlinx-coroutinesCore = { module = "org.jetbrains.kotlinx:kotlinx-coroutines-core", version.ref = "%coroutinesVersion%" }
sqldelight-nativeDriver = { module = "com.squareup.sqldelight:native-driver", version.ref = "%sqlDelightVersion%" }
```

### 供所有源码集共享的库 {id="library-shared-for-all-source-sets"}

如果希望所有源码集都能使用某个库，或者需要在共享代码中使用它，只需将其添加到通用源码集。Kotlin Multiplatform Gradle 插件会自动为已声明的其他源码集选择相应的平台专属构件。

> 通用源码集不能依赖于平台专属构件：通用代码需要为每一个声明的目标进行编译。
>
{style="warning"}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        commonMain.dependencies {
            implementation(libs.ktor.clientCore)
        }
        androidMain.dependencies {
            // The dependency on a platform-specific part of ktor-client
            // is resolved at build time
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    //...
    sourceSets {
        commonMain {
            dependencies {
                implementation(libs.ktor.clientCore)
            }
        }
        androidMain {
            dependencies {
              // The dependency on a platform-specific part of ktor-client
              // is resolved at build time
            }
        }
    }
}
```

</tab>
</tabs>

> 你也可以在顶层 `dependencies {}` 块中配置通用库。请参阅[在顶层配置依赖项](multiplatform-dsl-reference.md#configure-dependencies-at-the-top-level)。
> 
{style="tip"}

### 在特定源码集中使用的库 {id="libraries-to-be-used-in-specific-source-sets"}

如果只想在特定源码集中使用某个多平台库，直接将它添加到这些源码集即可。这样，该库的声明就只在这些源码集中可见。

此时仍应使用库的通用名称，由 Kotlin Multiplatform Gradle 插件自动解析到相应平台的构件。具体名称通常可以在库文档中找到。

下面是一个例子，其中在针对特定平台的 SQLDelight 配置中使用了 `native-driver`，而不是 `native-driver-iosx64`：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        commonMain.dependencies {
            // kotlinx.coroutines is available in all source sets
            implementation(libs.kotlinx.coroutinesCore)
        }
        androidMain.dependencies {
            // Place for Android-specific dependencies
        }
        iosMain.dependencies {
            // SQLDelight is available in the iOS source set,
            // but not in the Android or common source sets
            implementation(libs.sqldelight.nativeDriver)
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    //...
    sourceSets {
        commonMain {
            dependencies {
                // kotlinx.coroutines is available in all source sets
                implementation(libs.kotlinx.coroutinesCore)
            }
        }
        androidMain {
            dependencies {
                // Place for Android-specific dependencies
            }
        }
        iosMain {
            dependencies {
                // SQLDelight is available in the iOS source set,
                // but not in the Android or common source sets
                implementation(sqldelight.nativeDriver)
            }
        }
    }
}
```

</tab>
</tabs>

## 依赖其他多平台项目 {id="dependency-on-another-multiplatform-project"}

要让一个多平台项目依赖另一个项目，请在需要使用它的源码集中添加相应的 Gradle 项目依赖项。要让所有源码集都能使用该项目，请将依赖项添加到通用源码集。编译器会自动为其他源码集选择相应的平台专属构件。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        commonMain.dependencies {
            implementation(project(":some-other-multiplatform-module"))
        }
        androidMain.dependencies {
            // Platform-specific declarations of :some-other-multiplatform-module
            // will be resolved automatically
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    //...
    sourceSets {
        commonMain {
            dependencies {
                implementation project(':some-other-multiplatform-module')
            }
        }
        androidMain {
            dependencies {
                // Platform-specific declarations of :some-other-multiplatform-module
                // will be resolved automatically
            }
        }
    }
}
```

</tab>
</tabs>


## 下一步 {id="what-s-next"}

如需进一步了解如何为多平台项目添加依赖项，请参阅：

* [添加 Android 相关依赖项](multiplatform-android-dependencies.md)
* [添加 iOS 依赖项](multiplatform-ios-dependencies.md)
* [示例项目中使用的 Android 和 iOS 库](multiplatform-samples.md)

## 寻求帮助 {id="get-help"}

* **Kotlin Slack 社区**。获取[邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)并加入 [#multiplatform](https://kotlinlang.slack.com/archives/C3PQML5NU) 频道。
* **Kotlin 问题跟踪器**。[提交新问题](https://youtrack.jetbrains.com/newIssue?project=KT)。
