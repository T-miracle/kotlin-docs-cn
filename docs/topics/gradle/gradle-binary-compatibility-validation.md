[//]: # (title: Kotlin Gradle 插件中的二进制兼容性验证)

<primary-label ref="experimental-general"/>

二进制兼容性验证能帮助库作者避免用户升级库版本后已有代码无法正常运行。顺畅的升级体验有助于建立长期信任，让用户愿意持续使用这个库。

> 二进制兼容性意味着用新版本的库替换旧版本后，原先针对旧版本编译的代码无需重新编译即可运行。
> 
{style="tip"}

Kotlin Gradle 插件支持二进制兼容性验证。插件会根据当前代码生成应用程序二进制接口（ABI）转储文件，并与之前的转储文件比较，列出差异。你可以审查这些差异，找出并处理可能破坏二进制兼容性的改动。

## 启用二进制兼容性验证 {id=how-to-enable}

要启用二进制兼容性验证，请在 `build.gradle.kts` 文件中添加 `abiValidation {}` 块。如果无需自定义配置，也可以直接使用 `abiValidation()` 函数：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    @OptIn(org.jetbrains.kotlin.gradle.dsl.abi.ExperimentalAbiValidation::class)
    abiValidation()
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    abiValidation()
}
```

</tab>
</tabs>

Kotlin Gradle 插件（KGP）会创建所需的 Gradle 任务。如果项目中有多个模块需要检查二进制兼容性，请分别配置每个模块。

## 检查二进制兼容性问题 {id=check-for-binary-compatibility-issues}

修改代码后，要检查是否存在潜在的二进制兼容性问题，可以在 IntelliJ IDEA 中运行 Gradle 的 `checkKotlinAbi` 任务，或在项目目录中执行以下命令：

```bash
./gradlew checkKotlinAbi
```

该任务会比较 ABI 转储文件，并将检测到的差异作为错误输出。请仔细检查输出，判断是否需要修改代码来保持二进制兼容性。

默认情况下，在项目中[启用二进制兼容性验证](#how-to-enable)后，运行 `check` 任务时 Gradle 也会运行 `checkKotlinAbi` 任务。

## 更新 ABI 转储基准文件 {id=update-reference-abi-dump}

Gradle 会根据 ABI 转储基准文件检查最新的改动。要更新该文件，请在 IntelliJ IDEA 中运行 `updateKotlinAbi` 任务，或在项目目录中执行以下命令：

```bash
./gradlew updateKotlinAbi
```

只有在确认改动与上一版本保持二进制兼容后，才应更新基准文件。

## 配置筛选条件 {id=configure-filters}

你可以通过筛选条件控制 ABI 转储文件包含哪些类、属性和函数。在 `filters {}` 块中，分别使用 `excluded {}` 和 `included {}` 块添加排除规则和包含规则。

只有不匹配任何排除规则的声明，才有可能被 Gradle 纳入 ABI 转储文件。如果定义了包含规则，该声明本身或其至少一个成员还必须匹配至少一条包含规则。

可以根据以下信息定义规则：

* 类、属性或函数的全限定名（`byNames`）。
* [保留策略](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.annotation/-retention/)为 `BINARY` 或 `RUNTIME` 的注解的名称（`annotatedWith`）。

> 名称匹配规则支持通配符 `**`、`*` 和 `?`：
> * `**` 匹配零个或多个字符，包括点号。
> * `*` 匹配零个或多个字符，不包括点号。可以用它指定单个类名。
> * `?` 恰好匹配一个字符。
> 
{style = "tip"}

例如：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    @OptIn(org.jetbrains.kotlin.gradle.dsl.abi.ExperimentalAbiValidation::class)
    abiValidation {
        filters {
            excluded {
                byNames.add("**.InternalUtils")
                annotatedWith.add("com.example.annotations.InternalApi")
            }

            included {
                byNames.add("com.example.api.**")
                annotatedWith.add("com.example.annotations.PublicApi")
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    abiValidation {
        filters {
            excluded {
                byNames.add("**.InternalUtils")
                annotatedWith.add("com.example.annotations.InternalApi")
            }

            included {
                byNames.add("com.example.api.**")
                annotatedWith.add("com.example.annotations.PublicApi")
            }
        }
    }
}
```

</tab>
</tabs>

在这个例子中：

* 排除以下声明：
  * `InternalUtils` 类。
  * 带有 `@InternalApi` 注解的声明。
* 包含以下声明：
  * `com.example.api` 包中的所有声明。
  * 带有 `@PublicApi` 注解的声明。

有关筛选条件的更多信息，请参阅 [Kotlin Gradle 插件 API 参考](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.dsl.abi/-abi-filters-spec/)。

## 禁止推断不受支持目标的 ABI 变更 {id=prevent-inferred-changes-for-unsupported-targets}

在多平台项目中，如果宿主系统无法编译所有目标，Kotlin Gradle 插件会尝试根据可编译的目标推断其他目标的 ABI 变更。这样，以后切换到支持更多目标的宿主系统时，可以减少误报。

要禁用这一行为，请在 `build.gradle.kts` 文件中添加以下配置：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    @OptIn(org.jetbrains.kotlin.gradle.dsl.abi.ExperimentalAbiValidation::class)
    abiValidation {
        keepLocallyUnsupportedTargets.set(false)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    abiValidation {
        keepLocallyUnsupportedTargets = false
    }
}
```

</tab>
</tabs>

禁用推断后，如果宿主系统不支持某个目标，`checkKotlinAbi` 任务就无法生成完整的 ABI 转储文件，因此会失败。如果担心漏掉破坏二进制兼容性的改动，希望检查不完整时直接让任务失败，就可以采用这种配置。

## 包含 `maven-publish` 插件的发布内容 {id=include-publications-from-the-maven-publish-plugin}

默认情况下，二进制兼容性验证使用 Kotlin 编译输出生成 ABI 转储文件，因此转储文件可能无法反映最终发布的构件。例如，使用 [`maven-publish` 插件](https://docs.gradle.org/current/userguide/publishing_maven.html)时，重定位等后处理步骤可能会在编译后修改构件。

要让 ABI 转储文件准确反映 `maven-publish` 插件发布的构件，请在 `build.gradle.kts` 文件中添加以下配置：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    @OptIn(org.jetbrains.kotlin.gradle.dsl.abi.ExperimentalAbiValidation::class)
    abiValidation {
        binariesSource.set(MAVEN_PUBLICATIONS)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    abiValidation {
        binariesSource = MAVEN_PUBLICATIONS
    }
}
```

</tab>
</tabs>

> Kotlin/Android 项目和包含 Android 目标的多平台项目不发布 JAR 文件，因此这项功能不适用于这些项目。
>
{style="warning"}