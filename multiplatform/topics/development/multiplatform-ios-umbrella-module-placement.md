[//]: # (title: iOS 应用的聚合模块应放在哪里)

<web-summary>比较 iOS 应用聚合模块的不同存放位置，了解如何将聚合模块放在各个 iOS 应用仓库中以简化库更新。</web-summary>

多个团队共同开发代码时，通常会将代码拆分成多个库，分别存放在不同的仓库中，各自按自己的计划发布。Kotlin Multiplatform 项目也一样。不过，对于 iOS 应用，需要将生成的依赖项合并为一个框架，即依赖所有共享模块的[聚合框架](multiplatform-project-module-configurations.md#several-shared-modules)。生成该框架的聚合模块放在哪里，决定了代码变更如何传递到 iOS 应用。

本页对比聚合模块的不同存放方案，并介绍多团队协作时的推荐做法，即在每个 iOS 应用仓库中维护一个聚合模块。

## 单独发布聚合框架的问题 {id=the-problems-with-a-separately-published-umbrella-framework}

iOS 应用应该只链接一个由 Kotlin/Native 生成的框架，避免重复打包 Kotlin 运行时及其依赖项（请参阅[为什么需要聚合框架？](multiplatform-project-module-configurations.md#why-do-you-need-an-umbrella-framework)）。

一种常见做法是在共享代码仓库或单独的仓库中构建这个框架，然后通过 SwiftPM 或 CocoaPods 将其作为二进制 XCFramework 发布。在这种配置中，聚合模块的仓库实际上起到了锁定 iOS 应用所用全部库版本的作用。这会带来以下问题：

* **每次更改都要经过多个步骤**。即使只更新一个库，也需要更新聚合模块、
  构建并发布新版聚合框架，然后在 iOS 应用中更新框架版本。
* **更新往往集中发布**。为了降低开销，团队倾向于减少聚合框架的发布次数，
  一次发布多个库的变更。
* **iOS 端的改动变大**。如果新版聚合框架包含多个库的变更，iOS 开发者就得
  一次适配所有变更，哪怕他们正在开发的功能与这些库无关。
  只要一个库出了问题，其他所有库的更新也会受阻。
* **分发成本较高**。CI 需要为所有 Apple 目标构建发布版聚合框架。你还需要托管 XCFramework 构件、
  管理其版本并清理旧构件。
* **一个应用可能引入多个 Kotlin 框架**。如果基于 KMP 的 SDK 以 XCFramework 形式发布，
  而应用已经链接了自己的 Kotlin 框架或另一个基于 KMP 的 SDK，应用中就会出现多个 Kotlin/Native
  框架，导致重复打包 Kotlin 运行时和共享依赖项。

<!-- TODO: diagram of the separate umbrella repository workflow, see the KEDOC-337 report -->

## 聚合模块的存放方案 {id=options-for-placing-the-umbrella-module}

下表汇总了不同[仓库配置](multiplatform-project-repository-configurations.md)下聚合模块的可选位置：

<table>
  <tr>
     <th>聚合模块的位置</th>
     <th>iOS 应用获取框架的方式</th>
     <th>最适合的场景</th>
     <th>缺点</th>
  </tr>
  <tr>
     <td>同时包含应用和共享代码的单一仓库</td>
     <td>在 iOS 构建过程中从源码构建</td>
     <td>团队成员共同开发整个代码库</td>
     <td>如果现有应用已存放在不同仓库中，通常不切实际</td>
  </tr>
  <tr>
     <td>iOS 应用仓库之外的仓库，可以是共享代码仓库或专门的聚合模块仓库</td>
     <td>获取已发布的预构建 XCFramework</td>
     <td>团队希望避免在 iOS 构建中运行 Gradle，且能够一起发布所有共享库</td>
     <td>每次更新库仍需发布新版聚合框架并在应用端更新。如果不同的 iOS 应用需要不同的库组合，还得为每个应用单独维护聚合模块并发布框架</td>
  </tr>
  <tr>
     <td>iOS 应用仓库</td>
     <td>在 iOS 构建过程中，使用已发布的 Kotlin 库在本地构建</td>
     <td>多个团队为一个或多个 iOS 应用独立发布各自的库</td>
     <td>iOS 构建过程中需要运行 Gradle 并链接框架，延长了 iOS 构建时间</td>
  </tr>
</table>

## 推荐方案：将聚合模块放在 iOS 应用仓库中 {id=recommended-umbrella-module-in-the-ios-app-repository}

在这种配置中，共享代码拆分成多个库，作为常规 Kotlin Multiplatform 构件发布到内部 Maven 仓库等位置。每个 iOS 应用仓库都包含一个小型 Gradle 项目，其中只有一个聚合模块。聚合模块本身不包含功能代码，只声明 iOS 应用使用的库及其版本。

构建 iOS 应用时，Xcode 会运行一个 Gradle 任务，解析库版本，根据当前构建配置构建聚合框架，然后将其嵌入应用。这实际上就是只对聚合模块使用[直接集成](multiplatform-direct-integration.md)。

![iOS 应用仓库包含一个聚合模块，构建应用时会解析已发布的共享库并构建一个 iOS 框架。](umbrella-module-ios-repo.svg)

这种配置解决了前面提到的常见问题：

* **各库独立更新**。更新一个库只需在 iOS 仓库中修改一个版本号。
  各个库的更新可以分别提交，多项更新可以并行准备。
  如果某项更新出现问题，也可以单独回退，不影响其他更新。
* **iOS 端改动更小**。每次更新只涉及一个库，iOS 开发者一次只需适配
  一组 API 变更。
* **无需分发 XCFramework**。你无需构建、发布、托管聚合 XCFramework，也无需管理其版本。
  各个库的仓库发布的是 KLIB 构件。大多数情况下，
  这些构件[可以在任意主机上构建](multiplatform-publish-lib-setup.md#host-requirements)。
* **库的 CI 更快**。发布 klib 后，无需在每次更新库时都为所有受支持的 Apple 目标和架构
  重新构建预构建聚合框架的发布版二进制文件。
* **本地调试构建更快**。开发期间，Xcode 可以在调试配置下链接框架，
  只编译当前使用的架构，并复用 Kotlin/Native 调试缓存。
* **不同应用可选用不同的库组合**。每个 iOS 应用仓库都有自己的聚合模块，因此只需包含该应用所需的库。
  请参阅[多个 iOS 应用使用不同的库组合](#multiple-ios-apps-with-different-sets-of-libraries)。
* **基于 KMP 的 SDK 可以作为 klib 使用**。如果供应商同时发布 klib 和 XCFramework，
  使用 Kotlin Multiplatform 的开发者可以将 SDK 的 klib 添加到自己的聚合模块中，
  为整个应用构建一个框架。不使用 KMP 的开发者可以继续使用 XCFramework。

  使用方的聚合模块必须采用与该 SDK 的 klib 兼容的 Kotlin 版本。

采用这种方式时，请注意以下限制：

* 每次构建 iOS 应用都要构建框架。首次构建时会下载 Kotlin/Native 工具链和各个库，
  而发布构建需要链接经过优化的框架，耗时明显长于调试构建。
  现在 iOS CI 会在构建应用的过程中构建发布版框架，因此需要为此预留时间。

  对于发布构建，可以考虑启用实验性的[发布版二进制文件缓存](https://kotlinlang.org/docs/native-improving-compilation-time.html#enable-caches-for-release-binaries)，
  降低重复构建的开销。

* 如果有多个 iOS 应用，各应用会分别引入库更新，最终可能使用同一个库的不同版本。
  因此，库的开发团队可能需要更长时间地支持旧版本。
  如果所有应用使用相同的库并且同步更新，使用一个共用的聚合框架可能更简单。

* 构建 iOS 应用时会运行 Gradle，因此参与构建的开发者计算机和 CI 执行节点必须能够运行
  已提交到 iOS 仓库的 Gradle Wrapper。
  iOS 开发者无需编辑 Kotlin 代码，也无需使用 IntelliJ IDEA 或 Android Studio。

  这类环境通常不难配置。Wrapper 负责管理 Gradle 本身，SDKMAN! 或 mise 等 JDK 管理工具可以提供所需的 Java 运行时。
  
  > 使用 [Kotlin Toolchain](https://kotlin-toolchain.org) 也可以缓解许多与 Gradle 有关的问题，
  > 例如构建时间较长，以及管理 Gradle 安装和配置的负担。
  > 请注意，Kotlin Toolchain 仍处于早期开发阶段，可能并不适合所有项目。
  > 
  {style="tip"}

### 配置聚合模块 {id=set-up-the-umbrella-module}

以下步骤介绍常规配置方法。要查看同时包含库仓库和 iOS 应用仓库的完整示例项目，请参阅 [ios-side-umbrella](https://github.com/kotlin-hands-on/ios-side-umbrella) 示例。

1. 在各库的仓库中发布库时，包含相应的 iOS 目标，例如 `iosArm64` 和
   `iosSimulatorArm64`。请参阅 [](multiplatform-publish-lib-setup.md)。
2. 在 iOS 应用仓库中创建一个包含 `umbrella` 模块的 Gradle 项目。
   为它生成 [Gradle Wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html)，然后提交
   Wrapper 文件，以便 Xcode 无需单独安装 Gradle 即可运行 `./gradlew`。
   在 `settings.gradle.kts` 文件中添加这些库的发布仓库：

    ```kotlin
    dependencyResolutionManagement {
        repositories {
            mavenCentral()

            // Your internal repository with the published libraries
            maven("https://maven.example.com/releases")
        }
    }

    rootProject.name = "ios-app"
    include(":umbrella")
    ```

3. 在版本目录（例如 `gradle/libs.versions.toml`）中声明各个库的版本。
   这个文件定义了 iOS 应用使用的各个库的版本，类似于直接依赖项的锁文件：

    ```toml
    [versions]
    kotlin = "%kotlinVersion%"
    feature-a = "1.4.0"
    feature-b = "2.0.1"

    [libraries]
    feature-a = { module = "com.example:feature-a", version.ref = "feature-a" }
    feature-b = { module = "com.example:feature-b", version.ref = "feature-b" }

    [plugins]
    kotlin-multiplatform = { id = "org.jetbrains.kotlin.multiplatform", version.ref = "kotlin" }
    ```

4. 在 `umbrella/build.gradle.kts` 文件中将这些库声明为依赖项，并导出 Swift 代码要调用其 API 的库。
   本示例完整导出 `feature-a`，不导出 `feature-b`：

    <tabs group="ios-export">
    <tab title="Objective-C 导出" group-key="objc">

    ```kotlin
    plugins {
        alias(libs.plugins.kotlin.multiplatform)
    }

    kotlin {
        listOf(
            iosArm64(),
            iosSimulatorArm64(),
        ).forEach { iosTarget ->
            iosTarget.binaries.framework {
                // Name of the module imported in Swift code
                baseName = "Shared"
                isStatic = true
                // Only exported libraries are fully available in Swift
                export(libs.feature.a)
            }
        }

        sourceSets {
            commonMain.dependencies {
                // Exported libraries must be api() dependencies
                api(libs.feature.a)
                // Not exported
                implementation(libs.feature.b)
            }
        }
    }
    ```

    </tab>
    <tab title="Swift 导出（Beta）" group-key="swift">

    ```kotlin
    plugins {
        alias(libs.plugins.kotlin.multiplatform)
    }

    kotlin {
        iosArm64()
        iosSimulatorArm64()

        export {
            @OptIn(ExperimentalSwiftExportDsl::class)
            swift {
                // Name of the module imported in Swift code
                moduleName = "Shared"

                xcodeIntegration {
                    reconfigureDependencies()
                }
            }
        }

        sourceSets {
            commonMain.dependencies {
                // api() dependencies are fully exported to Swift
                api(libs.feature.a)
                // implementation() dependencies are not fully exported
                implementation(libs.feature.b)
            }
        }
    }
    ```

    详情请参阅[通过 Swift 导出与 Swift 互操作](https://kotlinlang.org/docs/native-swift-export.html)。

    </tab>
    </tabs>

    > 将依赖项导出到框架会禁用该依赖项的死代码消除。
    > 这是 Kotlin/Native 的通用行为。
    > 为了减小影响，请只导出 Swift 代码要调用其 API 的库，其他库则作为普通依赖项添加。
    > 请参阅[将依赖项导出到二进制文件](multiplatform-build-native-binaries.md#export-dependencies-to-binaries)。
    >
    {style="note"}

5. 向聚合模块添加一个空的 Kotlin 文件，例如 `umbrella/src/commonMain/kotlin/Umbrella.kt`。
   如果模块中没有任何源文件，Gradle 就无法从该模块组装框架。
6. 将框架接入 Xcode 项目（参阅 [](multiplatform-direct-integration.md#connect-the-framework-to-your-project)）。
   为此，请在运行脚本的 `cd` 命令中指定仓库内 Gradle 项目根目录的路径，
   并在 `./gradlew` 命令中指定聚合模块的名称。例如：

    <tabs group="ios-export">
    <tab title="Objective-C 导出" group-key="objc">

    ```bash
    if [ "YES" = "$OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED" ]; then
        echo "Skipping Gradle build task invocation due to OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED environment variable set to \"YES\""
        exit 0
    fi
    cd "$SRCROOT/.."
    ./gradlew :umbrella:embedAndSignAppleFrameworkForXcode
    ```

    </tab>
    <tab title="Swift 导出（Beta）" group-key="swift">

    ```bash
    if [ "YES" = "$OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED" ]; then
        echo "Skipping Gradle build task invocation due to OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED environment variable set to \"YES\""
        exit 0
    fi
    cd "$SRCROOT/.."
    ./gradlew :umbrella:embedSwiftExportForXcode
    ```

    </tab>
    </tabs>

此后，Swift 代码就可以通过 `import Shared` 使用所有已导出库的 API。

## 管理变更和版本 {id=manage-changes-and-versions}

各个库独立更新时，明确的版本管理规则有助于库团队和 iOS 团队避免意外情况。

### 对库采用语义化版本控制 {id=version-libraries-semantically}

对每个库采用[语义化版本控制](https://semver.org/)，并将 Swift 可见的所有公开 API 都纳入库的 API 契约，按契约处理其变更。

要在发布前检测 Kotlin API 的意外变更，可以在库项目中启用[二进制兼容性验证](https://kotlinlang.org/docs/gradle-binary-compatibility-validation.html)。如果聚合模块解析出的库版本高于构建另一个库时所依赖的版本，该功能会通过检查库的 Kotlin ABI 来帮助避免兼容性问题。它不会检查为框架生成的 Objective-C 和 Swift API。

### 避免库之间的名称冲突 {id=avoid-name-clashes-between-libraries}

框架的 Swift API 由所有导出的库共同生成。Objective-C 不支持包，因此，如果两个库中包含同名的类，编译器就会重命名这些类，而重命名算法可能随 Kotlin 版本而变化。这样一来，在一个库中添加类就可能改变另一个库中某些类的 Swift 名称。请参阅[名称转换](https://kotlinlang.org/docs/native-objc-interop.html#name-translation)。

为避免这种情况，各库的开发团队应约定统一的命名规则，例如为每个库分配一个前缀，或通过 [`@ObjCName` 注解](https://kotlinlang.org/docs/native-objc-interop.html#change-declaration-names)设置稳定的 Swift 名称。此外，在发布前先在 iOS 应用中试用新版本的库也很有帮助，具体做法见[使用尚未发布的库变更进行开发](#develop-against-unpublished-library-changes)。

目前处于 Beta 阶段的 Swift 导出功能会将每个 Kotlin 模块分别公开为独立的 Swift 模块，从而避免将所有名称放在同一层级。详情请参阅[通过 Swift 导出与 Swift 互操作](https://kotlinlang.org/docs/native-swift-export.html)。

### 一次更新一个库 {id=update-one-library-at-a-time}

在 iOS 仓库中分别提交各个库的版本更新。这样既能控制每次改动的规模，又能明确哪个库引入了问题，还可以单独回退某项更新。支持 Gradle 版本目录的依赖更新工具可以在库发布新版本时自动提出这些更改。

聚合模块还会为各个库共用的每个依赖项解析出一个版本。构建该模块时，必须使用能够读取所有这些库的 Kotlin 版本。有关如何保持这些版本兼容，请参阅 [](multiplatform-project-code-sharing-workflow.md#keeping-track-of-versions-of-consumed-libraries)。

## 多个 iOS 应用使用不同的库组合 {id=multiple-ios-apps-with-different-sets-of-libraries}

当多个 iOS 应用使用 Kotlin Multiplatform 库时，每个应用仓库都有自己的聚合模块。每个聚合模块只声明该应用所需的库，并独立于其他应用锁定各库的版本：

<!-- TODO: diagram of several iOS app repositories with their own umbrella modules, see the KEDOC-337 report -->

* 应用不会包含未使用的库的代码。
* 每个应用按自己的计划采用库的新版本。
* 库的开发团队无需了解哪些应用使用其库即可发布新版本。

不要在同一个应用中添加多个聚合框架。如果应用包含多个使用 Kotlin 代码的 Swift 模块或包，请将一个聚合框架接入应用，让这些模块共用它。有关本地 Swift 包，请参阅 [](multiplatform-spm-local-integration.md)。

## 便于团队协调的工作流 {id=workflows-that-help-coordination-between-teams}

将聚合模块放在 iOS 应用仓库中时，典型的更新流程如下：

1. 库的开发团队修改代码，递增库版本号并发布新版本。
2. 库的开发团队或自动化工具在 iOS 应用仓库中发起变更请求，
   更新版本目录中的库版本。
3. iOS 团队审查变更。如果 API 有改动，就相应地调整 Swift 代码，然后根据自己的进度合并变更。

库团队和 iOS 团队不必同步发布。每个库都按自己的计划发布，每个 iOS 应用也按自己的计划采用新版本。

### 使用尚未发布的库变更进行开发 {id=develop-against-unpublished-library-changes}

如果某项改动同时涉及库和 iOS 应用，无需发布新版本的库，也可以在 iOS 应用中测试该改动：

* 使用 `publishToMavenLocal` 任务将库发布到本地 Maven 仓库，在 iOS 应用的 Gradle 项目的仓库列表中添加 `mavenLocal()`，
  然后在版本目录中设置本地版本。
* 也可以在 `settings.gradle.kts` 文件中
  使用 `includeBuild()` 将库项目作为[复合构建](https://docs.gradle.org/current/userguide/composite_builds.html)的一部分
  引入 iOS 应用的 Gradle 项目中。如果所引入的构建中的项目与
  已发布的库具有相同的组名和名称，Gradle 就会从源码构建库，无需下载已发布的构件。
  Gradle 会配置整个引入的构建，因此本机需要具备该构建所需的全部条件。
  例如，如果库面向 Android，本机就需要安装 Android SDK。

你无需单独管理这些调整。可以将它们放入 Gradle [初始化脚本](https://docs.gradle.org/current/userguide/init_scripts.html)中，让 Xcode 构建阶段仅在 Debug 配置下通过 `--init-script` 传入该脚本。不使用该初始化脚本的构建（如发布构建）会继续使用已发布的版本。

### 持续集成 {id=continuous-integration}

将聚合模块放在各应用的仓库中时：

* 在库仓库中，CI 会为库支持的所有目标（包括 iOS）构建并测试该库，
  然后发布新版本。
* 在 iOS 应用仓库中，CI 照常构建应用。聚合框架会在 Xcode 构建过程中生成，
  因此无需单独的构建或下载框架步骤。

## 下一步 {id=what-s-next}

* [配置将依赖项导出到 Apple 二进制文件的方式](multiplatform-build-native-binaries.md#export-dependencies-to-binaries)
* [配置与 Xcode 的直接集成](multiplatform-direct-integration.md)
* [了解其他仓库配置](multiplatform-project-repository-configurations.md)
