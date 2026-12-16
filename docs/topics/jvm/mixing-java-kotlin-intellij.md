[//]: # (title: 教程：向 Java 项目添加 Kotlin)

<web-summary>将 Kotlin 集成到现有 Java 项目中，配置 Maven 或 Gradle 构建文件，组织源文件，并在 IntelliJ IDEA 中将 Java 代码转换为 Kotlin。</web-summary>

Kotlin 与 Java 可以充分互操作，因此你可以逐步将 Kotlin 引入现有的 Java 项目，无需重写全部代码。

在本教程中，你将学习如何：

* 配置 Maven 或 Gradle 构建工具，同时编译 Java 和 Kotlin 代码。
* 在项目目录中组织 Java 和 Kotlin 源文件。
* 使用 IntelliJ IDEA 将 Java 文件转换为 Kotlin 文件。

> 你可以使用任意现有的 Java 项目完成本教程，也可以克隆我们公开的[示例项目](https://github.com/kotlin-hands-on/kotlin-junit-sample/tree/main/complete)。示例项目已配置好 Maven 和 Gradle 构建文件。
>
> 还可以使用我们[准备好的技能](https://github.com/Kotlin/kotlin-agent-skills/blob/main/skills/kotlin-tooling-java-to-kotlin/SKILL.md)，将转换工作交给你选择的 AI 智能体。请注意，AI 的处理结果不完全可预测。
>
{style="tip"}

## 项目配置 {id=project-configuration}

要将 Kotlin 添加到 Java 项目中，需要根据所用的构建工具配置项目，使 Kotlin 和 Java 代码都能正确编译并相互引用。

### Maven {id=maven}

> 从 **IntelliJ IDEA 2025.3** 开始，向使用 Maven 的 Java 项目添加第一个 Kotlin 文件时，IDE 会自动更新 `pom.xml`，引入 Kotlin Maven 插件和标准依赖项。如果需要自定义版本或构建阶段，仍然可以手动配置。
>
{style="note"}

要在 Maven 项目中同时使用 Kotlin 和 Java，请在 `pom.xml` 文件中应用 Kotlin Maven 插件并添加 Kotlin 依赖项：

1. 在 `<properties>` 部分添加 Kotlin 版本属性：

    ```xml
    ```
   {src="jvm-test-tutorial/pom.xml" ignore-vars="false" include-lines="13,17,18"}

2. 在 `<dependencies>` 部分添加所需的依赖项：

    ```xml
    ```
   {src="jvm-test-tutorial/pom.xml" include-lines="32,38-43,45-49,55"}

3. 在 `<build><plugins>` 部分添加 Kotlin 插件：

    ```xml
    ```
   {src="jvm-test-tutorial/pom.xml" include-lines="57-58,95-96,99-107"}

   在 Kotlin Maven 插件中启用 `<extensions>true</extensions>` 后，插件可以：

   * 自动为项目添加 `kotlin-stdlib` 依赖项。
   * 配置执行阶段，先编译 Kotlin，再编译 Java。
   * 让 Java 代码和 Kotlin 代码可以相互引用。
   * 自动将 JVM 目标版本与 Java 编译器版本对齐。

   启用 Kotlin Maven 插件的扩展后，无需在 `<build><pluginManagement>` 部分单独配置 `maven-compiler-plugin`。

4. 在 IDE 中重新加载 Maven 项目。
5. 运行测试以验证配置：

    ```bash
    ./mvnw clean test
    ```

### Gradle {id=gradle}

要在 Gradle 项目中同时使用 Kotlin 和 Java，请在 `build.gradle.kts` 文件中应用 Kotlin JVM 插件并添加 Kotlin 依赖项：

1. 在 `plugins {}` 块中添加 Kotlin JVM 插件：

    ```kotlin
    plugins {
        // Other plugins
        kotlin("jvm") version "%kotlinVersion%"
    }
    ```

2. 将 JVM 工具链版本设置为与你使用的 Java 版本一致：

    ```kotlin
    kotlin {
        jvmToolchain(17)
    }
    ```

   这样可以确保 Kotlin 和 Java 代码使用相同版本的 JDK。

3. 在 `dependencies {}` 块中添加 `kotlin("test")` 库。这个库提供 Kotlin 测试工具，并与 JUnit 集成：

    ```kotlin
    dependencies {
        // Other dependencies
    
        testImplementation(kotlin("test"))
        // Other test dependencies
    }
    ```

4. 在 IDE 中重新加载 Gradle 项目。
5. 运行测试以验证配置：

    ```bash
    ./gradlew clean test
    ```

## 项目结构 {id=project-structure}

完成上述配置后，就可以将 Java 和 Kotlin 文件放在同一组源目录中：

```none
src/
  ├── main/
  │    ├── java/          # Java and Kotlin production code
  │    └── kotlin/        # Additional Kotlin production code (optional)
  └── test/
       ├── java/          # Java and Kotlin test code
       └── kotlin/        # Additional Kotlin test code (optional)
```

可以手动创建这些目录，也可以让 IntelliJ IDEA 在你添加第一个 Kotlin 文件时创建它们。

Kotlin 插件会自动识别 `src/main/java` 和 `src/test/java` 目录，因此可以将 `.kt` 和 `.java` 文件放在同一目录中。

## 将 Java 文件转换为 Kotlin 文件 {id=convert-java-files-to-kotlin}

Kotlin 插件还内置了 Java 到 Kotlin 的转换器（_J2K_），能够自动将 Java 文件转换为 Kotlin 文件。要对某个文件使用 J2K，请在该文件的右键菜单或 IntelliJ IDEA 的 **Code** 菜单中点击 **Convert Java File to Kotlin File**。

![将 Java 转换为 Kotlin](convert-java-to-kotlin.png){width=500}

转换器能够处理大多数 Java 样板代码，但无法保证所有转换结果都正确，有时仍需手动调整。

## 了解编译器插件 {id=explore-compiler-plugins initial-collapse-state="collapsed" collapsible="true"}

如果项目较复杂，使用了 [Spring](https://spring.io/) 或 Java 持久化 API（JPA），可以借助 Kotlin 编译器插件让 Kotlin 的语言特性自动适应框架要求，减少样板代码：

* **[`all-open`](all-open-plugin.md)** 插件会自动将带有特定注解的类及其成员设为 `open`。对于 Spring 等要求类不能为 `final` 的框架，这尤其有用。

  使用 Spring 时，可以选择专用的 [`kotlin-spring`](kotlin-spring-plugin.md) 插件。它封装了 `all-open`，并自动指定相应的 Spring 注解。
* **[`no-arg`](no-arg-plugin.md)** 插件会为带有特定注解的类额外生成一个无参构造函数。这样，JPA 就可以实例化原本没有默认构造函数的类。

  使用 JPA 时，可以选择 [`kotlin-jpa`](kotlin-jpa-plugin.md) 插件。它封装了 `no-arg` 和 `all-open`，会自动指定相应的 JPA 注解，让实体类成为 `open` 类并获得无参构造函数。
* **[`power-assert`](power-assert.md)** 插件为断言提供包含上下文的详细失败消息，方便调试。它会显示中间值，帮助你理解测试失败的原因。

## 下一步 {id=next-step}

在 Java 项目中开始使用 Kotlin，最简单的办法是先添加 Kotlin 测试：

[为 Java 项目添加第一个 Kotlin 测试](jvm-test-using-junit.md)

### 另请参阅 {id=see-also}

* [Kotlin 与 Java 的互操作细节](java-to-kotlin-interop.md)
* [Maven 构建配置参考](maven.md)