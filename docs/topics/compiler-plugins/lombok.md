[//]: # (title: Lombok 编译器插件)
<primary-label ref="alpha"/>

在 Java 与 Kotlin 混合模块中，Kotlin Lombok 编译器插件让 Kotlin 代码可以使用 Lombok 为 Java 代码生成的声明。除了 Java 代码，该插件也会处理应用于 Kotlin 类的受支持注解。

Kotlin Lombok 编译器插件可以帮助 [Lombok](https://projectlombok.org/) 库在 Java 与 Kotlin 混合项目中工作。使用此插件时，仍需照常[配置 Lombok 库](#configure-lombok)。

## 支持的注解 {id=supported-annotations}

插件在 Java 和 Kotlin 中支持的注解有所不同：

| Java                                                                     | Kotlin                                                                               |
| ------------------------------------------------------------------------ | ------------------------------------------------------------------------------------ |
| `@EqualsAndHashCode`                                                     | [`@EqualsAndHashCode`](#equals-and-hash-codes)                                       |
| `@ToString`                                                              | [`@ToString`](#string-representations)                                               |
| `@NoArgsConstructor`, `@RequiredArgsConstructor`, `@AllArgsConstructor`  | [`@NoArgsConstructor`](#constructors)                                                |
| `@Slf4j`、`@Log` 及 `lombok.extern` 包中的其他注解 | [`@Slf4j`、`@Log` 及 `lombok.extern` 包中的其他注解](#loggers) |
| `@Data`                                                                  | `@Data`                                                                              |
| `@Getter`, `@Setter`                                                     |                                                                                      |
| `@Builder`, `@SuperBuilder`                                              |                                                                                      |
| `lombok.experimental` 包中的 `@Accessors` | |
| `@With`                                                                  |                                                                                      |
| `@Value`                                                                 |                                                                                      |

如果将插件仅在 Java 类上支持的注解应用于 Kotlin 类，编译器会发出警告，插件也不会为该注解生成声明。

## 应用插件 {id=apply-the-plugin}

请在源码中使用了 Lombok 注解的每个模块中应用此插件。如果某个模块只是调用生成的声明，则无需应用插件，因为这些声明已包含在相应模块编译后的类中。

### Gradle

在 `build.gradle(.kts)` 文件中应用 `kotlin-plugin-lombok` Gradle 插件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("plugin.lombok") version "%kotlinVersion%"
    id("io.freefair.lombok") version "%lombokVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'org.jetbrains.kotlin.plugin.lombok' version '%kotlinVersion%'
    id 'io.freefair.lombok' version '%lombokVersion%'
}
```

</tab>
</tabs>

请参阅[演示如何使用 Lombok 编译器插件的测试项目](https://github.com/kotlin-hands-on/kotlin-lombok-examples/tree/master/kotlin_lombok_gradle/nokapt)。

如果使用 [Lombok 配置文件](#configure-lombok) `lombok.config`，请在 `build.gradle(.kts)` 文件中设置其路径，以便插件找到它。路径必须相对于模块目录：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlinLombok {
    lombokConfigurationFile(file("lombok.config"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">


```groovy
kotlinLombok {
    lombokConfigurationFile file("lombok.config")
}
```

</tab>
</tabs>

请参阅[演示如何搭配使用 Lombok 编译器插件与 `lombok.config` 的测试项目](https://github.com/kotlin-hands-on/kotlin-lombok-examples/tree/master/kotlin_lombok_gradle/withconfig)。

### Maven

要使用 Lombok 编译器插件，请将 `lombok` 插件添加到 `compilerPlugins` 部分，并将 `kotlin-maven-lombok` 依赖项添加到 `dependencies` 部分。

如果使用 [Lombok 配置文件](#configure-lombok) `lombok.config`，请在 `pom.xml` 文件的 `pluginOptions` 中指定其路径：

```xml
<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    <artifactId>kotlin-maven-plugin</artifactId>
    <version>${kotlin.version}</version>
    <configuration>
        <compilerPlugins>
            <plugin>lombok</plugin>
        </compilerPlugins>
        <pluginOptions>
            <option>lombok:config=${project.basedir}/lombok.config</option>
        </pluginOptions>
    </configuration>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-lombok</artifactId>
            <version>${kotlin.version}</version>
        </dependency>
        <dependency>
            <groupId>org.projectlombok</groupId>
            <artifactId>lombok</artifactId>
            <version>1.18.42</version>
            <scope>provided</scope>
        </dependency>
    </dependencies>
</plugin>
```

请参阅[演示如何搭配使用 Lombok 编译器插件与 `lombok.config` 的测试项目](https://github.com/kotlin-hands-on/kotlin-lombok-examples/tree/master/kotlin_lombok_maven/nokapt)。

### 命令行编译器 {id=command-line-compiler}

Kotlin 编译器的二进制发行包中包含 Lombok 编译器插件的 JAR 文件。可以通过 `kotlinc` 的 `-Xplugin` 选项指定 JAR 文件的路径来加载插件：

```bash
-Xplugin=$KOTLIN_HOME/lib/lombok-compiler-plugin.jar
```

如果使用 [Lombok 配置文件](#configure-lombok) `lombok.config`，请将 `<PATH_TO_CONFIG_FILE>` 替换为 `lombok.config` 的路径：

```bash
# The plugin option format is: "-P plugin:<plugin id>:<key>=<value>".
# Options can be repeated.

-P plugin:org.jetbrains.kotlin.lombok:config=<PATH_TO_CONFIG_FILE>
```

## 配置 Lombok {id=configure-lombok}

插件会读取 [`lombok.config` 文件](https://projectlombok.org/features/configuration)，让 Kotlin 代码能够访问 Lombok 为 Java 代码生成的声明。插件支持影响这些声明的配置键，也支持用于报告 Lombok 注解使用情况的配置键。

例如，在 `lombok.config` 中添加 `lombok.fieldDefaults.defaultPrivate` 键，可以将所有未显式指定可见性修饰符的字段设为 `private`：

```none
lombok.fieldDefaults.defaultPrivate = true
```

设置此键后，Lombok 插件会将这些字段设为私有，因此 Kotlin 代码需要通过生成的访问器来访问字段：

```java
// MessageDto.java
@Getter
@Setter
public class MessageDto {
    int id = 0;
}
```

```kotlin
// Main.kt
fun main() {
    val message = MessageDto()

    // Calls the generated setter
    message.id = 123
}
```

## 在 Kotlin 类上使用 Lombok 注解 {id=use-lombok-annotations-on-kotlin-classes}

除了 Java 声明，插件还会处理应用于 Kotlin 类的 Lombok 注解，并生成相应的声明。在 Java 中，Lombok 会将其中一些声明生成为静态成员。由于 Kotlin 没有静态成员，插件会在带注解的类的伴生对象中生成这些声明。

> 如果带注解的类中已有名为 `Companion` 的嵌套类，插件就无法生成伴生对象。此时编译器会发出警告。
>
{style="note"}

### 日志记录器 {id=loggers}

Lombok 插件支持 `lombok.extern` 包中的以下日志记录器注解：

* `@Slf4j`
* `@Log`
* `@CommonsLog`
* `@Flogger`
* `@JBossLog`
* `@Log4j`
* `@Log4j2`
* `@XSlf4j`

这些注解会在带注解的类的伴生对象中生成一个日志记录器属性。插件以带注解的类名为日志记录器命名，不使用伴生对象的名称：

```kotlin
import lombok.extern.slf4j.Slf4j

@Slf4j
class Message {
    fun send() {
        // Uses the logger named after the Message class
        log.info("Sending a message")
    }
}
```

要为日志记录器指定其他名称，请设置注解的 `topic` 参数：

```kotlin
import lombok.extern.java.Log

@Log(topic = "messages")
class Message
```

日志记录器注解接受 [`access` 参数](#access-levels)，用于指定生成的属性的可见性。

如果带注解的类中已有与生成的日志记录器同名的属性，编译器会发出警告。
不能将日志记录器注解应用于伴生对象。

插件还支持使用以下 [Lombok 配置键](#configure-lombok)来配置生成的属性：

* `lombok.log.fieldName` 设置生成的属性的名称。
* `lombok.log.fieldIsStatic` 指定生成属性的位置。使用默认值 `true` 时，属性属于带注解的类的伴生对象。设为 `false` 时，属性属于该类本身。

### 构造函数 {id=constructors}

`@NoArgsConstructor` 注解会为带注解的类生成无参构造函数。如果设置了 `staticName` 参数，插件还会在伴生对象中生成以该值命名的工厂函数：

```kotlin
import lombok.NoArgsConstructor

@NoArgsConstructor(force = true)
class Message(val id: Int, val text: String)

@NoArgsConstructor(staticName = "make", force = true)
class Note(val id: Int, val text: String)

fun main() {
    // Calls the generated constructor
    val message = Message()

    // Calls the generated factory function
    val note = Note.make()
}
```

使用 `force = true` 参数时，生成的构造函数可以不为属性显式赋值。插件会为这些属性赋予 JVM 默认值，即数值类型为 `0`、`Boolean` 为 `false`、引用类型为 `null`。由于属性初始化器和 `init` 代码块都不会运行，构造函数返回后，即使是非空类型的属性也可能为 `null`：

```kotlin
import lombok.NoArgsConstructor

@NoArgsConstructor(force = true)
class Message(val id: Int, val text: String) {
    init {
        println("Creating a message")
    }
}

fun main() {
    // Doesn't print anything: the init block doesn't run
    val message = Message()

    println(message.id)
    // 0
}
```

`@NoArgsConstructor` 注解也接受 [`access` 参数](#access-levels)，用于指定生成的构造函数的可见性。

以下情况不能使用 `@NoArgsConstructor`：

* 接口。该注解不起作用，插件不会生成任何声明，编译器会发出警告。
* 值类或内部类。编译器会报错。
* 已声明无参构造函数的类。如果 `staticName` 指定的名称与类中或伴生对象中的函数冲突，也不能使用此注解。
* 父类没有无参构造函数的类。编译器会报错。

插件还支持以下 [Lombok 配置键](#configure-lombok)，用于跟踪项目中使用构造函数注解的位置：

* `lombok.noArgsConstructor.flagUsage`
* `lombok.anyConstructor.flagUsage`

设置这些键后，每次使用相应注解时，编译器都会根据键值发出警告或报告错误。

### 字符串表示 {id=string-representations}

`@ToString` 注解会生成 `toString()` 函数，返回包含类名、属性名及属性值的字符串：

```kotlin
import lombok.ToString

@ToString
class Message(val id: Int, val text: String)

fun main() {
    println(Message(1, "Hello"))
    // Message(id=1, text=Hello)
}
```

生成的函数只使用具有幕后字段的属性，因此会跳过仅有自定义 getter 的属性。

与 Java 中的 Lombok 一样，生成的函数会按内容打印数组类型的属性，也支持嵌套数组：

```kotlin
import lombok.ToString

@ToString
class Message(val tags: Array<String>)

fun main() {
    println(Message(arrayOf("news", "sports")))
    // Message(tags=[news, sports])
}
```

要选择生成的函数使用哪些属性，请用 `@ToString.Include` 或 `@ToString.Exclude` 标记属性：

```kotlin
import lombok.ToString

@ToString
class Message(val id: Int, @ToString.Exclude val text: String)

fun main() {
    println(Message(1, "Hello"))
    // Message(id=1)
}
```

与 Java 中的 Lombok 一样，生成的函数还会跳过名称以 `$` 开头的属性。要包含这些属性，可以这样做：

* 用 `@ToString.Include` 注解标记这些属性。
* 将注解的 `onlyExplicitlyIncluded` 参数设为 `true`，仅使用带有 `@ToString.Include` 的属性。

此时 `@ToString.Exclude` 注解是多余的，编译器会发出警告。

如果父类将 `toString()` 声明为 `final`，则不能对子类使用 `@ToString`，否则编译器会报错。

### 相等性与哈希码 {id=equals-and-hash-codes}

插件为带有 `@EqualsAndHashCode` 注解的类生成的 `hashCode()` 函数采用与 Java 中的 Lombok 相同的算法。值为 `null` 的属性使用专用常量参与哈希码计算。因此，当某个属性为 `null` 时，实例的哈希码与该属性的哈希码为 `0` 时不同。后者的例子包括值为 `0` 的 `Int` 和空字符串：

```kotlin
import lombok.EqualsAndHashCode

@EqualsAndHashCode
class Message(val id: Int?)

fun main() {
    val withoutId = Message(null)
    val withZeroId = Message(0)

    println(withoutId == withZeroId) // false
    println(withoutId.hashCode() == withZeroId.hashCode()) // false
}
```

与 Java 中的 Lombok 一样，生成的函数会按内容比较数组类型的属性。对于数据类，这使得 `@EqualsAndHashCode` 尤其实用，因为数据类默认生成的 `equals()` 函数只比较数组引用：

```kotlin
import lombok.EqualsAndHashCode

@EqualsAndHashCode
data class Message(val tags: Array<String>)

fun main() {
    println(Message(arrayOf("news")) == Message(arrayOf("news"))) // true
}
```

与 Java 中的 Lombok 一样，对于带有 `@EqualsAndHashCode` 注解且可由子类继承或已有其他超类型的类，插件除了生成 `equals()` 和 `hashCode()`，还会生成 `canEqual()` 函数。这些类包括：

* `open`、`abstract` 和 `sealed` 类。
* 具有 `Any` 以外的超类型的类。

生成的 `equals()` 函数会调用另一个实例的 `canEqual()`。如果子类实例不认可与父类实例相等，父类实例也不会判定二者相等，从而保证比较结果的对称性：

```kotlin
import lombok.EqualsAndHashCode

@EqualsAndHashCode
open class Message(val id: Int)

@EqualsAndHashCode(callSuper = true)
class TextMessage(id: Int, val text: String) : Message(id)

fun main() {
    val message = Message(1)
    val textMessage = TextMessage(1, "Hello")

    println(message == textMessage) // false
    println(textMessage == message) // false
}
```

设置 `callSuper = true` 会使生成的函数在计算时考虑父类。如果类具有 `Any` 以外的超类型，添加注解却没有显式设置 `callSuper` 时，编译器会发出警告。如果没有这样的超类型，则设置 `callSuper = true` 会报错，因为没有相应的父类实现可调用。

要选择生成的函数使用哪些属性，请用 `@EqualsAndHashCode.Include` 或 `@EqualsAndHashCode.Exclude` 标记属性。与 Java 中的 Lombok 一样，生成的函数会跳过名称以 `$` 开头的属性。要使用这些属性，可以这样做：

* 用 `@EqualsAndHashCode.Include` 标记这些属性。
* 将注解的 `onlyExplicitlyIncluded` 参数设为 `true`，仅使用带有 `@EqualsAndHashCode.Include` 的属性。

此时 `@EqualsAndHashCode.Exclude` 注解是多余的，编译器会发出警告。

以下情况不能使用 `@EqualsAndHashCode`：

* 枚举类，因为 `java.lang.Enum` 将 `equals()` 和 `hashCode()` 声明为 `final`。该注解不起作用，插件不会生成任何声明，编译器会发出警告。
* 父类将 `equals()` 或 `hashCode()` 声明为 `final` 的类。编译器会报错。
* 只有一个实例的具名对象或伴生对象。该注解不起作用，插件不会生成任何声明，编译器会发出警告。

> 如果带有 `@EqualsAndHashCode` 注解的类已声明 `equals()` 或 `hashCode()`，编译器会报错，两个函数都不会生成。Java 中的 Lombok 在相同情况下会发出警告。
>
> 要自行编写这些函数，请移除类上的注解。
>
{style="note"}

### 访问级别 {id=access-levels}

`@Log` 和 `@NoArgsConstructor` 等 Lombok 注解接受访问级别参数，用于指定生成的声明的可见性。对于 Kotlin 类，插件将 `AccessLevel.PROTECTED` 映射为 Kotlin 的 `protected` 可见性，因此生成的声明只在带注解的类及其子类中可见：

```kotlin
import lombok.AccessLevel
import lombok.extern.java.Log

@Log(access = AccessLevel.PROTECTED)
open class Message {
    fun send() {
        // Uses the logger inside the class
        log.info("Sending a message")
    }
}

fun main() {
    // Error: the logger is protected and isn't visible here
    Message.log.info("Sending a message")
}
```

在 Java 中，`AccessLevel.PROTECTED` 还允许从同一包内访问。对于为 Java 类生成的声明，插件会保留这一行为。

Kotlin 没有包私有可见性，因此 Kotlin 类不支持 `AccessLevel.MODULE` 和 `AccessLevel.PACKAGE`。使用它们会导致编译器报告 `UNSUPPORTED_ACCESS_LEVEL` 错误。

### 组合使用多个注解 {id=multiple-annotations}

可以在同一个 Kotlin 类上使用多个 Lombok 注解，即使其中多个注解都会在伴生对象中生成声明，也可以同时使用：

```kotlin
import lombok.AccessLevel
import lombok.NoArgsConstructor
import lombok.extern.java.Log

@Log(access = AccessLevel.PUBLIC)
@NoArgsConstructor(staticName = "make", force = true)
class Message(val id: Int, val text: String)

fun main() {
    // Uses the logger generated by @Log
    Message.log.info("Creating a message")

    // Uses the factory method generated by @NoArgsConstructor
    val message = Message.make()

    println(message.id) // 0
}
```

在此示例中，`@Log` 和 `@NoArgsConstructor` 都会在 `Message` 类的伴生对象中生成声明。插件只生成一个伴生对象，其中包含这两个声明。

## 与 kapt 一起使用 {id=using-with-kapt}

默认情况下， [kapt](kapt.md) 编译器插件会运行所有注解处理器，并禁用 javac 的注解处理功能。要同时运行 [Lombok](https://projectlombok.org/) 和 kapt，请配置 kapt，让 javac 的注解处理器继续工作。

使用 Gradle 时，请在 `build.gradle(.kts)` 文件中添加以下选项：

```groovy
kapt {
    keepJavacAnnotationProcessors = true
}
```

在 Maven 中，使用以下设置让 Java 编译器运行 Lombok：

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-compiler-plugin</artifactId>
    <version>3.5.1</version>
    <configuration>
        <source>1.8</source>
        <target>1.8</target>
        <annotationProcessorPaths>
            <annotationProcessorPath>
                <groupId>org.projectlombok</groupId>
                <artifactId>lombok</artifactId>
                <version>${lombok.version}</version>
            </annotationProcessorPath>
        </annotationProcessorPaths>
    </configuration>
</plugin>
```

只要注解处理器不依赖 Lombok 生成的代码，Lombok 编译器插件就能与 [kapt](kapt.md) 正常协作。

请参阅以下同时使用 kapt 和 Lombok 编译器插件的测试项目：

* [Gradle 示例](https://github.com/JetBrains/kotlin/tree/master/libraries/tools/kotlin-gradle-plugin-integration-tests/src/test/resources/testProject/lombokProject/yeskapt)
* [Maven 示例](https://github.com/kotlin-hands-on/kotlin-lombok-examples/tree/master/kotlin_lombok_maven/yeskapt)

## 下一步 {id=what-s-next}

有关如何配置 Lombok 库的更多信息，请参阅[官方文档](https://projectlombok.org/features/configuration)。