[//]: # (title: Kotlin/Native 支持的目标平台和主机)

本文介绍 Kotlin/Native 编译器支持的目标平台和构建主机。

> 受支持的目标平台和主机列表、支持级别数量及各级别的特性都可能随时间调整。
>
{style="tip"}

## 目标平台的支持级别 {id="target-tiers"}

Kotlin/Native 编译器支持多种目标平台。为了明确各平台获得的支持，我们根据编译器对各平台的支持程度将其划分为几个级别。

各级别表格的列含义如下。

* **Gradle 目标名称**是 Kotlin Multiplatform Gradle 插件用来启用目标平台的[目标名称](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#targets)。
* **目标三元组**是按[编译器常用](https://clang.llvm.org/docs/CrossCompilation.html#target-triple)的 `<architecture>-<vendor>-<system>-<abi>` 格式表示的目标名称。
* **运行测试**表示用户能否直接在 Gradle 和 IDE 中运行该平台的测试。请注意区分此项与 Kotlin 团队针对目标平台本身运行的 CI 测试。
  
  此功能仅适用于与目标平台匹配的原生主机。例如，只有在 ARM64 架构的 macOS 主机上才能运行 `macosArm64` 和 `iosArm64` 测试。

### 第 1 级 {id="tier-1"}

* 定期在 CI 中验证该目标平台能否正常编译和运行程序。
* 我们保证不同编译器版本之间的源码兼容性和[二进制兼容性](https://youtrack.jetbrains.com/issue/KT-42293)。

| Gradle 目标名称 | 目标三元组 | 运行测试 | 说明 |
|-------------------------|-------------------------------|---------------|---------------------------------------------------------------|
| 以下仅限 macOS 主机 | | | |
| `macosArm64`            | `aarch64-apple-macos`         | ✅            | 搭载 Apple 芯片的 macOS 12.0 及更高版本         |
| `iosSimulatorArm64`     | `aarch64-apple-ios-simulator` | ✅            | Apple 芯片平台上的 iOS 15.0 及更高版本模拟器 |
| `iosArm64`              | `aarch64-apple-ios`           |               | ARM64 平台上的 iOS 和 iPadOS 15.0 及更高版本        |

### 第 2 级 {id="tier-2"}

* 定期在 CI 中验证该目标平台能否正常编译程序，但不一定会自动测试程序能否运行。
* 我们会尽力确保不同编译器版本之间的源码兼容性和[二进制兼容性](https://youtrack.jetbrains.com/issue/KT-42293)。

| Gradle 目标名称 | 目标三元组 | 运行测试 | 说明 |
|-------------------------|-----------------------------------|---------------|------------------------------------------------------------------|
| `linuxX64`              | `x86_64-unknown-linux-gnu`        | ✅            | x86_64 平台上的 Linux                                        |
| `linuxArm64`            | `aarch64-unknown-linux-gnu`       |               | ARM64 平台上的 Linux                                         |
| 以下仅限 macOS 主机 | | | |
| `watchosSimulatorArm64` | `aarch64-apple-watchos-simulator` | ✅            | Apple 芯片平台上的 watchOS 8.0 及更高版本模拟器 |
| `watchosArm64`          | `arm64_32-apple-watchos`          |               | 采用 ILP32 数据模型的 ARM64 平台上的 watchOS 8.0 及更高版本        |
| `tvosSimulatorArm64`    | `aarch64-apple-tvos-simulator`    | ✅            | Apple 芯片平台上的 tvOS 15.0 及更高版本模拟器   |
| `tvosArm64`             | `aarch64-apple-tvos`              |               | ARM64 平台上的 tvOS 15.0 及更高版本                     |

### 第 3 级 {id="tier-3"}

* 不保证在 CI 中测试该目标平台。
* 虽然这些平台很少出现破坏兼容性的变更，但我们无法保证不同编译器版本之间的源码兼容性和二进制兼容性。

> 第 3 级目标平台已不再积极开发，可能存在破坏现有功能的问题。请谨慎使用。
> 
{style="warning"}

| Gradle 目标名称 | 目标三元组 | 运行测试 | 说明 |
|-------------------------|----------------------------------|---------------|------------------------------------------------------------------------------------------|
| `mingwX64` | `x86_64-pc-windows-gnu` | ✅ | 使用 [MinGW](https://www.mingw-w64.org) 兼容层的 64 位 Windows 10 及更高版本 |
| 以下仅限 macOS 主机 | | | |
| `watchosDeviceArm64`    | `aarch64-apple-watchos`          |               | ARM64 平台上的 watchOS 8.0 及更高版本                                           |
| `iosX64`                | `x86_64-apple-ios-simulator`     |               | x86-64 平台上的 iOS 15.0 及更高版本模拟器                                   |

### 已弃用的目标平台 {id="deprecated-targets"}

以下目标平台已弃用，计划在后续版本中移除。

| 目标平台 | 开始弃用的版本 | 说明 |
|----------------------|-------------------|-----------------------------------------------------------------------|
| `androidNativeArm32` | Kotlin 2.5.0 | ARM32 平台上的 [Android NDK](https://developer.android.com/ndk) |
| `androidNativeArm64` | Kotlin 2.5.0 | ARM64 平台上的 [Android NDK](https://developer.android.com/ndk) |
| `androidNativeX86` | Kotlin 2.5.0 | x86 平台上的 [Android NDK](https://developer.android.com/ndk) |
| `androidNativeX64` | Kotlin 2.5.0 | x86_64 平台上的 [Android NDK](https://developer.android.com/ndk) |
| `watchosArm32`       | Kotlin 2.4.20     | ARM32 平台上的 watchOS 设备                             |
| `macosX64`           | Kotlin 2.3.20     | x86_64 平台上的 macOS                                      |
| `watchosX64`         | Kotlin 2.3.20     | x86_64 平台上的 64 位 watchOS 模拟器                   |
| `tvosX64`            | Kotlin 2.3.20     | x86_64 平台上的 tvOS 模拟器                             |
| `linuxArm32Hfp`      | Kotlin 1.8.20     | ARM32 平台上的 Linux                                             |

### 支持较低版本的 Apple 目标平台 {id="supporting-lower-apple-target-versions"}

目前，Apple 目标平台默认支持的最低系统版本如下。

* iOS 和 tvOS 为 15.0。
* macOS 为 12.0。
* watchOS 为 8.0。

如果项目需要支持低于默认值的版本，请在构建文件中使用 `freeCompilerArgs` 选项。

```kotlin
kotlin {
    targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget>().configureEach {
        binaries.configureEach {
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.ios=14.0"
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.macos=11.0"
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.tvos=14.0"
            freeCompilerArgs += "-Xoverride-konan-properties=minVersion.watchos=7.0"
        }
    }
}
```

### 给库作者的建议 {id="for-library-authors"}

建议库作者将测试范围和支持承诺控制在 Kotlin/Native 编译器自身提供的范围内。决定支持哪些原生目标平台时，可以采用以下策略。

* 支持第 1、2、3 级中的所有目标平台。
* 定期测试第 1、2 级中可以直接运行测试的平台。

Kotlin 团队在 [kotlinx.coroutines](coroutines-guide.md) 和 [kotlinx.serialization](serialization.md) 等官方 Kotlin 库中就采用了这种策略。

## 主机 {id="hosts"}

Kotlin/Native 编译器支持以下主机。

| 主机操作系统 | 构建最终二进制文件 | 生成 `.klib` 构件 |
|----------------------------------------------------|------------------------------------------------|------------------------------------------------------------------------|
| 搭载 Apple 芯片的 macOS（ARM64） | 所有受支持的目标平台 | 所有受支持的目标平台 |
| 搭载 Intel 芯片的 macOS（x86_64） | 所有受支持的目标平台 | 所有受支持的目标平台 |
| x86_64 架构的 Linux | 除 Apple 平台外的所有受支持目标平台 | 所有受支持的目标平台，但 Apple 平台要求没有 cinterop 依赖项 |
| x86_64 架构的 Windows（MinGW 工具链） | 除 Apple 平台外的所有受支持目标平台 | 所有受支持的目标平台，但 Apple 平台要求没有 cinterop 依赖项 |

### 构建最终二进制文件 {id="building-final-binaries"}

只有在 _受支持的主机_ 上才能为[受支持的目标平台](#target-tiers)编译最终二进制文件。例如，在 FreeBSD 或 ARM64 架构的 Linux 主机上无法执行此操作。

在 Linux 和 Windows 上也无法为 Apple 目标平台构建最终二进制文件。

### 生成 `.klib` 构件 {id="producing-klib-artifacts"}

一般来说，Kotlin/Native 允许在任意 _受支持的主机_ 上为受支持的目标平台生成 `.klib` 构件。

不过，在 Linux 和 Windows 上为 Apple 目标平台生成构件仍有一些限制。如果项目使用了[cinterop 依赖项](native-c-interop.md)（包括 [CocoaPods](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)），就必须使用 macOS 主机。

例如，只有在项目没有 cinterop 依赖项时，才能在 x86_64 架构的 Windows 计算机上为 `macosArm64` 目标生成 `.klib` 文件。

## 后续步骤 {id="what-s-next"}

* [构建最终的原生二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)
* [面向 Apple 平台编译](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-lib-setup.html#compilation-for-apple-targets)
