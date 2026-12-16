[//]: # (title: 将 Jetpack Compose 应用迁移到 Kotlin Multiplatform)

<secondary-label ref="IntelliJ IDEA"/>
<secondary-label ref="Android Studio"/>

<tldr>
<p>本教程使用 IntelliJ IDEA，你也可以在 Android Studio 中跟随本教程操作。
   这两个 IDE 具有相同的核心功能，对 Kotlin Multiplatform 的支持也相同。</p>
</tldr>

本指南介绍如何将一个仅支持 Android 的应用迁移到多平台，涵盖从业务逻辑到界面的所有层。我们将通过一个较复杂的 Compose 示例，说明迁移时常见的难点及其解决方法。你可以逐个提交跟着操作，也可以先浏览整体迁移步骤，再深入了解感兴趣的部分。

我们从 [Jetcaster](https://github.com/android/compose-samples/tree/main/Jetcaster) 开始。这是一款使用 Jetpack Compose 为 Android 构建的播客示例应用，功能齐全，用到了：
* 多个模块。
* Android 资源管理。
* 网络和数据库访问。
* Compose Navigation。
* 最新的 Material Expressive 组件。

通过 Kotlin Multiplatform 和 Compose Multiplatform 框架，以上功能都能适配到跨平台应用中。

为了让你的 Android 应用在其他平台上运行，可以先了解以下内容：

1. 学习如何评估项目是否适合迁移到 Kotlin Multiplatform（KMP）。
2. 了解如何将 Gradle 模块分为跨平台模块和平台专属模块。
   在 Jetcaster 中，我们成功地将大部分业务逻辑模块迁移到了多平台，只有一些底层系统调用需要针对各平台分别实现。
3. 跟随示例逐个将业务逻辑模块迁移到多平台。
   逐步更新构建脚本和代码，每次尽量少改，并在每一步结束时保持应用可运行。
4. 了解如何将界面代码迁移到共享实现。
   使用 Compose Multiplatform 可以共享 Jetcaster 的大部分界面代码。更重要的是，你会看到如何逐个界面完成迁移。

最终，应用可以在 Android、iOS、桌面端和浏览器中运行。桌面应用还演示了如何借助 [Compose 热重载](compose-hot-reload.md)快速迭代界面交互。

## Kotlin Multiplatform 迁移前的检查清单 {id=checklist-for-a-potential-kotlin-multiplatform-migration}

迁移到 KMP 的主要障碍是 Java 和 Android Views。如果项目已经使用 Kotlin 编写，并采用 Jetpack Compose 实现界面，迁移难度就会大幅降低。

迁移项目或模块前，建议考虑以下准备工作：

1. [转换或隔离 Java 代码](#convert-or-isolate-java-code)
2. [检查仅适用于 Android 或 JVM 的依赖项](#check-your-android-jvm-only-dependencies)
3. [处理模块化方面的技术债务](#catch-up-with-modularization-technical-debt)
4. [迁移到 Compose](#migrate-from-views-to-jetpack-compose)

### 转换或隔离 Java 代码 {id=convert-or-isolate-java-code}

原版 Android Jetcaster 示例中有 `Objects.hash()` 和 `Uri.encode()` 等依赖 Java 的调用，还大量使用了 `java.time` 包。

虽然 Kotlin 和 Java 可以相互调用，但 Kotlin Multiplatform 模块中用于存放共享代码的 `commonMain` 源码集不能包含 Java 代码。因此，将 Android 应用迁移到多平台时，你需要选择以下一种做法：
* 将这些代码隔离到 `androidMain` 中，并在其他平台上重新实现。
* 使用兼容多平台的依赖项，将 Java 代码转换为 Kotlin。

RxJava 是另一个广泛使用的 Java 专属库，尽管 Jetcaster 没有用到它。由于它是管理异步操作的 Java 框架，建议在开始迁移到 KMP 之前先改用 `kotlinx-coroutines`。

你可以参阅[从 Java 迁移到 Kotlin 的指南](https://kotlinlang.org/docs/java-to-kotlin-idioms-strings.html)，也可以使用 [IntelliJ IDEA 中的辅助工具](https://www.jetbrains.com/help/idea/get-started-with-kotlin.html#convert-java-to-kotlin)自动转换 Java 代码，简化迁移过程。

### 检查仅适用于 Android 或 JVM 的依赖项 {id=check-your-android-jvm-only-dependencies}

很多项目，尤其是较新的项目，虽然 Java 代码不多，但往往仍有 Android 专属依赖项。对 Jetcaster 来说，寻找替代方案并完成替换占了迁移工作的大部分。

一个重要步骤是列出打算共享的代码所用的依赖项，并确认它们都有可用的多平台替代方案。多平台生态系统的规模虽然还不及 Java，但正在快速扩展。你可以从 [klibs.io](https://klibs.io) 入手，评估可选方案。

#### 库 {id=libraries}

Jetcaster 涉及以下库：

* **Dagger/Hilt**，一种常用的依赖注入方案，现已替换为 [Koin](https://insert-koin.io/)。

  Koin 是一个可靠的多平台依赖注入（DI）框架。如果它无法满足你的需求，或者需要重写的代码太多，也可以考虑其他方案。[Metro](https://zacsweers.github.io/metro/latest/) 框架同样支持多平台。它支持[与其他注解互操作](https://zacsweers.github.io/metro/latest/interop/)，包括 Dagger 和 Kotlin Inject 的注解，有助于简化迁移。
* **Coil 2**，一个图片加载库，[从第 3 版起支持多平台](https://coil-kt.github.io/coil/upgrading_to_coil3/)。
* **ROME**，一个 RSS 框架，现已替换为多平台库 [RSS Parser](https://github.com/prof18/RSS-Parser)。
* **JUnit**，一个测试框架，现已替换为 [kotlin-test](https://kotlinlang.org/api/core/kotlin-test/)。
* **OkHttp**，一个 HTTP 客户端。现在无需再直接使用它，因为 RSS Parser 和 Coil 3 会自行发起网络调用，
  而且 Coil 3 在不支持 OkHttp 的平台上还提供了[基于 Ktor](https://ktor.io/) 的网络层。

#### API {id=api}
迁移过程中，你可能会发现某些代码片段在多平台环境下无法工作，因为它们使用的 API 尚无跨平台实现。例如，在 Jetcaster 中，我们不得不用第三方多平台库替换两个 Android 专属 API：

* `AnnotatedString.fromHtml()`，属于 Compose UI 库，但只有 Android 实现，
  现已替换为 [htmlconverter](https://github.com/cbeyls/HtmlConverterCompose)。
* `android.net.Uri`，用于对导航参数进行编码，
  现已替换为 [uri-kmp](https://github.com/eygraber/uri-kmp)。

这类情况很难事先全部找出来，因此要做好在迁移过程中寻找替代方案或重写代码的准备。这也是我们演示如何以尽可能小的改动，从一个可运行版本过渡到下一个可运行版本的原因。即使同时需要修改很多部分，个别问题也不会拖住整个迁移进度。

### 处理模块化方面的技术债务 {id=catch-up-with-modularization-technical-debt}

KMP 允许你按需逐个模块、逐个界面地迁移到多平台。为使迁移顺利进行，模块结构需要清晰且易于调整。你可以根据[高内聚、低耦合原则](https://developer.android.com/topic/modularization/patterns#cohesion-coupling)和其他推荐的模块组织实践来评估当前的模块划分。

总体建议如下：

* 将应用中不同的功能拆分到各自的功能模块中，
  并将功能模块与负责处理数据和提供数据访问能力的数据模块分开。
* 将特定领域的数据和业务逻辑封装在一个模块内。
  将相关的数据类型放在一起，避免混用无关领域的逻辑或数据。
* 使用 Kotlin 的[可见性修饰符](https://kotlinlang.org/docs/visibility-modifiers.html)，防止外部访问模块的实现细节和数据源。

只要结构清晰，即使项目包含大量模块，你也可以逐个将它们迁移到 KMP。这种方式比尝试一次性重写整个项目更平稳。

### 从 Views 迁移到 Jetpack Compose {id=migrate-from-views-to-jetpack-compose}

在 Kotlin Multiplatform 中，可以使用 Compose Multiplatform 编写跨平台界面代码。要顺利过渡到 Compose Multiplatform，最好事先用 Compose 实现界面。如果目前使用的是 Views，则需要采用新的编程范式和框架来重写这部分代码。提前完成这项工作会让迁移轻松得多。

Google 长期以来一直在改进和扩充 Compose。你可以参阅 [Jetpack Compose 迁移指南](https://developer.android.com/develop/ui/compose/migrate)，了解最常见场景下的做法，也可以尝试使用[辅助迁移的 AI 智能体技能](https://github.com/android/skills/blob/main/jetpack-compose/migration/migrate-xml-views-to-jetpack-compose/SKILL.md)。此外，你还可以利用 Views 与 Compose 的互操作能力，但与 Java 代码一样，这些代码必须隔离在 `androidMain` 源码集中。

## 将应用迁移到多平台的步骤 {id=steps-to-make-an-app-multiplatform}

完成初步准备和评估后，一般按以下流程迁移：

1. [改用多平台库](#migrate-to-multiplatform-libraries)。

2. [将业务逻辑迁移到 KMP](#migrating-the-business-logic)。
   1. 从被其他模块依赖得最少的模块开始。
   2. 将该模块调整为 KMP 模块结构，并改用多平台库。
   3. 在依赖树中选择下一个模块，重复上述过程。
   
   {type="alpha-lower"}
3. [将界面代码迁移到 Compose Multiplatform](#migrating-to-multiplatform-ui)。
   当所有业务逻辑都已支持多平台时，迁移到 Compose Multiplatform 就相对简单了。我们将逐个迁移 Jetcaster 的界面，演示如何渐进式迁移。你还会看到，当部分界面已经迁移而其他界面尚未迁移时，该如何调整导航图。
4. 为希望支持的平台[添加入口点](#add-application-entry-points)。

为了简化示例，我们从一开始就移除了 Android 专属的 Glance、电视和可穿戴设备目标。它们不会与多平台代码交互，也无需迁移。以上精简工作和后续迁移所依赖的 Gradle 与 AGP 版本调整都包含在同一个[准备阶段的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/0b55090eff4e36142d893c404e0d403e89a16b1c)中。

> 你可以按下文的说明逐步操作，也可以直接查看 Jetcaster 示例仓库的
> [step-by-step-migration 分支](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commits/step-by-step-migration/)。
> 本指南介绍的就是这个分支的提交历史。
> 每次提交都保留了可运行的应用版本，展示了如何从仅支持 Android 逐步迁移到
> 全面采用 Kotlin Multiplatform。仓库的 `main` 分支包含同一项目的最终版本。
> 
{style="tip"}

### 准备环境 {id=prepare-the-environment collapsible="true"}

如果想在本机跟着迁移步骤操作或运行示例，请先准备好开发环境：

1. 按照快速入门指南中的说明，[设置 Kotlin Multiplatform 开发环境](quickstart.md#set-up-the-environment)。

   > 根据 Apple 的要求，构建和运行 iOS 应用需要一台装有 macOS 和 Xcode 的 Mac。
   >
   {style="note"}

2. 在 IntelliJ IDEA 或 Android Studio 中，克隆示例仓库来创建项目：

   ```text
   git@github.com:kotlin-hands-on/jetcaster-kmp-migration.git
   ```

   要跟着每次提交逐步迁移，请检出 `step-by-step-migration` 分支。`main` 分支包含同一项目的最终版本，后续更新独立进行，但两个分支最终实现的功能相同。

3. 示例中的模块使用 Java 17 工具链。因此，除了运行 Gradle 自身所用的 JDK，还需要确保 Gradle 可以使用 JDK 17。
   如果构建失败并提示 `Cannot find a Java installation … matching {languageVersion=17}`，请安装 JDK 17 或配置[工具链自动安装](https://docs.gradle.org/current/userguide/toolchains.html#sec:provisioning)。

## 改用多平台库 {id=migrate-to-multiplatform-libraries}

应用的大部分功能都依赖几个核心库。在配置各模块的多平台支持之前，可以先将这些库的用法调整为兼容 KMP 的形式：

* 从 ROME 工具集的解析器迁移到多平台的 RSS Parser。
  需要注意 API 之间的差异。RSS Parser 会自行发起网络调用，因此不再需要 OkHttp，但现在必须手动解析发布日期和单集时长。

  > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/2313082c6c350e06964786b9821b81e17e9b4dfb)。
* 在整个应用中将 Dagger/Hilt 替换为 Koin 4，包括仅用于 Android 的入口模块 `mobile`。
  这需要按照 Koin 的方式重写依赖注入逻辑，但 `*.di` 包以外的代码基本不受影响。

  移除 Hilt 时，请务必清空 `/build` 目录，以免之前生成的 Hilt 代码导致编译错误。

  这一步还从另一个角度体现了使用 Android 专属依赖项的代价。Hilt 的注解处理器无法读取 Kotlin 2.4 元数据，因此在移除 Hilt 前，项目无法升级到最新版 Kotlin。移除 Hilt 后，我们在同一次提交中升级了 Kotlin 版本。

  > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/713b5846e5be3233874af556d6ada52405723a69)。

* 从 Coil 2 升级到 Coil 3。这一步同样只需修改少量代码。`coil.*` 包改为 `coil3.*`，
  加载图片时使用 Coil 自带的 `PlatformContext`，替代 Android 的 `Context`。

  > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/e88ff3e62ec19e679c367e90deaef38e92f913b7)。

* 从 JUnit 迁移到 `kotlin-test`。这涉及所有包含测试的模块，但由于 `kotlin-test` 的兼容性很好，
  只需做极少的改动。

  > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/90678b99b2b00f09fefc2d787694d08a073c22e6)。

* 将用于渲染播客描述中 HTML 内容的 `AnnotatedString.fromHtml()` 替换为多平台库
  `htmlconverter`。该函数属于 Compose UI 库，但只有 Android 实现。

  > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/4e16a63029efae18f3bf14aa2faf6008caaf8ee9)。

### 将依赖 Java 的代码改写为 Kotlin {id=rewrite-java-dependent-code-into-kotlin}

现在，主要的库都已支持多平台，接下来需要消除对 Java 专属功能的依赖。

一个简单的例子是 `Objects.hash()`，我们用 Kotlin 重新实现了这个 Java 专属调用。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/f904e28113f50e9d26e1199842253093b92abc58)。

不过，在 Jetcaster 示例中，阻碍我们直接将代码移到通用源码集的主要因素是 `java.time` 包。播客应用几乎处处都要计算时间，因此需要将这些代码迁移到 `kotlin.time` 和 `kotlinx-datetime`，才能充分利用 KMP 的代码共享能力。例如，`kotlinx-datetime` 没有内置 RFC 1123 格式的解析器，但可以使用库提供的格式构建器自行构建一个。

> [这次提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/75d5571621529972187b01537e8988fdf8b83d32)重写了所有与时间有关的代码。

## 迁移业务逻辑 {id=migrating-the-business-logic}

主要依赖项都已支持多平台后，就可以选择一个模块开始迁移。此时，绘制项目的模块依赖图会很有帮助。[Junie](https://www.jetbrains.com//junie/) 等 AI 智能体可以轻松协助你完成这项工作。Jetcaster 简化后的模块依赖图如下：

```mermaid
flowchart TB
  %% Style for modules
  %% classDef Module fill:#e6f7ff,stroke:#0086c9,stroke-width:1px,color:#003a52

  %% Modules
  M_MOBILE[":mobile"]
  M_CORE_DATA[":core:data"]
  M_CORE_DATA_TESTING[":core:data-testing"]
  M_CORE_DOMAIN[":core:domain"]
  M_CORE_DOMAIN_TESTING[":core:domain-testing"]
  M_CORE_DESIGNSYSTEM[":core:designsystem"]

  class M_MOBILE,M_CORE_DATA,M_CORE_DATA_TESTING,M_CORE_DOMAIN,M_CORE_DOMAIN_TESTING,M_CORE_DESIGNSYSTEM Module

  %% Internal dependencies between modules
  %% :mobile
  M_MOBILE --> M_CORE_DATA
  M_MOBILE --> M_CORE_DESIGNSYSTEM
  M_MOBILE --> M_CORE_DOMAIN
  M_MOBILE --> M_CORE_DOMAIN_TESTING

  %% :core:domain
  M_CORE_DOMAIN --> M_CORE_DATA
  M_CORE_DOMAIN --> M_CORE_DATA_TESTING

  %% :core:data-testing
  M_CORE_DATA_TESTING --> M_CORE_DATA

  %% :core:domain-testing
  M_CORE_DOMAIN_TESTING --> M_CORE_DOMAIN

  %% :core:designsystem and :core:data have no intra-project dependencies
```

例如，根据这张图可以按以下顺序迁移：

1. `:core:data`
2. `:core:data-testing`
3. `:core:domain`
4. `:core:domain-testing`
5. `:core:designsystem` 虽然不依赖其他模块，却是一个界面辅助模块，
   因此我们等到准备将界面代码移入共享模块时再处理它。

### 模块构建脚本的变化 {id=what-changes-in-a-module-s-build-script}

本节中的每个模块都按相同的方式迁移。以下示例对比了某个库模块从 Android 迁移前的配置和迁移为 Kotlin Multiplatform 模块后的配置：

<compare type="top-bottom">
<code-block lang="kotlin">
plugins {
    alias(libs.plugins.android.library)
}

android {
    namespace = "com.example.jetcaster.core.data"
    compileSdk = 37

    defaultConfig {
        minSdk = 23
    }
}

dependencies {
    // Dependency example
    implementation(libs.koin.core)
}
</code-block>
<code-block lang="kotlin">
plugins {
    alias(libs.plugins.kotlin.multiplatform)
    alias(libs.plugins.android.kotlin.multiplatform.library)
}

kotlin {
    android {
        namespace = "com.example.jetcaster.core.data"
        compileSdk = 37
        minSdk = 23
    }

    jvmToolchain(17)
    iosArm64()
    iosSimulatorArm64()
    jvm()
    wasmJs { browser() }

    sourceSets {
        commonMain.dependencies {
            // Dependency example
            implementation(libs.koin.core)
        }
    }
}
</code-block>
</compare>

源代码也要相应地从 `src/main/java` 移到 `src/commonMain/kotlin`、`src/androidMain/kotlin` 等目录中，以匹配声明的目标。

在下文的各次提交中，每个模块只声明当时已有的目标。`wasmJs` 最后才随 [Web 入口点](#add-a-web-entry-point)一起添加。

### 迁移 :core:data {id=migrate-core-data}

#### 配置 :core:data 并迁移数据库代码 {id=configure-core-data-and-migrate-database-code}

Jetcaster 使用 [Room](https://developer.android.com/training/data-storage/room) 访问数据库。Room 从 2.7.0 版起就支持多平台，因此我们只需更新代码，使其在不同平台上都能工作。此时虽然还没有 iOS 和桌面应用，但已经可以编写平台专属代码，等设置好其他入口点后再调用。我们还为其他平台配置了相应的目标，以便从现在起就能编译这些平台的代码。

为了改用多平台版 Room，我们遵循了 Android 的[通用设置指南](https://developer.android.com/kotlin/multiplatform/room)。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/c3a09588a8080d4caf38c564174888a34337da7d)。

* 注意新的代码结构，其中包含 `androidMain`、`commonMain`、`iosMain` 和 `jvmMain` 源码集。
* 主要的代码改动是为 Room 建立 expect/actual 结构，并相应调整依赖注入代码。
  创建数据库的方式因平台而异，因此 `getDatabaseBuilder()` 采用一对 expect/actual 声明，并通过 `expect val platformDataModule` 所声明的 Koin 模块接入。
* 移除了 `DateTimeTypeConverters`。使用 `kotlinx-datetime` 后，转换逻辑直接放在实体中。
* 新的 `OnlineChecker` 接口用于处理目前只有 Android 会检查网络连接的情况。
  在[添加 iOS 应用目标](#add-an-ios-entry-point)之前，其他平台的网络连接检查器会使用桩实现。

现在也可以直接将 `:core:data-testing` 模块重新配置为多平台模块。请查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/a58fea51d94300a184654e7c1a734b4f70fc2877)。这一步只需更新 Gradle 配置，并按源码集目录结构移动代码。

#### 配置并迁移 :core:domain {id=configure-and-migrate-core-domain}

如果所有依赖项都已处理并迁移到多平台，就只需移动代码并重新配置模块。测试移到 `commonTest` 后，会在每个目标上运行，不再局限于 JVM。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/ccebc4fc011ee6181dd120dcd27884f3b3ee9c54)。

与 `:core:data-testing` 类似，我们也可以轻松地将 `:core:domain-testing` 模块改为多平台模块。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/33fd4d010331f3e66ab42eac148a2b1a7e529913)。

#### 配置并迁移 :core:designsystem {id=configure-and-migrate-core-designsystem}

现在只剩下界面代码需要迁移。我们先处理包含字体资源和排版设置的 `:core:designsystem` 模块。这是第一个包含 Compose 代码的模块，因此也是第一个将 Jetpack Compose 制品（`androidx.compose.*`）替换为 Compose Multiplatform 制品（`org.jetbrains.compose.*`）的模块。

除了配置 KMP 模块并创建 `commonMain` 源码集，我们还将传给 `MaterialExpressiveTheme` 的 `JetcasterTypography` 实参改成了可组合函数，将多平台字体的调用封装在其中。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/608c673db1732e0976bcaa0feb4c965078c06f13)。

## 迁移到多平台界面 {id=migrating-to-multiplatform-ui}

`:core` 的所有逻辑都支持多平台后，就可以开始将界面移入通用代码了。由于目标是完成全面迁移，我们仍然先不添加其他入口点，只确认将 Compose 部分移到通用代码中后，Android 应用仍能正常运行。

为了直观说明接下来的迁移思路，下面用一张简图展示 Jetcaster 各界面之间的关系：

<!-- The deep link connections and the supporting pane are commented out for the sake of brevity but may be interesting. --> 

```mermaid
---
config:
  labelBackground: '#ded'
---
flowchart TB
  %% Nodes (plain labels, no quotes/parentheses/braces)
  %% Start[Start]
  Home[Home]
  Player[Player]
  PodcastDetailsRoute[PodcastDetails]
  %% DeepLinkEpisodes[Deep link to player]
  %% DeepLinkPodcasts[Deep link to podcast]

  %% Home’s supporting pane represented as a subgraph
  %% subgraph HomeSupportingPane
    %% direction LR
    %% HomeMain[Home main content]
    %% PodcastDetailsPane[PodcastDetails in supporting pane]
  %% end

  %% Start and primary navigation
  %% Start --> Home

  %% Home main actions
  Home --> Player
  %% Home -->|Select podcast| PodcastDetailsPane

  %% From PodcastDetails (supporting pane) actions
  %% PodcastDetailsPane --> Player
  %% PodcastDetailsPane --> Home

  %% Standalone routes (deep links)
  %% DeepLinkEpisodes --> Player
  %% DeepLinkPodcasts --> PodcastDetailsRoute

  %% From standalone PodcastDetails route
  PodcastDetailsRoute --> Player
  PodcastDetailsRoute --> Home

  %% Back behavior from Player (returns to previous context)
  Player --> Home
  %% Player -->|Back| PodcastDetailsPane
```

首先，我们创建了一个共享界面模块，用于存放准备迁移到通用代码中的界面代码。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/f2bef12555fa39038b50f151c602046ca80f494b)。

为了演示如何逐步迁移界面，我们将逐个界面进行处理。每一步结束时都会有一次提交，让应用保持可运行，并离完全共享界面更近一步。

参照上面的界面关系图，我们从播客详情界面开始：

1. 迁移后的界面仍将使用 Android 模块中的 Compose 主题。
   需要完成以下工作：
   1. 更新 ViewModel 和相应的依赖注入代码。
   2. 更新资源和资源访问器。
      虽然多平台资源库的使用体验与 Android 非常接近，但以下几处明显差异仍需处理：
      * 资源文件的处理方式略有不同。
        例如，资源目录应命名为 `composeResources`，而非 `res`，Android XML 文件中的 `@android:color` 引用也要替换为十六进制颜色值。详情请参阅[多平台资源](compose-multiplatform-resources.md)文档。
      * 生成的资源访问器类名为 `Res`，在 Android 上则为 `R`。
        移动并调整资源文件后，请重新生成访问器，并替换界面代码中各项资源的导入语句。
   3. 将 `koinViewModel()` 从 Android 专属的 `org.koin.androidx.compose` 包切换到
      多平台的 `org.koin.compose.viewmodel` 包。
   4. 该界面使用 `android.net.Uri` 对导航时传递的播客 URI 进行编码，
      请将它替换为 `uri-kmp` 中的等效实现。
      
   > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/cc045d7d9f01e1ef8d05a9f6568fac89ab2a852b)。

2. 迁移 Compose 主题。
   Android 动态配色需要使用 `LocalContext` 并检查 API 级别，因此我们将配色方案改为通过 expect/actual 函数提供，在其他平台上先使用桩实现。

   > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/5b0263faae912bce616487b71d17bcd4cb93c721)。

3. 继续迁移主界面：
   1. 迁移 ViewModel。
   2. 将代码移到共享界面模块的 `commonMain` 中。
   3. 移动资源并调整资源引用。
   4. 替换 Android 专属的预览工具。将基于 `androidx.compose.ui.tooling.preview.Devices` 的 `@DevicePreviews`
      替换为支持多平台的 `@Preview`。

   > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/9d6903620f12db52fb287f9f0746f5731f603066)。

4. 为了演示另一种将迁移拆成小步骤的方法，这一步只迁移部分导航逻辑。
   我们可以将通用代码中的界面与 Android 原生界面结合使用。`PlayerScreen` 仍位于 `mobile` 模块中，只有 Android 入口点的导航才会包含这个界面。我们将它注入整体的多平台导航中。

   > 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/f5145cbd3a6b958b5947d4933f8db50aaef1be49)。
   
5. 最后迁移剩余的内容：
   * 将其余导航逻辑移到通用代码中（[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/54464f0d06bd2bdeffaca965ea2f6fcb9de077df)）。
   * 将最后一个界面 `PlayerScreen` 迁移到 Compose Multiplatform（[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/4d1be9975a4388f2db3315ebaf5965cf8201fe4f)）。

     这个界面确实包含 Android 特有的行为，它会根据屏幕折痕和铰链在单窗格与双窗格布局之间切换。我们将判断逻辑提取到一个 expect/actual 可组合函数中。这样，Android 保留了感知设备姿态的实现，而其他平台只需考虑窗口宽度。

现在所有界面代码都已移入通用代码，可以用它快速创建其他平台的应用了。

此时，原有模块名称已经不再贴切。`:core` 不再是一组 Android 核心库，`:mobile` 也即将不再是唯一的入口点。我们将它们分别重命名为 `:sharedLogic` 和 `:androidApp`。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/ac13e72b16a77276ca5fa46b6c71e903c57bf087)。

## 添加应用入口点 {id=add-application-entry-points}

### 添加 JVM 入口点 {id=add-a-jvm-entry-point}

这一步将演示：
* Android 应用全面迁移到多平台后，只需很少的工作就能基于它创建桌面应用。
* 如何使用目前仅支持桌面目标的 [Compose 热重载](compose-hot-reload.md)，
  快速迭代 Compose 界面。

共享全部界面代码后，要为桌面 JVM 应用添加入口点，只需创建一个 `main()` 函数并将其与依赖注入框架集成。共享模块所需的 JVM 实现在模块迁移时就已准备就绪。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/32dc94085c5163e5b830a7e95e2b2b6baa6591a0)。

### 添加 iOS 入口点 {id=add-an-ios-entry-point}

iOS 入口点需要一个与 KMP 代码关联的 iOS 项目。

[让应用支持多平台](https://kotlinlang.org/docs/multiplatform/multiplatform-integrate-in-existing-app.html#create-an-ios-project-in-xcode)教程介绍了如何在 KMP 项目中创建并嵌入 iOS 应用。

> 我们这里采用的直接集成方式最简单，但未必最适合你的项目。
> 请参阅 [iOS 集成方式概述](multiplatform-ios-integration-overview.md)，了解其他可选方案。
>
{style="note"}

在 iOS 应用中，需要将 Swift 界面代码与 Compose Multiplatform 代码连接起来。为此，我们添加了一个函数，向 iOS 应用返回一个嵌入了 `JetcasterApp` 可组合函数的 `UIViewController`。

现在已有可运行的 iOS 应用，我们将 `OnlineChecker` 的桩实现替换为基于多平台库 [konnectivity](https://github.com/plusmobileapps/konnectivity) 的实际实现。

<!-- this probably needs more rigorous verification -->

> 请提交一份*共享的* Xcode 构建方案（`YourApp.xcodeproj/xcshareddata/xcschemes/`），
> 不要依赖 Xcode 自动生成的方案。
> 自动生成的方案位于 `xcuserdata` 中，而 Git 通常会忽略这个目录。
> 在这种情况下，在其他由 Xcode 自行生成方案的计算机上运行 `xcodebuild -scheme YourApp` 时，
> 可能会失败，并提示“does not contain a scheme named YourApp”。
>
{style="tip"}

> 请在[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/1da471dfba711a4386e5ba1a9db49892c8a7e255)中查看新增的 iOS 项目和相应的代码更新。

### 添加 Web 入口点 {id=add-a-web-entry-point}

Web 目标需要最多的平台专属工作，因为浏览器没有 JVM，不能直接访问文件系统，还要遵守同源策略。这些限制恰好说明了如何利用 `expect`/`actual` 机制来应对平台差异：

* **数据库**。SQLite 无法直接访问文件系统，因此我们让它在 Web Worker 中运行，并使用
  [源私有文件系统（OPFS）](https://developer.mozilla.org/en-US/docs/Web/API/File_System_API/Origin_private_file_system)作为存储后端。模块中新增了包含该 Worker 的 npm 包，并使用 `androidx.sqlite:sqlite-web`。你可以在 expect/actual 函数中创建驱动程序，无需始终返回内置驱动程序。OPFS 还需要跨源隔离响应头，这些响应头由 webpack 配置添加。
* **调度器**。Kotlin/Wasm 没有 `Dispatchers.IO`，因此获取 I/O 调度器的操作也改为
  通过 expect/actual 函数完成。
* **网络访问**。浏览器强制执行跨源资源共享（CORS）规则，但并非所有播客订阅源都会发送正确的响应头。
  因此，连示例订阅源列表都声明成了 `expect val`，Web 构建使用的列表更短。在此目标上，Coil 和 RSS Parser 都使用 Ktor JS 客户端。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/58dd68fa34f88c9f7a9c89fc654018cb3a9bded0)。

## 清理 Android 模块 {id=clean-up-the-android-module}

现在 Android 模块中只剩下应用入口点。我们可以清除不必要的依赖项，只保留处理 Activity 和 `@Preview` 注解所需的少数 Compose 专属导入。

> 查看[本步骤的提交](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/commit/76fdba0f55c34eda7b325f3e836cc21a10a78e98)。

## 运行应用 {id=run-the-app}

迁移完成后，项目中已有原 Android 模块（`androidApp`）和新 iOS 应用的运行配置。桌面应用可以从对应的 `main.kt` 文件运行，Web 应用则可以通过 `:wasmApp:wasmJsBrowserDevelopmentRun` Gradle 任务运行。逐一运行这些应用，看看共享界面在各个平台上的效果吧！

## 总结 {id=final-summary}

在这次迁移中，我们遵循了将纯 Android 应用改造为 Kotlin Multiplatform 应用的一般步骤：

* 改用多平台依赖项，无法替换时重写相关代码。
* 将可用于其他平台的 Android 模块逐个转换为多平台模块。
* 为 Compose Multiplatform 代码创建共享界面模块，然后逐个界面迁移到共享实现。
* 为其他平台创建入口点。

这个顺序并非一成不变。你也可以先为其他平台创建入口点，再逐步补齐底层实现，直到它们能够运行。为方便逐步跟进，我们在 Jetcaster 示例中选择了一个更清晰的迁移顺序。

如果你对本指南或示例中的解决方案有任何反馈，请在 [YouTrack](https://kotl.in/issue) 中创建工单。
