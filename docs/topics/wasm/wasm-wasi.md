[//]: # (title: Kotlin/Wasm 和 WASI 入门)

<web-summary>构建、运行并测试使用 WebAssembly 系统接口（WASI）的 Kotlin/Wasm 应用，示例涵盖 Node.js、Wasmtime、Deno 和 WasmEdge。</web-summary>

本教程演示如何在不同的 WebAssembly 虚拟机上运行一个简单的 [Kotlin/Wasm](wasm-overview.md) 应用，该应用通过[WebAssembly 系统接口（WASI）](https://wasi.dev/)访问系统功能。

示例涵盖 [Node.js](https://nodejs.org/en)、[Wasmtime](https://docs.wasmtime.dev)、[Deno](https://deno.com/) 和 [WasmEdge](https://wasmedge.org/) 虚拟机。最终构建的应用使用标准 WASI API。

目前，Kotlin/Wasm 支持 WASI 0.1（也称为 Preview 1），并计划在后续版本中支持 WASI 0.2。[关注此 YouTrack 问题，了解 WASI 0.2 的支持进展](https://youtrack.jetbrains.com/issue/KT-64568)。

[`wasmWasi`](wasm-overview.md#kotlin-wasm-and-wasi) 目标平台[默认采用新的异常处理提案](wasm-faq.md#how-do-i-choose-the-exception-handling-version)，从而更好地兼容现代 WebAssembly 运行时。

## 开始之前 {id="before-you-start"}

1. 下载并安装最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/)。

2. 在 IntelliJ IDEA 中选择 **File | New | Project from Version Control**，克隆[Kotlin/Wasm WASI 模板仓库](https://github.com/Kotlin/kotlin-wasm-wasi-template)。

   也可以使用命令行克隆仓库。
   
   ```bash
   git clone git@github.com:Kotlin/kotlin-wasm-wasi-template.git
   ```

## 运行应用 {id="run-the-application"}

1. 选择 **View** | **Tool Windows** | **Gradle**，打开 **Gradle** 工具窗口。
   
   项目加载完成后，可以在 **Gradle** 工具窗口的 **kotlin-wasm-wasi-example** 下找到 Gradle 任务。

   > Gradle JVM 必须使用 Java 17 或更高版本，才能成功加载这些任务。
   >
   {style="note"}

2. 在 **kotlin-wasm-wasi-example** | **Tasks** | **kotlin node** 中选择并运行以下任一 Gradle 任务。

   * **wasmWasiNodeDevelopmentRun** 在 Node.js 中运行应用。
   * **wasmWasiWasmtimeDevelopmentRun** 在 Wasmtime 中运行应用。
   * **wasmWasiDenoDevelopmentRun** 在 Deno 中运行应用。
   * **wasmWasiWasmEdgeDevelopmentRun** 在 WasmEdge 中运行应用。

     > 在 Windows 上使用 Deno 时，请确保已安装 `deno.exe`。详情请参阅[Deno 安装文档](https://docs.deno.com/runtime/manual/getting_started/installation)。
     >
     {style="tip"}

   ![Kotlin/Wasm 和 WASI 任务](wasm-wasi-gradle-task.png){width=600}
   
也可以在终端中进入 `kotlin-wasm-wasi-template` 根目录，运行以下命令之一。

* 在 Node.js 中运行应用：

  ```bash
  ./gradlew wasmWasiNodeDevelopmentRun
  ```

* 在 Wasmtime 中运行应用：

  ```bash
  ./gradlew wasmWasiWasmtimeDevelopmentRun
  ```

* 在 Deno 中运行应用：

  ```bash
  ./gradlew wasmWasiDenoDevelopmentRun
  ```

* 在 WasmEdge 中运行应用：

  ```bash
  ./gradlew wasmWasiWasmEdgeDevelopmentRun
  ```

应用构建成功后，终端会显示一条消息。

![Kotlin/Wasm 和 WASI 应用](wasm-wasi-app-terminal.png){width=600}

## 测试应用 {id="test-the-application"}

还可以测试 Kotlin/Wasm 应用在不同虚拟机上能否正常运行。

在 Gradle 工具窗口的 **kotlin-wasm-wasi-example** | **Tasks** | **verification** 中运行以下任一 Gradle 任务。

* **wasmWasiNodeTest** 在 Node.js 中测试应用。
* **wasmWasiWasmtimeTest** 在 Wasmtime 中测试应用。
* **wasmWasiDenoTest** 在 Deno 中测试应用。
* **wasmWasiWasmEdgeTest** 在 WasmEdge 中测试应用。

![Kotlin/Wasm 和 WASI 测试任务](wasm-wasi-testing-task.png){width=600}

也可以在终端中进入 `kotlin-wasm-wasi-template` 根目录，运行以下命令之一。
    
* 在 Node.js 中测试应用：

  ```bash
  ./gradlew wasmWasiNodeTest
  ```

* 在 Wasmtime 中测试应用：

  ```bash
  ./gradlew wasmWasiWasmtimeTest
  ```
   
* 在 Deno 中测试应用：
   
  ```bash
  ./gradlew wasmWasiDenoTest
  ```

* 在 WasmEdge 中测试应用：

  ```bash
  ./gradlew wasmWasiWasmEdgeTest
  ```

## 后续步骤 {id="what-s-next"}

在 Kotlin Slack 上加入 Kotlin/Wasm 社区。

<a href="https://slack-chats.kotlinlang.org/c/webassembly" as="button" mode="rock" icon="arrow-right" icon-position="right">加入 Kotlin/Wasm 社区</a>

尝试更多 Kotlin/Wasm 示例。

* [Compose 图片查看器](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/imageviewer)
* [Node.js 示例](https://github.com/Kotlin/kotlin-wasm-nodejs-template)
* [Compose 示例](https://github.com/Kotlin/kotlin-wasm-compose-template)
