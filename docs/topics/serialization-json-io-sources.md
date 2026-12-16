[//]: # (title: 通过 I/O 接口读写 JSON)
<primary-label ref="experimental-general"/>

Kotlin 序列化提供了适用于 JVM 流以及 [`kotlinx-io`](https://github.com/Kotlin/kotlinx-io) 和 [Okio](https://square.github.io/okio/) 输入源（source）与输出目标（sink）的 API。

这些 API 可以直接从输入源反序列化 JSON，或将数据序列化为 JSON 写入输出目标，无需创建中间字符串。
它们使用 UTF-8 编码，遇到无效的 JSON 数据时会抛出 `SerializationException`，I/O 操作失败时则抛出 `IOException`。

使用 I/O 资源时，务必正确关闭资源，避免资源泄漏。
可以使用 `.use()` 函数在操作完成后自动关闭资源。

## 将 JSON 序列化到 JVM 输出流 {id=serialize-json-to-jvm-output-streams}

使用 [`.encodeToStream()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/encode-to-stream.html) 扩展函数，可以将数据直接序列化为 JSON 并写入 JVM 的 [`OutputStream`](https://docs.oracle.com/javase/8/docs/api/java/io/OutputStream.html)。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import java.io.FileOutputStream

@Serializable
data class Project(val name: String, val stars: Int)

fun main() {
    val project = Project("kotlinx.serialization", 9000)

    // Creates an OutputStream for the project.json file
    FileOutputStream("project.json").use { output ->

        // Serializes the project instance into the OutputStream
        Json.encodeToStream(project, output)
    }
}
```

在此示例中，程序将 `Project` 实例序列化为 JSON，写入 `project.json` 文件。

## 从 JVM 输入流反序列化 JSON {id=deserialize-json-from-jvm-input-streams}

要直接从 JVM 的 [`InputStream`](https://docs.oracle.com/javase/8/docs/api/java/io/InputStream.html) 反序列化 JSON，请使用 [`.decodeFromStream()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/decode-from-stream.html) 扩展函数。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import java.io.FileInputStream

@Serializable
data class Project(val name: String, val stars: Int)

fun main() {
    // Opens an InputStream
    FileInputStream("project.json").use { input ->

        // Deserializes the JSON contents of the InputStream into a Project instance
        val project = Json.decodeFromStream<Project>(input)

        // Prints the deserialized Project instance
        println(project)
    }
}
```

在此示例中，程序将输入流中的 JSON 内容反序列化为单个 `Project` 实例。

如果输入中有多个 JSON 对象，它们位于顶层 JSON 数组中，或彼此以空白字符分隔，就可以使用 [`.decodeToSequence()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/decode-to-sequence.html) 惰性处理这些元素。
这样，每解析出一个值就能立即处理它，如下例所示。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import java.io.FileInputStream

@Serializable
data class Project(val name: String, val stars: Int)

fun main() {
    // Opens an InputStream for the projects.json file containing a JSON array of Project objects
    FileInputStream("projects.json").use { input ->

        // Lazily deserializes each Project from the InputStream
        val projects = Json.decodeToSequence<Project>(input)

        // Processes elements one by one
        for (project in projects) {
            println(project)
        }
    }
}
```

> `.decodeToSequence()` 返回的序列只能遍历一次，
> 因为它依赖于底层输入流。
>
> 如果在序列求值完毕前关闭底层输入流，继续访问序列可能会引发异常。
>
{style="note"}

## 使用 kotlinx-io 和 Okio 序列化 JSON {id=json-serialization-with-kotlinx-io-and-okio}

除了 JVM 流，还可以使用其他 I/O 类型处理 JSON，例如 [`kotlinx-io`](https://github.com/Kotlin/kotlinx-io) 库（目前处于 [Alpha](components-stability.md#stability-levels-explained) 阶段）中的 `kotlinx.io.Sink` 和 `kotlinx.io.Source`，
以及 [Okio](https://square.github.io/okio/) 库中的 `okio.BufferedSink` 和 `okio.BufferedSource`。

使用以下 `Json` 扩展函数，可以直接通过这些 I/O 类型读写 JSON。

* [`.encodeToSink()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json-io/kotlinx.serialization.json.io/encode-to-sink.html) 和 [`.encodeToBufferedSink()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json-okio/kotlinx.serialization.json.okio/encode-to-buffered-sink.html) 分别将 JSON 写入 `kotlinx.io.Sink` 和 `okio.BufferedSink`。
* [`.decodeFromSource()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json-io/kotlinx.serialization.json.io/decode-from-source.html) 和 [`.decodeFromBufferedSource()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json-okio/kotlinx.serialization.json.okio/decode-from-buffered-source.html) 分别从 `kotlinx.io.Source` 和 `okio.BufferedSource` 读取单个 JSON 值。
* [`.decodeSourceToSequence()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json-io/kotlinx.serialization.json.io/decode-source-to-sequence.html) 和 [`.decodeBufferedSourceToSequence()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json-okio/kotlinx.serialization.json.okio/decode-buffered-source-to-sequence.html) 将多个 JSON 值惰性解码为 `Sequence<T>`。

下文将以 `kotlinx-io` 类型为例，演示这些 API 的用法。\
使用 Okio 类型时，调用对应的 `okio.BufferedSink` 和 `okio.BufferedSource` API 即可。

### 添加 kotlinx-io 和 Okio 的依赖项 {id=add-dependencies-for-kotlinx-io-and-okio}

要对 `kotlinx-io` 或 Okio 类型使用上述扩展函数，请添加相应的依赖项。

#### 添加 `kotlinx-io` 的依赖项 {id=add-dependencies-for-kotlinx-io}

<tabs group="build-script">
<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle(.kts)
dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-serialization-json-io:%serializationVersion%")
    implementation("org.jetbrains.kotlinx:kotlinx-io-core:%kotlinxIoVersion%")
}
```

</tab>

<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-serialization-json-io</artifactId>
        <version>%serializationVersion%</version>
    </dependency>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-io-core</artifactId>
        <version>%kotlinxIoVersion%</version>
    </dependency>
</dependencies>
```
</tab>
</tabs>

#### 添加 Okio 的依赖项 {id=add-dependencies-for-okio}

<tabs group="build-script">

<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle(.kts)
dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-serialization-json-okio:%serializationVersion%")
    implementation("com.squareup.okio:okio:%okioVersion%")
}
```

</tab>

<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-serialization-json-okio</artifactId>
        <version>%serializationVersion%</version>
    </dependency>
    <dependency>
        <groupId>com.squareup.okio</groupId>
        <artifactId>okio</artifactId>
        <version>%okioVersion%</version>
    </dependency>
</dependencies>
```

</tab>
</tabs>

### 将 JSON 序列化到 Sink {id=serialize-json-to-sinks}

要将数据序列化为 JSON 并写入 `Sink`，请使用 `.encodeToSink()` 函数。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

// Imports declarations for kotlinx-io types and JSON I/O support
import kotlinx.serialization.json.io.*
import kotlinx.io.*
import kotlinx.io.files.*

@Serializable
data class Project(val name: String, val stars: Int)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val project = Project("kotlinx.serialization", 9000)

    // Creates a Sink for the project.json file
    val path = Path("project.json")
    SystemFileSystem.sink(path).buffered().use { sink: Sink ->

        // Serializes the Project instance directly into a Sink
        Json.encodeToSink(project, sink)
    }
}
```

### 从 Source 反序列化 JSON {id=deserialize-json-from-sources}

要从 `Source` 反序列化 JSON，请使用 `.decodeFromSource()` 函数。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

// Imports declarations for kotlinx-io types and JSON I/O support
import kotlinx.serialization.json.io.*
import kotlinx.io.*
import kotlinx.io.files.*

@Serializable
data class Project(val name: String, val stars: Int)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    // Opens a Source for the project.json file
    val path = Path("project.json")
    SystemFileSystem.source(path).buffered().use { source: Source ->

        // Deserializes a Project instance directly from a Source
        val project = Json.decodeFromSource<Project>(source)

        println(project)
    }
}
```

如果输入包含一个大型 JSON 数组或多个顶层 JSON 对象，
可以使用
`.decodeSourceToSequence()` 函数将 `Source` 转换为惰性解码的 `Sequence<T>`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

// Imports declarations for kotlinx-io types and JSON I/O support
import kotlinx.serialization.json.io.*
import kotlinx.io.*
import kotlinx.io.files.*

@Serializable
data class Project(val name: String, val stars: Int)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    // Opens a Source for the projects.json file containing multiple JSON objects
    val path = Path("projects.json")
    SystemFileSystem.source(path).buffered().use { source: Source ->

        // Lazily deserializes each Project as it is read from the Source
        val projects: Sequence<Project> = Json.decodeSourceToSequence(source)

        for (project in projects) {
            println(project)
        }
    }
}
```

> `.decodeSourceToSequence()` 返回的序列只能遍历一次，
> 因为它依赖于底层的 `Source`。
>
> 如果在序列求值完毕前关闭底层输入源，继续访问序列可能会引发异常。
>
{style="note"}

## 下一步 {id=what-s-next}

* 了解如何[自定义 `Json` 实例](serialization-json-configuration.md)，以满足不同的序列化和反序列化需求。
* 探索 [JSON 元素的高级处理方法](serialization-json-elements.md)，学习如何在解析或序列化之前操作 JSON 数据。
* 了解如何[在序列化和反序列化过程中转换 JSON](serialization-transform-json.md)，以便更精细地控制数据。
