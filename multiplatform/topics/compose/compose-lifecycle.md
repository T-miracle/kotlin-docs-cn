[//]: # (title: 生命周期)

Compose Multiplatform 中的组件生命周期借鉴了 Jetpack Compose 的[生命周期](https://developer.android.com/topic/libraries/architecture/lifecycle)概念。具有生命周期感知能力的组件可以响应其他组件的生命周期状态变化，让代码更简洁、清晰且易于维护。

Compose Multiplatform 提供了通用的 `LifecycleOwner` 实现，将 Jetpack Compose 的生命周期功能扩展到其他平台，让你能在通用代码中检测应用的生命周期状态。

要使用多平台 `Lifecycle` 实现，请在 `commonMain` 源码集中添加以下依赖项。

```kotlin
kotlin {
    // ...
    sourceSets {
        // ...
        commonMain.dependencies {
            // ...
            implementation("org.jetbrains.androidx.lifecycle:lifecycle-runtime-compose:%org.jetbrains.androidx.lifecycle%")
        }
        // ...
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="org.jetbrains.androidx.lifecycle:lifecycle-runtime-compose:%org.jetbrains.androidx.lifecycle%"}

> 可以通过[新特性文档](https://www.jetbrains.com/help/kotlin-multiplatform-dev/whats-new-compose.html)了解 Compose Multiplatform 中多平台生命周期实现的变更，或查看 [Compose Multiplatform 变更日志](https://github.com/JetBrains/compose-multiplatform/blob/master/CHANGELOG.md)，跟踪具体 EAP 版本的更新。
>
{style="tip"}

## 状态与事件 {id="states-and-events"}

下图展示了生命周期状态和事件的变化过程，与 [Jetpack 生命周期](https://developer.android.com/topic/libraries/architecture/lifecycle)相同。

![生命周期图](lifecycle-states.svg){width="700"}

## 生命周期的实现 {id="lifecycle-implementation"}

可组合项通常无须各自拥有独立的生命周期。相互关联的组件可以共用一个 `LifecycleOwner`。默认情况下，Compose Multiplatform 创建的所有可组合项都共享同一个生命周期，可以订阅其事件、获取当前状态等。

> `LifecycleOwner` 对象通过 [CompositionLocal](https://developer.android.com/reference/kotlin/androidx/compose/runtime/CompositionLocal) 提供。要单独管理某个可组合项子树的生命周期，可以[自行实现](https://developer.android.com/topic/libraries/architecture/lifecycle#implementing-lco) `LifecycleOwner`。
>
{style="tip"}

在多平台生命周期中使用协程时，请注意 `Lifecycle.coroutineScope` 与 `Dispatchers.Main.immediate` 绑定，而后者在桌面目标上可能默认不可用。要确保协程和流在 Compose Multiplatform 中正常运行，请将 `kotlinx-coroutines-swing` 依赖项添加到项目中。详情请参见 [`Dispatchers.Main` 文档](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-main.html)。

* 通过 [](compose-navigation-routing.md) 了解导航组件的生命周期。
* 通过 [](compose-viewmodel.md) 进一步了解多平台 ViewModel 的实现。

## 将 Android 生命周期映射到其他平台 {id="mapping-android-lifecycle-to-other-platforms"}

### iOS {id="ios"}

| 原生事件与&nbsp;通知 | 生命周期事件 | 生命周期状态变化 |
|-----------------------------------------|-----------------|-------------------------|
| `viewDidDisappear`                      | `ON_STOP`       | `STARTED` → `CREATED`   |
| `viewWillAppear`                        | `ON_START`      | `CREATED` → `STARTED`   |
| `willResignActive`                      | `ON_PAUSE`      | `RESUMED` → `STARTED`   |
| `didBecomeActive`                       | `ON_RESUME`     | `STARTED` → `RESUMED`   |
| `didEnterBackground`                    | `ON_STOP`       | `STARTED` → `CREATED`   |
| `willEnterForeground`                   | `ON_START`      | `CREATED` → `STARTED`   |
| `viewControllerDidLeaveWindowHierarchy` | `ON_DESTROY`    | `CREATED` → `DESTROYED` |

### Web {id="web"}

受 Wasm 目标限制，生命周期具有以下特点。

* 由于应用始终附着在页面上，因此会跳过 `CREATED` 状态。
* 由于网页通常只有在用户关闭标签页时才会终止，因此生命周期永远不会进入 `DESTROYED` 状态。

| 原生事件                             | 生命周期事件 | 生命周期状态的变化 |
|------------------------------------------|-----------------|------------------------|
| `visibilitychange`（变得可见）     | `ON_START`      | `CREATED` → `STARTED`  |
| `focus`                                  | `ON_RESUME`     | `STARTED` → `RESUMED`  |
| `blur`                                   | `ON_PAUSE`      | `RESUMED` → `STARTED`  |
| `visibilitychange`（变得不可见） | `ON_STOP`       | `STARTED` → `CREATED`  |

### 桌面端 {id="desktop"}

| Swing 监听器回调 | 生命周期事件 | 生命周期状态变化 |
|--------------------------|-----------------|-------------------------|
| `windowIconified`        | `ON_STOP`       | `STARTED` → `CREATED`   |
| `windowDeiconified`      | `ON_START`      | `CREATED` → `STARTED`   |
| `windowLostFocus`        | `ON_PAUSE`      | `RESUMED` → `STARTED`   |
| `windowGainedFocus`      | `ON_RESUME`     | `STARTED` → `RESUMED`   |
| `dispose`                | `ON_DESTROY`    | `CREATED` → `DESTROYED` |
