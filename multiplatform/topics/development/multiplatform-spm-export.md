[//]: # (title: 配置 Swift 包导出)

<web-summary>了解如何构建 XCFramework，并将其作为 iOS 应用的 Swift 包管理器依赖项发布。</web-summary>

<tldr>
   这是一种远程集成方式，适用于以下情况：<br/>

   * 你希望将最终应用的代码库与通用代码库分开。
   * 你已在本机配置好面向 iOS 的 Kotlin Multiplatform 项目。
   * 你使用 Swift 包管理器管理 iOS 项目的依赖项。<br/>

   [选择最适合你的集成方式](multiplatform-ios-integration-overview.md)
</tldr>

你可以配置面向 Apple 目标的 Kotlin/Native 输出，使其可用作 Swift 包管理器（SwiftPM）的依赖项。

假设你的 Kotlin Multiplatform 项目包含一个 iOS 目标，并且你希望将生成的 iOS 二进制文件作为依赖项提供给开发原生 Swift 项目的 iOS 开发者。借助 Kotlin Multiplatform 工具，你可以提供一个易于集成到他们的 Xcode 项目中的构件。

本教程将演示如何使用 Kotlin Gradle 插件构建 [XCFramework](multiplatform-build-native-binaries.md#build-xcframeworks) 来实现这一目标。

## 配置远程集成 {id=set-up-remote-integration}

为了让其他项目可以使用你的框架，需要上传两个文件：

* 包含 XCFramework 的 ZIP 压缩包。将它上传到支持直接访问的文件存储服务，例如
  创建 GitHub Release 并将压缩包作为附件上传，或使用 Amazon S3、Maven 仓库。
  请选择最容易融入现有工作流的方案。
* 描述该包的 `Package.swift` 文件。需要将它推送到单独的 Git 仓库中。

#### 项目配置方案 {id=project-configuration-options initial-collapse-state="collapsed" collapsible="true"}

在本教程中，你会将 XCFramework 作为二进制文件存放在自己选择的文件存储服务中，并将 `Package.swift` 文件存放在单独的 Git 仓库中。

你也可以采用其他项目配置。以下是几种组织 Git 仓库的方案：

* 将 `Package.swift` 文件与要打包为 XCFramework 的代码分别存放在独立的 Git 仓库中。
  这样就可以独立管理 Swift 清单文件及其描述的项目的版本。我们推荐这种方式，
  因为它便于扩展，通常也更容易维护。
* 将 `Package.swift` 文件与 Kotlin Multiplatform 代码放在一起。这种方式更直接，
  但 Swift 包和代码会共用一套版本号。SwiftPM 使用
  Git 标签管理包的版本，可能会与项目使用的标签发生冲突。
* 将 `Package.swift` 文件存放在使用方的项目仓库中。这有助于避免版本管理和维护方面的问题。
  但如果使用方项目的 SwiftPM 配置涉及多个仓库，或后续需要自动化处理，就可能遇到问题：

  * 在包含多个包的项目中，为避免项目内部的依赖冲突，只有一个使用方包可以依赖该外部模块。
    因此，所有依赖你的 Kotlin Multiplatform 模块的逻辑都应封装在
    一个特定的使用方包中。
  * 如果通过自动化 CI 流程发布 Kotlin Multiplatform 项目，该流程还需要将
    更新后的 `Package.swift` 文件发布到使用方的仓库。这可能会与该仓库的其他更新发生冲突，
    因此这个 CI 阶段可能难以维护。

> 如果同一个 iOS 应用使用了由不同团队维护的多个库，就需要使用聚合模块。请参阅 [](multiplatform-ios-umbrella-module-placement.md)。
>
{style="tip"}

### 配置多平台项目 {id=configure-your-multiplatform-project}

在以下示例中，Kotlin Multiplatform 项目的共享代码存放在本地的 `shared` 模块中。如果你的项目结构有所不同，请将示例代码和路径中的“shared”替换为你的模块名。

要配置 XCFramework 的发布方式，请执行以下步骤：

1. 更新 `shared/build.gradle.kts` 配置文件，在 iOS 目标列表中调用 `XCFramework`：

   ```kotlin
   import org.jetbrains.kotlin.gradle.plugin.mpp.apple.XCFramework
   
   kotlin {
       // Other Kotlin Multiplatform targets
       // ...
       // Name of the module to be imported in the consumer project
       val xcframeworkName = "Shared"
       val xcf = XCFramework(xcframeworkName)
   
       listOf(
           iosArm64(),
           iosSimulatorArm64(),
       ).forEach { 
           it.binaries.framework {
               baseName = xcframeworkName
               
               // Specify CFBundleIdentifier to uniquely identify the framework
               binaryOption("bundleId", "org.example.${xcframeworkName}")
               xcf.add(this)
               isStatic = true
           }
       }
       //...
   }
   ```
   
2. 运行以下 Gradle 任务创建框架：
   
   ```shell
   ./gradlew :shared:assembleSharedXCFramework
   ```
  
   生成的框架位于项目目录下的 `shared/build/XCFrameworks/release/Shared.xcframework` 文件夹中。

   > 从 Kotlin %kotlinEapVersion% 开始，如果项目使用了 SwiftPM 依赖项，
   > 该任务还会在 XCFramework 旁生成一组与 SwiftPM 相关的文件。
   > 如[下文](#prepare-the-xcframework-and-the-swift-package-manifest)所述，
   > 你可以将生成的 `Package.swift` 与框架一起分发，无需从头编写清单文件。
   >
   {style="note"}

3. 如果要导出的共享代码分布在多个模块中
   （例如共享逻辑模块和共享 UI 模块），
   请[将它们合并到一个新模块中](#exporting-multiple-modules-as-an-xcframework)，然后分发这个聚合模块。

### 准备 XCFramework 和 Swift 包清单 {id=prepare-the-xcframework-and-the-swift-package-manifest}

1. 将 `Shared.xcframework` 文件夹压缩为 ZIP 文件，并计算生成的压缩包的校验和。例如：
   
   `swift package compute-checksum Shared.xcframework.zip`

2. 将 ZIP 文件上传到你选择的文件存储服务。该文件必须可以通过
   直接链接访问。下面以 GitHub Releases 为例说明具体做法：
   
   <deflist collapsible="true">
       <def title="上传到 GitHub 发布页面">
           <list type="decimal">
               <li>访问 <a href="https://github.com">GitHub</a> 并登录账号。</li>
               <li>进入要创建发布版本的仓库。</li>
               <li>在右侧的 <b>Releases</b> 部分，点击 <b>Create a new release</b> 链接。</li>
               <li>填写发布信息，添加或创建标签，指定发布标题并编写说明。</li>
               <li>
                   <p>通过底部的 <b>Attach binaries by dropping them here or selecting them</b> 区域上传包含 XCFramework 的 ZIP 文件：</p>
                   <img src="github-release-description.png" alt="填写版本发布信息" width="700"/>
               </li>
               <li>点击 <b>Publish release</b>。</li>
               <li>
                   <p>在该版本的 <b>Assets</b> 部分，右键点击 ZIP 文件，选择浏览器中的 <b>Copy link address</b> 或类似选项：</p>
                   <img src="github-release-link.png" alt="复制已上传文件的链接" width="500"/>
               </li>
         </list>
       </def>
   </deflist>

3. （推荐）检查链接是否有效、文件能否下载。在终端中运行以下命令：

    ```none
    curl <downloadable link to the uploaded XCFramework ZIP file>
    ```

4. 从 Kotlin %kotlinEapVersion% 开始，如果项目使用了 SwiftPM 依赖项，
   Gradle 任务 `assembleSharedXCFramework` 会在 XCFramework 旁生成 `Package.swift` 文件。

   如果没有自动生成，可以用以下模板手动创建 `Package.swift` 文件：

   ```Swift
   // swift-tools-version:5.3
   import PackageDescription
    
   let package = Package(
      name: "Shared",
      platforms: [
        .iOS(.v14),
      ],
      products: [
         .library(name: "Shared", targets: ["Shared"])
      ],
      targets: [
         .binaryTarget(
            name: "Shared",
            url: "<link to the uploaded XCFramework ZIP file>",
            checksum:"<checksum calculated for the ZIP file>")
      ]
   )
   ```
   
5. 补齐缺少的字段：
   * 在 `url` 字段中指定包含 XCFramework 的 ZIP 压缩包的链接。
   * 在 `checksum` 字段中填入之前计算的 ZIP 文件校验和。

6. （推荐）要验证生成的清单文件，可以在 `Package.swift` 文件所在目录中
   运行以下 shell 命令：

    ```shell
    swift package reset && swift package show-dependencies --format json
    ```
    
    输出会说明发现的错误。如果清单正确，则会显示下载和解析成功的结果。

7. 将 `Package.swift` 文件推送到远程仓库。请务必使用包的语义化版本号
   创建并推送 Git 标签。

### 添加包依赖项 {id=add-the-package-dependency}

现在两个文件都已可以访问，你可以在现有的 iOS 客户端项目或新建项目中添加对这个包的依赖。具体步骤如下：

1. 在 Xcode 中选择 **File | Add Package Dependencies**。
2. 在搜索框中输入包含 `Package.swift` 文件的 Git 仓库的 URL：

   ![指定包含包清单文件的仓库](multiplatform-spm-url.png)

3. 点击 **Add package** 按钮，然后选择该包的产品及其对应的目标。

   > 如果你正在创建 Swift 包，看到的对话框会有所不同。这时请点击 **Copy package** 按钮。
   > 这会将一行 `.package` 代码复制到剪贴板。将这行代码粘贴到你自己的 `Package.swift` 文件的 [Package.Dependency](https://developer.apple.com/documentation/packagedescription/package/dependency)
   > 块中，并将所需产品添加到相应的 `Target.Dependency` 块中。
   >
   {style="tip"}

### 检查配置 {id=check-your-setup}

要检查配置是否正确，请在 Xcode 中测试导入：

1. 在项目中打开 UI 视图文件，例如 `ContentView.swift`。
2. 将代码替换为以下片段：
   
    ```Swift
    import SwiftUI
    import Shared
    
    struct ContentView: View {
        var body: some View {
            VStack {
                Image(systemName: "globe")
                    .imageScale(.large)
                    .foregroundStyle(.tint)
                Text("Hello, world! \(Shared.Platform_iosKt.getPlatform().name)")
            }
            .padding()
        }
    }
    
    #Preview {
        ContentView()
    }
    ```
   
    这里先导入 `Shared` XCFramework，然后使用它获取平台名称并显示在 `Text` 字段中。

3. 确认预览已更新并显示新文本。

## 将多个模块导出为一个 XCFramework {id=exporting-multiple-modules-as-an-xcframework}

要将多个 Kotlin Multiplatform 模块中的代码作为一个 iOS 二进制文件提供，请将这些模块合并到一个聚合模块中，然后构建并导出这个聚合模块的 XCFramework。

例如，假设你有 `network` 和 `database` 两个模块，想将它们合并到 `together` 模块中：

1. 在 `together/build.gradle.kts` 文件中指定依赖项和框架配置：

    ```kotlin
    kotlin {
        val frameworkName = "together"
        val xcf = XCFramework(frameworkName)
    
        listOf(
            iosArm64(),
            iosSimulatorArm64()
        ).forEach { iosTarget ->
            // Same as in the example above,
            // with added export calls for dependencies
            iosTarget.binaries.framework {
                export(projects.network)
                export(projects.database)
    
                baseName = frameworkName
                xcf.add(this)
            }
        }
    
        // Dependencies set as "api" (as opposed to "implementation") to export underlying modules
        sourceSets {
            commonMain.dependencies {
                api(projects.network)
                api(projects.database)
            }
        }
    }
    ```

2. 为每个引入的模块配置 iOS 目标，例如：

    ```kotlin
    kotlin {
        android {
            //...
        }
        
        iosArm64()
        iosSimulatorArm64()
        
        //...
    }
    ```

3. 在 `together` 文件夹中创建一个空的 Kotlin 文件，例如 `together/src/commonMain/kotlin/Together.kt`。
   这是一个临时解决办法，因为目前如果导出的模块中没有任何源文件，
   Gradle 脚本就无法组装框架。

4. 运行以下 Gradle 任务组装框架：

    ```shell
    ./gradlew :together:assembleTogetherReleaseXCFramework
    ```

5. 按照[上一节](#prepare-the-xcframework-and-the-swift-package-manifest)的步骤准备
   `together.xcframework`。将其压缩，计算校验和，将压缩后的 XCFramework 上传到文件存储服务，
   然后创建并推送 `Package.swift` 文件。

现在，你可以将该依赖项导入 Xcode 项目。添加 `import together` 指令后，Swift 代码中就能使用 `network` 和 `database` 两个模块中的类。

> 如果导出的模块由各自的团队独立开发和发布，更新任意一个模块都需要重新发布聚合 XCFramework。另一种方式是在 iOS 应用仓库中构建聚合框架，详情请参阅 [](multiplatform-ios-umbrella-module-placement.md)。
>
{style="note"}
