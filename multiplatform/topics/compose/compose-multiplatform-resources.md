[//]: # (title: 资源概览)
<web-summary>了解如何在 Compose Multiplatform 中使用各种资源。</web-summary>

Compose Multiplatform 提供资源库（`org.jetbrains.compose.components:components-resources`）和配套的 Gradle 插件支持，让通用代码可以在所有受支持的平台上访问图片、字体和字符串等静态资源。

使用 Compose Multiplatform 资源时，请注意以下事项。

* 几乎所有资源都在调用线程中同步读取，只有原始文件和 [Web 资源](compose-web-resources.md)需要异步读取。
* 资源缺失时，各平台都会报错，但以下情况除外。
  * 在 Web 上，如果某些资源加载失败，`painterResource()`、`stringResource()` 等可组合函数会返回空占位符。
  * 在 iOS 和 Web 上，[`Res.getUri()`](compose-multiplatform-resources-usage.md#accessing-multiplatform-resources-from-external-libraries) 不检查资源是否存在。
* 目前不支持流式读取大型原始文件（例如长视频）。请使用 [`getUri()`](compose-multiplatform-resources-usage.md#accessing-multiplatform-resources-from-external-libraries) 将这些文件传给系统 API 或 [kotlinx-io](https://github.com/Kotlin/kotlinx-io) 等库。

要了解如何在 Compose Multiplatform 中使用各种资源，请参阅以下关键章节：

* [](compose-multiplatform-resources-setup.md)

  添加 `resources` 库依赖项，并配置应用需要访问的资源。

* [](compose-multiplatform-resources-usage.md)

  了解如何通过自动生成的访问器在界面代码中直接访问资源。

* [本地资源环境](compose-resource-environment.md)
  
  管理应用的资源设置，例如应用内的主题和语言。
