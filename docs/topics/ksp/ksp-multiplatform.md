[//]: # (title: 在 Kotlin Multiplatform 中使用 KSP)

<web-summary>了解如何在 Kotlin Multiplatform 项目中使用 KSP。</web-summary>

本指南介绍如何在 Kotlin Multiplatform 项目中使用 Kotlin 符号处理（KSP）。
如需快速上手，请参阅[多平台示例项目](https://github.com/google/ksp/tree/main/examples/multiplatform)。
该项目在多个目标平台中使用了 KSP，处理器会生成项目所用的 `Foo` 类。

## 将 KSP 添加到多平台项目 {id=add-ksp-to-a-multiplatform-project}

要将 KSP 添加到客户端模块（即使用处理器的模块），请按以下步骤操作。

1. 打开模块的 `build.gradle(.kts)` 文件。
2. 将 KSP 插件添加到 `plugins {}` 代码块中。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // build.gradle.kts

    plugins {
        kotlin("multiplatform") version "%kotlinVersion%"
        id("com.google.devtools.ksp") version "%kspVersion%"
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // build.gradle

    plugins {
        id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
        id 'com.google.devtools.ksp' version '%kspVersion%'
    }
    ```

    </tab>
    </tabs>

3. 为每个需要进行符号处理的目标平台添加处理器依赖项。

    ```kotlin
    dependencies {
        add("ksp<Target>", <processor>)
    }
    ```

    * `<Target>` 是多平台项目中某个目标平台的名称，
      首字母大写。例如，对于 `iosArm64` 目标平台，使用 `kspIosArm64` 配置。

      > 如需查看完整的目标平台列表，请参阅[多平台 Gradle DSL 参考](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#targets)
      > 和 [Kotlin/Native 支持的目标平台与主机](native-target-support.md)。
      >
      {style="tip"}

    * `<processor>` 是处理器依赖项，可以是以下两种形式之一。

      * 项目中包含符号处理器逻辑的模块。

        ```kotlin
        add("kspJvm", project(":local-processor"))
        ```

      * 外部处理器，例如 Room 的处理器。

        ```kotlin
        add("kspJvm", "androidx.room3:room3-compiler:3.0.3")
        ```

<anchor name="avoid-the-ksp-configuration-on-ksp-1-0-1"/>

> 从 KSP 2.3.12 开始，多平台项目中使用统一的 `ksp(...)` 配置会导致构建错误。早期版本会
> 提示该配置已弃用。请显式配置各个目标平台，避免在无需运行处理器的目标平台上
> 运行它们。
>
{style="warning"}

### 在单个目标平台中使用多个处理器 {id=use-multiple-processors-in-a-single-target}

可以为同一个目标平台添加多个处理器。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    add("kspAndroid", project(":test-processor"))
    add("kspAndroid", "androidx.room3:room3-compiler:3.0.3")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    add('kspAndroid', project(':test-processor'))
    add('kspAndroid', 'androidx.room3:room3-compiler:3.0.3')
}
```

</tab>
</tabs>

### 在多个目标平台中使用同一个处理器 {id=use-the-same-processor-in-multiple-targets}

可以为多个目标平台添加同一个处理器。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    add("kspIosX64", project(":test-processor"))
    add("kspIosArm64", project(":test-processor"))
    add("kspIosSimulatorArm64", project(":test-processor"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    add('kspIosX64', project(':test-processor'))
    add('kspIosArm64', project(':test-processor'))
    add('kspIosSimulatorArm64', project(':test-processor'))
}
```

</tab>
</tabs>

如果有多个 iOS 目标平台，可以使用循环避免重复代码。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    kotlin.targets.filter { it.name.startsWith("ios") }.forEach { target ->
        add(
            "ksp${target.name.replaceFirstChar { it.uppercaseChar() }}",
            project(":test-processor")
        )
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    kotlin.targets.findAll { it.name.startsWith('ios') }.each { target ->
        add("ksp${target.name.capitalize()}", project(':test-processor'))
    }
}
```

</tab>
</tabs>

### 为测试代码的编译配置 KSP {id=configure-ksp-for-test-compilations}

要在编译测试代码时运行 KSP，请将处理器添加到相应的测试配置中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    add("kspJvmTest", project(":test-processor"))
    add("kspJsTest", project(":test-processor"))
    add("kspIosX64Test", project(":test-processor"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    add('kspJvmTest', project(':test-processor'))
    add('kspJsTest', project(':test-processor'))
    add('kspIosX64Test', project(':test-processor'))
}
```

</tab>
</tabs>

对于 Android 主机测试和设备测试，KSP 会根据相应的源码集名称推导配置名称。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    add("kspAndroidHostTest", project(":test-processor"))
    add("kspAndroidDeviceTest", project(":test-processor"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    add('kspAndroidHostTest', project(':test-processor'))
    add('kspAndroidDeviceTest', project(':test-processor'))
}
```

</tab>
</tabs>

## 查找 KSP 配置名称 {id=find-ksp-configuration-names}

KSP 根据 Kotlin Multiplatform 源码集推导配置名称。要查看模块的所有 KSP 配置，
请运行以下命令。

```bash
./gradlew :<your-module-name>:dependencies | grep ksp
```

从中查找与目标源码集对应的配置名称。

## 编译与符号处理 {id=compilation-and-processing}

在多平台项目中，Kotlin 为各个目标平台创建独立的[编译单元](https://kotlinlang.org/docs/multiplatform/multiplatform-advanced-project-structure.html#compilations)，
例如 `main` 和 `test`。对于每个配置了至少一个处理器的 Kotlin 编译任务，
KSP 都会创建对应的符号处理任务。

[示例项目](https://github.com/google/ksp/tree/main/examples/multiplatform)定义了六个目标平台。每个目标平台
都有 `main` 和 `test` 两个编译单元，分别如下。

* **JVM** 使用 `jvmMain` 和 `jvmTest`
* **JS** 使用 `jsMain` 和 `jsTest`
* **LinuxX64** 使用 `linuxX64Main` 和 `linuxX64Test`
* **AndroidNativeX64** 使用 `androidNativeX64Main` 和 `androidNativeX64Test`
* **AndroidNativeArm64** 使用 `androidNativeArm64Main` 和 `androidNativeArm64Test`
* **MingwX64** 使用 `mingwX64Main` 和 `mingwX64Test`

在示例的 `workload/build.gradle.kts` 文件中，以下配置声明了 KSP 依赖项。

* `kspJvm` 和 `kspJvmTest`
* `kspJs` 和 `kspJsTest`
* `kspAndroidNativeX64` 和 `kspAndroidNativeX64Test`
* `kspAndroidNativeArm64` 和 `kspAndroidNativeArm64Test`
* `kspLinuxX64`
* `kspMingwX64`

对于每个声明了 KSP 依赖项的配置，KSP 都会创建对应的符号处理任务。在本例中，
项目至少有 12 个 Kotlin 编译任务和 10 个符号处理任务。其余编译任务
没有配置 KSP，因此也没有对应的 KSP 任务。

## 另请参阅 {id=see-also}

* KSP 仓库中的[多平台示例项目](https://github.com/google/ksp/tree/main/examples/multiplatform)。
* [通过命令行运行 KSP](ksp-command-line.md#main-class) 时各个平台的入口点列表。
