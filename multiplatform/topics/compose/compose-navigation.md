[//]: # (title: Compose 中的导航)

[Android Navigation 库](https://developer.android.com/guide/navigation)为 Jetpack Compose 提供导航支持。Compose Multiplatform 团队将 AndroidX Navigation 库扩展到了其他平台。

除了在应用的不同界面间导航，该库还可以解决以下常见问题。

* 在各个目的地之间以类型安全的方式传递数据。
* 保留清晰、易于访问的导航历史，让用户可以回顾在应用中走过的路径。
* 支持深层链接，让用户绕过常规流程，直接进入应用中的特定页面。
* 提供一致的导航动画和过渡效果，并内置对返回手势等常见交互方式的支持。

如果已熟悉基础知识，请参见 [](compose-navigation-routing.md)，了解如何在多平台项目中使用 Navigation 库。下文将介绍该库的基本概念。

> 可以通过[新特性文档](https://www.jetbrains.com/help/kotlin-multiplatform-dev/whats-new-compose.html)了解 Compose Multiplatform 版 Navigation 库的变更，也可以通过 [Compose Multiplatform 变更日志](https://github.com/JetBrains/compose-multiplatform/blob/master/CHANGELOG.md)跟踪特定 EAP 版本的更新。
>
{style="tip"}

## Compose 导航的基本概念 {id="basic-concepts-of-compose-navigation"}

Navigation 库使用以下概念来描述不同的导航场景。

* _导航图_描述应用中的所有目的地及其连接关系。导航图可以相互嵌套，表示应用中的不同子流程。
* _目的地_是导航图中可到达的节点，可以是可组合项、嵌套导航图或对话框。用户导航到目的地时，应用会显示对应的内容。
* _路由_标识目的地并定义前往该目的地所需的参数，不涉及界面实现。这样，数据与界面呈现方式相互独立，界面组件的实现无需依赖应用的整体结构，也就更便于测试可组合项或调整它们在项目中的位置。

基于这些概念，Navigation 库提供了以下设计导航架构的基本原则。

<!--* There is a fixed _start destination_, the first screen a user **usually** sees when they launch the app.
  Conditional screens like initial setup or login should not be considered
  start destinations even if they are unavoidable for a new user, think about the primary workflow.-->
<!-- Android introduces this concept, but in our docs there is no use for it so far. Maybe later on. -->

* 应用将用户的导航路径表示为一个由目的地组成的栈，即_返回栈_。默认情况下，每当用户导航到新的目的地时，系统就将该目的地压入栈顶。要返回上一页，只需弹出栈顶的当前目的地。
* 每个目的地都可以关联一组_深层链接_。应用收到操作系统传来的链接时，会根据这些 URI 模式导航到对应的目的地。

## 基本的导航示例 {id="basic-navigation-example"}

要使用 Navigation 库，请在你的 `commonMain` 源码集中添加以下依赖项：

```kotlin
kotlin {
    // ...
    sourceSets {
        // ...
        commonMain.dependencies {
            // ...
            implementation("org.jetbrains.androidx.navigation:navigation-compose:%org.jetbrains.androidx.navigation%")
        }
        // ...
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="org.jetbrains.androidx.navigation:navigation-compose:%org.jetbrains.androidx.navigation%"}

可以按以下顺序设置导航。

1. 定义你的路由。为每个目的地创建一个[可序列化](https://kotlinlang.org/docs/serialization.html)对象或数据类，用于存储该目的地所需的参数。
2. 创建 `NavController` 作为导航接口。请将它放在可组合项层次结构中足够高的位置，以便所有需要它的可组合项都能访问。NavController 管理应用的返回栈，并提供在导航图的不同目的地之间导航的方法。
3. 创建 `NavHost` 可组合项来承载导航图（即所有可导航的目的地），并选择一条路由作为起始目的地。

以下是一个关于如何在应用内部进行导航的基本示例：

```kotlin
// Creates routes
@Serializable
object Profile
@Serializable
object FriendsList

// Creates the NavController
val navController = rememberNavController()

// Creates the NavHost with the navigation graph consisting of supplied destinations
NavHost(navController = navController, startDestination = Profile) {
    composable<Profile> { ProfileScreen( /* ... */ ) }
    composable<FriendsList> { FriendsListScreen( /* ... */ ) }
    // You can add more destinations similarly
}
```

### 导航库中的主要类 {id="main-classes-of-the-navigation-library"}

Navigation 库提供了以下几种核心类型：

* `NavController`：提供了用于实现核心导航功能的 API，这些功能包括在不同目的地之间切换、处理深层链接、管理返回栈等。
    <!--You should create the `NavController` high in your composable hierarchy, high enough that all the composables
    that need to reference it can do so.
    This way, you can use the `NavController` as the single source of truth for updating composables outside of your screens.
    [NB: This doesn't seem to be useful to people who are trying to cover the basics.]-->
* `NavHost` 是一个可组合项，根据导航图显示当前目的地的内容。每个 NavHost 都必须指定 `startDestination` 参数，用于确定用户打开应用时首先看到的目的地。
* `NavGraph` 描述应用中的所有目的地及其连接关系。通常通过构建器函数定义导航图，例如在声明 `NavHost` 时使用返回 `NavGraph` 对象的构建器函数。

除了这些核心类型，导航组件还提供动画、过渡效果、深层链接、类型安全和 `ViewModel` 支持等功能，改善应用的导航体验。

## 导航应用场景 {id="navigation-use-cases"}

### 前往某个目的地 {id="go-to-a-destination"}

要导航到某个目的地，可以调用 `NavController.navigate()` 函数。继续上面的例子来说：

```kotlin
Button(onClick = { navController.navigate(Profile) }) {
    Text("Go to profile")
}
```

### 向目的地传递参数 {id="pass-arguments-to-a-destination"}

定义导航图时，可以用带参数的数据类表示路由，例如以下代码。

```kotlin
@Serializable
data class Profile(val name: String)
```

导航到目的地时，将所需参数传给相应类的构造函数。

```kotlin
Button(onClick = { navController.navigate(Profile("Alice")) }) {
    Text("Go to profile")
}
```

然后在目的地中获取数据。

```kotlin
composable<Profile> { backStackEntry ->
    val profile: Profile = backStackEntry.toRoute()
    
    // Use `profile.name` wherever a user's name is needed
}
```

### 在导航过程中获取复杂数据 {id="retrieve-complex-data-when-navigating"}

在不同界面间导航时，应尽量只传递必要的信息。反映应用整体状态的文件或复杂对象应存储在数据层中。用户进入某个界面时，界面应从这一唯一可信数据源加载实际数据。

例如：

* **不要**传递整个用户资料。**只传递用户 ID**，以便在目的地中获取资料。
* **不要**传递图片对象。**请传递 URI 或文件名**，以便目的地从源位置加载图片。
* **不要**传递应用状态或 ViewModel。**只传递**目标界面运行所需的信息。

这样可以防止配置变更时数据丢失，也能避免所引用对象发生变化时出现数据不一致。  

有关如何在应用中实现数据层，请参见 [Android 数据层指南](https://developer.android.com/topic/architecture/data-layer)。

### 管理返回栈 {id="manage-back-stack"}

返回栈由 `NavController` 管理。与其他栈一样，`NavController` 从栈顶压入和弹出元素。

* 应用启动时，返回栈中的第一个条目是 NavHost 中定义的起始目的地。
* 默认情况下，每次调用 `NavController.navigate()` 都会将新的目的地压入栈顶。
* 使用返回手势、返回按钮或 `NavController.popBackStack()` 方法，会将当前目的地弹出栈，让用户返回上一页。如果用户是通过深层链接进入当前目的地的，弹出栈顶条目会让用户回到之前的应用。相比之下，`NavController.navigateUp()` 只会在同一应用的当前 `NavController` 范围内导航。

Navigation 库支持灵活管理返回栈，例如以下操作。

* 导航到返回栈中的指定目的地，同时弹出该目的地上方的所有条目。
* 导航到目的地 X 的同时，将返回栈中的条目依次弹出，直到目的地 Y。为此，可在调用 `.navigate()` 时添加 `popUpTo()` 参数。
* 处理对空返回栈执行弹出操作的情况，否则用户会看到空白界面。
* 为应用的不同部分维护多个返回栈。例如，带底部导航栏的应用可以为每个标签页维护独立的嵌套栈，以便在切换标签页时保存和恢复导航状态。也可以为每个标签页创建单独的 NavHost。后者配置略复杂，但在某些情况下更易管理。

详情和用例请参见 [Jetpack Compose 文档](https://developer.android.com/guide/navigation/backstack)。

### 深层链接 {id="deep-links"}

Navigation 库允许你将特定 URI、操作或 MIME 类型与某个目的地关联起来，这种关联称为“深层链接”。

默认情况下，外部应用无法访问这些深层链接。你需要为每个目标平台的发行版向操作系统注册相应的 URI 方案。

有关创建、注册及使用深层链接的详细信息，请参阅[](compose-navigation-deep-links.md)。

### 返回手势 {id="back-gesture"}

多平台导航库会将各平台的相应操作映射为返回上一界面。例如，在 iOS 上可以使用滑动返回手势，在桌面端可以按 <shortcut>Esc</shortcut> 键。

在 iOS 上，滑动返回默认会触发类似原生应用的界面切换动画。如果通过 `enterTransition` 或 `exitTransition` 参数自定义 NavHost 的动画，默认动画就不会触发。

```kotlin
NavHost(
    navController = navController,
    startDestination = Profile,
    // Explicitly specifying transitions turns off default animations
    // in favor of the selected ones 
    enterTransition = { slideInHorizontally() },
    exitTransition = { slideOutVertically() }
) { ... }
```

在 Android 上，可以在[配置文件](https://developer.android.com/guide/navigation/custom-back/predictive-back-gesture#opt-predictive)中启用或禁用返回手势处理。

在 iOS 上，默认启用返回手势处理程序。要禁用它，请在 ViewController 配置中设置相应的标志。

```kotlin
ComposeUIViewController(
    configure = { enableBackGesture = false }
) {
    App()
}
```

## 其他导航方案 {id="alternative-navigation-solutions"}

如果基于 Compose 的导航实现不能满足你的需求，还可以考虑其他第三方解决方案：

| 名称                                                | 描述                                                                                                                                                     |
|-----------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Voyager](https://voyager.adriel.cafe) | 实用的导航方案 |
| [Decompose](https://arkivanov.github.io/Decompose/) | 涵盖完整生命周期和各类依赖注入需求的高级导航方案 |
| [Circuit](https://slackhq.github.io/circuit/) | 由 Compose 驱动的 Kotlin 应用架构，支持导航和高级状态管理 |
| [Appyx](https://bumble-tech.github.io/appyx/) | 支持手势控制的模型驱动导航方案 |
| [PreCompose](https://tlaster.github.io/PreCompose/) | 受 Jetpack Lifecycle、ViewModel、LiveData 和 Navigation 启发的导航与视图模型方案 |

如果面向 iOS 平台开发，并希望导航界面使用 [Liquid Glass](https://developer.apple.com/documentation/technologyoverviews/liquid-glass) 等由系统渲染的效果，可以考虑[将导航界面迁移到原生 SwiftUI](ios-liquid-glass.md)，同时继续使用 Compose 构建其他界面内容。

## 下一步 {id="what-s-next"}

Android 开发者网站详细介绍了 Compose 导航。尽管部分示例仅适用于 Android，但基本原则和导航概念同样适用于多平台项目。

* [使用 Compose 导航的概览](https://developer.android.com/develop/ui/compose/navigation)。
* [Jetpack Navigation 首页](https://developer.android.com/guide/navigation)，其中包含有关导航图、图中导航和其他导航场景的详细页面。
