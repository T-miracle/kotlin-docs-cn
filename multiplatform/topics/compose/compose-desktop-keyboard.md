[//]: # (title: 键盘事件)

在 Compose Multiplatform 桌面版中，可以在两个不同的作用域内设置事件处理程序来管理键盘事件。

* 根据当前获得焦点的元素处理事件。
* 在窗口作用域内处理事件。

<include from="compose-desktop-scrollbars.md" element-id="desktop-snippets-intro"/>

## 获得焦点的组件中的事件 {id=events-in-a-focused-component}

采用这种方式时，按下键盘上的按键会触发当前获得焦点的组件的事件处理程序。

典型的应用场景是为 `TextField` 等活动控件定义键盘事件处理程序。在按键事件触发默认操作之前，可以使用 `onKeyEvent` 或 `onPreviewKeyEvent` 修饰符将其拦截。`onKeyEvent` 适合处理单次按键，而 `onPreviewKeyEvent` 更适合定义快捷键。

以下示例展示了在按住 <shortcut>Ctrl</shortcut> 的同时按下不同按键时，`TextField` 如何执行不同操作。请将代码添加到 `sharedUI/src/jvmMain/kotlin` 下的 `main.kt` 文件中。

```kotlin
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.material.MaterialTheme
import androidx.compose.material.Text
import androidx.compose.material.TextField
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.input.key.Key
import androidx.compose.ui.input.key.isCtrlPressed
import androidx.compose.ui.input.key.key
import androidx.compose.ui.input.key.onPreviewKeyEvent
import androidx.compose.ui.input.key.type
import androidx.compose.ui.input.key.KeyEventType
import androidx.compose.ui.window.singleWindowApplication

fun main() = singleWindowApplication (title = "Key events") {
    MaterialTheme {
        var consumedText by remember { mutableStateOf(0) }
        var text by remember { mutableStateOf("") }
        Column(Modifier.fillMaxSize(), Arrangement.spacedBy(5.dp)) {
            Text("Consumed text: $consumedText")
            TextField(
                value = text,
                onValueChange = { text = it },
                modifier = Modifier.onPreviewKeyEvent {
                    when {
                        (it.isCtrlPressed && it.key == Key.Minus && it.type == KeyEventType.KeyUp) -> {
                            consumedText -= text.length
                            text = ""
                            true
                        }
                        (it.isCtrlPressed && it.key == Key.Equals && it.type == KeyEventType.KeyUp) -> {
                            consumedText += text.length
                            text = ""
                            true
                        }
                        else -> false
                    }
                }
            )
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="modifier = Modifier.onPreviewKeyEvent { when"}

<img src="compose-desktop-key-focus.animated.gif" alt="获得焦点的组件中的键盘事件" width="600" preview-src="compose-desktop-key-focus.png"/>

## 窗口作用域内的事件 {id=events-in-a-window-scope}

要定义在当前窗口内始终生效的键盘事件处理程序，请使用 `Window`、`singleWindowApplication` 和 `Dialog` 函数提供的 `onPreviewKeyEvent` 和 `onKeyEvent` 参数。两者的区别在于如何分发未被消费的事件。`onPreviewKeyEvent` 会将事件分发给第一个子节点，`onKeyEvent` 则将事件分发给可组合项的父节点。拦截事件时通常优先使用 `onPreviewKeyEvent`，它甚至可以实现整个界面范围内的快捷键。

以下示例展示了几种窗口交互操作，包括按 `Escape` 关闭弹出的对话框，以及按 <shortcut>Ctrl+Shift+C</shortcut> 更改窗口内容。请将代码添加到 `sharedUI/src/jvmMain/kotlin` 下的 `main.kt` 文件中。

```kotlin
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.material.Button
import androidx.compose.material.MaterialTheme
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.input.key.Key
import androidx.compose.ui.input.key.KeyEventType
import androidx.compose.ui.input.key.isCtrlPressed
import androidx.compose.ui.input.key.isShiftPressed
import androidx.compose.ui.input.key.key
import androidx.compose.ui.input.key.type
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.DialogWindow
import androidx.compose.ui.window.singleWindowApplication

private var cleared by mutableStateOf(false)

fun main() = singleWindowApplication(
    title = "Keyboard events",
    onKeyEvent = {
        if (
            it.isCtrlPressed &&
            it.isShiftPressed &&
            it.key == Key.C &&
            it.type == KeyEventType.KeyDown
        ) {
            cleared = true
            true
        } else {
            false
        }
    }
) {
    MaterialTheme {
        if (cleared) {
            Text("The App was cleared!")
        } else {
            App()
        }
    }
}

@Composable
fun App() {
    var isDialogOpen by remember { mutableStateOf(false) }

    if (isDialogOpen) {
        DialogWindow(onCloseRequest = { isDialogOpen = false },
            title = "Dialog",
            onPreviewKeyEvent = {
                if (it.key == Key.Escape && it.type == KeyEventType.KeyDown) {
                    isDialogOpen = false
                    true
                } else {
                    false
                }
            }) {
            Text("Hello!")
        }
    }

    Column(Modifier.fillMaxSize(), Arrangement.spacedBy(5.dp)) {
        Button(
            modifier = Modifier.padding(4.dp),
            onClick = { isDialogOpen = true }
        ) {
            Text("Open dialog")
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="if (it.isCtrlPressed && it.isShiftPressed && it.key == Key.C && "}

<img src="compose-desktop-key-window.animated.gif" alt="窗口作用域内的键盘事件" width="600" preview-src="compose-desktop-key-window.png"/>

## 下一步 {id=what-s-next}

* 详情请参见 [API 参考](https://developer.android.com/reference/kotlin/androidx/compose/ui/input/key/package-summary#keyinputfilter)。
* 浏览[其他桌面端组件](https://github.com/JetBrains/compose-multiplatform/tree/master/tutorials#desktop)的教程。
