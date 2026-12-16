[//]: # (title: Power-assert 编译器插件)
<primary-label ref="experimental-opt-in"/>

Kotlin 的 Power-assert 编译器插件会在断言失败时提供带有上下文的详细消息，方便调试。插件会自动在消息中显示表达式的中间值，简化测试编写过程。即使不使用复杂的断言库，也能看出测试失败的原因。

以下是插件生成的消息示例：

```text
Incorrect length
assert(hello.length == world.substring(1, 4).length) { "Incorrect length" }
       |     |      |  |     |               |
       |     5      |  |     "orl"           3
       "Hello"      |  "world!"
                    false
```

Power-assert 插件的主要特性包括：

* **更详细的错误消息**。插件会捕获并显示断言中变量和子表达式的值，便于定位失败原因。
* **运行时库**。该库提供 `@PowerAssert` 注解和 `CallExplanation` 类，将支持 Power-assert 的函数直接接入编译器插件的转换流程，让这些函数更容易识别和配置。
* **简化测试**。自动生成包含详细信息的失败消息，减少对复杂断言库的依赖。
* **支持多种函数**。默认转换 `assert()` 函数调用，也可以转换 `require()`、`check()` 和 `assertTrue()` 等其他函数的调用。

## 应用插件 {id=apply-the-plugin}

### Gradle

要启用 Power-assert 插件，请按如下方式配置 `build.gradle(.kts)` 文件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
    kotlin("plugin.power-assert") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
    id 'org.jetbrains.kotlin.plugin.power-assert' version '%kotlinVersion%'
}
```

</tab>
</tabs>

可以使用以下选项自定义 Power-assert 插件的行为：

* **`functions`** 列出要由 Power-assert 插件转换的函数调用所对应的函数全限定名。若未指定，插件只转换 `kotlin.assert()` 调用。
* **`compilationFilter`** 控制对哪些 Kotlin 编译任务应用 Power-assert 插件。可以自定义过滤器，也可以使用以下预定义选项：
  * `PowerAssertCompilationFilter.TESTS` 应用于所有测试源码集（默认）。
  * `PowerAssertCompilationFilter.ALL` 应用于所有源码集。

  > `compilationFilter` 已取代弃用的 `includedSourceSets` 选项，后者用于列出 Power-assert 插件要转换的 Gradle 源码集。这两个选项互斥。如果指定了 `includedSourceSets`，插件就会忽略 `compilationFilter`。
  >
  {style="note"}

要自定义插件行为，请在构建脚本中添加 `powerAssert {}` 代码块：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
powerAssert {
    functions = listOf("kotlin.assert", "kotlin.test.assertTrue", "kotlin.test.assertEquals", "kotlin.test.assertNull")
    compilationFilter = PowerAssertCompilationFilter {
        it.name in setOf("commonMain", "jvmMain", "jsMain", "nativeMain")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
powerAssert {
    functions = ["kotlin.assert", "kotlin.test.assertTrue", "kotlin.test.assertEquals", "kotlin.test.assertNull"]
    compilationFilter = PowerAssertCompilationFilter {
        it.name in ["commonMain", "jvmMain", "jsMain", "nativeMain"]
    }
}
```

</tab>
</tabs>

