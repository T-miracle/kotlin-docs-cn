[//]: # (title: Kotlin Multiplatform IDE 插件版本)

[Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)可帮助你开发面向 Android、iOS、桌面和 Web 平台的多平台应用。为顺利开发 Kotlin Multiplatform 项目，请使用最新版插件。

该插件支持 IntelliJ IDEA 和 Android Studio：
* IntelliJ IDEA：macOS 需要 2025.1.1.1 或更高版本，Windows 和 Linux 需要 2025.2.2 或更高版本。
* Android Studio：macOS 需要 Narwhal 2025.1.1 或更高版本，Windows 和 Linux 需要 Otter 2025.2.1 或更高版本。

有关 Kotlin Multiplatform Gradle 插件的信息，请参阅 [DSL 参考](multiplatform-dsl-reference.md)和[兼容性指南](multiplatform-compatibility-guide.md)。

## 升级到最新版本 {id="update-to-the-latest-release"}

Kotlin Multiplatform 插件发布新版本时，IDE 会提示你更新。接受提示即可升级到最新版。你也可以在 **Settings | Plugins** 中查看插件版本并手动更新。

每次 IntelliJ IDEA 或 Android Studio 发布新版本时，Kotlin Multiplatform IDE 插件也会随之更新，版本号与对应的 IDE 保持一致。

以下列出了工具链进入稳定阶段之前发布的主要版本。

## 历史版本详情 {id="previous-release-details" collapsible="true"}

下表列出了 Kotlin Multiplatform IDE 插件的历史版本：

<table>
<tr>
<th>
版本信息 </th>
<th>
版本亮点 </th>
<th>
兼容的 Kotlin 版本 </th>
</tr>
<tr id="0.9">
<td>

**0.9**

发布日期：2025 年 5 月 19 日

</td>
<td>

Kotlin Multiplatform 插件经过全面重写，提供以下功能：

* 在支持的 IDE 中集成 **New Project** 向导。
* 预先检查开发环境，帮助发现并解决 Java、Android、Xcode 和 Gradle 配置问题。
* 为所有支持的平台自动生成运行配置，并提供 iOS 和 Android 设备选择器。
* 支持在 Swift 与 Kotlin 代码之间导航和调试，并提供 Swift 语法高亮和快速文档查看功能。
* 支持 Compose Multiplatform 资源，以及通用代码的自动补全和 UI 预览。现在可以安全地卸载[旧版 Compose Multiplatform 插件](https://plugins.jetbrains.com/plugin/16541-compose-multiplatform-ide-support)。
* 支持 Compose 热重载。在桌面 JVM 目标上，无需重启应用即可立即看到 UI 变化。详情请参阅[热重载文档](compose-hot-reload.md)。

已知问题：

* 在 Android Studio 中，Compose 调试器目前不支持 Kotlin 2.1.20 和 2.1.21 版本。这个问题将在 Kotlin 2.2.0-RC2 版本中得到解决。

</td>
<td>

该插件可与[任何版本的 Kotlin](https://kotlinlang.org/docs/releases.html#release-details) 配合使用，但大部分功能需要 Kotlin 2.1.21 或更高版本。为了获得最佳体验，建议将 Kotlin 升级到最新稳定版。

此版本还要求启用 K2 模式。请在 **Settings** | **Languages & Frameworks** | **Kotlin** 中选中 **Enable K2 mode**。

</td>
</tr>
<tr>
<td>

**0.8.4**

发布日期：2024 年 12 月 6 日

</td>
<td>

* 支持 Kotlin 的 [K2 模式](https://kotlinlang.org/docs/k2-compiler-migration-guide.html#support-in-ides)，从而提升稳定性并优化代码分析功能。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.8.3**

发布日期：2024 年 7 月 23 日

</td>
<td>

* 修复了与 Xcode 兼容性相关的问题。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.8.2**

发布日期：2024 年 5 月 16 日

</td>
<td>

* 支持 Android Studio Jellyfish 和新的 Canary 版 Koala。
* 在共享模块中添加了 `sourceCompatibility` 和 `targetCompatibility` 的声明。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.8.1**

发布日期：2023 年 11 月 9 日

</td>
<td>

* 将 Kotlin 更新至 1.9.20 版本。
* 已将 Jetpack Compose 更新至 1.5.4 版本。
* 默认启用 Gradle 配置缓存。
* 根据新的 Kotlin 版本调整了构建配置。
* iOS 框架现在默认为静态框架。
* 修复了使用 Xcode 15 在 iOS 设备上运行应用时出现的问题。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.8.0**

发布日期：2023 年 10 月 5 日

</td>
<td>

* [KT-60169](https://youtrack.jetbrains.com/issue/KT-60169) 迁移到 Gradle 版本目录。
* [KT-59269](https://youtrack.jetbrains.com/issue/KT-59269) 将 `android` 更名为 `androidTarget`。
* [KT-59269](https://youtrack.jetbrains.com/issue/KT-59269) 更新了 Kotlin 及其依赖项的版本。
* [KTIJ-26773](https://youtrack.jetbrains.com/issue/KTIJ-26773) 重构后改用 `-destination` 参数取代 `-sdk` 和 `-arch`。
* [KTIJ-25839](https://youtrack.jetbrains.com/issue/KTIJ-25839) 重新整理了生成的文件名。
* [KTIJ-27058](https://youtrack.jetbrains.com/issue/KTIJ-27058) 添加了 JVM 目标配置选项。
* [KTIJ-27160](https://youtrack.jetbrains.com/issue/KTIJ-27160) 支持 Xcode 15.0 版本。
* [KTIJ-27158](https://youtrack.jetbrains.com/issue/KTIJ-27158) 将新建模块向导标记为实验性功能。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.6.0**

发布日期：2023 年 5 月 24 日

</td>
<td>

* 支持新版 Android Studio Hedgehog Canary。
* 更新了多平台项目使用的 Kotlin、Gradle 和各个库的版本。
* 在多平台项目中使用新的 [`targetHierarchy.default()`](https://kotlinlang.org/docs/whatsnew1820.html#new-approach-to-source-set-hierarchy) 函数。
* 为多平台项目中的平台专属文件添加相应的源码集名称后缀。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.5.3**

发布日期：2023 年 4 月 12 日

</td>
<td>

* 更新了 Kotlin 和 Compose 的版本。
* 修复了 Xcode 项目中方案（scheme）的解析问题。
* 增加了对方案产品类型的有效性检查。
* 如果存在 `iosApp` 方案，现在默认选中该方案。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.5.2**

发布日期：2023 年 1 月 30 日

</td>
<td>

* [修复了 Kotlin/Native 调试器中 Spotlight 索引缓慢的问题](https://youtrack.jetbrains.com/issue/KT-55988)。
* [修复了多模块项目中的 Kotlin/Native 调试器问题](https://youtrack.jetbrains.com/issue/KT-24450)。
* [提供适用于 Android Studio Giraffe 2022.3.1 Canary 的新构建版本](https://youtrack.jetbrains.com/issue/KT-55274)。
* [为 iOS 应用构建添加了预置描述文件相关标志](https://youtrack.jetbrains.com/issue/KT-55204)。
* [在生成的 iOS 项目中为 **Framework Search Paths** 选项添加了继承的路径](https://youtrack.jetbrains.com/issue/KT-55402)。

</td>
<td>

[任何版本的 Kotlin 插件](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.5.1**

发布日期：2022 年 11 月 30 日

</td>
<td>

* [修复了新建项目时生成多余的“app”目录的问题](https://youtrack.jetbrains.com/issue/KTIJ-23790)。

</td>
<td>

[Kotlin 1.7.0—*](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.5.0**

发布日期：2022 年 11 月 22 日

</td>
<td>

* [将 iOS 框架分发的默认选项改为 **Regular framework**](https://youtrack.jetbrains.com/issue/KT-54086)。
* [将生成的 Android 项目中的 `MyApplicationTheme` 移至单独的文件](https://youtrack.jetbrains.com/issue/KT-53991)。
* [已更新生成的 Android 项目](https://youtrack.jetbrains.com/issue/KT-54658)。
* [已修复导致新项目目录被意外删除的问题](https://youtrack.jetbrains.com/issue/KTIJ-23707)。

</td>
<td>

[Kotlin 1.7.0—*](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.3.4**

发布日期：2022 年 9 月 12 日

</td>
<td>

* [将 Android 应用迁移到 Jetpack Compose](https://youtrack.jetbrains.com/issue/KT-53162)。
* [已移除过时的 HMPP 标志](https://youtrack.jetbrains.com/issue/KT-52248)。
* [移除了 Android 清单中的包名](https://youtrack.jetbrains.com/issue/KTIJ-22633)。
* [已更新 Xcode 项目的 `.gitignore` 文件](https://youtrack.jetbrains.com/issue/KT-53703)。
* [更新了向导生成的项目，以便更清楚地演示预期声明与实际声明](https://youtrack.jetbrains.com/issue/KT-53928)。
* [已更新对 Android Studio Canary 版本的兼容性](https://youtrack.jetbrains.com/issue/KTIJ-22063)。
* [将 Android 应用的最低 Android SDK 版本更新为 21](https://youtrack.jetbrains.com/issue/KTIJ-22505)。
* [修复了在安装 Xcode 后首次运行程序时出现的故障](https://youtrack.jetbrains.com/issue/KTIJ-22645)。
* [修复了在 M1 芯片上使用 Apple 应用配置时出现的问题](https://youtrack.jetbrains.com/issue/KTIJ-21781)。
* [已修复 Windows 操作系统上 `local.properties` 文件相关的问题](https://youtrack.jetbrains.com/issue/KTIJ-22037)。
* [修复了 Android Studio Canary 版中 Kotlin/Native 调试器的问题](https://youtrack.jetbrains.com/issue/KT-53976)。

</td>
<td>

[Kotlin 1.7.0—1.7.*](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.3.3**

发布日期：2022 年 6 月 9 日

</td>
<td>

* 已将 Kotlin IDE 插件的依赖项更新为 1.7.0。

</td>
<td>

[Kotlin 1.7.0—1.7.*](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.3.2**

发布日期：2022 年 4 月 4 日

</td>
<td>

* 修复了在 Android Studio 2021.2 和 2021.3 中调试 iOS 应用时出现的性能问题。

</td>
<td>

[Kotlin 1.5.0—1.6.*](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.3.1**

发布日期：2022 年 2 月 15 日

</td>
<td>

* [Kotlin Multiplatform Mobile 向导已启用 M1 上的 iOS 模拟器](https://youtrack.jetbrains.com/issue/KT-51105)。
* 提升了为 XcProjects 编制索引的性能（[KT-49777](https://youtrack.jetbrains.com/issue/KT-49777)、[KT-50779](https://youtrack.jetbrains.com/issue/KT-50779)）。
* 构建脚本的优化：应使用 `kotlin("test")` 代替 `kotlin("test-common")` 以及 `kotlin("test-annotations-common")`。
* 扩大了兼容的 [Kotlin 插件版本](https://youtrack.jetbrains.com/issue/KTIJ-20167)范围。
* [已解决在 Windows 主机上使用 JVM 进行调试时出现的问题](https://youtrack.jetbrains.com/issue/KT-50699)。
* [修复了禁用插件后出现版本无效错误的问题](https://youtrack.jetbrains.com/issue/KT-50966)。

</td>
<td>

[Kotlin 1.5.0—1.6.*](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.3.0**

发布日期：2021 年 11 月 16 日

</td>
<td>

* [新的 Kotlin Multiplatform 库向导](https://youtrack.jetbrains.com/issue/KTIJ-19367)。
* 支持新的 Kotlin Multiplatform 库分发形式 [XCFramework](multiplatform-build-native-binaries.md#build-xcframeworks)。
* 新建的多平台移动项目支持[分层项目结构](multiplatform-hierarchy.md#manual-configuration)。
* 支持[显式声明 iOS 目标](https://youtrack.jetbrains.com/issue/KT-46861)。
* [在非 Mac 计算机上启用 Kotlin Multiplatform Mobile 插件向导](https://youtrack.jetbrains.com/issue/KT-48614)。
* [Kotlin Multiplatform 模块向导中对子文件夹的支持](https://youtrack.jetbrains.com/issue/KT-47923)。
* [对 Xcode 中 `Assets.xcassets` 文件的支持](https://youtrack.jetbrains.com/issue/KT-49571)。
* [已修复插件类加载器相关异常](https://youtrack.jetbrains.com/issue/KT-48103)。
* 更新了 CocoaPods Gradle 插件模板。
* 改进了 Kotlin/Native 调试器的类型判断。
* 修复了使用 Xcode 13 在 iOS 设备上启动应用时出现的问题。

</td>
<td>

[Kotlin 1.6.0](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.7**

发布日期：2021 年 8 月 2 日

</td>
<td>

* [为 AppleRunConfiguration 添加了 Xcode 配置选项](https://youtrack.jetbrains.com/issue/KTIJ-19054)。
* [增加了对 Apple M1 模拟器的支持](https://youtrack.jetbrains.com/issue/KT-47618)。
* [在“项目向导”中增加了关于 Xcode 集成选项的相关信息](https://youtrack.jetbrains.com/issue/KT-47466)。
* [生成使用 CocoaPods 的项目后，若尚未安装 CocoaPods gem，则显示错误通知](https://youtrack.jetbrains.com/issue/KT-47329)。
* [使用 Kotlin 1.5.30 生成的共享模块增加了对 Apple M1 模拟器目标的支持](https://youtrack.jetbrains.com/issue/KT-47631)。
* [使用 Kotlin 1.5.20 清理了生成的 Xcode 项目](https://youtrack.jetbrains.com/issue/KT-47465)。
* 修复了在 iOS 真机上启动 Xcode 发布配置时出现的问题。
* 修复了使用 Xcode 12.5 启动模拟器时出现的问题。

</td>
<td>

[Kotlin 1.5.10](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.6**

发布日期：2021 年 6 月 10 日

</td>
<td>

* 兼容 Android Studio Bumblebee Canary 1。
* 支持 [Kotlin 1.5.20](https://kotlinlang.org/docs/whatsnew1520.html)。项目向导使用新的 Kotlin/Native 框架打包任务。

</td>
<td>

[Kotlin 1.5.10](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.5**

发布日期：2021 年 5 月 25 日

</td>
<td>

* [已解决与 Android Studio Arctic Fox 2020.3.1 Beta 1 及更高版本的兼容性问题](https://youtrack.jetbrains.com/issue/KT-46834)。

</td>
<td>

[Kotlin 1.5.10](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.4**

发布日期：2021 年 5 月 5 日

</td>
<td>

请将此版本的插件与 Android Studio 4.2 或 Android Studio 2020.3.1 Canary 8 及以上版本一起使用。
* 与 [Kotlin 1.5.0](https://kotlinlang.org/docs/whatsnew15.html) 兼容。
* [在 Kotlin Multiplatform 模块中使用 CocoaPods 依赖项管理工具来实现与 iOS 的集成](https://youtrack.jetbrains.com/issue/KT-45946)。

</td>
<td>

[Kotlin 1.5.0](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.3**

发布日期：2021 年 4 月 5 日

</td>
<td>

* [改进了项目向导中的模块命名方式](https://youtrack.jetbrains.com/issues?q=issue%20id:%20KT-43449,%20KT-44060,%20KT-41520,%20KT-45282)。
* [支持在项目向导中使用 CocoaPods 依赖管理器集成 iOS](https://youtrack.jetbrains.com/issue/KT-45478)。
* [在新项目中提高 gradle.properties 文件的可读性](https://youtrack.jetbrains.com/issue/KT-42908)。
* [取消选中“Add sample tests for Shared Module”后，不再生成示例测试](https://youtrack.jetbrains.com/issue/KT-43441)。
* [错误修复及其他改进](https://youtrack.jetbrains.com/issues?q=Subsystems:%20%7BKMM%20Plugin%7D%20Type:%20Feature,%20Bug%20State:%20-Obsolete,%20-%7BAs%20designed%7D,%20-Answered,%20-Incomplete%20resolved%20date:%202021-03-10%20..%202021-03-25)。

</td>
<td>

[Kotlin 1.4.30](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.2**

发布日期：2021 年 3 月 3 日

</td>
<td>

* [能够在 Xcode 中打开与 Xcode 相关的文件](https://youtrack.jetbrains.com/issue/KT-44970)。
* [可以在 iOS 运行配置中指定 Xcode 项目文件的位置](https://youtrack.jetbrains.com/issue/KT-44968)。
* [对 Android Studio 2020.3.1 Canary 8 版本的支持](https://youtrack.jetbrains.com/issue/KT-45162)。
* [错误修复及其他改进](https://youtrack.jetbrains.com/issues?q=tag:%20KMM-0.2.2%20)。

</td>
<td>

[Kotlin 1.4.30](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.1**

发布日期：2021 年 2 月 15 日

</td>
<td>

请将此版本的插件与 Android Studio 4.2 一起使用。
* 改进了基础设施。
* [错误修复及其他改进](https://youtrack.jetbrains.com/issues?q=tag:%20KMM-0.2.1%20)。

</td>
<td>

[Kotlin 1.4.30](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.2.0**

发布日期：2020 年 11 月 23 日

</td>
<td>

* [对 iPad 设备的支持](https://youtrack.jetbrains.com/issue/KT-41932)。
* [支持在 Xcode 中配置的自定义方案名称](https://youtrack.jetbrains.com/issue/KT-41677)。
* [可以为 iOS 运行配置添加自定义构建步骤](https://youtrack.jetbrains.com/issue/KT-41678)。
* [支持调试自定义 Kotlin/Native 二进制文件](https://youtrack.jetbrains.com/issue/KT-40954)。
* [简化了 Kotlin Multiplatform Mobile 向导生成的代码](https://youtrack.jetbrains.com/issue/KT-41712)。
* [停止支持 Kotlin Android Extensions 插件](https://youtrack.jetbrains.com/issue/KT-42121)。该插件已在 Kotlin 1.4.20 中弃用。
* [修复了断开主机连接后真机配置的保存问题](https://youtrack.jetbrains.com/issue/KT-42390)。
* 其他修复与改进。

</td>
<td>

[Kotlin 1.4.20](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.1.3**

发布日期：2020 年 10 月 2 日

</td>
<td>

* 增加了对 iOS 14 和 Xcode 12 的兼容性。
* 修复了 Kotlin Multiplatform Mobile 向导生成的平台测试中的命名问题。

</td>
<td>

* [Kotlin 1.4.10](https://kotlinlang.org/docs/releases.html#release-details)
* [Kotlin 1.4.20](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.1.2**

发布日期：2020 年 9 月 29 日

</td>
<td>

 * 修复了与 [Kotlin 1.4.20-M1](https://kotlinlang.org/docs/eap.html#build-details) 的兼容性问题。
 * 默认启用向 JetBrains 报告错误的功能。

</td>
<td>

* [Kotlin 1.4.10](https://kotlinlang.org/docs/releases.html#release-details)
* [Kotlin 1.4.20](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>

<tr>
<td>

**0.1.1**

发布日期：2020 年 9 月 10 日

</td>
<td>

* 修复了与 Android Studio Canary 8 及更高版本的兼容性问题。

</td>
<td>

* [Kotlin 1.4.10](https://kotlinlang.org/docs/releases.html#release-details)
* [Kotlin 1.4.20](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>
<tr>
<td>

**0.1.0**

发布日期：2020 年 8 月 31 日

</td>
<td>

* Kotlin Multiplatform Mobile 插件的首个版本。详情请参阅[这篇博客文章](https://blog.jetbrains.com/kotlin/2020/08/kotlin-multiplatform-mobile-goes-alpha/)。

</td>
<td>

* [Kotlin 1.4.0](https://kotlinlang.org/docs/releases.html#release-details)
* [Kotlin 1.4.10](https://kotlinlang.org/docs/releases.html#release-details)

</td>
</tr>

</table>
