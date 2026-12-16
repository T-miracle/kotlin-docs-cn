[//]: # (title: 原生界面：共享 REST API 请求逻辑)

<secondary-label ref="IntelliJ IDEA"/>
<secondary-label ref="Android Studio"/>

本教程介绍如何共享部分业务逻辑代码，同时用原生代码分别实现各平台的界面。如果想了解如何同时共享逻辑和界面，请参阅 [](compose-multiplatform-new-project.md)。

你将创建一个应用，通过 [Launch Library 2](https://lldev.thespacedevs.com/docs) REST API 获取最近一次成功的航天发射信息，并显示结果。iOS 和 Android 应用将共享网络通信和数据序列化代码。

从 Kotlin Multiplatform IDE 向导创建的项目开始，你将按以下步骤完成应用：

1. [配置通用依赖项和平台专属依赖项](#add-dependencies)
2. [设置 API 请求和用于存储响应的数据模型](#set-up-api-requests)
3. 在原生界面中使用并显示数据：
   * [更新 Android 界面](#update-native-android-ui)
   * [更新 iOS 界面](#update-native-ios-ui)。
     你可以尝试用两个不同的库将 Kotlin 协程集成到 Swift 代码中。

> 我们的 GitHub 仓库有两个分支，分别展示了采用不同 iOS 协程方案的完整项目：
> * [`main`](https://github.com/kotlin-hands-on/get-started-with-kmp/tree/main) 分支使用 KMP-NativeCoroutines 实现。
> * [`main-skie`](https://github.com/kotlin-hands-on/get-started-with-kmp/tree/main-skie) 分支使用 SKIE（一个 Kotlin 与 Swift 互操作库）实现。
>
{style="tip"}

## 创建项目 {id=create-a-project}

安装好 IDE 和 Kotlin Multiplatform IDE 插件后，按以下步骤新建一个 Kotlin Multiplatform 项目：

1. 在 IntelliJ IDEA 中，选择 **File** | **New** | **Project**。
2. 在左侧面板中选择 **Kotlin Multiplatform**。
3. 在 **New Project** 窗口中填写以下字段：

    * **Name**：GreetingKMP
    * **Project ID**（用作包名）：com.jetbrains.greetingkmp

4. 选择 **Android** 和 **iOS** 目标。
   对于 iOS，选择 **Do not share UI** 以保留原生界面。
5. 点击 **Create**。

   ![创建 Kotlin Multiplatform 项目](create-first-multiplatform-app.png){width=700}

首次导入需要几分钟。导入完成后，选择 **View | Tool Windows | Project Environment Preflight Checks**，确保所有预检项均显示为绿色。

## 查看项目结构 {id=examine-the-project-structure}

在 IntelliJ IDEA 中，展开 `GreetingKMP` 文件夹。

这个 Kotlin Multiplatform 项目包含以下模块：

* **androidApp** 是构建 Android 应用的 Kotlin 模块，使用 Gradle 作为构建系统。
  **androidApp** 模块依赖 **sharedLogic** 模块，并将其作为普通 Android 库使用。
* **iosApp** 是构建 iOS 应用的 Xcode 项目。
* **sharedLogic** 是多平台模块，包含 Android 和 iOS 应用共享的逻辑。
* **sharedUI** 模块包含使用 Compose Multiplatform 实现的界面代码。
  本项目中只有 Android 应用使用 **sharedUI**，但你随时可以根据需要将它扩展到其他目标。在 Android 上，[Compose Multiplatform 调用会直接转换为 Jetpack Compose 调用](compose-multiplatform-jetpack-libraries.md)，因此采用这种配置不会引入额外开销。

除 **iosApp** 外，所有模块都使用 Gradle 作为构建系统。**iosApp** 模块由 Xcode 构建，Xcode 会调用 Kotlin 的 Gradle 构建，从 **sharedLogic** 模块生成 iOS 框架。这就是 Kotlin Multiplatform 中的 _iOS 直接集成_。

> 要进一步了解如何为 iOS 构建 Kotlin 代码，请参阅 [](multiplatform-ios-integration-overview.md)。
> 
{style="tip"}

## 添加依赖项 {id=add-dependencies}

项目需要以下多平台库：

* [`kotlinx-datetime`](https://github.com/Kotlin/kotlinx-datetime)，用于处理时间戳并设置其显示格式。
* [Ktor](https://ktor.io/)，用于通过 HTTP 发送和接收数据的框架。
* [`kotlinx.coroutines`](https://github.com/Kotlin/kotlinx.coroutines)，用于通过协程流异步处理网络调用。
* [`kotlinx.serialization`](https://github.com/Kotlin/kotlinx.serialization)，用于将 API 返回的 JSON 响应反序列化为 Kotlin 对象。

所有平台专属代码均封装在这些库对应平台的制品中，因此你无需自行实现平台专属调用。

iOS 原生界面还需要一个额外的库来桥接 Swift 和 Kotlin 的异步代码。等通用 API 准备就绪后，我们会在 [](#update-native-ios-ui) 一节中介绍如何配置这个库。

### 更新 Gradle 版本目录 {id=update-the-gradle-version-catalog}

将以下条目添加到 `gradle/libs.versions.toml` 中，然后同步 Gradle 文件，以便在构建配置代码中使用这些引用：

```toml
[versions]
# ...
kotlinx-coroutines = "%coroutinesVersion%"
kotlinx-datetime = "%dateTimeVersion%"
ktor = "%ktorVersion%"

[libraries]
# ...
kotlinx-coroutines = { module = "org.jetbrains.kotlinx:kotlinx-coroutines-core", version.ref = "kotlinx-coroutines" }
kotlinx-datetime = { module = "org.jetbrains.kotlinx:kotlinx-datetime", version.ref = "kotlinx-datetime" }
ktor-client-core = { module = "io.ktor:ktor-client-core", version.ref = "ktor" }
ktor-client-content-negotiation = { module = "io.ktor:ktor-client-content-negotiation", version.ref = "ktor" }
ktor-serialization-kotlinx-json = { module = "io.ktor:ktor-serialization-kotlinx-json", version.ref = "ktor" }
ktor-client-darwin = { module = "io.ktor:ktor-client-darwin", version.ref = "ktor" }
ktor-client-android = { module = "io.ktor:ktor-client-android", version.ref = "ktor" }

[plugins]
# ...
kotlinSerialization = { id = "org.jetbrains.kotlin.plugin.serialization", version.ref = "kotlin" }
```

### 将依赖项添加到相应的源码集 {id=add-dependencies-to-corresponding-source-sets}

在 `sharedLogic/build.gradle.kts` 文件中，将这些库的引用添加到相应的源码集：

```kotlin
plugins {
    // ...
    alias(libs.plugins.kotlinSerialization)
}

kotlin {
    sourceSets {
        commonMain.dependencies {
            // ...
            // The Kotlin Multiplatform Gradle plugin adds
            // platform-specific artifacts for coroutines and datetime
            // automatically
            implementation(libs.kotlinx.coroutines)
            implementation(libs.kotlinx.datetime)
            // Main Ktor dependency
            implementation(libs.ktor.client.core)
            // Dependencies that allow Ktor to use serialization
            // with a specific format
            implementation(libs.ktor.client.content.negotiation)
            implementation(libs.ktor.serialization.kotlinx.json)
        }
        androidMain.dependencies {
            // Provides the Android engine for Ktor
            implementation(libs.ktor.client.android)
        }
        iosMain.dependencies {
            // Provides the Darwin engine for Ktor
            implementation(libs.ktor.client.darwin)
        }
    }
}
```

连按两次 **Shift**，找到并执行 **Sync Project with Gradle Files** 命令，同步 Gradle 文件。

> 有关如何管理多平台依赖项的更多信息，
> 请参阅 [](multiplatform-add-dependencies.md)。
>
{style="tip"}

## 设置 API 请求 {id=set-up-api-requests}

你将使用 [Launch Library API](https://lldev.thespacedevs.com/docs) 获取数据，具体来说，就是从 **/2.3.0/launches** 端点获取发射记录列表。

### 创建数据模型 {id=create-a-data-model}

在 `sharedLogic/src/commonMain/.../greetingkmp` 目录中新建 `RocketLaunch.kt` 文件，添加一个数据类，用于存储从 Launch Library API 获取的数据：

```kotlin
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

// @Serializable directs the kotlinx.serialization plugin
// to automatically generate a default serializer for the class
@Serializable
data class RocketLaunch(
    // @SerialName redefines field names, making property names
    // more readable in serialized format
    @SerialName("id")
    val id: String,
    @SerialName("name")
    val missionName: String,
    @SerialName("net")
    val launchDateUTC: String,
    @SerialName("status")
    val status: LaunchStatus,
)

@Serializable
data class LaunchStatus(
    @SerialName("id")
    val id: Int,
    @SerialName("name")
    val name: String,
)

@Serializable
data class LaunchListResponse(
    @SerialName("results")
    val results: List<RocketLaunch>,
)
```

### 接入 HTTP 客户端 {id=connect-http-client}

1. 在 `sharedLogic/src/commonMain/.../greetingkmp` 目录中新建 `RocketComponent` 类。
2. 添加 `httpClient` 属性，用它发起 HTTP GET 请求，并根据请求结果构建最终的字符串：

    ```kotlin
    import io.ktor.client.HttpClient
    import io.ktor.client.call.body
    import io.ktor.client.plugins.contentnegotiation.ContentNegotiation
    import io.ktor.client.request.get
    import io.ktor.serialization.kotlinx.json.json
    import kotlinx.datetime.TimeZone
    import kotlinx.datetime.toLocalDateTime
    import kotlinx.serialization.json.Json
    import kotlin.time.Instant
    
    class RocketComponent {
        private val httpClient = HttpClient {
            // ContentNegotiation Ktor plugin and the JSON serializer
            // deserialize the result of the GET request
            install(ContentNegotiation) {
                json(Json {
                    // Produces more readable JSON
                    prettyPrint = true
                    // Allows non-standard JSON input,
                    // such as unquoted keys and string values
                    isLenient = true
                    // Ignores keys that haven't been declared in the model
                    ignoreUnknownKeys = true
                })
            }
        }

        // Returns the date string for the latest successful launch.
        // Marked as suspending because it calls
        // the suspending httpClient.get() function
        private suspend fun getDateOfLastSuccessfulLaunch(): String {
            // Asynchronously retrieves information about rocket launches
            val response: LaunchListResponse =
                httpClient.get("https://lldev.thespacedevs.com/2.3.0/launches/previous/?mode=list&limit=10&format=json").body()
            // Gets the latest successful launch.
            // In the response, launches are sorted from newest to oldest,
            // and successful launches are marked with 'status.id' 3
            val lastSuccessLaunch = response.results.first { it.status.id == 3 }
            // Converts the launch timestamp to local time
            val date = Instant.parse(lastSuccessLaunch.launchDateUTC)
                .toLocalDateTime(TimeZone.currentSystemDefault())

            // Date is displayed in the "MMMM D, YYYY" format,
            // for example, "JULY 15, 2026"
            return "${date.month} ${date.day}, ${date.year}"
        }

        // Builds the final string for the UI using
        // the suspending getDateOfLastSuccessfulLaunch() function
        suspend fun launchPhrase(): String =
            try {
                "The last successful launch was on ${getDateOfLastSuccessfulLaunch()} 🚀"
            } catch (e: Exception) {
                println("Exception during getting the date of the last successful launch $e")
                "Error occurred"
            }
    }
    ```

   挂起函数只能在协程或其他挂起函数中调用。例如，`httpClient.get()` 是一个挂起函数，因为它需要在不阻塞线程的情况下通过网络异步获取数据。由于 `getDateOfLastSuccessfulLaunch()` 函数调用了 `httpClient.get()`，因此也要用 `suspend` 关键字标记。

### 创建协程流 {id=create-a-coroutine-flow}

如果需要生成一系列值，可以使用[流](https://kotlinlang.org/docs/flow.html)。普通的挂起函数调用只返回一个值，而流可以在每个值生成时将其依次发出。

1. 打开 `sharedLogic/src/commonMain/kotlin` 目录中的 `Greeting.kt` 文件。
2. 为了方便处理网络请求，修改 `Greeting` 类的 `greet()` 函数，让它返回一个字符串流（`Flow`）。
   在 `Flow` 中，通过 `RocketComponent` 属性获取发射日期，再将该日期发出：

    ```kotlin
    import kotlinx.coroutines.delay
    import kotlinx.coroutines.flow.Flow
    import kotlinx.coroutines.flow.flow
    import kotlin.random.Random
    import kotlin.time.Duration.Companion.seconds
    
    class Greeting {
        private val platform = getPlatform()
   
        // Stores the last successful launch date
        private val rocketComponent = RocketComponent()
        // Builds and asynchronously emits greeting strings one by one
        fun greet(): Flow<String> = flow {
            emit(if (Random.nextBoolean()) "Hi!" else "Hello!")
            delay(1.seconds)
            emit("Guess what this is! > ${platform.name.reversed()}")
            emit(rocketComponent.launchPhrase())
        }
    }
    ```

    这里使用 [`flow()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/flow.html) 构建器函数创建 `Flow`，该函数将一个可挂起的代码块包装为流。

`greet()` 函数现在返回 `Flow<String>`，而非单个 `String`。接下来，你将在原生界面代码中导入 `Greeting` 类，并收集 `greet()` 函数发出的字符串。

请按照接下来几节的说明，对原生界面做相应修改。

## 更新 Android 原生界面 {id=update-native-android-ui}

由于共享模块和 Android 应用都是用 Kotlin 编写的，因此在 Android 上使用共享代码非常简单。

### 引入视图模型 {id=introduce-a-view-model}

在 Android 开发中，通常会使用视图模型在 [Android Activity](https://developer.android.com/guide/components/activities/intro-activities) 的整个生命周期内管理界面相关数据。随着应用逐渐复杂，引入视图模型也会有所帮助。视图模型将存储从 Launch Library API 接收的数据，并将其提供给界面。

在 `sharedUI/src/commonMain/.../greetingkmp` 目录中新建 `MainViewModel` 类，让它继承 AndroidX 多平台库中的 [`ViewModel`](https://developer.android.com/reference/kotlin/androidx/lifecycle/ViewModel)，以便利用 Android 的生命周期机制和配置跟踪功能：

```kotlin
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch

class MainViewModel: ViewModel() {
    // StateFlow is a flow that holds a single current state value
    val greetingList: StateFlow<List<String>>
        // The explicit backing field is read-only outside the class
        // and mutable internally
        field = MutableStateFlow<List<String>>(listOf())

    // Collects all strings emitted by a Greeting().greet() call
    init {
        // Starts collection in a coroutine owned by this ViewModel.
        // It remains active while the ViewModel is retained and is
        // cancelled automatically when the ViewModel is cleared.
        viewModelScope.launch {
            // Appends each new phrase to greetingList
            Greeting().greet().collect { phrase ->
                greetingList.update { list -> list + phrase }
            }
        }
    }
}
```

### 使用视图模型的流 {id=use-the-view-model-s-flow}

在 `sharedUI/src/commonMain/.../greetingkmp` 中打开 `App.kt` 文件，替换之前的实现，改用刚刚实现的视图模型。

每当流发出新值时，组合都会更新，逐条显示问候语：

```kotlin
import androidx.lifecycle.compose.collectAsStateWithLifecycle
import androidx.compose.runtime.getValue
import androidx.lifecycle.viewmodel.compose.viewModel
import androidx.compose.material3.HorizontalDivider
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.ui.unit.dp

@Composable
@Preview
fun App(mainViewModel: MainViewModel = viewModel()) {
    MaterialTheme {
        // Collects the value of greetingList from the ViewModel's flow
        // and represents it as a composable state in a lifecycle-aware manner
        val greetings by mainViewModel.greetingList.collectAsStateWithLifecycle()

        // Presents greeting phrases as a column, separated by dividers
        Column(
            modifier = Modifier
                .safeContentPadding()
                .fillMaxSize(),
            verticalArrangement = Arrangement.spacedBy(8.dp),
        ) {
            greetings.forEach { greeting ->
                Text(greeting)
                HorizontalDivider()
            }
        }
    }
}
```

### 添加互联网访问权限 {id=add-internet-access-permission}

为了让 Android 应用可以访问互联网，请在 `androidApp/src/main/AndroidManifest.xml` 文件中添加以下权限：

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET"/>
    <!-- The rest of the manifest -->
</manifest>
```

### 运行应用 {id=run-the-app}

执行 **androidApp** 运行配置，查看最终效果。

> 有关如何创建模拟器或在实体设备上运行应用的详细信息，请参阅 [](build-and-run-kmp.md)。
>
{style="note"}

![Android 端的最终效果](multiplatform-mobile-upgrade-android.png){width=350}

## 更新 iOS 原生界面 {id=update-native-ios-ui}

在项目的 iOS 部分，你将和开发 Android 应用时一样，使用视图模型模式将界面连接到 `sharedLogic` 模块。`ContentView.swift` 文件中已有 `import SharedLogic` 声明，用于导入该模块。

iOS 应用的代码位于 `iosApp/iosApp` 目录中。`ContentView.swift` 包含大部分逻辑，`iOSApp.swift` 则包含应用的入口点。

### 引入 `ViewModel` {id=introduce-a-viewmodel}

在 `iosApp/ContentView.swift` 文件中，为 `ContentView` 创建一个 `ViewModel` 类，负责为视图准备和管理数据。将整个文件替换为以下代码：

```swift
import SwiftUI
import SharedLogic

struct ContentView: View {
    // Subscribes the view to the view model
    // that is declared below as ObservableObject
    @ObservedObject private(set) var viewModel: ViewModel

    var body: some View {
        ListView(phrases: viewModel.greetings)
            // Calls the startObserving() function
            // with the .task modifier to support concurrency
            .task { await self.viewModel.startObserving() }
    }
}

// ViewModel is declared as an extension to ContentView,
// as they are closely connected
extension ContentView {
    @MainActor
    class ViewModel: ObservableObject {
        // This property is intended to hold the greeting phrases
        // emitted by the ViewModel's flow
        @Published var greetings: [String] = []
        
        func startObserving() {
            // The implementation depends
            // on the chosen iOS coroutine library (see below)
        }
    }
}

struct ListView: View {
    let phrases: Array<String>

    var body: some View {
        List(phrases, id: \.self) {
            Text($0)
        }
    }
}
```

SwiftUI 会将视图模型（`ContentView.ViewModel`）与视图（`ContentView`）关联起来：

* `ContentView.ViewModel` 类声明为 `ObservableObject`，因此可以发出变更通知。
  `ContentView` 中 `viewModel` 属性的 `@ObservedObject` 包装器让视图订阅这些变更通知。
* `greetings` 属性带有 `@Published` 包装器，该属性发生变化时会触发
  SwiftUI 更新 `ContentView`。

现在，你需要选用一个支持在 Swift 中使用 Kotlin 流的 KMP 库来实现 `startObserving()` 函数。

### 选择用于在 Swift 中消费 Kotlin 流的库 {id=choose-a-library-for-consuming-kotlin-flows-in-swift}

在本教程中，你可以使用 [SKIE](https://skie.touchlab.co/) 或 [KMP-NativeCoroutines](https://github.com/rickclephas/KMP-NativeCoroutines) 库在 iOS 上处理流。这两个开源方案都支持流的取消操作和泛型，而 Kotlin/Native 编译器目前尚未默认提供这些功能：

* KMP-NativeCoroutines 库会生成必要的包装代码，让你可以在 iOS 中调用挂起函数并消费流。
  KMP-NativeCoroutines 支持 Swift 的 `async`/`await` 功能，也支持 Combine 和 RxSwift。使用 KMP-NativeCoroutines 时，需要在 iOS 项目中添加 SwiftPM 或 CocoaPods 依赖项。
* SKIE 库会增强 Kotlin 编译器生成的 Objective-C API，将流转换为与 Swift 的
  `AsyncSequence` 等效的形式。SKIE 直接支持 Swift 的 `async`/`await`，没有线程限制，还支持自动双向取消（使用 Combine 和 RxSwift 需要适配器）。SKIE 还提供其他功能，让 Kotlin 生成的 API 更符合 Swift 的使用习惯，例如将多种 Kotlin 类型桥接到对应的 Swift 类型。使用 SKIE 无需在 iOS 项目中添加额外的依赖项。

  > 最新版 SKIE 可能尚不支持最新的 Kotlin 稳定版。
  > 请查阅[最新版本的变更日志](https://skie.touchlab.co/category/changelog)，
  > 确定需要降级到哪个 Kotlin 版本。

### 方案一：配置 KMP-NativeCoroutines {id=option-1-configure-kmp-nativecoroutines initial-collapse-state="collapsed" collapsible="true"}

更新构建脚本，添加 KMP-NativeCoroutines 依赖项：

1. 在 Gradle [版本目录](https://docs.gradle.org/current/userguide/version_catalogs.html)中添加 KMP-NativeCoroutines 版本和插件引用：

    ```toml
    [versions]
    kmpNativeCoroutines = "%kmpncVersion%"
    
    [plugins]
    kmpNativeCoroutines = { id = "com.rickclephas.kmp.nativecoroutines", version.ref = "kmpNativeCoroutines" }
    ```

2. 在项目根目录的 `build.gradle.kts` 文件（**不是** `sharedLogic/build.gradle.kts` 文件）中，
   将 KMP-NativeCoroutines 插件添加到 `plugins {}` 块：

    ```kotlin
    plugins {
        // ...
        alias(libs.plugins.kmpNativeCoroutines) apply false
    }
    ```

3. 在 `sharedLogic/build.gradle.kts` 文件中，将 KMP-NativeCoroutines 插件添加到 `plugins {}` 块：

    ```kotlin
    plugins {
        // ...
        alias(libs.plugins.kmpNativeCoroutines)
    }
    ```

4. 在同一个 `sharedLogic/build.gradle.kts` 文件中，选择加入实验性的 `@ObjCName` 注解：

    ```kotlin
    kotlin {
        // ...
        sourceSets {
            all {
                languageSettings {
                    optIn("kotlin.experimental.ExperimentalObjCName")
                }
            }
            // ...
        }
    }
    ```

5. 连按两次 **Shift**，找到并执行 **Sync Project with Gradle Files** 命令。

#### 使用 KMP-NativeCoroutines 标记流 {id=mark-the-flow-with-kmp-nativecoroutines}

1. 打开 `sharedLogic/src/commonMain/kotlin` 目录中的 `Greeting.kt` 文件。
2. 为 `greet()` 函数添加 `@NativeCoroutines` 注解。
   这样，插件就会生成相应的代码，以便在 iOS 上正确处理流：

   ```kotlin
    import com.rickclephas.kmp.nativecoroutines.NativeCoroutines
    
    class Greeting {
        // ...
       
        @NativeCoroutines
        fun greet(): Flow<String> = flow {
            // ...
        }
    }
    ```

#### 在 Xcode 中使用 SwiftPM 导入库 {id=import-the-library-using-swiftpm-in-xcode}

安装 KMP-NativeCoroutines Swift 包中使用 `async/await` 机制所需的组件：

1. 选择 **File | Open Project in Xcode**。
2. 在 Xcode 左侧菜单中，右键点击 `iosApp` 项目，选择 **Add Package Dependencies**。
3. 在搜索栏中输入包名：

     ```none
    https://github.com/rickclephas/KMP-NativeCoroutines.git
    ```

   ![导入 KMP-NativeCoroutines](multiplatform-import-kmp-nativecoroutines.png){width=700}

4. 在 **Dependency Rule** 下拉菜单中选择 **Exact Version**，并在旁边的字段中输入版本号 `%kmpncVersion%`。
5. 点击 **Add Package** 按钮。Xcode 会从 GitHub 获取该包，然后打开另一个窗口，让你选择包中的产品。
6. 如图所示，将 **KMPNativeCoroutinesAsync** 和 **KMPNativeCoroutinesCore** 添加到应用中，然后点击 **Add Package**：

   ![添加 KMP-NativeCoroutines 包](multiplatform-add-package.png){width=500}
7. 返回 IntelliJ IDEA，选择 **Tools | Swift Package Manager | Resolve Dependencies**。
   这会创建一个 `Package.resolved` 锁定文件，供 Kotlin Multiplatform 构建任务使用。你可以将它提交到仓库，确保 Swift 包版本一致。  

#### 使用 KMP-NativeCoroutines 库消费流 {id=consume-the-flow-using-the-kmp-nativecoroutines-library}

1. 在 `iosApp/ContentView.swift` 中，修改 `startObserving()` 函数，使用 KMP-NativeCoroutines
   提供的 `asyncSequence()` 函数消费流：

    ```swift
    func startObserving() async {
        do {
            // Consumes the flow emitted by Greeting().greet() from Kotlin
            let sequence = asyncSequence(for: Greeting().greet())
            for try await phrase in sequence {
                self.greetings.append(phrase)
            }
        } catch {
            print("Failed with error: \(error)")
        }
    }
    ```

   这里结合使用循环和 `await` 机制来遍历流，每当流发出一个值时就更新 `greetings` 属性。

2. 确保 `ViewModel` 带有 `@MainActor` 注解：

    ```Swift
    // ...
    import KMPNativeCoroutinesAsync
    import KMPNativeCoroutinesCore
    
    // ...
    extension ContentView {
        // Ensures that all asynchronous operations within `ViewModel`
        // run within the main UI context of the app.
        // This avoids updates to the `@Published` property
        // that are not reflected in the UI.
        @MainActor
        class ViewModel: ObservableObject {
            @Published var greetings: [String] = []
    
            func startObserving() async {
                do {
                    let sequence = asyncSequence(for: Greeting().greet())
                    for try await phrase in sequence {
                        self.greetings.append(phrase)
                    }
                } catch {
                    print("Failed with error: \(error)")
                }
            }
        }
    }
    ```

此处的 `@MainActor` 可能会引发引用无法解析的错误，直到你构建项目后才会消失。构建会使 Kotlin 符号（尤其是 `greet()`）与 iOS 项目依赖项保持同步。

> 如果遇到构建错误，请确认 Kotlin 与 KMP-NativeCoroutines 的版本兼容。
> Gradle 插件和 Swift 包的版本都应根据
> [兼容性矩阵](https://github.com/rickclephas/KMP-NativeCoroutines#compatibility)设置。
>
{style="warning"}

### 方案二：配置 SKIE {id=option-2-configure-skie initial-collapse-state="collapsed" collapsible="true"}

要配置该库，请将 SKIE 的版本和插件引用添加到 Gradle 版本目录：

```toml
[versions]
skie = "%skieVersion%"

[plugins]
skie = { id = "co.touchlab.skie", version.ref = "skie" }
```

> SKIE 可能尚不支持最新的 Kotlin 稳定版。
> 如果 Kotlin 版本过新，Gradle 会在同步时提示你，
> 并列出可以安全降级到的版本。
> 
{style="note"}

然后将 SKIE 添加到 `sharedLogic/build.gradle.kts` 文件的插件列表中：

```kotlin
plugins {
    //...
    alias(libs.plugins.skie)
}
```

连按两次 **Shift**，找到并执行 **Sync Project with Gradle Files** 命令。

#### 使用 SKIE 消费流 {id=consume-the-flow-using-skie}

你将结合使用循环和 `await` 机制来遍历 `Greeting().greet()` 返回的流，每当流发出一个值时就更新 `greetings` 属性。

确保 `ViewModel` 带有 `@MainActor` 注解。该注解可确保 `ViewModel` 中的所有异步操作都在主线程上运行，以满足 Kotlin/Native 的要求：

```Swift
// ...
extension ContentView {
    @MainActor
    class ViewModel: ObservableObject {
        @Published var greetings: [String] = []

        func startObserving() async {
            for await phrase in Greeting().greet() {
                self.greetings.append(phrase)
            }
        }
    }
}
```

### 使用 ViewModel 并运行 iOS 应用 {id=consume-the-viewmodel-and-run-the-ios-app}

在 `iosApp/iOSApp.swift` 中，更新应用的入口点：

```swift
import SwiftUI

@main
struct iOSApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView(viewModel: ContentView.ViewModel())
        }
    }
}
```

在 IntelliJ IDEA 中执行 **iosApp** 运行配置，确认应用逻辑已同步。

> 有关如何创建模拟器或在实体设备上运行应用的详细信息，请参阅 [](build-and-run-kmp.md)。
>
{style="note"}

![最终效果](multiplatform-mobile-upgrade-ios.png){width=350}

## 完成后的项目 {id=final-state-of-the-project}

我们的 GitHub 仓库有两个分支，分别展示了采用不同协程方案的完整项目：
* [`main`](https://github.com/kotlin-hands-on/get-started-with-kmp/tree/main) 分支使用 KMP-NativeCoroutines 实现。
* [`main-skie`](https://github.com/kotlin-hands-on/get-started-with-kmp/tree/main-skie) 分支使用 SKIE 实现。

## 常见问题及解决方法 {id=possible-issues-and-solutions}

### Xcode 在调用共享框架的代码中报错 {id=xcode-reports-errors-in-the-code-calling-the-shared-framework}

如果你使用 Xcode，Xcode 项目可能仍在使用旧版框架。请返回 IntelliJ IDEA 或 Android Studio，重新构建项目或启动 iOS 运行配置。

### Xcode 在导入共享框架时报错 {id=xcode-reports-an-error-when-importing-the-shared-framework}

如果你使用 Xcode，可能需要清除缓存的二进制文件。请尝试在主菜单中选择 **Product | Clean Build Folder** 来重置环境。

## 下一步 {id=what-s-next}

* 参阅[另一篇教程](compose-multiplatform-new-project.md)，了解如何同时共享界面代码。
* 要了解 Kotlin Multiplatform 支持的各种代码共享方式，
  请参阅 [](multiplatform-share-on-platforms.md)。
* 了解 [Kotlin Multiplatform 项目结构的设计原理](multiplatform-discover-project.md)。
* 有关如何管理多平台依赖项的更多信息，请参阅 [](multiplatform-add-dependencies.md)。
* 了解如何[将 Kotlin Multiplatform 项目与 iOS 应用集成](multiplatform-ios-integration-overview.md)。
* 跟随[网络通信和数据存储](multiplatform-ktor-sqldelight.md)教程创建更复杂的 KMP 应用。
* [浏览精选多平台示例项目列表](multiplatform-samples.md)。
* 探索[组合挂起函数](https://kotlinlang.org/docs/coroutines-basics.html)的不同方式。

## 获取帮助 {id=get-help}

* ![Slack](slack.svg){width=25}{type="joined"} **Kotlin Slack**：就 KMP 和 Compose Multiplatform 寻求帮助、参与讨论。
  [申请邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)并加入 [#multiplatform](https://kotlinlang.slack.com/archives/C3PQML5NU) 频道。
* **Kotlin 问题跟踪器**：[报告新问题](https://youtrack.jetbrains.com/newIssue?project=KT)。
