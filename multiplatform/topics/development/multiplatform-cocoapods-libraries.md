[//]: # (title: 添加对 Pod 库的依赖)

<tldr>

   * 添加 Pod 依赖项之前，请[完成初始配置](multiplatform-cocoapods-overview.md#set-up-an-environment-to-work-with-cocoapods)。
   * 可在我们的 [GitHub 仓库](https://github.com/Kotlin/kmp-with-cocoapods-sample)中查看示例项目。

</tldr>

你可以在 Kotlin 项目中添加对不同来源的 Pod 库的依赖。

要添加 Pod 依赖项，请在共享模块的 `build.gradle(.kts)` 文件中调用 `pod()` 函数。每个依赖项都需要单独调用一次。你可以在函数的配置块中指定依赖项的参数。

> CocoaPods 集成方式不能与[直接集成](multiplatform-direct-integration.md)使用的 `embedAndSignAppleFrameworkForXcode` 机制同时使用。
>
{style="warning"}

* 添加新依赖项并在 IDE 中重新导入项目后，相应的库会自动接入。
* 要在 Xcode 中使用 Kotlin 项目，请先[修改项目的 Podfile](multiplatform-cocoapods-overview.md#update-podfile-for-xcode)。

> 如果未指定最低部署目标版本，而依赖的 Pod 要求更高的部署目标版本，就会报错。
>
{style="note"}

## 从 CocoaPods 仓库添加 {id=from-the-cocoapods-repository}

要添加对 CocoaPods 仓库中某个 Pod 库的依赖，请按以下步骤操作：

1. 在 `pod()` 函数中指定 Pod 库的名称。
   
   在配置块中，可以通过 `version` 参数指定库版本。
   要使用最新版，可以省略此参数。

   > 你也可以添加对子规范（subspec）的依赖。
   >
   {style="note"}

2. 指定 Pod 库的最低部署目标版本。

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
        }
    }
    ```

3. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

要在 Kotlin 代码中使用这些依赖项，请导入 `cocoapods.<library-name>` 包：

```kotlin
import cocoapods.SDWebImage.*
```

## 添加对本地库的依赖 {id=on-a-locally-stored-library}

要添加对本地 Pod 库的依赖，请按以下步骤操作：

1. 在 `pod()` 函数中指定 Pod 库的名称。

   在配置块中，使用 `path()` 函数为 `source` 参数指定本地 Pod 库的路径。

   > 你也可以添加对本地子规范的依赖。
   > 同一个 `cocoapods {}` 块中可以同时包含对本地 Pod 和
   > CocoaPods 仓库中 Pod 的依赖。
   >
   {style="note"}

2. 指定 Pod 库的最低部署目标版本。

    ```kotlin
    kotlin {
        iosArm64()

        cocoapods {
            version = "2.0"
            summary = "CocoaPods test library"
            homepage = "https://github.com/JetBrains/kotlin"
            ios.deploymentTarget = "16.0"

            pod("pod_dependency") {
                version = "1.0"
                extraOpts += listOf("-compiler-option")
                source = path(project.file("../pod_dependency"))
            }
            pod("subspec_dependency/Core") {
                version = "1.0"
                extraOpts += listOf("-compiler-option")
                source = path(project.file("../subspec_dependency"))
            }
            pod("SDWebImage") {
                version = "5.20.0"
            }
        }
    }
    ```

   > 也可以在配置块中通过 `version` 参数指定库版本。
   > 要使用最新版，请省略此参数。
   >
   {style="note"}

3. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

要在 Kotlin 代码中使用这些依赖项，请导入 `cocoapods.<library-name>` 包：

```kotlin
import cocoapods.pod_dependency.*
import cocoapods.subspec_dependency.*
import cocoapods.SDWebImage.*
```

## 从自定义 Git 仓库添加 {id=from-a-custom-git-repository}

要添加对自定义 Git 仓库中某个 Pod 库的依赖，请按以下步骤操作：

1. 在 `pod()` 函数中指定 Pod 库的名称。

   在配置块中，使用 `git()` 函数为 `source` 参数指定 Git 仓库路径。

   此外，还可以在 `git()` 后的代码块中指定以下参数：
    * `commit`：使用仓库中的特定提交。
    * `tag`：使用仓库中的特定标签。
    * `branch`：使用仓库中的特定分支。

   `git()` 函数按以下优先级从高到低处理传入的参数：`commit`、`tag`、`branch`。
   如果不指定参数，Kotlin 插件使用 `master` 分支的 `HEAD`。

   > 你可以组合使用 `branch`、`commit` 和 `tag` 参数获取特定版本的 Pod。
   >
   {style="note"}

2. 指定 Pod 库的最低部署目标版本。

    ```kotlin
    kotlin {
        iosArm64()

        cocoapods {
            version = "2.0"
            summary = "CocoaPods test library"
            homepage = "https://github.com/JetBrains/kotlin"
            ios.deploymentTarget = "16.0"

            pod("SDWebImage") {
                source = git("https://github.com/SDWebImage/SDWebImage") {
                    tag = "5.20.0"
                }
            }

            pod("JSONModel") {
                source = git("https://github.com/jsonmodel/jsonmodel.git") {
                    branch = "key-mapper-class"
                }
            }

            pod("CocoaLumberjack") {
                source = git("https://github.com/CocoaLumberjack/CocoaLumberjack.git") {
                    commit = "3e7f595e3a459c39b917aacf9856cd2a48c4dbf3"
                }
            }
        }
    }
    ```

3. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

要在 Kotlin 代码中使用这些依赖项，请导入 `cocoapods.<library-name>` 包：

```kotlin
import cocoapods.SDWebImage.*
import cocoapods.JSONModel.*
import cocoapods.CocoaLumberjack.*
```

## 从自定义 Podspec 仓库添加 {id=from-a-custom-podspec-repository}

要添加对自定义 Podspec 仓库中某个 Pod 库的依赖，请按以下步骤操作：

1. 在 `specRepos {}` 块中调用 `url()`，指定自定义 Podspec 仓库的地址。
2. 在 `pod()` 函数中指定 Pod 库的名称。
3. 指定 Pod 库的最低部署目标版本。

    ```kotlin
    kotlin {
        iosArm64()

        cocoapods {
            version = "2.0"
            summary = "CocoaPods test library"
            homepage = "https://github.com/JetBrains/kotlin"
            ios.deploymentTarget = "16.0"

            specRepos {
                url("https://github.com/Kotlin/kotlin-cocoapods-spec.git")
            }
            pod("example")
        }
    }
    ```

4. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

> 要配合 Xcode 使用，请在 Podfile 开头指定规范所在的位置：
> 
> ```ruby
> source 'https://github.com/Kotlin/kotlin-cocoapods-spec.git'
> ```
>
{style="note"}

要在 Kotlin 代码中使用这些依赖项，请导入 `cocoapods.<library-name>` 包：

```kotlin
import cocoapods.example.*
```

## 使用自定义 cinterop 选项 {id=with-custom-cinterop-options}

要使用自定义 cinterop 选项添加对 Pod 库的依赖，请按以下步骤操作：

1. 在 `pod()` 函数中指定 Pod 库的名称。
2. 在配置块中添加以下选项：

   * `extraOpts`：指定 Pod 库的选项列表。例如，`extraOpts = listOf("-compiler-option")`。
      
      > 如果遇到 Clang 模块相关问题，还请添加 `-fmodules` 选项。
      >
     {style="note"}

   * `packageName`：指定包名，以便使用 `import <packageName>` 直接导入库。

3. 指定 Pod 库的最低部署目标版本。

    ```kotlin
    kotlin {
        iosArm64()

        cocoapods {
            version = "2.0"
            summary = "CocoaPods test library"
            homepage = "https://github.com/JetBrains/kotlin"
            ios.deploymentTarget = "16.0"

            pod("FirebaseAuth") {
                packageName = "FirebaseAuthWrapper"
                version = "11.7.0"
                extraOpts += listOf("-compiler-option", "-fmodules")
            }
        }
    }
    ```

4. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

要在 Kotlin 代码中使用这些依赖项，请导入 `cocoapods.<library-name>` 包：
   
```kotlin
import cocoapods.FirebaseAuth.*
```
   
如果使用了 `packageName` 参数，可以通过包名导入库，即 `import <packageName>`：
   
```kotlin
import FirebaseAuthWrapper.Auth
import FirebaseAuthWrapper.User
```

### 支持包含 @import 指令的 Objective-C 头文件 {id=support-for-objective-c-headers-with-import-directives}

> 此功能处于[实验阶段](supported-platforms.md#general-kotlin-stability-levels)，随时可能被移除或更改。请仅用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 中反馈使用体验。
>
{style="warning"}

一些 Objective-C 库的头文件中包含 `@import` 指令，尤其是封装 Swift 库的那些库。默认情况下，cinterop 不支持这些指令。

要启用对 `@import` 指令的支持，请在 `pod()` 函数的配置块中指定 `-fmodules` 选项：

```kotlin
kotlin {
    iosArm64()

    cocoapods {
        version = "2.0"
        summary = "CocoaPods test library"
        homepage = "https://github.com/JetBrains/kotlin"
        ios.deploymentTarget = "16.0"

        pod("PodName") {
            version = "1.0.0"
            extraOpts = listOf("-compiler-option", "-fmodules")
        }
    }
}
```

### 在存在依赖关系的 Pod 之间共享 Kotlin cinterop 绑定 {id=share-kotlin-cinterop-between-dependent-pods}

如果通过 `pod()` 函数添加了多个 Pod 依赖项，并且这些 Pod 的 API 之间存在依赖关系，就可能遇到问题。

要让代码在这种情况下也能编译，请使用 `useInteropBindingFrom()` 函数。它会在为新 Pod 构建绑定时复用为另一个 Pod 生成的 cinterop 绑定。

配置依赖关系前，应先声明被依赖的 Pod：

```kotlin
// The cinterop of pod("WebImage"):
fun loadImage(): WebImage

// The cinterop of pod("Info"):
fun printImageInfo(image: WebImage)

// Your code:
printImageInfo(loadImage())
```

在此示例中，如果没有正确配置各 cinterop 绑定之间的依赖关系，`WebImage` 类型就会来自不同的 cinterop 文件，因而属于不同的包，导致代码无效。

## 下一步 {id=what-s-next}

* [配置 Kotlin 项目与 Xcode 项目之间的依赖关系](multiplatform-cocoapods-xcode.md)
* [查看完整的 CocoaPods Gradle 插件 DSL 参考](multiplatform-cocoapods-dsl-reference.md)
