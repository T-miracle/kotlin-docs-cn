[//]: # (title: 处理 Web 资源)

本文介绍如何利用浏览器功能和 `preload` API 预加载资源、缓存 Web 资源，以及自动回退到备用字体。
  
## 为 Web 目标预加载资源 {id="preloading-of-resources-for-web-targets"}

字体和图片等 Web 资源通过 [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API) 异步加载。首次加载或网络较慢时，可能会出现[无样式文本闪烁（FOUT）](https://fonts.google.com/knowledge/glossary/fout)，或在图片位置显示占位符。

例如，如果 `Text()` 组件使用自定义字体，而所需的字形尚未加载，用户可能会短暂看到以默认字体显示的文本，甚至是空方框或问号。图片或可绘制资源也有类似的问题，加载完成前可能显示为空白框或黑框。

为避免出现视觉上的异常问题，你可以使用浏览器内置的功能来预加载资源，也可以使用 Compose Multiplatform 的预加载 API，或者将这两种方法结合使用。

### 通过浏览器预加载资源 {id="preload-resources-using-browser-features"}

在现代浏览器中，可以为 `<link>` 标签设置 [`rel="preload"` 属性](https://developer.mozilla.org/en-US/docs/Web/HTML/Attributes/rel/preload)来预加载资源。浏览器会在应用启动前优先下载并缓存字体、图片等资源，使其尽早可用。

例如，要想在浏览器中实现字体的预加载功能，可以采取以下方法：

1. 构建应用的 Web 发行版。

    ```console
       ./gradlew :shared:wasmJsBrowserDistribution
    ```

2. 在生成的 `dist` 目录中找到所需的资源，并记下其路径。
3. 打开 `wasmJsMain/resources/index.html` 文件，在 `<head>` 元素内部添加一个 `<link>` 标签。
4. 将 `href` 属性设置为资源的路径即可：

```html
<link rel="preload" href="./composeResources/username.shared.generated.resources/font/FiraMono-Regular.ttf" as="fetch" type="font/ttf" crossorigin/>
```

### 使用 Compose Multiplatform 预加载 API {id="preload-resources-using-the-compose-multiplatform-preload-api"}

浏览器预加载的资源以原始字节的形式缓存，仍需转换为适合渲染的格式，例如 `FontResource` 或 `DrawableResource`。应用首次请求资源时会异步执行转换，画面仍可能闪烁。为此，Compose Multiplatform 在内部专门缓存了资源的高层表示形式，你也可以提前加载这些缓存。

Compose Multiplatform 1.8.0 引入了用于在 Web 目标平台上预加载字体和图像资源的 API：`preloadFont()`、`preloadImageBitmap()` 以及 `preloadImageVector()`。

在渲染过程中遇到无法显示的字符时，系统会[自动下载](#automatic-font-fallback)包含这些缺失字符的备用字体，因此像表情符号这样的特殊字符也能被正常显示。

要手动指定备用字体，可以调用 `FontFamily.Resolver.preload()`。Web 目标支持 TTF、OTF、TTC、可变字体和 WOFF/WOFF2 格式。

以下示例展示了如何预加载矢量图像。

```kotlin
@Composable
fun App() {
    val icon by preloadImageVector(Res.drawable.heavy_vector_icon)

    if (icon != null) {
        MainScreen()
    } else {
        Box(modifier = Modifier.fillMaxSize()) {
            CircularProgressIndicator(modifier = Modifier.align(Alignment.Center))
        }
    }
}

@Composable
fun MainScreen() {
    // The icon is loaded from the cache
    Image(painter = painterResource(Res.drawable.heavy_vector_icon), contentDescription = null)
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="val icon by preloadImageVector(Res.drawable.heavy_vector_icon)"}

## 自动回退到备用字体 {id="automatic-font-fallback"}
<primary-label ref="Experimental"/>

默认情况下，如果应用已加载的字体中缺少某个字符的字形，系统会显示替代符号（□，俗称“[豆腐块](https://fonts.google.com/knowledge/glossary/tofu)”）。

从 1.12.0 起，Compose Multiplatform 会在渲染时检测缺失的字形，并按需下载相应的 Noto 字体子集。Noto 是“no tofu”的缩写，这套字体旨在消除因缺少字形而出现的方框。

字体下载完成后，受影响的文本会重新渲染。下载过程中可能会短暂出现方框。

对于中文、日文和韩文字符，系统会根据浏览器的语言设置自动选择合适的字体版本。

## 缓存 Web 资源 {id="caching-web-resources"}
<primary-label ref="Experimental"/>

Compose Multiplatform 使用 [Web Cache API](https://developer.mozilla.org/en-US/docs/Web/API/Cache) 缓存成功的响应，避免浏览器默认缓存机制经常产生的多余 HTTP 验证请求。

每次启动应用或刷新页面时，系统都会清空整个资源缓存，以确保资源一致。跨会话复用缓存可能引入过时或不兼容的资源，导致应用崩溃或出现逻辑错误。

为避免并发请求重复获取同一资源，系统会为每个资源分配专用互斥锁。不同资源可以并行访问，同一资源的多个请求则会依次执行。这样既能减少不必要的网络流量，也能避免更新缓存时出现竞态条件。

## 下一步 {id="what-s-next"}

* 了解更多关于[配置资源](compose-multiplatform-resources-setup.md)以及[在应用中使用这些资源](compose-multiplatform-resources-usage.md)的信息。
* 了解如何管理应用的[资源环境](compose-resource-environment.md)，例如应用内的主题和语言。
