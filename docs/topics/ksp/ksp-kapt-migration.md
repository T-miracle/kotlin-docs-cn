[//]: # (title: 从 kapt 迁移到 KSP)

<web-summary>了解如何将 Kotlin 项目中的注解处理器从 kapt 迁移到 KSP。</web-summary>

本指南介绍如何将注解处理器从 [Kotlin 注解处理工具（kapt）](kapt.md)
迁移到 [Kotlin 符号处理（KSP）](ksp-overview.md)，以便充分利用 Kotlin 的语言特性，
提升构建性能。

通过 kapt，可以在 Kotlin 中使用 Java 注解处理器。它先将 Kotlin 源代码转换为 Java 桩代码（stub），
再对桩代码运行注解处理器。这个过程开销较大，会显著增加构建时间，
而且转换时会丢失一些 Kotlin 特有的信息。

KSP 是专为 Kotlin 设计的 kapt 替代方案。它直接分析 Kotlin
源代码，缩短了构建时间，还能提供可空性等 Kotlin 特有的信息。

## 开始之前 {id=before-you-start}

检查项目中的处理器是否支持 KSP。可以查看
[支持 KSP 的库列表](ksp-overview.md#supported-libraries)，或查阅各个库的文档。

> KSP 和 kapt 可以同时使用，因此可以分阶段迁移项目，每次迁移一个库或模块。
>
{style="note"}

## 向项目添加 KSP 插件 {id=add-the-ksp-plugin-to-your-project}

将 KSP 插件添加到项目级 `build.gradle(.kts)` 文件的 `plugins {}` 代码块中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts

plugins {
    id("com.google.devtools.ksp") version "%kspVersion%" apply false
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle

plugins {
    id 'com.google.devtools.ksp' version '%kspVersion%' apply false
}
```

</tab>
</tabs>

> 可以在 GitHub 的[发行页面](https://github.com/google/ksp/releases)查看 KSP 的最新版本。
>
{style="tip"}

## 在模块中用 KSP 替换 kapt {id=replace-kapt-with-ksp-in-your-modules}

找到使用待迁移处理器的模块。在该模块的 `build.gradle(.kts)` 文件中执行以下操作。

1. 将 KSP 插件添加到 `plugins {}` 代码块中。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // build.gradle.kts

    plugins {
        id("com.google.devtools.ksp")
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // build.gradle

    plugins {
        id 'com.google.devtools.ksp'
    }
    ```

    </tab>
    </tabs>

2. 在 `dependencies {}` 代码块中，将 `kapt` 替换为 `ksp`。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // build.gradle.kts

    dependencies {
        implementation("com.google.dagger:dagger:2.48")

        // Replaces kapt("com.google.dagger:dagger-compiler:2.48")
        ksp("com.google.dagger:dagger-compiler:2.48")
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // build.gradle

    dependencies {
        implementation 'com.google.dagger:dagger:2.48'

        // Replaces kapt 'com.google.dagger:dagger-compiler:2.48'
        ksp 'com.google.dagger:dagger-compiler:2.48'
    }
    ```

    </tab>
    </tabs>

对于大多数库，这样替换即可。请查阅各个库的文档，确认是否还需要
进行其他修改。

## 移除 kapt 插件 {id=remove-the-kapt-plugin}

将所有处理器迁移到 KSP 后，就可以安全地从所有 `build.gradle(.kts)` 文件中移除 kapt 插件。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts

plugins {
    // Remove the kapt plugin declaration:
    id("org.jetbrains.kotlin.kapt")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle

plugins {
    // Remove the kapt plugin declaration:
    id 'org.jetbrains.kotlin.kapt'
}
```

</tab>
</tabs>

如果还留有 `kapt {}` 代码块等 kapt 配置，也请一并删除。

## 另请参阅 {id=see-also}

* 了解如何使用 KSP API [创建自己的处理器](ksp-quickstart.md#create-your-own-processor)。
* 查阅
  [Java 注解处理与 KSP 对照表](ksp-reference.md)，查找 Java 注解处理 API 在 KSP 中的对应项。
* 阅读 [Kotlin 符号处理 API](ksp-overview.md) 概览，了解 KSP 在编译期间的工作原理。
* 浏览 KSP 仓库中的[示例项目](https://github.com/google/ksp/tree/main/examples)。
