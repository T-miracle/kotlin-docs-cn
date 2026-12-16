[//]: # (title: Kotlin Multiplatform 示例)
<show-structure for="none"/>

这里精选了一批项目，展示 Kotlin Multiplatform 在实际开发中可靠而独特的用法。

> 本页目前不接受投稿。
> 要将你的项目作为 Kotlin Multiplatform 示例展示，请在 GitHub 上为其添加 [kotlin-multiplatform-sample](https://github.com/topics/kotlin-multiplatform-sample) 主题。
> 有关如何让项目出现在主题页上的说明，请参阅 [GitHub 文档](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics#adding-topics-to-your-repository)。
>
{style="note"}

有些项目使用 Compose Multiplatform 实现用户界面，几乎共享了所有代码。另一些项目则使用原生代码实现界面，只共享数据模型和算法等部分。要从头创建自己的 Kotlin Multiplatform 应用，推荐使用 [Web 向导](https://kmp.jetbrains.com)。

你可以在 GitHub 的 [kotlin-multiplatform-sample](https://github.com/topics/kotlin-multiplatform-sample) 主题下找到更多示例项目。要了解整个生态系统，请查看 [kotlin-multiplatform](https://github.com/topics/kotlin-multiplatform) 主题。

### JetBrains 官方示例 {id=jetbrains-official-samples}

<table>
    <tr>
        <td>名称</td>
        <td>说明</td>
        <td>共享内容</td>
        <td>主要使用的库</td>
        <td>用户界面</td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/JetBrains/kotlinconf-app">KotlinConf 官方应用</a></strong>
        </td>
        <td><a href="https://kotlinconf.com/">KotlinConf</a> 的配套应用。
            Android、iOS、桌面端和 Web 客户端使用 Compose Multiplatform 共享界面。后端应用使用 <a href="https://ktor.io/">Ktor</a> 服务端框架和 <a href="https://www.jetbrains.com/help/exposed/home.html">Exposed</a> 数据库访问库。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>网络通信</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>ktor-client</code></li>
                <li><code>ktor-server</code></li>
                <li><code>multiplatform-settings</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS、桌面端 和 Web：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/JetBrains/compose-multiplatform/tree/master/examples/imageviewer">Image Viewer</a></strong>
        </td>
        <td>一款用于拍摄、查看和保存照片的应用，支持地图功能，使用 Compose Multiplatform 实现界面。
            该应用曾在 <a href="https://www.youtube.com/watch?v=FWVi4aV36d8">KotlinConf 2023</a> 上亮相。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>网络通信</li>
                <li>动画</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>play-services-maps</code></li>
                <li><code>play-services-locations</code></li>
                <li><code>android-maps-compose</code></li>
                <li><code>accompanist-permissions</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS、桌面端 和 Web：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/JetBrains/compose-multiplatform/tree/master/examples/chat">Chat</a></strong>
        </td>
        <td>以在线聊天为例，演示如何将 Compose Multiplatform 组件嵌入 SwiftUI 界面。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>网络通信</li>
            </list>
        </td>
        <td/>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS、桌面端 和 Web：Compose Multiplatform</li>
                <li>iOS：SwiftUI</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/kotlin-hands-on/jetcaster-kmp-migration">Jetcaster Multiplatform</a></strong>
        </td>
        <td>Compose 示例应用 <a href="https://github.com/android/compose-samples/tree/main/Jetcaster">Jetcaster</a> 的多平台版本。
            在原有 Android 版本的基础上添加了 iOS 和桌面目标，将界面迁移到 Compose Multiplatform，并将多个库替换为对应的多平台版本或替代方案。<a href="https://kotlinlang.org/docs/multiplatform/migrate-from-android.html">Jetcaster 迁移教程</a>介绍了迁移的原因和过程。
        </td>
        <td>
            <list>
                <li>模型</li>
                <li>网络通信</li>
                <li>界面</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>coil</code></li>
                <li><code>koin</code></li>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>kotlin-test</code></li>
                <li><code>ktor-client</code></li>
                <li>Room</li>
            </list>
        </td>
        <td>
            <list>
                <li>Android、iOS 和 桌面端：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/Kotlin/kmm-production-sample">KMM RSS Reader</a></strong>
        </td>
        <td>一款用于阅读 RSS 订阅源的示例应用，展示如何在生产环境中使用 Kotlin Multiplatform。
            界面采用原生实现，另有一个实验性分支演示如何在 iOS 和桌面端使用 Compose Multiplatform。网络通信使用
            <a href="https://ktor.io/docs/create-client.html">Ktor HTTP 客户端</a>，
            XML 解析采用原生实现，界面状态通过 Redux 架构共享。
        </td>
        <td>
            <list>
                <li>模型</li>
                <li>网络通信</li>
                <li>界面状态</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>ktor-client</code></li>
                <li><code>voyager</code></li>
                <li><code>coil</code></li>
                <li><code>multiplatform-settings</code></li>
                <li><code>napier</code></li>
                <li>SQLDelight</li>
            </list>
        </td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS 和 桌面端（实验性分支）：Compose Multiplatform</li>
                <li>iOS：SwiftUI</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/Kotlin/kmm-basic-sample">Kotlin Multiplatform Sample</a></strong>
        </td>
        <td>一款简单的计算器应用，展示如何使用预期声明和实际声明集成 Kotlin 与原生代码。
        </td>
        <td><p>算法</p></td>
        <td/>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>SwiftUI</li>
            </list>
        </td>
    </tr>
</table>

### 推荐示例 {id=recommended-samples}

<table>
    <tr>
        <td>名称</td>
        <td>说明</td>
        <td>共享内容</td>
        <td>主要使用的库</td>
        <td>用户界面</td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/joreilly/Confetti">Confetti</a></strong>
        </td>
        <td>这款应用通过获取和显示会议日程，展示了 Kotlin Multiplatform 和 Compose Multiplatform 的多种用法。
            它还支持 Wear 和 Auto 平台，客户端与服务端通过 GraphQL 通信。<a href="https://www.youtube.com/watch?v=uATlWUBSx8Q">KotlinConf 2023</a> 上有对该应用架构的深入讲解。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>网络通信</li>
                <li>数据存储</li>
                <li>导航</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>decompose</code></li>
                <li><code>koin</code></li>
                <li><code>jsonpathkt-kotlinx</code></li>
                <li><code>horologist</code></li>
                <li><code>google-cloud</code></li>
                <li><code>firebase</code></li>
                <li><code>bare-graphql</code></li>
                <li><code>apollo</code></li>
                <li><code>accompanist</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android、Auto 和 Wear：Jetpack Compose</li>
                <li>iOS、桌面端 和 Web：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/joreilly/PeopleInSpace">People In Space</a></strong>
        </td>
        <td>这个示例通过显示当前在太空中的人数和国际空间站的位置，
            展示了 Kotlin Multiplatform 支持的多种运行平台。
        </td>
        <td>
            <list>
                <li>模型</li>
                <li>网络通信</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>ktor-client</code></li>
                <li><code>koin</code></li>
                <li><code>multiplatform-settings</code></li>
                <li>SQLDelight</li>
            </list>
        </td>
        <td>
            <list>
                <li>Android 和 Wear OS：Jetpack Compose</li>
                <li>iOS、桌面端 和 Web：Compose Multiplatform</li>
                <li>iOS 和 macOS：SwiftUI</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/touchlab/DroidconKotlin">Sessionize / Droidcon</a></strong>
        </td>
        <td>一款使用 Sessionize API 查看 Droidcon 活动议程的应用。只要活动的演讲信息存储在 Sessionize 中，就可以为其定制此应用。
            该应用集成了 Firebase，因此运行时需要 Firebase 账号。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>网络通信</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>ktor-client</code></li>
                <li><code>koin</code></li>
                <li><code>multiplatform-settings</code></li>
                <li><code>firebase</code></li>
                <li><code>kermit</code></li>
                <li><code>accompanist</code></li>
                <li><code>hyperdrive-multiplatformx</code></li>
                <li>SQLDelight</li>
            </list>
        </td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/touchlab/KaMPKit">KaMPKit</a></strong>
        </td>
        <td>一组用于 Kotlin Multiplatform 开发的代码和工具，通过下载并显示犬种信息的示例，
            展示构建 Kotlin Multiplatform 应用时可选用的库、架构方案和最佳实践。详见这篇<a href="https://www.youtube.com/watch?v=EJVq_QWaWXE">视频教程</a>。
        </td>
        <td>
            <list>
                <li>模型</li>
                <li>网络通信</li>
                <li>视图模型</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>ktor-client</code></li>
                <li><code>koin</code></li>
                <li><code>multiplatform-settings</code></li>
                <li><code>kermit</code></li>
                <li>SQLDelight</li>
            </list>
        </td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS：SwiftUI</li>
            </list>
        </td>
    </tr>
</table>

### 其他社区示例 {id=other-community-samples}

<table>
    <tr>
        <td>名称</td>
        <td>说明</td>
        <td>共享内容</td>
        <td>主要使用的库</td>
        <td>用户界面</td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/xxfast/NYTimes-KMP">NYTimes KMP</a></strong>
        </td>
        <td>使用 Compose Multiplatform 实现的《纽约时报》应用，支持浏览和阅读文章。
            请注意，构建和运行该应用需要<a href="https://developer.nytimes.com/">《纽约时报》的 API 密钥</a>。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>网络通信</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>ktor-client</code></li>
                <li><code>molecule</code></li>
                <li><code>decompose</code></li>
                <li><code>horologist</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android 和 Wear：Jetpack Compose</li>
                <li>iOS、桌面端 和 Web：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/JoelKanyi/FocusBloom">Focus Bloom</a></strong>
        </td>
        <td>一款用于提高效率和管理时间的应用，用户可以安排任务并获得有关完成情况的反馈。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>动画</li>
                <li>数据存储</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx.serialization</code></li>
                <li><code>kotlinx.coroutines</code></li>
                <li><code>kotlinx.datetime</code></li>
                <li><code>koin</code></li>
                <li><code>navigation-compose</code></li>
                <li><code>multiplatform-settings</code></li>
                <li>SQLDelight</li>
            </list>
        </td>
        <td>
            <list>
                <li>Android、iOS 和 桌面端：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
<tr>
        <td>
            <strong><a href="https://github.com/razaghimahdi/Shopping-By-KMP">Shopping By KMP</a></strong>
        </td>
        <td>一款全栈跨平台应用，使用 Compose Multiplatform 实现界面，使用 Ktor 构建后端服务器。
            用户可以在 Android、iOS、Web、桌面端、Android Automotive 和 Android TV 上浏览、搜索和购买商品目录中的商品。所有平台共用 Kotlin 后端和 MySQL 数据库。
        </td>
        <td>
            <list>
                <li>模型和 API 数据传输对象（DTO）</li>
                <li>网络通信</li>
                <li>数据存储</li>
                <li>界面和界面状态</li>
                <li>视图模型</li>
                <li>动画</li>
                <li>导航</li>
                <li>用例</li>
                <li>单元测试和界面测试</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-serialization</code></li>
                <li><code>ktor-client</code></li>
                <li><code>ktor-server</code></li>
                <li><code>exposed</code></li>
                <li><code>koin</code></li>
                <li><code>coil3</code></li>
                <li><code>datastore</code></li>
                <li><code>google-map</code></li>
                <li><code>navigation-compose</code></li>
                <li><code>kotest</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android、iOS、Web、桌面端、车载平台 和 Android TV：Compose Multiplatform</li>
                <li>后端使用 Ktor Server API</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/SEAbdulbasit/recipe-app">Recipe App</a></strong>
        </td>
        <td>一款用于查看食谱的演示应用，展示了动画的用法。</td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>数据存储</li>
            </list>
        </td>
        <td><p><code>kotlinx-coroutines</code></p></td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS、桌面端 和 Web：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/dbaroncelli/D-KMP-sample">D-KMP-sample</a></strong>
        </td>
        <td>一款采用<a href="https://danielebaroncelli.medium.com/d-kmp-sample-now-leverages-ios-16-navigation-cebbb81ba2e7">
            基于 Kotlin Multiplatform 的声明式界面架构</a>的示例应用，用于获取和显示不同国家的疫苗接种统计数据。
        </td>
        <td>
            <list>
                <li>网络通信</li>
                <li>数据存储</li>
                <li>视图模型</li>
                <li>导航</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>ktor-client</code></li>
                <li><code>multiplatform-settings</code></li>
                <li>SQLDelight</li>
            </list>
        </td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS：SwiftUI</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/VictorKabata/Notflix">Notflix</a></strong>
        </td>
        <td>一款使用 <a href="https://www.themoviedb.org/">The Movie Database</a> 数据的应用，
            展示当前热度上升、即将上映以及广受欢迎的电影和电视剧。使用前需要在 The Movie Database 上创建 API 密钥。
        </td>
        <td>
            <list>
                <li>模型</li>
                <li>网络通信</li>
                <li>缓存</li>
                <li>视图模型</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>ktor-client</code></li>
                <li><code>multiplatform-settings</code></li>
                <li><code>napier</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android：Jetpack Compose</li>
                <li>iOS：SwiftUI</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/msasikanth/twine">Twine - RSS Reader</a></strong>
        </td>
        <td>Twine 是一款使用 Kotlin 和 Compose Multiplatform 构建的多平台 RSS 阅读器。
            它为浏览订阅源提供了美观易用的界面，支持 Material 3 基于内容的动态主题。
        </td>
        <td>
            <list>
                <li>模型</li>
                <li>网络通信</li>
                <li>数据存储</li>
                <li>界面</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-serialization</code></li>
                <li><code>kotlinx-datetime</code></li>
                <li><code>ktor-client</code></li>
                <li><code>napier</code></li>
                <li><code>decompose</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android 和 iOS：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/SEAbdulbasit/MusicApp-KMP">Music App KMP</a></strong>
        </td>
        <td>这款应用展示了如何在不同平台上与 MediaPlayer 等原生 API 交互，
            并使用 Spotify API 获取数据。
        </td>
        <td>
            <list>
                <li>模型</li>
                <li>网络通信</li>
                <li>界面</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-serialization</code></li>
                <li><code>ktor-client</code></li>
                <li><code>decompose</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android、iOS、桌面端 和 Web：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
    <tr>
        <td>
            <strong><a href="https://github.com/fethij/Rijksmuseum">Rijksmuseum</a></strong>
        </td>
        <td>Rijksmuseum 是一款使用 Kotlin 和 Compose Multiplatform 构建的多模块应用，用户可以沉浸式地探索
            阿姆斯特丹国立博物馆的艺术藏品。应用使用 Rijksmuseum API 获取和显示各类艺术品的详细信息，包括图片和说明。
        </td>
        <td>
            <list>
                <li>界面</li>
                <li>模型</li>
                <li>网络通信</li>
                <li>导航</li>
                <li>视图模型</li>
            </list>
        </td>
        <td>
            <list>
                <li><code>kotlinx-coroutines</code></li>
                <li><code>kotlinx-serialization</code></li>
                <li><code>ktor-client</code></li>
                <li><code>koin</code></li>
                <li><code>navigation-compose</code></li>
                <li><code>Coil</code></li>
                <li><code>Jetpack ViewModel</code></li>
            </list>
        </td>
        <td>
            <list>
                <li>Android、iOS、桌面端 和 Web：Compose Multiplatform</li>
            </list>
        </td>
    </tr>
</table>
