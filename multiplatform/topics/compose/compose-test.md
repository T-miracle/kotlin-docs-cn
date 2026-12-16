[//]: # (title: 测试 Compose Multiplatform 界面)

Compose Multiplatform 界面测试与 Jetpack Compose 测试 API 使用相同的查找器、断言、操作和匹配器。如果你不熟悉这些概念，请先阅读 [Jetpack Compose 指南](https://developer.android.com/jetpack/compose/testing)。

> 此 API 仍处于[实验性阶段](supported-platforms.md#compose-multiplatform-ui-framework-stability-levels)，将来可能会发生变化。
>
{style="warning"}

## Compose Multiplatform 测试与 Jetpack Compose 测试有何不同 {id="how-compose-multiplatform-testing-is-different-from-jetpack-compose"}

Compose Multiplatform 的通用测试 API 并不依赖于 JUnit 的 `TestRule` 类。相反，你需要调用 `runComposeUiTest` 函数，并在 `ComposeUiTest` 接收对象上执行相应的测试函数。

[桌面端目标](compose-desktop-ui-testing.md)还提供了基于 JUnit 的 API。

## 使用 Compose Multiplatform 编写并运行测试 {id="writing-and-running-tests-with-compose-multiplatform"}

首先，将用于测试的源码集以及所需的依赖项添加到该模块中。然后，编写并运行示例测试程序，并尝试对其进行自定义修改。

### 创建测试源码集并添加测试库依赖项 {id="create-the-test-source-set-and-add-the-testing-library-to-dependencies"}

本文以 [Kotlin Multiplatform 向导](https://kmp.jetbrains.com/)生成的项目结构为例。如果要向现有项目添加测试，可能需要将路径和命令中的 `shared` 替换为待测模块的名称。

在 Kotlin Multiplatform 向导中勾选 **Include tests** 后，向导会生成基本的测试结构，包括相应的 `*Test` 源码集。

配置 UI 测试库：在 `shared/build.gradle.kts` 文件中，将 UI 测试库添加到 `commonTest` 源码集的依赖项中。

```kotlin
kotlin {
    //...
    sourceSets {
        // Adds the common test dependency
        commonTest.dependencies {
            //...
            implementation("org.jetbrains.compose.ui:ui-test:%org.jetbrains.compose%")
        }

        // Adds the desktop test dependency
        jvmTest.dependencies { 
            implementation(compose.desktop.currentOs)
        }
    }
}
```

如果需要运行 Android 插桩测试（例如在模拟器上运行），请按以下步骤修改 Gradle 配置。
   
1. 在 `shared/build.gradle.kts` 文件的 `androidLibrary {}` 块中添加以下代码，让插桩测试源码集依赖通用测试源码集。

   ```kotlin
   kotlin {
       //...
       androidLibrary {
           withDeviceTestBuilder { 
               sourceSetTreeName = "test"
           }
       } 
   }
   ```
   
2. 在 `androidApp/build.gradle.kts` 文件的 `android.defaultConfig {}` 块中添加以下代码，配置 Android 插桩测试运行器。

   ```kotlin
   android {
       //...
       defaultConfig {
           //...
           testInstrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
       }
   }
   ```

3. 在 `androidApp/build.gradle.kts` 文件的顶层 `dependencies {}` 块中添加所需的依赖项。

    ```kotlin
    dependencies { 
        androidTestImplementation("androidx.compose.ui:ui-test-junit4-android:%androidx.compose%")
        debugImplementation("androidx.compose.ui:ui-test-manifest:%androidx.compose%")
    }
    ```
4. 在主菜单中选择 **Build | Sync Project with Gradle Files**，或点击构建脚本编辑器中的 Gradle 刷新按钮。

5. 为插桩测试创建 `shared/src/androidDeviceTest` 源码集。即使大部分测试都位于 `commonTest` 源码集中，`androidDeviceTest` 目录中也至少应包含一个 `AndroidManifest.xml` 文件，用于指定测试所用的通用 Activity 类。

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <manifest xmlns:android="http://schemas.android.com/apk/res/android">
        <application>
            <activity
                    android:name="androidx.activity.ComponentActivity"
                    android:exported="true">
                <intent-filter>
                    <action android:name="android.intent.action.MAIN" />
                    <category android:name="android.intent.category.LAUNCHER" />
                </intent-filter>
            </activity>
        </application>
    </manifest>
    ```
    {collapsible="true" collapsed-title-line-number="5"}

现在可以为 Compose Multiplatform 界面编写并运行通用测试了。

### 编写并运行通用测试 {id="write-and-run-common-tests"}

在 `shared/src/commonTest/kotlin/<package>` 目录中，创建一个名为 `ExampleTest.kt` 的文件，然后将以下代码复制到该文件中：

```kotlin
import androidx.compose.material3.Button
import androidx.compose.material3.Text
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.test.ExperimentalTestApi
import androidx.compose.ui.test.assertTextEquals
import androidx.compose.ui.test.onNodeWithTag
import androidx.compose.ui.test.performClick
import androidx.compose.ui.test.v2.runComposeUiTest
import kotlin.test.Test

class ExampleTest {

    @OptIn(ExperimentalTestApi::class)
    @Test
    fun myTest() = runComposeUiTest {
        // Declares a mock UI to demonstrate API calls
        //
        // Replace with your own declarations to test the code of your project
        setContent {
            var text by remember { mutableStateOf("Hello") }
            Text(
                text = text,
                modifier = Modifier.testTag("text")
            )
            Button(
                onClick = { text = "Compose" },
                modifier = Modifier.testTag("button")
            ) {
                Text("Click me")
            }
        }

        // Tests the declared UI with assertions and actions of the Compose Multiplatform testing API
        onNodeWithTag("text").assertTextEquals("Hello")
        onNodeWithTag("button").performClick()
        onNodeWithTag("text").assertTextEquals("Compose")
    }
}
```

要运行测试，请执行以下操作：

<tabs>
<tab title="iOS 模拟器">

有两种选择：
* 在 IntelliJ IDEA 中，点击 `myTest()` 函数旁边编辑器边栏中的绿色运行图标，选择 **Run | ExampleTest.myTest**，然后选择 iOS 目标。
* 在终端中运行以下命令：

   ```shell
   ./gradlew :shared:iosSimulatorArm64Test
   ```

</tab>
<tab title="Android 模拟器">

在终端中运行以下命令：

```shell
./gradlew :shared:connectedAndroidTest
```

目前无法使用 `android (local)` 配置运行 Compose Multiplatform 测试，因此也无法通过 Android Studio 等 IDE 编辑器边栏中的运行图标启动测试。

</tab>
<tab title="桌面端">

你有两个选择：
* 点击 `myTest()` 函数旁边编辑器边栏中的绿色运行图标，选择 **Run | ExampleTest.myTest**，然后选择 JVM 目标。
* 在终端中运行以下命令：

   ```shell
   ./gradlew :shared:jvmTest
   ```

</tab>
<tab title="Wasm（无头浏览器）">

在终端中运行以下命令：

```shell
./gradlew :shared:wasmJsTest
```

</tab>
</tabs>

## 下一步 {id="what-s-next"}

现在你已经掌握了 Compose Multiplatform UI 测试的方法，或许还想了解一下更多与测试相关的资源：
* 关于 Kotlin Multiplatform 项目中测试的一般性介绍，请参阅[了解基本项目结构](multiplatform-discover-project.md#integration-with-tests)以及[测试你的多平台应用](multiplatform-run-tests.md)教程。
* 有关如何为桌面端目标设置并运行基于 JUnit 的测试的详细信息，请参阅[](compose-desktop-ui-testing.md)。
* 有关本地化测试的信息，请参阅[](compose-localization-tests.md#testing-locales-on-different-platforms)。
* 关于 Android Studio 中更高级的测试功能，包括自动化测试，可以在 Android Studio 文档中的[测试你的应用](https://developer.android.com/studio/test)这篇文章中找到相关内容。
