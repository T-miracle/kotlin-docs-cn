[//]: # (title: Kotlin 1.4.20 新特性)

<web-summary>阅读 Kotlin 1.4.20 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2020 年 11 月 23 日](releases.md#release-history)_

Kotlin 1.4.20 带来了多项新的实验性特性，并修复和改进了现有功能，包括 1.4.0 中新增的功能。

还可以阅读[这篇博客文章](https://blog.jetbrains.com/kotlin/2020/11/kotlin-1-4-20-released/)，通过更多示例了解新特性。

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## Kotlin/JVM

Kotlin/JVM 的改进主要是为了跟上新版 Java 的特性：

- [以 Java 15 为目标版本](#java-15-target)
- [使用 invokedynamic 拼接字符串](#invokedynamic-string-concatenation)

### 以 Java 15 为目标版本 {id=java-15-target}

现在可以将 Java 15 设为 Kotlin/JVM 的目标版本。

### 使用 invokedynamic 拼接字符串 {id=invokedynamic-string-concatenation}

> 使用 `invokedynamic` 拼接字符串仍处于[实验阶段](components-stability.md)，随时可能更改或移除。此功能需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

当目标版本为 JVM 9 或更高版本时，Kotlin 1.4.20 可以将字符串拼接编译为[动态调用](https://docs.oracle.com/javase/7/docs/technotes/guides/vm/multiple-language-support.html#invokedynamic)，从而提高性能。

此功能目前处于实验阶段，支持以下场景：
- 以运算符（`a + b`）、显式调用（`a.plus(b)`）或引用（`(a::plus)(b)`）的形式使用 `String.plus`。
- 内联类和数据类的 `toString`。
- 字符串模板，但仅含一个非常量实参的模板除外（参见 [KT-42457](https://youtrack.jetbrains.com/issue/KT-42457)）。

要使用 `invokedynamic` 拼接字符串，请添加 `-Xstring-concat` 编译器选项并指定以下值之一：
- `indy-with-constants`：通过 [StringConcatFactory.makeConcatWithConstants()](https://docs.oracle.com/javase/9/docs/api/java/lang/invoke/StringConcatFactory.html#makeConcatWithConstants-java.lang.invoke.MethodHandles.Lookup-java.lang.String-java.lang.invoke.MethodType-java.lang.String-java.lang.Object...-) 使用 `invokedynamic` 拼接字符串。
- `indy`：通过 [StringConcatFactory.makeConcat()](https://docs.oracle.com/javase/9/docs/api/java/lang/invoke/StringConcatFactory.html#makeConcat-java.lang.invoke.MethodHandles.Lookup-java.lang.String-java.lang.invoke.MethodType-) 使用 `invokedynamic` 拼接字符串。
- `inline`：切换回通过 `StringBuilder.append()` 拼接字符串的传统方式。

## Kotlin/JS

Kotlin/JS 持续快速演进，1.4.20 引入了多项实验性特性和改进：

- [Gradle DSL 变更](#gradle-dsl-changes)
- [新的项目向导模板](#new-wizard-templates)
- [使用 IR 编译器时忽略编译错误](#ignoring-compilation-errors-with-ir-compiler)

### Gradle DSL 变更 {id=gradle-dsl-changes}

Kotlin/JS 的 Gradle DSL 经过多项更新，简化了项目的配置和定制，包括调整 webpack 配置、修改自动生成的 `package.json` 文件，以及更精细地控制传递依赖项。

#### 集中配置 webpack {id=single-point-for-webpack-configuration}

浏览器目标新增了 `commonWebpackConfig` 配置块，可以集中调整通用设置，无需为 `webpackTask`、`runTask` 和 `testTask` 重复编写配置。

要默认对这三个任务启用 CSS 支持，请在项目的 `build.gradle(.kts)` 文件中添加以下代码：

```groovy
browser {
    commonWebpackConfig {
        cssSupport.enabled = true
    }
    binaries.executable()
}
```

详细了解[如何配置 webpack 打包](js-project-setup.md#webpack-bundling)。

#### 在 Gradle 中自定义 package.json {id=packagejson-customization-from-gradle}

现在可以通过 Gradle DSL 向项目的 [`package.json`](https://nodejs.dev/learn/the-package-json-guide) 文件添加属性，更精细地控制 Kotlin/JS 包的管理和分发。

要为 `package.json` 添加自定义字段，请在编译配置的 `packageJson` 代码块中使用 `customField` 函数：

```kotlin
kotlin {
    js(BOTH) {
        compilations["main"].packageJson {
            customField("hello", mapOf("one" to 1, "two" to 2))
        }
    }
}
```

详细了解[如何自定义 `package.json`](js-project-setup.md#package-json-customization)。

#### Yarn 选择性依赖解析 {id=selective-yarn-dependency-resolutions}

> 对 Yarn 选择性依赖解析的支持处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin 1.4.20 支持配置 Yarn 的[选择性依赖解析](https://classic.yarnpkg.com/en/docs/selective-version-resolutions/)机制，通过该机制可以覆盖项目所依赖的包自身声明的依赖项。

可以在 Gradle 中通过 `YarnPlugin` 的 `YarnRootExtension` 使用此机制。要指定项目中某个包的解析版本，请调用 `resolution` 函数，传入符合 Yarn 规范的包名选择器和要解析到的版本。

```kotlin
rootProject.plugins.withType<YarnPlugin> {
    rootProject.the<YarnRootExtension>().apply {
        resolution("react", "16.0.0")
        resolution("processor/decamelize", "3.0.0")
    }
}
```

在此示例中，项目中_所有_需要 `react` 的 npm 依赖项都会使用 `react` 版本 `16.0.0`，而 `processor` 依赖的 `decamelize` 则使用版本 `3.0.0`。

#### 禁用细粒度工作区 {id=disabling-granular-workspaces}

> 禁用细粒度工作区是一项[实验性特性](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

为缩短构建时间，Kotlin/JS Gradle 插件只安装特定 Gradle 任务所需的依赖项。例如，只有执行某个 `*Run` 任务时才会安装 `webpack-dev-server` 包，执行 assemble 任务时不会安装。并行运行多个 Gradle 进程时，这种行为有时会带来问题。如果依赖需求冲突，两次并行的 npm 包安装操作可能导致错误。

为解决此问题，Kotlin 1.4.20 增加了禁用_细粒度工作区_的选项。目前可以通过 Gradle 中 `YarnPlugin` 的 `YarnRootExtension` 使用此功能。请在 `build.gradle.kts` 文件中添加以下代码：

```kotlin
rootProject.plugins.withType<YarnPlugin> {
    rootProject.the<YarnRootExtension>().disableGranularWorkspaces()
}
```

### 新的项目向导模板 {id=new-wizard-templates}

为了方便在创建项目时自定义配置，Kotlin 项目向导为 Kotlin/JS 应用提供了新模板：
- **Browser Application**：在浏览器中运行的最简 Kotlin/JS Gradle 项目。
- **React Application**：使用相应 `kotlin-wrappers` 的 React 应用。可以选择集成样式表、导航组件或状态容器。
- **Node.js Application**：在 Node.js 环境中运行的最简项目。可以选择直接引入实验性的 `kotlinx-nodejs` 包。

### 使用 IR 编译器时忽略编译错误 {id=ignoring-compilation-errors-with-ir-compiler}

> _忽略编译错误_模式处于[实验阶段](components-stability.md)，随时可能更改或移除。此模式需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin/JS 的 [IR 编译器](js-ir-compiler.md)新增了实验性的_带错编译_模式。在此模式下，即使代码包含错误也可以运行，例如在整个应用尚未准备好时试验某些功能。
 
此模式提供两种容错策略：
- `SEMANTIC`：编译器接受语法正确但语义错误的代码，例如 `val x: String = 3`。

- `SYNTAX`：编译器接受任何代码，即使其中包含语法错误。

要允许编译包含错误的代码，请添加 `-Xerror-tolerance-policy=` 编译器选项并指定上述值之一。

[详细了解 Kotlin/JS IR 编译器](js-ir-compiler.md)。

## Kotlin/Native

Kotlin/Native 在 1.4.20 中着重提升性能并完善现有功能。主要改进如下：
  
- [逃逸分析](#escape-analysis)
- [性能改进与错误修复](#performance-improvements-and-bug-fixes)
- [可选的 Objective-C 异常包装](#opt-in-wrapping-of-objective-c-exceptions)
- [CocoaPods 插件改进](#cocoapods-plugin-improvements)
- [支持 Xcode 12 的库](#support-for-xcode-12-libraries)

### 逃逸分析 {id=escape-analysis}

> 逃逸分析机制处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin/Native 引入了新[逃逸分析](https://en.wikipedia.org/wiki/Escape_analysis)机制的原型。该机制会将某些原本在堆上分配的对象改为在栈上分配，以提高运行时性能。在我们的基准测试中，性能平均提升了 10%。我们将继续改进这一机制，进一步加快程序运行速度。

构建发行版时（使用 `-opt` 编译器选项），逃逸分析会在单独的编译阶段运行。

要禁用逃逸分析阶段，请使用 `-Xdisable-phases=EscapeAnalysis` 编译器选项。

### 性能改进与错误修复 {id=performance-improvements-and-bug-fixes}

Kotlin/Native 的多个组件都得到了性能改进和错误修复，其中包括 1.4.0 新增的[代码共享机制](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-on-similar-platforms)等。

### 可选的 Objective-C 异常包装 {id=opt-in-wrapping-of-objective-c-exceptions}

> Objective-C 异常包装机制处于[实验阶段](components-stability.md)，随时可能更改或移除。此机制需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

Kotlin/Native 现在可以在运行时处理 Objective-C 代码抛出的异常，避免程序崩溃。

可以选择将 `NSException` 包装为 Kotlin 的 `ForeignException` 异常。这些异常保留了对原始 `NSException` 的引用，方便你了解根本原因并妥善处理。

要启用 Objective-C 异常包装，请在调用 `cinterop` 时指定 `-Xforeign-exception-mode objc-wrap` 选项，或在 `.def` 文件中添加 `foreignExceptionMode = objc-wrap` 属性。如果使用 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)，请在构建脚本中相应依赖项的 `pod {}` 代码块中指定该选项：

```kotlin
pod("foo") {
    extraOpts = listOf("-Xforeign-exception-mode", "objc-wrap")
}
```

默认行为保持不变：当 Objective-C 代码抛出异常时，程序会终止。

### CocoaPods 插件改进 {id=cocoapods-plugin-improvements}

Kotlin 1.4.20 继续改进 CocoaPods 集成。可以试用以下新功能：

- [改进任务执行流程](#improved-task-execution)
- [扩展 DSL](#extended-dsl)
- [更新 Xcode 集成](#updated-integration-with-xcode)

#### 改进任务执行流程 {id=improved-task-execution}

CocoaPods 插件改进了任务执行流程。例如，添加新的 CocoaPods 依赖项时，不会重新构建已有的依赖项。添加新的目标平台也不会导致重新构建现有目标平台的依赖项。

#### 扩展 DSL {id=extended-dsl}

用于向 Kotlin 项目添加 [CocoaPods](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html) 依赖项的 DSL 增加了新功能。

除了本地 Pod 和 CocoaPods 仓库中的 Pod，现在还可以添加对以下类型的库的依赖：
* 自定义规格说明仓库中的库。
* Git 仓库中的远程库。
* 归档文件中的库（也支持通过任意 HTTP 地址获取）。
* 静态库。
* 使用自定义 cinterop 选项的库。

详细了解如何在 Kotlin 项目中[添加 CocoaPods 依赖项](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-libraries.html)。
相关示例请参阅 [Kotlin 与 CocoaPods 示例项目](https://github.com/Kotlin/kmm-with-cocoapods-sample)。

#### 更新 Xcode 集成 {id=updated-integration-with-xcode}

要与 Xcode 正常配合使用，需要对 Podfile 做以下调整：

* 如果 Kotlin Pod 依赖任何来自 Git、HTTP 或 specRepo 的 Pod，也应在 Podfile 中指定相应依赖项。
* 如果添加的库使用自定义规格说明，还应在 Podfile 开头指定规格说明的[位置](https://guides.cocoapods.org/syntax/podfile.html#source)。

现在，IntelliJ IDEA 会详细说明集成错误。如果 Podfile 存在问题，你可以立即了解修复方法。

详细了解[如何创建 Kotlin Pod](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-xcode.html)。

### 支持 Xcode 12 的库 {id=support-for-xcode-12-libraries}
    
我们新增了对 Xcode 12 随附的新库的支持，现在可以在 Kotlin 代码中使用它们。

## Kotlin Multiplatform

### 更新多平台库的发布结构 {id=updated-structure-of-multiplatform-library-publications}

从 Kotlin 1.4.20 开始，元数据不再单独发布。元数据构件现在包含在代表整个库的_根发布项_中。将根发布项作为依赖项添加到公共源码集时，系统会自动解析出相应的平台专用构件。

详细了解[如何发布多平台库](https://kotlinlang.org/docs/multiplatform/multiplatform-publish-lib-setup.html)。

#### 与早期版本的兼容性 {id=compatibility-with-earlier-versions}

此项结构变更破坏了使用[分层项目结构](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html#share-code-on-similar-platforms)的项目之间的兼容性。如果多平台项目及其依赖的库都使用了分层项目结构，就需要将两者同时更新到 Kotlin 1.4.20 或更高版本。使用早期版本发布的项目无法使用由 Kotlin 1.4.20 发布的库。

未使用分层项目结构的项目和库仍然兼容。

## 标准库 {id=standard-library}

Kotlin 1.4.20 的标准库为文件操作提供了新的扩展，也提升了性能。

- [java.nio.file.Path 扩展](#extensions-for-java-nio-file-path)
- [提升 String.replace 函数性能](#improved-string-replace-function-performance)

### java.nio.file.Path 扩展 {id=extensions-for-java-nio-file-path}

> `java.nio.file.Path` 扩展处于[实验阶段](components-stability.md)，随时可能更改或移除。使用前需显式选择加入（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issues/KT) 反馈。
>
{style="warning"}

标准库现在为 `java.nio.file.Path` 提供了实验性扩展。可以用地道的 Kotlin 写法操作现代 JVM 文件 API，用法类似于 `kotlin.io` 包中的 `java.io.File` 扩展。

```kotlin
// construct path with the div (/) operator
val baseDir = Path("/base")
val subDir = baseDir / "subdirectory" 

// list files in a directory
val kotlinFiles: List<Path> = Path("/home/user").listDirectoryEntries("*.kt")
```

这些扩展位于 `kotlin-stdlib-jdk7` 模块的 `kotlin.io.path` 包中。使用前，请通过实验性注解 `@ExperimentalPathApi` [显式选择加入](opt-in-requirements.md)。

### 提升 String.replace 函数性能 {id=improved-string-replace-function-performance}

新版 `String.replace()` 实现提高了执行速度。区分大小写的版本使用基于 `indexOf` 的手写替换循环，忽略大小写的版本则使用正则表达式匹配。

## Kotlin Android Extensions

在 1.4.20 中，Kotlin Android Extensions 插件已弃用，`Parcelable` 实现生成器已移至独立插件。

- [弃用合成视图](#deprecation-of-synthetic-views)
- [用于生成 Parcelable 实现的新插件](#new-plugin-for-parcelable-implementation-generator)

### 弃用合成视图 {id=deprecation-of-synthetic-views}

Kotlin Android Extensions 插件早先引入了_合成视图_，以简化与 UI 元素的交互并减少样板代码。现在，Google 提供了实现相同功能的原生机制，即 Android Jetpack 的[视图绑定](https://developer.android.com/topic/libraries/view-binding)。因此，我们弃用合成视图，推荐改用视图绑定。

我们已从 `kotlin-android-extensions` 中拆出 Parcelable 实现生成器，其余部分（即合成视图）开始进入弃用流程。目前合成视图仍可使用，但会触发弃用警告。今后项目需要切换到其他方案。请按照[迁移指南](https://goo.gle/kotlin-android-extensions-deprecation)将 Android 项目从合成视图迁移到视图绑定。

### 用于生成 Parcelable 实现的新插件 {id=new-plugin-for-parcelable-implementation-generator}

`Parcelable` 实现生成器现在由新的 `kotlin-parcelize` 插件提供。请使用此插件替代 `kotlin-android-extensions`。

> 同一模块不能同时应用 `kotlin-parcelize` 和 `kotlin-android-extensions`。
>
{style="note"}

`@Parcelize` 注解已移至 `kotlinx.parcelize` 包。

有关 `Parcelable` 实现生成器的更多信息，请参阅 [Android 文档](https://developer.android.com/kotlin/parcelize)。
