[//]: # (title: 在不同平台间共享代码)

使用 Kotlin Multiplatform 时，可以利用 Kotlin 提供的机制共享代码：
 
* [在项目使用的所有平台之间共享代码](#share-code-on-all-platforms)。这种方式适合共享
适用于所有平台的通用业务逻辑。
* [在项目中的部分平台之间共享代码](#share-code-on-similar-platforms)。借助分层结构，
你可以在相似的平台上复用代码。

如果需要在共享代码中访问平台专属 API，请使用 Kotlin 的[预期声明与实际声明](multiplatform-expect-actual.md)机制。

## 在所有平台间共享代码 {id=share-code-on-all-platforms}

如果有适用于所有平台的通用业务逻辑，只需将代码放在通用源码集中共享，无需为每个平台重复编写。

![所有平台共享的代码](flat-structure.svg)

部分源码集依赖关系默认已配置。以下情况无需手动指定 `dependsOn` 关系：
* `jvmMain`、`macosArm64Main` 等平台专属源码集对通用源码集的依赖。
* 特定目标的 `main` 与 `test` 源码集之间的依赖，例如 `androidMain` 与 `androidUnitTest` 之间的依赖。

如果需要在共享代码中访问平台专属 API，请使用 Kotlin 的[预期声明与实际声明](multiplatform-expect-actual.md)机制。

## 在相似平台间共享代码 {id=share-code-on-similar-platforms}

你经常需要创建多个原生目标，而这些目标往往可以复用大量通用逻辑和第三方 API。

例如，典型的 iOS 多平台项目有两个与 iOS 相关的目标，一个面向 iOS ARM64 设备，另一个面向 x64 模拟器。它们各有专属的平台源码集，但实际上很少需要为真机和模拟器编写不同的代码，两者的依赖项也基本相同。因此，可以在这两个目标间共享 iOS 专属代码。

在这种配置中，理想的做法是为两个 iOS 目标提供一个共享源码集，让其中的 Kotlin/Native 代码仍然能直接调用真机和模拟器都支持的所有 API。

此时，你可以通过以下任一方式使用[分层结构](multiplatform-hierarchy.md)，在项目的原生目标间共享代码：

* [使用默认层次结构模板](multiplatform-hierarchy.md#default-hierarchy-template)
* [手动配置层次结构](multiplatform-hierarchy.md#manual-configuration)

详细了解[在库中共享代码](#share-code-in-libraries)和[接入平台专属库](#connect-platform-specific-libraries)。

## 在库中共享代码 {id=share-code-in-libraries}

借助分层项目结构，库也能为部分目标提供通用 API。[发布库](multiplatform-publish-lib-setup.md)时，中间源码集的 API 和项目结构信息会一同嵌入库构件。使用该库时，项目中的每个中间源码集只能访问库中其所有目标都支持的 API。

以 `kotlinx.coroutines` 仓库中的以下源码集层次结构为例：

![库的层次结构](lib-hierarchical-structure.svg)

`concurrent` 源码集声明了 runBlocking 函数，并会编译到 JVM 和原生目标。`kotlinx.coroutines` 库更新为分层项目结构并发布后，你就可以在 JVM 和原生目标共享的源码集中依赖该库并调用 `runBlocking`，因为这个源码集的目标组合与库中 `concurrent` 源码集的“目标签名”相匹配。

## 接入平台专属库 {id=connect-platform-specific-libraries}

要共享更多原生代码，避免受到平台专属依赖项的限制，可以使用 Foundation、UIKit 和 POSIX 等[平台库](https://kotlinlang.org/docs/native-platform-libs.html)。这些库随 Kotlin/Native 一起分发，在共享源码集中默认可用。

此外，如果项目使用了 [Kotlin CocoaPods Gradle](multiplatform-cocoapods-overview.md) 插件，还可以使用通过 [`cinterop` 机制](https://kotlinlang.org/docs/native-c-interop.html)引入的第三方原生库。

## 下一步 {id=what-s-next}

* [了解 Kotlin 的预期声明与实际声明机制](multiplatform-expect-actual.md)
* [详细了解分层项目结构](multiplatform-hierarchy.md)
* [配置多平台库的发布方式](multiplatform-publish-lib-setup.md)
* [查看多平台项目的源文件命名建议](https://kotlinlang.org/docs/coding-conventions.html#source-file-names)
