[//]: # (title: 自定义序列化格式)
<primary-label ref="experimental-general"/>

[//]: # (description: 学习如何为 Kotlin 序列化创建自定义格式，包括实现编码器和解码器、进行顺序解码以及支持格式专用类型。)

JSON 是 Kotlin 序列化目前唯一的稳定格式。
Kotlin 序列化还为 [CBOR](serialization-cbor.md) 和 [ProtoBuf](serialization-protobuf.md) 两种二进制格式以及 [`Properties`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-properties/kotlinx.serialization.properties/-properties/) 格式提供了实验性支持。其中，`Properties` 格式将类实例表示为以 `String` 为键的扁平映射。

这些实验性格式的实现已达到生产环境的质量要求，但未来版本可能会改变其默认序列化行为。
在表示 Kotlin 数据时，各种格式也可能有各自的限制。

如果这些格式都无法满足需求，可以创建自定义格式，控制值和数据结构的编码与解码方式。

## 创建自定义格式 {id=create-custom-formats}

要为 Kotlin 序列化创建自定义格式，
请实现 [`Encoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-encoder/) 和 [`Decoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-decoder/) 接口。
序列化器通过这些接口的实现对值进行编码和解码。

对类实例、集合等结构化的值进行编码或解码时，序列化器会调用相应实现的 [`beginStructure()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-encoder/begin-structure.html) 函数。
该函数返回 [`CompositeEncoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-encoder/) 或 [`CompositeDecoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/) 接口的实例。通过这些接口提供的函数，可以逐个编码或解码属性和元素。

`Encoder` 和 `Decoder` 接口包含大量成员。借助 [`AbstractEncoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-abstract-encoder/) 和 [`AbstractDecoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-abstract-decoder/) 类可以简化自定义编码器和解码器的实现。
这两个类分别实现了 `Encoder` 和 `CompositeEncoder`、`Decoder` 和 `CompositeDecoder` 接口。因此对于简单格式，你可以用同一个类处理原始值和结构化的值。

`AbstractEncoder` 类为 [`encodeString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-abstract-encoder/encode-string.html) 等大多数编码函数提供了默认实现。
这些实现将编码工作委托给 [`encodeValue(value: Any)`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-abstract-encoder/encode-value.html) 函数。
因此，只需重写 `encodeValue()` 函数，就能实现一个具备基本功能的自定义格式。

下文将使用这些 API 创建一个自定义格式，先将值编码到列表，再从列表中解码，随后逐步增加对顺序解码、集合和空值的支持。

### 创建基本编码器 {id=create-a-basic-encoder}

要创建自定义编码器，可以继承 `AbstractEncoder` 类。
这样只需重写默认实现，无需从头实现 `Encoder` 和 `CompositeEncoder` 接口。

创建基本编码器的步骤如下。

1. 创建一个继承 `AbstractEncoder` 的类，用于定义自定义序列化逻辑。

    ```kotlin
    @ExperimentalSerializationApi
    class ListEncoder : AbstractEncoder() {
        val list = mutableListOf<Any>()

        override val serializersModule: SerializersModule = EmptySerializersModule()
    }
    ```

2. 在 `ListEncoder` 类中重写 `encodeValue()`，定义编码器如何处理每个值。

    ```kotlin
        override fun encodeValue(value: Any) {
            list.add(value)
        }
    ```

3. 创建一个使用该编码器序列化值的函数。

    ```kotlin
    @ExperimentalSerializationApi
    fun <T> encodeToList(serializer: SerializationStrategy<T>, value: T): List<Any> {
        val encoder = ListEncoder()
        encoder.encodeSerializableValue(serializer, value)
        return encoder.list
    }
    ```

4. 添加一个内联重载，在其中使用具化类型参数调用 `serializer()`，这样调用方就无需显式传入序列化器。

    ```kotlin
    @ExperimentalSerializationApi
    inline fun <reified T> encodeToList(value: T) = encodeToList(serializer(), value)
    ```

> 编码器通常还会被应用程序的其他部分调用，
> 因此建议将 `@ExperimentalSerializationApi` 注解传递给调用方，避免仅在个别函数内部选择启用该 API。
>
{style="note"}

以下是一个最小示例。它按序列化顺序将对象图中的原始值编码为扁平列表。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.modules.*

// Creates a custom encoder that stores serialized values in a list
@ExperimentalSerializationApi
class ListEncoder : AbstractEncoder() {
    val list = mutableListOf<Any>()

    override val serializersModule: SerializersModule = EmptySerializersModule()

    // Stores each encoded value
    override fun encodeValue(value: Any) {
        list.add(value)
    }
}

// Encodes a value and returns the collected values as a list
@ExperimentalSerializationApi
fun <T> encodeToList(serializer: SerializationStrategy<T>, value: T): List<Any> {
    val encoder = ListEncoder()
    encoder.encodeSerializableValue(serializer, value)
    return encoder.list
}

// Provides a type-safe, inline overload for convenience
@ExperimentalSerializationApi
inline fun <reified T> encodeToList(value: T) = encodeToList(serializer(), value)

@Serializable
data class Project(val name: String, val owner: User, val votes: Int)

@Serializable
data class User(val name: String)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", User("kotlin"), 9000)
    println(encodeToList(data))
    // [kotlinx.serialization, kotlin, 9000]
}
```
{kotlin-runnable="true"}

从输出可以看出，编码器按序列化顺序将所有值收集到一个扁平列表中。
如果需要以统一的方式处理这些值，例如计算哈希值或摘要，这种做法就很有用。

### 创建基本解码器 {id=create-a-basic-decoder}

要创建自定义解码器，可以继承 `AbstractDecoder` 类。
这样只需重写默认实现，无需从头实现 `Decoder` 和 `CompositeDecoder` 接口。

创建基本解码器的步骤如下。

1. 创建一个继承 `AbstractDecoder` 的类，用于定义自定义反序列化逻辑。

    ```kotlin
    @ExperimentalSerializationApi
    class ListDecoder(val list: ArrayDeque<Any>) : AbstractDecoder() {
        private var elementIndex = 0

        override val serializersModule: SerializersModule = EmptySerializersModule()
    }
    ```

2. 在 `ListDecoder` 类中重写 [`decodeValue()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-abstract-decoder/decode-value.html) 函数，定义解码器如何反序列化值。

    ```kotlin
        override fun decodeValue(): Any = list.removeFirst()
    ```

