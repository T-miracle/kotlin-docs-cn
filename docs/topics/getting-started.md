# 开始使用 Kotlin

<tldr>
<p>最新 Kotlin 版本为<b> <a href="%kotlinLatestWhatsnew%">%kotlinVersion%</a></b></p>
</tldr>

Kotlin 是一门简洁、现代的跨平台语言，能与 Java 和其他语言互操作。

刚接触 Kotlin？参加 Kotlin 之旅，直接在浏览器中学习基础知识。

<a href="kotlin-tour-welcome.md" as="button" mode="classic" icon="arrow-right" icon-position="right">开始 Kotlin 之旅</a>

## 安装 Kotlin {id="安装Kotlin"}

每个版本的 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 和 [Android Studio](https://developer.android.com/studio) 都内置了 Kotlin。
请下载并安装其中一个 IDE，开始使用 Kotlin。

## 选择开发场景 {id=choose-your-kotlin-use-case}

<tabs>

<tab id="console" title="控制台">

先创建一个 Kotlin 控制台应用，再为它编写单元测试。

1. **[使用 IntelliJ IDEA 项目向导创建基本的 JVM 应用程序](jvm-get-started.md)。**

2. **[编写你的第一个单元测试](jvm-test-using-junit.md)。**

</tab>

<tab id="backend" title="后端">

你可以在现有 Java 项目中引入 Kotlin，也可以从头创建后端应用。

* **将 Kotlin 引入你的 Java 项目：**

  * [配置 Java 项目以使用 Kotlin](mixing-java-kotlin-intellij.md)
  * [为你的 Java Maven 项目添加 Kotlin 测试](jvm-test-using-junit.md)

* **使用 Kotlin 从零创建后端应用：**

  * [使用 Spring Boot 创建 RESTful Web 服务](jvm-get-started-spring-boot.md)
  * [使用 Ktor 创建 HTTP API](https://ktor.io/docs/creating-http-apis.html)

</tab>

<tab id="cross-platform-mobile" title="跨平台">

使用 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 开发跨平台应用。

1. **[配置跨平台开发环境](https://kotlinlang.org/docs/multiplatform/quickstart.html)。**

2. **创建你的第一个 iOS 和 Android 应用程序：**

   * 创建跨平台应用时，可以选择以下两种共享方式。
     * [在保持原生 UI 的同时共享业务逻辑](https://kotlinlang.org/docs/multiplatform/multiplatform-create-first-app.html)
     * [共享业务逻辑和 UI](https://kotlinlang.org/docs/multiplatform/compose-multiplatform-create-first-app.html)
   * [让你现有的 Android 应用在 iOS 上运行](https://kotlinlang.org/docs/multiplatform/multiplatform-integrate-in-existing-app.html)
   * [使用 Ktor 和 SQLDelight 创建跨平台应用](https://kotlinlang.org/docs/multiplatform/multiplatform-ktor-sqldelight.html)

3. **浏览[示例项目](https://kotlinlang.org/docs/multiplatform/multiplatform-samples.html)**。


</tab>

<tab id="android" title="Android">

要使用 Kotlin 开发 Android 应用，请参阅 [Google 的 Kotlin 开发入门指南](https://developer.android.com/kotlin/get-started)。

</tab>
</tabs>

## 获取支持 {id=get-support}

如果遇到困难，可以在 ![Slack](slack.svg){width=25}{type="joined"} Slack 上寻求帮助（[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)），也可以通过[问题跟踪器](https://youtrack.jetbrains.com/issues/KT) 反馈问题。

如果你发现本页有遗漏或表述不清的地方，欢迎[提交反馈](https://surveys.hotjar.com/d82e82b0-00d9-44a7-b793-0611bf6189df)。
