[//]: # (title: CocoaPods Gradle 插件 DSL 参考)

<tldr>

* 添加 Pod 依赖项之前，请[完成初始配置](multiplatform-cocoapods-overview.md#set-up-an-environment-to-work-with-cocoapods)。
* 查看演示[如何在 Kotlin 项目中配置不同 Pod 依赖项](https://github.com/Kotlin/kmp-with-cocoapods-multitarget-xcode-sample)的示例项目。
* 查看[包含多个目标的 Xcode 项目依赖 Kotlin 库](https://github.com/Kotlin/kmp-with-cocoapods-multitarget-xcode-sample)的示例项目。

</tldr>
<show-structure for="chapter,procedure" depth="2"/>

Kotlin CocoaPods Gradle 插件用于创建 Podspec 文件。要将 Kotlin 项目与 [CocoaPods 依赖管理器](https://cocoapods.org/)集成，需要这些文件。

本 DSL 参考列出了配置 CocoaPods 集成时可用的 Kotlin CocoaPods Gradle 插件的主要代码块、函数和属性。

## 启用插件 {id=enable-the-plugin}

要应用 CocoaPods 插件，请将以下内容添加到 `build.gradle(.kts)` 文件中：

```kotlin
plugins {
   kotlin("multiplatform") version "%kotlinVersion%"
   kotlin("native.cocoapods") version "%kotlinVersion%"
}
```

插件版本与 [Kotlin 发布版本](https://kotlinlang.org/docs/releases.html)一致。最新稳定版为 %kotlinVersion%。

## `cocoapods {}` 块 {id=cocoapods-block}

`cocoapods {}` 块是 CocoaPods 配置的顶层块。它包含 Pod 的基本信息，包括版本、摘要和主页等必填信息，以及可选功能的配置。

你可以在其中使用以下代码块、函数和属性：

| **名称** | **说明** |
|---------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `version` | Pod 的版本。未指定时使用 Gradle 项目版本。如果两者都未配置，则会报错。 |
| `summary` | 由此项目构建的 Pod 的描述，必填。 |
| `homepage` | 由此项目构建的 Pod 的主页链接，必填。 |
| `authors` | 指定由此项目构建的 Pod 的作者。 |
| `podfile` | 配置现有的 Podfile。 |
| `noPodspec()` | 让插件不为 `cocoapods` 部分生成 Podspec 文件。 |
| `name` | 由此项目构建的 Pod 的名称。未指定时使用项目名称。 |
| `license` | 由此项目构建的 Pod 的许可证，包括类型和正文。 |
| `framework` | 用于配置插件生成的框架的代码块。 |
| `source` | 由此项目构建的 Pod 的来源位置。 |
| `extraSpecAttributes` | 配置 `libraries`、`vendored_frameworks` 等其他 Podspec 属性。 |
| `xcodeConfigurationToNativeBuildType` | 将自定义 Xcode 配置映射到 NativeBuildType，例如将“Debug”映射到 `NativeBuildType.DEBUG`，将“Release”映射到 `NativeBuildType.RELEASE`。 |
| `publishDir` | 配置发布 Pod 时使用的输出目录。 |
| `pods` | 返回 Pod 依赖项列表。 |
| `pod()` | 为此项目构建的 Pod 添加一项 CocoaPods 依赖。 |
| `specRepos` | 使用 `url()` 添加规范仓库。如果依赖私有 Pod，就需要添加相应仓库。详情请参阅 [CocoaPods 文档](https://guides.cocoapods.org/making/private-cocoapods.html)。 |

### 目标 {id=targets}

| iOS                 | macOS        | tvOS                 | watchOS                 |
|---------------------|--------------|----------------------|-------------------------|
| `iosArm64`          | `macosArm64` | `tvosArm64`          | `watchosArm64`          |
| `iosSimulatorArm64` |              | `tvosSimulatorArm64` | `watchosSimulatorArm64` |
|                     |              |                      | `watchosDeviceArm64`    |

使用 `deploymentTarget` 属性为每个目标分别指定 Pod 库支持的最低目标系统版本。

应用 CocoaPods 插件后，所有目标的输出二进制文件中都会同时包含 `debug` 和 `release` 框架。

```kotlin
kotlin {
    iosArm64()
   
    cocoapods {
        version = "2.0"
        name = "MyCocoaPod"
        summary = "CocoaPods test library"
        homepage = "https://github.com/JetBrains/kotlin"
        
        extraSpecAttributes["vendored_frameworks"] = 'CustomFramework.xcframework'
        license = "{ :type => 'MIT', :text => 'License text'}"
        source = "{ :git => 'git@github.com:vkormushkin/kmmpodlibrary.git', :tag => '$version' }"
        authors = "Kotlin Dev"
        
        specRepos {
            url("https://github.com/Kotlin/kotlin-cocoapods-spec.git")
        }
        pod("example")
        
        xcodeConfigurationToNativeBuildType["CUSTOM_RELEASE"] = NativeBuildType.RELEASE
   }
}
```

### `framework {}` 块 {id=framework-block}

`framework {}` 块嵌套在 `cocoapods` 中，用于为项目构建的 Pod 配置框架属性。

> 请注意，`baseName` 是必填字段。
>
{style="note"}

| **名称** | **说明** |
|--------------------|-----------------------------------------------------------------------------------------|
| `baseName` | 框架名称，必填。请使用此属性替代已弃用的 `frameworkName`。 |
| `isStatic` | 定义框架的链接方式。默认为动态链接。 |
| `transitiveExport` | 启用传递依赖项的导出。 |

```kotlin
kotlin {
    cocoapods {
        version = "2.0"
        framework {
            baseName = "MyFramework"
            isStatic = false
            export(project(":anotherKMMModule"))
            transitiveExport = true
        }
    }
}
```

## `pod()` 函数 {id=pod-function}

调用 `pod()` 函数可为此项目构建的 Pod 添加一项 CocoaPods 依赖。每个依赖项都需要单独调用一次。

你可以通过函数参数指定 Pod 库名称，并在配置块中设置库的 `version`、`source` 等其他参数：

| **名称** | **说明** |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `version` | 库版本。要使用最新版，请省略该参数。 |
| `source` | 配置 Pod 的来源：<list><li>使用 `git()` 指定 Git 仓库。在 `git()` 后的代码块中，可以通过 `commit` 指定提交，通过 `tag` 指定标签，或通过 `branch` 指定仓库分支。</li><li>使用 `path()` 指定本地仓库。</li></list> |
| `packageName` | 指定包名。 |
| `extraOpts` | 指定 Pod 库的选项列表。例如，可以指定以下标志：<code-block lang="Kotlin">extraOpts = listOf("-compiler-option")</code-block> |
| `linkOnly` | 指示 CocoaPods 插件在使用动态框架时引入 Pod 依赖项，但不生成 cinterop 绑定。如果与静态框架一起使用，此选项会完全移除该 Pod 依赖项。 |
| `interopBindingDependencies` | 列出对其他 Pod 的依赖。为新 Pod 构建 Kotlin 绑定时会用到此列表。 |
| `useInteropBindingFrom()` | 指定要依赖的已有 Pod 的名称。必须在调用此函数之前声明该 Pod。此函数指示 CocoaPods 插件在为新 Pod 构建绑定时使用已有 Pod 的 Kotlin 绑定。 |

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
            linkOnly = true
            source = path(project.file("../pod_dependency"))
        }
    }
}
```

## 下一步 {id=what-s-next}

* [在 Kotlin Gradle 插件仓库中查看 Kotlin DSL 的完整语法](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/targets/native/cocoapods/CocoapodsExtension.kt)
* [在 Kotlin 项目中添加对 Pod 库的依赖](multiplatform-cocoapods-libraries.md)
* [配置 Kotlin 项目与 Xcode 项目之间的依赖关系](multiplatform-cocoapods-xcode.md)
