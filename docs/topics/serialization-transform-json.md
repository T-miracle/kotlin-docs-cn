[//]: # (title: 转换 JSON 结构)
<primary-label ref="advanced"/>

要控制序列化生成的 JSON 的结构和内容，可以创建[自定义序列化器](serialization-create-and-use-serializers.md#create-custom-serializers)。
如果只需要小幅调整，例如包装值或去掉外层数组，可以使用 [`JsonTransformingSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-transforming-serializer/) 类直接修改 JSON 元素树，无需手动操作 [`Encoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-encoder/)
或 [`Decoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-decoder/)。

> 本页内容基于[创建和使用序列化器](serialization-create-and-use-serializers.md)中介绍的概念。
> 如果你还不熟悉自定义序列化器，建议先阅读该页。
>
{style="note"}

`JsonTransformingSerializer` 是专用于 JSON 的抽象序列化器，实现了 [`KSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-k-serializer/) 接口。
可以重写它提供的 [`transformSerialize()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-transforming-serializer/transform-serialize.html) 和 [`transformDeserialize()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-transforming-serializer/transform-deserialize.html) 函数，在写出 JSON 或将 JSON 反序列化为目标对象之前调整 JSON 元素树。

除了转换 JSON 结构，还可以使用 `JsonContentPolymorphicSerializer` [根据 JSON 内容选择合适的多态子类](#select-the-appropriate-polymorphic-class-based-on-the-json-content)。

## 修改 JSON 结构 {id=modify-json-structure}

通过变换 JSON 元素树，可以调整 JSON 的结构。
以下示例展示了几种常见用法，例如添加或移除外层数组、忽略特定属性。

### 反序列化时将单个对象包装为数组 {id=wrap-a-single-object-in-an-array-during-deserialization}

有些 API 在只有一项数据时返回单个 JSON 对象，有多项数据时返回 JSON 数组。
要将这两种结果都反序列化为 [`List`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/)，可以按以下步骤操作。

1. 创建 `JsonTransformingSerializer` 的子类，并在构造函数中指定序列化器。
   要使用标准转换逻辑，请传入目标类型的默认序列化器。例如，列表可以使用 [`ListSerializer()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.builtins/-list-serializer.html)。
2. 重写 `transformDeserialize()` 函数。

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Project(
    val name: String,
    // Specifies UserListSerializer to handle the serialization of the users property
    @Serializable(with = UserListSerializer::class)
    val users: List<User>
)

@Serializable
data class User(val name: String)

// Creates a serializer that transforms the results of the default List serializer
object UserListSerializer : JsonTransformingSerializer<List<User>>(ListSerializer(User.serializer())) {
    override fun transformDeserialize(element: JsonElement): JsonElement =
        // If the element is not a JsonArray, wraps it into a single-element array
        if (element !is JsonArray) JsonArray(listOf(element)) else element
}

fun main() {
    println(Json.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","users":{"name":"kotlin"}}
    """))
    // Project(name=kotlinx.serialization, users=[User(name=kotlin)])

    println(Json.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","users":[{"name":"kotlin"},{"name":"jetbrains"}]}
    """))
    // Project(name=kotlinx.serialization, users=[User(name=kotlin), User(name=jetbrains)])
}
//sampleEnd
```
{kotlin-runnable="true"}

### 序列化时移除单元素数组的外层包装 {id=unwrap-a-single-element-array-during-serialization}

要在序列化时将仅含一个元素的列表直接转换为单个 JSON 对象，请重写 `transformSerialize()` 函数。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Project(
    val name: String,
    // Specifies UserListSerializer to handle serialization of the users property
    @Serializable(with = UserListSerializer::class)
    val users: List<User>
)

@Serializable
data class User(val name: String)

// Creates a serializer that transforms the results of the default List serializer
object UserListSerializer : JsonTransformingSerializer<List<User>>(ListSerializer(User.serializer())) {

    override fun transformSerialize(element: JsonElement): JsonElement {
        require(element is JsonArray)
        // Unwraps single-element lists into a single JSON object
        return element.singleOrNull() ?: element
    }
}

fun main() {
    val data = Project("kotlinx.serialization", listOf(User("kotlin")))
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","users":{"name":"kotlin"}}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 序列化时省略特定属性 {id=omit-specific-properties-during-serialization}

如果不能[指定默认值](serialization-customization-options.md#set-default-values-for-optional-properties)，但仍想在属性取某个特定值时省略它，可以使用 `JsonTransformingSerializer`。

1. 创建 `JsonTransformingSerializer` 的子类，并在构造函数中指定序列化器。
2. 重写 `transformSerialize()` 函数。

在以下示例中，当 `Project` 类的 `language` 属性值为 `"Kotlin"` 时，序列化结果就会省略该属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(val name: String, val language: String)

// Creates a custom serializer that omits the language property if it's equal to "Kotlin"
object ProjectSerializer : JsonTransformingSerializer<Project>(Project.serializer()) {
    override fun transformSerialize(element: JsonElement): JsonElement =
        // Omits the language property if its value is "Kotlin"
        JsonObject(element.jsonObject.filterNot {
            (k, v) -> k == "language" && v.jsonPrimitive.content == "Kotlin"
        })
}

fun main() {
    val data = Project("kotlinx.serialization", "Kotlin")

    // Uses the default serializer
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","language":"Kotlin"}

    // Applies the custom serializer to omit the language property
    println(Json.encodeToString(ProjectSerializer, data))
    // {"name":"kotlinx.serialization"}
}
//sampleEnd
```
{kotlin-runnable="true"}

> 直接序列化对象时，需要将自定义序列化器显式传给 `encodeToString()`
> 函数，才能应用自定义序列化逻辑。详情请参阅[手动传入序列化器](serialization-create-and-use-serializers.md#pass-a-serializer-manually)。
>
{style="note"}

## 根据 JSON 内容选择合适的多态子类 {id=select-the-appropriate-polymorphic-class-based-on-the-json-content}

在[多态序列化](serialization-polymorphism.md)中，JSON 通常包含一个专用的_类判别器_（class discriminator）属性，用于在反序列化时识别具体子类型。

如果输入的 JSON 不包含类判别器，可以使用 [`JsonContentPolymorphicSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-content-polymorphic-serializer/) 根据 JSON 结构推断类型。
重写此序列化器的 `selectDeserializer()` 函数，就可以根据 JSON 内容选择正确的反序列化器。

在以下示例中，所有值都有一个共同的基类型，该类型包含 `name` 属性。

```kotlin
@Serializable
abstract class Project {
    abstract val name: String
}

@Serializable
data class BasicProject(override val name: String): Project()

@Serializable
data class OwnedProject(override val name: String, val owner: String) : Project()
```

> 在此示例中，序列化器根据 JSON 内容选择子类型，因此不必使用 `sealed` 类来定义类型层次结构。
>
{style="note"}

要区分 `BasicProject` 和 `OwnedProject`，请重写 `selectDeserializer()` 函数。
在该函数中，可以检查 JSON 对象是否包含 `owner` 键，并返回相应的序列化器。

```kotlin
// Creates a custom serializer that selects deserializer based on the presence of "owner"
object ProjectSerializer : JsonContentPolymorphicSerializer<Project>(Project::class) {
    override fun selectDeserializer(element: JsonElement) = when {
        // Selects the OwnedProject serializer if the JSON object contains an "owner" key
        "owner" in element.jsonObject -> OwnedProject.serializer()
        else -> BasicProject.serializer()
    }
}
```

使用此序列化器序列化数据时，Kotlin 序列化会选用值的实际运行时类型对应的序列化器。
它可以是[在 `SerializersModule` 中指定](serialization-polymorphism.md#serialize-closed-polymorphic-classes)的序列化器，也可以是默认序列化器。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*


@Serializable
abstract class Project {
    abstract val name: String
}

@Serializable
data class BasicProject(override val name: String): Project()

@Serializable
data class OwnedProject(override val name: String, val owner: String) : Project()

// Creates a custom serializer that selects deserializer based on the presence of "owner"
object ProjectSerializer : JsonContentPolymorphicSerializer<Project>(Project::class) {
    override fun selectDeserializer(element: JsonElement) = when {
        // Selects the OwnedProject serializer if the JSON object contains an "owner" key
        "owner" in element.jsonObject -> OwnedProject.serializer()
        else -> BasicProject.serializer()
    }
}

//sampleStart
fun main() {
    val data = listOf(
        OwnedProject("kotlinx.serialization", "kotlin"),
        BasicProject("example")
    )
    // No class discriminator in the JSON output
    val string = Json.encodeToString(ListSerializer(ProjectSerializer), data)

    println(string)
    // [{"name":"kotlinx.serialization","owner":"kotlin"},{"name":"example"}]

    println(Json.decodeFromString(ListSerializer(ProjectSerializer), string))
    // [OwnedProject(name=kotlinx.serialization, owner=kotlin), BasicProject(name=example)]
}
//sampleEnd
```
{kotlin-runnable="true"}

## 为默认序列化器添加自定义行为 {id=add-custom-behavior-to-the-default-serializer}
<primary-label ref="experimental-opt-in"/>

可以将部分工作委托给 Kotlin 序列化生成的默认序列化器，在此基础上添加自定义行为。

为可序列化的类添加[实验性](components-stability.md#stability-levels-explained)注解 [`@KeepGeneratedSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-keep-generated-serializer/)，然后在自定义的 `JsonTransformingSerializer` 中，将自动生成的 `generatedSerializer()` 函数返回的序列化器用作基础序列化器。

以下示例在反序列化时调整 JSON 结构，将多个输入属性合并为目标类所需的单个 `name` 属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@OptIn(ExperimentalSerializationApi::class)
@KeepGeneratedSerializer
@Serializable(with = UserNameSerializer::class)
// Defines a type with a name property
data class User(val name: String)

// Adds custom logic to the default serializer to combine input properties during deserialization
object UserNameSerializer : JsonTransformingSerializer<User>(User.generatedSerializer()) {
    override fun transformDeserialize(element: JsonElement): JsonElement {
        val jsonObject = element.jsonObject
        val first = jsonObject["firstName"]?.jsonPrimitive?.content
        val last = jsonObject["lastName"]?.jsonPrimitive?.content

        // Combines input properties into the name property
        // if the input doesn't match the expected structure
        return if (first != null && last != null) {
            JsonObject(mapOf("name" to JsonPrimitive("$first $last")))
        } else {
            jsonObject
        }
    }
}

fun main() {
    // Deserializes JSON where the name property is split across multiple input properties
   val fromExternalData = Json.decodeFromString<User>(
        """{"firstName":"John","lastName":"Smith"}"""
    )
    println(fromExternalData)
    // User(name=John Smith)

    // Deserializes JSON where the name property matches the expected structure
    val fromInternalData = Json.decodeFromString<User>(
        """{"name":"John Smith"}"""
    )
    println(fromInternalData)
    // User(name=John Smith)
}
//sampleEnd
```
{kotlin-runnable="true"}

## 为 JSON 实现自定义序列化逻辑 {id=implement-custom-serialization-logic-in-json}
<primary-label ref="experimental-general"/>

如果 `JsonTransformingSerializer` 或
`JsonContentPolymorphicSerializer` 提供的转换函数无法满足需求，可以自行实现
[`KSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-k-serializer/) 接口，定义自有的序列化逻辑。

直接重写
`serialize()` 和 `deserialize()` 函数，即可完全控制值的序列化和反序列化方式。

在为 JSON 实现自定义序列化逻辑时，可以将 `Encoder` 强制转换为
[`JsonEncoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-encoder/)，将 `Decoder` 强制转换为 [`JsonDecoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-decoder/)，以便调用 JSON 专用函数。
使用 [`decodeJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-decoder/decode-json-element.html) 可从解码器读出当前 JSON 元素。写入时，可以先调用 [`encodeToJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/encode-to-json-element.html) 将值转换为 JSON 元素，
再调用编码器的 `encodeJsonElement()` 写入该元素。

`JsonDecoder` 和 `JsonEncoder` 都提供 `json` 属性。通过它可以访问控制编解码行为的当前 `Json` 实例。
借助该实例，可以调用 [`encodeToJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/encode-to-json-element.html) 和 [`decodeFromJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/decode-from-json-element.html)，
在 [`JsonElement`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-element/) 实例和 Kotlin 对象之间进行转换。

使用这些 API，可以将转换分成两个阶段。

* 解码时，先将输入解码为 `JsonElement`，再将该元素转换为 Kotlin 值。
* 编码时，先将 Kotlin 值转换为 `JsonElement`，再用编码器对该元素进行编码。

下面的自定义 `KSerializer` 示例完全控制了 `Response` 类型的值在 JSON 中的编解码方式。
此序列化器将 `Ok` 响应直接编码为 JSON 值，将 `Error` 响应编码为包含错误消息的 JSON 对象。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*

// Defines a sealed class for API responses
@Serializable(with = ResponseSerializer::class)
sealed class Response<out T> {
    data class Ok<out T>(val data: T) : Response<T>()
    data class Error(val message: String) : Response<Nothing>()
}

// Implements custom serialization logic for Response
class ResponseSerializer<T>(
    private val dataSerializer: KSerializer<T>
) : KSerializer<Response<T>> {
    override val descriptor: SerialDescriptor = buildClassSerialDescriptor("Response") {
        element("Ok", dataSerializer.descriptor)
        element("Error", buildClassSerialDescriptor("Error") {
            element<String>("message")
        })
    }
    // Deserializes a Response value from JSON
    override fun deserialize(decoder: Decoder): Response<T> {
        // Ensures that the decoder is a JsonDecoder
        require(decoder is JsonDecoder)

        // Decodes the input into a JsonElement
        val element = decoder.decodeJsonElement()

        // Converts the JsonElement into the corresponding Response value
        return if (element is JsonObject && "error" in element) {
            Response.Error(element["error"]!!.jsonPrimitive.content)
        } else {
            Response.Ok(
                decoder.json.decodeFromJsonElement(dataSerializer, element)
            )
        }
    }

    // Serializes a Response value to JSON
    override fun serialize(encoder: Encoder, value: Response<T>) {
        // Ensures that the encoder is a JsonEncoder
        require(encoder is JsonEncoder)

        // Converts the Response value into a JsonElement
        val element = when (value) {
            is Response.Ok ->
                encoder.json.encodeToJsonElement(dataSerializer, value.data)
            is Response.Error ->
                buildJsonObject { put("error", value.message) }
        }

        // Encodes the JsonElement using the encoder
        encoder.encodeJsonElement(element)
    }
}

@Serializable
data class Project(val name: String)

fun main() {
    val responses = listOf(
        Response.Ok(Project("kotlinx.serialization")),
        Response.Error("Not found")
    )

    val json = Json.encodeToString(responses)
    println(json)
    // [{"name":"kotlinx.serialization"},{"error":"Not found"}]

    println(Json.decodeFromString<List<Response<Project>>>(json))
    // [Ok(data=Project(name=kotlinx.serialization)), Error(message=Not found)]
}
```
{kotlin-runnable="true"}

### 保留未知的 JSON 属性 {id=preserve-unknown-json-attributes}

自定义 JSON 专用序列化器的一个常见用途是保留输入中存在、但可序列化类中未定义的 JSON 属性。
这些属性默认不会保存到对象中。启用 `ignoreUnknownKeys` 后，解码器会直接跳过它们。

如果需要保留这些属性，可以实现一个自定义 JSON 序列化器，在反序列化时将目标类中未定义的所有属性收集到专用的 [`JsonObject`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-object/) 字段中。
这样就能把这些属性保存在可序列化类的实例中，同时维持原有的 JSON 结构。

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*

//sampleStart
data class UnknownProject(val name: String, val details: JsonObject)

object UnknownProjectSerializer : KSerializer<UnknownProject> {
    override val descriptor: SerialDescriptor = buildClassSerialDescriptor("UnknownProject") {
        element<String>("name")
        element<JsonElement>("details")
    }

    override fun deserialize(decoder: Decoder): UnknownProject {
        // Ensures the decoder is JSON-specific
        val jsonInput = decoder as? JsonDecoder ?: error("Can be deserialized only by JSON")

        // Reads the entire content as JSON
        val json = jsonInput.decodeJsonElement().jsonObject

        // Extracts and removes the name property
        val name = json.getValue("name").jsonPrimitive.content
        val details = json.toMutableMap()
        details.remove("name")
        return UnknownProject(name, JsonObject(details))
    }

    override fun serialize(encoder: Encoder, value: UnknownProject) {
        error("Serialization is not supported")
    }
}

fun main() {
    // Deserializes JSON with properties not defined in the serializable class into UnknownProject
    println(Json.decodeFromString(UnknownProjectSerializer, """{"type":"unknown","name":"example","maintainer":"Unknown","license":"Apache 2.0"}"""))
    // UnknownProject(name=example, details={"type":"unknown","maintainer":"Unknown","license":"Apache 2.0"})

}
//sampleEnd
```
{kotlin-runnable="true"}

在此示例中，保留下来的 JSON 属性与可序列化类中定义的属性一样，仍位于输入 JSON 对象的同一层级。

## 下一步 {id=what-s-next}

* 了解如何[序列化多态类](serialization-polymorphism.md)，处理同一类型层次结构中的不同类型的对象。
* 阅读[自定义序列化格式](serialization-custom-formats.md)，学习如何创建自己的格式。
* 探索 [CBOR](serialization-cbor.md) 和 [ProtoBuf](serialization-protobuf.md) 等其他序列化格式。
