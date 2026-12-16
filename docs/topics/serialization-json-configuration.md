[//]: # (title: 自定义 Json 实例)

默认的 [`Json`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/-default/) 实例严格遵循 JSON 规范和 Kotlin 类中的声明。

如果需要更灵活的 JSON 功能或类型转换，可以使用 [`Json()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json.html) 构建器函数创建自定义 `Json` 实例。

```kotlin
// Creates a Json instance based on the default configuration, allowing special floating-point values
val customJson = Json {
    allowSpecialFloatingPointValues = true
}

// Use the customJson instance with the same syntax as the default one to encode a string
val jsonString = customJson.encodeToString(Data(Double.NaN))
println(jsonString)
```

以这种方式创建的 `Json` 实例不可变且线程安全，因此可以放心地保存在顶层属性中，以便重复使用。

> 重用自定义 `Json` 实例有助于提高性能，因为实例可以缓存各个类的相关信息。
>
{style="tip"}

也可以基于现有的 `Json` 实例创建新实例，用相同的构建器语法修改其设置。

```kotlin
// Creates a new instance based on an existing Json
val lenientJson = Json(customJson) {
    isLenient = true
    prettyPrint = true
}
```

## 自定义 JSON 结构 {id=customize-json-structure}

可以自定义 `Json` 实例在编码和解码过程中组织数据的方式，
控制输出包含哪些值，以及如何表示特定类型的值。

### 编码默认值 {id=encode-default-values}

JSON 编码器默认省略值等于默认值的属性，因为解码时会自动为缺失的属性填入默认值。
这对默认值为 null 的可空属性尤其有用，可以避免写入不必要的 `null` 值。
详情请参阅[控制默认值的序列化](serialization-customization-options.md#manage-the-serialization-of-default-properties-with-encodedefault)一节。

要改变这一默认行为，请将 `Json` 实例的 [`encodeDefaults`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/encode-defaults.html) 属性设为 `true`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Configures a Json instance to encode default values
val format = Json { encodeDefaults = true }

@Serializable
class Project(
    val name: String,
    val language: String = "Kotlin",
    val website: String? = null
)

fun main() {
    val data = Project("kotlinx.serialization")

    // Encodes all the property values, including the default ones
    println(format.encodeToString(data))
    // {"name":"kotlinx.serialization","language":"Kotlin","website":null}
}
//sampleEnd
```
{kotlin-runnable="true" id="encode-default-values-example"}

### 省略显式的 null 值 {id=omit-explicit-nulls}

默认情况下，除因等于默认值而被省略的属性外，值为 `null` 的属性会显式写入 JSON。
要省略 `null` 值，请将 `Json` 实例的 [`explicitNulls`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/explicit-nulls.html) 属性设为 `false`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Configures a Json instance to omit null values during serialization
val format = Json { explicitNulls = false }

@Serializable
data class Project(
    val name: String,
    val language: String,
    val version: String? = "1.2.2",
    val website: String?,
    val description: String? = null
)

fun main() {
    val data = Project("kotlinx.serialization", "Kotlin", null, null, null)
    val json = format.encodeToString(data)

    // Omits version, website, and description properties from the JSON output
    println(json)
    // {"name":"kotlinx.serialization","language":"Kotlin"}

    // Treats missing nullable properties without defaults as null
    // Fills properties that have defaults with their default values
    println(format.decodeFromString<Project>(json))
    // Project(name=kotlinx.serialization, language=Kotlin, version=1.2.2, website=null, description=null)
}
//sampleEnd
```
{kotlin-runnable="true" id="omit-nulls-example"}

当 `explicitNulls` 为 `false` 时，编码后再解码可能无法还原原值。
在此示例中，`version` 属性在编码前为 `null`，解码后却变成了 `1.2.2`。

> 可以使用 [`coerceInputValues`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/coerce-input-values.html) 属性配置解码器，将某些无效输入值视为对应的属性缺失。
> 详情请参阅[强制转换输入值](#coerce-input-values)一节。
>
{style="tip"}

### 允许结构化映射键 {id=allow-structured-map-keys}

JSON 对象的键必须是字符串，默认只能表示原始类型或枚举类型的键，因此 JSON 不直接支持带有结构化键的映射。
要序列化和反序列化以用户定义的类实例为键的映射，请使用 [`allowStructuredMapKeys`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/allow-structured-map-keys.html) 属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Configures a Json instance to encode maps with structured keys
val format = Json { allowStructuredMapKeys = true }

@Serializable
data class Project(val name: String)

fun main() {
    val map = mapOf(
        Project("kotlinx.serialization") to "Serialization",
        Project("kotlinx.coroutines") to "Coroutines"
    )
    // Serializes the map with structured keys as a JSON array:
    // [key1, value1, key2, value2,...]
    println(format.encodeToString(map))
    // [{"name":"kotlinx.serialization"},"Serialization",{"name":"kotlinx.coroutines"},"Coroutines"]
}
//sampleEnd
```
{kotlin-runnable="true" id="allow-structured-map-keys-example"}

### 允许特殊浮点值 {id=allow-special-floating-point-values}

默认情况下，JSON 不支持 [`Double.NaN`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-double/-na-n.html)
和正负无穷大等特殊浮点值，因为 [JSON 规范](https://datatracker.ietf.org/doc/html/rfc8259#section-6)禁止使用这些值。

要允许对它们进行编码和解码，请将 `Json` 实例的 [`allowSpecialFloatingPointValues`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/allow-special-floating-point-values.html) 属性设为 `true`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Configures a Json instance to allow special floating-point values
val format = Json { allowSpecialFloatingPointValues = true }

@Serializable
class Data(
    val value: Double
)

fun main() {
    val data = Data(Double.NaN)
    // Produces a non-standard JSON output used for representing special floating-point values
    println(format.encodeToString(data))
    // {"value":NaN}
}
//sampleEnd
```
{kotlin-runnable="true" id="allow-special-float-point-example"}

### 为多态类型指定类判别器 {id=specify-class-discriminator-for-polymorphism}

处理[多态数据](serialization-polymorphism.md)时，可以用
[`classDiscriminator`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/class-discriminator.html) 属性指定一个键名，用来标识被序列化的多态对象的类型。
再结合[通过 `@SerialName` 注解显式定义的序列化名称](serialization-customization-options.md#customize-serial-names)，
就可以完全控制生成的 JSON 结构。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Configures a Json instance to use a custom class discriminator
val format = Json { classDiscriminator = "#class" }

@Serializable
sealed class Project {
    abstract val name: String
}

// Specifies a custom serial name for the OwnedProject class
@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project()

// Specifies a custom serial name for the SimpleProject class
@Serializable
@SerialName("simple")
class SimpleProject(override val name: String) : Project()

fun main() {
    val simpleProject: Project = SimpleProject("kotlinx.serialization")
    val ownedProject: Project = OwnedProject("kotlinx.coroutines", "kotlin")

    // Serializes SimpleProject with #class: "simple"
    println(format.encodeToString(simpleProject))
    // {"#class":"simple","name":"kotlinx.serialization"}

    // Serializes OwnedProject with #class: "owned"
    println(format.encodeToString(ownedProject))
    // {"#class":"owned","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true" id="class-discriminator-example"}


`Json` 实例的 `classDiscriminator` 属性为所有多态类型统一指定一个判别器键名。如果需要更灵活的配置，可以使用[实验性](components-stability.md#stability-levels-explained)注解 [`@JsonClassDiscriminator`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-class-discriminator/)。
它允许直接在基类上定义自定义判别器，所有子类都会自动继承该判别器。

> 如需了解可继承的序列化注解，请参阅 [`@InheritableSerialInfo`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-inheritable-serial-info/)。
>
{style="tip"}

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// The @JsonClassDiscriminator annotation is inheritable, so all subclasses of Base will have the same discriminator
@Serializable
@OptIn(ExperimentalSerializationApi::class)
@JsonClassDiscriminator("message_type")
sealed class Base

// Inherits the discriminator from Base
@Serializable
sealed class ErrorClass: Base()

// Defines a class that combines a message and an optional error
@Serializable
data class Message(val message: Base, val error: ErrorClass?)

@Serializable
@SerialName("my.app.BaseMessage")
data class BaseMessage(val message: String) : Base()

@Serializable
@SerialName("my.app.GenericError")
data class GenericError(@SerialName("error_code") val errorCode: Int) : ErrorClass()

val format = Json { classDiscriminator = "#class" }

fun main() {
    val data = Message(BaseMessage("not found"), GenericError(404))
    // Uses the discriminator from Base for all subclasses
    println(format.encodeToString(data))
    // {"message":{"message_type":"my.app.BaseMessage","message":"not found"},"error":{"message_type":"my.app.GenericError","error_code":404}}
}
//sampleEnd
```
{kotlin-runnable="true" id="jsonclass-discriminator-example"}

> 不能为同一个密封基类的不同子类分别指定不同的类判别器。
> 只有当各个类型层次结构没有共同子类时，才能分别定义各自的判别器。
>
> 如果两处都指定了判别器，`@JsonClassDiscriminator` 的优先级高于 `Json` 实例中的配置。
>
{style="note"}

### 设置类判别器的输出模式 {id=set-class-discriminator-output-mode}

使用 [`JsonBuilder.classDiscriminatorMode`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/class-discriminator-mode.html) 属性可以控制如何在 JSON 输出中添加类判别器。
默认情况下，[只为多态类型添加判别器](#specify-class-discriminator-for-polymorphism)。这在处理[多态类层次结构](serialization-polymorphism.md)时很有用。

要调整这一行为，请将该属性设置为以下 [`ClassDiscriminatorMode`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-class-discriminator-mode/) 值之一。

* [`POLYMORPHIC`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-class-discriminator-mode/-p-o-l-y-m-o-r-p-h-i-c/) 是默认值，仅为多态类型添加类判别器。
* [`ALL_JSON_OBJECTS`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-class-discriminator-mode/-a-l-l_-j-s-o-n_-o-b-j-e-c-t-s/) 会尽可能为所有 JSON 对象添加类判别器。
* [`NONE`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-class-discriminator-mode/-n-o-n-e/) 完全省略类判别器。

以下示例将类判别器的输出模式设置为 `ClassDiscriminatorMode` 中的 `NONE`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Configures a Json instance to omit the class discriminator from the output
val format = Json { classDiscriminatorMode = ClassDiscriminatorMode.NONE }

@Serializable
sealed class Project {
    abstract val name: String
}

@Serializable
class OwnedProject(override val name: String, val owner: String) : Project()

fun main() {
    val data: Project = OwnedProject("kotlinx.coroutines", "kotlin")
    // Serializes without a discriminator
    println(format.encodeToString(data))
    // {"name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true" id="set-classdiscriminatormode-example"}

> 如果没有判别器，基类的序列化器就无法将输出反序列化为相应的具体类型。
>
{style="note"}

### 格式化输出 {id=pretty-printing}

默认情况下，`Json` 会以紧凑的单行形式输出数据。

启用格式化输出后，JSON 文本中会添加缩进和换行，便于阅读。
要启用此功能，请将 `Json` 实例的 [`prettyPrint`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/pretty-print.html) 属性设为 `true`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Creates a custom Json format
val format = Json { prettyPrint = true }

@Serializable
data class Project(val name: String, val language: String)

fun main() {
    val data = Project("kotlinx.serialization", "Kotlin")

    // Prints the JSON output with line breaks and indentations
    println(format.encodeToString(data))
}
//sampleEnd
```
{kotlin-runnable="true" id="pretty-printing-example"}

示例的输出结果如下。

```text
{
    "name": "kotlinx.serialization",
    "language": "Kotlin"
}
```

> 可以使用 [`prettyPrintIndent`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/pretty-print-indent.html) 选项自定义格式化输出时使用的缩进。
>
> 例如，可以使用允许的任意空白字符（如 `\t` 或 `\n`）替换默认的四个空格。
>
{style="tip"}

## 自定义 JSON 反序列化 {id=customize-json-deserialization}

Kotlin 的 `Json` 解析器提供了多项设置，可用于自定义 JSON 数据的解析和反序列化过程。

### 忽略未知键 {id=ignore-unknown-keys}

使用来自第三方服务或其他动态来源的 JSON 数据时，JSON 对象中可能会逐渐增加新的属性。

默认情况下，反序列化时遇到未知键（即 JSON 输入中无法识别的属性名）会报错。
要避免这种情况，请将 `Json` 实例的 [`ignoreUnknownKeys`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/ignore-unknown-keys.html) 属性
设为 `true`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Creates a Json instance to ignore unknown keys
val format = Json { ignoreUnknownKeys = true }

@Serializable
data class Project(val name: String)

fun main() {
    val data = format.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","language":"Kotlin"}
    """)
    // The language key is ignored because it's not in the Project class
    println(data)
    // Project(name=kotlinx.serialization)
}
//sampleEnd
```
{kotlin-runnable="true" id="ignore-unknown-keys-example"}

#### 忽略特定类的未知键 {id=ignore-unknown-keys-for-specific-classes}
<primary-label ref="experimental-opt-in"/>

如果不想[为所有类启用 `ignoreUnknownKeys`](#ignore-unknown-keys)，
可以使用 `@JsonIgnoreUnknownKeys` 注解，仅对特定类忽略未知键。
这样，默认情况下仍会严格执行反序列化检查，只在必要时放宽限制。

`@JsonIgnoreUnknownKeys` 是[实验性](components-stability.md#stability-levels-explained)注解。
要选择启用此功能，请使用 `@OptIn(ExperimentalSerializationApi::class)` 注解或编译器选项 `-opt-in=kotlinx.serialization.ExperimentalSerializationApi`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@OptIn(ExperimentalSerializationApi::class)
@Serializable
// Unknown properties in Outer are ignored during deserialization
@JsonIgnoreUnknownKeys
data class Outer(val a: Int, val inner: Inner)

@Serializable
data class Inner(val x: String)

fun main() {
    val outer = Json.decodeFromString<Outer>(
        """{"a":1,"inner":{"x":"value"},"unknownKey":42}"""
    )
    println(outer)
    // Outer(a=1, inner=Inner(x=value))

    // Throws an exception
    // unknownKey inside inner is NOT ignored because Inner is not annotated
    println(
        Json.decodeFromString<Outer>(
            """{"a":1,"inner":{"x":"value","unknownKey":"unexpected"}}"""
        )
    )
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.2" validate="false" id="ignore-specific-unknown-keys-example"}

在此示例中，`Inner` 没有标注 `@JsonIgnoreUnknownKeys`，所以反序列化时遇到未知键会抛出 `SerializationException`。

### 强制转换输入值 {id=coerce-input-values}

来自第三方服务或其他动态来源的 JSON 数据，其格式可能会发生变化。
如果实际值与预期类型不匹配，解码时就可能抛出异常。

默认的 `Json` 实现会[严格检查输入类型](serialization-customization-options.md#the-serializable-annotation)。
要放宽这一限制，请将 `Json` 实例的 [`coerceInputValues`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/coerce-input-values.html) 属性设为 `true`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
val format = Json { coerceInputValues = true }

@Serializable
data class Project(val name: String, val language: String = "Kotlin")

fun main() {
    val data = format.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","language":null}
    """)

    // Coerces the invalid null value for language to its default value
    println(data)
    // Project(name=kotlinx.serialization, language=Kotlin)
}
//sampleEnd
```
{kotlin-runnable="true"}

`coerceInputValues` 属性只影响解码。它会将某些无效输入值视为对应的属性缺失。
目前适用于以下两种情况。

* 为非空类型提供了 `null` 值。
* 为枚举类型提供了未知值。

> 未来版本可能会扩大适用范围，让启用了此属性的 `Json` 实例能够接受更多种类的输入，
> 将无效值替换为默认值或 `null`。
>
{style="note"}

如果属性值缺失且属性有默认值，解码器就会使用该默认值。

对于枚举类型，只有同时满足下列条件时，才会用 `null` 代替缺失的值。

* 未定义默认值。
* [`explicitNulls`](#omit-explicit-nulls) 属性为 `false`。
* 属性可为空。

可以结合使用 `coerceInputValues` 和 `explicitNulls` 属性来处理无效的枚举值。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
enum class Color { BLACK, WHITE }

@Serializable
data class Brush(val foreground: Color = Color.BLACK, val background: Color?)

val json = Json {
  coerceInputValues = true
  explicitNulls = false
}

fun main() {

    // Coerces the unknown foreground value to its default and background to null
    val brush = json.decodeFromString<Brush>("""{"foreground":"pink", "background":"purple"}""")
    println(brush)
    // Brush(foreground=BLACK, background=null)
}
//sampleEnd
```
{kotlin-runnable="true" id="coerce-input-values-example"}

### 允许尾随逗号 {id=allow-trailing-commas}

要允许 JSON 输入中出现尾随逗号，请将 [`allowTrailingComma`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/allow-trailing-comma.html) 属性设为 `true`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Allows trailing commas in JSON objects and arrays
val format = Json { allowTrailingComma = true }

fun main() {
    val numbers = format.decodeFromString<List<Int>>(
        """
            [1, 2, 3,]
        """
    )
    println(numbers)
    // [1, 2, 3]
}
//sampleEnd
```
{kotlin-runnable="true" id="allow-trailing-commas-example"}

### 允许 JSON 注释 {id=allow-comments-in-json}

使用 [`allowComments`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/allow-comments.html) 属性可以允许 JSON 输入包含注释。
启用此属性后，解析器接受以下形式的注释。

* 以 `//` 开头，到换行符 `\n` 结束的行注释
* `/* */` 块注释

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Allows comments in JSON input
val format = Json { allowComments = true }

fun main() {
    val numbers = format.decodeFromString<List<Int>>(
        """
            [
                // first element
                1,
                /* second element */
                2
            ]
        """
    )
    println(numbers)
    // [1, 2]
}
//sampleEnd
```
{kotlin-runnable="true" id="allow-comments-example"}

### 宽松解析 {id=lenient-parsing}

默认情况下，`Json` 解析器严格遵循 [RFC-8259](https://www.ietf.org/rfc/rfc8259.txt) 规范中的 JSON 规则，
要求键和字符串字面量都用引号括起来。

要放宽这些限制，请将 `Json` 实例的 [`isLenient`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/is-lenient.html) 属性设为 `true`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
val format = Json { isLenient = true }

enum class Status { SUPPORTED }

@Serializable
data class Project(val name: String, val status: Status, val votes: Int)

fun main() {
    // Decodes a JSON string with lenient parsing
    // Lenient parsing allows unquoted keys, string, and enum values
    val data = format.decodeFromString<Project>("""
        {
            name   : kotlinx.serialization,
            status : SUPPORTED,
            votes  : "9000"
        }
    """)
    println(data)
    // Project(name=kotlinx.serialization, status=SUPPORTED, votes=9000)
}
//sampleEnd
```
{kotlin-runnable="true" id="lenient-parsing-example"}

## 自定义 JSON 与 Kotlin 之间的名称映射 {id=customize-name-mapping-between-json-and-kotlin}

某些 JSON 数据可能不完全符合 Kotlin 的命名约定或预期格式。
Kotlin 序列化提供了多种工具来处理命名差异，
让同一属性可以接受多个 JSON 名称，并在序列化数据中采用一致的命名策略。

### 为同一个 Kotlin 属性接受多个 JSON 属性名 {id=accept-alternative-json-property-names-for-a-single-kotlin-property}

当不同版本的模式使用不同的 JSON 属性名时，
可以[使用 `@SerialName` 注解重命名 JSON 属性](serialization-customization-options.md#customize-serial-names)。

不过，这样就无法解码仍使用旧属性名的数据。
要让同一个属性接受其他 JSON 名称，请使用 [`@JsonNames`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-names/) 注解。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
// Maps both name and title JSON properties to the name property
data class Project(@JsonNames("title") val name: String)

fun main() {
    val project = Json.decodeFromString<Project>("""{"name":"kotlinx.serialization"}""")
    println(project)
    // Project(name=kotlinx.serialization)

    val oldProject = Json.decodeFromString<Project>("""{"title":"kotlinx.coroutines"}""")
    // Both name and title Json properties correspond to name property
    println(oldProject)
    // Project(name=kotlinx.coroutines)
}
//sampleEnd
```
{kotlin-runnable="true" id="accept-alternative-json-property-example"}

> [`useAlternativeNames`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/use-alternative-names.html) 是 [`JsonBuilder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/) 中控制是否启用 `@JsonNames` 注解的属性。
> 它默认为 `true`，允许 `Json` 在解码时识别同一属性的多个名称。
>
> 如果没有使用 `@JsonNames`，可以将此属性设为 `false` 来提高性能，
> 尤其是在使用 `ignoreUnknownKeys` 跳过大量未知属性时。
>
{style="note"}

### 解码枚举时忽略大小写 {id=decode-enums-in-a-case-insensitive-manner}

[Kotlin 命名约定](coding-conventions.md#property-names)建议枚举值的名称
采用全大写形式并用下划线分隔单词，或采用大驼峰命名法。
默认情况下，`Json` 在解码时会精确匹配 Kotlin 枚举常量的名称。

不过，外部 JSON 数据可能使用全小写或大小写混合的名称。
可以通过 [`JsonBuilder.decodeEnumsCaseInsensitive`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/decode-enums-case-insensitive.html) 属性配置 `Json` 实例，使其在解码枚举值时忽略大小写。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Configures a Json instance to decode enum values in a case-insensitive way
val format = Json { decodeEnumsCaseInsensitive = true }

enum class Cases { VALUE_A, @JsonNames("Alternative") VALUE_B }

@Serializable
data class CasesList(val cases: List<Cases>)

fun main() {
    // Decodes enum values regardless of their case, including alternative names
    println(format.decodeFromString<CasesList>("""{"cases":["value_A", "alternative"]}"""))
    // CasesList(cases=[VALUE_A, VALUE_B])
}
//sampleEnd
```
{kotlin-runnable="true" id="decode-enums-caseinsensitive-example"}

> 此属性对[序列化名称](serialization-customization-options.md#customize-serial-names)和通过 `@JsonNames` 注解指定的[别名](#accept-alternative-json-property-names-for-a-single-kotlin-property)均有效，
> 两者在解码时都可以忽略大小写。此属性不影响编码。
>
{style="note"}

### 应用全局命名策略 {id=apply-a-global-naming-strategy}

如果 JSON 输入中的属性名与 Kotlin 中的不同，可以用 [`@SerialName`](serialization-customization-options.md#customize-serial-names) 注解为每个属性显式指定名称。
不过，从其他框架或旧代码库迁移时，可能需要以相同的方式转换所有序列化名称。

这时，可以通过 [JsonBuilder.namingStrategy](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/naming-strategy.html) 属性为 `Json` 实例指定全局命名策略。
Kotlin 序列化提供了一些内置策略，例如 [JsonNamingStrategy.SnakeCase](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-naming-strategy/-builtins/-snake-case.html)。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Project(val projectName: String, val projectOwner: String)

// Configures a Json instance to apply SnakeCase naming strategy
val format = Json { namingStrategy = JsonNamingStrategy.SnakeCase }

fun main() {
    val project = format.decodeFromString<Project>("""{"project_name":"kotlinx.coroutines", "project_owner":"Kotlin"}""")
    // Serializes and deserializes as if all serial names are transformed from camel case to snake case
    println(format.encodeToString(project.copy(projectName = "kotlinx.serialization")))
    // {"project_name":"kotlinx.serialization","project_owner":"Kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true" id="global-naming-strategy-example"}

使用 [`JsonNamingStrategy`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-naming-strategy/) 设置全局命名策略时，请注意以下几点。

* _转换适用于所有属性_，无论序列化名称是从属性名推导得出，还是通过 [`@SerialName`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serial-name/) 注解显式指定。
  无法通过指定序列化名称来让某个属性免于转换。
  如果希望解码时仍能识别某些未经转换的名称，请用 `@JsonNames` 注解指定这些别名。
* 如果转换后的名称与其他属性转换后的名称或 `@JsonNames` 注解指定的别名冲突，
  反序列化就会失败并抛出异常。
* 全局命名策略会隐式生效。
  因此，仅凭类定义很难确定序列化后的名称。
  这可能会给 IDE 中的**查找用法**和**重命名**操作，以及使用 `grep` 等工具进行全文搜索带来困难，增加出错风险和维护成本。

在应用程序中采用全局命名策略之前，请仔细权衡这些利弊。

## 下一步 {id=what-s-next}

* 探索 [JSON 元素的高级处理方法](serialization-json-elements.md)，学习如何在解析或序列化之前操作 JSON 数据。
* 了解如何[在序列化和反序列化过程中转换 JSON](serialization-transform-json.md)，以便更精细地控制数据。
