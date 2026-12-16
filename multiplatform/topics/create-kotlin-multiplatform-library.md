[//]: # (title: 教程：创建 Kotlin Multiplatform 库)

<secondary-label ref="IntelliJ IDEA"/>
<secondary-label ref="Android Studio"/>

<tldr>
<p>本教程使用 IntelliJ IDEA，你也可以在 Android Studio 中跟随本教程操作。这两个 IDE 具有相同的核心功能，对 Kotlin Multiplatform 的支持也相同。</p>
</tldr>

本教程将介绍如何在 IntelliJ IDEA 中创建多平台库，将其发布到本地 Maven 仓库，再将它作为依赖项添加到另一个项目中。

本教程以我们的[多平台库模板](https://github.com/Kotlin/multiplatform-library-template)为基础。这是一个简单的库，包含一个用于生成斐波那契数列的函数。

## 设置环境 {id=set-up-the-environment}

[安装所有必需的工具，并将它们更新到最新版本](quickstart.md)。

## 创建项目 {id=create-a-project}

1. 在 IntelliJ IDEA 中，选择 **File** | **New** | **Project from Version Control**。
2. 输入[多平台库模板项目](https://github.com/Kotlin/multiplatform-library-template)的 URL：

    ```text
    https://github.com/Kotlin/multiplatform-library-template
    ```
   
3. 点击 **Clone**。

## 查看项目结构 {id=examine-the-project-structure}

Kotlin Multiplatform 库模板项目为多平台库开发提供了基本结构，便于创建能在多个平台上运行的库。

模板项目的核心模块是 `library`，其中包含多平台库的主要源代码和构建资源。

![多平台库的项目结构](multiplatform-library-template-project.png){width=350}

`library` 模块既包含共享代码，也包含平台专属实现。其源代码按如下方式组织：

* **`commonMain`**：包含所有目标平台共享的 Kotlin 代码。将不依赖任何平台专属 API 的代码
     放在这里。
* **`androidMain`、`iosMain`、`jvmMain` 和 `linuxX64Main`**：分别包含 Android、iOS、JVM 和 Linux 平台专属的代码。
     在此实现各平台特有的功能。
* **`commonTest`、`androidUnitTest`、`iosTest`、`jvmTest` 和 `linuxX64Test`**：依次包含针对 `commonMain` 共享代码的测试，
     以及 Android、iOS、JVM 和 Linux 各平台的专属测试。

先来看看 `library` 模块中所有平台共享的代码。打开 `src/commonMain/kotlin` 目录下的 `CustomFibi.kt` 文件，其中的 Kotlin Multiplatform 代码定义了一个斐波那契数列生成器：

```kotlin
package io.github.kotlin.fibonacci

// Defines the function to generate the Fibonacci sequence
fun generateFibi() = sequence {
    var a = firstElement
    yield(a)
    
    var b = secondElement
    yield(b)
    
    while (true) {
        val c = a + b
        yield(c)
        a = b
        b = c
    }
}

// Declares the expected values for `firstElement` and `secondElement`
expect val firstElement: Int
expect val secondElement: Int
```

`firstElement` 和 `secondElement` 属性是占位符，具体实现由平台专属代码提供。每个目标都应在相应的源码集中使用 `actual` 关键字提供实际值。

`expect` 声明会与 `actual` 实现进行[匹配](multiplatform-connect-to-apis.md#expected-and-actual-functions-and-properties)。在编写需要平台专属行为的跨平台代码时，这一机制非常有用。

在本例中，多平台库模板已经为 `firstElement` 和 `secondElement` 属性提供了平台专属实现。`androidMain`、`iosMain`、`jvmMain` 和 `linuxX64Main` 目录中都有为这些属性提供值的 `actual` 声明。

例如，以下是 `androidMain/kotlin/fibiprops.android.kt` 中的 Android 实现：

```kotlin
package io.github.kotlin.fibonacci

actual val firstElement: Int = 1
actual val secondElement: Int = 2
```

其他平台也采用相同的写法，只是 `firstElement` 和 `secondElement` 属性的取值有所不同。

## 添加新平台 {id=add-a-new-platform}

了解模板中共享代码和平台专属代码的工作方式后，接下来扩展项目，添加对另一个平台的支持。

要为 [Kotlin/Wasm](https://kotlinlang.org/docs/wasm-overview.html) 平台添加支持，请使用 [expect / actual 机制](multiplatform-connect-to-apis.md#expected-and-actual-functions-and-properties)，为 `firstElement` 和 `secondElement` 属性提供该平台的专属实现。

### 将 Kotlin/Wasm 目标添加到项目 {id=add-the-kotlin-wasm-target-to-your-project}

1. 在 `library/build.gradle.kts` 文件中添加 Kotlin/Wasm 目标（`wasmJs`）和源码集：

    ```kotlin
    kotlin {
        // ...
        @OptIn(org.jetbrains.kotlin.gradle.ExperimentalWasmDsl::class)
        wasmJs {
            browser()
            binaries.executable()
        }
        // ...
        sourceSets {
            //...
            wasmJsMain.dependencies {
                // Wasm-specific dependencies
            }
        }
    }
    ```

2. 点击构建文件中出现的 **Sync Gradle Changes** 图标（![Gradle 同步图标](gradle-sync-icon.png){width=30}{type="joined"}）来同步 Gradle 文件。
   也可以点击 Gradle 工具窗口中的刷新按钮。

### 为 Wasm 编写平台专属代码 {id=create-platform-specific-code-for-wasm}

添加 Wasm 目标后，你需要创建一个 Wasm 目录，用于存放 `firstElement` 和 `secondElement` 在该平台上的具体实现：

1. 右键点击 `library/src` 目录，选择 **New | Directory**。
2. 从 **Gradle Source Sets** 列表中选择 **wasmJsMain/kotlin**。

   ![Gradle 源码集列表](gradle-source-sets-list.png){width=450}

3. 右键点击新建的 `wasmJsMain/kotlin` 目录，选择 **New | Kotlin Class/File**。
4. 输入文件名 **fibiprops.wasm**，选择 **File**。
5. 将以下代码添加到 `fibiprops.wasm.kt` 文件中：

    ```kotlin
    package io.github.kotlin.fibonacci
    
    actual val firstElement: Int = 3
    actual val secondElement: Int = 5
    ```

    这段代码提供了 Wasm 平台专属的实现，通过 `actual` 声明将 `firstElement` 设为 `3`，将 `secondElement` 设为 `5`。

### 构建项目 {id=build-the-project}

确认添加新平台后项目仍能正常编译：

1. 选择 **View** | **Tool Windows** | **Gradle**，打开 Gradle 工具窗口。
2. 在 **multiplatform-library-template** | **library** | **Tasks** | **build** 下运行 **build** 任务。

   ![Gradle 工具窗口](library-gradle-build-window-tasks.png){width=450}

   也可以在终端中进入 `multiplatform-library-template` 根目录，运行以下命令：

   ```bash
   ./gradlew build
   ```

你可以在 **Build** 工具窗口中看到构建成功的输出。

## 将库发布到本地 Maven 仓库 {id=publish-your-library-to-the-local-maven-repository}

现在可以将多平台库发布到本地，以便在同一台计算机的其他项目中使用。

使用 [`maven-publish`](https://docs.gradle.org/current/userguide/publishing_maven.html) Gradle 插件发布库的步骤如下：

1. 在 `library/build.gradle.kts` 文件中找到 `plugins { }` 块，应用 `maven-publish` 插件：

   ```kotlin
      plugins {
          // ...
          // Add the following line:
          id("maven-publish")
      }
   ```

2. 找到 `mavenPublishing {}` 块。由于只在本地发布，
   请注释掉 `signAllPublications()` 调用：

    ```kotlin
    mavenPublishing {
        // ...
        // Comment out the following call:
        // signAllPublications()
    }
    ```

3. 点击构建文件中出现的 **Sync Gradle Changes** 图标（![Gradle 同步图标](gradle-sync-icon.png){width=30}{type="joined"}）来同步 Gradle 文件。
   也可以点击 Gradle 工具窗口中的刷新按钮。

4. 在 Gradle 工具窗口中，转到 **multiplatform-library-template** | **Tasks** | **publishing**，运行 **publishToMavenLocal** Gradle 任务。

   ![多平台库的 Gradle 工具窗口](publish-maven-local-gradle-task.png){width=450}

   也可以在终端中进入 `multiplatform-library-template` 根目录，运行以下命令：

   ```bash
   ./gradlew publishToMavenLocal
   ```

现在，你的库已发布到本地 Maven 仓库。

要查找发布的制品，请使用文件管理器或终端进入 `~\.m2\repository\io\github\kotlin\library\1.0.0\` 目录。

## 在另一个项目中将库添加为依赖项 {id=add-your-library-as-a-dependency-in-another-project}

将多平台库发布到本地 Maven 仓库后，你就可以在同一台计算机上的其他 Kotlin 项目中使用它了。

在使用该库的项目的 `settings.gradle.kts` 文件中，添加从本地仓库查找软件包的配置：

```kotlin
dependencyResolutionManagement {
    repositories {
        // ...
        mavenLocal()
    }
}
```

在模块的 `build.gradle.kts` 文件中添加对已发布库的依赖。如果要将其添加到另一个多平台项目中，可以添加到共享源码集或平台专属源码集：

```kotlin
kotlin {
    //...
    sourceSets {
        // For all platforms
        commonMain.dependencies {
                implementation("io.github.kotlin:library:1.0.0")
        }
        // Or for a specific platforms
        wasmJsMain.dependencies {
            implementation("io.github.kotlin:library:1.0.0")
        }
    }
}
```

传给 `implementation()` 的是库的 `build.gradle.kts` 文件中指定的组、名称和版本。

同步使用该库的项目，然后就可以开始使用库了。例如：

```kotlin
import io.github.kotlin.fibonacci.generateFibi

val seq = generateFibi()
println(seq.elementAt(3))
```

## 下一步 {id=what-s-next}

建议继续探索多平台开发：

* [将库发布到 Maven Central](multiplatform-publish-libraries-to-maven.md)
* [查看库作者指南](https://kotlinlang.org/docs/api-guidelines-introduction.html)


加入社区：

* ![GitHub](git-hub.svg){width=25}{type="joined"} **Compose Multiplatform GitHub**：为[仓库](https://github.com/JetBrains/compose-multiplatform)加星并参与贡献。
* ![Slack](slack.svg){width=25}{type="joined"} **Kotlin Slack**：
  [申请邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)并加入 [#multiplatform](https://kotlinlang.slack.com/archives/C3PQML5NU) 频道。
* ![Stack Overflow](stackoverflow.svg){width=25}{type="joined"} **Stack Overflow**：订阅
  [“kotlin-multiplatform”标签](https://stackoverflow.com/questions/tagged/kotlin-multiplatform)。
* ![YouTube](youtube.svg){width=25}{type="joined"} **Kotlin YouTube 频道**：订阅并观看
  [Kotlin Multiplatform](https://www.youtube.com/playlist?list=PLlFc5cFwUnmy_oVc9YQzjasSNoAk4hk_C) 相关视频。
