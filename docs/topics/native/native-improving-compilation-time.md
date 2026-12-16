[//]: # (title: 缩短编译时间的技巧)

<show-structure depth="1"/>

Kotlin/Native 编译器一直在通过更新改进性能。使用最新版编译器并合理配置构建环境，可以显著缩短包含 Kotlin/Native 目标的项目的编译时间。

下面介绍几种加快 Kotlin/Native 编译速度的方法。

## 一般建议 {id="general-recommendations"}

### 使用最新版 Kotlin {id="use-the-latest-version-of-kotlin"}

这样可以始终享受最新的性能改进。当前的 Kotlin 最新版本是 %kotlinVersion%。

### 避免创建过大的类 {id="avoid-creating-huge-classes"}

尽量避免创建过大的类，因为编译这些类以及在运行时加载它们都会花费较长时间。

### 在多次构建之间保留已下载和缓存的组件 {id="preserve-downloaded-and-cached-components-between-builds"}

编译项目时，Kotlin/Native 会将所需组件下载到 `$USER_HOME/.konan` 目录，并在此缓存部分编译结果。后续编译时，编译器会复用该目录中的内容，从而缩短编译时间。

在 Docker 等容器或持续集成系统中构建时，编译器可能每次都需要重新创建 `~/.konan` 目录。为避免这一步，请配置构建环境，让多次构建能够共用 `~/.konan` 目录。例如，可以通过 Gradle 属性 `konan.data.dir` 重新指定该目录的位置。

也可以在使用 `cinterop` 和 `konanc` 工具时，通过编译器选项 `-Xkonan-data-dir` 自定义目录路径。

## Gradle 配置 {id="gradle-configuration"}

由于首次使用 Gradle 编译时需要下载依赖项、构建缓存并执行其他额外步骤，通常会比后续编译耗时更长。要准确衡量实际编译时间，请至少构建两次项目。

下面介绍如何通过配置 Gradle 提高编译性能。

### 增大 Gradle 堆大小 {id="increase-gradle-heap-size"}

要增大[Gradle 堆大小](https://docs.gradle.org/current/userguide/performance.html#adjust_the_daemons_heap_size)，请在 `gradle.properties` 文件中添加 `org.gradle.jvmargs=-Xmx3g`。

如果使用[并行构建](https://docs.gradle.org/current/userguide/performance.html#parallel_execution)，可能需要通过 `org.gradle.workers.max` 属性或 `--max-workers` 命令行选项设置合适的工作单元数。默认值为 CPU 的可用处理器数量。

### 只构建必要的二进制文件 {id="build-only-necessary-binaries"}

除非确有需要，否则请避免运行 `build` 或 `assemble` 等构建整个项目的 Gradle 任务。这些任务会反复构建相同的代码，延长编译时间。在 IntelliJ IDEA 中运行测试或从 Xcode 启动应用等常见场景下，Kotlin 工具会自动跳过不必要的任务。

如果使用了特殊的构建配置，或遇到其他非常规情况，可能需要自行选择任务。

* `linkDebug*`。开发期间通常只需要一个二进制文件来运行代码，因此执行对应的 `linkDebug*` 任务即可。
* `embedAndSignAppleFrameworkForXcode`。由于 iOS 模拟器和真机的处理器架构可能不同，Kotlin/Native 二进制文件通常以通用框架（fat framework）的形式分发。

  不过，本地开发时只为当前使用的平台构建 `.framework` 文件速度更快。要构建特定平台的框架，请使用 [embedAndSignAppleFrameworkForXcode](https://kotlinlang.org/docs/multiplatform/multiplatform-direct-integration.html#connect-the-framework-to-your-project) 任务。

### 只为必要的目标平台构建 {id="build-only-for-necessary-targets"}

同理，避免一次为所有原生平台构建二进制文件。例如，使用 `*XCFramework` 任务编译 [XCFramework](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html#build-xcframeworks) 时，会为所有目标平台构建相同的代码，所需时间会随目标平台数量成比例增加。

如果确实需要 XCFramework，可以减少目标平台的数量。例如，如果不在搭载 Intel 芯片的 Mac 上使用 iOS 模拟器运行项目，就不需要 `iosX64`。

> 不同目标平台的二进制文件由 `linkDebug*$Target` 和 `linkRelease*$Target` Gradle 任务构建。可以在构建日志中查找已执行的任务，或者使用 `--scan` 选项运行 Gradle 构建，再查看[Gradle 构建扫描报告](https://docs.gradle.org/current/userguide/build_scans.html)。
>
{style="tip"}

### 避免构建不必要的发布版二进制文件 {id="don-t-build-unnecessary-release-binaries"}

Kotlin/Native 支持[调试和发布](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html#declare-binaries)两种构建模式。发布模式会进行大量优化，耗时较长。编译发布版二进制文件所花的时间通常比调试版多一个数量级。

在日常开发中，通常只有正式发布时才需要这些优化。如果开发期间执行的任务名称包含 `Release`，可以考虑将其替换为 `Debug`。同样，可以用 `assembleSharedDebugXCFramework` 等任务代替 `assembleXCFramework`。

> 发布版二进制文件由 `linkRelease*` Gradle 任务构建。可以在构建日志中查找这些任务，或者使用 `--scan` 选项运行 Gradle 构建，再查看[Gradle 构建扫描报告](https://docs.gradle.org/current/userguide/build_scans.html)。
>
{style="tip"}

### 为发布版二进制文件启用缓存 {id="enable-caches-for-release-binaries"}
<primary-label ref="experimental-opt-in"/>

默认情况下，Kotlin/Native 使用链接时优化（LTO）模式编译发布版二进制文件，即将所有模块一起编译和优化。这样可以提高发布版二进制文件的运行速度，但会显著延长编译时间。

如果愿意舍弃部分编译器优化来换取更快的编译速度，可以在发布模式下启用缓存。请将以下两个选项都添加到 `gradle.properties` 文件中。

```properties
# Enables the compiler to use caches in release mode
kotlin.native.binary.enableReleaseBinaryCache=true
# Makes the Kotlin Gradle plugin invoke the compiler with `-Xauto-cache-from` and related options
kotlin.internal.native.enableReleaseBinaryCache=true
```

> 此功能正在积极开发中，运行时性能仍有提升空间。我们计划在后续 Kotlin 版本中进一步改进性能。
>
{style="warning"}

### 减小发布版二进制文件的体积 {id="reduce-the-size-of-release-binaries"}
<primary-label ref="experimental-opt-in"/>

要减小发布版二进制文件的体积并缩短构建时间，可以尝试[启用二进制选项](native-binary-options.md#how-to-enable) `smallBinary`。

此选项实际上会在 LLVM 编译阶段将编译器的默认优化参数设为 `-Oz`。该选项仍处于[实验阶段](components-stability.md#stability-levels-explained)，在某些情况下可能影响运行时性能。

### 避免使用传递导出 {id="don-t-use-transitive-export"}

使用 [`transitiveExport = true`](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html#export-dependencies-to-binaries) 在许多情况下会停用死代码消除，导致编译器不得不处理大量未使用的代码，延长编译时间。请改为显式调用 `export` 方法，仅导出所需的项目和依赖项。

### 避免导出过多模块 {id="don-t-export-modules-too-much"}

尽量避免不必要的[模块导出](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html#export-dependencies-to-binaries)。每多导出一个模块，都会延长编译时间并增大二进制文件的体积。

### 使用 Gradle 构建缓存 {id="use-gradle-build-caching"}

启用 Gradle 的[构建缓存](https://docs.gradle.org/current/userguide/build_cache.html)功能。

* **本地构建缓存**。在 `gradle.properties` 文件中添加 `org.gradle.caching=true`，或在命令行中运行构建时使用 `--build-cache` 选项。
* **远程构建缓存**。了解如何为持续集成环境[配置远程构建缓存](https://docs.gradle.org/current/userguide/build_cache.html#sec:build_cache_configure_remote)。

### 使用 Gradle 配置缓存 {id="use-gradle-configuration-cache"}

Gradle 的[配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html)通过缓存配置阶段的结果来提高构建性能。它还允许在同一项目中并行执行相互独立的任务，并隐式启用 `org.gradle.parallel` 属性，让不同项目的任务也可以[并行执行](https://docs.gradle.org/current/userguide/performance.html#sec:enable_parallel_execution)。

要使用 Gradle 配置缓存，请在 `gradle.properties` 文件中添加 `org.gradle.configuration-cache=true` 属性。

> 配置缓存还允许并行运行 `link*` 任务，这可能给计算机带来很大负载，尤其是在 CPU 核心数较多时。此问题的修复进展见 [KT-70915](https://youtrack.jetbrains.com/issue/KT-70915)。
>
{style="note"}

### 重新启用曾经停用的功能 {id="enable-previously-disabled-features"}

你可能曾为绕过构建问题而停用了某些 Kotlin/Native 功能。例如：

* `kotlin.native.disableCompilerDaemon=true` 停用[守护进程](https://docs.gradle.org/current/userguide/gradle_daemon.html)。
* `disableNativeCache` 停用[编译缓存](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#binaries)。

当初需要这些变通方案的问题可能已经解决。如果 `gradle.properties` 或 Gradle 构建文件中仍包含这些设置，请移除它们，再检查构建能否成功完成。

### 尝试增量编译 klib 构件 {id="try-incremental-compilation-of-klib-artifacts"}
<primary-label ref="beta"/>

启用增量编译后，如果项目模块生成的 `klib` 构件只有一部分发生变化，那么在进一步编译为二进制文件时，也只需重新编译部分 `klib` 内容。

此功能处于 [Beta](components-stability.md#stability-levels-explained) 阶段。要启用它，请在 `gradle.properties` 文件中添加以下选项。

```properties
kotlin.incremental.native=true
```

如果遇到问题，请[在 YouTrack 中提交问题](https://kotl.in/issue)。

## Windows 配置 {id="windows-configuration"}

Windows 安全中心可能会影响 Kotlin/Native 编译器的速度。可将默认位于 `%\USERPROFILE%` 下的 `.konan` 目录添加到 Windows 安全中心的排除项中。了解如何[向 Windows 安全中心添加排除项](https://support.microsoft.com/en-us/windows/add-an-exclusion-to-windows-security-811816c0-4dfd-af4a-47e4-c301afe13b26)。

## LLVM 配置 {id="llvm-configuration"}
<primary-label ref="advanced"/>

如果上述技巧未能缩短编译时间，可以考虑[自定义 LLVM 后端](native-llvm-passes.md)。
