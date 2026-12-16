[//]: # (title: 无障碍支持)

Compose Multiplatform 提供了满足无障碍标准所需的关键功能，包括语义属性、无障碍 API，以及对屏幕阅读器和键盘导航等辅助技术的支持。

借助该框架，可以设计符合[《欧洲无障碍法案》](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32019L0882)（EAA）和[《Web 内容无障碍指南》](https://www.w3.org/TR/WCAG21/)（WCAG）要求的应用。

## 语义属性 {id=semantic-properties}

你可以使用语义属性定义组件的含义和作用，为无障碍、自动填充和测试等服务提供上下文信息。

语义树是界面的简化表示，由语义属性构成。在可组合函数中定义语义属性后，这些属性会自动添加到语义树中。辅助技术通过遍历语义树与应用交互，无需遍历整棵界面树。

以下是与无障碍功能密切相关的语义属性。

* `contentDescription` 为 [`IconButton`](https://kotlinlang.org/api/compose-multiplatform/material3/androidx.compose.material3/-icon-button.html) 和 [`FloatingActionButton`](https://kotlinlang.org/api/compose-multiplatform/material3/androidx.compose.material3/-floating-action-button.html) 等不含文字或含义不明确的界面元素提供描述。它是最主要的无障碍 API，用于提供供屏幕阅读器朗读的文本标签。

  ```kotlin
  Modifier.semantics { contentDescription = "Description of the image" }
  ```

* `role` 告知无障碍服务界面组件的功能类型，例如按钮、复选框或图片。这样，屏幕阅读器就能识别交互方式并正确播报该元素。

  ```kotlin
  Modifier.semantics { role = Role.Button }
  ```

* `stateDescription` 描述可交互界面元素的当前状态。

  ```kotlin
  Modifier.semantics { stateDescription = if (isChecked) "Checked" else "Unchecked" }
  ```

* `testTag` 为可组合元素分配唯一标识符，以便在 Android 上使用 Espresso 框架或在 iOS 上使用 XCUITest 进行界面测试。也可以将 `testTag` 用于调试或其他需要组件标识符的自动化场景。

  ```kotlin
  Modifier.testTag("my_unique_element_id")
  ```

完整的语义属性列表见 Jetpack Compose API 参考中的 [`SemanticsProperties`](https://developer.android.com/reference/kotlin/androidx/compose/ui/semantics/SemanticsProperties)。

## 遍历顺序 {id=traversal-order}

默认情况下，屏幕阅读器按照界面元素的布局，从左到右、从上到下依次导航。不过，面对复杂布局时，屏幕阅读器可能无法自动确定正确的朗读顺序。对于表格、嵌套视图等含有容器视图且支持滚动和缩放内部视图的布局，这一点尤其重要。

要确保在复杂视图中滚动和滑动时朗读顺序正确，请设置与遍历有关的语义属性。这样也能确保使用向上或向下轻扫的无障碍手势时，可以在不同的遍历组之间正确导航。

组件的遍历索引默认为 `0f`。相对于其他组件，索引值越小，组件的内容描述就越早被朗读。

例如，要让屏幕阅读器优先朗读某个悬浮操作按钮，可以将其遍历索引设为 `-1f`。

```kotlin
@Composable
fun FloatingBox() {
    Box(
        modifier =
        Modifier.semantics {
            isTraversalGroup = true
            // Sets a negative index to prioritize over elements with the default index
            traversalIndex = -1f
        }
    ) {
        FloatingActionButton(onClick = {}) {
            Icon(
                imageVector = Icons.Default.Add,
                contentDescription = "Icon of floating action button"
            )
        }
    }
}
```

## 下一步 {id=what-s-next}

进一步了解 iOS 的无障碍功能。

* [高对比度主题](compose-ios-accessibility.md#high-contrast-theme)
* [使用 XCTest 框架测试无障碍功能](compose-ios-accessibility.md#test-accessibility-with-xctest-framework)
* [通过触控板和键盘控制应用](compose-ios-accessibility.md#control-via-trackpad-and-keyboard)
* [将语义树与 iOS 无障碍树同步](compose-ios-accessibility.md#choose-the-tree-synchronization-option)（适用于 Compose Multiplatform 1.7.3 及更早版本）

进一步了解桌面端的无障碍功能。

* [在 Windows 上启用无障碍功能](compose-desktop-accessibility.md#enabling-accessibility-on-windows)
* [使用 macOS 和 Windows 工具测试应用](compose-desktop-accessibility.md#example-custom-button-with-semantic-rules)

实现细节请参见 [Jetpack Compose 文档](https://developer.android.com/develop/ui/compose/accessibility)。
