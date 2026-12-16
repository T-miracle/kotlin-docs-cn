[//]: # (title: 多平台 Gradle DSL 参考)

Kotlin Multiplatform Gradle 插件是创建 Kotlin Multiplatform 项目的工具。本文列出插件提供的配置项，方便你在编写 Kotlin Multiplatform 项目的 Gradle 构建脚本时随时查阅。你也可以了解 [Kotlin Multiplatform 项目的相关概念、创建和配置方法](multiplatform-discover-project.md)。

## ID 和版本 {id=id-and-version}

Kotlin Multiplatform Gradle 插件的完全限定名为 `org.jetbrains.kotlin.multiplatform`。使用 Kotlin Gradle DSL 时，可以通过 `kotlin("multiplatform")` 应用该插件。插件版本与 Kotlin 发布版本一致，最新版本为 %kotlinVersion%。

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

## 顶层块 {id=top-level-blocks}

在 Gradle 构建脚本中，`kotlin {}` 是配置多平台项目的顶层块。可以在 `kotlin {}` 中编写以下块：

| **块** | **说明** |
|----------------------|------------------------------------------------------------------------------------------------------------------------------------------|
| _&lt;targetName&gt;_ | 声明项目中的特定目标。可用目标的名称见[目标](#targets)一节。 |
| `targets` | 列出项目的所有目标。 |
| `sourceSets` | 配置项目的预定义[源码集](#source-sets)并声明自定义源码集。 |
| `compilerOptions` | 指定扩展级别的通用[编译器选项](#compiler-options)，用作所有目标和共享源码集的默认值。 |
| `dependencies` | 配置[通用依赖项](#configure-dependencies-at-the-top-level)（实验性功能）。 |

## 目标 {id=targets}

_目标_是构建的一部分，负责为某个受支持的平台编译、测试和打包软件。Kotlin 为各个平台提供相应的目标，你可以指示 Kotlin 针对特定目标编译代码。进一步了解如何[设置目标](multiplatform-discover-project.md#targets)。

每个目标可以包含一个或多个[编译项](#compilations)。除了默认的测试和生产编译项，你还可以[创建自定义编译项](multiplatform-configure-compilations.md#create-a-custom-compilation)。

多平台项目的目标在 `kotlin {}` 内相应的块中描述，例如 `jvm`、`android`、`iosArm64`。以下是可用目标的完整列表：

<table>
    <tr>
        <th>目标平台</th>
        <th>目标</th>
        <th>说明</th>
    </tr>
    <tr>
        <td>Kotlin/JVM</td>
        <td><code>jvm</code></td>
        <td></td>
    </tr>
    <tr>
        <td rowspan="2">Kotlin/Wasm</td>
        <td><code>wasmJs</code></td>
        <td>如果计划在 JavaScript 运行时中运行项目，请使用此目标。</td>
    </tr>
    <tr>
        <td><code>wasmWasi</code></td>
        <td>如果需要支持 <a href="https://github.com/WebAssembly/WASI">WASI</a> 系统接口，请使用此目标。</td>
    </tr>
    <tr>
        <td>Kotlin/JS</td>
        <td><code>js</code></td>
        <td>
            <p>选择执行环境：</p>
            <list>
                <li><code>browser {}</code> 适用于在浏览器中运行的应用。</li>
                <li><code>nodejs {}</code> 适用于在 Node.js 上运行的应用。</li>
            </list>
            <p>详情请参阅<a href="https://kotlinlang.org/docs/js-project-setup.html#execution-environments">设置 Kotlin/JS 项目</a>。</p>
        </td>
    </tr>
    <tr>
        <td>Kotlin/Native</td>
        <td></td>
        <td>
            <p>有关 macOS、Linux 和 Windows 主机当前支持的目标，请参阅 <a href="https://kotlinlang.org/docs/native-target-support.html">Kotlin/Native 目标支持</a>。</p>
        </td>
    </tr>
    <tr>
        <td>Android 应用和库</td>
        <td><code>android</code></td>
        <td>
            <p>手动应用 Android Gradle 插件 <code>com.android.application</code> 或 <code>com.android.kotlin.multiplatform.library</code>。</p>
            <p>每个 Gradle 子项目只能创建一个 Android 目标。</p>
        </td>
    </tr>
</table>

> 构建时会忽略当前主机不支持的目标，因此也不会发布这些目标的制品。
>
{style="note"}

```groovy
kotlin {
    jvm()
    iosArm64()
    macosArm64()
    js().browser()
}
```

目标配置可以包含两部分：

* 所有目标都能使用的[通用配置](#common-target-configuration)。
* 目标专属配置。

每个目标可以包含一个或多个[编译项](#compilations)。

### 目标的通用配置 {id=common-target-configuration}

在任意目标块中，都可以使用以下声明：

| **名称** | **说明** |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `platformType` | 此目标对应的 Kotlin 平台。可选值为 `jvm`、`androidJvm`、`js`、`wasm`、`native`、`common`。 |
| `artifactsTaskName` | 为此目标构建最终制品的任务名称。 |
| `components` | 用于设置 Gradle 发布项的组件。 |
| `compilerOptions` | 此目标使用的[编译器选项](#compiler-options)。该声明会覆盖[顶层](multiplatform-dsl-reference.md#top-level-blocks)配置的 `compilerOptions {}`。 |

### Web 目标 {id=web-targets}

`js {}` 块描述 Kotlin/JS 目标的配置，`wasmJs {}` 块描述可与 JavaScript 互操作的 Kotlin/Wasm 目标的配置。根据目标执行环境，这些块可以包含以下两个块之一：

| **名称** | **说明** |
|-----------------------|--------------------------------------|
| [`browser`](#browser) | 浏览器目标的配置。 |
| [`nodejs`](#node-js) | Node.js 目标的配置。 |

进一步了解如何[配置 Kotlin/JS 项目](https://kotlinlang.org/docs/js-project-setup.html)。

支持 WASI 系统接口的 Kotlin/Wasm 目标使用单独的 `wasmWasi {}` 块进行配置，支持 `nodejs` 和 `wasmtime` 执行环境：

```kotlin
kotlin {
    wasmWasi {
        nodejs()
        wasmtime()
        binaries.executable()
    }
}
```

所有 Web 目标（`js`、`wasmJs` 和 `wasmWasi`）也都支持调用 `binaries.executable()`，显式指示 Kotlin 编译器生成可执行文件。详情请参阅 Kotlin/JS 文档中的[执行环境](https://kotlinlang.org/docs/js-project-setup.html#execution-environments)。

#### 浏览器 {id=browser}

`browser {}` 可以包含以下配置块：

| **名称** | **说明** |
|----------------|----------------------------------------------------------------------------|
| `testRuns` | 配置测试的执行方式。 |
| `runTask` | 配置项目的运行方式。 |
| `webpackTask` | 配置如何使用 [Webpack](https://webpack.js.org/) 打包项目。 |
| `distribution` | 输出文件的路径。 |

```kotlin
kotlin {
    js().browser {
        webpackTask { /* ... */ }
        testRuns { /* ... */ }
        distribution {
            directory = File("$projectDir/customdir/")
        }
    }
}
```

#### Node.js {id=node-js}

`nodejs {}` 可以包含测试任务和运行任务的配置：

| **名称** | **说明** |
|------------|-----------------------------------|
| `testRuns` | 配置测试的执行方式。 |
| `runTask` | 配置项目的运行方式。 |

```kotlin
kotlin {
    js().nodejs {
        runTask { /* ... */ }
        testRuns { /* ... */ }
    }
}
```

### 原生目标 {id=native-targets}

原生目标提供以下专属配置块：

| **名称** | **说明** |
|-------------|----------------------------------------------------------|
| `binaries` | 配置要生成的[二进制文件](#binaries)。 |
| `cinterops` | 配置[与 C 库的互操作](#cinterops)。 |

#### 二进制文件 {id=binaries}

二进制文件分为以下几种：

| **名称** | **说明** |
|--------------|------------------------|
| `executable` | 产品可执行文件。 |
| `test` | 测试可执行文件。 |
| `sharedLib` | 共享库。 |
| `staticLib` | 静态库。 |
| `framework` | Objective-C 框架。 |

```kotlin
kotlin {
    linuxX64 { // Use your target instead.
        binaries {
            executable {
                // Binary configuration.
            }
        }
    }
}
```

配置二进制文件时，可以使用以下参数：

| **名称** | **说明** |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `compilation` | 用于构建二进制文件的编译项。默认情况下，`test` 二进制文件基于 `test` 编译项构建，其他二进制文件则基于 `main` 编译项构建。 |
| `linkerOpts` | 构建二进制文件时传给系统链接器的选项。 |
| `baseName` | 输出文件的自定义基本名。系统会为该名称添加平台相关的前缀和后缀，形成最终文件名。 |
| `entryPoint` | 可执行二进制文件的入口函数。默认是根包中的 `main()`。 |
| `outputFile` | 访问输出文件。 |
| `linkTask` | 访问链接任务。 |
| `runTask` | 访问可执行二进制文件的运行任务。除 `linuxX64`、`macosArm64` 和 `mingwX64` 外，其他目标的值均为 `null`。 |
| `isStatic` | 用于 Objective-C 框架。启用后，框架包含静态库而非动态库。 |
| `disableNativeCache` | <p>禁用编译缓存。由于会延长编译时间，请仅在特殊情况下使用。</p><p>必须指定要禁用缓存的 Kotlin 版本 `version` 和原因 `reason`。也可以通过 `issue` 指定问题跟踪器中对应问题的 URL。</p> |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
binaries {
    executable("my_executable", listOf(RELEASE)) {
        // Build a binary on the basis of the test compilation.
        compilation = compilations["test"]

        // Custom command line options for the linker.
        linkerOpts = mutableListOf("-L/lib/search/path", "-L/another/search/path", "-lmylib")

        // Base name for the output file.
        baseName = "foo"

        // Custom entry point function.
        entryPoint = "org.example.main"

        // Accessing the output file.
        println("Executable path: ${outputFile.absolutePath}")

        // Accessing the link task.
        linkTask.dependsOn(additionalPreprocessingTask)

        // Accessing the run task.
        // Note that the runTask is null for non-host platforms.
        runTask?.dependsOn(prepareForRun)
    }

    framework("my_framework" listOf(RELEASE)) {
        // Include a static library instead of a dynamic one into the framework.
        isStatic = true

        // Disable compilation cache for this binary
        disableNativeCache(
            version = DisableCacheInKotlinVersion.2_3_0,
            reason = "Cache bug",
            issue = URI("https://youtrack.com/YY-1111")
        )
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
binaries {
    executable('my_executable', [RELEASE]) {
        // Build a binary on the basis of the test compilation.
        compilation = compilations.test

        // Custom command line options for the linker.
        linkerOpts = ['-L/lib/search/path', '-L/another/search/path', '-lmylib']

        // Base name for the output file.
        baseName = 'foo'

        // Custom entry point function.
        entryPoint = 'org.example.main'

        // Accessing the output file.
        println("Executable path: ${outputFile.absolutePath}")

        // Accessing the link task.
        linkTask.dependsOn(additionalPreprocessingTask)

        // Accessing the run task.
        // Note that the runTask is null for non-host platforms.
        runTask?.dependsOn(prepareForRun)
    }

    framework('my_framework' [RELEASE]) {
        // Include a static library instead of a dynamic one into the framework.
        isStatic = true

        // Disable compilation cache for this binary
        disableNativeCache(
            version = DisableCacheInKotlinVersion .2_3_0,
            reason = 'Cache bug',
            issue = URI('https://youtrack.com/YY-1111')
        )
    }
}
```

</tab>
</tabs>

进一步了解如何[构建原生二进制文件](multiplatform-build-native-binaries.md)。

#### C 互操作 {id=cinterops}

`cinterops` 是一组与原生库互操作的配置描述。要与某个库互操作，请在 `cinterops` 中添加一个条目并定义其参数：

| **名称** | **说明** |
|------------------|-------------------------------------------------------|
| `definitionFile` | 描述原生 API 的 `.def` 文件。 |
| `packageName` | 所生成 Kotlin API 的包名前缀。 |
| `compilerOpts` | cinterop 工具传给编译器的选项。 |
| `includeDirs` | 查找头文件的目录。 |
| `header` | 绑定中要包含的头文件。 |
| `headers` | 绑定中要包含的头文件列表。 |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    linuxX64 { // Replace with a target you need.
        compilations.getByName("main") {
            val myInterop by cinterops.creating {
                // Definition file describing the native API.
                // The default path is src/nativeInterop/cinterop/<interop-name>.def
                definitionFile.set(project.file("def-file.def"))

                // Package to place the Kotlin API generated.
                packageName("org.sample")

                // Options to be passed to compiler by cinterop tool.
                compilerOpts("-Ipath/to/headers")

                // Directories for header search (an analogue of the -I<path> compiler option).
                includeDirs.allHeaders("path1", "path2")

                // A shortcut for includeDirs.allHeaders.
                includeDirs("include/directory", "another/directory")

                // Header files to be included in the bindings.
                header("path/to/header.h")
                headers("path/to/header1.h", "path/to/header2.h")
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
                    // Definition file describing the native API.
                    // The default path is src/nativeInterop/cinterop/<interop-name>.def
                    definitionFile = project.file("def-file.def")

                    // Package to place the Kotlin API generated.
                    packageName 'org.sample'

                    // Options to be passed to compiler by cinterop tool.
                    compilerOpts '-Ipath/to/headers'

                    // Directories for header search (an analogue of the -I<path> compiler option).
                    includeDirs.allHeaders("path1", "path2")

                    // A shortcut for includeDirs.allHeaders.
                    includeDirs("include/directory", "another/directory")

                    // Header files to be included in the bindings.
                    header("path/to/header.h")
                    headers("path/to/header1.h", "path/to/header2.h")
                }

                anotherInterop { /* ... */ }
            }
        }
    }
}
```

</tab>
</tabs>

有关更多 cinterop 属性，请参阅[定义文件](https://kotlinlang.org/docs/native-definition-file.html#properties)。

### Android 目标 {id=android-targets}

Kotlin Multiplatform Gradle 插件提供了一个专用函数，用于为 Android 目标配置[构建变体](https://developer.android.com/studio/build/build-variants)：

| **名称** | **说明** |
|-------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| `publishLibraryVariants()` | 指定要发布的构建变体。进一步了解如何[发布 Android 库](multiplatform-publish-lib-setup.md#publish-an-android-library)。 |

```kotlin
kotlin {
    android {
        publishLibraryVariants("release")
    }
}
```

进一步了解[面向 Android 的编译](multiplatform-configure-compilations.md#compilation-for-android)。

> `kotlin {}` 块内的 `android` 配置不能替代 Android 项目自身的构建配置。
> 有关如何为 Android 项目编写构建脚本，请参阅 [Android 开发者文档](https://developer.android.com/studio/build)。
>
{style="note"}

## 源码集 {id=source-sets}

`sourceSets {}` 块描述项目的源码集。一个源码集包含一同参与编译的 Kotlin 源文件及其资源和依赖项。

多平台项目会为各个目标提供[预定义源码集](#predefined-source-sets)，开发者也可以按需创建[自定义源码集](#custom-source-sets)。

### 预定义源码集 {id=predefined-source-sets}

创建多平台项目时，系统会自动设置预定义源码集。可用的预定义源码集如下：

| **名称** | **说明** |
|---------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `commonMain` | 所有平台共享的代码和资源。所有多平台项目均可使用，参与项目中的所有主[编译项](#compilations)。 |
| `commonTest` | 所有平台共享的测试代码和资源。所有多平台项目均可使用，参与项目中的所有测试编译项。 |
| _&lt;targetName&gt;&lt;compilationName&gt;_ | 某个编译项的目标专属源码。_&lt;targetName&gt;_ 是预定义目标的名称，_&lt;compilationName&gt;_ 是该目标的编译项名称。例如 `jsTest`、`jvmMain`。 |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        commonMain { /* ... */ }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    //...
    sourceSets { 
        commonMain { /* ... */ }
    }
}
```

</tab>
</tabs>

进一步了解[源码集](multiplatform-discover-project.md#source-sets)。

### 自定义源码集 {id=custom-source-sets}

自定义源码集由项目开发者手动创建。要创建自定义源码集，请在 `sourceSets` 块中添加以该源码集命名的配置块。如果使用 Kotlin Gradle DSL，请使用 `by creating` 标记自定义源码集。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets { 
        val myMain by creating { /* ... */ } // create a new source set by the name 'MyMain'
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    //...
    sourceSets { 
        myMain { /* ... */ } // create or configure a source set by the name 'myMain' 
    }
}
```

</tab>
</tabs>

请注意，新建的源码集与其他源码集尚未建立关联。要在项目的编译项中使用它，请[将其与其他源码集关联](multiplatform-hierarchy.md#manual-configuration)。

### 源码集参数 {id=source-set-parameters}

各源码集的配置存放在 `sourceSets {}` 中对应的配置块内。源码集具有以下参数：

| **名称** | **说明** |
|--------------------|----------------------------------------------------------------------------------------|
| `kotlin.srcDir` | Kotlin 源文件在源码集目录中的位置。 |
| `resources.srcDir` | 资源在源码集目录中的位置。 |
| `dependsOn` | [与另一个源码集的关联](multiplatform-hierarchy.md#manual-configuration)。 |
| `dependencies` | 源码集的[依赖项](#dependencies)。 |
| `languageSettings` | 应用于共享源码集的[语言设置](#language-settings)。 |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin { 
    //...
    sourceSets { 
        commonMain {
            kotlin.srcDir("src")
            resources.srcDir("res")

            dependencies {
                /* ... */
            }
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
            kotlin.srcDir('src')
            resources.srcDir('res')

            dependencies {
                /* ... */
            }
        }
    }
}
``` 

</tab>
</tabs>

## 编译项 {id=compilations}

一个目标可以包含一个或多个编译项，分别用于生产、测试等用途。创建目标时会自动添加[预定义编译项](#predefined-compilations)。你还可以创建[自定义编译项](#custom-compilations)。

使用 `compilations` 对象集合可引用目标的全部或部分编译项。在 `compilations` 中，你可以按名称引用特定编译项。

进一步了解如何[配置编译项](multiplatform-configure-compilations.md)。

### 预定义编译项 {id=predefined-compilations}

除 Android 目标外，项目中的每个目标都会自动创建预定义编译项。可用的预定义编译项如下：

| **名称** | **说明** |
|----------|-------------------------------------|
| `main` | 用于生产源码的编译项。 |
| `test` | 用于测试的编译项。 |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        val main by compilations.getting {
            output // get the main compilation output
        }

        compilations["test"].runtimeDependencyFiles // get the test runtime classpath
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvm {
        compilations.main.output // get the main compilation output
        compilations.test.runtimeDependencyFiles // get the test runtime classpath
    }
}
```

</tab>
</tabs>

### 自定义编译项 {id=custom-compilations}

除预定义编译项外，还可以创建自定义编译项。为此，请在新编译项与 `main` 编译项之间建立 [`associateWith`](https://kotlinlang.org/docs/gradle-configure-project.html#associate-compiler-tasks) 关系。如果使用 Kotlin Gradle DSL，请使用 `by creating` 标记自定义编译项：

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

                // Create a test task to run the tests produced by this compilation
                testRuns.create("integration") {
                    // Configure the test task
                    setExecutionSourceFrom(integrationTest)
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

            // Create a test task to run the tests produced by this compilation
            testRuns.create('integration') {
                // Configure the test task
                setExecutionSourceFrom(compilations.integrationTest)
            }
        }
    }
}
```

</tab>
</tabs>

关联编译项后，主编译项的输出会添加为依赖项，编译项之间也会建立 `internal` 可见性关系。

进一步了解如何创建[自定义编译项](multiplatform-configure-compilations.md#create-a-custom-compilation)。

### 编译项参数 {id=compilation-parameters}

编译项具有以下参数：

| **名称** | **说明** |
|--------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `defaultSourceSet` | 编译项的默认源码集。 |
| `kotlinSourceSets` | 参与该编译项的源码集。 |
| `allKotlinSourceSets` | 参与该编译项的源码集，以及通过 `dependsOn()` 与其关联的源码集。 |
| `compilerOptions` | 应用于该编译项的编译器选项。可用选项列表见[编译器选项](https://kotlinlang.org/docs/gradle-compiler-options.html)。 |
| `compileKotlinTask` | 用于编译 Kotlin 源码的 Gradle 任务。 |
| `compileKotlinTaskName` | `compileKotlinTask` 的名称。 |
| `compileAllTaskName` | 用于编译该编译项中所有源码的 Gradle 任务的名称。 |
| `output` | 编译项的输出。 |
| `compileDependencyFiles` | 编译项的编译期依赖文件（类路径）。对于所有 Kotlin/Native 编译项，自动包含标准库和平台依赖项。 |
| `runtimeDependencyFiles` | 编译项的运行时依赖文件（类路径）。 |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        val main by compilations.getting {
            compileTaskProvider.configure {
                compilerOptions {
                    // Set up the Kotlin compiler options for the 'main' compilation:
                    jvmTarget.set(JvmTarget.JVM_1_8)
                }
            }
        
            compileKotlinTask // get the Kotlin task 'compileKotlinJvm' 
            output // get the main compilation output
        }
        
        compilations["test"].runtimeDependencyFiles // get the test runtime classpath
    }

    // Configure all compilations of all targets:
    compilerOptions {
        allWarningsAsErrors.set(true)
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
                    // Setup the Kotlin compiler options for the 'main' compilation:
                    jvmTarget = JvmTarget.JVM_1_8
                }
            }
        }

        compilations.main.compileKotlinTask // get the Kotlin task 'compileKotlinJvm' 
        compilations.main.output // get the main compilation output
        compilations.test.runtimeDependencyFiles // get the test runtime classpath
    }

    // Configure all compilations of all targets:
    compilerOptions {
        allWarningsAsErrors = true
    }
}
```

</tab>
</tabs>

## 编译器选项 {id=compiler-options}

可以在项目的三个不同级别上配置编译器选项：

* **扩展级别**，在 `kotlin {}` 块中配置。
* **目标级别**，在目标块中配置。
* **编译单元级别**，通常在具体编译任务中配置。

![Kotlin 编译器选项的配置级别](compiler-options-levels.svg){width=700}

上一级的设置会作为下一级的默认值：

* 扩展级别的编译器选项是目标级别选项的默认值，也适用于 `commonMain`、`nativeMain` 和 `commonTest` 等共享源码集。
* 目标级别的编译器选项是编译单元（任务）级别选项的默认值，例如 `compileKotlinJvm` 和 `compileTestKotlinJvm` 任务使用的选项。

较低级别的配置会覆盖较高级别的同名设置：

* 任务级别的编译器选项会覆盖目标或扩展级别的同名设置。
* 目标级别的编译器选项会覆盖扩展级别的同名设置。

可用编译器选项列表见[所有编译器选项](https://kotlinlang.org/docs/gradle-compiler-options.html#all-compiler-options)。

### 扩展级别 {id=extension-level}

要为项目中的所有目标配置编译器选项，请使用顶层 `compilerOptions {}` 块：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    // Configures all compilations of all targets
    compilerOptions {
        allWarningsAsErrors.set(true)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    // Configures all compilations of all targets:
    compilerOptions {
        allWarningsAsErrors = true
    }
}
```

</tab>
</tabs>

### 目标级别 {id=target-level}

要为项目中的特定目标配置编译器选项，请使用目标块内的 `compilerOptions {}` 块：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        // Configures all compilations of the JVM target
        compilerOptions {
            allWarningsAsErrors.set(true)
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    jvm {
        // Configures all compilations of the JVM target
        compilerOptions {
            allWarningsAsErrors = true
        }
    }
}
```

</tab>
</tabs>

### 编译单元级别 {id=compilation-unit-level}

要为特定任务配置编译器选项，请使用任务中的 `compilerOptions {}` 块：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
task.named<KotlinJvmCompile>("compileKotlinJvm") {
    compilerOptions {
        allWarningsAsErrors.set(true)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
task.named<KotlinJvmCompile>("compileKotlinJvm") {
    compilerOptions {
        allWarningsAsErrors = true
    }
}
```

</tab>
</tabs>

要为特定编译项配置编译器选项，请使用该编译项的任务提供器中的 `compilerOptions {}` 块：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    jvm {
        compilations.named(KotlinCompilation.MAIN_COMPILATION_NAME) {
            compileTaskProvider.configure {
                // Configures the 'main' compilation:
                compilerOptions {
                    allWarningsAsErrors.set(true)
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
        compilations.named(KotlinCompilation.MAIN_COMPILATION_NAME) {
            compileTaskProvider.configure {
                // Configures the 'main' compilation:
                compilerOptions {
                    allWarningsAsErrors = true
                }
            }
        }
    }
}
```

</tab>
</tabs>

### 从 `kotlinOptions {}` 迁移到 `compilerOptions {}` {id=migrate-from-kotlinoptions-to-compileroptions collapsible="true"}

在 Kotlin 2.2.0 之前，可以使用 `kotlinOptions {}` 块配置编译器选项。自 Kotlin 2.2.0 起，`kotlinOptions {}` 块已弃用，请在构建脚本中改用 `compilerOptions {}` 块。详情请参阅[从 `kotlinOptions{}` 迁移到 `compilerOptions{}`](https://kotlinlang.org/docs/gradle-compiler-options.html#migrate-from-kotlinoptions-to-compileroptions)。

## 依赖项 {id=dependencies}

源码集声明中的 `dependencies {}` 块包含该源码集的依赖项。

进一步了解如何[配置依赖项](https://kotlinlang.org/docs/gradle-configure-project.html)。

依赖项分为四种：

| **名称** | **说明** |
|------------------|-------------------------------------------------------------------------------------|
| `api` | 当前模块的 API 中使用的依赖项。 |
| `implementation` | 模块内部使用但不对外公开的依赖项。 |
| `compileOnly` | 仅用于编译当前模块的依赖项。 |
| `runtimeOnly` | 运行时可用，但编译任何模块时都不可见的依赖项。 |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        commonMain {
            dependencies {
                api("com.example:foo-metadata:1.0")
            }
        }
        jvmMain {
            dependencies {
                implementation("com.example:foo-jvm:1.0")
            }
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
                api 'com.example:foo-metadata:1.0'
            }
        }
        jvmMain {
            dependencies {
                implementation 'com.example:foo-jvm:1.0'
            }
        }
    }
}
```

</tab>
</tabs>

此外，源码集可以彼此依赖并形成层次结构。此时使用 [`dependsOn()`](#source-set-parameters) 关系。

### 在顶层配置依赖项 {id=configure-dependencies-at-the-top-level}
<primary-label ref="Experimental"/>

可以使用顶层 `dependencies {}` 块配置通用依赖项。在此声明依赖项与将其添加到 `commonMain` 或 `commonTest` 源码集的效果相同。

要使用顶层 `dependencies {}` 块，请在该块之前添加 `@OptIn(ExperimentalKotlinGradlePluginApi::class)` 注解以选择加入：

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

请在相应目标的 `sourceSets {}` 块中添加平台专属依赖项。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-76446) 中反馈此功能的使用体验。

## 语言设置 {id=language-settings}

源码集中的 `languageSettings {}` 块定义了项目分析和编译的部分行为。请仅使用 `languageSettings {}` 块配置专门应用于某个共享源码集的设置。在其他情况下，请使用 `compilerOptions {}` 块在扩展或目标级别[配置编译器选项](#compiler-options)。

可用的语言设置如下：

| **名称** | **说明** |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `languageVersion` | 提供与指定 Kotlin 版本的源码兼容性。 |
| `apiVersion` | 仅允许使用指定版本的 Kotlin 随附库所提供的声明。 |
| `enableLanguageFeature` | 启用指定的语言特性。可用值对应目前处于实验阶段或曾作为实验性功能引入的语言特性。 |
| `optIn` | 允许使用指定的[选择加入注解](https://kotlinlang.org/docs/opt-in-requirements.html)。 |
| `progressiveMode` | 启用[渐进模式](https://kotlinlang.org/docs/whatsnew13.html#progressive-mode)。 |

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets.all {
        languageSettings.apply {
            languageVersion = "%languageVersion%" // possible values: '2.2', '2.3', '2.4', '2.5', '2.6' (EXPERIMENTAL)
            apiVersion = "%apiVersion%" // possible values: '2.2', '2.3', '2.4', '2.5', '2.6' (EXPERIMENTAL)
            enableLanguageFeature("InlineClasses") // language feature name
            optIn("kotlin.ExperimentalUnsignedTypes") // annotation FQ-name
            progressiveMode = true // false by default
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets.all {
        languageSettings {
            languageVersion = '%languageVersion%' // possible values: '2.2', '2.3', '2.4', '2.5', '2.6' (EXPERIMENTAL)
            apiVersion = '%apiVersion%' // possible values: '2.2', '2.3', '2.4', '2.5', '2.6' (EXPERIMENTAL)
            enableLanguageFeature('InlineClasses') // language feature name
            optIn('kotlin.ExperimentalUnsignedTypes') // annotation FQ-name
            progressiveMode = true // false by default
        }
    }
}
```

</tab>
</tabs>
