[//]: # (title: 导航与路由)

导航让用户可以在应用的不同界面之间切换，是图形界面应用的重要组成部分。Compose Multiplatform 采用了 [Jetpack Compose 的导航机制](https://developer.android.com/guide/navigation/design#frameworks)。

## 设置 {id="setup"}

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

## 示例项目 {id="sample-project"}

要了解 Compose Multiplatform 导航库的实际用法，请查看 [nav_cupcake 项目](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/nav_cupcake)。该项目改编自 Android Codelab [使用 Compose 在不同屏幕之间导航](https://developer.android.com/codelabs/basic-android-kotlin-compose-navigation#0)。更复杂的示例请参见官方的 [KotlinConf 应用](https://github.com/JetBrains/kotlinconf-app)。

与 Jetpack Compose 一样，实现导航需要以下步骤。
1. [列出路由](https://github.com/JetBrains/compose-multiplatform/blob/a6961385ccf0dee7b6d31e3f73d2c8ef91005f1a/examples/nav_cupcake/composeApp/src/commonMain/kotlin/org/jetbrains/nav_cupcake/CupcakeScreen.kt#L50)，确定要在导航图中包含哪些路由。每条路由都必须是定义路径的唯一字符串。
2. 在负责导航的主可组合函数中[创建 `NavHostController` 实例](https://github.com/JetBrains/compose-multiplatform/blob/a6961385ccf0dee7b6d31e3f73d2c8ef91005f1a/examples/nav_cupcake/composeApp/src/commonMain/kotlin/org/jetbrains/nav_cupcake/CupcakeScreen.kt#L89)。
3. 为应用[添加 `NavHost` 可组合项](https://github.com/JetBrains/compose-multiplatform/blob/a6961385ccf0dee7b6d31e3f73d2c8ef91005f1a/examples/nav_cupcake/composeApp/src/commonMain/kotlin/org/jetbrains/nav_cupcake/CupcakeScreen.kt#L109)。
    1. 从已定义的路由中选择起始目的地。
    2. 定义导航图。可以在创建 `NavHost` 时直接定义，也可以调用 `NavController.createGraph()` 以编程方式生成。

每个返回栈条目（导航图中的每条导航路由）都实现了 `LifecycleOwner` 接口。切换屏幕时，条目会在 `RESUMED` 和 `STARTED` 状态之间切换。`RESUMED` 也称为稳定状态，表示新屏幕已就绪并处于活动状态，导航至此完成。有关 Compose Multiplatform 中当前实现的详细信息，请参阅 [](compose-lifecycle.md)。

## 在 Web 应用中支持浏览器导航 {id="support-for-browser-navigation-in-web-apps"}
<primary-label ref="Experimental"/>

Compose Multiplatform Web 版完整支持 Navigation 库的通用 API，让应用能够处理浏览器导航操作。用户既能通过浏览器的**后退**和**前进**按钮浏览历史记录中的路由，也能通过地址栏查看当前位置并直接跳转到目的地。

要将 Web 应用与通用代码中的导航结构关联起来，请在 Kotlin/Wasm 代码中调用 `NavController.bindToBrowserNavigation()`。在 Kotlin/JS 中调用同一方法时，需要将它放在 `onWasmReady {}` 块中，确保 Wasm 应用已完成初始化，Skia 也已准备好渲染图形。以下是配置示例。

```kotlin
//commonMain source set
@Composable
fun App(
    onNavHostReady: suspend (NavController) -> Unit = {}
) {
    val navController = rememberNavController()
    NavHost(...) {
        //...
    }
    LaunchedEffect(navController) {
        onNavHostReady(navController)
    }
}

//wasmJsMain source set
@OptIn(ExperimentalComposeUiApi::class)
@ExperimentalBrowserHistoryApi
fun main() {
    val body = document.body ?: return
    ComposeViewport(body) {
        App(
          onNavHostReady = { it.bindToBrowserNavigation() }
        )
    }
}

//jsMain source set
@OptIn(ExperimentalComposeUiApi::class)
@ExperimentalBrowserHistoryApi
fun main() {
    onWasmReady {
        val body = document.body ?: return@onWasmReady
        ComposeViewport(body) {
            App(
                onNavHostReady = { it.bindToBrowserNavigation() }
            )
        }
    }
}
```

在调用 `navController.bindToBrowserNavigation()` 之后：
* 浏览器显示的网址会在 URL 片段（`#` 之后的部分）中反映当前路由。
* 应用会解析用户手动输入的网址，并将其转换为应用内的目的地。

使用类型安全的导航时，默认情况下，系统按照 [`kotlinx.serialization` 的默认规则](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serial-name/)将目的地及其参数转换为 URL 片段，格式为 `<app package>.<serializable type>/<argument1>/<argument2>`。例如，`example.org#org.example.app.StartScreen/123/Alice%2520Smith`。

### 自定义路由与 URL 之间的双向转换 {id="customize-translating-routes-into-urls-and-back"}

Compose Multiplatform Web 应用是单页应用，框架会通过更新地址栏来模拟常规网页导航。为了让 URL 更易读，并将实现细节与 URL 模式分离，可以显式指定屏幕名称，也可以为特定目的地路由自定义转换逻辑。

* 要提高 URL 的可读性，可以使用 `@SerialName` 注解为可序列化对象或类显式指定序列化名称。

    ```kotlin
    // Instead of using the app package and object name,
    // this route will be translated to the URL simply as "#start"
    @Serializable @SerialName("start") data object StartScreen
    ```
* 要自行构造每个 URL，可以使用可选的 `getBackStackEntryRoute` Lambda 表达式。

#### 完全自定义 URL {id="full-url-customization"}

要实现完全自定义的 URL 转换规则，可以按照以下步骤进行操作： 

1. 将可选的 `getBackStackEntryRoute` 回调传给 `navController.bindToBrowserNavigation()`，指定如何将路由转换为 URL 片段。
2. 如果需要，添加代码读取地址栏中的 URL 片段（例如用户点击或粘贴应用链接时），再将其转换为相应的路由并导航到目的地。

下面是一个简单的类型安全导航图，可与后面的 Web 示例代码配合使用。文件位于 `commonMain/kotlin/org.example.app/App.kt`。

```kotlin
// Serializable object and classes for route arguments in the navigation graph
@Serializable data object StartScreen
@Serializable data class Id(val id: Long)
@Serializable data class Patient(val name: String, val age: Long)

@Composable
internal fun App(
    onNavHostReady: suspend (NavController) -> Unit = {}
) = AppTheme {
    val navController = rememberNavController()
    NavHost(
        navController = navController,
        startDestination = StartScreen
    ) {
        composable<StartScreen> {
            Column(
                modifier = Modifier.fillMaxSize(),
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.Center
            ) {
                Text("Starting screen")
                // Button that opens the 'Id' screen with a suitable parameter
                Button(onClick = { navController.navigate(Id(222)) }) {
                    Text("Pass 222 as a parameter to the ID screen")
                }
                // Button that opens the 'Patient' screen with suitable parameters
                Button(onClick = { navController.navigate(Patient( "Jane Smith-Baker", 33)) }) {
                    Text("Pass 'Jane Smith-Baker' and 33 to the Person screen")
                }
            }
        }
        composable<Id> {...}
        composable<Patient> {...}
    }
    LaunchedEffect(navController) {
        onNavHostReady(navController)
    }
}
```
{default-state="collapsed" collapsible="true" collapsed-title="NavHost(navController = navController, startDestination = StartScreen)"}

在 `wasmJsMain/kotlin/main.kt` 文件中，调用 `.bindToBrowserNavigation()` 时传入以下 Lambda 表达式。

```kotlin
@OptIn(
    ExperimentalComposeUiApi::class,
    ExperimentalBrowserHistoryApi::class,
    ExperimentalSerializationApi::class
)
fun main() {
    val body = document.body ?: return
    ComposeViewport(body) {
        App(
            onNavHostReady = { navController ->
                navController.bindToBrowserNavigation() { entry ->
                    val route = entry.destination.route.orEmpty()
                    when {
                        // Identifies the route using its serial descriptor
                        route.startsWith(StartScreen.serializer().descriptor.serialName) -> {
                            // Sets the corresponding URL fragment to "#start"
                            // instead of "#org.example.app.StartScreen"
                            //
                            // This string must always start with the `#` character to keep
                            // the processing at the front end
                            "#start"
                        }
                        route.startsWith(Id.serializer().descriptor.serialName) -> {
                            // Accesses the route arguments
                            val args = entry.toRoute<Id>()

                            // Sets the corresponding URL fragment to "#find_id_222"
                            // instead of "#org.example.app.ID%2F222"
                            "#find_id_${args.id}"
                        }
                        route.startsWith(Patient.serializer().descriptor.serialName) -> {
                            val args = entry.toRoute<Patient>()
                            // Sets the corresponding URL fragment to "#patient_Jane%20Smith-Baker_33"
                            // instead of "#org.company.app.Patient%2FJane%2520Smith-Baker%2F33"
                            "#patient_${args.name}_${args.age}"
                        }
                        // Doesn't set a URL fragment for all other routes
                        else -> ""
                    }
                }
            }
        )
    }
}
```
<!--{default-state="collapsed" collapsible="true" collapsed-title="navController.bindToBrowserNavigation() { entry ->"}-->

> 确保所有路由字符串都以 `#` 开头，使数据正确写入 URL 片段。否则，用户复制并粘贴 URL 后，浏览器会尝试访问错误的端点，而不会将控制权交给应用。
> 
{style="note"}

