[//]: # (title: 图片和应用内图标)
<web-summary>了解如何在 Compose Multiplatform 桌面版中显示图片、从文件系统或网络加载图片，以及将图片用作窗口和托盘图标。</web-summary>

与其他平台一样，Compose Multiplatform 桌面版通过[多平台资源](compose-multiplatform-resources.md)库加载图片。桌面应用还可以使用 JVM API 从文件系统或网络读取图片，并将图片用作窗口和托盘图标。

<include from="compose-desktop-scrollbars.md" element-id="desktop-snippets-intro"/>

本页示例使用了 Kotlin 和 Compose Multiplatform 的标志。你可以在 [Kotlin 品牌资源包](https://kotlinlang.org/docs/kotlin-brand-assets.html#kotlin-logo)中找到这两个标志。

## 显示资源中的图片 {id=displaying-images-from-resources}

要显示随应用打包的图片，请将其[添加到项目的多平台资源中](compose-multiplatform-resources-setup.md)，然后构建项目以生成资源访问器。将访问器传给 `painterResource()` 以创建 `Painter` 实例，再将得到的 `Painter` 传给可组合函数 `Image()`。

```kotlin
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowState
import androidx.compose.ui.window.application
import org.jetbrains.compose.resources.painterResource
import com.example.composeapp.generated.resources.Res
import com.example.composeapp.generated.resources.kotlin_logo

fun main() = application {
    Window(
        onCloseRequest = ::exitApplication,
        title = "Resource image",
        state = WindowState(size = DpSize(500.dp, 250.dp))
    ) {
        Image(
            painter = painterResource(Res.drawable.kotlin_logo),
            contentDescription = "Kotlin logo",
            modifier = Modifier.fillMaxSize().padding(24.dp)
        )
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Image(painter = painterResource(Res.drawable.kotlin_logo)"}

<img src="compose-desktop-images-resource.png" alt="来自多平台资源的图片" width="540"/>

`painterResource()` 支持 `.png`、`.jpg`、`.bmp` 和 `.webp` 等位图格式，也支持 Android XML 矢量可绘制对象格式。有关如何以 `ImageBitmap` 或 `ImageVector` 的形式访问资源，以及如何使用图标、字体和字符串，请参见[在应用中使用多平台资源](compose-multiplatform-resources-usage.md)。

> 资源不一定要存放在通用源码集中。任何源码集或模块都可以使用自己的 `composeResources` 目录，因此可以将桌面应用专用的图片与桌面端代码放在一起。
> 
> 要使用其他模块中声明的资源，请将该模块生成的 `Res` 类设为[公开](compose-multiplatform-resources-usage.md#customizing-accessor-class-generation)。
>
{style="tip"}

## 从文件系统或网络加载图片 {id=loading-images-from-the-file-system-or-the-network}

不随应用打包的图片（例如用户选择的文件或运行时下载的图片）不属于应用资源。可以使用任意 JVM API 读取其字节，再用资源库中的以下函数之一进行解码。

| 图片格式 | 解码函数 | 结果 |
|--------------|--------------------------|---------------|
| 位图 | `decodeToImageBitmap()` | `ImageBitmap` |
| XML 矢量图 | `decodeToImageVector()` | `ImageVector` |
| SVG          | `decodeToSvgPainter()`   | `Painter`     |

读取文件或网络响应会阻塞调用线程，请务必在界面线程之外执行这些操作。

以下示例声明了可组合函数 `AsyncImage()`，它在 `Dispatchers.IO` 上下文中加载图片，并在加载完成后显示图片。

```kotlin
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.produceState
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.painter.BitmapPainter
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.graphics.vector.rememberVectorPainter
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowState
import androidx.compose.ui.window.application
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.jetbrains.compose.resources.decodeToImageBitmap
import org.jetbrains.compose.resources.decodeToImageVector
import org.jetbrains.compose.resources.decodeToSvgPainter
import java.io.File
import java.io.IOException
import java.net.URI

fun main() = application {
    val density = LocalDensity.current
    Window(
        onCloseRequest = ::exitApplication,
        title = "Images from the file system and the network",
        state = WindowState(size = DpSize(380.dp, 480.dp))
    ) {
        Column(
            modifier = Modifier.fillMaxSize().padding(24.dp),
            verticalArrangement = Arrangement.spacedBy(12.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text("PNG from the file system")
            AsyncImage(
                load = { File("kotlin-logo.png").readBytes().decodeToImageBitmap() },
                painterFor = { remember { BitmapPainter(it) } },
                contentDescription = "Kotlin logo",
                modifier = Modifier.width(260.dp)
            )
            Text("XML vector from the file system")
            AsyncImage(
                load = { File("compose-logo.xml").readBytes().decodeToImageVector(density) },
                painterFor = { rememberVectorPainter(it) },
                contentDescription = "Compose Multiplatform logo",
                contentScale = ContentScale.FillWidth,
                modifier = Modifier.width(100.dp)
            )
            Text("SVG from the network")
            AsyncImage(
                load = { loadBytes(COMPOSE_LOGO_URL).decodeToSvgPainter(density) },
                painterFor = { it },
                contentDescription = "Compose Multiplatform logo",
                contentScale = ContentScale.FillWidth,
                modifier = Modifier.width(100.dp)
            )
        }
    }
}

private const val COMPOSE_LOGO_URL =
    "https://github.com/JetBrains/compose-multiplatform/raw/master/artwork/compose-logo.svg"

fun loadBytes(url: String): ByteArray =
    URI(url).toURL().openStream().use { it.readBytes() }

@Composable
fun <T> AsyncImage(
    load: suspend () -> T,
    painterFor: @Composable (T) -> Painter,
    contentDescription: String,
    modifier: Modifier = Modifier,
    contentScale: ContentScale = ContentScale.Fit
) {
    val image: T? by produceState<T?>(null) {
        value = withContext(Dispatchers.IO) {
            try {
                load()
            } catch (e: IOException) {
                // Instead of printing to the console, you can log the error
                // or show a placeholder image.
                e.printStackTrace()
                null
            }
        }
    }

    if (image != null) {
        Image(
            painter = painterFor(image!!),
            contentDescription = contentDescription,
            contentScale = contentScale,
            modifier = modifier
        )
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="fun <T> AsyncImage(load: suspend () -> T, painterFor: @Composable (T) -> Painter"}

<img src="compose-desktop-images-async.png" alt="从文件系统和网络加载的图片" width="420"/>

示例中的文件路径相对于应用的工作目录解析。

> 也可以使用[专门的图片加载库](compose-multiplatform-resources-usage.md#remote-files)，省去手动加载远程图片的步骤。
>
{style="tip"}

## 设置窗口图标 {id=setting-the-window-icon}

要将图片用作窗口图标，请将 `Painter` 实例作为 `icon` 参数传给可组合函数 `Window()`。

```kotlin
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.paint
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowState
import androidx.compose.ui.window.application
import org.jetbrains.compose.resources.painterResource
import com.example.composeapp.generated.resources.Res
import com.example.composeapp.generated.resources.compose_logo

fun main() = application {
    val icon = painterResource(Res.drawable.compose_logo)

    Window(
        onCloseRequest = ::exitApplication,
        title = "Window icon",
        icon = icon,
        state = WindowState(size = DpSize(400.dp, 300.dp))
    ) {
        Box(Modifier.fillMaxSize().paint(icon, contentScale = ContentScale.Fit))
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Window(icon = painterResource(Res.drawable.compose_logo)"}

图标的显示位置取决于操作系统。

* 在 Windows 和 Linux 上，该图标会显示在窗口及其对应的任务栏条目上。
* 在 macOS 上，应用图标来自应用程序包。要更改程序坞中的图标，请在[发行版配置](compose-native-distribution.md#application-icon)中设置。

以下截图展示了 macOS 上打包后的应用。窗口中显示的图片与传给 `icon` 参数的图片相同，而程序坞图标来自发行版配置中声明的 `.icns` 文件。

<img src="compose-desktop-images-window-icon.png" alt="打包后的应用及其程序坞图标" width="426"/>

### 单窗口应用的图标 {id=single-window-application-icon}

`singleWindowApplication()` 函数在组合之外对其 `icon` 参数求值，此时无法使用 `painterResource()`。请将 `composeResources` 目录内的文件路径传给 `Res.readBytes()` 以读取资源，再将其解码为 `BitmapPainter`。

```kotlin
import androidx.compose.material.Text
import androidx.compose.ui.graphics.painter.BitmapPainter
import androidx.compose.ui.window.singleWindowApplication
import kotlinx.coroutines.runBlocking
import org.jetbrains.compose.resources.decodeToImageBitmap
import com.example.composeapp.generated.resources.Res

fun main() {
    val iconBytes = runBlocking { Res.readBytes("drawable/kotlin-logo.png") }
    val icon = BitmapPainter(iconBytes.decodeToImageBitmap())

    singleWindowApplication(icon = icon, title = "Single window icon") {
        Text("Hello, World!")
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="val icon = BitmapPainter(iconBytes.decodeToImageBitmap())"}

## 设置托盘图标 {id=setting-the-tray-icon}

要将图片用作[托盘](compose-desktop-tray.md)图标，请将 `Painter` 实例作为 `icon` 参数传给可组合函数 `Tray()`。

```kotlin
import androidx.compose.foundation.Image
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Tray
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowState
import androidx.compose.ui.window.application
import com.example.composeapp.generated.resources.Res
import com.example.composeapp.generated.resources.compose_logo
import org.jetbrains.compose.resources.painterResource

fun main() = application {
  val icon = painterResource(Res.drawable.compose_logo)

  Tray(
    icon = icon,
    tooltip = "Compose Multiplatform",
    menu = {
      Item("Exit", onClick = ::exitApplication)
    }
  )

  Window(
    onCloseRequest = ::exitApplication,
    title = "Tray icon",
    icon = icon,
    state = WindowState(size = DpSize(400.dp, 300.dp))
  ) {
    Box(modifier = Modifier.fillMaxSize().padding(24.dp)) {
      Image(
        painter = icon,
        contentDescription = "Compose Multiplatform logo",
        modifier = Modifier.fillMaxSize()
      )
    }
  }
}
```

在 macOS 上，托盘图标显示在菜单栏中。

<img src="compose-desktop-images-tray-icon.png" alt="macOS 菜单栏中的托盘图标" width="430"/>

## 下一步 {id=what-s-next}

* 进一步了解[多平台资源](compose-multiplatform-resources.md)以及如何在通用代码中[访问这些资源](compose-multiplatform-resources-usage.md)。
* 了解如何将应用图标添加到[系统托盘](compose-desktop-tray.md)。
* 了解如何[创建原生发行版](compose-native-distribution.md)并为各平台指定不同的应用图标。
* 浏览[其他桌面端组件](compose-desktop-components.md)的教程。
