[//]: # (title: 弹出层)

<web-summary>了解如何在 Compose Multiplatform 中为下拉列表、工具提示和菜单创建弹出层，设置其位置并自定义其行为。</web-summary>

在 Compose Multiplatform 中，弹出层是一个浮动容器，它在同一窗口内将内容绘制在当前界面上方。

与多平台 `Dialog()` API 不同，`Popup()` 是非模态的。在 Compose Multiplatform 中，对话框是模态容器，会获取焦点、将内容居中，并通过暗色遮罩阻止用户与界面的其他部分交互。弹出层没有遮罩，不限制宽度，用户仍可与下层界面交互。弹出层默认不居中，要将它锚定到某个组件上，需要传入额外的参数。

如果需要中断用户当前的操作，要求用户做出决定后才能继续，例如处理确认请求、警告或简短表单，请使用 [`Dialog()`](https://developer.android.com/reference/kotlin/androidx/compose/ui/window/Dialog.composable)。有关桌面端独立的操作系统级对话框，请参见 [`DialogWindow()`](compose-desktop-top-level-windows-management.md#show-dialogs)。对于锚定在当前窗口内某个组件上的轻量级非阻塞叠加层，例如下拉列表、工具提示和菜单，请使用 `Popup()`。

## 设置弹出层的位置 {id=position-a-popup}

可以通过 `alignment` 和 `offset` 指定弹出层的位置，也可以自定义 `PopupPositionProvider` 来实现锚定定位。

简单的对齐方式如下。

```kotlin
var isPopupOpen by remember { mutableStateOf(false) }

Box(Modifier.padding(24.dp)) {
    Button(onClick = { isPopupOpen = !isPopupOpen }) {
        Text("Toggle popup")
    }

    if (isPopupOpen) {
        Popup(
            // Positions the popup relative to the button
            alignment = Alignment.TopStart,
            // Shifts the popup by (x, y) in pixels
            offset = IntOffset(30, 70),
            // Hides the popup when it is dismissed,
            // for example, when the user clicks outside it
            onDismissRequest = { isPopupOpen = false }
        ) {
            Box(
                Modifier
                    .background(Color.LightGray, RoundedCornerShape(4.dp))
                    .padding(12.dp)
            ) {
                Text("Popup content on top of UI")
            }
        }
    }
}
```

要锚定弹出层，请使用 `PopupPositionProvider`。

```kotlin
var isPopupOpen by remember { mutableStateOf(false) }

val belowAnchor = remember {
    object : PopupPositionProvider {
        override fun calculatePosition(
            anchorBounds: IntRect,
            windowSize: IntSize,
            layoutDirection: LayoutDirection,
            popupContentSize: IntSize
        ) = IntOffset(x = anchorBounds.left - 20, y = anchorBounds.bottom - 20)
    }
}

Column(Modifier.padding(24.dp)) {
    Box {
        Button(onClick = { isPopupOpen = !isPopupOpen }) {
            Text("Toggle menu")
        }

        if (isPopupOpen) {
            Popup(
                popupPositionProvider = belowAnchor,
                onDismissRequest = { isPopupOpen = false }
            ) {
                Box(
                    Modifier
                        .shadow(4.dp, RoundedCornerShape(4.dp))
                        .background(Color.White, RoundedCornerShape(4.dp))
                        .padding(12.dp)
                ) {
                    Text("Anchored to the button")
                }
            }
        }
    }
}
```

## 自定义行为 {id=customize-behavior}

使用 `PopupProperties` 可以控制弹出层如何处理焦点和关闭操作。

* `focusable` 决定弹出层是否接收按键事件，默认关闭。
* `dismissOnBackPress` 允许用户通过 Android 返回键或桌面端的 **Esc** 键关闭弹出层。此选项默认启用，需要设置 `focusable = true` 才会生效。
* `dismissOnClickOutside` 允许用户在弹出层边界之外按下时关闭弹出层，默认启用。

`Popup()` 及其 `PopupProperties` 都属于通用 API。不过，部分属性无法在通用源码集中使用。例如，iOS 提供了 `usePlatformInsets` 属性，用于将弹出层的内容限制在平台边衬区以内（即安全区域）。

## 下一步 {id=what-s-next}

有关完整的 API 细节，请参见 Jetpack Compose 文档中的以下参考条目。
* [`Popup()`](https://developer.android.com/reference/kotlin/androidx/compose/ui/window/Popup.composable)
* [`Dialog()`](https://developer.android.com/reference/kotlin/androidx/compose/ui/window/Dialog.composable)
