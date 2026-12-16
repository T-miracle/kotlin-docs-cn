[//]: # (title: Kotlin 1.8.0 新特性)

<web-summary>阅读 Kotlin 1.8.0 发布说明，了解语言新特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2022 年 12 月 28 日](releases.md#release-history)_

Kotlin 1.8.0 已发布。以下是此版本的主要亮点。

* [JVM 新增实验性函数，可递归复制或删除目录内容](#recursive-copying-or-deletion-of-directories)
* [提升了 kotlin-reflect 的性能](#improved-kotlin-reflect-performance)
* [新增 -Xdebug 编译器选项，改善调试体验](#a-new-compiler-option-for-disabling-optimizations)
* [将 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 合并到 `kotlin-stdlib`](#updated-jvm-compilation-target)
* [改进了与 Objective-C 和 Swift 的互操作性](#improved-objective-c-swift-interoperability)
* [兼容 Gradle 7.3](#gradle)

> 有关 Kotlin 发布周期的信息，请参见 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

以下 IDE 可使用支持 Kotlin 1.8.0 的 Kotlin 插件。

| IDE | 支持的版本 |
|----------------|------------------------------------|
| IntelliJ IDEA  | 2021.3, 2022.1, 2022.2             |
| Android Studio | Electric Eel (221), Flamingo (222) |

> 在 IntelliJ IDEA 2022.3 中，无需更新 IDE 插件即可将项目升级到 Kotlin 1.8.0。
>
> 要在 IntelliJ IDEA 2022.3 中将现有项目迁移到 Kotlin 1.8.0，请将 Kotlin 版本改为 `1.8.0`，然后重新导入 Gradle 或 Maven 项目。
>
{style="note"}

## Kotlin/JVM

从 1.8.0 版本开始，编译器可以生成字节码版本与 JVM 19 对应的类。新语言版本还包含以下变更。

* [可关闭 JVM 注解目标生成功能的编译器选项](#ability-to-not-generate-type-use-and-type-parameter-annotation-targets)
* [用于禁用优化的新编译器选项 `-Xdebug`](#a-new-compiler-option-for-disabling-optimizations)
* [移除旧版后端](#removal-of-the-old-backend)
* [支持 Lombok 的 @Builder 注解](#support-for-lombok-s-builder-annotation)

### 可选择不生成 TYPE_USE 和 TYPE_PARAMETER 注解目标 {id=ability-to-not-generate-type-use-and-type-parameter-annotation-targets}

如果 Kotlin 注解的 Kotlin 目标包含 `TYPE`，则对应的 Java 注解目标列表中会包含 `java.lang.annotation.ElementType.TYPE_USE`。类似地，Kotlin 目标 `TYPE_PARAMETER` 会映射到 Java 目标 `java.lang.annotation.ElementType.TYPE_PARAMETER`。对于 API 级别低于 26 的 Android 客户端，这会导致问题，因为相应的 API 中没有这些目标。

从 Kotlin 1.8.0 开始，可以使用新的编译器选项 `-Xno-new-java-annotation-targets` 避免生成 `TYPE_USE` 和 `TYPE_PARAMETER` 注解目标。

### 用于禁用优化的新编译器选项 {id=a-new-compiler-option-for-disabling-optimizations}

Kotlin 1.8.0 引入了新的编译器选项 `-Xdebug`，可禁用优化以改善调试体验。目前，此选项会禁用协程中导致变量显示为“was optimized out”的优化。将来我们添加更多优化后，此选项也会禁用这些优化。

使用挂起函数时，编译器会优化掉某些变量。调试时无法查看这些变量的值，因而很难排查问题。

> **切勿在生产环境中使用此选项**，因为通过 `-Xdebug` 禁用此优化可能[导致内存泄漏](https://youtrack.jetbrains.com/issue/KT-48678/Coroutine-debugger-disable-was-optimised-out-compiler-feature#focus=Comments-27-6015585.0-0)。
>
{style="warning"}

### 移除旧版后端 {id=removal-of-the-old-backend}

在 Kotlin 1.5.0 中，我们[宣布](whatsnew15.md#stable-jvm-ir-backend)基于 IR 的后端进入[稳定阶段](components-stability.md)，同时弃用 Kotlin 1.4.* 的旧版后端。在 Kotlin 1.8.0 中，我们彻底移除了旧版后端，同时移除了编译器选项 `-Xuse-old-backend` 和 Gradle 选项 `useOldBackend`。

### 支持 Lombok 的 @Builder 注解 {id=support-for-lombok-s-builder-annotation}

社区在 YouTrack 上为 [Kotlin Lombok 支持生成的构建器 (@Builder)](https://youtrack.jetbrains.com/issue/KT-46959)这一问题投了大量赞成票。应大家的要求，我们增加了对 [@Builder 注解](https://projectlombok.org/features/Builder)的支持。

我们暂时没有支持 `@SuperBuilder` 或 `@Tolerate` 注解的计划。如果 [@SuperBuilder](https://youtrack.jetbrains.com/issue/KT-53563/Kotlin-Lombok-Support-SuperBuilder) 和 [@Tolerate](https://youtrack.jetbrains.com/issue/KT-53564/Kotlin-Lombok-Support-Tolerate) 对应的问题获得足够多的赞成票，我们会重新考虑。

[了解如何配置 Lombok 编译器插件](lombok.md#gradle)。

## Kotlin/Native

Kotlin 1.8.0 改进了与 Objective-C 和 Swift 的互操作性，增加了对 Xcode 14.1 的支持，并改进了 CocoaPods Gradle 插件。

* [支持 Xcode 14.1](#support-for-xcode-14-1)
* [改进与 Objective-C 和 Swift 的互操作性](#improved-objective-c-swift-interoperability)
* [CocoaPods Gradle 插件默认使用动态框架](#dynamic-frameworks-by-default-in-the-cocoapods-gradle-plugin)

### 支持 Xcode 14.1 {id=support-for-xcode-14-1}

Kotlin/Native 编译器现在支持最新的 Xcode 稳定版 14.1。兼容性方面的改进如下。

* 为 watchOS 目标新增了 `watchosDeviceArm64` 预设，支持 ARM64 平台上的 Apple watchOS。
* Kotlin CocoaPods Gradle 插件默认不再为 Apple 框架嵌入位码（bitcode）。
* 更新了平台库，以适应 Apple 目标上 Objective-C 框架的变化。

### 改进与 Objective-C 和 Swift 的互操作性
{id=improved-objective-c-swift-interoperability}

为改善 Kotlin 与 Objective-C 和 Swift 的互操作性，我们新增了三个注解。

* 使用 [`@ObjCName`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.native/-obj-c-name/) 可以指定更符合 Swift 或 Objective-C 习惯的名称，无需重命名 Kotlin 声明。

  此注解指示 Kotlin 编译器为相应的类、属性、形参或函数使用自定义的 Objective-C 和 Swift 名称。

   ```kotlin
   @ObjCName(swiftName = "MySwiftArray")
   class MyKotlinArray {
       @ObjCName("index")
       fun indexOf(@ObjCName("of") element: String): Int = TODO()
   }

   // Usage with the ObjCName annotations
   let array = MySwiftArray()
   let index = array.index(of: "element")
   ```

* 使用 [`@HiddenFromObjC`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.native/-hidden-from-obj-c/) 可以向 Objective-C 隐藏 Kotlin 声明。

  此注解指示 Kotlin 编译器不向 Objective-C 导出相应的函数或属性，因此也不会向 Swift 导出。这样可以让 Kotlin 代码更符合 Objective-C 和 Swift 的使用习惯。

* 使用 [`@ShouldRefineInSwift`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.native/-should-refine-in-swift/) 可以方便地用 Swift 编写的包装器替换 Kotlin 声明。

  此注解指示 Kotlin 编译器在生成的 Objective-C API 中将相应的函数或属性标记为 `swift_private`。此类声明会加上 `__` 前缀，从而对 Swift 代码隐藏。

  你仍可在 Swift 代码中使用这些声明来创建符合 Swift 习惯的 API，但 Xcode 的自动补全等功能不会提示这些声明。

  有关如何在 Swift 中改进 Objective-C 声明的详细信息，请参见 [Apple 官方文档](https://developer.apple.com/documentation/swift/improving-objective-c-api-declarations-for-swift)。

> 使用新注解需要[选择加入](opt-in-requirements.md)。
>
{style="note"}

Kotlin 团队非常感谢 [Rick Clephas](https://github.com/rickclephas) 实现了这些注解。

### CocoaPods Gradle 插件默认使用动态框架 {id=dynamic-frameworks-by-default-in-the-cocoapods-gradle-plugin}

从 Kotlin 1.8.0 开始，通过 CocoaPods Gradle 插件注册的 Kotlin 框架默认采用动态链接。此前的静态链接方式与 Kotlin Gradle 插件的行为不一致。

```kotlin
kotlin {
    cocoapods {
        framework {
            baseName = "MyFramework"
            isStatic = false // Now dynamic by default
        }
    }
}
```

如果现有项目使用静态链接，升级到 Kotlin 1.8.0（或显式更改链接方式）后，运行项目时可能会出错。要解决此问题，请关闭 Xcode 项目，在 Podfile 所在目录中运行 `pod install`。

详情请参见 [CocoaPods Gradle 插件 DSL 参考](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-dsl-reference.html)。

## Kotlin Multiplatform 的新 Android 源码集布局 {id=kotlin-multiplatform-a-new-android-source-set-layout}

Kotlin 1.8.0 引入了新的 Android 源码集布局，取代了原先容易引起多种混淆的目录命名方案。

以当前布局中创建的两个 `androidTest` 目录为例，一个用于 `KotlinSourceSets`，另一个用于 `AndroidSourceSets`。

* 两者含义不同。Kotlin 的 `androidTest` 属于 `unitTest` 类型，而 Android 的 `androidTest` 属于 `integrationTest` 类型。
* 这种命名使 `SourceDirectories` 布局令人困惑。`src/androidTest/kotlin` 中存放的是 `UnitTest`，而 `src/androidTest/java` 中存放的是 `InstrumentedTest`。
* `KotlinSourceSets` 和 `AndroidSourceSets` 对 Gradle 配置采用类似的命名方案，因此 Kotlin 和 Android 的 `androidTest` 源码集最终会得到同名的配置，即 `androidTestImplementation`、`androidTestApi`、`androidTestRuntimeOnly` 和 `androidTestCompileOnly`。

为了解决这些问题以及其他现有问题，我们引入了新的 Android 源码集布局。下面介绍两种布局的主要区别。

#### KotlinSourceSet 命名方案 {id=kotlinsourceset-naming-schema}

| 当前源码集布局 | 新源码集布局 |
|----------------------------------------|-------------------------------------|
| `targetName` + `AndroidSourceSet.name` | `targetName` + `AndroidVariantType` |

`{AndroidSourceSet.name}` 到 `{KotlinSourceSet.name}` 的映射如下。

| | 当前源码集布局 | 新源码集布局 |
|-------------|---------------------------|--------------------------------|
| main        | androidMain               | androidMain                    |
| test        | androidTest               | android<b>Unit</b>Test         |
| androidTest | android<b>Android</b>Test | android<b>Instrumented</b>Test |

#### 源码目录 {id=sourcedirectories}

| 当前源码集布局 | 新源码集布局 |
|---------------------------------------------------------|---------------------------------------------------------------------------|
| 布局会额外添加 `/kotlin` 源码目录 | `src/{AndroidSourceSet.name}/kotlin`, `src/{KotlinSourceSet.name}/kotlin` |

`{AndroidSourceSet.name}` 与所包含源码目录（`{SourceDirectories included}`）的对应关系如下。

| | 当前源码集布局 | 新源码集布局 |
|-------------|------------------------------------------------------------|------------------------------------------------------------------------------------------------|
| main        | src/androidMain/kotlin, src/main/kotlin, src/main/java     | src/androidMain/kotlin, src/main/kotlin, src/main/java                                         |
| test        | src/androidTest/kotlin, src/test/kotlin, src/test/java     | src/android<b>Unit</b>Test/kotlin, src/test/kotlin, src/test/java                              |
| androidTest | src/android<b>Android</b>Test/kotlin, src/androidTest/java | src/android<b>Instrumented</b>Test/kotlin, src/androidTest/java, <b>src/androidTest/kotlin</b> |

#### AndroidManifest.xml 文件的位置 {id=the-location-of-the-androidmanifestxml-file}

| 当前源码集布局 | 新源码集布局 |
|--------------------------------------------------------|-------------------------------------------------------|
| src/{<b>Android</b>SourceSet.name}/AndroidManifest.xml | src/{<b>Kotlin</b>SourceSet.name}/AndroidManifest.xml |

`{AndroidSourceSet.name}` 与清单文件位置（`{AndroidManifest.xml location}`）的对应关系如下。

| | 当前源码集布局 | 新源码集布局 |
|-------|-------------------------------|---------------------------------------------|
| main  | src/main/AndroidManifest.xml  | src/<b>android</b>Main/AndroidManifest.xml  |
| debug | src/debug/AndroidManifest.xml | src/<b>android</b>Debug/AndroidManifest.xml |

#### Android 测试与通用测试的关系 {id=the-relation-between-android-and-common-tests}

新的 Android 源码集布局改变了 Android 插桩测试（在新布局中改名为 `androidInstrumentedTest`）与通用测试的关系。

此前，`androidAndroidTest` 与 `commonTest` 之间默认存在 `dependsOn` 依赖关系，具体表现如下。

* 在 `androidAndroidTest` 中可以使用 `commonTest` 中的代码。
* `commonTest` 中的 `expect` 声明必须在 `androidAndroidTest` 中有对应的 `actual` 实现。
* `commonTest` 中声明的测试也会作为 Android 插桩测试运行。

新的 Android 源码集布局默认不再添加此 `dependsOn` 依赖关系。如果想沿用之前的行为，请在 `build.gradle.kts` 文件中手动声明此依赖关系。

```kotlin
kotlin {
    // ...
    sourceSets {
        val commonTest by getting
        val androidInstrumentedTest by getting {
            dependsOn(commonTest)
        }
    }
}
```

#### 支持 Android 产品变种 {id=support-for-android-flavors}

此前，对于采用 `debug`、`release` 构建类型或 `demo`、`full` 等自定义产品变种的 Android 源码集，Kotlin Gradle 插件会立即创建对应的 Kotlin 源码集。因此可以通过 `val androidDebug by getting { ... }` 等写法访问它们。

在新的 Android 源码集布局中，这些源码集在 `afterEvaluate` 阶段才会创建。因此，上述表达式将失效，导致出现 `org.gradle.api.UnknownDomainObjectException: KotlinSourceSet with name 'androidDebug' not found` 等错误。

要解决此问题，请在 `build.gradle.kts` 文件中使用新的 `invokeWhenCreated()` API。

```kotlin
kotlin {
    // ...
    sourceSets.invokeWhenCreated("androidFreeDebug") {
        // ...
    }
}
```

### 配置与设置 {id=configuration-and-setup}

新布局将在未来的版本中成为默认布局。现在即可通过以下 Gradle 选项启用。

```none
kotlin.mpp.androidSourceSetLayoutVersion=2
```

> 新布局要求 Android Gradle 插件版本为 7.0 或更高，Android Studio 从 2022.3 版开始支持此布局。
>
{style="note"}

我们不再建议使用原有的 Android 风格目录。Kotlin 1.8.0 开始逐步弃用当前布局，使用时会发出警告。可以通过以下 Gradle 属性抑制该警告。

```none
kotlin.mpp.androidSourceSetLayoutVersion1.nowarn=true
```

## Kotlin/JS

在 Kotlin 1.8.0 中，JS IR 编译器后端进入稳定阶段，与 JavaScript 相关的 Gradle 构建脚本也增加了新功能。
* [JS IR 编译器后端进入稳定阶段](#stable-js-ir-compiler-backend)
* [新增报告 yarn.lock 更新的设置](#new-settings-for-reporting-that-yarn-lock-has-been-updated)
* [通过 Gradle 属性添加浏览器测试目标](#add-test-targets-for-browsers-via-gradle-properties)
* [为项目添加 CSS 支持的新方式](#new-approach-to-adding-css-support-to-your-project)

### JS IR 编译器后端进入稳定阶段 {id=stable-js-ir-compiler-backend}

从此版本开始，[基于中间表示（IR）的 Kotlin/JS 编译器](js-ir-compiler.md)后端进入稳定阶段。统一三个后端的基础设施花了一些时间，现在它们都使用相同的 IR 来表示 Kotlin 代码。

随着 JS IR 编译器后端进入稳定阶段，旧版后端也随之弃用。

稳定版 JS IR 编译器默认启用增量编译。

如果仍在使用旧版编译器，请将项目切换到新后端。

### 新增报告 yarn.lock 更新的设置
{id=new-settings-for-reporting-that-yarn-lock-has-been-updated}

如果使用 `yarn` 包管理器，可以通过三个新增的 Gradle 专用设置获取 `yarn.lock` 文件更新通知。例如，若想在 CI 构建过程中 `yarn.lock` 被静默修改时收到通知，就可以使用这些设置。

这三个新的 Gradle 属性如下。

* `YarnLockMismatchReport` 指定如何报告 `yarn.lock` 文件的变化，可取以下值。
    * `FAIL` 使相应的 Gradle 任务失败。这是默认值。
    * `WARNING` 将变更信息写入警告日志。
    * `NONE` 禁用报告。
* `reportNewYarnLock` 显式报告新创建的 `yarn.lock` 文件。由于首次运行时通常会生成新的 `yarn.lock` 文件，此选项默认关闭。可以使用此选项确保该文件已提交到仓库。
* `yarnLockAutoReplace` 在每次运行 Gradle 任务时自动替换 `yarn.lock`。

要使用这些选项，请按以下方式更新构建脚本文件 `build.gradle.kts`。

```kotlin
import org.jetbrains.kotlin.gradle.targets.js.yarn.YarnLockMismatchReport
import org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension

rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin::class.java) {
    rootProject.the<YarnRootExtension>().yarnLockMismatchReport =
        YarnLockMismatchReport.WARNING // NONE | FAIL
    rootProject.the<YarnRootExtension>().reportNewYarnLock = false // true
    rootProject.the<YarnRootExtension>().yarnLockAutoReplace = false // true
}
```

### 通过 Gradle 属性添加浏览器测试目标 {id=add-test-targets-for-browsers-via-gradle-properties}

从 Kotlin 1.8.0 开始，可以直接在 Gradle 属性文件中为不同的浏览器设置测试目标。这样就不必在 `build.gradle.kts` 中列出所有目标，构建脚本也更精简。

可以使用此属性为所有模块定义浏览器列表，然后在个别模块的构建脚本中添加特定的浏览器。

例如，在 Gradle 属性文件中添加以下一行，即可在 Firefox 和 Safari 中运行所有模块的测试。

```none
kotlin.js.browser.karma.browsers=firefox,safari
```

在 GitHub 上查看[此属性的所有可用值](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-plugin/src/common/kotlin/org/jetbrains/kotlin/gradle/targets/js/testing/karma/KotlinKarma.kt#L106)。

Kotlin 团队非常感谢 [Martynas Petuška](https://github.com/mpetuska) 实现了此功能。

### 为项目添加 CSS 支持的新方式 {id=new-approach-to-adding-css-support-to-your-project}

此版本引入了为项目添加 CSS 支持的新方式。我们预计这项变更会影响许多项目，请记得按照下文说明更新 Gradle 构建脚本。

在 Kotlin 1.8.0 之前，使用 `cssSupport.enabled` 属性添加 CSS 支持。

```kotlin
browser {
    commonWebpackConfig {
        cssSupport.enabled = true
    }
}
```

现在应在 `cssSupport {}` 块中使用 `enabled.set()` 方法。

```kotlin
browser {
    commonWebpackConfig {
        cssSupport {
            enabled.set(true)
        }
    }
}
```

## Gradle

Kotlin 1.8.0 **全面支持** Gradle 7.2 和 7.3。你也可以使用更新的 Gradle 版本，直至最新版，但可能会遇到弃用警告，某些 Gradle 新功能也可能无法使用。

此版本带来了许多变更。
* [将 Kotlin 编译器选项公开为 Gradle 惰性属性](#exposing-kotlin-compiler-options-as-gradle-lazy-properties)
* [提高最低支持版本](#bumping-the-minimum-supported-versions)
* [可禁用 Kotlin 守护进程的回退策略](#ability-to-disable-the-kotlin-daemon-fallback-strategy)
* [在传递依赖中使用最新版 kotlin-stdlib](#usage-of-the-latest-kotlin-stdlib-version-in-transitive-dependencies)
* [强制检查相关 Kotlin 和 Java 编译任务的 JVM 目标是否一致](#obligatory-check-for-jvm-targets-of-related-kotlin-and-java-compile-tasks)
* [解析 Kotlin Gradle 插件的传递依赖](#resolution-of-kotlin-gradle-plugins-transitive-dependencies)
* [弃用和移除的功能](#deprecations-and-removals)

### 将 Kotlin 编译器选项公开为 Gradle 惰性属性 {id=exposing-kotlin-compiler-options-as-gradle-lazy-properties}

为了将可用的 Kotlin 编译器选项公开为 [Gradle 惰性属性](https://docs.gradle.org/current/userguide/lazy_configuration.html)，并将它们更好地集成到 Kotlin 任务中，我们做了许多改动。

* 编译任务新增了 `compilerOptions` 输入。它与现有的 `kotlinOptions` 类似，但使用 Gradle Properties API 中的 [`Property`](https://docs.gradle.org/current/javadoc/org/gradle/api/provider/Property.html) 作为返回类型。

  ```kotlin
  tasks.named("compileKotlin", org.jetbrains.kotlin.gradle.tasks.KotlinJvmCompile::class.java) {
      compilerOptions {
          useK2.set(true)
      }
  }
  ```

* Kotlin 工具任务 `KotlinJsDce` 和 `KotlinNativeLink` 新增了 `toolOptions` 输入，与现有的 `kotlinOptions` 输入类似。
* 新输入都带有 [Gradle 的 `@Nested` 注解](https://docs.gradle.org/current/javadoc/org/gradle/api/tasks/Nested.html)。输入中的每个属性也带有相应的 Gradle 注解，例如 [`@Input` 或 `@Internal`](https://docs.gradle.org/current/userguide/more_about_tasks.html#sec:up_to_date_checks)。
* Kotlin Gradle 插件 API 制品中新增了两个接口。
    * `org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask` 提供 `compilerOptions` 输入和 `compileOptions()` 方法。所有 Kotlin 编译任务都实现了此接口。
    * `org.jetbrains.kotlin.gradle.tasks.KotlinToolTask` 提供 `toolOptions` 输入和 `toolOptions()` 方法。所有 Kotlin 工具任务（`KotlinJsDce`、`KotlinNativeLink` 和 `KotlinNativeLinkArtifactTask`）都实现了此接口。
* `compilerOptions` 中的部分选项改用以下新类型来替代 `String` 类型。
    * [`JvmTarget`](https://github.com/JetBrains/kotlin/blob/1.8.0/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JvmTarget.kt)
    * [`KotlinVersion`](https://github.com/JetBrains/kotlin/blob/1.8.0/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/KotlinVersion.kt)（用于 `apiVersion` 和 `languageVersion` 输入）
    * [`JsMainFunctionExecutionMode`](https://github.com/JetBrains/kotlin/blob/1.8.0/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JsMainFunctionExecutionMode.kt)
    * [`JsModuleKind`](https://github.com/JetBrains/kotlin/blob/1.8.0/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JsModuleKind.kt)
    * [`JsSourceMapEmbedMode`](https://github.com/JetBrains/kotlin/blob/1.8.0/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JsSourceMapEmbedMode.kt)

  例如，可以使用 `compilerOptions.jvmTarget.set(JvmTarget.JVM_11)` 来替代 `kotlinOptions.jvmTarget = "11"`。

  `kotlinOptions` 的类型保持不变，内部会将其转换为 `compilerOptions` 的类型。
* Kotlin Gradle 插件 API 与之前的版本保持二进制兼容。不过，`kotlin-gradle-plugin` 制品中的某些变更会破坏源码兼容性和 ABI 兼容性。大部分变更是为一些内部类型添加泛型参数。其中一项重要变更是 `KotlinNativeLink` 任务不再继承 `AbstractKotlinNativeCompile` 任务。
* `KotlinJsCompilerOptions.outputFile` 及相关的 `KotlinJsOptions.outputFile` 选项已弃用。请改用 `Kotlin2JsCompile.outputFileProperty` 任务输入。

> Kotlin Gradle 插件仍会将 `KotlinJvmOptions` DSL 添加到 Android 扩展中。
>
> ```kotlin
> android { 
>     kotlinOptions {
>         jvmTarget = "11"
>     }
> }
> ```
>
> 在处理[此问题](https://youtrack.jetbrains.com/issue/KT-15370/Gradle-DSL-add-module-level-kotlin-options)时，我们会将 `compilerOptions` DSL 添加到模块级别，届时上述行为也会随之改变。
>
{style="note"}

#### 限制 {id=limitations}

> `kotlinOptions` 任务输入和 `kotlinOptions{...}` 任务 DSL 目前处于维护阶段，将在后续版本中弃用。今后我们只会改进 `compilerOptions` 和 `toolOptions`。
>
{style="warning"}

对 `kotlinOptions` 中任何 setter 或 getter 的调用都会委托给 `compilerOptions` 中的对应属性。这会带来以下限制。
* 任务执行阶段无法更改 `compilerOptions` 和 `kotlinOptions`（下文介绍了一种例外情况）。
* `freeCompilerArgs` 返回不可变的 `List<String>`，因此 `kotlinOptions.freeCompilerArgs.remove("something")` 等操作会失败。

有些插件会尝试在任务执行阶段修改 `freeCompilerArgs` 属性，包括 `kotlin-dsl` 和启用了 [Jetpack Compose](https://developer.android.com/jetpack/compose) 的 Android Gradle 插件（AGP）。为此，我们在 Kotlin 1.8.0 中提供了一种临时解决方案，允许任何构建脚本或插件在执行阶段修改 `kotlinOptions.freeCompilerArgs`，但会在构建日志中发出警告。要禁用此警告，请使用新的 Gradle 属性 `kotlin.options.suppressFreeCompilerArgsModificationWarning=true`。Gradle 将为 [`kotlin-dsl` 插件](https://github.com/gradle/gradle/issues/22091)和[启用了 Jetpack Compose 的 AGP](https://issuetracker.google.com/u/1/issues/247544167) 提供修复。

### 提高最低支持版本 {id=bumping-the-minimum-supported-versions}

从 Kotlin 1.8.0 开始，支持的最低 Gradle 版本为 6.8.3，最低 Android Gradle 插件版本为 4.1.3。

请参见文档中关于 [Kotlin Gradle 插件与各 Gradle 版本兼容性](gradle-configure-project.md#apply-the-plugin)的说明。

### 可禁用 Kotlin 守护进程的回退策略 {id=ability-to-disable-the-kotlin-daemon-fallback-strategy}

新增的 Gradle 属性 `kotlin.daemon.useFallbackStrategy` 默认为 `true`。将其设为 `false` 后，如果守护进程启动或通信出现问题，构建就会失败。Kotlin 编译任务也新增了 `useDaemonFallbackStrategy` 属性。如果同时设置了这两个属性，编译任务属性的优先级更高。如果内存不足以执行编译，日志中会显示相关消息。

Kotlin 编译器的回退策略是在 Kotlin 守护进程出现故障时，在该守护进程之外执行编译。如果启用了 Gradle 守护进程，编译器会采用“进程内”策略，否则采用“进程外”策略。详情请参见[编译器执行策略](compiler-execution-strategy.md)。请注意，静默回退到其他策略可能会消耗大量系统资源，也可能导致构建结果不确定。详情请参见[此 YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-48843/Add-ability-to-disable-Kotlin-daemon-fallback-strategy)。

### 在传递依赖中使用最新版 kotlin-stdlib {id=usage-of-the-latest-kotlin-stdlib-version-in-transitive-dependencies}

如果在依赖项中显式指定 Kotlin 1.8.0 或更高版本，例如 `implementation("org.jetbrains.kotlin:kotlin-stdlib:1.8.0")`，Kotlin Gradle 插件就会将传递依赖 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 也设为该版本。这样可以避免因标准库版本不同而出现重复的类（详见[将 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 合并到 `kotlin-stdlib`](#updated-jvm-compilation-target)）。可以通过 Gradle 属性 `kotlin.stdlib.jdk.variants.version.alignment` 禁用此行为。

```none
kotlin.stdlib.jdk.variants.version.alignment=false
```

如果遇到版本对齐问题，可以在构建脚本中声明对 `kotlin-bom` 的平台依赖，通过 Kotlin [BOM](https://docs.gradle.org/current/userguide/platforms.html#sub:bom_import) 对齐所有版本。

```kotlin
implementation(platform("org.jetbrains.kotlin:kotlin-bom:1.8.0"))
```

其他情况及建议的解决方案见[文档](gradle-configure-project.md#other-ways-to-align-versions)。

### 强制检查相关 Kotlin 和 Java 编译任务的 JVM 目标 {id=obligatory-check-for-jvm-targets-of-related-kotlin-and-java-compile-tasks}

> 即使 JVM 项目的源码全部使用 Kotlin 编写，完全没有使用 Java，本节也适用。
>
{style="note"}

[从此版本开始](https://youtrack.jetbrains.com/issue/KT-54993/Raise-kotlin.jvm.target.validation.mode-check-default-level-to-error-when-build-is-running-on-Gradle-8)，对于使用 Gradle 8.0 及更高版本的项目（Gradle 8.0 尚未发布），[`kotlin.jvm.target.validation.mode` 属性](gradle-configure-project.md#check-for-jvm-target-compatibility-of-related-compile-tasks)的默认值为 `error`。如果 JVM 目标不兼容，插件会使构建失败。

将默认值从 `warning` 改为 `error` 是为了顺利迁移到 Gradle 8.0。**建议将此属性设为 `error`**，然后[配置工具链](gradle-configure-project.md#gradle-java-toolchains-support)或手动对齐 JVM 版本。

了解[不检查目标兼容性可能导致的问题](gradle-configure-project.md#what-can-go-wrong-if-targets-are-incompatible)。

### 解析 Kotlin Gradle 插件的传递依赖 {id=resolution-of-kotlin-gradle-plugins-transitive-dependencies}

在 Kotlin 1.7.0 中，我们引入了对 [Gradle 插件变体](whatsnew17.md#support-for-gradle-plugin-variants)的支持。由于存在这些变体，构建类路径中可能同时包含多个版本的 [Kotlin Gradle 插件](https://plugins.gradle.org/u/kotlin)，它们又可能依赖同一依赖项（通常是 `kotlin-gradle-plugin-api`）的不同版本。这可能导致依赖解析问题。下面以 `kotlin-dsl` 插件为例，介绍一种临时解决方案。

Gradle 7.6 中的 `kotlin-dsl` 插件依赖 `org.jetbrains.kotlin.plugin.sam.with.receiver:1.7.10` 插件，后者又依赖 `kotlin-gradle-plugin-api:1.7.10`。如果添加 `org.jetbrains.kotlin.gradle.jvm:1.8.0` 插件，版本（`1.8.0` 和 `1.7.10`）以及变体属性 [`org.gradle.plugin.api-version`](https://docs.gradle.org/current/javadoc/org/gradle/api/attributes/plugin/GradlePluginApiVersion.html) 的值不匹配，传递依赖 `kotlin-gradle-plugin-api:1.7.10` 就可能导致依赖解析错误。可以暂时添加以下[约束](https://docs.gradle.org/current/userguide/dependency_constraints.html#sec:adding-constraints-transitive-deps)来对齐版本。在我们按计划实现 [Kotlin Gradle 插件库版本对齐平台](https://youtrack.jetbrains.com/issue/KT-54691/Kotlin-Gradle-Plugin-libraries-alignment-platform)之前，可能都需要使用这一临时方案。

```kotlin
dependencies {
    constraints {
        implementation("org.jetbrains.kotlin:kotlin-sam-with-receiver:1.8.0")
    }
}
```

此约束会强制构建类路径中的传递依赖使用 `org.jetbrains.kotlin:kotlin-sam-with-receiver:1.8.0`。可以在 [Gradle 问题跟踪系统](https://github.com/gradle/gradle/issues/22510#issuecomment-1292259298)中了解一个类似的案例。

### 弃用和移除的功能 {id=deprecations-and-removals}

Kotlin 1.8.0 继续推进以下属性和方法的弃用流程。

* 我们在 [Kotlin 1.7.0 发布说明](whatsnew17.md#changes-in-compile-tasks)中曾提到，`KotlinCompile` 任务仍保留已弃用的 Kotlin 属性 `classpath`，并计划在后续版本中移除它。现在，我们已将 `KotlinCompile` 任务的 `classpath` 属性的弃用级别改为 `error`。所有编译任务都通过 `libraries` 输入指定编译所需的库列表。
* 我们移除了用于通过 Gradle Workers API 运行 [kapt](kapt.md) 的 `kapt.use.worker.api` 属性。从 Kotlin 1.3.70 开始，[kapt 默认使用 Gradle 工作进程](kapt.md#run-kapt-tasks-in-parallel)，我们建议继续采用这种方式。
* 在 Kotlin 1.7.0 中，我们[宣布开始逐步弃用 `kotlin.compiler.execution.strategy` 属性](whatsnew17.md#deprecation-of-the-kotlin-compiler-execution-strategy-system-property)。在此版本中，我们移除了该属性。了解如何通过其他方式[指定 Kotlin 编译器执行策略](compiler-execution-strategy.md)。

## 标准库 {id=standard-library}

Kotlin 1.8.0 对标准库做了以下更新。
* 更新了 [JVM 编译目标](#updated-jvm-compilation-target)。
* 多项功能进入稳定阶段，包括 [Java 和 Kotlin 之间的时间单位转换](#timeunit-conversion-between-java-and-kotlin)、[`cbrt()`](#cbrt) 和 [Java `Optional` 扩展函数](#java-optionals-extension-functions)。
* 提供了[可比较和相减的 `TimeMark`](#comparable-and-subtractable-timemarks) 的预览版。
* 新增了 [`java.nio.file.Path` 的实验性扩展函数](#recursive-copying-or-deletion-of-directories)。
* [提升了 kotlin-reflect 的性能](#improved-kotlin-reflect-performance)。

### 更新 JVM 编译目标 {id=updated-jvm-compilation-target}

在 Kotlin 1.8.0 中，标准库（`kotlin-stdlib`、`kotlin-reflect` 和 `kotlin-script-*`）的 JVM 编译目标从 1.6 改为 1.8。

Kotlin 1.8.0 不再支持 JVM 目标 1.6 和 1.7。因此，`kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 这两个制品的内容已合并到 `kotlin-stdlib` 中，无需再在构建脚本中单独声明它们。

> 如果在构建脚本中显式声明了对 `kotlin-stdlib-jdk7` 和 `kotlin-stdlib-jdk8` 的依赖，应将它们替换为 `kotlin-stdlib`。
>
{style="note"}

请注意，混用不同版本的标准库制品可能导致类重复或缺失。为避免此类问题，可以借助 Kotlin Gradle 插件[对齐标准库版本](#usage-of-the-latest-kotlin-stdlib-version-in-transitive-dependencies)。

### cbrt()

用于计算 `double` 或 `float` 实数立方根的 `cbrt()` 函数现已进入稳定阶段。

```kotlin
import kotlin.math.*

fun main() {
    val num = 27
    val negNum = -num

    println("The cube root of ${num.toDouble()} is: " +
            cbrt(num.toDouble()))
    println("The cube root of ${negNum.toDouble()} is: " +
            cbrt(negNum.toDouble()))
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.8"}

### 在 Java 和 Kotlin 之间转换时间单位 {id=timeunit-conversion-between-java-and-kotlin}

`kotlin.time` 中的 `toTimeUnit()` 和 `toDurationUnit()` 函数现已进入稳定阶段。这两个函数在 Kotlin 1.6.0 中作为实验性功能引入，改善了 Kotlin 与 Java 的互操作性。现在可以轻松地在 Java 的 `java.util.concurrent.TimeUnit` 和 Kotlin 的 `kotlin.time.DurationUnit` 之间转换。这些函数仅支持 JVM。

```kotlin
import kotlin.time.*

// For use from Java
fun wait(timeout: Long, unit: TimeUnit) {
    val duration: Duration = timeout.toDuration(unit.toDurationUnit())
    ...
}
```

### 可比较和相减的时间标记 {id=comparable-and-subtractable-timemarks}

> `TimeMark` 的新功能处于[实验阶段](components-stability.md#stability-levels-explained)，使用前需要通过 `@OptIn(ExperimentalTime::class)` 或 `@ExperimentalTime` 选择加入。
>
{style="warning"}

在 Kotlin 1.8.0 之前，要计算多个时间标记（`TimeMark`）与**当前时刻**的时间差，只能对每个 `TimeMark` 分别调用 `elapsedNow()`。由于两次 `elapsedNow()` 调用无法在完全相同的时刻执行，计算结果很难直接比较。

为了解决这个问题，Kotlin 1.8.0 允许对来自同一时间源的时间标记（`TimeMark`）进行减法和比较操作。现在可以创建一个新的 `TimeMark` 实例来表示**当前时刻**，再用它分别减去其他时间标记（`TimeMark`）。这样，所有计算结果都以同一时刻为基准。

```kotlin
import kotlin.time.*
fun main() {
//sampleStart
    val timeSource = TimeSource.Monotonic
    val mark1 = timeSource.markNow()
    Thread.sleep(500) // Sleep 0.5 seconds
    val mark2 = timeSource.markNow()

    // Before 1.8.0
    repeat(4) { n ->
        val elapsed1 = mark1.elapsedNow()
        val elapsed2 = mark2.elapsedNow()

        // Difference between elapsed1 and elapsed2 can vary depending 
        // on how much time passes between the two elapsedNow() calls
        println("Measurement 1.${n + 1}: elapsed1=$elapsed1, " +
                "elapsed2=$elapsed2, diff=${elapsed1 - elapsed2}")
    }
    println()

    // Since 1.8.0
    repeat(4) { n ->
        val mark3 = timeSource.markNow()
        val elapsed1 = mark3 - mark1
        val elapsed2 = mark3 - mark2

        // Now the elapsed times are calculated relative to mark3, 
        // which is a fixed value
        println("Measurement 2.${n + 1}: elapsed1=$elapsed1, " +
                "elapsed2=$elapsed2, diff=${elapsed1 - elapsed2}")
    }
    // It's also possible to compare time marks with each other
    // This is true, as mark2 was captured later than mark1
    println(mark2 > mark1)
//sampleEnd
}

```
{kotlin-runnable="true" kotlin-min-compiler-version="1.8"}

计算动画时，常常需要比较代表不同帧的多个时间标记（`TimeMark`）或计算它们之间的时间差，此时这项新功能尤为实用。

### 递归复制或删除目录 {id=recursive-copying-or-deletion-of-directories}

> `java.nio.file.Path` 的这些新函数处于[实验阶段](components-stability.md#stability-levels-explained)。使用前需要通过 `@OptIn(kotlin.io.path.ExperimentalPathApi::class)` 或 `@kotlin.io.path.ExperimentalPathApi` 选择加入，也可以使用编译器选项 `-opt-in=kotlin.io.path.ExperimentalPathApi`。
>
{style="warning"}

我们为 `java.nio.file.Path` 引入了两个新的扩展函数 `copyToRecursively()` 和 `deleteRecursively()`，分别用于执行以下递归操作。

* 将目录及其内容复制到其他位置。
* 删除目录及其内容。

这两个函数在备份过程中非常实用。

#### 错误处理 {id=error-handling}

使用 `copyToRecursively()` 时，可以传入 `onError` Lambda 表达式，指定复制过程中发生异常时应如何处理。

```kotlin
sourceRoot.copyToRecursively(destinationRoot, followLinks = false,
    onError = { source, target, exception ->
        logger.logError(exception, "Failed to copy $source to $target")
        OnErrorResult.TERMINATE
    })
```
{validate="false"}

使用 `deleteRecursively()` 时，如果删除某个文件或文件夹时发生异常，就会跳过该文件或文件夹。删除操作结束后，`deleteRecursively()` 会抛出 `IOException`，其中包含操作期间发生的所有异常，这些异常均作为受抑制的异常附加到该异常上。

#### 覆盖文件 {id=file-overwrite}

如果 `copyToRecursively()` 发现目标目录中已经存在同名文件，就会抛出异常。要覆盖已有文件，请使用带 `overwrite` 参数的重载，并将其设为 `true`。

```kotlin
fun setUpEnvironment(projectDirectory: Path, fixtureName: String) {
    fixturesRoot.resolve(COMMON_FIXTURE_NAME)
        .copyToRecursively(projectDirectory, followLinks = false)
    fixturesRoot.resolve(fixtureName)
        .copyToRecursively(projectDirectory, followLinks = false,
            overwrite = true) // patches the common fixture
}
```
{validate="false"}

#### 自定义复制操作 {id=custom-copying-action}

要自定义复制逻辑，请使用带有额外参数 `copyAction` 的重载。例如，可以向 `copyAction` 传入执行所需操作的 Lambda 表达式。

```kotlin
sourceRoot.copyToRecursively(destinationRoot, followLinks = false) { source, target ->
    if (source.name.startsWith(".")) {
        CopyActionResult.SKIP_SUBTREE
    } else {
        source.copyToIgnoringExistingDirectory(target, followLinks = false)
        CopyActionResult.CONTINUE
    }
}
```
{validate="false"}

有关这些扩展函数的详细信息，请参见 [API 参考](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io.path/java.nio.file.-path/copy-to-recursively.html)。

### Java Optional 扩展函数 {id=java-optionals-extension-functions}

[Kotlin 1.7.0](whatsnew17.md#new-experimental-extension-functions-for-java-optionals) 引入的扩展函数现已进入稳定阶段。这些函数简化了 Java Optional 类的使用。可以在 JVM 上用它们对 `Optional` 对象进行解包和转换，使调用 Java API 的代码更加简洁。详情请参见 [Kotlin 1.7.0 新特性](whatsnew17.md#new-experimental-extension-functions-for-java-optionals)。

### 提升 kotlin-reflect 的性能 {id=improved-kotlin-reflect-performance}

由于 `kotlin-reflect` 的 JVM 编译目标已改为 1.8，我们将内部缓存机制迁移到了 Java 的 `ClassValue`。此前只缓存 `KClass`，现在还会缓存 `KType` 和 `KDeclarationContainer`。这些改动显著提升了调用 `typeOf()` 时的性能。

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下重要更新。

### 改版和新增的页面 {id=revamped-and-new-pages}

* [Gradle 概览](gradle.md)介绍如何使用 Gradle 构建系统配置和构建 Kotlin 项目，以及 Kotlin Gradle 插件中的可用编译器选项、编译和缓存机制。
* [Java 和 Kotlin 中的可空性](java-to-kotlin-nullability-guide.md)介绍 Java 和 Kotlin 在处理可能为 null 的变量时有何不同。
* [Lincheck 指南](lincheck-guide.md)介绍如何配置和使用 Lincheck 框架在 JVM 上测试并发算法。

### 新增和更新的教程 {id=new-and-updated-tutorials}

* [Gradle 和 Kotlin/JVM 入门](get-started-with-jvm-gradle-project.md)带你使用 IntelliJ IDEA 和 Gradle 创建控制台应用。
* [使用 Ktor 和 SQLDelight 创建多平台应用](https://kotlinlang.org/docs/multiplatform/multiplatform-ktor-sqldelight.html)带你使用 Kotlin Multiplatform Mobile 创建适用于 iOS 和 Android 的移动应用。
* [Kotlin Multiplatform 入门](https://kotlinlang.org/docs/multiplatform/multiplatform-create-first-app.html)介绍如何使用 Kotlin 进行跨平台移动开发，带你创建可在 Android 和 iOS 上运行的应用。

## 安装 Kotlin 1.8.0 {id=install-kotlin-180}

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 2021.3、2022.1 和 2022.2 会自动提示将 Kotlin 插件更新到 1.8.0。IntelliJ IDEA 2022.3 将在接下来的一次小版本更新中随附 Kotlin 插件 1.8.0。

> 要在 IntelliJ IDEA 2022.3 中将现有项目迁移到 Kotlin 1.8.0，请将 Kotlin 版本改为 `1.8.0`，然后重新导入 Gradle 或 Maven 项目。
>
{style="note"}

对于 Android Studio Electric Eel (221) 和 Flamingo (222)，Kotlin 插件 1.8.0 将随 Android Studio 后续更新提供。可在 [GitHub 发布页面](https://github.com/JetBrains/kotlin/releases/tag/v1.8.0)下载新版命令行编译器。

## Kotlin 1.8.0 兼容性指南 {id=compatibility-guide-for-kotlin-180}

Kotlin 1.8.0 是功能版本，因此可能引入与早期语言版本所写代码不兼容的变更。完整的变更列表见 [Kotlin 1.8.0 兼容性指南](compatibility-guide-18.md)。
