[//]: # (title: iOS 无障碍功能支持)

借助 Compose Multiplatform 的无障碍支持，残障人士可以像使用 iOS 原生界面一样便捷地使用 Compose Multiplatform 界面。

* 屏幕阅读器（包括“旁白”VoiceOver）可以访问 Compose Multiplatform 界面的内容。
* Compose Multiplatform 界面支持与 iOS 原生界面相同的导航和交互手势。

这是因为 Compose API 生成的语义数据现在会映射到 iOS 无障碍服务使用的原生对象和属性上。对于大多数使用 Material 组件构建的界面，这一过程会自动完成。

还可以在测试及其他自动化任务中使用这些语义数据。`testTag` 等属性会正确映射到 `accessibilityIdentifier` 等原生无障碍属性，让无障碍服务和 XCTest 框架都能访问 Compose Multiplatform 的语义数据。

## 高对比度主题 {id=high-contrast-theme}

Compose Multiplatform 使用 Material 3 库中的 [`ColorScheme`](https://kotlinlang.org/api/compose-multiplatform/material3/androidx.compose.material3/-color-scheme/) 类，它目前尚未内置高对比度颜色支持。要在 iOS 上提供高对比度主题，需要在应用调色板中添加一组额外的颜色，并为每种自定义颜色手动指定对应的高对比度颜色。

iOS 提供了**增强对比度**（Increase Contrast）辅助功能设置。可以检查 `UIAccessibilityDarkerSystemColorsEnabled` 的值以判断该设置是否启用，也可以监听 `UIAccessibilityDarkerSystemColorsStatusDidChangeNotification` 通知。借助这些 API，应用可以在用户启用这项系统辅助功能时切换到高对比度调色板。

定义调色板时，请使用符合 WCAG 标准的对比度检查工具，确保 `onPrimary` 与主色、`onSurface` 与表面色等颜色组合具有足够的对比度。颜色之间的对比度至少应为 4.5:1。对于自定义前景色和背景色，对比度应达到 7:1，尤其是在显示小号文字时。`lightColorScheme` 和 `darkColorScheme` 都应遵循这些要求。

以下代码展示了如何在主题包中定义浅色和深色的高对比度调色板。

```kotlin
import androidx.compose.ui.graphics.Color

// Defines a data class to hold the color palette for high-contrast themes
data class HighContrastColors(
    val primary: Color, // Main interactive elements, primary text, top app bars
    val onPrimary: Color, // Content displayed on top of a 'primary' color
    val secondary: Color, // Secondary interactive elements, floating action buttons
    val onSecondary: Color, // Content displayed on top of a 'secondary' color
    val tertiary: Color, // An optional third accent color
    val onTertiary: Color, // Content displayed on top of a 'tertiary' color
    val background: Color, // Main background of the screen
    val onBackground: Color, // Content displayed on top of a 'background' color
    val surface: Color, // Card backgrounds, sheets, menus, elevated surfaces
    val onSurface: Color, // Content displayed on top of a 'surface' color
    val error: Color, // Error states and messages
    val onError: Color, // Content displayed on top of an 'error' color
    val success: Color, // Success states and messages
    val onSuccess: Color, // Content displayed on top of a 'success' color
    val warning: Color, // Warning states and messages
    val onWarning: Color, // Content displayed on top of a 'warning' color
    val outline: Color, // Borders, dividers, disabled states
    val scrim: Color // Dimming background content behind modals/sheets
)

// Neutral colors
val Black = Color(0xFF000000)
val White = Color(0xFFFFFFFF)
val DarkGrey = Color(0xFF1A1A1A)
val MediumGrey = Color(0xFF888888)
val LightGrey = Color(0xFFE5E5E5)

// Primary accent colors
val RoyalBlue = Color(0xFF0056B3)
val SkyBlue = Color(0xFF007AFF)

// Secondary  and tertiary accent colors
val EmeraldGreen = Color(0xFF28A745)
val GoldenYellow = Color(0xFFFFC107)
val DeepPurple = Color(0xFF6F42C1)

// Status colors
val ErrorRed = Color(0xFFD32F2F)
val SuccessGreen = Color(0xFF388E3C)
val WarningOrange = Color(0xFFF57C00)

// Light high-contrast palette, dark content on light backgrounds
val LightHighContrastPalette =
    HighContrastColors(
        primary = RoyalBlue,
        onPrimary = White,
        secondary = EmeraldGreen,
        onSecondary = White,
        tertiary = DeepPurple,
        onTertiary = White,
        background = White,
        onBackground = Black,
        surface = LightGrey,
        onSurface = DarkGrey,
        error = ErrorRed,
        onError = White,
        success = SuccessGreen,
        onSuccess = White,
        warning = WarningOrange,
        onWarning = White,
        outline = MediumGrey,
        scrim = Black.copy(alpha = 0.6f)
    )

// Dark high-contrast palette, light content on dark backgrounds
val DarkHighContrastPalette =
    HighContrastColors(
        primary = SkyBlue,
        onPrimary = Black,
        secondary = EmeraldGreen,
        onSecondary = White,
        tertiary = GoldenYellow,
        onTertiary = Black,
        background = Black,
        onBackground = White,
        surface = DarkGrey,
        onSurface = LightGrey,
        error = ErrorRed,
        onError = White,
        success = SuccessGreen,
        onSuccess = White,
        warning = WarningOrange,
        onWarning = White,
        outline = MediumGrey,
        scrim = Black.copy(alpha = 0.6f)
    )
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="val LightHighContrastPalette = HighContrastColors( primary = RoyalBlue,"}

## 通过触控板和键盘控制设备 {id=control-via-trackpad-and-keyboard}

Compose Multiplatform 的 iOS 版支持通过多种输入方式控制设备。除了触摸屏，还可以启用“辅助触控”来使用鼠标或触控板，或启用“全键盘控制”来使用键盘。

* 辅助触控（**Settings** | **Accessibility** | **Touch** | **AssistiveTouch**）允许你通过连接的鼠标或触控板移动指针，控制 iPhone。可以使用指针点击屏幕上的图标、浏览辅助触控菜单或通过屏幕键盘输入文字。

  在 iPad 上，连接鼠标或触控板后即可进行基本操作。不过，如果要调整指针大小、更改跟踪速度或为按键分配特定操作，仍需启用辅助触控。
* 全键盘控制（**Settings** | **Accessibility** | **Keyboards** | **Full Keyboard Access**）允许你通过连接的键盘控制设备。可以使用 **Tab** 等按键导航，按**空格键**激活项目。

## 使用 XCTest 框架测试无障碍功能 {id=test-accessibility-with-xctest-framework}

无障碍语义数据可以用于测试和其他自动化任务。`testTag` 等属性会正确映射到 `accessibilityIdentifier` 等原生无障碍属性，使无障碍服务和 XCTest 框架都能访问 Compose Multiplatform 的语义数据。

可以在界面测试中自动执行无障碍审核。在 `XCUIApplication` 上调用 `performAccessibilityAudit()`，就能像使用 Accessibility Inspector 一样检查当前视图中的无障碍问题。

```swift
func testAccessibilityTabView() throws {
	let app = XCUIApplication()
	app.launch()
	app.tabBars.buttons["MyLabel"].tap()

	try app.performAccessibilityAudit()
}
```

## 自定义无障碍树的同步方式 {id=customize-synchronization-of-the-accessibility-tree}

默认设置下的行为如下。
* 仅在无障碍服务运行时，iOS 无障碍树才会与界面同步。
* 不记录同步事件日志。

可以使用新的 Compose Multiplatform API 自定义这些设置。

### 选择树同步选项 {id=choose-the-tree-synchronization-option}

> Compose Multiplatform 1.8.0 [已移除此选项](whats-new-compose-180.md#loading-accessibility-tree-on-demand)，因为无障碍树现在按需同步，无需额外配置。
>
{style="tip"}

为了调试和测试事件及交互，可以将同步模式改为以下两种之一。
* 始终不同步无障碍树与界面，例如用于暂时禁用无障碍映射。
* 始终同步无障碍树，在每次界面更新时重写整棵树，以便全面测试无障碍功能的集成情况。

> 请注意，在每个界面事件后同步无障碍树虽然很方便调试和测试，但可能会降低应用性能。
>
{style="note"}

以下示例展示如何启用始终同步无障碍树的选项。

```kotlin
ComposeUIViewController(configure = {
    accessibilitySyncOptions = AccessibilitySyncOptions.Always(debugLogger = null)
}) {
    // your @Composable content
}
```

`AccessibilitySyncOptions` 类包含所有可用选项。

```kotlin
// package androidx.compose.ui.platform

@ExperimentalComposeApi
sealed class AccessibilitySyncOptions {
    
    // Option to never synchronize the accessibility tree
    object Never: AccessibilitySyncOptions

    // Option to synchronize the tree only when Accessibility Services are running
    //
    // You can include an AccessibilityDebugLogger to log interactions and tree syncing events
    class WhenRequiredByAccessibilityServices(debugLogger: AccessibilityDebugLogger?)

    // Option to always synchronize the accessibility tree
    //
    // You can include an AccessibilityDebugLogger to log interactions and tree syncing events
    class Always(debugLogger: AccessibilityDebugLogger?)
}
```

### 实现日志记录接口 {id=implement-the-logging-interface}

可以实现 `AccessibilityDebugLogger` 接口，将自定义消息写入指定的输出位置。

```kotlin
ComposeUIViewController(configure = {
    accessibilitySyncOptions = AccessibilitySyncOptions.WhenRequiredByAccessibilityServices(object: AccessibilityDebugLogger {
         override fun log(message: Any?) {
             if (message == null) {
                 println()
             } else { 
                 println("[a11y]: $message") 
             } 
         } 
    })
}) {
    // your @Composable content
}
```

## 下一步 {id=what-s-next}

* 参阅 [Apple 无障碍功能指南](https://developer.apple.com/accessibility/)，了解更多信息。
* 在你常用的 iOS 无障碍开发流程中试用 [Kotlin Multiplatform 向导](https://kmp.jetbrains.com/)生成的项目。
