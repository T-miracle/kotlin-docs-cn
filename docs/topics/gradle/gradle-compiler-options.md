[//]: # (title: Kotlin Gradle 插件中的编译器选项)

每个 Kotlin 发行版都包含面向受支持目标的编译器，可以生成 JVM 字节码、JavaScript 代码以及[受支持平台](native-overview.md#target-platforms)的原生二进制文件。

以下工具会调用这些编译器：
* IDE，在你点击 Kotlin 项目的 __Compile__ 或 __Run__ 按钮时。
* Gradle，在你通过控制台或 IDE 运行 `gradle build` 时。
* Maven，在你通过控制台或 IDE 运行 `mvn compile` 或 `mvn test-compile` 时。

你也可以按照[使用命令行编译器](command-line.md)教程中的说明，在命令行手动运行 Kotlin 编译器。

## 如何定义选项 {id=how-to-define-options}

Kotlin 编译器提供了许多选项，用于调整编译过程。

使用 Gradle DSL 可以全面配置编译器选项。这种方式适用于 [Kotlin 多平台](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#compiler-options)项目和 [JVM/Android](#target-the-jvm) 项目。

使用 Gradle DSL 时，可以在构建脚本的三个层级配置编译器选项：
* **[扩展层级](#extension-level)**，在 `kotlin {}` 块中为所有目标和共享源码集配置选项。
* **[目标层级](#target-level)**，在特定目标的配置块中设置选项。
* **[编译单元层级](#compilation-unit-level)**，通常在具体的编译任务中配置选项。

![Kotlin 编译器选项的层级](compiler-options-levels.svg){width=700}

较高层级的设置用作较低层级的约定值（默认值）：

* 扩展层级的编译器选项为目标层级提供默认值，也适用于 `commonMain`、`nativeMain` 和 `commonTest` 等共享源码集。
* 目标层级的编译器选项为编译单元（任务）层级提供默认值，例如 `compileKotlinJvm` 和 `compileTestKotlinJvm` 任务的选项。

反过来，较低层级的配置会覆盖较高层级的相应设置：

* 任务层级的编译器选项覆盖目标层级或扩展层级的相应配置。
* 目标层级的编译器选项覆盖扩展层级的相应配置。

要确认编译时实际采用了哪个层级的参数，请将 Gradle 的[日志级别](https://docs.gradle.org/current/userguide/logging.html)设为 `DEBUG`。对于 JVM 和 JS/Wasm 任务，在日志中搜索 `"Kotlin compiler args:"`。对于 Native 任务，搜索 `"Arguments ="`。

> 如果你是第三方插件作者，建议在项目层级应用配置，以免出现设置相互覆盖的问题。为此，可以使用新的 [Kotlin 插件 DSL 扩展类型](whatsnew21.md#new-api-for-kotlin-gradle-plugin-extensions)。建议在插件文档中明确说明相关配置。
>
{style="tip"}

### 扩展层级 {id=extension-level}

可以在顶层的 `compilerOptions {}` 块中为所有目标和共享源码集配置通用的编译器选项：

```kotlin
kotlin {
    compilerOptions {
        optIn.add("kotlin.RequiresOptIn")
    }
}
```

### 目标层级 {id=target-level}

可以在 `target {}` 块内的 `compilerOptions {}` 块中为 JVM/Android 目标配置编译器选项：

```kotlin
kotlin {
    target {
        compilerOptions {
            optIn.add("kotlin.RequiresOptIn")
        }
    }
}
```

在 Kotlin 多平台项目中，可以在特定目标的配置块内设置编译器选项，例如 `jvm { compilerOptions {}}`。详情请参阅[多平台 Gradle DSL 参考](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)。

### 编译单元层级 {id=compilation-unit-level}

在任务配置内添加 `compilerOptions {}` 块，可以为特定编译单元或任务配置编译器选项：

```kotlin
tasks.named<KotlinJvmCompile>("compileKotlin") {
    compilerOptions {
        optIn.add("kotlin.RequiresOptIn")
    }
}
```

你还可以通过 `KotlinCompilation` 在编译单元层级访问和配置编译器选项：

```kotlin
kotlin {
    target {
        val main by compilations.getting {
            compileTaskProvider.configure {
                compilerOptions {
                    optIn.add("kotlin.RequiresOptIn")
                }
            }
        }
    }
}
```

如果要配置 JVM/Android 和 [Kotlin 多平台](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)以外的其他目标插件，请使用相应 Kotlin 编译任务的 `compilerOptions {}`。以下示例分别展示了使用 Kotlin DSL 和 Groovy DSL 的配置方式：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.named("compileKotlin", org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask::class.java) {
    compilerOptions {
        apiVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_2_0)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.named('compileKotlin', org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask.class) {
    compilerOptions {
        apiVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.KOTLIN_2_0)
    }
}
```

</tab>
</tabs>

### 从 `kotlinOptions {}` 迁移到 `compilerOptions {}` {id=migrate-from-kotlinoptions-to-compileroptions initial-collapse-state="collapsed" collapsible="true"}

在 Kotlin 2.2.0 之前，你可以使用 `kotlinOptions {}` 块配置编译器选项。由于 `kotlinOptions {}` 块从 Kotlin 2.0.0 起已弃用，本节将介绍如何迁移构建脚本，改用 `compilerOptions {}` 块：

* [集中配置编译器选项并使用明确的类型](#centralize-compiler-options-and-use-types)
* [替换 `android.kotlinOptions`](#migrate-away-from-android-kotlinoptions)
* [迁移 `freeCompilerArgs`](#migrate-freecompilerargs)

#### 集中配置编译器选项并使用明确的类型 {id=centralize-compiler-options-and-use-types}

尽量在[扩展层级](#extension-level)统一配置编译器选项，再在[编译单元层级](#compilation-unit-level)为特定任务覆盖相应的选项。

在 `compilerOptions {}` 块中，不能直接用字符串表示需要特定类型的选项，必须先将它们转换为相应类型的值。例如，假设原有配置如下：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("jvm") version "%kotlinVersion%"
}

tasks.withType<KotlinCompile>().configureEach {
    kotlinOptions {
        jvmTarget = "%jvmLTSVersionSupportedByKotlin%"
        languageVersion = "%languageVersion%"
        apiVersion = "%apiVersion%"
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
plugins {
    id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
}

tasks.withType(KotlinCompile).configureEach {
    kotlinOptions {
        jvmTarget = '%jvmLTSVersionSupportedByKotlin%'
        languageVersion = '%languageVersion%'
        apiVersion = '%apiVersion%'
    }
}
```

</tab>
</tabs>

迁移后的配置如下：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.dsl.JvmTarget
import org.jetbrains.kotlin.gradle.dsl.KotlinVersion

plugins {
    kotlin("jvm") version "%kotlinVersion%"
}

kotlin {
    // Extension level
    compilerOptions {
        jvmTarget = JvmTarget.fromTarget("%jvmLTSVersionSupportedByKotlin%")
        languageVersion = KotlinVersion.fromVersion("%languageVersion%")
        apiVersion = KotlinVersion.fromVersion("%apiVersion%")
    }
}

// Example of overriding at compilation unit level
tasks.named<KotlinJvmCompile>("compileKotlin") {
    compilerOptions {
        apiVersion = KotlinVersion.fromVersion("%apiVersion%")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
import org.jetbrains.kotlin.gradle.dsl.JvmTarget
import org.jetbrains.kotlin.gradle.dsl.KotlinVersion

plugins {
    id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
}

kotlin {
    // Extension level
    compilerOptions {
        jvmTarget = JvmTarget.fromTarget("%jvmLTSVersionSupportedByKotlin%")
        languageVersion = KotlinVersion.fromVersion("%languageVersion%")
        apiVersion = KotlinVersion.fromVersion("%apiVersion%")
    }
}

// Example of overriding at compilation unit level
tasks.named("compileKotlin", KotlinJvmCompile).configure {
    compilerOptions {
        apiVersion = KotlinVersion.fromVersion("%apiVersion%")
    }
}
```

</tab>
</tabs>

#### 替换 `android.kotlinOptions` {id=migrate-away-from-android-kotlinoptions}

如果构建脚本此前使用了 `android.kotlinOptions`，请在扩展层级或目标层级改用 `kotlin.compilerOptions`。

例如，假设 Android 项目的原有配置如下：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    id("com.android.application")
    kotlin("android")
}

android {
    kotlinOptions {
        jvmTarget = "%jvmLTSVersionSupportedByKotlin%"
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
}

android {
    kotlinOptions {
        jvmTarget = '%jvmLTSVersionSupportedByKotlin%'
    }
}
```
</tab>
</tabs>

将其更新为：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    id("com.android.application")
    kotlin("android")
}

kotlin {
    compilerOptions {
        jvmTarget = JvmTarget.fromTarget("%jvmLTSVersionSupportedByKotlin%")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
plugins {
    id 'com.android.application'
    id 'org.jetbrains.kotlin.android'
}

kotlin {
    compilerOptions {
        jvmTarget = JvmTarget.fromTarget("%jvmLTSVersionSupportedByKotlin%")
    }
}
```

</tab>
</tabs>

再以包含 Android 目标的 Kotlin 多平台项目为例，假设原有配置如下：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("multiplatform")
    id("com.android.application")
}

kotlin {
    androidTarget {
        compilations.all {
            kotlinOptions.jvmTarget = "%jvmLTSVersionSupportedByKotlin%"
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
plugins {
    id 'org.jetbrains.kotlin.multiplatform'
    id 'com.android.application'
}

kotlin {
    androidTarget {
        compilations.all {
            kotlinOptions {
                jvmTarget = '%jvmLTSVersionSupportedByKotlin%'
            }
        }
    }
}
```

</tab>
</tabs>

将其更新为：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("multiplatform")
    id("com.android.application")
}

kotlin {
    androidTarget {
        compilerOptions {
            jvmTarget = JvmTarget.fromTarget("%jvmLTSVersionSupportedByKotlin%")
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
plugins {
    id 'org.jetbrains.kotlin.multiplatform'
    id 'com.android.application'
}

kotlin {
    androidTarget {
        compilerOptions {
            jvmTarget = JvmTarget.fromTarget("%jvmLTSVersionSupportedByKotlin%")
        }
    }
}
```

</tab>
</tabs>

#### 迁移 `freeCompilerArgs` {id=migrate-freecompilerargs}

* 将所有 `+=` 操作替换为 `add()` 或 `addAll()` 函数调用。
* 如果使用了 `-opt-in` 编译器选项，请查阅 [KGP API 参考](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/)。如果已有专用 DSL，请改用对应的 DSL。
* 将所有使用 `-progressive` 编译器选项的地方改为使用专用 DSL `progressiveMode.set(true)`。
* 将所有使用 `-Xjvm-default` 编译器选项的地方改为[使用专用 DSL](gradle-compiler-options.md#attributes-specific-to-jvm) `jvmDefault.set()`。选项的对应关系如下：

  | 迁移前 | 迁移后 |
  |-----------------------------------|---------------------------------------------------|
  | `-Xjvm-default=all-compatibility` | `jvmDefault.set(JvmDefaultMode.ENABLE)`           |
  | `-Xjvm-default=all`               | `jvmDefault.set(JvmDefaultMode.NO_COMPATIBILITY)` | 
  | `-Xjvm-default=disable`           | `jvmDefault.set(JvmDefaultMode.DISABLE)`          |

例如，假设原有配置如下：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlinOptions {
    freeCompilerArgs += "-opt-in=kotlin.RequiresOptIn"
    freeCompilerArgs += listOf("-Xcontext-parameters", "-Xinline-classes", "-progressive", "-Xjvm-default=all")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
kotlinOptions {
    freeCompilerArgs += "-opt-in=kotlin.RequiresOptIn"
    freeCompilerArgs += ["-Xcontext-parameters", "-Xinline-classes", "-progressive", "-Xjvm-default=all"]
}
```

</tab>
</tabs>

迁移为：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    compilerOptions {
        optIn.add("kotlin.RequiresOptIn")
        freeCompilerArgs.addAll(listOf("-Xcontext-parameters", "-Xinline-classes"))
        progressiveMode.set(true)
        jvmDefault.set(JvmDefaultMode.NO_COMPATIBILITY)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```kotlin
kotlin {
    compilerOptions {
        optIn.add("kotlin.RequiresOptIn")
        freeCompilerArgs.addAll(["-Xcontext-parameters", "-Xinline-classes"])
        progressiveMode.set(true)
        jvmDefault.set(JvmDefaultMode.NO_COMPATIBILITY)
    }
}
```

</tab>
</tabs>

## 面向 JVM 编译 {id=target-the-jvm}

[如前所述](#how-to-define-options)，你可以在扩展、目标和编译单元（任务）三个层级为 JVM/Android 项目设置编译器选项。

默认的 JVM 编译任务中，`compileKotlin` 用于生产代码，`compileTestKotlin` 用于测试代码。自定义源码集的编译任务按 `compile<Name>Kotlin` 模式命名。

要查看 Android 编译任务列表，请在终端中运行 `gradlew tasks --all` 命令，然后在 `Other tasks` 组中查找名称符合 `compile*Kotlin` 模式的任务。

有两点需要注意：

* `kotlin.compilerOptions` 会配置项目中的每一个 Kotlin 编译任务。
* 可以使用 `tasks.named<KotlinJvmCompile>("compileKotlin") { }` 或 `tasks.withType<KotlinJvmCompile>().configureEach { }` 覆盖 `kotlin.compilerOptions` DSL 应用的配置。

## 面向 JavaScript 编译 {id=target-javascript}

JavaScript 编译任务中，`compileKotlinJs` 用于生产代码，`compileTestKotlinJs` 用于测试代码，自定义源码集的任务按 `compile<Name>KotlinJs` 模式命名。

要配置单个任务，请使用它的名称：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

val compileKotlin: KotlinCompilationTask<*> by tasks

compileKotlin.compilerOptions.suppressWarnings.set(true)
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named('compileKotlin', KotlinCompilationTask) {
    compilerOptions {
        suppressWarnings = true
    }
}
```

</tab>
</tabs>

请注意，使用 Gradle Kotlin DSL 时，应先从项目的 `tasks` 中获取任务。

对于 JS 目标和通用目标，请分别使用 `Kotlin2JsCompile` 和 `KotlinCompileCommon` 类型。

要查看 JavaScript 编译任务列表，请在终端中运行 `gradlew tasks --all` 命令，然后在 `Other tasks` 组中查找名称符合 `compile*KotlinJs` 模式的任务。

## 所有 Kotlin 编译任务 {id=all-kotlin-compilation-tasks}

也可以统一配置项目中的所有 Kotlin 编译任务：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named<KotlinCompilationTask<*>>("compileKotlin").configure {
    compilerOptions { /*...*/ }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named('compileKotlin', KotlinCompilationTask) {
    compilerOptions { /*...*/ }
}
```

</tab>
</tabs>

## 所有编译器选项 {id=all-compiler-options}

以下是 Kotlin Gradle 插件提供的 Kotlin 编译器选项完整列表：

### 通用属性 {id=common-attributes}

| 名称 | 说明 | 可选值 | 默认值 |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------|---------------|
| `allWarningsAsErrors` | 将所有警告视为错误。 |  | false |
| `apiVersion` | 控制代码可以使用哪些 Kotlin API。详见 [`-api-version`](compiler-reference.md#api-version-version)。 | "2.2", "2.3", "2.4", "2.5", "2.6" （实验性） |  |
| `extraWarnings` | 设为 `true` 时，启用针对[声明、表达式和类型的额外编译器检查](whatsnew21.md#extra-compiler-checks)，并通过警告报告问题。 | `true`, `false` | `false` |
| `freeCompilerArgs` | 额外的编译器参数列表，也可以包含实验性 `-X` 参数。参阅[示例](#example-of-additional-arguments-usage-via-freecompilerargs)。 |  | [] |
| `languageVersion` | 控制编译时可以使用哪些 Kotlin 语言特性和语法。详见 [`-language-version`](compiler-reference.md#language-version-version)。 | "2.2", "2.3", "2.4", "2.5", "2.6" （实验性） |  |
| `optIn` | 配置[选择启用 API 的编译器参数](opt-in-requirements.md)列表。 | `listOf( /* opt-ins */ )` | `emptyList()` |
| `progressiveMode` | 启用[渐进式编译器模式](whatsnew13.md#progressive-mode)。 | `true`, `false` | `false` |
| `suppressWarnings` | 不生成警告。 |  | false |
| `verbose` | 启用详细日志输出。仅在 [Gradle 启用了调试日志级别](https://docs.gradle.org/current/userguide/logging.html)时生效。 |  | false |

> 我们计划在后续版本中弃用 `freeCompilerArgs` 属性。如果 Kotlin Gradle DSL 缺少你需要的选项，请[提交问题](https://youtrack.jetbrains.com/newissue?project=kt)。
>
{style="warning"}

#### 使用 `freeCompilerArgs` 传递额外参数的示例 {id=example-of-additional-arguments-usage-via-freecompilerargs collapsible="true"}

可以使用 `freeCompilerArgs` 属性传入额外的编译器参数，包括实验性参数。可以添加单个参数，也可以添加参数列表：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

kotlin {
    compilerOptions {
        // Specifies the version of the Kotlin API and the JVM target
        apiVersion.set(KotlinVersion.%gradleLanguageVersion%)
        jvmTarget.set(JvmTarget.JVM_1_8)
        
        // Single experimental argument
        freeCompilerArgs.add("-Xexport-kdoc")

        // Single additional argument
        freeCompilerArgs.add("-Xno-param-assertions")

        // Resolves an additional root module on the module path
        freeCompilerArgs.add("-Xadd-modules=jdk.incubator.vector")

        // List of arguments
        freeCompilerArgs.addAll(
            listOf(
                "-Xno-receiver-assertions",
                "-Xno-call-assertions"
            )
        ) 
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named('compileKotlin', KotlinCompilationTask) {
    compilerOptions {
        // Specifies the version of the Kotlin API and the JVM target
        apiVersion = KotlinVersion.%gradleLanguageVersion%
        jvmTarget = JvmTarget.JVM_1_8
        
        // Single experimental argument
        freeCompilerArgs.add("-Xexport-kdoc")
        
        // Single additional argument, can be a key-value pair
        freeCompilerArgs.add("-Xno-param-assertions")
        
        // Resolves an additional root module on the module path
        freeCompilerArgs.add("-Xadd-modules=jdk.incubator.vector")

        // List of arguments
        freeCompilerArgs.addAll(["-Xno-receiver-assertions", "-Xno-call-assertions"])
    }
}
```

</tab>
</tabs>

> `freeCompilerArgs` 属性在[扩展](#extension-level)、[目标](#target-level)和[编译单元（任务）](#compilation-unit-level)三个层级均可使用。
>
{style="tip"}

#### 设置 `languageVersion` 的示例 {id=example-of-setting-languageversion initial-collapse-state="collapsed" collapsible="true"}

使用以下语法设置语言版本：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    compilerOptions {
        languageVersion.set(org.jetbrains.kotlin.gradle.dsl.KotlinVersion.%gradleLanguageVersion%)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks
    .withType(org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask.class)
    .configureEach {
        compilerOptions.languageVersion =
            org.jetbrains.kotlin.gradle.dsl.KotlinVersion.%gradleLanguageVersion%
    }
```

</tab>
</tabs>

有些属性使用自定义类型。详情请参阅[编译器选项的类型](#types-for-compiler-options)。

### JVM 专属属性 {id=attributes-specific-to-jvm}

| 名称 | 说明 | 可选值 | 默认值 |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| `javaParameters` | 为 Java 1.8 反射生成方法参数的元数据。 |  | false |
| `jvmTarget` | 生成的 JVM 字节码的目标版本。 | "1.8"、"9"、"10"、…、"25"、"26"。另见[编译器选项的类型](#types-for-compiler-options)。 | "%defaultJvmTargetVersion%" |
| `jvmTargetValidationMode` | <list><li>验证 Kotlin 和 Java 之间的 [JVM 目标兼容性](gradle-configure-project.md#check-for-jvm-target-compatibility-of-related-compile-tasks)。</li><li>该属性用于 `KotlinCompile` 类型的任务。</li></list> | `WARNING`, `ERROR`, `IGNORE` | `ERROR` |
| `jvmDefault` | 控制如何将接口中声明的函数编译为 JVM 上的默认方法。 | `ENABLE`, `NO_COMPATIBILITY`, `DISABLE` | `ENABLE` |
| `noJdk` | 不自动将 Java 运行时添加到类路径。 |  | false |
| `-Xadd-modules` | （实验性）除初始模块外，还解析指定的根模块。设为 `ALL-MODULE-PATH` 时会解析模块路径上的所有模块。 | 通过 [`freeCompilerArgs`](#example-of-additional-arguments-usage-via-freecompilerargs) 传入用逗号分隔的模块名或 `ALL-MODULE-PATH`。 | |

### JavaScript 专属属性 {id=attributes-specific-to-javascript}

| 名称 | 说明 | 可选值 | 默认值 |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------|
| `friendModulesDisabled` | 禁用内部声明的导出。 |  | `false` |
| `main` | 指定程序执行时是否调用 `main` 函数。 | `JsMainFunctionExecutionMode.CALL`, `JsMainFunctionExecutionMode.NO_CALL` | `JsMainFunctionExecutionMode.CALL` |
| `moduleKind` | 编译器生成的 JavaScript 模块的类型。 | `JsModuleKind.MODULE_AMD`, `JsModuleKind.MODULE_PLAIN`, `JsModuleKind.MODULE_ES`, `JsModuleKind.MODULE_COMMONJS`, `JsModuleKind.MODULE_UMD` | `null` |
| `sourceMap` | 生成源映射文件（source map）。 |  | `false` |
| `sourceMapEmbedSources` | 将源文件嵌入源映射文件。 | `JsSourceMapEmbedMode.SOURCE_MAP_SOURCE_CONTENT_INLINING`, `JsSourceMapEmbedMode.SOURCE_MAP_SOURCE_CONTENT_NEVER`, `JsSourceMapEmbedMode.SOURCE_MAP_SOURCE_CONTENT_ALWAYS` | `null` |
| `sourceMapNamesPolicy` | 将 Kotlin 代码中声明的变量名和函数名添加到源映射文件。具体行为请参阅[编译器参考](compiler-reference.md#source-map-names-policy-simple-names-fully-qualified-names-no)。 | `JsSourceMapNamesPolicy.SOURCE_MAP_NAMES_POLICY_FQ_NAMES`, `JsSourceMapNamesPolicy.SOURCE_MAP_NAMES_POLICY_SIMPLE_NAMES`, `JsSourceMapNamesPolicy.SOURCE_MAP_NAMES_POLICY_NO` | `null` |
| `sourceMapPrefix` | 为源映射文件中的路径添加指定前缀。 |  | `null` |
| `target` | 为指定的 ECMAScript 版本生成 JavaScript 文件。 | `"es5"`, `"es2015"`, `"es2020"` | `"es5"` |
| `useEsClasses` | 允许生成的 JavaScript 代码使用 ES2015 类。目标版本为 ES2015 和 ES2020 时默认启用。 |  | `null` |

### 编译器选项的类型 {id=types-for-compiler-options}

部分 `compilerOptions` 选项使用自定义类型来代替 `String`：

| 选项 | 类型 | 示例 |
|------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| `apiVersion` 和 `languageVersion` | [`KotlinVersion`](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/KotlinVersion.kt)                             | `compilerOptions.languageVersion.set(KotlinVersion.%gradleLanguageVersion%)`                         |
| `jvmTarget`                        | [`JvmTarget`](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JvmTarget.kt)                                     | `compilerOptions.jvmTarget.set(JvmTarget.JVM_11)`                                                    |
| `main`                             | [`JsMainFunctionExecutionMode`](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JsMainFunctionExecutionMode.kt) | `compilerOptions.main.set(JsMainFunctionExecutionMode.NO_CALL)`                                      |
| `moduleKind`                       | [`JsModuleKind`](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JsModuleKind.kt)                               | `compilerOptions.moduleKind.set(JsModuleKind.MODULE_ES)`                                             |
| `sourceMapEmbedSources`            | [`JsSourceMapEmbedMode`](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JsSourceMapEmbedMode.kt)               | `compilerOptions.sourceMapEmbedSources.set(JsSourceMapEmbedMode.SOURCE_MAP_SOURCE_CONTENT_INLINING)` |
| `sourceMapNamesPolicy`             | [`JsSourceMapNamesPolicy`](https://github.com/JetBrains/kotlin/blob/master/libraries/tools/kotlin-gradle-compiler-types/src/generated/kotlin/org/jetbrains/kotlin/gradle/dsl/JsSourceMapNamesPolicy.kt)           | `compilerOptions.sourceMapNamesPolicy.set(JsSourceMapNamesPolicy.SOURCE_MAP_NAMES_POLICY_FQ_NAMES)`  |

## 下一步 {id=what-s-next}

继续了解以下主题：
* [Kotlin 多平台 DSL 参考](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)。
* [增量编译、缓存支持、构建报告和 Kotlin 守护进程](gradle-compilation-and-caches.md)。
* [Gradle 基础知识和具体用法](https://docs.gradle.org/current/userguide/userguide.html)。
* [Gradle 插件变体支持](gradle-plugin-variants.md)。
