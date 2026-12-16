[//]: # (title: WebGL 互操作)
<primary-label ref="Experimental"/>

<web-summary>
   了解如何在 Compose Multiplatform 中将 WebGL 内容绘制到纹理上，与 Compose 界面一起显示，以及如何在 Web 应用中集成 JavaScript WebGL 渲染器。
</web-summary>

<tldr>
    你可以在 Web 应用的 Compose 界面中使用 WebGL 图形。使用 Compose 提供的 WebGL 上下文将内容绘制到纹理上，再与其他界面元素一起显示。
</tldr>

[WebGL](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API)是一种用于在浏览器中渲染硬件加速的 2D 和 3D 图形的 API。在 Compose Multiplatform 应用中，你可以使用它来实现以下功能：

* [自定义图形](#render-a-webgl-texture)：可以绘制各种形状、动画效果或着色器效果。
* [JavaScript 渲染器](#integrate-a-javascript-webgl-renderer)：集成现有的 JavaScript WebGL 渲染器，显示 3D 场景或动画角色。

你还可以将视频帧与 Compose 控件和叠加层一起显示，或在浏览器支持的情况下，通过 [HTML-in-Canvas](https://developer.chrome.com/docs/web-platform/html-in-canvas) API 将 HTML 内容用作纹理。

## 渲染 WebGL 纹理 {id="render-a-webgl-texture"}

`WebGLRenderTarget` 类允许你使用 WebGL 将图像绘制到纹理中，然后通过 `Painter` 对象在 Compose 中显示渲染结果。要想渲染一个 WebGL 纹理，你需要执行以下操作：

1. 使用 `rememberWebGLRenderTarget()` 方法创建一个 `WebGLRenderTarget` 实例。可以通过使用以像素为单位的 `IntSize`，或以密度无关像素为单位的 `DpSize` 来指定纹理的大小。
2. 在 `target.render()` 块中，使用目标的 `webGLContext` 来执行绘制操作。
3. 将 `target.painter` 传递给一个 `Image()` 可组合项，即可显示最终结果。

该 API 既适用于 Kotlin/Wasm 目标，也适用于 Kotlin/JS 目标。以下示例会在每个动画帧中更新纹理颜色，从而产生脉动效果，并将这一效果显示在 `Image()` 可组合项中。你可以将这段代码添加到 `wasmJsMain` 或 `jsMain` 源码集中，或者添加到共享的 `webMain` 源码集中，然后从你的用户界面中调用 `ColorPulse()` 函数即可：

```kotlin
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.withFrameNanos
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.platform.webgl.rememberWebGLRenderTarget
import androidx.compose.ui.unit.IntSize
import androidx.compose.ui.unit.dp
import kotlin.math.sin
import org.khronos.webgl.WebGLRenderingContext

@OptIn(ExperimentalComposeUiApi::class)
@Composable
fun ColorPulse() {
    val target = rememberWebGLRenderTarget(IntSize(64, 64))

    if (target == null) {
        Text("WebGL rendering is unavailable")
        return
    }

    LaunchedEffect(target) {
        var phase = 0f
        var previousFrameTimeNanos = 0L

        while (true) {
            withFrameNanos { frameTimeNanos ->
                target.render {
                    val deltaNanos = if (previousFrameTimeNanos == 0L) {
                        0L
                    } else {
                        frameTimeNanos - previousFrameTimeNanos
                    }
                    previousFrameTimeNanos = frameTimeNanos
                    phase += deltaNanos / 1_000_000_000f * 1.5f
                    val level = sin(phase) * 0.5f + 0.5f

                    with(target.webGLContext) {
                        // Fills the texture with the pulse color
                        disable(WebGLRenderingContext.SCISSOR_TEST)
                        clearColor(0.15f * level, 0.55f * level, level, level)
                        clear(WebGLRenderingContext.COLOR_BUFFER_BIT)
                    }
                }
            }
        }
    }

    Image(
        painter = target.painter,
        contentDescription = "Pulsing blue WebGL texture",
        modifier = Modifier.size(200.dp).clip(RoundedCornerShape(16.dp))
    )
}
```

## 集成 JavaScript WebGL 渲染器 {id="integrate-a-javascript-webgl-renderer"}

你可以使用 [three.js](https://threejs.org/) 等现有的 JavaScript WebGL 渲染器为 Compose 界面绘制内容。渲染器与 Compose 共享 WebGL 上下文，并将内容绘制到渲染目标的帧缓冲区中。要将渲染器与 `WebGLRenderTarget` 搭配使用，请按以下步骤操作。

1. 根据 Web 目标选择 [Kotlin/Wasm](https://kotlinlang.org/docs/wasm-js-interop.html) 或 [Kotlin/JS](https://kotlinlang.org/docs/js-interop.html) 的 JavaScript 互操作机制，为渲染库定义 Kotlin 绑定。
2. 使用渲染目标的 `htmlCanvas` 和 `webGLContext` 初始化渲染器。由 Compose 管理画布尺寸和上下文的生命周期。
3. 在 `target.render()` 块中将内容绘制到 `target.framebuffer` 中。如果渲染器对图形状态进行了缓存，那么在绘制之前需要先清除这些缓存。例如，three.js 提供了 `renderer.resetState()` 方法来达到这一目的。
4. 持有渲染器的可组合项离开组合时，使用 `DisposableEffect()` 释放渲染器占用的资源。如果清理操作修改了共享的 WebGL 上下文，请在清理后调用 `target.markGLStateStale()`。

以下示例使用已初始化的 three.js 渲染器绘制一帧。其中，`target` 是一个 `WebGLRenderTarget`，`renderer`、`scene` 和 `camera` 是你创建的 three.js 对象，`threeTarget` 是尺寸与 `target.size` 一致的 three.js 渲染目标。

```kotlin
target.render {
    renderer.resetState()
    renderer.setRenderTargetFramebuffer(threeTarget, target.framebuffer)
    renderer.setRenderTarget(threeTarget)
    try {
        renderer.render(scene, camera)
    } finally {
        // Restores the default framebuffer for Compose
        renderer.setRenderTarget(null)
    }
}
```

清理同一个可组合项中的渲染器：

```kotlin
DisposableEffect(renderer, target) {
    onDispose {
        renderer.dispose()
        target.markGLStateStale()
    }
}
```
