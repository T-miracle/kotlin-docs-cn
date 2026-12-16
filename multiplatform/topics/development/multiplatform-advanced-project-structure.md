[//]: # (title: 多平台项目结构的高级概念)

本文介绍 Kotlin Multiplatform 项目结构的高级概念及其在 Gradle 中的实现方式。如果你需要使用配置、任务、发布等 Gradle 底层抽象，或为 Kotlin Multiplatform 构建开发 Gradle 插件，这些知识会很有帮助。

本文适合有以下需求的读者：

* 希望在某些目标间共享代码，但 Kotlin 不会自动为这些目标创建共享源码集。
* 需要为 Kotlin Multiplatform 构建开发 Gradle 插件，或使用配置、任务、发布等 Gradle 底层抽象。

> 在深入研究高级概念之前，我们建议先学习[多平台项目结构的基础知识](multiplatform-discover-project.md)。
>
{style="tip"}

要理解多平台项目中的依赖项管理，关键在于区分 Gradle 的项目或库依赖关系，以及 Kotlin 特有的源码集间 `dependsOn` 关系：

* `dependsOn` 将通用源码集与平台专属源码集联系起来，形成[源码集层次结构](#dependson-and-source-set-hierarchies)，让多平台项目可以共享代码。默认源码集的层次结构由系统自动管理，但某些场景下可能需要手动调整。
* 库和项目依赖项的用法与平时一样。要在多平台项目中妥善管理这些依赖项，你需要了解 [Gradle 如何解析依赖项](#dependencies-on-other-libraries-or-projects)，具体来说，就是如何将它们分解为编译时使用的**源码集之间的依赖关系**。

## dependsOn 与源码集层次结构 {id="dependson-and-source-set-hierarchies"}

通常，你直接处理的是依赖项，很少需要手动设置 `dependsOn` 关系。不过，要理解 Kotlin Multiplatform 项目的内部机制，了解 `dependsOn` 的工作原理至关重要。

`dependsOn` 是 Kotlin 特有的一种关系，连接两个源码集，例如通用源码集和平台专属源码集。`jvmMain` 依赖 `commonMain`、`iosArm64Main` 依赖 `iosMain` 都属于这种关系。

以 Kotlin 源码集 `A` 和 `B` 为例。表达式 `A.dependsOn(B)` 告诉 Kotlin：

1. `A` 可以访问 `B` 提供的 API，包括内部声明。
2. `A` 可以为 `B` 中的预期声明提供实际声明。这是充要条件：当且仅当 `A.dependsOn(B)` 直接或间接成立时，`A` 才能为 `B` 提供实际声明（`actuals`）。
3. `B` 除了要为自身的目标编译，还必须为 `A` 的所有目标编译。
4. `A` 继承 `B` 的所有常规依赖项。

`dependsOn` 关系构成的树状结构称为源码集层次结构。下图展示了一个典型的移动应用项目，包含 `android`、`iosArm64`（iPhone 真机）和 `iosSimulatorArm64`（搭载 Apple 芯片的 Mac 上的 iPhone 模拟器）三个目标：

![dependsOn 关系树](dependson-tree-diagram.svg){width=700}

箭头表示 `dependsOn` 关系。编译平台二进制文件时会保留这些关系，因此 Kotlin 知道 `iosMain` 可以使用 `commonMain` 的 API，却无法使用 `iosArm64Main` 的 API：

![编译过程中保留的 dependsOn 关系](dependson-relations-diagram.svg){width=700}

`dependsOn` 关系是通过 `KotlinSourceSet.dependsOn(KotlinSourceSet)` 这一调用来配置的，例如：

```kotlin
kotlin {
    // Targets declaration
    sourceSets {
        // Example of configuring the dependsOn relation 
        iosArm64Main.dependsOn(commonMain)
    }
}
```

* 这个示例展示了如何在构建脚本中定义 `dependsOn` 关系。不过，Kotlin Gradle 插件会自动创建源码集并设置这些关系，因此你无需手动进行这些操作。
* 构建脚本需要在 `dependencies {}` 块之外单独声明 `dependsOn` 关系。`dependsOn` 是 Kotlin 源码集之间用来跨目标共享代码的一种特殊关系，有别于常规依赖项。

你不能使用 `dependsOn` 来声明对已发布的库或其他 Gradle 项目的常规依赖关系。例如，你不能将 `commonMain` 设置为依赖于 `kotlinx-coroutines-core` 库中的 `commonMain`，也不能执行 `commonTest.dependsOn(commonMain)` 这样的操作。

### 声明自定义源码集 {id="declaring-custom-source-sets"}

有时你需要在项目中自定义中间源码集。假设项目面向 JVM、JS 和 Linux，但有些代码只需在 JVM 和 JS 目标之间共享。此时应按照[多平台项目结构基础](multiplatform-discover-project.md)中的说明，为这两个目标创建专用源码集。

Kotlin 不会自动生成这个源码集，因此需要使用 `by creating` 语法手动创建：

```kotlin
kotlin {
    jvm()
    js()
    linuxX64()

    sourceSets {
        // Create a source set named "jvmAndJs"
        val jvmAndJsMain by creating {
            // …
        }
    }
}
```

此时 Kotlin 还不知道如何处理或编译这个源码集。图中的源码集孤立存在，没有关联任何目标：

![缺少 dependsOn 关系的源码集](missing-dependson-diagram.svg){width=700}

为了解决这个问题，需要通过添加几条 `dependsOn` 关系，将 `jvmAndJsMain` 包含到该层次结构中：

```kotlin
kotlin {
    jvm()
    js()
    linuxX64()

    sourceSets {
        val jvmAndJsMain by creating {
            // Don't forget to add dependsOn to commonMain
            dependsOn(commonMain.get())
        }

        jvmMain {
            dependsOn(jvmAndJsMain)
        }

        jsMain {
            dependsOn(jvmAndJsMain)
        }
    }
}
```

在这里，`jvmMain.dependsOn(jvmAndJsMain)` 会将 JVM 目标添加到 `jvmAndJsMain` 中，而 `jsMain.dependsOn(jvmAndJsMain)` 则会将 JS 目标添加到 `jvmAndJsMain` 中。

最终的项目结构将会是这样的：

![最终项目结构](final-structure-diagram.svg){width=700}

> 手动配置 `dependsOn` 关系会阻止系统自动应用默认层次结构模板。有关具体场景及处理方法，请参阅[其他配置方式](multiplatform-hierarchy.md#additional-configuration)。
>
{style="note"}

## 对其他库或项目的依赖关系 {id="dependencies-on-other-libraries-or-projects"}

多平台项目可以依赖已发布的库或其他 Gradle 项目。

在 Kotlin Multiplatform 中，通常可按 Gradle 的惯用方式声明依赖项：

* 在你的构建脚本中使用 `dependencies {}` 块。
* 为这些依赖项选择合适的范围，例如 `implementation` 或 `api`。
* 如果该依赖项发布在代码仓库中，可以通过指定其坐标来引用它，例如 `"com.google.guava:guava:32.1.2-jre"`；如果它是同一构建项目中的 Gradle 项目，则可以通过指定其路径来引用它，例如 `project(":utils:concurrency")`。

在多平台项目中配置依赖项时存在一些特殊之处。每个 Kotlin 源码集都有自己的 `dependencies {}` 块，这样你就可以在对应的平台专属源码集中声明平台专属的依赖项：

```kotlin
kotlin {
    // Targets declaration
    sourceSets {
        jvmMain.dependencies {
            // This is jvmMain's dependencies, so it's OK to add a JVM-specific dependency
            implementation("com.google.guava:guava:32.1.2-jre")
        }
    }
}
```

通用依赖项的处理更为复杂。假设一个多平台项目声明了对多平台库 `kotlinx.coroutines` 的依赖：

```kotlin
kotlin {
    android()     // Android
    iosArm64()          // iPhone devices 
    iosSimulatorArm64() // iPhone simulator on Apple Silicon Mac

    sourceSets {
        commonMain.dependencies {
            implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:1.7.3")
        }
    }
}
```

在依赖项解析过程中，有三个重要的概念需要了解：

1. 多平台依赖项会沿 `dependsOn` 关系传播。向 `commonMain` 添加依赖项后，所有通过 `dependsOn` 直接或间接依赖 `commonMain` 的源码集都会自动获得该依赖项。

   在本例中，所有 `*Main` 源码集（`iosMain`、`jvmMain`、`iosSimulatorArm64Main` 和 `iosArm64Main`）都会从 `commonMain` 继承 `kotlinx-coroutines-core` 依赖项，无需逐一添加：

   ![多平台依赖关系的传播](dependency-propagation-diagram.svg){width=700}

   > 这种传播机制允许你通过选择特定的源码集来指定哪些范围会接收所声明的依赖项。例如，如果你想在 iOS 上使用 `kotlinx.coroutines`，但在 Android 上不使用它，那么你就可以只将这个依赖项添加到 `iosMain` 源码集中。
   >
   {style="tip"}

2. “源码集 → 多平台库”的依赖关系（如前面 `commonMain` 对 `org.jetbrains.kotlinx:kotlinx-coroutines-core:1.7.3` 的依赖）仅是依赖项解析过程中的中间状态。最终结果总是“源码集 → 源码集”的依赖关系。

   > 最终的“源码集 → 源码集”依赖关系与 `dependsOn` 关系不同。
   >
   {style="note"}

   为了确定具体的源码集之间的依赖关系，Kotlin 会读取每个多平台库附带的源码集结构信息。在 Kotlin 内部，每个库随之展开为一组源码集。以 `kotlinx-coroutines-core` 为例：

   ![反序列化源码集结构](structure-serialization-diagram.svg){width=700}

3. Kotlin 逐一处理依赖关系，将每个依赖项映射到一组源码集。这些源码集必须具有兼容的目标，也就是说，每个被依赖的源码集都必须至少能为使用方源码集的所有目标编译。

   例如，示例项目中的 `commonMain` 需要为 `android`、`iosArm64` 和 `iosSimulatorArm64` 编译：

    * 首先，解析结果包含对 `kotlinx-coroutines-core.commonMain` 的依赖。`kotlinx-coroutines-core` 针对所有 Kotlin 目标编译，因此它的 `commonMain` 也覆盖了所有目标，包括所需的 `android`、`iosArm64` 和 `iosSimulatorArm64`。
    * 其次，`commonMain` 还依赖 `kotlinx-coroutines-core.concurrentMain`。在这个例子中，`kotlinx-coroutines-core` 的 `concurrentMain` 针对除 JS 外的所有目标编译，因此也覆盖了使用方项目中 `commonMain` 的全部目标。

   相比之下，协程库中的 `iosArm64Main` 与使用方的 `commonMain` 不兼容。虽然 `iosArm64Main` 覆盖了 `commonMain` 的一个目标 `iosArm64`，但它没有覆盖 `android` 和 `iosSimulatorArm64`。

   依赖项解析的结果会直接影响 `kotlinx-coroutines-core` 中的哪些代码能够被使用：

   ![在通用代码中使用 JVM 专属 API 导致的错误](dependency-resolution-error.png){width=700}

### 统一不同源码集中的通用依赖项版本 {id="aligning-versions-of-common-dependencies-across-source-sets"}

在 Kotlin Multiplatform 项目中，通用源码集会编译多次，既要生成 klib 文件，又要参与各个已配置的[编译单元](multiplatform-configure-compilations.md)的编译。为保证生成的二进制文件一致，每次编译通用代码时都应使用相同版本的 Kotlin Multiplatform 依赖项。Kotlin Gradle 插件会协调这些依赖项，确保各源码集使用相同的版本。

在上面的例子中，假设你想要将 `androidx.navigation:navigation-compose:2.7.7` 这个依赖项添加到你的 `androidMain` 源码集中。你的项目已经为 `commonMain` 源码集明确声明了 `kotlinx-coroutines-core:1.7.3` 这个依赖项，但版本为 2.7.7 的 Compose Navigation 库要求使用 Kotlin Coroutines 1.8.0 或更高版本。

由于 `commonMain` 和 `androidMain` 一起编译，Kotlin Gradle 插件会在两个协程库版本中选择一个，将 `kotlinx-coroutines-core:1.8.0` 应用于 `commonMain`。为了让通用代码在所有目标上的编译结果保持一致，iOS 源码集也必须使用同一版本。因此，Gradle 还会将 `kotlinx.coroutines-*:1.8.0` 应用于 `iosMain`。

![各主源码集之间的依赖项版本对齐](multiplatform-source-set-dependency-alignment.svg){width=700}

`*Main` 源码集与[`*Test` 源码集](multiplatform-discover-project.md#integration-with-tests)中的依赖项是分别进行管理的。Gradle 对 `*Test` 源码集的配置会包含 `*Main` 源码集中的所有依赖项，但反之则不成立。因此，你可以使用更新版本的库来测试你的项目，而不会影响到主代码的功能。

例如，如果在项目的 `*Main` 源码集中添加 Kotlin 协程库 1.7.3，该依赖项会应用于所有源码集。假设你想测试协程库的新版本，于是在 `iosTest` 源码集中将版本升至 1.8.0。根据相同的规则，该版本会应用于所有 `*Test` 源码集，因此编译每个 `*Test` 源码集时都会使用 `kotlinx.coroutines-*:1.8.0`。

![测试源码集与主源码集分别处理依赖关系解析的过程](test-main-source-set-dependency-alignment.svg)

## 编译单元 {id="compilations"}

多平台项目需要多次运行编译器才能构建所有构件。每次运行编译器都对应一个 Kotlin 编译单元。

例如，下图展示了前面提到的为 iPhone 真机生成二进制文件的 Kotlin 编译单元：

![针对 iOS 平台的 Kotlin 编译](ios-compilation-diagram.svg){width=700}

Kotlin 编译单元按目标分组。默认情况下，Kotlin 为每个目标创建两个编译单元，分别用于生产代码（`main`）和测试代码（`test`）。

在构建脚本中访问编译单元时，先选择 Kotlin 目标，再进入其 `compilations` 容器，按名称选择所需的编译单元：

```kotlin
kotlin {
    // Declare and configure the JVM target
    jvm {
        val mainCompilation: KotlinJvmCompilation = compilations.getByName("main")
    }
}
```
