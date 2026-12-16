[//]: # (title: 推荐的 IDE 和代码编辑器)

## IntelliJ IDEA 和 Android Studio {id=intellij-idea-and-android-studio}

[IntelliJ IDEA](https://www.jetbrains.com/idea/) 完整支持 Kotlin Multiplatform。[Android Studio](https://developer.android.com/studio) 也是一款稳定支持 Kotlin Multiplatform 的 IDE。二者都基于 IntelliJ 平台，因此功能基本一致，但个别更新可能不会同时发布。

从 IntelliJ IDEA 2025.2.2 或 Android Studio Otter 2025.2.1 开始，可以安装 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)，获得基本的 iOS 应用启动和调试功能、环境预检以及其他实用的 KMP 功能。

除了 Kotlin Multiplatform 的基本功能，该插件还支持 Compose Multiplatform 库，让界面开发更便捷：

* 自动处理多平台资源相关的日常操作。
* 支持在通用 Compose 代码中使用 `@Preview` 注解。
* 支持 [Compose 热重载](compose-hot-reload.md)，包括自动检测热重载运行配置、
  在 IDE 中集成日志和设置，以及提供专门的 IDE 操作和工具栏，让开发过程更顺畅。

## Xcode {id=xcode}

如果 Kotlin Multiplatform 项目面向 iOS，需要在计算机上安装 [Xcode](https://developer.apple.com/xcode/)，以便编写 iOS 专属代码并运行 iOS 应用。

要将应用上传到 App Store Connect，请使用 Xcode 16 或更高版本构建应用。

## 其他 IDE 和代码编辑器 {id=other-ides-and-code-editors}

如果你只需要基本的 Kotlin Multiplatform 支持，就可以使用任何支持 Kotlin 的 IDE。
