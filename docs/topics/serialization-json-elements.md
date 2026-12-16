[//]: # (title: JSON 元素)

Kotlin 序列化还支持直接操作 JSON 的结构。
在将 JSON 转换为 Kotlin 类型的值或字符串之前，可以使用 [`JsonElement`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-element/) API 直接检查、修改和构建 JSON 结构。

`JsonElement` 有三个直接子类型，分别表示 JSON 的三种核心结构。

* [`JsonPrimitive`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-primitive/) 表示字符串、数字、布尔值和 `null` 等 JSON 原始值。其中，`null` 由 `JsonPrimitive` 的特殊子类 [`JsonNull`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-null/) 表示。
  每个 `JsonPrimitive` 都会保存其值的字符串表示，可通过 [`JsonPrimitive.content`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-primitive/content.html) 属性访问。
* [`JsonArray`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-array/) 表示 JSON 数组，对应 Kotlin 中元素类型为 `JsonElement` 的 [`List`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/)。
* [`JsonObject`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-object/) 表示 JSON 对象，对应 Kotlin 中键类型为 `String`、值类型为 `JsonElement` 的 [`Map`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-map/#kotlin.collections.Map)。

## 将字符串解析为 JSON 元素 {id=parse-strings-to-json-elements}

可以先将字符串解析为 `JsonElement`，处理其 JSON 结构后，再转换为 Kotlin 类型的值或字符串。

使用 [`Json.parseToJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/parse-to-json-element.html) 函数可将输入解析为 JSON 元素树，无需将其解码或反序列化为目标类型的对象。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
fun main() {
    val element = Json.parseToJsonElement("""
        {"name":"kotlinx.serialization","language":"Kotlin"}
    """)
    // JsonElement.toString() gives you a valid JSON string
    println(element)
    // {"name":"kotlinx.serialization","language":"Kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

## 访问 JSON 元素的内容 {id=access-the-contents-of-json-elements}

通过 `JsonElement` API 提供的扩展属性，可以直接访问 JSON 元素的内容。
这些扩展属性会将元素强制转换为指定的子类型。
如果元素的 JSON 结构与预期不符，就会抛出 `IllegalArgumentException`。

可用的扩展属性如下。

* [`jsonPrimitive`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/json-primitive.html) 返回 `JsonPrimitive`。
* [`jsonArray`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/json-array.html) 返回 `JsonArray`。
* [`jsonObject`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/json-object.html) 返回 `JsonObject`。

同样，[`JsonPrimitive`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-primitive/) 也提供了将值解析为 Kotlin 原始类型的扩展属性，例如
[`int`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/int.html)、[`intOrNull`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/int-or-null.html)、[`long`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/long.html) 和 [`longOrNull`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/long-or-null.html)。

下面的示例展示了如何使用这些扩展属性处理结构已知的 JSON 数据。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
fun main() {
    val element = Json.parseToJsonElement("""
        {
            "name": "kotlinx.serialization",
            "forks": [{"votes": 42}, {"votes": 9000}, {}]
        }
    """)
    val sum = element
        // Accesses the forks key from the JsonObject
        .jsonObject["forks"]!!

        // Accesses the value as a JsonArray and sums the votes values from each JsonObject as Int
        .jsonArray.sumOf { it.jsonObject["votes"]?.jsonPrimitive?.int ?: 0 }
    println(sum)
    // 9042
}
//sampleEnd
```
{kotlin-runnable="true"}

如果事先不知道 JSON 结构，可以检查元素类型，分别处理 `JsonElement` 的各个子类型。
例如，可以在辅助函数中使用 `when` 表达式。

```kotlin
fun processElement(element: JsonElement): String = when (element) {
    is JsonObject -> "JsonObject with keys: ${element.keys}"
    is JsonArray -> "JsonArray with ${element.size} elements"
    is JsonPrimitive -> "JsonPrimitive with content: ${element.content}"
}
```

## 创建 JSON 元素 {id=create-json-elements}

可以直接创建 `JsonElement` 各个具体子类型的实例。

要创建 `JsonPrimitive`，请使用 `JsonPrimitive()` 函数。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
fun main() {
    // Creates JsonPrimitive values from different Kotlin primitives
    val number = JsonPrimitive(42)
    val text = JsonPrimitive("kotlinx.serialization")

    println(number)
    // 42
    println(text)
    // "kotlinx.serialization"
}
//sampleEnd
```
{kotlin-runnable="true"}

创建 `JsonArray` 和 `JsonObject` 元素时，可以直接调用构造函数，也可以使用构建器函数。

* 调用 [`JsonArray()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-array/-json-array.html) 从 `List` 创建 `JsonArray`，或使用 [`buildJsonArray()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/build-json-array.html) 构建器函数。
* 调用 [`JsonObject()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-object/-json-object.html) 从 `Map` 创建 `JsonObject`，或使用 [`buildJsonObject()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/build-json-object.html) 构建器函数。

这些构建器函数提供的 DSL 与 [Kotlin 标准库中的集合构建器](constructing-collections.md#create-with-collection-builder-functions)类似，还提供了 JSON 专用的重载和嵌套构建器函数。

以下示例展示了 JSON 构建器 DSL 的主要功能。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
fun main() {
    val element = buildJsonObject {
        // Adds a simple key-value pair to the JsonObject
        put("name", "kotlinx.serialization")
        // Adds a nested JsonObject under the owner key
        putJsonObject("owner") {
            put("name", "kotlin")
        }
        // Adds a JsonArray with multiple JsonObjects
        putJsonArray("forks") {
            // Adds a JsonObject to the JsonArray
            addJsonObject {
                put("votes", 42)
            }
            addJsonObject {
                put("votes", 9000)
            }
        }
    }
    // Prints the resulting JSON string
    println(element)
    // {"name":"kotlinx.serialization","owner":{"name":"kotlin"},"forks":[{"votes":42},{"votes":9000}]}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 编码 JSON 字面量 {id=encode-literal-json-content}

JSON 规范没有限制数字的大小或精度，但使用 `JsonPrimitive()` 函数序列化任意大小的数字时，可能会遇到问题。

例如，使用 [`Double`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-double/) 表示很大的数时，数值可能会被截断，导致精度损失。
在 Kotlin/JVM 上使用 [`BigDecimal`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/java.math.-big-decimal/) 可以保留精度，但如果像下例一样将其字符串表示传给 `JsonPrimitive()`，得到的 JSON 值就是字符串。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import java.math.BigDecimal

//sampleStart
val format = Json { prettyPrint = true }

fun main() {
    val pi = BigDecimal("3.141592653589793238462643383279")

    // Converts the BigDecimal to a Double, causing potential truncation
    val piJsonDouble = JsonPrimitive(pi.toDouble())
    // Converts the BigDecimal to a String, preserving the precision but treating it as a string in JSON
    val piJsonString = JsonPrimitive(pi.toString())

    val piObject = buildJsonObject {
        put("pi_double", piJsonDouble)
        put("pi_string", piJsonString)
    }

    println(format.encodeToString(piObject))
    // "pi_double": 3.141592653589793,
    // "pi_string": "3.141592653589793238462643383279"
}
//sampleEnd
```
{kotlin-runnable="true"}

在此示例中，`pi` 的定义精确到小数点后 30 位，但生成的 JSON 没有保留同等精度的数值。
`Double` 值只保留了小数点后 15 位，而 `String` 值带有引号，因此在 JSON 中是字符串。

要避免这些问题，可以使用 [`JsonUnquotedLiteral()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-unquoted-literal.html) 函数将任意值（例如本例中 `pi` 的字符串表示）编码为不带引号的字面量。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import java.math.BigDecimal

//sampleStart
val format = Json { prettyPrint = true }

fun main() {
    val pi = BigDecimal("3.141592653589793238462643383279")

    // Encodes the raw JSON content using JsonUnquotedLiteral()
    @OptIn(ExperimentalSerializationApi::class)
    val piJsonLiteral = JsonUnquotedLiteral(pi.toString())

    // Converts to Double and String
    val piJsonDouble = JsonPrimitive(pi.toDouble())
    val piJsonString = JsonPrimitive(pi.toString())

    val piObject = buildJsonObject {
        put("pi_literal", piJsonLiteral)
        put("pi_double", piJsonDouble)
        put("pi_string", piJsonString)
    }

    // pi_literal now accurately matches the value defined
    println(format.encodeToString(piObject))
    // "pi_literal": 3.141592653589793238462643383279,
    // "pi_double": 3.141592653589793,
    // "pi_string": "3.141592653589793238462643383279"
}
//sampleEnd
```
{kotlin-runnable="true"}

要将 `pi` 解码回 `BigDecimal`，请提取 `JsonPrimitive` 的字符串内容。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import java.math.BigDecimal

//sampleStart
fun main() {
    val piObjectJson = """
          {
              "pi_literal": 3.141592653589793238462643383279
          }
      """.trimIndent()

    // Decodes the JSON string into a JsonObject
    val piObject: JsonObject = Json.decodeFromString(piObjectJson)

    // Extracts the string content from the JsonPrimitive
    val piJsonLiteral = piObject["pi_literal"]!!.jsonPrimitive.content

    // Converts the string to a BigDecimal
    val pi = BigDecimal(piJsonLiteral)
    // Prints the decoded value of pi, preserving all 30 decimal places
    println(pi)
    // 3.141592653589793238462643383279
}
//sampleEnd
```
{kotlin-runnable="true"}

> 为简化示例，这里直接使用了 `JsonPrimitive`。如需了解更便于复用的做法，请参阅
> [转换 JSON 结构](serialization-transform-json.md)。
>
{style="tip"}

#### JSON 的 null 字面量 {id=json-null-literal}

为避免出现不一致的状态，`JsonUnquotedLiteral()` 函数不允许对字符串 `"null"` 进行编码。
尝试这样做会抛出异常。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@OptIn(ExperimentalSerializationApi::class)
fun main() {
    JsonUnquotedLiteral("null")
    // Exception in thread "main" kotlinx.serialization.json.internal.JsonEncodingException
}
//sampleEnd
```
{kotlin-runnable="true" validate="false"}

要表示 JSON 的 `null` 字面量，请使用 [`JsonNull`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-null/)。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
fun main() {
    val possiblyNull = JsonNull

    println(possiblyNull)
    // null
}
//sampleEnd
```
{kotlin-runnable="true"}

## 解码 JSON 元素 {id=decode-json-elements}

要将 `JsonElement` 类的实例解码为可序列化的对象，请使用
[`Json.decodeFromJsonElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/decode-from-json-element.html) 函数。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Project(val name: String, val language: String)

fun main() {
    val element = buildJsonObject {
        put("name", "kotlinx.serialization")
        put("language", "Kotlin")
    }

    // Decodes the JsonElement into a Project object
    val data = Json.decodeFromJsonElement<Project>(element)
    println(data)
    // Project(name=kotlinx.serialization, language=Kotlin)
}
//sampleEnd
```
{kotlin-runnable="true"}

## 下一步 {id=what-s-next}

* 了解如何[在序列化和反序列化过程中转换 JSON](serialization-transform-json.md)，以便更精细地控制数据。
* 了解如何[序列化类](serialization-customization-options.md)，以及如何修改 `@Serializable` 注解的默认行为。
