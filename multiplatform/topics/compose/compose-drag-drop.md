[//]: # (title: 拖放操作)

借助 Compose Multiplatform，用户可以在你的应用和其他应用之间双向拖放数据。使用 `dragAndDropSource` 和 `dragAndDropTarget` 修饰符可以指定哪些可组合项充当拖动源或放置目标。

> `dragAndDropSource` 和 `dragAndDropTarget` 修饰符仍处于实验阶段，可能会发生变化。使用前需要通过相应的注解选择加入。
> 
{style="warning"}

## 各平台的数据处理方式 {id="platform-specific-data-handling"}

`dragAndDropSource` 和 `dragAndDropTarget` 都是通用 API，但传输数据时需要使用各平台专属的数据类型封装数据。

* 在 Android 上，使用 Android 的 `ClipData` 对象。
    ```kotlin
    Modifier.dragAndDropSource { _ ->
        DragAndDropTransferData(
            ClipData.newPlainText(
                "text", text
            )
        )
    }
    ```
* 在 iOS 上，使用 UIKit 的 `UIDragItem`。
    ```kotlin
    Modifier.dragAndDropSource {
        DragAndDropTransferData(
            listOf(UIDragItem.fromString(text)))
        }
    ```
* 在桌面端，使用 AWT 的 `datatransfer.Transferable` 接口。
    ```kotlin
    Modifier.dragAndDropSource { offset ->
        DragAndDropTransferData(
            transferable = DragAndDropTransferable(
                StringSelection(text)
            )
        )
    }
    ```
* 在 Web 上，使用 `DataTransfer` 对象。
    ```kotlin
    Modifier.dragAndDropSource { _: Offset ->
        val dataTransfer = createDataTransfer()
        dataTransfer.setData("text/plain", text)
        DragAndDropTransferData(dataTransfer)
    }
    ```

## 创建拖动源 {id="creating-a-drag-source"}

请按以下步骤将可组合项设为拖动源。

1. 将 `dragAndDropSource` 修饰符应用到你的可组合项上。
2. （可选）添加 `drawDragDecoration` 回调，自定义拖动数据时的视觉效果。
3. 返回 `DragAndDropTransferData` 实例，用于描述要传输的数据、支持的操作和传输完成后的处理方式。

以下桌面端示例将 `Box()` 设为拖动源，提供可供传输的字符串。各平台的实现方式相同，只有封装数据的类型不同。

```kotlin
val exportedText = "Hello, drag and drop!"
// Measures and centers the text drawn on the drag box
val textMeasurer = rememberTextMeasurer()
Box(Modifier
    .size(200.dp)
    .background(Color.LightGray)
    .dragAndDropSource(
        // Creates a visual representation of the data being dragged
        // (white rectangle with the exportedText string centered on it).
        drawDragDecoration = {
            drawRect(
                color = Color.White, 
                topLeft = Offset(x = 0f, y = size.height/4),
                size = Size(size.width, size.height/2)
            )
            drawText(
                textMeasurer = textMeasurer,
                text = exportedText,
                topLeft = Offset(x = 16.dp.toPx(), y = size.height / 2 - 8.dp.toPx())
            )
        }
    ) { offset ->
        // Defines transferable data and supported transfer actions.
        // When an action is concluded, prints the result to
        // system output via onTransferCompleted().    
        DragAndDropTransferData(
            transferable = DragAndDropTransferable(
                StringSelection(exportedText)
            ),
            // List of actions supported by this drag source. The action type
            // is passed to the drop target together with the data, so
            // the target can reject inappropriate drops or interpret user expectations.
            supportedActions = listOf(
                DragAndDropTransferAction.Copy,
                DragAndDropTransferAction.Move,
                DragAndDropTransferAction.Link,
            ),
            dragDecorationOffset = offset,
            onTransferCompleted = { action -> 
                println("Action at the source: $action")
            }
        )
    }
) {
    Text("Drag me", Modifier.align(Alignment.Center))
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Box(Modifier.dragAndDropSource"}

## 创建放置目标 {id="creating-a-drop-target"}

请按以下步骤将可组合项设为放置目标。

1. 创建一个 `DragAndDropTarget` 对象，用 `remember` 记住它，并重写需要处理的拖放事件对应的方法。在本例中，我们会重写 `onStarted`、`onEnded` 和 `onDrop`。
2. 为可组合项应用 `dragAndDropTarget` 修饰符。传入 `shouldStartDragAndDrop` 回调，用于判断目标是否接受此次拖放操作，同时传入 `DragAndDropTarget` 对象本身。

以下桌面端示例将 `Box()` 设为放置目标，用于显示拖放到此处的文本。

```kotlin
var showTargetBorder by remember { mutableStateOf(false) }
var targetText by remember { mutableStateOf("Drop here") }
val coroutineScope = rememberCoroutineScope()
val dragAndDropTarget = remember {
    object: DragAndDropTarget {
        // Highlights the border of a potential drop target
        override fun onStarted(event: DragAndDropEvent) {
            showTargetBorder = true
        }

        override fun onEnded(event: DragAndDropEvent) {
            showTargetBorder = false
        }

        override fun onDrop(event: DragAndDropEvent): Boolean {
            // Prints the type of action to system output every time
            // a drag-and-drop operation is concluded.
            println("Action at the target: ${event.action}")
            val result = (targetText == "Drop Here")
            // Changes the text to the value dropped into the composable.
            targetText = event.awtTransferable.let {
                if (it.isDataFlavorSupported(DataFlavor.stringFlavor))
                    it.getTransferData(DataFlavor.stringFlavor) as String
                else
                    it.transferDataFlavors.first().humanPresentableName
            }
            // Reverts the text of the drop target to the initial
            // value after 2 seconds.
            coroutineScope.launch {
                delay(2.seconds)
                targetText = "Drop here"
            }
            return result
        }
    }
}

Box(Modifier
    .size(200.dp)
    .background(Color.LightGray)
    .then(
        if (showTargetBorder)
            Modifier.border(BorderStroke(3.dp, Color.Black))
        else
            Modifier
    )
    .dragAndDropTarget(
        // With "true" as the value of shouldStartDragAndDrop,
        // drag-and-drop operations are enabled unconditionally.    
        shouldStartDragAndDrop = { true },
        target = dragAndDropTarget
    )
) {
    Text(targetText, Modifier.align(Alignment.Center))
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="Box(Modifier.dragAndDropTarget"}

要试用拖放功能，请在 `Row()` 中并排放置两个 `Box()`，分别为它们应用 `dragAndDropSource` 和 `dragAndDropTarget` 修饰符。

```kotlin
Row(
    horizontalArrangement = Arrangement.SpaceEvenly,
    verticalAlignment = Alignment.CenterVertically,
    modifier = Modifier.fillMaxSize()
) {
    Box(Modifier.dragAndDropSource( /* ... */ )

    Box(Modifier.dragAndDropTarget( /* ... */ )
}
```

## 下一步 {id="what-s-next"}

有关这些修饰符的实现细节和常见用法，请参见 Jetpack Compose 文档中的[拖放操作](https://developer.android.com/develop/ui/compose/touch-input/user-interactions/drag-and-drop)。
