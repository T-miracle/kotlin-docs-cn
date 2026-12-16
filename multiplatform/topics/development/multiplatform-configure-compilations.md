[//]: # (title: 配置编译单元)

Kotlin Multiplatform 项目使用编译单元生成构件。每个目标可以有一个或多个编译单元，分别用于生产代码、测试代码等。

默认情况下，各目标的编译单元如下：

* 每个 JVM、JS 和原生目标都有 `main` 和 `test` 两个编译单元。
* 对于 Android 目标，每个 [Android 构建变体](https://developer.android.com/build/build-variants)都对应一个[编译单元](#compilation-for-android)。

![编译单元](compilations.svg)

如果除了生产代码和单元测试，还需要编译集成测试或性能测试等代码，可以[创建自定义编译单元](#create-a-custom-compilation)。

你可以在以下范围配置构件的生成方式：

* 项目中的[所有编译单元](#configure-all-compilations)。
* [某个目标的所有编译单元](#configure-compilations-for-one-target)，因为一个目标可以有多个编译单元。
* [单个编译单元](#configure-one-compilation)。

请参阅适用于所有目标或特定目标的[编译参数列表](multiplatform-dsl-reference.md#compilation-parameters)和[编译器选项](https://kotlinlang.org/docs/gradle-compiler-options.html)。

## 配置所有编译单元 {id="configure-all-compilations"}

以下示例为所有目标配置一个通用的编译器选项：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    compilerOptions {
        allWarningsAsErrors.set(true)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    compilerOptions {
        allWarningsAsErrors = true
    }
}
```

</tab>
</tabs>

## 配置某个目标的编译单元 {id="configure-compilations-for-one-target"}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        compilerOptions {
            jvmTarget.set(JvmTarget.JVM_1_8)
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvm {
        compilerOptions {
            jvmTarget = JvmTarget.JVM_1_8
        }
    }
}
```

</tab>
</tabs>

## 配置单个编译单元 {id="configure-one-compilation"}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        val main by compilations.getting {
            compileTaskProvider.configure {
                compilerOptions {
                    jvmTarget.set(JvmTarget.JVM_1_8)
                }
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvm {
        compilations.main {
            compileTaskProvider.configure {
                compilerOptions {
                    jvmTarget = JvmTarget.JVM_1_8
                }
            }
        }
    }
}
```

</tab>
</tabs>

## 创建自定义编译单元 {id="create-a-custom-compilation"}

除了生产代码和单元测试之外，如果还需要编译其他代码（例如集成测试或性能测试），可以创建自定义编译单元。

自定义编译单元的所有依赖项都需要手动配置。默认情况下，它的源码集不依赖 `commonMain` 和 `commonTest`。
 
例如，要为 `jvm` 目标的集成测试创建自定义编译单元，请在 `integrationTest` 与 `main` 编译单元之间建立 [`associateWith`](https://kotlinlang.org/docs/gradle-configure-project.html#associate-compiler-tasks) 关系：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        compilations {
            val main by getting
            val integrationTest by creating {
                // Import main and its classpath as dependencies and establish internal visibility
                associateWith(main)
                defaultSourceSet {
                    dependencies {
                        implementation(kotlin("test-junit"))
                        /* ... */
                    }
                }
            }

            // Create a test task to run the tests produced by this compilation:
            testRuns.create("integration") {
                // Configure the test task
                setExecutionSourceFrom(integrationTest)
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvm {
        compilations.create('integrationTest') {
            def main = compilations.main
            // Import main and its classpath as dependencies and establish internal visibility
            associateWith(main)
            defaultSourceSet {
                dependencies {
                    implementation kotlin('test-junit')
                    /* ... */
                }
            }
        }

        // Create a test task to run the tests produced by this compilation
        testRuns.create('integration') {
            // Configure the test task
            setExecutionSourceFrom(compilations.integrationTest)
        }
    }
}
```

</tab>
</tabs>

关联编译单元后，就可以将主编译单元的输出作为依赖项添加到其他编译单元中，使后者可以访问主编译单元中具有 `internal` 可见性的声明。

有些场景也需要自定义编译单元。例如，你可能希望在最终构件中合并针对不同 JVM 版本的编译结果，或是将已在 Gradle 中配置好源码集的项目转换为多平台项目。

> 要为 [`android`](#compilation-for-android) 创建自定义编译单元，请通过 [Android Gradle 插件](https://developer.android.com/build/build-variants)配置相应的构建变体。
> 
{style="tip"}

## JVM 编译单元 {id="compilation-for-jvm"}

在 Kotlin Multiplatform 项目中声明 `jvm` 目标时，Kotlin Multiplatform Gradle 插件会自动创建 Java 源码集，并将其纳入 JVM 目标的编译单元。

通用源码集不能包含 Java 资源，因此请将这些资源放在多平台项目中相应的子目录下。例如：

![Java 源文件](java-source-paths.png){width=200}

目前，Kotlin Multiplatform Gradle 插件替代了部分原本由 Java 插件配置的任务：

* JAR 构件：使用以目标名称命名的专属任务替代标准的 `jar` 任务。例如，`jvm()` 目标使用 `jvmJar` 任务，`jvm("desktop")` 目标使用 `desktopJar` 任务。
* 测试任务：使用以目标名称命名的专属任务替代标准的 `test` 任务，例如 `jvmTest`。
* 资源处理：由相应的编译任务直接处理资源，取代 `*ProcessResources` 任务。

声明目标后，插件会自动创建这些任务。如有需要，你也可以手动定义并配置 JAR 任务：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// Shared module's `build.gradle.kts` file
plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
}

kotlin {
    // Specify the JVM target
    jvm {
        // Add the task for JAR generation
        tasks.named<Jar>(artifactsTaskName).configure {
            // Configure the task
        }
    }

    sourceSets {
        jvmMain {
            dependencies {
                // Add JVM-specific dependencies
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// Shared module's `build.gradle` file
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
}

kotlin {
    // Specify the JVM target
    jvm {
        // Add the task for JAR generation
        tasks.named<Jar>(artifactsTaskName).configure {
            // Configure the task
        }
    }

    sourceSets {
        jvmMain {
            dependencies {
                // Add JVM-specific dependencies
            }
        }
    }
}
```

</tab>
</tabs>

Kotlin Multiplatform Gradle 插件负责发布该目标，因此无需执行 Java 插件专属的发布步骤。

## 配置与原生语言的互操作性 {id="configure-interop-with-native-languages"}

Kotlin 支持[与原生语言互操作](https://kotlinlang.org/docs/native-overview.html)，并提供了按编译单元配置互操作性的 DSL。

| 原生语言 | 支持的平台 | 备注 |
|-----------------------|---------------------------------------------|---------------------------------------------------------------------------|
| C                     | 所有平台                               |                                                                           |
| Objective-C | Apple 平台（macOS、iOS、watchOS、tvOS） | |
| Swift（通过 Objective-C） | Apple 平台（macOS、iOS、watchOS、tvOS） | Kotlin 只能使用带有 `@objc` 特性的 Swift 声明。 |

一个编译单元可以与多个原生库互操作。可以通过[定义文件](https://kotlinlang.org/docs/native-definition-file.html)中的属性或构建文件中的 [`cinterops` 块](multiplatform-dsl-reference.md#cinterops)配置互操作性：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    linuxX64 { // Replace with a target you need.
        compilations.getByName("main") {
            val myInterop by cinterops.creating {
                // Def-file describing the native API.
                // The default path is src/nativeInterop/cinterop/<interop-name>.def
                definitionFile.set(project.file("def-file.def"))
                
                // Package to place the Kotlin API generated.
                packageName("org.sample")
                
                // Options to be passed to compiler by cinterop tool.
                compilerOpts("-Ipath/to/headers")
              
                // Directories to look for headers.
                includeDirs.apply {
                    // Directories for header search (an equivalent of the -I<path> compiler option).
                    allHeaders("path1", "path2")
                    
                    // Additional directories to search headers listed in the 'headerFilter' def-file option.
                    // -headerFilterAdditionalSearchPrefix command line option equivalent.
                    headerFilterOnly("path1", "path2")
                }
                // A shortcut for includeDirs.allHeaders.
                includeDirs("include/directory", "another/directory")
            }
            
            val anotherInterop by cinterops.creating { /* ... */ }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    linuxX64 { // Replace with a target you need.
        compilations.main {
            cinterops {
                myInterop {
                    // Def-file describing the native API.
                    // The default path is src/nativeInterop/cinterop/<interop-name>.def
                    definitionFile = project.file("def-file.def")
                    
                    // Package to place the Kotlin API generated.
                    packageName 'org.sample'
                    
                    // Options to be passed to compiler by cinterop tool.
                    compilerOpts '-Ipath/to/headers'
                    
                    // Directories for header search (an equivalent of the -I<path> compiler option).
                    includeDirs.allHeaders("path1", "path2")
                    
                    // Additional directories to search headers listed in the 'headerFilter' def-file option.
                    // -headerFilterAdditionalSearchPrefix command line option equivalent.
                    includeDirs.headerFilterOnly("path1", "path2")
                    
                    // A shortcut for includeDirs.allHeaders.
                    includeDirs("include/directory", "another/directory")
                }
                
                anotherInterop { /* ... */ }
            }
        }
    }
}
```

</tab>
</tabs>

## Android 编译单元 {id="compilation-for-android"}
 
默认情况下，Android 目标的 Kotlin 编译单元与 [Android 构建变体](https://developer.android.com/build/build-variants)关联。每个构建变体都有一个同名的 Kotlin 编译单元。

对于参与各变体编译的每个 [Android 源码集](https://developer.android.com/build/build-variants#sourcesets)，插件都会创建一个对应的 Kotlin 源码集，其名称以目标名为前缀。例如，对于 `android` 目标，Android 源码集 `debug` 对应的 Kotlin 源码集为 `androidDebug`。插件会将这些 Kotlin 源码集添加到各变体对应的编译单元中。

默认源码集 `commonMain` 会添加到每个生产变体（应用或库）的编译单元中。同样，`commonTest` 会添加到单元测试和插桩测试变体的编译单元中。

你还可以使用 [`kapt`](https://kotlinlang.org/docs/kapt.html) 处理注解。受当前实现限制，必须先创建 Android 目标，再配置 `kapt` 依赖项。请在顶层 `dependencies {}` 块中配置这些依赖项，避免将其放入 Kotlin 源码集的依赖项配置中。

```kotlin
kotlin {
    android { /* ... */ }
}

dependencies {
    kapt("com.my.annotation:processor:1.0.0")
}
```

## 构建源码集层次结构 {id="compilation-of-the-source-set-hierarchy"}

Kotlin 可以根据 `dependsOn` 关系构建[源码集层次结构](multiplatform-share-on-platforms.md#share-code-on-similar-platforms)。

![源码集层次结构](jvm-js-main.svg)

如果源码集 `jvmMain` 依赖于源码集 `commonMain`，那么：

* 每当为某个目标编译 `jvmMain` 时，`commonMain` 也会参与编译，并编译为相同形式的二进制文件（例如 JVM 类文件）。
* `jvmMain` 中的源码可以访问 `commonMain` 中的声明（包括内部声明），也能访问 `commonMain` 的[依赖项](multiplatform-add-dependencies.md)，即使依赖项声明为 `implementation` 也不例外。
* `jvmMain` 可以为 `commonMain` 中的[预期声明](multiplatform-expect-actual.md)提供平台专属实现。
* `commonMain` 中的资源总是与 `jvmMain` 中的资源一起处理和复制。
* `jvmMain` 与 `commonMain` 的[语言设置](multiplatform-dsl-reference.md#language-settings)必须保持一致。

语言设置的一致性检查遵循以下规则：
* `jvmMain` 的 `languageVersion` 应大于或等于 `commonMain` 的设置值。
* `jvmMain` 应启用 `commonMain` 启用的所有非稳定语言特性。用于修复错误的特性不受此限制。
* `jvmMain` 应该使用 `commonMain` 所使用的所有实验性注解。
* `apiVersion`、用于修复错误的语言特性以及 `progressiveMode` 可以独立设置。

## 配置 Gradle 的项目隔离功能 {id="configure-isolated-projects-feature-in-gradle"}

> 此功能处于[实验性阶段](supported-platforms.md#general-kotlin-stability-levels)，在 Gradle 中仍处于 pre-alpha 阶段。请仅在 Gradle 8.10 或更高版本中用于测试。该功能需要显式启用（详见下文），并且随时可能变更或移除。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-57279/Support-Gradle-Project-Isolation-Feature-for-Kotlin-Multiplatform) 反馈使用体验。
> 
{style="warning"}

Gradle 的[项目隔离](https://docs.gradle.org/current/userguide/isolated_projects.html)功能通过隔离各项目来提升构建性能。它将不同项目的构建脚本和插件彼此隔离，使其能够安全地并行运行。

要启用此功能，请按照 Gradle 的说明来[设置系统属性](https://docs.gradle.org/current/userguide/isolated_projects.html#how_do_i_use_it)。

有关项目隔离的更多信息，请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/isolated_projects.html)。
