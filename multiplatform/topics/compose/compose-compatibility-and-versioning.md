[//]: # (title: 兼容性与版本)

Compose Multiplatform、Kotlin 和 Jetpack Compose 各自独立发布。本页介绍 Compose Multiplatform 的版本、Compose 的发布周期以及组件兼容性。有关支持的 IDE 版本，请参见 [](recommended-ides.md)。

Compose Multiplatform 基于 Kotlin Multiplatform 构建，因此也受到 [](multiplatform-compatibility-guide.md) 中列出的 Kotlin Multiplatform Gradle 插件、Gradle、Android Gradle 插件和 Xcode 版本兼容性的影响。

## 支持的平台 {id=supported-platforms}

Compose Multiplatform %org.jetbrains.compose% 支持以下平台。

| 平台 | 最低版本 |
|----------|------------------------------------------------------------------------------------------------------|
| Android | Android 5.0（API 级别 21） |
| iOS      | iOS 14                                                                                               |
| macOS    | macOS 13 arm64                                                                                       |
| Windows  | Windows 10 (x86-64, arm64)                                                                           |
| Linux    | Ubuntu 20.04 (x86-64, arm64)                                                                         |
| Web | [支持 WasmGC](https://kotlinlang.org/docs/wasm-faq.html#which-browsers-support-kotlin-wasm) 的浏览器 |

> Compose Multiplatform 的所有版本均仅支持 64 位平台。
> 
{style="note"}

## Kotlin 兼容性 {id=kotlin-compatibility}

最新版 Compose Multiplatform 始终兼容最新版 Kotlin，无需手动对齐版本。请注意，使用其中任一产品的 EAP 版本仍可能遇到稳定性问题。

使用 Compose Multiplatform 时，必须应用与 Kotlin Multiplatform 插件版本相同的 Compose 编译器 Gradle 插件。详情请参见 [](compose-compiler.md#migrating-a-compose-multiplatform-project)。

从 Compose Multiplatform 1.8.0 开始，该界面框架已全面迁移到 K2 编译器。要使用最新版 Compose Multiplatform，请遵循以下要求。

 * 项目至少使用 Kotlin 2.1.0。
 * 如果项目依赖基于 Compose Multiplatform 的库，请确保这些库使用 Kotlin 2.1.0 或更高版本编译。
 * 如果项目面向 iOS、Web 等支持能力快速演进的平台，请升级到 Kotlin **2.2.20**。
 
在所有依赖项都完成更新之前，如果遇到向后兼容性问题，可以暂时在 Gradle 构建文件中使用 [`disableNativeCache`](multiplatform-dsl-reference.md#binaries) DSL 关闭 Gradle 缓存。这样能确保与旧版库兼容，但会延长编译时间。

## Compose Multiplatform 桌面版的限制 {id=limitations-of-compose-multiplatform-for-desktop-releases}

由于 [Skia](https://skia.org/) 绑定采用的内存管理方式，Compose Multiplatform 桌面版仅支持 JDK 11 及更高版本。

还需注意以下限制。
* 受 [`jpackage`](https://docs.oracle.com/en/java/javase/17/docs/specs/man/jpackage.html) 限制，打包原生发行版时仅支持 JDK 17 及更高版本。
* 使用 OpenJDK 11.0.12 在 macOS 上切换键盘布局时存在一个已知[问题](https://github.com/JetBrains/compose-multiplatform/issues/940)。在 OpenJDK 11.0.15 中无法复现该问题。

## Jetpack Compose 和 Compose Multiplatform 的发布周期 {id=jetpack-compose-and-compose-multiplatform-release-cycles}

Compose Multiplatform 与 Google 开发的 Android 框架 [Jetpack Compose](https://developer.android.com/jetpack/compose) 共享大量代码。我们会配合 Jetpack Compose 的发布周期安排 Compose Multiplatform 的发布，以便充分测试共享代码并确保其稳定性。

Jetpack Compose 发布新版本后，我们会依次执行以下步骤。

1. 以该版本的发布提交为基础，开发下一个版本的 [Compose Multiplatform](https://github.com/JetBrains/androidx)。
2. 添加对平台新特性的支持。
3. 确保所有平台上的功能稳定。
4. 发布新版 Compose Multiplatform。

Compose Multiplatform 通常会在对应的 Jetpack Compose 版本发布后 1 至 3 个月发布。

### Compose Multiplatform 开发版 {id=development-versions-of-compose-multiplatform}

Compose Multiplatform 编译器插件的开发版（例如 `1.8.2+dev2544`）没有固定的构建时间表，用于在正式版本发布之间测试更新。

这些构建不会发布到 [Maven Central](https://central.sonatype.com/)。要使用它们，请在仓库列表中添加以下一行。

```kotlin
maven("https://redirector.kotlinlang.org/maven/compose-dev")
```

### 使用的 Jetpack Compose 制品 {id=jetpack-compose-artifacts-used}

为 Android 构建应用时，Compose Multiplatform 使用 Google 发布的制品。

下表列出了各版本 Compose Multiplatform 使用的 Jetpack Compose 制品版本。

| Compose Multiplatform 版本 | Jetpack Compose 版本 |
|-----------------------------------------------------------------------------------|-------------------------|
| [1.13.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.13.0) | 1.13.0                  |
| [1.12.2](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.12.2) | 1.12.1                  |
| [1.11.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.11.1) | 1.11.2                  |
| [1.10.3](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.10.3) | 1.10.5                  |
| [1.9.3](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.9.3)   | 1.9.4                   |
| [1.8.2](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.8.2)   | 1.8.2                   |
| [1.7.3](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.7.3)   | 1.7.6                   |
| [1.7.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.7.1)   | 1.7.5                   |
| [1.7.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.7.0)   | 1.7.1                   |
| [1.6.11](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.6.11) | 1.6.7                   |
| [1.6.10](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.6.10) | 1.6.7                   |
| [1.6.2](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.6.2)   | 1.6.4                   |   
| [1.6.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.6.1)   | 1.6.3                   |
| [1.6.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.6.0)   | 1.6.1                   |
| [1.5.12](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.5.12) | 1.5.4                   |
| [1.5.11](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.5.11) | 1.5.4                   |
| [1.5.10](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.5.10) | 1.5.4                   |
| [1.5.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.5.1)   | 1.5.0                   |
| [1.5.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.5.0)   | 1.5.0                   |
| [1.4.3](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.4.3)   | 1.4.3                   |
| [1.4.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.4.1)   | 1.4.3                   |
| [1.4.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.4.0)   | 1.4.0                   |
| [1.3.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.3.1)   | 1.3.3                   |
| [1.3.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.3.0)   | 1.3.3                   |
| [1.2.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.2.1)   | 1.2.1                   |
| [1.2.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.2.0)   | 1.2.1                   |
| [1.1.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.1.1)   | 1.1.0                   |
| [1.1.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.1.0)   | 1.1.0                   |
| [1.0.1](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.0.1)   | 1.1.0-beta02            |
| [1.0.0](https://github.com/JetBrains/compose-multiplatform/releases/tag/v1.0.0)   | 1.1.0-beta02            |
