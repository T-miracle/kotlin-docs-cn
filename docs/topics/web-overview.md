[//]: # (title: Kotlin Web 开发概览)

<web-summary>了解如何借助 Kotlin/Wasm 在浏览器和 WASI 运行时中运行 Kotlin，探索 Web UI 框架、浏览器 API 和性能基准测试。</web-summary>

Kotlin Multiplatform 提供了两种 Web 开发方案：

* [基于 JavaScript（使用 Kotlin/JS 编译器）](#kotlin-js)
* [基于 WebAssembly（使用 Kotlin/Wasm 编译器）](#kotlin-wasm)

两种方案都允许 Web 应用共享代码，但适用场景不同，支持的目标浏览器等技术细节也有所区别。

## Kotlin/JS {id=kotlin-js}

[Kotlin/JS](js-overview.md) 将你的代码、标准库以及所有受支持的依赖项转译为 JavaScript（JS），使 Kotlin 应用能够在 JS 环境中运行。

Kotlin/JS 应用可以在浏览器或 Node.js 环境中运行。

> 有关 Kotlin/JS 目标的配置方法，请参阅[配置 Gradle 项目](gradle-configure-project.md#targeting-javascript)。
>
{style="tip"}

### Kotlin/JS 的适用场景 {id=kotlinjs-use-cases}

以下场景适合使用 Kotlin/JS：

* [与 JavaScript/TypeScript 代码库共享业务逻辑](#share-business-logic-with-a-javascript-typescript-codebase)。
* [使用 Kotlin 构建无需跨平台共享代码的 Web 应用](#build-web-apps-with-kotlin-without-sharing-the-code)。

#### 与 JavaScript/TypeScript 代码库共享业务逻辑 {id=share-business-logic-with-a-javascript-typescript-codebase}

如果你需要与直接用 JavaScript 或 TypeScript 编写的应用共享 Kotlin 代码（如领域逻辑或数据处理逻辑），Kotlin/JS 目标具备以下优势：

* 可以直接与 JavaScript 和 TypeScript 互操作。
* 互操作开销很小，例如可以避免不必要的数据复制。这让共享代码更容易融入现有的 JS 开发流程。

#### 使用 Kotlin 构建无需跨平台共享代码的 Web 应用 {id=build-web-apps-with-kotlin-without-sharing-the-code}

如果 Web 应用完全用 Kotlin 实现，且无需与 iOS、Android 或桌面平台共享代码，基于 HTML 的方案可以让你更精细地控制页面。

基于 HTML 的方案有利于搜索引擎优化（SEO）和无障碍访问，也能更好地集成浏览器的页内查找、网页翻译等功能。

Kotlin/JS 支持多种基于 HTML 的开发方式：

* 使用 [Kobweb](https://kobweb.varabyte.com/) 或 [Kilua](https://kilua.dev/) 等基于 Compose HTML 的框架，以 Compose 风格的架构构建 UI。
* 使用基于 React 的方案，借助 Kotlin 封装库[用 Kotlin 实现 React 组件](js-react.md)。

## Kotlin/Wasm {id=kotlin-wasm}

[](wasm-overview.md) 将 Kotlin 代码编译为 WebAssembly（Wasm）。你可以用它构建 Web UI，也可以在浏览器之外使用兼容的 Wasm 运行时运行应用。

Kotlin/Wasm 支持两个目标：

* **`wasmJs`** 用于在浏览器或 Node.js 中运行应用。
* **`wasmWasi`** 用于在支持 [WebAssembly 系统接口（WASI）](https://wasi.dev/)的 Wasm 环境（如 Wasmtime、WasmEdge）中运行应用。它通过 WASI 访问文件、标准输入输出等系统资源。

  详情请参阅[](wasm-wasi.md)。

`wasmJs` 目标获得的测试和工具支持比 `wasmWasi` 更广泛。详情请参阅 [Kotlin/Wasm](wasm-overview.md)。

> 有关 Kotlin/Wasm 目标的配置方法，请参阅[配置 Gradle 项目](gradle-configure-project.md#targeting-webassembly)。
>
{style="tip"}

### Kotlin/Wasm 的适用场景 {id=kotlinwasm-use-cases}

Kotlin/Wasm 可用于构建 Web UI、跨平台共享 UI 和应用逻辑，或在浏览器之外运行 Kotlin 代码。你可以根据下列使用场景为项目选择合适的方案。

#### 使用 Compose Multiplatform 构建跨平台应用 {id=build-cross-platform-apps-with-compose-multiplatform}

如果想在包括 Web 在内的多个平台上同时共享逻辑和 UI，可以结合 Kotlin/Wasm 和 [Compose Multiplatform](https://kotlinlang.org/compose-multiplatform/) 构建共享 UI 层。这种方案具有以下优势：

* 各平台采用一致的 UI 实现。
* 利用 Wasm 提升渲染性能，让动画等 UI 更新更流畅、响应更及时。
* 支持最新版 [WebAssembly 垃圾回收（WasmGC）](https://developer.chrome.com/blog/wasmgc)提案，使 Kotlin/Wasm 可以在所有主流现代浏览器中运行。

#### 构建 Web UI {id=build-web-uis}

使用 Kotlin/Wasm 构建 Web UI 时，可以选择以下 UI 框架：

* [Doodle](https://nacular.github.io/doodle/) 支持在 Web 应用与桌面应用之间共享 UI。借助矢量渲染，你可以精细控制自定义组件、形状和可视化效果。
* [Kilua](https://kilua.dev/) 使用 [Compose Multiplatform](https://kotlinlang.org/compose-multiplatform/) 运行时和标准 HTML 元素构建响应式 Web UI，提供开箱即用的组件并支持服务端渲染。
* [Summon](https://github.com/codeyousef/summon) 提供基于组件的 API，用于在 Kotlin/Wasm、Kotlin/JS 和 JVM 上构建 UI。它支持在服务端以流式方式渲染 HTML，也支持通过修饰符设置 CSS 样式。

## 选择 Web 开发方案 {id=choose-your-web-approach}

下表列出了不同场景下推荐的编译目标：

| 使用场景 | 推荐目标 | 说明 |
|-------------------------------------------------|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 共享业务逻辑，使用 Web 原生 UI | Kotlin/JS | 与 JS 互操作简单，开销很小。 |
| 同时共享 UI 和业务逻辑 | Kotlin/Wasm | 使用 [Compose Multiplatform](https://kotlinlang.org/compose-multiplatform/) 时可获得更好的渲染性能。 |
| 无需共享 UI | Kotlin/JS | 可以使用 [Kobweb](https://kobweb.varabyte.com/)、[Kilua](https://kilua.dev/)、[React](js-react.md) 等基于 HTML 的框架构建 UI，利用现有的 JS 生态系统和工具。 |

> 如果不确定如何选择目标，欢迎加入我们的 [Slack 社区](https://slack-chats.kotlinlang.org/c/multiplatform)，咨询平台差异、性能考量以及特定场景下的推荐做法。
>
{style="note"}

## Web 目标的兼容模式 {id=compatibility-mode-for-web-targets}

要让 Web 应用开箱即用地适配不同浏览器，可以启用兼容模式。在此模式下，现代浏览器使用 Wasm 构建的 UI，旧版浏览器则回退到 JS。

兼容模式通过同时为 `js` 和 `wasmJs` 两个目标进行交叉编译来实现。[了解 Web 兼容模式及其启用方法](https://kotlinlang.org/docs/multiplatform/build-and-run-kmp.html#compatibility-mode-for-web-targets)。
