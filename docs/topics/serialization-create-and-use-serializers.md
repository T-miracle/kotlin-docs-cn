[//]: # (title: 创建和使用序列化器)

序列化器定义 Kotlin 类型在序列化后的数据结构，`Json` 等格式实现则控制如何对该结构进行编码。

![序列化器将 Kotlin 值转换为一系列原始值，格式实现再将其编码为数据。反向操作时，格式实现将数据解码为一系列原始值，序列化器再将其反序列化为 Kotlin 值。](serialization-encoding.svg){width="700"}

序列化器通过 [`KSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-k-serializer/) 接口为某种类型定义序列化和反序列化策略。
Kotlin 序列化为内置类型、集合等提供了现成的序列化器。

你可以使用这些序列化器来序列化值或查看序列化后的数据结构，也可以通过自定义序列化器自行定义这种结构。

## 获取序列化器 {id=obtain-serializers}

为类添加 [`@Serializable`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serializable/) 注解后，Kotlin 序列化插件就会为该类生成一个 [`KSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-k-serializer/) 实现。

调用插件生成的 `.serializer()` 函数即可获取这个自动生成的序列化器。
可以直接将序列化器传给 `Json.encodeToString()` 等函数，也可以访问它的 [`descriptor`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-k-serializer/descriptor.html) 属性，查看该类型序列化后的数据结构。

以下示例定义了一个只有一个整数属性的 `Color` 类，并查看了它序列化后的数据结构。

```kotlin
import kotlinx.serialization.*

//sampleStart
@Serializable
data class Color(val rgb: Int)

fun main() {
    // Retrieves the generated serializer for the Color class
    val colorSerializer: KSerializer<Color> = Color.serializer()

    println(colorSerializer.descriptor)
    // Color(rgb: kotlin.Int)
}
//sampleEnd
```
{kotlin-runnable="true"}

> [内置的原始类型和 `String`](serialization-serialize-builtin-types.md) 也通过 `.serializer()` 函数提供序列化器，例如 `Int.serializer()` 和 `String.serializer()`。
>
{style="note"}

使用顶层函数 `serializer<T>()` 可以获取任意可序列化类型的序列化器，包括参数化类型。

```kotlin
import kotlinx.serialization.*

//sampleStart
@Serializable
@SerialName("Color")
class Color(val rgb: Int)

fun main() {
    // Retrieves the serializer for the Map<String, Color>
    val stringToColorMapSerializer: KSerializer<Map<String, Color>> = serializer()

    // Prints: kotlin.collections.LinkedHashMap(PrimitiveDescriptor(kotlin.String), Color(rgb: kotlin.Int))
    println(stringToColorMapSerializer.descriptor)
}
//sampleEnd
```
{kotlin-runnable="true"}

对于泛型类，如果要使用生成的 `.serializer()` 函数，就需要为每个类型参数传入一个 `KSerializer` 实参。

```kotlin
import kotlinx.serialization.*

//sampleStart
@Serializable
@SerialName("Color")
class Color(val rgb: Int)

@Serializable
@SerialName("Box")
class Box<T>(val contents: T)

fun main() {
    // Calls .serializer() using a KSerializer for the type parameter
    val boxedColorSerializer = Box.serializer(Color.serializer())

    println(boxedColorSerializer.descriptor)
    // Box(contents: Color)
}
//sampleEnd
```
{kotlin-runnable="true"}

### 获取集合类型的序列化器 {id=obtain-serializers-for-collection-types}

插件会为标有 `@Serializable` 的类生成 `.serializer()` 函数，但 `List<T>` 等集合类型没有这样的函数。

要获取集合类型的序列化器，请使用 [`ListSerializer()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.builtins/-list-serializer.html)、[`SetSerializer()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.builtins/-set-serializer.html) 或 [`MapSerializer()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.builtins/-map-serializer.html) 创建一个，
并为集合的各个类型参数指定相应的序列化器。

以下示例使用 `ListSerializer()` 函数为 `List<String>` 创建序列化器。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*

//sampleStart
fun main() {
    val stringListSerializer: KSerializer<List<String>> = ListSerializer(String.serializer())
    println(stringListSerializer.descriptor)
    // kotlin.collections.ArrayList(PrimitiveDescriptor(kotlin.String))
}
//sampleEnd
```
{kotlin-runnable="true"}

## 创建自定义序列化器 {id=create-custom-serializers}

如果希望更精细地控制序列化后的数据结构，可以创建自定义序列化器。
自定义序列化器允许你自行定义某种类型序列化后的表示形式。

与自动生成的序列化器一样，自定义序列化器通过 [`KSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-k-serializer/) 接口定义某个类型的序列化和反序列化方式。
为了同时支持这两种操作，`KSerializer` 继承了 [`SerializationStrategy`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serialization-strategy/) 和 [`DeserializationStrategy`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-deserialization-strategy/)。

> 对于 JSON 序列化，还可以使用 `JsonTransformingSerializer` [修改现有序列化器生成的 JSON 输出](serialization-transform-json.md)，无需重新定义其结构。
>
{style="tip"}

### 创建自定义原始值序列化器 {id=create-a-custom-primitive-serializer}

使用原始值序列化器可以将一个类的实例表示为单个原始值，例如字符串或整数。

创建自定义原始值序列化器的步骤如下。

1. 将自定义序列化器声明为 `object`，为待序列化的类实现 `KSerializer` 接口。

    ```kotlin
    object YourSerializer : KSerializer<Type>
    ```

2. 重写 `descriptor` 属性，定义序列化数据的模式。

   使用 [`PrimitiveSerialDescriptor(serialName, kind)`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.descriptors/-primitive-serial-descriptor.html)，将序列化形式定义为单个原始值。
   指定**唯一的** `serialName`（例如完全限定名），并选择与序列化器中所用编解码函数相匹配的 [`PrimitiveKind`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.descriptors/-primitive-kind/)。

    ```kotlin
    override val descriptor: SerialDescriptor =
        PrimitiveSerialDescriptor("com.example.Type", PrimitiveKind.STRING)
    ```

    > 如果 `descriptor` 与编解码函数不匹配，更新 `kotlinx.serialization` 后，该序列化器在某些格式下的行为可能变得不可预测。
    >
    {style="warning"}

3. 实现 [`serialize()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serialization-strategy/serialize.html) 函数，定义如何将值转换为序列化形式。选择与 `descriptor` 中的 `PrimitiveKind` 相匹配的 [`Encoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-encoder/) 函数。

    ```kotlin
    override fun serialize(encoder: Encoder, value: Type) {
        val encodedValue: String = // convert value to a primitive representation
        encoder.encodeString(encodedValue)
    }
    ```

4. 实现 [`deserialize()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-deserialization-strategy/deserialize.html) 函数，定义如何将序列化数据还原为类的实例。[`Decoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-decoder/) 提供了 [`decodeString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-decoder/decode-string.html) 等函数来读取数据。

    ```kotlin
    override fun deserialize(decoder: Decoder): Type {
        val decodedValue: String = decoder.decodeString()
        // Converts decodedValue back to Type
        return ...
    }
   ```

5. 使用 [`@Serializable`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serializable/) 注解为类指定自定义序列化器。

    ```kotlin
    @Serializable(YourSerializer::class)
    data class Type(val stringValue: String)
   ```

以下示例中的自定义原始值序列化器将 `Color` 实例序列化为十六进制字符串。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*

//sampleStart
// Creates the custom serializer for the Color class
object ColorAsStringSerializer : KSerializer<Color> {
    // Defines the schema for the serialized data as a single string
    override val descriptor: SerialDescriptor =
        // Specifies a unique name and a PrimitiveKind
        PrimitiveSerialDescriptor("my.app.Color", PrimitiveKind.STRING)

    // Defines how a Color value is serialized as a string
    override fun serialize(encoder: Encoder, value: Color) {
        // Converts the RGB value to a hexadecimal string
        val hexValue = value.rgb.toString(16).padStart(6, '0')
        // Encodes the serialized value as a string
        encoder.encodeString(hexValue)
    }

    // Defines how a Color value is deserialized from a string
    override fun deserialize(decoder: Decoder): Color {
        // Decodes the serialized string value
        val hexValue = decoder.decodeString()
        // Converts the decoded value back into a Color
        return Color(hexValue.toInt(16))
    }
}
// Specifies ColorAsStringSerializer as the custom serializer for the Color class
@Serializable(ColorAsStringSerializer::class)
data class Color(val rgb: Int)

fun main() {
    val color = Color(0x00FF00)
    // Serializes a Color value to JSON
    val jsonString = Json.encodeToString(color)

    println(jsonString)
    // "00ff00"

    // Deserializes the JSON string into a Color value
    val deserializedColor = Json.decodeFromString<Color>(jsonString)

    println(deserializedColor.rgb)
    // 65280
}
//sampleEnd
```
{kotlin-runnable="true"}

### 将二进制数据序列化为 Base64 字符串 {id=serialize-binary-data-as-base64-strings}

除了简单的值转换，自定义原始值序列化器还可以完成其他常见的序列化任务。
例如，将二进制数据表示为 [Base64](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/) 字符串。

不同 API 默认使用的 Base64 变体可能不同。
请选择符合预期变体的 Kotlin Base64 编码器，例如 [`Base64.Default`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/-default/) 或 [`Base64.Mime`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io.encoding/-base64/-default/-mime.html)。

以下示例使用 `Base64.Default` 将 `ByteArray` 序列化为 JSON 中的 Base64 字符串。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.encoding.Encoder
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.descriptors.*
import kotlin.io.encoding.*

//sampleStart
// Creates a custom primitive serializer,
// which represents ByteArray as a Base64 string
object ByteArrayAsBase64Serializer : KSerializer<ByteArray> {

    // Uses the default Base64 variant
    private val base64 = Base64.Default

    // Defines the serialized form as a single STRING primitive
    override val descriptor: SerialDescriptor
        get() = PrimitiveSerialDescriptor(
            "ByteArrayAsBase64Serializer",
            PrimitiveKind.STRING
        )

    // Encodes the ByteArray as a Base64 string
    override fun serialize(encoder: Encoder, value: ByteArray) {
        val base64Encoded = base64.encode(value)
        encoder.encodeString(base64Encoded)
    }

    // Decodes the Base64 string back into a ByteArray
    override fun deserialize(decoder: Decoder): ByteArray {
        val base64Decoded = decoder.decodeString()
        return base64.decode(base64Decoded)
    }
}

@Serializable
data class Value(
    // Specifies the custom serializer for this property
    @Serializable(ByteArrayAsBase64Serializer::class)
    val base64Input: ByteArray
) {

    // Implements value-based equality for ByteArray
    override fun equals(other: Any?): Boolean {
        if (this === other) return true
        if (javaClass != other?.javaClass) return false
        other as Value
        return base64Input.contentEquals(other.base64Input)
    }

    // Computes hashCode based on array contents
    override fun hashCode(): Int {
        return base64Input.contentHashCode()
    }
}

fun main() {
    val string = "PNG_IMAGE_DATA"
    val value = Value(string.toByteArray())

    // Serializes Value to JSON
    val encoded = Json.encodeToString(value)

    println(encoded)
    // {"base64Input":"UE5HX0lNQUdFX0RBVEE="}

    // Deserializes JSON back into Value
    val decoded = Json.decodeFromString<Value>(encoded)

    println(decoded.base64Input.decodeToString())
    // PNG_IMAGE_DATA
}
//sampleEnd
```
{kotlin-runnable="true"}

### 将序列化工作委托给其他序列化器 {id=delegate-serialization-to-another-serializer}

要将类实例序列化为另一种类型，可以将序列化逻辑委托给目标类型的序列化器。
例如，可以用这种方式将类实例序列化为 `IntArray` 等非原始类型。

要委托序列化工作，请创建一个自定义序列化器，在其中定义一个属性来保存目标类型的序列化器。

1. 重写 `descriptor` 属性，包装受委托的序列化器的 `descriptor`。

    > 委托序列化工作时，不能直接使用原始类的 `descriptor`，也不能直接使用目标类型的 `descriptor`。
    > 请创建新的 `descriptor`，复用受委托的序列化器所定义的结构。
    >
    {style="note"}

2. 重写 `serialize()` 函数，将原始类的实例转换为目标类型，然后调用 [`encoder.encodeSerializableValue()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-encoder/encode-serializable-value.html) 函数，由受委托的序列化器对其进行编码。
3. 重写 `deserialize()` 函数，调用 [`decoder.decodeSerializableValue()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-decoder/decode-serializable-value.html) 函数，由受委托的序列化器解码该值，再将其还原为原始类的实例。

以下示例将序列化逻辑委托给 `IntArraySerializer`，把 `Color` 类的实例序列化为 `IntArray`。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.builtins.IntArraySerializer
import kotlinx.serialization.json.*

//sampleStart
// Creates a custom serializer that delegates to IntArraySerializer
class ColorIntArraySerializer : KSerializer<Color> {
    private val delegateSerializer = IntArraySerializer()
    override val descriptor = SerialDescriptor("my.app.Color", delegateSerializer.descriptor)

    // Delegates serialization logic to IntArraySerializer
    override fun serialize(encoder: Encoder, value: Color) {
        val data = intArrayOf(
            (value.rgb shr 16) and 0xFF,
            (value.rgb shr 8) and 0xFF,
            value.rgb and 0xFF
        )
        encoder.encodeSerializableValue(delegateSerializer, data)
    }

    // Delegates deserialization and converts IntArray back to Color
    override fun deserialize(decoder: Decoder): Color {
        val array = decoder.decodeSerializableValue(delegateSerializer)
        return Color((array[0] shl 16) or (array[1] shl 8) or array[2])
    }
}

@Serializable(ColorIntArraySerializer::class)
class Color(val rgb: Int)

fun main() {
    val green = Color(0x00ff00)

    println(Json.encodeToString(green))
    // [0,255,0]
}
//sampleEnd
```
{kotlin-runnable="true"}

虽然这种数组表示法在 JSON 中并不常用，但将 `ByteArray` 与二进制格式配合使用时，这种做法可以减小序列化数据的体积。

> 要了解 JSON 以外的格式如何处理数组，请参阅 [CBOR 格式](serialization-cbor.md)和 [ProtoBuf 格式](serialization-protobuf.md)。
>
{style="tip"}

### 使用替代类序列化类实例 {id=serialize-classes-with-a-surrogate-class}

_替代类_（surrogate class）的结构与另一个类的序列化形式一致。在以下场景中可以使用替代类。

* 需要改变类的序列化方式，同时保持原始类不变。
* 希望避免[创建复合序列化器](#create-a-custom-composite-serializer)。
* 需要在创建原始类的实例之前验证序列化形式。
* 直接序列化不符合原始类的约束。

可以将替代类声明为 [`private`](visibility-modifiers.md#类成员)，并使用 `init` 块对类的序列化表示施加约束。
还可以[自定义序列化名称](serialization-customization-options.md#customize-serial-names)，让序列化后的类型名称保持不变。

以下示例将 `Color` 实例序列化为 JSON 对象，并对 `r`、`g` 和 `b` 属性的取值范围作出限制。

```kotlin
// Defines a surrogate that matches the serialized form
@Serializable
@SerialName("Color")
private class ColorSurrogate(val r: Int, val g: Int, val b: Int) {
    init {
        // Enforces constraints on the serialized form
        require(r in 0..255 && g in 0..255 && b in 0..255)
    }
}
```

与[将序列化工作委托给其他序列化器](#delegate-serialization-to-another-serializer)类似，自定义序列化器会将原始类的实例转换为
另一种表示形式，并包装为这种表示形式自动生成的 `SerialDescriptor`。

> 替代类的 `SerialDescriptor` 有自己的 `serialName`。
> 可以复用替代类的 `SerialDescriptor` 的结构，但不能复用它的 `serialName`，因为每个 `SerialDescriptor` 的 `serialName` 都必须唯一。
>
{style="note"}

要获取为替代类生成的序列化器，请使用 `ColorSurrogate.serializer()`。

```kotlin
object ColorSerializer : KSerializer<Color> {
    // The serialNames of descriptors must be unique
    override val descriptor: SerialDescriptor = SerialDescriptor("my.app.Color", ColorSurrogate.serializer().descriptor)

    // Converts the original class to the surrogate representation
    override fun serialize(encoder: Encoder, value: Color) {
        val surrogate = ColorSurrogate((value.rgb shr 16) and 0xff, (value.rgb shr 8) and 0xff, value.rgb and 0xff)
        encoder.encodeSerializableValue(ColorSurrogate.serializer(), surrogate)
    }

    // Converts the surrogate representation back to the original class
    override fun deserialize(decoder: Decoder): Color {
        val surrogate = decoder.decodeSerializableValue(ColorSurrogate.serializer())
        return Color((surrogate.r shl 16) or (surrogate.g shl 8) or surrogate.b)
    }
}
```

最后，为原始类指定自定义序列化器。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.builtins.IntArraySerializer
import kotlinx.serialization.json.*

// Defines a private surrogate class with custom properties
@Serializable
@SerialName("Color")
private class ColorSurrogate(val r: Int, val g: Int, val b: Int) {
    init {
        // Enforces constraints on the serialized form
        require(r in 0..255 && g in 0..255 && b in 0..255)
    }
}

// Creates a custom serializer that converts to and from the surrogate
object ColorSerializer : KSerializer<Color> {
    // Defines a unique serialName for the wrapped SerialDescriptor
    override val descriptor: SerialDescriptor =
        SerialDescriptor("my.app.Color", ColorSurrogate.serializer().descriptor)

    // Converts the original class to the surrogate representation
    override fun serialize(encoder: Encoder, value: Color) {
        val surrogate = ColorSurrogate((value.rgb shr 16) and 0xff, (value.rgb shr 8) and 0xff, value.rgb and 0xff)
        encoder.encodeSerializableValue(ColorSurrogate.serializer(), surrogate)
    }

    // Converts the surrogate representation back to the original class
    override fun deserialize(decoder: Decoder): Color {
        val surrogate = decoder.decodeSerializableValue(ColorSurrogate.serializer())
        return Color((surrogate.r shl 16) or (surrogate.g shl 8) or surrogate.b)
    }
}

//sampleStart
// Specifies ColorSerializer as the custom serializer for the class
@Serializable(ColorSerializer::class)
class Color(val rgb: Int)

fun main() {
    val green = Color(0x00ff00)

    println(Json.encodeToString(green))
    // {"r":0,"g":255,"b":0}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 创建自定义复合序列化器 {id=create-a-custom-composite-serializer}

复合序列化器可以表示复杂的数据结构，例如具有多个属性的类。

使用自定义复合序列化器可以直接定义原始类序列化后的结构，省去使用[替代类](#serialize-classes-with-a-surrogate-class)时额外的转换步骤。
这种方法有时还能提升性能，但需要手动编写更多序列化逻辑。

创建自定义复合序列化器的步骤如下。

1. 将序列化器声明为 `object`，为目标类实现 `KSerializer` 接口。

    ```kotlin
    object YourSerializer : KSerializer<Type>
    ```

2. 重写 `descriptor` 属性，使用 [`buildClassSerialDescriptor()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.descriptors/build-class-serial-descriptor.html) 函数定义序列化模式。

   ```kotlin
   override val descriptor: SerialDescriptor =
       buildClassSerialDescriptor("com.example.Type") {
           // ...
       }
   ```

3. 在 `buildClassSerialDescriptor()` 函数中，使用 [`element()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.descriptors/element.html) 函数指定各个属性。
   元素的索引由声明顺序决定，从 `0` 开始。

   序列化器的 `descriptor` 的 [`SerialKind`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.descriptors/-serial-kind/) 决定了每个 `element()` 的含义。
   对于类的 `descriptor`，每个 `element()` 表示一个属性。对于枚举的 `descriptor`，每个 `element()` 表示一个枚举常量，例如 `RED` 或 `GREEN`。

   ```kotlin
   override val descriptor: SerialDescriptor =
       buildClassSerialDescriptor("com.example.Type") {
           element<Int>("first")
           element<Int>("second")
       }
   ```

4. 使用 [`encodeStructure()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/encode-structure.html) DSL 实现 `serialize()` 函数。
   代码块中 lambda 表达式的接收者是 [`CompositeEncoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-encoder/)。通过它，按 `descriptor` 中定义的顺序为每个字段调用 [`encodeIntElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-encoder/encode-int-element.html) 等函数。

   ```kotlin
   override fun serialize(encoder: Encoder, value: Type) =
       encoder.encodeStructure(descriptor) {
           encodeIntElement(descriptor, 0, value.first)
           encodeIntElement(descriptor, 1, value.second)
       }
   ```

5. 使用 [`decodeStructure()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/decode-structure.html) DSL 实现 `deserialize()` 函数。
   代码块中 lambda 表达式的接收者是 [`CompositeDecoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/)。通过它调用 [`decodeIntElement()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/decode-int-element.html) 等函数，解码各个属性。

   大多数格式允许按任意顺序编码数据，因此实际顺序可能与序列化器的 `descriptor` 中定义的元素顺序不同。
   使用 [`decodeElementIndex()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/decode-element-index.html) 函数确定要解码哪个 `element()`。
   当没有剩余元素时，它会返回 [`CompositeDecoder.DECODE_DONE`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/-companion/-d-e-c-o-d-e_-d-o-n-e.html)。此时应停止解码当前结构。

   ```kotlin
   override fun deserialize(decoder: Decoder): Type =
       decoder.decodeStructure(descriptor) {
           var first = 0
           var second = ""

           // Uses decodeElementIndex to ensure correct decoding regardless of order
           while (true) {
               when (val index = decodeElementIndex(descriptor)) {
                   0 -> first = decodeStringElement(descriptor, 0)
                   1 -> second = decodeIntElement(descriptor, 1)
                   CompositeDecoder.DECODE_DONE -> break
                   else -> error("Unexpected index: $index")
               }
           }

           Type(first, second)
       }
   ```

6. 使用 `@Serializable(YourSerializer::class)` 注解为类指定自定义序列化器。

   > 如果只需要转换数据或调整其结构，无需手动处理每个元素，
   > 可以考虑[将序列化工作委托给其他序列化器](#delegate-serialization-to-another-serializer)或使用[替代类](#serialize-classes-with-a-surrogate-class)，这样更简单。
   >
   {style="tip"}

以下示例展示了如何序列化具有多个属性的 `Color` 类的实例。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*

//sampleStart
// Creates a custom serializer for the Color class with multiple properties
object ColorAsObjectSerializer : KSerializer<Color> {
    // Defines the schema for the Color class
    override val descriptor: SerialDescriptor =
        buildClassSerialDescriptor("my.app.Color") {
            // Specifies each property with its type and name with the element() function
            element<Int>("r")
            element<Int>("g")
            element<Int>("b")
        }

    // Serializes the Color in the order specified in the descriptor
    override fun serialize(encoder: Encoder, value: Color) =
        encoder.encodeStructure(descriptor) {
            encodeIntElement(descriptor, 0, (value.rgb shr 16) and 0xff)
            encodeIntElement(descriptor, 1, (value.rgb shr 8) and 0xff)
            encodeIntElement(descriptor, 2, value.rgb and 0xff)
        }

    // Deserializes the data back into a Color object
    override fun deserialize(decoder: Decoder): Color =
        decoder.decodeStructure(descriptor) {
            // Temporary variables to hold the decoded values
            var r = -1
            var g = -1
            var b = -1
            // Uses decodeElementIndex() since element order may vary by format
            while (true) {
                when (val index = decodeElementIndex(descriptor)) {
                    0 -> r = decodeIntElement(descriptor, 0)
                    1 -> g = decodeIntElement(descriptor, 1)
                    2 -> b = decodeIntElement(descriptor, 2)
                    CompositeDecoder.DECODE_DONE -> break
                    else -> error("Unexpected index: $index")
                }
            }
            // Validates values and reconstructs Color
            require(r in 0..255 && g in 0..255 && b in 0..255)
            Color((r shl 16) or (g shl 8) or b)
        }
}

// Specifies the custom serializer for Color
@Serializable(ColorAsObjectSerializer::class)
data class Color(val rgb: Int)

fun main() {
    val color = Color(0x00ff00)
    val string = Json.encodeToString(color)

    println(string)
    // {"r":0,"g":255,"b":0}

    require(Json.decodeFromString<Color>(string) == color)
}
//sampleEnd
```
{kotlin-runnable="true"}

### 在自定义序列化器中编码默认值 {id=encode-default-values-in-custom-serializers}

对于与默认值相等的值，插件生成的序列化器会检查编码器是否需要对其进行编码。
例如，在 JSON 中，这一行为由 [`encodeDefaults`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/encode-defaults.html) 属性控制。

要让自定义序列化器具有相同的行为，请调用 [`shouldEncodeElementDefault()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-encoder/should-encode-element-default.html) 函数，传入序列化器的 `descriptor` 和待编码元素的索引。

> 如果属性标有 [`@EncodeDefault`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-encode-default/) 注解，插件生成的序列化器就不会调用 `shouldEncodeElementDefault()`。
>
{style="note"}

以下示例中的自定义序列化器会在启用 `encodeDefaults` 时对 `Color` 的默认属性值进行编码。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*

//sampleStart
// Creates a custom serializer for the Color class with multiple properties
object ColorAsObjectSerializer : KSerializer<Color> {
    // Defines the schema for the Color class
    override val descriptor: SerialDescriptor =
        buildClassSerialDescriptor("my.app.Color") {
            // Specifies each property with its type and name with the element() function
            element<Int>("r", isOptional = true)
            element<Int>("g", isOptional = true)
            element<Int>("b", isOptional = true)
        }

    override fun serialize(encoder: Encoder, value: Color) =
        encoder.encodeStructure(descriptor) {
            val r = (value.rgb shr 16) and 0xff
            val g = (value.rgb shr 8) and 0xff
            val b = value.rgb and 0xff

            // Encodes r if it differs from its default value,
            // or if the encoder needs to encode the first element's default value
            if (r != 0 || shouldEncodeElementDefault(descriptor, 0)) {
                encodeIntElement(descriptor, 0, r)
            }
            if (g != 255 || shouldEncodeElementDefault(descriptor, 1)) {
                encodeIntElement(descriptor, 1, g)
            }
            if (b != 0 || shouldEncodeElementDefault(descriptor, 2)) {
                encodeIntElement(descriptor, 2, b)
            }
        }

    // Deserializes the data back into a Color object
    override fun deserialize(decoder: Decoder): Color =
        decoder.decodeStructure(descriptor) {
            var r = 0
            var g = 255
            var b = 0

            while (true) {
                when (val index = decodeElementIndex(descriptor)) {
                    0 -> r = decodeIntElement(descriptor, 0)
                    1 -> g = decodeIntElement(descriptor, 1)
                    2 -> b = decodeIntElement(descriptor, 2)
                    CompositeDecoder.DECODE_DONE -> break
                    else -> error("Unexpected index: $index")
                }
            }
            require(r in 0..255 && g in 0..255 && b in 0..255)
            Color((r shl 16) or (g shl 8) or b)
        }
}

// Specifies the custom serializer for Color
@Serializable(ColorAsObjectSerializer::class)
data class Color(val rgb: Int = 0x00ff00)

fun main() {
    val color = Color()
    val stringWithDefaults = Json { encodeDefaults = true }.encodeToString(color)

    println(stringWithDefaults)
    // {"r":0,"g":255,"b":0}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 使用顺序解码优化反序列化 {id=optimize-deserialization-with-sequential-decoding}
<primary-label ref="experimental-general"/>

某些格式的模式严格规定了元素顺序，因此支持顺序解码。
对于这类格式，可以使用 [`decodeSequentially()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/decode-sequentially.html) 函数优化反序列化过程。
如果当前结构可以按顺序解码，该函数就会返回 `true`。
单独处理这种情况，即可跳过逐个乱序解码元素所需的复杂逻辑。

> `kotlinx.serialization` 插件生成的序列化器会使用这项优化。
>
{style="tip"}

以下示例在条件允许时使用 `decodeSequentially()` 优化反序列化过程。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*


object ColorAsObjectSerializer : KSerializer<Color> {

    override val descriptor: SerialDescriptor =
        buildClassSerialDescriptor("my.app.Color") {
            element<Int>("r")
            element<Int>("g")
            element<Int>("b")
        }

    override fun serialize(encoder: Encoder, value: Color) =
        encoder.encodeStructure(descriptor) {
            encodeIntElement(descriptor, 0, (value.rgb shr 16) and 0xff)
            encodeIntElement(descriptor, 1, (value.rgb shr 8) and 0xff)
            encodeIntElement(descriptor, 2, value.rgb and 0xff)
        }

//sampleStart
    override fun deserialize(decoder: Decoder): Color =
        decoder.decodeStructure(descriptor) {
            var r = -1
            var g = -1
            var b = -1
            // Decodes values directly in order if the format stores data sequentially
            @OptIn(ExperimentalSerializationApi::class)
            if (decodeSequentially()) {
                r = decodeIntElement(descriptor, 0)
                g = decodeIntElement(descriptor, 1)
                b = decodeIntElement(descriptor, 2)
            } else while (true) {
                // Ensures correct decoding for formats where elements may be unordered
                when (val index = decodeElementIndex(descriptor)) {
                    0 -> r = decodeIntElement(descriptor, 0)
                    1 -> g = decodeIntElement(descriptor, 1)
                    2 -> b = decodeIntElement(descriptor, 2)
                    CompositeDecoder.DECODE_DONE -> break
                    else -> error("Unexpected index: $index")
                }
            }
            require(r in 0..255 && g in 0..255 && b in 0..255)
            Color((r shl 16) or (g shl 8) or b)
        }
//sampleEnd
}


@Serializable(ColorAsObjectSerializer::class)
data class Color(val rgb: Int)

fun main() {
    val color = Color(0x00ff00)
    val string = Json.encodeToString(color)

    println(string)
    // {"r":0,"g":255,"b":0}

    require(Json.decodeFromString<Color>(string) == color)
}
```
{kotlin-runnable="true"}

### 为泛型类型创建自定义序列化器 {id=create-a-custom-serializer-for-generic-types}

要为泛型类创建自定义序列化器，请使用 `class` 声明序列化器。由于每个泛型类型参数都需要一个对应的 `KSerializer` 构造函数参数，这里不能使用 `object`。

可以将每个类型参数的序列化逻辑委托给相应的 `KSerializer`，使其按自身的序列化规则进行编码。

以下示例使用泛型类 `Box<T>`。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable(BoxSerializer::class)
data class Box<T>(val contents: T)

// Creates a custom serializer as a class for Box<T>
class BoxSerializer<T>(private val dataSerializer: KSerializer<T>) : KSerializer<Box<T>> {
    // Defines a unique serialName for the Box<T> descriptor
    override val descriptor: SerialDescriptor =
        SerialDescriptor("my.app.Box", dataSerializer.descriptor)

    // Delegates serialization and deserialization
    override fun serialize(encoder: Encoder, value: Box<T>) = dataSerializer.serialize(encoder, value.contents)
    override fun deserialize(decoder: Decoder) = Box(dataSerializer.deserialize(decoder))
}

@Serializable
data class Project(val name: String)

fun main() {
    val box = Box(Project("kotlinx.serialization"))
    val string = Json.encodeToString(box)

    println(string)
    // {"name":"kotlinx.serialization"}

    println(Json.decodeFromString<Box<Project>>(string))
    // Box(contents=Project(name=kotlinx.serialization))
}
//sampleEnd
```
{kotlin-runnable="true"}

### 同时使用插件生成的序列化器和自定义序列化器 {id=use-a-plugin-generated-serializer-together-with-a-custom-serializer}
<primary-label ref="experimental-general"/>

默认情况下，如果使用 `@Serializable(YourSerializer::class)` 指定了自定义序列化器，Kotlin 序列化插件就不会再生成序列化器。

不过，在以下情况下，你可能仍然需要插件生成的序列化器。

* 将插件生成的序列化器用作备用策略。
* 检查插件生成的 `descriptor`，了解默认的序列化结构。
* 在没有使用自定义序列化器的子类中复用默认的序列化行为。

用 [`@KeepGeneratedSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-keep-generated-serializer/) 标记可序列化的类，即可在使用自定义序列化器的同时保留自动生成的序列化器。
调用该类伴生对象的 `.generatedSerializer()` 函数，即可获取插件生成的序列化器。

如果要使用 `JsonTransformingSerializer` [调整 JSON 结构，并复用插件生成的序列化器来执行默认序列化逻辑](serialization-transform-json.md#add-custom-behavior-to-the-default-serializer)，这种方法也很有用。

以下示例同时使用了自定义序列化器和插件生成的序列化器。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*

object ColorAsStringSerializer : KSerializer<Color> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.ColorAsString", PrimitiveKind.STRING)

    override fun serialize(encoder: Encoder, value: Color) {
        val string = value.rgb.toString(16).padStart(6, '0')
        encoder.encodeString(string)
    }

    override fun deserialize(decoder: Decoder): Color {
        val string = decoder.decodeString()
        return Color(string.toInt(16))
    }
}

//sampleStart
@OptIn(ExperimentalSerializationApi::class)
@KeepGeneratedSerializer
@Serializable(ColorAsStringSerializer::class)
class Color(val rgb: Int)

fun main() {
    val green = Color(0x00ff00)

    // Uses the custom serializer
    println(Json.encodeToString(green))
    // "00ff00"

    // Uses the plugin-generated serializer
    println(Json.encodeToString(Color.generatedSerializer(), green))
    // {"rgb":65280}

}
//sampleEnd
```
{kotlin-runnable="true"}

## 使用序列化器 {id=apply-serializers}

自定义序列化器既可用于自己的类，也可用于第三方类型。
对于 [java.util.Date](https://docs.oracle.com/javase/8/docs/api/java/util/Date.html) 等第三方类型，由于无法修改源代码，因此不能直接为其添加 [`@Serializable`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serializable/) 注解。

### 手动传入序列化器 {id=pass-a-serializer-manually}

要用自定义序列化器序列化某个类型的值，可以先创建序列化器，再将其显式传给 [`Json.encodeToString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/encode-to-string.html) 和 [`Json.decodeFromString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/decode-from-string.html) 等函数的相应重载。

以下示例将 `Date` 值序列化为从 Unix 纪元开始经过的毫秒数。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*
import java.util.Date
import java.text.SimpleDateFormat

//sampleStart
// Can't use @Serializable on Date without access to its source code
object DateAsLongSerializer : KSerializer<Date> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.DateAsLong", PrimitiveKind.LONG)
    override fun serialize(encoder: Encoder, value: Date) = encoder.encodeLong(value.time)
    override fun deserialize(decoder: Decoder): Date = Date(decoder.decodeLong())
}

fun main() {
    val kotlin10ReleaseDate = SimpleDateFormat("yyyy-MM-ddX").parse("2016-02-15+00")

    // Serializes Date as a Long in milliseconds
    println(Json.encodeToString(DateAsLongSerializer, kotlin10ReleaseDate))
    // 1455494400000
}
//sampleEnd
```
{kotlin-runnable="true"}

### 在属性上指定序列化器 {id=specify-a-serializer-on-a-property}

当某个类型用作可序列化类的属性类型时，可以在该属性上使用 `@Serializable` 注解指定自定义序列化器。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*
import java.util.Date
import java.text.SimpleDateFormat

object DateAsLongSerializer : KSerializer<Date> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.DateAsLong", PrimitiveKind.LONG)
    override fun serialize(encoder: Encoder, value: Date) = encoder.encodeLong(value.time)
    override fun deserialize(decoder: Decoder): Date = Date(decoder.decodeLong())
}

//sampleStart
@Serializable
class ProgrammingLanguage(
    val name: String,
    // Specifies the custom serializer for the Date property
    @Serializable(DateAsLongSerializer::class)
    val stableReleaseDate: Date
)

fun main() {
    val data = ProgrammingLanguage("Kotlin", SimpleDateFormat("yyyy-MM-ddX").parse("2016-02-15+00"))

    println(Json.encodeToString(data))
    // {"name":"Kotlin","stableReleaseDate":1455494400000}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 在类型上指定序列化器 {id=specify-a-serializer-on-a-type}

也可以直接将 `@Serializable` 注解应用于类型。
这样，当某个类型用作泛型的类型实参时，也能为它指定自定义序列化器，例如为 `List<Date>` 中的日期类型指定序列化器。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*
import java.util.Date
import java.text.SimpleDateFormat

object DateAsLongSerializer : KSerializer<Date> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.DateAsLong", PrimitiveKind.LONG)
    override fun serialize(encoder: Encoder, value: Date) = encoder.encodeLong(value.time)
    override fun deserialize(decoder: Decoder): Date = Date(decoder.decodeLong())
}

//sampleStart
@Serializable
class ProgrammingLanguage(
    val name: String,
     // Specifies the custom serializer for Date as a generic type argument
    val releaseDates: List<@Serializable(DateAsLongSerializer::class) Date>
)

fun main() {
    val df = SimpleDateFormat("yyyy-MM-ddX")
    val data = ProgrammingLanguage("Kotlin", listOf(df.parse("2023-07-06+00"), df.parse("2023-04-25+00"), df.parse("2022-12-28+00")))

   println(Json.encodeToString(data))
    // {"name":"Kotlin","releaseDates":[1688601600000,1682380800000,1672185600000]}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 为文件指定序列化器 {id=specify-a-serializer-for-a-file}

要让源文件中所有指定类型的属性都使用某个序列化器，请在文件开头添加 [`@UseSerializers`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-use-serializers/) 注解。

```kotlin
@file:UseSerializers(DateAsLongSerializer::class)
```

这样，该文件中所有用到此类型的地方都会应用 `DateAsLongSerializer`，
无需单独为每个属性添加注解。

示例如下。

```kotlin
// Applies the custom serializer to all properties of that type in the file
@file:UseSerializers(DateAsLongSerializer::class)

import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*
import java.util.Date
import java.text.SimpleDateFormat

object DateAsLongSerializer : KSerializer<Date> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.DateAsLong", PrimitiveKind.LONG)
    override fun serialize(encoder: Encoder, value: Date) = encoder.encodeLong(value.time)
    override fun deserialize(decoder: Decoder): Date = Date(decoder.decodeLong())
}

// Uses the file-level serializer for the Date property
@Serializable
class ProgrammingLanguage(val name: String, val stableReleaseDate: Date)

fun main() {
    val data = ProgrammingLanguage("Kotlin", SimpleDateFormat("yyyy-MM-ddX").parse("2016-02-15+00"))

   println(Json.encodeToString(data))
    // {"name":"Kotlin","stableReleaseDate":1455494400000}
}
```
{kotlin-runnable="true"}

### 通过类型别名指定序列化器 {id=specify-serializers-with-type-aliases}

在 Kotlin 序列化中，通常使用 `@Serializable` 注解显式指定序列化策略。
除了[上下文序列化](#implement-contextual-serialization)以外，Kotlin 序列化不提供全局序列化器配置。

如果在很多地方反复使用同一个序列化器，可以定义带有序列化器注解的[类型别名（`typealias`）](type-aliases.md)。

这样就能直接复用带有注解的类型，无需在每处使用该类型的地方都添加 `@Serializable` 注解。

以下示例使用 `typealias`，将 `DateAsLongSerializer` 和 `DateAsSimpleTextSerializer` 分别应用于 `Date`。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*
import java.util.Date
import java.text.SimpleDateFormat
import java.util.TimeZone

//sampleStart
object DateAsLongSerializer : KSerializer<Date> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.DateAsLong", PrimitiveKind.LONG)
    override fun serialize(encoder: Encoder, value: Date) = encoder.encodeLong(value.time)
    override fun deserialize(decoder: Decoder): Date = Date(decoder.decodeLong())
}

// Defines a serializer that encodes Date as a formatted string (yyyy-MM-dd)
object DateAsSimpleTextSerializer: KSerializer<Date> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.DateAsSimpleText", PrimitiveKind.LONG)
    private val format = SimpleDateFormat("yyyy-MM-dd").apply {
        // Sets the time zone to UTC for consistent output
        setTimeZone(TimeZone.getTimeZone("UTC"))
    }
    override fun serialize(encoder: Encoder, value: Date) = encoder.encodeString(format.format(value))
    override fun deserialize(decoder: Decoder): Date = format.parse(decoder.decodeString())
}

// Applies global serializers using typealias to avoid annotating each occurrence
typealias DateAsLong = @Serializable(DateAsLongSerializer::class) Date

typealias DateAsText = @Serializable(DateAsSimpleTextSerializer::class) Date

// Uses typealiases to apply custom serializers for Date properties
@Serializable
class ProgrammingLanguage(val stableReleaseDate: DateAsText, val lastReleaseTimestamp: DateAsLong)

fun main() {
    val format = SimpleDateFormat("yyyy-MM-ddX")
    val data = ProgrammingLanguage(format.parse("2016-02-15+00"), format.parse("2022-07-07+00"))

    println(Json.encodeToString(data))
    // {"stableReleaseDate":"2016-02-15","lastReleaseTimestamp":1657152000000}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 实现上下文序列化 {id=implement-contextual-serialization}

默认情况下，序列化策略在编译期确定。
_上下文序列化_允许在运行时调整特定类型的序列化策略，即使该类型嵌套在对象树的深处也可以。

例如，序列化为 JSON 时，可以通过上下文序列化，根据所用的协议版本将 `java.util.Date` 序列化为 ISO 8601 格式的 `String` 或 `Long` 值。
内置的 [`ContextualSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-contextual-serializer/) 类为此提供了支持。

在运行时，上下文序列化会从 `SerializersModule` 中为指定类型选择自定义序列化器。

实现上下文序列化的步骤如下。

1. 在可序列化的类中，用 [`@Contextual`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-contextual/) 注解标记相应的属性。

   > [`@Contextual`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-contextual/) 注解是使用 [`ContextualSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-contextual-serializer/) 类的简便方式。
   > 要对同一文件内的多个属性应用上下文序列化，请使用 [`@UseContextualSerialization`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-use-contextual-serialization/) 注解。
   >
   {style="tip"}

2. 使用构建器函数创建 [`SerializersModule`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-serializers-module/) 实例，调用的函数是 [`SerializersModule()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-serializers-module.html)。
   使用 [`contextual()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/contextual.html) 函数注册用于上下文序列化的自定义序列化器。

    如果没有配置 `SerializersModule`，对标记为使用上下文序列化且没有默认序列化器的类型进行序列化或反序列化时，就会抛出 `SerializationException`。

3. 创建 `Json` 实例，将 `SerializersModule` 赋给 [`serializersModule`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/serializers-module.html) 属性。

示例如下。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.json.*
import java.util.Date
import java.text.SimpleDateFormat

//sampleStart
// Creates a custom serializer for Date
object DateAsLongSerializer : KSerializer<Date> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor("my.app.Date", PrimitiveKind.LONG)
    override fun serialize(encoder: Encoder, value: Date) = encoder.encodeLong(value.time)
    override fun deserialize(decoder: Decoder): Date = Date(decoder.decodeLong())
}

@Serializable
class ProgrammingLanguage(
    val name: String,
    // Specifies contextual serialization for Date
    @Contextual
    val stableReleaseDate: Date
)

// Defines a SerializersModule and registers the contextual serializer for Date
private val module = SerializersModule {
    contextual(DateAsLongSerializer)
}

// Creates a Json instance with the custom SerializersModule
val format = Json { serializersModule = module }

fun main() {
    val data = ProgrammingLanguage("Kotlin", SimpleDateFormat("yyyy-MM-ddX").parse("2016-02-15+00"))

   println(format.encodeToString(data))
    // {"name":"Kotlin","stableReleaseDate":1455494400000}
}
//sampleEnd
```
{kotlin-runnable="true"}

#### 对泛型类使用上下文序列化 {id=serialize-generic-classes-contextually}

要对泛型类使用上下文序列化，可以在 `SerializersModule` 中注册一个函数。
该函数接收泛型的各个类型实参所对应的序列化器，并在运行时创建相应的序列化器。

由于[泛型的类型实参可能不同](#create-a-custom-serializer-for-generic-types)，不能让泛型类的所有实例共用同一个序列化器实例。
例如，以下做法只适用于 `Box<Int>`，不适用于 `Box<String>` 等其他类型。

```kotlin
val incorrectModule = SerializersModule {
    // This only works for Box<Int>, but not for Box<String> or other types
    contextual(BoxSerializer(Int.serializer()))
}
```

应当注册一个函数，根据类型实参对应的序列化器，为 `Box<T>` 等泛型类型创建相应的序列化器。
示例如下。

```kotlin
val correctModule = SerializersModule {
    // args[0] is the serializer for T,
    // for example Int.serializer() or String.serializer()
    contextual(Box::class) { args -> BoxSerializer(args[0]) }
}
```

> 可以使用 `plus` 操作符合并多个 `SerializersModule` 实例，例如分别为泛型类和非泛型类创建的模块。
> 详情请参阅[合并多个 `SerializersModule` 实例](serialization-polymorphism.md#merge-multiple-serializersmodule-instances)。
>
{style="tip"}

## 下一步 {id=what-s-next}

* 了解如何通过修改 JSON 元素树来[转换 JSON 结构](serialization-transform-json.md)，无需创建自定义序列化器。
* 阅读[自定义序列化格式](serialization-custom-formats.md)，学习如何创建自己的格式。
* 探索 [CBOR](serialization-cbor.md) 和 [ProtoBuf](serialization-protobuf.md) 等实验性序列化格式。
