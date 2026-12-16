[//]: # (title: 学习资源)

<web-summary>根据你的 KMP 开发经验选择合适的学习资料。</web-summary>

我们精选了 30 多份 Kotlin Multiplatform（KMP）和 Compose Multiplatform 学习资料。你可以按水平浏览，找到适合自己的教程、课程和文章。

🌱 **入门**。通过 JetBrains 和 Google 的官方教程学习 KMP 和 Compose 的基础知识，使用 Room、Ktor 和 SQLDelight 等核心库构建简单应用。

🌿 **进阶**。跟随 JetBrains 和社区讲师的课程，结合共享 ViewModel、基于 Koin 的依赖注入和整洁架构开发实际应用。

🌳 **高级**。深入学习如何将 KMP 应用于后端和游戏开发，了解如何扩展架构，以及如何在多团队协作的大型项目中推广 KMP。

🧩 **库作者**。创建并发布可复用的 KMP 库。使用 JetBrains 官方工具和模板，学习如何设计 API、用 Dokka 生成文档以及通过 Maven 发布库。

<tabs>
<tab id="all-resources" title="全部">


<snippet id="source">
<table>

<!-- BEGINNER BLOCK -->
<thead>
<tr>
<th>

**🎚**

</th>
<th>

**资源 /**

**类型**

</th>
<th>

**作者 / 平台**

</th>

<th>

**学习内容**

</th>
<th>

**价格**

</th>
<th>

**预计用时**

</th>
</tr>
</thead>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[Kotlin Multiplatform 概览](kmp-overview.md)

文章

</td>
<td>
JetBrains
</td>

<td>
了解 KMP 的核心价值和实际应用场景，选择适合自己的学习路径。
</td>
<td>
免费
</td>
<td>
30 分钟
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[创建你的第一个 KMP 应用](multiplatform-upgrade-app.md)

教程

</td>
<td>
JetBrains
</td>

<td>
设置 KMP 项目，让 Android 和 iOS 共享简单的业务逻辑，同时保留完全原生的界面。
</td>
<td>
免费
</td>
<td>
1–2 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[Kotlin Multiplatform 入门（Google Codelab）](https://developer.android.com/codelabs/kmp-get-started)

教程

</td>
<td>
Google

Android
</td>

<td>
向现有 Android 项目添加 KMP 共享模块并将其与 iOS 集成，使用 SKIE 插件根据 Kotlin 代码生成符合 Swift 习惯的 API。
</td>
<td>
免费
</td>
<td>
1–2 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[创建你的第一个 Compose Multiplatform 应用](compose-multiplatform-new-project.md)

教程

</td>
<td>
JetBrains
</td>

<td>
从简单的模板入手，学习基础界面组件、状态管理和资源处理，逐步构建功能完整的 Compose Multiplatform 时区应用，并在 Android、iOS、桌面和 Web 上运行。
</td>
<td>
免费
</td>
<td>
2–3 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[使用 Ktor 和 SQLDelight 创建多平台应用](multiplatform-ktor-sqldelight.md)

教程

</td>
<td>
JetBrains
</td>

<td>
使用 Ktor 处理网络请求，使用 SQLDelight 操作本地数据库，共同构建共享数据层，再将其连接到 Android 上用 Jetpack Compose 构建的原生界面和 iOS 上用 SwiftUI 构建的原生界面。
</td>
<td>
免费
</td>
<td>
4–6 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[预期声明和实际声明](multiplatform-expect-actual.md)

文章

</td>
<td>
JetBrains
</td>

<td>
掌握通过 expect/actual 机制从通用代码访问平台专属 API 的方法，了解使用函数、属性和类等不同策略。
</td>
<td>
免费
</td>
<td>
1–2 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[在 KMP 应用中使用平台专属 API](https://www.youtube.com/watch?v=bSNumV04y_w)

视频教程

</td>
<td>
JetBrains

YouTube
</td>

<td>
了解在 KMP 应用中使用平台专属代码的最佳实践。
</td>
<td>
免费
</td>
<td>
15 分钟
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[面向 Android 开发者的 KMP 教程](https://learnkmp.com/)

视频课程

</td>
<td>
Mykola Miroshnychenko

PayHip
</td>

<td>
掌握 expect/actual 和源码集等 KMP 基础知识，将现有的 Android 开发技能拓展到 iOS。使用 Ktor 处理网络请求、Koin 管理依赖注入、Nav3 实现导航、Room 实现持久化，搭建完整的应用技术栈。
</td>
<td>
$39
</td>
<td>
8–12 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[Kotlin Multiplatform 大师课](https://www.udemy.com/course/kotlin-multiplatform-masterclass/)

视频课程

</td>
<td>
Petros Efthymiou

Udemy
</td>

<td>
从零开始应用整洁架构和 MVI，将 Ktor、SQLDelight、Koin 等核心库与原生 Jetpack Compose 和 SwiftUI 界面集成，构建完整的 KMP 应用。
</td>
<td>
€10–€20
</td>
<td>
6 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[2025 年 Compose Multiplatform 全套课程｜从入门到精通](https://www.youtube.com/watch?v=Z92zJzL-6z0&list=PL0pXjGnY7PORAoIX2q7YG2sotapCp4hyl)

视频课程

</td>
<td>
Code with FK

YouTube
</td>

<td>
完全使用 Compose Multiplatform 构建功能丰富的应用。从基础知识逐步深入到 Firebase 身份验证、使用 SQLDelight 提供离线支持、实时更新等实际功能。
</td>
<td>
免费
</td>
<td>
20 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[Kotlin Multiplatform 开发](https://www.linkedin.com/learning/kotlin-multiplatform-development)

视频课程

</td>
<td>
Colin Lee

LinkedIn Learning
</td>

<td>
了解如何在 Compose Multiplatform 和原生界面之间做架构选择，学习 Swift 互操作基础知识，全面了解 KMP 生态中的网络、持久化和依赖注入工具。
</td>
<td>
约 $30–$40 / 月
</td>
<td>
3 小时
</td>
</tr>

<tr filter="beginner">
<td>
🌱
</td>
<td>

[Kotlin Multiplatform 实战教程（第 3 版）](https://www.kodeco.com/books/kotlin-multiplatform-by-tutorials/v3.0)

图书

</td>
<td>
Kodeco Team (Kevin D. Moore, Carlos Mota, Saeed Taheri)
</td>

<td>
将原生界面连接到负责网络、序列化和持久化的 KMP 共享模块，掌握代码共享的基础知识。学习如何结合依赖注入、测试和现代架构，构建易维护、可扩展的实际应用。
</td>
<td>
约 $60
</td>
<td>
40–60 小时
</td>
</tr>

<!-- END OF BEGINNER BLOCK -->

<!-- INTERMEDIATE BLOCK -->

<tr filter="intermediate">
<td>
🌿
</td>
<td>

[让 Android 应用也能在 iOS 上运行](multiplatform-integrate-in-existing-app.md)

教程

</td>
<td>
JetBrains
</td>

<td>
将现有 Android 应用的业务逻辑提取到共享模块中，供原有 Android 应用和新建的原生 iOS 项目共同使用，逐步完成向 KMP 的迁移。
</td>
<td>
免费
</td>
<td>
2 小时
</td>
</tr>

<tr filter="intermediate">
<td>
🌿
</td>
<td>

[将现有应用迁移到 Room KMP（Google Codelab）](https://developer.android.com/codelabs/kmp-migrate-room)

教程

</td>
<td>
Google

Android
</td>

<td>
将现有的 Android Room 数据库迁移到 KMP 共享模块，在 Android 和 iOS 上复用熟悉的数据访问对象（DAO）和实体。
</td>
<td>
免费
</td>
<td>
2 小时
</td>
</tr>

<tr filter="intermediate">
<td>
🌿
</td>
<td>

[在 Compose Multiplatform 中共享 ViewModel 并使用依赖注入](https://www.youtube.com/watch?v=O85qOS7U3XQ)

视频教程

</td>
<td>
Philipp Lackner

YouTube
</td>

<td>
在 Compose Multiplatform 项目中通过 Koin 实现依赖注入和共享 ViewModel，让状态管理逻辑只需编写一次。
</td>
<td>
免费
</td>
<td>
30 分钟
</td>
</tr>

<tr filter="intermediate">
<td>
🌿
</td>
<td>

[2025 年 Compose Multiplatform 速成课](https://www.youtube.com/watch?v=WT9-4DXUqsM)

视频课程

</td>
<td>
Philipp Lackner

YouTube
</td>

<td>
采用整洁架构，从零构建可用于生产环境的电子书阅读应用。课程涵盖现代 KMP 技术栈，包括 Ktor 网络请求、Room 本地数据库、Koin 依赖注入和多平台导航。
</td>
<td>
免费
</td>
<td>
5 小时
</td>
</tr>

<tr filter="intermediate">
<td>
🌿
</td>
<td>

[使用 KMP 构建企业级多平台应用](https://pl-coding.com/kmp/)

视频课程

</td>
<td>
Philipp Lackner

[pl.coding.com](https://pl-coding.com/)

</td>

<td>
在 Jetpack Compose 和 SwiftUI 原生界面间共享 ViewModel 和业务逻辑，构建实际可用的翻译应用。课程涵盖从整洁架构到双平台单元测试、界面测试和端到端测试的完整开发周期。
</td>
<td>
约 €99
</td>
<td>
20 小时
</td>
</tr>

<tr filter="intermediate">
<td>
🌿
</td>
<td>

[使用 Compose Multiplatform 构建企业级 Android 和 iOS 应用](https://pl-coding.com/cmp-mobile)

视频课程

</td>
<td>
Philipp Lackner

[pl.coding.com](https://pl-coding.com/)

</td>

<td>
使用完整的 Compose Multiplatform 技术栈，从零构建离线优先的大型聊天应用。通过 Ktor 实现 WebSocket 实时通信、Room 实现本地持久化、Koin 实现多模块依赖注入。
</td>
<td>
约 €199
</td>
<td>
34 小时
</td>
</tr>

<tr filter="intermediate">
<td>
🌿
</td>
<td>

[精通 Compose Multiplatform、Android/iOS 开发与测试](https://www.udemy.com/course/ultimate-compose-multiplatform-androidios-testing-kotlin/)

视频课程

</td>
<td>
Hamidreza Sahraei

Udemy

</td>

<td>
完全使用 Compose Multiplatform 构建功能丰富的虚拟加密货币钱包应用。除 Ktor、Room、Koin 等核心库外，还会学习如何编写可靠的单元测试和界面测试，以及如何集成生物识别身份验证等高级平台功能。
</td>
<td>
约 €20
</td>
<td>
8 小时
</td>
</tr>
<!-- END OF INTERMEDIATE BLOCK -->

<!-- ADVANCED BLOCK -->

<tr filter="advanced">
<td>
🌳
</td>
<td>

[Kotlin/Swift 互操作百科](https://github.com/kotlin-hands-on/kotlin-swift-interopedia)

文章

</td>
<td>
JetBrains

GitHub
</td>

<td>
了解与 iOS（Objective-C/Swift）的互操作、SKIE、KMP-NativeCoroutines、弥合语言特性差异的变通方法、Swift 导出和双向互操作。
</td>
<td>
免费
</td>
<td>
2 小时
</td>
</tr>

<tr filter="advanced">
<td>
🌳
</td>
<td>

[面向 Android 和 iOS 的多模块电商应用（KMP）](https://www.udemy.com/course/multi-modular-ecommerce-app-for-android-ios-kmp/)

视频课程

</td>
<td>
Stefan Jovanovic

Udemy
</td>

<td>
体验完整的产品开发周期，从在 Figma 中设计电商应用界面，到使用 Compose Multiplatform 构建共享界面的多模块应用。还将创建并集成完整的后端，使用 Firebase 服务实现身份验证、数据库和自动化云函数。
</td>
<td>
约 €50
</td>
<td>
30 小时
</td>
</tr>

<tr filter="advanced">
<td>
🌳
</td>
<td>

[结合 Kotlin Multiplatform 和 Compose 探索 Ktor](https://www.linkedin.com/learning/exploring-ktor-with-kotlin-multiplatform-and-compose)

视频课程

</td>
<td>
Troy Miles

LinkedIn Learning
</td>

<td>
构建全栈 Kotlin 应用。先创建安全的 Ktor 后端并部署到 AWS，再使用 Kotlin Multiplatform 构建共享代码的原生客户端，调用后端 API。
</td>
<td>
约 $30–$40 / 月
</td>
<td>
2-3 小时
</td>
</tr>

<tr filter="advanced">
<td>
🌳
</td>
<td>

[使用 Kotlin 和 Compose Multiplatform 进行全栈游戏开发](https://www.udemy.com/course/full-stack-game-development-kotlin-compose-multiplatform/)

视频课程

</td>
<td>
Stefan Jovanovic

Udemy
</td>

<td>
使用 Compose Multiplatform 构建完整的 2D 游戏，学习物理模拟、碰撞检测和精灵图动画，并将游戏部署到 Android、iOS、桌面和 Web（通过 Kotlin/Wasm）。
</td>
<td>
约 €99
</td>
<td>
8–10 小时
</td>
</tr>

<tr filter="advanced">
<td>
🌳
</td>
<td>

[Philipp Lackner 全栈系列课程：KMP 与 Spring Boot](https://pl-coding.com/full-stack-bundle)

视频课程

</td>
<td>
Philipp Lackner

[pl.coding.com](https://pl-coding.com/)

</td>

<td>
设计、构建并部署完整的全栈聊天应用。内容包括使用 WebSocket 的多模块 Spring Boot 后端、离线优先的 Compose Multiplatform 客户端（Android、iOS、桌面、Web）以及完整的 CI/CD 流水线。
</td>
<td>
约 €429
</td>
<td>
55 小时
</td>
</tr>

<tr filter="advanced">
<td>
🌳
</td>
<td>

[面向原生移动开发团队的 KMP 指南](https://touchlab.co/kmp-teams-intro)

系列文章

</td>
<td>
Touchlab
</td>

<td>
了解现有原生移动开发团队引入 KMP 的全过程，从争取初步支持、开展技术试点，到采用可持续的实际工作流程扩展共享代码库。
</td>
<td>
免费
</td>
<td>
6–8 小时
</td>
</tr>


<!-- END OF ADVANCED BLOCK -->

<!-- LIB-AUTHORS BLOCK -->

<tr filter="lib-authors">
<td>
🧩
</td>
<td>

[多平台库开发 API 指南](https://kotlinlang.org/docs/api-guidelines-build-for-multiplatform.html)

文档

</td>
<td>
JetBrains
</td>

<td>
遵循关键最佳实践，设计多平台库的公开 API，尽可能复用代码并确保广泛的平台兼容性。
</td>
<td>
免费
</td>
<td>
1–2 小时
</td>
</tr>

<tr filter="lib-authors">
<td>
🧩
</td>
<td>

[创建自己的 Kotlin Multiplatform 库](create-kotlin-multiplatform-library.md)

教程

</td>
<td>
JetBrains
</td>

<td>
使用官方入门模板，设置本地 Maven 发布环境，组织库结构并配置发布流程。
</td>
<td>
免费
</td>
<td>
2–3 小时
</td>
</tr>

<tr filter="lib-authors">
<td>
🧩
</td>
<td>

[使用 Dokka 编写文档](https://kotlinlang.org/docs/dokka-introduction.html)

文档

</td>
<td>
JetBrains
</td>

<td>
使用 Dokka 自动为 KMP 库生成多种格式的专业 API 文档，支持 Kotlin 与 Java 混合项目。
</td>
<td>
免费
</td>
<td>
2–3 小时
</td>
</tr>

<tr filter="lib-authors">
<td>
🧩
</td>
<td>

[KMP 库模板](https://github.com/Kotlin/multiplatform-library-template)

GitHub 模板

</td>
<td>
JetBrains

GitHub
</td>

<td>
使用官方模板快速创建 KMP 库项目，模板已按最佳实践预先配置构建与发布设置。
</td>
<td>
免费
</td>
<td>
1 小时
</td>
</tr>

<tr filter="lib-authors">
<td>
🧩
</td>
<td>

[发布到 Maven Central](multiplatform-publish-libraries-to-maven.md)

教程

</td>
<td>
JetBrains
</td>

<td>
逐步完成将 KMP 库发布到 Maven Central 的全过程，包括设置凭据、配置发布插件和使用 CI 实现自动化。
</td>
<td>
免费
</td>
<td>
3–4 小时
</td>
</tr>

<tr filter="lib-authors">
<td>
🧩
</td>
<td>

[Kotlin Multiplatform 库](https://www.linkedin.com/learning/kotlin-multiplatform-libraries)

视频课程

</td>
<td>
LinkedIn Learning
</td>

<td>
了解创建 KMP 库的完整生命周期，从有效的 API 设计和代码共享策略到最终分发及最佳实践。
</td>
<td>
约 $30–$40 / 月
</td>
<td>
2-3 小时
</td>
</tr>

<!-- END OF LIB-AUTHORS BLOCK -->

</table>
</snippet>

<!-- END OF REVOKED BLOCK -->

</tab>

<tab id="beginner" title="🌱 入门">

<include element-id="source" use-filter="empty,beginner" from="kmp-learning-resources.md"/>

</tab>

<tab id="intermediate" title="🌿 进阶">

<include element-id="source" use-filter="empty,intermediate" from="kmp-learning-resources.md"/>

</tab>

<tab id="advanced" title="🌳 高级">

<include element-id="source" use-filter="empty,advanced" from="kmp-learning-resources.md"/>

</tab>

<tab id="lib-authors" title="🧩 库作者">

<include element-id="source" use-filter="empty,lib-authors" from="kmp-learning-resources.md"/>

</tab>


</tabs>
