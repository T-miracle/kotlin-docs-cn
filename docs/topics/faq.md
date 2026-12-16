[//]: # (title: Kotlin 常见问题)

<web-summary>Kotlin 是由 JetBrains 开发的简洁的多平台编程语言。</web-summary>

### Kotlin 是什么？ {id=what-is-kotlin}

Kotlin 是一门开源的静态类型编程语言，支持 JVM、Android、JavaScript、Wasm 和原生平台。它由 [JetBrains](https://www.jetbrains.com) 开发，项目始于 2010 年，很早就已开源。首个正式版本 1.0 于 2016 年 2 月发布。

### Kotlin 当前的版本是多少？ {id=what-is-the-current-version-of-kotlin}

当前发布的版本为 %kotlinVersion%，发布日期为 %kotlinReleaseDate%。更多信息见 [GitHub](https://github.com/jetbrains/kotlin)。

### Kotlin 免费吗？ {id=is-kotlin-free}

是的。Kotlin 一直免费，今后也会继续免费。它采用 Apache 2.0 许可证，源码可在 [GitHub](https://github.com/jetbrains/kotlin) 上获取。

### Kotlin 是面向对象的语言还是函数式语言？ {id=is-kotlin-an-object-oriented-language-or-a-functional-one}

Kotlin 兼具面向对象和函数式编程的语言结构。你可以任选一种风格，也可以结合两者。Kotlin 原生支持高阶函数、函数类型、Lambda 表达式等特性，很适合学习或实践函数式编程。

### 相比 Java，Kotlin 有哪些优势？ {id=what-advantages-does-kotlin-give-me-over-the-java-programming-language}

Kotlin 更简洁。据粗略估计，代码行数可减少约 40%。类型安全性也更高，例如非空类型有助于减少空指针异常（NPE）。智能转换、高阶函数、扩展函数以及带接收者的 Lambda 表达式等特性，让你能写出富有表现力的代码，也方便创建领域特定语言（DSL）。
 
### Kotlin 与 Java 兼容吗？ {id=is-kotlin-compatible-with-the-java-programming-language}

兼容。Kotlin 与 Java 可以完全互操作。Kotlin 在设计时尤其重视与现有代码库的兼容性。你可以轻松地[从 Java 调用 Kotlin 代码](java-to-kotlin-interop.md)，也可以[从 Kotlin 调用 Java 代码](java-interop.md)，从而降低引入 Kotlin 的难度和风险。[IDE 内置的 Java 到 Kotlin 自动转换器](mixing-java-kotlin-intellij.md#convert-java-files-to-kotlin)也能简化现有代码的迁移。

### Kotlin 可以用来做什么？ {id=what-can-i-use-kotlin-for}

Kotlin 可用于后端、Web 前端、Android 应用和多平台库等多种开发场景。Kotlin/Native 将支持范围扩展到 macOS、iOS 和一些嵌入式系统。除了移动应用和服务端应用，开发者还用 Kotlin 编写基于 JavaScript 或 JavaFX 的客户端，或开展数据科学工作。

### 可以用 Kotlin 开发 Android 应用吗？ {id=can-i-use-kotlin-for-android-development}

可以。Kotlin 是 Android 优先支持的编程语言之一。包括 Basecamp、Pinterest 在内的数百款 Android 应用已使用 Kotlin。详情请参阅 [Android 开发资料](android-overview.md)。

### 可以用 Kotlin 做后端开发吗？ {id=can-i-use-kotlin-for-backend-development}

可以。Kotlin 与 JVM 完全兼容，因此可以使用 Spring Boot、Vert.x、JSF 等现有框架。也有专门用 Kotlin 编写的框架，例如 [Ktor](https://github.com/kotlin/ktor)。详情请参阅[后端开发概览](server-overview.md)。

### 可以用 Kotlin 做 Web 开发吗？ {id=can-i-use-kotlin-for-web-development}

可以。开发 Web 后端时，Kotlin 可以与 [Ktor](https://ktor.io/)、[Spring](https://spring.io/) 等框架配合使用，帮助你高效构建服务端应用。还可以使用 Kotlin/Wasm 开发 Web 前端。请参阅 [Kotlin/Wasm 入门指南](wasm-get-started.md)。

### 可以用 Kotlin 开发桌面应用吗？ {id=can-i-use-kotlin-for-desktop-development}

可以。你可以使用 JavaFX、Swing 等 Java UI 框架，也可以使用 [TornadoFX](https://github.com/edvin/tornadofx) 等专为 Kotlin 设计的框架。

### 可以用 Kotlin 做原生开发吗？ {id=can-i-use-kotlin-for-native-development}

可以。Kotlin/Native 是 Kotlin 的一部分，可以把 Kotlin 编译成无需虚拟机即可运行的原生代码。你可以在主流桌面平台、移动平台甚至一些物联网设备上试用。详情请参阅 [Kotlin/Native 文档](native-overview.md)。

### 哪些 IDE 支持 Kotlin？ {id=what-ides-support-kotlin}

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 和 [Android Studio](https://developer.android.com/kotlin/get-started) 都内置了 JetBrains 开发的官方 Kotlin 插件，开箱即用。你还可以安装 [Visual Studio Code 的官方 Kotlin by JetBrains 扩展](kotlin-lsp.md#kotlin-in-visual-studio-code)，它由 Kotlin 语言服务器提供支持，目前处于 [Alpha 阶段](components-stability.md#stability-levels-explained)。

其他 IDE 和代码编辑器的 Kotlin 插件由社区维护。

你也可以使用 [Kotlin Playground](https://play.kotlinlang.org) 在浏览器中编写、运行和分享 Kotlin 代码，或通过[命令行编译器](command-line.md)直接编译和运行应用。
  
### 哪些构建工具支持 Kotlin？ {id=what-build-tools-support-kotlin}

JVM 平台上主要的构建工具包括 [Gradle](gradle.md) 和 [Maven](maven.md)。面向客户端 JavaScript 开发时，也有相应的构建工具可用。

### Kotlin 会编译成什么？ {id=what-does-kotlin-compile-down-to}

以 JVM 为目标时，Kotlin 会生成与 Java 兼容的字节码。

以 JavaScript 为目标时，Kotlin 可以根据目标配置生成 ES5、ES2015 或 ES2020 代码。
生成的代码兼容 AMD、CommonJS 等模块系统。

以原生平台为目标时，Kotlin 通过 LLVM 生成平台专属代码。

### Kotlin 支持哪些 JVM 目标版本？ {id=which-versions-of-jvm-does-kotlin-target}

你可以选择用于运行程序的 JVM 版本。默认情况下，Kotlin/JVM 编译器生成与 Java 8 兼容的字节码。要利用新版 Java 提供的优化，可以显式将目标 Java 版本设为 9 到 28 之间的某个版本。此时生成的字节码可能无法在更早的版本上运行。
从 [Kotlin 1.5](whatsnew15.md#new-default-jvm-target-1-8) 起，编译器不再支持生成与 Java 8 以前的版本兼容的字节码。

### Kotlin 难学吗？ {id=is-kotlin-hard}

Kotlin 借鉴了 Java、C#、JavaScript、Scala 和 Groovy 等语言的设计。我们尽量让 Kotlin 易于上手，让学习者在几天内就能读写 Kotlin 代码。掌握惯用写法和一些高级特性可能需要更长时间，但总体而言，这门语言并不复杂。详情请参阅[学习资料](learning-materials-overview.md)。
 
### 哪些公司在使用 Kotlin？ {id=what-companies-are-using-kotlin}
 
使用 Kotlin 的公司很多，难以一一列举。通过博客、GitHub 仓库或演讲公开介绍过 Kotlin 使用情况的知名公司包括 [Square](https://medium.com/square-corner-blog/square-open-source-loves-kotlin-c57c21710a17)、[Pinterest](https://www.youtube.com/watch?v=mDpnc45WwlI) 和 [Basecamp](https://signalvnoise.com/svn3/using-kotlin-to-make-android-apis-fun-again/)。
 
### 谁在开发 Kotlin？ {id=who-develops-kotlin}

Kotlin 由 [JetBrains 的工程师团队（目前有 100 多人）](https://www.jetbrains.com/)开发，首席语言设计师是 Michail Zarečenskij。除了核心团队，GitHub 上还有超过 250 位外部贡献者。

### 在哪里可以进一步了解 Kotlin？ {id=where-can-i-learn-more-about-kotlin}

建议先浏览 [Kotlin 官网](https://kotlinlang.org)。要开始使用 Kotlin，可以安装一款[官方支持的 IDE](kotlin-ide.md)，也可以[在线试用](https://play.kotlinlang.org)。

### 有哪些介绍 Kotlin 的书？ {id=are-there-any-books-on-kotlin}

市面上有不少 Kotlin 书籍。我们在[书籍](books.md)页面列出了读过并推荐给初学者的几本书。更多书目见社区在 [kotlin.link](https://kotlin.link/) 上维护的列表。

### 有哪些 Kotlin 在线课程？ {id=are-any-online-courses-available-for-kotlin}

在 JetBrains Academy 的 [Kotlin 核心课程](https://hyperskill.org/tracks?category=4&utm_source=jbkotlin_hs&utm_medium=referral&utm_campaign=kotlinlang-docs&utm_content=button_1&utm_term=22.03.23)中，你可以一边构建能实际运行的应用，一边学习 Kotlin 的基础知识。

还可以选修以下课程：
* Kevin Jones 的 [Pluralsight 课程《Kotlin 入门》](https://www.pluralsight.com/courses/kotlin-getting-started)。
* Hadi Hariri 的 [O'Reilly 课程《Kotlin 编程入门》](https://www.oreilly.com/library/view/introduction-to-kotlin/9781491964125/)。

我们的 [YouTube 频道](https://www.youtube.com/c/Kotlin)还提供其他教程和相关内容。

### Kotlin 有开发者社区吗？ {id=does-kotlin-have-a-community}

有，Kotlin 社区非常活跃。开发者常在 [Kotlin 论坛](https://discuss.kotlinlang.org)和 [Stack Overflow](https://stackoverflow.com/questions/tagged/kotlin) 上交流，在 [Kotlin Slack](https://slack.kotlinlang.org) 上尤其活跃。截至 2020 年 4 月，Kotlin Slack 已有近 3 万名成员。

### 有哪些 Kotlin 活动？ {id=are-there-kotlin-events}
 
许多用户组和线下聚会都以 Kotlin 为主题，你可以在[官网上查看列表](https://kotlinlang.org/user-groups/user-group-list.html)。世界各地的社区还会组织 [Kotlin Night](kotlin-night-guidelines.md) 活动。

### Kotlin 有专门的技术大会吗？ {id=is-there-a-kotlin-conference}

有。[KotlinConf](https://kotlinconf.com/) 是 JetBrains 主办的年度大会，来自世界各地的开发者、爱好者和专家会在这里分享 Kotlin 知识和实践经验。

除了技术演讲和工作坊，KotlinConf 还安排了社区互动和社交活动，方便参会者结识其他 Kotlin 开发者、交流想法，促成合作并推动社区发展。

世界各地的其他技术大会也有 Kotlin 相关议题。你可以在官网查看[即将举行的演讲](https://kotlinlang.org/community/talks.html?time=upcoming)。

### Kotlin 有社交媒体账号吗？ {id=is-kotlin-on-social-media}

有。你可以订阅 [Kotlin YouTube 频道](https://www.youtube.com/c/Kotlin)，或在 [Twitter](https://twitter.com/kotlin) 和 [Bluesky](https://bsky.app/profile/kotlinlang.org) 上关注 Kotlin。

### 还有哪些 Kotlin 在线资源？ {id=any-other-online-kotlin-resources}

官网汇集了多种[在线资源](https://kotlinlang.org/community/)，包括社区成员编写的 [Kotlin 摘要](https://kotlin.link)、[电子通讯](http://kotlinweekly.net)和[播客](https://talkingkotlin.com)等。

### 在哪里可以获取高清 Kotlin 标志？ {id=where-can-i-get-an-hd-kotlin-logo}

可以[在这里下载标志](https://resources.jetbrains.com/storage/products/kotlin/docs/kotlin_logos.zip)。使用时，请遵守压缩包中 `guidelines.pdf` 的规定以及 [Kotlin 品牌使用指南](https://kotlinfoundation.org/guidelines/)。

更多信息请参阅 [Kotlin 品牌素材](kotlin-brand-assets.md)。
