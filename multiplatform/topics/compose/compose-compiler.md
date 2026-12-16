[//]: # (title: 更新 Compose 编译器)

Compose 编译器配有一个 Gradle 插件，可简化配置，方便你设置编译器选项。与 Android Gradle 插件（AGP）一起使用时，Compose 编译器插件会覆盖 AGP 自动提供的 Compose 编译器依赖坐标。

从 Kotlin 2.0.0 开始，Compose 编译器已合并到 Kotlin 仓库中。它与 Kotlin 同步发布，并且始终兼容同版本的 Kotlin，因此项目可以更顺利地迁移到 Kotlin 2.0.0 及更高版本。

> 强烈建议将使用 Kotlin 2.0.0 创建的 Compose Multiplatform 应用升级到 Kotlin 2.0.10 或更高版本。对于包含非 JVM 目标的多平台项目，Compose 编译器 2.0.0 有时会错误地推断类型的稳定性，导致不必要的重组，甚至陷入无限重组。
>
> 即使应用本身使用 Compose 编译器 2.0.10 或更高版本构建，使用 Compose 编译器 2.0.0 构建的依赖项仍可能引发重组问题。请更新这些依赖项，确保它们与应用使用相同版本的 Compose 编译器构建。
>
{style="warning"}

要使用新的 Compose 编译器插件，请在项目中所有使用 Compose 的模块中应用该插件。下文介绍如何[迁移 Compose Multiplatform 项目](#migrating-a-compose-multiplatform-project)。对于 Jetpack Compose 项目，请参见[迁移指南](https://kotlinlang.org/docs/compose-compiler-migration-guide.html#migrating-a-jetpack-compose-project)。

## 迁移 Compose Multiplatform 项目 {id="migrating-a-compose-multiplatform-project"}

从 Compose Multiplatform 1.6.10 开始，你应在使用 `org.jetbrains.compose` 插件的每个模块中应用 `org.jetbrains.kotlin.plugin.compose` Gradle 插件：

1. 将 Compose 编译器 Gradle 插件添加到 [Gradle 版本目录](https://docs.gradle.org/current/userguide/platforms.html#sub:conventional-dependencies-toml)中。

    ```toml
    [versions]
    # ...
    kotlin = "%kotlinVersion%"
    compose-plugin = "%org.jetbrains.compose%"
 
    [plugins]
    # ...
    jetbrainsCompose = { id = "org.jetbrains.compose", version.ref = "compose-plugin" }
    kotlinMultiplatform = { id = "org.jetbrains.kotlin.multiplatform", version.ref = "kotlin" }
    compose-compiler = { id = "org.jetbrains.kotlin.plugin.compose", version.ref = "kotlin" }
    ```

2. 将 Gradle 插件添加到根目录下的 `build.gradle.kts` 文件中：

    ```kotlin
    plugins {
     // ...
     alias(libs.plugins.jetbrainsCompose) apply false
     alias(libs.plugins.compose.compiler) apply false
    }
    ```

3. 将该插件应用到所有使用 Compose Multiplatform 的模块中：

    ```kotlin
    plugins { 
        // ...
        alias(libs.plugins.jetbrainsCompose)
        alias(libs.plugins.compose.compiler)
    }
    ```

4. 如果使用了 Jetpack Compose 编译器选项，请在 `composeCompiler {}` 块中设置这些选项。详情请参见 [Compose 编译器选项 DSL](https://kotlinlang.org/docs/compose-compiler-options.html)。

#### 可能遇到的错误“Missing resource with path” {id="possible-issue-missing-resource-with-path"}

在从 Kotlin 1.9.0 升级到 2.0.0，或从 2.0.0 降级到 1.9.0 时，你可能会遇到以下错误：

```
org.jetbrains.compose.resources.MissingResourceException: Missing resource with path: ...
```

要解决此问题，请删除项目根目录和各个模块下的所有 `build` 目录。

## 下一步 {id="what-s-next"}

* 阅读 [Google 关于将 Compose 编译器迁移到 Kotlin 仓库的公告](https://android-developers.googleblog.com/2024/04/jetpack-compose-compiler-moving-to-kotlin-repository.html)。
* 进一步了解 [Compose 编译器选项 DSL](https://kotlinlang.org/docs/compose-compiler-options.html)。
* 要迁移 Jetpack Compose 应用，请参见 [Compose 编译器文档](https://kotlinlang.org/docs/compose-compiler-migration-guide.html)。
