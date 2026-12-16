[//]: # (title: Compose Multiplatform 中的 Navigation 3)

[Android Navigation 库](https://developer.android.com/guide/navigation)的新一代版本 Navigation 3 专为 Compose 重新设计，并吸收了上一版用户的反馈。从 1.10 开始，Compose Multiplatform 支持在 Android、iOS、桌面和 Web 等所有受支持平台的应用中使用 Navigation 3。

> 有关导航的核心概念，请参见 [](compose-navigation.md)。
>
{style="tip"}

## 关键变化 {id="key-changes"}

Navigation 3 在许多方面都可以视为一个全新的库。要了解这次重新设计背后的理念，请阅读 [Android 开发者博客文章](https://android-developers.googleblog.com/2025/05/announcing-jetpack-navigation-3-for-compose.html)。

Navigation 3 中的主要变化包括：

* **由应用管理返回栈**。你需要自行创建和维护一个 `SnapshotStateList` 来保存状态，界面直接根据列表内容渲染，无须操作库提供的单一返回栈。
* **更底层的构建单元**。得益于与 Compose 的深度集成，你可以更灵活地自定义导航组件及其行为。
* **自适应布局系统**。你可以同时显示多个目的地，并在不同布局模式间流畅切换。

有关 Navigation 3 整体设计的更多信息，请参见 [Android 官方文档](https://developer.android.com/guide/navigation/navigation-3)。

## 配置依赖项 {id="dependencies-setup"}

要试用 Navigation 3 的多平台实现，请将以下依赖项添加到版本目录。

```toml
[versions]
multiplatform-nav3-ui = "1.1.1"

[libraries]
jetbrains-navigation3-ui = { module = "org.jetbrains.androidx.navigation3:navigation3-ui", version.ref = "multiplatform-nav3-ui" }
```

> Navigation 3 以 `navigation3:navigation3-ui` 和 `navigation3:navigation3-common` 两个制品发布。只有 `navigation3-ui` 提供独立的 Compose Multiplatform 实现，`navigation3-common` 则作为传递依赖引入。
>
{style="note"}

如果项目使用 Material 3 Adaptive 和 ViewModel 库，还需要添加以下支持导航的制品。
```toml
[versions]
compose-multiplatform-adaptive = "1.3.0-beta02"
compose-multiplatform-lifecycle = "2.10.0"

[libraries]
jetbrains-material3-adaptiveNavigation3 = { module = "org.jetbrains.compose.material3.adaptive:adaptive-navigation3", version.ref = "compose-multiplatform-adaptive" }
jetbrains-lifecycle-viewmodelNavigation3 = { module = "org.jetbrains.androidx.lifecycle:lifecycle-viewmodel-navigation3", version.ref = "compose-multiplatform-lifecycle" }
```

还可以试用 JetBrains 工程师开发的[概念验证库](https://github.com/terrakok/navigation3-browser)，将多平台 Navigation 3 与 Web 浏览器的历史记录导航集成。

```toml
[versions]
compose-multiplatform-navigation3-browser = "1.1.0"

[libraries]
navigation3-browser = { module = "com.github.terrakok:navigation3-browser", version.ref = "compose-multiplatform-navigation3-browser" }
```

多平台 Navigation 3 基础库将在后续版本中支持浏览器历史记录导航。可以在 [CMP-8924](https://youtrack.jetbrains.com/projects/CMP/issues/CMP-8924/Integrate-Browser-History-with-Nav3) 中跟踪进度。

## 多平台支持 {id="multiplatform-support"}

Navigation 3 与 Compose 紧密集成，Android 导航代码几乎无需修改就能在 Compose Multiplatform 共享代码中运行。要支持 Web 和 iOS 等非 JVM 平台，还需要实现[目的地键的多态序列化](#polymorphic-serialization-for-destination-keys)。

在 GitHub 上，可以对比大量使用 Navigation 3 的 Android 专属应用和多平台应用示例。
* [包含 Navigation 3 实用示例的 Android 原始仓库](https://github.com/android/nav3-recipes)
* [在 Compose Multiplatform 项目中实现的对应示例](https://github.com/terrakok/nav3-recipes)

### 目的地键的多态序列化 {id="polymorphic-serialization-for-destination-keys"}

在 Android 上，Navigation 3 依赖基于反射的序列化机制，而 iOS 等非 JVM 平台不支持这种机制。为此，库提供了 `rememberNavBackStack()` 的两个重载。

* [第一个重载](https://developer.android.com/reference/kotlin/androidx/navigation3/runtime/package-summary#rememberNavBackStack(kotlin.Array))只接收一组 `NavKey` 引用，使用基于反射的序列化器。
* [第二个重载](https://developer.android.com/reference/kotlin/androidx/navigation3/runtime/package-summary#rememberNavBackStack(androidx.savedstate.serialization.SavedStateConfiguration,kotlin.Array))还接受 `SavedStateConfiguration` 参数，允许传入 `SerializersModule`，从而在所有平台上支持开放式多态。

Navigation 3 的[多平台示例](https://github.com/terrakok/nav3-recipes/blob/8ff455499877225b638d5fcd82b232834f819422/sharedUI/src/commonMain/kotlin/com/example/nav3recipes/basicdsl/BasicDslActivity.kt#L40)按以下方式定义路由并通过 `SavedStateConfiguration` 注册它们。

```kotlin
@Serializable
private data object RouteA : NavKey

@Serializable
private data class RouteB(val id: String) : NavKey

// Creates the required serialization configuration for open polymorphism
private val config = SavedStateConfiguration {
    serializersModule = SerializersModule {
        polymorphic(NavKey::class) {
            subclass(RouteA::class, RouteA.serializer())
            subclass(RouteB::class, RouteB.serializer())
        }
    }
}

@Composable
fun BasicDslActivity() {
    // Consumes the serialization configuration
    val backStack = rememberNavBackStack(config, RouteA)

    NavDisplay(
        backStack = backStack,
        //...
    )
}
```

### 推荐的序列化方法 {id="recommended-serialization-approaches"}

实现跨平台导航时，需要决定如何组织和序列化路由定义。可以根据项目复杂程度和模块化需求选择以下三种模式之一。

#### 单模块中使用密封类型 {id="single-module-with-sealed-type"}

对于所有路由都位于同一模块的小型项目，使用 ``sealed interface`` 最为简单，因为 Kotlin 序列化库会自动处理密封类型的层次结构。

```kotlin
@Serializable
sealed interface Route : NavKey

@Serializable
data object RouteA : Route

@Serializable
data class RouteB(val id: String) : Route

// Backstack with default serializer
val backStack: MutableList<Route> =
    rememberSerializable(serializer = SnapshotStateListSerializer()) {
        mutableStateListOf(RouteA)
    }
```

如果希望显式调用 `rememberNavBackStack()`，还可以采用以下略有不同的配置。

```kotlin
private val config = SavedStateConfiguration {
    serializersModule = SerializersModule {
        polymorphic(NavKey::class) {
            subclassesOfSealed<Route>()
        }
    }
}
val backStack = rememberNavBackStack(config, RouteA)
```

#### 在多个模块间聚合密封类型 {id="multi-module-with-aggregated-sealed-types"}

对于路由分散在多个模块中的复杂项目，可以为每个模块定义一个密封类型，再在 `app` 模块中使用 `subclassesOfSealed()` 函数合并这些序列化器。

```kotlin
// Module A
@Serializable sealed interface FeatureA : NavKey
@Serializable data object RouteA1 : FeatureA
@Serializable data object RouteA2 : FeatureA

// Module B
@Serializable sealed interface FeatureB : NavKey
@Serializable data class RouteB1(val id: String) : FeatureB
@Serializable data class RouteB2(val id: String) : FeatureB

// Module app
private val config = SavedStateConfiguration {
    serializersModule = SerializersModule {
        polymorphic(NavKey::class) {
            subclassesOfSealed<FeatureA>()
            subclassesOfSealed<FeatureB>()
        }
    }
}
val backStack = rememberNavBackStack(config, RouteA1)
```

也可以通过依赖注入容器，将各模块中密封类型的序列化器动态收集到 `Set<KSerializer>` 中。

#### 在多个模块中分别注册路由 {id="multi-module-with-individual-route-registration"}

如果路由无法归入同一个类型，可以手动组合来自不同模块的 `SerializersModule` 实例。

```kotlin
// Module A
@Serializable data object RouteA1 : NavKey
@Serializable data object RouteA2 : NavKey

val serializerModuleA = SerializersModule {
    polymorphic(NavKey::class) {
        subclass(RouteA1::class, RouteA1.serializer())
        subclass(RouteA2::class, RouteA2.serializer())
    }
}

// Module B
@Serializable data class RouteB1(val id: String) : NavKey
@Serializable data class RouteB2(val id: String) : NavKey

val serializerModuleB = SerializersModule {
    polymorphic(NavKey::class) {
        subclass(RouteB1::class, RouteB1.serializer())
        subclass(RouteB2::class, RouteB2.serializer())
    }
}

// Module app
private val config = SavedStateConfiguration {
    serializersModule = serializerModuleA + serializerModuleB
}
val backStack = rememberNavBackStack(config, RouteA1)
```

这种方式灵活、耦合度低，但需要更多手动维护工作。与[在多个模块间聚合密封类型](#multi-module-with-aggregated-sealed-types)类似，也可以通过依赖注入动态组装序列化器列表，进一步提高灵活性。

## 下一步 {id="what-s-next"}

Android 开发者门户中对 Navigation 3 进行了深入介绍。虽然部分文档使用了针对 Android 平台的示例，但核心概念和导航原理在所有平台上都是一致的：

* [Navigation 3 概览](https://developer.android.com/guide/navigation/navigation-3)介绍了状态管理、导航代码模块化和动画实现方面的建议。
* [从 Navigation 2 迁移到 Navigation 3](https://developer.android.com/guide/navigation/navigation-3/migration-guide)列出了主要迁移步骤。由于 Navigation 3 在许多方面相当于一个新库，这一过程更接近重写导航代码。
