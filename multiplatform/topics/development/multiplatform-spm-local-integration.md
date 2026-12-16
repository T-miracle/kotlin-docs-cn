[//]: # (title: 在本地 Swift 包中使用 Kotlin)

<tldr>
   这是一种本地集成方式，适用于以下情况：<br/>

   * 你的 iOS 应用包含本地 SwiftPM 模块。
   * 你已在本机配置好面向 iOS 的 Kotlin Multiplatform 项目。
   * 现有 iOS 项目使用静态链接。<br/>

   [选择最适合你的集成方式](multiplatform-ios-integration-overview.md)
</tldr>

本教程介绍如何使用 Swift 包管理器（SwiftPM）将 Kotlin Multiplatform 项目生成的 Kotlin 框架集成到本地包中。

![直接集成示意图](direct-integration-scheme.svg){width=700}

配置集成时，你需要在项目的构建设置中添加一个专用脚本作为前置操作（Pre-action），该脚本会调用 Gradle 任务 `embedAndSignAppleFrameworkForXcode`。之后，只需重新构建 Kotlin Multiplatform 项目，就能在 Xcode 项目中看到对通用代码所做的修改。

这样，你就能更方便地在本地 Swift 包中使用 Kotlin 代码。常规的直接集成方式将脚本添加到构建阶段，需要同时重新构建 Kotlin Multiplatform 项目和 iOS 项目，才能看到通用代码的变化。

> 如果你还不熟悉 Kotlin Multiplatform，请先了解如何[设置环境](quickstart.md)以及[从头创建跨平台应用](compose-multiplatform-new-project.md)。
>
{style="tip"}

## 配置项目 {id=set-up-the-project}

此功能从 Kotlin 2.0.0 开始可用。

> 要检查 Kotlin 版本，请打开 Kotlin Multiplatform 项目根目录下的 `build.gradle(.kts)` 文件。文件顶部的 `plugins {}` 块中会显示当前版本。
> 
> 也可以查看 `gradle/libs.versions.toml` 文件中的版本目录。
> 
{style="tip"}

本教程假设项目采用[直接集成](multiplatform-direct-integration.md)方式，在构建阶段使用 `embedAndSignAppleFrameworkForXcode` 任务。如果你通过 CocoaPods 插件或使用 `binaryTarget` 的 Swift 包接入 Kotlin 框架，请先进行迁移。

### 从使用 binaryTarget 的 SwiftPM 集成方式迁移 {id=migrate-from-swiftpm-binarytarget-integration initial-collapse-state="collapsed" collapsible="true"}

要从使用 `binaryTarget` 的 SwiftPM 集成方式迁移，请执行以下步骤：

1. 在 Xcode 中，选择 **Product** | **Clean Build Folder** 或使用
   <shortcut>Cmd + Shift + K</shortcut> 快捷键清理构建目录。
2. 在每个 `Package.swift` 文件中，移除对包含 Kotlin 框架的包的依赖，
   同时移除各目标对相应产品的依赖。

### 从 CocoaPods 插件迁移 {id=migrate-from-the-cocoapods-plugin initial-collapse-state="collapsed" collapsible="true"}

> 如果 `cocoapods {}` 块中还有对其他 Pod 的依赖，就必须采用 CocoaPods 集成方式。目前，在包含多个模块的 SwiftPM 项目中，无法同时依赖 Pod 和 Kotlin 框架。
>
{style="warning"}

要从 CocoaPods 插件迁移，请执行以下步骤：

1. 在 Xcode 中，选择 **Product** | **Clean Build Folder** 或使用
   <shortcut>Cmd + Shift + K</shortcut> 快捷键清理构建目录。
2. 在 Podfile 所在目录中运行以下命令：

    ```none
   pod deintegrate
   ```

3. 从 `build.gradle(.kts)` 文件中移除 `cocoapods {}` 块。
4. 删除 `.podspec` 文件和 Podfile。

## 将框架接入项目 {id=connect-the-framework-to-your-project}

> 目前不支持与 `swift build` 集成。
>
{style="note"}

要在本地 Swift 包中使用 Kotlin 代码，请将多平台项目生成的 Kotlin 框架接入 Xcode 项目：

1. 在 Xcode 中选择 **Product** | **Scheme** | **Edit scheme**，或点击顶部栏中的方案图标并选择 **Edit scheme**：

   ![编辑方案](xcode-edit-schemes.png){width=700}

2. 选择 **Build** | **Pre-actions**，然后点击 **+** | **New Run Script Action**：

   ![新建运行脚本操作](xcode-new-run-script-action.png){width=700}

3. 按需调整以下脚本，将其添加为一个操作：

   ```bash
   cd "<Path to the root of the multiplatform project>"
   ./gradlew :<Shared module name>:embedAndSignAppleFrameworkForXcode 
   ```

   * 在 `cd` 命令中指定 Kotlin Multiplatform 项目根目录的路径，例如 `$SRCROOT/..`。
   * 在 `./gradlew` 命令中指定共享模块的名称，例如 `:shared` 或 `:sharedLogic`。
  
4. 在 **Provide build settings from** 部分选择应用目标：

   ![配置完成的运行脚本操作](xcode-filled-run-script-action.png){width=700}

5. 现在，你可以在本地 Swift 包中导入共享模块并使用 Kotlin 代码。

   在 Xcode 中打开本地 Swift 包，导入模块并定义一个函数。例如：

   ```Swift
   import Shared
   
   public func greetingsFromSpmLocalPackage() -> String {
       return Greeting.greet()
   }
   ```

   ![在 SwiftPM 中使用共享模块](xcode-spm-usage.png){width=700}

6. 在 iOS 项目的 `ContentView.swift` 文件中，导入本地包即可使用该函数：

   ```Swift
   import SwiftUI
   import SpmLocalPackage
   
   struct ContentView: View {
       var body: some View {
           Vstack {
               Image(systemName: "globe")
                   .imageScale(.large)
                   .foregroundStyle(.tint)
               Text(greetingsFromSpmLocalPackage())
           }
           .padding()
       }
   }
   
   #Preview {
       ContentView()
   }
   ```
   
7. 在 Xcode 中构建项目。如果配置正确，项目就能成功构建。
   
还有两点值得注意：

* 如果你使用的自定义构建配置与默认的 `Debug` 或 `Release` 不同，请在 **Build Settings**
  标签页的 **User-Defined** 下添加 `KOTLIN_FRAMEWORK_BUILD_TYPE` 设置，并将其设为 `Debug` 或 `Release`。
* 如果遇到脚本沙盒错误，请双击项目名称打开 iOS 项目设置，
  然后在 **Build Settings** 标签页的 **Build Options** 下禁用 **User Script Sandboxing**。

## 下一步 {id=what-s-next}

* [选择集成方式](multiplatform-ios-integration-overview.md)
* [了解如何配置 Swift 包导出](multiplatform-spm-export.md)
