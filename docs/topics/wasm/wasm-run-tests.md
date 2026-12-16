[//]: # (title: 在 Kotlin/Wasm 中运行测试)

<web-summary>了解如何配置浏览器、编写和运行 Kotlin/Wasm 测试，以及查看测试结果。</web-summary>

可以在浏览器中运行 Kotlin/Wasm 测试，检查代码在应用实际运行环境中的行为。

本文介绍如何为 `wasmJs` 目标配置浏览器、编写测试并查看测试结果。要为 `wasmWasi` 目标运行测试，请参阅[Kotlin/Wasm 和 WASI 入门](wasm-wasi.md#test-the-application)。

在浏览器中测试时，有以下两种选择。

* 默认使用 [Karma](https://karma-runner.github.io/) 测试运行器。不过，Karma 项目已弃用，预计不会再推出新功能或修复缺陷。
* 也可以使用实验性的浏览器测试 DSL。它使用以下工具。

    * [Playwright](https://playwright.dev/) 根据指定的浏览器引擎自动下载并控制浏览器。
    * [Mocha](https://mochajs.org/) 在浏览器中运行测试。

> 浏览器测试 DSL 自 Kotlin 2.5.0 起可用，目前处于[实验阶段](components-stability.md#stability-levels-explained)，随时可能被移除或更改。请使用 `@OptIn(ExperimentalJsTestDsl::class)` 注解选择加入。
>
{style="warning"}

## 添加测试依赖项 {id="add-test-dependencies"}

要编写并运行测试，请向 `commonTest` 添加 `kotlin-test` 依赖项。这样就可以在 `commonTest` 及依赖它的源码集（如 `wasmJsTest`）中使用测试注解和断言函数。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
kotlin {
    sourceSets {
        commonTest.dependencies {
            // Enables test annotations and assertion functions for Kotlin/Wasm tests
            implementation(kotlin("test"))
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
                // Enables test annotations and assertion functions for Kotlin/Wasm tests
                implementation kotlin("test")
            }
        }
    }
}
```

</tab>
</tabs>

## 配置浏览器 {id="configure-browsers"}

可以指定符合[Kotlin/Wasm 要求](wasm-faq.md#which-browsers-support-kotlin-wasm)的浏览器来运行测试。默认情况下，Karma 使用[无头模式的 Chromium](https://chromium.googlesource.com/chromium/src/+/lkgr/headless/README.md)，实验性 DSL 使用 Chromium。要指定浏览器，请在 Karma 中使用 `testTask {}` 块，或在实验性浏览器测试 DSL 中使用 `test {}` 块。

<tabs group="wasm-test-configure">
<tab title="Karma" group-key="karma">

```kotlin
kotlin {
    wasmJs {
        browser {
            testTask {
                useKarma {
                    useSafari()
                    useFirefox()
                    useChrome()
                }
            }
        }
    }
}
```

使用 Karma 时，请在运行测试的计算机（如本机或 CI 运行器）上安装配置中指定的全部浏览器。

</tab>
<tab title="浏览器测试 DSL" group-key="browser-test-dsl">

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalJsTestDsl

kotlin {
    wasmJs {
        browser {
            @OptIn(ExperimentalJsTestDsl::class)
            test {
                chromium()
                firefox()
                webkit() // The engine used by Safari
            }
        }
    }
}
```

`chromium()` 函数会启用相应的浏览器运行器。如果添加了 `test {}` 块却没有启用任何浏览器运行器，Gradle 会发出警告并使用 Chromium。

</tab>
</tabs>

如果使用 IntelliJ IDEA，请单击 **Sync Gradle Changes** 加载更新后的配置。

### 配置浏览器运行器 {id="configure-browser-runners"}
<primary-label ref="experimental-opt-in"/>

> 本节仅适用于实验性浏览器测试 DSL。
>
{style="note"}

使用浏览器测试 DSL 时，可以为浏览器运行器自定义选项。

* 要让选项对所有浏览器运行器生效，请在 `test {}` 块中设置。
* 要为某个运行器覆盖选项，请在该运行器的配置块中设置。

以下示例将 Chromium 和 Firefox 的超时时间设为 10 秒，将 WebKit 的超时时间设为 35 秒。

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalJsTestDsl
import kotlin.time.Duration.Companion.seconds

kotlin {
    wasmJs {
        browser {
            @OptIn(ExperimentalJsTestDsl::class)
            test {
                // Sets the default timeout for all browser runners
                timeout = 10.seconds

                // Enables headless mode only in CI
                headless = providers
                    .environmentVariable("CI")
                    .map { it.toBoolean() }
                    .orElse(false)

                chromium()
                firefox()

                // Enables the WebKit runner and overrides the default timeout
                webkit("safari") {
                    timeout = 35.seconds
                }
            }
        }
    }
}
```

## 添加测试 {id="add-tests"}

将仅使用通用 API 的测试放入 `commonTest` 源码集，即可在模块的所有目标平台上运行。`wasmJsBrowserTest` 任务会将这些测试编译为 WebAssembly，并在浏览器中运行。

以下示例展示了一个测试类，其中特意设计了一个会失败的测试。

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals

class NumbersTest {
    @Test
    // Adds 2 to the largest safe JavaScript integer
    fun longKeepsPrecision() {
        val maxSafeJsInteger = 9_007_199_254_740_991L

        assertEquals(9_007_199_254_740_993L, maxSafeJsInteger + 2)
    }

    @Test
    fun intOverflows() {
        val sum = Int.MAX_VALUE + 1
        assertEquals(2_147_483_648L, sum.toLong())
    }
}
```

`longKeepsPrecision()` 能够通过测试，因为求和结果在 `Long` 的表示范围内。`intOverflows()` 则会失败，因为 `Int.MAX_VALUE` 加 `1` 时发生溢出，结果回绕为 `Int.MIN_VALUE`（`-2_147_483_648`），之后才调用 `toLong()` 进行转换。

## 运行测试 {id="run-tests"}

可以在 IntelliJ IDEA 或终端中运行 Kotlin/Wasm 浏览器测试。

* 在 IntelliJ IDEA 中，单击测试类或函数左侧的绿色 **Run** 图标，选择 **wasmJs** 选项。
* 在终端中进入项目根目录，执行 Gradle 任务 `wasmJsBrowserTest`。

      ```bash
      ./gradlew wasmJsBrowserTest
      ```

使用实验性 DSL 时，Playwright 会在首次运行测试时下载配置中指定的浏览器。后续运行可以复用已缓存的下载内容，因而可能更快。其他使用相同浏览器版本的项目也能复用缓存。

还可以通过以下方式查看测试结果。

* 在 IntelliJ IDEA 中，打开 **Run** 工具窗口。单击失败的测试可查看堆栈跟踪，双击即可跳转到对应的实现。测试名中方括号内的内容标明了目标平台、运行环境和浏览器运行器。

  ![失败的 Wasm 测试](wasm-failing-tests.png){width=800}

* 要查看 Gradle 测试报告，请在浏览器中打开 `/reports/tests/wasmJsBrowserTest/index.html`。单击报告中的链接即可查看各个测试用例的详细信息。

  ![包含失败的 Wasm 测试的 Gradle 报告](wasm-test-report.png){width=500}


在[上面的示例](#add-tests)中，`intOverflows()` 失败，因此测试通过率为 50%。要让该测试通过，请将表达式改为 `Int.MAX_VALUE.toLong() + 1`，先将 `Int.MAX_VALUE` 转换为 `Long`，再加 `1`。修改后重新运行示例，两个测试都会通过。

## 提供反馈 {id="leave-feedback"}

欢迎分享你在 Kotlin/Wasm 中运行测试的体验。

* ![Slack](slack.svg){width=25}{type="joined"} [获取 Slack 邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，在 [#webassembly](https://kotlinlang.slack.com/archives/CDFP59223) 频道中直接向开发者提供反馈。
* 在 [YouTrack](https://kotl.in/issue) 中提供反馈。
