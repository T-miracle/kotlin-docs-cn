[//]: # (title: Kotlin 自定义脚本入门教程)

> Kotlin 自定义脚本是[实验性功能](components-stability.md)，随时可能变更或移除。
> 请仅将其用于评估。欢迎在 [YouTrack](https://kotl.in/issue) 上反馈意见。
>
{style="warning"}

_Kotlin 脚本技术_允许你以脚本形式执行 Kotlin 代码，无需事先编译或
打包成可执行文件。

若想通过示例了解 Kotlin 脚本技术，可以观看 Rodrigo Oliveira 在 KotlinConf 2019 上的演讲[实现 Gradle Kotlin DSL](https://youtu.be/OEFwnWxoazI?si=HdYnHvoN_gKC71xO/)。

在本教程中，你将创建一个 Kotlin 脚本项目，用于执行包含 Maven 依赖项的任意 Kotlin 代码。
完成后，你就能执行如下脚本。


```kotlin
@file:Repository("https://repo1.maven.org/maven2/")
@file:DependsOn("org.jetbrains.kotlinx:kotlinx-html-jvm:%kotlinxHtmlVersion%")

import kotlinx.html.*
import kotlinx.html.stream.*
import kotlinx.html.attributes.*

val addressee = "World"

print(
    createHTML().html {
        body {
            h1 { +"Hello, $addressee!" }
        }
    }
)
```

执行时，脚本会从指定的 Maven 仓库或本地缓存中解析声明的 Maven 依赖项（本例中为 `kotlinx-html-jvm`），
供后续脚本代码使用。

## 项目结构 {id=project-structure}

最简单的 Kotlin 自定义脚本项目包含两部分。

* _脚本定义_（script definition）是一组参数和配置，规定了如何识别、
  处理、编译和执行这种类型的脚本。
* _脚本宿主_（scripting host）是负责编译和执行脚本的应用程序或组件，
  实际运行这类脚本的工作由它完成。

因此，最好将项目拆分为两个模块。

## 开始之前 {id=before-you-start}

下载并安装最新版本的 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)。

## 创建项目 {id=create-a-project}

1. 在 IntelliJ IDEA 中选择 **File** | **New** | **Project**。
2. 在左侧面板中选择 **New Project**。
3. 为新项目命名，并根据需要修改项目位置。

   > 勾选 **Create Git repository** 复选框，将新项目纳入版本控制。
   > 也可以稍后再执行此操作。
   >
   {style="tip"}

4. 在 **Language** 列表中选择 **Kotlin**。
5. 选择 **Gradle** 构建系统。
6. 从 **JDK** 列表中选择项目要使用的 [JDK](https://www.oracle.com/java/technologies/downloads/)。
   * 如果计算机上已安装 JDK，但尚未在 IDE 中配置，请选择 **Add JDK**，并指定
     JDK 主目录的路径。
   * 如果计算机上尚未安装所需的 JDK，请选择 **Download JDK**。

7. 将 **Gradle DSL** 设为 Kotlin 或 Groovy。
8. 点击 **Create**。

![为 Kotlin 自定义脚本创建根项目](script-deps-create-root-project.png){width=700}

## 添加脚本模块 {id=add-scripting-modules}

现在你有了一个空的 Kotlin/JVM Gradle 项目。接下来，添加脚本定义和脚本宿主两个模块。

1. 在 IntelliJ IDEA 中选择 **File | New | Module**。
2. 在左侧面板中选择 **New Module**。此模块将用于脚本定义。
3. 为新模块命名，并根据需要修改模块位置。
4. 在 **Language** 列表中选择 **Java**。
5. 选择 **Gradle** 构建系统。如果要用 Kotlin 编写构建脚本，请将 **Gradle DSL** 设为 Kotlin。
6. 选择根模块作为该模块的父模块。
7. 点击 **Create**。

   ![创建脚本定义模块](script-deps-module-definition.png){width=700}

8. 在模块的 `build.gradle(.kts)` 文件中，移除 Kotlin Gradle 插件的 `version`。根项目的构建脚本中
   已经指定了该版本。

9. 重复以上步骤，再为脚本宿主创建一个模块。

此时，项目结构应如下图所示。

![自定义脚本项目结构](script-deps-project-structure.png){width=300}

可以在 [kotlin-script-examples GitHub 仓库](https://github.com/Kotlin/kotlin-script-examples/tree/master/jvm/basic/jvm-maven-deps)中找到此类项目的示例以及更多 Kotlin 脚本示例。

## 创建脚本定义 {id=create-a-script-definition}

首先定义脚本类型，规定开发者可以在这类脚本中编写哪些内容，以及如何处理这些内容。
在本教程中，需要让脚本支持 `@Repository` 和 `@DependsOn` 注解。

1. 在脚本定义模块的 `build.gradle(.kts)` 文件中，将 Kotlin 脚本组件添加到 `dependencies` 代码块中。
   这些依赖项提供了脚本定义所需的 API。

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   dependencies {
       implementation("org.jetbrains.kotlin:kotlin-scripting-common")
       implementation("org.jetbrains.kotlin:kotlin-scripting-jvm")
       implementation("org.jetbrains.kotlin:kotlin-scripting-dependencies")
       implementation("org.jetbrains.kotlin:kotlin-scripting-dependencies-maven")
       // coroutines dependency is required for this particular definition
       implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%") 
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   dependencies {
       implementation 'org.jetbrains.kotlin:kotlin-scripting-common'
       implementation 'org.jetbrains.kotlin:kotlin-scripting-jvm'
       implementation 'org.jetbrains.kotlin:kotlin-scripting-dependencies'
       implementation 'org.jetbrains.kotlin:kotlin-scripting-dependencies-maven'
       // coroutines dependency is required for this particular definition
       implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
   }
   ```

   </tab>
   </tabs>

2. 在模块中创建 `src/main/kotlin/` 目录，并添加一个 Kotlin 源文件，例如 `scriptDef.kt`。

3. 在 `scriptDef.kt` 中创建一个类。它将作为此类脚本的父类，因此请将其声明为 `abstract` 或 `open`。

    ```kotlin
    // abstract (or open) superclass for scripts of this type
    abstract class ScriptWithMavenDeps
    ```

   后续还将通过这个类引用脚本定义。

4. 用 `@KotlinScript` 注解标记这个类，使其成为脚本定义。向注解传入以下两个参数。
   * `fileExtension` 是以 `.kts` 结尾的字符串，指定该类型脚本的文件扩展名。
   * `compilationConfiguration` 是继承 `ScriptCompilationConfiguration` 的 Kotlin 类，定义
     这类脚本的具体编译方式。你将在下一步创建这个类。

   ```kotlin
    // @KotlinScript annotation marks a script definition class
    @KotlinScript(
        // File extension for the script type
        fileExtension = "scriptwithdeps.kts",
        // Compilation configuration for the script type
        compilationConfiguration = ScriptWithMavenDepsConfiguration::class
    )
    abstract class ScriptWithMavenDeps

    object ScriptWithMavenDepsConfiguration: ScriptCompilationConfiguration()
   ```
   > 本教程只提供可运行的代码，不展开介绍 Kotlin 脚本 API。
   > 可以在 [GitHub](https://github.com/Kotlin/kotlin-script-examples/blob/master/jvm/basic/jvm-maven-deps/script/src/main/kotlin/org/jetbrains/kotlin/script/examples/jvm/resolve/maven/scriptDef.kt) 上找到相同的代码及详细说明。
   >
   {style="note"}

5. 按照以下示例定义脚本编译配置。

   ```kotlin
    object ScriptWithMavenDepsConfiguration : ScriptCompilationConfiguration(
        {
            // Implicit imports for all scripts of this type
            defaultImports(DependsOn::class, Repository::class)
            jvm {
                // Extract the whole classpath from context classloader and use it as dependencies
                dependenciesFromCurrentContext(wholeClasspath = true) 
            }
            // Callbacks
            refineConfiguration {
                // Process specified annotations with the provided handler
                onAnnotations(DependsOn::class, Repository::class, handler = ::configureMavenDepsOnAnnotations)
            }
        }
    )
   ```

   `configureMavenDepsOnAnnotations` 函数的实现如下。

   ```kotlin
    // Handler that reconfigures the compilation on the fly
    fun configureMavenDepsOnAnnotations(context: ScriptConfigurationRefinementContext): ResultWithDiagnostics<ScriptCompilationConfiguration> {
        val annotations = context.collectedData?.get(ScriptCollectedData.collectedAnnotations)?.takeIf { it.isNotEmpty() }
            ?: return context.compilationConfiguration.asSuccess()
        return runBlocking {
            resolver.resolveFromScriptSourceAnnotations(annotations)
        }.onSuccess {
            context.compilationConfiguration.with { 
                dependencies.append(JvmDependency(it))
            }.asSuccess()
        }
    }
    
    private val resolver = CompoundDependenciesResolver(FileSystemDependenciesResolver(), MavenDependenciesResolver())
   ```

   [查看完整代码](https://github.com/Kotlin/kotlin-script-examples/blob/master/jvm/basic/jvm-maven-deps/script/src/main/kotlin/org/jetbrains/kotlin/script/examples/jvm/resolve/maven/scriptDef.kt)。


## 创建脚本宿主 {id=create-a-scripting-host}

下一步是创建负责执行脚本的组件，即脚本宿主。

1. 在脚本宿主模块的 `build.gradle(.kts)` 文件中，将以下依赖项添加到 `dependencies` 代码块中。
   * 提供脚本宿主所需 API 的 Kotlin 脚本组件
   * 之前创建的脚本定义模块

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   dependencies {
       implementation("org.jetbrains.kotlin:kotlin-scripting-common")
       implementation("org.jetbrains.kotlin:kotlin-scripting-jvm")
       implementation("org.jetbrains.kotlin:kotlin-scripting-jvm-host")
       implementation(project(":script-definition")) // the script definition module
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   dependencies {
       implementation 'org.jetbrains.kotlin:kotlin-scripting-common'
       implementation 'org.jetbrains.kotlin:kotlin-scripting-jvm'
       implementation 'org.jetbrains.kotlin:kotlin-scripting-jvm-host'
       implementation project(':script-definition') // the script definition module
   }
   ```

   </tab>
   </tabs>

2. 在模块中创建 `src/main/kotlin/` 目录，并添加一个 Kotlin 源文件，例如 `host.kt`。

3. 定义应用的 `main` 函数。在函数体中，检查传入的参数是否有且仅有一个，即脚本文件的路径，然后执行脚本。
   下一步将用单独的 `evalFile` 函数实现脚本执行逻辑。
   现在先声明一个空函数。

   `main` 函数可以这样写。

   ```kotlin
    fun main(vararg args: String) {
        if (args.size != 1) {
            println("usage: <app> <script file>")
        } else {
            val scriptFile = File(args[0])
            println("Executing script $scriptFile")
            evalFile(scriptFile)
        }
    }
   ```

4. 定义脚本求值函数。这里会用到之前的脚本定义。调用 `createJvmCompilationConfigurationFromTemplate`，
   将脚本定义类作为类型实参传入，获取编译配置。然后调用 `BasicJvmScriptingHost().eval`，传入脚本代码和编译配置。
   `eval` 返回 `ResultWithDiagnostics` 实例，因此请将它设为求值函数的返回类型。

   ```kotlin
    fun evalFile(scriptFile: File): ResultWithDiagnostics<EvaluationResult> {
        val compilationConfiguration = createJvmCompilationConfigurationFromTemplate<ScriptWithMavenDeps>()
        return BasicJvmScriptingHost().eval(scriptFile.toScriptSource(), compilationConfiguration, null)
    }
   ```

5. 调整 `main` 函数，让它打印脚本的执行信息。

   ```kotlin
    fun main(vararg args: String) {
        if (args.size != 1) {
            println("usage: <app> <script file>")
        } else {
            val scriptFile = File(args[0])
            println("Executing script $scriptFile")
            val res = evalFile(scriptFile)
            res.reports.forEach {
                if (it.severity > ScriptDiagnostic.Severity.DEBUG) {
                    println(" : ${it.message}" + if (it.exception == null) "" else ": ${it.exception}")
                }
            }
        }
    }
   ```

[查看完整代码](https://github.com/Kotlin/kotlin-script-examples/blob/master/jvm/basic/jvm-maven-deps/host/src/main/kotlin/org/jetbrains/kotlin/script/examples/jvm/resolve/maven/host/host.kt)。

## 运行脚本 {id=run-scripts}

要检查脚本宿主的运行情况，请准备一个待执行的脚本和一项运行配置。

1. 在项目根目录下创建 `html.scriptwithdeps.kts` 文件，写入以下内容。

   ```kotlin
   @file:Repository("https://repo1.maven.org/maven2/")
   @file:DependsOn("org.jetbrains.kotlinx:kotlinx-html-jvm:%kotlinxHtmlVersion%")

   import kotlinx.html.*; import kotlinx.html.stream.*; import kotlinx.html.attributes.*

   val addressee = "World"

   print(
       createHTML().html {
           body {
               h1 { +"Hello, $addressee!" }
           }
       }
   )
   ```

   脚本调用了 `kotlinx-html-jvm` 库中的函数，`@DependsOn` 注解的参数指定了这个库。

2. 创建一项运行配置，用于启动脚本宿主并执行该文件。
   1. 打开 `host.kt`，找到 `main` 函数。它的左侧边栏中有一个 **Run** 图标。
   2. 右键点击该图标，选择 **Modify Run Configuration**。
   3. 在 **Create Run Configuration** 对话框的 **Program arguments** 中添加脚本文件名，点击 **OK**。

      ![脚本宿主的运行配置](script-deps-run-config.png){width=800}

3. 运行刚创建的配置。

你会看到脚本的执行过程。它从指定的仓库中解析 `kotlinx-html-jvm` 依赖项，
然后打印调用该库函数的结果。

```text
<html>
  <body>
    <h1>Hello, World!</h1>
  </body>
</html>
```

首次运行时，解析依赖项可能需要一些时间。之后再次运行时会直接使用本地 Maven 仓库中
已下载的依赖项，因此速度会快得多。

## 下一步 {id=what-s-next}

创建简单的 Kotlin 脚本项目后，可以通过以下资源进一步了解脚本技术。
* 阅读 [Kotlin 脚本设计提案（KEEP）](https://github.com/Kotlin/KEEP/blob/master/proposals/scripting-support.md)。
* 浏览更多 [Kotlin 脚本示例](https://github.com/Kotlin/kotlin-script-examples)。
* 观看 Rodrigo Oliveira 的演讲[实现 Gradle Kotlin DSL](https://youtu.be/OEFwnWxoazI?si=HdYnHvoN_gKC71xO/)。
