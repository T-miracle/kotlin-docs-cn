[//]: # (title: 桌面端无障碍功能支持)

Compose Multiplatform 基于 [Jetpack Compose](https://developer.android.com/jetpack/compose) 构建，因此大多数无障碍功能都能在各平台共享的通用代码中使用。目前，桌面端的无障碍支持情况如下。

| 平台 | 无障碍支持情况 |
|----------|----------------------------------|
| macOS | 完全支持 |
| Windows | 通过 Java Access Bridge 支持 |
| Linux | 暂不支持 |

## 在 Windows 上启用无障碍功能 {id=enabling-accessibility-on-windows}

Windows 上的无障碍支持由 Java Access Bridge 提供，该功能默认关闭。要在 Windows 上开发无障碍功能，请使用以下命令启用 Java Access Bridge。

```Console
%\JAVA_HOME%\bin\jabswitch.exe /enable
```

[//]: # (TODO remove this workaround when CMP-373 is fixed)

要创建包含无障碍功能的原生发行版，请使用 DSL 中的 `modules` 方法添加 `jdk.accessibility` 模块。

```kotlin
compose.desktop {
    application {
        nativeDistributions {
            modules("jdk.accessibility")
        }
    }
}
```

## 示例：为自定义按钮设置语义规则 {id=example-custom-button-with-semantic-rules}

下面创建一个带有自定义按钮的简单应用，并为屏幕阅读器指定说明文本。启用屏幕阅读器后，你会听到它朗读按钮描述中的“Click to increment value”（点击以增加数值）。

```kotlin
import androidx.compose.foundation.*
import androidx.compose.foundation.layout.*
import androidx.compose.material.Text
import androidx.compose.runtime.*
import androidx.compose.ui.*
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.semantics.*
import androidx.compose.ui.unit.*
import androidx.compose.ui.window.*

fun main() = singleWindowApplication(
    title = "Custom Button", state = WindowState(size = DpSize(300.dp, 200.dp))
) {
    var count by remember { mutableStateOf(0) }

    Box(modifier = Modifier.padding(50.dp)) {
        Box(modifier = Modifier
            .background(Color.LightGray)
            .fillMaxSize()
            .clickable { count += 1 }
            // Uses text from the content  
            .semantics(mergeDescendants = true) {
                // Assigns the type of UI element
                role = Role.Button
                // Adds some help text to button
                contentDescription = "Click to increment value"
            }
        ) {
            val text = when (count) {
                0 -> "Click Me!"
                1 -> "Clicked"
                else -> "Clicked $count times"
            }
            Text(text, modifier = Modifier.align(Alignment.Center), fontSize = 24.sp)
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title=".clickable { count += 1 } .semantics(mergeDescendants = true)"}

在 macOS 上，可以使用 [Accessibility Inspector](https://developer.apple.com/documentation/accessibility/accessibility-inspector)（**Xcode** | **Open Developer Tool** | **Accessibility Inspector**）测试应用中各元素的无障碍信息。

<img src="compose-desktop-accessibility-macos.png" alt="macOS 上的无障碍检查器" width="700"/>

在 Windows 上，可以使用 [JAWS](https://www.freedomscientific.com/Products/Blindness/JAWS) 的 **Show Speech History** 功能或 [NVDA](https://www.nvaccess.org/) 的 **Speech Viewer**。

<img src="compose-desktop-accessibility.png" alt="Windows 上的无障碍功能" width="600"/>


更多示例请参见 [Jetpack Compose 无障碍功能指南](https://developer.android.com/develop/ui/compose/accessibility)。

## 下一步 {id=what-s-next}

浏览[其他桌面端组件](https://github.com/JetBrains/compose-multiplatform/tree/master/tutorials#desktop)的教程。
