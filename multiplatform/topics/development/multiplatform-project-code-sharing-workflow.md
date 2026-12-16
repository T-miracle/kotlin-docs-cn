[//]: # (title: 代码共享工作流)

<web-summary>比较应用使用 Kotlin Multiplatform 共享代码的本地和远程两种方式，了解如何在开发期间切换工作流。</web-summary>

本页介绍应用在开发期间如何使用共享代码。有关项目各方面配置的概览，请参阅 [](multiplatform-project-configuration.md)。有关将框架接入 Xcode 项目的各种方式，请参阅 [](multiplatform-ios-integration-overview.md)。

应用可以将 Kotlin Multiplatform 共享模块的代码用作_本地_或_远程_依赖项。使用本地依赖项时，在构建应用的过程中从源码构建共享代码即可，无需发布共享代码。你也可以将包含共享代码的构件发布到某个位置，让应用像使用其他第三方依赖项一样，将其用作远程依赖项。

各工作流的成本因平台而异。例如，Android 应用和桌面 JVM 应用通过 Kotlin 构建直接使用共享代码，已发布的构件通常也包含源码，因此浏览和调试远程依赖项都很简单。iOS 应用以二进制框架的形式使用共享代码，工作流相对复杂。有关 iOS 集成的详情，请参阅 [](multiplatform-ios-integration-overview.md)。

## 本地方式：分发源码 {id=local-source-distribution}

采用本地分发时，应用无需等待 Kotlin Multiplatform 模块发布即可使用其中的代码。例如，当 Android 和 iOS 团队的成员都希望编辑共享的 Kotlin Multiplatform 代码时，就可以采用这种工作流。

对于采用单一仓库的项目，可以将本地分发作为默认工作流，省去发布构件的步骤。也可以在远程工作流之外，使用本地分发进行本地开发。详情请参阅 [](#speed-up-local-development-by-switching-to-a-local-dependency)。

当所有团队成员都能参与整个项目的代码修改时，这种工作流最有效。也就是说，更改通用代码后，大家还要能相应地修改 Android 和 iOS 代码。理想情况下，每位团队成员都会安装 IntelliJ IDEA 或 Android Studio，以及 Xcode，以便在修改通用代码后打开并运行 Android 和 iOS 应用。

<table>
  <tr>
     <th>优点</th>
     <th>缺点</th>
  </tr>
  <tr>
  <td>
    <list>
       <li>Android 和 iOS 团队的成员都能轻松编辑 Kotlin Multiplatform 代码，共同承担编写和维护共享代码的责任。这有助于避免团队各自为战，促进协作。</li>
       <li>无需单独管理共享代码的版本或发布共享代码。</li>
       <li>iOS 团队成员无需等待构件生成和发布，开发速度更快。</li>
   </list>
</td>
<td>
  <list>
    <li>团队成员需要在自己的计算机上配置完整的开发环境。</li>
    <li>随着共享代码增多、团队规模扩大，管理变更会越来越困难。</li>
  </list>
</td>
</tr>
</table>

## 远程方式：分发构件 {id=remote-artifact-distribution}

采用远程分发时，共享代码会以构件的形式发布到 Maven 仓库等位置，应用可以像使用其他依赖项一样使用它。不同应用可以采用不同工作流。例如，Android 应用可以在本地使用共享代码，iOS 应用则可以远程使用。

要在现有项目中逐步引入 Kotlin Multiplatform，通常会采用远程分发。将项目代码存放在两个或更多仓库中的团队也主要采用远程分发。

<table>
  <tr>
     <th>优点</th>
     <th>缺点</th>
  </tr>
  <tr>
  <td>应用团队无需构建或编辑共享代码，每个应用都可以继续使用当前版本，直到准备好更新。</td>
<td>
  <list>
    <li>修改和构建共享代码时需要发布构件并管理版本，因此应用开发者的工作流会变慢。</li>
   <li>共享代码的维护工作完全由参与共享代码开发的团队成员承担。</li>
   <li>各库的开发团队需要确保各个库使用的共享依赖项版本和 Kotlin 版本彼此兼容。请参阅<a anchor="keeping-track-of-versions-of-consumed-libraries">跟踪所用库的版本</a>。</li>
  </list>
</td>
</tr>
</table>

### 跟踪所用库的版本 {id=keeping-track-of-versions-of-consumed-libraries}

当应用使用多个独立发布的 Kotlin Multiplatform 库时，构建系统会为这些库共用的每个依赖项（例如共用的平台模块、`kotlinx.coroutines` 或 Ktor）解析出一个版本。默认情况下，Gradle 会选择所请求版本中的最高版本，因此更新某个库时，其他库使用的依赖项也可能随之更新。为了避免意外变更，各库的开发团队应就共用依赖项的版本达成一致。例如，可以发布一个所有库项目共用的版本目录。

构建各个库所用的 Kotlin 版本也很重要。Kotlin 编译器可以使用相同或更早版本的 Kotlin 生成的 klib 构件，但不保证能读取更高版本生成的 klib。对于 cinterop 生成的 klib，不同 Kotlin 版本之间没有兼容性保证。构建使用这些库的项目（如生成 iOS 框架的模块）时，所用的 Kotlin 版本应不低于任何一个库所用的版本。升级 Kotlin 时也应先升级使用这些库的项目。详情请参阅 [Kotlin klib 二进制文件](https://kotlinlang.org/docs/kotlin-evolution-principles.html#kotlin-klib-binaries)。

## 切换到本地依赖项以加快本地开发 {id=speed-up-local-development-by-switching-to-a-local-dependency}

即使应用通过远程方式使用共享代码，开发新改动时仍可切换到本地依赖项，待改动发布后再切回已发布版本。

对于使用 Gradle 构建的应用（如 Android 应用和桌面 JVM 应用），请通过 `includeBuild()` 将包含共享代码的项目引入[复合构建](https://docs.gradle.org/current/userguide/composite_builds.html)。如果引入项目的组名和名称与已发布构件相同，Gradle 就会从源码构建该项目，无需下载已发布版本。

对于 iOS 应用，请参阅[为本地开发配置本地依赖项](multiplatform-ios-integration-overview.md#direct-dependency-for-local-development-remote-for-publishing)。

## 下一步 {id=what-s-next}

* [了解模块配置](multiplatform-project-module-configurations.md)
* [了解仓库配置](multiplatform-project-repository-configurations.md)
* [选择 iOS 集成方式](multiplatform-ios-integration-overview.md)
