[//]: # (title: Gradle 插件变体支持)

从 Gradle 7.0 开始，插件作者可以[为插件提供多个变体](https://docs.gradle.org/7.0/userguide/implementing_gradle_plugins.html#plugin-with-variants)。借助这项功能，插件可以在保持对较早 Gradle 版本兼容性的同时，支持新版本的功能。详见 [Gradle 如何选择变体](https://docs.gradle.org/current/userguide/variant_model.html)。

通过 Gradle 插件变体，Kotlin 团队可以针对不同的 Gradle 版本发布不同的 Kotlin Gradle 插件（KGP）变体。其中，`main` 变体面向受支持的最早一批 Gradle 版本，提供基本的 Kotlin 编译功能。每个变体都针对相应版本的 Gradle 功能提供实现，最新变体支持最新的 Gradle 功能集。这样，即使部分功能受限，也能延长对旧版 Gradle 的支持时间。

Kotlin Gradle 插件目前提供以下变体：

| 变体名称 | 对应的 Gradle 版本 |
|----------------|-------------------------------|
| `main`         | 8.14–9.5                      |
| `gradle96`     | 9.6–9.8                       |

后续 Kotlin 版本还会增加更多变体。

要检查构建使用的是哪个变体，请启用 [`--info` 日志级别](https://docs.gradle.org/current/userguide/logging.html#sec:choosing_a_log_level)，然后在输出中查找以 `Using Kotlin Gradle plugin` 开头的行，例如 `Using Kotlin Gradle plugin main variant`。

## 排查问题 {id=troubleshooting}

> 以下链接介绍了 Gradle 选择变体时一些已知问题的解决办法：
> * [pluginManagement 中的 ResolutionStrategy 对多变体插件不起作用](https://github.com/gradle/gradle/issues/20545)
> * [将插件作为 `buildSrc` 的普通依赖项添加时，插件变体会被忽略](https://github.com/gradle/gradle/issues/20847)
>
{style="note"}

### Gradle 无法在自定义配置中选择 KGP 变体 {id=gradle-can-t-select-a-kgp-variant-in-a-custom-configuration}

在自定义配置中，Gradle 默认无法选择 KGP 变体，这是预期行为。假设你使用了以下自定义 Gradle 配置：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
configurations.register("customConfiguration") {
    // ...
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
configurations.register("customConfiguration") {
    // ...
}
```

</tab>
</tabs>

并且希望添加对 Kotlin Gradle 插件的依赖，例如：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    customConfiguration("org.jetbrains.kotlin:kotlin-gradle-plugin:%kotlinVersion%")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    customConfiguration 'org.jetbrains.kotlin:kotlin-gradle-plugin:%kotlinVersion%'
}
```

</tab>
</tabs>

那么，你需要为 `customConfiguration` 添加以下属性：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
configurations {
    customConfiguration {
        attributes {
            attribute(
                Usage.USAGE_ATTRIBUTE,
                project.objects.named(Usage.class, Usage.JAVA_RUNTIME)
            )
            attribute(
                Category.CATEGORY_ATTRIBUTE,
                project.objects.named(Category.class, Category.LIBRARY)
            )
            // If you want to depend on a specific KGP variant:
            attribute(
                GradlePluginApiVersion.GRADLE_PLUGIN_API_VERSION_ATTRIBUTE,
                project.objects.named("7.0")
            )
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
configurations {
    customConfiguration {
        attributes {
            attribute(
                Usage.USAGE_ATTRIBUTE,
                project.objects.named(Usage, Usage.JAVA_RUNTIME)
            )
            attribute(
                Category.CATEGORY_ATTRIBUTE,
                project.objects.named(Category, Category.LIBRARY)
            )
            // If you want to depend on a specific KGP variant:
            attribute(
                GradlePluginApiVersion.GRADLE_PLUGIN_API_VERSION_ATTRIBUTE,
                project.objects.named('7.0')
            )
        }
    }
}
```

</tab>
</tabs>

否则，就会收到类似下面的错误消息：

```none
 > Could not resolve all files for configuration ':customConfiguration'.
      > Could not resolve org.jetbrains.kotlin:kotlin-gradle-plugin:1.7.0.
        Required by:
            project :
         > Cannot choose between the following variants of org.jetbrains.kotlin:kotlin-gradle-plugin:1.7.0:
             - gradle70RuntimeElements
             - runtimeElements
           All of them match the consumer attributes:
             - Variant 'gradle70RuntimeElements' capability org.jetbrains.kotlin:kotlin-gradle-plugin:1.7.0:
                 - Unmatched attributes:
```

## 下一步 {id=what-s-next}

进一步了解 [Gradle 基础知识和具体用法](https://docs.gradle.org/current/userguide/userguide.html)。
