[//]: # (title: 使用 JUnit 测试 Compose Multiplatform 界面)

Compose Multiplatform 桌面版提供了一套基于 JUnit 和 Jetpack Compose 测试 API 的测试 API。实现细节请参见 Jetpack Compose 文档中的[测试 Compose 布局](https://developer.android.com/develop/ui/compose/testing)指南。

> 有关所有受支持平台均可使用的界面测试功能，请参见[测试 Compose Multiplatform 界面](compose-test.md)。
>
{style="tip"}

为演示如何运行基于 JUnit 的测试，我们从一个使用 [Kotlin Multiplatform 向导](https://kmp.jetbrains.com/)生成的项目开始。如果是向现有项目中添加测试，可能需要将路径和命令中的 `shared` 替换为待测模块的名称。

请按以下步骤创建测试源码集并添加必要的依赖项。

1. 创建测试目录 `shared/src/desktopTest/kotlin`。
2. 在 `shared/build.gradle.kts` 文件中添加以下依赖项。

   ```kotlin
   kotlin { 
       //...
       sourceSets { 
           //...
           val desktopTest by getting { 
               dependencies {
                   implementation(compose.desktop.uiTestJUnit4)
                   implementation(compose.desktop.currentOs)
               }
           }
       }
   }
   ```

3. 创建名为 `ExampleTest.kt` 的测试文件，并将以下代码复制到该文件中。

    ```kotlin
    import androidx.compose.material.*
    import androidx.compose.runtime.*
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.test.*
    import androidx.compose.ui.platform.testTag
    import androidx.compose.ui.test.junit4.v2.createComposeRule
    import org.junit.Rule
    import org.junit.Test
    
    class ExampleTest {
        @get:Rule
        val rule = createComposeRule()
    
        @Test
        fun myTest(){
            // Declares a mock UI to demonstrate API calls
            //
            // Replace with your own declarations to test the code in your project
            rule.setContent {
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
    
            // Tests the declared UI with assertions and actions of the JUnit-based testing API
            rule.onNodeWithTag("text").assertTextEquals("Hello")
            rule.onNodeWithTag("button").performClick()
            rule.onNodeWithTag("text").assertTextEquals("Compose")
        }
    }
    ```

4. 要运行测试，请点击 `myTest()` 函数旁边编辑器边栏中的运行图标，或在终端中运行以下命令。

   ```shell
   ./gradlew desktopTest
   ```
   
## 下一步 {id=what-s-next}

* 了解如何[创建并运行多平台测试](multiplatform-run-tests.md)。
* 有关在 Kotlin 项目中使用 JUnit 进行测试的概述，请参见[在 JVM 上使用 JUnit 测试代码](https://kotlinlang.org/docs/jvm-test-using-junit.html)教程。
