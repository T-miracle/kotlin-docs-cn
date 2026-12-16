[//]: # (title: Gradle 最佳实践)

[Gradle](https://docs.gradle.org/current/userguide/userguide.html) 是一款构建系统，许多 Kotlin 项目都使用它来自动执行和管理构建流程。

充分利用 Gradle 可以减少管理和等待构建的时间，让你有更多时间编写代码。下面从**组织项目**和**优化构建**两个方面介绍最佳实践。

## 组织项目 {id=organize}

本节介绍如何组织 Gradle 项目，让项目结构更清晰、更易于维护和扩展。

### 使用 Kotlin DSL {id=use-kotlin-dsl}

建议用 Kotlin DSL 代替传统的 Groovy DSL。这样既省去了学习另一门语言的时间，又能利用严格的类型检查。严格的类型检查使 IDE 能更好地支持重构和自动补全，提高开发效率。

详情请参阅 [Gradle 的 Kotlin DSL 入门指南](https://docs.gradle.org/current/userguide/kotlin_dsl.html)。

阅读 [Gradle 博客](https://blog.gradle.org/kotlin-dsl-is-now-the-default-for-new-gradle-builds)，了解 Kotlin DSL 如何成为 Gradle 构建的默认选择。

### 使用版本目录 {id=use-a-version-catalog}

在 `libs.versions.toml` 文件中使用版本目录集中管理依赖项。这样就能统一定义版本、库和插件，并在不同项目中复用这些定义。

```toml
[versions]
kotlinxCoroutines = "%coroutinesVersion%"

[libraries]
kotlinxCoroutines = { module = "org.jetbrains.kotlinx:kotlinx-coroutines-core", version.ref = "kotlinxCoroutines" }
```

然后在 `build.gradle.kts` 文件中添加以下依赖项：

```kotlin
dependencies {
    implementation(libs.kotlinxCoroutines)
}
```

详情请参阅 Gradle 文档中的[依赖管理基础](https://docs.gradle.org/current/userguide/dependency_management_basics.html#version_catalog)。

### 使用约定插件 {id=use-convention-plugins}

<primary-label ref="advanced"/>

使用约定插件封装多个构建文件共有的构建逻辑，便于复用。将共享配置提取到插件中，可以简化构建脚本并使其更加模块化。

初始设置可能需要一些时间，但完成后，维护和添加构建逻辑就会容易得多。

详情请参阅 Gradle 文档中的[约定插件](https://docs.gradle.org/current/userguide/plugins.html#sec:convention_plugins)。

## 优化构建 {id=optimize}

本节介绍提高 Gradle 构建性能和效率的方法。

### 使用本地构建缓存 {id=use-local-build-cache}

使用本地构建缓存可以复用以往构建的输出，节省构建时间。只要输出仍保存在缓存中，即使来自更早的构建，也可以取回使用。

详情请参阅 Gradle 文档中的[构建缓存](https://docs.gradle.org/current/userguide/build_cache.html)。

### 使用配置缓存 {id=use-configuration-cache}

> 配置缓存尚未支持所有 Gradle 核心插件。最新信息请参阅 Gradle 的[插件支持情况表](https://docs.gradle.org/current/userguide/configuration_cache_status.html#config_cache:plugins:core)。
>
{style="note"}

配置缓存可以保存配置阶段的结果，供后续构建复用，从而显著改善构建性能。如果 Gradle 检测到构建配置及相关依赖项均未发生变化，就会跳过配置阶段。

配置缓存还支持在同一个项目内并行执行相互独立的任务，进一步提高构建性能。此外，它会隐式启用 `org.gradle.parallel` 属性，使不同项目中的任务能够[并行执行](https://docs.gradle.org/current/userguide/performance.html#sec:enable_parallel_execution)。

有关配置缓存的更多信息，请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/configuration_cache.html)。

### 缩短多目标项目的构建时间 {id=improve-build-times-for-multiple-targets}

如果多平台项目包含多个目标，`build` 和 `assemble` 等任务可能会为不同目标重复编译相同的代码，延长编译时间。

如果你当前只针对某个平台开发和测试，可以改为运行该平台对应的 `linkDebug*` 任务。

详情请参阅[缩短编译时间的技巧](native-improving-compilation-time.md#gradle-configuration)。

### 从 kapt 迁移到 KSP {id=migrate-from-kapt-to-ksp}

如果你使用的库依赖 [kapt](kapt.md) 编译器插件，请检查能否改用 [Kotlin 符号处理（KSP）API](ksp-overview.md)。KSP 直接处理源代码，无需生成中间 Java 桩代码，因此比 kapt 更快、更高效。缩短注解处理时间有助于提高构建性能。

具体步骤请参阅[迁移指南](ksp-kapt-migration.md)。

### 采用模块化结构 {id=use-modularization}

<primary-label ref="advanced"/>

> 模块化主要适用于中大型项目。对于采用微服务架构的项目，这种做法通常不会带来额外收益。
>
{style="note"}

模块化的项目结构可以提高构建速度，也方便多人并行开发。将项目组织为一个根项目和一个或多个子项目。如果改动只影响某一个子项目，Gradle 就只需重新构建该子项目。

```none
.
└── root-project/
    ├── settings.gradle.kts
    ├── app subproject/
    │   └── build.gradle.kts
    └── lib subproject/
        └── build.gradle.kts
```

详情请参阅 Gradle 文档中的[使用 Gradle 组织项目](https://docs.gradle.org/current/userguide/multi_project_builds.html)。

### 设置 CI/CD {id=set-up-cicd}
<primary-label ref="advanced"/>

在 CI/CD 流程中使用增量构建并缓存依赖项，可以大幅缩短构建时间。为此，你需要添加持久化存储或使用远程构建缓存。配置过程不一定很费时，[GitHub](https://github.com/features/actions) 等服务提供商就提供了几乎开箱即用的支持。

进一步阅读 Gradle 社区指南[在持续集成系统中使用 Gradle](https://cookbook.gradle.org/ci/)。

### 使用远程构建缓存 {id=use-remote-build-cache}
<primary-label ref="advanced"/>

和[本地构建缓存](#use-local-build-cache)一样，远程构建缓存也能通过复用其他构建的输出节省时间。它可以取回任何人此前运行构建时缓存的任务输出，不限于最近一次构建。

远程构建缓存通过缓存服务器在不同构建之间共享任务输出。例如，在配有 CI/CD 服务器的开发环境中，服务器上的所有构建都会向远程缓存写入结果。这样，当你检出主分支开始开发新功能时，就能立即利用已有的构建结果进行增量构建。

请注意，如果网络连接较慢，传输缓存结果的时间可能比在本地执行任务还长。

详情请参阅 Gradle 文档中的[构建缓存](https://docs.gradle.org/current/userguide/build_cache.html)。
