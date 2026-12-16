[//]: # (title: Compose 编译器迁移指南)

Compose 编译器配套的 Gradle 插件可以简化设置，方便你配置编译器选项。与 Android Gradle 插件（AGP）一起使用时，Compose 编译器插件会覆盖 AGP 自动提供的 Compose 编译器依赖坐标。

从 Kotlin 2.0.0 起，Compose 编译器已并入 Kotlin 仓库，与 Kotlin 同步发布，且始终与相同版本的 Kotlin 兼容。因此，项目可以更顺利地迁移到 Kotlin 2.0.0 及更高版本。

要在项目中使用新的 Compose 编译器插件，请在每个使用 Compose 的模块中应用该插件。
下文介绍如何[迁移 Jetpack Compose 项目](#migrating-a-jetpack-compose-project)。如果使用 Compose Multiplatform，请参阅[多平台项目迁移指南](https://kotlinlang.org/docs/multiplatform/compose-compiler.html#migrating-a-compose-multiplatform-project)。

## 迁移 Jetpack Compose 项目 {id=migrating-a-jetpack-compose-project}

从 Kotlin 1.9 迁移到 2.0.0 或更高版本时，需要根据管理 Compose 编译器的方式调整项目配置。建议使用 Kotlin Gradle 插件和 Compose 编译器 Gradle 插件自动管理配置。

### 使用 Gradle 插件管理 Compose 编译器 {id=managing-the-compose-compiler-with-gradle-plugins}

对于 Android 模块，请按以下步骤操作：

1. 将 Compose 编译器 Gradle 插件添加到 [Gradle 版本目录](https://docs.gradle.org/current/userguide/platforms.html#sub:conventional-dependencies-toml)：

     ```toml
     [versions]
     # ...
     kotlin = "%kotlinVersion%"

     [plugins]
     # ...
     org-jetbrains-kotlin-android = { id = "org.jetbrains.kotlin.android", version.ref = "kotlin" }
     compose-compiler = { id = "org.jetbrains.kotlin.plugin.compose", version.ref = "kotlin" }
     ```

 > AGP 9.0.0 及更高版本内置了 Kotlin 支持，无需再使用 `org-jetbrains-kotlin-android` 插件。
    >
    {style ="note"}

2. 将 Gradle 插件添加到项目根目录下的 `build.gradle.kts` 文件：

     ```kotlin
     plugins {
         // ...
         alias(libs.plugins.compose.compiler) apply false
     }
     ```

3. 在每个使用 Jetpack Compose 的模块中应用该插件：

     ```kotlin
     plugins {
         // ...
         alias(libs.plugins.compose.compiler)
     }
     ```

4. 如果需要配置 Jetpack Compose 编译器选项，请在 `composeCompiler {}` 块中设置。
 详情请参阅[编译器选项列表](compose-compiler-options.md)。

5. 如果项目直接引用了 Compose 编译器制品，可以移除这些引用，交由 Gradle 插件管理。

### 不使用 Gradle 插件管理 Compose 编译器 {id=using-compose-compiler-without-gradle-plugins}

如果没有使用 Gradle 插件管理 Compose 编译器，请更新项目中对旧版 Maven 制品的所有直接引用：

* 将 `androidx.compose.compiler:compiler` 改为 `org.jetbrains.kotlin:kotlin-compose-compiler-plugin-embeddable`。
* 将 `androidx.compose.compiler:compiler-hosted` 改为 `org.jetbrains.kotlin:kotlin-compose-compiler-plugin`。

## 下一步 {id=what-s-next}

* 阅读 [Google 的公告](https://android-developers.googleblog.com/2024/04/jetpack-compose-compiler-moving-to-kotlin-repository.html)，了解 Compose 编译器迁入 Kotlin 仓库的详情。
* 如果你使用 Jetpack Compose 构建 Android 应用，请参阅[将应用迁移到多平台的指南](https://kotlinlang.org/docs/multiplatform/multiplatform-integrate-in-existing-app.html)。
