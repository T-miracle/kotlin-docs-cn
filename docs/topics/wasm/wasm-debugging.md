[//]: # (title: 调试 Kotlin/Wasm 代码)

<web-summary>在 IntelliJ IDEA 或浏览器中调试 Kotlin/Wasm 应用，设置断点、单步执行 Kotlin 代码并检查变量。</web-summary>

本教程演示如何使用 IntelliJ IDEA 和浏览器，调试基于 Kotlin/Wasm 构建的 [Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/) 应用。

## 开始之前 {id="before-you-start"}

1. [设置 Kotlin Multiplatform 开发环境](https://kotlinlang.org/docs/multiplatform/quickstart.html#set-up-the-environment)。
2. 按照说明[创建面向 Kotlin/Wasm 的 Kotlin Multiplatform 项目](wasm-get-started.md#create-a-project)。

> 要在 IntelliJ IDEA 中调试 Kotlin/Wasm 代码，必须安装 JavaScript Debugger 插件。[了解插件详情和安装方法](https://www.jetbrains.com/help/idea/debugging-javascript-in-chrome.html#ws_js_debugging_chrome_before_you_start)。
>
{style="note"}

## 在 IntelliJ IDEA 中调试 {id="debug-in-intellij-idea"}

你创建的 Kotlin Multiplatform 项目包含一个基于 Kotlin/Wasm 的 Compose Multiplatform 应用。无需额外配置，即可直接在 IntelliJ IDEA 中调试这个应用。

1. 在 IntelliJ IDEA 中打开要调试的 Kotlin 文件。本教程使用 Kotlin Multiplatform 项目中以下目录下的 `Greeting.kt` 文件。

   `WasmDemo/composeApp/src/wasmJsMain/kotlin/wasm.project.demo.wasmdemo`

2. 单击要检查的代码所在的行号，设置断点。

   ![设置断点](wasm-breakpoints-intellij.png){width=650}

3. 在运行配置列表中选择 **composeApp[wasmJs]**。
4. 单击屏幕顶部的调试图标，以调试模式运行代码。

   ![以调试模式运行](wasm-debug-run-configurations.png){width=600}

   应用启动后，会在新的浏览器窗口中打开。

   ![浏览器中的 Compose 应用](wasm-composeapp-browser.png){width=600}

   同时，IntelliJ IDEA 会自动打开 **Debug** 面板。

   ![Compose 应用调试器](wasm-debug-pane.png){width=600}

### 检查应用 {id="inspect-your-application"}

> 如果你在[浏览器中调试](#debug-in-your-browser)，也可以按照相同步骤检查应用。
>
{style="note"}

1. 在显示应用的浏览器窗口中单击 **Click me!** 按钮，触发相应代码的执行。执行到断点时，调试器会暂停程序。

2. 在调试窗格中使用以下调试按钮，检查断点处的变量和代码执行情况。
    * ![单步跳过](wasm-debug-step-over.png){width=30}{type="joined"} **Step over** 执行当前行，在下一行暂停。
    * ![单步进入](wasm-debug-step-into.png){width=30}{type="joined"} **Step into** 进入函数，查看具体的执行过程。
    * ![单步跳出](wasm-debug-step-out.png){width=30}{type="joined"} **Step out** 继续执行代码，直到退出当前函数。

3. 查看 **Threads & Variables** 窗格，跟踪函数调用顺序并定位错误。

   ![查看 Threads & Variables 窗格](wasm-debug-panes-intellij.png){width=700}

4. 修改代码并重新运行应用，检查运行结果。
5. 调试完成后，单击设有断点的行号，移除断点。

## 在浏览器中调试 {id="debug-in-your-browser"}

也可以直接在浏览器中调试这个 Compose Multiplatform 应用，无需额外配置。

运行面向开发的 Gradle 任务（`*DevRun`）时，Kotlin 会自动向浏览器提供源文件，方便你设置断点、检查变量并单步执行 Kotlin 代码。

Kotlin Gradle 插件现在已内置向浏览器提供 Kotlin/Wasm 项目源码的配置。如果你之前在 `build.gradle.kts` 文件中添加过这项配置，请将其移除，以免发生冲突。

> 本教程使用 Chrome 浏览器。其他浏览器通常也可以按以下步骤操作。详情请参阅[支持的浏览器版本](wasm-faq.md#which-browsers-support-kotlin-wasm)。
>
{style="tip"}

1. 按照说明[运行 Compose Multiplatform 应用](wasm-get-started.md#run-the-application)。

2. 在显示应用的浏览器窗口中右键单击，选择 **Inspect** 打开开发者工具。也可以按 **F12** 或选择 **View** | **Developer** | **Developer Tools**。

3. 切换到 **Sources** 选项卡，选择要调试的 Kotlin 文件。本教程使用 `Greeting.kt` 文件。

4. 单击要检查的代码所在的行号，设置断点。只有颜色较深的行号可以设置断点，本例中为第 4、7、8 和 9 行。

   ![设置断点](wasm-breakpoints-browser.png){width=700}

5. 参照[在 IntelliJ IDEA 中调试](#inspect-your-application)时的步骤检查应用。

    在浏览器中调试时，使用 **Scope** 和 **Call Stack** 窗格跟踪函数调用顺序并定位错误。

   ![查看调用栈](wasm-debug-scope.png){width=450}

### 使用自定义格式化器 {id="use-custom-formatters"}

在浏览器中调试 Kotlin/Wasm 代码时，自定义格式化器可以让变量值更易于查找和阅读。

Kotlin/Wasm 开发构建默认启用自定义格式化器，但仍需确保浏览器的开发者工具也启用了此功能。

* 在 Chrome 开发者工具中，找到 **Settings | Preferences | Console** 下的 **Custom formatters** 复选框并勾选。

  ![在 Chrome 中启用自定义格式化器](wasm-custom-formatters-chrome.png){width=400}

* 在 Firefox 开发者工具中，找到 **Settings | Advanced settings** 下的 **Enable custom formatters** 复选框并勾选。

  ![在 Firefox 中启用自定义格式化器](wasm-custom-formatters-firefox.png){width=400}

此功能使用[自定义格式化器 API](https://firefox-source-docs.mozilla.org/devtools-user/custom_formatters/index.html)，支持 Firefox 和基于 Chromium 的浏览器。

默认情况下，自定义格式化器仅在 Kotlin/Wasm 开发构建中生效。要在生产构建中使用它们，请调整 Gradle 配置，在 `wasmJs {}` 块中添加以下编译器选项。

```kotlin
// build.gradle.kts
kotlin {
    wasmJs {
        // ...

        compilerOptions {
            freeCompilerArgs.add("-Xwasm-debugger-custom-formatters")
        }
    }
}
```

## 提供反馈 {id="leave-feedback"}

欢迎分享你的调试体验。

* ![Slack](slack.svg){width=25}{type="joined"} [获取 Slack 邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，在 [#webassembly](https://kotlinlang.slack.com/archives/CDFP59223) 频道中直接向开发者提供反馈。
* 在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-56492) 中提供反馈。

## 后续步骤 {id="what-s-next"}

* 观看[YouTube 视频](https://www.youtube.com/watch?v=t3FUWfJWrjU&t=2703s)，了解 Kotlin/Wasm 调试的实际操作。
* 尝试更多 Kotlin/Wasm 示例。
  * [KotlinConf 应用](https://github.com/JetBrains/kotlinconf-app)
  * [Compose 图片查看器](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/imageviewer)
  * [Node.js 示例](https://github.com/Kotlin/kotlin-wasm-nodejs-template)
  * [WASI 示例](https://github.com/Kotlin/kotlin-wasm-wasi-template)
  * [Compose 示例](https://github.com/Kotlin/kotlin-wasm-compose-template)
