[//]: # (title: 将 Kotlin Multiplatform 项目从 CocoaPods 依赖项迁移到 SwiftPM 依赖项)
<primary-label ref="alpha"/>

<tldr>

* 从 CocoaPods Gradle 插件切换到 SwiftPM 之前，需要先重新配置 Xcode 项目。
* 查看以下示例项目。它们的 `main` 分支使用 CocoaPods，`spm-import` 分支使用 SwiftPM：
  * [Firebase 示例](https://github.com/Kotlin/kmp-with-cocoapods-firebase-sample/)
  * [Compose Multiplatform 示例](https://github.com/Kotlin/kmp-with-cocoapods-compose-sample/)

</tldr>

如果你的 KMP 模块依赖 CocoaPods，并希望通过 [SwiftPM 导入功能](multiplatform-spm-import.md)改用 Swift 包，请按以下步骤操作：

1. [更新构建脚本，添加 SwiftPM 依赖项和相应配置](#update-your-build-script)
2. [借助 SwiftPM 导入工具重新配置 Xcode 项目以使用直接集成](#reconfigure-your-xcode-project)
3. [根据项目结构完全或部分禁用 CocoaPods 集成](#remove-the-cocoapods-kmp-integration)

> 你可以使用我们[准备好的技能](multiplatform-cocoapods-spm-migration-ai.md)，将从 CocoaPods 迁移到 SwiftPM 的工作交给你选择的 AI 智能体。请注意，AI 的处理结果并非完全可预测。
>
{style="note"}

## 更新构建脚本 {id=update-your-build-script}

请按照 SwiftPM 导入页面中的说明更新构建配置：

1. [将 Kotlin Multiplatform Gradle 插件的版本改为 **%kotlinEapVersion%**](multiplatform-spm-import.md#set-the-kotlin-multiplatform-gradle-plugin-version)
2. [指定所需的 SwiftPM 依赖项，暂时保留 CocoaPods 插件及其依赖项](multiplatform-spm-import.md#add-and-use-swiftpm-dependencies)

例如，如果正在使用 `FirebaseAnalytics` Pod：

1. 确保 Kotlin Multiplatform Gradle 插件已配置为使用 **%kotlinEapVersion%** 版本。
2. 将 `FirebaseAnalytics` Swift 包添加到 `swiftPMDependencies {}` 块中：

   ```kotlin
   // projectDir/sharedLogic/build.gradle.kts
   kotlin {
       swiftPMDependencies {
          swiftPackage(
              url = url("https://github.com/firebase/firebase-ios-sdk.git"),
              version = from("12.5.0"),
              products = listOf(product("FirebaseAnalytics")),
          )
       }

       cocoapods {
           // ...

           pod("FirebaseAnalytics") {
           version = "12.5.0"
           // ...
           }
       }
   }
   ```

3. 执行 **Sync Project with Gradle Files** 操作，从 Swift 包导入 API。
4. 更新代码，改用从 Swift 包导入的 API。
   如果 Pod 和对应的 Swift 包提供完全相同的 API，通常只需更新 Kotlin 导入指令。
   例如：

    <compare type="top-bottom">
        <code-block lang="kotlin">
            import cocoapods.FirebaseAnalytics.FIRAnalytics
        </code-block>
        <code-block lang="kotlin">
            import swiftPMImport.org.example.package.FIRAnalytics
        </code-block>
    </compare>

5. 如果构建脚本中使用了 `cocoapods.framework {}` 块，
   请将其中的配置移到 `binaries.framework {}` 块中。例如：

   <compare type="left-right">
   <code-block lang="kotlin">
   kotlin {
       iosArm64()
       iosSimulatorArm64()

       cocoapods {
           framework {
               baseName = "Shared"
               isStatic = true
           }
       }
   }
   </code-block>
   <code-block lang="kotlin">
   kotlin {
       listOf(
           iosArm64(),
           iosSimulatorArm64(),
       ).forEach { iosTarget ->
           iosTarget.binaries.framework {
               baseName = "Shared"
               isStatic = true
           }
       }
   }
   </code-block>
   </compare>

## 重新配置 Xcode 项目 {id=reconfigure-your-xcode-project}

如果正在使用 CocoaPods Gradle 插件（`kotlin("native.cocoapods")`），切换到 SwiftPM 之前需要重新配置 Xcode 项目，使其采用[直接集成](multiplatform-direct-integration.md)方式。SwiftPM 导入工具可以生成一条 shell 命令，对 `.xcodeproj` 文件进行必要的修改。

1. 在 Xcode 中打开项目（在 IntelliJ IDEA 中选择 **File** | **Open Project in Xcode**）。
2. 在 Xcode 中构建项目（**Product** | **Build**）。这次构建预计会失败，但错误消息会包含所需的命令。
3. 要在 Xcode 中查看构建错误，请选择 **View** | **Navigators** | **Report**，然后在顶部筛选器中选择 **Errors Only**。
   命令类似下例，其中包含项目的正确路径：

   ```text
   XCODEPROJ_PATH='/path/to/project/iosApp/iosApp.xcodeproj' GRADLE_PROJECT_PATH=':kotlin-library' '/path/to/project/gradlew' -p '/path/to/project' ':kotlin-library:integrateEmbedAndSign' ':kotlin-library:integrateLinkagePackage'
   ```

   > 也可以直接从终端构建项目来生成同一条命令，无需打开 Xcode。
   > 在 `/path/to/project/iosApp` 目录下运行以下命令：
   > 
   > ```shell
   > xcodebuild -scheme "$(echo -n *.xcworkspace | python3 -c 'import sys, json; from subprocess import check_output; print(list(set(json.loads(check_output(["xcodebuild", "-workspace", sys.stdin.readline(), "-list", "-json"]))["workspace"]["schemes"]) - set(json.loads(check_output(["xcodebuild", "-project", "Pods/Pods.xcodeproj", "-list", "-json"]))["project"]["schemes"]))[0])')" -workspace *.xcworkspace -destination 'generic/platform=iOS Simulator' ARCHS=arm64 | grep -A5 'What went wrong'
   > ```
   {style="note"}

    末尾的 `grep` 调用会找出特定的错误消息以及你需要运行的命令。

4. 在终端中进入 `/path/to/project/iosApp` 目录，运行生成的命令。
   它会修改 `iosApp` 项目的 `.xcodeproj` 文件，使构建过程触发 `embedAndSignAppleFrameworkForXcode` 任务，
   从而在 iOS 构建中插入 Kotlin Multiplatform 编译阶段。
5. 在 IntelliJ IDEA 中选择 **Tools** | **Swift Package Manager** | **Resolve Dependencies**，解析
   `build.gradle.kts` 文件中声明的 SwiftPM 依赖项。

现在 iOS 应用已使用 SwiftPM 依赖项。你可以禁用 CocoaPods 插件，并解除 Pod 集成。

## 移除 KMP 与 CocoaPods 的集成 {id=remove-the-cocoapods-kmp-integration}

如果已将所有 CocoaPods 依赖项替换为 Swift 包，可以在 `/path/to/project/iosApp` 目录下运行以下命令解除 Pod 集成：

```shell
pod deintegrate
```

如果希望继续通过 CocoaPods 管理与 SwiftPM 依赖项不重叠的依赖项，请编辑 `Podfile`，仅移除引用 KMP 模块的那一行，然后运行 `pod install`。例如：

```shell
target 'iosApp' do
    # Here 'sharedLogic' is the name of a shared code module.
    # Remove this line and run 'pod install' again.
    pod 'sharedLogic', :path => '../sharedLogic'
    ...
end
```

最后，从 Gradle 构建配置中移除对 CocoaPods 的引用：

1. 从共享代码模块的 `build.gradle.kts` 文件中移除整个 `cocoapods {}` 块，
   因为现在该模块的所有依赖项都由 SwiftPM 导入工具管理。
2. 如果项目不再依赖 CocoaPods，请从项目根目录与共享模块的 `build.gradle.kts` 文件的
   `plugins {}` 块中移除对 CocoaPods Gradle 插件的引用。
