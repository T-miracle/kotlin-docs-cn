[//]: # (title: Android 源码集布局)

Kotlin 1.8.0 引入了新的 Android 源码集布局，并在 1.9.0 中将其设为默认布局。本指南介绍新旧布局的主要区别，以及如何将项目迁移到新布局。

> 只需采纳适用于你项目的建议即可。
>
{style="tip"}

## 检查兼容性 {id="check-the-compatibility"}

新布局要求使用 Android Gradle 插件 7.0 或更高版本，Android Studio 从 2022.3 起支持新布局。请检查当前使用的 Android Gradle 插件版本，必要时进行升级。

## 重命名 Kotlin 源码集 {id="rename-kotlin-source-sets"}

如果适用，请按照以下格式重新命名你项目中的源码集：

| 旧源码集布局             | 新源码集布局               |
|----------------------------------------|-------------------------------------|
| `targetName` + `AndroidSourceSet.name` | `targetName` + `AndroidVariantType` |

`{AndroidSourceSet.name}` 会按如下方式映射到 `{KotlinSourceSet.name}`：

|             | 旧源码集布局 | 新源码集布局          |
|-------------|----------------------------|--------------------------------|
| main        | androidMain                | androidMain                    |
| test        | androidTest                | android<b>Unit</b>Test         |
| androidTest | android<b>Android</b>Test  | android<b>Instrumented</b>Test |

## 移动源文件 {id="move-source-files"}

如果适用，请将你的源文件按照以下格式移动到新的目录中：

| 旧源码集布局                            | 新源码集布局               |
|-------------------------------------------------------|-------------------------------------|
| 额外包含 `/kotlin` 源码目录 | `src/{KotlinSourceSet.name}/kotlin` |

`{AndroidSourceSet.name}` 与 `{SourceDirectories included}` 之间的对应关系如下：

|             | 旧源码集布局                                    | 新源码集布局                                                                             |
|-------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------|
| main        | src/androidMain/kotlin<br/>src/main/kotlin<br/>src/main/java  | src/androidMain/kotlin<br/>src/main/kotlin<br/>src/main/java                                      |
| test        | src/androidTest/kotlin<br/>src/test/kotlin<br/>src/test/java  | src/android<b>Unit</b>Test/kotlin<br/>src/test/kotlin<br/>src/test/java                           |
| androidTest | src/android<b>Android</b>Test/kotlin<br/>src/androidTest/java | src/android<b>Instrumented</b>Test/kotlin<br/>src/androidTest/java, <b>src/androidTest/kotlin</b> |

## 移动 AndroidManifest.xml 文件 {id="move-the-androidmanifest-xml-file"}

如果你的项目中已经有 `AndroidManifest.xml` 文件，那么请按照以下格式将其移动到新的目录中：

| 旧源码集布局                             | 新源码集布局                                 |
|--------------------------------------------------------|-------------------------------------------------------|
| src/{<b>Android</b>SourceSet.name}/AndroidManifest.xml | src/{<b>Kotlin</b>SourceSet.name}/AndroidManifest.xml |

`{AndroidSourceSet.name}` 与 `{AndroidManifest.xml location}` 之间的对应关系如下：

|       | 旧源码集布局    | 新源码集布局                       |
|-------|-------------------------------|---------------------------------------------|
| main  | src/main/AndroidManifest.xml  | src/<b>android</b>Main/AndroidManifest.xml  |
| debug | src/debug/AndroidManifest.xml | src/<b>android</b>Debug/AndroidManifest.xml |

## 检查 Android 插桩测试与通用测试的关系 {id="check-the-relationship-between-android-and-common-tests"}

新的 Android 源码集布局改变了 Android 插桩测试（新布局中改名为 `androidInstrumentedTest`）与通用测试之间的关系。

以前，`androidAndroidTest` 默认通过 `dependsOn` 依赖 `commonTest`。这意味着：

* `androidAndroidTest` 可以访问 `commonTest` 中的代码。
* 对于 `commonTest` 中定义的 `expect` 方法，必须在 `androidAndroidTest` 中提供相应的 `actual` 实现。
* `commonTest` 中声明的测试也会作为 Android 插桩测试运行。

新布局默认不添加这种 `dependsOn` 关系。要保留以前的行为，请在 `build.gradle.kts` 文件中手动声明该关系：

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

## 调整 Android 变体的配置 {id="adjust-the-implementation-of-android-flavors"}

以前，Kotlin Gradle 插件会自动为 Android 源码集创建相应的 Kotlin 源码集，包括 `debug` 和 `release` 等构建类型以及 `demo` 和 `full` 等自定义产品变种。你可以使用 `val androidDebug by getting { ... }` 等表达式访问这些源码集。

新布局使用 Android 的 [`onVariants`](https://developer.android.com/reference/tools/gradle-api/8.0/com/android/build/api/variant/AndroidComponentsExtension#onVariants(com.android.build.api.variant.VariantSelector,kotlin.Function1)) 回调创建源码集。此时上述表达式可能失效，导致 `org.gradle.api.UnknownDomainObjectException: KotlinSourceSet with name 'androidDebug' not found` 等错误。

为了解决这个问题，请在 `build.gradle.kts` 文件中使用新的 `invokeWhenCreated()` API：

```kotlin
kotlin {
// ...
    @OptIn(ExperimentalKotlinGradlePluginApi::class)
    sourceSets.invokeWhenCreated("androidFreeDebug") {
// ...
    }
}
```
