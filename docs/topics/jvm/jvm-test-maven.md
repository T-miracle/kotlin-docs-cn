[//]: # (title: 使用 Maven 测试 Kotlin 项目)

Kotlin 与 Maven 生态系统紧密集成，让你可以使用业界通用的工具来验证后端应用。本指南介绍如何使用 JUnit 编写测试，并使用 Maven 插件运行单元测试和集成测试。

> 有关如何在 Maven 项目中同时使用 Kotlin 和 Java 的详细配置说明，请参阅[](mixing-java-kotlin-intellij.md#project-configuration)。
>
{style="tip"}

## 使用 JUnit 创建测试 {id=create-tests-with-junit}

[JUnit](https://junit.org/) 是 Kotlin 后端开发常用的标准测试框架。Kotlin 支持多个 JUnit 版本，大多数新项目建议使用 JUnit 6。

使用 JUnit 编写 Kotlin 测试时，可以使用 `kotlin.test` 或 JUnit 包中的 `@Test` 注解。

### 添加依赖项 {id=add-dependency}

最简单的入门方式是使用 `kotlin-test` 库。它提供了一组通用断言，并自动引入所需的 JUnit 构件。

#### JUnit 5 及更高版本 {id=junit-5-and-later}

建议新项目使用 `kotlin-test-junit5` 构件。它全面支持 JUnit，包括嵌套测试和并行执行等功能。Kotlin/JVM 支持最新稳定版 JUnit 6。

按如下方式更新 `pom.xml` 文件：

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-test-junit5</artifactId>
        <version>%kotlinVersion%</version>
        <scope>test</scope>
    </dependency>
</dependencies>
```

> 尽管名称中带有数字 5，`kotlin-test-junit5` 也支持后续的 JUnit 版本，包括 JUnit 6。
>
{style="note"}

#### JUnit 4 {id=junit-4}

如果需要使用较早的 JUnit 版本，例如维护旧项目时，可以使用基于 JUnit 4 的 `kotlin-test-junit` 构件：

```xml
<!-- pom.xml -->
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-test-junit</artifactId>
        <version>%kotlinVersion%</version>
        <scope>test</scope>
    </dependency>
</dependencies>
```

> 有关使用 JUnit 测试的详细说明和示例项目，请参阅[使用 Kotlin 测试 Java 代码](jvm-test-using-junit.md)教程。
>
{style="tip"}

### 编写单元测试 {id=write-unit-tests}

单元测试用于单独验证代码中的某一部分，例如单个函数或类。按照惯例，单元测试类的名称以 `Test` 结尾，匹配 `*Test` 模式。例如：

```kotlin
import kotlin.test.Test
import kotlin.test.assertEquals

class OrderServiceTest {
    @Test
    fun `calculate total should sum item prices`() {
        val service = OrderService()
        val result = service.calculateTotal(listOf(10.0, 25.0))
        assertEquals(35.0, result)
    }
}
```

### 编写集成测试 {id=write-integration-tests}

集成测试用于验证组件之间的交互，例如服务与数据库之间的交互。按照惯例，集成测试类的名称以 `IT` 结尾，匹配 `*IT` 模式。例如：

```kotlin
import kotlin.test.Test
import kotlin.test.assertNotNull

class UserRepositoryIT {
    @Test
    fun saveFindUser() {
        // Example integration with a database or service
        val repository = UserRepository()
        repository.save(User("KotlinUser"))

        val user = repository.findByName("KotlinUser")
        assertNotNull(user)
    }
}
```

## 运行测试 {id=run-tests}

在 Maven 项目中，通常由 Surefire 和 Failsafe 两个插件分别负责执行不同的测试，使构建生命周期的各个阶段分工明确。

### 使用 Surefire 插件 {id=with-surefire-plugin}

[Surefire 插件](https://maven.apache.org/surefire/maven-surefire-plugin/)负责运行 _单元测试_。它会运行所有名称匹配 `*Test` 模式的 Kotlin 和 Java 测试。

默认情况下，插件在构建生命周期的 `test` 阶段执行。如果测试未通过，构建就会在该阶段失败。

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-surefire-plugin</artifactId>
    <version>3.5.5</version>
</plugin>
```

要仅运行单元测试，请使用以下命令：

```bash
mvn test
```

### 使用 Failsafe 插件 {id=with-failsafe-plugin}

[Failsafe 插件](https://maven.apache.org/surefire/maven-failsafe-plugin/)负责运行 _集成测试_。它会运行所有名称匹配 `*IT` 模式的 Kotlin 和 Java 测试。

如果测试在 `integration-test` 阶段失败，Failsafe 会让构建继续进行，以便执行 `post-integration-test` 阶段的任务，例如停止 Docker 容器。只要有测试未通过，构建最终就会在 `verify` 阶段失败。

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-failsafe-plugin</artifactId>
    <version>3.5.5</version>
    <executions>
        <execution>
            <goals>
                <goal>integration-test</goal>
                <goal>verify</goal>
            </goals>
        </execution>
    </executions>
</plugin>
```

要同时运行单元测试和集成测试，请使用以下命令：

```bash
mvn verify
```

## 获取详细的失败消息 {id=get-detailed-failure-messages}

Kotlin 的 [Power-assert 编译器插件](power-assert.md)会生成详细的断言失败消息，以图示形式在控制台中展示断言表达式的各个中间值。

1. 要启用 Power-assert，请在项目的 `pom.xml` 文件中添加以下配置：

    ```xml
    <properties>
        <kotlin.version>%kotlinVersion%</kotlin.version>
        <kotlin.compiler.jdkRelease>17</kotlin.compiler.jdkRelease>
    </properties>

    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-test-junit5</artifactId>
            <version>${kotlin.version}</version>
            <scope>test</scope>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.jetbrains.kotlin</groupId>
                <artifactId>kotlin-maven-plugin</artifactId>
                <version>${kotlin.version}</version>
                <extensions>true</extensions>
                <executions>
                    <execution>
                        <id>compile</id>
                        <phase>process-sources</phase>
                        <goals>
                            <goal>compile</goal>
                        </goals>
                    </execution>
                    <execution>
                        <id>test-compile</id>
                        <phase>process-test-sources</phase>
                        <goals>
                            <goal>test-compile</goal>
                        </goals>
                    </execution>
                </executions>
                <configuration>
                    <!-- Specify the Power-assert plugin -->
                    <compilerPlugins>
                        <plugin>power-assert</plugin>
                    </compilerPlugins>
                    <!-- Specify the functions to transform -->
                    <pluginOptions>
                        <option>power-assert:function=kotlin.test.assertEquals</option>
                        <option>power-assert:function=kotlin.test.assertTrue</option>
                    </pluginOptions>
                </configuration>
                <!-- Add the Power-assert plugin dependency -->
                <dependencies>
                    <dependency>
                        <groupId>org.jetbrains.kotlin</groupId>
                        <artifactId>kotlin-maven-power-assert</artifactId>
                        <version>${kotlin.version}</version>
                    </dependency>
                </dependencies>
            </plugin>
        </plugins>
    </build>
    ```
    {initial-collapse-state="collapsed" collapsible="true" ignore-vars="false" collapsed-title="kotlin-maven-power-assert 配置"}

    * 在 `<properties>` 部分设置 Kotlin 版本和目标 JDK 版本，例如 JDK 17。
    * 在 `<dependencies>` 部分添加 `kotlin-test-junit5` 依赖项以运行测试。
    * 在 `<build><plugins>` 部分为 `kotlin-maven-plugin` 配置 `power-assert` 编译器插件。在 `<pluginOptions>` 中列出需要转换的断言函数，并添加 Power-assert 插件依赖项。

2. 在 `src/test/kotlin` 目录中创建测试文件 `UserProfileBackendTest.kt`：

    ```kotlin
    import kotlin.test.Test
    import kotlin.test.assertEquals

    class UserProfileBackendTest {

        data class UserProfile(val id: Long, val email: String)

        @Test
        fun `verify backend entity mapping matches`() {
            // Define expected object state
            val expectedRecord = UserProfile(id = 451L, email = "admin-dev@company.internal")

            // Simulate a mismatched backend response
            val actualRecord = UserProfile(id = 451L, email = "admin-prod@company.com")

            // Use a standard kotlin.test assertion
            assertEquals(expectedRecord, actualRecord, "Profile configurations out of sync")
        }
    }
    ```

3. 运行测试并检查输出：

    ```bash
    mvn test
    ```

控制台会显示完整的 Power-assert 图示，方便你逐个位置对比表达式中的预期值和实际值：

```text
Profile configurations out of sync
assertEquals(expectedRecord, actualRecord, "Profile configurations out of sync")
             |               |
             |               UserProfile(id=451, email=admin-prod@company.com)
             UserProfile(id=451, email=admin-dev@company.internal)
```

## 了解其他测试框架 {id=explore-other-testing-frameworks}

除了 JUnit，还可以使用其他常用框架，让 Kotlin 测试更符合语言习惯、更易读：

| 库 | 说明 |
|-------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------|
| [AssertJ](https://github.com/assertj/assertj) | 提供流式 API 的断言库，支持链式断言。 |
| [Mockito-Kotlin](https://github.com/mockito/mockito-kotlin) | 对 Mockito 的 Kotlin 封装，提供辅助函数，更好地集成 Kotlin 类型系统。 |
| [MockK](https://github.com/mockk/mockk) | 专为 Kotlin 开发的模拟库，支持协程和扩展函数等 Kotlin 特性。 |
| [Kotest](https://github.com/kotest/kotest) | Kotlin 断言库，提供多种断言风格和丰富的匹配器。 |
| [Strikt](https://github.com/robfletcher/strikt) | Kotlin 断言库，提供类型安全的断言，支持数据类。 |

## 下一步 {id=what-s-next}

* 探索 [`kotlin.test` 库](https://kotlinlang.org/api/latest/kotlin.test/kotlin.test/)的功能。
* 进一步了解 [Power-assert 编译器插件](power-assert.md)。
