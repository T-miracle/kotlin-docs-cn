[//]: # (title: 深层链接)

深层链接是一种导航机制。操作系统在处理这类自定义链接时，会将用户直接引导到应用中的特定目的地。

深层链接是一个比应用链接更宽泛的概念。应用链接（Android 上称为 App Links，iOS 上称为 Universal Links）用于建立应用与特定网址之间可验证的关联。详情请参见 [Android 应用链接](https://developer.android.com/training/app-links)和 [iOS 通用链接](https://developer.apple.com/documentation/xcode/allowing-apps-and-websites-to-link-to-your-content/)的官方文档。

深层链接也能让应用接收外部输入。例如，使用 OAuth 授权时，可以通过解析深层链接获取 OAuth 令牌，无须用户手动操作。

> 外部输入可能包含恶意内容。请遵循[安全指南](https://developer.android.com/privacy-and-security/risks/unsafe-use-of-deeplinks)，降低处理原始深层链接 URI 时的风险。
> 
{style="warning"}

要在 Compose Multiplatform 中实现深层链接功能，需要按照以下步骤操作：

1. [在应用的配置中注册你的深层链接方案](#register-deep-links-schemas-in-the-operating-system)
2. [为导航图中的目标位置分配特定的深层链接](#assign-deep-links-to-destinations)
3. [处理应用接收到的深层链接](#handle-received-deep-links)

## 设置 {id="setup"}

若要使用 Compose Multiplatform 的深层链接功能，需按以下方式配置相关依赖项。

将这些版本、库以及插件添加到你的 Gradle 配置中：

```toml
[versions]
compose-multiplatform = "%org.jetbrains.compose%"
agp = "8.9.0"

# The multiplatform Navigation library version with deep link support 
androidx-navigation = "%org.jetbrains.androidx.navigation%"

# Minimum Kotlin version to use with Compose Multiplatform 1.8.0
kotlin = "2.1.0"

# Serialization library necessary to implement type-safe routes
kotlinx-serialization = "1.7.3"

[libraries]
navigation-compose = { module = "org.jetbrains.androidx.navigation:navigation-compose", version.ref = "androidx-navigation" }
kotlinx-serialization-json = { module = "org.jetbrains.kotlinx:kotlinx-serialization-json", version.ref = "kotlinx-serialization" }

[plugins]
multiplatform = { id = "org.jetbrains.kotlin.multiplatform", version.ref = "kotlin" }
compose-compiler = { id = "org.jetbrains.kotlin.plugin.compose", version.ref = "kotlin" }
compose = { id = "org.jetbrains.compose", version.ref = "compose-multiplatform" }
kotlinx-serialization = { id = "org.jetbrains.kotlin.plugin.serialization", version.ref = "kotlin" }
android-application = { id = "com.android.application", version.ref = "agp" }
```

将这些额外的依赖项添加到共享模块的 `build.gradle.kts` 文件中：

```kotlin
plugins {
    // ...
    alias(libs.plugins.kotlinx.serialization)
}

// ...

kotlin {
    // ...
    sourceSets {
        commonMain.dependencies {
            // ...
            implementation(libs.androidx.navigation.compose)
            implementation(libs.kotlinx.serialization.json)
        }
    }
}
```

## 在操作系统中注册深层链接方案 {id="register-deep-links-schemas-in-the-operating-system"}

各操作系统处理深层链接的方式不同。请以目标操作系统的文档为准。

* 对于 Android 应用，请在 `AndroidManifest.xml` 文件中通过 Intent 过滤器配置深层链接方案。具体设置方法请参见 [Android 官方文档](https://developer.android.com/training/app-links/deep-linking?hl=en#adding-filters)。
* 对于 iOS 和 macOS 应用，请在 `Info.plist` 文件的 [CFBundleURLTypes](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleurltypes) 键下配置深层链接方案。

    > Compose Multiplatform 提供了 [Gradle DSL](compose-native-distribution.md#information-property-list-on-macos)，用于向 macOS 应用的 `Info.plist` 文件添加条目。对于 iOS 应用，可以直接编辑 KMP 项目中的该文件，也可以[通过 Xcode 图形界面注册方案](https://developer.apple.com/documentation/xcode/defining-a-custom-url-scheme-for-your-app#Register-your-URL-scheme)。
    >
    {style="note"}
* 对于 Windows 应用，可以通过[向 Windows 注册表添加所需的键值对](https://learn.microsoft.com/en-us/previous-versions/windows/internet-explorer/ie-developer/platform-apis/aa767914(v=vs.85))（Windows 8 及更早版本）或[在包清单中指定扩展](https://learn.microsoft.com/en-us/windows/apps/develop/launch/handle-uri-activation)（Windows 10 和 11）配置深层链接方案。可以使用安装脚本或 [Hydraulic Conveyor](https://conveyor.hydraulic.dev/) 等第三方发行包生成工具完成配置。
    Compose Multiplatform 不支持在项目中直接配置这一选项。
    
    > 请勿使用 [Windows 保留的方案](https://learn.microsoft.com/en-us/windows/apps/develop/launch/reserved-uri-scheme-names#reserved-uri-scheme-names)。
    >
    {style="tip"}
* 对于 Linux 系统而言，深层链接方案可以注册到发行版中包含的 `.desktop` 文件中。

## 为目的地指定深层链接 {id="assign-deep-links-to-destinations"}

在导航图中定义目的地时，可以传入可选的 `deepLinks` 参数，其值是一个 `NavDeepLink` 对象列表。每个 `NavDeepLink` 都描述一个匹配该目的地的 URI 模式，因此多个 URI 模式可以指向同一界面。

每条路由可以定义任意数量的深层链接。

### 深层链接的通用 URI 模式 {id="general-uri-patterns-for-deep-links"}

通用 URI 模式必须匹配完整的 URI。可以用占位符表示参数，以便在目的地中从收到的 URI 提取参数值。

通用 URI 模式的规则：

* 对于未指定方案的 URI，默认假定它以 `http://` 或 `https://` 开头。因此，`uriPattern = "example.com"` 同时匹配 `http://example.com` 和 `https://example.com`。
* `{placeholder}` 可匹配一个或多个字符（例如，`example.com/name={name}` 可匹配 `https://example.com/name=Bob`）。若要匹配零个或多个字符，可以使用通配符 `.*`（例如，`example.com/name={.*}` 可匹配 `https://example.com/name=` 以及任何形式的 `name` 值）。
* 匹配时必须提供路径占位符对应的参数，而查询占位符对应的参数可以省略。以模式 `example.com/users/{id}?arg1={arg1}&arg2={arg2}` 为例。
    * 不匹配 `http://www.example.com/users?arg1=one&arg2=two`，因为缺少必需的路径参数 `id`。
    * 同时匹配 `http://www.example.com/users/4?arg2=two` 和 `http://www.example.com/users/4?arg1=one` 这两种请求。
    * 也匹配 `http://www.example.com/users/4?other=random`，因为多余的查询参数不影响匹配。
* 如果多个可组合项的 `navDeepLink` 都匹配收到的 URI，导航行为将不可预测。请确保深层链接模式互不重叠。如果多个可组合项需要处理相同的深层链接模式，可以使用路径参数或查询参数加以区分，也可以通过中间目的地将用户引导到预期位置。

### 根据路由类型生成 URI 模式 {id="generated-uri-pattern-for-a-route-type"}

你不必完整地写出 URI 模式：Navigation 库可以根据路由的参数自动生成相应的 URI 模式。

要使用这种方法，请按如下方式定义一个深层链接：

```kotlin
composable<PlantDetail>(
    deepLinks = listOf(
        navDeepLink<PlantDetail>(basePath = "demo://example.com/plant")
    )
) { ... }
```

这里，`PlantDetail` 是为该目的地选择的路由类型，`basePath` 中的“plant”是 `PlantDetail` 数据类的序列化名称。

URI 模式的其余部分将按照以下方式生成：

* 必需的参数会以路径参数的形式添加到请求地址中（例如：`/{id}`）。
* 具有默认值的参数（可选参数）会以查询参数的形式添加到请求中（例如：`?name={name}`）。
* 集合可以通过查询参数的形式添加（例如：`?items={value1}&items={value2}`）。
* 参数的顺序与路由定义中各字段的顺序是一致的。

例如，对于以下路由类型，

```kotlin
@Serializable data class PlantDetail(
  val id: String,
  val name: String,
  val colors: List<String>,
  val latinName: String? = null,
)
```

库会生成如下 URI 模式。

```none
<basePath>/{id}/{name}/?colors={color1}&colors={color2}&latinName={latinName}
```

### 示例：为目的地添加深层链接 {id="example-of-adding-deep-links-to-a-destination"}

以下示例将多个深层链接关联到同一个目的地，并从接收到的 URI 中提取参数值。

```kotlin
@Serializable @SerialName("dlscreen") data class DeepLinkScreen(val name: String)

// ...

val firstBasePath = "demo://example1.org"

NavHost(
    navController = navController,
    startDestination = FirstScreen
) {
    // ...
    
    composable<DeepLinkScreen>(
        deepLinks = listOf(
            // This composable should handle links both for demo://example1.org and demo://example2.org
            navDeepLink { uriPattern = "$firstBasePath?name={name}" },
            navDeepLink { uriPattern = "demo://example2.org/name={name}" },
            // The generated pattern only handles the parameters,
            // so we add the serial name for the route type
            navDeepLink<DeepLinkScreen>(basePath = "$firstBasePath/dlscreen"),
        )
    ) {
        // If the app receives the URI `demo://example1.org/dlscreen/Jane/`,
        // it matches the generated URI pattern (name is a required parameter and is given in the path),
        // and you can map it to the route type automatically
        val deeplink: DeepLinkScreen = backStackEntry.toRoute()
        val nameGenerated = deeplink.name
        
        // If the app receives a URI matching only a general pattern,
        // like `demo://example1.com/?name=Jane`
        // you need to parse the URI directly
        val nameGeneral = backStackEntry.arguments?.read { getStringOrNull("name") }
        
        // Composable content
    }
}
```

Web 应用中的深层链接略有不同。由于 Compose Multiplatform Web 版生成的是单页应用，因此必须将深层链接 URI 模式中的所有参数放在 URL 片段（`#` 字符之后）中，并确保所有参数都经过 URL 编码。

如果 URL 的片段符合 URI 模式规则，你仍然可以使用 `backStackEntry.toRoute()` 方法来解析这些参数。有关在 Web 应用中访问和解析 URL 的详细信息，以及浏览器中导航的相关细节，请参阅 [](compose-navigation-routing.md#support-for-browser-navigation-in-web-apps)。

```kotlin
composable<DeepLinkScreen>(
        deepLinks = listOf(
            // For the default Compose Multiplatform setup, localhost:8080
            // is the local dev endpoint that runs with the wasmJsBrowserDevelopmentRun Gradle task
            navDeepLink { uriPattern = "localhost:8080/#dlscreen%2F{name}" },
        )
    ) { ... }
```

> 和其他单页 Web 应用一样，也可以不使用 URL 片段。为此，需要配置 Web 服务器，将相应请求重定向到应用，并修改[导航路由与浏览器地址之间的默认映射](compose-navigation-routing.md#full-url-customization)。
>
{style="tip"}

## 处理接收到的深层链接 {id="handle-received-deep-links"}

在 Android 上，应用可以从触发深层链接的 `Intent` 中获取深层链接 URI。跨平台应用则需要一种通用方式来检测深层链接。

下面给出一个基本实现。

1. 在通用代码中定义一个单例对象，负责缓存 URI，并为传入的 URI 设置监听器。
2. 在必要时，使用平台专属的接口来处理从操作系统接收到的 URI。
3. 在主可组合项中设置监听器，以便检测新的深层链接。

### 声明带 URI 监听器的单例对象 {id="declare-a-singleton-with-a-uri-listener"}

在 `commonMain` 中将此单例对象声明为顶层对象。

```kotlin
object ExternalUriHandler {
    // Storage for when a URI arrives before the listener is set up
    private var cached: String? = null
    
    var listener: ((uri: String) -> Unit)? = null
        set(value) {
            field = value
            if (value != null) {
                // When a listener is set and `cached` is not empty,
                // immediately invoke the listener with the cached URI
                cached?.let { value.invoke(it) }
                cached = null
            }
        }

    // When a new URI arrives, cache it.
    // If the listener is already set, invoke it and clear the cache immediately.
    fun onNewUri(uri: String) {
        cached = uri
        listener?.let {
            it.invoke(uri)
            cached = null
        }
    }
}
```

### 在各平台上调用单例对象 {id="implement-platform-specific-calls-to-the-singleton"}

在桌面 JVM 和 iOS 上，都需要显式传递从系统获取的 URI。

在 `jvmMain/.../main.kt` 文件中，需要为每种操作系统解析命令行参数，并将获取到的 URI 传递给相应的单例对象：

```kotlin
// Import the singleton
import org.company.app.ExternalUriHandler

fun main() {
    if(System.getProperty("os.name").indexOf("Mac") > -1) {
        Desktop.getDesktop().setOpenURIHandler { uri ->
            ExternalUriHandler.onNewUri(uri.uri.toString())
        }
    }
    else {
        ExternalUriHandler.onNewUri(args.getOrNull(0).toString())
    }

    application {
         // ...
    }
}
```

对于 iOS 平台，在 Swift 代码中添加一个 `application()` 方法，用于处理传入的 URI 地址：

```swift
// Imports the KMP module to access the singleton
import SharedUI

func application(
    _ application: UIApplication,
    open uri: URL,
    options: [UIApplication.OpenURLOptionsKey: Any] = [:]
) -> Bool {
    // Sends the full URI on to the singleton
    ExternalUriHandler.shared.onNewUri(uri: uri.absoluteString)    
        return true
    }
```

> 有关在 Swift 中访问单例对象时的命名规则，请参见 [Kotlin/Native 文档](https://kotlinlang.org/docs/native-objc-interop.html#kotlin-singletons)。
> 
{style="tip"}

### 设置监听器 {id="set-up-the-listener"}

可以使用 `DisposableEffect(Unit)` 设置监听器，并在可组合项离开组合时移除监听器。例如，代码如下。

```kotlin
internal fun App(navController: NavHostController = rememberNavController()) = AppTheme {

    // The effect is produced only once, as `Unit` never changes
    DisposableEffect(Unit) {
        // Sets up the listener to call `NavController.navigate()`
        // for the composable that has a matching `navDeepLink` listed
        ExternalUriHandler.listener = { uri ->
            navController.navigate(NavUri(uri))
        }
        // Removes the listener when the composable is no longer active
        onDispose {
            ExternalUriHandler.listener = null
        }
    }

    // Reusing the example from earlier in this article
    NavHost(
        navController = navController,
        startDestination = FirstScreen
    ) {
        // ...

        composable<DeepLinkScreen>(
            deepLinks = listOf(
                navDeepLink { uriPattern = "$firstBasePath?name={name}" },
                navDeepLink { uriPattern = "demo://example2.com/name={name}" },
            )
        ) {
            // Composable content
        }
    }
}
```

## 结果 {id="result"}

现在可以串起整个流程。用户打开 `demo://` 形式的 URI 时，操作系统会将其与已注册的方案进行匹配。接下来的行为取决于应用的运行状态。
  * 如果处理深层链接的应用尚未启动，单例对象会接收并缓存 URI。主可组合函数启动时，会调用该单例对象，根据缓存的 URI 导航到相应的目的地。
  * 如果应用已经打开，监听器就已就绪。因此，单例对象一收到 URI，应用就会立即导航到相应的目的地。

## 下一步 {id="what-s-next"}

以下项目展示了 Compose Multiplatform 导航库的实际用法。

* 基础示例 [nav_cupcake 项目](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/nav_cupcake)改编自 Android Codelab [使用 Compose 在不同屏幕之间导航](https://developer.android.com/codelabs/basic-android-kotlin-compose-navigation#0)。
* 进阶示例是官方的 [KotlinConf](https://github.com/JetBrains/kotlinconf-app) 应用。
