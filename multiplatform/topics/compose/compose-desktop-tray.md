[//]: # (title: 系统托盘和通知)
<web-summary>了解如何在 Compose Multiplatform 桌面版中将应用图标添加到系统托盘并发送系统通知。</web-summary>

在 Compose Multiplatform 桌面版中，可以将应用图标添加到系统托盘，并通过它发送系统通知。

<include from="compose-desktop-scrollbars.md" element-id="desktop-snippets-intro"/>

## 系统托盘 {id=system-tray}

使用可组合函数 `Tray()` 将应用图标添加到系统托盘。`Tray()` 可在 `application()` 函数的作用域内使用，因此既能与应用窗口一起创建，也可以单独调用。

可组合函数 `Tray()` 接受以下参数。

* `icon` 指定绘制托盘图标的 `Painter`。
* `menu` 指定托盘菜单的内容。在 Windows 上右键点击图标可打开菜单，在 macOS 上则是左键点击。如果没有添加任何菜单项，菜单就不会出现。
* `state` 指定用于发送通知的 `TrayState`。
* `tooltip` 指定用户将指针悬停在图标上时显示的提示。
* `onAction` 指定点击图标时触发的操作。在 Windows 上通过双击触发，在 macOS 上通过右键点击触发。

以下示例在托盘中创建了一个应用图标，并提供三个菜单项。
* **Increment value** 更改窗口中显示的状态。
* **Send notification** 发送系统通知。
* **Exit** 关闭应用。

```kotlin
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.window.Tray
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application
import androidx.compose.ui.window.rememberNotification
import androidx.compose.ui.window.rememberTrayState

fun main() = application {
    var count by remember { mutableStateOf(0) }
    var isOpen by remember { mutableStateOf(true) }

    if (isOpen) {
        val trayState = rememberTrayState()
        val notification = rememberNotification("Notification", "Message from MyApp!")

        Tray(
            state = trayState,
            icon = TrayIcon,
            menu = {
                Item(
                    "Increment value",
                    onClick = {
                        count++
                    }
                )
                Item(
                    "Send notification",
                    onClick = {
                        trayState.sendNotification(notification)
                    }
                )
                Item(
                    "Exit",
                    onClick = {
                        isOpen = false
                    }
                )
            }
        )

        Window(
            onCloseRequest = {
                isOpen = false
            },
            icon = MyAppIcon
        ) {
            // Window content:
            Box(
                modifier = Modifier.fillMaxSize(),
                contentAlignment = Alignment.Center
            ) {
                Text(text = "Value: $count")
            }
        }
    }
}

object MyAppIcon : Painter() {
    override val intrinsicSize = Size(256f, 256f)

    override fun DrawScope.onDraw() {
        drawOval(Color.Green, Offset(size.width / 4, 0f), Size(size.width / 2f, size.height))
        drawOval(Color.Blue, Offset(0f, size.height / 4), Size(size.width, size.height / 2f))
        drawOval(Color.Red, Offset(size.width / 4, size.height / 4), Size(size.width / 2f, size.height / 2f))
    }
}

object TrayIcon : Painter() {
    override val intrinsicSize = Size(256f, 256f)

    override fun DrawScope.onDraw() {
        drawOval(Color(0xFFFFA500))
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Tray(state = trayState, icon = TrayIcon, menu = { Item( "}

<img src="compose-desktop-tray.animated.gif" alt="托盘菜单和通知" width="600" preview-src="compose-desktop-tray.png"/>

有些桌面环境没有系统托盘。如果平台不支持系统托盘，`Tray()` 会向标准错误流输出错误消息，不会抛出异常。在应用中显示托盘相关选项之前，请检查 `isTraySupported` 属性。

### 仅使用托盘，不创建窗口 {id=tray-without-a-window}

应用即使没有窗口也可以使用托盘图标。如果只调用 `Tray()` 函数，应用就会完全在系统托盘中运行。

```kotlin
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.window.Tray
import androidx.compose.ui.window.application

fun main() = application {
    Tray(
        icon = TrayIcon,
        menu = {
            Item(
                "Exit",
                onClick = ::exitApplication
            )
        }
    )
}

object TrayIcon : Painter() {
    override val intrinsicSize = Size(256f, 256f)

    override fun DrawScope.onDraw() {
        drawOval(Color(0xFFFFA500))
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Tray(icon = TrayIcon, menu = { Item( "}

由于没有可关闭的窗口，应通过菜单项调用 `exitApplication()`。

## 通知 {id=notifications}

要发送系统通知，请像[系统托盘示例](#system-tray)中那样，使用 `rememberNotification()` 创建通知并将其传给 `TrayState.sendNotification()`。通知通过传给可组合函数 `Tray()` 的 `TrayState` 发送。如果该状态未关联托盘，通知就会丢失。

通知由标题、消息和类型组成，其中类型决定通知的图标和声音。可选类型包括 `None`（默认值）、`Info`、`Warning` 和 `Error`。

具体使用的图标和声音资源取决于平台。

> 在 macOS 上测试通知时，必须先打包应用，否则通知不会显示。
>
{style="note"}

## 下一步 {id=what-s-next}

* 了解如何为窗口添加[菜单栏](compose-desktop-menu-bar.md)。
* 浏览[其他桌面端组件](compose-desktop-components.md)的教程。
