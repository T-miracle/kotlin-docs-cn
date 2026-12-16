# 使用修饰符

修饰符用于装饰可组合项或扩展其功能。你可以用它们执行以下操作。

* 更改可组合项的大小、布局、行为和外观。
* 添加无障碍标签等信息。
* 处理用户输入。
* 添加点击、滚动、拖动或缩放等高级交互功能。

## 串联修饰符 {id="chaining-modifiers"}

可以串联多个修饰符，组合出不同的效果。

```kotlin
@Composable
private fun Greeting(name: String) {
    Column(
        // Chained `Modifier` functions:
        modifier = Modifier
            // `Modifier.padding(24.dp)` adds padding around the column
            .padding(24.dp)
            // `Modifier.fillMaxWidth()` makes the column expand to fill the available width
            .fillMaxWidth()
    ) {
        Text(text = "Hello,")
        Text(text = name)
    }
}
```

**链中修饰符函数的调用顺序非常重要**。每个函数都基于前一个函数返回的 `Modifier` 对象进行修改，因此调用顺序直接影响可组合项最终的行为和外观。

## 内置修饰符 {id="built-in-modifiers"}

Compose Multiplatform 提供了诸如 `size`、`padding` 和 `offset` 等内置修饰符，用于处理常见的布局和定位任务。

### 大小修饰符 {id="size-modifiers"}

要设置固定大小，请使用 `size` 修饰符。要覆盖传入的尺寸约束，请使用 `requiredSize` 修饰符。

```kotlin
@Composable
fun Card() {
    // Sets the row size to 400x100 dp
    Row(modifier = Modifier.size(width = 400.dp, height = 100.dp)
    ) {
        Image(
            // Sets the required size to 150x150 dp and overrides the parent`s 100 dp limit
            modifier = Modifier.requiredSize(150.dp)
        )
        Column {
            // The content takes the remaining space within the row
        }
    }
}
```

### 内边距修饰符 {id="padding-modifiers"}

使用 `padding` 可以为元素添加内边距，也可以使用 `paddingFromBaseline` 根据基线位置动态设置内边距。

```kotlin
@Composable
fun Card() {
    Row {
        Column {
            // Applies padding to adjust the position relative to the baseline
            Text(
                text = "Title",
                modifier = Modifier.paddingFromBaseline(top = 50.dp)
            )
            // Follows the default arrangement as there is no padding specified
            Text(text = "Subtitle")
        }
    }
}
```

### 偏移修饰符 {id="offset-modifiers"}

使用 `offset` 修饰符可以沿 X 轴和 Y 轴指定偏移量，调整布局相对于原始位置的位置。

```kotlin
@Composable
fun Card() {
    Row {
        Column {
            // Positions the text normally with no offsets applied
            Text(text = "Title")
            
            // Moves the text slightly to the right with the 4.dp offset along the X-axis,
            // while keeping the original vertical position
            Text(
                text = "Subtitle",
                modifier = Modifier.offset(x = 4.dp)
            )
        }
    }
}
```

## 作用域修饰符 {id="scoped-modifiers"}

作用域修饰符也称为父数据修饰符，用于向父布局传递子组件的布局需求。例如，要让子组件与父级 `Box` 大小相同，可以使用 `matchParentSize` 修饰符。

```kotlin
@Composable
fun MatchParentSizeComposable() {
    Box {
        // Takes size of its parent Box
        Spacer(
            Modifier
                .matchParentSize() 
                .background(Color.LightGray)
        )
        // The largest child, determines the Box size
        Card()
    }
}
```

另一个例子是 `RowScope` 或 `ColumnScope` 中的 `weight` 修饰符。它决定可组合项相对于同级可组合项应占多少空间。

```kotlin
@Composable
fun Card() {
    Row(
        // Takes the full width of its parent
        modifier = Modifier.fillMaxWidth() 
    ) {
        Image(
            /* Placeholder for loading an image */,
            // Assigns a weight of 1f to occupy one fraction of the available space 
            modifier = Modifier.weight(1f) 
        )
        
        Column(
            // Assigns a weight of 2f, taking twice the width compared to the Image
            modifier = Modifier.weight(2f)
        ) {
            // Content inside the column
        }
    }
}
```

## 提取并复用修饰符 {id="extracting-and-reusing-modifiers"}

可以将串联的修饰符提取到变量或函数中以便复用。这样既能提高代码可读性，也可能通过复用修饰符提升性能。

```kotlin
val commonModifier = Modifier
    .padding(16.dp)
    .background(Color.LightGray)

@Composable
fun Example() {
    // Applies the reusable modifier with padding and background color
    Text("Reusable modifier", modifier = commonModifier)

    // Reuses the same modifier for the Button
    Button(
        onClick = { /* Do something */ },
        modifier = commonModifier
    )
    {
        Text("Button with the same modifier")
    }
}
```

## 自定义修饰符 {id="custom-modifiers"}

Compose Multiplatform 内置了适用于许多常见场景的修饰符，你也可以自行定义修饰符。

创建自定义修饰符有以下几种方式。

* [串联现有修饰符](https://developer.android.com/develop/ui/compose/custom-modifiers#chain-existing)
* [使用可组合的修饰符工厂函数](https://developer.android.com/develop/ui/compose/custom-modifiers#create_a_custom_modifier_using_a_composable_modifier_factory)
* [使用更底层的 `Modifier.Node` API](https://developer.android.com/develop/ui/compose/custom-modifiers#implement-custom)

## 下一步 {id="what-s-next"}

详情请参见 [Jetpack Compose 文档](https://developer.android.com/develop/ui/compose/modifiers)。
