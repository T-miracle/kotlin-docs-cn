[//]: # (title: 推荐的 Kotlin Multiplatform 项目结构)
<show-structure for="chapter,procedure" depth="3"/>

通过项目结构的[基础概念](multiplatform-discover-project.md)和[进阶概念](multiplatform-advanced-project-structure.md)介绍，你应该已经对源码集和依赖管理有所了解。那么，负责组织源码集并使用这些依赖项的模块，该如何安排呢？

> 本文专门讨论 KMP 项目。要了解模块化决策的一般原则，请参阅 [Android 模块化简介](https://developer.android.com/topic/modularization)。

## 合适的模块结构 {id=optimal-module-structure}

最合适的模块结构取决于你的开发目的和所需的目标平台。你可以在 [KMP IDE 插件向导](quickstart.md#create-a-project)中选择不同的配置和目标组合，查看生成的项目，了解默认的组织方式。

一般来说，可以遵循以下原则：
* 将各个应用的入口点分别放在独立的模块中，每个模块依赖它所需的共享代码模块。
* 共享代码通常分为业务逻辑和界面（UI）两部分。划分模块时应避免引入不必要的依赖项：
  * 如果 KMP 项目生成的所有应用既共享 UI 代码，也共享业务逻辑，
    用一个 `shared` 模块存放所有共享代码通常就足够了。
  * 如果任何一个应用采用原生代码编写 UI（例如完全用 Swift 实现 iOS 界面），
    建议将 UI 代码与业务逻辑分开，避免在不需要 Compose Multiplatform 的地方引入相关依赖项。
    可以分别创建 `sharedLogic` 和 `sharedUI` 模块，再根据需要将它们添加为各入口点模块的依赖项。
* 如果项目包含需要与客户端应用共享逻辑的服务端代码，推荐采用以下结构：
  * `app` 目录包含入口点模块和客户端通用代码模块，按上述方式组织。
  * `server` 模块包含服务端专属代码。
  * `core` 模块包含服务端和客户端共享的代码，例如模型和验证逻辑。

如果项目仍采用旧结构，将应用入口点与共享代码放在同一个模块中，可以按照下文的指南将各入口点提取到独立模块中。

> 如果计划使用 Android Gradle 插件 9 或更高版本，必须将 Android 应用入口点与通用代码分开。详情请参阅 [AGP 9 迁移指南](multiplatform-project-agp-9-migration.md)。
> 
{style="note"}

## 为应用入口点创建独立模块 {id=creating-separate-modules-for-app-entry-points}

下面以一个旧版 Compose Multiplatform 示例项目为例，演示如何迁移到推荐结构。你可以在示例仓库的 [old-project-structure](https://github.com/kotlin-hands-on/get-started-with-cm/tree/old-project-structure) 分支中找到该项目。

示例项目包含一个 Gradle 模块（`composeApp`）和一个 `iosApp` 目录。前者包含所有共享代码和 KMP 入口点，后者包含 iOS 项目代码及配置。

要将入口点提取到独立模块中，需要先创建模块，再移动代码，并相应调整新模块和通用代码模块的配置。

<include from="multiplatform-project-agp-9-migration.md" element-id="android-app"/>

### 桌面 JVM 应用 {id=desktop-jvm-app}

#### 创建并配置桌面应用模块 {id=create-and-configure-the-desktop-app-module}

要创建桌面应用模块（`desktopApp`），请执行以下步骤：

1. 在项目根目录下创建 `desktopApp` 目录。
2. 在该目录下创建一个空的 `build.gradle.kts` 文件和 `src` 目录。
3. 在 `settings.gradle.kts` 文件末尾添加以下行，将新模块纳入项目设置：

    ```kotlin
    include(":desktopApp")
    ```

#### 配置桌面应用的构建脚本 {id=configure-the-build-script-for-the-desktop-app}

按以下步骤配置桌面应用的构建脚本：

1. 在 `gradle/libs.versions.toml` 文件中，将 Kotlin JVM Gradle 插件添加到版本目录：

    ```toml
    [plugins]
    kotlinJvm = { id = "org.jetbrains.kotlin.jvm", version.ref = "kotlin" }
    ```

2. 在 `desktopApp/build.gradle.kts` 文件中指定桌面应用模块使用共享 UI 所需的插件：

    ```kotlin
    plugins {
       alias(libs.plugins.kotlinJvm)
       alias(libs.plugins.composeMultiplatform)
       alias(libs.plugins.composeCompiler)
    }
    ```

3. 确保**根目录**下的 `build.gradle.kts` 文件中列出了所有这些插件：

    ```kotlin
    plugins {
        alias(libs.plugins.kotlinJvm) apply false
        alias(libs.plugins.composeMultiplatform) apply false
        alias(libs.plugins.composeCompiler) apply false
        // ...
    }
    ```

4. 要添加对其他模块的必要依赖，请复制 `composeApp` 构建脚本中
   `commonMain.dependencies {}` 和 `jvmMain.dependencies {}` 块内
   已有的依赖项。在本示例中，最终结果应如下所示：

   ```kotlin
   kotlin {
       dependencies { 
           implementation(projects.sharedLogic)
           implementation(projects.sharedUI)
           implementation(compose.desktop.currentOs)
           implementation(libs.kotlinx.coroutinesSwing)
       }
   }
   ```

5. 将 `composeApp/build.gradle.kts` 文件中包含桌面端专属配置的 `compose.desktop {}` 块
   复制到 `desktopApp/build.gradle.kts` 文件中：

    ```kotlin
    compose.desktop {
        application {
            mainClass = "compose.project.demo.MainKt"

            nativeDistributions {
                targetFormats(TargetFormat.Dmg, TargetFormat.Msi, TargetFormat.Deb)
                packageName = "compose.project.demo"
                packageVersion = "1.0.0"
            }
        }
    }
    ```
6. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击编辑器中的
   Gradle 刷新按钮。

#### 移动代码并运行桌面应用 {id=move-the-code-and-run-the-desktop-app}

完成配置后，将桌面应用代码移到新目录中：

1. 在 `desktopApp/src` 目录下新建 `main` 目录。
2. 将 `composeApp/src/jvmMain/kotlin` 目录移到 `desktopApp/src/main/` 目录下。
   请务必确保包坐标与 `compose.desktop {}` 中的配置一致。
3. 如果配置正确，`desktopApp/src/main/.../main.kt` 文件中的导入指令就能正常工作，
   代码也能成功编译。
4. 要运行桌面应用，请修改 **composeApp [jvm]** 运行配置：
   1. 在运行配置下拉菜单中选择 **Edit Configurations**。
   2. 在 **Gradle** 类别中找到 **composeApp [jvm]** 配置。
   3. 在 **Gradle project** 字段中，将 `ComposeDemo:composeApp` 改为 `ComposeDemo:desktopApp`。
5. 启动更新后的配置，确认应用能按预期运行。
6. 如果一切正常：
   * 删除 `composeApp/src/jvmMain` 目录。
   * 从 `composeApp/build.gradle.kts` 文件中移除以下与桌面端有关的代码：
       * `compose.desktop {}` 块。
       * Kotlin 的 `sourceSets {}` 块中的 `jvmMain.dependencies {}` 块。
       * `kotlin {}` 块中的 `jvm()` 目标声明。

### Web 应用 {id=web-app}

#### 创建并配置 Web 应用模块 {id=create-and-configure-the-web-app-module}

要创建 Web 应用模块（`webApp`），请执行以下步骤：

1. 在项目根目录下创建 `webApp` 目录。
2. 在该目录下创建一个空的 `build.gradle.kts` 文件和 `src` 目录。
3. 在 `settings.gradle.kts` 文件末尾添加以下行，将新模块纳入项目设置：

    ```kotlin
    include(":webApp")
    ```

#### 配置 Web 应用的构建脚本 {id=configure-the-build-script-for-the-web-app}

按以下步骤配置 Web 应用的构建脚本：

1. 在 `webApp/build.gradle.kts` 文件中指定 Web 应用模块使用共享 UI 所需的插件：

        ```kotlin
        plugins {
           alias(libs.plugins.kotlinMultiplatform)
           alias(libs.plugins.composeMultiplatform)
           alias(libs.plugins.composeCompiler)
        }
        ```

2. 确保**根目录**下的 `build.gradle.kts` 文件中列出了所有这些插件：

    ```kotlin
    plugins {
        alias(libs.plugins.kotlinMultiplatform) apply false
        alias(libs.plugins.composeMultiplatform) apply false
        alias(libs.plugins.composeCompiler) apply false
        // ...
    }
    ```

3. 将 `composeApp/build.gradle.kts` 文件中的 JavaScript 和 Wasm 目标声明
   复制到 `webApp/build.gradle.kts` 文件的 `kotlin {}` 块中：

    ```kotlin
    kotlin {
        js {
            browser()
            binaries.executable()
        }

        @OptIn(ExperimentalWasmDsl::class)
        wasmJs {
            browser()
            binaries.executable()
        }
    }
    ```

4. 添加对其他模块的必要依赖：

   ```kotlin
   kotlin {
       sourceSets {
           commonMain.dependencies { 
               implementation(projects.sharedLogic)
               // Provides the necessary entry point API
               implementation(compose.ui)
           }
       }
   }
   ```

5. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击编辑器中的
   Gradle 刷新按钮。

#### 移动代码并运行 Web 应用 {id=move-the-code-and-run-the-web-app}

完成配置后，将 Web 应用代码移到新目录中：

1. 将整个 `composeApp/src/webMain` 目录移到 `webApp/src` 目录下。
   如果配置正确，`webApp/src/webMain/.../main.kt` 文件中的导入指令就能正常工作，
   代码也能成功编译。
2. 在 `webApp/src/webMain/resources/index.html` 文件中，将脚本名从 `composeApp.js` 改为 `webApp.js`。
3. 要运行 Web 应用，请修改 **composeApp [wasmJs]** 运行配置：
    1. 在运行配置下拉菜单中选择 **Edit Configurations**。
    2. 在 **Gradle** 类别中找到 **composeApp [wasmJs]** 配置。
    3. 在 **Gradle project** 字段中，将 `ComposeDemo:composeApp` 改为 `ComposeDemo:webApp`。
4. 对 **composeApp [js]** 重复上述操作，以便也能运行 JavaScript 版本。
5. 启动这些运行配置，确认应用能按预期运行。
6. 如果一切正常：
    * 删除 `composeApp/src/webMain` 目录。
    * 从 `composeApp/build.gradle.kts` 文件中移除以下与 Web 有关的代码：
        * Kotlin 的 `sourceSets {}` 块中的 `webMain.dependencies {}` 块。
        * `kotlin {}` 块中的 `js {}` 和 `wasmJs {}` 目标声明。

### 配置共享模块 {id=configure-the-shared-module}

示例应用同时共享 UI 代码和业务逻辑，因此只需一个共享模块来存放所有通用代码。你可以直接将 `composeApp` 改作通用代码模块。

[//]: # (TODO 有关其他项目配置及处理方式的概览，请参阅介绍新版推荐项目结构的博文 [link])

除了与入口点模块的关联外，Gradle 配置中唯一需要调整的是改用新版 Android 库 Gradle 插件。该插件专为多平台项目设计，是使用 AGP 9 及更高版本的必要条件。

需要进行以下修改：

1. 在 `gradle/libs.versions.toml` 中，
   将 Android-KMP 库插件添加到版本目录：

    ```toml
    [plugins]
    androidMultiplatformLibrary = { id = "com.android.kotlin.multiplatform.library", version.ref = "agp" }
    ```

2. 在 `composeApp/build.gradle.kts` 文件中添加共享 UI 模块所需的插件：

    ```kotlin
    plugins {
       alias(libs.plugins.kotlinMultiplatform)
       alias(libs.plugins.androidMultiplatformLibrary)
       alias(libs.plugins.composeMultiplatform)
       alias(libs.plugins.composeCompiler)
    }
    ```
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
            jvmTarget = JvmTarget.JVM_11
        }
    
        androidResources {
            enable = true
        }
    }
    ```
5. 从 `composeApp/build.gradle.kts` 文件中移除顶层 `android {}` 块。
6. 由于相关代码都已移到应用模块中，可以移除 `androidMain` 的依赖项，
   即删除 `kotlin.sourceSets.androidMain.dependencies {}` 块。
7. 检查 Android 应用是否按预期运行。

### （可选）分离共享逻辑与共享 UI {id=optional-separate-shared-logic-and-shared-ui collapsible="true"}

如果项目中的部分目标使用原生 UI，可以考虑将通用代码拆分为 `sharedLogic` 和 `sharedUI` 两个模块。这样，使用原生 UI 的应用模块无需依赖 Compose Multiplatform 即可使用共享代码。

下面继续使用同一个示例应用演示具体做法。

#### 创建共享逻辑模块 {id=create-a-shared-logic-module}

在创建模块之前，需要先确定哪些代码属于业务逻辑，即既不依赖 UI 也不依赖平台。在本例中，唯一符合条件的是 `currentTimeAt()` 函数，它返回给定地点和时区的精确时间。相比之下，`Country` 数据类依赖 Compose Multiplatform 中的 `DrawableResource`，因此无法从 UI 代码中分离出来。

> 如果项目已有 `shared` 模块（例如因为只有部分 UI 代码是共享的），可以直接使用该模块，无需创建 `sharedLogic`。你也可以考虑将其重命名，更清楚地区分共享逻辑与 UI。
> 
{style="note"}

将相应代码提取到 `sharedLogic` 模块中：

1. 在项目根目录下创建 `sharedLogic` 目录。
2. 在该目录下创建一个空的 `build.gradle.kts` 文件和 `src` 目录。
3. 在 `settings.gradle.kts` 文件末尾添加以下行，将新模块纳入项目设置：

    ```kotlin
    include(":sharedLogic")
    ```
4. 配置新模块的 Gradle 构建脚本。

    1. 在 `gradle/libs.versions.toml` 文件中，将 Android-KMP 库插件添加到版本目录：

        ```toml
        [plugins]
        androidMultiplatformLibrary = { id = "com.android.kotlin.multiplatform.library", version.ref = "agp" }
        ```

    2. 在 `sharedLogic/build.gradle.kts` 文件中指定共享逻辑模块所需的插件：

       ```kotlin
       plugins {
           alias(libs.plugins.kotlinMultiplatform)
           alias(libs.plugins.androidMultiplatformLibrary)
       }
       ```
    3. 确保**根目录**下的 `build.gradle.kts` 文件中列出了这些插件：

       ```kotlin
       plugins {
         alias(libs.plugins.androidMultiplatformLibrary) apply false
         alias(libs.plugins.kotlinMultiplatform) apply false
         // ...
       }
       ```
    4. 在 `sharedLogic/build.gradle.kts` 文件中指定本例的通用模块应支持的目标：

        ```kotlin
        kotlin {
            // There's no need for iOS framework configuration since sharedLogic
            // is not going to be exported as a framework, only 'sharedUI' is.
            iosArm64()
            iosSimulatorArm64()
     
            jvm()
     
            js {
                browser()
            }
     
            @OptIn(ExperimentalWasmDsl::class)
            wasmJs {
                browser()
            }
        }
        ```
    5. 对于 Android，请在 `kotlin {}` 块中添加 `androidLibrary {}` 配置，
       替换 `androidTarget {}` 块：

        ```kotlin
        kotlin {
            // ...
            androidLibrary {
                namespace = "com.jetbrains.greeting.demo.sharedLogic"
                compileSdk = libs.versions.android.compileSdk.get().toInt()
                minSdk = libs.versions.android.minSdk.get().toInt()
        
                compilerOptions {
                    jvmTarget = JvmTarget.JVM_11
                }
            }
        }
        ```
    6. 按照 `composeApp` 中的声明方式，
       为通用源码集和 JavaScript 源码集添加所需的时间处理依赖项：

        ```kotlin
        kotlin {
            sourceSets {
                commonMain.dependencies {
                    implementation("org.jetbrains.kotlinx:kotlinx-datetime:%dateTimeVersion%")
                }
                webMain.dependencies {
                    implementation(npm("@js-joda/timezone", "%js-joda-timezone%"))
                }
            }
        }
        ```
    7. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击编辑器中的
       Gradle 刷新按钮。

5. 移动开始时确定的业务逻辑代码：
    1. 在 `sharedLogic/src` 下创建 `commonMain/kotlin` 目录。
    2. 在 `commonMain/kotlin` 中创建 `CurrentTime.kt` 文件。
    3. 将 `currentTimeAt` 函数从原来的 `App.kt` 移到 `CurrentTime.kt`。
6. 让可组合函数 `App()` 能够调用移到新位置的函数。
   为此，请在 `composeApp/build.gradle.kts` 文件中声明 `composeApp` 对 `sharedLogic` 的依赖：

    ```kotlin
    commonMain.dependencies {
        implementation(projects.sharedLogic)
    }
    ```
7. 再次执行 **Build | Sync Project with Gradle Files** 以应用更改。
8. 在 `composeApp/commonMain/.../App.kt` 文件中导入 `currentTimeAt()` 函数，修复代码中的引用。
9. 运行应用，确认新模块正常工作。

现在，你已成功将共享逻辑提取到独立模块中，并实现了跨平台复用。接下来创建共享 UI 模块。

#### 创建共享 UI 模块 {id=create-a-shared-ui-module}

将实现通用界面元素的共享代码提取到 `sharedUI` 模块中：

1. 在项目根目录下创建 `sharedUI` 目录。
2. 在该目录下创建一个空的 `build.gradle.kts` 文件和 `src` 目录。
3. 在 `settings.gradle.kts` 文件末尾添加以下行，将新模块纳入项目设置：

    ```kotlin
    include(":sharedUI")
    ```
4. 配置新模块的 Gradle 构建脚本：

    1. 如果配置 `sharedLogic` 模块时还未执行此步骤，请在 `gradle/libs.versions.toml` 中
       将 Android-KMP 库插件添加到版本目录：

        ```toml
        [plugins]
        androidMultiplatformLibrary = { id = "com.android.kotlin.multiplatform.library", version.ref = "agp" }
        ```

    2. 在 `sharedUI/build.gradle.kts` 文件中指定共享 UI 模块所需的插件：

        ```kotlin
        plugins {
           alias(libs.plugins.kotlinMultiplatform)
           alias(libs.plugins.androidMultiplatformLibrary)
           alias(libs.plugins.composeMultiplatform)
           alias(libs.plugins.composeCompiler)
        }
        ```

    3. 确保**根目录**下的 `build.gradle.kts` 文件中列出了所有这些插件：

        ```kotlin
        plugins {
            alias(libs.plugins.androidMultiplatformLibrary) apply false
            alias(libs.plugins.composeMultiplatform) apply false
            alias(libs.plugins.composeCompiler) apply false
            alias(libs.plugins.kotlinMultiplatform) apply false
            // ...
        }
        ```

    4. 在 `kotlin {}` 块中指定本例的共享 UI 模块应支持的目标：

        ```kotlin
        kotlin {
            listOf(
                iosArm64(),
                iosSimulatorArm64()
            ).forEach { iosTarget ->
                iosTarget.binaries.framework {
                    // This is the name of the iOS framework you're going
                    // to import in your Swift code.
                    baseName = "sharedUI"
                    isStatic = true
                }
            }
     
            jvm()
     
            js {
                browser()
                binaries.executable()
            }
     
            @OptIn(ExperimentalWasmDsl::class)
            wasmJs {
                browser()
                binaries.executable()
            }
        }
        ```

    5. 对于 Android，请在 `kotlin {}` 块中添加 `androidLibrary {}` 配置，
       替换 `androidTarget {}` 块：

        ```kotlin
        kotlin {
            // ...
            androidLibrary {
                namespace = "com.jetbrains.greeting.demo.sharedUI"
                compileSdk = libs.versions.android.compileSdk.get().toInt()
                minSdk = libs.versions.android.minSdk.get().toInt()
         
                compilerOptions {
                    jvmTarget = JvmTarget.JVM_11
                }
       
                // Enables Compose Multiplatform resources to be used in the Android app
                androidResources {
                    enable = true
                }
            }
        }
        ```

    6. 按照 `composeApp` 中的声明方式，添加共享 UI 所需的依赖项：

       ```kotlin
       kotlin {
           sourceSets {
               commonMain.dependencies { 
                   implementation(projects.sharedLogic)
                   implementation(compose.runtime)
                   implementation(compose.foundation)
                   implementation(compose.material3)
                   implementation(compose.ui)
                   implementation(compose.components.resources)
                   implementation(compose.components.uiToolingPreview)
                   implementation(libs.androidx.lifecycle.viewmodelCompose)
                   implementation(libs.androidx.lifecycle.runtimeCompose)
                   implementation("org.jetbrains.kotlinx:kotlinx-datetime:%dateTimeVersion%")
               }
           }
       }
       ```
    7. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击编辑器中的
       Gradle 刷新按钮。
5. 在 `sharedUI/src` 下新建 `commonMain/kotlin` 目录。
6. 将资源文件移到 `sharedUI` 模块中，即把整个 `composeApp/commonMain/composeResources` 目录
   移到 `sharedUI/commonMain/composeResources`。
7. 在 `sharedUI/src/commonMain/kotlin` 目录中新建 `App.kt` 文件。
8. 将原来 `composeApp/src/commonMain/.../App.kt` 中的全部内容复制到新的 `App.kt` 文件中。
9. 暂时注释掉原 `App.kt` 文件中的全部代码。
   这样，在彻底移除旧代码前，你可以先测试共享 UI 模块是否正常工作。
10. 除了资源导入外，新的 `App.kt` 文件应该可以正常工作。现在资源位于
    不同的包中。
    请使用正确的路径重新导入 `Res` 对象和所有可绘制资源，例如：

    <compare type="top-bottom">
    <code-block lang="kotlin">
        import demo.composeapp.generated.resources.mx
    </code-block>
    <code-block lang="kotlin">
        import demo.sharedui.generated.resources.mx
    </code-block>
    </compare>
11. 为了让依赖新可组合函数 `App()` 的各应用模块入口点能调用该函数，
    请在相应的 `build.gradle.kts` 文件中添加依赖项：

    ```kotlin
    kotlin {
        sourceSets {
            commonMain.dependencies {
                implementation(projects.sharedUI)
                // ...
            }
        }
    }
    ```
12. 运行应用，确认新模块可以向各应用入口点提供共享 UI 代码。
13. 移除 `composeApp/src/commonMain/.../App.kt` 文件。

现在，你已成功将跨平台 UI 代码移到专用模块中。

### 更新 iOS 集成 {id=update-the-ios-integration}

由于 iOS 应用入口点不会构建为单独的 Gradle 模块，你可以将其源码放入任意模块中。在本例中，可以将其放在 `shared` 中：

1. 将 `composeApp/src/iosMain` 目录移到 `shared/src` 目录下。
2. 配置 Xcode 项目以使用 `shared` 模块生成的框架：
    1. 选择菜单项 **File | Open Project in Xcode**。
    2. 在 **Project navigator** 工具窗口中点击 **iosApp** 项目，然后选择 **Build Phases** 标签页。
    3. 找到 **Compile Kotlin Framework** 阶段。
    4. 找到以 `./gradlew` 开头的行，将 `composeApp` 替换为实际生成框架的模块名（下例为 `shared`，如果模块名是 `sharedUi`，则填写该名称）：

        ```text
        ./gradlew :shared:embedAndSignAppleFrameworkForXcode
        ```
   
    5. 请注意，`ContentView.swift` 文件中的导入语句应保持不变，因为它对应的是
       iOS 目标的 Gradle 配置中的 `baseName` 参数，
       与模块的实际名称无关。
       如果在 `shared/build.gradle.kts` 文件中更改了框架名称，就需要相应地修改导入指令。

3. 从 Xcode 运行应用，或在 IntelliJ IDEA 中使用 **iosApp** 运行配置启动应用。

<!-- ## What's next -->
