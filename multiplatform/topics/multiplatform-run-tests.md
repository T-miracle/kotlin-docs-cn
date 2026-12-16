[//]: # (title: 教程：测试多平台应用)

<secondary-label ref="IntelliJ IDEA"/>
<secondary-label ref="Android Studio"/>

<tldr>
<p>本教程使用 IntelliJ IDEA，你也可以在 Android Studio 中跟随本教程操作。这两个 IDE 具有相同的核心功能，对 Kotlin Multiplatform 的支持也相同。</p>
</tldr>

在本教程中，你将学习如何在 Kotlin Multiplatform 应用中创建、配置和运行测试。

多平台项目中的测试可分为两类：

* 通用代码测试。在任意平台上，都可以使用该平台支持的任意框架来运行这类测试。
* 平台专属代码测试。测试特定平台的逻辑时，这类测试必不可少。它们使用平台专属的测试框架，
  可以利用这些框架提供的额外功能，例如更丰富的 API 和更多种类的断言。

多平台项目同时支持这两类测试。本教程先介绍如何在一个简单的 Kotlin Multiplatform 项目中为通用代码配置、创建和运行单元测试。然后，你将练习一个更复杂的示例，分别测试通用代码和平台专属代码。

> 本教程假定你已熟悉以下内容：
> * Kotlin Multiplatform 项目的布局。如果你还不熟悉，
    请先完成[这篇教程](multiplatform-upgrade-app.md)。
> * [JUnit](https://junit.org/junit5/) 等常用单元测试框架的基础知识。
>
{style="tip"}

## 测试简单的多平台项目 {id=test-a-simple-multiplatform-project}

### 创建项目 {id=create-a-project}

1. 按照[快速入门指南](quickstart.md)中的说明，[设置 Kotlin Multiplatform 开发环境](quickstart.md#set-up-the-environment)。
2. 在 IntelliJ IDEA 中选择 **File** | **New** | **Project**。
3. 在左侧面板中选择 **Kotlin Multiplatform**。
4. 在 **New Project** 窗口中填写以下字段：

    * **Name**：KMP testing
    * **Project ID**：kmp.project.testing

5. 选择 **Android** 目标。
   如果你使用的是 Mac，也请选择 **iOS**。确保选中 **Do not share UI**。
6. 取消勾选 **Include tests**，点击 **Create**。

   ![创建简单的多平台项目](create-test-multiplatform-project.png){width=800}

### 编写代码 {id=write-code}

在 `sharedLogic/src/commonMain/kotlin` 目录中新建 `common.example.search` 包。在这个包中新建 Kotlin 文件 `Grep.kt`，添加以下函数：

```kotlin
fun grep(lines: List<String>, pattern: String, action: (String) -> Unit) {
    val regex = pattern.toRegex()
    lines.filter(regex::containsMatchIn)
        .forEach(action)
}
```

这个函数模拟了 [UNIX 的 `grep` 命令](https://en.wikipedia.org/wiki/Grep)。它接受若干行文本、一个用作正则表达式的模式，以及一个每找到一行匹配文本就调用一次的函数。

### 添加测试 {id=add-tests}

现在来测试通用代码。为此，需要一个用于存放通用测试的源码集，并为它添加对 [`kotlin.test`](https://kotlinlang.org/api/latest/kotlin.test/) API 库的依赖。

1. 检查 `sharedLogic/build.gradle.kts` 文件中是否已声明对 `kotlin.test` 库的依赖：

    ```kotlin
   sourceSets {
       //...
       commonTest.dependencies {
           implementation(libs.kotlin.test)
       }
   }
   ```
   
2. `commonTest` 源码集存放所有通用测试。你需要在项目中创建一个同名目录：

    1. 右键点击 `sharedLogic/src` 目录，选择 **New | Directory**。IDE 会列出可选项。
    2. 开始输入 `commonTest/kotlin` 路径以缩小范围，然后从列表中选中它：

      ![创建通用测试目录](create-common-test-dir.png){width=350}

3. 在 `commonTest/kotlin` 目录中新建 `common.example.search` 包。
4. 在这个包中新建 `Grep.kt` 文件，添加以下单元测试：

    ```kotlin
    import kotlin.test.Test
    import kotlin.test.assertContains
    import kotlin.test.assertEquals
    
    class GrepTest {
        companion object {
            val sampleData = listOf(
                "123 abc",
                "abc 123",
                "123 ABC",
                "ABC 123"
            )
        }
    
        @Test
        fun shouldFindMatches() {
            val results = mutableListOf<String>()
            grep(sampleData, "[a-z]+") {
                results.add(it)
            }
    
            assertEquals(2, results.size)
            for (result in results) {
                assertContains(result, "abc")
            }
        }
    }
    ```

可以看到，导入的注解和断言都不依赖于特定平台或框架。稍后运行此测试时，测试运行器将由平台专属框架提供。

#### 探索 `kotlin.test` API {id=explore-the-kotlin-test-api initial-collapse-state="collapsed" collapsible="true"}

[`kotlin.test`](https://kotlinlang.org/api/latest/kotlin.test/) 库提供了与平台无关的注解和断言，供你在测试中使用。`Test` 等注解会映射到所选框架提供的同名注解或功能最接近的等效注解。

断言通过 [`Asserter` 接口](https://kotlinlang.org/api/latest/kotlin.test/kotlin.test/-asserter/)的实现来执行。该接口定义了测试中常用的各种检查。这个 API 有默认实现，但通常你会使用特定框架提供的实现。

例如，JVM 支持 JUnit 4、JUnit 5 和 TestNG 框架。在 Android 上，调用 `assertEquals()` 可能会转而调用 `asserter.assertEquals()`，其中 `asserter` 对象是 `JUnit4Asserter` 的实例。在 iOS 上，则会将 `Asserter` 类型的默认实现与 Kotlin/Native 测试运行器配合使用。

### 运行测试 {id=run-tests}

你可以选择以下任意一种方式运行测试：

* 点击编辑器左侧边栏中的 **Run** 图标，运行 `shouldFindMatches()` 测试函数。
* 使用测试文件的上下文菜单运行该文件。
* 点击编辑器左侧边栏中的 **Run** 图标，运行 `GrepTest` 测试类。

还可以使用快捷键 <shortcut>⌃ ⇧ F10</shortcut>/<shortcut>Ctrl+Shift+F10</shortcut>。无论选择哪种方式，你都会看到可供运行测试的目标列表：

![运行测试任务](run-test-tasks.png){width=300}

选择 `android` 时，测试使用 JUnit 4 运行。选择 `iosSimulatorArm64` 时，Kotlin 编译器会检测测试注解并创建一个_测试二进制文件_，由 Kotlin/Native 自带的测试运行器执行。

下面是一次成功运行测试后的输出示例：

![测试输出](run-test-results.png){width=700}

## 测试更复杂的项目 {id=work-with-more-complex-projects}

### 为通用代码编写测试 {id=write-tests-for-common-code}

你已经为通用代码中的 `grep()` 函数创建了测试。接下来，我们用 `CurrentRuntime` 类演示更复杂的通用代码测试。该类包含代码执行平台的详细信息。例如，在本地 JVM 上运行 Android 单元测试时，平台名称和版本可能分别为“OpenJDK”和“17.0”。

创建 `CurrentRuntime` 实例时，应以字符串形式传入平台名称和版本，其中版本可选。如果提供了版本字符串且该字符串以数字开头，只需保留开头的数字部分。

1. 在 `commonMain/kotlin` 目录中新建 `org.kmp.testing` 包。
2. 在这个包中新建 `CurrentRuntime.kt` 文件，添加以下实现：

    ```kotlin
    class CurrentRuntime(val name: String, rawVersion: String?) {
        companion object {
            val versionRegex = Regex("^[0-9]+(\\.[0-9]+)?")
        }
    
        val version = parseVersion(rawVersion)
    
        override fun toString() = "$name version $version"
    
        private fun parseVersion(rawVersion: String?): String {
            val result = rawVersion?.let { versionRegex.find(it) }
            return result?.value ?: "unknown"
        }
    }
    ```

3. 在 `commonTest/kotlin` 目录中新建 `org.kmp.testing` 包。
4. 在这个包中新建 `CurrentRuntimeTest.kt` 文件，添加以下与平台和框架无关的测试：

    ```kotlin
    import kotlin.test.Test
    import kotlin.test.assertEquals

    class CurrentRuntimeTest {
        @Test
        fun shouldDisplayDetails() {
            val runtime = CurrentRuntime("MyRuntime", "1.1")
            assertEquals("MyRuntime version 1.1", runtime.toString())
        }
    
        @Test
        fun shouldHandleNullVersion() {
            val runtime = CurrentRuntime("MyRuntime", null)
            assertEquals("MyRuntime version unknown", runtime.toString())
        }
    
        @Test
        fun shouldParseNumberFromVersionString() {
            val runtime = CurrentRuntime("MyRuntime", "1.2 Alpha Experimental")
            assertEquals("MyRuntime version 1.2", runtime.toString())
        }
    
        @Test
        fun shouldHandleMissingVersion() {
            val runtime = CurrentRuntime("MyRuntime", "Alpha Experimental")
            assertEquals("MyRuntime version unknown", runtime.toString())
        }
    }
    ```

你可以使用 [IDE 提供的任意一种方式](#run-tests)运行此测试。

### 添加平台专属测试 {id=add-platform-specific-tests}

> 为了简洁起见，这里使用[预期声明和实际声明机制](multiplatform-connect-to-apis.md)。
> 如果代码更复杂，使用接口和工厂函数会更合适。
>
{style="note"}

你已经学会了为通用代码编写测试。接下来，我们将探索如何为 Android 和 iOS 编写平台专属测试。

为了创建 `CurrentRuntime` 实例，请在通用代码的 `CurrentRuntime.kt` 文件中按如下方式声明一个函数：

```kotlin
expect fun determineCurrentRuntime(): CurrentRuntime
```

必须为每个受支持的平台分别实现该函数，否则构建会失败。除了为每个平台实现该函数，还应提供相应的测试。下面就为 Android 和 iOS 编写这些测试。

#### Android 端 {id=for-android}

1. 在 `androidMain/kotlin` 目录中新建 `org.kmp.testing` 包。
2. 在这个包中新建 `AndroidRuntime.kt` 文件，为预期函数
   `determineCurrentRuntime()` 添加以下实际实现：

    ```kotlin
    actual fun determineCurrentRuntime(): CurrentRuntime {
        val name = System.getProperty("java.vm.name") ?: "Android"
    
        val version = System.getProperty("java.version")
    
        return CurrentRuntime(name, version)
    }
    ```

3. 在 `sharedLogic/src` 目录下创建测试目录：
 
   1. 右键点击 `sharedLogic/src` 目录，选择 **New | Directory**。IDE 会列出可选项。
   2. 开始输入 `androidHostTest/kotlin` 路径以缩小范围，然后从列表中选中它：

      ![创建 Android 测试目录](create-android-test-dir.png){width=350}

4. 在 `androidHostTest/kotlin` 目录中新建 `org.kmp.testing` 包。
5. 在这个包中新建 `AndroidRuntimeTest.kt` 文件，添加以下 Android 测试。
   为使测试通过，请务必填入运行时的实际名称和版本。当然，看看测试失败时的情况也很有帮助：

    ```kotlin
    import kotlin.test.Test
    import kotlin.test.assertContains
    import kotlin.test.assertEquals
    
    class AndroidRuntimeTest {
        @Test
        fun shouldDetectAndroid() {
            val runtime = determineCurrentRuntime()
            assertContains(runtime.name, "OpenJDK")
            assertEquals(runtime.version, "21.0")
        }
    }
    ```
   
你可能会好奇为什么 Android 专属测试会在本地 JVM 上运行。这是因为它们作为本地单元测试在当前计算机上执行。正如 [Android Studio 文档](https://developer.android.com/studio/test/test-in-android-studio)所述，这些测试与在设备或模拟器上运行的插桩测试有所不同。

你还可以为项目添加其他类型的测试。有关插桩测试，请参阅这篇 [Touchlab 指南](https://touchlab.co/understanding-and-configuring-your-kmm-test-suite/)。

#### iOS 端 {id=for-ios}

1. 在 `iosMain/kotlin` 目录中新建 `org.kmp.testing` 目录。
2. 在这个目录中新建 `IOSRuntime.kt` 文件，为预期函数
   `determineCurrentRuntime()` 添加以下实际实现：

    ```kotlin
    import kotlin.experimental.ExperimentalNativeApi
    import kotlin.native.Platform
    
    @OptIn(ExperimentalNativeApi::class)
    actual fun determineCurrentRuntime(): CurrentRuntime {
        val name = Platform.osFamily.name.lowercase()
        return CurrentRuntime(name, null)
    }
    ```

3. 在 `sharedLogic/src` 目录下新建一个目录：
   
   1. 右键点击 `sharedLogic/src` 目录，选择 **New | Directory**。IDE 会列出可选项。
   2. 开始输入 `iosTest/kotlin` 路径以缩小范围，然后从列表中选中它：

4. 在 `iosTest/kotlin` 目录中新建 `org.kmp.testing` 目录。
5. 在这个目录中新建 `IOSRuntimeTest.kt` 文件，添加以下 iOS 测试：

    ```kotlin 
    import kotlin.test.Test
    import kotlin.test.assertEquals
    
    class IOSRuntimeTest {
        @Test
        fun shouldDetectOS() {
            val runtime = determineCurrentRuntime()
            assertEquals(runtime.name, "ios")
            assertEquals(runtime.version, "unknown")
        }
    }
    ```

### 运行多项测试并分析报告 {id=run-multiple-tests-and-analyze-reports}

至此，你已完成通用代码、Android 和 iOS 平台的实现以及相应测试。项目目录结构应大致如下：

![完整的项目结构](code-and-test-structure.png){width=300}

你可以从上下文菜单或使用快捷键运行单个测试，也可以使用 Gradle 任务。例如，运行 Gradle 的 `allTests` 任务时，项目中的每项测试都会由相应的测试运行器执行：

![Gradle 测试任务](gradle-alltests.png){width=700}

运行测试时，除了 IDE 中的输出，还会生成 HTML 报告。你可以在 `sharedLogic/build/reports/tests` 目录中找到这些报告：

![多平台测试的 HTML 报告](shared-tests-folder-reports.png){width=300}

运行 `allTests` 任务，查看生成的报告：

* `allTests/index.html` 文件包含通用测试与 iOS 测试的合并报告。
  iOS 测试依赖通用测试，并在通用测试之后运行。
* `testDebugUnitTest` 和 `testReleaseUnitTest` 文件夹中分别包含 Android 两种默认构建类型的测试报告。
  目前，Android 测试报告不会自动合并到 `allTests` 报告中。

![多平台测试的 HTML 报告](multiplatform-test-report.png){width=700}

## 多平台项目中的测试原则 {id=rules-for-using-tests-in-multiplatform-projects}

现在，你已经在 Kotlin Multiplatform 应用中创建、配置并运行了测试。今后在项目中编写和运行测试时，请记住以下几点：

* 为通用代码编写测试时，只使用 [kotlin.test](https://kotlinlang.org/api/latest/kotlin.test/) 等多平台库。将依赖项添加到
  `commonTest` 源码集。
* 仅间接使用 `kotlin.test` API 中的 `Asserter` 类型。
  虽然 `Asserter` 实例可见，但在测试中无需直接使用它。
* 始终使用测试库提供的 API。
  编译器和 IDE 会阻止你在通用测试中使用特定框架的专属功能。
* 虽然可以使用任意受支持的框架运行 `commonTest` 中的测试，但建议用计划采用的每个框架
  分别运行一次测试，检查开发环境是否配置正确。
* 考虑物理行为的差异。例如，不同平台和设备的滚动惯性和摩擦系数不同，
  因此即使设置相同的滚动速度，最终的滚动位置也可能不同。务必在目标平台上测试组件，确保其行为符合预期。
* 为平台专属代码编写测试时，可以使用相应框架提供的功能，例如
  注解和扩展。
* 既可以从 IDE 运行测试，也可以使用 Gradle 任务。
* 运行测试时会自动生成 HTML 测试报告。

## 下一步 {id=what-s-next}

* 参阅[了解多平台项目结构](multiplatform-discover-project.md)，探索多平台项目的布局。
* [TestBalloon](https://infix-de.github.io/testBalloon/latest/) 是一个多平台测试框架，支持
  所有 Kotlin Multiplatform 目标以及 [Kotlin Power Assert](https://kotlinlang.org/docs/power-assert.html) 等断言库。
* [Kotest](https://kotest.io/) 是另一个多平台测试框架，支持使用多种风格编写测试，
  还提供了补充常规测试的方法，包括[数据驱动测试](https://kotest.io/docs/framework/datatesting/data-driven-testing.html)和[基于属性的测试](https://kotest.io/docs/proptest/property-based-testing.html)。