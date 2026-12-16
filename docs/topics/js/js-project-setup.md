[//]: # (title: 配置 Kotlin/JS 项目)

Kotlin/JS 项目使用 Gradle 作为构建系统。为方便管理 Kotlin/JS 项目，我们提供了 `kotlin.multiplatform` Gradle 插件。该插件提供项目配置工具和辅助任务，能自动执行 JavaScript 开发中的常见操作。

插件在后台使用 [npm](https://www.npmjs.com/) 或 [Yarn](https://yarnpkg.com/) 包管理器下载 npm 依赖项，并使用 [webpack](https://webpack.js.org/) 将 Kotlin 项目打包为 JavaScript 文件。大部分依赖管理和配置调整都可以直接在 Gradle 构建文件中完成。你还可以覆盖自动生成的配置，完全掌控构建过程。

在 `build.gradle(.kts)` 文件中，可以手动将 `org.jetbrains.kotlin.multiplatform` 插件应用于 Gradle 项目。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
}
```

</tab>
</tabs>

借助 Kotlin Multiplatform Gradle 插件，可以在构建脚本的 `kotlin {}` 块中管理项目的各项设置。

```groovy
kotlin {
    // ...
}
```

在 `kotlin {}` 块中，可以管理以下内容。

* [目标执行环境](#execution-environments)：浏览器或 Node.js
* [ECMAScript 目标版本](#set-an-ecmascript-target)：ES5、ES2015 或 ES2020
* [输出粒度](#configure-output-granularity)
* [TypeScript 声明文件的生成](#generation-of-typescript-declaration-files-d-ts)
* [项目依赖项](#dependencies)：Maven 和 npm
* [运行配置](#run-task)
* [测试配置](#test-task)
* 浏览器项目的[打包](#webpack-bundling)与[CSS 支持](#css)
* [目标目录](#distribution-target-directory)和[模块名称](#module-name)
* [项目的 `package.json` 文件](#package-json-customization)

## 执行环境 {id="execution-environments"}

Kotlin/JS 项目可以面向两种执行环境。

* 浏览器，用于在浏览器中运行客户端脚本。
* [Node.js](https://nodejs.org/)，用于在浏览器之外运行 JavaScript 代码，例如服务端脚本。

要为 Kotlin/JS 项目指定目标执行环境，请添加 `js {}` 块，并在其中嵌套 `browser {}` 或 `nodejs {}` 块。

```kotlin
kotlin {
    js {
        browser {
        }
        binaries.executable()
    }
}
```

`binaries.executable()` 显式指示 Kotlin 编译器生成可执行的 `.js` 文件。省略 `binaries.executable()` 时，编译器只生成 Kotlin 内部使用的库文件。这些文件可以供其他项目使用，但无法单独运行。

> 仅生成库文件通常比创建可执行文件更快。对于项目中的非叶模块，可以考虑用这种方式优化构建。
>
{style="tip"}

Kotlin Multiplatform 插件会根据所选环境自动配置任务，包括下载和安装运行及测试应用所需的环境和依赖项。因此，无需额外配置即可构建、运行和测试简单项目。也可以[使用预装的 Node.js](#use-pre-installed-node-js)。

## 设置 ECMAScript 目标版本 {id="set-an-ecmascript-target"}

Kotlin/JS 可以生成符合 ECMAScript 标准的 ES5、ES2015 或 ES2020 版本的 JavaScript 代码。请选择目标环境支持的最新版本。

* `es5` 是默认目标，兼容较旧的 JavaScript 环境。
* `es2015` 支持以下 ES2015 特性。
    * 模块，有助于简化代码库并提高可维护性。
    * 类，便于应用面向对象编程原则，让代码更简洁、直观。
    * 生成器，用于编译[挂起函数](https://kotlinlang.org/docs/composing-suspending-functions.html)，有助于减小最终的包体积并简化调试。
    * [JavaScript 代码内联](js-interop.md#inline-javascript)。
* `es2020` 包含所有已支持的 ES2015 特性，还允许编译器在生成的 JavaScript 代码中使用 ECMAScript 2020 特性。例如，将 Kotlin 的 `Long` 值编译为 JavaScript 的 `BigInt` 值。

要配置 ECMAScript 目标版本，请在 `build.gradle(.kts)` 文件中设置 `target` 属性。以下示例将目标版本设为 ES2020。

```kotlin
tasks.withType<KotlinJsCompile>().configureEach {
    compilerOptions {
        target = "es2020"
    }
}
```

深入了解 [ES5](https://262.ecma-international.org/5.1/)、[ES2015](https://262.ecma-international.org/6.0/) 和 [ES2020](https://262.ecma-international.org/11.0/) 标准。

## 配置输出粒度 {id="configure-output-granularity"}

你可以选择编译器在项目中输出 `.js` 文件的方式。

* **按模块输出**。默认情况下，JS 编译器为每个项目模块分别生成一个 `.js` 文件。
* **按项目输出**。在 `gradle.properties` 文件中添加以下一行，即可将整个项目编译为单个 `.js` 文件。

  ```properties
  # Default: per-module
  kotlin.js.ir.output.granularity=whole-program
  ```

* **按文件输出**。还可以采用更细的输出粒度，为每个 Kotlin 文件生成一个 JavaScript 文件（如果文件包含导出声明，则生成两个）。请按以下步骤启用按文件编译模式。
  1. 将[编译目标](#set-an-ecmascript-target)设为 `es2015` 或 `es2020`，使项目支持 ES2015 特性。
  2. 在 `gradle.properties` 文件中添加以下一行。

     ```properties
     # Default: per-module
     kotlin.js.ir.output.granularity=per-file
     ```

## 生成 TypeScript 声明文件（`d.ts`） {id=generation-of-typescript-declaration-files-d-ts}
<primary-label ref="experimental-opt-in"/>

Kotlin/JS 编译器可以根据 Kotlin 代码生成 TypeScript 定义。开发混合应用时，JavaScript 工具和 IDE 可以利用这些定义实现以下功能。

* 提供代码自动补全。
* 支持静态分析器。
* 简化向 JavaScript 和 TypeScript 项目中添加 Kotlin 代码的过程。

生成 TypeScript 定义对[共享业务逻辑的场景](js-overview.md#use-cases-for-kotlin-js)尤其有用。

编译器会收集所有标有 [`@JsExport`](js-to-kotlin-interop.md#jsexport-annotation) 的顶层声明，自动生成 TypeScript 定义并写入 `.d.ts` 文件。

要生成 TypeScript 定义，需要在 Gradle 构建文件中显式配置。请在 `build.gradle.kts` 文件的[`js {}` 块](js-project-setup.md#execution-environments)中添加 `generateTypeScriptDefinitions()` 调用。

```kotlin
kotlin {
    js {
        binaries.executable()
        browser {
        }
        generateTypeScriptDefinitions()
    }
}
```

生成的定义位于 `build/js/packages/<package_name>/kotlin` 目录，与对应的未经 webpack 打包的 JavaScript 代码存放在一起。

## 依赖项 {id="dependencies"}

要声明依赖项，请使用 `build.gradle(.kts)` 文件中 `jsMain` 源码集的 `dependencies {}` 块。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        jsMain {
            dependencies {
                implementation("org.example.myproject:1.1.0")
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        jsMain {
            dependencies {
                implementation 'org.example.myproject:1.1.0'
            }
        }
    }
}
```

</tab>
</tabs>

只有提供 Kotlin/JS 构件的库才能用作依赖项。要解析依赖项，请在 `build.gradle(.kts)` 文件的 `repositories {}` 块中声明 Gradle 应查找的仓库。例如：

```kotlin
repositories {
    mavenCentral()
}
```

如果添加的库依赖[来自 npm 的包](#npm-dependencies)，Gradle 也会自动解析这些传递依赖项。

### Kotlin 标准库 {id="kotlin-standard-libraries"}

系统会自动添加对[标准库](https://kotlinlang.org/api/latest/jvm/stdlib/index.html)的依赖。标准库的版本与 Kotlin Multiplatform 插件的版本相同。

多平台测试可以使用 [`kotlin.test`](https://kotlinlang.org/api/latest/kotlin.test/) API。创建多平台项目时，只需在 `commonTest` 中声明一项依赖，即可为所有源码集添加测试依赖项。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        commonTest.dependencies {
            implementation(kotlin("test")) // Brings all the platform dependencies automatically
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        commonTest {
            dependencies {
                implementation kotlin("test") // Brings all the platform dependencies automatically
            }
        }
    }
}
```

</tab>
</tabs>

### npm 依赖项 {id="npm-dependencies"}

在 JavaScript 生态系统中，最常用的依赖管理工具是 [npm](https://www.npmjs.com/)。它提供了最大的 JavaScript 公共模块仓库。

从 [Kotlin 2.5.0](#migrate-from-the-old-dsl) 开始，Kotlin Multiplatform Gradle 插件提供专用的 DSL，用于在源码集的 `dependencies {}` 块中声明 npm 依赖项。

要声明常规 npm 依赖项，请将包名和版本传给 `npm()` 函数。你可以按照[npm 的语义化版本语法](https://docs.npmjs.com/about-semantic-versioning)指定一个或多个版本范围。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    sourceSets {
        jsMain.dependencies {
            npm("core-js", "^3.38.1")
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    sourceSets {
        jsMain.dependencies {
            npm 'core-js', '^3.38.1'
        }
    }
}
```

</tab>
</tabs>

调用的函数决定了依赖项会写入所生成的 `package.json` 文件中的哪个字段。下表列出了声明 npm 依赖项的函数与 `package.json` 字段的对应关系。

| 函数 | `package.json` 字段 | 说明 |
|------------------|-----------------------|-----------------------------------------------|
| `npm()`          | `dependencies`       |                                               |
| `npmDev()`       | `devDependencies`    |                                               |
| `npmOptional()`  | `optionalDependencies` |                                               |
| `npmPeer()` | `peerDependencies` | 不支持基于文件的依赖项。 |

有关各类依赖项适用场景的更多信息，请参阅[npm 的 `package.json` 官方文档](https://docs.npmjs.com/cli/v12/configuring-npm/package-json)。

这些函数也支持延迟声明，可以接受 `Provider<String>` 类型的版本号。对于本地包，`npm()`、`npmDev()` 和 `npmOptional()` 函数可以接受 `File` 类型的路径。

> `npmDevDirectory()` 和 `npmOptionalDirectory()` 函数处于[实验阶段](components-stability.md#stability-levels-explained)，需要选择加入。它们只接受 `Provider<Directory>` 类型的路径。
>
{style="warning"}

例如，可以使用 Gradle 版本目录管理 npm 依赖项的版本。

```toml
# gradle/libs.versions.toml
[versions]
npm-bundleAnalyzerVersion = "^1.0.0"
```

```kotlin
// build.gradle.kts
kotlin {
    sourceSets {
        jsMain.dependencies {
            npm("my-design-system", file("local-packages/my-design-system"))
            npmDev("webpack-bundle-analyzer", libs.versions.npm.bundleAnalyzerVersion)
        }
    }
}
```

默认情况下，插件使用独立的 [Yarn](https://yarnpkg.com/lang/en/) 包管理器实例下载并安装 npm 依赖项。无需额外配置即可使用，也可以[按需调整设置](#yarn)。

还可以让插件改用 [npm](https://www.npmjs.com/) 包管理器下载并安装依赖项。此时插件会生成 `package-lock.json` 文件，取代 `yarn.lock`。要使用 npm 作为包管理器，请在 `gradle.properties` 文件中设置以下属性。

```none
kotlin.js.yarn=false
```

> 从 Yarn 切换到 npm 前，请运行 `./gradlew clean` 或手动删除项目根目录下的 `build/` 目录。否则，npm 可能会根据残留的 `node_modules` 目录生成依赖于包安装位置的 `package-lock.json` 文件，导致依赖项安装失败。详情请参阅 [KT-88943](https://youtrack.jetbrains.com/issue/KT-88943)。
>
{style="warning"}

安装 npm 依赖项后，就可以按照[在 Kotlin 中调用 JavaScript](js-interop.md)中的说明，在代码中使用其 API。

#### 从旧版 DSL 迁移 {id="migrate-from-the-old-dsl"}

从 Kotlin 2.5.0 开始，可以使用新版 npm 依赖项 DSL。如果构建脚本使用旧版 DSL，请先完成迁移。

1. 移除已弃用的外层 Gradle 配置调用，即 `implementation`、`api`、`runtimeOnly` 或 `compileOnly`。例如，将 `implementation(npm("..."))` 改为 `npm("...")`。

   也可以按 IDE 的快速修复建议移除外层配置。
2. 按下表替换已弃用的函数。

   | 已弃用 | 新版 DSL |
   |----------------|-----------------|
   | `devNpm()`| `npmDev()`|
   | `optionalNpm()` | `npmOptional()`|
   | `peerNpm()`| `npmPeer()`     |

编译时会收集所有参与编译的源码集（例如 `commonMain`、`webMain` 和 `jsMain`）中的 npm 声明。由于同一个包在 `package.json` 的每个字段中只能出现一次，插件会合并重复声明。

* 完全相同的声明只保留一份。
* 指定位置的声明（如 `file:`、`git:` 或 tar 归档文件的 URL）无法合并。在这种情况下，插件会在一条诊断消息中列出所有冲突及其所在的源码集。

## run 任务 {id="run-task"}

Kotlin Multiplatform Gradle 插件提供 `jsBrowserDevelopmentRun` 任务，无需额外配置即可运行纯 Kotlin/JS 项目。

在浏览器中运行 Kotlin/JS 项目时，此任务是 `browserDevelopmentRun` 任务的别名（Kotlin 多平台项目中也可以使用后者）。它通过 [webpack-dev-server](https://webpack.js.org/configuration/dev-server/) 提供 JavaScript 构件。要自定义 `webpack-dev-server` 使用的配置，例如调整服务器端口，请使用[webpack 配置文件](#webpack-bundling)。

要运行面向 Node.js 的 Kotlin/JS 项目，请使用 `jsNodeDevelopmentRun` 任务。它是 `nodeRun` 任务的别名。

要运行项目，请执行标准生命周期任务 `jsBrowserDevelopmentRun`，或执行其对应的任务。

```bash
./gradlew jsBrowserDevelopmentRun
```

要在修改源文件后自动重新构建应用，请使用 Gradle 的[持续构建](https://docs.gradle.org/current/userguide/command_line_interface.html#sec:continuous_build)功能。

```bash
./gradlew jsBrowserDevelopmentRun --continuous
```

或者运行以下命令。

```bash
./gradlew jsBrowserDevelopmentRun -t
```

项目构建成功后，`webpack-dev-server` 会自动刷新浏览器页面。

## test 任务 {id="test-task"}

Kotlin Multiplatform Gradle 插件会自动为项目设置测试基础设施，下载并安装所需的测试运行器和其他依赖项。

对于浏览器项目，可以选择 [Karma](#karma) 测试运行器或新的[浏览器测试 DSL](#dsl-for-browser-testing)。
对于 Node.js 项目，可以使用 [Mocha](#node-js) 测试框架。

插件还提供以下实用的测试功能。

* 生成源码映射。
* 生成测试报告。
* 在控制台中显示测试运行结果。

### Karma

> Karma 项目已[弃用](https://github.com/karma-runner/karma#karma)，预计不会再推出新功能或修复缺陷。建议尝试新的[浏览器测试 DSL](#dsl-for-browser-testing)。
>
{style="warning"}

要配置 [Karma](https://karma-runner.github.io/) 测试运行器，请在 `build.gradle(.kts)` 文件中浏览器的 `testTask` 内添加 `useKarma {}` 块。例如，要在指定浏览器中运行测试，可以使用以下配置。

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
        binaries.executable()
        // ...
    }
}
```

也可以在 `gradle.properties` 文件中添加要测试的浏览器。

```text
kotlin.js.browser.karma.browsers=firefox,safari
```

这样就可以为所有模块定义一份浏览器列表，再在个别模块的构建文件中添加特定的浏览器。

构建时，Kotlin Multiplatform Gradle 插件会在 `build/js/packages/projectName-test/karma.conf.js` 自动生成 Karma 配置文件。此文件包含构建文件中 `useKarma {}` 块内的设置。

还可以将其他配置文件放在项目根目录下的 `karma.config.d` 目录中。构建时，该目录中的所有 `.js` 配置文件都会自动合并到生成的 `karma.conf.js` 中。

有关 Karma 配置的更多信息，请参阅[Karma 文档](https://karma-runner.github.io/6.4/config/configuration-file.html)。

### 浏览器测试 DSL {id="dsl-for-browser-testing"}
<primary-label ref="experimental-opt-in"/>

Kotlin 提供了用于在浏览器环境中运行 Kotlin/JS 测试的实验性 DSL。此 DSL 的设计不依赖特定技术，当前底层实现使用以下工具。

* [Playwright](https://playwright.dev/) 用于驱动浏览器和管理浏览器发行版，支持 Chromium、Firefox 和 WebKit（Safari）浏览器引擎。
* [Mocha](https://mochajs.org/) 用作测试运行器。
* [webpack](https://webpack.js.org/) 用作打包工具（计划改用 [Vite](https://vite.dev/)，详见[后续版本计划](https://youtrack.jetbrains.com/issue/KT-48308/)）。

要试用新的浏览器测试 DSL，请在 Kotlin/JS 目标平台的 `browser {}` 块中添加需要选择加入的 `test {}` 块。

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
                // Enables and configures a custom Chromium runner
                chromium("chromium-no-webgl2") {
                    // Overrides the default timeout for this runner
                    timeout = 10.seconds

                    // Chromium-specific extra launch argument
                    launchArgs.add("--disable-webgl2")
                }
                // Enables the Firefox runner
                firefox()
                // Enable WebKit (Safari) test runner
                webkit()
                // Enables and configures a custom WebKit runner
                webkit("headful") {
                    headless = false
                }
            }
        }
    }
}
```

有关配置新版浏览器测试 DSL 的更多信息，请参阅[在 Kotlin/JS 中运行测试](js-running-tests.md#advanced-configuration)。

### Node.js {id="node-js-test-task"}

对于 Node.js 项目，Kotlin Multiplatform Gradle 插件会自动设置 [Mocha](https://mochajs.org/) 测试框架。

要为 Node.js 测试运行器指定环境变量（例如，将外部信息传入测试或微调包解析行为），请在构建文件的 `testTask {}` 块中调用 `environment()` 函数并传入键值对。

```kotlin
kotlin {
    js {
        nodejs {
            testTask {
                environment("key", "value")
            }
        }
    }
}
```

### 运行测试 {id="run-tests"}

默认情况下，Kotlin Multiplatform Gradle 插件使用[无头模式的 Chrome](https://chromium.googlesource.com/chromium/src/+/lkgr/headless/README.md)运行浏览器测试。插件不附带浏览器。不同测试运行器对缺少浏览器的处理方式各不相同。

* 使用 [Karma](#karma) 时，必须预先在计算机上安装要测试的其他浏览器，插件才能使用它们运行测试。如果在持续集成服务器上执行 Kotlin/JS 测试，请确保服务器也已安装所需的浏览器。
* 使用新的[浏览器测试 DSL](#dsl-for-browser-testing)时，插件会在首次运行时通过 [`playwright install`](https://playwright.dev/docs/browsers#install-browsers) 命令安装所需的浏览器。Playwright 会管理这些浏览器的安装位置，不会使用本机已有的浏览器。

要运行测试，请执行标准生命周期任务 `check`。

```bash
./gradlew check
```

要跳过测试，请在构建文件的 `testTask {}` 块中停用测试。

```kotlin
kotlin {
    js {
        browser {
            testTask {
                enabled.set(false)
            }
        }
        binaries.executable()
        // ...
    }
}
```

## 使用 webpack 打包 {id="webpack-bundling"}

对于浏览器目标平台，Kotlin Multiplatform Gradle 插件使用常见的模块打包工具 [webpack](https://webpack.js.org/)。

### webpack 任务 {id="webpack-task"}

最常用的 webpack 设置都可以直接在 Gradle 构建文件的 `kotlin.js.browser.webpackTask {}` 配置块中调整。
* `mainOutputFileName` 指定 webpack 打包后的输出文件名，默认为项目名。执行 webpack 任务后，文件会生成在 `<projectDir>/build/kotlin-webpack/<targetName>/<binaryName>` 目录中。
* `output.libraryTarget` 指定 webpack 打包产物使用的模块系统，默认为 `umd`。深入了解[Kotlin/JS 项目可用的模块系统](js-modules.md)。
  
```groovy
webpackTask {
    mainOutputFileName = "mycustomfilename.js"
    output.libraryTarget = "commonjs2"
}
```

还可以在 `commonWebpackConfig {}` 块中配置打包、运行和测试任务共用的 webpack 设置。

### webpack 配置文件 {id="webpack-configuration-file"}

构建时，Kotlin Multiplatform Gradle 插件会在 `build/js/packages/projectName/webpack.config.js` 自动生成标准的 webpack 配置文件。

如需进一步调整 webpack 配置，请将其他配置文件放入项目根目录下的 `webpack.config.d` 目录。构建项目时，所有 `.js` 配置文件都会自动合并到 `build/js/packages/projectName/webpack.config.js` 文件中。例如，要添加新的[webpack 加载器](https://webpack.js.org/loaders/)，请在 `webpack.config.d` 目录下的某个 `.js` 文件中添加以下代码。

> 此处的配置对象是全局对象 `config`。需要在脚本中修改它。
>
{style="note"}

```groovy
config.module.rules.push({
    test: /\.extension$/,
    loader: 'loader-name'
});
```

webpack 的[文档](https://webpack.js.org/concepts/configuration/)详细介绍了所有可用的配置功能。

### 构建可执行文件 {id="building-executables"}

为了通过 webpack 构建可执行的 JavaScript 构件，Kotlin Multiplatform Gradle 插件提供了 `jsBrowserDevelopmentWebpack` 和 `jsBrowserProductionWebpack` 两个 Gradle 任务。

* `jsBrowserDevelopmentWebpack` 创建开发构件，体积较大，但生成速度快，适合在开发过程中使用。
* `jsBrowserProductionWebpack` 会对生成的构件执行死代码消除，并压缩生成的 JavaScript 文件。虽然耗时较长，但生成的可执行文件更小，适合在准备部署到生产环境时使用。
 
执行相应任务即可获得开发或生产构件。除非[另行指定](#distribution-target-directory)，否则生成的文件都位于 `build/kotlin-webpack` 目录中。

```bash
./gradlew jsBrowserProductionWebpack
```

注意，只有在目标平台中通过 `binaries.executable()` 配置了可执行文件的生成后，才能使用这些任务。

要在 `build/dist/<targetName>/<binaryName>` 目录下生成发行包，请改用 `jsBrowserDistribution` 任务。

```bash
./gradlew jsBrowserDistribution
```

该任务生成的发行包包含项目资源，可以直接使用。

## CSS

Kotlin Multiplatform Gradle 插件还支持 webpack 的 [CSS](https://webpack.js.org/loaders/css-loader/) 和 [style](https://webpack.js.org/loaders/style-loader/) 加载器。直接修改用于构建项目的[webpack 配置文件](#webpack-bundling)即可更改所有选项。最常用的选项也可以直接在 `build.gradle(.kts)` 文件中设置。

要在项目中启用 CSS 支持，请在 Gradle 构建文件的 `commonWebpackConfig {}` 块中设置 `cssSupport.enabled` 选项。使用向导创建项目时，默认启用此配置。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
browser {
    commonWebpackConfig {
        cssSupport {
            enabled.set(true)
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
browser {
    commonWebpackConfig {
        cssSupport {
            it.enabled = true
        }
    }
}
```

</tab>
</tabs>

也可以分别为 `webpackTask {}`、`runTask {}` 和 `testTask {}` 添加 CSS 支持。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
browser {
    webpackTask {
        cssSupport {
            enabled.set(true)
        }
    }
    runTask {
        cssSupport {
            enabled.set(true)
        }
    }
    testTask {
        useKarma {
            // ...
            webpackConfig.cssSupport {
                enabled.set(true)
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
browser {
    webpackTask {
        cssSupport {
            it.enabled = true
        }
    }
    runTask {
        cssSupport {
            it.enabled = true
        }
    }
    testTask {
        useKarma {
            // ...
            webpackConfig.cssSupport {
                it.enabled = true
            }
        }
    }
}
```

</tab>
</tabs>

在未配置 CSS 支持的项目中使用样式表时，容易遇到 `Module parse failed: Unexpected character '@' (14:0)` 等错误。启用 CSS 支持有助于避免这些问题。

可以使用 `cssSupport.mode` 指定处理 CSS 的方式。可选值如下。

* `"inline"`（默认值）：将样式添加到全局 `<style>` 标签中。
* `"extract"`：将样式提取到独立文件中，供 HTML 页面引用。
* `"import"`：将样式作为字符串处理。如果需要在代码中访问 CSS，这种方式很有用，例如 `val styles = require("main.css")`。

要在同一项目中使用不同模式，请使用 `cssSupport.rules` 指定一个由 `KotlinWebpackCssRules` 组成的列表。每条规则都定义了处理模式以及[包含](https://webpack.js.org/configuration/module/#ruleinclude)和[排除](https://webpack.js.org/configuration/module/#ruleexclude)模式。

## Node.js {id=node-js}

对于面向 Node.js 的 Kotlin/JS 项目，插件会自动在主机上下载并安装 Node.js 环境。也可以使用已有的 Node.js 实例。

可以为每个子项目单独配置 Node.js，也可以统一配置整个项目。如需在整个构建中共用配置，请参阅[Node.js 工具链](#node-js-toolchain-provisioning)。

### 使用预装的 Node.js {id=use-pre-installed-node-js}

如果构建 Kotlin/JS 项目的主机已安装 Node.js，可以配置 Kotlin Multiplatform Gradle 插件使用该实例，免去重复安装。

要在默认的根项目配置下使用预装的 Node.js 实例，请在 `build.gradle(.kts)` 文件中添加以下代码。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
project.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsPlugin> {
    // Set to `true` for default behavior
    project.the<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsEnvSpec>().download = false
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
project.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsPlugin) {
    // Set to `true` for default behavior
    project.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsEnvSpec).download = false
}
```

</tab>
</tabs>

除了默认的根项目配置，还可以使用新的 Node.js 工具链。

### 配置 Node.js 工具链 {id=node-js-toolchain-provisioning}
<primary-label ref="experimental-opt-in"/>

Node.js 工具链在整个构建共享的 Gradle 构建服务中运行。新工具链具有以下特点。

* 直接从[Node.js 官网](https://nodejs.org/dist)下载 Node.js 发行版，无需配置 Gradle 仓库。
* 将发行版安装到 Kotlin 用户主目录下，默认位置为 `~/.kotlin/toolchains/nodejs`。每个平台的每个版本只下载一次。同一台计算机上的所有构建（包括并行执行的构建）都复用同一份发行版。
* 仅当任务需要 Node.js 可执行文件时才执行安装。

要启用工具链，请在 `settings.gradle.kts` 文件中应用 `org.jetbrains.kotlin.ecosystem` 设置插件，并显式注册工具链服务。

Node.js 工具链 DSL 处于[实验阶段](components-stability.md#stability-levels-explained)，需要使用 `@OptIn(ExperimentalNodeJsToolchainDsl::class)` 选择加入。

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalNodeJsToolchainDsl

plugins {
    id("org.jetbrains.kotlin.ecosystem") version "%kotlinVersion%"
}

@OptIn(ExperimentalNodeJsToolchainDsl::class)
kotlin {
    toolchainManagement {
        nodeJs {
            toolchainService { } // Enables the default download-based service
        }
    }
}
```

也可以在 `gradle.properties` 文件中设置 `kotlin.js.nodeJsToolchainMode=download` 属性，启用并注册默认的 Node.js 工具链服务。如果同时使用两种方式，则优先采用 DSL 配置。

要从自定义镜像下载 Node.js，请配置 `downloadBaseUrl` 属性。

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalNodeJsToolchainDsl

@OptIn(ExperimentalNodeJsToolchainDsl::class)
kotlin {
    toolchainManagement {
        nodeJs {
            toolchainService {
                downloadBaseUrl = "https://my.mirror.example.com/nodejs/dist"
            }
        }
    }
}
```

要使用主机上已安装的 Node.js 实例（例如在离线或网络隔离的环境中构建时），请改用预装工具链服务。如果未显式设置路径，插件会使用 `PATH` 中的 `node`。

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalNodeJsToolchainDsl
import org.jetbrains.kotlin.gradle.dsl.toolchain.nodejs.PreInstalledNodeJsToolchainService

@OptIn(ExperimentalNodeJsToolchainDsl::class)
kotlin {
    toolchainManagement {
        nodeJs {
            toolchainService(PreInstalledNodeJsToolchainService::class) {
                nodeJsExecutable = "/usr/local/bin/node"
            }
        }
    }
}
```

工具链只能在整个构建范围内配置，因此各个子项目无法声明相互冲突的工具链选项。如果此前为解决 `repositoriesMode = PREFER_SETTINGS` 下的问题而手动声明了 Ivy 仓库，现在可以移除该声明。

启用工具链之前，项目仍使用[默认的根项目配置](#node-js)。`NodeJsEnvSpec` 的设置（如 `version` 和 `download = false`）对 Kotlin/JS 和 Kotlin/Wasm 目标平台仍然有效。

### 更改 Node.js 版本 {id=change-node-js-version}

当前默认的 Node.js 版本为 `%defaultNodeJsVersion%`。要更改整个构建使用的版本，请在 `gradle.properties` 文件中添加以下属性。

```properties
kotlin.defaultNodeJsVersion=26.2.0
```

此属性同时适用于[Node.js 工具链](#node-js-toolchain-provisioning)和[默认的根项目配置](#node-js)。

如果使用默认的根项目配置，并且某个子项目需要不同版本，请在该子项目的 `build.gradle(.kts)` 文件中添加以下代码。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
project.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsPlugin> {
    project.the<org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsEnvSpec>().version = "26.2.0"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
project.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsPlugin) {
    project.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.nodejs.NodeJsEnvSpec).version = "26.2.0"
}
```

</tab>
</tabs>

Node.js 工具链会忽略 `NodeJsEnvSpec.version` 设置。

## Yarn

默认情况下，插件会自行管理一个独立的 [Yarn](https://yarnpkg.com/lang/en/) 包管理器实例，用于在构建时下载并安装已声明的依赖项。无需额外配置即可使用。你也可以调整设置或使用主机上已安装的 Yarn。

### 使用 .yarnrc 配置其他 Yarn 功能 {id="additional-yarn-features-yarnrc"}

要配置 Yarn 的其他功能，请将 `.yarnrc` 文件放在项目根目录下。构建时会自动读取该文件。

例如，要为 npm 包使用自定义注册表，请在项目根目录的 `.yarnrc` 文件中添加以下一行。

```text
registry "http://my.registry/api/npm/"
```

要详细了解 `.yarnrc`，请参阅[Yarn 官方文档](https://classic.yarnpkg.com/en/docs/yarnrc/)。

### 使用预装的 Yarn {id="use-pre-installed-yarn"}

如果构建 Kotlin/JS 项目的主机已安装 Yarn，可以配置 Kotlin Multiplatform Gradle 插件使用该实例，免去重复安装。

要使用预装的 Yarn 实例，请在 `build.gradle(.kts)` 中添加以下代码。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin> {
    rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootEnvSpec>().download = false
    // "true" for default behavior
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin) {
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootEnvSpec).download = false
}
 
```

</tab>
</tabs>

### 通过 kotlin-js-store 锁定版本 {id="version-locking-via-kotlin-js-store"}

Kotlin Multiplatform Gradle 插件会在项目根目录下自动生成 `kotlin-js-store` 目录，用于存放锁定版本所需的 `yarn.lock` 文件。锁文件完全由 Yarn 插件管理，在执行 Gradle 任务 `kotlinNpmInstall` 时更新。

按照[推荐做法](https://classic.yarnpkg.com/blog/2016/11/24/lockfiles-for-all/)，请将 `kotlin-js-store` 及其内容提交到版本控制系统，确保在所有计算机上构建应用时使用完全相同的依赖树。

如有需要，可以在 `build.gradle(.kts)` 中更改目录名和锁文件名。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin> {
    rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension>().lockFileDirectory =
        project.rootDir.resolve("my-kotlin-js-store")
    rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension>().lockFileName = "my-yarn.lock"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin) {
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).lockFileDirectory =
        file("my-kotlin-js-store")
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).lockFileName = 'my-yarn.lock'
}
```

</tab>
</tabs>

> 更改锁文件名后，依赖项检查工具可能无法再识别该文件。
> 
{style="warning"}

要详细了解 `yarn.lock`，请参阅[Yarn 官方文档](https://classic.yarnpkg.com/lang/en/docs/yarn-lock/)。

### 报告 yarn.lock 的更新 {id="reporting-that-yarnlock-has-been-updated"}

Kotlin/JS 提供了一些 Gradle 设置，可在 `yarn.lock` 文件更新时发出通知。如果希望及时获悉 CI 构建过程中对 `yarn.lock` 的静默更改，可以使用以下设置。

* `YarnLockMismatchReport` 指定报告 `yarn.lock` 文件更改的方式。可选值如下。
    * `FAIL` 使相应的 Gradle 任务失败。这是默认值。
    * `WARNING` 将更改信息写入警告日志。
    * `NONE` 停用报告功能。
* `reportNewYarnLock` 显式报告新建的 `yarn.lock` 文件。由于首次启动时通常会生成新的 `yarn.lock` 文件，此选项默认关闭。可以使用此选项检查该文件是否已提交到仓库。
* `yarnLockAutoReplace` 在每次运行 Gradle 任务时自动替换 `yarn.lock`。

要使用这些选项，请按如下方式更新 `build.gradle(.kts)`。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.targets.js.yarn.YarnLockMismatchReport
import org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension

rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin> {
    rootProject.the<YarnRootExtension>().yarnLockMismatchReport =
        YarnLockMismatchReport.WARNING // NONE | FAIL
    rootProject.the<YarnRootExtension>().reportNewYarnLock = false // true
    rootProject.the<YarnRootExtension>().yarnLockAutoReplace = false // true
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.targets.js.yarn.YarnLockMismatchReport
import org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension

rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin) {
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).yarnLockMismatchReport =
        YarnLockMismatchReport.WARNING // NONE | FAIL
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).reportNewYarnLock = false // true
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).yarnLockAutoReplace = false // true
}
```

</tab>
</tabs>

### 安装 npm 依赖项时默认使用 --ignore-scripts {id="installing-npm-dependencies-with-ignore-scripts-by-default"}

为降低执行遭篡改的 npm 包中恶意代码的风险，Kotlin Multiplatform Gradle 插件默认禁止在安装 npm 依赖项时执行[生命周期脚本](https://docs.npmjs.com/cli/v8/using-npm/scripts#life-cycle-scripts)。

可以在 `build.gradle(.kts)` 中添加以下代码，显式允许执行生命周期脚本。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
rootProject.plugins.withType<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin> { 
    rootProject.the<org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension>().ignoreScripts = false
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
rootProject.plugins.withType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnPlugin) {
    rootProject.extensions.getByType(org.jetbrains.kotlin.gradle.targets.js.yarn.YarnRootExtension).ignoreScripts = false
}
```

</tab>
</tabs>

## 发行包目标目录 {id="distribution-target-directory"}

默认情况下，Kotlin/JS 项目的构建结果位于项目根目录下的 `/build/dist/<targetName>/<binaryName>` 目录中。

要将项目发行文件放在其他位置，请在构建脚本的 `browser {}` 块中添加 `distribution {}` 块，并使用 `set()` 方法为 `outputDirectory` 属性赋值。运行项目构建任务后，Gradle 会将打包结果和项目资源一起保存到此处。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    js {
        browser {
            distribution {
                outputDirectory.set(projectDir.resolve("output"))
            }
        }
        binaries.executable()
        // ...
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    js {
        browser {
            distribution {
                outputDirectory = file("$projectDir/output")
            }
        }
        binaries.executable()
        // ...
    }
}
```

</tab>
</tabs>

## 模块名称 {id="module-name"}

要调整 JavaScript _模块_（生成在 `build/js/packages/myModuleName` 中）及对应的 `.js` 和 `.d.ts` 文件的名称，请使用 `outputModuleName` 选项。

```kotlin
kotlin {
    js {
        outputModuleName = "myModuleName"
    }
}
```

注意，这不会影响 `build/dist` 中的 webpack 打包结果。

## 自定义 package.json {id=package-json-customization}

`package.json` 文件存放 JavaScript 包的元数据。npm 等主流包注册表要求所有发布的包都包含此文件，用于跟踪和管理包的发布。

构建时，Kotlin Multiplatform Gradle 插件会为 Kotlin/JS 项目自动生成 `package.json`。默认情况下，该文件包含名称、版本、许可证、依赖项和其他一些基本的包属性。

除了基本的包属性外，`package.json` 还可以定义 JavaScript 项目的行为，例如指定可运行的脚本。

可以通过 Gradle DSL 向项目的 `package.json` 添加自定义条目。要添加自定义字段，请在编译配置的 `packageJson` 块中使用 `customField()` 函数。

```kotlin
kotlin {
    js {
        compilations["main"].packageJson {
            customField("hello", mapOf("one" to 1, "two" to 2))
        }
    }
}
```

构建项目时，这段代码会向 `package.json` 文件添加以下内容。

```json
"hello": {
    "one": 1,
    "two": 2
}
```

有关为 npm 注册表编写 `package.json` 文件的更多信息，请参阅[npm 文档](https://docs.npmjs.com/cli/v12/configuring-npm/package-json)。
