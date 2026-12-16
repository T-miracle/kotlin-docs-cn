[//]: # (title: 构建最终的原生二进制文件)

默认情况下，Kotlin/Native 目标会编译成 `*.klib` 库构件。Kotlin/Native 自身可以将其用作依赖项，但它无法直接执行，也不能用作原生库。

要声明可执行文件或共享库等原生构件，请使用原生目标的 `binaries` 属性。这个集合表示除默认的 `*.klib` 构件外，还要为该目标构建的原生二进制文件，并提供了声明和配置这些文件的方法。

> 默认情况下，`kotlin-multiplatform` 插件不生成任何用于生产环境的二进制文件。唯一可用的二进制文件是调试版测试可执行文件，用于运行 `test` 编译单元中的单元测试。
>
{style="note"}

Kotlin/Native 编译器生成的二进制文件可能包含第三方代码、数据或衍生作品。因此，如果你分发经过 Kotlin/Native 编译的二进制文件，就必须确保在分发包中包含必要的[许可文件](https://kotlinlang.org/docs/native-binary-licenses.html)。

## 声明二进制文件 {id="declare-binaries"}

使用以下工厂方法来声明 `binaries` 集合中的元素。

| 工厂方法 | 二进制文件类型 | 适用范围 |
|----------------|-----------------------|--------------------------------------------|
| `executable`   | 生产用可执行文件 | 所有原生目标 |
| `test`         | 测试可执行文件       | 所有原生目标                         |
| `sharedLib`    | 共享原生库 | 所有原生目标                         |
| `staticLib`    | 原生静态库 | 所有原生目标                         |
| `framework`    | Objective-C 框架 | 仅适用于 macOS、iOS、watchOS 和 tvOS 目标平台。 |

最简单的调用形式无需任何额外参数，会为每种构建类型生成一个二进制文件。目前有两种构建类型：

* `DEBUG` 生成未经优化的二进制文件，其中包含有助于使用[调试工具](https://kotlinlang.org/docs/native-debugging.html)的额外元数据。
* `RELEASE` 生成经过优化并去除了调试信息的二进制文件。

以下代码片段会生成两个可执行文件，分别为调试版和发布版：

```kotlin
kotlin {
    linuxX64 { // Define your target instead.
        binaries {
            executable {
                // Binary configuration.
            }
        }
    }
}
```

如果无需[额外配置](multiplatform-dsl-reference.md#native-targets)，可以省略 Lambda 表达式：

```kotlin
binaries {
    executable()
}
```

你可以指定为哪些构建类型生成二进制文件。在下面的例子中，只生成了 `debug` 可执行文件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
binaries {
    executable(listOf(DEBUG)) {
        // Binary configuration.
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
binaries {
    executable([DEBUG]) {
        // Binary configuration.
    }
}
```

</tab>
</tabs>

你也可以使用自定义名称来命名二进制文件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
binaries {
    executable("foo", listOf(DEBUG)) {
        // Binary configuration.
    }

    // It's possible to drop the list of build types
    // (in this case, all the available build types will be used).
    executable("bar") {
        // Binary configuration.
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
binaries {
    executable('foo', [DEBUG]) {
        // Binary configuration.
    }

    // It's possible to drop the list of build types
    // (in this case, all the available build types will be used).
    executable('bar') {
        // Binary configuration.
    }
}
```

</tab>
</tabs>

第一个参数用于指定一个名称前缀，这个前缀将是该二进制文件的默认名称。例如，在 Windows 系统中，代码会生成名为 `foo.exe` 和 `bar.exe` 的文件。你也可以利用这个名称前缀来[在构建脚本中访问该二进制文件](#access-binaries)。

## 访问二进制文件 {id="access-binaries"}

你可以访问二进制文件，以便[进行配置](multiplatform-dsl-reference.md#native-targets)或获取其属性（例如输出文件路径）。

每个二进制文件都有唯一名称，可以按此名称获取。名称由可选的名称前缀、构建类型和二进制文件类型组成，格式为 `<optional-name-prefix><build-type><binary-kind>`，例如 `releaseFramework` 或 `testDebugExecutable`。

> 静态库和共享库分别以“static”和“shared”作为后缀，例如 `fooDebugStatic` 或 `barReleaseShared`。
>
{style="note"}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// Fails if there is no such binary.
binaries["fooDebugExecutable"]
binaries.getByName("fooDebugExecutable")

// Returns null if there is no such binary.
binaries.findByName("fooDebugExecutable")
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// Fails if there is no such binary.
binaries['fooDebugExecutable']
binaries.fooDebugExecutable
binaries.getByName('fooDebugExecutable')

// Returns null if there is no such binary.
binaries.findByName('fooDebugExecutable')
```

</tab>
</tabs>

也可以使用特定类型的获取方法，按名称前缀和构建类型访问二进制文件。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// Fails if there is no such binary.
binaries.getExecutable("foo", DEBUG)
binaries.getExecutable(DEBUG)          // Skip the first argument if the name prefix isn't set.
binaries.getExecutable("bar", "DEBUG") // You also can use a string for build type.

// Similar getters are available for other binary kinds:
// getFramework, getStaticLib and getSharedLib.

// Returns null if there is no such binary.
binaries.findExecutable("foo", DEBUG)

// Similar getters are available for other binary kinds:
// findFramework, findStaticLib and findSharedLib.
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// Fails if there is no such binary.
binaries.getExecutable('foo', DEBUG)
binaries.getExecutable(DEBUG)          // Skip the first argument if the name prefix isn't set.
binaries.getExecutable('bar', 'DEBUG') // You also can use a string for build type.

// Similar getters are available for other binary kinds:
// getFramework, getStaticLib and getSharedLib.

// Returns null if there is no such binary.
binaries.findExecutable('foo', DEBUG)

// Similar getters are available for other binary kinds:
// findFramework, findStaticLib and findSharedLib.
```

</tab>
</tabs>

## 将依赖项导出到二进制文件 {id="export-dependencies-to-binaries"}

构建 Objective-C 框架或原生库（共享库或静态库）时，除了当前项目中的类，你可能还需要包含依赖项中的类。使用 `export` 方法指定生成的二进制文件应包含哪些依赖项。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        macosMain.dependencies {
            // Will be exported.
            api(project(":dependency"))
            api("org.example:exported-library:1.0")
            // Will not be exported.
            api("org.example:not-exported-library:1.0")
        }
    }
    macosArm64("macos").binaries {
        framework {
            export(project(":dependency"))
            export("org.example:exported-library:1.0")
        }
        sharedLib {
            // It's possible to export different sets of dependencies to different binaries.
            export(project(':dependency'))
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    //...
    sourceSets {
        macosMain.dependencies {
            // Will be exported.
            api project(':dependency')
            api 'org.example:exported-library:1.0'
            // Will not be exported.
            api 'org.example:not-exported-library:1.0'
        }
    }
    macosArm64("macos").binaries {
        framework {
            export project(':dependency')
            export 'org.example:exported-library:1.0'
        }
        sharedLib {
            // It's possible to export different sets of dependencies to different binaries.
            export project(':dependency')
        }
    }
}
```

</tab>
</tabs>

例如，你使用 Kotlin 实现了多个模块，希望在 Swift 中访问这些模块。由于在同一个 Swift 应用中使用多个 Kotlin/Native 框架存在一些限制，可以创建一个聚合框架，将所有模块都导出到其中。

> 只能导出相应源码集的 [`api` 依赖项](https://kotlinlang.org/docs/gradle-configure-project.html#dependency-types)。
>
{style="note"}

导出依赖项时，该依赖项的全部 API 都会成为框架 API 的一部分。即使你只使用了其中少量代码，编译器也会将整个依赖项的代码添加到框架中。这会禁用对该依赖项的死代码消除，在一定程度上也会影响它所依赖的其他库。

默认情况下，导出不具有传递性。例如，导出的库 `foo` 依赖库 `bar`，最终框架只会添加 `foo` 中的方法。

你可以使用 `transitiveExport` 选项来改变这种行为。如果将该选项设置为 `true`，那么库 `bar` 中的声明也会被导出。

> 不建议使用 `transitiveExport`。它会将导出模块的所有传递依赖项添加到框架中，可能延长编译时间并增大二进制文件。
>
> 通常无需将所有依赖项都添加到框架 API 中。建议只对需要从 Swift 或 Objective-C 代码直接访问的依赖项显式使用 `export`。
>
{style="warning"}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
binaries {
    framework {
        export(project(":dependency"))
        // Export transitively.
        transitiveExport = true
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
binaries {
    framework {
        export project(':dependency')
        // Export transitively.
        transitiveExport = true
    }
}
```

</tab>
</tabs>

## 构建通用框架 {id="build-universal-frameworks"}

默认情况下，Kotlin/Native 生成的 Objective-C 框架只支持一个平台。你可以使用 [`lipo` 工具](https://llvm.org/docs/CommandGuide/llvm-lipo.html)将多个框架合并为一个通用（fat）二进制文件。例如，合并 32 位和 64 位 iOS 框架后，得到的通用框架可以同时用于 32 位和 64 位设备。

> 通用框架的基名必须与原框架相同，否则会报错。
>
{style="warning"}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.tasks.FatFrameworkTask

kotlin {
    // Create and configure the targets.
    val watchossimulator64 = watchosSimulatorArm64("watchossimulator64")
    val watchos64 = watchosArm64("watchos64")
    configure(listOf(watchossimulator64, watchos64)) {
        binaries.framework {
            baseName = "MyFramework"
        }
    }
    // Create a task to build a fat framework.
    tasks.register<FatFrameworkTask>("debugFatFramework") {
        // The fat framework must have the same base name as the initial frameworks.
        baseName = "MyFramework"
        // The default destination directory is "<build directory>/fat-framework".
        destinationDirProperty.set(layout.buildDirectory.dir("fat-framework/debug"))
        // Specify the frameworks to be merged.
        from(
            watchossimulator64.binaries.getFramework("DEBUG"),
            watchos64.binaries.getFramework("DEBUG")
        )
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.tasks.FatFrameworkTask

kotlin {
    // Create and configure the targets.
    targets {
        watchosSimulatorArm64("watchossimulator64")
        watchosArm64("watchos64")
        configure([watchossimulator64, watchos64]) {
            binaries.framework {
                baseName = "MyFramework"
            }
        }
    }
    // Create a task building a fat framework.
    tasks.register("debugFatFramework", FatFrameworkTask) {
        // The fat framework must have the same base name as the initial frameworks.
        baseName = "MyFramework"
        // The default destination directory is "<build directory>/fat-framework".
        destinationDirProperty.set(layout.buildDirectory.dir("fat-framework/debug"))
        // Specify the frameworks to be merged.
        from(
            targets.watchossimulator64.binaries.getFramework("DEBUG"),
            targets.watchos64.binaries.getFramework("DEBUG")
        )
    }
}
```

</tab>
</tabs>

## 构建 XCFramework {id="build-xcframeworks"}

所有 Kotlin Multiplatform 项目都可以生成 XCFramework，将面向所有目标平台和架构的代码整合到一个包中。与[通用框架](#build-universal-frameworks)相比，使用 XCFramework 时无需在将应用发布到 App Store 之前移除多余的架构。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.plugin.mpp.apple.XCFramework

plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
}

kotlin {
    val xcf = XCFramework()
    val iosTargets = listOf(iosArm64(), iosSimulatorArm64())
    
    iosTargets.forEach {
        it.binaries.framework {
            baseName = "shared"
            xcf.add(this)
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.plugin.mpp.apple.XCFrameworkConfig

plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
}

kotlin {
    def xcf = new XCFrameworkConfig(project)
    def iosTargets = [iosArm64(), iosSimulatorArm64()]
    
    iosTargets.forEach {
        it.binaries.framework {
            baseName = 'shared'
            xcf.add(it)
        }
    }
}
```

</tab>
</tabs>

声明 XCFramework 后，Kotlin Gradle 插件会注册以下 Gradle 任务：

* `assembleXCFramework`
* `assemble<Framework name>DebugXCFramework`
* `assemble<Framework name>ReleaseXCFramework`

<anchor name="build-frameworks"/>

如果项目使用了 [CocoaPods 集成](multiplatform-cocoapods-overview.md)，可以通过 Kotlin CocoaPods Gradle 插件为所有已注册的目标构建 XCFramework 并生成相应的 podspec 文件。插件提供以下任务：

* `podPublishReleaseXCFramework` 生成发布版 XCFramework 和相应的 podspec 文件。
* `podPublishDebugXCFramework` 生成调试版 XCFramework 和相应的 podspec 文件。
* `podPublishXCFramework` 同时生成调试版和发布版 XCFramework，以及相应的 podspec 文件。

这样，你就可以通过 CocoaPods 独立于移动应用分发项目的共享部分。还可以借助 XCFramework 将共享部分发布到私有或公开的 podspec 仓库。

> 如果多个 Kotlin 框架是针对不同 Kotlin 版本构建的，不建议将它们发布到公共仓库，以免在使用者的项目中引发冲突。
>
{style="warning"}

## 自定义 Info.plist 文件 {id="customize-the-info-plist-file"}

在生成某个框架时，Kotlin/Native 编译器会生成一个名为 `Info.plist` 的信息属性列表文件。你可以通过相应的二进制选项来自定义这些属性的值：

| 属性 | 二进制文件选项 |
|------------------------------|----------------------------|
| `CFBundleIdentifier`         | `bundleId`                 |
| `CFBundleShortVersionString` | `bundleShortVersionString` |
| `CFBundleVersion`            | `bundleVersion`            |

要启用该功能，可以传递 `-Xbinary=$option=$value` 这一编译器参数，或者为特定的框架设置 `binaryOption("option", "value")` 这一 Gradle DSL 配置项：

```kotlin
binaries {
    framework {
        binaryOption("bundleId", "com.example.app")
        binaryOption("bundleVersion", "2")
    }
}
```
