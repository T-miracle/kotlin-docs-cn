[//]: # (title: 菜单栏)
<web-summary>了解如何使用 Compose Multiplatform 桌面版为指定窗口创建菜单栏。</web-summary>

可组合函数 `MenuBar()` 用于为指定窗口创建菜单栏。由于 `MenuBar()` 在可组合函数 `Window()` 的作用域中可用，每个窗口都可以拥有自己的菜单栏。

<include from="compose-desktop-scrollbars.md" element-id="desktop-snippets-intro"/>

在 `MenuBar()` 中可以使用以下组件。

* `Menu()` 表示菜单或子菜单。
* `Item()` 表示可点击的菜单项。
* `CheckboxItem()` 表示带复选框的菜单项。
* `RadioButtonItem()` 表示带单选按钮的菜单项。
* `Separator()` 表示分隔菜单项分组的水平线。

菜单项和菜单都接受 `mnemonic` 参数，用于指定助记字符。按住 <shortcut>Alt</shortcut> 并按下对应的字符键即可打开菜单或触发菜单项。如果菜单文本中包含该字符，首次出现的字符下方会显示下划线。菜单项还接受 `shortcut` 参数，传入 `KeyShortcut` 即可直接触发操作，无需在菜单中导航。

> 在 `KeyShortcut` 中设置 `ctrl = true` 始终对应 <shortcut>Ctrl</shortcut> 键，macOS 上也不例外。要为 macOS 标准快捷键使用 <shortcut>⌘</shortcut> 键，请改为设置 `meta = true`。
>
{style="tip"}

菜单内容由可组合函数构建，因此可以在 `MenuBar()` 内使用条件和循环决定包含哪些菜单项。当它们读取的状态发生变化时，菜单会随之更新。在以下示例中，只有选中 **Advanced settings** 复选框时，才会显示 **Settings** 子菜单。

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
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.input.key.Key
import androidx.compose.ui.input.key.KeyShortcut
import androidx.compose.ui.window.MenuBar
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application

fun main() = application {
    var action by remember { mutableStateOf("Last action: None") }
    var isOpen by remember { mutableStateOf(true) }

    if (isOpen) {
        var isSubmenuShowing by remember { mutableStateOf(false) }

        Window(onCloseRequest = { isOpen = false }) {
            MenuBar {
                Menu("File", mnemonic = 'F') {
                    Item("Copy", onClick = { action = "Last action: Copy" }, shortcut = KeyShortcut(Key.C, ctrl = true))
                    Item(
                        "Paste",
                        onClick = { action = "Last action: Paste" },
                        shortcut = KeyShortcut(Key.V, ctrl = true)
                    )
                }
                Menu("Actions", mnemonic = 'A') {
                    CheckboxItem(
                        "Advanced settings",
                        checked = isSubmenuShowing,
                        onCheckedChange = {
                            isSubmenuShowing = !isSubmenuShowing
                        }
                    )
                    if (isSubmenuShowing) {
                        Menu("Settings") {
                            Item("Setting 1", onClick = { action = "Last action: Setting 1" })
                            Item("Setting 2", onClick = { action = "Last action: Setting 2" })
                        }
                    }
                    Separator()
                    Item("About", icon = AboutIcon, onClick = { action = "Last action: About" })
                    Item("Exit", onClick = { isOpen = false }, shortcut = KeyShortcut(Key.Escape), mnemonic = 'E')
                }
            }

            Box(
                modifier = Modifier.fillMaxSize(),
                contentAlignment = Alignment.Center
            ) {
                Text(text = action)
            }
        }
    }
}

object AboutIcon : Painter() {
    override val intrinsicSize = Size(256f, 256f)

    override fun DrawScope.onDraw() {
        drawOval(Color(0xFFFFA500))
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Window(MenuBar { Menu( "}

<img src="compose-desktop-menu-bar.animated.gif" alt="桌面应用菜单栏" width="600" preview-src="compose-desktop-menu-bar.png"/>

在 Windows 和 Linux 上，菜单栏是窗口的一部分。在 macOS 上，窗口处于活动状态时，其菜单会出现在屏幕顶部的系统菜单栏中。

## 下一步 {id=what-s-next}

* 了解如何将应用图标和菜单添加到[系统托盘](compose-desktop-tray.md)。
* 浏览[其他桌面端组件](compose-desktop-components.md)的教程。
