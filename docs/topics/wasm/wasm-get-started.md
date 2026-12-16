[//]: # (title: Kotlin/Wasm 和 Compose Multiplatform 入门)

<web-summary>在 IntelliJ IDEA 中使用 Kotlin/Wasm 和 Compose Multiplatform 创建并运行 Web 应用，然后构建应用并发布为网站。</web-summary>

本教程演示如何在 IntelliJ IDEA 中运行基于 [Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/) 和 [Kotlin/Wasm](wasm-overview.md)的应用，并生成可发布为网站的构件。

## 创建项目 {id="create-a-project"}

1. [设置 Kotlin Multiplatform 开发环境](https://kotlinlang.org/docs/multiplatform/quickstart.html#set-up-the-environment)。
2. 在 IntelliJ IDEA 中选择 **File | New | Project**。
3. 在项目模板列表中选择 **Kotlin Multiplatform**。

   > 如果未使用 Kotlin Multiplatform IDE 插件，也可以通过[KMP 网页向导](https://kmp.jetbrains.com/?web=true&webui=compose&includeTests=true)生成相同的项目。
   >
   {style="tip"}

4. 在 **New Project** 窗口中填写以下字段。

   * **Name:** WasmDemo
   * **Project ID:** wasm.project.demo

   > 为了保持示例一致，本教程使用 `wasm.project.demo` 作为项目 ID。建议你继续使用惯用的组 ID，例如 `org.example`。以后创建项目时，这里输入的内容会作为默认建议值。
   >
   {style="note"}

5. 选择 **Web** 目标平台和 **Share UI** 选项卡。确保未选中其他选项。
6. 单击 **Create**。

   ![Kotlin Multiplatform 向导](wasm-kmp-wizard.png){width=600}

## 运行应用 {id="run-the-application"}

1. 项目加载完毕后，在运行配置列表中选择 **webApp [wasmJs]**，然后单击 **Run**。

    ![在 Web 上运行 Compose Multiplatform 应用](compose-run-web-light.png){width=300}

    浏览器会自动打开 Web 应用。也可以在构建完成后手动打开以下 URL。

    ```shell
       http://localhost:8080/
    ```

    如果端口 `8080` 已被占用，实际端口号可能会有所不同。请在 Gradle 构建输出中查看实际端口号。

2. 单击 **Click me!** 按钮，页面会显示 Compose Multiplatform 标志。

    ![浏览器中的 Compose 应用](wasm-composeapp-browser.png){width=600}

## 生成构件 {id="generate-artifacts"}

请按以下步骤生成发布网站所需的项目构件。

1. 选择 **View** | **Tool Windows** | **Gradle**，打开 **Gradle** 工具窗口。
2. 在 **WasmDemo** | **Tasks** | **kotlin browser** 中选择并运行 **wasmJsBrowserDistribution** 任务。

   > Gradle JVM 必须使用 Java 17 或更高版本，才能成功加载这些任务。
   >
   {style="note"}

   ![运行 Gradle 任务](wasm-gradle-task-window-compose.png){width=400}

   也可以在终端中进入 `WasmDemo` 根目录，运行以下命令。

    ```bash
    ./gradlew wasmJsBrowserDistribution
    ```

任务完成后，可以在 `webApp/build/dist/wasmJs/productionExecutable` 目录中找到生成的构件。

![构件目录](wasm-composeapp-directory.png){width=400}

## 发布应用 {id="publish-the-application"}

使用生成的构件部署 Kotlin/Wasm 应用。选择适合你的发布方式，并按照对应的说明操作。

* [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site#creating-your-site)
* [Cloudflare](https://developers.cloudflare.com/workers/)
* [Apache HTTP Server](https://httpd.apache.org/docs/2.4/getting-started.html)

网站创建完成后，在浏览器中访问托管平台为网站分配的域名。下图以 GitHub Pages 为例。

   ![访问 GitHub Pages 网站](wasm-composeapp-github-clickme.png){width=600}

   至此，应用已成功发布。

## 后续步骤 {id="what-s-next"}

* [了解如何使用 Compose Multiplatform 在 iOS 和 Android 之间共享界面](https://kotlinlang.org/docs/multiplatform/compose-multiplatform-create-first-app.html)。
* 尝试更多 Kotlin/Wasm 示例。

  * [KotlinConf 应用](https://github.com/JetBrains/kotlinconf-app)
  * [Compose 图片查看器](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/imageviewer)
  * [Node.js 示例](https://github.com/Kotlin/kotlin-wasm-nodejs-template)
  * [WASI 示例](https://github.com/Kotlin/kotlin-wasm-wasi-template)
  * [Compose 示例](https://github.com/Kotlin/kotlin-wasm-compose-template)

* 在 Kotlin Slack 上加入 Kotlin/Wasm 社区。

  <a href="https://slack-chats.kotlinlang.org/c/webassembly" as="button" mode="rock" icon="arrow-right" icon-position="right">加入 Kotlin/Wasm 社区</a>