如果采用自定义 URL 格式，还需要实现反向转换逻辑，将手动输入的 URL 匹配到目的地路由。此逻辑必须在调用 `navController.bindToBrowserNavigation()` 之前运行，确保导航系统正确识别浏览器的当前位置。

<tabs>
    <tab title="Kotlin/Wasm">
        <code-block lang="Kotlin">
        @OptIn(
            ExperimentalComposeUiApi::class,
            ExperimentalBrowserHistoryApi::class,
            ExperimentalSerializationApi::class
        )
        fun main() {
            val body = document.body ?: return
            ComposeViewport(body) {
                App(
                    onNavHostReady = { navController ->
                        // Accesses the fragment substring of the current URL
                        val initRoute = window.location.hash.substringAfter('#', "")
                        when {
                            // Identifies the corresponding route and navigates to it
                            initRoute.startsWith("start") -> {
                                navController.navigate(StartScreen)
                            }
                            initRoute.startsWith("find_id") -> {
                                // Parses the string to extract route parameters before navigating to it
                                val id = initRoute.substringAfter("find_id_").toLong()
                                navController.navigate(Id(id))
                            }
                            initRoute.startsWith("patient") -> {
                                val name = initRoute.substringAfter("patient_").substringBefore("_")
                                val id = initRoute.substringAfter("patient_").substringAfter("_").toLong()
                                navController.navigate(Patient(name, id))
                            }
                        }
                        navController.bindToBrowserNavigation() { ... }
                    }
                )
            }
        }
        </code-block>
    </tab>
    <tab title="Kotlin/JS">
        <code-block lang="kotlin">
        @OptIn(
            ExperimentalComposeUiApi::class,
            ExperimentalBrowserHistoryApi::class,
            ExperimentalSerializationApi::class
        )
        fun main() {
            onWasmReady {
                val body = document.body ?: return@onWasmReady
                ComposeViewport(body) {
                    App(
                        onNavHostReady = { navController ->
                            // Accesses the fragment substring of the current URL
                            val initRoute = window.location.hash.substringAfter('#', "")
                            when {
                                // Identifies the corresponding route and navigates to it
                                initRoute.startsWith("start") -> {
                                    navController.navigate(StartScreen)
                                }
                                initRoute.startsWith("find_id") -> {
                                    // Parses the string to extract route parameters before navigating to it
                                    val id = initRoute.substringAfter("find_id_").toLong()
                                    navController.navigate(Id(id))
                                }
                                initRoute.startsWith("patient") -> {
                                    val name = initRoute.substringAfter("patient_").substringBefore("_")
                                    val id = initRoute.substringAfter("patient_").substringAfter("_").toLong()
                                    navController.navigate(Patient(name, id))
                                }
                            }
                            navController.bindToBrowserNavigation() { ... }
                        }
                    )
                }
            }
        }
        </code-block>
    </tab>
</tabs>