3. 重写 [`decodeElementIndex()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/decode-element-index.html) 函数，返回下一个待解码元素的索引。整个结构解码完毕后，返回 `DECODE_DONE`。

    ```kotlin
        override fun decodeElementIndex(descriptor: SerialDescriptor): Int {
            if (elementIndex == descriptor.elementsCount) return CompositeDecoder.DECODE_DONE
            return elementIndex++
        }
    ```

   这种格式按序列化顺序反序列化各个值，因此只需一个简单的 `elementIndex` 计数器即可跟踪进度。
   更复杂的格式通常需要额外的逻辑来确定下一个待解码的元素。

   > 要了解自定义序列化器如何使用 `decodeElementIndex()` 函数返回的元素索引，请参阅[创建自定义复合序列化器](serialization-create-and-use-serializers.md#create-a-custom-composite-serializer)。
   >
   {style="tip"}

4. 重写 [`beginStructure()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-abstract-decoder/begin-structure.html) 函数，为每个嵌套结构创建新的解码器。这样，递归解码的每个结构都能独立维护自己的 `elementIndex` 状态。

    ```kotlin
        override fun beginStructure(descriptor: SerialDescriptor): CompositeDecoder =
            ListDecoder(list)
    ```

5. 创建一个使用该解码器反序列化值的函数。

    ```kotlin
    @ExperimentalSerializationApi
    fun <T> decodeFromList(list: List<Any>, deserializer: DeserializationStrategy<T>): T {
        val decoder = ListDecoder(ArrayDeque(list))
        return decoder.decodeSerializableValue(deserializer)
    }
    ```

6. 添加一个内联重载，简化反序列化时的调用。

    ```kotlin
    @ExperimentalSerializationApi
    inline fun <reified T> decodeFromList(list: List<Any>): T = decodeFromList(list, serializer())
    ```

以下完整示例将原始值列表解码，还原为对象。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.modules.*

// Creates a custom encoder that stores serialized values in a list
@ExperimentalSerializationApi
class ListEncoder : AbstractEncoder() {
    val list = mutableListOf<Any>()

    override val serializersModule: SerializersModule = EmptySerializersModule()

    // Stores each encoded value
    override fun encodeValue(value: Any) {
       list.add(value)
    }
}

// Encodes a value and returns the collected values as a list
@ExperimentalSerializationApi
fun <T> encodeToList(serializer: SerializationStrategy<T>, value: T): List<Any> {
    val encoder = ListEncoder()
    encoder.encodeSerializableValue(serializer, value)
    return encoder.list
}

// Provides a type-safe, inline version of encodeToList for convenience
@ExperimentalSerializationApi
inline fun <reified T> encodeToList(value: T) = encodeToList(serializer(), value)

//sampleStart
// Creates a custom decoder that decodes serialized values from a list
@ExperimentalSerializationApi
class ListDecoder(val list: ArrayDeque<Any>) : AbstractDecoder() {
    private var elementIndex = 0

    override val serializersModule: SerializersModule = EmptySerializersModule()

    // Returns the next value from the list
    override fun decodeValue(): Any = list.removeFirst()

    // Reports the next element index or signals that decoding is complete
    override fun decodeElementIndex(descriptor: SerialDescriptor): Int {
        if (elementIndex == descriptor.elementsCount) return CompositeDecoder.DECODE_DONE
        return elementIndex++
    }

    // Creates a new decoder for each nested structure
    override fun beginStructure(descriptor: SerialDescriptor): CompositeDecoder =
        ListDecoder(list)
}

// Deserializes an object from a list using the custom decoder
@ExperimentalSerializationApi
fun <T> decodeFromList(list: List<Any>, deserializer: DeserializationStrategy<T>): T {
    val decoder = ListDecoder(ArrayDeque(list))
    return decoder.decodeSerializableValue(deserializer)
}

// Provides a type-safe, inline version of decodeFromList for convenience
@ExperimentalSerializationApi
inline fun <reified T> decodeFromList(list: List<Any>): T = decodeFromList(list, serializer())

@Serializable
data class Project(val name: String, val owner: User, val votes: Int)

