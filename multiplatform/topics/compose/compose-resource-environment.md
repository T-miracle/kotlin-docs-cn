[//]: # (title: 管理本地资源环境)
<web-summary>了解如何在 Compose Multiplatform 应用中，在运行时更改资源所使用的区域设置、主题以及屏幕密度。</web-summary>

<show-structure depth="2"/>

你可以通过应用内设置让用户切换语言、主题等。要动态更新应用的资源环境，可以调整以下与资源相关的设置。

* [区域设置（语言及地区）](#locale)
* [主题](#theme)
* [屏幕密度](#density)

在以下示例中，每项设置都由一个变量（例如 `customAppLocale`）控制，并通过 `AppEnvironment()` 可组合项应用。如果需要多项设置，可以[将它们合并到同一个 `AppEnvironment()` 可组合项中](#combine-the-settings)。

## 区域设置 {id="locale"}

各平台处理语言和地区等区域设置的方式不同。在[统一的公共 API](https://youtrack.jetbrains.com/issue/CMP-4197) 推出之前，可以先在共享代码中定义通用入口点，再使用以下平台专属 API 分别实现。

* **Android**：[`Configuration.setLocale()`](https://developer.android.com/reference/android/content/res/Configuration#setLocale(java.util.Locale))
* **iOS**：[`NSLocale.preferredLanguages`](https://developer.apple.com/documentation/foundation/nslocale/preferredlanguages)
* **桌面端**：[`Locale.getDefault()`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/Locale.html#getDefault())
* **Web**：[`window.navigator.languages`](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/languages)

在通用源码集中，使用 `expect` 关键字声明 `LocalAppLocale` 对象。使用符合 [BCP 47](https://www.rfc-editor.org/info/bcp47) 的语言标签指定区域设置，例如 `es`、`es-ES` 或 `zh-Hans`。如果 `customAppLocale` 为 `null`，则使用系统默认的区域设置。

```kotlin
var customAppLocale by mutableStateOf<String?>(null)
expect object LocalAppLocale {
    val current: String @Composable get
    @Composable fun Provider(value: String?, content: @Composable () -> Unit)
}

@Composable
fun AppEnvironment(content: @Composable () -> Unit) {
    LocalAppLocale.Provider(customAppLocale) {
        content()
    }
}
```

为每个平台实现 `Provider()` 函数。该函数会修改平台的区域设置，并通过 Compose 的区域设置机制将所选设置应用于内容，让 Compose 使用新的区域设置重组内容。

> 预期类与实际类仍处于 Beta 阶段，使用时编译器会发出警告。要抑制此警告，请使用 `-Xexpect-actual-classes` 编译器选项，详见[预期类与实际类](multiplatform-expect-actual.md#expected-and-actual-classes)。
>
{style="note"}

### Android {id="android"}

在 Android 源码集中添加 `actual` 实现，为 `LocalConfiguration` 和 `LocalContext` 提供选定的区域设置：

```kotlin
import android.content.ContextWrapper
import android.content.res.Configuration
import android.content.res.Resources
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.remember
import androidx.compose.ui.platform.LocalConfiguration
import androidx.compose.ui.platform.LocalContext
import java.util.Locale

actual object LocalAppLocale {
    actual val current: String
        @Composable get() = LocalConfiguration.current.locales[0].toLanguageTag()

    @Composable
    actual fun Provider(value: String?, content: @Composable () -> Unit) {
        val context = LocalContext.current
        val configuration = LocalConfiguration.current

        val new = when (value) {
            null -> configuration.locales[0]
            else -> Locale.forLanguageTag(value.replace('_', '-'))
        }
        // Updates the locale for code that reads `Locale.getDefault()`
        Locale.setDefault(new)

        // Updates the locale for Compose code; Compose reads from `LocalConfiguration`
        val localizedConfiguration = remember(configuration, new) {
            Configuration(configuration).apply { setLocale(new) }
        }
        
        // Updates the locale for Android resources from the `res` directory
        // These resources are loaded through `LocalContext`
        val localizedContext = remember(context, localizedConfiguration) {
            object : ContextWrapper(context) {
                private val localizedResources =
                    context.createConfigurationContext(localizedConfiguration).resources

                override fun getResources(): Resources = localizedResources
            }
        }

        CompositionLocalProvider(
            LocalConfiguration provides localizedConfiguration,
            LocalContext provides localizedContext,
        ) {
            content()
        }
    }
}
```

> 在 Android 应用中，还可以考虑使用[分应用语言偏好设置 API](https://developer.android.com/guide/topics/resources/app-languages)。
>
{style="note"}

### iOS {id="ios"}

在 iOS 源码集中，添加用于修改 `NSLocale.preferredLanguages` 的 `actual` 实现代码：
 
```kotlin
actual object LocalAppLocale {
    private const val LANG_KEY = "AppleLanguages"
    private val LocalAppLocale = staticCompositionLocalOf { NSLocale.preferredLanguages.first() as String }
    actual val current: String
        @Composable get() = LocalAppLocale.current

    @Composable
    actual fun Provider(value: String?, content: @Composable () -> Unit) {
        // Updates the app languages that iOS reports in `NSLocale.preferredLanguages`
        if (value == null) {
            NSUserDefaults.standardUserDefaults.removeObjectForKey(LANG_KEY)
        } else {
            NSUserDefaults.standardUserDefaults.setObject(arrayListOf(value), LANG_KEY)
        }

        // Reads the locale back, so that `null` resolves to the current system locale
        val new = NSLocale.preferredLanguages.first() as String
        CompositionLocalProvider(LocalAppLocale provides new) {
            content()
        }
    }
}
```

### 桌面端 {id="desktop"}

在桌面端源码集中添加 `actual` 实现，使用 `Locale.getDefault()` 获取 JVM 的默认区域设置并进行更新：

```kotlin
actual object LocalAppLocale {
    private var default: Locale? = null
    private val LocalAppLocale = staticCompositionLocalOf { Locale.getDefault().toLanguageTag() }
    actual val current: String
        @Composable get() = LocalAppLocale.current

    @Composable
    actual fun Provider(value: String?, content: @Composable () -> Unit) {
        // Saves the system locale before the first override, so that `null` can restore it
        if (default == null) {
            default = Locale.getDefault()
        }
        val new = when(value) {
            null -> default!!
            else -> Locale.forLanguageTag(value.replace('_', '-'))
        }

        // Updates the locale for code that reads `Locale.getDefault()`
        Locale.setDefault(new)
        CompositionLocalProvider(LocalAppLocale provides new.toLanguageTag()) {
            content()
        }
    }
}
```

### Web {id="web"}

在 Web 平台上，可以绕过 `window.navigator.languages` 的只读限制，实现自定义区域设置逻辑。将以下代码添加到 `webMain` 或 `wasmJsMain` 源码集中。

```kotlin
actual object LocalAppLocale {
    private val LocalAppLocale = staticCompositionLocalOf { Locale.current }
    actual val current: String
        @Composable get() = LocalAppLocale.current.toString()

    @Composable
    actual fun Provider(value: String?, content: @Composable () -> Unit) {
        // Updates the locale that the browser reports in `navigator.languages`
        updateCustomLocale(value?.replace('_', '-'))
        CompositionLocalProvider(LocalAppLocale provides Locale.current) {
            content()
        }
    }
}

// Sets the value returned by the `navigator.languages` override in `index.html`
// and dispatches the `languagechange` event, so that Compose reads the browser locale again
@OptIn(ExperimentalWasmJsInterop::class)
private fun updateCustomLocale(value: String?) {
    js(
        """
        if (window.__customLocale !== value) {
            window.__customLocale = value;
            window.dispatchEvent(new Event("languagechange"));
        }
        """
    )
}
```

> 从 Compose Multiplatform 1.13.0 起，如果只设置 `window.__customLocale` 而不触发 `languagechange` 事件，区域设置就不会改变。如果你使用的是此方案的早期版本，请按上面的示例更新。
>
{style="warning"}

在 `index.html` 中加载应用脚本之前插入以下代码，让应用读取重写后的 `navigator.languages` 属性。

```html    
<html lang="en">
    <head>
        <meta charset="UTF-8">
        ...
        <script>
            // Saves the original read-only property, so that the new getter can fall back to the browser languages
            var currentLanguagesImplementation = Object.getOwnPropertyDescriptor(Navigator.prototype, "languages");

            // Returns the custom locale set by the app, or the browser languages if there is none
            var newLanguagesImplementation = Object.assign({}, currentLanguagesImplementation, {
                get: function () {
                    if (window.__customLocale) {
                        return [window.__customLocale];
                    } else {
                        return currentLanguagesImplementation.get.apply(this);
                    }
                }
            });
    
            // Replaces the property for every navigator object
            Object.defineProperty(Navigator.prototype, "languages", newLanguagesImplementation)
        </script>
        ...
    </head>
    <body>
        <script src="webApp.js"></script>
    </body>
</html>
```

### 在应用内切换区域设置 {id="implement-changing-the-locale-in-the-app"}

要切换区域设置，请为 `customAppLocale` 变量赋予一个语言标签。例如，可以在设置界面中执行以下操作。

```kotlin
Button(onClick = { customAppLocale = "de" }) {
    Text("Deutsch")
}
```

## 主题 {id="theme"}

Compose Multiplatform 通过 `isSystemInDarkTheme()` 方法来确定当前使用的主题。不同平台上，主题的处理方式是不同的：

* Android 通过以下位运算来定义主题：`Resources.getConfiguration().uiMode and Configuration.UI_MODE_NIGHT_MASK`。
* iOS、桌面端和 Web 平台均未提供用于覆盖主题设置的公共 API。以下解决方案依赖内部属性 `LocalSystemTheme`。

在公共 API 推出之前，可以借助 `expect`/`actual` 机制处理自定义主题时的平台差异。

在通用代码中，使用 `expect` 关键字来定义预期的 `LocalAppTheme` 对象：

```kotlin
var customAppThemeIsDark by mutableStateOf<Boolean?>(null)
expect object LocalAppTheme {
    val current: Boolean @Composable get
    @Composable infix fun provides(value: Boolean?): ProvidedValue<*>
}

@Composable
fun AppEnvironment(content: @Composable () -> Unit) {
    CompositionLocalProvider(
        LocalAppTheme provides customAppThemeIsDark,
    ) {
        content()
    }
}
```

### Android {id="theme-android"}

在 Android 源码集中，添加使用 `LocalConfiguration` API 的 `actual` 实现版本：

```kotlin
import android.content.res.Configuration
import android.content.res.Configuration.UI_MODE_NIGHT_MASK
import android.content.res.Configuration.UI_MODE_NIGHT_NO
import android.content.res.Configuration.UI_MODE_NIGHT_YES
import androidx.compose.runtime.Composable
import androidx.compose.runtime.ProvidedValue
import androidx.compose.ui.platform.LocalConfiguration

actual object LocalAppTheme {
    actual val current: Boolean
        @Composable get() = (LocalConfiguration.current.uiMode and UI_MODE_NIGHT_MASK) == UI_MODE_NIGHT_YES

    @Composable
    actual infix fun provides(value: Boolean?): ProvidedValue<*> {
        val new = if (value == null) {
            LocalConfiguration.current
        } else {
            Configuration(LocalConfiguration.current).apply {
                uiMode = when (value) {
                    true -> (uiMode and UI_MODE_NIGHT_MASK.inv()) or UI_MODE_NIGHT_YES
                    false -> (uiMode and UI_MODE_NIGHT_MASK.inv()) or UI_MODE_NIGHT_NO
                }
            }
        }
        return LocalConfiguration.provides(new)
    }
}
```

### iOS、桌面端和 Web {id="theme-ios-desktop-web"}

在 iOS、桌面端和 Web 端的源码集中，添加能够直接修改 `LocalSystemTheme` 的 `actual` 实现代码：

```kotlin
import androidx.compose.ui.InternalComposeUiApi
import androidx.compose.ui.LocalSystemTheme
import androidx.compose.ui.SystemTheme

@OptIn(InternalComposeUiApi::class)
actual object LocalAppTheme {
    actual val current: Boolean
        @Composable get() = LocalSystemTheme.current == SystemTheme.Dark

    @Composable
    actual infix fun provides(value: Boolean?): ProvidedValue<*> {
        val new = when(value) {
            true -> SystemTheme.Dark
            false -> SystemTheme.Light
            null -> LocalSystemTheme.current
        }

        return LocalSystemTheme.provides(new)
    }
}
```

## 屏幕密度 {id="density"}

要调整应用的显示密度 `Density`，可以使用所有平台都支持的通用 API `LocalDensity`：

```kotlin
var customAppDensity by mutableStateOf<Density?>(null)

@Composable
fun AppEnvironment(content: @Composable () -> Unit) {
    CompositionLocalProvider(
        LocalDensity provides (customAppDensity ?: LocalDensity.current),
    ) {
        content()
    }
}
```

当 `customAppDensity` 为 `null` 时，`AppEnvironment()` 会向下传递接收到的 `LocalDensity` 值。除非你在组合树的更上层设置了 `LocalDensity`，否则这个值就是系统的屏幕密度。

## 合并设置 {id="combine-the-settings"}

上述各节分别定义了 `AppEnvironment()` 可组合项。若要在同一个项目中使用多项设置，请只定义一个 `AppEnvironment()` 可组合项，在其中提供所需的所有配置值。直接复制多份定义会引起冲突。

```kotlin
@Composable
fun AppEnvironment(content: @Composable () -> Unit) {
    CompositionLocalProvider(
        LocalAppTheme provides customAppThemeIsDark,
        LocalDensity provides (customAppDensity ?: LocalDensity.current),
    ) {
        LocalAppLocale.Provider(customAppLocale) {
            content()
        }
    }
}
```

将应用内容放在 `AppEnvironment()` 中即可应用这些设置。

```kotlin
@Composable
fun App() {
    AppEnvironment {
        // Your app's content
    }
}
```

## 下一步 {id="what-s-next"}

* 详细了解[资源限定符](compose-multiplatform-resources-setup.md#qualifiers)。
* 了解如何[本地化资源](compose-localize-strings.md)。
