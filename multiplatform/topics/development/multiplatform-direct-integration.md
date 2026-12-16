[//]: # (title: 直接集成)

<web-summary>了解如何通过 Xcode 构建脚本，将 Kotlin Multiplatform 框架直接集成到 iOS 应用中。</web-summary>

<tldr>
   这是一种本地集成方式，适用于以下情况：<br/>

   * 你已在本机配置好面向 iOS 的 Kotlin Multiplatform 项目。
   * 你的 Kotlin Multiplatform 项目没有 CocoaPods 依赖项。<br/>

   [选择最适合你的集成方式](multiplatform-ios-integration-overview.md)
</tldr>

如果想在 Kotlin Multiplatform 项目与 iOS 项目之间共享代码并同时开发这两个项目，可以通过专用脚本配置直接集成。

该脚本会自动将 Kotlin 框架接入 Xcode 中的 iOS 项目：

![直接集成示意图](direct-integration-scheme.svg){width=700}

脚本使用专为 Xcode 环境设计的 Gradle 任务 `embedAndSignAppleFrameworkForXcode`。配置时，需要将它添加到 iOS 应用构建的运行脚本阶段。此后，在开始构建 iOS 应用之前，系统会先构建 Kotlin 构件，并将其纳入派生数据（Derived Data）。

该脚本主要执行以下操作：

* 将编译好的 Kotlin 框架复制到 iOS 项目结构中的正确目录。
* 处理嵌入框架的代码签名。
* 确保 Kotlin 框架的代码变更能反映在 Xcode 中的 iOS 应用里。

## 配置步骤 {id=how-to-set-up}

如果目前通过 CocoaPods 插件接入 Kotlin 框架，请先进行迁移。如果项目没有 CocoaPods 依赖项，请[跳过此步骤](#connect-the-framework-to-your-project)。

### 从 CocoaPods 插件迁移 {id=migrate-from-the-cocoapods-plugin}

要从 CocoaPods 插件迁移，请执行以下步骤：

1. 在 Xcode 中，选择 **Product** | **Clean Build Folder** 或使用
   <shortcut>Cmd + Shift + K</shortcut> 快捷键清理构建目录。
2. 在 Podfile 所在目录中运行以下命令：

    ```none
   pod deintegrate
   ```

3. 从 `build.gradle(.kts)` 文件中移除 `cocoapods {}` 块。
4. 删除 `.podspec` 文件和 Podfile。

### 将框架接入项目 {id=connect-the-framework-to-your-project}

要将多平台项目生成的 Kotlin 框架接入 Xcode 项目，请执行以下步骤：

1. 只有声明了 `binaries.framework` 配置选项，系统才会注册 `embedAndSignAppleFrameworkForXcode` 任务。
   请检查 Kotlin Multiplatform 项目中 `build.gradle.kts` 文件内的 iOS 目标声明。
2. 在 Xcode 中双击项目名称，打开 iOS 项目设置。
3. 在左侧的 **Targets** 部分选择你的目标，然后切换到 **Build Phases** 标签页。
4. 点击 **+**，选择 **New Run Script Phase**。

   ![添加运行脚本阶段](xcode-run-script-phase-1.png){width=700}

5. 按需调整以下脚本，然后粘贴到新阶段的脚本文本框中：

   ```bash
   if [ "YES" = "$OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED" ]; then
       echo "Skipping Gradle build task invocation due to OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED environment variable set to \"YES\""
       exit 0
   fi
   cd "<Path to the root of the multiplatform project>"
   ./gradlew :<Shared module name>:embedAndSignAppleFrameworkForXcode
   ```

   * 在 `cd` 命令中指定 Kotlin Multiplatform 项目根目录的路径，例如 `$SRCROOT/..`。
   * 在 `./gradlew` 命令中指定共享模块的名称，例如 `:shared` 或 `:sharedUI`。

     如果共享代码以库的形式从其他仓库发布，这里可以指定存放在
     iOS 应用仓库中的聚合模块。请参阅 [](multiplatform-ios-umbrella-module-placement.md)。
   
   启动 iOS 运行配置时，IntelliJ IDEA 和 Android Studio 会在 Xcode 开始构建前构建所依赖的 Kotlin 框架，
   并将环境变量 `OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED` 设为“YES”。
   上面的 shell 脚本会检查该变量，防止 Xcode 重复构建 Kotlin 框架。
     
   > 如果项目不支持这项检查，在启动 iOS 运行配置时，
   > IDE 会建议你应用修复以添加防止重复构建的检查。
   >
   {style="note"}

6. 取消选中 **Based on dependency analysis**。

   ![添加脚本](xcode-run-script-phase-2.png){width=700}

   这样可以确保 Xcode 在每次构建时都运行该脚本，并避免反复发出缺少输出依赖项的警告。

7. 将 **Run Script** 阶段向上移动到 **Compile Sources** 阶段之前。

   ![拖动 Run Script 阶段](xcode-run-script-phase-3.png){width=700}

8. 在 **Build Settings** 标签页的 **Build Options** 下禁用 **User Script Sandboxing**：

   ![用户脚本沙盒](disable-sandboxing-in-xcode-project-settings.png){width=700}

   > 如果你之前在未禁用沙盒的情况下构建过 iOS 项目，可能需要重启 Gradle 守护进程。
   > 请停止可能已在沙盒中运行的 Gradle 守护进程：
   > ```shell
   > ./gradlew --stop
   > ```
   >
   {style="tip"}

9. 在 Xcode 中构建项目。如果配置正确，项目就能成功构建。

> 如果你使用的自定义构建配置与默认的 `Debug` 或 `Release` 不同，请在 **Build Settings** 标签页的 **User-Defined** 下添加 `KOTLIN_FRAMEWORK_BUILD_TYPE` 设置，并将其设为 `Debug` 或 `Release`。
>
{style="note"}

## 下一步 {id=what-s-next}

使用 Swift 包管理器时，也可以采用本地集成。[了解如何在本地包中添加对 Kotlin 框架的依赖](multiplatform-spm-local-integration.md)。
