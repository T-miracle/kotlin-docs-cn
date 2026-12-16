[//]: # (title: 共享全部代码：时区选择器应用)

<secondary-label ref="IntelliJ IDEA"/>
<secondary-label ref="Android Studio"/>

本教程介绍如何在各平台之间尽可能多地共享代码。我们将在通用代码中用 Compose Multiplatform 实现界面，并使用多平台库实现应用功能。如果想了解如何只共享逻辑、保留原生界面，请参阅 [](multiplatform-upgrade-app.md)。

你将创建一款应用，用户可以选择一个国家，查看该国首都的当前时间。这款应用会在下拉菜单中加载并显示图片，还会采用典型的 Compose 布局，用到事件、样式、主题和修饰符。

从向导生成的项目开始，你将按以下步骤完成应用：

1. [实现基本的 Compose 界面布局](#implement-the-basic-layout)
2. [试用 Compose 热重载](#use-compose-hot-reload-to-quickly-iterate-on-the-ui)
3. [添加用于计算时间的多平台库依赖项](#add-the-kotlinx-datetime-dependency)
4. 整合应用的各项功能：
   * [支持用户输入](#support-user-input)
   * [添加并导入图片资源](#introduce-images)

由于几乎所有代码都能共享，你可以跟随本教程一次性为所有受支持的平台创建演示应用，也可以只选择自己感兴趣的平台。

> 你可以在我们的 [GitHub 仓库](https://github.com/kotlin-hands-on/get-started-with-cm/)中查看完成后的项目。
>
{style="tip"}
<!-- TODO the project will be a bit different, but can be synced later -->

## 创建项目 {id=create-a-project}

安装好 IDE 和 Kotlin Multiplatform IDE 插件后，按以下步骤新建一个 Compose Multiplatform 项目：

1. 在 IntelliJ IDEA 中，选择 **File | New | Project**。
2. 在左侧面板中选择 **Kotlin Multiplatform**。
3. 在 **New Project** 窗口中填写以下字段：

    * **Name**：ComposeDemo
    * **Project ID**（用作包名）：compose.project.demo

4. 选择 **Android**、**iOS**、**Desktop** 和 **Web** 目标。
   确保已为 iOS 和 Web 勾选 **Share UI**。
5. 填写完所有字段并选好目标后，点击 **Create**。

   ![创建 Compose Multiplatform 项目](create-compose-multiplatform-project.png){width=800}

首次导入需要几分钟。导入完成后，选择 **View | Tool Windows | Project Environment Preflight Checks**，确保所有环境预检均已通过。

## 实现基本布局 {id=implement-the-basic-layout}

生成的 Compose Multiplatform 项目包含各平台专属的应用模块和一个共享界面模块。每个应用模块都定义了一个入口点，用来调用共享的 `App()` 可组合函数。

> 要了解如何在不同平台上将共享界面代码接入系统入口点，
> 请参阅 [](compose-multiplatform-entry-points.md)。
>
{style="tip"}

在本教程中，你对通用界面代码所做的所有功能更改都会自动应用到各平台的应用中。不过，为了让各平台的配置正常工作，还需要做几处调整。

首先，在通用的 `App()` 可组合函数中实现基本布局：

1. 在 `shared/src/commonMain/kotlin` 下打开 `compose.project.demo/App.kt` 文件，
   将 `App()` 可组合函数替换为以下实现：

    ```kotlin
    // @Composable marks a composable function:
    // a function that emits UI elements in Compose
    @Composable
    @Preview
    fun App() {
        MaterialTheme {
            var timeAtLocation by remember { mutableStateOf("No location selected") }
   
            // Declares the UI as a column that holds
            // a text label above a button
            Column(
                // Basic layout improvements that make sure that the Column()
                // fills all available space without overlapping the system bars
                modifier = Modifier
                    .safeContentPadding()
                    .fillMaxSize(),
            ) {
                // Declares a Text() that observes the timeAtLocation state
                Text(timeAtLocation)
                // Declares a Button() that also observes the timeAtLocation state
                // but shows a hardcoded time for now
                Button(onClick = { timeAtLocation = "13:30" }) {
                    Text("Show Time At Location")
                }
            }
        }
    }
    ```
   
    > Compose 使用 `remember` API 管理状态。
    > 将状态对象放在 `remember()` 调用中，便可只创建一次该对象，
    > 并在后续组合中保留它。
    > 当状态值发生变化时，所有观察该状态的可组合函数都会重新执行，并重绘界面。
    > 这个过程称为_重组_。
    >
    > 如需深入了解，请参阅 Jetpack Compose 文档中的[管理状态](https://developer.android.com/develop/ui/compose/state)
    > 一节。  
   
2. 在 Android 和 iOS 上运行应用：

   ![在 Android 和 iOS 上运行新建的 Compose Multiplatform 应用](first-compose-project-on-android-ios-3.png){width=500}

   运行应用并点击按钮后，应用会显示代码中预设的固定时间 13:30。

3. 启动 **desktopApp [hot] 🔥** 运行配置，通过 [Compose 热重载](compose-hot-reload.md)
   在桌面端运行应用。应用能正常工作，但窗口与界面不太匹配：

   ![在桌面端运行新建的 Compose Multiplatform 应用](first-compose-project-on-desktop-3.png){width=400}

   借助 Compose 热重载，你无需重启整个应用就能解决这个问题。

### 使用 Compose 热重载快速迭代界面 {id=use-compose-hot-reload-to-quickly-iterate-on-the-ui}

无需重启应用，即可修正桌面端界面并验证效果：

1. 按如下方式更新 `desktopApp/src/` 目录中的 `main.kt` 文件：

    ```kotlin
    fun main() = application {
        // Sets the initial size and position
        // of the window on screen
        val state = rememberWindowState(
            size = DpSize(400.dp, 350.dp),
            position = WindowPosition(300.dp, 300.dp)
        )
        // Sets the title of the application window
        // and uses the window state initialized above
        Window(
            title = "Local Time App", 
            onCloseRequest = ::exitApplication, 
            state = state,
            // Makes sure that the window is always on top
            // to make debugging and UI iteration easier
            alwaysOnTop = true
        ) {
            App()
        }
    }
    ```

2. 按照 IDE 的提示导入缺少的符号。
   对于 `rememberWindowState()` 函数，请选择来自 `androidx.compose.ui.window` 的版本。

3. 保存修改过的文件（<shortcut>⌘ S</shortcut> / <shortcut>Ctrl+S</shortcut>），应用就会自动更新。
   此时，窗口应会随之调整：

   ![Compose 热重载](compose-hot-reload-resize.gif)

## 添加 `kotlinx-datetime` 依赖项 {id=add-the-kotlinx-datetime-dependency}

为了处理时区并计算时间，你将结合使用 [`kotlin.time`](https://kotlinlang.org/docs/time-measurement.html) 中的类和多平台库 [`kotlinx-datetime`](https://github.com/Kotlin/kotlinx-datetime)。

`kotlin.time` 是标准库的一部分，随时可用。`kotlinx-datetime` 则需要显式配置为依赖项。由于它是一个多平台库，而且你只会在通用代码中使用它，因此只需声明一次依赖项，[仅 Web 端需要额外配置](#add-the-kotlinx-datetime-dependency-for-the-web-app)。

按照[库仓库](https://github.com/Kotlin/kotlinx-datetime#gradle)中的说明操作：

1. 打开 `gradle/libs.versions.toml` 文件，将 `kotlinx-datetime` 依赖项添加到[版本目录](https://docs.gradle.org/current/userguide/version_catalogs.html)中：

    ```toml
    [versions]
    kotlinx-datetime = "%dateTimeVersion%"

    [libraries]
    kotlinx-datetime = { module = "org.jetbrains.kotlinx:kotlinx-datetime", version.ref = "kotlinx-datetime" }
    ```

2. 打开 `shared/build.gradle.kts` 文件，在 `commonMain` 源码集的配置中
   添加对该版本目录条目的引用：

    ```kotlin
    kotlin {
        // ... 
        sourceSets {
            commonMain.dependencies {
                // ...
                implementation(libs.kotlinx.datetime)
            } 
        }
    }
    ```

3. 连按两次 **Shift**，找到并执行 **Sync Project with Gradle Files** 命令。

现在，你可以在通用代码中使用 `kotlinx-datetime` 的 API 了。对于 Web 目标，还需要按照[下文](#add-the-kotlinx-datetime-dependency-for-the-web-app)的说明，绕过 JavaScript 和 Wasm/JS 对时区支持的限制。

> 如需了解管理多平台依赖项的一般方法，
> 请参阅 [](multiplatform-add-dependencies.md)。
>
{style="tip"}

### 为 Web 应用添加 `kotlinx-datetime` 依赖项 {id=add-the-kotlinx-datetime-dependency-for-the-web-app}

对于 Web 目标，时区支持还需要用到 [`js-joda`](https://js-joda.github.io/js-joda/) 这个 npm 包：

1. 在 `webApp/build.gradle.kts` 文件中添加对该包的引用：

    ```kotlin
    kotlin {
        // ...
        sourceSets {
            // ...
            webMain.dependencies {
                implementation(npm("@js-joda/timezone", "%js-joda-timezone%"))
            }
        }
    }
    
    ```

   将此依赖项添加到 `webMain` 源码集后，`wasmJs` 和 `js` 目标都可以使用该库。

2. 连按两次 **Shift**，找到并执行 **Sync Project with Gradle Files** 命令。

3. 在 **Terminal** 工具窗口中运行以下命令，将最新的依赖项版本写入 `yarn.lock` 文件：

    ```shell
    ./gradlew kotlinUpgradeYarnLock kotlinWasmUpgradeYarnLock
    ```

4. 在 `webApp/src/webMain/kotlin/.../main.kt` 文件中，使用 `@JsModule` 注解导入 `js-joda` 这个 npm 包。
   将 `main()` 函数替换为以下代码：

    ```kotlin
    import kotlin.js.ExperimentalWasmJsInterop
    import kotlin.js.JsModule

    @OptIn(ExperimentalWasmJsInterop::class)
    @JsModule("@js-joda/timezone")
    external object JsJodaTimeZoneModule
    
    private val jsJodaTz = JsJodaTimeZoneModule
    
    @OptIn(ExperimentalComposeUiApi::class)
    fun main() {
        ComposeViewport {
            App()
        }
    }
    ```
   {initial-collapse-state="collapsed" collapsible="true" collapsed-title='@JsModule("@js-joda/timezone")'}

> 将项目提交到版本控制系统时，请一并提交在 `kotlin-js-store` 目录中生成的 `yarn.lock` 文件。
> 保持 `yarn.lock` 同步可以确保所有构建该项目的人都使用相同版本的 JavaScript 依赖项。
>
{style="note"}

## 支持用户输入 {id=support-user-input}

为了简化示例，我们不实现指定和验证时区的复杂逻辑。应用会提供几个国家供用户选择，并显示所选国家首都的当前时间：

1. 在 `shared/src/commonMain/kotlin` 下打开 `compose.project.demo/App.kt` 文件，
   在 `App()` 可组合函数上方添加一个用于保存国家信息的数据类：

    ```kotlin
    // Simplified representation of time zones for this example 
    data class Country(val name: String, val zone: TimeZone)
    
    // Hard-codes the list of supported countries
    // with specific associated time zones
    fun defaultCountries() = listOf(
        Country("Japan", TimeZone.of("Asia/Tokyo")),
        Country("France", TimeZone.of("Europe/Paris")),
        Country("Mexico", TimeZone.of("America/Mexico_City")),
        Country("Indonesia", TimeZone.of("Asia/Jakarta")),
        Country("Egypt", TimeZone.of("Africa/Cairo")),
    )
    ```

2. 在同一个 `App.kt` 文件中添加 `currentTimeAt()` 函数，计算指定时区的当地时间。
   为了以 `HH:MM:SS` 的形式显示时间，该函数使用 `kotlinx-datetime` 的[格式构建器](https://github.com/Kotlin/kotlinx-datetime#working-with-other-string-formats)定义格式，将时、分、秒分别用前导零补足两位：

    ```kotlin
    // Takes a TimeZone parameter to calculate time
    fun currentTimeAt(location: String, zone: TimeZone): String {
        // Describes the time format: hours, minutes, and seconds,
        // each zero-padded to two digits and separated by colons
        val timeFormat = LocalTime.Format {
            hour()
            char(':')
            minute()
            char(':')
            second()
        }

        val time = Clock.System.now()
        val localTime = time.toLocalDateTime(zone).time

        return "The time in $location is ${localTime.format(timeFormat)}"
    }
    ```

3. 更新 `App()` 可组合函数，使用刚才添加的功能。
   用下拉菜单显示国家列表，并将固定时间改为实时计算的结果。将整个 `App()` 函数替换为以下代码：

    ```kotlin
    // Now requires a list of countries to display in the dropdown menu
    @Composable
    @Preview
    fun App(countries: List<Country> = defaultCountries()) {
      MaterialTheme {
          var showCountries by remember { mutableStateOf(false) }
          var timeAtLocation by remember { mutableStateOf("No location selected") }
    
    
          // Composables receive .padding() modifiers to add some space
          // between controls and around them
          Column(
              modifier = Modifier
                  .padding(20.dp)
                  .safeContentPadding()
                  .fillMaxSize(),
          ) {
              Text(
                  timeAtLocation,
                  style = TextStyle(fontSize = 20.sp),
                  textAlign = TextAlign.Center,
                  modifier = Modifier.fillMaxWidth().align(Alignment.CenterHorizontally),
              )
              Row(modifier = Modifier.padding(start = 20.dp, top = 10.dp)) {
                  DropdownMenu(
                      // Uses a remembered value to control
                      // the visibility of the dropdown menu
                      expanded = showCountries,
                      onDismissRequest = { showCountries = false }
                  ) {
                      // Creates a dropdown menu item for each country
                      countries.forEach { (name, zone) ->
                          DropdownMenuItem(
                              text = { Text(name) },
                              onClick = {
                                  timeAtLocation = currentTimeAt(name, zone)
                                  showCountries = false
                              }
                          )
                      }
                  }
              }
    
              Button(modifier = Modifier.padding(start = 20.dp, top = 10.dp),
                  onClick = { showCountries = !showCountries }) {
                  Text("Select Location")
              }
          }
      }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="countries.forEach { (name, zone) ->"}
   
4. 按照 IDE 的提示导入缺少的符号：
   * 导入 `Row()` 时，选择带 `@Composable` 注解的版本。
   * 导入 `Clock` 时，选择来自 `kotlin.time` 包的版本。

运行应用，查看重新设计的界面：

<tabs>
    <tab id="mobile-country-list" title="Android 和 iOS">
        <img src="first-compose-project-on-android-ios-7.png" alt="Android 和 iOS 版 Compose Multiplatform 应用中的国家列表" width="500"/>
    </tab>
    <tab id="desktop-country-list" title="桌面端">
        <img src="first-compose-project-on-desktop-8.png" alt="桌面版 Compose Multiplatform 应用中的国家列表" width="350"/>
    </tab>
   <tab id="web-country-list" title="Web">
        <img src="first-compose-project-on-web-6.png" alt="Web 版 Compose Multiplatform 应用中的国家列表" width="500"/>
    </tab>
</tabs>

> 有关如何创建模拟器或在实体设备上运行应用的详细信息，请参阅 [](build-and-run-kmp.md)。
>
{style="note"}

## 添加图片 {id=introduce-images}

为了让用户更容易辨认各个国家，请在下拉菜单中的国家名称旁添加国旗图片。

先将图片放到正确的目录中，再添加加载和显示图片的代码：

1. 从 [Flag CDN](https://flagcdn.com/) 下载与你之前创建的国家列表
   对应的国旗图片。本例中需要下载[日本](https://flagcdn.com/w320/jp.png)、[法国](https://flagcdn.com/w320/fr.png)、[墨西哥](https://flagcdn.com/w320/mx.png)、[印度尼西亚](https://flagcdn.com/w320/id.png)和[埃及](https://flagcdn.com/w320/eg.png)的国旗图片。

2. 将图片移到 `shared/src/commonMain/composeResources/drawable` 目录中，让所有平台都能使用同一组国旗图片：

   ![Compose Multiplatform 项目中的资源目录结构](compose-resources-project-structure.png){width=300}

3. 确保图片名称与上图完全一致，因为 Compose Multiplatform 会根据文件名生成访问器。

4. 更新界面代码以使用这些图片。
   将 `commonMain/kotlin/.../App.kt` 文件的全部内容替换为以下代码：

    ```kotlin
    package compose.project.demo

    import androidx.compose.foundation.Image
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.Row
    import androidx.compose.foundation.layout.fillMaxSize
    import androidx.compose.foundation.layout.fillMaxWidth
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.layout.safeContentPadding
    import androidx.compose.foundation.layout.size
    import androidx.compose.material3.Button
    import androidx.compose.material3.DropdownMenu
    import androidx.compose.material3.DropdownMenuItem
    import androidx.compose.material3.MaterialTheme
    import androidx.compose.material3.Text
    import androidx.compose.runtime.*
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.text.TextStyle
    import androidx.compose.ui.text.style.TextAlign
    import androidx.compose.ui.tooling.preview.Preview
    import androidx.compose.ui.unit.dp
    import androidx.compose.ui.unit.sp
    import kotlinx.datetime.LocalTime
    import kotlinx.datetime.TimeZone
    import kotlinx.datetime.format
    import kotlinx.datetime.format.char
    import kotlinx.datetime.toLocalDateTime
    import kotlin.time.Clock
    import composedemo.shared.generated.resources.Res
    import composedemo.shared.generated.resources.eg
    import composedemo.shared.generated.resources.fr
    import composedemo.shared.generated.resources.id
    import composedemo.shared.generated.resources.jp
    import composedemo.shared.generated.resources.mx
    import org.jetbrains.compose.resources.DrawableResource
    import org.jetbrains.compose.resources.painterResource
    
    // The type now also holds a reference to the flag image
    data class Country(val name: String, val zone: TimeZone, val image: DrawableResource)

    fun currentTimeAt(location: String, zone: TimeZone): String {
        val timeFormat = LocalTime.Format {
            hour()
            char(':')
            minute()
            char(':')
            second()
        }

        val time = Clock.System.now()
        val localTime = time.toLocalDateTime(zone).time

        return "The time in $location is ${localTime.format(timeFormat)}"
    }

    // Initializes the list with imported Compose Multiplatform resources
    // and returns it
    fun defaultCountries() = listOf(
        Country("Japan", TimeZone.of("Asia/Tokyo"), Res.drawable.jp),
        Country("France", TimeZone.of("Europe/Paris"), Res.drawable.fr),
        Country("Mexico", TimeZone.of("America/Mexico_City"), Res.drawable.mx),
        Country("Indonesia", TimeZone.of("Asia/Jakarta"), Res.drawable.id),
        Country("Egypt", TimeZone.of("Africa/Cairo"), Res.drawable.eg)
    )

    @Composable
    @Preview
    fun App(countries: List<Country> = defaultCountries()) {
        MaterialTheme {
            var showCountries by remember { mutableStateOf(false) }
            var timeAtLocation by remember { mutableStateOf("No location selected") }

            Column(
                modifier = Modifier
                    .padding(20.dp)
                    .safeContentPadding()
                    .fillMaxSize(),
            ) {
                Text(
                    timeAtLocation,
                    style = TextStyle(fontSize = 20.sp),
                    textAlign = TextAlign.Center,
                    modifier = Modifier.fillMaxWidth().align(Alignment.CenterHorizontally),
                )
                Row(modifier = Modifier.padding(start = 20.dp, top = 10.dp)) {
                    DropdownMenu(
                        expanded = showCountries,
                        onDismissRequest = { showCountries = false }
                    ) {
                        countries.forEach { (name, zone, image) ->
                            // Each country is displayed in a 'DropdownMenuItem'
                            // as a flag ('Image()') and a name ('Text()')
                            DropdownMenuItem(
                                text = { Row(verticalAlignment = Alignment.CenterVertically) {
                                    Image(
                                        // 'painterResource()' supplies the Painter object
                                        // required by 'Image()'
                                        painterResource(image),
                                        modifier = Modifier.size(50.dp).padding(end = 10.dp),
                                        contentDescription = "$name flag"
                                    )
                                    Text(name)
                                } },
                                onClick = {
                                    timeAtLocation = currentTimeAt(name, zone)
                                    showCountries = false
                                }
                            )
                        }
                    }
                }

                Button(modifier = Modifier.padding(start = 20.dp, top = 10.dp),
                    onClick = { showCountries = !showCountries }) {
                    Text("Select Location")
                }
            }
        }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="import composedemo.shared.generated.resources.Res"}

5. 运行应用，查看新效果：

<tabs>
    <tab id="mobile-flags" title="Android 和 iOS">
        <img src="first-compose-project-on-android-ios-8.png" alt="Android 和 iOS 版 Compose Multiplatform 应用中的国旗" width="500"/>
    </tab>
    <tab id="desktop-flags" title="桌面端">
        <img src="first-compose-project-on-desktop-9.png" alt="桌面版 Compose Multiplatform 应用中的国旗" width="350"/>
    </tab>
   <tab id="web-flags" title="Web">
        <img src="first-compose-project-on-web-7.png" alt="Web 版 Compose Multiplatform 应用中的国旗" width="500"/>
    </tab>
</tabs>

> 你可以在我们的 [GitHub 仓库](https://github.com/kotlin-hands-on/get-started-with-cm/)中查看完成后的项目。
>
{style="note"}

## 下一步 {id=what-s-next}

本教程介绍了多平台项目的基本组成部分。你可以通过以下资料深入了解各个方面：
* **Kotlin Multiplatform**
  * 参阅[另一篇教程](multiplatform-upgrade-app.md)，了解如何保留原生界面，仅共享业务逻辑。
  * 深入了解 [Kotlin Multiplatform 提供的代码共享机制](multiplatform-share-on-platforms.md)。
  * 了解 [Kotlin Multiplatform 项目结构的设计原理](multiplatform-discover-project.md)。
  * 有关如何管理多平台依赖项的更多信息，请参阅 [](multiplatform-add-dependencies.md)。
* **Compose Multiplatform**
  * 学习 [Compose 布局基础](compose-layout.md)和 [Compose 修饰符的用法](compose-layout-modifiers.md)。
  * 了解 [Compose 多平台资源的用途及使用时面临的挑战](compose-multiplatform-resources.md)。
* **进阶项目教程**
  * [使用 Ktor 和 SQLDelight 共享数据和网络逻辑](multiplatform-ktor-sqldelight.md)。
  * [将复杂的 Android 应用迁移到 KMP](migrate-from-android.md)。
* 浏览[精选多平台示例项目列表](multiplatform-samples.md)。

加入社区：

* ![Slack](slack.svg){width=25}{type="joined"} **Kotlin Slack**：就 KMP 和 Compose Multiplatform 寻求帮助、参与讨论。
  [申请邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)并加入 [#multiplatform](https://kotlinlang.slack.com/archives/C3PQML5NU) 和 [#compose](https://kotlinlang.slack.com/archives/CJLTWPH7S) 频道。
* ![GitHub](git-hub.svg){width=25}{type="joined"} **Compose Multiplatform GitHub**：为[仓库](https://github.com/JetBrains/compose-multiplatform)加星并参与贡献。
* ![Stack Overflow](stackoverflow.svg){width=25}{type="joined"} **Stack Overflow**：订阅
  [“kotlin-multiplatform”标签](https://stackoverflow.com/questions/tagged/kotlin-multiplatform)。
* ![YouTube](youtube.svg){width=25}{type="joined"} **Kotlin YouTube 频道**：订阅并观看
  [Kotlin Multiplatform](https://www.youtube.com/playlist?list=PLlFc5cFwUnmy_oVc9YQzjasSNoAk4hk_C) 相关视频。