# 支持从右向左书写的语言

Compose Multiplatform 支持阿拉伯语、希伯来语和波斯语等从右向左书写的语言。该框架会自动处理大多数与这类语言相关的需求，并在使用这些语言时，根据系统的区域设置调整布局、对齐方式以及文本输入行为。

## 布局镜像 {id="layout-mirroring"}

当系统的区域设置采用从右向左书写的语言（RTL）时，Compose Multiplatform 会自动调整大多数界面组件的布局，包括间距、对齐方式和位置。

* **内边距、外边距以及对齐方式**  
   默认内边距和对齐方式会左右互换。例如，对于 `Modifier.padding(start: Dp, top: Dp, end: Dp, bottom: Dp)`，在从左向右（LTR）的布局中，`start` 对应左侧，`end` 对应右侧。在 RTL 布局中，`start` 对应右侧，`end` 对应左侧。

* **组件对齐**  
   对于文本、导航项和图标等界面元素，默认的 `Start` 对齐方式在 RTL 模式下会变成 `End`。

* **可水平滚动的列表**  
   水平列表会改变其中项目的对齐方式以及滚动方向。

* **按钮位置**  
   **Cancel** 和 **Confirm** 等常用按钮的位置会根据 RTL 阅读习惯调整。

## 强制指定布局方向 {id="forcing-layout-direction"}

有时，你可能需要保持某些用户界面元素（如徽标或图标）的原始方向，而不论布局方向如何设置。你可以为整个应用或特定组件明确指定布局方向，从而覆盖系统根据当前区域设置所决定的默认布局行为。

要阻止元素自动镜像，可以使用 `LayoutDirection.Rtl` 或 `LayoutDirection.Ltr` 强制指定方向。要在特定作用域内指定布局方向，请使用 `CompositionLocalProvider()`，使该方向适用于组合中的所有子组件。

```kotlin
CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr) {
    Column(modifier = Modifier.fillMaxWidth()) {
        // Components in this block will be laid out left-to-right
        Text("LTR Latin")
        TextField("Hello world\nHello world")
    }
}
```

## 在 RTL 布局中处理文本输入 {id="handling-text-input-in-rtl-layouts"}

Compose Multiplatform 支持在 RTL 布局中处理各种文本输入场景，包括混合方向的内容、特殊字符、数字以及表情符号等。 

设计支持 RTL 布局的应用时，请测试以下场景，以便发现潜在的本地化问题。

### 光标行为 {id="cursor-behavior"}

在 RTL 布局中，光标应遵循字符的逻辑顺序移动。例如：

* 输入阿拉伯文时，光标从右向左移动。插入 LTR 内容时，这些内容仍从左向右排列。
* 诸如文本选择、删除和插入等操作都会遵循文本的自然排列顺序。

### 双向文本 {id="bidi-text"}

