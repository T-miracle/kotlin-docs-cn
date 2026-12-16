[//]: # (title: Kotlin 2.0.20 新特性)

<web-summary>阅读 Kotlin 2.0.20 发布说明，了解语言新特性、Kotlin Multiplatform、JVM、Native、JS 和 Wasm 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2024 年 8 月 22 日](releases.md#release-history)_

Kotlin 2.0.20 已发布！我们在 Kotlin 2.0.0 中宣布 Kotlin K2 编译器进入稳定阶段，此版本在其基础上改进了性能并修复了一些缺陷。此版本还有以下亮点：

* [数据类的 copy 函数将与构造函数具有相同的可见性](#data-class-copy-function-to-have-the-same-visibility-as-constructor)
* [多平台项目为默认目标层次结构中的源码集提供静态访问器](#static-accessors-for-source-sets-from-the-default-target-hierarchy)
* [Kotlin/Native 垃圾回收器支持并发标记](#concurrent-marking-in-garbage-collector)
* [Kotlin/Wasm 中的 `@ExperimentalWasmDsl` 注解移至新位置](#new-location-of-experimentalwasmdsl-annotation)
* [新增对 Gradle 8.6–8.8 的支持](#gradle)
* [新增选项，支持在 Gradle 项目间以类文件的形式共享 JVM 构件](#option-to-share-jvm-artifacts-between-projects-as-class-files)
* [Compose 编译器更新](#compose-compiler)
* [Kotlin 通用标准库新增对 UUID 的支持](#support-for-uuids-in-the-common-kotlin-standard-library)

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

最新版 IntelliJ IDEA 和 Android Studio 已内置支持 2.0.20 的 Kotlin 插件。
你无需在 IDE 中更新 Kotlin 插件，
只需在构建脚本中将 Kotlin 版本改为 2.0.20。

详情请参阅[更新到新版本](releases.md#update-to-a-new-kotlin-version)。

## 语言 {id=language}

Kotlin 2.0.20 开始逐步引入一些变更，以提高数据类行为的一致性，并替换仍处于实验阶段的上下文接收者特性。

### 数据类的 copy 函数将与构造函数具有相同的可见性 {id=data-class-copy-function-to-have-the-same-visibility-as-constructor}

目前，如果使用 `private` 构造函数创建数据类，自动生成的 `copy()` 函数的可见性与构造函数并不相同。这可能导致后续代码出现问题。在未来的 Kotlin 版本中，`copy()` 函数的默认可见性将与构造函数一致。为了让代码迁移尽可能顺利，我们将逐步引入这一变更。

迁移计划从 Kotlin 2.0.20 开始实施。编译器会在代码中可见性即将发生变化的位置发出警告。例如：

```kotlin
// Triggers a warning in 2.0.20
data class PositiveInteger private constructor(val number: Int) {
    companion object {
        fun create(number: Int): PositiveInteger? = if (number > 0) PositiveInteger(number) else null
    }
}

fun main() {
    val positiveNumber = PositiveInteger.create(42) ?: return
    // Triggers a warning in 2.0.20
    val negativeNumber = positiveNumber.copy(number = -1)
    // Warning: Non-public primary constructor is exposed via the generated 'copy()' method of the 'data' class.
    // The generated 'copy()' will change its visibility in future releases.
}
```

有关迁移计划的最新信息，请参阅 [YouTrack](https://youtrack.jetbrains.com/issue/KT-11914) 中的对应问题。

为了让你更灵活地控制此行为，Kotlin 2.0.20 引入了两个注解：

* `@ConsistentCopyVisibility` 用于提前启用新行为。我们会在后续版本中将其设为默认行为。
* `@ExposedCopyVisibility` 用于停用新行为，并抑制声明处的警告。
  请注意，即使添加此注解，编译器在调用 `copy()` 函数时仍会发出警告。

如果希望在 2.0.20 中为整个模块提前启用新行为，省去逐个配置类的步骤，可以使用编译器选项 `-Xconsistent-data-class-copy-visibility`。
此选项等效于为模块中的所有数据类添加 `@ConsistentCopyVisibility` 注解。

### 逐步用上下文参数替代上下文接收者 {id=phased-replacement-of-context-receivers-with-context-parameters}

在 Kotlin 1.6.20 中，我们引入了[上下文接收者](whatsnew1620.md#prototype-of-context-receivers-for-kotlin-jvm)这一[实验性](components-stability.md#stability-levels-explained)特性。听取社区反馈后，我们决定放弃这一方案，转向其他方向。

在未来的 Kotlin 版本中，上下文参数将替代上下文接收者。上下文参数仍处于设计阶段，你可以在 [KEEP](https://github.com/Kotlin/KEEP/blob/context-parameters/proposals/context-parameters.md) 中查看提案。

由于实现上下文参数需要大幅修改编译器，我们决定不同时支持上下文接收者和上下文参数。这大大简化了实现，也尽可能降低了出现不稳定行为的风险。

我们知道，许多开发者已经在使用上下文接收者，因此会逐步移除对它的支持。迁移计划从 Kotlin 2.0.20 开始实施。如果你通过编译器选项 `-Xcontext-receivers` 启用了上下文接收者，编译器会在代码中使用该特性的位置发出警告。例如：

```kotlin
class MyContext

context(MyContext)
// Warning: Experimental context receivers are deprecated and will be superseded by context parameters. 
// Please don't use context receivers. You can either pass parameters explicitly or use members with extensions.
fun someFunction() {
}
```

在未来的 Kotlin 版本中，此警告将升级为错误。

如果代码中使用了上下文接收者，我们建议迁移到以下方案之一：

* 显式参数。

   <table>
      <tr>
          <td>迁移前</td>
          <td>迁移后</td>
      </tr>
      <tr>
   <td>

   ```kotlin
   context(ContextReceiverType)
   fun someFunction() {
       contextReceiverMember()
   }
   ```

   </td>
   <td>

   ```kotlin
   fun someFunction(explicitContext: ContextReceiverType) {
       explicitContext.contextReceiverMember()
   }
   ```

   </td>
   </tr>
   </table>

* 成员扩展函数（如适用）。

   <table>
      <tr>
          <td>迁移前</td>
          <td>迁移后</td>
      </tr>
      <tr>
   <td>

   ```kotlin
   context(ContextReceiverType)
   fun contextReceiverMember() = TODO()
   
   context(ContextReceiverType)
   fun someFunction() {
       contextReceiverMember()
   }
   ```

   </td>
   <td>

   ```kotlin
   class ContextReceiverType {
       fun contextReceiverMember() = TODO()
   }
   
   fun ContextReceiverType.someFunction() {
       contextReceiverMember()
   }
   ```

   </td>
   </tr>
   </table>

你也可以等到 Kotlin 编译器支持上下文参数后再迁移。请注意，上下文参数最初将作为实验性特性引入。

## Kotlin Multiplatform

Kotlin 2.0.20 改进了多平台项目的源码集管理。此外，由于 Gradle 近期的变更，此版本还弃用了对部分 Gradle Java 插件的兼容性支持。

### 默认目标层次结构中源码集的静态访问器 {id=static-accessors-for-source-sets-from-the-default-target-hierarchy}

从 Kotlin 1.9.20 开始，所有 Kotlin Multiplatform 项目都会自动应用[默认层次结构模板](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html#default-hierarchy-template)。
Kotlin Gradle 插件为默认层次结构模板中的所有源码集提供了类型安全的访问器。
因此，你可以直接访问所有已指定目标平台的源码集，无需使用 `by getting` 或 `by creating` 结构。

为进一步改善 IDE 体验，Kotlin 2.0.20 在 `sourceSets {}` 块中为默认层次结构模板中的所有源码集提供了静态访问器。
我们相信，这一变化会让按名称访问源码集更简单，结果也更可预测。

现在，每个此类源码集都有包含示例的详细 KDoc 注释。如果你没有先声明相应的目标平台就尝试访问源码集，还会看到一条诊断警告：

```kotlin
kotlin {
    jvm()
    linuxX64()
    linuxArm64()
    mingwX64()
  
    sourceSets {
        commonMain.languageSettings {
            progressiveMode = true
        }


        jvmMain { }
        linuxX64Main { }
        linuxArm64Main { }
        // Warning: accessing source set without registering the target
        iosX64Main { }
    }
}
```

![按名称访问源码集](accessing-sourse-sets.png){width=700}

详细了解 [Kotlin Multiplatform 的分层项目结构](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html)。

### 弃用 Kotlin Multiplatform Gradle 插件与 Gradle Java 插件的兼容性支持 {id=deprecated-compatibility-with-kotlin-multiplatform-gradle-plugin-and-gradle-java-plugins}

在 Kotlin 2.0.20 中，如果你在同一项目中同时应用 Kotlin Multiplatform Gradle 插件和以下任一 Gradle Java 插件，就会收到弃用警告：[Java](https://docs.gradle.org/current/userguide/java_plugin.html)、[Java Library](https://docs.gradle.org/current/userguide/java_library_plugin.html) 和 [Application](https://docs.gradle.org/current/userguide/application_plugin.html)。
如果多平台项目中的其他 Gradle 插件应用了 Gradle Java 插件，也会触发此警告。
例如，[Spring Boot Gradle 插件](https://docs.spring.io/spring-boot/gradle-plugin/index.html)会自动应用 Application 插件。

我们添加此弃用警告，是因为 Kotlin Multiplatform 项目模型与 Gradle 的 Java 生态系统插件之间存在根本性的兼容问题。Gradle 的 Java 生态系统插件目前未考虑到其他插件可能会：

* 以不同于 Java 生态系统插件的方式为 JVM 目标平台发布或编译代码。
* 在同一项目中包含两个不同的 JVM 目标平台，例如 JVM 和 Android。
* 采用复杂的多平台项目结构，其中可能包含多个非 JVM 目标平台。

遗憾的是，Gradle 目前未提供任何 API 来解决这些问题。

以前，我们在 Kotlin Multiplatform 中采用了一些变通方案来集成 Java 生态系统插件。
但这些方案始终没有真正解决兼容性问题，而且自 Gradle 8.8 发布后便不再可行。详情请参阅 [YouTrack 问题](https://youtrack.jetbrains.com/issue/KT-66542/Gradle-JVM-target-with-withJava-produces-a-deprecation-warning)。

虽然目前还没有解决这一兼容性问题的确切方案，但我们承诺继续以某种方式支持在 Kotlin Multiplatform 项目中编译 Java 源码。至少，我们会支持在多平台项目中编译 Java 源码以及使用 Gradle 的 [`java-base`](https://docs.gradle.org/current/javadoc/org/gradle/api/plugins/JavaBasePlugin.html) 插件。

在此期间，如果在多平台项目中看到此弃用警告，我们建议你：
1. 确认项目是否确实需要 Gradle Java 插件。如果不需要，可以考虑移除。
2. 检查是否只有一个任务使用该 Gradle Java 插件。如果是，移除插件可能
   并不费力。例如，如果任务使用 Gradle Java 插件来创建 Javadoc JAR 文件，
   可以改为手动定义 Javadoc 任务。

如果仍希望在多平台项目中同时使用 Kotlin Multiplatform Gradle 插件和这些
Gradle Java 插件，我们建议你：

1. 在多平台项目中创建单独的子项目。
2. 在该子项目中应用 Gradle Java 插件。
3. 在该子项目中添加对多平台父项目的依赖。

> 单独创建的子项目**不得**是多平台项目，并且只能用于设置对多平台项目的依赖。
>
{style="warning"}

假设你有一个名为 `my-main-project` 的多平台项目，希望使用 [Application](https://docs.gradle.org/current/userguide/application_plugin.html) Gradle 插件运行 JVM 应用。

创建子项目（这里命名为 `subproject-A`）后，父项目的结构应如下所示：

```text
.
├── build.gradle.kts
├── settings.gradle
├── subproject-A
    └── build.gradle.kts
    └── src
        └── Main.java
```

在子项目 `build.gradle.kts` 文件的 `plugins {}` 块中应用 Application 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    id("application")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id('application')
}
```

</tab>
</tabs>

在子项目的 `build.gradle.kts` 文件中添加对多平台父项目的依赖：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    implementation(project(":my-main-project")) // The name of your parent multiplatform project
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    implementation project(':my-main-project') // The name of your parent multiplatform project
}
```

</tab>
</tabs>


现在，父项目已经配置好，可以配合这两个插件使用。

## Kotlin/Native

Kotlin/Native 改进了垃圾回收器，以及从 Swift/Objective-C 调用 Kotlin 挂起函数的方式。

### 垃圾回收器支持并发标记 {id=concurrent-marking-in-garbage-collector}

在 Kotlin 2.0.20 中，JetBrains 团队进一步改进了 Kotlin/Native 的运行时性能。
我们为垃圾回收器（GC）添加了对并发标记的实验性支持。

默认情况下，GC 标记堆中的对象时必须暂停应用线程。这会显著影响 GC 暂停时长，而暂停时长对于延迟敏感型应用的性能至关重要，例如使用 Compose Multiplatform 构建的界面应用。

现在，垃圾回收的标记阶段可以与应用线程并发执行。
这有望显著缩短 GC 暂停时间，提高应用的响应速度。

#### 如何启用 {id=how-to-enable}

此功能目前处于[实验阶段](components-stability.md#stability-levels-explained)。
要启用它，请在 `gradle.properties` 文件中设置以下选项：

```none
kotlin.native.binary.gc=cms
```

如遇问题，请在我们的问题跟踪系统 [YouTrack](https://kotl.in/issue) 中报告。

### 移除对嵌入位码的支持 {id=support-for-bitcode-embedding-removed}

从 Kotlin 2.0.20 开始，Kotlin/Native 编译器不再支持嵌入位码（bitcode）。
Xcode 14 已弃用位码嵌入功能，Xcode 15 则为所有 Apple 目标平台移除了此功能。

现在，框架配置中的 `embedBitcode` 参数以及 `-Xembed-bitcode` 和 `-Xembed-bitcode-marker` 命令行参数都已弃用。

如果你仍在使用旧版 Xcode，但希望升级到 Kotlin 2.0.20，请在 Xcode 项目中禁用位码嵌入功能。

### 使用 signpost 监控 GC 性能的变更 {id=changes-to-gc-performance-monitoring-with-signposts}

从 Kotlin 2.0.0 开始，可以使用 Xcode Instruments 监控 Kotlin/Native 垃圾回收器（GC）的性能。Instruments 中的 signpost 工具可以将 GC 暂停显示为事件。
这便于你排查 iOS 应用中与 GC 有关的卡顿。

以前，此功能默认启用，但在应用与 Xcode Instruments 同时运行时，有时会导致崩溃。
从 Kotlin 2.0.20 开始，需要通过以下编译器选项显式启用此功能：

```none
-Xbinary=enableSafepointSignposts=true
```

在[文档](native-memory-manager.md#monitor-gc-performance)中详细了解如何分析 GC 性能。

### 支持在非主线程上从 Swift/Objective-C 调用 Kotlin 挂起函数 {id=ability-to-call-kotlin-suspending-functions-from-swiftobjective-c-on-non-main-threads}

以前，Kotlin/Native 默认只允许在主线程上从 Swift 和 Objective-C 调用 Kotlin 挂起函数。Kotlin 2.0.20 取消了这一限制，现在可以在任意线程上从 Swift/Objective-C 运行 Kotlin 的 `suspend` 函数。

如果你曾使用二进制选项 `kotlin.native.binary.objcExportSuspendFunctionLaunchThreadRestriction=none` 更改非主线程的默认行为，现在可以从 `gradle.properties` 文件中移除此选项。

## Kotlin/Wasm

在 Kotlin 2.0.20 中，Kotlin/Wasm 继续向具名导出迁移，并调整了 `@ExperimentalWasmDsl` 注解的位置。

### 使用默认导出时报错 {id=error-in-default-export-usage}

作为向具名导出迁移的一部分，以前在 JavaScript 中通过默认导入使用 Kotlin/Wasm 导出的内容时，控制台会打印警告消息。

为了全面支持具名导出，此警告现已升级为错误。如果使用默认导入，你会看到以下错误消息：

```text
Do not use default import. Use the corresponding named import instead.
```

此变更属于向具名导出迁移的弃用周期。各阶段的变化如下：

* **2.0.0 版**：控制台会打印警告消息，说明通过默认导出方式导出实体的做法已弃用。
* **2.0.20 版**：出现错误，要求改用相应的具名导入。
* **2.1.0 版**：彻底移除对默认导入的支持。

### ExperimentalWasmDsl 注解的新位置 {id=new-location-of-experimentalwasmdsl-annotation}

以前，WebAssembly（Wasm）功能的 `@ExperimentalWasmDsl` 注解位于
Kotlin Gradle 插件中的以下位置：

```Kotlin
org.jetbrains.kotlin.gradle.targets.js.dsl.ExperimentalWasmDsl
```

在 2.0.20 中，`@ExperimentalWasmDsl` 注解已移至：

```Kotlin
org.jetbrains.kotlin.gradle.ExperimentalWasmDsl
```

原位置现已弃用，继续使用可能导致引用无法解析，进而使构建失败。

请更新 Gradle 构建脚本中的导入语句，使其指向 `@ExperimentalWasmDsl` 注解的新位置。
从新位置显式导入 `@ExperimentalWasmDsl`：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalWasmDsl
```

或者，移除以下从旧包导入的星号导入语句：

```kotlin
import org.jetbrains.kotlin.gradle.targets.js.dsl.*
```

## Kotlin/JS

Kotlin/JS 引入了一些实验性功能，支持在 JavaScript 中使用静态成员以及创建 Kotlin 集合。

### 支持在 JavaScript 中使用 Kotlin 静态成员 {id=support-for-using-kotlin-static-members-in-javascript}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能被移除或更改。
> 请仅用于评估。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-18891/JS-provide-a-way-to-declare-static-members-JsStatic) 中反馈使用体验。
>
{style="warning"}

从 Kotlin 2.0.20 开始，可以使用 `@JsStatic` 注解。它与 [@JvmStatic](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-static/) 类似，会指示编译器为目标声明额外生成静态方法。这样，你就可以在 JavaScript 中直接使用 Kotlin 代码中的静态成员。

你可以为具名对象中定义的函数添加 `@JsStatic` 注解，也可以为类和接口的伴生对象中定义的函数添加此注解。编译器会同时生成静态方法和对象自身的实例方法。例如：

```kotlin
class C {
    companion object {
        @JsStatic
        fun callStatic() {}
        fun callNonStatic() {}
    }
}
```

现在，在 JavaScript 中，`callStatic()` 是静态方法，而 `callNonStatic()` 是实例方法：

```javascript
C.callStatic();              // Works, accessing the static function
C.callNonStatic();           // Error, not a static function in the generated JavaScript
C.Companion.callStatic();    // Instance method remains
C.Companion.callNonStatic(); // The only way it works
```

还可以为对象或伴生对象的属性添加 `@JsStatic` 注解，使其 getter 和 setter 方法成为该对象或包含该伴生对象的类的静态成员。

### 支持在 JavaScript 中创建 Kotlin 集合 {id=ability-to-create-kotlin-collections-from-javascript}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能被移除或更改。
> 请仅用于评估。欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-69133/Kotlin-JS-Add-support-for-collection-instantiation-in-JavaScript) 中反馈使用体验。
>
{style="warning"}

Kotlin 2.0.0 引入了将 Kotlin 集合导出到 JavaScript（以及 TypeScript）的功能。现在，JetBrains 团队进一步改进了集合的互操作性。从 Kotlin 2.0.20 开始，可以直接在 JavaScript/TypeScript 端创建 Kotlin 集合。

你可以在 JavaScript 中创建 Kotlin 集合，并将其作为实参传给导出的构造函数或普通函数。
只要导出声明中包含某个集合类型，Kotlin 就会为该集合生成可在 JavaScript/TypeScript 中使用的工厂。

请看以下导出的函数：

```kotlin
// Kotlin
@JsExport
fun consumeMutableMap(map: MutableMap<String, Int>)
```

由于该函数使用了 `MutableMap` 集合，Kotlin 会生成一个对象，其中包含可在 JavaScript/TypeScript 中调用的工厂方法。
该工厂方法可以根据 JavaScript 的 `Map` 创建 `MutableMap`：

```javascript
// JavaScript
import { consumeMutableMap } from "an-awesome-kotlin-module"
import { KtMutableMap } from "an-awesome-kotlin-module/kotlin-kotlin-stdlib"

consumeMutableMap(
    KtMutableMap.fromJsMap(new Map([["First", 1], ["Second", 2]]))
)
```

此功能适用于 Kotlin 的 `Set`、`Map`、`List` 集合类型及其对应的可变集合类型。

## Gradle

Kotlin 2.0.20 完全兼容 Gradle 6.8.3 至 8.6。它也支持 Gradle 8.7 和 8.8，只有一个例外：如果使用 Kotlin Multiplatform Gradle 插件，在多平台项目的 JVM 目标平台中调用 `withJava()` 函数时可能会看到弃用警告。我们计划尽快解决这个问题。

详情请参阅 [YouTrack](https://youtrack.jetbrains.com/issue/KT-66542/Gradle-JVM-target-with-withJava-produces-a-deprecation-warning) 中的相关问题。

你也可以使用更新的 Gradle 版本，最高可用到最新版，但可能会看到弃用警告，或遇到部分 Gradle 新功能无法正常工作的情况。

此版本开始弃用基于 JVM 历史文件的旧版增量编译方式，还引入了在项目间共享 JVM 构件的新方式。

### 弃用基于 JVM 历史文件的增量编译 {id=deprecated-incremental-compilation-based-on-jvm-history-files}

Kotlin 2.0.20 弃用了基于 JVM 历史文件的增量编译方式，改用自 Kotlin 1.8.20 起默认启用的新方案。

基于 JVM 历史文件的增量编译有一些限制，例如无法配合 [Gradle 构建缓存](https://docs.gradle.org/current/userguide/build_cache.html)使用，也不支持编译规避（compilation avoidance）。
新的增量编译方式克服了这些限制，自推出以来一直表现良好。

考虑到最近两个 Kotlin 大版本都已默认采用新的增量编译方式，Kotlin 2.0.20 弃用了 Gradle 属性 `kotlin.incremental.useClasspathSnapshot`。
因此，如果使用该属性停用新的增量编译方式，你会看到弃用警告。

### 在项目间以类文件的形式共享 JVM 构件的选项 {id=option-to-share-jvm-artifacts-between-projects-as-class-files}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)，
> 随时可能被移除或更改。请仅用于评估。
> 欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-61861/Gradle-Kotlin-compilations-depend-on-packed-artifacts) 中反馈使用体验。
> 使用时需选择加入（详见下文）。
>
{style="warning"}

Kotlin 2.0.20 引入了在项目间共享 Kotlin/JVM 编译输出（如 JAR 文件）的新方式。Gradle 的 `apiElements` 配置现在有一个次级变体，可以访问包含已编译 `.class` 文件的目录。配置后，项目在编译期间会直接使用该目录，无需请求压缩后的 JAR 构件。这样可以减少压缩和解压 JAR 文件的次数，在增量构建时尤为明显。

我们的测试表明，这种新方式可以提升 Linux 和 macOS 主机上的构建性能。
不过，受 Windows 处理文件 I/O 操作方式的影响，我们观察到 Windows 主机上的构建性能有所下降。

要试用这种新方式，请将以下属性添加到 `gradle.properties` 文件中：

```none
kotlin.jvm.addClassesVariant=true
```

默认情况下，该属性为 `false`，Gradle 中的 `apiElements` 变体会请求压缩后的 JAR 构件。

> Gradle 提供了一个相关属性，可用于纯 Java 项目。它让项目在编译期间**只**公开压缩后的 JAR 构件，不公开包含已编译 `.class` 文件的目录：
>
> ```none
> org.gradle.java.compile-classpath-packaging=true
> ```
>
> 有关此属性及其用途的更多信息，请参阅 Gradle 文档中的[大型多项目构建在 Windows 上性能显著下降](https://docs.gradle.org/current/userguide/java_library_plugin.html#sub:java_library_known_issues_windows_performance)。
>
{style="note"}

欢迎反馈使用这种新方式的体验。你是否注意到性能有所提升？
请在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-61861/Gradle-Kotlin-compilations-depend-on-packed-artifacts) 中留言告诉我们。

### 使 Kotlin Gradle 插件的依赖传递行为与 java-test-fixtures 插件保持一致 {id=aligned-dependency-behavior-of-kotlin-gradle-plugin-with-java-test-fixtures-plugin}

在 Kotlin 2.0.20 之前，如果项目使用了 [`java-test-fixtures` 插件](https://docs.gradle.org/current/userguide/java_testing.html#sec:java_test_fixtures)，Gradle 与 Kotlin Gradle 插件在依赖传递方式上存在差异。

Kotlin Gradle 插件按以下方式传递依赖：

* 将 `java-test-fixtures` 插件的 `implementation` 和 `api` 类型依赖传递到 `test` 源码集的编译类路径。
* 将主源码集的 `implementation` 和 `api` 类型依赖传递到 `java-test-fixtures` 插件的源码集的编译类路径。

而 Gradle 仅传递 `api` 类型的依赖。

这种行为差异导致某些项目在类路径中多次找到同一个资源文件。

从 Kotlin 2.0.20 开始，Kotlin Gradle 插件的行为与 Gradle 的 `java-test-fixtures` 插件保持一致，使用该插件或其他 Gradle 插件时都不会再出现此问题。

受此变更影响，`test` 和 `testFixtures` 源码集中的部分依赖项可能无法再访问。
如果遇到这种情况，请将依赖声明的类型从 `implementation` 改为 `api`，或为受影响的源码集添加新的依赖声明。

### 补上少数情况下编译任务缺失的构件生成任务依赖 {id=added-task-dependency-for-rare-cases-when-the-compile-task-lacks-one-on-an-artifact}

在 2.0.20 之前，我们发现在某些情况下，编译任务未声明对生成某个输入构件的任务的依赖。由于该构件有时能及时生成，有时却不能，依赖它的编译任务结果并不稳定。

为解决此问题，Kotlin Gradle 插件现在会在这些情况下自动添加所需的任务依赖。

我们发现，在极少数情况下，这一新行为可能引发循环依赖错误。
例如，如果存在多个编译单元，其中一个能看到另一个的所有内部声明，并且生成的构件依赖这两个编译任务的输出，就可能看到如下错误：

```none
FAILURE: Build failed with an exception.

What went wrong:
Circular dependency between the following tasks:
:lib:compileKotlinJvm
--- :lib:jvmJar
     \--- :lib:compileKotlinJvm (*)
(*) - details omitted (listed previously)
```

为了解决此循环依赖错误，我们新增了 Gradle 属性 `archivesTaskOutputAsFriendModule`。

此属性默认为 `true`，用于跟踪任务依赖。要让编译任务不再使用该构件，从而不再需要此任务依赖，请将以下内容添加到 `gradle.properties` 文件中：

```kotlin
kotlin.build.archivesTaskOutputAsFriendModule=false
```

详情请参阅 [YouTrack](https://youtrack.jetbrains.com/issue/KT-69330) 中的相关问题。

## Compose 编译器 {id=compose-compiler}

Kotlin 2.0.20 对 Compose 编译器做了多项改进。

### 修复 2.0.0 中引入的不必要重组问题 {id=fix-for-the-unnecessary-recompositions-issue-introduced-in-200}

在包含非 JVM 目标平台的多平台项目中，Compose 编译器 2.0.0 有时会错误推断类型的稳定性，导致不必要的重组，甚至无限重组。对于使用 Kotlin 2.0.0 开发的 Compose 应用，我们强烈建议将 Compose 编译器更新到 2.0.10 或更高版本。

即便你的应用是用 Compose 编译器 2.0.10 或更高版本构建的，如果使用了 2.0.0 版构建的依赖项，这些旧依赖项仍可能导致重组问题。
为避免此问题，请将依赖项更新到使用与应用相同版本的 Compose 编译器构建的版本。

### 配置编译器选项的新方式 {id=new-way-to-configure-compiler-options}

我们引入了新的选项配置机制，以避免频繁变动顶层参数。
在 `composeCompiler {}` 块中反复增删顶层配置项，给 Compose 编译器团队的测试工作带来了困难。
因此，强跳过模式、不可跳过组优化等选项现在改为通过 `featureFlags` 属性启用。
此属性将用于测试将来会默认启用的 Compose 编译器新选项。

这一变更也已应用于 Compose 编译器 Gradle 插件。今后请使用以下语法配置功能标志（这段代码会将所有默认值取反）：

```kotlin
composeCompiler {
    featureFlags = setOf(
        ComposeFeatureFlag.IntrinsicRemember.disabled(),
        ComposeFeatureFlag.OptimizeNonSkippingGroups,
        ComposeFeatureFlag.StrongSkipping.disabled()
    )
}
```

如果直接配置 Compose 编译器，请使用以下语法：

```text
-P plugin:androidx.compose.compiler.plugins.kotlin:featureFlag=IntrinsicRemember
```

因此，`enableIntrinsicRemember`、`enableNonSkippingGroupOptimization` 和 `enableStrongSkippingMode` 属性均已弃用。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-68651/Compose-provide-a-single-place-in-extension-to-configure-all-compose-flags) 中反馈对这一新方式的看法。

### 默认启用强跳过模式 {id=strong-skipping-mode-enabled-by-default}

Compose 编译器现在默认启用强跳过模式。

强跳过模式是 Compose 编译器的一项配置选项，它改变了判断哪些可组合函数可以跳过的规则。
启用强跳过模式后，带有不稳定参数的可组合函数也可以跳过。
强跳过模式还会自动记住可组合函数中使用的 Lambda 表达式，因此通常无需再用 `remember` 包装 Lambda 表达式来避免重组。

详情请参阅[强跳过模式文档](https://developer.android.com/develop/ui/compose/performance/stability/strongskipping)。

### 默认启用组合跟踪标记 {id=composition-trace-markers-enabled-by-default}

Compose 编译器 Gradle 插件中的 `includeTraceMarkers` 选项现在默认为 `true`，与编译器插件中的默认值一致。这样，你就可以在 Android Studio 的系统跟踪分析器中看到可组合函数。有关组合跟踪的详情，请参阅这篇 [Android Developers 博文](https://medium.com/androiddevelopers/jetpack-compose-composition-tracing-9ec2b3aea535)。

### 不可跳过组优化 {id=non-skipping-group-optimizations}

此版本新增了一个编译器选项。启用后，对于既不可跳过又不可重启的可组合函数，编译器不再在函数体外围生成组。这样可以减少内存分配，从而提升性能。
这是一个默认禁用的实验性选项，可以按[上文](#new-way-to-configure-compiler-options)所示使用 `OptimizeNonSkippingGroups` 功能标志启用。

此功能标志已可供更广泛的测试。如果启用此功能后遇到问题，请在 [Google 问题跟踪系统](https://goo.gle/compose-feedback)中报告。

### 抽象可组合函数支持默认参数 {id=support-for-default-parameters-in-abstract-composable-functions}

现在可以为抽象可组合函数添加默认参数。

以前，尽管这是合法的 Kotlin 代码，但 Compose 编译器会报错。
现在，Compose 编译器已支持这种写法，原有的限制也已解除。
这在为 `Modifier` 提供默认值时尤其有用：

```kotlin
abstract class Composables {
    @Composable
    abstract fun Composable(modifier: Modifier = Modifier)
}
```

在 2.0.20 中，为开放的可组合函数设置默认参数仍有限制。我们会在未来的版本中解决这一问题。

## 标准库 {id=standard-library}

标准库新增了对通用唯一标识符的实验性支持，还调整了
Base64 解码行为。

### Kotlin 通用标准库支持 UUID {id=support-for-uuids-in-the-common-kotlin-standard-library}

> 此功能处于[实验阶段](components-stability.md#stability-levels-explained)。
> 要选择加入，请使用 `@ExperimentalUuidApi` 注解或编译器选项 `-opt-in=kotlin.uuid.ExperimentalUuidApi`。
>
{style="warning"}

为解决唯一标识各个对象的问题，Kotlin 2.0.20 在通用标准库中引入了一个用于表示 [UUID（通用唯一标识符）](https://en.wikipedia.org/wiki/Universally_unique_identifier)的类。

此功能还提供了用于执行以下 UUID 相关操作的 API：

* 生成 UUID。
* 从字符串解析 UUID，以及将 UUID 格式化为字符串。
* 根据指定的 128 位值创建 UUID。
* 访问 UUID 的 128 个比特位。

以下代码示例演示了这些操作：

```kotlin
// Constructs a byte array for UUID creation
val byteArray = byteArrayOf(
    0x55, 0x0E, 0x84.toByte(), 0x00, 0xE2.toByte(), 0x9B.toByte(), 0x41, 0xD4.toByte(),
    0xA7.toByte(), 0x16, 0x44, 0x66, 0x55, 0x44, 0x00, 0x00
)

val uuid1 = Uuid.fromByteArray(byteArray)
val uuid2 = Uuid.fromULongs(0x550E8400E29B41D4uL, 0xA716446655440000uL)
val uuid3 = Uuid.parse("550e8400-e29b-41d4-a716-446655440000")

println(uuid1)
// 550e8400-e29b-41d4-a716-446655440000
println(uuid1 == uuid2)
// true
println(uuid2 == uuid3)
// true

// Accesses UUID bits
val version = uuid1.toLongs { mostSignificantBits, _ ->
    ((mostSignificantBits shr 12) and 0xF).toInt()
}
println(version)
// 4

// Generates a random UUID
val randomUuid = Uuid.random()

println(uuid1 == randomUuid)
// false
```

为了兼容使用 `java.util.UUID` 的 API，Kotlin/JVM 提供了 `.toJavaUuid()` 和 `.toKotlinUuid()` 两个扩展函数，用于在 `java.util.UUID` 和 `kotlin.uuid.Uuid` 之间转换。例如：

```kotlin
val kotlinUuid = Uuid.parseHex("550e8400e29b41d4a716446655440000")
// Converts Kotlin UUID to java.util.UUID
val javaUuid = kotlinUuid.toJavaUuid()

val javaUuid = java.util.UUID.fromString("550e8400-e29b-41d4-a716-446655440000")
// Converts Java UUID to kotlin.uuid.Uuid
val kotlinUuid = javaUuid.toKotlinUuid()
```

这项功能及其 API 支持在多个平台之间共享代码，简化了多平台软件开发。UUID 也非常适合难以生成唯一标识符的环境。

UUID 的典型应用场景包括：

* 为数据库记录分配唯一 ID。
* 生成 Web 会话标识符。
* 其他需要唯一标识或跟踪对象的场景。

### HexFormat 支持 minLength {id=support-for-minlength-in-hexformat}

> [`HexFormat`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-hex-format/) 类及其属性处于[实验阶段](components-stability.md#stability-levels-explained)。
> 要选择加入，请使用 `@OptIn(ExperimentalStdlibApi::class)` 注解或编译器选项 `-opt-in=kotlin.ExperimentalStdlibApi`。
>
{style="warning"}

Kotlin 2.0.20 为 [`NumberHexFormat`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-hex-format/-number-hex-format/) 类新增了 `minLength` 属性，可通过 [`HexFormat.number`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-hex-format/number.html) 访问。
你可以使用此属性指定数值的十六进制表示的最小位数，位数不足时在前面补零。此外，还可以使用 `removeLeadingZeros` 属性移除前导零：

```kotlin
fun main() {
    println(93.toHexString(HexFormat {
        number.minLength = 4
        number.removeLeadingZeros = true
    }))
    // "005d"
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-2-0-20-minlength-hexformat" validate="false"}

`minLength` 属性不影响解析。不过，现在解析时允许十六进制字符串的位数超出类型的宽度，前提是前面多出的数字全为零。

### Base64 解码器行为变更 {id=changes-to-the-base64-s-decoder-behavior}

> [`Base64` 类](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io.encoding/-base64/)及其相关功能处于[实验阶段](components-stability.md#stability-levels-explained)。
> 要选择加入，请使用 `@OptIn(ExperimentalEncodingApi::class)` 注解或编译器选项 `-opt-in=kotlin.io.encoding.ExperimentalEncodingApi`。
>
{style="warning"}

Kotlin 2.0.20 对 Base64 解码器的行为做了两项调整：

* [Base64 解码器现在要求使用填充](#the-base64-decoder-now-requires-padding)
* [新增用于配置填充的 `withPadding` 函数](#withpadding-function-for-padding-configuration)

#### Base64 解码器现在要求使用填充 {id=the-base64-decoder-now-requires-padding}

Base64 编码器现在默认添加填充，解码器则要求输入包含必要的填充，并禁止填充位为非零值。

#### 使用 withPadding 函数配置填充 {id=withpadding-function-for-padding-configuration}

新增的 `.withPadding()` 函数让你可以控制 Base64 编码和解码时的填充行为：

```kotlin
val base64 = Base64.UrlSafe.withPadding(Base64.PaddingOption.ABSENT_OPTIONAL)
```

使用此函数可以创建具有不同填充选项的 `Base64` 实例：

| `PaddingOption` | 编码时 | 解码时 |
|--------------------|--------------|---------------------|
| `PRESENT` | 添加填充 | 必须有填充 |
| `ABSENT` | 省略填充 | 不允许有填充 |
| `PRESENT_OPTIONAL` | 添加填充 | 填充可选 |
| `ABSENT_OPTIONAL` | 省略填充 | 填充可选 |

你可以创建具有不同填充选项的 `Base64` 实例，用它们对数据进行编码和解码：

```kotlin
import kotlin.io.encoding.Base64
import kotlin.io.encoding.ExperimentalEncodingApi

@OptIn(ExperimentalEncodingApi::class)
fun main() {
    // Example data to encode
    val data = "fooba".toByteArray()

    // Creates a Base64 instance with URL-safe alphabet and PRESENT padding
    val base64Present = Base64.UrlSafe.withPadding(Base64.PaddingOption.PRESENT)
    val encodedDataPresent = base64Present.encode(data)
    println("Encoded data with PRESENT padding: $encodedDataPresent")
    // Encoded data with PRESENT padding: Zm9vYmE=

    // Creates a Base64 instance with URL-safe alphabet and ABSENT padding
    val base64Absent = Base64.UrlSafe.withPadding(Base64.PaddingOption.ABSENT)
    val encodedDataAbsent = base64Absent.encode(data)
    println("Encoded data with ABSENT padding: $encodedDataAbsent")
    // Encoded data with ABSENT padding: Zm9vYmE

    // Decodes the data back
    val decodedDataPresent = base64Present.decode(encodedDataPresent)
    println("Decoded data with PRESENT padding: ${String(decodedDataPresent)}")
    // Decoded data with PRESENT padding: fooba

    val decodedDataAbsent = base64Absent.decode(encodedDataAbsent)
    println("Decoded data with ABSENT padding: ${String(decodedDataAbsent)}")
    // Decoded data with ABSENT padding: fooba
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-2-0-20-base64-decoder" validate="false"}

## 文档更新 {id=documentation-updates}

Kotlin 文档有以下重要更新：

* 改进了[标准输入页面](standard-input.md)——了解如何使用 Java Scanner 和 `readln()`。
* 改进了 [K2 编译器迁移指南](k2-compiler-migration-guide.md)——了解性能改进、与 Kotlin 库的兼容性，以及如何处理自定义编译器插件。
* 改进了[异常页面](exceptions.md)——了解异常以及如何抛出和捕获异常。
* 改进了[在 JVM 上使用 JUnit 测试代码的教程](jvm-test-using-junit.md)——学习如何使用 JUnit 创建测试。
* 改进了[与 Swift/Objective-C 互操作的页面](native-objc-interop.md)——了解如何在 Swift/Objective-C 代码中使用 Kotlin 声明，以及如何在 Kotlin 代码中使用 Objective-C 声明。
* 改进了 [Swift 包导出配置页面](https://kotlinlang.org/docs/multiplatform/multiplatform-spm-export.html)——了解如何配置 Kotlin/Native 输出，使其可供 Swift 包管理器的依赖项使用。

## 安装 Kotlin 2.0.20 {id=install-kotlin-2020}

从 IntelliJ IDEA 2023.3 和 Android Studio Iguana（2023.2.1）Canary 15 开始，Kotlin 插件作为内置插件随 IDE 一起分发。因此，你无法再从 JetBrains Marketplace 安装该插件。

要更新到新版 Kotlin，请在构建脚本中将 [Kotlin 版本改为](releases.md#update-to-a-new-kotlin-version) 2.0.20。
