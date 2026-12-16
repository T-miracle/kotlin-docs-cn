[//]: # (title: KSP 入门)
<web-summary>向项目添加基于 Kotlin 符号处理（KSP）的注解处理器，或使用 KSP API
创建自己的处理器。</web-summary>

阅读本指南后，你将了解以下内容。

* 如何向项目添加基于 KSP 的注解处理器。
* 如何使用 KSP API 创建自己的注解处理器。
* 在哪里可以找到处理器生成的代码。

## 向项目添加基于 KSP 的处理器 {id=add-a-ksp-based-processor-to-your-project}

要在项目中使用外部处理器，请将 KSP 添加到 `build.gradle(.kts)` 文件的 [`plugins {}` 代码块](https://docs.gradle.org/current/userguide/plugins.html#sec:plugins_block)中。
如果只有某个模块需要该处理器，请将 KSP 添加到该模块的
`build.gradle(.kts)` 文件中。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts

plugins {
    kotlin("jvm") version "%kotlinVersion%"
    id("com.google.devtools.ksp") version "%kspVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle

plugins {
    id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
    id 'com.google.devtools.ksp' version '%kspVersion%'
}
```

</tab>
</tabs>

> 可以在 GitHub 的[发行页面](https://github.com/google/ksp/releases)查看 KSP 的最新版本。
>
{style="tip"}

在顶层 `dependencies {}` 代码块中添加所需的处理器。以下示例使用
[Moshi](https://github.com/square/moshi?tab=readme-ov-file#codegen)，其他处理器的添加方式相同。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts

dependencies {
    ksp("com.squareup.moshi:moshi-kotlin-codegen:1.15.2")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle

dependencies {
    ksp 'com.squareup.moshi:moshi-kotlin-codegen:1.15.2'
}
```

</tab>
</tabs>

`ksp(...)` 配置只会将处理器应用于应用程序源码。要处理测试源码，请通过
`kspTest(...)` 配置添加处理器。

> `ksp(...)` 配置仅适用于单平台项目。
> 如需了解如何为 Kotlin Multiplatform 的各个目标平台和编译单元分别配置处理器，请参阅
> [在 Kotlin Multiplatform 中使用 KSP](ksp-multiplatform.md)。
>
{style="note"}

## 创建自己的处理器 {id=create-your-own-processor}

以下各节介绍如何创建一个简单的符号处理器来生成 `helloWorld()` 函数。
虽然这个示例的实际用途有限，但它展示了创建处理器和注解的基本方法。

### 向项目添加 KSP {id=add-ksp-to-the-project}

创建一个 Kotlin 项目并添加 KSP 插件。

1. 在 IntelliJ IDEA 中选择 **File | New | Project**。
2. 在左侧列表中选择 **Kotlin**。
3. 选择 **Gradle** 作为构建系统，然后点击 **Create**。

    ![创建项目](ksp-new-project.png){width=700}

4. 在 `build.gradle(.kts)` 文件中添加 KSP 插件。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // build.gradle.kts

    plugins {
        kotlin("jvm") version "%kotlinVersion%"
        id("com.google.devtools.ksp") version "%kspVersion%" apply false
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // build.gradle

    plugins {
        id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
        id 'com.google.devtools.ksp' version '%kspVersion%' apply false
    }
    ```

    </tab>
    </tabs>

### 创建注解 {id=create-an-annotation}

在项目根目录下创建新模块，并声明一个注解。

1. 选择 **File | New | Module**。
2. 在左侧列表中选择 **Kotlin**。
3. 设置以下字段，然后点击 **Create**。

    * 在 **Name** 中输入 annotations。
    * 将 **Build system** 设为 Gradle。

    ![创建模块](ksp-new-module.png){width=700}

4. 在模块中创建 `HelloWorldAnnotation.kt` 文件，声明 `HelloWorldAnnotation`。

    ```kotlin
    // annotations/src/main/kotlin/com/example/annotations/HelloWorldAnnotation.kt

    package com.example.annotations

    annotation class HelloWorldAnnotation
    ```

### 创建并注册处理器 {id=create-and-register-a-processor}

1. 在项目根目录下创建 `processor` 模块。
2. 在该模块的 `build.gradle(.kts)` 文件中，将 KSP API 和刚刚声明的注解添加为依赖项。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // processor/build.gradle.kts

    plugins {
        kotlin("jvm")
    }

    dependencies {
        implementation(project(":annotations"))
        implementation("com.google.devtools.ksp:symbol-processing-api:%kspVersion%")
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // processor/build.gradle

    plugins {
        id 'org.jetbrains.kotlin.jvm'
    }

    dependencies {
        implementation project(':annotations')
        implementation 'com.google.devtools.ksp:symbol-processing-api:%kspVersion%'
    }
    ```

    </tab>
    </tabs>

3. 在处理器模块中创建 `HelloWorldProcessor.kt` 文件并添加以下代码。

    ```kotlin
    // processor/src/main/kotlin/HelloWorldProcessor.kt

    class HelloWorldProcessor(val codeGenerator: CodeGenerator, val greeting: String) : SymbolProcessor {
        // 1️⃣ process() function
        override fun process(resolver: Resolver): List<KSAnnotated> {
            resolver
                .getSymbolsWithAnnotation("com.example.annotations.HelloWorldAnnotation")
                .filter { it.validate() }
                .filterIsInstance<KSFunctionDeclaration>()
                .forEach { it.accept(HelloWorldVisitor(), Unit) }

            return emptyList()
        }

        // 2️⃣ Visitor
        inner class HelloWorldVisitor : KSVisitorVoid() {
            override fun visitFunctionDeclaration(function: KSFunctionDeclaration, data: Unit) {
                createNewFileFrom(function).use { file ->
                    file.write(
                        """
                            fun helloWorld() {
                                println("$greeting from function generated by KSP")
                            }
                        """.trimIndent()
                    )
                }
            }
        }

        // 3️⃣ createNewFileFrom() function
        private fun createNewFileFrom(function: KSFunctionDeclaration): OutputStream {
            return codeGenerator.createNewFile(
                dependencies = createDependencyOn(function),
                packageName = "",
                fileName = "GeneratedHelloWorld"
            )
        }

        // 3️⃣ createDependencyOn() function
        private fun createDependencyOn(function: KSFunctionDeclaration): Dependencies {
            return Dependencies(aggregating = false, function.containingFile!!)
        }
    }

    // Writes a string to the OutputStream
    fun OutputStream.write(string: String) {
        this.write(string.toByteArray())
    }
    ```

    根据 IDE 的建议添加导入语句。请确保从 `com.google.devtools.ksp.processing` 包导入 `Resolver` 和 `Dependencies`。
    也可以直接将以下各行复制到 `HelloWorldProcessor.kt` 文件开头。

    ```kotlin
    // processor/src/main/kotlin/HelloWorldProcessor.kt

    import com.google.devtools.ksp.processing.CodeGenerator
    import com.google.devtools.ksp.processing.Dependencies
    import com.google.devtools.ksp.processing.Resolver
    import com.google.devtools.ksp.processing.SymbolProcessor
    import com.google.devtools.ksp.symbol.KSAnnotated
    import com.google.devtools.ksp.symbol.KSFunctionDeclaration
    import com.google.devtools.ksp.symbol.KSVisitorVoid
    import com.google.devtools.ksp.validate
    import java.io.OutputStream
    ```
    {collapsible="true" collapsed-title="导入语句"}

    下面逐步讲解这段代码。

    * 1️⃣ `process()` 函数包含处理器的主要逻辑。它查找带有
      `HelloWorldAnnotation` 注解的符号，跳过无效符号，然后使用 `HelloWorldVisitor` 访问每个函数声明。

      `process()` 函数返回尚未处理的符号列表，供后续轮次处理。在本例中，
      可以直接返回 `emptyList()`。详情请参阅[多轮处理](ksp-multi-round.md)。

    * 2️⃣ 处理器通过访问者遍历符号并检查声明。在 `HelloWorldProcessor` 类中，
      访问者是 `HelloWorldVisitor` 类。由于 `HelloWorldAnnotation` 仅用于函数，
      访问者只需重写 `visitFunctionDeclaration()`。生成的 `helloWorld()` 函数会打印
      处理器从其提供者处收到的 `greeting`。

      > `KSVisitorVoid` 是 KSP 提供的访问者类之一，可以继承它并重写相应的方法。
      > 也可以通过实现 [`KSVisitor<D, R>` 接口](https://github.com/google/ksp/blob/main/api/src/main/kotlin/com/google/devtools/ksp/symbol/KSVisitor.kt)创建自己的访问者。
      >
      {style="tip"}

    * 3️⃣ `createNewFileFrom()` 创建一个文件，供处理器写入生成的代码。`createDependencyOn()`
      使该输出文件依赖于使用注解的源文件。

      > 要了解 KSP 如何创建和管理文件，请参阅
      > [`CodeGenerator` 接口](https://github.com/google/ksp/blob/main/api/src/main/kotlin/com/google/devtools/ksp/processing/CodeGenerator.kt)的源代码。
      >
      {style="tip"}

4. 创建 `HelloWorldProcessorProvider.kt` 文件，在其中声明一个实现了
    `SymbolProcessorProvider` 接口的 `HelloWorldProcessorProvider` 类。

    ```kotlin
    // processor/src/main/kotlin/HelloWorldProcessorProvider.kt

    import com.google.devtools.ksp.processing.SymbolProcessor
    import com.google.devtools.ksp.processing.SymbolProcessorEnvironment
    import com.google.devtools.ksp.processing.SymbolProcessorProvider

    class HelloWorldProcessorProvider : SymbolProcessorProvider {
        override fun create(environment: SymbolProcessorEnvironment): SymbolProcessor {
            // Falls back to "Hello world" if the greeting option isn't set
            val greeting = environment.options["greeting"] ?: "Hello world"
            return HelloWorldProcessor(environment.codeGenerator, greeting)
        }
    }
    ```

    提供者从 `SymbolProcessorEnvironment.options` 中读取 `greeting` 选项并传给
    处理器。这样，使用者无需修改处理器代码就能更改问候语。
    详情请参阅[向处理器传递选项](#pass-options-to-processors)。

5. 注册处理器提供者。在 `resources/META-INF/services` 目录中创建
    `com.google.devtools.ksp.processing.SymbolProcessorProvider` 文件，写入提供者的完全限定名。

    ```text
    # processor/src/main/resources/META-INF/services/com.google.devtools.ksp.processing.SymbolProcessorProvider

    HelloWorldProcessorProvider
    ```

### 使用自己的处理器 {id=use-your-processor}

现在可以测试处理器了。按照以下步骤创建客户端模块，让处理器
根据带有注解的元素生成代码。

1. 在项目根目录下创建名为 `app` 的模块。
2. 在该模块的 `build.gradle(.kts)` 文件中执行以下操作。

    * 在 `plugins {}` 代码块中添加 KSP 插件。
    * 在 `dependencies {}` 代码块中添加你的处理器和注解。

    示例如下。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // app/build.gradle.kts

    plugins {
        kotlin("jvm")
        id("com.google.devtools.ksp")
    }

    dependencies {
        implementation(project(":annotations"))
        ksp(project(":processor"))
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // app/build.gradle

    plugins {
        id 'org.jetbrains.kotlin.jvm'
        id 'com.google.devtools.ksp'
    }

    dependencies {
        implementation project(':annotations')
        ksp project(':processor')
    }
    ```

    </tab>
    </tabs>

3. 在项目级 `settings.gradle(.kts)` 文件中，确保已包含所有子模块。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // settings.gradle.kts

    include("annotations")
    include("app")
    include("processor")
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // settings.gradle

    include 'annotations'
    include 'app'
    include 'processor'
    ```

    </tab>
    </tabs>

4. 在 `app` 模块中创建 `Main.kt` 文件并添加以下代码。

    ```kotlin
    // app/src/main/kotlin/Main.kt

    import com.example.annotations.HelloWorldAnnotation

    @HelloWorldAnnotation
    fun main() {
        helloWorld()
    }
    ```

    > `main()` 函数调用了尚不存在的 `helloWorld()` 函数。因此 IDE 会将
    > `helloWorld()` 标记为无法解析的引用。这是预期行为，处理器会在构建期间生成
    > `helloWorld()` 函数。
    >
    {style="note"}

5. 运行程序。控制台中会显示 `helloWorld()` 函数的输出。

    ```text
    Hello world from function generated by KSP
    ```

    处理器生成的代码位于 `GeneratedHelloWorld.kt` 文件中。

    ```text
    app/build/generated/ksp/main/kotlin/GeneratedHelloWorld.kt
    ```

### 查看项目结构 {id=explore-the-project-structure}

最终的项目结构应如下所示。你的项目中可能还会有其他文件和目录。

```text
.
├── app
│   ├── build.gradle.kts
│   └── src
│       └── main
│           └── kotlin
│               └── Main.kt
├── annotations
│   ├── build.gradle.kts
│   └── src
│       └── main
│           └── kotlin
│               └── com
│                   └── example
│                       └── annotations
│                           └── HelloWorldAnnotation.kt
├── processor
│   ├── build.gradle.kts
│   └── src
│       └── main
│           ├── kotlin
│           │   ├── HelloWorldProcessor.kt
│           │   └── HelloWorldProcessorProvider.kt
│           └── resources/META-INF/services
│               └── com.google.devtools.ksp.processing.SymbolProcessorProvider
├── build.gradle.kts
└── settings.gradle.kts
```
{collapsible="true" collapsed-title="项目结构"}

## 向处理器传递选项 {id=pass-options-to-processors}

有些处理器可以通过选项调整生成代码的方式。要向处理器传递选项，请在使用该处理器的模块的
`build.gradle(.kts)` 文件中添加 `ksp {}` 代码块，为每个选项调用一次 `arg()`。
KSP 会将同一组选项传给模块中的每个处理器。

[创建自己的处理器](#create-your-own-processor)一节中的处理器接受 `greeting` 选项。
可以按以下步骤更改问候语。

1. 在 `app` 模块的 `build.gradle(.kts)` 文件中添加 `ksp {}` 代码块，并设置 `greeting` 选项。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    // app/build.gradle.kts

    ksp {
        arg("greeting", "Hi")
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    // app/build.gradle

    ksp {
        arg('greeting', 'Hi')
    }
    ```

    </tab>
    </tabs>

2. 再次运行程序。输出中会显示新的问候语。

    ```text
    Hi from function generated by KSP
    ```

## 下一步 {id=what-s-next}

* 在 KSP 仓库中查看[本示例的完整代码](https://github.com/google/ksp/tree/main/examples/hello-world)。
* 在 [KSP 仓库](https://github.com/google/ksp/tree/main/examples)中查找更复杂的示例。
* 了解 [KSP 如何表示代码](ksp-kotlin-model.md)。
* 浏览[支持 KSP 的库列表](ksp-overview.md#supported-libraries)。
