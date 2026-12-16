[//]: # (title: Kotlin/Wasm)

<web-summary>了解如何借助 Kotlin/Wasm 在浏览器和 WASI 运行时中运行 Kotlin 代码，探索 Web 界面框架、浏览器 API 和性能基准测试。</web-summary>

Kotlin/Wasm 可以将 Kotlin 代码编译为 [WebAssembly (Wasm)](https://webassembly.org/) 格式。用它构建的应用可以在多种环境和设备上运行，只要它们支持 Wasm 并满足 Kotlin 的要求。

Wasm 是一种面向栈式虚拟机的二进制指令格式。由于 Wasm 代码在自己的虚拟机上运行，这种格式与平台无关。Kotlin 等多种语言都可以将 Wasm 作为编译目标。

Kotlin/Wasm 针对不同的运行环境提供了两个编译目标。

* `wasmJs` 适用于浏览器和 Node.js。要用 [Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/) 开发 Web 应用，请选用此目标。
* `wasmWasi` 适用于浏览器之外的独立 Wasm 虚拟机。此时通过[WebAssembly 系统接口（WASI）](https://wasi.dev/)访问平台 API。

除了运行环境不同，这两个目标在质量保证（QA）覆盖范围和工具支持方面也有区别。目前，`wasmJs` 得到的支持比 `wasmWasi` 更全面。

* **测试覆盖范围**。`wasmJs` 的测试覆盖面广，包括 Kotlin Gradle 插件集成测试和 IntelliJ IDEA 测试。`wasmWasi` 的整体测试和 Kotlin Gradle 插件测试覆盖面都较窄，也没有专门的 IntelliJ IDEA 测试。
* **构建工具支持**。对于 `wasmWasi`，要使用 Kotlin Gradle 插件中的 WASI 专用功能，需要选择加入。
* **IDE 支持**。只有 `wasmJs` 支持在 IDE 中调试，以及通过编辑器左侧的图标运行代码。

> 要在浏览器中运行使用 Kotlin/Wasm 构建的应用，用户的[浏览器版本](wasm-faq.md#which-browsers-support-kotlin-wasm)必须支持 WebAssembly 垃圾回收提案和旧版异常处理提案。可在[WebAssembly 路线图](https://webassembly.org/roadmap/)中查看各浏览器的支持情况。
>
{style="tip"}

[//]: # (TODO KT-85415: For Kotlin/Wasm-compatible standalone runtimes, see Standalone runtimes).

## Kotlin/Wasm 的界面框架 {id="ui-frameworks-for-kotlinwasm"}

使用 Kotlin/Wasm 开发 Web 应用时，可以借助 Compose Multiplatform 等界面框架，复用移动端和桌面端的用户界面（UI）。

请根据界面需求、偏好的渲染方式，以及是否需要与其他平台共享界面来选择框架。

### Compose Multiplatform

[Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/)是一款基于 Kotlin 和 [Jetpack Compose](https://developer.android.com/jetpack/compose) 的声明式框架。只需实现一次界面，即可在所有目标平台上共享。

在 Web 平台上，Compose Multiplatform 将 Kotlin/Wasm 作为编译目标。使用 Kotlin/Wasm 和 Compose Multiplatform 构建的应用以 `wasmJs` 为目标，在浏览器中运行。

此外，Kotlin/Wasm 可以直接使用大多数流行的 Kotlin 库。与其他 Kotlin 和多平台项目一样，在构建脚本中声明依赖项即可。详情请参阅[添加对多平台库的依赖](https://kotlinlang.org/docs/multiplatform/multiplatform-add-dependencies.html)。

你想自己尝试一下吗？

<a href="wasm-get-started.md" as="button" mode="rock" icon="arrow-right" icon-position="right">Kotlin/Wasm 入门</a>

### Doodle

[Doodle](https://nacular.github.io/doodle/) 是一款支持在 Web 和桌面端共享应用的界面框架。Web 端支持 Kotlin/Wasm 和 Kotlin/JS，桌面端支持 JVM。

Doodle 采用矢量渲染，让你可以自行控制界面组件、形状、渐变和可视化效果。

### Kilua

[Kilua](https://kilua.dev/) 是基于 [Compose Multiplatform](https://kotlinlang.org/compose-multiplatform/) 运行时的 Web 框架，使用标准 HTML 元素渲染界面。

Kilua 提供声明式组件、响应式状态管理和路由功能，可以与 Bootstrap 和 Tailwind CSS 等 CSS 框架集成，还支持服务端渲染。

### Summon

[Summon](https://github.com/codeyousef/summon) 是一款 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 前端框架，支持 Kotlin/Wasm、Kotlin/JS 和 JVM。它提供声明式 API，方便你构建可复用的界面组件、以响应式方式管理状态，并以类型安全的方式设置样式。

Summon 支持服务端渲染，可以与 [Ktor](https://ktor.io/docs/welcome.html) 和 [Spring Boot](https://spring.io/projects/spring-boot) 等 JVM 后端框架集成。

## Kotlin/Wasm 和 WASI {id=kotlin-wasm-and-wasi}

Kotlin/Wasm 通过[WebAssembly 系统接口（WASI）](https://wasi.dev/)支持服务端应用。使用 Kotlin/Wasm 和 WASI 构建应用时，选择 `wasmWasi` 目标即可调用 WASI API，在浏览器之外运行应用。

Kotlin/Wasm 借助 WASI 抽象出平台特有的细节，使同一份 Kotlin 代码能在不同平台上运行。这样，Kotlin/Wasm 就能用于 Web 应用之外的场景，无需为每种运行环境单独适配。

WASI 提供安全、标准化的接口，让编译为 WebAssembly 的 Kotlin 应用能够在不同环境中运行。

> 如需实际体验 Kotlin/Wasm 和 WASI，请参阅[Kotlin/Wasm 和 WASI 入门](wasm-wasi.md)。
>
{style="tip"}

### WebAssembly 组件模型 {id="webassembly-component-model"}
<primary-label ref="experimental-general"/>

WASI 0.2 建立在[WebAssembly 组件模型](https://github.com/WebAssembly/component-model)之上。该模型定义了如何通过标准化的接口和类型将 Wasm 模块构建为组件。你可以在应用或库中定义与编程语言无关的组件，也可以将 Wasm 模块和已有组件组合成新的组件。

想了解 WebAssembly 组件模型与 Kotlin/Wasm 配合使用能实现哪些功能，请查看[使用 `wasi:http` 构建简单服务器的演示](https://github.com/Kotlin/sample-wasi-http-kotlin/)。

<img src="kotlin-wasm-wasi-http.gif" alt="Kotlin/Wasm 与 WebAssembly 组件模型" width="600"/>

## Kotlin/Wasm 性能

与 Kotlin/JS 相比，Kotlin/Wasm 有可能提升执行性能。实际效果取决于工作负载、框架以及所用的浏览器或运行时。

例如，Compose Multiplatform 基准测试表明，在所测工作负载下，Kotlin/Wasm 的性能优于 Kotlin/JS，接近 JVM。

![Kotlin/Wasm 性能](wasm-performance-compose.png){width=700}

我们定期对 Kotlin/Wasm 进行基准测试。上图展示的是在最新版 Google Chrome 中测得的结果。

如需了解更多框架的测试结果，请参阅 Summon 的[性能对比](https://github.com/codeyousef/summon#performance-comparison)。

## 浏览器 API 支持

Kotlin/Wasm 标准库为 DOM API 等浏览器 API 提供了声明。借助这些声明，可以通过 Kotlin API 直接使用各种浏览器功能。例如，在 Kotlin/Wasm 应用中操作 DOM 元素或使用 Fetch API 时，无需自行编写声明。详情请参阅[Kotlin/Wasm 浏览器示例](https://github.com/Kotlin/kotlin-wasm-browser-template)。

这些浏览器 API 声明通过[JavaScript 互操作机制](wasm-js-interop.md)定义。你可以用同样的方式编写自己的声明。Kotlin/Wasm 与 JavaScript 的互操作机制还支持从 JavaScript 调用 Kotlin 代码。详情请参阅[在 JavaScript 中使用 Kotlin 代码](wasm-js-interop.md#use-kotlin-code-in-javascript)。

## 提供反馈 {id=leave-feedback}

### Kotlin/Wasm 反馈 {id=kotlin-wasm-feedback}

* ![Slack](slack.svg){width=25}{type="joined"} [获取 Slack 邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，在 [#webassembly](https://kotlinlang.slack.com/archives/CDFP59223) 频道中直接向开发者提供反馈。
* 在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-56492) 中报告问题。

### Compose Multiplatform 反馈 {id=compose-multiplatform-feedback}

* ![Slack](slack.svg){width=25}{type="joined"} 在 Slack 的 [#compose-web](https://slack-chats.kotlinlang.org/c/compose-web) 公开频道中提供反馈。
* [在 GitHub 上报告问题](https://github.com/JetBrains/compose-multiplatform/issues)。

## 了解更多 {id=learn-more}

* 通过[YouTube 播放列表](https://kotl.in/wasm-pl)深入了解 Kotlin/Wasm。
* 在 GitHub 仓库中探索[Kotlin/Wasm 示例](https://github.com/Kotlin/kotlin-wasm-examples)。