Compose Multiplatform 使用 [Unicode 双向算法](https://www.w3.org/International/articles/inline-bidi-markup/uba-basics)处理和渲染双向文本，确保标点符号和数字正确对齐。

文本应按照预期的视觉顺序进行显示：标点符号和数字的位置应当正确对齐，阿拉伯文应从右向左排列，而英文则应从左向右排列。

以下测试样本包含了拉丁字母、阿拉伯字母以及这两种字母的双向组合：

```kotlin
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.MaterialTheme
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import org.jetbrains.compose.ui.tooling.preview.Preview

// Arabic text for "Hello World"
private val helloWorldArabic = "مرحبا بالعالم"

// Bidirectional text
private val bidiText = "Hello $helloWorldArabic world"

@Composable
@Preview
fun App() {
    MaterialTheme {
        LazyColumn(
            Modifier
                .fillMaxWidth()
                .padding(16.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            item {
                CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr) {
                    Column(modifier = Modifier.fillMaxWidth()) {
                        Text("Latin and BiDi in LTR")
                        TextField("Hello world")
                        TextField(bidiText)
                    }
                }
            }
            item {
                CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Rtl) {
                    Column(modifier = Modifier.fillMaxWidth()) {
                        Text("Arabic and BiDi in RTL")
                        TextField(helloWorldArabic)
                        TextField(bidiText)
                    }
                }
            }
        }
    }
}

// Wrap function for BasicTextField() to reduce code duplication
@Composable
internal fun TextField(
    text: String = ""
) {
    val state = rememberSaveable { mutableStateOf(text) }

    BasicTextField(
        modifier = Modifier
            .border(1.dp, Color.LightGray, RoundedCornerShape(8.dp))
            .padding(8.dp),
        value = state.value,
        singleLine = false,
        onValueChange = { state.value = it },
    )
}
```
{default-state="collapsed" collapsible="true" collapsed-title="item { CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Rtl) {"}

<img src="compose-rtl-bidi.png" alt="双向文本" width="600"/>

Compose Multiplatform 还能确保在复杂的双向文本格式中保持正确的对齐方式及间距，包括处理多行换行以及双向文本内容的嵌套结构。

### 数字与表情符号 {id="numbers-and-emojis"}

数字应与周围的文本正确对齐。东阿拉伯数字在 RTL 文本中应自然对齐，西阿拉伯数字则遵循通常的 LTR 排版规则。

表情符号应该能够适应从右到左以及从左到右的显示方式，在文本中保持正确的对齐位置与间距。

以下测试示例包含表情符号、东阿拉伯数字、西阿拉伯数字和双向文本。

```kotlin
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.BasicTextField
import androidx.compose.material.MaterialTheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.saveable.rememberSaveable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalLayoutDirection
import androidx.compose.ui.unit.LayoutDirection
import androidx.compose.ui.unit.dp
import org.jetbrains.compose.ui.tooling.preview.Preview

// Arabic text for "Hello World" with emojis
private val helloWorldArabic = "مرحبا بالعالم 🌎👋"

// Bidirectional text with numbers and emojis
private val bidiText = "67890 Hello $helloWorldArabic 🎉"

@Composable
@Preview
fun App() {
    MaterialTheme {
        LazyColumn(
            Modifier
                .fillMaxWidth()
                .padding(16.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            item {
                CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Ltr) {
                    Column(modifier = Modifier.fillMaxWidth()) {
                        TextField("Hello world 👋🌎")
                        TextField("Numbers: 🔢12345")
                        TextField(bidiText)
                    }
                }
            }
            item {
                CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Rtl) {
                    Column(modifier = Modifier.fillMaxWidth()) {
                        TextField(helloWorldArabic)
                        TextField("الأرقام: 🔢١٢٣٤٥")
                        TextField(bidiText)
                    }
                }
            }
        }
    }
}

// Wrap function for BasicTextField() to reduce code duplication
@Composable
internal fun TextField(
    text: String = ""
) {
    val state = rememberSaveable { mutableStateOf(text) }

    BasicTextField(
        modifier = Modifier
            .border(1.dp, Color.LightGray, RoundedCornerShape(8.dp))
            .padding(8.dp),
        value = state.value,
        singleLine = false,
        onValueChange = { state.value = it },
    )
}
```
{default-state="collapsed" collapsible="true" collapsed-title="item { CompositionLocalProvider(LocalLayoutDirection provides LayoutDirection.Rtl) {"}

<img src="compose-rtl-emoji.png" alt="数字与表情符号" width="600"/>

## Web 目标的字体 {id="fonts-for-web-targets"}

Web 目标缺少渲染某些文字（如阿拉伯文和中文）所需的内置字体。你需要将自定义备用字体添加到资源中并预加载，因为这些字体不会自动启用。

要预先加载备用字体，可以使用 `FontFamily.Resolver.preload()` 方法。例如：

```kotlin
val fontFamilyResolver = LocalFontFamilyResolver.current
val fontsLoaded = remember { mutableStateOf(false) }

if (fontsLoaded.value) {
   app.Content()
}

LaunchedEffect(Unit) {
   val notoEmojisBytes = loadEmojisFontAsBytes()
   val fontFamily = FontFamily(listOf(Font("NotoColorEmoji", notoEmojisBytes)))
   fontFamilyResolver.preload(fontFamily)
   fontsLoaded.value = true
}
```

有关如何为 Web 目标预加载资源，请参阅[预加载 API](compose-web-resources.md#preload-resources-using-the-compose-multiplatform-preload-api)。

## RTL 布局中的无障碍设计 {id="accessibility-in-rtl-layouts"}

Compose Multiplatform 支持 RTL 布局的无障碍功能，包括为屏幕阅读器提供正确的文本方向和顺序，以及支持手势操作。

### 屏幕阅读器 {id="screen-readers"}

屏幕阅读器会自动适应右到左的排版方式，从而确保用户能够按照正确的逻辑顺序进行阅读：

* RTL 格式的文本是从右向左阅读的，而混合方向的文本则遵循标准的双向文本显示规则。
* 标点符号和数字会按照正确的顺序被读出来。

在复杂的布局结构中，有必要明确遍历规则，以确保屏幕阅读器能够按照正确的顺序读取内容。

### 焦点导航 {id="focus-based-navigation"}

在 RTL 布局中，焦点导航也会遵循镜像布局。

* 焦点会从右向左、从上向下移动，从而遵循 RTL 格式内容的自然显示顺序。
* 诸如滑动或轻触之类的操作方式会自动适应这种镜像布局。

你还可以定义相应的遍历规则，以确保在使用向上或向下滑动等无障碍操作手势时，能够在不同遍历组之间进行正确的导航。

有关如何定义遍历语义以及设置遍历索引的详细信息，请参阅[无障碍功能](compose-accessibility.md#traversal-order)章节。

## 已知问题 {id="known-issues"}

我们在持续改进对 RTL 语言的支持，计划解决以下已知问题。

* 在 RTL 布局中输入非 RTL 字符时，光标位置不正确（[CMP-3096](https://youtrack.jetbrains.com/issue/CMP-3096)）
* 阿拉伯数字中的光标位置不正确（[CMP-2772](https://youtrack.jetbrains.com/issue/CMP-2772)）
* 修复 `TextDirection.Content` 问题（[CMP-2446](https://youtrack.jetbrains.com/issue/CMP-2446)）
