# Kotlin Multiplatform 与 Flutter：跨平台开发解决方案

<web-summary>比较 Kotlin Multiplatform 与 Flutter 的界面渲染、代码共享方式和开发工具，了解哪种方案更适合你的项目。</web-summary>

选择跨平台框架时，先想清楚项目需要解决什么问题。团队是想保留现有的原生界面，只共享业务逻辑，还是希望用一套代码构建完整的应用？本文将从这些实际需求出发，比较 Kotlin Multiplatform 与 Flutter。

## 用一套代码构建多平台应用 {id="cross-platform-development-a-unified-approach-to-modern-application-building"}

跨平台开发让多个平台共用一套代码，省去了为每个操作系统重新实现相同功能的工作。除了同时面向 Android 和 iOS 的[移动应用](cross-platform-mobile-development.topic)，Web、桌面端乃至服务端也能采用这种开发方式。

其核心理念在于在确保必要时仍能实现平台专属功能的前提下，最大限度地提升代码的重用率，从而简化开发流程并降低维护成本。这样一来，开发团队就能加快开发周期、降低成本，并保证不同平台之间的兼容性；在当今这个应用类型日益多样的环境中，跨平台开发无疑是一个明智的选择。

## Kotlin Multiplatform 与 Flutter：简化跨平台开发流程 {id="kotlin-multiplatform-and-flutter-streamlining-development-across-platforms"}

Flutter 和 Kotlin Multiplatform 是两种非常流行的跨平台技术，它们能够显著简化在不同平台上开发应用的过程。

### Flutter {id="flutter"}