@Serializable
data class User(val name: String)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", User("kotlin"), 9000)
    val list = encodeToList(data)
    println(list)
    // [kotlinx.serialization, kotlin, 9000]

    val obj = decodeFromList<Project>(list)
    println(obj)
    // Project(name=kotlinx.serialization, owner=User(name=kotlin), votes=9000)
}
//sampleEnd
```
{kotlin-runnable="true"}

从输出可以看出，解码器按序列化顺序读取列表，重建了原始对象。

`decodeElementIndex()` 函数指出接下来要处理的属性，`beginStructure()` 函数则为嵌套对象创建独立的解码器状态。

### 使用顺序解码进行优化 {id=optimize-with-sequential-decoding}

如果格式始终按声明顺序存储值，并且不支持[跳过可选元素](serialization-create-and-use-serializers.md#encode-default-values-in-custom-serializers)，就可以使用 [`decodeSequentially()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/decode-sequentially.html) 函数优化解码过程。

当此函数返回 `true` 时，支持顺序解码的序列化器就可以依次读取各个值，无需反复请求下一个元素的索引。
这样可以提高顺序存储格式的反序列化性能。`kotlinx.serialization` 插件生成的序列化器会使用这项优化。

`decodeSequentially()` 函数返回 `true` 并不能保证所有使用该解码器的序列化器都会采用顺序解码。
因此，请确保解码器也支持通过 `decodeElementIndex()` 函数进行常规解码。

