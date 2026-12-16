[//]: # (title: 调试 Kotlin/JS 代码)

JavaScript 源映射（source map）记录了打包工具或压缩工具生成的压缩代码与开发者编写的源代码之间的对应关系，让你可以在程序运行期间直接调试源代码。

Kotlin Multiplatform Gradle 插件会在构建项目时自动生成源映射，无需额外配置。

## 在浏览器中调试 {id="debug-in-browser"}

大多数现代浏览器都提供了检查页面内容和调试页面代码的工具。详情请查阅所用浏览器的文档。

在浏览器中调试 Kotlin/JS 时，请按以下步骤操作。

1. 执行 Gradle 运行任务，例如 `jsBrowserDevelopmentRun`，启动项目。详情请参阅[运行 Kotlin/JS 项目](running-kotlin-js.md#run-the-browser-target)。
2. 在浏览器中打开页面，启动开发者工具。例如，右键点击页面并选择 **Inspect**（检查）。了解如何在常用浏览器中[找到开发者工具](https://balsamiq.com/support/faqs/browserconsole/)。
3. 如果程序向控制台写入日志，请切换到 **Console** 标签页查看输出。某些浏览器会显示日志对应的 Kotlin 源文件和行号。

    ![Chrome 开发者工具的控制台](devtools-console.png){width="600"}

4. 点击右侧的文件链接，跳转到相应代码行。也可以手动切换到 **Sources** 标签页，从文件树中找到所需文件。打开 Kotlin 文件后，就能查看压缩前对应的 Kotlin 源代码。

![在 Chrome 开发者工具中调试](devtools-sources.png){width="600"}

现在可以开始调试程序了。点击行号即可设置断点，开发者工具甚至支持在一条语句内部设置断点。与调试普通 JavaScript 代码一样，重新加载页面后断点仍会保留，因此也可以调试脚本首次加载时执行的 Kotlin `main()` 函数。

## 在 IDE 中调试 {id="debug-in-the-ide"}

订阅 Ultimate 后，可以使用 [IntelliJ IDEA](https://www.jetbrains.com/idea/) 提供的丰富工具在开发过程中调试代码。

要在 IntelliJ IDEA 中调试 Kotlin/JS，需要先添加 **JavaScript Debug** 配置。

1. 选择 **Run | Edit Configurations**。
2. 点击 **+**，选择 **JavaScript Debug**。
3. 填写配置名称（**Name**）和项目运行地址（**URL**，默认为 `http://localhost:8080`）。

    ![JavaScript 调试配置](debug-config.png){width=700}

4. 保存配置。

详细步骤请参阅[设置 JavaScript 调试配置](https://www.jetbrains.com/help/idea/configuring-javascript-debugger.html)。

完成配置后，即可开始调试项目。

1. 执行 Gradle 运行任务，例如 `jsBrowserDevelopmentRun`，启动项目。详情请参阅[运行 Kotlin/JS 项目](running-kotlin-js.md#run-the-browser-target)。
2. 运行之前创建的 JavaScript 调试配置，启动调试会话。

    ![运行 JavaScript 调试配置](debug-config-run.png){width=700}

3. 在 IntelliJ IDEA 的 **Debug** 窗口中查看程序的控制台输出。每条输出都会列出相应的 Kotlin 源文件和行号。

    ![IDE 中的 JavaScript 调试输出](ide-console-output.png){width=700}

4. 点击右侧的文件链接，跳转到相应代码行。

现在可以使用 IDE 提供的断点、单步执行、表达式求值等工具调试程序。详情请参阅[在 IntelliJ IDEA 中调试](https://www.jetbrains.com/help/idea/debugging-javascript-in-chrome.html)。

> 受 IntelliJ IDEA 当前 JavaScript 调试器的限制，有时需要重新运行 JavaScript 调试配置，程序才会停在断点处。
>
{style="note"}

## 在 Node.js 中调试 {id="debug-in-nodejs"}

如果项目的目标平台是 Node.js，可以直接在该运行时环境中调试。

按以下步骤调试面向 Node.js 的 Kotlin/JS 应用。

1. 执行 Gradle 的 `build` 任务构建项目。
2. 在项目目录下的 `build/js/packages/your-module/kotlin/` 中找到为 Node.js 生成的 `.js` 文件。
3. 按照 [Node.js 调试指南](https://nodejs.org/en/learn/getting-started/debugging/#jetbrains-webstorm-2017-1-and-other-jetbrains-ides) 在 Node.js 中调试该文件。

## 下一步 {id="what-s-next"}

了解如何启动 Kotlin/JS 项目的调试会话后，可以继续学习如何高效使用调试工具。

* 学习如何[在 Google Chrome 中调试 JavaScript](https://developer.chrome.com/docs/devtools/javascript/)。
* 熟悉 [IntelliJ IDEA JavaScript 调试器](https://www.jetbrains.com/help/idea/debugging-javascript-in-chrome.html)。
* 学习如何[在 Node.js 中调试](https://nodejs.org/en/learn/getting-started/debugging/)。

## 遇到问题时 {id="if-you-run-into-any-problems"}

如果在调试 Kotlin/JS 时遇到问题，请通过问题跟踪系统 [YouTrack](https://kotl.in/issue) 报告。
