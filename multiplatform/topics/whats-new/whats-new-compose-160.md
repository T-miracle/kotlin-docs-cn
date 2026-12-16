[//]: # (title: Compose Multiplatform 1.6.0 新特性)

以下是 Compose Multiplatform 1.6.0 版本的亮点：

* [破坏性变更](#breaking-changes)
* [改进资源 API（所有平台）](#improved-resources-api-all-platforms)
* [无障碍支持](#accessibility-support)
* [界面测试 API（实验性，所有平台）](#ui-testing-api-experimental-all-platforms)
* [为弹出窗口、对话框和下拉列表使用独立的平台视图](#separate-platform-views-for-popups-dialogs-and-dropdowns-ios-desktop)。
* [来自 Jetpack Compose 和 Material 3 的变更（所有平台）](#changes-from-jetpack-compose-and-material-3-all-platforms)
* [框架稳定版提供 Kotlin/Wasm 制品](#kotlin-wasm-artifacts-available-in-stable-versions-of-the-framework)
* [已知问题：缺少依赖项](#known-issues-missing-dependencies)

## 依赖项 {id="dependencies"}

这个版本的 Compose Multiplatform 是基于以下 Jetpack Compose 库开发的：

* [Compiler 1.5.8](https://developer.android.com/jetpack/androidx/releases/compose-compiler#1.5.8)
* [Runtime 1.6.1](https://developer.android.com/jetpack/androidx/releases/compose-runtime#1.6.1)
* [UI 1.6.1](https://developer.android.com/jetpack/androidx/releases/compose-ui#1.6.1)
* [Foundation 1.6.1](https://developer.android.com/jetpack/androidx/releases/compose-foundation#1.6.1)
* [Material 1.6.1](https://developer.android.com/jetpack/androidx/releases/compose-material#1.6.1)
* [Material3 1.2.0](https://developer.android.com/jetpack/androidx/releases/compose-material3#1.2.0)

## 破坏性变更 {id="breaking-changes"}

### 默认裁剪设置了 lineHeight 的文本内边距 {id="padding-for-text-with-lineheight-set-trimmed-by-default"}

新增[对 LineHeightStyle.Trim 的支持](https://developer.android.com/reference/kotlin/androidx/compose/ui/text/style/LineHeightStyle.Trim)后，Compose Multiplatform 处理文本内边距的方式与 Android 保持一致。详情请参阅[此拉取请求](https://github.com/JetBrains/compose-multiplatform-core/pull/897)。

这与 [1.6.0-alpha01 版本](https://developer.android.com/jetpack/androidx/releases/compose-material#1.6.0-alpha01)中对 `compose.material` 的修改一致：
* 在 Android 上，`includeFontPadding` 参数默认为 `false`。有关背景信息，请参阅[关于 Compose Multiplatform 为什么不使用此参数的讨论](https://github.com/JetBrains/compose-multiplatform/issues/2477#issuecomment-1825716543)。
* 默认的行高样式已更改为 `Trim.None` 和 `Alignment.Center`。Compose Multiplatform 现在支持 `LineHeightStyle.Trim`，并将 `Trim.None` 设置为默认值。
* 在 `Typography` 的 `TextStyle` 中显式指定了 `lineHeight`，由此引出了[下一项破坏性变更](#using-fontsize-in-materialtheme-requires-lineheight)。

### 在 MaterialTheme 中使用 fontSize 时需设置 lineHeight {id="using-fontsize-in-materialtheme-requires-lineheight"}

> 此变更仅影响 `material` 组件，因为 `material3` 已有这项限制。
>
{style="note"}

如果你在 `MaterialTheme` 中为 `Text` 组件设置 `fontSize`，但未设置 `lineHeight`，实际行高就不会随字号调整。因此，每次设置 `fontSize` 时都需要显式指定 `lineHeight`。

Jetpack Compose 现在[建议](https://issuetracker.google.com/issues/321872412)避免直接设置字号：

> 如需使用非标准文本尺寸，我们建议遵循 Material 设计系统，选择不同的[排版比例](https://m2.material.io/design/typography/the-type-system.html#type-scale)，避免直接修改字号。也可以使用 `style = LocalTextStyle.current.copy(lineHeight = TextUnit.Unspecified)` 覆盖行高，或自行创建完整的 `Typography` 对象。
>
{style="tip"}

### 新的资源组织方式 {id="new-approach-to-resource-organization"}

如果你在 Compose Multiplatform 1.6.0 的预览版中使用过资源 API，请仔细阅读[当前版本的文档](compose-multiplatform-resources.md)。从 1.6.0-beta01 开始，资源文件必须按新的方式存放在项目目录中，代码才能访问它们。

## 跨平台更新 {id="across-platforms"}

### 改进资源 API（所有平台） {id="improved-resources-api-all-platforms"}

新的实验性 API 增加了对字符串和字体的支持，让你能更方便地在 Kotlin 通用代码中共享和访问资源：

* 可以按照以下配置或条件组织资源：
  * 区域设置
  * 图像分辨率
  * 浅色和深色主题
* Compose Multiplatform 现在会为每个项目生成一个 `Res` 对象，从而便于直接访问资源。

要了解资源限定符的详细信息和新资源 API 的用法，请参阅[图片与资源](compose-multiplatform-resources.md)。

### 界面测试 API（实验性，所有平台） {id="ui-testing-api-experimental-all-platforms"}

原本仅适用于桌面端和 Android 的 Compose Multiplatform 实验性界面测试 API 现已支持所有平台。你可以编写并运行通用测试，在框架支持的每个平台上验证应用界面的行为。该 API 使用的查找器、断言、操作和匹配器与 Jetpack Compose 完全相同。

> 基于 JUnit 的测试仅支持在桌面端项目中使用。
>
{style="note"}

有关设置说明和测试示例，请参阅[测试 Compose Multiplatform UI](compose-test.md)。

### 来自 Jetpack Compose 和 Material 3 的变更（所有平台） {id="changes-from-jetpack-compose-and-material-3-all-platforms"}

#### Jetpack Compose 1.6.1 {id="jetpack-compose-1-6-1"}

合并 Jetpack Compose 的最新版本后，所有平台上的性能都会得到提升。详情请参阅[Android 开发者博客上的相关公告](https://android-developers.googleblog.com/2024/01/whats-new-in-jetpack-compose-january-24-release.html)。

此次版本还包含其他一些值得注意的功能：
* 这一关于默认字体内边距的变更仅对 Android 目标平台有效。不过，务必注意这一变更可能带来的[副作用](#using-fontsize-in-materialtheme-requires-lineheight)。
* Compose Multiplatform 的其他目标此前已支持使用鼠标选择文本。从 1.6.0 开始，Android 也支持这一功能。

Jetpack Compose 中的一些功能尚未被移植到 Compose Multiplatform 中：
* [BasicTextField2](https://github.com/JetBrains/compose-multiplatform/issues/4218)
* [对非线性字体缩放功能的支持](https://github.com/JetBrains/compose-multiplatform/issues/4305)
* [多段文本填充边界框](https://github.com/JetBrains/compose-multiplatform/issues/4236)
* [跨平台拖放功能](https://github.com/JetBrains/compose-multiplatform/issues/4235)。目前仅在 Android 平台上可用。在桌面端，你可以使用现有的 API `Modifier.onExternalDrag` 来实现这一功能。

JetBrains 团队正在努力在 Compose Multiplatform 的未来版本中加入这些功能。

#### Compose Material 3 1.2.0 {id="compose-material-3-1-2-0"}

版本亮点：
* 新增实验性分段按钮组件 `Segmented Button`，支持单选和多选。
* 新增颜色和表面样式选项，便于在界面中突出重要内容。
  * 实现方面的变化：`ColorScheme` 对象现在不可变。如果代码会直接修改 `ColorScheme` 中的颜色，请改用 [copy](https://developer.android.com/reference/kotlin/androidx/compose/material3/ColorScheme#copy(androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color,androidx.compose.ui.graphics.Color)) 方法。
  * 以前只能设置单个表面颜色值，现在可以为表面和表面容器分别选择多种颜色，配色更灵活。

有关 Material 3 中各项变更的更多详细信息，请参阅[Material Design 博客上的版本更新公告](https://material.io/blog/material-3-compose-1-2)。

### 为弹出窗口、对话框和下拉菜单使用独立的平台视图（iOS、桌面端） {id="separate-platform-views-for-popups-dialogs-and-dropdowns-ios-desktop"}

有时，工具提示和下拉菜单等弹出元素需要超出原有可组合组件的布局或应用窗口的边界。例如，当一个未占满屏幕的可组合视图需要显示警告对话框时，就会遇到这种情况。1.6.0 为此提供了可靠的解决方案。

请注意，弹出窗口和对话框仍无法在自身边界之外绘制内容，例如顶层容器的阴影。

#### iOS（稳定） {id="ios-stable"}

在 iOS 上，此功能默认启用。要恢复之前的行为，请将 `platformLayers` 参数设为 `false`：

```kotlin
ComposeUIViewController(
    configure = {
        platformLayers = false
    }
) {
    // your Compose code
}
```

#### 桌面端（实验性） {id="desktop-experimental"}

要在桌面端使用该功能，请设置 `compose.layers.type` 系统属性。支持的取值包括：
* `WINDOW`：将 `Popup` 和 `Dialog` 创建为独立的无装饰窗口。
* `COMPONENT`：在同一窗口中将 `Popup` 或 `Dialog` 创建为独立的 Swing 组件。此模式仅适用于离屏渲染，需要将 `compose.swing.render.on.graphics` 设为 `true`（详见 Compose Multiplatform 1.5.0 发布说明中的[增强 Swing 互操作性](https://blog.jetbrains.com/kotlin/2023/08/compose-multiplatform-1-5-0-release/#enhanced-swing-interop)一节）。注意，离屏渲染仅适用于 `ComposePanel` 组件，不适用于占据整个窗口的应用。

下面是一个使用 `COMPONENT` 属性的代码示例：

```kotlin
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
    composePanel.windowContainer = contentPane  // Use the full window for dialogs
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
{initial-collapse-state="collapsed" collapsible="true"  collapsed-title="val window = JFrame()"}

无论父级 `ComposePanel`（绿色）的边界如何，`Dialog`（黄色）都会被完整绘制出来：

![超出父面板边界的对话框](compose-desktop-separate-dialog.png){width=700}

### 支持文本装饰线样式（iOS、桌面端、Web） {id="support-for-text-decoration-line-styles-ios-desktop-web"}

现在可以通过 `PlatformTextStyle` 类设置文本装饰线的样式。

> 通用源码集中没有这个类，因此需要在平台专属代码中使用它。
>
{style="warning"}

设置虚线下划线样式的示例：

```kotlin
Text(
  "Hello, Compose",
  style = TextStyle(
    textDecoration = TextDecoration.Underline,
    platformStyle = PlatformTextStyle (
      textDecorationLineStyle = TextDecorationLineStyle.Dotted
    )
  )
)
```

可用样式包括实线、双线、点线、虚线和波浪线。所有选项请参阅[源代码](https://github.com/JetBrains/compose-multiplatform-core/blob/jb-main/compose/ui/ui-text/src/skikoMain/kotlin/androidx/compose/ui/text/TextDecorationLineStyle.kt#L21)。

### 访问系统已安装的字体（iOS、桌面端、Web） {id="accessing-fonts-installed-on-the-system-ios-desktop-web"}

现在，你可以在 Compose Multiplatform 应用中使用 `SystemFont` 类，按指定的字体样式和字重加载系统中安装的字体：

```kotlin
import androidx.compose.ui.text.platform.SystemFont

FontFamily(SystemFont("Menlo", weight = 700))
FontFamily(SystemFont("Times New Roman", FontWeight.Bold))
FontFamily(SystemFont("Webdings"))
```

在桌面端，你可以通过仅指定一个字体家族名称来使用 `FontFamily` 函数加载所有可用的字体样式（详细示例请参阅[代码样本](https://github.com/JetBrains/compose-multiplatform-core/blob/release/1.6.0/compose/desktop/desktop/samples/src/jvmMain/kotlin/androidx/compose/desktop/examples/fonts/Fonts.jvm.kt)）：

```kotlin
FontFamily("Menlo")
```

## iOS {id="ios"}

### 无障碍支持 {id="accessibility-support"}

在 iOS 上，Compose Multiplatform 现在可为残障用户提供与原生 iOS 界面一致的无障碍体验：

* 屏幕阅读器与 VoiceOver 功能都能够访问 Compose 界面中的内容。
* Compose UI 在导航和交互方面支持与原生 UI 相同的操作手势。

这也意味着无障碍框架和 XCTest 框架可以使用 Compose Multiplatform 中的语义数据。

有关实现和自定义 API 的详细信息，请参阅[对 iOS 无障碍功能的支持](compose-ios-accessibility.md)。

### 更改可组合视图的不透明度 {id="changing-opacity-for-composable-view"}

`ComposeUIViewController` 类新增了一个配置选项，可以将视图背景设为透明。

> 透明背景需要额外的混合渲染操作，会影响性能。
>
{style="note"}

```kotlin
val appController = ComposeUIViewController(configure = {
      this.opaque = false
}) {
    App()
}
```

下面的示例展示了透明背景的效果：

![Compose 中 opaque = false 的效果](compose-opaque-property.png){width=700}

### 在 SelectionContainer 中轻点两次或三次选择文本 {id="selecting-text-in-selectioncontainer-by-double-and-triple-tap"}

以前，iOS 版 Compose Multiplatform 仅在文本输入框中支持通过多次轻点来选择文本。现在，在 `SelectionContainer` 内轻点两次或三次，也可以选中 `Text` 组件显示的文本。

### 与 UIViewController 互操作 {id="interop-with-uiviewcontroller"}

某些没有以 `UIView` 的形式实现的原生 API，例如 `UITabBarController` 或 `UINavigationController`，无法通过[现有的互操作机制](compose-uikit-integration.md)被集成到 Compose Multiplatform 视图中。

现在可以使用 `UIKitViewController` 在 Compose 界面中嵌入 iOS 原生视图控制器。

### 在文本字段中长按或轻点时模拟原生插入光标行为 {id="native-like-caret-behavior-by-long-single-taps-in-text-fields"}

Compose Multiplatform 文本字段中插入光标的行为更接近原生 iOS 了：
* 在文本字段中轻点一次时，插入光标的定位更精确。
* 在文本字段中长按并拖动，会移动光标，而不会像在 Android 系统中那样进入选择模式。

## 桌面端 {id="desktop"}

### 实验性支持改进的互操作混合渲染 {id="experimental-support-of-improved-interop-blending"}

以前，通过 `SwingPanel` 包装的互操作视图只能是矩形，而且始终位于最前方，遮挡所有 Compose Multiplatform 组件，影响下拉菜单、消息提示条等弹出元素的使用。新的实现解决了这个问题，现在可以在以下场景中使用 Swing：

* 裁剪。现在不再局限于矩形，裁剪和阴影修饰符都可以正常应用于 SwingPanel。

    ```kotlin
    // Flag necessary to enable the experimental blending 
    System.setProperty("compose.interop.blending", "true")
  
    SwingPanel(
        modifier = Modifier.clip(RoundedCornerShape(6.dp))
        //...
    )
    ```
  
  你可以看到，左边是没有使用这一功能时 `JButton` 的显示效果，而右边则是使用了实验性混合效果后的显示结果：

  ![使用 SwingPanel 实现正确的裁剪效果](compose-swingpanel-clipping.png)
* 重叠。你可以将任意 Compose Multiplatform 内容放在 `SwingPanel` 上方，并照常与其交互。例如，下图中的 Snackbar 位于 Swing 面板上方，包含可点击的 **OK** 按钮：

  ![修正与 SwingPanel 的重叠部分](compose-swingpanel-overlapping.png)

有关已知的限制因素及其他详细信息，请参阅[该拉取请求的描述](https://github.com/JetBrains/compose-multiplatform-core/pull/915)。

## Web {id="web"}

### 框架稳定版提供 Kotlin/Wasm 制品 {id="kotlin-wasm-artifacts-available-in-stable-versions-of-the-framework"}

Compose Multiplatform 的稳定版现已提供 Kotlin/Wasm 目标的制品。升级到 1.6.0 后，无需再在依赖项列表中指定 `compose-ui` 库的 `dev-wasm` 版本。

> 构建包含 Wasm 目标的 Compose Multiplatform 项目需要 Kotlin 1.9.22 或更高版本。
>
{style="warning"}

## 已知问题：缺少依赖项 {id="known-issues-missing-dependencies"}

在默认的项目配置中，可能会缺少一些库：

* `org.jetbrains.compose.annotation-internal:annotation` 或 `org.jetbrains.compose.collection-internal:collection`

  如果某个库依赖 Compose Multiplatform 1.6.0-beta02，就可能缺少这些依赖项，因为该版本与 1.6.0 不兼容。要确定是哪个库导致了问题，请运行以下命令，将 `shared` 替换为主模块的名称：

  ```shell
  ./gradlew shared:dependencies
  ```

  将该库降级到与 Compose Multiplatform 1.5.12 兼容的版本，或者请求该库的作者将其升级到 Compose Multiplatform 1.6.0 版本。

* `androidx.annotation:annotation:...` 或 `androidx.collection:collection:...`

  Compose Multiplatform 1.6.0 依赖 [collection](https://developer.android.com/jetpack/androidx/releases/collection) 和 [annotation](https://developer.android.com/jetpack/androidx/releases/annotation) 这两个库，它们仅在 Google Maven 仓库中提供。

  要将这个仓库添加到你的项目中，请在该模块的 `build.gradle.kts` 文件中添加以下代码行：

  ```kotlin
  repositories {
      //...
      google()
  }
  ```