[Flutter](https://flutter.dev/)是一个开源框架，它允许人们使用同一个代码库来构建能够在多个平台上运行的、经过原生编译的应用。通过这个框架，你可以为 Android、iOS、网页、桌面端（Windows、macOS、Linux）以及嵌入式系统创建丰富的应用体验——所有这些都需要使用同一个共享的代码库来实现。Flutter 应用是用 Dart 编程语言编写的，而 Google 也支持并正在使用 Flutter 这一技术。

[Flutter 1.0](https://developers.googleblog.com/en/flutter-10-googles-portable-ui-toolkit/)最初于 2014 年以“Sky”为名称被推出，而其在 2018 年 12 月的 Flutter Live 活动中才正式被正式宣布问世。

Flutter 开发者社区规模庞大且非常活跃，能够持续为该技术提供改进与支持。Flutter 允许开发者使用 Flutter 及 Dart 生态系统中其他人贡献的共享包。

### Kotlin Multiplatform {id="kotlin-multiplatform"}

[Kotlin Multiplatform](https://www.jetbrains.com/kotlin-multiplatform/)（基于 KMP 的技术）是由 JetBrains 开发的一款开源技术。它允许开发者为 Android、iOS、Web、桌面平台（Windows、macOS、Linux）以及服务器端创建应用，从而使开发者能够在这些平台上高效地复用 Kotlin 代码，同时依然享受原生编程带来的诸多优势。

使用 Kotlin Multiplatform，你有多种选择：既可以共享除应用入口代码之外的所有代码，也可以仅共享某一部分逻辑（比如与网络或数据库相关的模块），或者在保持用户界面原生特性的同时共享业务逻辑。

![Kotlin Multiplatform 是一种能够让你将多达 100%的代码重新利用的技术](kmp-logic-and-ui.svg){ width="700" }

Kotlin Multiplatform 最初是在 2017 年随 Kotlin 1.2 版本推出的。2023 年 11 月，Kotlin Multiplatform 正式进入稳定阶段。在 2024 年的 Google I/O 大会上，Google 宣布将[支持 Kotlin Multiplatform](https://android-developers.googleblog.com/2024/05/android-support-for-kotlin-multiplatform-to-share-business-logic-across-mobile-web-server-desktop.html)，从而实现在 Android 和 iOS 平台上共享业务逻辑的功能。

如果你想了解更多关于 Kotlin Multiplatform 的发展方向，可以阅读我们的博客文章[Kotlin Multiplatform 与 Compose Multiplatform 的未来发展方向是什么？](https://blog.jetbrains.com/kotlin/2025/08/kmp-roadmap-aug-2025/)。

[![了解 Kotlin Multiplatform](discover-kmp.svg){width="500"}](https://www.jetbrains.com/kotlin-multiplatform/)

#### Compose Multiplatform {id="compose-multiplatform"}

你可以使用 JetBrains 开发的现代声明式框架[Compose Multiplatform](https://www.jetbrains.com/compose-multiplatform/)来为多个平台编写通用的用户界面代码。该框架基于 Kotlin Multiplatform 以及 Google 的 Jetpack Compose 构建而成。

Compose Multiplatform 目前支持[在 iOS 平台上运行稳定](https://blog.jetbrains.com/kotlin/2025/05/compose-multiplatform-1-8-0-released-compose-multiplatform-for-ios-is-stable-and-production-ready/)、Android 和桌面端版本，而 Web 版本仍处于测试阶段。

[![探索 Compose Multiplatform](explore-compose.svg){width="500"}](https://www.jetbrains.com/compose-multiplatform/)

我们专门撰写的这篇文章详细阐述了[Compose Multiplatform 与 Jetpack Compose 之间的关系](compose-multiplatform-and-jetpack-compose.md)，并重点指出了它们之间的主要区别。

### Kotlin Multiplatform 与 Flutter：概述 {id="kotlin-multiplatform-and-flutter-an-overview"}

<table style="both">
    <tr>
        <td></td>
        <td><b>Kotlin Multiplatform</b></td>
        <td><b>Flutter</b></td>
    </tr>
    <tr>
        <td><b>开发者</b></td>
        <td>JetBrains</td>
        <td>Google</td>
    </tr>
    <tr>
        <td><b>语言</b></td>
        <td>Kotlin</td>
        <td>Dart</td>
    </tr>
    <tr>
        <td><b>灵活性与代码复用性</b></td>
        <td>你可以根据需要共享代码库中的任何部分，无论是业务逻辑还是用户界面，共享的比例可以从 1%到 100%不等。</td>
        <td>可以控制应用中的每一个像素，从而打造出定制化且具有适应性的设计；同时，所有平台上的代码都可以实现 100%的共享。</td>
    </tr>
    <tr>
        <td><b>包、依赖关系以及生态系统</b></td>
        <td>可从 <a href="https://central.sonatype.com/">Maven Central</a> 等仓库获取软件包。
            <p><a href="https://klibs.io">klibs.io</a> 便于查找 KMP 库。</p>
            <p>这份<a href="https://github.com/terrakok/kmp-awesome">清单</a>列出了一些热门的 KMP 库和工具。</p> </td>
        <td>可从 <a href="https://pub.dev/">pub.dev</a> 获取软件包。</td>
    </tr>
    <tr>
        <td><b>构建工具</b></td>
        <td>Gradle（对于针对苹果设备开发的应用，还需要搭配 Xcode 使用）。</td>
        <td>Flutter 命令行工具（其内部实际上使用了 Gradle 和 Xcode）。</td>
    </tr>
    <tr>
        <td><b>代码共享</b></td>
        <td>Android、iOS、网页端、桌面端以及服务器端。</td>
        <td>Android、iOS、网页端、桌面端以及嵌入式设备。</td>
    </tr>
    <tr>
        <td><b>编译</b></td>
        <td>可编译为适用于桌面端和 Android 的 JVM 字节码、适用于 Web 环境的 JavaScript 或 Wasm 代码，以及适用于原生平台的平台专属二进制文件。</td>
        <td>调试版本是通过虚拟机来执行 Dart 代码的。
        <p>发布构建会为原生平台生成平台专属二进制文件，为 Web 生成 JavaScript 或 Wasm 文件。</p>
        </td>
    </tr>
    <tr>
        <td><b>与原生 API 的交互</b></td>
        <td>通过<a href="multiplatform-expect-actual.md">预期声明与实际声明</a>，可在 Kotlin 代码中直接访问原生 API。</td>
        <td>可通过<a href="https://docs.flutter.dev/platform-integration/platform-channels">平台通道</a>与宿主平台通信。</td>
    </tr>
    <tr>
        <td><b>用户界面渲染</b></td>
        <td><a href="https://www.jetbrains.com/compose-multiplatform/">Compose Multiplatform</a> 基于 Google 的 Jetpack Compose，利用与 OpenGL、ANGLE（该技术能将 OpenGL ES 2 或 3 的相关调用转换为原生 API）、Vulkan 以及 Metal 兼容的 Skia 引擎，这种技术可以用于实现跨平台的 UI 共享。</td>
        <td>Flutter 组件由专用的 <a href="https://docs.flutter.dev/perf/impeller">Impeller 渲染引擎</a>绘制到屏幕上。根据平台和设备的不同，该引擎会通过 Metal、Vulkan 或 OpenGL 直接与 GPU 通信。</td>
    </tr>
    <tr>
        <td><b>UI 开发的迭代过程</b></td>
        <td>即使在通用代码中也可以预览界面。
        <p>借助 <a href="compose-hot-reload.md">Compose 热重载</a>，你可以即时查看界面变化，无需重启应用，也不会丢失当前状态。</p></td>
        <td>VS Code 和 Android Studio 都提供了相应的插件。</td>
    </tr>
    <tr>
        <td><b>使用这项技术的公司</b></td>
        <td><a href="https://www.forbes.com/sites/forbes-engineering/2023/11/13/forbes-mobile-app-shifts-to-kotlin-multiplatform/">Forbes</a>、<a href="https://www.youtube.com/watch?v=z-o9MqN86eE">Todoist</a>、<a href="https://medium.com/mcdonalds-technical-blog/mobile-multiplatform-development-at-mcdonalds-3b72c8d44ebc">麦当劳</a>、<a href="https://www.youtube.com/watch?v=5sOXv-X43vc">Google Workspace</a>、<a href="https://www.youtube.com/watch?v=hZPL8QqiLi8">Philips</a>、<a href="https://raymondctc.medium.com/adopting-kotlin-multiplatform-mobile-kmm-on-9gag-app-dfe526d9ce04">9GAG</a>、<a href="https://kotlinlang.org/lp/multiplatform/case-studies/baidu">Baidu</a>、<a href="https://kotlinlang.org/lp/multiplatform/case-studies/autodesk/">Autodesk</a>、<a href="https://touchlab.co/">TouchLab</a>、<a href="https://www.youtube.com/watch?v=YsQ-2lQYQ8M">Instabee</a> 等。更多示例见 <a href="https://kotlinlang.org/case-studies/?type=multiplatform">KMP 案例研究</a>。</td>
        <td><a href="https://flutter.dev/showcase/xiaomi">Xiaomi</a>、<a href="https://flutter.dev/showcase/wolt">Wolt</a>、<a href="https://flutter.dev/showcase/universal-studios">Universal Studios</a>、<a href="https://flutter.dev/showcase/alibaba-group">Alibaba Group</a>、<a href="https://flutter.dev/showcase/bytedance">ByteDance</a>、<a href="https://www.geico.com/techblog/flutter-as-the-multi-channel-ux-framework/">Geico</a>、<a href="https://flutter.dev/showcase/ebay">eBay Motors</a>、<a href="https://flutter.dev/showcase/google-pay">Google Pay</a>、<a href="https://flutter.dev/showcase/so-vegan">So Vegan</a> 等。更多示例见 <a href="https://flutter.dev/showcase">Flutter 应用展示</a>。</td>
    </tr>
</table>

[![了解全球各类企业如何运用 Kotlin Multiplatform 进行跨平台开发，从而实现实际应用案例](kmp-use-cases-1.svg){width="500"}](https://www.jetbrains.com/help/kotlin-multiplatform-dev/case-studies.html)

你也可以阅读 Google 发布的博客文章《[让开发者更轻松地实现跨平台开发](https://developers.googleblog.com/en/making-development-across-platforms-easier-for-developers/)》，这篇文章为如何为你的项目选择合适的技术栈提供了指导建议。

如果你还想进一步了解 Kotlin Multiplatform 与 Flutter 之间的区别，也可以观看 Philipp Lackner 制作的[KMP 与 Flutter 的对比视频](https://www.youtube.com/watch?v=dzog64ENKG0)。在这段视频中，他针对代码共享、UI 渲染、性能以及这两种技术的未来发展等方面，分享了一些很有意义的见解。

通过仔细分析你具体的业务需求、目标以及各项任务，你就可以找到最能满足这些要求的跨平台解决方案。




