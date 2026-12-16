[//]: # (title: Gradle 和 Kotlin/JVM 入门)

本教程演示如何使用 IntelliJ IDEA 和 Gradle 创建一个 JVM 控制台应用。

开始之前，请下载并安装最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)。

## 创建项目 {id=create-a-project}

1. 在 IntelliJ IDEA 中，选择 **File** | **New** | **Project**。
2. 在左侧面板选择 **Kotlin**。
3. 为新项目命名，根据需要更改项目位置。

   > 如果想将新项目纳入版本控制，请勾选 **Create Git repository**。你也可以稍后再设置。
   >
   {style="tip"}

   ![创建控制台应用](jvm-new-gradle-project.png){width=700}

4. 选择 **Gradle** 作为构建系统。
5. 从 **JDK** 列表中选择项目要使用的 [JDK](https://www.oracle.com/java/technologies/downloads/)。
    * 如果计算机上已安装 JDK，但尚未在 IDE 中配置，请选择 **Add JDK**，指定 JDK 主目录的路径。
    * 如果计算机上没有所需的 JDK，请选择 **Download JDK**。

6. 将 Gradle DSL 设为 **Kotlin**。
7. 勾选 **Add sample code**，创建一个包含 `"Hello World!"` 示例应用的文件。
8. 点击 **Create**。

至此，你已成功创建 Gradle 项目。

#### 为项目指定 Gradle 版本 {id=specify-a-gradle-version-for-your-project initial-collapse-state="collapsed" collapsible="true"}

可以在 **Advanced Settings** 中为项目显式指定 Gradle 版本。你可以使用 Gradle Wrapper，也可以选择本地安装的 Gradle：

* **使用 Gradle Wrapper**
   1. 在 **Gradle distribution** 列表中选择 **Wrapper**。
   2. 取消勾选 **Auto-select**。
   3. 在 **Gradle version** 列表中选择要使用的版本。
* **使用本地安装的 Gradle**
   1. 在 **Gradle distribution** 列表中选择 **Local installation**。
   2. 在 **Gradle location** 中指定本地 Gradle 的安装路径。

   ![高级设置](jvm-new-gradle-project-advanced.png){width=700}

## 了解构建脚本 {id=explore-the-build-script}

打开 `build.gradle.kts` 文件。这是使用 Kotlin DSL 编写的 Gradle 构建脚本，其中声明了 Kotlin 相关的插件、依赖项以及应用所需的其他配置：

```kotlin
plugins {
    kotlin("jvm") version "%kotlinVersion%" // Kotlin version to use
}

group = "org.example" // A company name, for example, `org.jetbrains.kotlin`
version = "1.0-SNAPSHOT" // Version to assign to the build artifact

repositories { // Sources of dependencies. See 1️⃣
    mavenCentral() // Maven Central Repository. See 2️⃣
}

dependencies { // All the libraries you want to use. See 3️⃣
    // Copy dependencies' names after you find them in a repository
    testImplementation(kotlin("test")) // The Kotlin test library
}

kotlin { // Generated JVM toolchain configuration. See 4️⃣
    jvmToolchain(25) // The JDK for compiling the project.
}

tasks.test { // Test task configuration. See 5️⃣
    useJUnitPlatform() // JUnitPlatform for tests. See 6️⃣
}
```

* 1️⃣ 了解[依赖项的来源](https://docs.gradle.org/current/userguide/declaring_repositories.html)。
* 2️⃣ 这里使用 [Maven 中央仓库](https://central.sonatype.com/)。你也可以使用 [Google 的 Maven 仓库](https://maven.google.com/)或公司的私有仓库。
* 3️⃣ 了解如何[声明依赖项](https://docs.gradle.org/current/userguide/declaring_dependencies.html)。
* 4️⃣ 了解 [Java 工具链支持](gradle-configure-project.md#gradle-java-toolchains-support)。
* 5️⃣ 了解[任务](https://docs.gradle.org/current/dsl/org.gradle.api.Task.html)。
* 6️⃣ 使用 [JUnit Platform 执行测试](https://docs.gradle.org/current/javadoc/org/gradle/api/tasks/testing/Test.html#useJUnitPlatform)。

这份 Gradle 构建文件中有几项 Kotlin 专属配置：

1. `plugins {}` 块中的 `kotlin("jvm")` 声明了 Kotlin/JVM 插件，并指定项目要使用的 Kotlin 版本。

2. `dependencies {}` 块中的 `testImplementation(kotlin("test"))` 声明了测试依赖。详见[设置测试库依赖](gradle-configure-project.md#set-dependencies-on-test-libraries)。

## 运行应用 {id=run-the-application}

1. 选择 **View** | **Tool Windows** | **Gradle**，打开 Gradle 工具窗口：

   ![包含 main 函数的 Main.kt 文件](jvm-gradle-view-build.png){width=450}

2. 在 `Tasks/build` 下执行 Gradle 的 **build** 任务。**Build** 窗口中出现 `BUILD SUCCESSFUL` 时，表示 Gradle 已成功构建应用。

3. 在 `src/main/kotlin` 中打开 `Main.kt` 文件：
   * `src` 目录包含 Kotlin 源文件和资源。
   * `Main.kt` 文件包含会输出 `Hello World!` 的示例代码。

4. 点击编辑器左侧边栏中绿色的 **Run** 图标，选择 **Run 'MainKt'** 运行应用。

   ![运行控制台应用](jvm-run-app-gradle.png){width=350}

在 **Run** 工具窗口中可以看到运行结果：

![Kotlin 程序运行结果](jvm-output-gradle.png){width=700}

恭喜你成功运行了第一个 Kotlin 应用！

## 下一步 {id=what-s-next}

继续了解以下主题：
* [Gradle 构建文件的属性](https://docs.gradle.org/current/dsl/org.gradle.api.Project.html#N14E9A)。
* [为不同目标平台配置项目并设置库依赖](gradle-configure-project.md)。
* [编译器选项及其传递方式](gradle-compiler-options.md)。
* [增量编译、缓存支持、构建报告和 Kotlin 守护进程](gradle-compilation-and-caches.md)。
