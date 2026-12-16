[//]: # (title: 仓库配置)

<web-summary>比较 Kotlin Multiplatform 应用和共享模块使用单一仓库、两个仓库、三个仓库及更多仓库的配置方式。</web-summary>

本页介绍如何将应用和共享模块的代码分配到各个仓库，以及每种方式适用的场景。

## 单一仓库：所有代码集中存放 {id=monorepo-everything-in-one-repository}

单一仓库（monorepo）是一种常见的仓库配置，也是 Kotlin Multiplatform 示例和教程采用的方式。在这种配置下，同一个仓库中既有 Android 和 iOS 应用，也有共享模块，或者包含聚合模块在内的多个模块：

![单一仓库配置](monorepo-configuration-1.svg){width=700}

![单一仓库配置](monorepo-configuration-2.svg){width=700}

通常，iOS 应用通过直接集成或 CocoaPods 集成，将 Kotlin Multiplatform 共享模块作为普通框架使用。详情和相关教程请参阅 [](multiplatform-ios-integration-overview.md)。

如果仓库使用版本控制，应用和共享模块就会共用同一版本号。

<table>
  <tr>
     <th>优点</th>
     <th>缺点</th>
  </tr>
  <tr>
  <td>
    <list>
       <li>借助向导即可轻松配置。</li>
       <li>所有代码都在同一个仓库中，iOS 开发者可以轻松参与 Kotlin Multiplatform 代码的开发。</li>
</list>
</td>
<td>
<list>
  <li>iOS 开发者需要安装和配置不熟悉的工具。</li>
<li>如果现有应用已经存放在不同的仓库中，这种方式通常不适用。</li>
</list>
</td>
</tr>
</table>

如果现有 Android 和 iOS 应用已经分属不同仓库，无需合并仓库，可以将 Kotlin Multiplatform 部分添加到 Android 仓库或一个独立仓库中。

## 两个仓库：Android 与共享代码 | iOS {id=two-repositories-android-shared-ios}

另一种项目配置是使用两个仓库。在这种情况下，Kotlin Multiplatform 仓库包含 Android 应用和共享模块（包括聚合模块），另一个仓库中的 Xcode 项目则包含 iOS 应用：

![双仓库配置](two-repositories.svg){width=700}

Android 和 iOS 应用可以分别管理版本，共享模块则与 Android 应用一起管理版本。

## 三个仓库：Android | iOS | 共享代码 {id=three-repositories-android-ios-shared}

还有一种选择是为 Kotlin Multiplatform 模块设置单独的仓库。Android 和 iOS 应用也各自存放在独立的仓库中，项目的共享代码可以包含多个功能模块和用于 iOS 的聚合模块：

![三仓库配置](three-repositories.svg){width=700}

每个项目都可以独立管理版本。还必须为 Android 或 JVM 平台管理并发布 Kotlin Multiplatform 模块的各个版本。你可以独立发布各个功能模块，也可以只发布聚合模块，让 Android 应用依赖它。

与将 Kotlin Multiplatform 模块放在 Android 项目中的方案相比，单独发布 Android 构件可能会增加 Android 开发者的工作复杂度。

Android 和 iOS 团队使用同一批带版本号的构件时，两边使用的版本就能保持一致。从团队协作的角度看，也能避免让人觉得 Kotlin Multiplatform 共享代码“归 Android 开发者所有”。对于已经在功能开发中发布带版本号的内部 Kotlin 包和 Swift 包的大型项目，发布共享 Kotlin 构件可以自然地融入现有工作流。

## 多个仓库：Android | iOS | 多个库 {id=many-repositories-android-ios-multiple-libraries}

如果要在多个平台的多个应用间共享功能，你可能更愿意使用多个仓库存放 Kotlin Multiplatform 代码。例如，可以将整个产品共用的日志库放在一个单独的仓库中，独立管理其版本。

在这种情况下，你会有多个 Kotlin Multiplatform 库仓库。每个库都独立管理版本和发布构件，包括 iOS（.klib）构件。如果多个 iOS 应用使用不同的库组合，每个应用都需要自己的聚合模块，依赖该应用使用的库。

推荐将聚合模块放在 iOS 应用的仓库中。聚合模块本身不包含功能代码，只列出库及其版本，并在 iOS 构建过程中在本地构建 iOS 框架。这样，iOS 应用可以单独更新各个库。如果有多个 iOS 应用，每个应用都能选用自己需要的库组合：

![每个 iOS 应用仓库都有自己的聚合模块，用于解析选定的已发布共享库，并构建独立的 iOS 框架。](umbrella-module-ios-repo.svg)

另外，也可以为每个应用额外设置一个仓库存放聚合模块，从该仓库为应用发布预构建的聚合框架：

![多仓库配置](many-repositories.svg){width=700}

使用单独的聚合模块仓库虽然可行，但每次更新库都需要修改两个仓库，这往往会导致更新集中发布，并增加团队间的协调工作。有关详细对比和推荐配置，请参阅 [](multiplatform-ios-umbrella-module-placement.md)。

每个库还必须为 Android 或 JVM 平台管理和发布版本。应用和各个库可以独立管理版本。

## 另请参阅 {id=see-also}

* [项目配置概览](multiplatform-project-configuration.md)
* [了解代码共享工作流](multiplatform-project-code-sharing-workflow.md)
* [选择聚合模块的存放位置](multiplatform-ios-umbrella-module-placement.md)
