[//]: # (title: Kotlin 符号处理 API)

<web-summary>了解什么是 Kotlin 符号处理（KSP）、KSP 如何在编译期间运行符号处理器生成代码，
以及哪些常用库支持 KSP。</web-summary>

Kotlin 符号处理（KSP）是用于生成 Kotlin 源代码的框架。借助 KSP API，你可以创建
处理器，查看源代码的静态信息，并据此生成新代码。最常见的用法是
根据[注解](annotations.md)生成代码。

KSP 旨在简化轻量级编译器插件的开发。使用 KSP 构建的编译器插件称为_符号处理器_，
简称_处理器_。KSP 通过定义清晰的 API 屏蔽编译器内部的变化，使你无需投入过多精力
维护处理器。不过，这种设计也有局限。例如，基于 KSP 的处理器无法
检查表达式或语句，也无法修改源代码。

基于 KSP 的处理器有以下典型用途。

* 依赖注入（[Dagger](https://dagger.dev/dev-guide/ksp)）
* 序列化（[Moshi](https://github.com/square/moshi)）
* 数据库管理（[Room](https://developer.android.com/training/data-storage/room)）

要学习如何创建第一个基于 KSP 的处理器，请参阅 [KSP 入门](ksp-quickstart.md)。

## 环境要求 {id=requirements}

最新版 KSP（%kspVersion%）支持以下版本的依赖项。

| 依赖项 | 支持的版本 |
|---|---|
| Kotlin Gradle 插件（KGP） | 2.3.20–2.4.x |
| Android Gradle 插件（AGP） | 8.13.0 或更高版本 |
| Gradle | 8.13 或更高版本。对于 Android 项目，还请查看 [AGP 与 Gradle 兼容性表](https://developer.android.com/build/releases/about-agp#updating-gradle)。 |
| JDK | 17 或更高版本 |

## KSP 在编译期间的工作原理 {id=how-ksp-works-during-compilation}

KSP 根据 [Kotlin 语法](https://kotlinlang.org/grammar/)将 Kotlin 源代码表示为符号层次结构。
处理器通过这些符号查看类、函数、属性和类型等声明。

> KSP 为声明和类型信息建模，但处理器无法通过它访问表达式或
> 函数体。
>
{style="note"}

KSP 按以下方式参与编译过程。

1. KSP 加载并运行处理器。
2. 处理器使用 KSP 分析源代码及其依赖项，检查符号和类型，并生成
   源文件、资源等新文件。请注意，处理器不能修改已有文件。
3. Kotlin 编译器将原始源代码与生成的代码一起编译。

观看以下视频，进一步了解 KSP。

<video src="https://www.youtube.com/v/bv-VyGM3HCY" title="Kotlin 符号处理（KSP）"/>

## KSP 如何运行处理器 {id=how-ksp-runs-a-processor}

KSP 使用 `SymbolProcessorProvider` 的实现作为入口，创建 `SymbolProcessor` 实例。

```kotlin
interface SymbolProcessorProvider {
    fun create(environment: SymbolProcessorEnvironment): SymbolProcessor
}
```

处理逻辑由 `SymbolProcessor` 接口的实现提供。KSP 调用 `process()` 函数并传入
`Resolver`，处理器通过它访问源代码中的符号。

```kotlin
interface SymbolProcessor {
    fun process(resolver: Resolver): List<KSAnnotated>
    fun finish() {}
    fun onError() {}
}
```

如需逐步了解如何实现并注册处理器，请参阅 [KSP 入门](ksp-quickstart.md)。

## 支持 KSP 的库 {id=supported-libraries}

下表列出了一些常用库及其对 KSP 的支持情况。

| 库 | 支持状态 |
|---|---|
| Room 2.x | [官方支持](https://developer.android.com/jetpack/androidx/releases/room#declaring_dependencies) |
| Room 3.x | [官方支持，必须使用 KSP](https://developer.android.com/jetpack/androidx/releases/room3#declaring_dependencies) |
| Moshi | [官方支持](https://github.com/square/moshi#codegen) |
| RxHttp | [官方支持](https://github.com/liujingxing/rxhttp#required) |
| Kotshi | [官方支持](https://github.com/ansman/kotshi#download) |
| Lyricist | [官方支持](https://github.com/adrielcafe/lyricist#import-to-your-project) |
| Lich SavedState | [官方支持](https://github.com/line/lich/tree/master/savedstate#set-up) |
| gRPC Dekorator | [官方支持](https://github.com/mottljan/grpc-dekorator#installation) |
| EasyAdapter | [官方支持](https://github.com/AmrDeveloper/EasyAdapter/blob/master/docs/install.md) |
| Glide | [官方支持](https://bumptech.github.io/glide/doc/download-setup.html#kotlin---ksp) |
| Micronaut | [官方支持](https://docs.micronaut.io/5.2.x/core/#core-ksp) |
| Epoxy | [官方支持](https://github.com/airbnb/epoxy#kotlin-with-ksp-recommended) |
| Paris | [官方支持](https://github.com/airbnb/paris#installation) |
| Auto Dagger | [官方支持](https://auto-dagger.ansman.se/latest/getting-started/#installation) |
| SealedX | [官方支持](https://github.com/skydoves/sealedx#1-enable-ksp-in-your-module) |
| Ktorfit | [官方支持](https://foso.github.io/Ktorfit/installation/#gradle-plugins) |
| Mockative | [官方支持](https://github.com/mockative/mockative#installation-for-multiplatform-projects) |
| Kotest | [官方支持](https://kotest.io/docs/framework/project-setup.html) |
| Dagger | [官方支持](https://dagger.dev/dev-guide/ksp) |
| Hilt | [官方支持](https://dagger.dev/dev-guide/ksp) |
| DeepLinkDispatch | [官方支持](https://github.com/airbnb/DeepLinkDispatch#ksp) |
| Motif            | [Alpha](https://github.com/uber/motif/blob/main/CHANGELOG.md#040-alpha01)                                                  |
| Auto Factory | [尚不支持](https://github.com/google/auto/issues/982) |
| Koin Annotations | [KSP 处理器已弃用，请改用 Koin 编译器插件](https://insert-koin.io/docs/setup/annotations-ksp/) |

## 另请参阅 {id=see-also}

* 了解如何[向项目添加处理器或创建自己的处理器](ksp-quickstart.md)。
* 了解 [KSP 如何将源代码表示为符号以及何时解析类型](ksp-kotlin-model.md)。
* 了解如何[在 Kotlin Multiplatform 项目中使用 KSP](ksp-multiplatform.md)。
* 查找 [Java 注解处理 API 在 KSP 中的对应项](ksp-reference.md)。
* 了解如何[将注解处理器从 kapt 迁移到 KSP](ksp-kapt-migration.md)。
* 浏览 KSP 仓库中的[示例项目](https://github.com/google/ksp/tree/main/examples)。
