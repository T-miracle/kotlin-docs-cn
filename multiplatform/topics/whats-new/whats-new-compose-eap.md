[//]: # (title: Compose Multiplatform 1.6.10-rc02 新特性)

以下是此次 EAP 功能版本发布的重点内容：

* [多模块项目支持 Compose Multiplatform 资源](#support-for-multimodule-projects-with-compose-multiplatform-resources)
* [实验性导航库](#experimental-navigation-library)
* [生命周期库](#lifecycle-library)
* [已知问题](#known-issues)

此版本的完整变更列表见 [GitHub](https://github.com/JetBrains/compose-multiplatform/blob/master/CHANGELOG.md#1610-beta01-april-2024)。

## 依赖项 {id="dependencies"}

* Gradle 插件 `org.jetbrains.compose`，版本 1.6.10-rc01。该插件基于 Jetpack Compose 库开发而成：
  * [Compiler 1.5.13](https://developer.android.com/jetpack/androidx/releases/compose-compiler#1.5.13)
  * [Runtime 1.6.7](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.6.7)
  * [UI 1.6.7](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.6.7)
  * [Foundation 1.6.7](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.6.7)
  * [Material 1.6.7](https://developer.android.com/jetpack/androidx/releases/compose-material#1.6.7)
  * [Material 3 1.2.1](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.2.1)
* 生命周期库 `org.jetbrains.androidx.lifecycle:lifecycle-*:2.8.0-rc02`，基于 [Jetpack Lifecycle 2.8.0-rc01](https://developer.android.com/jetpack/androidx/releases/lifecycle#2.8.0-rc01)。
* 导航库 `org.jetbrains.androidx.navigation:navigation-*:2.7.0-alpha05`，基于 [Jetpack Navigation 2.7.7](https://developer.android.com/jetpack/androidx/releases/navigation#2.7.7)。

## 破坏性变更 {id="breaking-changes"}

### Kotlin 2.0.0 要求使用新的 Compose 编译器 Gradle 插件 {id="new-compose-compiler-gradle-plugin-is-required-for-kotlin-2-0-0"}

从 Kotlin 2.0.0-RC2 版本开始，Compose Multiplatform 需要使用新的 Compose 编译器 Gradle 插件。详情请参阅[迁移指南](compose-compiler.md#migrating-a-compose-multiplatform-project)。

## 跨平台更新 {id="across-platforms"}

### 资源 {id="resources"}

#### 资源库进入稳定阶段 {id="stable-resource-library"}

[资源库 API](compose-multiplatform-resources.md) 的大部分功能现已进入稳定阶段。

#### 多模块项目支持 Compose Multiplatform 资源 {id="support-for-multimodule-projects-with-compose-multiplatform-resources"}

从 Compose Multiplatform 1.6.10-beta01 开始，可以在任意 Gradle 模块的任意源码集中存放资源，并发布包含这些资源的项目和库。

要启用多模块支持，请将你的项目升级到 Kotlin 2.0.0 或更高版本，以及 Gradle 7.6 或更高版本。

#### 多平台资源配置 DSL {id="configuration-dsl-for-multiplatform-resources"}

现在可以进一步控制项目中 `Res` 类的生成方式，包括修改类的修饰符和所属包，以及设置生成条件。可以选择始终生成、从不生成或仅在显式依赖资源库时生成。

详情请参阅[资源配置文档](compose-multiplatform-resources.md#configuration)。

#### 生成资源 URI 的公开函数 {id="public-function-for-generating-resource-uri"}

新的 `getUri()` 函数可将平台专属的资源 URI 传给外部库，以便外部库直接访问相应文件。详情请参阅[文档](compose-multiplatform-resources.md#accessing-multiplatform-resources-from-external-libraries)。

#### 字符串资源的复数形式 {id="plurals-for-string-resources"}

现在，你可以像定义其他跨平台字符串资源一样定义复数字符串资源。详情请参阅[相关文档](compose-multiplatform-resources.md#plurals)。

#### 支持三字母区域设置代码 {id="support-three-letter-locales"}

[语言限定符](compose-multiplatform-resources.md#language-and-regional-qualifiers)现在支持在区域设置中使用 ISO 639-2 标准的三字母代码（alpha-3）。

#### 用于图片和字体的实验性字节数组函数 {id="experimental-byte-array-functions-for-images-and-fonts"}

可以试用两个以字节数组形式获取图片和字体的函数，即 `getDrawableResourceBytes` 和 `getFontResourceBytes`。这两个函数便于第三方库访问多平台资源。

详情请参阅[拉取请求](https://github.com/JetBrains/compose-multiplatform/pull/4651)。

### 实验性导航库 {id="experimental-navigation-library"}

基于 Jetpack Compose 的通用导航库现已可用。详情请参阅[相关文档](compose-navigation-routing.md)。

本版本主要有以下限制：
* 暂不支持处理或打开[深层链接](https://developer.android.com/guide/navigation/design/deep-link)。
* [BackHandler](https://developer.android.com/develop/ui/compose/libraries#handling_the_system_back_button) 函数和[预测性返回手势](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture)仅在 Android 上受支持。

### 生命周期库 {id="lifecycle-library"}

基于 Jetpack Lifecycle 的通用生命周期库现已可用，详情请参阅[相关文档](compose-lifecycle.md)。

该库最初是为通用导航功能设计的，也提供了跨平台的 `ViewModel` 实现和可在项目中使用的通用 `LifecycleOwner` 接口。

Compose Multiplatform 还提供了 `ViewModelStoreOwner` 的通用实现。

### 支持 Kotlin 2.0.0 {id="support-for-kotlin-2-0-0"}

Kotlin 2.0.0-RC2 发布时一同推出了新的 Compose 编译器 Gradle 插件。要在 Compose Multiplatform 中使用最新版编译器，需要将该插件应用到项目的各个模块。具体步骤请参阅[迁移指南](compose-compiler.md#migrating-a-compose-multiplatform-project)。

## 桌面端 {id="desktop"}

### 初步支持 BasicTextField2 {id="basic-support-of-basictextfield2"}

桌面目标现已初步支持 Compose 组件 `BasicTextField2`。如果项目需要该组件或你想对其进行测试，可以尝试使用，但要注意可能仍有未覆盖的边缘情况。例如，`BasicTextField2` 尚不支持输入法事件，无法通过虚拟键盘输入中文、日文或韩文。

Compose Multiplatform 1.7.0 计划为该组件提供完整支持，并将支持范围扩展到其他平台。

### DialogWindow 的 alwaysOnTop 标志 {id="alwaysontop-flag-for-dialogwindow"}

现在可以为 `DialogWindow` 可组合函数设置 `alwaysOnTop` 属性，避免对话框被其他窗口遮挡。

详情请参阅[拉取请求](https://github.com/JetBrains/compose-multiplatform-core/pull/1120)。

## iOS {id="ios"}

### 改进无障碍支持 {id="accessibility-support-improvements"}

在本版本中：

* 对话框和弹出窗口已正确集成无障碍功能。
* 通过 `UIKitView` 和 `UIKitViewController` 创建的互操作视图现在可供无障碍服务访问。
* 无障碍 API 支持 `LiveRegion`。
* 支持[无障碍滚动](https://github.com/JetBrains/compose-multiplatform-core/pull/1169)功能。
* 支持 `HapticFeedback` 功能。

### iOS 17 及更高版本的文本选择放大镜 {id="selection-container-magnifier-for-ios-17-and-higher"}

在 iOS 上，Compose Multiplatform 的文本选择容器现已能模拟原生放大镜。

![iPhone 聊天应用中启用文本放大镜的效果](compose-1610-ios-magnifier.png){width=390}


### 使用软键盘边衬区让对话框居中 {id="software-keyboard-inset-for-dialog-centering"}

`Dialog` 可组合函数的行为现在与 Android 一致。屏幕键盘出现时，对话框会根据应用窗口的实际可用高度居中。可以通过 `DialogProperties.useSoftwareKeyboardInset` 属性禁用此行为。

## Web {id="web"}

### 基本输入法支持 {id="basic-ime-keyboard-support"}

Compose Multiplatform 的 Web 目标现已初步支持虚拟输入法键盘。

## Gradle 插件 {id="gradle-plugin"}

### 可修改最低 macOS 版本要求 {id="possibility-to-modify-the-macos-minimum-version"}

以前，如果不同时提供适用于 Intel 处理器的版本，就无法将 macOS 应用上传到 App Store。现在，可以通过 Compose Multiplatform 的平台专属设置指定应用要求的最低 macOS 版本：

```kotlin
compose.desktop {
    application {
        nativeDistributions {
            macOS {
                minimumSystemVersion = "12.0"
            }
        }
    }
}
```

详情请参阅[拉取请求](https://github.com/JetBrains/compose-multiplatform/pull/4271)。

### 支持使用 ProGuard 创建包含依赖项的 JAR {id="option-to-create-uber-jars-with-proguard-support"}

现在可以使用 ProGuard Gradle 任务创建包含所有依赖项的 JAR 文件（uber JAR），将应用及其依赖项打包到一个 JAR 中。

详情请参阅[拉取请求](https://github.com/JetBrains/compose-multiplatform/pull/4136)。

<!--TODO add link to the GitHub tutorial mentioned in PR when it's updated  -->

## 已知问题 {id="known-issues"}

### MissingResourceException {id="missingresourceexception"}

在 Kotlin 1.9.x 和 2.0.0 之间切换版本后，可能会遇到 `org.jetbrains.compose.resources.MissingResourceException: Missing resource with path: ...` 错误。要解决此问题，请删除项目根目录和各模块目录中的所有 `build` 目录。

### NativeCodeGeneratorException {id="nativecodegeneratorexception"}

对于某些项目而言，iOS 编译过程可能会失败，并出现以下错误：

```
org.jetbrains.kotlin.backend.konan.llvm.NativeCodeGeneratorException: Exception during generating code for following declaration: private fun $init_global()
```

详情请参阅[GitHub 问题页](https://github.com/JetBrains/compose-multiplatform/issues/4809)。 