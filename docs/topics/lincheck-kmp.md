[//]: # (title: 在 Kotlin Multiplatform 项目中使用 Lincheck)
[//]: # (description: 了解如何在多平台项目中设置 Lincheck 测试。)

在 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/quickstart.html) 项目中，可以使用 Lincheck
测试面向 JVM 的代码。本文将指导你在 Kotlin Multiplatform 项目中
设置 Lincheck 测试。

你将完成以下任务。
* 配置项目，以便为基于 JVM 的目标平台运行 Lincheck 测试。
* 创建实现计数器数据结构的类，供所有目标平台共享。
* 为计数器编写所有目标平台共享的测试和 JVM 专用测试。
* 运行测试。

## 设置项目 {id=set-up-a-project}

1. 在 IntelliJ IDEA 中[创建 Kotlin Multiplatform 项目](https://kotlinlang.org/docs/multiplatform/quickstart.html)。创建项目时，请确保满足以下条件。
   * 勾选 **Include tests** 复选框。
   * 项目至少包含一个基于 JVM 的目标平台（服务器、桌面或 Android）。可以查看
     `shared/build.gradle.kts` 或 `core/build.gradle.kts` 文件，确认项目会为 JVM 编译代码。

     ```kotlin
     kotlin {
         // ...

         jvm()

         // ...

         // If you have an Android target, the use of JVM is
         // configured in the `androidLibrary` section
         androidLibrary {
             // ...

             compilerOptions {
                 jvmTarget = JvmTarget.JVM_11
             }

         // ...

         }
     }
     ```

   > **服务器或桌面 + Android** 以及 **服务器或桌面 + Android + iOS** 项目
   >
   > Kotlin 目前不支持[在 JVM 和 Android 目标平台之间共享代码](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html#manual-configuration)。
   > 在这种情况下，无法为这些平台创建共享的 Lincheck 测试，但仍可以使用 Lincheck
   > 运行[平台专用测试](https://kotlinlang.org/docs/multiplatform/multiplatform-run-tests.html#add-platform-specific-tests)。
   >
   > 有关 Lincheck 测试的通用设置，请阅读
   > [Lincheck 入门](lincheck-getting-started.md)。
   {style="warning"}

2. 根据项目的目标平台设置测试目录和 Lincheck 依赖项。
   * [**桌面或 Android + iOS**](#server-or-desktop-or-android-ios)
   * [**服务器 + iOS**、**服务器 + 桌面**、**服务器 + 桌面 + iOS**](#server-desktop-android-ios)

### 桌面或 Android + iOS {id="server-or-desktop-or-android-ios"}

Kotlin Multiplatform 插件会自动创建平台专用测试目录。
例如，桌面目标平台的测试目录是 `shared/src/jvmTest/kotlin`。

将 Lincheck 依赖项添加到平台专用的[测试源码集](https://kotlinlang.org/docs/multiplatform/multiplatform-add-dependencies.html#kotlinx-libraries)，并将 `kotlin.test` 依赖项添加到
`commonTest` 源码集。

<tabs>
<tab id="desktop" title="桌面">
    <code-block lang="Kotlin">
    // shared/build.gradle.kts
    kotlin {
        sourceSets {
            commonTest.dependencies {
                implementation(libs.kotlin.test)
            }
            jvmTest {
                implementation("org.jetbrains.lincheck:lincheck:%lincheckVersion%")
            }
        }
    }
    </code-block>
</tab>
<tab id="android" title="Android">
    <code-block lang="Kotlin">
    // shared/build.gradle.kts
    kotlin {
        sourceSets {
            commonTest.dependencies {
                implementation(libs.kotlin.test)
            }
            getByName("androidHostTest").dependencies {
                implementation("org.jetbrains.lincheck:lincheck:%lincheckVersion%")
            }
        }
    }
    </code-block>
</tab>
</tabs>

### 服务器 + iOS、服务器 + 桌面、服务器 + 桌面 + iOS {id="server-desktop-android-ios"}

1. 创建 `core/src/jvmTest/kotlin` 目录。对于所有使用 JVM 的平台，Gradle 都会运行
   该目录中的测试。

   如果项目包含桌面目标平台，还可以改用已有的 `shared/src/jvmTest/kotlin` 目录。
   不过，建议将服务器与桌面或 iOS 目标平台共用的代码放在 `core`
   目录中。

   如果项目包含桌面目标平台，且你已创建 `core/src/jvmTest/kotlin` 目录，请先迁移需要保留的测试，再删除
   `shared/src/jvmTest/kotlin` 目录。
2. 将 Lincheck 依赖项添加到 `jvmTest` 源码集，并将 `kotlin.test` 依赖项添加到
   `commonTest` 源码集。

   ```kotlin
   // core/build.gradle.kts
   kotlin {
       // ...
       sourceSets {
           // ...
           commonTest.dependencies {
               implementation(libs.kotlin.test)
           }
           jvmTest.dependencies {
               implementation("org.jetbrains.lincheck:lincheck:%lincheckVersion%")
           }
       }
   }
   ```

## 创建共享类 {id=create-shared-classes}

创建实现计数器数据结构的类，供所有目标平台共享。

1. 在 `core/src/commonMain` 或 `shared/src/commonMain` 目录中创建 `UnsafeCounter.kt` 文件。

   ```kotlin
   ```
   { src="kotlinx-lincheck/UnsafeCounterTests.kt" include-symbol="UnsafeCounter" }

2. 在同一目录中创建 `SafeCounter.kt` 文件。

   ```kotlin
   ```
   { src="kotlinx-lincheck/SafeCounterTests.kt" include-lines="6-7,10-18" }

## 编写共享测试 {id=write-shared-tests}

编写[在所有目标平台上运行](https://kotlinlang.org/docs/multiplatform/multiplatform-run-tests.html#add-tests)的测试。

1. 在 `core/src/commonTest` 或 `shared/src/commonTest` 目录中创建 `UnsafeCounterTest.kt` 文件。

   ```kotlin
   ```
   { src="kotlinx-lincheck/UnsafeCounterTests.kt" include-lines="6-8,17-25" }

2. 在同一目录中创建 `SafeCounterTest.kt` 文件。

   ```kotlin
   ```
   { src="kotlinx-lincheck/SafeCounterTests.kt" include-lines="8-10,20-28" }

## 编写 JVM 专用测试 {id=write-jvm-specific-tests}

编写[仅在基于 JVM 的目标平台上运行](https://kotlinlang.org/docs/multiplatform/multiplatform-run-tests.html#add-platform-specific-tests)的测试。

1. 在 [JVM 专用测试目录](#set-up-a-project)中创建 `UnsafeCounterConcurrentTest.kt` 文件。

   * Android + iOS 使用 `shared/src/androidHostTest/kotlin`。
   * 桌面 + iOS 使用 `shared/src/jvmTest/kotlin`。
   * 包含服务器目标平台的项目使用 `core/src/jvmTest/kotlin`。

   ```kotlin
   ```
   { src="kotlinx-lincheck/UnsafeCounterTests.kt" include-lines="3-6,26-40" }

2. 在同一目录中创建 `SafeCounterConcurrentTest.kt` 文件。

   ```kotlin
   ```
   { src="kotlinx-lincheck/SafeCounterTests.kt" include-lines="3-5,8,29-43" }

## 运行测试 {id=run-the-tests}

现在，项目中应该已有计数器数据结构的共享实现、共享测试
和 JVM 专用测试。项目目录结构应如下图所示。

<tabs>
<tab title="Android + iOS">
   <img src="android-ios-structure.png"
        alt="Android 和 iOS 项目的文件结构截图。"
        width="300"/>
</tab>
<tab title="服务器 + iOS">
   <img src="server-ios-structure.png"
        alt="服务器和 iOS 项目的文件结构截图。"
        width="300"/>
</tab>
<tab title="桌面 + iOS">
   <img src="desktop-ios-structure.png"
        alt="桌面和 iOS 项目的文件结构截图。"
        width="300"/>
</tab>
<tab title="服务器 + 桌面 + iOS">
   <img src="server-desktop-ios-structure.png"
        alt="服务器、桌面和 iOS 项目的文件结构截图。"
        width="300"/>
</tab>
</tabs>

可以通过上下文菜单、快捷键或 Gradle 任务来运行单个测试。
如果运行 Gradle 的 `allTests` 任务，项目中的每个测试都会由相应的测试运行器执行。

![IntelliJ IDEA 的 Gradle 插件截图，突出显示了 Tasks | Verification | allTests 任务。](gradle-all-tests.png){width=300}

例如，JVM 专用测试会由 JVM 测试运行器执行。

![测试执行报告截图。Lincheck 测试带有 jvm 标签。](tests-executed-with-jvm.png){width=300}

## 对 JVM 以外平台的支持 {id=support-for-platforms-other-than-the-jvm}

Lincheck 今后不太可能支持其他平台。

Lincheck 在[操作字节码](lincheck-testing-strategies.md#model-checking)时高度依赖 JVM，
因此很难在其他平台上实现模型检查。此外，同时在多个平台上进行模型检查的价值也很有限，
因为 Lincheck 在确定性的沙箱环境中测试代码，
无论使用哪个平台，测试结果都会相同。

## 另请参阅 {id=see-also}

* 深入了解 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html)
* 浏览 [Lincheck 文档](lincheck-getting-started.md)
