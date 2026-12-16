[//]: # (title: 发布应用)

应用准备就绪后，就可以发布并交付给用户了。

各个移动平台都有多个应用商店可供选择。本文重点介绍官方商店 [Google Play 商店](https://play.google.com/store)和 [Apple App Store](https://www.apple.com/ios/app-store/)。对于 Web 应用，我们将使用 [GitHub Pages](https://pages.github.com/)。

你将了解发布 Kotlin Multiplatform 应用前需要做哪些准备，以及发布过程中有哪些环节值得特别注意。

## Android 应用 {id=android-app}

由于 [Kotlin 是 Android 开发的主要语言](https://developer.android.com/kotlin)，使用 Kotlin Multiplatform 对项目编译和 Android 应用构建没有明显影响。共享模块生成的 Android 库和 Android 应用本身都是标准的 Android Gradle 模块，与其他 Android 库和应用没有区别。因此，发布 Kotlin Multiplatform 项目中的 Android 应用，直接遵循 [Android 开发者文档](https://developer.android.com/studio/publish)中的常规流程即可。

## iOS 应用 {id=ios-app}

Kotlin Multiplatform 项目中的 iOS 应用由标准的 Xcode 项目构建，因此发布的主要步骤与 [iOS 开发者文档](https://developer.apple.com/ios/submit/)中的说明相同。

> 你可以[配置 iOS 交付流水线](ios-ci-cd-teamcity.md)，
> 通过 TeamCity Cloud 自动完成 iOS 发布流程。
>
{style="tip"}

> 根据 App Store 在 2024 年春季调整的政策，如果隐私清单缺失或不完整，应用可能会收到警告，
> 甚至被拒绝上架。
> 有关详细信息和解决方法，尤其是针对 Kotlin Multiplatform 应用的说明，请参阅 [iOS 应用的隐私清单](https://kotlinlang.org/docs/apple-privacy-manifest.html)。
>
{style="note"}

Kotlin Multiplatform 项目特有的步骤是将共享 Kotlin 模块编译为框架，并将框架链接到 Xcode 项目。通常，[Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)会自动将共享模块与 Xcode 项目集成。如果你没有使用该插件，在 Xcode 中构建和打包 iOS 项目时请注意以下几点：

* 共享 Kotlin 库会编译为原生框架。
* 需要将为特定平台编译的框架接入 iOS 应用项目。
* 在 Xcode 项目设置中指定框架的搜索路径，供构建系统查找框架。
* 构建项目后，请启动并测试应用，确认在运行时使用该框架不会出现问题。

可以通过以下两种方式将共享 Kotlin 模块接入 iOS 项目：
* 使用 [Kotlin CocoaPods Gradle 插件](multiplatform-cocoapods-overview.md)，将包含原生目标的多平台项目作为 CocoaPods 依赖项引入 iOS 项目。
* 手动配置多平台项目以生成 iOS 框架，并配置 Xcode 项目以获取该框架的最新版本。
  通常，Kotlin Multiplatform 向导或 Kotlin Multiplatform IDE 插件会完成这项配置。要了解如何直接在 Xcode 中添加框架，请参阅[将框架接入 iOS 项目](multiplatform-integrate-in-existing-app.md#configure-the-ios-project-to-use-a-kmp-framework)。

### 配置 iOS 应用 {id=configure-your-ios-application}

无需打开 Xcode，就可以配置一些影响最终应用的基本属性。

#### 应用包标识符（Bundle ID） {id=bundle-id}

[应用包标识符（Bundle ID）](https://developer.apple.com/documentation/bundleresources/information_property_list/cfbundleidentifier#discussion)在操作系统中唯一标识你的应用。要修改它，请在 Android Studio 中打开 `iosApp/Configuration/Config.xcconfig` 文件并更新 `BUNDLE_ID`。

#### 应用名称 {id=app-name}

应用名称决定了目标可执行文件和应用包的名称。修改方法如下：

* 如果你_尚未_在 Android Studio 中打开过项目，可以使用任意文本编辑器，直接修改
  `iosApp/Configuration/Config.xcconfig` 文件中的 `APP_NAME` 选项。
* 如果已经在 Android Studio 中打开过项目，请按以下步骤操作：

  1. 关闭项目。
  2. 使用任意文本编辑器，修改 `iosApp/Configuration/Config.xcconfig` 文件中的 `APP_NAME` 选项。
  3. 在 Android Studio 中重新打开项目。

如需配置其他设置，请使用 Xcode。先在 Android Studio 中打开项目，再在 Xcode 中打开 `iosApp/iosApp.xcworkspace` 文件并进行修改。

### 对崩溃报告进行符号化 {id=symbolicating-crash-reports}

为帮助开发者改进应用，iOS 提供了分析应用崩溃的机制。进行详细分析时，系统使用专门的调试符号文件（`.dSYM`），将崩溃报告中的内存地址映射到源代码中的函数、行号等位置。

默认情况下，由共享 Kotlin 模块生成的发布版 iOS 框架会附带一个 `.dSYM` 文件，便于你分析共享模块代码中发生的崩溃。

有关崩溃报告符号化的更多信息，请参阅 [Kotlin/Native 文档](https://kotlinlang.org/docs/native-debugging.html#debug-ios-applications)。

### 自动发布到 TestFlight {id=automate-publishing-to-testflight}

你可以将整个发布过程自动化，无需通过 Xcode 手动构建、签名和上传应用。

要了解如何直接从 IDE 设置 TeamCity Cloud 流水线，自动构建 iOS 应用并将其部署到 TestFlight，请参阅[配置 iOS 交付流水线](ios-ci-cd-teamcity.md)。

## Web 应用 {id=web-app}

要发布 Web 应用，请先生成包含应用编译文件和资源的制品。将应用部署到 GitHub Pages 等网站托管平台时，需要用到这些制品。

### 生成制品 {id=generate-artifacts}

为 **wasmJsBrowserDistribution** 任务创建运行配置：

1. 选择菜单项 **Run | Edit Configurations**。
2. 点击加号按钮，从下拉列表中选择 **Gradle**。
3. 在 **Tasks and arguments** 字段中粘贴以下命令：

   ```shell
   wasmJsBrowserDistribution
   ```

4. 点击 **OK**。

现在，你可以使用该配置运行任务：

![运行 Wasm 分发任务](compose-run-wasm-distribution-task.png){width=350}

任务完成后，可以在 `sharedUI/build/dist/wasmJs/productionExecutable` 目录中找到生成的制品：

![制品目录](compose-web-artifacts.png){width=400}

### 在 GitHub Pages 上发布应用 {id=publish-your-application-on-github-pages}

制品准备好后，即可将应用部署到网站托管平台：

1. 将 `productionExecutable` 目录的内容复制到准备创建网站的仓库中。
2. 按照 GitHub 的说明[创建网站](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site#creating-your-site)。

   > 将更改推送到 GitHub 后，网站更新可能需要最多 10 分钟才能发布。
   >
   {style="note"}

3. 在浏览器中访问你的 GitHub Pages 域名。

   ![访问 GitHub Pages](publish-your-application-on-web.png){width=650}

   至此，你已将制品发布到 GitHub Pages。

### 调试 Web 应用 {id=debug-your-web-application}

你可以直接在浏览器中调试 Web 应用，无需额外配置。要了解具体方法，请参阅 Kotlin 文档中的[在浏览器中调试](https://kotlinlang.org/docs/wasm-debugging.html#debug-in-your-browser)指南。
