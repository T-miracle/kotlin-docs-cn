[//]: # (title: 在 Compose Multiplatform 应用中使用 Liquid Glass)
<show-structure depth="1"/>

<web-summary>跟随本教程，逐步将导航迁移到原生 SwiftUI，
在 Compose Multiplatform 应用中采用 iOS 26 的 Liquid Glass 设计。</web-summary>

[Liquid Glass](https://developer.apple.com/documentation/TechnologyOverviews/liquid-glass) 是 Apple 在 iOS 26 中推出的视觉设计系统，赋予界面元素玻璃般的半透明质感和流动感。要在 Compose Multiplatform 应用中采用这种设计，需要用原生 SwiftUI 搭建外层界面，因为系统通过原生 `TabView`、`NavigationStack` 和工具栏 API 渲染 Liquid Glass 效果。如果 SwiftUI 不适合你的项目，请参阅[其他方案](#alternative-approaches)。

本教程将带你**把 iOS 应用从完全由 Compose 驱动的导航迁移到原生 SwiftUI 导航**，采用 iOS 26 的 Liquid Glass 样式，同时继续由 Compose 渲染各个页面的内容。应用使用原生 `TabView` 和 `NavigationStack` 视图时，系统会自动应用 Liquid Glass 效果，无需编写任何 Liquid Glass 专属代码。

我们将以 [KotlinConf 官方应用](https://apps.apple.com/us/app/kotlinconf/id1299196584)为例。

> 你需要安装 Xcode 26 或更高版本以及 iOS 26 SDK。
>
{style="note"}

* [`main` 分支](https://github.com/JetBrains/kotlinconf-app/tree/main)是初始版本，自定义主题完全由 Compose 实现。
* [`lg-nav` 分支](https://github.com/JetBrains/kotlinconf-app/tree/lg-nav)是采用 Liquid Glass 设计的最终版本。

![共享界面](ios-kotlinconf-no-liquid-glass.png){ width="250" style="inline"}
![采用 Liquid Glass 的原生 iOS 界面](ios-kotlinconf-liquid-glass.png){ width="250" style="inline"}

克隆仓库并检出任一分支，跟随教程操作。你也可以[并排对比两个分支（`main...lg-nav`）](https://github.com/JetBrains/kotlinconf-app/compare/main...lg-nav)。

为简化示例，我们只迁移包含两个标签页（**Schedule** 和 **Info**）的应用版本，但同样的模式适用于任意数量的标签页。

## 迁移计划 {id=migration-plan}

在完全共享界面代码的 Compose Multiplatform 应用中，一个 `ComposeUIViewController` 负责整个 iOS 界面，包括标签页、导航栈、返回手势和页面内容。Compose Multiplatform 在 iOS 上的导航转场效果力求贴近原生体验，但有些系统级功能只能通过原生 iOS 组件使用，例如 iOS 26 的 Liquid Glass 标签栏样式。

解决办法是将标签栏和导航栈交给原生 iOS 管理，继续由 Compose 渲染各个页面的内容。

**迁移前：**

```
ContentView
  └── ComposeView (Compose Multiplatform)
```

**迁移后：**

```
ContentView
  └── TabView  (Liquid Glass, iOS 26)
        ├── Tab: Schedule
        │     └── NavigationStack
        │           ├── NativeNavComposeView  ← Compose tab root
        │           └── DetailComposeView     ← Compose detail screen, one per destination
        └── Tab: Info
              └── NavigationStack
                    ├── NativeNavComposeView  ← Compose tab root
                    └── DetailComposeView     ← Compose detail screen, one per destination
```

新方案中的导航流程如下：

* SwiftUI 创建一个 `TabView`，其中每个标签页都有自己的 `NavigationStack`。
* Compose 仍负责渲染各页面内容，但不再管理返回栈。
* 用户在 Compose 页面中触发导航时（例如轻点列表中的一行），事件会通过 `onNavigate` 转发给 Swift。
* Swift 协调器将路由压入自己的 `NavigationStack`，后者会创建一个新的 `UIViewController` 来承载单个 Compose 页面。

这次迁移既涉及共享的 Compose Multiplatform 代码，也涉及原生 iOS 代码。在共享 Kotlin 代码中，需要完成以下工作：

* [为路由添加标题元数据](#add-title-metadata-to-routes)，使 SwiftUI 能直接渲染导航栏标题和返回栈条目，无需回调 Kotlin。
* [为 iOS 入口点添加导航回调](#add-navigation-callbacks-to-the-ios-entry-point)，使 iOS 层能够控制当前选中的标签页并响应导航事件。
* [在 Compose 层拦截导航](#intercept-navigation-at-the-compose-level)，将详情页路由转发给 Swift，不再由 Compose 处理。
  本教程演示的是 Navigation 3 的实现。如果你使用其他导航库，请相应调整这一步。
* [为 iOS 构建独立的页面渲染器](#build-a-standalone-screen-renderer-for-ios)，让 SwiftUI 可以在完整的 `App()` 之外单独渲染任意详情页路由。
* 当导航由 SwiftUI 管理时，[隐藏 Compose 内置的导航界面](#hide-compose-s-built-in-navigation-ui)，避免用户看到重复的标题栏和返回按钮。
* [公开新的 iOS 入口点](#expose-new-ios-entry-points)，用于创建根视图控制器和各页面的视图控制器。

在原生 iOS 代码（Swift）中：

* 使用原生 `TabView` 和 `NavigationStack` 视图以及嵌入 Compose 页面的桥接组件，[构建 SwiftUI 导航层](#build-the-swiftui-navigation-layer)。

## 为路由添加标题元数据 {id=add-title-metadata-to-routes}

在 iOS 上，每个导航目的地都有一个标题。它既出现在导航栏中，也出现在长按返回按钮时显示的返回栈中。我们将标题直接存储在路由对象上，让每条路由都能描述自身。这样 Swift 就能直接读取标题，无需往返调用 Kotlin。

1. 在 `navigation/Routes.kt` 文件中，为 `AppRoute` 添加 `title` 和 `subtitle` 属性：

    ```kotlin
    @Serializable
    sealed interface AppRoute {
        val title: String? get() = null
        val subtitle: String? get() = null
    }
    ```

2. 在对应详情页的路由中重写 `title`，必要时也重写 `subtitle`。
   对于已经携带数据的路由，将标题作为可选参数添加：

    ```kotlin
    @Serializable
    data class SessionScreen(
        val sessionId: SessionId,
        override val title: String? = null,
    ) : AppRoute
    ```

3. 原来声明为 `data object` 的路由也需要标题，但 `data object` 无法为不同实例分别保存标题状态。
   请将它们转换为 `data class`：

    <compare type="top-bottom">
        <code-block lang="kotlin">
            data object SettingsScreen : AppRoute
        </code-block>
        <code-block lang="kotlin">
            data class SettingsScreen(override val title: String = "") : AppRoute
        </code-block>
    </compare>

   更新后的完整路由定义见 [`Routes.kt`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/shared/src/commonMain/kotlin/org/jetbrains/kotlinconf/navigation/Routes.kt)。

4. 在 `NavHost.kt` 文件的调用处传入本地化标题。
   由于 `stringResource` 是一个 `@Composable` 函数，请在导航条目的作用域内解析字符串，然后在点击回调中捕获结果，避免在回调内部调用该函数：

    ```kotlin
    entry<InfoScreen> {
        val settingsTitle = stringResource(Res.string.settings_title)
        InfoScreen(
            onSettings = { navigator.add(SettingsScreen(settingsTitle)) },
            // ...
        )
    }
    ```

## 为 iOS 入口点添加导航回调 {id=add-navigation-callbacks-to-the-ios-entry-point}

`App()` 是 iOS 调用的 Kotlin 入口点。要让 Swift 驱动导航，需要为它提供以下三项能力：

* 通过新增的 `topLevelRoute` 参数选择应用启动时显示的标签页。
* 通过 `onNavigate` 回调响应 Compose 发起的导航入栈操作，例如用户轻点列表项时触发的导航。
* 通过 `onActivate` 回调响应 Compose 发起的标签页切换。

新的回调均为可选参数，默认值为 `null`，因此 Android、桌面端和 Web 目标不受影响。

在 `App.kt` 文件中，相应地更新 `App()` 的签名：

```kotlin
@Composable
fun App(
    appGraph: AppGraph,
    topLevelRoute: TopLevelRoute,
    onThemeChange: ((isDarkTheme: Boolean) -> Unit)? = null,
    onNavigate: ((AppRoute) -> Unit)? = null,
    onActivate: ((TopLevelRoute) -> Unit)? = null,
) {
    // ...
    val startRoute: AppRoute = remember {
        if (isOnboardingComplete) topLevelRoute else StartPrivacyNoticeScreen
    }
    NavHost(startRoute, isDarkTheme, onThemeChange, onNavigate, onActivate)
}
```

完整实现见 [`App.kt`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/shared/src/commonMain/kotlin/org/jetbrains/kotlinconf/App.kt)。

## 在 Compose 层拦截导航 {id=intercept-navigation-at-the-compose-level}

现在 `App()` 已公开导航回调，接下来需要在 `NavHost` 中使用它们。每当详情页路由出现在 Compose 的返回栈中，就将其交给 Swift 处理，并立即将其从 Compose 的返回栈中移除。这样，只有在 Swift 发起调用时，Compose 才会渲染详情页。

需要设置两条事件传递路径：

* 将详情页入栈事件转发给 Swift。每当非根路由进入返回栈时，
  通过 `onNavigate` 转发该路由，再将其从 Compose 的返回栈中移除。这样，SwiftUI 的 `NavigationStack` 就成为导航状态的唯一来源。
* 将标签页切换事件转发给 Swift。当 Compose 内部的顶层路由发生变化时，通过 `onActivate` 通知 Swift，让 SwiftUI 的 `TabView` 同步更新选中项。

这一步的具体实现针对 Navigation 3 库。同样的拦截模式适用于任何 Compose 导航库，但访问返回栈、观察当前目的地等操作所用的 API 会有所不同。

在 `navigation/NavHost.kt` 中，将新增的参数和两个用于拦截导航的副作用添加到 `NavHost()` 函数中：

```kotlin
import androidx.compose.runtime.snapshotFlow

@Composable
internal fun NavHost(
    startRoute: AppRoute,
    isDarkTheme: Boolean,
    onThemeChange: ((Boolean) -> Unit)?,
    onNavigate: ((AppRoute) -> Unit)? = null,
    onActivate: ((TopLevelRoute) -> Unit)? = null,
) {
    // Forwards detail routes to Swift and removes them from Compose's stack
    if (onNavigate != null) {
        LaunchedEffect(navState) {
            snapshotFlow { navState.currentBackstack.toList() }.collect { backstack ->
                val detailRoutes = backstack.drop(1)
                if (detailRoutes.isNotEmpty()) {
                    detailRoutes.forEach { onNavigate(it) }
                    navState.currentBackstack.removeRange(1, navState.currentBackstack.size)
                }
            }
        }
    }
    // Notifies Swift when the user switches tabs from within Compose
    if (onActivate != null) {
        LaunchedEffect(navState) {
            snapshotFlow { navState.topLevelRoute }.collect { route ->
                if (route != null) onActivate(route)
            }
        }
    }
    // ...
}
```

完整文件见 [`NavHost.kt`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/shared/src/commonMain/kotlin/org/jetbrains/kotlinconf/navigation/NavHost.kt)。

## 为 iOS 构建独立的页面渲染器 {id=build-a-standalone-screen-renderer-for-ios}

由 SwiftUI 管理 `NavigationStack` 后，Compose 只需渲染各页面的内容。`NavHost` 是为管理返回栈、转场和生命周期而设计的，要渲染单条路由，我们需要一个更简单的入口点。

### 添加扁平的页面渲染器 {id=add-a-flat-screen-renderer}

`ScreenContent` 就是这个更简单的入口点。它使用一个没有嵌套的 `when` 表达式，将单条详情页路由映射到相应的可组合函数，自身不保存导航状态。每个标签页的根页面仍由完整的 `App()` 和 `NavHost` 处理。SwiftUI 会为每个目的地创建单独的视图控制器，每个控制器承载一次 `ScreenContent` 调用。

将以下内容添加到 `navigation/NavHost.kt` 中：

```kotlin
@Composable
fun ScreenContent(
    route: AppRoute,
    onNavigate: (AppRoute) -> Unit,
    onBack: () -> Unit,
    onSet: (AppRoute) -> Unit,
    onActivate: (TopLevelRoute) -> Unit,
) {
    val uriHandler = LocalUriHandler.current
    when (route) {
        is SessionScreen -> SessionScreen(
            sessionId = route.sessionId,
            onBack = onBack,
            onSpeaker = { speakerId -> onNavigate(SpeakerDetailScreen(speakerId)) },
            // ...
        )
        is SpeakerDetailScreen -> SpeakerDetailScreen(
            speakerId = route.speakerId,
            onBack = onBack,
            onSession = { sessionId -> onNavigate(SessionScreen(sessionId)) },
        )
        is SettingsScreen -> SettingsScreen(onBack = onBack)
        is AboutAppScreen -> AboutAppScreen(
            onBack = onBack,
            onLicenses = { onNavigate(LicensesScreen) },
            // ...
        )
        // All other detail routes
        else -> {}
    }
}
```

这个函数中没有标题，因为在[为路由添加标题元数据](#add-title-metadata-to-routes)时，我们已经将标题附加到路由对象上。Swift 端在配置导航栏时可以直接从每条路由读取标题。

### 让 Compose 知道导航由 SwiftUI 管理 {id=signal-to-compose-that-swiftui-owns-navigation}

在 `ScreenContent` 的运行环境中，导航栏和返回按钮由 SwiftUI 渲染。如果 Compose 页面原本会绘制自己的标题栏或返回按钮，现在就必须跳过这些步骤。

为避免在组合树中重复编写判断逻辑，可以使用 `CompositionLocal`，让每个页面都能读取它，而无需依赖 iOS 专属代码。

在 `NavHost.kt` 文件中，将 `LocalUseNativeNavigation` 声明为 `CompositionLocal`，放在 `NavHost()` 函数之前：

```kotlin
val LocalUseNativeNavigation = staticCompositionLocalOf { false }
```

### 为 iOS 封装渲染器 {id=wrap-the-renderer-for-ios}

`ScreenContent` 负责渲染一条路由，但它还需要一个包装器，用于设置与 `App()` 通常提供的配置相同的主题、依赖注入和应用级 `CompositionLocal` 值。

添加 `SingleScreenApp` 包装器。它复用 `App()` 的配置方式，并额外将 `LocalUseNativeNavigation` 设为 `true`，让每个页面自动隐藏由 Compose 渲染的标题栏和返回按钮。

在 `iosMain` 源码集中创建 `SingleScreenApp.kt` 文件：

```kotlin
@Composable
internal fun SingleScreenApp(
    appGraph: AppGraph,
    route: AppRoute,
    onNavigate: (AppRoute) -> Unit,
    onGoBack: () -> Unit,
    onSet: (AppRoute) -> Unit,
    onActivate: (TopLevelRoute) -> Unit,
) {
    // Sets theme and flags
    CompositionLocalProvider(
        LocalUseNativeNavigation provides true,
        LocalFlags provides flags,
        LocalAppGraph provides appGraph,
        // Other providers
    ) {
        KotlinConfTheme(colors = colors) {
            Box(Modifier.fillMaxSize().background(KotlinConfTheme.colors.mainBackground)) {
                ScreenContent(route, onNavigate, onGoBack, onSet, onActivate)
            }
        }
    }
}
```

### 将标志应用到标签页的根页面 {id=apply-the-flag-to-tab-roots}

各标签页的根页面仍然使用常规的 `NavHost`，因此也需要遵循 `LocalUseNativeNavigation` 的值。根据原生导航回调是否启用来设置该值。启用时，直接渲染导航内容，跳过 `NavScaffold`（Compose 底栏）：

```kotlin
val useNativeNavigation = onNavigate != null

CompositionLocalProvider(LocalUseNativeNavigation provides useNativeNavigation) {
    Box(
        // ...
    ) {
        val content = @Composable {
            NavDisplay(
                entries = navState.toDecoratedEntries(entryProvider),
                onBack = navigator::goBack,
            )
        }
        if (useNativeNavigation) {
            content()
        } else {
            NavScaffold(
                navState = navState,
                navigator = navigator,
                showGoldenKodee = showGoldenKodee,
                content = content,
            )
        }
    }
}
```

完整实现见 [`NavHost.kt`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/shared/src/commonMain/kotlin/org/jetbrains/kotlinconf/navigation/NavHost.kt) 和 [`SingleScreenApp.kt`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/shared/src/iosMain/kotlin/org/jetbrains/kotlinconf/SingleScreenApp.kt)。

## 隐藏 Compose 内置的导航界面 {id=hide-compose-s-built-in-navigation-ui}

现在，所有由 SwiftUI 渲染导航界面的地方都设置了 `LocalUseNativeNavigation`，各页面需要读取这个值，并据此隐藏自己的标题栏和返回按钮。否则，用户会看到两个上下叠放的标题栏和两个功能冲突的返回按钮。

在 `BaseScreens.kt` 中，更新 `ScreenWithTitle()` 函数，让它读取 `LocalUseNativeNavigation`，并在值为 `true` 时跳过标题栏和对应的分隔线：

```kotlin
val useNativeNavigation = LocalUseNativeNavigation.current

if (!useNativeNavigation) {
    MainHeaderTitleBar(...)
    HorizontalDivider(...)
}
```

对其他自行绘制返回按钮或页眉的页面也采用同样的做法。

完整实现见 [`BaseScreens.kt`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/shared/src/commonMain/kotlin/org/jetbrains/kotlinconf/BaseScreens.kt)。

## 公开新的 iOS 入口点 {id=expose-new-ios-entry-points}

为了从 SwiftUI 构建新的导航结构，请公开三个 Kotlin 入口点，即 `MainViewController` 的两个重载和一个 `ScreenViewController`。在 `iosMain/main.ios.kt` 中添加以下三个函数：

* 不带回调的 `MainViewController`，用于兼容 iOS 26 之前的版本。Liquid Glass API 要求使用 iOS 26，因此在旧版本上，SwiftUI 应回退到
  原来的纯 Compose 方案。缺少这个重载时，Swift 中的 `#available` 分支将无法编译。

    ```kotlin
    // Pre-iOS 26 fallback: full Compose navigation, no native callbacks
    @Suppress("unused")
    fun MainViewController(topLevelRoute: TopLevelRoute): UIViewController = ComposeUIViewController(
        configure = { onFocusBehavior = OnFocusBehavior.DoNothing },
    ) {
        App(appGraph, topLevelRoute)
    }
    ```

* 带回调的 `MainViewController`，由 SwiftUI 为每个标签页的根页面调用。
  Compose 运行完整的 `App()` 和 `NavHost`，但会将导航事件转发给 SwiftUI，不再在内部处理。为了与 `ScreenViewController` 的 API 保持对称，函数签名中包含 `onGoBack` 和 `onSet`，尽管该重载并不使用它们。

    ```kotlin
    // Tab root: Compose runs NavHost but forwards navigation events to SwiftUI
    @Suppress("unused")
    fun MainViewController(
        topLevelRoute: TopLevelRoute,
        onNavigate: (AppRoute) -> Unit,
        onGoBack: () -> Unit,
        onSet: (AppRoute) -> Unit,
        onActivate: (TopLevelRoute) -> Unit,
    ): UIViewController = ComposeUIViewController(
        configure = { onFocusBehavior = OnFocusBehavior.DoNothing }
    ) {
        App(appGraph, topLevelRoute, onNavigate = onNavigate, onActivate = onActivate)
    }
    ```
  
* `ScreenViewController`，由 SwiftUI 为每个详情页调用。它通过 `SingleScreenApp` 渲染单条路由，
  后者会将 `LocalUseNativeNavigation` 设为 `true`，隐藏 Compose 内置的标题栏和返回按钮。

    ```kotlin
    // Detail screen: renders a single screen with LocalUseNativeNavigation = true
    @Suppress("unused")
    fun ScreenViewController(
        route: AppRoute,
        onNavigate: (AppRoute) -> Unit,
        onGoBack: () -> Unit,
        onSet: (AppRoute) -> Unit,
        onActivate: (TopLevelRoute) -> Unit,
    ): UIViewController = ComposeUIViewController(
        configure = { onFocusBehavior = OnFocusBehavior.DoNothing }
    ) {
        SingleScreenApp(appGraph, route, onNavigate, onGoBack, onSet, onActivate)
    }
    ```

完整实现见 [`main.ios.kt`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/shared/src/iosMain/kotlin/org/jetbrains/kotlinconf/main.ios.kt)。

### 备选方案：跳过 SwiftUI，直接从 Kotlin 驱动 UIKit {id=alternative-skip-swiftui-and-drive-uikit-from-kotlin collapsible="true"}

上面的入口点是为 SwiftUI 的 `TabView` 和 `NavigationStack` 设计的。SwiftUI 底层使用 `UITabBarController` 和 `UINavigationController` 实现这两个视图。无论你在 SwiftUI 中声明原生标签栏和导航栏，还是在 UIKit 中配置它们，iOS 26 都会为其应用 Liquid Glass 效果。

如果你要从头创建 iOS 入口点，或者没有需要保留的 SwiftUI App 和 `ContentView`，可以完全跳过 SwiftUI 层，直接从 Kotlin 驱动 UIKit。这样就不必像本教程的 SwiftUI 外层界面那样，借助 `RouteWrapper` 处理标识问题、用 `@Observable` 保存与 Kotlin 回调同步的路径状态，或编写 `UIViewControllerRepresentable` 包装器。导航状态只保存在一处，无需在 Swift 和 Kotlin 两端分别维护。

要同时使用原生导航栏和共享的 Compose 页面内容，请在 `commonMain` 中用 `expect class` 声明协调器，定义导航契约，再在各个平台上提供 `actual` 实现。

本教程中的 SwiftUI 外层界面采用声明式写法。你只需描述 `TabView` 和 `NavigationStack`，SwiftUI 就会管理导航栈。UIKit 协调器方案采用命令式写法，由你管理 `UINavigationController` 并自行调用 `push` 和 `pop`。

```
SceneDelegate
  └── UIWindow.rootViewController = UITabBarController
        ├── UINavigationController (Schedule)
        │     ├── ComposeUIViewController  ← Tab root
        │     └── ComposeUIViewController  ← Detail, pushed in Kotlin
        └── UINavigationController (Info)
              └── ...
```

本教程中的 SwiftUI 组件与 UIKit 协调器方案之间的对应关系如下：

* SwiftUI 的 `TabView` 和 `NavigationStack` → `UITabBarController` 和 `UINavigationController`
* `TabNavigationCoordinator` 和 `RouteWrapper` → Kotlin `actual` 协调器的 `push` 和 `pop`
* `NativeNavComposeView` 和 `DetailComposeView` → 协调器中的 `ComposeUIViewController { Screen(...) }`
* `ContentView` 构建的 SwiftUI 外层界面 → 由 `SceneDelegate` 设置 `window.rootViewController`

```kotlin
// commonMain
expect class ScheduleCoordinator() {
    fun navigateToDetail(route: AppRoute)
    fun navigateBack()
    @Composable fun Content()
}
```

`iosMain` 中的 `actual` 实现会调用 `UINavigationController` 的 `push` 和 `pop`，并将 `showTopBar` 设为 `false`。在 iOS 上，从 `SceneDelegate` 创建协调器，并将标签栏控制器设为窗口的根视图控制器。这样就无需 SwiftUI 的 `App` 或 `ContentView` 包装器。

Kotlin 和 Swift 可以按以下两种方式分工：

* **全部在 Kotlin 的 `iosMain` 中实现**。在 `actual` 协调器中，通过 UIKit 互操作将 `UITabBarController`、`UINavigationController` 和 `ComposeUIViewController`
  连接起来。
* **在 Kotlin 中提供页面工厂，在 Swift 中组装**。从 `iosMain` 公开 `MainViewController` 和 `ScreenViewController`，
  让它们返回带有导航闭包的 `ComposeUIViewController` 实例，然后在原生 Swift 中构建标签栏和导航栈。如果你希望在 Swift 中保留 iOS 导航代码，同时用共享的 Compose 代码渲染页面内容，这个方案很合适。

两种方式都能得到相同的扁平 UIKit 层次结构，无需 SwiftUI 或 `UIViewControllerRepresentable`。请根据团队希望将协调器逻辑放在哪一端来选择。

有关如何在 `UITabBarController` 中使用 Compose 的详细信息，请参阅[与 UIKit 框架集成](compose-uikit-integration.md)。

## 构建 SwiftUI 导航层 {id=build-the-swiftui-navigation-layer}

接下来处理迁移的 iOS 部分。之前对 Kotlin 代码的所有修改都是为这一步做准备。我们将构建一个 SwiftUI `TabView`，让每个标签页都有自己的 `NavigationStack`，并在导航目的地中承载 Compose 视图。具体步骤如下：

1. [让 `NavigationStack` 可以使用 Kotlin 路由](#make-kotlin-routes-usable-in-navigationstack)
2. [跟踪标签页和导航状态](#track-tab-and-navigation-state)
3. [将 Compose 页面嵌入为 SwiftUI 视图](#embed-compose-screens-as-swiftui-views)
4. [设置各标签页内的导航](#set-up-navigation-within-each-tab)
5. [构建标签栏](#build-the-tab-bar)
6. [在旧版 iOS 上回退到原方案](#fall-back-on-older-ios-versions)

请注意，本节代码没有直接应用 Liquid Glass 效果。iOS 26 会自动为原生 `TabView` 和 `NavigationStack` 视图渲染 Liquid Glass，因此只需使用这两个视图即可启用该效果。

### 让 `NavigationStack` 可以使用 Kotlin 路由 {id=make-kotlin-routes-usable-in-navigationstack}

在本例中，`NavigationStack` 的路径元素需要遵循 `Hashable` 和 `Identifiable`。要让 Kotlin 密封接口满足这项要求，请用 Swift 的 `struct` 包装 `AppRoute`。将以下代码添加到 `ContentView.swift` 文件中：

```swift
@available(iOS 26.0, *)
struct RouteWrapper: Hashable, Identifiable {
    let id = UUID()
    let route: AppRoute

    static func ==(lhs: RouteWrapper, rhs: RouteWrapper) -> Bool {
        lhs.id == rhs.id
    }

    func hash(into hasher: inout Hasher) {
        hasher.combine(id)
    }
}
```

为了符合预期的导航行为，将相同路由连续压栈两次时，必须创建两个不同的栈条目。因此，我们使用 UUID 而非路由值来标识条目。

### 跟踪标签页和导航状态 {id=track-tab-and-navigation-state}

每个标签页都有自己的导航栈，应用还会跟踪当前选中的标签页。添加两个 `@Observable` 类来处理这些状态：

```swift
@available(iOS 26.0, *)
@Observable
class TabNavigationCoordinator {
    var path: [RouteWrapper] = []

    func push(_ route: AppRoute) {
        path.append(RouteWrapper(route: route))
    }

    func pop() {
        if !path.isEmpty {
            path.removeLast()
        }
    }

    func popToRoot() {
        path.removeAll()
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="@Observable class TabNavigationCoordinator { "}

```swift
@available(iOS 26.0, *)
@Observable
class AppNavigationCoordinator {
    enum AppTab {
        case schedule, info
    }

    var selectedTab: AppTab = .schedule
    let scheduleCoordinator = TabNavigationCoordinator()
    let infoCoordinator = TabNavigationCoordinator()

    func activateTab(for route: TopLevelRoute) {
        if route is ScheduleScreen {
            selectedTab = .schedule
        } else if route is InfoScreen {
            selectedTab = .info
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="@Observable class AppNavigationCoordinator { "}

本教程针对两个标签页的版本简化了 `AppNavigationCoordinator`。完整版本见 [`ContentView.swift`](https://github.com/JetBrains/kotlinconf-app/blob/b451d80301c50097d4cf5050d865829b49d07c8e/app/iosApp/iosApp/ContentView.swift)。

### 将 Compose 页面嵌入为 SwiftUI 视图 {id=embed-compose-screens-as-swiftui-views}

使用两个 `UIViewControllerRepresentable` 类型，将[公开新的 iOS 入口点](#expose-new-ios-entry-points)这一步中提供的 Kotlin 入口点接入 SwiftUI。其中一个用于标签页的根页面，另一个用于详情页。

`NativeNavComposeView` 承载标签页的根页面（Compose 的 `NavHost`），并转发其导航事件：

```swift
@available(iOS 26.0, *)
struct NativeNavComposeView: UIViewControllerRepresentable {
    let topLevelRoute: TopLevelRoute
    let coordinator: TabNavigationCoordinator
    let appCoordinator: AppNavigationCoordinator

    func makeUIViewController(context: Context) -> UIViewController {
        return Main_iosKt.MainViewController(
            topLevelRoute: topLevelRoute,
            onNavigate: { route in self.coordinator.push(route) },
            onGoBack: { self.coordinator.pop() },
            onSet: { route in
                self.coordinator.popToRoot()
                if let topLevel = route as? TopLevelRoute {
                    self.appCoordinator.activateTab(for: topLevel)
                } else {
                    self.coordinator.push(route)
                }
            },
            onActivate: { route in self.appCoordinator.activateTab(for: route) }
        )
    }

    func updateUIViewController(_ uiViewController: UIViewController, context: Context) {
    }
}
```

`DetailComposeView` 承载单个详情页，`NavigationStack` 的每个目的地对应一个实例：

```swift
@available(iOS 26.0, *)
struct DetailComposeView: UIViewControllerRepresentable {
    let route: AppRoute
    let coordinator: TabNavigationCoordinator
    let appCoordinator: AppNavigationCoordinator

    func makeUIViewController(context: Context) -> UIViewController {
        return Main_iosKt.ScreenViewController(
            route: route,
            onNavigate: { newRoute in self.coordinator.push(newRoute) },
            onGoBack: { self.coordinator.pop() },
            onSet: { route in
                self.coordinator.popToRoot()
                if let topLevel = route as? TopLevelRoute {
                    self.appCoordinator.activateTab(for: topLevel)
                } else {
                    self.coordinator.push(route)
                }
            },
            onActivate: { route in self.appCoordinator.activateTab(for: route) }
        )
    }

    func updateUIViewController(_ uiViewController: UIViewController, context: Context) {
    }
}
```

### 设置各标签页内的导航 {id=set-up-navigation-within-each-tab}

在每个标签页内，`NavigationStack` 以该标签页的 Compose 内容为根视图，将详情页渲染为导航目的地。

请注意，即使已应用 `.navigationBarHidden(true)`，也必须在标签页的根页面上设置 `.navigationTitle(title)`。iOS 26 会读取这个值作为浮动标签栏中的标签名称。如果缺少该值，标签就会显示为空白。

```swift
@available(iOS 26.0, *)
struct TabContentView: View {
    let topLevelRoute: TopLevelRoute
    let coordinator: TabNavigationCoordinator
    let appCoordinator: AppNavigationCoordinator
    let title: String

    var body: some View {
        NavigationStack(path: Binding(
            get: { coordinator.path },
            set: { coordinator.path = $0 }
        )) {
            NativeNavComposeView(
                topLevelRoute: topLevelRoute,
                coordinator: coordinator,
                appCoordinator: appCoordinator
            )
                .ignoresSafeArea(.all)
                .navigationTitle(title)
                .navigationBarHidden(true)
                .navigationDestination(for: RouteWrapper.self) { wrapper in
                    DetailComposeView(
                        route: wrapper.route,
                        coordinator: coordinator,
                        appCoordinator: appCoordinator
                    )
                        .ignoresSafeArea(.all)
                        .navigationTitle(wrapper.route.title ?? "")
                        .navigationSubtitle(wrapper.route.subtitle ?? "")
                        .toolbarTitleDisplayMode(.inline)
                }
        }
    }
}
```

### 构建标签栏 {id=build-the-tab-bar}

顶层容器是一个 `TabView`，每条顶层路由对应一个 `Tab`。`.tabBarMinimizeBehavior(.automatic)` 修饰符使标签栏浮动，并在滚动时最小化。没有它，标签栏就会固定在底部。`.tint(Color(.accent))` 修饰符将应用的强调色用于选中的标签页。

```swift
@available(iOS 26.0, *)
struct NativeNavContentView: View {
    @State private var appCoordinator = AppNavigationCoordinator()

    var body: some View {
        TabView(selection: Binding(
            get: { appCoordinator.selectedTab },
            set: { appCoordinator.selectedTab = $0 }
        )) {
            Tab(String(localized: "Schedule"), systemImage: "clock",
                value: AppNavigationCoordinator.AppTab.schedule) {
                TabContentView(topLevelRoute: ScheduleScreen(),
                               coordinator: appCoordinator.scheduleCoordinator,
                               appCoordinator: appCoordinator, title: String(localized: "Schedule"))
            }
            Tab(String(localized: "Info"), systemImage: "info.circle",
                value: AppNavigationCoordinator.AppTab.info) {
                TabContentView(topLevelRoute: InfoScreen(),
                               coordinator: appCoordinator.infoCoordinator,
                               appCoordinator: appCoordinator, title: String(localized: "Info"))
            }
        }
        .tabBarMinimizeBehavior(.automatic) 
        .tint(Color(.accent))
    }
}
```

`Color(.accent)` 会解析为 Xcode 项目资源目录中的 `AccentColor` 资源。你可以通过 Xcode 的资源目录编辑器定义它（参阅[指定应用的配色方案](https://developer.apple.com/documentation/xcode/specifying-your-apps-color-scheme)），也可以创建 `Assets.xcassets/AccentColor.colorset/Contents.json`。如果选择 JSON 方式，可以从示例项目的 [`Contents.json`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/iosApp/iosApp/Assets.xcassets/AccentColor.colorset/Contents.json) 入手，将其中的颜色分量值替换为自己的值。

应用包含两个标签页时，渲染效果如下：

![两个标签页](ios-kotlinconf-two-tabs.png){ width="250" style="block"}

半透明效果、层次感和浮动标签栏都由 iOS 26 提供，无需编写额外的样式代码。

### 在旧版 iOS 上回退到原方案 {id=fall-back-on-older-ios-versions}

Liquid Glass 和新的 `TabView` API 仅适用于 iOS 26。在旧版本上，应用会回退到之前由 Compose 驱动的方案。`ComposeView` 是对不带回调的 `MainViewController` 重载的 SwiftUI 封装：

```swift
struct ContentView: View {
    var body: some View {
        if #available(iOS 26.0, *) {
            NativeNavContentView()
        } else {
            ComposeView(topLevelRoute: ScheduleScreen())
                .ignoresSafeArea(.all)
        }
    }
}
```

完整文件见 [`ContentView.swift`](https://github.com/JetBrains/kotlinconf-app/blob/3982334f1c3712fb959f0d20b563d6c8b81e9bbd/app/iosApp/iosApp/ContentView.swift)。

## 其他方案 {id=alternative-approaches}

本教程采用原生 SwiftUI 导航，可以直接获得 Liquid Glass 和其他系统行为。如果这种方式不适合你的项目，可以考虑下列方案：

* **从 Kotlin 协调 UIKit 导航**。在 `commonMain` 中通过 `expect class` 协调器声明
  导航契约，在各平台上提供 `actual` 实现，以命令式方式驱动 `UITabBarController` 和 `UINavigationController`。这样，无需 SwiftUI 外层界面也能使用 Liquid Glass，并且导航状态只有一个来源，但需要编写 UIKit 互操作代码。详情请参阅[跳过 SwiftUI，直接从 Kotlin 驱动 UIKit](#alternative-skip-swiftui-and-drive-uikit-from-kotlin)。
* **由 Compose 驱动导航，通过互操作使用原生控件**。保留 Compose 中的导航逻辑，同时嵌入
  `UITabBar` 和 `UINavigationBar` 等原生界面控件，包括 Liquid Glass 样式。这种方案的局限在于原生叠加层与 Compose 内容之间的互操作受到一些限制。
* **由 Compose 驱动导航，借助第三方方案实现自适应界面**。使用 [Calf](https://klibs.io/project/MohamedRejeb/Calf) 等库，
  根据应用的运行平台渲染相应的原生界面组件。这样可以减少自行处理平台差异的复杂度，并直接获得 iOS 上的 Liquid Glass 等原生效果。
* **仅用 Compose 导航，模拟 Liquid Glass 效果**。使用 Compose 渲染整个界面，并在视觉上模拟 Liquid Glass，
  例如使用 [AndroidLiquidGlass](https://klibs.io/project/Kyant0/AndroidLiquidGlass) 或 [Liquid](https://klibs.io/project/FletchMcKee/liquid) 等库。这样可以将所有界面代码保留在 Compose 端，视觉效果与系统的 Liquid Glass 相似，但不完全相同。

## 下一步 {id=what-s-next}

* 查看采用了 Liquid Glass 效果的 [KotlinConf 官方应用](https://github.com/JetBrains/kotlinconf-app/tree/lg-nav)。
* 参阅 Apple 的[采用 Liquid Glass](https://developer.apple.com/documentation/TechnologyOverviews/adopting-liquid-glass)，了解这种新材质及采用时的检查清单。
* 查阅[与 SwiftUI 框架集成](compose-swiftui-integration.md)，了解在 SwiftUI 中使用 Compose Multiplatform 以及在 Compose Multiplatform 应用中嵌入 SwiftUI 的官方指南。
