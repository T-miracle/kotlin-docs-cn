[//]: # (title: Kotlin 1.9.0 新特性)

<web-summary>阅读 Kotlin 1.9.0 发布说明，了解语言新特性、Kotlin Multiplatform、JVM、Native、JS 和 Wasm 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2023 年 7 月 6 日](releases.md#release-history)_

Kotlin 1.9.0 已发布，面向 JVM 的 K2 编译器进入 **Beta** 阶段。主要亮点还包括：

* [新版 Kotlin K2 编译器的改进](#new-kotlin-k2-compiler-updates)
* [枚举类 values 函数的替代方案进入稳定阶段](#stable-replacement-of-the-enum-class-values-function)
* [左闭右开区间运算符 `..<` 进入稳定阶段](#stable-operator-for-open-ended-ranges)
* [新增按名称获取正则表达式捕获组的通用函数](#new-common-function-to-get-regex-capture-group-by-name)
* [新增创建父目录的路径工具函数](#new-path-utility-to-create-parent-directories)
* [预览 Kotlin Multiplatform 中的 Gradle 配置缓存](#preview-of-the-gradle-configuration-cache)
* [Kotlin Multiplatform 对 Android 目标的支持变化](#changes-to-android-target-support)
* [预览 Kotlin/Native 自定义内存分配器](#preview-of-custom-memory-allocator)
* [Kotlin/Native 库链接](#library-linkage-in-kotlin-native)
* [Kotlin/Wasm 体积优化](#size-related-optimizations)

也可以通过以下视频快速了解这些更新：

<video src="https://www.youtube.com/v/fvwTZc-dxsM" title="Kotlin 1.9.0 新特性"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

以下 IDE 可使用支持 Kotlin 1.9.0 的插件：

| IDE | 支持的版本 |
|--|--|
| IntelliJ IDEA | 2022.3.x, 2023.1.x |
| Android Studio | Giraffe (223), Hedgehog (231)* |

*Android Studio Giraffe（223）和 Hedgehog（231）的后续版本将内置 Kotlin 1.9.0 插件。

即将发布的 IntelliJ IDEA 2023.2 也将内置 Kotlin 1.9.0 插件。

> 要下载 Kotlin 构件和依赖项，请[配置 Gradle](#configure-gradle-settings) 以使用 Maven Central 仓库。
>
{style="warning"}

## 新版 Kotlin K2 编译器的改进 {id=new-kotlin-k2-compiler-updates}

JetBrains 的 Kotlin 团队持续提升 K2 编译器的稳定性，并在 1.9.0 版中取得新进展。
面向 JVM 的 K2 编译器已进入 **Beta** 阶段。

现在也初步支持 Kotlin/Native 和多平台项目。

### kapt 编译器插件与 K2 编译器的兼容性 {id=compatibility-of-the-kapt-compiler-plugin-with-the-k2-compiler}

你可以在项目中同时使用 [kapt 插件](kapt.md)和 K2 编译器，但有一些限制。
即使将 `languageVersion` 设为 `2.0`，kapt 编译器插件仍会使用旧版编译器。

在 `languageVersion` 为 `2.0` 的项目中运行 kapt 编译器插件时，kapt 会自动切换到 `1.9` 并停用部分版本兼容性检查。这相当于添加以下命令行参数：
* `-Xskip-metadata-version-check`
* `-Xskip-prerelease-check`
* `-Xallow-unstable-dependencies`

只有 kapt 任务会停用这些检查。其他编译任务仍使用新版 K2 编译器。

如果同时使用 kapt 和 K2 编译器时遇到问题，请在[问题跟踪系统](http://kotl.in/issue)中报告。

### 在项目中试用 K2 编译器 {id=try-the-k2-compiler-in-your-project}

从 1.9.0 到 Kotlin 2.0 正式发布前，只需将 Gradle 属性 `kotlin.experimental.tryK2=true`
添加到 `gradle.properties` 文件即可试用 K2 编译器。也可以执行以下命令：

```shell
./gradlew assemble -Pkotlin.experimental.tryK2=true
```

这个 Gradle 属性会自动将语言版本设为 2.0，并在构建报告中列出使用 K2 编译器和当前编译器编译的 Kotlin 任务数量，方便比较：

```none
##### 'kotlin.experimental.tryK2' results (Kotlin/Native not checked) #####
:lib:compileKotlin: 2.0 language version
:app:compileKotlin: 2.0 language version
##### 100% (2/2) tasks have been compiled with Kotlin 2.0 #####
```

### Gradle 构建报告 {id=gradle-build-reports}

[Gradle 构建报告](gradle-compilation-and-caches.md#build-reports)现在会显示编译代码时使用的是当前编译器还是 K2 编译器。在 Kotlin 1.9.0 中，你可以通过 [Gradle 构建扫描](https://scans.gradle.com/)查看这些信息：

![Gradle 构建扫描：K1](gradle-build-scan-k1.png){width=700}

![Gradle 构建扫描：K2](gradle-build-scan-k2.png){width=700}

还可以直接在构建报告中查看项目所用的 Kotlin 版本：

```none
Task info:
  Kotlin language version: 1.9
```

> 使用 Gradle 8.0 时，构建报告可能会出现问题，尤其是在启用了 Gradle 配置缓存的情况下。这是一个已知问题，已在 Gradle 8.1 及更高版本中修复。
>
{style="note"}

### K2 编译器目前的限制 {id=current-k2-compiler-limitations}

在 Gradle 项目中启用 K2 仍有一些限制。如果项目使用的 Gradle 版本低于 8.3，以下操作可能受到影响：

* 编译 `buildSrc` 中的源码。
* 编译包含的构建中的 Gradle 插件。
* 编译用于 Gradle 版本低于 8.3 的项目的其他 Gradle 插件。
* 构建 Gradle 插件的依赖项。

如果遇到上述问题，可以采取以下措施：

* 为 `buildSrc`、所有 Gradle 插件及其依赖项设置语言版本：

```kotlin
kotlin {
    compilerOptions {
        languageVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9)
        apiVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_1_9)
    }
}
```

* Gradle 8.3 发布后，将项目的 Gradle 版本升级到 8.3。

### 反馈新版 K2 编译器的使用体验 {id=leave-your-feedback-on-the-new-k2-compiler}

欢迎提供反馈！

* 在 Kotlin Slack 中直接向 K2 开发者反馈。先[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，
  然后加入 [#k2-early-adopters](https://kotlinlang.slack.com/archives/C03PK0PE257) 频道。
* 在[问题跟踪系统](https://kotl.in/issue)中报告使用新版 K2 编译器遇到的问题。
* [启用 **Send usage statistics** 选项](https://www.jetbrains.com/help/idea/settings-usage-statistics.html)，
  允许 JetBrains 收集匿名的 K2 使用数据。

## 语言 {id=language}

Kotlin 1.9.0 将此前引入的以下语言特性提升至稳定阶段：
* [枚举类 values 函数的替代方案](#stable-replacement-of-the-enum-class-values-function)
* [与数据类保持对称的数据对象](#stable-data-objects-for-symmetry-with-data-classes)
* [在内联值类中支持带函数体的次构造函数](#support-for-secondary-constructors-with-bodies-in-inline-value-classes)

### 枚举类 values 函数的替代方案进入稳定阶段 {id=stable-replacement-of-the-enum-class-values-function}

Kotlin 1.8.20 为枚举类引入了实验性的 `entries` 属性。它是合成函数 `values()` 的现代替代方案，性能更好。从 1.9.0 起，`entries` 属性已稳定。

> `values()` 函数仍然受支持，但建议改用 `entries` 属性。
>
{style="tip"}

```kotlin
enum class Color(val colorName: String, val rgb: String) {
    RED("Red", "#FF0000"),
    ORANGE("Orange", "#FF7F00"),
    YELLOW("Yellow", "#FFFF00")
}

fun findByRgb(rgb: String): Color? = Color.entries.find { it.rgb == rgb }
```
{validate="false"}

有关枚举类 `entries` 属性的更多信息，请参阅 [Kotlin 1.8.20 新特性](whatsnew1820.md#a-modern-and-performant-replacement-of-the-enum-class-values-function)。

### 与数据类保持对称的数据对象进入稳定阶段 {id=stable-data-objects-for-symmetry-with-data-classes}

[Kotlin 1.8.20](whatsnew1820.md#preview-of-data-objects-for-symmetry-with-data-classes) 引入的数据对象声明现已稳定。为与数据类保持对称而添加的 `toString()`、`equals()` 和 `hashCode()` 函数也已稳定。

这项特性尤其适合 `sealed` 层次结构（如密封类或密封接口的层次结构），因为 `data object` 声明很方便与 `data class` 声明配合使用。下例中，将 `EndOfFile` 声明为 `data object` 而非常规 `object` 后，编译器就会自动生成 `toString()` 函数，无需手动重写。这样就与相关数据类的定义保持了对称。

```kotlin
sealed interface ReadResult
data class Number(val number: Int) : ReadResult
data class Text(val text: String) : ReadResult
data object EndOfFile : ReadResult

fun main() {
    println(Number(7)) // Number(number=7)
    println(EndOfFile) // EndOfFile
}
```
{validate="false"}

详情请参阅 [Kotlin 1.8.20 新特性](whatsnew1820.md#preview-of-data-objects-for-symmetry-with-data-classes)。

### 在内联值类中支持带函数体的次构造函数 {id=support-for-secondary-constructors-with-bodies-in-inline-value-classes}

从 Kotlin 1.9.0 起，[内联值类](inline-classes.md)默认支持带函数体的次构造函数：

```kotlin
@JvmInline
value class Person(private val fullName: String) {
    // Allowed since Kotlin 1.4.30:
    init {
        check(fullName.isNotBlank()) {
            "Full name shouldn't be empty"
        }
    }
    // Allowed by default since Kotlin 1.9.0:
    constructor(name: String, lastName: String) : this("$name $lastName") {
        check(lastName.isNotBlank()) {
            "Last name shouldn't be empty"
        }
    }
}
```
{validate="false"}

以前，Kotlin 在内联类中只允许使用公开的主构造函数。因此，你无法封装底层值，也无法创建表示受约束值的内联类。

随着 Kotlin 的发展，这些问题已陆续解决。Kotlin 1.4.30 解除了对 `init` 块的限制，Kotlin 1.8.20 提供了带函数体的次构造函数预览版，现在默认就能使用。有关 Kotlin 内联类的演进过程，请参阅[这份 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/inline-classes.md)。

## Kotlin/JVM

从 1.9.0 起，编译器可以生成字节码版本与 JVM 20 对应的类。此外，我们继续推进 `JvmDefault` 注解和旧版 `-Xjvm-default` 模式的弃用工作。

### 弃用 JvmDefault 注解和旧版 -Xjvm-default 模式 {id=deprecation-of-jvmdefault-annotation-and-legacy-xjvm-default-modes}

从 Kotlin 1.5 起，`JvmDefault` 注解已弃用，推荐改用 `-Xjvm-default` 的较新模式 `all` 和 `all-compatibility`。配合 Kotlin 1.4 引入的 `JvmDefaultWithoutCompatibility` 和 Kotlin 1.6 引入的 `JvmDefaultWithCompatibility`，这些模式可以全面控制 `DefaultImpls` 类的生成方式，确保与旧版 Kotlin 代码兼容。

因此，`JvmDefault` 注解在 Kotlin 1.9.0 中已失去作用，弃用级别已提升为错误。未来 Kotlin 会彻底移除该注解。

## Kotlin/Native

除其他改进外，本次发布还进一步完善了 [Kotlin/Native 内存管理器](native-memory-manager.md)，有望提升其健壮性和性能：

* [预览自定义内存分配器](#preview-of-custom-memory-allocator)
* [在主线程调用 Objective-C 或 Swift 对象的释放钩子](#objective-c-or-swift-object-deallocation-hook-on-the-main-thread)
* [在 Kotlin/Native 中访问常量值时不再初始化对象](#no-object-initialization-when-accessing-constant-values-in-kotlin-native)
* [为 iOS 模拟器测试配置独立运行模式](#ability-to-configure-standalone-mode-for-ios-simulator-tests-in-kotlin-native)
* [Kotlin/Native 库链接](#library-linkage-in-kotlin-native)

### 预览自定义内存分配器 {id=preview-of-custom-memory-allocator}

Kotlin 1.9.0 引入了自定义内存分配器的预览版。新的分配机制提高了 [Kotlin/Native 内存管理器](native-memory-manager.md)的运行时性能。

Kotlin/Native 原有的对象分配机制使用通用分配器，缺少高效回收垃圾所需的功能。为弥补这一点，每个线程都用本地链表记录已分配的所有对象，垃圾回收器（GC）再将这些链表合并为一条链表，供清扫阶段遍历。这种方式存在几个性能问题：

* 清扫顺序不符合内存局部性原则，往往需要分散访问内存，可能影响性能。
* 链表需要为每个对象分配额外内存，处理大量小对象时内存开销尤其明显。
* 将所有已分配的对象放入同一条链表不利于并行清扫。当应用线程分配对象的速度超过 GC 线程回收对象的速度时，可能导致内存占用过高。

为解决这些问题，Kotlin 1.9.0 提供了自定义分配器预览版。它将系统内存划分为页，每一页都可以独立地按顺序清扫。每次分配得到页内的一个内存块，页会记录块大小。不同类型的页针对不同的分配大小进行了优化。内存块连续排列，便于高效遍历所有已分配的块。

线程分配内存时，会根据所需大小查找合适的页。每个线程为不同的大小类别维护一组页。通常，相应类别的当前页就能满足分配请求。否则，线程会向共享分配空间请求另一页。这一页可能已就绪，可能需要先清扫，也可能需要新建。

新分配器允许多个独立的分配空间同时存在，便于 Kotlin 团队尝试不同的页布局，进一步提升性能。

有关新分配器的设计，请参阅 [README](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/runtime/src/alloc/custom/README.md)。

#### 如何启用 {id=how-to-enable}

添加 `-Xallocator=custom` 编译器选项：

```kotlin
kotlin {
    macosX64("native") {
        binaries.executable()

        compilations.configureEach {
            compilerOptions.configure {
                freeCompilerArgs.add("-Xallocator=custom")
            }
        }
    }
}
```
{validate="false"}

#### 提供反馈 {id=leave-feedback}

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-55364/Implement-custom-allocator-for-Kotlin-Native) 上提供反馈，帮助我们改进自定义分配器。

### 在主线程调用 Objective-C 或 Swift 对象的释放钩子 {id=objective-c-or-swift-object-deallocation-hook-on-the-main-thread}

从 Kotlin 1.9.0 起，如果在主线程上将 Objective-C 或 Swift 对象传给 Kotlin，其释放钩子也会在主线程上调用。此前，[Kotlin/Native 内存管理器](native-memory-manager.md)处理 Objective-C 对象引用的方式可能导致内存泄漏。新行为有望提高内存管理器的健壮性。

当 Kotlin 代码引用 Objective-C 对象（例如将其作为实参传入、从函数返回或从集合中取出）时，Kotlin 会创建自己的对象，用来持有
该 Objective-C 对象的引用。释放 Kotlin 对象时，Kotlin/Native 运行时会调用 `objc_release` 函数释放这个引用。

以前，Kotlin/Native 内存管理器在专用 GC 线程上执行 `objc_release`。如果这是最后一个引用，对象就会被释放。如果 Objective-C 对象定义了自定义释放钩子（例如 Objective-C 的 `dealloc` 方法或 Swift 的 `deinit` 块），并且这些钩子要求在特定线程上调用，就可能出现问题。

主线程上的对象通常要求在主线程上调用释放钩子，因此 Kotlin/Native 运行时现在也会在主线程上调用 `objc_release`。这一行为适用于在主线程上将 Objective-C 对象传给
Kotlin 并创建对应 Kotlin 对象的情况。前提是主调度队列正在处理任务，常规 UI 应用通常满足这一条件。若主队列未运行，或在其他线程上将对象传给
Kotlin，则 `objc_release` 仍在专用 GC 线程上调用。

#### 如何停用 {id=how-to-opt-out}

如果遇到问题，可在 `gradle.properties` 文件中加入以下选项停用此行为：

```none
kotlin.native.binary.objcDisposeOnMain=false
```

欢迎在[问题跟踪系统](https://kotl.in/issue)中报告这类情况。

### 在 Kotlin/Native 中访问常量值时不再初始化对象
{id=no-object-initialization-when-accessing-constant-values-in-kotlin-native}

从 Kotlin 1.9.0 起，Kotlin/Native 后端在访问 `const val` 字段时不再初始化对象：

```kotlin
object MyObject {
    init {
        println("side effect!")
    }

    const val y = 1
}

fun main() {
    println(MyObject.y) // No initialization at first
    val x = MyObject    // Initialization occurs
    println(x.y)
}
```
{validate="false"}

这一行为现在与 Kotlin/JVM 一致。Kotlin/JVM 的实现与 Java 相同，在这种情况下从不初始化对象。这项改动还可能提升 Kotlin/Native 项目的性能。

### 为 Kotlin/Native 的 iOS 模拟器测试配置独立运行模式
{id=ability-to-configure-standalone-mode-for-ios-simulator-tests-in-kotlin-native}

默认情况下，Kotlin/Native 使用 `--standalone` 标志运行 iOS 模拟器测试，省去手动启动和关闭模拟器的步骤。从 1.9.0 起，可以通过 `standalone` 属性控制 Gradle 任务是否使用此标志。默认仍使用 `--standalone` 标志，即启用独立运行模式。

以下示例演示如何在 `build.gradle.kts` 文件中停用独立运行模式：

```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.targets.native.tasks.KotlinNativeSimulatorTest>().configureEach {
    standalone.set(false)
}
```
{validate="false"}

> 如果停用独立运行模式，必须手动启动模拟器。可以在命令行运行以下命令：
>
> ```shell
> /usr/bin/xcrun simctl boot <DeviceId>
>```
>
{style="warning"}

### Kotlin/Native 库链接
{id=library-linkage-in-kotlin-native}

从 Kotlin 1.9.0 起，Kotlin/Native 编译器采用与 Kotlin/JVM 相同的方式处理 Kotlin 库的链接问题。
如果一个第三方 Kotlin 库依赖另一个库的实验性 API，
而后者对这些 API 做了不兼容的修改，就可能出现这类问题。

现在，第三方 Kotlin 库之间的链接问题不会再让构建在编译阶段失败。与 JVM 一样，只有在运行时才会遇到这些错误。

Kotlin/Native 编译器每次检测到库链接问题都会发出警告。你可以在编译日志中看到这些警告，例如：

```text
No function found for symbol 'org.samples/MyRemovedClass.doSomething|3657632771909858561[0]'

Can not get instance of singleton 'MyEnumClass.REMOVED_ENTRY': No enum entry found for symbol 'org.samples/MyEnumClass.REMOVED_ENTRY|null[0]'

Function 'getMyRemovedClass' can not be called: Function uses unlinked class symbol 'org.samples/MyRemovedClass|null[0]'
```

可以在项目中进一步配置这种行为，甚至将其停用：

* 如果不想在编译日志中看到这些警告，请使用 `-Xpartial-linkage-loglevel=INFO` 编译器选项抑制警告。
* 可以通过 `-Xpartial-linkage-loglevel=ERROR` 将警告提升为编译错误。这样编译将失败，编译日志中会列出所有错误。此选项有助于深入排查链接问题。
* 如果此功能引发意外问题，随时可以使用
  `-Xpartial-linkage=disable` 编译器选项停用它。欢迎在[问题跟踪系统](https://kotl.in/issue)中报告这些情况。

```kotlin
// An example of passing compiler options via Gradle build file.
kotlin {
    macosX64("native") {
        binaries.executable()

        compilations.configureEach {
            compilerOptions.configure {
                // To suppress linkage warnings:
                freeCompilerArgs.add("-Xpartial-linkage-loglevel=INFO")

                // To raise linkage warnings to errors:
                freeCompilerArgs.add("-Xpartial-linkage-loglevel=ERROR")

                // To disable the feature completely:
                freeCompilerArgs.add("-Xpartial-linkage=disable")
            }
        }
    }
}
```
{validate="false"}

### 控制 C 互操作中隐式整数转换的编译器选项 {id=compiler-option-for-c-interop-implicit-integer-conversions}

我们引入了一个编译器选项，允许在与 C 互操作时使用隐式整数转换。为了提供高质量的 API，考虑到该功能仍有改进空间，我们决定通过此选项防止用户无意间启用它。

在下例中，尽管 [`options`](https://developer.apple.com/documentation/foundation/nscalendar/options) 的类型是无符号的 `UInt`，而 `0` 是有符号的，隐式整数转换仍允许写出 `options = 0`。

```kotlin
val today = NSDate()
val tomorrow = NSCalendar.currentCalendar.dateByAddingUnit(
    unit = NSCalendarUnitDay,
    value = 1,
    toDate = today,
    options = 0
)
```
{validate="false"}

要在原生互操作库中使用隐式转换，请使用 `-XXLanguage:+ImplicitSignedToUnsignedIntegerConversion` 编译器选项。

可以在 Gradle 的 `build.gradle.kts` 文件中配置该选项：
```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.tasks.KotlinNativeCompile>().configureEach {
    compilerOptions.freeCompilerArgs.addAll(
        "-XXLanguage:+ImplicitSignedToUnsignedIntegerConversion"
    )
}
```
{validate="false"}

## Kotlin Multiplatform

Kotlin Multiplatform 在 1.9.0 中引入了几项改善开发体验的重要更新：

* [Android 目标支持的变化](#changes-to-android-target-support)
* [默认启用新的 Android 源码集布局](#new-android-source-set-layout-enabled-by-default)
* [预览多平台项目中的 Gradle 配置缓存](#preview-of-the-gradle-configuration-cache)

### Android 目标支持的变化 {id=changes-to-android-target-support}

我们继续推动 Kotlin Multiplatform 走向稳定。其中关键的一步是为 Android 目标提供一流的支持。Google 的 Android 团队将提供自己的 Gradle 插件，在 Kotlin Multiplatform 中支持 Android 开发。

为了给 Google 的新方案留出空间，我们在 1.9.0 中重命名了现有 Kotlin DSL 中的 `android` 块。
请将构建脚本中的所有此类 `android` 块改为 `androidTarget`。这是一项临时改动，目的是将 `android` 这个名称留给 Google 即将推出的 DSL。

Google 的插件将成为多平台项目中开发 Android 应用的首选方式。插件就绪后，我们将提供迁移说明，让你能像以前一样使用简短的 `android` 名称。

### 默认启用新的 Android 源码集布局 {id=new-android-source-set-layout-enabled-by-default}

从 Kotlin 1.9.0 起，新的 Android 源码集布局默认启用，取代了过去容易引起混淆的目录命名方案。新布局有以下优点：

* 类型含义更清晰。新布局采用明确、一致的命名规范，方便区分不同类型的源码集。
* 源码目录布局更合理。新版 `SourceDirectories` 的组织方式更加一致，便于组织代码和查找源文件。
* Gradle 配置的命名规则更明确。`KotlinSourceSets` 和 `AndroidSourceSets` 的命名更加一致且易于预测。

新布局要求 Android Gradle 插件 7.0 或更高版本，Android Studio 从 2022.3 起支持该布局。请按照[迁移指南](https://kotlinlang.org/docs/multiplatform/multiplatform-android-layout.html)修改 `build.gradle(.kts)` 文件。

### 预览 Gradle 配置缓存 {id=preview-of-the-gradle-configuration-cache}

<p id="preview-of-gradle-configuration-cache">Kotlin 1.9.0 开始在多平台库中支持 <a href="https://docs.gradle.org/current/userguide/configuration_cache.html">Gradle 配置缓存</a>。库作者现在就能享受构建性能提升带来的好处。</p>

Gradle 配置缓存在后续构建时复用配置阶段的结果，从而加快构建速度。该功能从 Gradle 8.1 起已稳定。要启用它，请按照 [Gradle 文档](https://docs.gradle.org/current/userguide/configuration_cache.html#config_cache:usage)中的说明操作。

> Kotlin Multiplatform 插件尚不支持在 Xcode 集成任务中或与 [Kotlin CocoaPods Gradle 插件](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-dsl-reference.html)一起使用 Gradle 配置缓存。我们计划在未来的 Kotlin 版本中添加此项支持。
>
{style="note"}

## Kotlin/Wasm

Kotlin 团队继续探索新的 Kotlin/Wasm 目标。此版本引入了多项性能和[体积优化](#size-related-optimizations)，并[更新了 JavaScript 互操作功能](#updates-in-javascript-interop)。

### 体积优化 {id=size-related-optimizations}

Kotlin 1.9.0 大幅缩小了 WebAssembly（Wasm）项目的体积。对比两个“Hello World”项目可以发现，Kotlin 1.9.0 生成的 Wasm 代码体积已不到 Kotlin 1.8.20 的十分之一。

![Kotlin/Wasm 体积优化](wasm-1-9-0-size-improvements.png){width=700}

这些优化使面向 Wasm 平台的 Kotlin 代码能够更高效地利用资源，提升运行性能。

### JavaScript 互操作更新 {id=updates-in-javascript-interop}

此版本调整了 Kotlin/Wasm 中 Kotlin 与 JavaScript 的互操作方式。由于 Kotlin/Wasm 仍处于[实验阶段](components-stability.md#stability-levels-explained)，互操作能力受到一些限制。

#### Dynamic 类型限制 {id=restriction-of-dynamic-types}

从 1.9.0 起，Kotlin/Wasm 不再支持 `Dynamic` 类型。该类型已弃用，建议改用新的通用类型 `JsAny`，以便与 JavaScript 互操作。

详情请参阅 [Kotlin/Wasm 与 JavaScript 互操作](wasm-js-interop.md)。

#### 非外部类型的限制 {id=restriction-of-non-external-types}

在与 JavaScript 双向传值时，Kotlin/Wasm 支持转换以下 Kotlin 静态类型：

* 有符号数、`Boolean`、`Char` 等基本类型。
* `String`。
* 函数类型。

以前，其他类型的值会作为不透明引用直接传递，不做转换，导致 JavaScript 与 Kotlin 的子类型关系不一致。

为解决这个问题，Kotlin 将 JavaScript 互操作限定在一组支持完善的类型上。从 Kotlin 1.9.0 起，Kotlin/Wasm 与 JavaScript 互操作时只支持外部类型、基本类型、字符串和函数类型。此外，新增的独立类型 `JsReference` 可显式表示用于 JavaScript 互操作的 Kotlin/Wasm 对象句柄。

详情请参阅 [Kotlin/Wasm 与 JavaScript 互操作](wasm-js-interop.md)。

### 在 Kotlin Playground 中使用 Kotlin/Wasm {id=kotlinwasm-in-kotlin-playground}

Kotlin Playground 已支持 Kotlin/Wasm 目标。
你可以编写、运行和分享面向 Kotlin/Wasm 的 Kotlin 代码。[立即试用！](https://pl.kotl.in/HDFAvimga)

> 使用 Kotlin/Wasm 需要在浏览器中启用实验性功能。
>
> [了解如何启用这些功能](wasm-faq.md)。
>
{style="note"}

```kotlin
import kotlin.time.*
import kotlin.time.measureTime

fun main() {
    println("Hello from Kotlin/Wasm!")
    computeAck(3, 10)
}

tailrec fun ack(m: Int, n: Int): Int = when {
    m == 0 -> n + 1
    n == 0 -> ack(m - 1, 1)
    else -> ack(m - 1, ack(m, n - 1))
}

fun computeAck(m: Int, n: Int) {
    var res = 0
    val t = measureTime {
        res = ack(m, n)
    }
    println()
    println("ack($m, $n) = ${res}")
    println("duration: ${t.inWholeNanoseconds / 1e6} ms")
}
```
{kotlin-runnable="true" id="kotlin-whats-new-1-9-0-kotlin-wasm-playground"}

## Kotlin/JS

此次 Kotlin/JS 更新移除了旧版 Kotlin/JS 编译器，弃用了 Kotlin/JS Gradle 插件，并为 ES2015 提供了实验性支持。主要变化如下：

* [移除旧版 Kotlin/JS 编译器](#removal-of-the-old-kotlin-js-compiler)
* [弃用 Kotlin/JS Gradle 插件](#deprecation-of-the-kotlin-js-gradle-plugin)
* [弃用外部枚举](#deprecation-of-external-enum)
* [实验性支持 ES2015 类和模块](#experimental-support-for-es2015-classes-and-modules)
* [更改 JS 生产发行包的默认输出目录](#changed-default-destination-of-js-production-distribution)
* [从 stdlib-js 中拆出 org.w3c 声明](#extract-org-w3c-declarations-from-stdlib-js)

> 从 1.9.0 起，Kotlin/JS 也启用了[库的部分链接](#library-linkage-in-kotlin-native)。
>
{style="note"}

### 移除旧版 Kotlin/JS 编译器
{id=removal-of-the-old-kotlin-js-compiler}

在 Kotlin 1.8.0 中，我们[宣布](whatsnew18.md#stable-js-ir-compiler-backend)基于 IR 的后端进入[稳定阶段](components-stability.md)。
从那时起，未指定编译器会报错，使用旧版编译器会触发警告。

从 Kotlin 1.9.0 起，使用旧版后端会报错。请迁移到 IR 编译器。

### 弃用 Kotlin/JS Gradle 插件
{id=deprecation-of-the-kotlin-js-gradle-plugin}

从 Kotlin 1.9.0 起，`kotlin-js` Gradle 插件已弃用。建议改用 `kotlin-multiplatform` Gradle 插件并指定 `js()` 目标。

Kotlin/JS Gradle 插件的功能与 `kotlin-multiplatform` 插件基本重复，底层实现也相同。这种重叠容易造成混淆，还增加了 Kotlin 团队的维护负担。

迁移方法见 [Kotlin Multiplatform 兼容性指南](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html#migration-from-kotlin-js-gradle-plugin-to-kotlin-multiplatform-gradle-plugin)。如果遇到指南未涵盖的问题，请在[问题跟踪系统](http://kotl.in/issue)中报告。

### 弃用外部枚举 {id=deprecation-of-external-enum}

由于 `entries` 等静态枚举成员无法在 Kotlin 之外存在，Kotlin 1.9.0 将弃用外部枚举。建议改用外部密封类，并将其子类声明为单例对象：

```kotlin
// Before
external enum class ExternalEnum { A, B }

// After
external sealed class ExternalEnum {
    object A: ExternalEnum
    object B: ExternalEnum
}
```
{validate="false"}

这种方式能实现与外部枚举类似的功能，同时规避默认方法带来的问题。

从 Kotlin 1.9.0 起，使用外部枚举的代码会收到弃用提示。为了兼容性和后续维护，建议按照上述方案改用外部密封类。

### 实验性支持 ES2015 类和模块 {id=experimental-support-for-es2015-classes-and-modules}

此版本为 ES2015 模块和 ES2015 类的生成提供了[实验性](components-stability.md#stability-levels-explained)支持：
* 模块可以简化代码库，改善可维护性。
* 类允许采用面向对象编程（OOP）的原则，使代码更加清晰直观。

要启用这些功能，请按以下方式更新 `build.gradle.kts` 文件：

```kotlin
// build.gradle.kts
kotlin {
    js(IR) {
        useEsModules() // Enables ES2015 modules
        browser()
    }
}

// Enables ES2015 classes generation
tasks.withType<KotlinJsCompile>().configureEach {
    kotlinOptions {
        useEsClasses = true
    }
}
```
{validate="false"}

[参阅官方文档，了解 ES2015（ECMAScript 2015，又称 ES6）](https://262.ecma-international.org/6.0/)。

### 更改 JS 生产发行包的默认输出目录 {id=changed-default-destination-of-js-production-distribution}

在 Kotlin 1.9.0 之前，发行包的目标目录是 `build/distributions`，但这也是 Gradle 归档文件的常用目录。为避免冲突，Kotlin 1.9.0 将默认目标目录改为 `build/dist/<targetName>/<binaryName>`。

例如，`productionExecutable` 原来位于 `build/distributions`，在 Kotlin 1.9.0 中则位于 `build/dist/js/productionExecutable`。

> 如果流水线使用了这些构建产物，请同步更新目录。
>
{style="warning"}

### 从 stdlib-js 中拆出 org.w3c 声明
{id=extract-org-w3c-declarations-from-stdlib-js}

从 Kotlin 1.9.0 起，`org.w3c` 声明已从 `stdlib-js` 迁移到独立的 Gradle 依赖项。将 Kotlin Multiplatform Gradle 插件添加到 `build.gradle.kts` 文件后，这些声明会和标准库一样自动引入项目。

所有必要的调整都会自动完成，无需手动操作或迁移。

## Gradle

Kotlin 1.9.0 新增了 Gradle 编译器选项等多项改进：

* [移除 classpath 属性](#removed-classpath-property)
* [新增 Gradle 编译器选项](#new-compiler-options)
* [Kotlin/JVM 项目级编译器选项](#project-level-compiler-options-for-kotlin-jvm)
* [设置 Kotlin/Native 模块名的编译器选项](#compiler-option-for-kotlin-native-module-name)
* [为 Kotlin 官方库提供独立的编译器插件](#separate-compiler-plugins-for-official-kotlin-libraries)
* [提高最低支持版本](#incremented-minimum-supported-version)
* [kapt 不再触发任务提前创建](#kapt-doesn-t-cause-eager-task-creation-in-gradle)
* [通过代码配置 JVM 目标验证模式](#programmatic-configuration-of-the-jvm-target-validation-mode)

### 移除 classpath 属性 {id=removed-classpath-property}

Kotlin 1.7.0 宣布开始弃用 `KotlinCompile` 任务的 `classpath` 属性，Kotlin 1.8.0 将弃用级别提升为 `ERROR`。本版本正式移除了 `classpath` 属性。
现在，所有编译任务都应通过 `libraries` 输入项指定编译所需的库列表。

### 新增编译器选项 {id=new-compiler-options}

Kotlin Gradle 插件新增了用于选择加入 API 和配置编译器渐进模式的属性。

* 要选择加入新 API，可以向 `optIn` 属性传入字符串列表，例如 `optIn.set(listOf(a, b, c))`。
* 要启用渐进模式，请使用 `progressiveMode.set(true)`。

### Kotlin/JVM 项目级编译器选项
{id=project-level-compiler-options-for-kotlin-jvm}

从 Kotlin 1.9.0 起，可以在 `kotlin` 配置块内使用新的 `compilerOptions` 块：

```kotlin
kotlin {
    compilerOptions {
        jvmTarget.set(JVM.Target_11)
    }
}
```
{validate="false"}

这让配置编译器选项变得简单得多，但要注意以下细节：

* 这种配置只在项目级别生效。
* 对于 Android 插件，该块配置的对象与以下代码相同：

```kotlin
android {
    kotlinOptions {}
}
```
{validate="false"}

* `android.kotlinOptions` 和 `kotlin.compilerOptions` 配置块会相互覆盖，以构建文件中最后一个块的设置为准。
* 如果在项目级别配置 `moduleName`，传给编译器的值可能会变。编译 `main` 时会保留原值，但在其他编译任务中，Kotlin Gradle 插件可能会添加后缀，例如编译测试源码时会添加 `_test`。
* `tasks.withType<KotlinJvmCompile>().configureEach {}` 或 `tasks.named<KotlinJvmCompile>("compileKotlin") { }` 中的配置会覆盖 `kotlin.compilerOptions` 和 `android.kotlinOptions`。

### 设置 Kotlin/Native 模块名的编译器选项
{id=compiler-option-for-kotlin-native-module-name}

现在可以方便地在 Kotlin Gradle 插件中使用 Kotlin/Native 的 [`module-name`](compiler-reference.md#module-name-name-native) 编译器选项。

该选项指定编译模块的名称，也可为导出到 Objective-C 的声明添加名称前缀。

现在可以直接在 Gradle 构建文件的 `compilerOptions` 块中设置模块名：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.named<org.jetbrains.kotlin.gradle.tasks.KotlinNativeCompile>("compileKotlinLinuxX64") {
    compilerOptions {
        moduleName.set("my-module-name")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.named("compileKotlinLinuxX64", org.jetbrains.kotlin.gradle.tasks.KotlinNativeCompile.class) {
    compilerOptions {
        moduleName = "my-module-name"
    }
}
```

</tab>
</tabs>


### 为 Kotlin 官方库提供独立的编译器插件 {id=separate-compiler-plugins-for-official-kotlin-libraries}

Kotlin 1.9.0 为官方库引入了独立的编译器插件。以前，编译器插件内嵌在对应的 Gradle 插件中。如果编译这些插件所用的 Kotlin 版本高于 Gradle 构建所用的 Kotlin 运行时版本，就可能出现兼容性问题。

现在，编译器插件作为独立依赖项添加，消除了与旧版 Gradle 的这类兼容性问题。这种方式的另一大好处是新版编译器插件也能用于 [Bazel](https://bazel.build/) 等其他构建系统。

以下是我们新发布到 Maven Central 的编译器插件：

* kotlin-atomicfu-compiler-plugin
* kotlin-allopen-compiler-plugin
* kotlin-lombok-compiler-plugin
* kotlin-noarg-compiler-plugin
* kotlin-sam-with-receiver-compiler-plugin
* kotlinx-serialization-compiler-plugin

每个插件都有对应的 `-embeddable` 版本。例如，`kotlin-allopen-compiler-plugin-embeddable` 专门配合 `kotlin-compiler-embeddable` 构件使用，后者是脚本构件的默认选择。

Gradle 会将这些插件作为编译器参数添加。你无需修改现有项目。

### 提高最低支持版本 {id=incremented-minimum-supported-version}

从 Kotlin 1.9.0 起，支持的最低 Android Gradle 插件版本是 4.2.2。

请参阅文档中关于 [Kotlin Gradle 插件与各 Gradle 版本的兼容性](gradle-configure-project.md#apply-the-plugin)的说明。

### kapt 不再导致 Gradle 提前创建任务 {id=kapt-doesn-t-cause-eager-task-creation-in-gradle}

在 1.9.0 之前，[kapt 编译器插件](kapt.md)会请求已配置的 Kotlin 编译任务实例，导致 Gradle 提前创建任务。Kotlin 1.9.0 已修复此问题。如果 `build.gradle.kts` 文件使用默认配置，则不受影响。

> 如果使用自定义配置，则可能需要调整构建脚本。
> 例如，如果通过 Gradle 任务 API 修改了 `KotlinJvmCompile` 任务，就必须相应修改构建脚本中的 `KaptGenerateStubs` 任务。
>
> 假设你的脚本包含以下 `KotlinJvmCompile` 任务配置：
> ```kotlin
> tasks.named<KotlinJvmCompile>("compileKotlin") { // Your custom configuration }
> ```
> {validate="false"}
>
> 那么也要对 `KaptGenerateStubs` 任务做同样的修改：
> ```kotlin
> tasks.named<KaptGenerateStubs>("kaptGenerateStubs") { // Your custom configuration }
>```
> {validate="false"}
> 
{style="warning"}

详情请参阅 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-54468/KAPT-Gradle-plugin-causes-eager-task-creation)。

### 通过代码配置 JVM 目标验证模式 {id=programmatic-configuration-of-the-jvm-target-validation-mode}

在 Kotlin 1.9.0 之前，只有一种方法可以调整 Kotlin 与 Java 的 JVM 目标不兼容问题的检测方式。
你必须在 `gradle.properties` 中为整个项目设置 `kotlin.jvm.target.validation.mode=ERROR`。

现在还可以在 `build.gradle.kts` 文件中按任务配置：

```kotlin
tasks.named<org.jetbrains.kotlin.gradle.tasks.KotlinJvmCompile>("compileKotlin") {
    jvmTargetValidationMode.set(org.jetbrains.kotlin.gradle.dsl.jvm.JvmTargetValidationMode.WARNING)
}
```
{validate="false"}

## 标准库 {id=standard-library}

Kotlin 1.9.0 对标准库进行了多项改进：
* [`..<` 运算符](#stable-operator-for-open-ended-ranges)和[时间 API](#stable-time-api) 已稳定。
* [全面审查并更新 Kotlin/Native 标准库](#the-kotlin-native-standard-library-s-journey-towards-stabilization)。
* [更多平台支持 `@Volatile` 注解](#stable-volatile-annotation)。
* [新增按名称获取正则表达式捕获组的**通用**函数](#new-common-function-to-get-regex-capture-group-by-name)。
* [新增 `HexFormat` 类，用于格式化和解析十六进制数](#new-hexformat-class-to-format-and-parse-hexadecimals)。

### 左闭右开区间运算符 ..< 进入稳定阶段 {id=stable-operator-for-open-ended-ranges}

[Kotlin 1.7.20](whatsnew1720.md#preview-of-the-operator-for-creating-open-ended-ranges) 引入的左闭右开区间运算符 `..<` 在 1.8.0 中已稳定。到了 1.9.0，标准库中用于处理左闭右开区间的 API 也已稳定。

我们的研究表明，使用 `..<` 运算符声明区间时，更容易看出区间不含上界。使用 [`until`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.ranges/until.html) 中缀函数时，容易误以为区间包含上界。

以下示例使用 `until` 函数：

```kotlin
fun main() {
    for (number in 2 until 10) {
        if (number % 2 == 0) {
            print("$number ")
        }
    }
    // 2 4 6 8
}
```
{validate="false"}

下面是使用新运算符 `..<` 的示例：

```kotlin
fun main() {
    for (number in 2..<10) {
        if (number % 2 == 0) {
            print("$number ")
        }
    }
    // 2 4 6 8
}
```
{validate="false"}

> 从 IntelliJ IDEA 2023.1.1 起，新增的代码检查会高亮提示可以使用 `..<` 运算符的位置。
>
{style="note"}

有关该运算符的更多用法，请参阅 [Kotlin 1.7.20 新特性](whatsnew1720.md#preview-of-the-operator-for-creating-open-ended-ranges)。

### 时间 API 进入稳定阶段 {id=stable-time-api}

从 1.3.50 起，我们开始提供新的时间测量 API 预览版。时长相关的 API 在 1.6.0 中已稳定，其余时间测量 API 也在 1.9.0 中进入稳定阶段。

旧时间 API 的 `measureTimeMillis` 和 `measureNanoTime` 函数用起来不够直观。虽然从名称可以看出两者的计时单位不同，却看不出 `measureTimeMillis` 使用[挂钟时间](https://en.wikipedia.org/wiki/Elapsed_real_time)，而 `measureNanoTime` 使用单调时间源。新时间 API 解决了这一问题和其他一些问题，使用更加方便。

通过新时间 API，可以轻松执行以下操作：
* 使用单调时间源，以指定单位测量代码执行时间。
* 标记某个时刻。
* 比较两个时刻并计算时间差。
* 检查自某个时刻起经过的时间。
* 判断某个时刻是否已过。

#### 测量代码执行时间 {id=measure-code-execution-time}

要测量代码块的执行时间，请使用内联函数 [`measureTime`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/measure-time.html)。

要测量代码块的执行时间**并获取**其返回值，请使用内联函数 [`measureTimedValue`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/measure-timed-value.html)。

两个函数默认都使用单调时间源，也可以改用记录实际经过时间的时间源。
例如，在 Android 上，默认时间源 `System.nanoTime()` 仅在设备活动时计时，不计入深度休眠的时间。要把深度休眠期间的时间也计算在内，可以改用 [`SystemClock.elapsedRealtimeNanos()`](https://developer.android.com/reference/android/os/SystemClock#elapsedRealtimeNanos()) 创建时间源：

```kotlin
object RealtimeMonotonicTimeSource : AbstractLongTimeSource(DurationUnit.NANOSECONDS) {
    override fun read(): Long = SystemClock.elapsedRealtimeNanos()
}
```
{validate="false"}

#### 标记时刻并测量时间差 {id=mark-and-measure-differences-in-time}

要标记某个时刻，请使用 [`TimeSource`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-time-source/) 接口及其 [`markNow()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-time-source/mark-now.html) 函数创建 [`TimeMark`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-time-mark/)。要计算同一时间源生成的可比较时间标记之间的时间差，请使用减法运算符（`-`）：

```kotlin
import kotlin.time.*

fun main() {
    val timeSource = TimeSource.Monotonic
    val mark1 = timeSource.markNow()
    Thread.sleep(500) // Sleep 0.5 seconds.
    val mark2 = timeSource.markNow()

    repeat(4) { n ->
        val mark3 = timeSource.markNow()
        val elapsed1 = mark3 - mark1
        val elapsed2 = mark3 - mark2

        println("Measurement 1.${n + 1}: elapsed1=$elapsed1, elapsed2=$elapsed2, diff=${elapsed1 - elapsed2}")
    }
    // It's also possible to compare time marks with each other.
    println(mark2 > mark1) // This is true, as mark2 was captured later than mark1.
}
```
{kotlin-runnable="true" id="kotlin-whats-new-time-elapsed"}

要判断是否已过截止时间或是否超时，可以使用 [`hasPassedNow()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-time-mark/has-passed-now.html) 和 [`hasNotPassedNow()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-time-mark/has-not-passed-now.html) 扩展函数：

```kotlin
import kotlin.time.*
import kotlin.time.Duration.Companion.seconds

fun main() {
    val timeSource = TimeSource.Monotonic
    val mark1 = timeSource.markNow()
    val fiveSeconds: Duration = 5.seconds
    val mark2 = mark1 + fiveSeconds

    // It hasn't been 5 seconds yet
    println(mark2.hasPassedNow())
    // false

    // Wait six seconds
    Thread.sleep(6000)
    println(mark2.hasPassedNow())
    // true
}
```
{kotlin-runnable="true" id="kotlin-whats-new-time-passednow"}

### Kotlin/Native 标准库走向稳定的历程
{id=the-kotlin-native-standard-library-s-journey-towards-stabilization}

随着 Kotlin/Native 标准库不断壮大，我们决定全面审查标准库，确保其符合我们的高标准。我们仔细审查了现有的**每一个**公开签名，并逐一考虑以下问题：

* 是否有独特的用途？
* 是否与其他 Kotlin API 保持一致？
* 行为是否与 JVM 上的对应 API 相似？
* 是否能适应未来需求？

根据这些考虑，我们对各个签名分别采取了以下措施之一：
* 将其提升至稳定阶段。
* 将其标记为实验性。
* 将其标记为 `private`。
* 修改其行为。
* 将其移到其他位置。
* 将其弃用。
* 将其标记为过时。

> 对于已有签名：
> * 如果移到了其他包，原包中的签名仍会保留，但会标记为已弃用，级别为 `WARNING`。IntelliJ IDEA 会在代码检查时自动建议替代方案。
> * 如果已弃用，弃用级别为 `WARNING`。
> * 如果标记为过时，你仍可以继续使用，但未来会有其他方案取代它。
>
{style="note"}

以下是部分重要的审查结果：
* 原子操作 API 已稳定。
* [`kotlinx.cinterop`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlinx.cinterop/) 已标记为实验性，使用这个包的不同部分时需要分别选择加入。详情请参阅[明确 C 互操作的稳定性保证](#explicit-c-interoperability-stability-guarantees)。
* [`Worker`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.native.concurrent/-worker/) 类及其相关 API 已标记为过时。
* [`BitSet`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.native/-bit-set/) 类已标记为过时。
* `kotlin.native.internal` 包中的所有 `public` API 都已改为 `private` 或移至其他包。

#### 明确 C 互操作的稳定性保证 {id=explicit-c-interoperability-stability-guarantees}

为了保证 API 的质量，我们决定将 [`kotlinx.cinterop`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlinx.cinterop/)
标记为实验性。虽然 `kotlinx.cinterop` 已经过充分试用和测试，但在进入稳定阶段之前仍有改进空间。我们建议使用这个 API 实现互操作，同时尽量将它限制在项目的特定区域内。这样，在我们开始调整 API 以使其稳定时，你就更容易迁移。

要使用指针等类 C 的外部 API，必须通过 `@OptIn(ExperimentalForeignApi::class)` 选择加入，否则代码无法通过编译。

要使用 `kotlinx.cinterop` 中其余的 API（包括 Objective-C/Swift 互操作），请通过 `@OptIn(BetaInteropApi::class)` 选择加入。如果没有选择加入，代码仍能编译，但编译器会发出警告，明确说明预期的行为。

这些注解的详细信息见 [`Annotations.kt`](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/Interop/Runtime/src/main/kotlin/kotlinx/cinterop/Annotations.kt) 源码。

本次审查涉及的**全部**变更见 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-55765)。

欢迎直接在[工单](https://youtrack.jetbrains.com/issue/KT-57728)下评论，分享你的反馈。

### @Volatile 注解进入稳定阶段 {id=stable-volatile-annotation}

为 `var` 属性添加 `@Volatile` 注解后，其幕后字段就会带上相应标记，保证对该字段的每次读或写都是原子操作，且写入结果始终对其他线程可见。

在 1.8.20 之前，通用标准库提供了 [`kotlin.jvm.Volatile` 注解](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-volatile/)。但这个注解仅在 JVM 上生效，在其他平台上会被忽略，容易引发错误。

在 1.8.20 中，我们引入了实验性通用注解 `kotlin.concurrent.Volatile`，可以在 JVM 和 Kotlin/Native 上试用。

从 1.9.0 起，`kotlin.concurrent.Volatile` 已稳定。如果你的多平台项目使用了 `kotlin.jvm.Volatile`，建议迁移到 `kotlin.concurrent.Volatile`。

### 新增按名称获取正则表达式捕获组的通用函数 {id=new-common-function-to-get-regex-capture-group-by-name}

在 1.9.0 之前，各平台都有自己的扩展，可以按名称从正则表达式匹配结果中获取捕获组，但没有通用函数。Kotlin 1.8.0 之前的标准库仍支持 JVM 目标版本 1.6 和 1.7，因此无法提供这样的通用函数。

从 Kotlin 1.8.0 起，标准库编译时将 JVM 目标版本设为 1.8。因此，1.9.0 提供了通过 [`groups`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-match-result/groups.html) 按名称获取正则表达式捕获组内容的**通用**函数，方便访问特定捕获组的匹配结果。

下例中的正则表达式包含三个捕获组：`city`、`state` 和 `areaCode`。可以用这些名称访问匹配到的值：

```kotlin
fun main() {
    val regex = """\b(?<city>[A-Za-z\s]+),\s(?<state>[A-Z]{2}):\s(?<areaCode>[0-9]{3})\b""".toRegex()
    val input = "Coordinates: Austin, TX: 123"
    
    val match = regex.find(input)!!
    println(match.groups["city"]?.value)
    // Austin
    println(match.groups["state"]?.value)
    // TX
    println(match.groups["areaCode"]?.value)
    // 123
}
```
{validate="false"}

### 新增创建父目录的路径工具函数 {id=new-path-utility-to-create-parent-directories}

1.9.0 新增了 `createParentDirectories()` 扩展函数，方便你在新建文件时创建所有必需的父目录。传入文件路径后，`createParentDirectories()` 会检查父目录是否存在。如果已存在，函数不执行任何操作，否则会创建缺少的目录。

`createParentDirectories()` 在复制文件时特别有用。例如，可以将它与 `copyToRecursively()` 函数结合使用：

 ```kotlin
sourcePath.copyToRecursively(
    destinationPath.createParentDirectories(), 
    followLinks = false
 )
 ```
{validate="false"}

### 新增用于格式化和解析十六进制数的 HexFormat 类 {id=new-hexformat-class-to-format-and-parse-hexadecimals}

> 新增的 `HexFormat` 类及其相关扩展函数仍处于[实验阶段](components-stability.md#stability-levels-explained)，可以通过 `@OptIn(ExperimentalStdlibApi::class)` 或编译器参数 `-opt-in=kotlin.ExperimentalStdlibApi` 选择加入。
>
{style="warning"}

1.9.0 以实验性功能的形式提供了 [`HexFormat`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-hex-format/) 类及相关扩展函数，用于在数值和十六进制字符串之间相互转换。具体而言，你可以通过这些扩展函数在十六进制字符串与 `ByteArray` 或其他数值类型（`Int`、`Short`、`Long`）之间转换。

例如：

```kotlin
println(93.toHexString()) // "0000005d"
```
{validate="false"}

可以使用 `HexFormat {}` 构建器配置 `HexFormat` 类的格式化选项。

处理字节数组时，可以通过属性配置以下选项：

| 选项 | 说明 |
|--|--|
| `upperCase` | 十六进制数字中字母的大小写。默认小写，即 `upperCase = false`。 |
| `bytes.bytesPerLine` | 每行的最大字节数。 |
| `bytes.bytesPerGroup` | 每组的最大字节数。 |
| `bytes.bytesSeparator` | 字节之间的分隔符，默认为空。 |
| `bytes.bytesPrefix` | 每个字节的两位十六进制表示之前紧邻的字符串，默认为空。 |
| `bytes.bytesSuffix` | 每个字节的两位十六进制表示之后紧邻的字符串，默认为空。 |

例如：

```kotlin
val macAddress = "001b638445e6".hexToByteArray()

// Use HexFormat{} builder to separate the hexadecimal string by colons
println(macAddress.toHexString(HexFormat { bytes.byteSeparator = ":" }))
// "00:1b:63:84:45:e6"

// Use HexFormat{} builder to:
// * Make the hexadecimal string uppercase
// * Group the bytes in pairs
// * Separate by periods
val threeGroupFormat = HexFormat { upperCase = true; bytes.bytesPerGroup = 2; bytes.groupSeparator = "." }

println(macAddress.toHexString(threeGroupFormat))
// "001B.6384.45E6"
```
{validate="false"}

处理数值类型时，可以通过属性配置以下选项：

| 选项 | 说明 |
|--|--|
| `number.prefix` | 十六进制字符串的前缀，默认为空。 |
| `number.suffix` | 十六进制字符串的后缀，默认为空。 |
| `number.removeLeadingZeros` | 是否移除十六进制字符串中的前导零。默认保留，即 `number.removeLeadingZeros = false`。 |

例如：

```kotlin
// Use HexFormat{} builder to parse a hexadecimal that has prefix: "0x".
println("0x3a".hexToInt(HexFormat { number.prefix = "0x" })) // "58"
```
{validate="false"}

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下重要更新：
* [Kotlin 之旅](kotlin-tour-welcome.md)：各章结合理论和实践，介绍 Kotlin 编程语言的基础知识。
* [Android 源码集布局](https://kotlinlang.org/docs/multiplatform/multiplatform-android-layout.html)：了解新的 Android 源码集布局。
* [Kotlin Multiplatform 兼容性指南](https://kotlinlang.org/docs/multiplatform/multiplatform-compatibility-guide.html)：了解使用 Kotlin Multiplatform 开发项目时可能遇到的不兼容变更。
* [Kotlin/Wasm](wasm-overview.md)：了解 Kotlin/Wasm 及其在 Kotlin Multiplatform 项目中的用法。

## 安装 Kotlin 1.9.0 {id=install-kotlin-190}

### 检查 IDE 版本 {id=check-the-ide-version}

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 2022.3.3 和 2023.1.1 会自动建议将 Kotlin 插件更新到 1.9.0 版。IntelliJ IDEA 2023.2 将内置 Kotlin 1.9.0 插件。

Android Studio Giraffe（223）和 Hedgehog（231）的后续版本将支持 Kotlin 1.9.0。

新版命令行编译器可从 [GitHub 发布页](https://github.com/JetBrains/kotlin/releases/tag/v1.9.0)下载。

### 配置 Gradle {id=configure-gradle-settings}

要下载 Kotlin 构件和依赖项，请更新 `settings.gradle(.kts)` 文件以使用 Maven Central 仓库：

```kotlin
pluginManagement {
    repositories {
        mavenCentral()
        gradlePluginPortal()
    }
}
```
{validate="false"}

如果不指定仓库，Gradle 会使用已停止服务的 JCenter 仓库，可能导致获取 Kotlin 构件时出现问题。

## Kotlin 1.9.0 兼容性指南 {id=compatibility-guide-for-kotlin-190}

Kotlin 1.9.0 是一个功能版本，可能引入与旧版语言编写的代码不兼容的变更。完整变更列表见 [Kotlin 1.9.0 兼容性指南](compatibility-guide-19.md)。
