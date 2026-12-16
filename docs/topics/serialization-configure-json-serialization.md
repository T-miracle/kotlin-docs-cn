[//]: # (title: JSON 序列化概览)

使用 Kotlin 序列化，可以轻松地在 Kotlin 对象和 JSON 之间进行转换。
完成这项工作的主要工具是 [`Json`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/) 类。它支持灵活配置 JSON 的生成和解析方式。
对于基本任务，可以直接使用默认实例。若有特殊需求，可以自行配置 `Json` 实例。

使用 `Json` 类可以执行以下操作。

* 调用 [`encodeToString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/encode-to-string.html) 函数将 Kotlin 对象序列化为 JSON 字符串。
* 调用 [`decodeFromString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/decode-from-string.html) 函数将 JSON 字符串反序列化为 Kotlin 对象。
* 处理复杂的 JSON 结构时，[直接操作 `JsonElement`](serialization-json-elements.md)，通过 [`encodeToJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/encode-to-json-element.html) 和 [`decodeFromJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/decode-from-json-element.html) 函数进行转换。
* 使用[实验性](components-stability.md#stability-levels-explained)扩展函数[直接通过 I/O 接口进行序列化和反序列化](serialization-json-io-sources.md)，无需创建中间字符串。支持的类型包括 JVM 流、[`kotlinx-io`](https://github.com/Kotlin/kotlinx-io) 和 [Okio](https://square.github.io/okio/) 中的相关类型。

开始前，先从序列化库中导入以下声明。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*
```

下面的简单示例通过默认的 `Json` 实例演示 Kotlin 中的 JSON 序列化过程。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class User(val name: String, val age: Int)

fun main() {
    // Uses the default Json instance
    val json = Json

    // Creates a User object
    val user = User("Alice", 30)

    // Converts the User object to a JSON string
    val jsonString = json.encodeToString(user)
    println(jsonString)
    // {"name":"Alice","age":30}

    // Converts the JSON string back to a User object
    val deserializedUser = json.decodeFromString<User>(jsonString)
    println(deserializedUser)
    // User(name=Alice, age=30)
}
//sampleEnd
```
{kotlin-runnable="true" id="first-json-example"}

除了使用默认配置，还可以根据具体需求[自定义 `Json` 实例](serialization-json-configuration.md)。
例如，以下代码会忽略未知的键。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Project(val name: String)

// Configures a Json instance to ignore unknown keys
val customJson = Json {
    ignoreUnknownKeys = true
}

fun main() {
    val data = customJson.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","language":"Kotlin"}
    """)
    println(data)
    // Project(name=kotlinx.serialization)
}
//sampleEnd
```
{kotlin-runnable="true" id="first-json-instance-example"}

## 下一步 {id=what-s-next}

* 了解如何[自定义 `Json` 实例](serialization-json-configuration.md)，以满足不同的序列化和反序列化需求。
* 探索 [JSON 元素的高级处理方法](serialization-json-elements.md)，学习如何在解析或序列化之前操作 JSON 数据。
* 了解如何[在序列化和反序列化过程中转换 JSON](serialization-transform-json.md)，以便更精细地控制数据。
