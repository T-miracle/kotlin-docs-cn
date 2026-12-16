[//]: # (title: 教程：使用 Kotlin 和 JUnit 测试 Java 代码)

<web-summary>配置使用 Maven 或 Gradle 构建的 Java 项目，集成用 Kotlin 编写的 JUnit 测试。</web-summary>

Kotlin 和 Java 可以充分互操作。你可以用 Kotlin 为 Java 代码编写测试，并在同一个项目中将这些测试与现有的 Java 测试一起运行。

在本教程中，你将学习如何：

* 配置混合使用 Java 和 Kotlin 的项目，通过 [JUnit](https://junit.org/) 运行测试。
* 添加用于验证 Java 代码的 Kotlin 测试。
* 使用 Maven 或 Gradle 运行测试。

> 开始之前，请确保你已安装以下工具：
>
> * [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)，或者 [VS Code](https://code.visualstudio.com/Download) 和相应的 [Kotlin 扩展](https://github.com/Kotlin/kotlin-lsp/tree/main?tab=readme-ov-file#vs-code-quick-start)。
> * Java 17 或更高版本。
>
{style="note"}

## 配置项目 {id=configure-the-project}

1. 在 IDE 中，从版本控制系统克隆示例项目：

   ```text
   https://github.com/kotlin-hands-on/kotlin-junit-sample.git
   ```

2. 进入 `initial` 模块并查看项目结构：

    ```text
    kotlin-junit-sample/
    ├── initial/
    │   ├── src/
    │   │   ├── main/java/    # Java source code
    │   │   └── test/java/    # JUnit test in Java
    │   ├── pom.xml           # Maven configuration
    │   └── build.gradle.kts  # Gradle configuration
    ```

   `initial` 模块包含一个用 Java 编写的简单待办事项应用，以及一个测试。

3. 在同一目录中打开构建文件，更新其中的内容以支持 Kotlin：

    <tabs group="build-system">
    <tab title="Maven" group-key="maven">

    ```xml
    ```
   {src="jvm-test-tutorial/pom.xml" initial-collapse-state="collapsed" collapsible="true" ignore-vars="false" collapsed-title="pom.xml 文件"}

    * 在 `<properties>` 部分设置 Kotlin 版本。
    * 在 `<dependencies>` 部分添加用于运行测试的 JUnit Jupiter 依赖项。
    * 在 `<build><plugins>` 部分应用 `kotlin-maven-plugin`，并将 `<extensions>` 设为 `true`。插件会自动添加相应的执行配置和 `kotlin-stdlib` 依赖项。
    * 启用 Kotlin Maven 插件的扩展后，无需在 `<build><pluginManagement>` 部分添加 `maven-compiler-plugin`。

    </tab>
    <tab title="Gradle" group-key="gradle">

    ```kotlin
    // build.gradle.kts
    group = "org.jetbrains.kotlin"
    version = "1.0-SNAPSHOT"
    description = "kotlin-junit-complete"
    java.sourceCompatibility = JavaVersion.VERSION_17
    
    plugins {
        application
        kotlin("jvm") version "%kotlinVersion%"
    }

    kotlin {
        jvmToolchain(17)
    }

    application {
        mainClass.set("org.jetbrains.kotlin.junit.App")
    }

    repositories {
        mavenCentral()
    }

    dependencies {
        implementation("com.gitlab.klamonte:jexer:1.6.0")

        testImplementation(kotlin("test"))
        testImplementation(libs.org.junit.jupiter.junit.jupiter.api)
        testImplementation(libs.org.junit.jupiter.junit.jupiter.params)
        testRuntimeOnly(libs.org.junit.jupiter.junit.jupiter.engine)
        testRuntimeOnly(libs.org.junit.platform.junit.platform.launcher)
    }

    tasks.test {
        useJUnitPlatform()
    }
    ```
   {initial-collapse-state="collapsed" collapsible="true" collapsed-title="build.gradle.kts"}

    * 在 `plugins {}` 块中添加 `kotlin("jvm")` 插件。
    * 将 JVM 工具链版本设置为与你使用的 Java 版本一致。
    * 在 `dependencies {}` 块中添加 `kotlin.test` 库。该库提供 Kotlin 测试工具，并与 JUnit 集成。

    Kotlin/JVM 支持最新稳定版 JUnit 6。可以在版本目录 `gradle/libs.versions.toml` 中找到对应的配置。

    如果你习惯使用版本目录管理依赖项，还可以将 `kotlin("jvm")` 插件添加到版本目录中：

    ```toml
    # gradle/libs.versions.toml
    [versions]
    kotlin = "%kotlinVersion%"
    junit = "6.0.3"

    [libraries]
    org-junit-jupiter-junit-jupiter-api = { module = "org.junit.jupiter:junit-jupiter-api", version.ref = "junit" }
    org-junit-jupiter-junit-jupiter-params = { module = "org.junit.jupiter:junit-jupiter-params", version.ref = "junit" }
    org-junit-jupiter-junit-jupiter-engine = { module = "org.junit.jupiter:junit-jupiter-engine", version.ref = "junit" }
    org-junit-platform-junit-platform-launcher = { module = "org.junit.platform:junit-platform-launcher" }

    [plugins]
    kotlinJvm = { id = "org.jetbrains.kotlin.jvm", version.ref = "kotlin" }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="libs.versions.toml"}

    </tab>
    </tabs>

4. 在 IDE 中重新加载构建文件。

构建文件的详细设置步骤请参阅[项目配置](mixing-java-kotlin-intellij.md#project-configuration)。

## 添加第一个 Kotlin 测试 {id=add-your-first-kotlin-test}

`initial/src/test/java` 中的 `TodoItemTest.java` 已经验证了应用的基本功能，包括创建待办事项、默认值、ID 的唯一性和状态变化。

可以添加一个 Kotlin 测试来验证仓储层的行为，扩大测试覆盖范围：

1. 进入同一个测试源目录 `initial/src/test/java`。
2. 在 Java 测试所在的包中创建 `TodoRepositoryTest.kt` 文件。
3. 创建测试类，声明字段并编写初始化函数：

   ```kotlin
   package org.jetbrains.kotlin.junit

   import org.junit.jupiter.api.BeforeEach
   import org.junit.jupiter.api.Assertions
   import org.junit.jupiter.api.Test
   import org.junit.jupiter.api.DisplayName

   internal class TodoRepositoryTest {
       lateinit var repository: TodoRepository
       lateinit var testItem1: TodoItem
       lateinit var testItem2: TodoItem

       @BeforeEach
       fun setUp() {
           repository = TodoRepository()
           testItem1 = TodoItem("Task 1", "Description 1")
           testItem2 = TodoItem("Task 2", "Description 2")
       }
   }
   ```

    * JUnit 注解在 Kotlin 和 Java 中的用法相同。
    * 在 Kotlin 中，[`lateinit` 关键字](properties.md#late-initialized-properties-and-variables)可以用来声明稍后再初始化的非空属性。这样，测试中就无需使用可空类型（`TodoRepository?`）。

4. 在 `TodoRepositoryTest` 类中添加一个测试，检查仓储的初始状态及其中的条目数：

   ```kotlin
   @Test
   @DisplayName("Should start with empty repository")
   fun shouldStartEmpty() {
       Assertions.assertEquals(0, repository.size())
       Assertions.assertTrue(repository.all.isEmpty())
   }
   ```

    * 这里直接导入 Jupiter 的 `Assertions` 类，并用类名限定断言函数，无需像 Java 中那样静态导入这些函数。
    * 在 Kotlin 中，可以像访问属性一样使用 Java 的 getter，例如用 `repository.all` 代替 `.getAll()` 调用。

5. 再编写一个测试，验证获取全部条目时的复制行为：

   ```kotlin
   @Test
   @DisplayName("Should return defensive copy of items")
   fun shouldReturnDefensiveCopy() {
       repository.add(testItem1)

       val items1 = repository.all
       val items2 = repository.all

       Assertions.assertNotSame(items1, items2)
       Assertions.assertThrows(
           UnsupportedOperationException::class.java
       ) { items1.clear() }
       Assertions.assertEquals(1, repository.size())
   }
   ```

    * 要从 Kotlin 类获取对应的 Java 类对象，请使用 `::class.java`。
    * 可以将复杂的断言拆分成多行，无需添加特殊的续行符。

6. 添加一个测试，验证按 ID 查找条目的功能：

   ```kotlin
   @Test
   @DisplayName("Should find item by ID")
   fun shouldFindItemById() {
       repository.add(testItem1)
       repository.add(testItem2)

        val found = repository.getById(testItem1.id())

        Assertions.assertTrue(found.isPresent)
        Assertions.assertEquals(testItem1, found.get())
   }
   ```

   Kotlin 可以方便地使用 Java 的 [`Optional` API](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Optional.html)。它会自动将符合约定的 getter 方法映射为属性，因此这里可以像访问属性一样使用 `isPresent()` 方法。

7. 编写一个测试，验证移除条目的功能：

   ```kotlin
    @Test
    @DisplayName("Should remove item by ID")
    fun shouldRemoveItemById() {
        repository.add(testItem1)
        repository.add(testItem2)

        val removed = repository.remove(testItem1.id())

        Assertions.assertTrue(removed)
        Assertions.assertEquals(1, repository.size())
        Assertions.assertTrue(repository.getById(testItem1.id()).isEmpty)
        Assertions.assertTrue(repository.getById(testItem2.id()).isPresent)
    }
   
    @Test
    @DisplayName("Should return false when removing non-existent item")
    fun shouldReturnFalseForNonExistentRemoval() {
        repository.add(testItem1)

        val removed = repository.remove("non-existent-id")

        Assertions.assertFalse(removed)
        Assertions.assertEquals(1, repository.size())
    }
   ```

   在 Kotlin 中，可以将方法调用和属性访问串联起来，例如 `repository.getById(id).isEmpty`。

> 你可以继续向 `TodoRepositoryTest` 测试类添加测试，覆盖更多功能。完整源码请参阅示例项目的 [`complete`](https://github.com/kotlin-hands-on/kotlin-junit-sample/blob/main/complete/src/test/java/org/jetbrains/kotlin/junit/TodoRepositoryTest.kt) 模块。
>
{style="tip"}

## 运行测试 {id=run-tests}

同时运行 Java 和 Kotlin 测试，确认项目按预期工作：

1. 点击编辑器边栏中的图标运行测试：

   ![运行测试](run-test.png)

   你也可以进入 `initial` 目录，在命令行中运行项目的全部测试：

    <tabs group="build-system">
    <tab title="Maven" group-key="maven">

    ```bash
    mvn test
    ```

    </tab>
    <tab title="Gradle" group-key="gradle">

    ```bash
    ./gradlew test
    ```

    </tab>
    </tabs>

2. 修改某个变量的值，检查测试能否发现问题。例如，修改 `shouldAddItem` 测试，为仓储中的条目数设置一个错误的预期值：

   ```kotlin
   @Test
   @DisplayName("Should add item to repository")
   fun shouldAddItem() {
       repository.add(testItem1)

       Assertions.assertEquals(2, repository.size())  // Changed from 1 to 2
       Assertions.assertTrue(repository.all.contains(testItem1))
   }
   ```

3. 重新运行测试，确认测试失败：

   ![查看测试结果，确认测试失败](test-failed.png)

> 示例项目的 [`complete`](https://github.com/kotlin-hands-on/kotlin-junit-sample/tree/main/complete) 模块中包含配置完整、带有测试的项目。
>
{style="tip"}

## 下一步 {id=what-s-next}

* 进一步了解[如何使用 Maven 测试 Kotlin 项目](jvm-test-maven.md)。
* 查阅 [Kotlin 后端开发常见问题解答](jvm-backend-faq.md)。
