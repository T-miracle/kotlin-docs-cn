[//]: # (title: Kotlin 路线图)

<table>
    <tr>
        <td><strong>上次更新</strong></td>
        <td><strong>2026 年 8 月</strong></td>
    </tr>
    <tr>
        <td><strong>下次更新</strong></td>
        <td><strong>2027 年 2 月</strong></td>
    </tr>
</table>

本路线图介绍 JetBrains 团队在 Kotlin 项目中的工作重点。

## 主要优先事项

目前我们优先推进以下方向：

* **语言演进**：保持 Kotlin 简洁、富有表现力，优先考虑易用性和安全性，减少不必要的繁琐步骤。
* **Kotlin Multiplatform**：完善 iOS 开发体验，推动 Web 目标走向成熟，提供可靠的 IDE 工具，为现代跨平台应用打好基础。
* **不限定工具和平台**：无论开发者选择何种工具或目标平台，都能获得支持。
* **第三方生态开发者体验**：简化 Kotlin 库、工具和框架的开发与发布流程。

<anchor name="kotlin-roadmap-by-subsystem"/>
## Kotlin 子系统路线图

<!-- To view the biggest projects we're working on, see the [Roadmap details](#roadmap-details) table. -->

如果对路线图或其中的项目有疑问或建议，欢迎在 [YouTrack 工单](https://youtrack.jetbrains.com/issues?q=project:%20KT,%20KTIJ%20tag:%20%7BRoadmap%20Item%7D%20%23Unresolved%20)或 Kotlin Slack 的 [#kotlin-roadmap](https://kotlinlang.slack.com/archives/C01AAJSG3V4) 频道中留言（[申请邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)）。

<!-- ### YouTrack board
Visit the [roadmap board in our issue tracker YouTrack](https://youtrack.jetbrains.com/agiles/153-1251/current) ![YouTrack](youtrack-logo.png){width=30}{type="joined"}
-->

<table>
    <tr>
        <th>子系统</th>
        <th>目前关注的重点</th>
    </tr>
    <tr id="language">
        <td><strong>语言</strong></td>
        <td>
            <p>查看<a href="kotlin-language-features-and-proposals.md">完整的 Kotlin 语言特性和提案列表</a>，或在 <a href="https://youtrack.jetbrains.com/issue/KT-54620">YouTrack 上跟踪即将发布的语言特性</a>。</p>
        </td>
    </tr>
    <tr id="compiler">
        <td><strong>编译器</strong></td>
        <td>
            <list>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KT-88663" target="_blank">让 Kotlin/Wasm 进入稳定阶段</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KT-88664" target="_blank">将 kapt 的性能提升至与 Java APT 相当的水平</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-51107" target="_blank">让基于 Lambda 返回类型的重载决议进入稳定阶段</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-84567" target="_blank">在 K2 多平台项目中支持通用代码的增量编译</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-75463" target="_blank">研究新的 JVM 反射机制，开发原型并实现</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-64568" target="_blank">将 Kotlin/Wasm 库的 <code>wasm-wasi</code> 目标切换到 WASI Preview 2</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-64569" target="_blank">让 Kotlin/Wasm 支持组件模型</a></li>
            </list>
        </td>
    </tr>
    <tr id="multiplatform">
        <td><strong>多平台</strong></td>
        <td>
            <list>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/SKIKO-982" target="_blank">在 Skiko 中引入 Graphite，提升渲染可靠性并适应未来的 GPU 需求</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KMT-2910" target="_blank">将 Kotlin/Native 调试器集成到 Xcode</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KT-86791" target="_blank">将 Swift 导出从 Alpha 推进至 Beta 阶段</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/CMP-10598" target="_blank">在面向 iOS 的 Compose Multiplatform 中默认使用原生文本输入</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KT-86492" target="_blank">在发布模式下使用 Kotlin/Native 编译器缓存</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-64570" target="_blank">统一已稳定的 Kotlin 目标的内联语义</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80307" target="_blank">完善 Kotlin/JS 入门资料</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80308" target="_blank">让 Kotlin/JS 生成现代 JavaScript 代码</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80310" target="_blank">扩展将 Kotlin 声明导出到 JavaScript 的能力</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-71279" target="_blank">默认启用 klib 制品的增量编译</a></li>
            </list>
         </td>
    </tr>
    <tr id="tooling">
        <td><strong>工具链</strong></td>
        <td>
            <list>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KT-88545" target="_blank">通过统一的编译器插件包简化在 Maven 中引入 Kotlin 的流程</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KMT-2910" target="_blank">将 Kotlin/Native 调试器集成到 Xcode</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KT-88546" target="_blank">无需启用配置缓存即可并行执行 Native 任务</a></li>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KTC-5718" target="_blank">通过 Kotlin 工具链提供统一的 Kotlin 使用入口</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-84572" target="_blank">改进 Kotlin/Native 调试器的稳定性和性能</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-53877" target="_blank">支持在 Kotlin 中导入 Swift Package Manager 软件包</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-66897" target="_blank">将已弃用的 Karma 运行器替换为仍受支持的方案</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80311" target="_blank">让 Gradle 项目隔离支持 Kotlin/JS 和 Kotlin/Wasm</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-76255" target="_blank">设计构建工具 API</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80322" target="_blank">支持 Kotlin LSP 和 VS Code</a></li>
            </list>
         </td>
    </tr>
    <tr id="ecosystem">
        <td><strong>生态系统</strong></td>
        <td>
            <list>
                <li>🆕 <a href="https://youtrack.jetbrains.com/issue/KT-88665" target="_blank">为 Kotlin 标准库类型提供完善的 JPA/Hibernate 支持</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-84574" target="_blank">让 kotlinx.serialization 的实验性 API 进入稳定阶段</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-84576" target="_blank">改进 Kotlin 服务端开发中 Lombok 编译器插件的使用体验</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-84575" target="_blank">让 kotlinx.collections.immutable 进入稳定阶段</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-64578" target="_blank">让 kotlinx-datetime 进入 Beta 阶段</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80323" target="_blank">提供机器可读的 KDoc 表示形式</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-71298" target="_blank">为标准库新增支持 Unicode 和码点的多平台 API</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-71300" target="_blank">让 kotlinx-io 库进入稳定阶段</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-12719" target="_blank">默认对 Kotlin 函数未使用的非 Unit 返回值发出警告或报错</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80327" target="_blank">发布 Kotlin DataFrame 1.0</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KT-80328" target="_blank">发布 Kandy 0.9</a></li>
            </list>
            <p><b>Ktor:</b></p>
            <list>
                <li><a href="https://youtrack.jetbrains.com/issue/KTOR-9266" target="_blank">改进 Ktor 的身份验证</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KTOR-9498" target="_blank">支持 HTTP/3</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KTOR-1501" target="_blank">为 Ktor 添加 gRPC 支持，并提供生成器插件和教程</a></li>
                <li><a href="https://youtrack.jetbrains.com/issue/KTOR-6622" target="_blank">改进 Ktor 的管理功能和可观测性</a></li>
            </list>
            <p><b>Exposed:</b></p>
            <list>
                <li><a href="https://youtrack.jetbrains.com/issue/EXPOSED-819" target="_blank">发布 Exposed DAO 2.0</a></li>
            </list>
         </td>
    </tr>
</table>

> * 这份路线图只列出最重要的项目，未涵盖团队的全部工作。
> * 我们不承诺在特定版本中交付某项功能或修复某个问题。
> * 随着工作的推进，我们会调整优先事项，并大约每六个月更新一次路线图。
> 
{style="note"}

## 自 2026 年 2 月以来的变化 {id=what-s-changed-since-february-2026}

### 已完成的项目

上一版路线图中的以下项目已**完成**：

* ✅ 编译器：[改进 Power-assert 插件](https://youtrack.jetbrains.com/issue/KT-84568)
* ✅ 编译器：[Kotlin/Wasm 支持多模块编译](https://youtrack.jetbrains.com/issue/KT-82064)
* ✅ 多平台：[发布 Swift 导出的 Alpha 版](https://youtrack.jetbrains.com/issue/KT-64572)
* ✅ 多平台：[为 Compose Multiplatform 在 iOS 上实现新的 `TextInputService`](https://youtrack.jetbrains.com/issue/KT-84569)
* ✅ 多平台：[支持 Swift 6.3](https://youtrack.jetbrains.com/issue/KT-84570)
* ✅ 多平台：[让 Compose Multiplatform 的 Navigation3 进入稳定阶段](https://youtrack.jetbrains.com/issue/KT-84571)
* ✅ 工具链：[为混合使用 Java 和 Kotlin 的 Maven 项目提供智能默认配置](https://youtrack.jetbrains.com/issue/KT-84573)
* ✅ 工具链：[发布支持声明式 Gradle 的 Kotlin 生态系统插件](https://youtrack.jetbrains.com/issue/KT-71292)
* ✅ 生态系统：[改进 Kotlin 发行版的使用体验，增加代码覆盖率和二进制兼容性验证功能](https://youtrack.jetbrains.com/issue/KT-71297)
* ✅ 生态系统：[为标准库安全修复提供 18 个月的支持期](https://youtrack.jetbrains.com/issue/KT-83525)
* ✅ 生态系统：[为 Exposed 创建迁移用的 Gradle 插件](https://youtrack.jetbrains.com/issue/EXPOSED-755)

### 新项目

本次路线图**新增**了以下项目：

* 🆕 编译器：[让 Kotlin/Wasm 进入稳定阶段](https://youtrack.jetbrains.com/issue/KT-88663)
* 🆕 编译器：[将 kapt 的性能提升至与 Java APT 相当的水平](https://youtrack.jetbrains.com/issue/KT-88664)
* 🆕 多平台：[在 Skiko 中引入 Graphite，提升渲染可靠性并适应未来的 GPU 需求](https://youtrack.jetbrains.com/issue/SKIKO-982)
* 🆕 多平台：[将 Swift 导出从 Alpha 推进至 Beta 阶段](https://youtrack.jetbrains.com/issue/KT-86791)
* 🆕 多平台：[在面向 iOS 的 Compose Multiplatform 中默认使用原生文本输入](https://youtrack.jetbrains.com/issue/CMP-10598)
* 🆕 多平台：[在发布模式下使用 Kotlin/Native 编译器缓存](https://youtrack.jetbrains.com/issue/KT-86492)
* 🆕 工具链：[通过统一的编译器插件包简化在 Maven 中引入 Kotlin 的流程](https://youtrack.jetbrains.com/issue/KT-88545)
* 🆕 工具链：[将 Kotlin/Native 调试器集成到 Xcode](https://youtrack.jetbrains.com/issue/KMT-2910)
* 🆕 工具链：[无需启用配置缓存即可并行执行 Native 任务](https://youtrack.jetbrains.com/issue/KT-88546)
* 🆕 工具链：[通过 Kotlin 工具链提供统一的 Kotlin 使用入口](https://youtrack.jetbrains.com/issue/KTC-5718)
* 🆕 生态系统：[为 Kotlin 标准库类型提供完善的 JPA/Hibernate 支持](https://youtrack.jetbrains.com/issue/KT-88665)

### 已移除的项目 {id=removed-items}

我们已**移除**以下项目：

* ❌ 多平台：[实现新一代多平台库分发格式](https://youtrack.jetbrains.com/issue/KT-68323)
* ❌ 工具链：[改进 Kotlin 脚本和 `.gradle.kts` 的使用体验](https://youtrack.jetbrains.com/issue/KT-49511)
* ❌ 生态系统：[让 Kotlin Notebook 进入稳定阶段](https://youtrack.jetbrains.com/issue/KT-80324)
