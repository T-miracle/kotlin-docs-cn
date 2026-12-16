[//]: # (title: 如何向团队介绍多平台移动开发)

<web-summary>从团队的顾虑出发，用案例和示例项目评估 Kotlin Multiplatform，并陪伴团队完成迁移。</web-summary>

将新技术和工具引入一个组织的过程中会遇到诸多挑战。你该如何帮助你的团队采用[多平台移动应用开发模式](cross-platform-mobile-development.topic)，从而优化并简化工作流程呢？以下是一些建议和最佳实践，可帮助你有效地让团队了解[Kotlin Multiplatform (KMP)](https://www.jetbrains.com/kotlin-multiplatform/)——这项由 JetBrains 开发的开源技术。它能够让开发者[在多个平台上共享代码](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html)，同时依然享受原生编程带来的诸多优势。

* [从同理心开始](#start-with-empathy)
* [了解 Kotlin Multiplatform 的工作原理](#explain-how-kotlin-multiplatform-works)
* [用案例说明多平台开发的价值](#use-case-studies-to-demonstrate-the-value-of-multiplatform-development)
* [用示例项目验证可行性](#offer-proof-by-creating-a-sample-project)
* [准备回答团队对多平台开发的疑问](#prepare-for-questions-about-multiplatform-development-from-your-team)
* [为适应新技术的团队提供支持](#support-your-team-during-the-adaptation-period)

## 首先要具备同理心 {id="start-with-empathy"}

软件开发是一项团队合作的项目，每一个关键决策都需要得到所有团队成员的认可。任何跨平台技术的应用都会对移动应用开发过程产生重大影响。因此，在开始将 Kotlin Multiplatform 整合到你的项目中之前，你需要先向团队介绍这项技术，并引导他们了解为什么采用它才是值得的。

了解参与你所在项目的人员是实现成功集成的第一步。你的上司负责在尽可能短的时间内交付质量最高的功能；对他们来说，任何新技术都意味着风险。而你的同事们则有着不同的视角——他们拥有使用“原生”技术栈构建应用的丰富经验，他们知道如何编写用户界面代码与业务逻辑，如何处理各种依赖关系，如何在集成开发环境中进行测试与调试，而且他们也已经熟悉了相关编程语言。因此，切换到另一种技术生态系统总是会带来不便，因为这意味着他们必须离开自己熟悉的领域。

鉴于上述种种情况，在倡导采用 Kotlin Multiplatform 时，你需要做好面对诸多偏见并回答各种问题的准备。在推进这一决策的过程中，千万不要忘记你的团队真正需要什么。以下一些建议或许能帮助你为这一提案做好充分准备。

**总结：** 要成功应用 Kotlin Multiplatform，首先需要了解 Android 开发者、iOS 开发者、技术负责人以及产品相关方的需求，然后再对现有的工作流程进行调整。

## 解释 Kotlin Multiplatform 的工作原理 {id="explain-how-kotlin-multiplatform-works"}

在这个阶段，你需要证明使用 Kotlin Multiplatform 确实能为你的项目带来价值，同时消除你的团队可能对跨平台移动应用存在的任何偏见或疑虑。

自从 KMP 的 Alpha 版本发布以来，它已被广泛应用于实际开发中。因此，JetBrains 得以收集到大量的用户反馈，并在[稳定版](https://blog.jetbrains.com/kotlin/2023/11/kotlin-multiplatform-stable/)中提供了更加优质的开发体验。

* **能够使用 iOS 和 Android 的所有功能**——每当某个任务无法通过共享代码来完成，或者当你想要使用某些原生功能时，都可以使用[expect/actual](multiplatform-expect-actual.md)这种模式来编写平台专属的代码，从而实现无缝开发。
* **无缝的性能表现** – 用 Kotlin 编写的共享代码会根据不同的目标平台被编译成不同的输出格式：对于 Android 来说会是 Java 字节码，而对于 iOS 来说则是 [原生二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)。因此，在这些平台上运行这类代码时不会产生额外的运行时开销，其性能也与 [原生应用](native-and-cross-platform.topic)相当。
* **与旧代码的兼容性** – 无论你的项目规模有多大，现有的代码都不会成为你使用 Kotlin Multiplatform 的障碍。你可以随时开始编写跨平台代码，并将其作为常规依赖项添加到你的 iOS 和 Android 应用中；或者，你也可以利用已经编写的代码，对其进行修改，使其能够与 iOS 系统兼容。

Kotlin Multiplatform 还能促进不同平台团队之间的协作。根据[2024 年第二季度 KMP 调查](https://kotlinlang.org/docs/multiplatform/kmp-overview.html)的数据，55%的用户表示在采用 Kotlin Multiplatform 后，团队协作效率得到了提升；而 65%的用户则认为应用的性能和质量也有所改善。

能够解释一项技术究竟是如何工作的这一点至关重要，因为没有人愿意看到某个论点看起来像是建立在“魔法”之上。如果某些内容让人无法理解，人们很可能会产生负面猜测，因此千万不要犯这样的错误——认为某件事太显而易见，因此没有必要进行解释。相反，应该在进入下一阶段之前，先努力解释所有基本概念。这份关于[跨平台编程](get-started.topic)的文档，可以帮助你系统化地整理自己的知识，为迎接这一挑战做好准备。

**总结：** Kotlin Multiplatform 允许团队逐步采用代码共享机制，同时仍能直接使用平台 API、享受原生应用的性能优势，并继续使用现有的 Android 和 iOS 代码库。

## 用案例说明多平台开发的价值 {id="use-case-studies-to-demonstrate-the-value-of-multiplatform-development"}

了解这种跨平台技术的运作原理是必要的，但这还不够。你的团队必须能够看到使用这种技术所带来的实际收益，而你展示这些收益的方式也应该与你的产品紧密相关。

在这个阶段，你需要说明在你的产品中使用 Kotlin Multiplatform 所能带来的主要好处。一种方法是分享那些已经从跨平台移动开发中受益的其他公司的案例。这些团队的成功经验，尤其是那些目标产品类似的团队的经验，可能会成为最终决策的重要因素。

引用那些已经在生产环境中使用 Kotlin Multiplatform 的不同公司的案例，将会大大帮助你形成令人信服的论据：

* **Booking.com**。通过在其实验用库中采用 Kotlin Multiplatform，Booking.com 实现了在 Android 和 iOS 平台上实验结果的一致性，同时减少了重复的开发工作。  
  [了解更多关于这个案例研究的信息](https://kotlinlang.org/case-studies/#booking)

* **Duolingo**。Kotlin Multiplatform 帮助 Duolingo 加快开发速度，并确保各项功能能在 Android 和 iOS 平台上同步推出。  
  [了解更多关于这个案例研究的信息](https://kotlinlang.org/case-studies/#duolingo)

* **索尼**。索尼从原本分别制定的原生开发计划转向使用 Compose Multiplatform 与 Kotlin Multiplatform 来构建共享的配套应用。  
  [了解更多关于这个案例研究的信息](https://kotlinlang.org/case-studies/#sony)

* **麦当劳**。通过在其全球移动应用中使用 Kotlin Multiplatform，麦当劳构建了一个可以在不同平台之间共享的代码库，从而避免了代码重复编写的问题。  
  [了解更多关于这个案例研究的信息](https://kotlinlang.org/case-studies/#mcdonalds-umain)

* **Netflix**。借助 Kotlin Multiplatform，Netflix 提升了产品的可靠性与交付速度，而这些对于满足消费者的需求而言至关重要。  
  [了解更多关于这个案例研究的信息](https://netflixtechblog.com/netflix-android-and-ios-studio-apps-kotlin-multiplatform-d6d4d8d25d23)

* **Forbes**。由于 iOS 和 Android 系统在 80%以上的逻辑实现上采用了相同的代码，Forbes 现在能够在这两个平台上同时推出新功能，同时也保留了针对不同平台进行定制的灵活性。  
  [了解更多关于这个案例研究的信息](https://www.forbes.com/sites/forbes-engineering/2023/11/13/forbes-mobile-app-shifts-to-kotlin-multiplatform/)

* **9GAG**。在尝试了 Flutter 和 React Native 之后，9GAG 逐渐开始使用 Kotlin Multiplatform，这一技术如今帮助团队更快地推出新功能，同时为用户提供一致的使用体验。  
  [了解更多关于这个案例研究的信息](https://raymondctc.medium.com/adopting-kotlin-multiplatform-mobile-kmm-on-9gag-app-dfe526d9ce04)

[![借鉴 Kotlin Multiplatform 的成功经验](kmp-success-stories.svg){width="700"}](https://www.jetbrains.com/help/kotlin-multiplatform-dev/case-studies.html)

**总结：** Booking.com、Duolingo、索尼以及 9GAG 提供的实际应用案例帮助团队通过真实案例来评估 Kotlin Multiplatform 的功能，而不仅仅是基于理论上的优势来进行判断。

## 用示例项目验证可行性 {id="offer-proof-by-creating-a-sample-project"}

理论固然重要，但将其付诸实践才是关键。为了让你的观点更具说服力，并展示 Kotlin Multiplatform 在移动应用开发方面的潜力，你可以花一些时间[使用 Kotlin Multiplatform 来创建某个项目](https://kotlinlang.org/docs/mpp-get-started.html)，然后将成果呈现给团队进行讨论。你的原型可以是一个测试项目，从头开始编写，用来演示你的应用所需要的功能。 
[使用 Ktor 和 SQLDelight 创建跨平台应用——教程](multiplatform-ktor-sqldelight.md)会为你在这个过程中提供很好的指导。 

你可以通过在当前项目中进行尝试来找到更多相关的例子。例如，你可以将 Kotlin 中实现的某个功能修改为跨平台使用的版本；或者，在现有的项目中创建一个新的共享模块，然后从待处理任务列表中选取一个非优先级的功能，将其实现到这个共享模块中。[让你的 Android 应用在 iOS 上运行——教程](multiplatform-integrate-in-existing-app.md)提供了基于示例项目的逐步指导。

## 准备回答团队对多平台开发的疑问 {id="prepare-for-questions-about-multiplatform-development-from-your-team"}

无论你的演示内容多么详细，你的团队还是会提出很多问题。请仔细倾听，并尽量耐心地回答所有这些问题。你可能会发现，大多数问题都是 iOS 团队的成员提出的，因为他们作为开发者，在日常工作中并不经常接触到 Kotlin。以下列出了一些最常见的问题，这些信息可能会对你有所帮助：

### 问：我听说基于跨平台技术的应用可能会被 App Store 拒绝审核。冒这样的风险到底值不值得呢？ {id="q-i-heard-applications-based-on-cross-platform-technologies-can-be-rejected-from-the-app-store-is-taking-this-risk-worth-it"}

答：App Store 对于应用的发布有着严格的规范。其中一项限制规定是，应用不得下载、安装或执行任何会添加或修改应用功能与特性的代码（参见[App Store 审核指南 2.5.2](https://developer.apple.com/app-store/review/guidelines/#software-requirements)）。这一规定对某些跨平台技术而言确实适用，但 Kotlin Multiplatform 并不受此限制。使用[Kotlin/Native](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)，共享的 Kotlin 代码会被编译成原生二进制文件，并会被集成到应用中；同时，这种技术也不支持动态代码执行的功能。

### 问：多平台项目是使用 Gradle 来构建的，而学习 Gradle 的难度相当大。这意味着我现在需要花费大量时间来配置我的项目吗？ {id="gradle-time-spent"}

答：其实并没有必要这样做。在构建 Kotlin 移动应用的过程中，有多种方式可以组织工作流程。首先，可以只让 Android 开发者负责构建工作，那么 iOS 团队就可以只负责编写代码，或者仅仅使用最终生成的构件。对于那些需要使用 Gradle 完成的任务，你们还可以组织一些研讨会或进行结对编程练习，这样就能提升团队成员的 Gradle 使用能力。你们可以探索不同的[多平台项目团队协作方式](https://kotlinlang.org/docs/multiplatform/multiplatform-project-configuration.html)，然后选择最适合自己团队的方法来执行工作。

当只有 Android 团队的成员在使用共享代码时，iOS 开发者甚至无需学习 Kotlin。但当你准备让整个团队进入下一阶段——也就是让所有成员都参与共享代码的编写时，这种转变所花费的时间其实并不多。由于 Swift 和 Kotlin 在语法及功能上有很多相似之处，因此学习如何阅读和编写这些共享代码所需的时间也会大大减少。[你可以通过 Kotlin Koans 亲自体验一下](https://play.kotlinlang.org/koans/overview)，这是一系列帮助你熟悉 Kotlin 语法及常用编程惯用的练习。

JetBrains 正在开发[Kotlin Multiplatform 工具链](https://kotlinlang.org/docs/multiplatform/kotlin-toolchain.html)。该工具链是 Amper 的正式升级版本，同时也是 Kotlin 项目的统一入口。它提供了一个名为 `kotlin` 的命令，用于创建、构建、运行、测试以及发布 Kotlin 项目。目前，Kotlin Multiplatform 工具链仍处于 Alpha 测试阶段，且仍在持续开发中，因此对于配置生产环境的 Kotlin Multiplatform 项目而言，Gradle 仍然是更为成熟和可靠的选择。

### 问：Kotlin Multiplatform 已经可以用于生产环境了吗？ {id="q-is-kotlin-multiplatform-production-ready"}

答：是的。自 2023 年 11 月以来，Kotlin Multiplatform 就已经进入了[稳定阶段](https://blog.jetbrains.com/kotlin/2023/11/kotlin-multiplatform-stable/)，目前从初创企业到全球性企业，许多机构都在实际生产环境中使用它。包括 Google、多邻国、麦当劳、Booking.com、飞利浦、索尼、Cash App 以及 Bolt 在内的多家公司，都在[Kotlin Multiplatform 的应用案例中被提及](https://kotlinlang.org/case-studies/)。

团队可以通过共享选定的业务逻辑来[逐步采用 Kotlin Multiplatform](https://blog.jetbrains.com/kotlin/2026/04/helping-decision-makers-say-yes-to-kmp/)实现这些目标，或者更广泛地运用这些逻辑，包括通过 Compose Multiplatform 共享用户界面。要了解更多信息，请[Kotlin 在现实世界中的应用场景以及 Compose Multiplatform 的用途](https://kotlinlang.org/docs/multiplatform/use-cases-examples.html)点击这里。

### 问：iOS 开发者是否需要学习 Kotlin 才能参与 Kotlin Multiplatform 项目的开发？ {id="q-do-ios-developers-need-to-learn-kotlin-to-contribute-to-a-kotlin-multiplatform-project"}

答：不一定。你的团队可以这样安排项目：让 Android 开发者或 Kotlin 开发者负责维护共享代码，而 iOS 开发者则将生成的共享模块作为标准的 iOS 框架来使用。如果团队后来决定让 iOS 开发者也直接参与共享代码的维护工作，他们也可以逐步学习 Kotlin。Kotlin 与 Swift 在许多语言概念和语法结构上有很多相似之处，因此这种过渡会相对容易一些。

### 问：iOS 开发者是否可以在 Kotlin Multiplatform 环境中继续使用 SwiftUI 或 UIKit？ {id="q-can-ios-developers-continue-using-swiftui-or-uikit-with-kotlin-multiplatform"}

答：是的。[Kotlin Multiplatform 并不要求开发团队替换原有的 iOS 原生 UI 框架](kmp-for-ios.topic#myth-adopting-kotlin-multiplatform-means-no-more-swift)。你可以使用 Kotlin 来处理业务逻辑和数据逻辑，同时仍然可以完全使用 SwiftUI 或 UIKit 来构建 iOS 界面。那些希望统一 UI 开发方式的团队，也可以选择使用 Compose Multiplatform。

### 问：iOS 开发者如何调试共享的 Kotlin 代码中存在的问题？ {id="q-how-do-ios-developers-debug-problems-in-shared-kotlin-code"}

答：[Kotlin Multiplatform 工具支持对 iOS 应用中使用的共享 Kotlin 代码进行调试](kmp-for-ios.topic)。各团队还应确定如何分配共享模块的开发职责。有些团队会让所有移动端开发者共同参与共享代码的编写，而另一些团队则会先指派具有 Kotlin 开发经验的开发者来负责这部分工作，然后再逐步扩大参与人员的范围。

### 问：采用 Kotlin Multiplatform 是否意味着需要合并 Android 团队和 iOS 团队？ {id="q-does-adopting-kotlin-multiplatform-mean-combining-the-android-and-ios-teams"}

答：不一定。Kotlin Multiplatform 支持多种协作模式。平台团队可以在共享部分模块的同时保持独立性，或者开发者可以逐步朝着共同拥有通用代码的方向发展。选择哪种模式取决于现有的团队架构，以及该项目计划共享多少代码。

### 问：目前没有足够的 Kotlin Multiplatform 库来实现我应用的业务逻辑，而寻找原生解决方案要容易得多。那我为什么还要选择 Kotlin Multiplatform 呢？ {id="not-enough-libraries"}

答：Kotlin Multiplatform 生态系统正在蓬勃发展，全球许多 Kotlin 开发者都在为它的发展贡献力量。只要看看这些年来 KMP 库的数量增长速度就知道了。

![多年来 Kotlin Multiplatform 库的数量变化](kmp-libraries-over-years.png){width=700}

你还可以浏览[Kotlin Multiplatform 库](https://klibs.io/)，从中找到适合你目标平台且符合你使用需求的库。

在 Kotlin Multiplatform 开源社区中，成为一名 iOS 开发者也是一个绝佳的机会。因为目前市场对 iOS 开发经验的需求很大，而且对于那些为 iOS 开发做出特定贡献的人，也有很多机会获得认可。

你的团队越是深入研究 Kotlin Multiplatform 移动开发，他们提出的问题就会变得越有趣、越复杂。如果你没有这些问题的答案，也别担心——Kotlin Multiplatform 在 Kotlin Slack 上拥有一个规模庞大且充满帮助精神的社区，其中专门设有 [#multiplatform](https://slack-chats.kotlinlang.org/c/multiplatform) 这个频道，许多已经在使用该技术的开发者都可以为你提供帮助。如果我们能[向你了解](mailto:kotlin.multiplatform.feedback@kotlinlang.org)你的团队经常遇到的常见问题，我们将不胜感激。这些信息将帮助我们确定文档中应该涵盖哪些内容。 

**总结：** 如果能够尽早解决与 iOS 开发、Gradle、开发工具、库以及项目上线准备相关的问题，就能消除人们在采用 Kotlin Multiplatform 时可能会遇到的常见障碍。

## 为适应新技术的团队提供支持 {id="support-your-team-during-the-adaptation-period"}

当你决定使用 Kotlin Multiplatform 之后，你的团队需要一段时间来适应这项技术，进行相关测试与探索。而你的任务也远未结束——通过为团队成员提供持续的帮助与支持，你可以缩短他们掌握这项技术并取得初步成果所需的时间。

以下是一些关于如何在当前阶段支持你所在团队的建议：

* 将上一阶段中大家遇到的问题收集起来，发布在“Kotlin Multiplatform：常见问题解答”这个维基页面上，然后与你的团队成员分享这些内容。
* 创建一个名为 _#kotlin-multiplatform-support_ 的 Slack 频道，积极解答大家的问题。
* 组织一次非正式的团队建设活动，准备一些爆米花和披萨，同时观看关于 Kotlin Multiplatform 的教育性或励志视频。以下是一些不错的视频选择：
   * [开始使用 KMP：利用共享逻辑与原生用户界面为 iOS 和 Android 平台构建应用](https://www.youtube.com/live/zE2LIAUisRI?si=V1cn1Pr-0Sjmjzeu) 
   * [使用 Compose Multiplatform 为 iOS、Android 和桌面端构建应用](https://www.youtube.com/live/IGuVIRZzVTk?si=WFI3GelN7UDjfP97) 
   * [使用 Kotlin Multiplatform 开发 iOS 应用的技巧](https://www.youtube.com/watch?v=eFzy1BRtHps) 
   * [Kevin Galligan 撰写的 Kotlin Multiplatform 相关文章](https://www.youtube.com/watch?v=-tJvCOfJesk)

事实上，你很可能无法在一天甚至一周的时间内改变人们的态度和想法。但是，如果你能够保持耐心，并关注同事们的需求，那么肯定会产生积极的效果。 

JetBrains 团队非常期待听到[你关于使用 Kotlin Multiplatform 的经历分享](mailto:kotlin.multiplatform.feedback@kotlinlang.org)。

我们想要感谢[Touchlab 团队](https://touchlab.co)在帮助我们撰写这篇文章过程中所做出的贡献。

## 下一步 {id="next-steps"}

一旦你的团队准备好开始评估 Kotlin Multiplatform，那就选择最适合你项目的方案吧。

### 试试 Kotlin 工具链吧 {id="try-kotlin-toolchain"}

按照[Kotlin Multiplatform 工具链入门指南](kotlin-toolchain.md)进行操作，即可配置、构建并运行你的第一个 Kotlin Multiplatform 项目。

### 试试 Kotlin Multiplatform 吧 {id="try-kotlin-multiplatform"}

请参阅[开始使用 Kotlin Multiplatform](get-started.topic)，了解如何创建并运行你的第一个 Kotlin Multiplatform 应用。

### 将 Kotlin Multiplatform 添加到现有项目中 {id="add-kotlin-multiplatform-to-an-existing-project"}

可以先从将某个合适的功能或业务逻辑部分移至共享代码开始逐步实施。请参考[迁移与集成指南](https://kotlinlang.org/docs/multiplatform/multiplatform-integrate-in-existing-app.html)，了解如何在不重新编写现有应用的情况下引入 Kotlin Multiplatform。

### 同时共享逻辑和界面 {id="share-both-logic-and-ui"}

如果你的团队希望同时共享用户界面代码和应用逻辑，可以了解一下[Compose Multiplatform](https://kotlinlang.org/docs/multiplatform/compose-multiplatform.html)。

### 评估 Kotlin Multiplatform 是否适合你的团队使用 {id="evaluate-whether-kotlin-multiplatform-is-right-for-your-team"}

如果你的团队仍在考虑是否采用这一方案，可以查阅以下资料：

* [什么是 Kotlin Multiplatform？](https://kotlinlang.org/docs/multiplatform/kmp-overview.html)
* [采用 Kotlin Multiplatform 的十大理由，让你的项目更加强大](https://kotlinlang.org/docs/multiplatform/multiplatform-reasons-to-try.html)
* [Kotlin 与 Compose Multiplatform 在实际生产环境中的应用案例](https://kotlinlang.org/docs/multiplatform/use-cases-examples.html)
* [Kotlin Multiplatform 案例分析](https://kotlinlang.org/case-studies/)

## 常见问题解答 {id="frequently-asked-questions"}

### 问：我该如何向我的开发团队介绍 Kotlin Multiplatform？ {id="q-how-do-i-introduce-kotlin-multiplatform-to-my-development-team"}

**答：** 首先，要明确 Kotlin Multiplatform 能够为你的项目解决哪些问题。解释代码共享的实现原理，引用其他类似公司的案例进行说明，并在提议全面采用这一方案之前，先通过一个小规模的概念验证来证明其可行性。

### 问：一个团队应该如何开始采用 Kotlin Multiplatform 呢？ {id="q-how-should-a-team-start-adopting-kotlin-multiplatform"}

**答：** 可以从现有项目中某个规模较小、定义明确的部分开始入手，比如网络通信、数据处理、验证功能，或是那些在不同平台上都需要使用的业务逻辑代码。Kotlin Multiplatform 支持逐步采用这种开发方式，因此团队无需从一开始就重新编写整个应用，也无需共享所有代码。

### 问：哪些公司在实际生产环境中使用了 Kotlin Multiplatform？ {id="q-which-companies-use-kotlin-multiplatform-in-production"}

**答：** 使用 Kotlin Multiplatform 的企业包括 Google、多邻国、麦当劳、Booking.com、索尼、飞利浦、Cash App、Bolt、9GAG 等，这些企业来自各个不同的行业，也采用了多种不同的项目架构。你可以在[Kotlin Multiplatform 案例研究](https://kotlinlang.org/case-studies/?type=multiplatform)页面上查看更多相关示例。

### 问：当我的团队决定尝试使用 Kotlin Multiplatform 时，我应该从哪里开始入手呢？ {id="q-where-should-i-start-after-my-team-decides-to-try-kotlin-multiplatform"}

**答：** 首先可以参考[Kotlin Multiplatform 快速入门指南](quickstart.md)，或者构建一个小型概念验证应用。对于现有的 Android 项目，可以按照[迁移教程](https://kotlinlang.org/docs/multiplatform/multiplatform-integrate-in-existing-app.html)操作，逐步将合适的逻辑代码移至共享模块中。
