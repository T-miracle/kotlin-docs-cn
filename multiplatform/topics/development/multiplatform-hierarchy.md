[//]: # (title: 源码集层次结构)

Kotlin Multiplatform 项目支持分层组织源码集。你可以将中间源码集组织成层次结构，以便仅在部分[受支持的目标](multiplatform-dsl-reference.md#targets)之间共享通用代码。使用中间源码集可以：

* 为部分目标提供特定 API。例如，库可以在 Kotlin/Native 目标的中间源码集中
  添加原生平台专属 API，而不向 Kotlin/JVM 目标提供这些 API。
* 在部分目标中使用特定 API。例如，某个 Kotlin Multiplatform 库为共享一个中间源码集的目标
  提供了丰富的 API，你就可以在该中间源码集中使用这些 API。
* 在项目中使用依赖特定平台的库。例如，可以在 iOS 中间源码集中
  访问 iOS 专属依赖项。

Kotlin 工具链确保每个源码集只能访问其所有编译目标都支持的 API。这样可以避免将使用了 Windows 专属 API 的代码编译到 macOS 等情况，以免出现链接错误或运行时未定义行为。

我们推荐使用[默认层次结构模板](#default-hierarchy-template)来配置源码集层次结构。该模板涵盖最常见的场景。如果项目较复杂，也可以[手动配置](#manual-configuration)。这种方式更接近底层，灵活性更高，但需要投入更多精力，也要求你掌握更多相关知识。

## 默认层次结构模板 {id=default-hierarchy-template}

Kotlin Gradle 插件内置了默认的[层次结构模板](#see-the-full-hierarchy-template)，其中为一些常见场景预定义了中间源码集。插件会根据项目中指定的目标自动配置相应的源码集。

请看项目中包含共享代码的模块，以下是它的 `build.gradle(.kts)` 文件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    android()
    iosArm64()
    iosSimulatorArm64()
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    android()
    iosArm64()
    iosSimulatorArm64()
}
```

</tab>
</tabs>

在代码中声明 `android`、`iosArm64` 和 `iosSimulatorArm64` 目标后，Kotlin Gradle 插件会从模板中找到合适的共享源码集并为你创建。生成的层次结构如下：

![使用默认层次结构模板的示例](default-hierarchy-example.svg)

彩色表示实际创建并纳入项目的源码集，灰色表示默认模板中被忽略的源码集。例如，由于该项目没有 watchOS 目标，Kotlin Gradle 插件没有创建 `watchos` 源码集。

如果添加 `watchosArm64` 等 watchOS 目标，插件就会创建 `watchos` 源码集，而 `apple`、`native` 和 `common` 源码集中的代码也会编译到 `watchosArm64`。

Kotlin Gradle 插件为默认层次结构模板中的所有源码集提供类型安全的静态访问器，因此引用这些源码集时，无需像[手动配置](#manual-configuration)那样使用 `by getting` 或 `by creating` 结构。

如果在共享模块的 `build.gradle(.kts)` 文件中尝试访问某个源码集，却没有先声明对应的目标，就会看到警告：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    android()
    iosArm64()
    iosSimulatorArm64()

    sourceSets {
        iosMain.dependencies {
            implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
        }
        // Warning: accessing source set without declaring the target
        linuxX64Main { }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    android()
    iosArm64()
    iosSimulatorArm64()

    sourceSets {
        iosMain {
            dependencies {
                implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
            }
        }
        // Warning: accessing source set without declaring the target
        linuxX64Main { }
    }
}
```

</tab>
</tabs>

> 在此示例中，`apple` 和 `native` 源码集只会编译到 `iosArm64` 和 `iosSimulatorArm64` 目标。尽管名称中没有 iOS，它们仍可以访问全部 iOS API。对于 `native` 这样的源码集，这可能有悖直觉，因为你或许会认为它只能访问所有原生目标都支持的 API。此行为将来可能发生变化。
>
{style="note"}

### 其他配置 {id=additional-configuration}

你可能需要对默认层次结构模板进行一些调整。如果之前通过调用 `dependsOn` [手动](#manual-configuration)引入了中间源码集，默认层次结构模板就不会生效，并且会出现以下警告：

```none
The Default Kotlin Hierarchy Template was not applied to '<project-name>':
Explicit .dependsOn() edges were configured for the following source sets:
[<... names of the source sets with manually configured dependsOn-edges...>]

Consider removing dependsOn-calls or disabling the default template by adding
    'kotlin.mpp.applyDefaultHierarchyTemplate=false'
to your gradle.properties

Learn more about hierarchy templates: https://kotl.in/hierarchy-template
```

要解决此问题，请采用以下方式之一配置项目：

* [用默认层次结构模板替换手动配置](#replacing-a-manual-configuration)
* [在默认层次结构模板中创建额外的源码集](#creating-additional-source-sets)
* [修改默认层次结构模板创建的源码集](#modifying-source-sets)

#### 替换手动配置 {id=replacing-a-manual-configuration}

**适用情况**：默认层次结构模板已涵盖你的所有中间源码集。

**解决方法**：在共享模块的 `build.gradle(.kts)` 文件中，移除所有手动添加的 `dependsOn()` 调用和使用 `by creating` 创建的源码集。要查看所有默认源码集，请参阅[完整的层次结构模板](#see-the-full-hierarchy-template)。

#### 创建额外的源码集 {id=creating-additional-source-sets}

**适用情况**：你想添加默认层次结构模板尚未提供的源码集，例如在 macOS 和 JVM 目标之间共享代码的源码集。

**解决方法**：

1. 在共享模块的 `build.gradle(.kts)` 文件中，显式调用 `applyDefaultHierarchyTemplate()` 重新应用模板。
2. 使用 `dependsOn()` [手动配置](#manual-configuration)额外的源码集：

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    kotlin {
        jvm()
        macosArm64()
        iosArm64()
        iosSimulatorArm64()
    
        // Apply the default hierarchy again. It'll create, for example, the iosMain source set:
        applyDefaultHierarchyTemplate()
    
        sourceSets {
            // Create an additional jvmAndMacos source set:
            val jvmAndMacos by creating {
                dependsOn(commonMain.get())
            }
    
            macosArm64Main.get().dependsOn(jvmAndMacos)
            jvmMain.get().dependsOn(jvmAndMacos)
        }
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    kotlin {
        jvm()
        macosArm64()
        iosArm64()
        iosSimulatorArm64()
    
        // Apply the default hierarchy again. It'll create, for example, the iosMain source set:
        applyDefaultHierarchyTemplate()
    
        sourceSets {
            // Create an additional jvmAndMacos source set:
            jvmAndMacos {
                dependsOn(commonMain.get())
            }
            macosArm64Main {
                dependsOn(jvmAndMacos.get())
            }
            jvmMain {
                dependsOn(jvmAndMacos.get())
            }
        } 
    }
    ```

    </tab>
    </tabs>

#### 修改源码集 {id=modifying-source-sets}

**适用情况**：项目中已有的源码集与模板生成的源码集同名，但共享它们的目标组合不同。例如，`nativeMain` 源码集仅由桌面端目标 `linuxX64`、`mingwX64` 和 `macosArm64` 共享。

**解决方法**：目前无法修改模板中各源码集之间默认的 `dependsOn` 关系。让 `nativeMain` 等源码集的实现和含义在所有项目中保持一致也很重要。

不过，你仍然可以采取以下方式之一：

* 从默认层次结构模板或手动创建的源码集中，另选能满足需求的源码集。
* 在 `gradle.properties` 文件中添加 `kotlin.mpp.applyDefaultHierarchyTemplate=false`，
  彻底禁用该模板，然后手动配置所有源码集。

> 我们正在开发一个用于创建自定义层次结构模板的 API。对于层次结构配置与默认模板差异很大的项目，这个 API 会很有帮助。
>
> 该 API 尚未开发完成。如果想提前试用，可以研究一下 `applyHierarchyTemplate {}` 块，并参考 `KotlinHierarchyTemplate.default` 的声明。请注意，此 API 仍在开发中，可能尚未经过测试，并且在后续版本中可能发生变化。
>
{style="tip"}

#### 查看完整的层次结构模板 {id=see-the-full-hierarchy-template initial-collapse-state="collapsed" collapsible="true"}

声明项目的编译目标后，插件会根据指定的目标从模板中选取相应的共享源码集，并在项目中创建它们。

![默认层次结构模板](full-template-hierarchy.svg)

> 此示例仅展示项目中的生产代码，省略了 `Main` 后缀（例如，用 `common` 表示 `commonMain`）。`*Test` 测试源码的层次结构完全相同。
>
{style="tip"}

## 手动配置 {id=manual-configuration}

你可以在源码集层次结构中手动引入中间源码集，用于存放多个目标共享的代码。

例如，如果想在 Linux、Windows 和 macOS 原生目标（`linuxX64`、`mingwX64` 和 `macosArm64`）之间共享代码，请按以下步骤操作：

1. 在共享模块的 `build.gradle(.kts)` 文件中添加中间源码集 `myDesktopMain`，
   用于存放这些目标共享的逻辑。
2. 使用 `dependsOn` 关系配置源码集层次结构。让 `myDesktopMain` 依赖 `commonMain`，
   再让每个目标的源码集依赖 `myDesktopMain`：

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">
    
    ```kotlin
    kotlin {
        linuxX64()
        mingwX64()
        macosArm64()
    
        sourceSets {
            val myDesktopMain by creating {
                dependsOn(commonMain.get())
            }
    
            linuxX64Main.get().dependsOn(myDesktopMain)
            mingwX64Main.get().dependsOn(myDesktopMain)
            macosArm64Main.get().dependsOn(myDesktopMain)
        }
    }
    ```
    
    </tab>
    <tab title="Groovy" group-key="groovy">
    
    ```groovy
    kotlin {
        linuxX64()
        mingwX64()
        macosArm64()
    
        sourceSets {
            myDesktopMain {
                dependsOn(commonMain.get())
            }
            linuxX64Main {
                dependsOn(myDesktopMain)
            }
            mingwX64Main {
                dependsOn(myDesktopMain)
            }
            macosArm64Main {
                dependsOn(myDesktopMain)
            }
        }
    }
    ```
    
    </tab>
    </tabs>

生成的层次结构如下：

![手动配置的层次结构](manual-hierarchical-structure.svg)

下列目标组合可以共享一个源码集：

* JVM 或 Android + Web + Native
* JVM 或 Android + Native
* Web + Native
* JVM 或 Android + Web
* Native

Kotlin 目前不支持以下目标组合共享一个源码集：

* 多个 JVM 目标
* JVM 目标和 Android 目标
* 多个 JS 目标

如果需要从共享的原生源码集中访问平台专属 API，IntelliJ IDEA 会帮你找出共享原生代码中可用的通用声明。对于其他情况，请使用 Kotlin 的[预期声明与实际声明](multiplatform-expect-actual.md)机制。