由于插件仍处于[实验阶段](components-stability.md#stability-levels-explained)，每次构建应用时都会看到警告。要消除这些警告，请在声明 `powerAssert {}` 代码块之前添加以下 `@OptIn` 注解：

```kotlin
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

@OptIn(ExperimentalKotlinGradlePluginApi::class)
powerAssert {
    ...
}
```

### Maven

要在 Maven 项目中启用 Power-assert 编译器插件，请修改 `pom.xml` 文件中 `kotlin-maven-plugin` 对应的 `<plugin>` 部分：

```xml
<build>
    <plugins>
        <plugin>
            <artifactId>kotlin-maven-plugin</artifactId>
            <groupId>org.jetbrains.kotlin</groupId>
            <version>%kotlinVersion%</version>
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
            </configuration>

            <!-- Add the Power-assert plugin dependency -->
            <dependencies>
                <dependency>
                    <groupId>org.jetbrains.kotlin</groupId>
                    <artifactId>kotlin-maven-power-assert</artifactId>
                    <version>%kotlinVersion%</version>
                </dependency>
            </dependencies>
        </plugin>
    </plugins>
</build>
```

使用 `function` 选项可以指定 Power-assert 插件要转换哪些函数的调用，例如 `kotlin.test.assertTrue()` 和 `kotlin.test.assertEquals()`。若未指定，默认只转换 `kotlin.assert()` 调用。

在 `kotlin-maven-plugin` 的 `<configuration>` 部分指定此选项：

```xml
<configuration>
    <!-- Specify the functions to transform -->
    <pluginOptions>
        <option>power-assert:function=kotlin.assert</option>
        <option>power-assert:function=kotlin.test.assertTrue</option>
        <option>power-assert:function=kotlin.test.AssertEquals</option>
    </pluginOptions>
</configuration>
```

## 使用 Power-assert 插件 {id=use-the-power-assert-plugin}

本节通过示例介绍 Power-assert 编译器插件的用法。

以下是这些示例所用的构建脚本 `build.gradle.kts` 或 `pom.xml` 的完整代码：

<tabs group="build-script">
<tab title="Gradle (Kotlin)" group-key="kotlin">

```kotlin
// build.gradle.kts

import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

plugins {
    kotlin("multiplatform") version "%kotlinVersion%"
    kotlin("plugin.power-assert") version "%kotlinVersion%"
}

group = "com.example"
version = "1.0-SNAPSHOT"

repositories {
    mavenCentral()
}

dependencies {
    testImplementation(kotlin("test"))
}

tasks.test {
    useJUnitPlatform()
}

@OptIn(ExperimentalKotlinGradlePluginApi::class)
powerAssert {
    functions = listOf("kotlin.assert", "kotlin.test.assertEquals", "kotlin.test.assertTrue", "kotlin.test.assertNull", "kotlin.require", "com.example.AssertScope.assert")
}
```
{initial-collapse-state="collapsed" collapsible="true"}

</tab>
<tab title="Gradle (Groovy)" group-key="groovy">

```groovy
// build.gradle
plugins {
    id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
    id 'org.jetbrains.kotlin.plugin.power-assert' version '%kotlinVersion%'
}

group = 'com.example'
version = '1.0-SNAPSHOT'

repositories {
    mavenCentral()
}

dependencies {
    testImplementation 'org.jetbrains.kotlin:kotlin-test'
}

test {
    useJUnitPlatform()
}

powerAssert {
    functions = [
            'kotlin.assert',
            'kotlin.test.assertEquals',
            'kotlin.test.assertTrue',
            'kotlin.test.assertNull',
            'kotlin.require',
            'com.example.AssertScope.assert'
    ]
}
```
{initial-collapse-state="collapsed" collapsible="true"}

</tab>
<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
         xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
         xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>

    <groupId>com.example</groupId>
    <artifactId>maven-power-assert-plugin-demo</artifactId>
    <version>1.0-SNAPSHOT</version>

    <properties>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
        <kotlin.code.style>official</kotlin.code.style>
        <kotlin.compiler.jvmTarget>1.8</kotlin.compiler.jvmTarget>
    </properties>

    <repositories>
        <repository>
            <id>mavenCentral</id>
            <url>https://repo1.maven.org/maven2/</url>
        </repository>
    </repositories>

    <build>
        <sourceDirectory>src/main/kotlin</sourceDirectory>
        <testSourceDirectory>src/test/kotlin</testSourceDirectory>
        <plugins>
            <plugin>
                <groupId>org.jetbrains.kotlin</groupId>
                <artifactId>kotlin-maven-plugin</artifactId>
                <version>%kotlinVersion%</version>
                <executions>
                    <execution>
                        <id>compile</id>
                        <phase>compile</phase>
                        <goals>
                            <goal>compile</goal>
                        </goals>
                    </execution>
                    <execution>
                        <id>test-compile</id>
                        <phase>test-compile</phase>
                        <goals>
                            <goal>test-compile</goal>
                        </goals>
                    </execution>
                </executions>

                <configuration>
                    <compilerPlugins>
                        <plugin>power-assert</plugin>
                    </compilerPlugins>

                    <pluginOptions>
                        <option>power-assert:function=kotlin.assert</option>
                        <option>power-assert:function=kotlin.require</option>
                        <option>power-assert:function=kotlin.test.assertTrue</option>
                        <option>power-assert:function=kotlin.test.assertEquals</option>
                        <option>power-assert:function=kotlin.test.assertNull</option>
                        <option>power-assert:function=com.example.AssertScope.assert</option>
                    </pluginOptions>
                </configuration>

                <dependencies>
                    <dependency>
                        <groupId>org.jetbrains.kotlin</groupId>
                        <artifactId>kotlin-maven-power-assert</artifactId>
                        <version>%kotlinVersion%</version>
                    </dependency>
                </dependencies>

            </plugin>
            <plugin>
                <artifactId>maven-surefire-plugin</artifactId>
                <version>2.22.2</version>
            </plugin>
            <plugin>
                <artifactId>maven-failsafe-plugin</artifactId>
                <version>2.22.2</version>
            </plugin>
            <plugin>
                <groupId>org.codehaus.mojo</groupId>
                <artifactId>exec-maven-plugin</artifactId>
                <version>1.6.0</version>
                <configuration>
                    <mainClass>MainKt</mainClass>
                </configuration>
            </plugin>
        </plugins>
    </build>

    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-test-junit5</artifactId>
            <version>%kotlinVersion%</version>
            <scope>test</scope>
        </dependency>
        <dependency>
            <groupId>org.junit.jupiter</groupId>
            <artifactId>junit-jupiter</artifactId>
            <version>5.10.0</version>
            <scope>test</scope>
        </dependency>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-stdlib</artifactId>
            <version>%kotlinVersion%</version>
        </dependency>
    </dependencies>
</project>
```
{initial-collapse-state="collapsed" collapsible="true"}

</tab>
</tabs>

### 带有 `@PowerAssert` 注解的函数 {id=powerassert-annotated-functions}

如果函数带有 `@PowerAssert` 注解，Power-assert 插件会自动转换对它的调用，无需在构建配置中注册该函数。

可以在自行声明断言函数时添加 `@PowerAssert` 注解，也可以使用[支持 Power-assert 的库](#add-support-for-power-assert-to-your-library)提供的带注解函数。

在项目中启用 Power-assert 插件后，调用该函数即可在断言失败时获得详细消息：

```kotlin
import kotlin.test.Test

data class Mascot(val name: String)

class SampleTest {

    @Test
    fun testAnnotatedFunction() {
        val subject: Any? = Mascot(name = "Unknown")
        // If assertThat() is annotated with @PowerAssert in the library,
        // the plugin transforms this call automatically
        assertThat(subject) {
            require(subject is Mascot)
            check(subject.name == "Kodee")
        }
    }
}
```

插件提供的详细失败消息包含表达式的中间值：

```text
check(subject.name == "Kodee")
      |       |    |
      |       |    false
      |       "Unknown"
      Mascot(name=Unknown)
```

### assert 函数 {id=assert-function}

请看以下使用 `assert()` 函数的测试：

```kotlin
import kotlin.test.Test

class SampleTest {

    @Test
    fun testFunction() {
        val hello = "Hello"
        val world = "world!"
        assert(hello.length == world.substring(1, 4).length) { "Incorrect length" }
    }
}
```

启用 Power-assert 插件后运行 `testFunction()` 测试，会得到以下清晰的失败消息：

```text
Incorrect length
assert(hello.length == world.substring(1, 4).length) { "Incorrect length" }
       |     |      |  |     |               |
       |     5      |  |     "orl"           3
       "Hello"      |  "world!"
                    false
```

要获得更完整的错误消息，请将变量的初始化表达式直接内联到断言函数的实参中。请看以下测试函数：

```kotlin
class ComplexExampleTest {

    data class Person(val name: String, val age: Int)

    @Test
    fun testComplexAssertion() {
        val person = Person("Alice", 10)
        val isValidName = person.name.startsWith("A") && person.name.length > 3
        val isValidAge = person.age in 21..28
        assert(isValidName && isValidAge)
    }
}
```

运行这段代码得到的输出不足以定位问题原因：

```text
assert(isValidName && isValidAge)
       |              |
       true           false
```

将变量的初始化表达式内联到 `assert()` 函数调用中：

```kotlin
class ComplexExampleTest {

    data class Person(val name: String, val age: Int)

    @Test
    fun testComplexAssertion() {
        val person = Person("Alice", 10)
        assert(person.name.startsWith("A") && person.name.length > 3 && person.age > 20 && person.age < 29)
    }
}
```

再次运行后，输出会更清楚地显示问题所在：

```text
assert(person.name.startsWith("A") && person.name.length > 3 && person.age > 20 && person.age < 29)
       |      |    |                  |      |    |      |      |      |   |
       |      |    true               |      |    5      true   |      10  false
       |      "Alice"                 |      "Alice"            Person(name=Alice, age=10)
       Person(name=Alice, age=10)     Person(name=Alice, age=10)
```

### 转换 assert 以外的函数 {id=beyond-assert-function}

除了默认转换的 `assert`，Power-assert 插件还可以转换 `require()`、`check()`、`assertTrue()`、`assertEqual()` 等函数的调用，前提是这些函数有一个重载的最后一个形参可以接受 `String` 或 `() -> String` 类型的值。

在测试中使用新函数之前，请先将其添加到构建文件中。下面以 `require()` 为例：

<tabs group="build-script">
<tab title="Gradle (Kotlin)" group-key="kotlin">

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

@OptIn(ExperimentalKotlinGradlePluginApi::class)
powerAssert {
    functions = listOf("kotlin.assert", "kotlin.require")
}
```

</tab>
<tab title="Gradle (Groovy)" group-key="groovy">

```groovy
powerAssert {
    functions = [
            'kotlin.assert',
            'kotlin.require'
    ]
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<configuration>
    <pluginOptions>
        <option>power-assert:function=kotlin.assert</option>
        <option>power-assert:function=kotlin.require</option>
    </pluginOptions>
</configuration>
```
</tab>
</tabs>


添加后，即可在测试中使用该函数：

```kotlin
class RequireExampleTest {

    @Test
    fun testRequireFunction() {
        val value = ""
        require(value.isNotEmpty()) { "Value should not be empty" }
    }
}
```

在此示例中，Power-assert 插件会在输出中提供有关测试失败的详细信息：

```text
Value should not be empty
require(value.isNotEmpty()) { "Value should not be empty" }
        |     |
        ""    false
```

消息中显示了导致断言失败的各个中间值，便于调试。

<!-- ### 跟踪函数调用

插件支持跟踪函数调用，类似于 Rust 的 `dbg!` 宏。可以用它跟踪并打印函数调用及其结果：

```kotlin
class FunctionTrailingExampleTest {

    fun exampleFunction(x: Int, y: Int): Int {
        return x + y
    }

    @Test
    fun testFunctionCallTracing() {
        assert(exampleFunction(2, 3) + exampleFunction(1, 2) == 9)
    }
}
```

输出显示了函数调用的中间结果：

```text
assert(exampleFunction(2, 3) + exampleFunction(1, 2) == 9)
       |                     | |                     |
       5                     8 3                     false
```
-->

### 软断言 {id=soft-assertions}

Power-assert 插件支持软断言。软断言会收集断言失败信息，等到测试运行结束时再统一报告。这样可以在一次运行中查看所有断言失败的情况，避免测试在第一次断言失败时就停止。

要启用软断言，请先实现收集错误消息的逻辑：

```kotlin
fun <R> assertSoftly(block: AssertScope.() -> R): R {
    val scope = AssertScopeImpl()
    val result = scope.block()
    if (scope.errors.isNotEmpty()) {
        throw AssertionError(scope.errors.joinToString("\n"))
    }
    return result
}

interface AssertScope {
    fun assert(assertion: Boolean, message: (() -> String)? = null)
}

class AssertScopeImpl : AssertScope {
    val errors = mutableListOf<String>()
    override fun assert(assertion: Boolean, message: (() -> String)?) {
        if (!assertion) {
            errors.add(message?.invoke() ?: "Assertion failed")
        }
    }
}
```

将这些函数添加到构建文件中，以便 Power-assert 插件对其进行处理：

<tabs group="build-script">
<tab title="Gradle (Kotlin)" group-key="kotlin">

```kotlin
// build.gradle.kts
import org.jetbrains.kotlin.gradle.ExperimentalKotlinGradlePluginApi

@OptIn(ExperimentalKotlinGradlePluginApi::class)
powerAssert {
    functions = listOf("kotlin.assert", "kotlin.test.assert", "com.example.AssertScope.assert")
}
```

</tab>
<tab title="Gradle (Groovy)" group-key="groovy">

```groovy
powerAssert {
    functions = [
            'kotlin.assert',
            'kotlin.test.assert',
            'com.example.AssertScope.assert'
    ]
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<configuration>
    <pluginOptions>
        <option>power-assert:function=kotlin.assert</option>
        <option>power-assert:function=kotlin.require</option>
        <option>power-assert:function=com.example.AssertScope.assert</option>
    </pluginOptions>
</configuration>
```
</tab>
</tabs>

> 请指定声明 `AssertScope.assert()` 函数所在包的完整名称。
>
{style="tip"}

然后就可以在测试代码中使用它：

```kotlin
// Import the assertSoftly() function
import com.example.assertSoftly

class SoftAssertExampleTest1 {

    data class Employee(val name: String, val age: Int, val salary: Int)

    @Test
    fun `test employees data`() {
        val employees = listOf(
            Employee("Alice", 30, 60000),
            Employee("Bob", 45, 80000),
            Employee("Charlie", 55, 40000),
            Employee("Dave", 150, 70000)
        )

        assertSoftly {
            for (employee in employees) {
                assert(employee.age < 100) { "${employee.name} has an invalid age: ${employee.age}" }
                assert(employee.salary > 50000) { "${employee.name} has an invalid salary: ${employee.salary}" }
            }
        }
    }
}
```

输出会依次列出所有 `assert()` 函数调用产生的错误消息：

```text
Charlie has an invalid salary: 40000
assert(employee.salary > 50000) { "${employee.name} has an invalid salary: ${employee.salary}" }
       |        |      |
       |        40000  false
       Employee(name=Charlie, age=55, salary=40000)

Dave has an invalid age: 150
assert(employee.age < 100) { "${employee.name} has an invalid age: ${employee.age}" }
       |        |   |
       |        150 false
       Employee(name=Dave, age=150, salary=70000)
```

## 为库添加 Power-assert 支持 {id=add-support-for-power-assert-to-your-library}

如果你是库作者，可以通过 Power-assert 运行时库提供的 `@PowerAssert` 注解和 `CallExplanation` 类，为库内置 Power-assert 支持。

### `@PowerAssert` 注解 {id=the-powerassert-annotation}

[`@PowerAssert` 注解](https://github.com/JetBrains/kotlin/blob/master/plugins/power-assert/power-assert-runtime/src/commonMain/kotlin/kotlin/powerassert/PowerAssert.kt)标明函数支持 Power-assert。如果库用户已在项目中应用 Power-assert 编译器插件，调用带有该注解的函数时，插件就会自动转换这些调用，无需额外的构建配置。

按以下步骤为库添加 Power-assert 支持：

1. 在构建文件中[应用 Power-assert 插件](#apply-the-plugin)。
2. 如果使用 Maven，请添加对 Power-assert 运行时库的依赖：

   ```xml
   <!-- pom.xml -->
   <dependencies>
       <dependency>
           <groupId>org.jetbrains.kotlin</groupId>
           <artifactId>kotlin-power-assert-runtime</artifactId>
           <version>%kotlinVersion%</version>
       </dependency>
   </dependencies>
   ```

   如果使用 Gradle，应用 Power-assert 编译器插件时会自动添加此依赖项。

3. 使用 `@PowerAssert` 标记断言函数：

   ```kotlin
   import kotlin.powerassert.PowerAssert
   import kotlin.powerassert.toDefaultMessage
   import kotlin.contracts.ExperimentalContracts
   import kotlin.contracts.contract

   @OptIn(ExperimentalContracts::class)
   @PowerAssert
   fun powerAssert(condition: Boolean, @PowerAssert.Ignore message: String? = null) {
       contract { returns() implies condition }
       if (!condition) {
           val explanation = PowerAssert.explanation
               ?: fail(message)

           val equalityErrors = buildList {
               for (expression in explanation.expressions) {
                   if (expression is EqualityExpression && expression.value == false) {
                       add(expression)
                   }
               }
           }

           val failureMessage = buildString {
               if (message?.isNotBlank() == true) appendLine(message)
               append(explanation.toDefaultMessage())
           }

           fail(failureMessage, equalityErrors)
       }
   }
   ```

    * 通过 `PowerAssert.explanation` 属性可以访问包含调用点信息的 `CallExplanation` 对象。
    * `toDefaultMessage()` 函数生成标准的 Power-assert 失败消息。
    * 在 `message` 形参上添加 `@PowerAssert.Ignore` 注解，可以从失败消息中排除该参数。

编译器插件会检测 `@PowerAssert` 注解，并在编译时转换对该函数的调用。

> 完整示例请参阅 [`kotlin-test-power-assert`](https://github.com/bnorm/power-assert-examples/tree/main/kotlin-test-power-assert) 项目。
>
{style="tip"}

### `CallExplanation` 类 {id=the-callexplanation-class}

[`CallExplanation`](https://github.com/JetBrains/kotlin/blob/master/plugins/power-assert/power-assert-runtime/src/commonMain/kotlin/kotlin/powerassert/CallExplanation.kt) 类提供调用点的详细信息，包括表达式的中间值。借助这些信息，可以在断言失败时动态生成消息，也能更好地与外部工具集成。

如果库中的函数带有 `@PowerAssert` 注解，并且已应用编译器插件，插件会在每个调用点自动执行转换。在函数体中，可以通过 `PowerAssert.explanation` 属性访问 `CallExplanation` 对象。

> 如果从 Java、未应用 Power-assert 插件的项目中，或通过[反射](reflection.md)调用带注解的函数，`PowerAssert.explanation` 属性可能返回 `null`。
>
{style="note"}

以下示例演示如何在带有 `@PowerAssert` 注解的函数中使用 `CallExplanation` 提取源码信息并生成自定义失败消息：

```kotlin
package kotlinx.test.fluent

import kotlin.powerassert.PowerAssert
import kotlin.contracts.ExperimentalContracts
import kotlin.contracts.contract

@PowerAssert
fun AssertScope<*>.check(condition: Boolean) {
    if (!condition) {
        val explanation = PowerAssert.explanation
        val message = if (explanation == null) null else {
            val conditionArg = explanation.arguments.last()!!
            val source = explanation.source.substring(conditionArg.startOffset, conditionArg.endOffset)
            "Condition failed: $source"
        }
        collect(message, explanation)
    }
}

@OptIn(ExperimentalContracts::class)
@PowerAssert
fun AssertScope<*>.require(condition: Boolean) {
    contract { returns() implies condition }
    if (!condition) {
        val explanation = PowerAssert.explanation
        val message = if (explanation == null) null else {
            val conditionArg = explanation.arguments.last()!!
            val source = explanation.source.substring(conditionArg.startOffset, conditionArg.endOffset)
            "Condition failed: $source"
        }
        fail(message, explanation)
    }
}
```

在此示例中，`check()` 函数会收集失败信息供后续报告，而 `require()` 函数则在条件不满足时立即失败。两个函数都使用 `CallExplanation` 提取失败条件的源代码，并将其包含在失败消息中。

> 完整示例请参阅 [`fluent-assert`](https://github.com/bnorm/power-assert-examples/tree/main/fluent-assert) 项目。
>
{style="tip"}

## 下一步 {id=what-s-next}

查看以下示例项目：

* [已启用插件的简单项目](https://github.com/JetBrains/kotlin/tree/master/libraries/tools/kotlin-gradle-plugin-integration-tests/src/test/resources/testProject/powerAssertSourceSets)
* [包含多个源码集的复杂项目](https://github.com/JetBrains/kotlin/tree/master/libraries/tools/kotlin-gradle-plugin-integration-tests/src/test/resources/testProject/powerAssertSimple)
* [用于试验运行时库特性的示例集](https://github.com/bnorm/power-assert-examples#power-assert-examples)
