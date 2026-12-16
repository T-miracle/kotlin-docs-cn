[//]: # (title: 采用 Kotlin Multiplatform 的十个理由)

<web-summary>从真实项目看 Kotlin Multiplatform 如何减少重复开发、复用现有代码并保留各平台的原生体验。</web-summary>

为多个平台开发应用时，团队既要避免重复工作，又要保留用户熟悉的原生体验。Kotlin Multiplatform（KMP）允许团队决定共享哪些代码、在哪些地方保留平台专属实现。

本文结合企业的实际经验，介绍你可以在新项目和现有项目中尝试 KMP 的十个理由。

**采用率正在稳步上升：** 根据最近两次[开发者生态系统调查](https://devecosystem-2025.jetbrains.com/)的数据，Kotlin Multiplatform 的使用率在短短一年内增长了一倍多——从 2024 年的 7% 上升到 2025 年的 18%。

![在最近两次针对开发者生态系统的调查中，使用 KMP 的比例从 2024 年的 7% 上升到了 2025 年的 18%](kmp-growth-deveco.svg){width=700}

## 为什么值得在项目中尝试 Kotlin Multiplatform {id="why-you-should-try-kotlin-multiplatform-in-your-projects"}

无论你是希望提升开发效率，还是想探索新技术，这篇文章都会对你有所帮助。它详细介绍了 Kotlin Multiplatform 所带来的一些实际优势，比如简化开发流程、支持多种平台，以及提供完善的工具生态系统。此外，文中还包含了来自真实企业的案例分析。

1. [Kotlin Multiplatform 能帮助你避免代码重复](#1-kotlin-multiplatform-helps-you-avoid-code-duplication)
2. [Kotlin Multiplatform 支持众多平台](#2-kotlin-multiplatform-supports-an-extensive-list-of-platforms)
3. [Kotlin 提供了简化的代码共享机制](#3-kotlin-provides-simplified-code-sharing-mechanisms)
4. [Kotlin Multiplatform 支持灵活的多平台开发](#4-kotlin-multiplatform-allows-for-flexible-multiplatform-development)
5. [使用 Kotlin Multiplatform 共享界面代码](#5-with-the-kotlin-multiplatform-solution-you-can-share-ui-code)
6. [你可以在现有项目以及新项目中使用 Kotlin Multiplatform](#6-you-can-use-kotlin-multiplatform-in-existing-and-new-projects)
7. [使用 Kotlin Multiplatform 逐步共享代码](#7-with-kotlin-multiplatform-you-can-start-sharing-your-code-gradually)
8. [Kotlin Multiplatform 提供了强大的工具支持](#9-kotlin-multiplatform-provides-powerful-tooling-support)
9.  [Kotlin Multiplatform 拥有庞大且乐于互助的社区](#10-kotlin-multiplatform-boasts-a-large-and-supportive-community)
10. [Kotlin Multiplatform 提供了强大的工具支持](#9-kotlin-multiplatform-provides-powerful-tooling-support)

### 1. Kotlin Multiplatform 能减少重复编码 {id="1-kotlin-multiplatform-helps-you-avoid-code-duplication"}

中国最大的中文搜索引擎[Baidu](https://kotlinlang.org/case-studies/baidu/)推出了针对年轻用户的应用_Wonder App_。在开发这款应用的过程中，他们遇到了以下一些问题：

* 应用体验存在差异：Android 版本的应用与 iOS 版本的应用在功能表现上存在不同。
* 验证业务逻辑的成本过高：使用相同业务逻辑的 iOS 和 Android 开发者所完成的工作都需要单独进行验证，因此导致了高昂的成本。
* 高昂的升级与维护成本：重复实现相同的业务逻辑不仅复杂，而且耗时较长，因此大大增加了该应用的成本。

百度团队决定尝试使用 Kotlin Multiplatform，首先从统一数据层入手：包括数据模型、RESTful API 请求、JSON 数据解析以及缓存逻辑等方面。

于是，他们决定采用模型-视图-意图（MVI）这种用户界面设计模式，因为这种模式能够帮助你将界面逻辑与 Kotlin Multiplatform 完美结合。同时，他们还实现了低级数据、处理逻辑以及 UI 处理逻辑的共享。 

这次实验取得了非常成功的结果，具体表现为以下几点：

* 在他们的 Android 应用和 iOS 应用中，能够提供一致的使用体验。
* 他们的维护及测试成本因此得到了降低。
* 该团队的工作效率得到了显著提升。

Booking.com [面临类似的挑战](https://kotlinlang.org/case-studies/#booking)，因此决定使用 KMP 将他们在 Android 和 iOS 平台上的 A/B 测试逻辑整合到同一个共享代码库中。正如 Android 首席开发工程师 Diego Gómez Olvera 所说：“KMP 在 iOS 平台上的表现非常出色，这证明了它是我们团队一个可行且适合长期使用的解决方案。”

[![了解 Kotlin Multiplatform 在现实世界中的应用案例](kmp-use-cases-1.svg){width="500"}](https://kotlinlang.org/case-studies/)

### 2. Kotlin Multiplatform 支持多种平台 {id="2-kotlin-multiplatform-supports-an-extensive-list-of-platforms"}

Kotlin Multiplatform 的一个主要优势在于它对多种平台的广泛支持，这使得它成为开发者非常实用的选择。这些平台包括 Android、iOS、桌面端、Web（JavaScript 和 WebAssembly）以及服务器端（Java 虚拟机）。

_Quizlet_ 是一个用测验帮助用户学习和练习的热门教育平台，也是展示 Kotlin Multiplatform 优势的[另一个案例](https://kotlinlang.org/case-studies/#quizlet)。该平台的月活跃用户约为 5000 万，其中约 1000 万使用 Android。其应用在 Apple App Store 的教育类应用中位居前十。

Quizlet 团队尝试过使用 JavaScript、React Native、C++、Rust 和 Go 等技术，但遇到了诸多挑战，包括性能问题、稳定性问题以及不同平台上的实现差异。最终，他们决定选择 Kotlin Multiplatform 来开发适用于 Android、iOS 和网页平台的版本。下面来看看使用 KMP 为 Quizlet 团队带来了哪些好处：

* 在对象序列化过程中，可以使用更类型安全的 API。
* 在 iOS 平台上，该评分算法的运行速度比使用 JavaScript 时快 25%。
* Android 应用的体积从 18MB 减少到了 10MB。
* 提升了开发者的使用体验。
* 包括 Android 开发者、iOS 开发者、后端开发者以及 Web 开发者在内的团队成员，都对编写共享代码表现出了更大的兴趣。

[![开始使用 Kotlin Multiplatform](get-started-with-kmp.svg){width="500"}](get-started.topic)

### 3. Kotlin 提供了简化代码共享的机制 {id="3-kotlin-provides-simplified-code-sharing-mechanisms"}

在编程语言领域，Kotlin 以其务实的设计理念而脱颖而出，这意味着它优先考虑以下特性：

* **可读性重于简洁性**。虽然简洁的代码很吸引人，但 Kotlin 明白清晰性才是最重要的。其目的并非仅仅是为了缩短代码长度，而是要消除那些不必要的冗余代码，从而提升代码的可读性和可维护性。

* **代码复用胜过单纯追求表达能力**。这不仅仅意味着要解决众多问题，更重要的是要识别出各种通用模式，并创建可复用的库。通过利用现有的解决方案并提取其中的共性，Kotlin 能够帮助开发者最大限度地提升代码的效率。

* **互操作性优于创新性**。Kotlin 并没有试图重新发明轮子，而是选择了与 Java 等成熟语言保持兼容性。这种[互操作性](https://kotlinlang.org/docs/java-interop.html)不仅使得 Kotlin 能够无缝融入庞大的 Java 生态系统，还便于人们借鉴以往的经验和成熟的实践方法。

* **安全性和工具支持优先于类型系统的健全性**。Kotlin 使开发者能够尽早发现错误，从而确保程序不会陷入无效状态。通过在编译阶段或在集成开发环境中编写代码时检测问题，Kotlin 显著提升了软件的可靠性，有效降低了运行时出现错误的风险。

关键在于，Kotlin 对可读性、复用性、互操作性以及安全性的重视，使得这种语言成为开发者极具吸引力的选择，同时也显著提升了他们的开发效率。

### 4. Kotlin Multiplatform 支持灵活的多平台开发 {id="4-kotlin-multiplatform-allows-for-flexible-multiplatform-development"}

借助 Kotlin Multiplatform，开发者不再需要在原生开发与跨平台开发之间做出选择。他们可以自行决定哪些代码部分应该共享，哪些部分应该使用原生方式来实现。

在 Kotlin Multiplatform 出现之前，开发者必须使用原生代码来编写所有程序。

![在 Kotlin Multiplatform 出现之前：所有代码都必须使用原生方式编写](kmp-before-new.svg){width=700}

Kotlin Multiplatform 允许你根据自己项目的需求来选择合适的代码共享方式。

1) [同时共享逻辑代码与用户界面代码](compose-multiplatform-new-project.md)：为了实现最大的代码复用率并加快开发进度，你可以通过将 Kotlin Multiplatform 与 [Compose Multiplatform](https://www.jetbrains.com/compose-multiplatform/) 结合起来，不仅共享业务逻辑和展示逻辑，还能共享用户界面代码。这样一来，你就可以在 Android、iOS、桌面端以及网页环境中维护统一的代码库，同时根据需要在不同平台上集成特定的 API。这种开发方式有助于简化开发流程，并确保应用在各种平台上的表现都保持一致。

2) [在保留原生用户界面的同时共享逻辑](multiplatform-upgrade-app.md)：如果平台专属的视觉效果或用户体验的准确性是优先考虑的因素，那么你可以选择仅共享数据和业务逻辑。采用这种结构，每个平台都可以保留自己的原生用户界面层，同时享受到统一、一致的逻辑实现方式。对于那些希望减少重复工作而又不想改变现有用户界面开发流程的团队来说，这种方法非常适用。

3) [逐步引入部分逻辑](multiplatform-ktor-sqldelight.md)：通过逐步引入某些特定的逻辑模块，比如验证机制、业务计算逻辑或认证流程，也可以逐步引入 Kotlin Multiplatform。当你希望在不进行大规模架构调整的情况下提升跨平台的一致性和稳定性时，这种做法非常适用。

![借助 Kotlin Multiplatform 和 Compose Multiplatform，开发者可以共享业务逻辑、展示逻辑，甚至是用户界面逻辑](kmp-after-new.svg){width=700}

除了平台专属代码之外，几乎所有代码都可以共享。

### 5. 使用 Kotlin Multiplatform，你可以共享 UI 代码 {id="5-with-the-kotlin-multiplatform-solution-you-can-share-ui-code"}

JetBrains 提供了[Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/)，这是一个基于 Kotlin 和 Jetpack Compose 开发的声明式框架，可用于在包括 Android（通过 Jetpack Compose 实现）、iOS、桌面端以及 Web 端在内的多个平台上共享用户界面。2025 年 5 月，Compose Multiplatform for iOS 版本正式达到了稳定状态，这意味着所有核心 API 都已正式具备生产环境使用能力。

索尼[使用了 Compose Multiplatform](https://kotlinlang.org/case-studies/#sony)来让他们的 LinkBuds 配套应用 Sony Sound Connect 在 Android 和 iOS 平台上使用相同的用户界面。在从 React Native 切换之后，94%的代码被迁移到了 Kotlin 中，由六名工程师负责这两个平台上的版本更新工作。该应用目前被全球数百万用户使用，并且[在 2026 年获得了 iF 设计奖](https://ifdesign.com/en/winner-ranking/project/sony-sound-connect/758473)。

有一个名为[ImageViewer App](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/imageviewer)的官方 Compose Multiplatform 示例，该应用可在 Android、iOS、桌面端和网页环境中运行，并且能够与地图、摄像头等原生组件进行集成。此外，还有一个社区开发的示例，即[纽约时报应用](https://github.com/xxfast/NYTimes-KMP)的克隆版本，这个应用甚至可以在智能手表操作系统 Wear OS 上运行。你可以通过查看这份[Kotlin Multiplatform 与 Compose Multiplatform 示例列表](multiplatform-samples.md)来了解更多相关案例。

[![探索 Compose Multiplatform](explore-compose.svg){width="500"}](https://www.jetbrains.com/compose-multiplatform/)

### 6. 你可以在已有项目和新项目中使用 Kotlin Multiplatform {id="6-you-can-use-kotlin-multiplatform-in-existing-and-new-projects"}

让我们来看以下两种情况：

* **在已有项目中使用 KMP**

  再举一个例子，百度的 Wonder App 就是这样的。该团队原本已经开发了 Android 版和 iOS 版的应用，之后他们将这两款应用的逻辑进行了统一。随后，他们逐步将更多的库和逻辑整合到一起，最终实现了跨平台的统一代码库。

* **在新项目中使用 KMP**

  社交媒体网站 _9GAG_ 试过 Flutter 和 React Native 等技术，最终[选择了 Kotlin Multiplatform](https://kotlinlang.org/case-studies/#9gag)，从而让应用在两个平台上表现一致。团队先开发 Android 应用，再将 Kotlin Multiplatform 项目作为依赖项引入 iOS。

### 7. 可以逐步引入共享代码 {id="7-with-kotlin-multiplatform-you-can-start-sharing-your-code-gradually"}

你可以从简单的内容开始逐步进行改造，比如先处理常量这类基础元素，然后再逐步引入诸如电子邮件验证这类常见的功能。当然，你也可以编写或迁移自己的业务逻辑代码，例如交易处理流程或用户认证机制等等。

> 我们与 Google 团队合作，以 Jetcaster 为例，编写了一份实用的迁移指南。该指南附带一个代码仓库，其中每一次提交都代表了代码的一个可运行状态。[了解如何逐步将项目从 Android 平台迁移到 Kotlin Multiplatform 平台](migrate-from-android.md)。
{style="note"}

### 8. 全球许多知名企业已经在使用 Kotlin Multiplatform {id="8-kotlin-multiplatform-is-already-used-by-global-companies"}

全球许多大型企业都在使用 KMP，其中包括多邻国、Booking.com、索尼、Google、福布斯、飞利浦、Cash App、哔哩哔哩、Meetup 等等。你可以在[案例研究页面](https://kotlinlang.org/case-studies/?type=multiplatform)上阅读这些企业的应用经验。


2023 年 11 月，JetBrains 宣布 Kotlin Multiplatform 现已进入稳定版本阶段，这一消息吸引了更多企业和团队对这项技术的关注。在 2024 年的 Google I/O 大会上，Google 宣布了[对使用 Kotlin Multiplatform 的官方支持](https://android-developers.googleblog.com/2024/05/android-support-for-kotlin-multiplatform-to-share-business-logic-across-mobile-web-server-desktop.html)这一技术，旨在实现 Android 与 iOS 之间的业务逻辑共享。

### 9. Kotlin Multiplatform 提供了强大的工具支持 {id="9-kotlin-multiplatform-provides-powerful-tooling-support"}

在处理 Kotlin Multiplatform 项目时，你能够使用各种强大的工具来辅助工作。

* **IntelliJ IDEA**。你可以安装[Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)，该插件为 iOS 应用提供了基本的启动和调试功能，还能进行预编译环境检查，以及具备其他许多实用的 KMP 功能。
* **Android Studio**。Android Studio 也是用于 Kotlin Multiplatform 开发的另一个稳定工具。你可以安装相同的 Kotlin Multiplatform IDE 插件，从而获得基本的 iOS 应用启动与调试支持、编译前的环境检查功能，以及其他多平台开发工具。* **Compose 热重载功能**：[Compose 热重载功能](compose-hot-reload.md)允许你在开发 Kotlin Multiplatform 项目时，快速进行 UI 设计的修改与测试。目前，该功能仅适用于那些包含桌面目标平台且兼容 Java 21 或更低版本的项目。

![Compose 热重载功能](compose-hot-reload.animated.gif){width=500 preview-src="compose-hot-reload.png"}

* **Xcode**。苹果提供的这款集成开发环境可用于开发 Kotlin Multiplatform 应用中的 iOS 部分。Xcode 是 iOS 应用开发的标准工具，它提供了大量用于编码、调试和配置的工具。不过，Xcode 仅适用于 Mac 系统。

### 10. Kotlin Multiplatform 拥有庞大且乐于互助的社区 {id="10-kotlin-multiplatform-boasts-a-large-and-supportive-community"}

Kotlin 以及 Kotlin Multiplatform 拥有非常活跃的社区。以下是一些你可以找到答案的地方，无论你有什么疑问，都可以在这里得到解答。

* [Kotlinlang Slack 工作区](https://slack-chats.kotlinlang.org/)。这个工作区拥有大约 60,000 名成员，其中有一些专门用于跨平台开发的频道，例如[#multiplatform](https://slack-chats.kotlinlang.org/c/multiplatform)、[#compose](https://slack-chats.kotlinlang.org/c/compose)和 [#compose-ios](https://slack-chats.kotlinlang.org/c/compose-ios)。
* [Kotlin X](https://twitter.com/kotlin)。在这里，你可以快速了解到专家们的见解以及最新动态，其中还包括许多跨平台开发技巧。
* [Kotlin YouTube 频道](https://www.youtube.com/channel/UCP7uiEZIqci43m22KDl0sNw)。我们的 YouTube 频道为视觉学习者提供了实用教程、与专家进行的直播节目以及其他优质的教育资源。
* [Kodee 的 Kotlin 资讯汇总](https://lp.jetbrains.com/subscribe-to-kotlin-news/)。如果你想及时了解 Kotlin 以及 Kotlin Multiplatform 生态系统的最新动态，那就订阅我们的定期通讯吧！

Kotlin Multiplatform 生态系统正在蓬勃发展，全球众多 Kotlin 开发者都在积极为之贡献力量。为了帮助社区更好地应对这一不断扩展的发展趋势，[klibs.io](http://klibs.io)提供了一个精心整理的 Kotlin Multiplatform 库目录，这使得人们能够更轻松地找到适用于常见使用场景的可靠解决方案。

下图展示了每年创建的 Kotlin Multiplatform 库的数量：

![每年创建的 Kotlin Multiplatform 库数量](kmp-libs-over-years.png){width=700}

从图中可以看出，新增库的数量在 2021 年大幅增长，此后持续攀升。

## Kotlin Multiplatform 与其他跨平台技术有何不同？ {id="why-choose-kotlin-multiplatform-over-other-cross-platform-technologies"}

在面对各种[不同的跨平台解决方案](cross-platform-frameworks.topic)时，仔细权衡它们的优缺点是非常重要的。你还可以了解 Kotlin Multiplatform 与其他技术（包括[React Native](kotlin-multiplatform-react-native.topic)和[Flutter](kotlin-multiplatform-flutter.md)）之间的对比情况。

以下是说明为什么 Kotlin Multiplatform 可能是你理想选择的几个关键原因：

* **优秀的工具支持，使用起来非常方便**。Kotlin Multiplatform 基于 Kotlin 开发，为开发者提供了出色的工具支持以及便捷的使用体验。
* **原生编程**。使用原生方式编写代码非常方便。得益于[预期声明与实际声明](multiplatform-expect-actual.md)，你可以让你的多平台应用能够访问平台专属的 API。
* **出色的跨平台性能**。用 Kotlin 编写的共享代码会针对不同的目标平台被编译成不同的输出格式：对于 Android，会生成 Java 字节码；而对于 iOS，则会生成原生二进制文件。这样的处理方式能够确保应用在所有平台上都能保持良好的性能。
* **基于人工智能的代码生成技术**。借助 JetBrains 开发的编码辅助工具[Junie](https://www.jetbrains.com/junie/)，你可以通过代码生成来加速多平台开发进程——该工具能够帮助你在共享代码以及平台专属代码之间实现更高效的工作流程。

如果你已经决定尝试使用 Kotlin Multiplatform，那么最快的入门方式就是使用[Kotlin Multiplatform 向导](https://kmp.jetbrains.com)。该向导能帮助你在几分钟内为所选择的平台及目标配置一个新的项目。以下是一些指导你初期使用的建议：

* **从小处着手**。先从一些简单的共享组件或常量开始，让团队逐渐熟悉 Kotlin Multiplatform 的工作流程及其带来的好处。
* **制定计划**。制定一份明确的实验计划，提出预期的实验结果以及实施和分析的方法。明确参与编写共享代码的人员职责，并建立有效的工作流程来分发各项修改内容。
* **进行回顾与分析**。与你的团队一起召开回顾会议，评估该实验的成功程度，并找出其中存在的挑战或需要改进的地方。如果这种方法对你有效，你或许可以考虑扩大其应用范围，共享更多代码；如果效果不佳，你就需要弄清楚为什么这个实验会失败。

[![亲身体验 Kotlin Multiplatform 的强大功能吧！现在就开始使用吧](see-kmp-in-action.svg){width="500"}](https://www.jetbrains.com/help/kotlin-multiplatform-dev/get-started.html)

## 下一步 {id="where-to-go-next"}

根据你希望共享的代码量不同，Kotlin Multiplatform 提供了两种主要方案——每种方案都配有相应的教程，帮助你快速入门：

- [共享逻辑与用户界面](https://kotlinlang.org/docs/multiplatform/compose-multiplatform-create-first-app.html) — 使用 Compose Multiplatform，通过共享的业务逻辑与用户界面来构建你的应用。
- [具有原生用户界面的共享逻辑](https://kotlinlang.org/docs/multiplatform/multiplatform-create-first-app.html) — 你可以使用共享的业务逻辑来构建你的应用，同时确保每个平台都能提供原生用户界面。

如果你正在处理一个现有的项目，可以学习如何逐步[将项目从 Android 迁移到 Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/migrate-from-android.html)，或者阅读这份关于[如何向团队介绍 Kotlin Multiplatform 的详细指南](https://kotlinlang.org/docs/multiplatform/multiplatform-introduce-your-team.html)。如你所见，许多大型企业已经在成功使用 Kotlin Multiplatform 来构建具有原生界面的高性能跨平台应用，并且能够有效地在这些应用中复用代码。 
同时还能保留原生编程所带来的各种优势。

## 常见问题解答 {id="frequently-asked-questions"}

### Kotlin Multiplatform 和 Compose Multiplatform 有什么区别？ {id="what-s-the-difference-between-kotlin-multiplatform-and-compose-multiplatform"}

Kotlin Multiplatform 是一种基础技术，它使你能够将业务逻辑、网络代码以及数据模型等代码共享到 Android、iOS、桌面应用、Web 应用以及服务器端平台中。Compose Multiplatform 是一个独立的、可选的 UI 框架，它建立在 Kotlin Multiplatform 的基础上，同样允许你使用与 Jetpack Compose 相同的声明式 API 来共享 UI 代码。

你可以不使用 Compose Multiplatform 来使用 Kotlin Multiplatform，这样在每个平台上都能获得完全原生的用户界面。

### 共享代码的性能与原生实现相比如何？ {id="does-sharing-code-hurt-performance-compared-to-fully-native-development"}

不会。Kotlin 代码会被编译成对应平台的原生格式：对于 Android 来说就是 Java 字节码，而对于 iOS 来说则是原生二进制文件。由于不存在运行时桥接层或解释器，因此其性能与为每个平台专门编写的原生代码相当。

### 使用 Kotlin Multiplatform 是否需要掌握 Swift 或 Objective-C？ {id="do-i-need-to-know-swift-or-objective-c-to-work-with-kotlin-multiplatform"}

这不适用于共享代码层。共享模块是完全用 Kotlin 编写的，因此 Android 开发者可以在不学习 Swift 的情况下为这些模块做出贡献。而 iOS 开发者则可以将这些共享模块视为普通的框架来使用，继续像往常一样用 Swift 编写他们的原生用户界面。

然而，团队中必须有人熟悉 iOS，以便进行平台专属的开发工作以及处理与 Xcode 相关的项目部分。关于如何合理分配职责，可参考[团队介绍指南](https://kotlinlang.org/docs/multiplatform/multiplatform-introduce-your-team.html)中的建议。

### Kotlin Multiplatform 是否已成熟到可用于生产环境？ {id="is-kotlin-multiplatform-mature-enough-to-use-in-real-projects"}

是的。Kotlin Multiplatform 在 2023 年 11 月达到了稳定版本状态，而专为 iOS 开发的 Compose Multiplatform 则在 2025 年 5 月也成为了稳定版本。开发者对这两种技术的使用率在短短一年内增长了一倍多——从 2024 年的 7% 上升到了 2025 年的 18%——包括 Duolingo、Booking.com、索尼、哔哩哔哩、飞利浦、Cash App、百度以及 Quizlet 在内的许多公司都已经将 Kotlin Multiplatform 应用于实际开发中多年了。
