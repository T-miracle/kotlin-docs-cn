[//]: # (title: Kotlin/JS 入门)

本教程介绍如何使用 Kotlin/JavaScript（Kotlin/JS）创建在浏览器中运行的 Web 应用。请选择适合自己工作流程的工具。

* **[IntelliJ IDEA](#create-your-application-in-intellij-idea)**：从版本控制系统克隆项目模板，在 IntelliJ IDEA 中开发。
* **[Gradle 构建系统](#create-your-application-using-gradle)**：手动创建项目构建文件，深入了解配置的工作原理。

> 除了浏览器，Kotlin/JS 还能面向其他环境编译。详情请参阅[执行环境](js-project-setup.md#execution-environments)。
> 
{style="tip"}



## 在 IntelliJ IDEA 中创建应用 {id="create-your-application-in-intellij-idea"}

可以使用 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 创建 Kotlin/JS Web 应用。

### 设置环境 {id="set-up-the-environment"}

1. 下载并安装最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/)。
2. 安装 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)（注意与 Kotlin Multiplatform Gradle 插件区分）。

### 创建项目 {id="create-your-project"}

1. 在 IntelliJ IDEA 中选择 **File** | **New** | **Project from Version Control**。
2. 输入[Kotlin/JS 模板项目](https://github.com/Kotlin/kmp-js-wizard)的 URL。

   ```text
   https://github.com/Kotlin/kmp-js-wizard
   ```   
   
3. 单击 **Clone**。

### 配置项目 {id="configure-your-project"}

1. 打开 `kmp-js-wizard/gradle/libs.versions.toml` 文件，其中包含项目依赖项的版本目录。
2. 确保 Kotlin 版本与 Kotlin Multiplatform Gradle 插件的版本一致。创建面向 Kotlin/JS 的 Web 应用需要用到此插件。

   ```toml
   [versions]
   kotlin = "%kotlinVersion%"
   
   [plugins]
   kotlin-multiplatform = { id = "org.jetbrains.kotlin.multiplatform", version.ref = "kotlin" }
   ```

3. 如果修改过 `libs.versions.toml` 文件，请单击构建文件中出现的 **Load Gradle Changes** 图标，同步 Gradle 文件。

   ![加载 Gradle 更改按钮](load-gradle-changes.png){width=300}

   也可以单击 Gradle 工具窗口中的刷新按钮。

有关多平台项目 Gradle 配置的更多信息，请参阅[多平台 Gradle DSL 参考](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)。

### 构建并运行应用 {id="build-and-run-the-application"}

1. 打开 `src/jsMain/kotlin/Main.kt` 文件。

   * `src/jsMain/kotlin/` 目录存放项目中面向 JavaScript 的主要 Kotlin 源文件。
   * `Main.kt` 文件中的代码使用 [`kotlinx.browser`](https://github.com/Kotlin/kotlinx-browser) API 在浏览器页面上显示“Hello, Kotlin/JS!”。

2. 单击 `main()` 函数旁的 **Run** 图标运行代码。

   ![运行应用](js-run-gutter.png){width=500}

浏览器会自动打开 Web 应用。也可以在运行完成后手动在浏览器中打开以下 URL。

```text
   http://localhost:8080/
```

应用界面如下。

![应用输出](js-output-gutter-1.png){width=600}

首次运行应用后，IntelliJ IDEA 会在顶部工具栏中创建对应的运行配置（**jsMain [js]**）。

![Gradle 运行配置](js-run-config.png){width=500}

> 如果订阅了 IntelliJ IDEA Ultimate，可以使用[JS 调试器](https://www.jetbrains.com/help/idea/configuring-javascript-debugger.html)直接在 IDE 中调试代码。
> 
> {style="tip"}

### 启用持续构建 {id="enable-continuous-build"}

可以让 Gradle 在你每次修改代码后自动重新构建项目。

1. 在运行配置列表中选择 **jsMain [js]**，然后单击 **More Actions** | **Edit**。

    ![编辑 Gradle 运行配置](js-edit-run-config.png){width=500}

2. 在 **Run/Debug Configurations** 对话框的 **Run** 字段中输入 `jsBrowserDevelopmentRun --continuous`。

    ![持续运行配置](js-continuous-run-config.png){width=500}

3. 单击 **OK**。

此后，在应用运行期间，每当你保存更改（<shortcut>Ctrl + S</shortcut>/<shortcut>Cmd + S</shortcut>）或修改类文件，Gradle 都会自动对项目执行增量构建，并在浏览器中热重载页面。

### 修改应用 {id="modify-the-application"}

接下来，为应用添加统计单词中字母数量的功能。

#### 添加输入元素 {id="add-an-input-element"}

1. 在 `src/jsMain/kotlin/Main.kt` 文件中添加一个[HTML 输入元素](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)，通过[扩展函数](extensions.md#extension-functions)创建该元素，用于读取用户输入。

   ```kotlin
   // Replace the Element.appendMessage() function
   fun Element.appendInput() {
       val input = document.createElement("input")
       appendChild(input)
   }
   ```

2. 在 `main()` 中调用 `appendInput()` 函数，在页面上显示输入元素。

   ```kotlin
   fun main() {
       // Replace document.body!!.appendMessage(message)
       document.body?.appendInput()
   }
   ```

3. [重新运行应用](#build-and-run-the-application)。

    应用界面如下。

   ![添加输入元素后的应用](js-added-input-element.png){width=600}

#### 处理输入事件 {id="add-an-input-event-handling"}

1. 在 `appendInput()` 函数中添加监听器，读取输入值并响应其变化。

    ```kotlin
   // Replace the current appendInput() function
    fun Element.appendInput(onChange: (String) -> Unit = {}) {
        val input = document.createElement("input").apply {
            addEventListener("change") { event ->
                onChange(event.target.unsafeCast<HTMLInputElement>().value)
            }
        }
        appendChild(input)
    }
    ```

2. 按照 IDE 的提示导入 `HTMLInputElement`。

   ![导入依赖项](js-import-dependency.png){width=600}

3. 在 `main()` 中为 `onChange` 提供回调，用于读取并处理输入值。

    ```kotlin
    fun main() {
        // Replace document.body?.appendInput()
        document.body?.appendInput(onChange = { println(it) })
    }
   ```

#### 添加输出元素 {id="add-an-output-element"}

1. 定义一个创建段落的[扩展函数](extensions.md#extension-functions)，添加用于显示结果的文本元素。

   ```kotlin
    fun Element.appendTextContainer(): Element {
        return document.createElement("p").also(::appendChild)
    }
   ```
   
2. 在 `main()` 中调用 `appendTextContainer()` 函数创建输出元素。

   ```kotlin
    fun main() {
        // Creates a text container for our output
        // Replace val message = Message(topic = "Kotlin/JS", content = "Hello!")
        val output = document.body?.appendTextContainer()
   
        // Reads the input value
        document.body?.appendInput(onChange = { println(it) })
    }
   ```
   
#### 处理输入并统计字母数量 {id="process-the-input-to-count-the-letters"}

去除输入中的空白字符，再显示字母数量。

在 `main()` 函数中为 `appendInput()` 的回调添加以下代码。

```kotlin
fun main() {
    // Creates a text container for our output
    val output = document.body?.appendTextContainer()

    // Reads the input value
    // Replace the current appendInput() function
    document.body?.appendInput(onChange = { name ->
        name.replace(" ", "").let {
            output?.textContent = "Your name contains ${it.length} letters"
        }
    })
}
```

上述代码的工作原理如下。

* [`replace()` 函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/replace.html)去除姓名中的空格。
* [`let {}` 作用域函数](scope-functions.md#let)在对象的上下文中执行函数。
* [字符串模板](strings.md#string-templates)（`${it.length}`）使用美元符号（`$`）作为前缀，并用花括号（`{}`）括起表达式，将单词长度插入字符串。其中 `it` 是[Lambda 形参](coding-conventions.md#lambda-parameters)的默认名称。

#### 运行应用 {id="run-the-application"}

1. [运行应用](#build-and-run-the-application)。
2. 输入你的姓名。
3. 按 <shortcut>Enter</shortcut>。

结果如下。

![应用输出](js-output-gutter-2.png){width=600}

#### 处理输入并统计不同字母的数量 {id="process-the-input-to-count-unique-letters"}

作为补充练习，接下来处理输入，计算并显示单词中不同字母的数量。

1. 在 `src/jsMain/kotlin/Main.kt` 文件中，为 `String` 添加 `.countDistinctCharacters()` [扩展函数](extensions.md#extension-functions)。

   ```kotlin
   fun String.countDistinctCharacters() = lowercase().toList().distinct().count()
   ```

   上述代码的工作原理如下。

   * [`.lowercase()` 函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/lowercase.html)将姓名转换为小写。
   * [`toList()` 函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/to-list.html)将输入字符串转换为字符列表。
   * [`distinct()` 函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/distinct.html)去除单词中重复的字符。
   * [`count()` 函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/count.html)统计不同字符的数量。

2. 在 `main()` 中调用 `.countDistinctCharacters()` 函数，统计姓名中不同字母的数量。

   ```kotlin
    fun main() {
        // Creates a text container for our output
        val output = document.body?.appendTextContainer()
   
        // Reads the input value
        document.body?.appendInput(onChange = { name ->
            name.replace(" ", "").let {
                // Prints the number of unique letters
                // Replace output?.textContent = "Your name contains ${it.length} letters"
                output?.textContent = "Your name contains ${it.countDistinctCharacters()} unique letters"
            }
        })
   }
   ```

3. 按照前面的步骤[运行应用并输入姓名](#run-the-application)。

结果如下。

![应用输出](js-output-gutter-3.png){width=600}

## 使用 Gradle 创建应用 {id="create-your-application-using-gradle"}

本节介绍如何使用 [Gradle](https://gradle.org) 手动创建 Kotlin/JS 应用。

Gradle 是 Kotlin/JS 和 Kotlin Multiplatform 项目的默认构建系统，在 Java、Android 等生态系统中也广泛使用。

### 创建项目文件 {id="create-project-files"}

1. 确保 Gradle 版本与 Kotlin Gradle 插件（KGP）兼容。详情请参阅[兼容性表](gradle-configure-project.md#apply-the-plugin)。
2. 使用文件管理器、命令行或你喜欢的其他工具创建空的项目目录。
3. 在项目目录中创建 `build.gradle.kts` 文件，并写入以下内容。

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   // build.gradle.kts
   plugins {
       kotlin("multiplatform") version "%kotlinVersion%"
   }

   repositories {
       mavenCentral()
   }

   kotlin {
       js {
           // Use browser() for running in a browser or nodejs() for running in Node.js
           browser() 
           binaries.executable()
       }
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   // build.gradle
   plugins {
       id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
   }

   repositories {
       mavenCentral()
   }

   kotlin {
       js {
           // Use browser() for running in a browser or nodejs() for running in Node.js
           browser() 
           binaries.executable()
       }
   }
   ```

   </tab>
   </tabs>

   > 可以使用不同的[执行环境](js-project-setup.md#execution-environments)，如 `browser()` 或 `nodejs()`。执行环境指定代码的运行位置，也决定了 Gradle 如何在项目中生成任务名称。
   >
   > {style="note"}

4. 在项目目录中创建空的 `settings.gradle.kts` 文件。
5. 在项目目录中创建 `src/jsMain/kotlin` 目录。
6. 在 `src/jsMain/kotlin` 目录中添加 `hello.kt` 文件，并写入以下内容。

   ```kotlin
   fun main() {
       println("Hello, Kotlin/JS!")
   }
   ```

   按照约定，所有源文件都存放在 `src/<target name>[Main|Test]/kotlin` 目录中。
   * `Main` 表示应用源码所在的位置。
   * `Test` 表示测试代码所在的位置。
   * `<target name>` 对应目标平台（本例为 `js`）。

**配置 `browser` 环境**

> 如果使用 `browser` 环境，请继续执行以下步骤。如果使用 `nodejs` 环境，请跳至[构建并运行项目](#build-and-run-the-project)。
> 
> {style="note"}

1. 在项目目录中创建 `src/jsMain/resources` 目录。
2. 在 `src/jsMain/resources` 目录中创建 `index.html` 文件，并写入以下内容。

   ```html
   <!DOCTYPE html>
   <html lang="en">
   <head>
       <meta charset="UTF-8">
       <title>Application title</title>
   </head>
   <body>
       <script src="$NAME_OF_YOUR_PROJECT_DIRECTORY.js"></script>
   </body>
   </html>
   ```

3. 将占位符 `<$NAME_OF_YOUR_PROJECT_DIRECTORY>` 替换为你的项目目录名。

### 构建并运行项目 {id="build-and-run-the-project"}

要构建项目，请在项目根目录中运行以下命令。

```bash
# For browser
gradle jsBrowserDevelopmentRun

# OR

# For Node.js
gradle jsNodeDevelopmentRun 
```

如果使用 `browser` 环境，浏览器会打开 `index.html` 文件，并在控制台中输出 `"Hello, Kotlin/JS!"`。按 <shortcut>Ctrl + Shift + J</shortcut>/<shortcut>Cmd + Option + J</shortcut> 可打开控制台。

![应用输出](js-output-gutter-4.png){width=600}

如果使用 `nodejs` 环境，终端会输出 `"Hello, Kotlin/JS!"`。

![应用输出](js-output-gutter-5.png){width=500}

### 在 IDE 中打开项目 {id="open-the-project-in-an-ide"}

可以在任何支持 Gradle 的 IDE 中打开此项目。

在 IntelliJ IDEA 中，步骤如下。

1. 选择 **File** | **Open**。
2. 找到项目目录。
3. 单击 **Open**。

IntelliJ IDEA 会自动判断项目是否为 Kotlin/JS 项目。如果项目出现问题，IntelliJ IDEA 会在 **Build** 窗格中显示错误消息。

## 后续步骤 {id="what-s-next"}

<!-- * Complete the [Create a multiplatform app targeting Web](native-app-with-c-and-libcurl.md) tutorial that explains how
  to share your Kotlin code with a JavaScript/TypeScript application.]: -->

* [配置 Kotlin/JS 项目](js-project-setup.md)。
* 了解如何[调试 Kotlin/JS 应用](js-debugging.md)。
* 了解如何[使用 Kotlin/JS 编写并运行测试](js-running-tests.md)。
* 了解如何[为实际的 Kotlin/JS 项目编写 Gradle 构建脚本](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)。
* 深入了解[Gradle 构建系统](gradle.md)。
