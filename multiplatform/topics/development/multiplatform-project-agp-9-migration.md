[//]: # (title: 将包含 Android 应用的多平台项目迁移到 AGP 9)
<show-structure for="chapter,procedure" depth="3"/>

使用 Android Gradle 插件 9.0 或更高版本时，Kotlin Multiplatform Gradle 插件不再兼容 `com.android.application` 和 `com.android.library` 插件。

要更新项目，请执行以下操作：
* 如果 Android 入口点目前在共享代码模块中实现，
  请将其提取到单独的模块中，以免 Gradle 插件发生冲突。
* 将共享代码模块迁移到专为多平台项目设计的新版 [Android-KMP 库插件](https://developer.android.com/kotlin/multiplatform/plugin)。


<video src="https://www.youtube.com/v/m0Cq6J-V_RY" title="将 Kotlin 项目迁移到 Android Gradle 插件 9.0"/>

> Android Studio 从 Otter 3 Feature Drop 2025.2.3 开始支持 AGP 9.0.0。IntelliJ IDEA 预计于 2026 年第一季度支持 AGP 9.0.0。
> 
{style="note"}

## 迁移到 Android-KMP 库插件 {id=migration-to-the-android-kmp-library-plugin}

以前，要在多平台模块中配置 Android 目标，需要同时使用 KMP 插件（`org.jetbrains.kotlin.multiplatform`）和 Android 应用插件（`com.android.application`）或 Android 库插件（`com.android.library`）。

从 AGP 9.0 开始，这两个 Android 插件不再兼容 KMP，因此需要迁移到专为 KMP 设计的新版 Android-KMP 库插件。

### 迁移步骤 {id=how-to-migrate}

库的迁移步骤请参阅 [Android 文档中的指南](https://developer.android.com/kotlin/multiplatform/plugin#migrate)。

要迁移 Android 应用项目，需要将 Android 入口点和共享代码分别放在配置正确的独立模块中。下文以一个示例应用为例介绍迁移过程，包括：
* [如何将 Android 应用入口点提取到单独的模块中](#android-app)
* [如何更新共享模块的配置](#configure-the-shared-module-to-use-the-android-kmp-library-plugin)

> 你可以使用我们[准备好的技能](https://github.com/Kotlin/kotlin-agent-skills/blob/main/skills/kotlin-tooling-agp9-migration/SKILL.md)，将迁移工作交给你选择的 AI 智能体。请注意，AI 的处理结果并非完全可预测。
>
{style="note"}

### 在 AGP 10 发布前启用旧版 API {id=enabling-the-legacy-apis-until-agp-10}

作为短期方案，可以手动启用已弃用的 API，让项目继续在 AGP 9.0 上运行。为此，请将以下属性添加到项目的 `gradle.properties` 文件中：`android.enableLegacyVariantApi=true`。

旧版 API 将[在 AGP 10 中彻底移除](https://developer.android.com/build/releases/gradle-plugin-roadmap#agp-10)。AGP 10 预计于 2026 年下半年发布，请务必在此之前完成迁移。

## 迁移示例应用 {id=migration-of-a-sample-app}

接下来要为迁移做准备的示例项目，是按照 [](compose-multiplatform-new-project.md) 教程构建的 Compose Multiplatform 应用。
* 需要更新的示例应用位于示例仓库的 [main](https://github.com/kotlin-hands-on/get-started-with-cm/tree/main)
  分支中。
* 将 `androidApp` 拆分出来后的最终版本位于 [new-project-structure](https://github.com/kotlin-hands-on/get-started-with-cm/tree/new-project-structure)
  分支。该分支还包含为其他平台单独创建应用模块的示例。

如果想查看采用以往默认项目结构的示例，请查看 [old-project-structure](https://github.com/kotlin-hands-on/get-started-with-cm/tree/old-project-structure) 分支。

示例由一个 Gradle 模块（`composeApp`）和一个 `iosApp` 项目组成。前者包含所有共享代码和 KMP 入口点，后者包含 iOS 专属代码和配置。

为准备迁移到 AGP 9.0，你将执行以下操作：

* [提取 Android 应用入口点](#android-app)，将其放到单独的 `androidApp` 模块中。
* [重新配置共享代码模块](#configure-the-shared-module-to-use-the-android-kmp-library-plugin)（`composeApp`），使其使用 Android-KMP 库插件。

### Android 应用入口点模块 {id="android-app"}

#### 创建并配置 Android 应用模块 {id=create-and-configure-the-android-app-module}

要创建 Android 应用模块（`androidApp`），请执行以下步骤：

1. 在项目根目录下创建 `androidApp` 目录。
2. 在该目录下创建空的 `build.gradle.kts` 文件和 `src` 目录。
3. 在 `settings.gradle.kts` 文件末尾添加以下内容，将新模块纳入项目设置：

    ```kotlin
    include(":androidApp")
    ```
4. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击编辑器中的
   Gradle 刷新按钮。

#### 配置 Android 应用的构建脚本 {id=configure-the-build-script-for-the-android-app}

为新模块配置 Gradle 构建脚本：

1. 在 `gradle/libs.versions.toml` 文件中，将 Kotlin Android Gradle 插件添加到版本目录：

    ```toml
    [plugins]
    kotlinAndroid = { id = "org.jetbrains.kotlin.android", version.ref = "kotlin" }
    ```

2. 在 `androidApp/build.gradle.kts` 文件中指定 Android 应用模块所需的插件：

    ```kotlin
    plugins {
       alias(libs.plugins.kotlinAndroid)
       alias(libs.plugins.androidApplication)
       alias(libs.plugins.composeMultiplatform)
       alias(libs.plugins.composeCompiler)
    }
    ```

3. 确保**根目录**下的 `build.gradle.kts` 文件中列出了所有这些插件：

    ```kotlin
    plugins {
        alias(libs.plugins.kotlinAndroid) apply false
        alias(libs.plugins.androidApplication) apply false
        alias(libs.plugins.composeMultiplatform) apply false
        alias(libs.plugins.composeCompiler) apply false
        // ...
    }
    ```

4. 要添加所需的依赖项，请复制 `composeApp` 构建脚本中 `androidMain.dependencies {}` 块内的现有依赖项，
   并添加对 `composeApp` 模块本身的依赖。
   在本示例中，结果应如下所示：

   ```kotlin
   kotlin {
       dependencies { 
           implementation(projects.composeApp)
           implementation(libs.androidx.activity.compose)
           implementation(libs.compose.uiToolingPreview)
       }
   }
   ```

5. 将 `composeApp/build.gradle.kts` 文件中包含 Android 专属配置的整个 `android {}` 块
   复制到 `androidApp/build.gradle.kts` 文件中。

6. 将 `composeApp/build.gradle.kts` 文件中 `androidTarget {}` 块内的编译器选项复制到
   `androidApp/build.gradle.kts` 文件的 `target {}` 块中：

    ```kotlin
    kotlin {
        target {
            compilerOptions {
                jvmTarget.set(JvmTarget.JVM_11)
            }
        }
    }
    ```

   > 如果 `composeApp` 构建脚本中还配置了其他插件或属性，
   > 请务必一并迁移到 `androidApp` 构建脚本中。
   >
   {style="note"}

7. 现在，`composeApp` 模块实际上已成为 Android 库，请将其配置从 Android 应用改为 Android 库。
   在 `composeApp/build.gradle.kts` 中：
   * 修改对 Gradle 插件的引用：

       <compare type="top-bottom">
          <code-block lang="kotlin">
              alias(libs.plugins.androidApplication)
          </code-block>
          <code-block lang="kotlin">
              alias(libs.plugins.androidLibrary)
          </code-block>
       </compare>
   
    * 从 `android.defaultConfig {}` 块中移除应用属性相关的行：

      <compare type="top-bottom">
          <code-block lang="kotlin">
              defaultConfig {
                  applicationId = "com.jetbrains.demo"
                  minSdk = libs.versions.android.minSdk.get().toInt()
                  targetSdk = libs.versions.android.targetSdk.get().toInt()
                  versionCode = 1
                  versionName = "1.0"
              }
          </code-block>
          <code-block lang="kotlin">
              defaultConfig {
                  minSdk = libs.versions.android.minSdk.get().toInt()
              }
          </code-block>
       </compare>
   
8. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击编辑器中的
   Gradle 刷新按钮。

#### 移动代码并运行 Android 应用 {id=move-the-code-and-run-the-android-app}

1. 将 `composeApp/src/androidMain` 目录移到 `androidApp/src/` 目录下，
   但要注意哪些代码应当保留在跨平台模块中：
   
   * 为了正确构建 Android 应用，入口点代码（如示例中的 `MainActivity.kt`）必须位于 `androidApp` 模块中。
   * 所有[预期声明与实际声明](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)
     都必须保留在通用模块（本例中的 `composeApp`）的源码集中，以便所有平台使用。
     由于你已配置 `androidApp` 对 `composeApp` 的依赖，入口点代码
     也可以使用这些声明。
   
2. 将 `androidApp/src/androidMain` 目录重命名为 `main`。
3. 如果配置正确，`androidApp/src/main/.../MainActivity.kt` 文件中的导入指令就能正常工作，
   代码也能成功编译。
4. 如果使用 IntelliJ IDEA 或 Android Studio，IDE 会识别新模块并自动创建新的
   运行配置 **androidApp**。
   如果没有自动创建，请手动修改 **composeApp** 的 Android 运行配置：
   1. 在运行配置下拉菜单中选择 **Edit Configurations**。
   2. 在 **Android** 类别中找到 **composeApp** 配置。
   3. 在 **General | Module** 字段中，将 `demo.composeApp` 改为 `demo.androidApp`。
5. 启动新的运行配置，确认应用能按预期运行。
6. 如果一切正常，请从 `composeApp/build.gradle.kts` 文件中移除 `kotlin.sourceSets.androidMain.dependencies {}` 块。

现在，你已将 Android 入口点提取到单独的模块中。接下来请更新通用代码模块，改用新版 Android-KMP 库插件。

### 配置共享模块以使用 Android-KMP 库插件 {id=configure-the-shared-module-to-use-the-android-kmp-library-plugin}

为了先将 Android 入口点提取出来，你为共享模块 `composeApp` 应用了 `com.android.library` 插件。现在，请按以下步骤迁移到新版多平台库插件：

1. 在 `gradle/libs.versions.toml` 中，
   将 Android-KMP 库插件添加到版本目录：

    ```toml
    [plugins]
    androidMultiplatformLibrary = { id = "com.android.kotlin.multiplatform.library", version.ref = "agp" }
    ```

2. 在 `composeApp/build.gradle.kts` 文件中，将旧版 Android 库插件替换为新版插件：

    <compare type="top-bottom">
        <code-block lang="kotlin">
            alias(libs.plugins.androidLibrary)
        </code-block>
        <code-block lang="kotlin">
            alias(libs.plugins.androidMultiplatformLibrary)
        </code-block>
    </compare>
3. 在根目录下的 `build.gradle.kts` 文件中添加以下行，避免应用插件时发生冲突：

    ```kotlin
    alias(libs.plugins.androidMultiplatformLibrary) apply false
    ```
4. 在 `composeApp/build.gradle.kts` 文件中，用 `kotlin.androidLibrary {}` 块替换 `kotlin.androidTarget {}` 块：

    ```kotlin
    androidLibrary {
        namespace = "compose.project.demo.composedemo"
        compileSdk = libs.versions.android.compileSdk.get().toInt()
    
        compilerOptions {
            jvmTarget.set(JvmTarget.JVM_11)
        }
    
        androidResources {
            enable = true
        }
    }
    ```
5. 从 `composeApp/build.gradle.kts` 文件中移除 `android {}` 块，其配置已由 `kotlin.androidLibrary {}` 替代。
6. 在 `dependencies {}` 块中，将 `debugImplementation(libs.compose.uiTooling)` 一行替换为
   `androidRuntimeClasspath(libs.compose.uiTooling)`，因为新版 Android-KMP 库插件不支持
   构建变体。
7. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击编辑器中的
   Gradle 刷新按钮。
8. 检查 Android 应用是否按预期运行。

### 更新 Android Gradle 插件版本 {id=update-the-android-gradle-plugin-version}

所有代码都能在新配置下正常运行后：

1. 如果你已按说明操作，新应用模块应该已有可用的运行配置。
      你可以删除与 `composeApp` 模块关联的旧运行配置。
2. 在 `gradle/libs.versions.toml` 文件中，将 AGP 更新到 9.x 版本，例如：

    ```toml
    [versions]
    agp = "9.0.0"
    ```
3. 在 `gradle/wrapper/gradle-wrapper.properties` 文件中，将 Gradle 版本更新到至少 9.1.0：

    ```text
    distributionUrl=https\://services.gradle.org/distributions/gradle-9.1.0-bin.zip
    ```
4. 从 `androidApp/build.gradle.kts` 文件中移除以下行，因为 [AGP 9.0 已内置 Kotlin 支持](https://developer.android.com/build/migrate-to-built-in-kotlin)，
   无需再应用 Kotlin Android 插件：

    ```kotlin
    alias(libs.plugins.kotlinAndroid)
    ```
5. 在 `composeApp/build.gradle.kts` 文件中更新 `kotlin.androidLibrary {}` 块内的命名空间，
   避免与应用的命名空间冲突。例如：

    ```kotlin
    kotlin {
        androidLibrary {
            namespace = "compose.project.demo.composedemolibrary"
            // ...
        }
    }
    ```
   
6. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击构建脚本编辑器中的
   Gradle 刷新按钮。

7. 检查应用是否能使用新版 AGP 构建并运行。

恭喜！你的项目已经升级，现在兼容 AGP 9.0。

## 下一步 {id=what-s-next}

查看[推荐的项目结构](multiplatform-project-recommended-structure.md)，了解如何为应用的各个目标分别设置独立的入口点。
