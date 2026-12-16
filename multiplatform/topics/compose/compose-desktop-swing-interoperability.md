[//]: # (title: 与 Swing 互操作)

本页介绍如何在 Compose Multiplatform 应用中使用 Swing 组件，以及如何在 Swing 应用中使用 Compose Multiplatform 组件。你还将了解这两种互操作方式的优势、限制及适用场景。

Compose Multiplatform 与 Swing 的互操作支持可以帮助你实现以下目标。
* 简化从 Swing 到 Compose Multiplatform 的应用迁移过程，让迁移更顺利。
* 当 Compose Multiplatform 没有对应组件时，可以使用 Swing 组件扩展应用功能。

在许多情况下，直接用 Compose Multiplatform 实现缺少的组件并将其贡献给社区，会比在 Compose Multiplatform 应用中嵌入 Swing 组件更有效。

<include from="compose-desktop-scrollbars.md" element-id="desktop-snippets-intro"/>

## Swing 互操作的适用场景与限制 {id=swing-interop-use-cases-and-limitations}

### 在 Swing 应用中使用 Compose Multiplatform 组件 {id=compose-multiplatform-component-in-a-swing-app}

第一种场景是将 Compose Multiplatform 组件添加到 Swing 应用中。可以使用 Swing 组件 `ComposePanel` 渲染应用中使用 Compose Multiplatform 编写的部分。对 Swing 而言，`ComposePanel` 就是一个普通的 Swing 组件，因此处理方式与其他 Swing 组件相同。

请注意，包括弹出层、工具提示和上下文菜单在内的所有 Compose Multiplatform 组件，都在 Swing 的 `ComposePanel` 内部渲染、定位和调整大小。因此，可以考虑将这些组件替换为基于 Swing 的实现，或者尝试以下两项新的实验性功能。

[离屏渲染](#experimental-off-screen-rendering)
: 允许将 Compose 面板直接渲染到 Swing 组件上。

[为弹出层、对话框和下拉菜单使用独立的平台视图](#experimental-separate-views-for-popups)
: 弹出层不再受原有可组合项画布或应用窗口边界的限制。

`ComposePanel` 适用于以下场景。
* 在应用中嵌入动画对象或包含多个动画对象的整个面板，例如表情选择器或以动画响应事件的工具栏。
* 在应用中实现图形或信息图等交互式绘制区域，使用 Compose Multiplatform 实现更方便。
* 将复杂的绘制区域（甚至带有动画）集成到应用中，Compose Multiplatform 可以简化实现。
* 替换 Swing 应用中复杂的界面部分。Compose Multiplatform 提供便捷的组件布局系统、丰富的内置组件以及快速创建自定义组件的多种方式。

### 在 Compose Multiplatform 应用中使用 Swing 组件 {id=swing-component-in-a-compose-multiplatform-app}

另一种场景是需要的组件在 Swing 中已有实现，但在 Compose Multiplatform 中没有对应组件。如果从头实现太费时，可以试试 `SwingPanel`。`SwingPanel` 函数充当包装器，负责管理叠放在 Compose Multiplatform 组件上方的 Swing 组件的大小、位置和渲染。

请注意，`SwingPanel` 中的 Swing 组件始终位于 Compose Multiplatform 组件上方，因此 `SwingPanel` 下方的内容会被 Swing 组件遮挡。为避免裁剪和重叠问题，可以试用[实验性的互操作混合渲染](#experimental-interop-blending)。如果仍有渲染出错的风险，可以相应地重新设计界面，也可以放弃使用 `SwingPanel`，自行实现缺少的组件，为技术发展贡献力量。

`SwingPanel` 适用于以下场景。
* 应用不需要弹出层、工具提示或上下文菜单，或者至少不需要在 `SwingPanel` 内使用它们。
* `SwingPanel` 的位置固定。这样可以减少 Swing 组件移动时产生的显示异常和渲染瑕疵。不过，位置固定并非硬性要求，请根据具体场景测试。
  
Compose Multiplatform 和 Swing 可以双向组合，让界面设计更灵活。例如，可以将 `SwingPanel` 放入 `ComposePanel`，再将后者放入另一个 `SwingPanel`。不过，使用这种嵌套组合之前，请考虑可能出现的渲染异常。示例代码请参见[嵌套 `SwingPanel` 和 `ComposePanel` 的布局](#layout-with-nested-swing-and-compose-multiplatform-components)。

## 在 Swing 应用中使用 Compose Multiplatform {id=use-compose-multiplatform-in-a-swing-application}

借助 `ComposePanel`，可以在 Swing 应用中使用 Compose Multiplatform 创建界面。请将 `ComposePanel` 实例添加到 Swing 布局中，并在 `setContent` 中定义组合内容。

```kotlin
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.Button
import androidx.compose.material.Surface
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.MutableState
import androidx.compose.runtime.mutableStateOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.awt.ComposePanel
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import java.awt.BorderLayout
import java.awt.Dimension
import javax.swing.JButton
import javax.swing.JFrame
import javax.swing.SwingUtilities
import javax.swing.WindowConstants

val northClicks = mutableStateOf(0)
val westClicks = mutableStateOf(0)
val eastClicks = mutableStateOf(0)

fun main() = SwingUtilities.invokeLater {
    val window = JFrame()

    // Creates ComposePanel
    val composePanel = ComposePanel()
    window.defaultCloseOperation = WindowConstants.EXIT_ON_CLOSE
    window.title = "SwingComposeWindow"

    window.contentPane.add(actionButton("NORTH", action = { northClicks.value++ }), BorderLayout.NORTH)
    window.contentPane.add(actionButton("WEST", action = { westClicks.value++ }), BorderLayout.WEST)
    window.contentPane.add(actionButton("EAST", action = { eastClicks.value++ }), BorderLayout.EAST)
    window.contentPane.add(
        actionButton(
            text = "SOUTH/REMOVE COMPOSE",
            action = {
                window.contentPane.remove(composePanel)
            }
        ),
        BorderLayout.SOUTH
    )

    // Adds ComposePanel to JFrame
    window.contentPane.add(composePanel, BorderLayout.CENTER)

    // Sets the content
    composePanel.setContent {
        ComposeContent()
    }

    window.setSize(800, 600)
    window.isVisible = true
}

fun actionButton(text: String, action: () -> Unit): JButton {
    val button = JButton(text)
    button.toolTipText = "Tooltip for $text button."
    button.preferredSize = Dimension(100, 100)
    button.addActionListener { action() }
    return button
}

@Composable
fun ComposeContent() {
    Box(
        modifier = Modifier.fillMaxSize(),
        contentAlignment = Alignment.Center
    ) {
        Row {
            Counter("West", westClicks)
            Spacer(modifier = Modifier.width(25.dp))
            Counter("North", northClicks)
            Spacer(modifier = Modifier.width(25.dp))
            Counter("East", eastClicks)
        }
    }
}

@Composable
fun Counter(text: String, counter: MutableState<Int>) {
    Surface(
        modifier = Modifier.size(130.dp, 130.dp),
        color = Color(180, 180, 180),
        shape = RoundedCornerShape(4.dp)
    ) {
        Column {
            Box(
                modifier = Modifier.height(30.dp).fillMaxWidth(),
                contentAlignment = Alignment.Center
            ) {
                Text(text = "${text}Clicks: ${counter.value}")
            }
            Spacer(modifier = Modifier.height(25.dp))
            Box(
                modifier = Modifier.fillMaxSize(),
                contentAlignment = Alignment.Center
            ) {
                Button(onClick = { counter.value++ }) {
                    Text(text = text, color = Color.White)
                }
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="composePanel.setContent { ComposeContent() }"}

<img src="compose-desktop-swing-composepanel.animated.gif" alt="集成 Swing 和 Compose" preview-src="compose-desktop-swing-composepanel.png" width="799"/>

### 实验性离屏渲染 {id=experimental-off-screen-rendering}

这种实验性模式允许将 `ComposePanel` 直接渲染到 Swing 组件上，避免在显示、隐藏 `ComposePanel` 或调整其大小时出现短暂的渲染异常。它还能在混用 Swing 组件与 Compose 面板时正确处理叠放顺序，使 Swing 组件可以显示在 `ComposePanel` 的上方或下方。不过，与默认的 Skia 渲染相比，这种模式可能带来额外的性能开销，面板越大，开销越高。

此模式仅影响 `ComposePanel` 组件。`ComposeWindow` 和 `ComposeDialog` 目前没有相应的设置。

> 离屏渲染处于[实验阶段](supported-platforms.md#compose-multiplatform-ui-framework-stability-levels)，请仅用于评估。
>
{style="warning"}

要为某个 `ComposePanel` 启用离屏渲染，请在创建时传入 `RenderSettings.SwingGraphics`。

```kotlin
val composePanel = ComposePanel(renderSettings = RenderSettings.SwingGraphics)
```

要为项目中的所有 `ComposePanel` 默认启用离屏渲染，请使用 `compose.swing.render.on.graphics` 功能开关。

* 启动时将该开关指定为 JVM 命令行参数。

    ```shell
    -Dcompose.swing.render.on.graphics=true
    ```
* 也可以在程序入口处将该开关传给 `System.setProperty()` 函数。

    ```kotlin
    fun main() {
        System.setProperty("compose.swing.render.on.graphics", "true")
        ...
    }
    ```

### 实验性功能：为弹出层使用独立视图 {id=experimental-separate-views-for-popups}

有时必须允许工具提示和下拉菜单等弹出元素超出原有可组合项画布或应用窗口的边界。例如，可组合视图没有占满整个屏幕，却需要弹出一个警告对话框。

> 为弹出层创建独立视图或窗口的功能处于[实验阶段](supported-platforms.md#compose-multiplatform-ui-framework-stability-levels)。使用前需要选择加入（详见下文），请仅用于评估。
>
{style="warning"}

要在桌面端为弹出层创建独立视图或窗口，请设置系统属性 `compose.layers.type`。支持以下值。
* `WINDOW` 将 `Popup` 和 `Dialog` 组件创建为独立的无装饰窗口。
* `COMPONENT` 将 `Popup` 或 `Dialog` 创建为同一窗口中的独立 Swing 组件。请注意，此设置要求启用离屏渲染（参见[实验性离屏渲染](#experimental-off-screen-rendering)一节），而离屏渲染仅适用于 `ComposePanel` 组件，不适用于整个窗口都使用 Compose 的应用。

请注意，弹出层和对话框仍无法在自身边界之外绘制任何内容，例如最外层容器的阴影。

以下代码示例使用了 `COMPONENT` 属性值。

```kotlin
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.size
import androidx.compose.runtime.Composable
import androidx.compose.ui.ExperimentalComposeUiApi
import androidx.compose.ui.Modifier
import androidx.compose.ui.awt.ComposePanel
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.Dialog
import javax.swing.JFrame
import javax.swing.JLayeredPane
import javax.swing.SwingUtilities
import javax.swing.WindowConstants

@OptIn(ExperimentalComposeUiApi::class)
fun main() = SwingUtilities.invokeLater {
    System.setProperty("compose.swing.render.on.graphics", "true")
    System.setProperty("compose.layers.type", "COMPONENT")

    val window = JFrame()
    window.defaultCloseOperation = WindowConstants.EXIT_ON_CLOSE

    val contentPane = JLayeredPane()
    contentPane.layout = null

    val composePanel = ComposePanel()
    composePanel.setBounds(200, 200, 200, 200)
    composePanel.setContent {
        ComposeContent()
    }
    
    // Uses the full window for dialogs
    composePanel.windowContainer = contentPane
    contentPane.add(composePanel)

    window.contentPane.add(contentPane)
    window.setSize(800, 600)
    window.isVisible = true
}

@Composable
fun ComposeContent() {
    Box(Modifier.fillMaxSize().background(Color.Green)) {
        Dialog(onDismissRequest = {}) {
            Box(Modifier.size(100.dp).background(Color.Yellow))
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="@OptIn(ExperimentalComposeUiApi::class) fun main()"}

## 在 Compose Multiplatform 应用中使用 Swing {id=use-swing-in-a-compose-multiplatform-application}

使用 `SwingPanel` 可以在 Compose Multiplatform 应用中通过 Swing 创建界面。请使用 `SwingPanel` 的 `factory` 参数创建 Swing 的 `JPanel`。

```kotlin
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.size
import androidx.compose.material.Button
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.awt.SwingPanel
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.singleWindowApplication
import java.awt.Component
import javax.swing.BoxLayout
import javax.swing.JButton
import javax.swing.JPanel

fun main() = singleWindowApplication(title = "SwingPanel") {
    val counter = remember { mutableStateOf(0) }

    val inc: () -> Unit = { counter.value++ }
    val dec: () -> Unit = { counter.value-- }

    Box(
        modifier = Modifier.fillMaxWidth().height(60.dp).padding(top = 20.dp),
        contentAlignment = Alignment.Center
    ) {
        Text("Counter: ${counter.value}")
    }

    Box(
        modifier = Modifier.fillMaxSize(),
        contentAlignment = Alignment.Center
    ) {
        Column(
            modifier = Modifier.padding(top = 80.dp, bottom = 20.dp)
        ) {
            Button("1. Compose Button: increment", inc)
            Spacer(modifier = Modifier.height(20.dp))

            SwingPanel(
                background = Color.LightGray,
                modifier = Modifier.size(270.dp, 90.dp),
                factory = {
                    JPanel().apply {
                        layout = BoxLayout(this, BoxLayout.Y_AXIS)
                        add(actionButton("1. Swing Button: decrement", dec))
                        add(actionButton("2. Swing Button: decrement", dec))
                        add(actionButton("3. Swing Button: decrement", dec))
                    }
                }
            )

            Spacer(modifier = Modifier.height(20.dp))
            Button("2. Compose Button: increment", inc)
        }
    }
}

@Composable
fun Button(text: String = "", action: (() -> Unit)? = null) {
    Button(
        modifier = Modifier.size(270.dp, 30.dp),
        onClick = { action?.invoke() }
    ) {
        Text(text)
    }
}

fun actionButton(
    text: String,
    action: () -> Unit
): JButton {
    val button = JButton(text)
    button.alignmentX = Component.CENTER_ALIGNMENT
    button.addActionListener { action() }

    return button
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="factory = { JPanel().apply { layout = BoxLayout(this, BoxLayout.Y_AXIS)"}

<img src="compose-desktop-swingpanel.animated.gif" alt="使用 SwingPanel 嵌入 Swing 组件" preview-src="compose-desktop-swingpanel.png" width="600"/>

### 在 Compose 状态变化时更新 Swing 组件 {id=update-swing-components-when-compose-state-changes}

要让 Swing 组件保持最新状态，请提供 `update: (T) -> Unit` 回调。每当可组合项状态发生变化或布局实例化时，都会调用该回调。以下示例展示如何在可组合项状态发生变化时更新 `SwingPanel` 中的 Swing 组件。

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.width
import androidx.compose.material.Button
import androidx.compose.material.Text
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.ui.awt.SwingPanel
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.window.application
import androidx.compose.ui.window.Window
import androidx.compose.ui.window.rememberWindowState
import java.awt.BorderLayout
import javax.swing.JPanel
import javax.swing.JLabel

val swingLabel = JLabel()

fun main() = application {
    Window(
        onCloseRequest = ::exitApplication,
        state = rememberWindowState(width = 400.dp, height = 200.dp),
        title = "SwingLabel"
    ) {
        val clicks = remember { mutableStateOf(0) }
        Column(
            modifier = Modifier.fillMaxSize().padding(20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            SwingPanel(
                modifier = Modifier.fillMaxWidth().height(40.dp),
                factory = {
                    JPanel().apply {
                        add(swingLabel, BorderLayout.CENTER)
                    }
                },
                update = {
                    swingLabel.text = "SwingLabel clicks: ${clicks.value}"
                }
            )
            Spacer(modifier = Modifier.height(40.dp))
            Row (
                modifier = Modifier.height(40.dp),
                verticalAlignment = Alignment.CenterVertically
            ) {
                Button(onClick = { clicks.value++ }) {
                    Text(text = "Increment")
                }
                Spacer(modifier = Modifier.width(20.dp))
                Button(onClick = { clicks.value-- }) {
                    Text(text = "Decrement")
                }
            }
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="factory = { JPanel().apply { add(swingLabel, BorderLayout.CENTER)} }, update = {"}

<img src="compose-desktop-swinglabel.animated.gif" alt="更新 Swing 标签" preview-src="compose-desktop-swinglabel.png" width="600"/>

### 实验性互操作混合渲染 {id=experimental-interop-blending}

默认情况下，使用 `SwingPanel` 包装器实现的互操作视图为矩形，位于前景，覆盖所有 Compose Multiplatform 组件。为了方便使用弹出元素，我们引入了对互操作混合渲染的实验性支持。

> 互操作混合渲染处于[实验阶段](supported-platforms.md#compose-multiplatform-ui-framework-stability-levels)，请仅用于评估。
>
{style="warning"}

要启用这项实验性功能，请将系统属性 `compose.interop.blending` 设为 `true`。必须在应用执行任何 Compose 代码前启用此属性，因此请使用 JVM 命令行参数 `-Dcompose.interop.blending=true`，或在入口处调用 `System.setProperty()`。

```kotlin
fun main() {
    System.setProperty("compose.interop.blending", "true")
    ...
}
```

启用互操作混合渲染后，以下场景也可以使用 Swing。

* **裁剪**。形状不再局限于矩形，`clip` 和 `shadow` 修饰符均能正确应用于 `SwingPanel`。
* **重叠**。可以在 `SwingPanel` 上方绘制任意 Compose Multiplatform 内容，并照常与之交互。

详情和已知限制见 [GitHub 上的说明](https://github.com/JetBrains/compose-multiplatform-core/pull/915)。

## 嵌套 Swing 和 Compose Multiplatform 组件的布局 {id=layout-with-nested-swing-and-compose-multiplatform-components}

借助互操作支持，既可以在 Compose Multiplatform 应用中添加 Swing 组件，也可以在 Swing 应用中添加 Compose Multiplatform 组件。还可以自由组合这两种方式，嵌套多个组件。

以下代码展示了如何在某个 `SwingPanel` 内已有的 `ComposePanel` 中再添加一个 `SwingPanel`，形成 Swing、Compose Multiplatform、Swing 三层嵌套结构。

```kotlin
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.*
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.runtime.*
import androidx.compose.ui.awt.*
import androidx.compose.ui.*
import androidx.compose.ui.draw.*
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.window.*
import androidx.compose.ui.unit.*
import java.awt.BorderLayout
import java.awt.Dimension
import java.awt.Insets
import javax.swing.*
import javax.swing.border.EmptyBorder

val Gray = java.awt.Color(64, 64, 64)
val DarkGray = java.awt.Color(32, 32, 32)
val LightGray = java.awt.Color(210, 210, 210)

data class Item(
    val text: String,
    val icon: ImageVector,
    val color: Color,
    val state: MutableState<Boolean> = mutableStateOf(false)
)
val panelItemsList = listOf(
    Item(text = "Person", icon = Icons.Filled.Person, color = Color(10, 232, 162)),
    Item(text = "Favorite", icon = Icons.Filled.Favorite, color = Color(150, 232, 150)),
    Item(text = "Search", icon = Icons.Filled.Search, color = Color(232, 10, 162)),
    Item(text = "Settings", icon = Icons.Filled.Settings, color = Color(232, 162, 10)),
    Item(text = "Close", icon = Icons.Filled.Close, color = Color(232, 100, 100))
)
val itemSize = 50.dp

fun java.awt.Color.toCompose(): Color {
    return Color(red, green, blue)
}

fun main() = application {
    Window(
        onCloseRequest = ::exitApplication,
        state = rememberWindowState(width = 500.dp, height = 500.dp),
        title = "Layout"
    ) {
        Column(
            modifier = Modifier.fillMaxSize().background(color = Gray.toCompose()).padding(20.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text(text = "Compose Area", color = LightGray.toCompose())
            Spacer(modifier = Modifier.height(40.dp))
            SwingPanel(
                background = DarkGray.toCompose(),
                modifier = Modifier.fillMaxSize(),
                factory = {
                    ComposePanel().apply {
                        setContent {
                            Box {
                                SwingPanel(
                                    modifier = Modifier.fillMaxSize(),
                                    factory = { SwingComponent() }
                                )
                                Box (
                                    modifier = Modifier.align(Alignment.TopStart)
                                        .padding(start = 20.dp, top = 80.dp)
                                        .background(color = DarkGray.toCompose())
                                ) {
                                    SwingPanel(
                                        modifier = Modifier.size(itemSize * panelItemsList.size, itemSize),
                                        factory = {
                                            ComposePanel().apply {
                                                setContent {
                                                    ComposeOverlay()
                                                }
                                            }
                                        }
                                    )
                                }
                            }
                        }
                    }
                }
            )
        }
    }
}

fun SwingComponent() : JPanel {
    return JPanel().apply {
        background = DarkGray
        border = EmptyBorder(20, 20, 20, 20)
        layout = BorderLayout()
        add(
            JLabel("TextArea Swing Component").apply {
                foreground = LightGray
                verticalAlignment = SwingConstants.NORTH
                horizontalAlignment = SwingConstants.CENTER
                preferredSize = Dimension(40, 160)
            },
            BorderLayout.NORTH
        )
        add(
            JTextArea().apply {
                background = LightGray
                lineWrap = true
                wrapStyleWord = true
                margin = Insets(10, 10, 10, 10)
                text = "The five boxing wizards jump quickly. " +
                "Crazy Fredrick bought many very exquisite opal jewels. " +
                "Pack my box with five dozen liquor jugs.\n" +
                "Cozy sphinx waves quart jug of bad milk. " +
                "The jay, pig, fox, zebra and my wolves quack!"
            },
            BorderLayout.CENTER
        )
    }
}

@Composable
fun ComposeOverlay() {
    Box(
        modifier = Modifier.fillMaxSize().
            background(color = DarkGray.toCompose()),
        contentAlignment = Alignment.Center
    ) {
        Row(
            modifier = Modifier.background(
                shape = RoundedCornerShape(4.dp),
                color = Color.DarkGray.copy(alpha = 0.5f)
            )
        ) {
            for (item in panelItemsList) {
                SelectableItem(
                    text = item.text,
                    icon = item.icon,
                    color = item.color,
                    selected = item.state
                )
            }
        }
    }
}

@Composable
fun SelectableItem(
    text: String,
    icon: ImageVector,
    color: Color,
    selected: MutableState<Boolean>
) {
    Box(
        modifier = Modifier.size(itemSize)
            .clickable { selected.value = !selected.value },
        contentAlignment = Alignment.Center
    ) {
        Column(
            modifier = Modifier.alpha(if (selected.value) 1.0f else 0.5f),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Icon(modifier = Modifier.size(32.dp), imageVector = icon, contentDescription = null, tint = color)
            Text(text = text, color = Color.White, fontSize = 10.sp)
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="fun SwingComponent() : JPanel { return JPanel().apply {"}

<img src="compose-desktop-swing-layout.animated.gif" alt="Swing 布局" preview-src="compose-desktop-swing-layout.png" width="600"/>

## 下一步 {id=what-s-next}

浏览[其他桌面端专属组件](https://github.com/JetBrains/compose-multiplatform/tree/master/tutorials#desktop)的教程。
