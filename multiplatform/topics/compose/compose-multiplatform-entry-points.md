[//]: # (title: 原生应用入口)

虽然 Compose Multiplatform 界面可以完全由通用代码实现，但应用仍从各平台的原生入口启动。你可以在这些入口处调整平台专属行为。

例如，在 [KMP IDE 向导生成的基础项目](quickstart.md)中，通用代码中的 `App()` 函数是整个界面的基础。各平台分别通过以下方式调用它。

* 在 Android 上，由 Activity 调用。
* 在 iOS 上，由视图控制器调用。
* 在桌面端，由窗口调用。
* 在 Web 上，由容器调用。

> 这些示例中的 `App()` 函数不接收参数。较大的应用通常要传入平台专属依赖项，可以手动提供，也可以使用依赖注入库。
>
{style="tip"}

## Android {id="on-android"}

在 Android 上，`App()` 在名为 `MainActivity` 的 [Android Activity](https://developer.android.com/guide/components/activities/intro-activities) 的 `setContent()` 方法中调用。

```kotlin
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)

        setContent {
            // Calling the common App() composable
            App()
        }
    }
}
```

Compose Multiplatform 允许访问所有 Jetpack Compose API，但[其中某些 API 仅适用于 Android 应用](compose-android-only-components.md)。

## iOS {id="on-ios"}

在 iOS 上，通用可组合函数 `App()` 通常在[视图控制器](https://developer.apple.com/documentation/uikit/view_controllers)中调用。视图控制器的作用类似于 Android 上的 Activity。

```kotlin
fun MainViewController() = ComposeUIViewController { App() }
```

iOS 视图控制器和 Android Activity 调用的都是通用代码中的可组合函数 `App()`。

有关 Compose Multiplatform 与 iOS 界面框架的集成，请参见 [](compose-swiftui-integration.md) 和 [](compose-uikit-integration.md)。

## 桌面端 {id="on-desktop"}

在桌面端，Compose Multiplatform 应用运行在 JVM 上。在 `main()` 函数中，通过 `application()` 或 `singleWindowApplication()` 调用通用可组合函数 `App()`。

```kotlin
fun main() = application {
    Window(
        onCloseRequest = ::exitApplication,
        title = "ComposeDemo"
    ) {
        App()
    }
}
```

通常需要在 `application()` 函数中创建 `Window`、设置窗口属性，并通过 `onCloseRequest` 回调指定关闭窗口时的操作。默认项目会退出整个应用（`::exitApplication`）。

与 Android 和 iOS 一样，`App()` 负责构建整个界面布局。

进一步了解 [Compose Multiplatform 桌面端专属组件](compose-desktop-components.md)和[与 Swing 互操作](compose-desktop-swing-interoperability.md)。

## Web {id="on-web"}

默认项目的 Web 应用代码位于 `webApp` 模块中。在 `main.kt` 文件的 `main()` 函数中，应用会调用通用可组合函数 `App()`。

```kotlin
// The web API is experimental and requires opt-in
@OptIn(ExperimentalComposeUiApi::class)
fun main() {
    // Sets up the Compose environment for the web app
    ComposeViewport {
        // Produces the UI layout
        App()
    }
}
```

有关 Web 应用入口的详细信息，请参见 [](compose-css-styles.md)。

## 寻求帮助 {id="get-help"}

* 在 **Kotlin Slack** 上[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，加入 [#multiplatform](https://kotlinlang.slack.com/archives/C3PQML5NU) 和 [#compose](https://kotlinlang.slack.com/archives/CJLTWPH7S) 频道，讨论 KMP 和 Compose Multiplatform 并寻求帮助。
* 在 **Kotlin 问题跟踪系统**中[报告新问题](https://youtrack.jetbrains.com/newIssue?project=KT)。