> 要了解序列化器在反序列化过程中如何使用 `decodeSequentially()` 函数，请参阅[使用顺序解码优化反序列化](serialization-create-and-use-serializers.md#optimize-deserialization-with-sequential-decoding)。
>
{style="tip"}

以下示例展示了如何将这项优化应用于自定义的 `ListDecoder`。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.modules.*

@ExperimentalSerializationApi
class ListEncoder : AbstractEncoder() {
    val list = mutableListOf<Any>()

    override val serializersModule: SerializersModule = EmptySerializersModule()

    override fun encodeValue(value: Any) {
        list.add(value)
    }
}

@ExperimentalSerializationApi
fun <T> encodeToList(serializer: SerializationStrategy<T>, value: T): List<Any> {
    val encoder = ListEncoder()
    encoder.encodeSerializableValue(serializer, value)
    return encoder.list
}

@ExperimentalSerializationApi
inline fun <reified T> encodeToList(value: T) = encodeToList(serializer(), value)

//sampleStart
@ExperimentalSerializationApi
class ListDecoder(val list: ArrayDeque<Any>) : AbstractDecoder() {
    private var elementIndex = 0

    override val serializersModule: SerializersModule = EmptySerializersModule()

    override fun decodeValue(): Any = list.removeFirst()

    // Adds support for regular decoding when a serializer doesn't use sequential decoding
    override fun decodeElementIndex(descriptor: SerialDescriptor): Int {
        if (elementIndex == descriptor.elementsCount) return CompositeDecoder.DECODE_DONE
        return elementIndex++
    }

    override fun beginStructure(descriptor: SerialDescriptor): CompositeDecoder =
        ListDecoder(list)

    // Enables sequential decoding for serializers that support it
    override fun decodeSequentially(): Boolean = true
}

//sampleEnd
@ExperimentalSerializationApi
fun <T> decodeFromList(list: List<Any>, deserializer: DeserializationStrategy<T>): T {
    val decoder = ListDecoder(ArrayDeque(list))
    return decoder.decodeSerializableValue(deserializer)
}

@ExperimentalSerializationApi
inline fun <reified T> decodeFromList(list: List<Any>): T = decodeFromList(list, serializer())

@Serializable
data class Project(val name: String, val owner: User, val votes: Int)

@Serializable
data class User(val name: String)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", User("kotlin"), 9000)
    val list = encodeToList(data)
    println(list)
    // [kotlinx.serialization, kotlin, 9000]

    val obj = decodeFromList<Project>(list)
    println(obj)
    // Project(name=kotlinx.serialization, owner=User(name=kotlin), votes=9000)
}
```
{kotlin-runnable="true"}

在此示例中，`ListDecoder` 重写了 `decodeSequentially()` 函数，使其返回 `true`。
这样，支持顺序解码的序列化器就可以直接按声明顺序读取各个值，无需逐一查询元素索引。

### 添加对集合的支持 {id=add-collection-support}

基本的自定义格式可以逐个编码集合元素，但解码时还需要知道集合包含多少个元素。

要在自定义格式中支持集合，请将集合大小和元素一起编码，以便解码器判断集合在哪里结束。

1. 在编码器中实现 [`beginCollection()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-encoder/begin-collection.html) 函数，处理集合大小。
2. 如果编码器无需维护集合专用的额外状态，直接从 `beginCollection()` 函数返回当前编码器实例即可。
3. 在解码器中实现 [`decodeCollectionSize()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-composite-decoder/decode-collection-size.html) 函数，在反序列化时解码并保存集合大小。
4. 如果格式将集合大小存储在元素之前，而且按顺序读取各个值，就让 `decodeSequentially()` 函数返回 `true`。

以下完整示例为 `ListEncoder` 添加了对集合的支持。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.modules.*

@ExperimentalSerializationApi
fun <T> encodeToList(serializer: SerializationStrategy<T>, value: T): List<Any> {
   val encoder = ListEncoder()
   encoder.encodeSerializableValue(serializer, value)
   return encoder.list
}

@ExperimentalSerializationApi
inline fun <reified T> encodeToList(value: T) = encodeToList(serializer(), value)

@ExperimentalSerializationApi
fun <T> decodeFromList(list: List<Any>, deserializer: DeserializationStrategy<T>): T {
   val decoder = ListDecoder(ArrayDeque(list))
   return decoder.decodeSerializableValue(deserializer)
}

@ExperimentalSerializationApi
inline fun <reified T> decodeFromList(list: List<Any>): T = decodeFromList(list, serializer())

@Serializable
data class Project(val name: String, val owners: List<User>, val votes: Int)

@Serializable
data class User(val name: String)

//sampleStart
@ExperimentalSerializationApi
class ListEncoder : AbstractEncoder() {
    val list = mutableListOf<Any>()

    override val serializersModule: SerializersModule = EmptySerializersModule()

    override fun encodeValue(value: Any) {
        list.add(value)
    }

    // Stores the collection size before its elements
    override fun beginCollection(descriptor: SerialDescriptor, collectionSize: Int): CompositeEncoder {
        encodeInt(collectionSize)
        // Returns the same encoder because no additional collection-specific state is required
        return this
    }
}

@ExperimentalSerializationApi
class ListDecoder(val list: ArrayDeque<Any>, var elementsCount: Int = 0) : AbstractDecoder() {
    private var elementIndex = 0

    override val serializersModule: SerializersModule = EmptySerializersModule()

    override fun decodeValue(): Any = list.removeFirst()

    override fun decodeElementIndex(descriptor: SerialDescriptor): Int {
        if (elementIndex == elementsCount) return CompositeDecoder.DECODE_DONE
        return elementIndex++
    }

    override fun beginStructure(descriptor: SerialDescriptor): CompositeDecoder =
        ListDecoder(list, descriptor.elementsCount)

    // Signals that values are decoded in order because the collection size is known in advance
    override fun decodeSequentially(): Boolean = true

    // Decodes and stores the collection size before reading the collection elements
    override fun decodeCollectionSize(descriptor: SerialDescriptor): Int =
        decodeInt().also { elementsCount = it }
}

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", listOf(User("kotlin"), User("jetbrains")), 9000)
    val list = encodeToList(data)
    println(list)
    // [kotlinx.serialization, 2, kotlin, jetbrains, 9000]

    val obj = decodeFromList<Project>(list)
    println(obj)
    // Project(name=kotlinx.serialization, owners=[User(name=kotlin), User(name=jetbrains)], votes=9000)
}
//sampleEnd
```
{kotlin-runnable="true"}

在此示例中，编码后的列表在集合元素之前记录了集合大小，因此解码器可以正确解码集合。

### 添加对空值的支持 {id=add-null-support}

要在自定义格式中支持空值，需要有办法区分 `null` 和普通值。

通常的做法是在每个可空值之前添加一个空值标记，以区分 `null` 和实际数据。

要在自定义格式中支持空值，请按以下步骤操作。

1. 在编码器中重写 [`encodeNull()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-abstract-encoder/encode-null.html)，指定如何标记 `null` 值。
2. 在编码器中重写 [`encodeNotNullMark()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-encoder/encode-not-null-mark.html)，标记非空值。
3. 在解码器中重写 [`decodeNotNullMark()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-decoder/decode-not-null-mark.html)，在解码值之前检查该标记。

以下示例为 `ListEncoder` 和 `ListDecoder` 的实现添加了对 `null` 的支持。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.modules.*

@ExperimentalSerializationApi
fun <T> encodeToList(serializer: SerializationStrategy<T>, value: T): List<Any> {
   val encoder = ListEncoder()
   encoder.encodeSerializableValue(serializer, value)
   return encoder.list
}

@ExperimentalSerializationApi
inline fun <reified T> encodeToList(value: T) = encodeToList(serializer(), value)

@ExperimentalSerializationApi
fun <T> decodeFromList(list: List<Any>, deserializer: DeserializationStrategy<T>): T {
   val decoder = ListDecoder(ArrayDeque(list))
   return decoder.decodeSerializableValue(deserializer)
}

@ExperimentalSerializationApi
inline fun <reified T> decodeFromList(list: List<Any>): T = decodeFromList(list, serializer())

@Serializable
data class Project(val name: String, val owner: User?, val votes: Int?)

@Serializable
data class User(val name: String)

//sampleStart
@ExperimentalSerializationApi
class ListEncoder : AbstractEncoder() {
    val list = mutableListOf<Any>()

    override val serializersModule: SerializersModule = EmptySerializersModule()

    override fun encodeValue(value: Any) {
        list.add(value)
    }

    override fun beginCollection(descriptor: SerialDescriptor, collectionSize: Int): CompositeEncoder {
        encodeInt(collectionSize)
        return this
    }

    // Represents null values as NULL
    override fun encodeNull() = encodeValue("NULL")

    // Marks a value as non-null with "!!"
    override fun encodeNotNullMark() = encodeValue("!!")
}

@ExperimentalSerializationApi
class ListDecoder(val list: ArrayDeque<Any>, var elementsCount: Int = 0) : AbstractDecoder() {
    private var elementIndex = 0

    override val serializersModule: SerializersModule = EmptySerializersModule()

    override fun decodeValue(): Any = list.removeFirst()

    override fun decodeElementIndex(descriptor: SerialDescriptor): Int {
        if (elementIndex == elementsCount) return CompositeDecoder.DECODE_DONE
        return elementIndex++
    }

    override fun beginStructure(descriptor: SerialDescriptor): CompositeDecoder =
        ListDecoder(list, descriptor.elementsCount)

    override fun decodeSequentially(): Boolean = true

    override fun decodeCollectionSize(descriptor: SerialDescriptor): Int =
        decodeInt().also { elementsCount = it }

    // Checks if the next value is "NULL" to determine whether the next nullable value is null
    override fun decodeNotNullMark(): Boolean = decodeString() != "NULL"
}

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", User("kotlin"), null)
    val list = encodeToList(data)
    println(list)
    // [kotlinx.serialization, !!, kotlin, NULL]

    val obj = decodeFromList<Project>(list)
    println(obj)
    // Project(name=kotlinx.serialization, owner=User(name=kotlin), votes=null)
}
//sampleEnd
```
{kotlin-runnable="true"}

在此示例中，编码器会在非空值之前写入 `!!`，遇到 `null` 值则写入 `NULL`。
解码器通过检查这些标记，决定是继续解码一个值，还是直接返回 `null`。

### 创建紧凑的二进制格式 {id=create-a-compact-binary-format}

二进制格式通常能紧凑地表示数据，适合需要尽量减少存储量或传输量的场景。

自定义二进制格式可以让你从底层控制数据的序列化和反序列化方式，
从而灵活地优化性能，并与其他系统保持兼容。

在 Kotlin 序列化中，可以借助
[`java.io.DataOutput`](https://docs.oracle.com/javase/8/docs/api/java/io/DataOutput.html) 和 [`java.io.DataInput`](https://docs.oracle.com/javase/8/docs/api/java/io/DataInput.html) 接口的实现创建自定义二进制格式。

下面展示如何使用 `DataOutput` 和 `DataInput`，将 [`ListEncoder`](#create-a-basic-encoder) 和 [`ListDecoder`](#create-a-basic-decoder) 的实现改造成紧凑的二进制格式。

1. 重写各个原始类型对应的编码函数，例如对整数重写 `encodeInt()`，对字符串重写 `encodeString()`。
   这些针对特定类型的编码函数可以[避免装箱](numbers.md#boxing-and-caching-numbers-on-the-jvm)，还允许你定义每种[原始类型](serialization-serialize-builtin-types.md#basic-types)的二进制表示。
   在此示例中，各个值会直接编码并写入 `DataOutput` 流。

    ```kotlin
        override fun encodeBoolean(value: Boolean) = output.writeByte(if (value) 1 else 0)
        override fun encodeByte(value: Byte) = output.writeByte(value.toInt())
        override fun encodeShort(value: Short) = output.writeShort(value.toInt())
        override fun encodeInt(value: Int) = output.writeInt(value)
        override fun encodeLong(value: Long) = output.writeLong(value)
        override fun encodeFloat(value: Float) = output.writeFloat(value)
        override fun encodeDouble(value: Double) = output.writeDouble(value)
        override fun encodeChar(value: Char) = output.writeChar(value.code)
        override fun encodeString(value: String) = output.writeUTF(value)
        override fun encodeEnum(enumDescriptor: SerialDescriptor, index: Int) = output.writeInt(index)
    ```

2. 实现各个原始类型对应的解码函数，例如 `decodeInt()` 和 `decodeString()`。
   这样，解码器就可以直接从 `DataInput` 流中解码各个值，重建原始数据结构。

    ```kotlin
        override fun decodeBoolean(): Boolean = input.readByte().toInt() != 0
        override fun decodeByte(): Byte = input.readByte()
        override fun decodeShort(): Short = input.readShort()
        override fun decodeInt(): Int = input.readInt()
        override fun decodeLong(): Long = input.readLong()
        override fun decodeFloat(): Float = input.readFloat()
        override fun decodeDouble(): Double = input.readDouble()
        override fun decodeChar(): Char = input.readChar()
        override fun decodeString(): String = input.readUTF()
        override fun decodeEnum(enumDescriptor: SerialDescriptor): Int = input.readInt()
    ```

3. 使用这些类按二进制格式序列化和反序列化 Kotlin 对象。

    ```kotlin
    import kotlinx.serialization.*
    import kotlinx.serialization.Serializable
    import kotlinx.serialization.descriptors.*
    import kotlinx.serialization.encoding.*
    import kotlinx.serialization.modules.*
    import java.io.*

    @ExperimentalSerializationApi
    class DataOutputEncoder(val output: DataOutput) : AbstractEncoder() {
        override val serializersModule: SerializersModule = EmptySerializersModule()

        // Encodes primitive values directly in binary form
        override fun encodeBoolean(value: Boolean) = output.writeByte(if (value) 1 else 0)
        override fun encodeByte(value: Byte) = output.writeByte(value.toInt())
        override fun encodeShort(value: Short) = output.writeShort(value.toInt())
        override fun encodeInt(value: Int) = output.writeInt(value)
        override fun encodeLong(value: Long) = output.writeLong(value)
        override fun encodeFloat(value: Float) = output.writeFloat(value)
        override fun encodeDouble(value: Double) = output.writeDouble(value)
        override fun encodeChar(value: Char) = output.writeChar(value.code)
        override fun encodeString(value: String) = output.writeUTF(value)
        override fun encodeEnum(enumDescriptor: SerialDescriptor, index: Int) = output.writeInt(index)

        override fun beginCollection(descriptor: SerialDescriptor, collectionSize: Int): CompositeEncoder {
            encodeInt(collectionSize)
            return this
        }

        override fun encodeNull() = encodeBoolean(false)
        override fun encodeNotNullMark() = encodeBoolean(true)
    }

    @ExperimentalSerializationApi
    fun <T> encodeTo(output: DataOutput, serializer: SerializationStrategy<T>, value: T) {
        val encoder = DataOutputEncoder(output)
        encoder.encodeSerializableValue(serializer, value)
    }

    @ExperimentalSerializationApi
    inline fun <reified T> encodeTo(output: DataOutput, value: T) = encodeTo(output, serializer(), value)

    @ExperimentalSerializationApi
    class DataInputDecoder(val input: DataInput, var elementsCount: Int = 0) : AbstractDecoder() {
        private var elementIndex = 0
        override val serializersModule: SerializersModule = EmptySerializersModule()

        // Decodes primitive values directly from binary form
        override fun decodeBoolean(): Boolean = input.readByte().toInt() != 0
        override fun decodeByte(): Byte = input.readByte()
        override fun decodeShort(): Short = input.readShort()
        override fun decodeInt(): Int = input.readInt()
        override fun decodeLong(): Long = input.readLong()
        override fun decodeFloat(): Float = input.readFloat()
        override fun decodeDouble(): Double = input.readDouble()
        override fun decodeChar(): Char = input.readChar()
        override fun decodeString(): String = input.readUTF()
        override fun decodeEnum(enumDescriptor: SerialDescriptor): Int = input.readInt()

        override fun decodeElementIndex(descriptor: SerialDescriptor): Int {
            if (elementIndex == elementsCount) return CompositeDecoder.DECODE_DONE
            return elementIndex++
        }

        override fun beginStructure(descriptor: SerialDescriptor): CompositeDecoder =
            DataInputDecoder(input, descriptor.elementsCount)

        override fun decodeSequentially(): Boolean = true

        override fun decodeCollectionSize(descriptor: SerialDescriptor): Int =
            decodeInt().also { elementsCount = it }

        override fun decodeNotNullMark(): Boolean = decodeBoolean()
    }

    @ExperimentalSerializationApi
    fun <T> decodeFrom(input: DataInput, deserializer: DeserializationStrategy<T>): T {
        val decoder = DataInputDecoder(input)
        return decoder.decodeSerializableValue(deserializer)
    }

    @ExperimentalSerializationApi
    inline fun <reified T> decodeFrom(input: DataInput): T = decodeFrom(input, serializer())

    fun ByteArray.toAsciiHexString() = joinToString("") {
        if (it in 32..127) it.toInt().toChar().toString() else
            "{${it.toUByte().toString(16).padStart(2, '0').uppercase()}}"
    }
    //sampleStart
    @Serializable
    data class Project(val name: String, val language: String)

    @OptIn(ExperimentalSerializationApi::class)
    fun main() {
        val data = Project("kotlinx.serialization", "Kotlin")
        // Encodes the object to the custom binary format
        val output = ByteArrayOutputStream()
        encodeTo(DataOutputStream(output), data)

        val bytes = output.toByteArray()
        println(bytes.toAsciiHexString())
        // {00}{15}kotlinx.serialization{00}{06}Kotlin

        // Decodes the object from the custom binary format
        val input = ByteArrayInputStream(bytes)
        val obj = decodeFrom<Project>(DataInputStream(input))
        println(obj)
        // Project(name=kotlinx.serialization, language=Kotlin)
    }
    //sampleEnd
    ```
    {kotlin-runnable="true"}

在此示例中，自定义格式只将需要序列化的值编码为二进制数据，不写入键或属性名，然后再将这些数据解码为 `Project` 对象。
如果既需要紧凑的数据表示，又需要精确控制二进制编码，就可以在此基础上调整格式。

### 添加对格式专用类型的支持 {id=add-support-for-format-specific-types}

自定义格式还可以支持无法直接映射到标准原始类型编码函数的类型。

要支持这些类型，请重写编码器的 `encodeSerializableValue()` 函数和解码器的 `decodeSerializableValue()` 函数。
这样就可以为格式专用类型[定义自定义序列化逻辑](#create-custom-formats)，
高效而灵活地处理非标准的数据表示。

要正确识别类型，请将 `serializer.descriptor` 属性与目标类型的序列化器描述符进行比较，避免仅凭值的运行时类型判断。
这样，即使某个类型使用自定义序列化器，或与其他类型共用同一种底层表示，也能保留声明的序列化形式。

下面在[紧凑二进制格式示例](#create-a-compact-binary-format)的基础上，为 `ByteArray` 类型添加专门的支持。

1. 获取格式专用类型的序列化器，以便编码器通过描述符识别该类型。

    ```kotlin
    private val byteArraySerializer = serializer<ByteArray>()
    ```

    > 使用内置的 [`ByteArraySerializer()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.builtins/-byte-array-serializer.html) 函数也可以达到类似效果。
    >
    {style="tip"}

2. 在编码器中重写 `encodeSerializableValue()` 函数，通过描述符识别 `ByteArray` 值，并采用专门的编码方式。
   然后定义辅助函数来编码字节数组。

   ```kotlin
   override fun <T> encodeSerializableValue(serializer: SerializationStrategy<T>, value: T) {
       if (serializer.descriptor == byteArraySerializer.descriptor)
           encodeByteArray(value as ByteArray)
       else
           super.encodeSerializableValue(serializer, value)
   }

   // Encodes a ByteArray using a compact representation for its size
   private fun encodeByteArray(bytes: ByteArray) {
       encodeCompactSize(bytes.size)
       output.write(bytes)
   }

   // Encodes sizes up to 254 in a single byte
   private fun encodeCompactSize(value: Int) {
       if (value < 0xff) {
           output.writeByte(value)
       } else {
           output.writeByte(0xff)
           output.writeInt(value)
       }
   }
   ```

3. 在解码器中重写 [`decodeSerializableValue()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.encoding/-decoder/decode-serializable-value.html) 函数，通过描述符识别 `ByteArray` 值，并按相应的紧凑长度编码格式进行反序列化。

   ```kotlin
       @Suppress("UNCHECKED_CAST")
       override fun <T> decodeSerializableValue(deserializer: DeserializationStrategy<T>, previousValue: T?): T =
           if (deserializer.descriptor == byteArraySerializer.descriptor)
               decodeByteArray() as T
           else
               super.decodeSerializableValue(deserializer, previousValue)

       // Decodes ByteArray data
       private fun decodeByteArray(): ByteArray {
           val bytes = ByteArray(decodeCompactSize())
           input.readFully(bytes)
           return bytes
       }

       // Decodes size efficiently using a compact format
       private fun decodeCompactSize(): Int {
           val byte = input.readByte().toInt() and 0xff
           if (byte < 0xff) return byte
           return input.readInt()
       }
   ```
   {collapsible="true" default-state="expanded" collapsed-title="override fun <T> decodeSerializableValue(deserializer: DeserializationStrategy<T>, previousValue: T?)"}

4. 序列化和反序列化包含 `ByteArray` 数据的对象。

   ```kotlin
   @Serializable
   data class Project(val name: String, val attachment: ByteArray)

   @OptIn(ExperimentalSerializationApi::class)
   fun main() {
       val data = Project("kotlinx.serialization", byteArrayOf(0x0A, 0x0B, 0x0C, 0x0D))
       val output = ByteArrayOutputStream()
       encodeTo(DataOutputStream(output), data)
       val bytes = output.toByteArray()
       println(bytes.toAsciiHexString())
       // {00}{15}kotlinx.serialization{04}{0A}{0B}{0C}{0D}

       val input = ByteArrayInputStream(bytes)
       val obj = decodeFrom<Project>(DataInputStream(input))
       println(obj)
       // Project(name=kotlinx.serialization, attachment=[10, 11, 12, 13])
   }
   ```
   {collapsible="true" default-state="expanded" collapsed-title="data class Project(val name: String, val attachment: ByteArray)"}

以下完整示例使用专门的编码和解码逻辑，序列化和反序列化含有 `ByteArray` 属性的类实例。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.Serializable
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.modules.*
import kotlinx.serialization.encoding.*
import java.io.*

// Declares the serializer used to detect ByteArray by descriptor
private val byteArraySerializer = serializer<ByteArray>()

@ExperimentalSerializationApi
class DataOutputEncoder(val output: DataOutput) : AbstractEncoder() {
    override val serializersModule: SerializersModule = EmptySerializersModule()

    // These functions encode the primitive types
    override fun encodeBoolean(value: Boolean) = output.writeByte(if (value) 1 else 0)
    override fun encodeByte(value: Byte) = output.writeByte(value.toInt())
    override fun encodeShort(value: Short) = output.writeShort(value.toInt())
    override fun encodeInt(value: Int) = output.writeInt(value)
    override fun encodeLong(value: Long) = output.writeLong(value)
    override fun encodeFloat(value: Float) = output.writeFloat(value)
    override fun encodeDouble(value: Double) = output.writeDouble(value)
    override fun encodeChar(value: Char) = output.writeChar(value.code)
    override fun encodeString(value: String) = output.writeUTF(value)
    override fun encodeEnum(enumDescriptor: SerialDescriptor, index: Int) = output.writeInt(index)

    override fun beginCollection(descriptor: SerialDescriptor, collectionSize: Int): CompositeEncoder {
        encodeInt(collectionSize)
        return this
    }

    override fun encodeNull() = encodeBoolean(false)
    override fun encodeNotNullMark() = encodeBoolean(true)

    // Detects ByteArray by descriptor and uses a specialized encoding path
    override fun <T> encodeSerializableValue(serializer: SerializationStrategy<T>, value: T) {
        if (serializer.descriptor == byteArraySerializer.descriptor)
            encodeByteArray(value as ByteArray)
        else
            super.encodeSerializableValue(serializer, value)
    }

    // Encodes a ByteArray with a compact size representation
    private fun encodeByteArray(bytes: ByteArray) {
        encodeCompactSize(bytes.size)
        output.write(bytes)
    }

    // Encodes sizes up to 254 in a single byte
    private fun encodeCompactSize(value: Int) {
        if (value < 0xff) {
            output.writeByte(value)
        } else {
            output.writeByte(0xff)
            output.writeInt(value)
        }
    }
}

@ExperimentalSerializationApi
fun <T> encodeTo(output: DataOutput, serializer: SerializationStrategy<T>, value: T) {
    val encoder = DataOutputEncoder(output)
    encoder.encodeSerializableValue(serializer, value)
}

@ExperimentalSerializationApi
inline fun <reified T> encodeTo(output: DataOutput, value: T) = encodeTo(output, serializer(), value)

@ExperimentalSerializationApi
class DataInputDecoder(val input: DataInput, var elementsCount: Int = 0) : AbstractDecoder() {
    private var elementIndex = 0
    override val serializersModule: SerializersModule = EmptySerializersModule()

    // These functions decode the primitive types
    override fun decodeBoolean(): Boolean = input.readByte().toInt() != 0
    override fun decodeByte(): Byte = input.readByte()
    override fun decodeShort(): Short = input.readShort()
    override fun decodeInt(): Int = input.readInt()
    override fun decodeLong(): Long = input.readLong()
    override fun decodeFloat(): Float = input.readFloat()
    override fun decodeDouble(): Double = input.readDouble()
    override fun decodeChar(): Char = input.readChar()
    override fun decodeString(): String = input.readUTF()
    override fun decodeEnum(enumDescriptor: SerialDescriptor): Int = input.readInt()

    override fun decodeElementIndex(descriptor: SerialDescriptor): Int {
        if (elementIndex == elementsCount) return CompositeDecoder.DECODE_DONE
        return elementIndex++
    }

    override fun beginStructure(descriptor: SerialDescriptor): CompositeDecoder =
        DataInputDecoder(input, descriptor.elementsCount)

    override fun decodeSequentially(): Boolean = true

    override fun decodeCollectionSize(descriptor: SerialDescriptor): Int =
        decodeInt().also { elementsCount = it }

    override fun decodeNotNullMark(): Boolean = decodeBoolean()

    // Detects ByteArray by descriptor and uses a specialized decoding path
    @Suppress("UNCHECKED_CAST")
    override fun <T> decodeSerializableValue(deserializer: DeserializationStrategy<T>, previousValue: T?): T =
        if (deserializer.descriptor == byteArraySerializer.descriptor)
            decodeByteArray() as T
        else
            super.decodeSerializableValue(deserializer, previousValue)

    // Decodes the array size and then the byte array contents
    private fun decodeByteArray(): ByteArray {
        val bytes = ByteArray(decodeCompactSize())
        input.readFully(bytes)
        return bytes
    }

    // Decodes sizes up to 254 from a single byte
    private fun decodeCompactSize(): Int {
        val byte = input.readByte().toInt() and 0xff
        if (byte < 0xff) return byte
        return input.readInt()
    }
}

@ExperimentalSerializationApi
fun <T> decodeFrom(input: DataInput, deserializer: DeserializationStrategy<T>): T {
    val decoder = DataInputDecoder(input)
    return decoder.decodeSerializableValue(deserializer)
}

@ExperimentalSerializationApi
inline fun <reified T> decodeFrom(input: DataInput): T = decodeFrom(input, serializer())

fun ByteArray.toAsciiHexString() = joinToString("") {
    if (it in 32..127) it.toInt().toChar().toString() else
        "{${it.toUByte().toString(16).padStart(2, '0').uppercase()}}"
}

@Serializable
data class Project(val name: String, val attachment: ByteArray)

//sampleStart
@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", byteArrayOf(0x0A, 0x0B, 0x0C, 0x0D))
    val output = ByteArrayOutputStream()
    encodeTo(DataOutputStream(output), data)
    val bytes = output.toByteArray()
    println(bytes.toAsciiHexString())
    // {00}{15}kotlinx.serialization{04}{0A}{0B}{0C}{0D}

    val input = ByteArrayInputStream(bytes)
    val obj = decodeFrom<Project>(DataInputStream(input))
    println(obj)
    // Project(name=kotlinx.serialization, attachment=[10, 11, 12, 13])
}
//sampleEnd
```
{kotlin-runnable="true"}

### 定义格式专用的 `@Serializable` 注解 {id=define-a-format-specific-serializable-annotation}

可以使用 [`@MetaSerializable`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-meta-serializable/) 注解定义格式专用的 `@Serializable` 注解。
在类上使用这种专用注解替代 `@Serializable`，既能让类支持序列化，又能将注解数据包含在生成的序列描述符中。

以下示例定义了一个 `@BinarySerializable` 注解。

```kotlin
import kotlinx.serialization.ExperimentalSerializationApi
import kotlinx.serialization.MetaSerializable

//sampleStart
@OptIn(ExperimentalSerializationApi::class)
// Defines a format-specific annotation that makes annotated classes serializable
@MetaSerializable
@Target(AnnotationTarget.CLASS)
annotation class BinarySerializable(val typeId: Int)

@BinarySerializable(typeId = 1)
data class Project(val name: String, val language: String)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    // The serialization plugin generates a serializer for Project
    // in the same way as for a class annotated with @Serializable
    val descriptor = Project.serializer().descriptor

    // Retrieves the class identifier from the annotation in the serial descriptor
    val typeId = descriptor.annotations
        .filterIsInstance<BinarySerializable>()
        .first()
        .typeId

    println(typeId)
    // 1
}
//sampleEnd
```
{kotlin-runnable="true"}

## 下一步 {id=what-s-next}

* 学习如何以 [CBOR 格式](serialization-cbor.md)序列化数据。
* 阅读 [ProtoBuf 格式](serialization-protobuf.md)，了解 Protocol Buffers 序列化。
