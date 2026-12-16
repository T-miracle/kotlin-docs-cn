[//]: # (title: 管理顶层窗口)

<web-summary>了解如何在 Compose Multiplatform 桌面版中管理顶层窗口，包括创建和自定义窗口、将窗口隐藏到系统托盘以及使用对话框。</web-summary>

Compose Multiplatform 桌面版提供多种窗口管理功能。可以将窗口隐藏到托盘、允许拖动窗口、让窗口大小自适应、更改窗口位置等。

另请参见新的实验性[窗口和对话框 API v2](#window-and-dialog-api-v2)。

<include from="compose-desktop-scrollbars.md" element-id="desktop-snippets-intro"/>

## 打开和关闭窗口 {id=open-and-close-windows}

使用 `Window()` 函数可以创建普通窗口。要在可组合函数的作用域中调用 `Window()`，请将它放在 `application` 入口中。

```kotlin
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application

fun main() = application {
    Window(onCloseRequest = ::exitApplication) {
        // Content of the window
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="application { Window(onCloseRequest = ::exitApplication)"}

`Window()` 是可组合函数，因此可以用声明式方式更改窗口属性。例如，打开窗口时设置一个标题，之后再更改标题。

```kotlin
import androidx.compose.material.Button
import androidx.compose.material.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application

fun main() = application {
    var fileName by remember { mutableStateOf("Untitled") }

    Window(onCloseRequest = ::exitApplication, title = "$fileName - Editor") {
        Button(onClick = { fileName = "note.txt" }) {
            Text("Save")
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Window(onCloseRequest = ::exitApplication, title = "}

<img src="compose-window-properties.animated.gif" alt="更改窗口标题" preview-src="compose-window-properties.png" width="600"/>

### 添加条件 {id=add-conditions}

还可以通过简单的 `if` 条件打开和关闭窗口。在以下示例中，任务完成后，应用窗口会自动关闭。

```kotlin
import androidx.compose.material.Text
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application
import kotlinx.coroutines.delay

fun main() = application {
    var isPerformingTask by remember { mutableStateOf(true) }

    LaunchedEffect(Unit) {
        // Do some heavy lifting
        delay(2000) 
        isPerformingTask = false
    }
    if (isPerformingTask) {
        Window(
            onCloseRequest = ::exitApplication,
            title = "Window 1"
        )
        {
            Text("Performing some tasks. Please wait!")
        }
    } else {
        Window(
            onCloseRequest = ::exitApplication,
            title = "Window 2"
        ) {
            Text("Hello, World!")
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="if (isPerformingTask) { Window(onCloseRequest = ::exitApplication,"}

<img src="compose-window-condition.animated.gif" alt="根据条件显示窗口" preview-src="compose-window-condition.png" width="600"/>

### 关闭前请求确认 {id=ask-for-confirmation-on-close}

要在应用退出时执行自定义逻辑，例如显示对话框，可以通过 `onCloseRequest` 回调覆盖默认关闭操作。在以下示例中，我们将命令式的关闭操作（`window.close()`）改为声明式写法，通过更改状态（`isOpen = false`）来关闭窗口。

```kotlin
import androidx.compose.material.Button
import androidx.compose.material.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.window.DialogWindow
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application

fun main() = application {
    var isOpen by remember { mutableStateOf(true) }
    var isAskingToClose by remember { mutableStateOf(false) }

    if (isOpen) {
        Window(
            onCloseRequest = { isAskingToClose = true },
            title = "Important document"
        ) {
            if (isAskingToClose) {
                DialogWindow(
                    onCloseRequest = { isAskingToClose = false },
                    title = "Close without saving?"
                ) {
                    Button(
                        onClick = { isOpen = false }
                    ) {
                        Text("Yes")
                    }
                }
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Window(onCloseRequest = { isAskingToClose = true }"}

<img src="compose-window-ask-to-close.animated.gif" alt="关闭窗口前请求确认" preview-src="compose-window-ask-to-close.png" width="600"/>

## 创建单窗口应用 {id=create-a-single-window-application}

对于只有一个顶层窗口的简单应用，无须分别编写完整的 `application` 入口和可组合函数 `Window()`。`singleWindowApplication()` 将两者封装成了一次调用。

```kotlin
import androidx.compose.ui.window.singleWindowApplication

fun main() = singleWindowApplication {
    // Content of the window
}
```

如果应用有多个顶层窗口、需要自定义关闭逻辑或在运行时更改窗口属性，请在 `application` 入口中使用[可组合函数 `Window()`](#open-and-close-windows)。

## 管理窗口状态 {id=manage-window-state}

`WindowState` 类保存窗口的显示模式、当前位置和大小。通过显示模式属性可以指定窗口在屏幕上的显示方式，例如浮动、最大化、最小化或全屏。状态发生任何变化都会自动触发重组。可以通过回调更改窗口状态，也可以在可组合函数中观察该状态。

```kotlin
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.material.Checkbox
import androidx.compose.material.Text
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowPlacement
import androidx.compose.ui.window.WindowPosition
import androidx.compose.ui.window.application
import androidx.compose.ui.window.rememberWindowState

fun main() = application {
    val state = rememberWindowState(placement = WindowPlacement.Maximized)

    Window(onCloseRequest = ::exitApplication, state, title = "Window state") {
        Column {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Checkbox(
                    state.placement == WindowPlacement.Fullscreen,
                    {
                        state.placement = if (it) {
                            WindowPlacement.Fullscreen
                        } else {
                            WindowPlacement.Floating
                        }
                    }
                )
                Text("isFullscreen")
            }

            Row(verticalAlignment = Alignment.CenterVertically) {
                Checkbox(
                    state.placement == WindowPlacement.Maximized,
                    {
                        state.placement = if (it) {
                            WindowPlacement.Maximized
                        } else {
                            WindowPlacement.Floating
                        }
                    }
                )
                Text("isMaximized")
            }

            Row(verticalAlignment = Alignment.CenterVertically) {
                Checkbox(state.isMinimized, { state.isMinimized = !state.isMinimized })
                Text("isMinimized")
            }

            Text(
                "Position ${state.position}",
                Modifier.clickable {
                    val position = state.position
                    if (position is WindowPosition.Absolute) {
                        state.position = position.copy(x = state.position.x + 10.dp)
                    }
                }
            )

            Text(
                "Size ${state.size}",
                Modifier.clickable {
                    state.size = state.size.copy(width = state.size.width + 10.dp)
                }
            )
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="val state = rememberWindowState(placement = WindowPlacement.Maximized)"}

<img src="compose-window-minimize.animated.gif" alt="更改窗口状态" preview-src="compose-window-minimize.png" width="600"/>

### 让窗口大小适应内容 {id=adapt-window-size-to-its-content}

要根据内容确定窗口大小而不预先指定尺寸，请将窗口的宽度或高度设为 `Dp.Unspecified`，也可以同时设置两者。Compose Multiplatform 会自动调整窗口的初始大小以适应内容。

```kotlin
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.material.Text
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application
import androidx.compose.ui.window.rememberWindowState

fun main() = application {
    Window(
        onCloseRequest = ::exitApplication,
        state = rememberWindowState(width = Dp.Unspecified, height = Dp.Unspecified),
        title = "Adaptive size",
        resizable = false
    ) {
        Column(Modifier.background(Color(0xFFEEEEEE))) {
            Row {
                Text("label 1", Modifier.size(100.dp, 100.dp).padding(10.dp).background(Color.White))
                Text("label 2", Modifier.size(150.dp, 200.dp).padding(5.dp).background(Color.White))
                Text("label 3", Modifier.size(200.dp, 300.dp).padding(25.dp).background(Color.White))
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="state = rememberWindowState(width = Dp.Unspecified, height = Dp.Unspecified)"}

<img src="compose-window-adaptive-size.png" alt="根据内容自动调整窗口大小" width="451"/>

### 监听状态变化 {id=listen-to-state-changes}

要响应状态变化并将值传递给应用中可组合函数之外的部分（例如写入数据库），可以使用 `snapshotFlow()` 函数。该函数会捕获可组合项状态的当前值。

```kotlin
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.snapshotFlow
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowPosition
import androidx.compose.ui.window.application
import androidx.compose.ui.window.rememberWindowState
import kotlinx.coroutines.flow.filter
import kotlinx.coroutines.flow.launchIn
import kotlinx.coroutines.flow.onEach

fun main() = application {
    val state = rememberWindowState()

    Window(onCloseRequest = ::exitApplication, state) {
        LaunchedEffect(state) {
            snapshotFlow { state.size }
                .onEach(::onWindowResize)
                .launchIn(this)

            snapshotFlow { state.position }
                .filter { it.isSpecified }
                .onEach(::onWindowRelocate)
                .launchIn(this)
        }
    }
}

private fun onWindowResize(size: DpSize) {
    println("onWindowResize $size")
}

private fun onWindowRelocate(position: WindowPosition) {
    println("onWindowRelocate $position")
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="LaunchedEffect(state) { snapshotFlow { state.size } .onEach(::onWindowResize)"}

## 管理多个窗口 {id=manage-multiple-windows}

要管理多个窗口，可以创建单独的类来保存应用状态，并根据 `mutableStateListOf` 的变化打开或关闭窗口。

```kotlin
import androidx.compose.runtime.Composable
import androidx.compose.runtime.key
import androidx.compose.runtime.mutableStateListOf
import androidx.compose.runtime.remember
import androidx.compose.ui.window.MenuBar
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application

fun main() = application {
    val applicationState = remember { MyApplicationState() }

    for (window in applicationState.windows) {
        key(window) {
            MyWindow(window)
        }
    }
}

@Composable
private fun MyWindow(
    state: MyWindowState
) = Window(onCloseRequest = state::close, title = state.title) {
    MenuBar {
        Menu("File") {
            Item("New window", onClick = state.openNewWindow)
            Item("Exit", onClick = state.exit)
        }
    }
}

private class MyApplicationState {
    val windows = mutableStateListOf<MyWindowState>()

    init {
        windows += MyWindowState("Initial window")
    }

    fun openNewWindow() {
        windows += MyWindowState("Window ${windows.size}")
    }

    fun exit() {
        windows.clear()
    }

    private fun MyWindowState(
        title: String
    ) = MyWindowState(
        title,
        openNewWindow = ::openNewWindow,
        exit = ::exit,
        windows::remove
    )
}

private class MyWindowState(
    val title: String,
    val openNewWindow: () -> Unit,
    val exit: () -> Unit,
    private val close: (MyWindowState) -> Unit
) {
    fun close() = close(this)
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="MyApplicationState { val windows = mutableStateListOf<MyWindowState>()"}

<img src="compose-multiple-windows.animated.gif" alt="多个窗口" preview-src="compose-multiple-windows.png" width="600"/>

更复杂的示例请参见 [Code Viewer](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/codeviewer)。

## 显示对话框 {id=show-dialogs}

可组合函数 `DialogWindow()` 用于显示独立的操作系统窗口，这个窗口有自己的标题栏。它适合用于确认操作、选择文件，以及其他用户必须完成后才能继续的交互。

可以使用实验性参数 `modalityType` 控制对话框是否阻止用户与其他窗口交互。将其设为以下 `DialogModalityType` 值之一。

* `Modeless` 不阻止用户与任何其他窗口交互。
* `DocumentModal` 阻止用户与父级顶层窗口及附属于该窗口的其他窗口交互，但对话框自身的后代窗口除外。
* `ApplicationModal` 阻止用户与同一应用中的所有其他窗口交互。

> 对于保留在当前窗口内的叠加界面（如下拉菜单、工具提示和自定义叠加层），请使用多平台可组合函数 [Popup()](compose-popups.md)。
>
{style="tip"}

以下示例将普通窗口与 `ApplicationModal` 对话框配合使用。

```kotlin
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material.Button
import androidx.compose.material.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.window.DialogWindow
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowPosition
import androidx.compose.ui.window.application
import androidx.compose.ui.window.rememberDialogState
import androidx.compose.ui.window.DialogModalityType
import androidx.compose.ui.ExperimentalComposeUiApi

// Enables experimental modalityType
@OptIn(ExperimentalComposeUiApi::class)
fun main() = application {
    Window(
        onCloseRequest = ::exitApplication,
        title = "Main window"
    ) {
        var isDialogOpen by remember { mutableStateOf(false) }

        Button(onClick = { isDialogOpen = true }) {
            Text(text = "Open dialog")
        }

        if (isDialogOpen) {
            DialogWindow(
                onCloseRequest = { isDialogOpen = false },
                state = rememberDialogState(position = WindowPosition(Alignment.Center)),
                title = "Dialog",
                modalityType = DialogModalityType.ApplicationModal
            ) {
                Box(contentAlignment = Alignment.Center, modifier = Modifier.fillMaxSize()) {
                    Text("This is a dialog")
                }
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="if (isDialogOpen) { DialogWindow( ... ) }"}

## 将窗口隐藏到系统托盘 {id=hide-windows-to-the-system-tray}

默认情况下，关闭窗口会退出应用。如果希望将窗口隐藏到系统托盘或菜单栏，可以拦截 `onCloseRequest` 来更改窗口的可见状态。

在以下示例中，关闭窗口会将 `isVisible` 设为 `false`，从而隐藏窗口并显示系统托盘图标。点击托盘图标即可恢复窗口。

```kotlin
import androidx.compose.material.Text
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.DrawScope
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.window.Tray
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application
import kotlinx.coroutines.delay

fun main() = application {
    var isVisible by remember { mutableStateOf(true) }

    Window(
        // Hides the window instead of closing the app
        onCloseRequest = { isVisible = false },
        visible = isVisible,
        title = "Counter",
    ) {
        var counter by remember { mutableStateOf(0) }
        LaunchedEffect(Unit) {
            while (true) {
                counter++
                delay(1000)
            }
        }
        Text(counter.toString())
    }

    if (!isVisible) {
        Tray(
            TrayIcon,
            tooltip = "Counter",
            onAction = { isVisible = true },
            menu = {
                Item("Exit", onClick = ::exitApplication)
            },
        )
    }
}

object TrayIcon : Painter() {
    override val intrinsicSize = Size(256f, 256f)

    override fun DrawScope.onDraw() {
        drawOval(Color(0xFFFFA500))
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Window(onCloseRequest = { isVisible = false },"}

<img src="compose-window-hide-tray.animated.gif" alt="隐藏窗口并保持应用运行" preview-src="compose-window-hide-tray.png" width="600"/>

## 设置可拖动窗口的区域 {id=make-window-areas-draggable}

要为无装饰窗口添加可拖动的自定义标题栏，或让整个窗口都能拖动，可以使用可组合函数 `WindowDraggableArea()`。

```kotlin
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.window.WindowDraggableArea
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application

fun main() = application {
    Window(onCloseRequest = ::exitApplication, undecorated = true) {
        WindowDraggableArea {
            Box(Modifier.fillMaxWidth().height(48.dp).background(Color.DarkGray))
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="WindowDraggableArea { Box(Modifier.fillMaxWidth().height(48.dp).background(Color.DarkGray))}"}

`WindowDraggableArea()` 只能在 `singleWindowApplication()`、`Window()` 和 `DialogWindow()` 这些可组合函数内使用。要从其他可组合函数中调用它，请使用 `WindowScope` 作为接收者作用域。

```kotlin
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.window.WindowDraggableArea
import androidx.compose.runtime.Composable
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.WindowScope
import androidx.compose.ui.window.application

fun main() = application {
    Window(onCloseRequest = ::exitApplication, undecorated = true) {
        AppWindowTitleBar()
    }
}

@Composable
private fun WindowScope.AppWindowTitleBar() = WindowDraggableArea {
    Box(Modifier.fillMaxWidth().height(48.dp).background(Color.DarkGray))
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="private fun WindowScope.AppWindowTitleBar() = WindowDraggableArea {"}

<img src="compose-window-draggable-area.animated.gif" alt="可拖动窗口的区域" preview-src="compose-window-draggable-area.png" width="600"/>

## 创建透明窗口 {id=create-transparent-windows}

要创建透明窗口，请向 `Window()` 函数传入 `transparent=true` 和 `undecorated=true` 两个参数。透明窗口无法使用系统窗口装饰，因此必须设置为无装饰窗口。

以下示例展示如何组合多个可组合函数，创建带圆角的透明窗口。

```kotlin
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.Surface
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.application
import androidx.compose.material.Text
import androidx.compose.runtime.*

fun main() = application {
    var isOpen by remember { mutableStateOf(true) }
    if (isOpen) {
        Window(
            onCloseRequest = { isOpen = false },
            title = "Transparent Window Example",
            transparent = true, 
            // Transparent window must be undecorated
            undecorated = true, 
        ) {
            Surface(
                modifier = Modifier.fillMaxSize().padding(5.dp).shadow(3.dp, RoundedCornerShape(20.dp)), 
                color = Color.Transparent,
                // Window with rounded corners
                shape = RoundedCornerShape(20.dp) 
            ) {
                Text("Hello World!", color = Color.White)
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Modifier.fillMaxSize().padding(5.dp).shadow(3.dp, RoundedCornerShape(20.dp))"}

## 使用 Swing 组件 {id=use-swing-components}

Compose Multiplatform 桌面版底层使用 Swing，因此可以直接使用 Swing 创建窗口。

```kotlin
import androidx.compose.ui.awt.ComposeWindow
import java.awt.Dimension
import javax.swing.JFrame
import javax.swing.SwingUtilities

fun main() = SwingUtilities.invokeLater {
    ComposeWindow().apply {
        size = Dimension(300, 300)
        defaultCloseOperation = JFrame.DISPOSE_ON_CLOSE
        setContent {
            // Content of the window
        }
        isVisible = true
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="SwingUtilities.invokeLater { ComposeWindow().apply {"}

也可以利用可组合函数 `Window()` 的作用域。在以下示例中，`window` 是在 `Window()` 内创建的 `ComposeWindow`。

```kotlin
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.window.singleWindowApplication
import java.awt.datatransfer.DataFlavor
import java.awt.dnd.DnDConstants
import java.awt.dnd.DropTarget
import java.awt.dnd.DropTargetAdapter
import java.awt.dnd.DropTargetDropEvent

fun main() = singleWindowApplication {
    LaunchedEffect(Unit) {
        window.dropTarget = DropTarget().apply {
            addDropTargetListener(object : DropTargetAdapter() {
                override fun drop(event: DropTargetDropEvent) {
                    event.acceptDrop(DnDConstants.ACTION_COPY)
                    val fileName = event.transferable.getTransferData(DataFlavor.javaFileListFlavor)
                    println(fileName)
                }
            })
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="LaunchedEffect(Unit) { window.dropTarget = DropTarget().apply"}

如果需要使用 Swing 实现的对话框，可以将它封装到可组合函数中。

```kotlin
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.window.AwtWindow
import androidx.compose.ui.window.application
import java.awt.FileDialog
import java.awt.Frame

fun main() = application {
    var isOpen by remember { mutableStateOf(true) }

    if (isOpen) {
        FileDialog(
            onCloseRequest = {
                isOpen = false
                println("Result $it")
            }
        )
    }
}

@Composable
private fun FileDialog(
    parent: Frame? = null,
    onCloseRequest: (result: String?) -> Unit
) = AwtWindow(
    create = {
        object : FileDialog(parent, "Choose a file", LOAD) {
            override fun setVisible(value: Boolean) {
                super.setVisible(value)
                if (value) {
                    onCloseRequest(file)
                }
            }
        }
    },
    dispose = FileDialog::dispose
)
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="@Composable private fun FileDialog( parent: Frame? = null, "}

## 窗口和对话框 API v2 {id=window-and-dialog-api-v2}
<primary-label ref="Experimental"/>

从 Compose Multiplatform 1.12.0 开始，`androidx.compose.ui.window.v2` 子包中提供了重新设计的 `WindowState` 和 `DialogState` 类。

第二版窗口和对话框 API 将请求某个状态与观察窗口管理器实际应用的状态分开处理，还支持一些过去无法实现的场景。例如，可以根据内容的首选尺寸设置窗口大小，同时让内容在窗口变大时通过 `fillMaxSize()` 等修饰符扩展。详情请参见[指定大小](#specify-size)。

本页其他部分介绍的现有 API 可以与 v2 API 并用，因此你可以按自己的节奏逐个迁移窗口。

### 指定和观察状态 {id=specify-and-observe-state}

v2 API 明确区分了指定期望状态和观察实际状态这两种操作。

要指定窗口的初始状态，请将相应的提供程序传给 `rememberWindowState()`。

```kotlin
import androidx.compose.material.Text
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.unit.DpSize
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.window.application
import androidx.compose.ui.window.v2.Window
import androidx.compose.ui.window.v2.WindowBoundsProvider
import androidx.compose.ui.window.v2.WindowPositionProvider
import androidx.compose.ui.window.v2.WindowSizeProvider
import androidx.compose.ui.window.v2.rememberWindowState

@OptIn(ExperimentalComposeUiApi::class)
fun main() = application {
    val windowState = rememberWindowState(
        initialBoundsProvider = WindowBoundsProvider(
            positionProvider = WindowPositionProvider.CenteredOnScreen,
            sizeProvider = WindowSizeProvider.Fixed(DpSize(400.dp, 200.dp))
        )
    )

    Window(
        onCloseRequest = ::exitApplication,
        state = windowState,
    ) {
        Text("Hello, World!", fontSize = 48.sp)
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="val windowState = rememberWindowState(initialBoundsProvider = WindowBoundsProvider("}

窗口创建后，要请求更改状态，请调用 `WindowState` 上的相应方法。可以直接指定确切的大小和位置。

```kotlin
windowState.requestScreen { defaultScreen }
windowState.requestSize(DpSize(1024.dp, 768.dp))
windowState.requestPosition(DpOffset(100.dp, 100.dp))
```

要进行相对定位或动态计算尺寸，请使用提供程序。

```kotlin
windowState.requestBounds(
    WindowBoundsProvider(
        positionProvider = WindowPositionProvider.CenteredOnScreen,
        sizeProvider = WindowSizeProvider.Fixed(DpSize(1024.dp, 768.dp))
    )
)
```

窗口系统会异步应用请求，并可能调整请求的状态。实际状态之后也可能发生变化，例如移动窗口或调整窗口大小时。可以通过 `WindowState.screenId` 和 `WindowState.bounds` 观察窗口的实际状态。

```kotlin
if (windowState.isInitialized) {
    Text("Current screen: ${windowState.screenId}")
    Text("Current bounds: ${windowState.bounds}")
}
```

对于对话框，可以通过 `DialogState` 和 `rememberDialogState()` 使用同样的异步模型。

### 选择屏幕 {id=choose-a-screen}

要指定希望窗口出现在哪块屏幕上，可以将 `initialScreenProvider` 传给 `rememberWindowState()`，也可以稍后调用 `WindowState.requestScreen()`。实际显示窗口的屏幕可以通过 `WindowState.screenId` 观察。

例如，可以请求将窗口放到可用宽度至少为 `1024.dp` 的屏幕上，若没有符合条件的屏幕则使用默认屏幕。

```kotlin
windowState.requestScreen {
    screens.firstOrNull { it.availableBounds.width >= 1024.dp }
        ?: defaultScreen
}
```

### 指定位置 {id=specify-position}

要更改窗口位置，可以将 `initialBoundsProvider` 传给 `rememberWindowState()`，也可以稍后调用 `WindowState.requestBounds()`。通过 `WindowState.bounds` 可以观察窗口的实际边界。

v2 API 使用 `WindowPositionProvider` 获取屏幕和父窗口的位置及尺寸信息。

对于常见的窗口位置，可以使用以下内置属性。

* `Default` 采用操作系统标准的窗口层叠排列方式。
* `Current` 保持窗口的当前位置。
* `CenteredOnScreen` 使窗口在屏幕上居中。
* `CenteredInParentWindow` 使窗口在父窗口内居中。

如需更精细地控制位置，可以使用以下位置提供函数。

* `Absolute()` 将窗口的起始角放在指定的 `x` 和 `y` 坐标处。
* `AlignedToScreen()` 使窗口相对于屏幕对齐，还可以通过可选参数指定偏移量。
    ```kotlin
    WindowPositionProvider.AlignedToScreen(
        alignment = Alignment.Center,
        offset = DpOffset(x = 16.dp, y = 16.dp)
    )
    ```
* `AlignedToParentWindow()` 将窗口锚定到父窗口，通常用于对话框。
    ```kotlin
    WindowPositionProvider.AlignedToParentWindow(
        // Anchors to the starting corner of the parent window
        anchor = Alignment.TopStart,
        // Applies alignment relative to the anchor point
        alignment = Alignment.Center
    )
    ```

### 指定大小 {id=specify-size}

大小也属于窗口边界的一部分，因此同样通过 `initialBoundsProvider` 或 `WindowState.requestBounds()` 进行配置。

v2 API 使用 `WindowSizeProvider` 获取屏幕和父窗口的大小信息，并查询窗口内容的固有尺寸。

常用的内置选项包括用于指定具体窗口大小的 `Fixed()`，以及采用标准尺寸 800 × 600 dp 的 `Default`。

如果需要自定义尺寸，传给 `WindowSizeProvider()` 的 Lambda 表达式可以访问屏幕的尺寸信息。对于对话框，还可以访问父窗口的尺寸信息。

```kotlin
WindowSizeProvider {
    val height = parentWindowMetrics!!.bounds.height
    DpSize(300.dp, height)
}
```

v2 API 支持一种常见需求，即按内容的首选尺寸设置窗口大小，同时在用户放大窗口时让内容填满窗口。`WindowSizeProvider.Unconstrained` 会计算内容尺寸，加上窗口边衬区，再将结果限制在屏幕可用尺寸之内。由于尺寸计算与布局相互独立，当用户调整窗口大小时，使用 `fillMaxSize()` 的内容仍会扩展并填满窗口。

```kotlin
WindowBoundsProvider(
    positionProvider = WindowPositionProvider.CenteredOnScreen,
    sizeProvider = WindowSizeProvider.Unconstrained
)
```

v2 版可组合函数 `Window()` 和 `DialogWindow()` 接受 `minSize` 和 `maxSize` 参数。在底层窗口管理器支持的情况下，用户调整窗口大小时将无法超出这些限制。

```kotlin
DialogWindow(
    onCloseRequest = { showDialog = false },
    state = dialogState,
    minSize = DpSize(250.dp, 250.dp),
    maxSize = DpSize(500.dp, 500.dp)
) {
    // ...
}
```

## 下一步 {id=what-s-next}

浏览[其他桌面端组件](compose-desktop-components.md)的教程。
