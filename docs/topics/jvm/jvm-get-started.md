[//]: # (title: 教程：创建控制台应用)

<web-summary>在 IntelliJ IDEA 中创建 Kotlin 控制台应用，并使用 Kotlin 编译器编译运行。</web-summary>

本教程演示如何使用 IntelliJ IDEA 创建控制台应用。

开始之前，请下载并安装最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)。

## 创建项目 {id=create-a-project}

1. 在 IntelliJ IDEA 中，选择 **File** | **New** | **Project**。
2. 在左侧列表中选择 **Kotlin**。
3. 为新项目命名，并根据需要更改其位置。

   > 如果想将新项目纳入版本控制，请勾选 **Create Git repository**。你也可以稍后再设置。
   >
   {style="tip"}
   
   ![创建控制台应用](jvm-new-project.png){width=700}

4. 选择 **IntelliJ** 构建系统。这是 IDE 内置的构建工具，无需下载额外的依赖项。

   如果你要创建更复杂、需要进一步配置的项目，可以选择 Maven 或 Gradle。选择 Gradle 时还要指定编写构建脚本的语言，Kotlin 或 Groovy 均可。
5. 从 **JDK** 列表中选择项目要使用的 [JDK](https://www.oracle.com/java/technologies/downloads/)。
   * 如果计算机上已安装 JDK，但尚未在 IDE 中配置，请选择 **Add JDK**，指定 JDK 主目录的路径。
   * 如果计算机上没有所需的 JDK，请选择 **Download JDK**。

6. 勾选 **Add sample code**，创建一个包含 `"Hello World!"` 示例应用的文件。

   > 还可以勾选 **Generate code with onboarding tips**，为示例代码添加有助于入门的注释。
   >
   {style="tip"}

7. 点击 **Create**。

    > 如果选择 Gradle 构建系统，项目中会包含构建脚本 `build.gradle(.kts)`。它声明了 `kotlin("jvm")` 插件和控制台应用所需的依赖项。请确保使用最新版插件：
    > 
    > <tabs group="build-script">
    > <tab title="Kotlin" group-key="kotlin">
    > 
    > ```kotlin
    > plugins {
    >     kotlin("jvm") version "%kotlinVersion%"
    >     application
    > }
    > ```
    > 
    > </tab>
    > <tab title="Groovy" group-key="groovy">
    > 
    > ```groovy
    > plugins {
    >     id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
    >     id 'application'
    > }
    > ```
    > 
    > </tab>
    > </tabs>
    > 
    {style="note"}

## 创建应用 {id=create-an-application}

1. 打开 `src/main/kotlin` 中的 `Main.kt` 文件。  
   `src` 目录包含 Kotlin 源文件和资源。`Main.kt` 中的示例代码会输出 `Hello, Kotlin!`，然后分行输出循环变量的值。

   ![包含 main 函数的 Main.kt 文件](jvm-main-kt-initial.png){width=700}

2. 修改代码，让应用询问你的名字，然后用 `Hello` 向你问好：

   * 显示输入提示，调用 [`readln()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/readln.html) 函数读取输入，并将返回值赋给变量 `name`。
   * 使用字符串模板，在输出文本中要插入的变量名前加上美元符号 `$`，例如 `$name`，无需手动拼接字符串。

   ```kotlin
   fun main() {
       println("What's your name?")
       val name = readln()
       println("Hello, $name!")
   
       // ...
   }
   ```  

## 运行应用 {id=run-the-application}

现在可以运行应用了。最简单的方法是点击编辑器左侧边栏中的绿色 **Run** 图标，然后选择 **Run 'MainKt'**。

![运行控制台应用程序](jvm-run-app.png){width=350}

你可以在 **Run** 工具窗口中看到运行结果。

![Kotlin 运行输出](jvm-output-1.png){width=600}

输入你的名字，看看应用如何向你问好！

![Kotlin 运行输出](jvm-output-2.png){width=600}

恭喜你成功运行了第一个 Kotlin 应用！

## 下一步 {id=whats-next}

创建好这个应用后，你可以继续学习 Kotlin 语法：

* 开始 [Kotlin 之旅](kotlin-tour-welcome.md)。
* 为 IntelliJ IDEA 安装 [JetBrains Academy 插件](https://plugins.jetbrains.com/plugin/10081-jetbrains-academy)，完成 [Kotlin Koans 课程](https://plugins.jetbrains.com/plugin/10081-jetbrains-academy/docs/learner-start-guide.html?section=Kotlin%20Koans)中的练习。
