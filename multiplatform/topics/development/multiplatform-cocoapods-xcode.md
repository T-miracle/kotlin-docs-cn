[//]: # (title: 将 Kotlin 项目用作 CocoaPods 依赖项)

<tldr>

* 添加 Pod 依赖项之前，请[完成初始配置](multiplatform-cocoapods-overview.md#set-up-an-environment-to-work-with-cocoapods)。
* 可在我们的 [GitHub 仓库](https://github.com/Kotlin/kmp-with-cocoapods-multitarget-xcode-sample)中查看示例项目。

</tldr>

你可以将整个 Kotlin 项目用作 Pod 依赖项。为此，需要在项目的 Podfile 中添加该依赖项，并指定其名称以及包含生成的 Podspec 的项目目录路径。

> CocoaPods 集成方式不能与[直接集成](multiplatform-direct-integration.md)使用的 `embedAndSignAppleFrameworkForXcode` 机制同时使用。
>
{style="warning"}

这个依赖项会随项目自动构建和重新构建。这样就能简化导入 Xcode 的过程，无需手动编写相应的 Gradle 任务和 Xcode 构建步骤。

你可以在 Kotlin 项目和包含一个或多个目标的 Xcode 项目之间配置依赖关系，也可以在 Kotlin 项目和多个 Xcode 项目之间配置依赖关系。不过，后一种情况下需要为每个 Xcode 项目手动调用 `pod install`。如果只有一个 Xcode 项目，此操作会自动完成。

> * 要将依赖项正确导入 Kotlin/Native 模块，Podfile 中必须包含
>   [`use_modular_headers!`](https://guides.cocoapods.org/syntax/podfile.html#use_modular_headers_bang) 或
>   [`use_frameworks!`](https://guides.cocoapods.org/syntax/podfile.html#use_frameworks_bang) 指令。
> * 如果未指定最低部署目标版本，而依赖的 Pod 要求更高的部署目标版本，
>   就会报错。
>
{style="note"}

## 包含一个目标的 Xcode 项目 {id=xcode-project-with-one-target}

要在只有一个目标的 Xcode 项目中将 Kotlin 项目用作 Pod 依赖项，请按以下步骤操作：

1. 如果还没有 Xcode 项目，请先创建一个。
2. 在 Xcode 中，确保已在应用目标的 **Build Options** 下禁用 **User Script Sandboxing**：

   ![禁用 CocoaPods 用户脚本沙盒](disable-sandboxing-cocoapods.png)

3. 在 Kotlin 项目的 iOS 部分创建 Podfile。
4. 在共享模块的 `build.gradle(.kts)` 文件中，使用 `podfile = project.file()` 添加 Podfile 的路径。

   这样可以针对该 Podfile 调用 `pod install`，让 Xcode 项目与 Kotlin 项目的依赖项保持同步。
5. 指定 Pod 库的最低部署目标版本：

    ```kotlin
    kotlin {
        iosArm64()

        cocoapods {
            version = "2.0"
            summary = "CocoaPods test library"
            homepage = "https://github.com/JetBrains/kotlin"
            ios.deploymentTarget = "16.0"
   
            pod("SDWebImage") {
                version = "5.20.0"
            }
            podfile = project.file("../ios-app/Podfile")
        }
    }
    ```

6. 在 Podfile 中添加要引入 Xcode 项目的 Kotlin 项目的名称和路径：

    ```ruby
    target 'ios-app' do
        use_frameworks!
        platform :ios, '16.0'
    
        # Pods for iosApp
        pod 'kotlin_library', :path => '../kotlin-library'
    end
    ```

7. 在项目目录中运行 `pod install`。

   首次运行 `pod install` 时会创建 `.xcworkspace` 文件，其中包含
   原来的 `.xcodeproj` 和 CocoaPods 项目。
8. 关闭 `.xcodeproj`，改为打开新建的 `.xcworkspace` 文件，以免项目依赖项出现问题。
9. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

## 包含多个目标的 Xcode 项目 {id=xcode-project-with-several-targets}

要在包含多个目标的 Xcode 项目中将 Kotlin 项目用作 Pod 依赖项，请按以下步骤操作：

1. 如果还没有 Xcode 项目，请先创建一个。
2. 在 Kotlin 项目的 iOS 部分创建 Podfile。
3. 在共享模块的 `build.gradle(.kts)` 文件中，使用 `podfile = project.file()` 添加项目的 Podfile 路径。

   这样可以针对该 Podfile 调用 `pod install`，让 Xcode 项目与 Kotlin 项目的依赖项保持同步。
4. 使用 `pod()` 添加对项目所需 Pod 库的依赖。
5. 为每个目标分别指定 Pod 库的最低部署目标版本：

    ```kotlin
    kotlin {
        iosArm64()
        tvosArm64()

        cocoapods {
            version = "2.0"
            summary = "CocoaPods test library"
            homepage = "https://github.com/JetBrains/kotlin"
            ios.deploymentTarget = "16.0"
            tvos.deploymentTarget = "16.0"

            pod("SDWebImage") {
                version = "5.20.0"
            }
            // Specify the path to the Podfile
            podfile = project.file("../severalTargetsXcodeProject/Podfile")
        }
    }
    ```

6. 在 Podfile 中添加要引入 Xcode 项目的 Kotlin 项目的名称和路径：

    ```ruby
    target 'iosApp' do
      use_frameworks!
      platform :ios, '16.0'
   
      # Pods for iosApp
      pod 'kotlin_library', :path => '../kotlin-library'
    end

    target 'TVosApp' do
      use_frameworks!
      platform :tvos, '16.0'

      # Pods for TVosApp
      pod 'kotlin_library', :path => '../kotlin-library'
    end
    ```

7. 在项目目录中运行 `pod install`。

   首次运行 `pod install` 时会创建 `.xcworkspace` 文件，其中包含
   原来的 `.xcodeproj` 和 CocoaPods 项目。
8. 关闭 `.xcodeproj`，改为打开新建的 `.xcworkspace` 文件，以免项目依赖项出现问题。
9. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

## 下一步 {id=what-s-next}

* [在 Kotlin 项目中添加对 Pod 库的依赖](multiplatform-cocoapods-libraries.md)
* [了解如何将框架接入 iOS 项目](multiplatform-direct-integration.md)
* [查看完整的 CocoaPods Gradle 插件 DSL 参考](multiplatform-cocoapods-dsl-reference.md)
