[//]: # (title: Compose 编译器选项 DSL)

Compose 编译器 Gradle 插件提供了用于配置各项编译器选项的 DSL。在应用该插件的模块中，打开 `build.gradle.kts` 文件，在 `composeCompiler {}` 块中配置编译器。

你可以指定两类选项：

* 常规编译器设置。每个项目都可以根据需要启用或停用这些设置。
* 功能开关。用于启用或停用新的实验性功能，这些功能预计最终会成为标准功能。

在 Compose 编译器 Gradle 插件的 API 参考中，可以查看[可用的常规设置](https://kotlinlang.org/api/kotlin-gradle-plugin/compose-compiler-gradle-plugin/org.jetbrains.kotlin.compose.compiler.gradle/-compose-compiler-gradle-plugin-extension/)和[支持的功能开关](https://kotlinlang.org/api/kotlin-gradle-plugin/compose-compiler-gradle-plugin/org.jetbrains.kotlin.compose.compiler.gradle/-compose-feature-flag/-companion/)。

配置示例如下：

```kotlin
composeCompiler {
    includeSourceInformation = true

    featureFlags = setOf(
        ComposeFeatureFlag.PausableComposition.disabled(),
        ComposeFeatureFlag.OptimizeNonSkippingGroups
    )
}
```

> 在 Kotlin 2.0 之前，部分 Compose 编译器选项只能手动指定。现在，Gradle 插件会为这些选项提供默认值。
> 如果你还通过 `freeCompilerArgs` 等方式设置了其中任何一个选项，Gradle 会报告选项重复错误。
>
{style="warning"}

## 功能开关的用途和用法 {id=purpose-and-use-of-feature-flags}

新的功能开关会不断推出，旧的开关也会陆续弃用。将这些开关集中到单独的选项集合中，可以减少对顶层属性的改动。

要启用默认关闭的功能，请将相应的开关加入集合。例如：

```kotlin
featureFlags = setOf(ComposeFeatureFlag.OptimizeNonSkippingGroups)
```

要停用默认开启的功能，请对相应的开关调用 `disabled()` 函数。例如：

```kotlin
featureFlags = setOf(ComposeFeatureFlag.PausableComposition.disabled())
```

如果直接配置 Compose 编译器，请使用以下语法向编译器传递功能开关：

```none
-P plugin:androidx.compose.compiler.plugins.kotlin:featureFlag=<flag name>
```

请参阅 Compose 编译器 Gradle 插件 API 参考中的[功能开关列表](https://kotlinlang.org/api/kotlin-gradle-plugin/compose-compiler-gradle-plugin/org.jetbrains.kotlin.compose.compiler.gradle/-compose-feature-flag/-companion/)。
