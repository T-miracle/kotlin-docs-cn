[//]: # (title: App Store 隐私清单)

如果要向 App Store 提交的应用使用了[需要说明使用理由的 API](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api)，App Store Connect 可能会发出警告，提示应用的隐私清单存在问题：

![缺少 API 使用理由声明的警告](app-store-required-reasons-warning.png){width=700}

Apple 生态系统中的任何应用都可能遇到这个问题，包括原生应用和 Kotlin Multiplatform 应用。应用可能通过第三方库或 SDK 间接调用了需要说明使用理由的 API，因此你很难直接察觉。Kotlin Multiplatform 框架也可能调用了这类 API。

本文介绍该问题的成因及应对方法。

> 本文反映了 Kotlin 团队目前对该问题的理解。随着我们进一步了解已获认可的解决方案和变通方法，我们会更新本文。
>
{style="tip"}

## 问题的起因 {id="what-s-the-issue"}

Apple 在 [2024 年春季更新了 App Store 的应用提交要求](https://developer.apple.com/news/?id=r1henawx)。如果应用使用了特定 API，却未在隐私清单中说明使用理由，[App Store Connect](https://appstoreconnect.apple.com) 将不再接受该应用。

系统会自动分析应用代码，并通过电子邮件发送问题清单，无需人工审核。邮件会提到“ITMS-91053：缺少 API 声明”，并列出应用中使用的所有[需要说明使用理由的 API](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api)。

理想情况下，应用使用的所有 SDK 都会提供自己的隐私清单文件，你无需额外处理。但如果部分依赖项没有提供清单，应用在提交到 App Store 时就可能收到警告。

## 如何解决这个问题 {id="how-to-resolve"}

提交应用后，如果收到 App Store 发来的详细错误列表，可以按照以下 Apple 文档为应用创建隐私清单文件：

* [隐私清单文件概述](https://developer.apple.com/documentation/bundleresources/privacy-manifest-files)
* [在隐私清单中说明数据使用情况](https://developer.apple.com/documentation/bundleresources/describing-data-use-in-privacy-manifests)
* [声明需要说明使用理由的 API 的使用情况](https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api)

最终生成的文件是一组字典。对于访问的每类 API，你可以从给定列表中选择一个或多个使用理由。编辑 `.xcprivacy` 文件时，Xcode 提供可视化界面，并在下拉列表中列出各字段的有效值。

可以使用[专用工具](#find-usages-of-required-reason-apis)查找 Kotlin 框架对这类 API 的调用，还可以使用[插件](#place-the-xcprivacy-file-in-your-kotlin-artifacts)将 `.xcprivacy` 文件与 Kotlin 构件一起打包。

如果添加隐私清单后仍无法满足 App Store 的要求，或者不确定如何操作，请在[此 YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-67603)中详细说明你的情况。

## 查找需要说明使用理由的 API 调用 {id="find-usages-of-required-reason-apis"}

应用中的 Kotlin 代码或某个依赖项可能需要调用 `platform.posix` 等库中的 API，例如 `fstat`：

```kotlin
import platform.posix.fstat

fun useRequiredReasonAPI() {
    fstat(...)
}
```

有时很难确定究竟是哪些依赖项调用了需要说明使用理由的 API。为此，我们开发了一个简单的工具。

要使用它，请在项目中定义 Kotlin 框架的目录中运行以下命令：

```shell
/usr/bin/python3 -c "$(curl -fsSL https://github.com/JetBrains/kotlin/raw/rrf_v0.0.1/libraries/tools/required-reason-finder/required_reason_finder.py)"
```

你也可以单独[下载这个脚本](https://github.com/JetBrains/kotlin/blob/rrf_v0.0.1/libraries/tools/required-reason-finder/required_reason_finder.py)，仔细研究后，使用 `python3` 来运行它。

## 将 .xcprivacy 文件打包到 Kotlin 构件中 {id="place-the-xcprivacy-file-in-your-kotlin-artifacts"}

如果你需要将 `PrivacyInfo.xcprivacy` 文件与你的 Kotlin 构件一起打包，可以使用 `apple-privacy-manifests` 插件：

```kotlin
plugins {
    kotlin("multiplatform")
    kotlin("apple-privacy-manifests") version "1.0.0"
}

kotlin {
    privacyManifest {
        embed(
            privacyManifest = layout.projectDirectory.file("PrivacyInfo.xcprivacy").asFile,
        )
    }
}
```

该插件会将隐私清单文件复制到[相应的输出目录](https://developer.apple.com/documentation/bundleresources/adding-a-privacy-manifest-to-your-app-or-third-party-sdk?language=objc)。

## 已知的 API 使用情况 {id="known-usages"}

### Compose Multiplatform {id="compose-multiplatform"}

使用 Compose Multiplatform 时，生成的二进制文件可能包含 `fstat`、`stat` 和 `mach_absolute_time` 函数。虽然 Compose Multiplatform 不会用它们跟踪或识别用户，也不会将相关数据传出设备，但 Apple 仍可能要求说明这些 API 的使用理由。

如果需要说明 `stat` 和 `fstat` 的使用理由，可以填写 `0A2A.1`。对于 `mach_absolute_time`，可以填写 `35F9.1`。

如需了解有关 Compose Multiplatform 中使用的 API 的更多详细信息，请关注[此议题](https://github.com/JetBrains/compose-multiplatform/issues/4738)。

### Kotlin/Native 1.9.10 及更早版本的运行时 {id="kotlin-native-runtime-in-versions-1-9-10-or-earlier"}

Kotlin/Native 运行时中的 `mimalloc` 分配器使用了 `mach_absolute_time` API。Kotlin 1.9.10 及更早版本默认使用该分配器。

我们建议将 Kotlin 升级到 1.9.20 及更高版本。如果无法进行升级，可以更换内存分配器。为此，请在当前的 Gradle 构建脚本中设置 `-Xallocator=custom` 以使用自定义内存分配器，或者设置 `-Xallocator=std` 以使用系统默认的内存分配器。

如需更多信息，请参阅 [Kotlin/Native 内存管理](https://kotlinlang.org/docs/native-memory-manager.html)。
