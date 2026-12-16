# 布局基础

要在 Compose Multiplatform 中高效构建界面，需要先了解布局的基本原理、布局阶段，以及构建界面时常用的组件和工具。

## 可组合函数 {id="composable-functions"}

你可以通过定义一组可组合函数来构建界面。这些函数接收数据并生成相应的界面元素。`@Composable` 注解告诉 Compose 编译器，该函数能将数据转换为界面。

以下是显示文本的简单可组合函数。

```kotlin
@Composable
fun Greeting(name: String) {
    Text(text = "Hello, $name!")
}
```

## 列、行和框 {id="column-row-and-box"}

可以使用以下基础组件构建布局。

* 使用 `Column` 可以将元素垂直排列在屏幕上。
* 使用 `Row` 可以将元素水平地排列在屏幕上。
* 使用 `Box` 可以将多个元素堆叠在一起。 
* 使用 `Row` 和 `Column` 的变体 `FlowRow` 和 `FlowColumn` 构建响应式布局。容器空间不足时，元素会自动换行或换列。
 
    ```kotlin
    @Composable
    fun ResponsiveLayout() {
        FlowRow {
            Text(text = "Item 1")
            Text(text = "Item 2")
            Text(text = "Item 3")
        }
    }
    ```

## 修饰符 {id="modifiers"}

修饰符让你以声明式方式装饰可组合项或调整其行为。通过控制尺寸、对齐方式、内边距和交互行为等属性，可以自定义布局和交互方式。

例如，你可以为文本添加内边距并使其居中显示：

```kotlin
@Composable
fun ModifierExample() {
    Text(
        text = "Hello with padding",
        modifier = Modifier.padding(16.dp)
    )
}
```

详情请参见 [](compose-layout-modifiers.md)。

## 下一步 {id="what-s-next"}

* 深入了解 [Jetpack Compose 文档](https://developer.android.com/develop/ui/compose/layouts)中的布局知识。
* 了解组件的[生命周期](compose-lifecycle.md)。
