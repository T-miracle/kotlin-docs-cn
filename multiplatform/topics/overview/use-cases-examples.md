[//]: # (title: Kotlin Multiplatform 与 Compose Multiplatform 的生产实践)

<web-summary>通过实际项目案例，了解如何在生产环境中结合使用 Kotlin Multiplatform 和 Compose Multiplatform。</web-summary>

> 全球各地不同规模的企业都在使用 Kotlin Multiplatform（KMP）和 Compose Multiplatform。这两项技术已成为构建现代跨平台应用并扩展其规模的可靠选择。
> 
{style="note"}

## 谁在使用 Kotlin Multiplatform？ {id=who-uses-kotlin-multiplatform}

Cash App、麦当劳、Duolingo、Booking.com、飞利浦和索尼等企业都在生产环境中使用 Kotlin Multiplatform。团队可以按需决定共享多少代码，例如共享业务逻辑、构建跨平台 SDK，或同时共享逻辑和界面。请阅读 [Kotlin Multiplatform 案例研究](https://kotlinlang.org/case-studies/)，了解这些企业如何在实际项目中应用 KMP。

无论是将跨平台功能集成到现有应用中、共享应用逻辑，还是构建全新的跨平台应用，[Kotlin Multiplatform](https://www.jetbrains.com/kotlin-multiplatform/) 都已成为许多企业的首选。这些团队借助 KMP 更快地推出产品，同时降低开发成本。

越来越多的企业也开始采用 [Compose Multiplatform](https://www.jetbrains.com/compose-multiplatform/)。这是一个基于 Kotlin Multiplatform 和 Google 的 Jetpack Compose 构建的声明式界面框架。随着 [iOS 稳定版的发布](https://blog.jetbrains.com/kotlin/2025/05/compose-multiplatform-1-8-0-released-compose-multiplatform-for-ios-is-stable-and-production-ready/)，Compose Multiplatform 补齐了界面开发这一环，让 KMP 成为完整的跨平台移动开发方案。

随着 KMP 日益普及，本文将介绍不同行业、不同组织结构的团队如何在生产环境中使用 Kotlin Multiplatform。

## 不同类型的企业和团队如何使用 Kotlin Multiplatform {id=kotlin-multiplatform-use-cases-by-the-type-of-business-and-team}

下面介绍不同团队如何应用 Kotlin Multiplatform 来满足各类项目需求。

### 从零启动新项目的初创企业 {id=startups-starting-a-new-greenfield-project}

初创企业从头开发新项目时，为什么值得考虑 Kotlin Multiplatform？

初创企业往往资源有限，交付期限也很紧。使用共享代码库同时面向多个平台开发，有助于提高开发效率，降低成本。对于需要尽快上市的早期产品或最小可行产品（MVP），这一点尤为重要。

如果企业希望同时共享逻辑和界面，Kotlin Multiplatform 与 Compose Multiplatform 的组合很适合。可以先用共享界面快速构建原型，之后还可以按需混用原生界面和共享界面。这种方式很适合从零开始的新项目，让初创企业兼顾开发速度、灵活性和优质的原生体验。

**案例研究**

* [Instabee](https://www.youtube.com/watch?v=YsQ-2lQYQ8M) 使用 Kotlin Multiplatform 和 Compose Multiplatform 迁移了 Android 应用的逻辑和界面。通过充分复用 Android 代码库，公司得以在短时间内发布 iOS 应用。
* [Respawn Pro](https://youtu.be/LB5a2FRrT94?si=vgcJI-XoCrWree3u) 开发了一款用于跟踪习惯、提高效率的应用。其 iOS 版使用 Compose Multiplatform 构建，与 Android 版共享 96% 的代码。

> 如果你正在 [Kotlin Multiplatform 和 Flutter](https://www.jetbrains.com/help/kotlin-multiplatform-dev/kotlin-multiplatform-flutter.html) 之间做选择，请阅读我们对这两项技术的对比介绍。
> 
{style="tip"}

### 中小企业 {id=small-and-medium-sized-businesses}

Kotlin Multiplatform 如何帮助小型移动开发团队维护成熟产品？

中小企业常常需要以精简的团队维护功能丰富的成熟产品。借助 Kotlin Multiplatform，团队可以共享核心逻辑，同时保留用户期望的原生外观和交互方式。复用现有代码库有助于在保证用户体验的前提下加快开发。

团队还可以根据需要逐步引入 KMP 的跨平台能力。对于持续改进现有应用或推出新功能的团队，这种方式尤其有效，既能缩短开发时间、降低额外开销，也可以按需保留平台专属的定制功能。

**案例研究**

* [Down Dog](https://kotlinlang.org/lp/multiplatform/case-studies/down-dog/?_gl=1*xdrptd*_gcl_au*ODIxNDk5NDA4LjE3MjEwNDg0OTY.*_ga*MTY1Nzk3NDc4MC4xNzA1NDc1NDcw*_ga_9J976DJZ68*MTcyNzg1MTIzNS4yMzcuMS4xNzI3ODUxNDM0LjU2LjAuMA..) 将瑜伽馆般的体验带到移动设备上，其应用采用了“尽可能共享 Kotlin 代码”的策略。借助 Kotlin Multiplatform，公司在客户端和服务器端之间共享了多种辅助工具，并在各客户端之间共享了大部分代码。团队只保留视图层的原生实现，显著提升了应用开发速度。
* [Doist](https://www.youtube.com/watch?v=z-o9MqN86eE) 在屡获殊荣的待办事项应用 Todoist 中使用了 Kotlin Multiplatform。团队从内部库开始逐步引入 KMP，在 Android 和 iOS 之间共享关键逻辑，确保行为一致并简化开发流程。

### 需要应用在不同设备上表现一致的大型企业 {id=enterprises-that-need-consistent-behavior-across-devices-for-their-applications}

企业能否在不重写现有大型应用的情况下采用 Kotlin Multiplatform？

大型应用通常拥有庞大的代码库，新功能不断增加，复杂的业务逻辑又必须在所有平台上保持一致。团队可以逐步集成 Kotlin Multiplatform。开发者能直接运用已有的 Kotlin 技能，省去了引入新技术栈的工作。

**案例研究**　[Duolingo](https://youtu.be/RJtiFt5pbfs)、[Booking.com](https://medium.com/booking-com-development/kotlin-multiplatform-in-production-two-real-world-use-cases-from-booking-com-46ffe13a773d)、[索尼](https://kotlinlang.org/case-studies/#sony)、[哔哩哔哩](https://kotlinlang.org/case-studies/#bilibili)、[福布斯](https://www.forbes.com/sites/forbes-engineering/2023/11/13/forbes-mobile-app-shifts-to-kotlin-multiplatform/)、[麦当劳](https://medium.com/mcdonalds-technical-blog/mobile-multiplatform-development-at-mcdonalds-3b72c8d44ebc)、[Google 文档](https://www.youtube.com/watch?v=5lkZj4v4-ks)、[飞利浦](https://www.youtube.com/watch?v=hZPL8QqiLi8)、[VMware](https://medium.com/vmware-end-user-computing/adopting-a-cross-platform-strategy-for-mobile-apps-59495ffa23b0)、[Cash App](https://kotlinlang.org/lp/multiplatform/case-studies/cash-app) 和[百度 Wonder](https://kotlinlang.org/lp/multiplatform/case-studies/baidu)。

> “在支付功能上完成首次成功试验后，我们把 Kotlin Multiplatform 的应用范围扩展到了整个麦当劳应用。”
>
> ——**Varsha Singh**，Umain 麦当劳应用项目经理  
> [阅读麦当劳的案例](https://kotlinlang.org/case-studies/#mcdonalds-umain)

> “在 Duolingo，我们发现了一个令人振奋的趋势。团队内部越多地使用 Kotlin Multiplatform，产品交付速度就越快。”
>
> ——**John Rodriguez**，Duolingo 客户端平台团队成员  
> [观看 Duolingo 的完整案例](https://youtu.be/RJtiFt5pbfs)

[![借鉴 KMP 的成功经验](kmp-success-stories.svg){width="700"}{style="block"}](https://kotlinlang.org/case-studies/?type=multiplatform)

### 开发服务商 {id=agencies}

开发服务商和咨询公司面对的客户各不相同，需要兼顾多种平台要求和业务目标。对于人手有限、工期紧张又要同时管理多个项目的团队，Kotlin Multiplatform 的代码复用能力尤其宝贵。采用 KMP 后，服务商能更快交付产品，同时让应用在不同平台上的行为保持一致。

**案例研究**

* [Touchlab](https://touchlab.co/) 专注于使用 Kotlin Multiplatform 开展跨平台开发和咨询工作。它还开发了改善 iOS 开发体验的工具，例如用于改进 Kotlin 导出的 Swift API 的 [SKIE](https://github.com/touchlab/SKIE) 和 [Xcode 的 Kotlin 插件](https://github.com/touchlab/xcode-kotlin)。
* [IceRock](https://icerockdev.com/) 是一家使用 Kotlin Multiplatform 为客户开发应用的外包公司。它开发的应用涵盖多种业务需求，还提供了大量开源 Kotlin Multiplatform 库，以简化多平台开发流程。
* [Mirego](https://kotlinlang.org/lp/multiplatform/case-studies/mirego/) 是一支提供端到端数字产品服务的团队。借助 Kotlin Multiplatform，它可以在 Web、iOS、tvOS、Android 和 Amazon Fire TV 上运行同一套业务逻辑，既简化了开发，又充分利用了各平台的优势。  

### 拓展新市场的企业 {id=companies-expanding-to-new-markets}

一些企业希望通过在新平台上推出应用来开拓市场。例如，原本只提供 iOS 版的应用可能要增加 Android 版，反之亦然。

KMP 能帮助你利用已有的 iOS 代码和开发实践，同时在 Android 上保留原生性能和界面设计的灵活性。如果既想保留各平台特有的用户体验，又想复用现有经验和代码，KMP 可能很适合作为长期方案。

**案例研究**　[Instabee](https://www.youtube.com/watch?v=YsQ-2lQYQ8M) 使用 Kotlin Multiplatform 和 Compose Multiplatform 迁移了 Android 应用的逻辑和界面。通过大量复用现有 Android 代码，公司得以迅速进入 iOS 市场。

### 软件开发工具包（SDK）开发团队 {id=teams-developing-software-development-kits-sdk}

能否使用 Kotlin Multiplatform 构建同时适用于 Android 和 iOS 的 SDK？

共享 Kotlin 代码会编译为平台专属的二进制文件（Android 上为 JVM 字节码，iOS 上为原生二进制文件），可以轻松集成到各类项目中。开发者既能不受限制地使用平台专属 API，也能在原生界面与跨平台界面之间自由选择。这些特性使 Kotlin Multiplatform 很适合开发移动 SDK。对使用者而言，Kotlin Multiplatform SDK 与常规的平台专属依赖项用起来一样，同时还能享受共享代码带来的好处。

**案例研究**　[飞利浦](https://www.youtube.com/watch?v=hZPL8QqiLi8) 在 HealthSuite Digital Platform 移动 SDK 中使用 Kotlin Multiplatform，加快了新功能开发，也改善了 Android 与 iOS 开发者之间的协作。

> “我们把所有业务逻辑都整合到了共享代码中，现在只需开发一次，就能部署到更多平台。”
>
> ——**Jeroen Brosens**，飞利浦软件架构师  
> [了解飞利浦的案例](https://www.youtube.com/watch?v=hZPL8QqiLi8)
## Kotlin Multiplatform 在各行业的应用 {id=kotlin-multiplatform-use-cases-by-industry}

从金融科技到教育，众多行业都已在生产环境中将 KMP 与 Compose Multiplatform 用于不同类型的应用，体现了 Kotlin Multiplatform 的广泛适用性。下面介绍一些具体的行业案例。

### 金融科技 {id=financial-technology}

Kotlin Multiplatform 为什么适合金融科技应用？

金融科技应用通常涉及复杂的业务逻辑、安全的操作流程和严格的合规要求，各平台都必须以一致的方式落实这些要求。Kotlin Multiplatform 有助于将核心逻辑集中在同一个代码库中，降低不同平台实现不一致的风险，让 iOS 和 Android 版本更快实现功能同步。这对钱包和支付类应用至关重要。

**案例研究**　[Cash App](https://kotlinlang.org/lp/multiplatform/case-studies/cash-app)、[Block 的 Bitkey](https://engineering.block.xyz/blog/how-bitkey-uses-cross-platform-development) 和 [Worldline](https://blog.worldline.tech/2022/01/26/kotlin_multiplatform.html)。

> “我们非常喜欢 Kotlin Multiplatform 提倡的‘共享业务逻辑，保留原生界面’这一理念。”
>
> ——**Alec Strong**，Cash App 移动开发者  
> [阅读 Cash App 的案例研究](https://kotlinlang.org/case-studies/cash-app/)
### 媒体与出版 {id=media-and-publishing}

媒体和内容类应用需要快速推出新功能、提供一致的用户体验，还要能灵活地为各平台定制界面。Kotlin Multiplatform 让团队可以共享内容流和发现板块的核心逻辑，同时保留对原生界面的完全控制权。这既加快了开发，减少了代价高昂的重复工作，也确保了各平台功能一致。

**案例研究**　[福布斯](https://www.forbes.com/sites/forbes-engineering/2023/11/13/forbes-mobile-app-shifts-to-kotlin-multiplatform/)、[9GAG](https://raymondctc.medium.com/adopting-kotlin-multiplatform-mobile-kmm-on-9gag-app-dfe526d9ce04)、[快手](https://medium.com/@xiang.j9501/case-studies-kuaiying-kotlin-multiplatform-mobile-268e325f8610)

### 项目管理与效率工具 {id=project-management-and-productivity}

从共享日历到实时协作，效率类应用需要提供丰富的功能，而且所有平台上的行为都必须一致。Kotlin Multiplatform 帮助团队将复杂的逻辑集中在一个共享代码库中，保证每台设备上的功能和行为一致。这样，团队既能更快发布更新，也能在不同平台上提供统一的用户体验。

**案例研究**　[Wrike](https://www.youtube.com/watch?v=jhBmom8z3Qg)、[VMware](https://medium.com/vmware-end-user-computing/adopting-a-cross-platform-strategy-for-mobile-apps-59495ffa23b0)

### 交通与出行 {id=transportation-and-mobility}

网约车、配送及其他出行平台可以借助 Kotlin Multiplatform 在司机端、乘客端和商户端应用之间共享通用功能。实时跟踪、路线优化或应用内聊天等服务的核心逻辑只需编写一次，就能在 Android 和 iOS 上使用，确保所有用户获得一致的体验。

**案例研究**　[Bolt](https://medium.com/vmware-end-user-computing/adopting-a-cross-platform-strategy-for-mobile-apps-59495ffa23b0)、[Feres](https://kotlinlang.org/case-studies/#case-study-feres)

### 教育科技 {id=educational-technology}

教育应用如何在不同平台上保持一致的学习体验？

教育应用需要在移动端和 Web 端提供流畅、一致的学习体验，尤其是在用户众多且分布广泛的情况下。借助 Kotlin Multiplatform 集中管理学习算法、测验和其他业务逻辑，教育应用可以在各种设备上提供统一的学习体验。共享代码还能显著提升性能和一致性。例如，Quizlet 将共享代码从 JavaScript 迁移到 Kotlin 后，其 Android 和 iOS 应用的运行速度都有明显提升。

**案例研究**　[Duolingo](https://youtu.be/RJtiFt5pbfs?si=mFpiN9SNs8m-jpFL)、[Quizlet](https://quizlet.com/blog/shared-code-kotlin-multiplatform)、[Chalk](https://kotlinlang.org/lp/multiplatform/case-studies/chalk/?_gl=1*1wxmdrv*_gcl_au*MTE5NzY3MzgyLjE3NDk3MDk0NjI.*FPAU*MTE5NzY3MzgyLjE3NDk3MDk0NjI.*_ga*MTM4NjAyOTM0NS4xNzM2ODUwMzA5*_ga_9J976DJZ68*czE3NTEwMjI5ODAkbzYwJGcxJHQxNzUxMDIzMTU2JGo1OCRsMCRoMA..)、[Memrise](https://engineering.memrise.com/kotlin-multiplatform-memrise-3764b5a4a0db)、[Physics Wallah](https://kotlinlang.org/case-studies/#case-study-physics-wallah)

### 电子商务 {id=e-commerce}

构建跨平台购物体验时，需要兼顾共享业务逻辑与支付、相机访问和地图等原生功能。结合 Kotlin Multiplatform 和 Compose Multiplatform，团队可以在平台间共享业务逻辑和界面，同时按需使用平台专属组件。这种混合方式既加快了开发，又能提供一致的用户体验，还便于灵活集成关键的原生功能。

**案例研究**　[Balary Market](https://kotlinlang.org/case-studies/#case-study-balary)、[Markaz](https://kotlinlang.org/case-studies/#case-study-markaz)

### 社交网络与社区 {id=social-networking-and-community}

对于社交平台，及时交付功能并提供一致的交互体验，是让用户在不同设备上保持联系、维持社区活跃度的关键。重要的交互逻辑可能包括消息、通知或日程安排。例如，帮助用户寻找本地群组、聚会和活动的 Meetup 就借助 KMP 实现了在各平台同步发布新功能。

**案例研究**　[Meetup](https://youtu.be/GtJBS7B3eyM?si=lNX3KMhSTCICFPxv)

### 健康与健身 {id=health-and-wellness}

无论是引导用户练习瑜伽，还是跨设备同步健康数据，健康类应用都需要快速响应，并在不同平台上可靠运行。这些应用通常需要共享训练逻辑和数据处理等核心功能，同时保留完全原生的界面，以及与各平台传感器、通知或健康 API 的集成。

**案例研究**　[Respawn Pro](https://youtu.be/LB5a2FRrT94?si=vgcJI-XoCrWree3u)、[Fast&amp;Fit](https://kotlinlang.org/case-studies/#case-study-fast-and-fit)、[飞利浦](https://www.youtube.com/watch?v=hZPL8QqiLi8)、[Down Dog](https://kotlinlang.org/lp/multiplatform/case-studies/down-dog)

### 邮政服务 {id=postal-services}

一个不太常见的例子是，一家拥有 377 年历史的国家邮政服务机构也采用了 Kotlin Multiplatform。挪威邮政企业 Posten Bring 借助 KMP 统一了数十个前后端系统中的复杂业务逻辑，简化了工作流程，将推出新服务所需的时间从几个月大幅缩短到几天。

**案例研究**　[Posten Bring](https://2024.javazone.no/program/a1d9aeac-ffc3-4b1d-ba08-a0568f415a02)

这些案例表明，Kotlin Multiplatform 几乎适用于任何行业或应用类型。无论你要构建金融科技应用、出行服务、教育平台还是其他产品，都可以根据项目需要灵活决定共享多少代码，同时保留原生体验。还可以查阅更完整的 [KMP 案例研究列表](https://kotlinlang.org/case-studies/?type=multiplatform)，了解其他在生产环境中使用这项技术的企业。

## 常见问题 {id=frequently-asked-questions}

### Kotlin Multiplatform 在生产环境中有哪些用途？ {id=what-is-kotlin-multiplatform-used-for-in-production}

Kotlin Multiplatform 可用于在 Android、iOS、桌面和 Web 平台之间共享业务逻辑、界面和核心功能。金融科技、教育、媒体和电子商务等行业的企业借助它降低开发成本，加快功能交付。

### Kotlin Multiplatform 适合初创企业吗？ {id=is-kotlin-multiplatform-suitable-for-startups}

适合。Kotlin Multiplatform 让初创企业能够通过一个共享代码库面向多个平台开发。对于需要尽快上市的 MVP，这一点尤其有价值。搭配 Compose Multiplatform 还可以共享界面，更快地构建原型。

### 大型企业可以逐步引入 Kotlin Multiplatform 吗？ {id=can-large-enterprises-adopt-kotlin-multiplatform-incrementally}

可以。Kotlin Multiplatform 支持渐进式集成。团队可以先共享业务逻辑层、网络层或数据层中的某一层，保留现有原生代码和界面。之后可以逐步扩大代码共享范围，无须重写整个应用。

Duolingo、Booking.com 和索尼等企业已成功将 Kotlin Multiplatform 集成到大型复杂应用中。

### 可以用 Kotlin Multiplatform 构建 SDK 吗？ {id=can-kotlin-multiplatform-be-used-to-build-sdks}

可以。共享的 Kotlin 代码会编译为平台专属二进制文件，并作为原生依赖项集成到各平台中。例如，飞利浦使用 Kotlin Multiplatform 开发 HealthSuite Digital Platform 移动 SDK。

### Kotlin Multiplatform 要求各平台共享所有代码吗？ {id=does-kotlin-multiplatform-require-sharing-all-code-across-platforms}

不要求。从核心业务逻辑到整个界面，Kotlin Multiplatform 允许团队自行决定共享范围。团队也可以按项目需要组合使用共享界面和原生界面。

### 什么是 Compose Multiplatform？它与 Kotlin Multiplatform 有什么关系？ {id=what-is-compose-multiplatform-and-how-does-it-relate-to-kotlin-multiplatform}

Compose Multiplatform 是由 Kotlin Multiplatform 驱动、基于 Google 的 Jetpack Compose 构建的声明式界面框架。它让团队能够在 Android、iOS、桌面和 Web 平台之间共享界面代码。2025 年，它对 iOS 的支持进入稳定阶段，自此 Kotlin Multiplatform 与 Compose Multiplatform 共同构成了完整的跨平台移动开发方案。

### 开发服务商可以在多个客户项目中使用 Kotlin Multiplatform 吗？ {id=can-agencies-use-kotlin-multiplatform-across-multiple-client-projects}

可以。即使交付时间紧张，服务商也可以跨项目复用 Kotlin Multiplatform 代码。Touchlab、IceRock 和 Mirego 等公司专注于 Kotlin Multiplatform 开发，并将其用于各类客户项目。
