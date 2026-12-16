[//]: # (title: iOS 专属文本输入选项)
<primary-label ref="Experimental"/>

<web-summary>
    了解如何在 Compose Multiplatform 中配置 iOS 专属的文本输入选项，包括键盘特性、原生编辑行为，以及密码保存和自动填充。
</web-summary>

Compose Multiplatform 通过共享的 `TextField` 和 `BasicTextField` API 在所有平台上支持文本输入。在共享代码（`commonMain`）中，使用 `KeyboardOptions` 配置多平台输入行为。在 iOS 专属代码（`iosMain`）中，将 `PlatformImeOptions` 添加到 `KeyboardOptions`，即可配置 iOS 原生特性或覆盖通用设置。如果两个 API 配置了同一项特性，iOS 上会优先采用 `PlatformImeOptions` 的值。

使用 `PlatformImeOptions` 需要通过 `@OptIn(ExperimentalComposeUiApi::class)` 选择加入。

## 配置键盘和输入特性 {id=configure-keyboard-and-input-traits}

使用 `PlatformImeOptions` 可以配置 iOS 原生文本输入特性，包括键盘类型、自动大写、自动纠错和换行键的行为。

例如，以下选项让键盘的换行键在用户输入文本前保持禁用状态。

```kotlin
val text = rememberTextFieldState()

BasicTextField(
    state = text,
    keyboardOptions = KeyboardOptions(
        platformImeOptions = PlatformImeOptions {
            enablesReturnKeyAutomatically(true)
        }
    )
)
```

还可以自定义输入框获得焦点时显示的输入界面。

* `inputView()` 将默认系统键盘替换为自定义输入视图。
* `inputAccessoryView()` 为系统键盘或自定义输入视图附加自定义的辅助视图。

## 使用原生文本输入 {id=use-native-text-input}

Compose Multiplatform 默认的文本输入实现为各平台提供一致的行为。在 iOS 上，它支持类似原生的插入光标交互，轻点一下可以定位光标，长按并拖动可以移动光标。

如果需要针对 iOS 定制的编辑行为，可以选择启用完全原生的文本输入处理。此实现使用 iOS 的 `UIView` 通过 `UITextInput` 和 `UIKeyInput` 协议管理输入，支持原生的光标移动、手势、文本选择和系统上下文菜单。

要启用原生文本输入，请在 iOS 源码集中使用 `usingNativeTextInput`。

```kotlin
@OptIn(ExperimentalComposeUiApi::class)
@Composable
fun NativeTextInputField() {
    val text = rememberTextFieldState()

    BasicTextField(
        state = text,
        keyboardOptions = KeyboardOptions(
            platformImeOptions = PlatformImeOptions {
                usingNativeTextInput(true)
            }
        )
    )
}
```

原生文本输入与通过 `isNewContextMenuEnabled` 标志启用的上下文菜单 API 兼容。

## 保存和自动填充登录凭据 {id=save-and-autofill-login-credentials}

> 由于一个已知问题，Compose Multiplatform 1.13.0 仅部分支持此功能。Compose Multiplatform 1.13.1 将提供完整支持。
>
{style="note"}

Compose Multiplatform 可以显示原生提示，让用户保存登录凭据或自动填充 Compose 文本字段。请确保用户名和密码字段同时显示在屏幕上，以便 iOS 将表单识别为登录表单。

<img src="compose-ios-autofill.png" alt="iOS 自动填充菜单" width="400" border-effect="line"/>

下面是一个使用 `TextField()` 和 `SecureTextField()` 构建的简单登录表单。

```kotlin
val email = rememberTextFieldState()
val password = rememberTextFieldState()

Column {
    TextField(state = email)
    SecureTextField(state = password)
}
```

对于 `BasicTextField()`，请将 `keyboardType` 设为 `KeyboardType.Password` 或 `KeyboardType.NumberPassword`。

```kotlin
val email = rememberTextFieldState()
val password = rememberTextFieldState()

Column {
    BasicTextField(
        state = email,
        keyboardOptions = KeyboardOptions(
            keyboardType = KeyboardType.Email
        )
    )

    BasicTextField(
        state = password,
        outputTransformation = remember {
            OutputTransformation { replace(0, length, "*".repeat(length)) }
        },
        keyboardOptions = KeyboardOptions(
            keyboardType = KeyboardType.Password
        )
    )
}
```
