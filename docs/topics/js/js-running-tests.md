[//]: # (title: 在 Kotlin/JS 中运行测试)

Kotlin Multiplatform Gradle 插件支持多种测试运行器，可以通过 Gradle 配置指定要使用的运行器。

在 Kotlin/JS 中运行测试的一般流程是先添加测试依赖项，在构建文件中配置测试任务，然后添加并运行测试。

在浏览器中测试时，有以下两种选择。

* [Karma](https://karma-runner.github.io/) 测试运行器。
* 新的浏览器测试 DSL。

> Karma 项目已[弃用](https://github.com/karma-runner/karma#karma)，预计不会再推出新功能或修复缺陷。建议尝试新的 Kotlin 浏览器测试 DSL。
>
> 新的浏览器测试 DSL 目前处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能发生变化。需要使用 `@OptIn(ExperimentalJsTestDsl::class)` 注解选择加入。
>
{style="warning"}

## 添加测试依赖项 {id="add-test-dependencies"}

创建多平台项目时，只需在 `commonTest` 中声明一项依赖，即可为所有源码集（包括 JavaScript 目标平台的源码集）添加测试依赖项。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
kotlin {
    sourceSets {
        commonTest.dependencies {
            implementation(kotlin("test")) // Enables test annotations and functionality in JS
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
kotlin {
    sourceSets {
        commonTest {
            dependencies {
                implementation kotlin("test") // Enables test annotations and functionality in JS
            }
        }
    }
}
```

</tab>
</tabs>

## 配置浏览器 {id="configure-browsers"}

要在指定的浏览器中运行 Kotlin/JS 测试，请调整 Gradle 构建文件中 `browser {}` 配置块的设置。

插件默认使用[无头模式的 Chrome](https://chromium.googlesource.com/chromium/src/+/lkgr/headless/README.md)运行浏览器测试。Kotlin Multiplatform Gradle 插件默认不附带任何浏览器。要启用其他浏览器，请在 Karma 中使用 `testTask {}` 块，或在新的浏览器测试 DSL 中使用 `test {}` 块。以下示例列出了所有可用选项。

<tabs group="js-test-dsl">
<tab title="Karma" group-key="karma">

```kotlin
kotlin {
    js {
        browser {
            testTask {
                useKarma {
                    useIe()
                    useSafari()
                    useFirefox()
                    useChrome()
                    useChromeCanary()
                    useChromeHeadless()
                    usePhantomJS()
                    useOpera()
                }
            }
        }
    }
}
```

使用 Karma 时，需要在目标系统（本地或 CI 环境）上安装所需的全部浏览器。

有关 Karma 功能的更多信息，请参阅[配置 Kotlin/JS 项目](js-project-setup.md#karma)。

</tab>
<tab title="浏览器测试 DSL" group-key="Browser-test-dsl">

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalJsTestDsl

kotlin {
    js {
        browser {
            @OptIn(ExperimentalJsTestDsl::class)
            test {
                chromium()
                firefox()
                webkit() // Safari browser
            }
        }
    }
}
```

使用新的浏览器测试 DSL 时，Kotlin Multiplatform Gradle 插件会在首次运行时通过 [`playwright install`](https://playwright.dev/docs/browsers#install-browsers) 命令安装所需的浏览器。此后，Playwright 会管理这些浏览器的安装位置，不会使用本机已有的浏览器。

有关新浏览器测试 DSL 的其他设置，请参阅[高级配置](#advanced-configuration)。

</tab>
</tabs>

## 添加测试 {id="add-a-test"}

要检查测试能否正常执行，请创建 `src/jsTest/kotlin/AppTest.kt` 文件，并写入以下内容。

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals

@Test
fun thingsShouldWork() {
    assertEquals(listOf(3,2,1), listOf(1,2,3).reversed())
}

@Test
fun thingsShouldBreak() {
    assertEquals(listOf(1,2,3), listOf(1,2,3).reversed())
}
```

## 运行测试 {id="run-tests"}

要在浏览器中运行测试，请执行 `jsBrowserTest` 任务，或使用 IntelliJ IDEA 编辑器左侧的图标运行全部测试或单个测试。

![Gradle 的 browserTest 任务](browsertest-task.png){width=700}

也可以使用 Gradle Wrapper 在命令行中运行测试。

```bash
./gradlew jsBrowserTest
```

在 IntelliJ IDEA 中运行测试后，**Run** 工具窗口会显示测试结果。单击失败的测试可查看堆栈跟踪，双击即可跳转到对应的测试代码。

![IntelliJ IDEA 中的测试结果](test-stacktrace-ide.png){width=700}

无论以何种方式执行测试，每次运行后，Gradle 都会在 `build/reports/tests/jsBrowserTest/index.html` 生成排版好的测试报告。用浏览器打开此文件，也能查看测试结果概览。

![Gradle 测试摘要](test-summary.png){width=700}

运行上面的示例测试时，一个测试通过，另一个失败，通过率为 50%。单击报告中的链接可以查看各个测试用例的详细信息。

![Gradle 摘要中失败测试的堆栈跟踪](failed-test.png){width=700}

## 高级配置 {id="advanced-configuration"}
<primary-label ref="experimental-opt-in"/>

> 本节仅适用于新的实验性浏览器测试 DSL。
>
{style="note"}

新的浏览器测试 DSL 力求精简，不依赖特定工具。当前实现使用了以下工具。

* [Playwright](https://playwright.dev/) 用于驱动浏览器和管理浏览器发行版，支持 Chromium、Firefox 和 WebKit（Safari）浏览器引擎。
* [Mocha](https://mochajs.org/) 用作测试运行器。
* [webpack](https://webpack.js.org/) 用作打包工具（计划改用 [Vite](https://vite.dev/)，详见[后续版本计划](https://youtrack.jetbrains.com/issue/KT-48308/)）。

DSL 将超时时间、无头模式和各运行器的选项公开为 Gradle 属性。因此，你可以让多个运行器共用默认值，为特定浏览器覆盖默认值，还可以通过提供程序延迟计算属性值。

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalJsTestDsl
import kotlin.time.Duration.Companion.seconds

kotlin {
    js {
        browser {
            @OptIn(ExperimentalJsTestDsl::class)
            test {
                // Configures the default timeout for all runners with kotlin.Duration
                timeout = 30.seconds

                // Configures headless mode using Gradle providers
                headless = providers
                    .environmentVariable("IS_IN_CI")
                    .map { it.toBoolean() }
                    .orElse(false)

                // Enables and configures the Chromium runner with a custom name
                chromium("chromium-no-webgl2") {
                    // Overrides the default timeout for this runner
                    timeout = 10.seconds

                    // Chromium-specific extra launch argument
                    launchArgs.add("--disable-webgl2")
                }

                // Enables the Firefox runner
                firefox()

                // Enables and configures the WebKit runner
                webkit("safari") {
                    timeout = 35.seconds
                }
            }
        }
    }
}
```

在 `test {}` 块中可以直接为所有测试运行器设置选项。要为某个运行器覆盖通用选项，请为其指定自定义名称，并在对应的运行器配置块中设置不同的值。本例中，Chromium 和 WebKit（Safari）的超时时间分别为 10 秒和 35 秒，而 Firefox 使用通用的 30 秒超时时间。

每个运行器都以各自的名称注册，因此从测试报告中可以看出每项结果来自哪个浏览器。

## 面向插件作者的配置 {id="configuration-for-plugin-authors"}
<primary-label ref="experimental-opt-in"/>

> 本节仅适用于新的实验性浏览器测试 DSL。
>
{style="note"}

如果你基于 Kotlin Multiplatform Gradle 插件编写 Gradle 插件，还可以通过新的浏览器测试 DSL 访问浏览器运行器，获取生成的测试包的位置。

Kotlin 使用默认的[测试运行器页面](https://github.com/Kotlin/kotlin-web-helpers/blob/main/static/test.html)生成用于运行浏览器测试的测试包。要替换默认页面，请通过 `testsLocation` 属性指定其他位置。

```kotlin
kotlin {
    js {
        browser {
            @OptIn(ExperimentalJsTestDsl::class)
            test {
                // Implement customJsTestsLocation to modify or replace the default JS test bundle
                @OptIn(DelicateKotlinGradlePluginApi::class)
                testsLocation = customJsTestsLocation(extendFrom = defaultTestsLocationProvider)

                chromium()
            }
        }
    }
}
```

自定义测试打包工具可以集成你自己的开发服务器、打包工具或测试运行器。通过 `defaultTestsLocationProvider` 属性可以获取默认位置，在此基础上扩展功能，无需从头实现。

每个测试位置都通过 `KotlinJsTestsLocation` 接口公开生成的测试包所在的目录（`bundleLocation`）、测试页面名称（`testHtmlFileName`）和浏览器打开的 URL（`url`）。

利用这些 API，你可以执行以下操作。

* 自定义浏览器打开的 URL。每个浏览器运行器都有自己的测试位置，因此既可以在 `test {}` 块中为所有运行器覆盖该设置，也可以只为某个运行器覆盖它。
* 更改测试包的位置，例如向包中添加其他文件。
* 对生成的测试包进行后处理。注册自定义任务，在浏览器打开文件之前修改文件，例如向 `test.html` 注入自定义配置。

使用这些 API 构建插件时，请注意以下限制。

* 配置 `subtarget.test` 会启用新的测试流程并停用 Karma。目前没有可靠的方法来检测用户选择了哪种流程。
* 目前无法可靠地延迟配置特定的浏览器运行器，因此必须在 `afterEvaluate` 中进行配置。也可以考虑让用户显式设置测试位置，或提供 `myPluginChromium()` 等装饰函数。

## 提供反馈 {id="leave-feedback"}

新的浏览器测试 DSL 正在积极开发中，计划在后续 Kotlin 版本中加入调试等新功能。

欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-66897) 或 Slack 的 [#javascript](https://kotlinlang.slack.com/archives/C0B8L3U69) 频道提供反馈。
