[//]: # (title: API 参考)

<web-summary>查阅 Kotlin 官方库和工具的 API 文档，包括标准库、协程库和序列化库等。</web-summary>

这里汇集了 Kotlin 官方库和工具的 API 文档链接。

> 要查找 Kotlin Multiplatform 库，请访问 [**klibs.io**](https://klibs.io)。
>
{style="tip"}

<deflist>
    <def title="标准库（stdlib）" id="api-references-cards">
        <p>Kotlin 标准库提供集合、文本和字符串处理、区间、序列等核心 API。它还扩展了平台专属 API，方便你以符合 Kotlin 习惯的方式使用这些 API。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/JetBrains/kotlin">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/core/kotlin-stdlib/">浏览 API</a></p>
    </def>
    <def title="测试库（kotlin.test）">
        <p>这个多平台测试库提供通用的测试注解和实用函数，可以与各平台的主流测试框架集成，让你在 Kotlin 生态系统的不同平台上获得一致的测试体验。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/JetBrains/kotlin">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/core/kotlin-test/">浏览 API</a></p>
    </def>
    <def title="协程（kotlinx.coroutines）">
        <p>使用 Kotlin 协程进行异步编程的库。它支持结构化并发、异步流和测试等，还提供互斥锁、信号量等同步原语。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/Kotlin/kotlinx.coroutines">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/kotlinx.coroutines/">浏览 API</a></p>
    </def>
    <def title="序列化（kotlinx.serialization）">
        <p>这个多平台序列化库通过编译期机制，以类型安全的方式在 Kotlin 对象与 JSON、CBOR、Protocol Buffers 等多种格式之间相互转换。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/Kotlin/kotlinx.serialization">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/kotlinx.serialization/">浏览 API</a></p>
    </def>
    <def title="Kotlin I/O 库（kotlinx-io）">
        <p>这个多平台库用于底层 I/O 操作，为读写二进制流和缓冲区提供抽象，兼顾各个 Kotlin 平台上的效率和可移植性。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/Kotlin/kotlinx-io">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/kotlinx-io/">浏览 API</a></p>
    </def>
    <def title="日期与时间（kotlinx-datetime）">
        <p>这个多平台库用于基于日历的计算，提供日期值的表示方式，并支持针对特定时区的操作。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/Kotlin/kotlinx-datetime">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/kotlinx-datetime/">浏览 API</a></p>
    </def>
    <def title="不可变集合（kotlinx.collections.immutable）">
        <p>这个多平台库提供不可变集合和持久化集合的接口与实现。不同版本的集合共享底层结构，写入时只复制必要的部分，无需复制整个集合。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/Kotlin/kotlinx.collections.immutable">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/kotlinx.collections.immutable/">浏览 API</a></p>
    </def>
    <def title="Kotlin Gradle 插件（kotlin-gradle-plugin）">
        <p>用于编译、测试和打包 Kotlin 代码的 Gradle 插件。这些插件可以简化 JVM 和多平台项目的构建，管理依赖项，并与 IDE 和持续集成系统集成。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/JetBrains/kotlin/tree/master/libraries/tools/kotlin-gradle-plugin">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/kotlin-gradle-plugin/">浏览 API</a></p>
    </def>
    <def title="Ktor">
        <p>使用 Kotlin 构建异步网络客户端和服务端的框架。Ktor 注重可扩展性和灵活性，与协程深度集成，支持非阻塞 I/O 和结构化并发。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/ktorio/ktor">在 GitHub 上查看</a></p>
        <p><a href="https://api.ktor.io/">浏览 API</a></p>
    </def>
    <def title="JVM 元数据（kotlin-metadata-jvm）">
        <p>用于读写 JVM 类文件中 Kotlin 元数据的库，主要供注解处理器、静态分析器和编译器插件等工具使用。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/JetBrains/kotlin/tree/master/libraries/kotlinx-metadata">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/kotlinx-metadata-jvm/">浏览 API</a></p>
    </def>
    <def title="Compose Multiplatform Material3">
        <p>这个多平台库用于通过 Material Design 3 组件构建用户界面。API 参考中附有 Material 3 组件库，可供预览各个可组合项。</p>
        <p><img src="github.svg" width="18" alt="GitHub"/> <a href="https://github.com/JetBrains/compose-multiplatform-core/tree/jb-main/compose/material3">在 GitHub 上查看</a></p>
        <p><a href="https://kotlinlang.org/api/compose-multiplatform/material3/">浏览 API</a></p>
    </def>
</deflist>
