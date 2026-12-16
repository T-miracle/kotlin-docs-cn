[//]: # (title: 设置视口)
<show-structure for="none"/>

Compose Multiplatform Web 版使用 `ComposeViewport` 函数将界面绘制到 HTML 画布上。该函数不会注入任何全局 CSS 样式，因此你可以完全控制应用与 HTML 结构的集成方式。

要让内容在浏览器窗口中正确显示，请为容器元素设置相应的 CSS 规则。否则，画布可能无法正确调整大小或填满预期区域。

以下 `styles.css` 示例可让内容占满整个屏幕。

```css
html, body {
    width: 100%;
    height: 100%;
    margin: 0;
    padding: 0;
    overflow: hidden;
}
```

然后，在 Web 源码集的 `main` 函数中初始化应用入口。

```kotlin
@OptIn(ExperimentalComposeUiApi::class)
fun main() {
    ComposeViewport(viewportContainerId = "webApp") {
        App()
    }
}
```

> 旧版 `CanvasBasedWindow` 已弃用。它会自动向页面的 HTML 元素注入 CSS 样式，强制画布填满整个浏览器窗口。这种做法便于开发独立应用，却很难将 Compose 嵌入已有网页布局。`ComposeViewport` 使用标准 CSS 布局机制，更加灵活。

## 下一步 {id="what-s-next"}

* 了解如何[处理 Web 资源](compose-web-resources.md)。
* 进一步了解 [Kotlin/Wasm 和 Compose Multiplatform](https://kotlinlang.org/docs/wasm-get-started.html)。
