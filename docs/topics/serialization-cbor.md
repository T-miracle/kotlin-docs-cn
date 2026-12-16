[//]: # (title: CBOR 格式)
<primary-label ref="experimental-general"/>

简明二进制对象表示（[CBOR](https://datatracker.ietf.org/doc/html/rfc8949)）是一种紧凑的二进制格式，扩展了 JSON 数据模型。

## 添加 CBOR 依赖项 {id=add-dependencies-for-cbor}

要在项目中使用 CBOR，请在构建文件中添加对 CBOR 序列化库的依赖。

<tabs group="build-script">
<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle(.kts)
dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-serialization-cbor:%serializationVersion%")
}
```

</tab>

<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-serialization-cbor</artifactId>
        <version>%serializationVersion%</version>
    </dependency>
</dependencies>
```

</tab>
</tabs>

## 使用 CBOR 进行二进制序列化 {id=use-cbor-for-binary-serialization}

[`Cbor`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor/) 类提供两个函数。

* [`encodeToByteArray()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/encode-to-byte-array.html) 将对象序列化为字节数组。
* [`decodeFromByteArray()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/decode-from-byte-array.html) 从字节数组反序列化对象。

以下示例将 `Project` 对象序列化为字节数组，再通过反序列化将其还原。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.cbor.*

fun ByteArray.toAsciiHexString() = joinToString("") {
    // Converts bytes in the printable ASCII range to characters
    // and other bytes to hex values
    if (it in 32..126) it.toInt().toChar().toString() else
        "{${it.toUByte().toString(16).padStart(2, '0').uppercase()}}"
}

@Serializable
data class Project(val name: String, val language: String)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", "Kotlin")

    // Serializes the object to a CBOR byte array
    val bytes = Cbor.encodeToByteArray(data)

    // Converts the byte array to a human-readable hex string
    println(bytes.toAsciiHexString())
    // {BF}dnameukotlinx.serializationhlanguagefKotlin{FF}

    // Deserializes the byte array back to an object
    val obj = Cbor.decodeFromByteArray<Project>(bytes)
    println(obj)
    // Project(name=kotlinx.serialization, language=Kotlin)
}
```

为方便阅读，本例以混合形式输出编码后的字节。可打印的 ASCII 字节显示为字符，不可打印的字节显示为十六进制值。

以下是同一输出的完整 [CBOR 十六进制表示](http://cbor.me/)。

```none
Hex code                                             | CBOR type    | Description
-----------------------------------------------------|--------------|------------------------------------
BF                                                   | map(*)       | Start of a CBOR map
├── 64                                               | text(4)      | Length of the string
│   └── 6E616D65                                     | string       | The string "name"
├── 75                                               | text(21)     | Length of the string
│   └── 6B6F746C696E782E73657269616C697A6174696F6E   | string       | The string "kotlinx.serialization"
├── 68                                               | text(8)      | Length of the string
│   └── 6C616E6775616765                             | string       | The string "language"
├── 66                                               | text(6)      | Length of the string
│   └── 4B6F746C696E                                 | string       | The string "Kotlin"
└── FF                                               | primitive(*) | End of the CBOR map
```

## 忽略 CBOR 中的未知键 {id=ignore-unknown-keys-in-cbor}

CBOR 常用于与[物联网（IoT）](https://en.wikipedia.org/wiki/Internet_of_things)设备通信。随着 API 演进，设备发送的数据中可能会新增属性。
默认情况下，反序列化时遇到未知键会报错。

与 [JSON](serialization-json-configuration.md#ignore-unknown-keys) 一样，将 [`ignoreUnknownKeys`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-builder/ignore-unknown-keys.html) 属性设为 `true`，即可在反序列化时忽略未知键。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.cbor.*

@Serializable
data class Project(val name: String)

@OptIn(ExperimentalSerializationApi::class)
fun main() {

    // Creates a Cbor instance that ignores unknown keys during deserialization
    val format = Cbor { ignoreUnknownKeys = true }

    // Decodes the CBOR input with an extra, unknown "language" key
    val data = format.decodeFromHexString<Project>(
        "bf646e616d65756b6f746c696e782e73657269616c697a6174696f6e686c616e6775616765664b6f746c696eff"
    )
    println(data)
    // Project(name=kotlinx.serialization)
}
```

在这段 CBOR 输入中，以下字节分别表示未知键 `"language"` 及其值。

* 未知键 `"language"`
    * `68` 表示键是长度为 8 字节的文本字符串。
        * `6c616e6775616765` 是键的内容。
* 值 `"Kotlin"`
    * `66` 表示值是长度为 6 字节的文本字符串。
        * `4b6f746c696e` 是值的内容。

```none
Hex code                                             | CBOR type    | Description
-----------------------------------------------------|--------------|------------------------------------
BF                                                   | map(*)       | Start of a CBOR map
├── 64                                               | text(4)      | Length of the string
│   └── 6E616D65                                     | string       | The string "name"
├── 75                                               | text(21)     | Length of the string
│   └── 6B6F746C696E782E73657269616C697A6174696F6E   | string       | The string "kotlinx.serialization"
├── 68                                               | text(8)      | Length of the string
│   └── 6C616E6775616765                             | string       | The string "language"
├── 66                                               | text(6)      | Length of the string
│   └── 4B6F746C696E                                 | string       | The string "Kotlin"
└── FF                                               | primitive(*) | End of the CBOR map
```
{collapsible="true" collapsed-title="完整的 CBOR 十六进制表示"}

## 自定义 CBOR 数据编码 {id=customize-cbor-data-encoding}

根据 [RFC 8949 关于主类型的规定](https://datatracker.ietf.org/doc/html/rfc8949#section-3.1)，CBOR 支持以下数据类型。

* 主类型 0 表示无符号整数。
* 主类型 1 表示负整数。
* 主类型 2 表示字节串。
* 主类型 3 表示文本字符串。
* 主类型 4 表示数据项组成的数组。
* 主类型 5 表示数据项两两配对组成的映射。
* 主类型 6 为其他主类型添加可选的语义标记。
* 主类型 7 表示浮点数、不含内容的简单数据类型以及终止码（break）。

CBOR 允许映射使用结构化的键，例如用户定义的类的实例，而 JSON 不直接支持这种键。
不过，部分 CBOR 解析器也不支持结构化键，例如 [`jackson-dataformat-cbor`](https://github.com/FasterXML/jackson-dataformats-binary)。

> 有关 JSON 中的替代做法，请参阅[允许结构化映射键](serialization-json-configuration.md#allow-structured-map-keys)。
>
{style="tip"}

### 将 `ByteArray` 属性编码为字节串 {id=encode-bytearray-properties-as-byte-strings}

你可以自定义数据在 CBOR 中的表示方式，例如使序列化结果符合外部模式的规定。
有时这样做还能减小二进制数据的体积。

默认情况下，Kotlin 的 `ByteArray` 值会编码为主类型 4，即数据项组成的数组。
要将 `ByteArray` 属性编码为主类型 2（字节串），请使用 [`@ByteString`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-byte-string/) 注解。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.cbor.*

@Serializable
data class Data(
    // Encodes the byte array as a CBOR byte string (major type 2)
    @ByteString
    val type2: ByteArray,
    // Encodes the byte array as CBOR major type 4:
    // an array of individual data items
    val type4: ByteArray
)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    // Creates a Data object with two ByteArray fields
    val data = Data(byteArrayOf(1, 2, 3, 4), byteArrayOf(5, 6, 7, 8))

    // Serializes the Data object into a CBOR byte array
    val bytes = Cbor.encodeToByteArray(data)

    println(bytes.toAsciiHexString())
    // {BF}etype2D{01}{02}{03}{04}etype4{9F}{05}{06}{07}{08}{FF}{FF}

    val obj = Cbor.decodeFromByteArray<Data>(bytes)
    println(obj)
    // Data(type2=[1, 2, 3, 4], type4=[5, 6, 7, 8])
}
```

在此示例中，各个 `ByteArray` 值前的字节不同，因为属性使用了不同的 CBOR 主类型。

以下是编码后字节数组的完整 CBOR 十六进制表示。

```none
Hex code               | CBOR type    | Description
-----------------------|--------------|-----------------------------------------
BF                     | map(*)       | Start of a CBOR map
├── 65                 | text(5)      | Length of the string
│   └── 7479706532     | string       | The property name "type2"
├── 44                 | bytes(4)     | Length of the byte string
│   └── 01020304       | byte string  | The byte string "\x01\x02\x03\x04"
├── 65                 | text(5)      | Length of the string
│   └── 7479706534     | string       | The property name "type4"
├── 9F                 | array(*)     | Start of a CBOR array
│   ├── 05             | unsigned(5)  | The unsigned integer 5
│   ├── 06             | unsigned(6)  | The unsigned integer 6
│   ├── 07             | unsigned(7)  | The unsigned integer 7
│   ├── 08             | unsigned(8)  | The unsigned integer 8
│   └── FF             | primitive(*) | End of the CBOR array
└── FF                 | primitive(*) | End of the CBOR map
```
{collapsible="true" collapsed-title="完整的 CBOR 十六进制表示"}

将 [`alwaysUseByteString`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-builder/always-use-byte-string.html) 属性设为 `true`，即可将所有 `ByteArray` 值编码为主类型 2，无需逐个为属性添加 `@ByteString` 注解。

```kotlin
val format = Cbor {
    alwaysUseByteString = true
}
```

### 将类的实例编码为 CBOR 数组 {id=encode-classes-as-cbor-arrays}

默认情况下，类的实例会序列化为 CBOR 映射，对应主类型 5。
这意味着类中的每个属性都以键值对的形式存储。

使用 [`@CborArray`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-array/) 注解可以将类的实例序列化为 CBOR 数组（主类型 4）。
这在编码 COSE 消息结构时很有用，因为 [RFC 9052](https://www.rfc-editor.org/rfc/rfc9052#section-2) 将这类结构定义为 CBOR 数组。

示例如下。

```kotlin
@Serializable
@CborArray
data class DataClass(
    val alg: Int,
    val kid: String?
)

Cbor.encodeToByteArray(DataClass(alg = -7, kid = null))
```

添加 `@CborArray` 注解后，示例中的对象编码为 CBOR 数组 `0x8226f6`。
省略该注解时，同一个对象编码为 CBOR 映射 `0xa263616c6726636b6964f6`。

### CBOR 中的确定长度编码与不定长度编码 {id=definite-length-and-indefinite-length-encoding-in-cbor}

CBOR 为映射和数组提供了[两种编码方式](https://datatracker.ietf.org/doc/html/rfc8949#section-3.2.2)，即_确定长度编码_和_不定长度编码_。

默认情况下，Kotlin 序列化使用不定长度编码。
这种编码方式不显式记录映射或数组中的元素个数，而是用终止码（`0xFF`）标记集合的末尾。

确定长度编码会省略终止字节，在映射或数组的开头写入元素个数。

使用 [`useDefiniteLengthEncoding`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-builder/use-definite-length-encoding.html) 属性可以在这两种模式之间切换。

## CBOR 中的标记与标签 {id=tags-and-labels-in-cbor}

在 CBOR 中，可以定义_标记_（tag），为属性和值编码附加信息。
使用 [`@KeyTags`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-key-tags/) 和 [`@ValueTags`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-value-tags/) 注解即可指定这些标记。
`encodeKeyTags`、`encodeValueTags`、`verifyKeyTags` 和 `verifyValueTags` 属性分别控制
键标记和值标记的编码与校验。

> 有关 CBOR 标记的详细信息，请参阅 [RFC 8949 中关于数据项标记的说明](https://datatracker.ietf.org/doc/html/rfc8949#name-tagging-of-items)。
>
{style="tip"}

还可以使用 [`@ObjectTags`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-object-tags/) 注解为类的所有实例指定标记。

序列化时，`@ObjectTags` 指定的标记会紧挨着写在对象数据之前。
如果属性带有值标记，且其类型带有对象标记，则先编码值标记，再编码对象标记。
`encodeObjectTags` 和 `verifyObjectTags` 属性分别控制是否编码和校验对象标记。
如果只校验值标记，不校验对象标记，解码器仍能反序列化带有额外对象标记的数据。

> 常用标记列表请参阅 [`CborTag`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-tag/)。
>
{style="tip"}

CBOR 允许将任意类型的值用作映射的键。
在 COSE（CBOR 对象签名与加密）中，这些键只能是字符串或数字，称为_标签_（label）。

可以使用 [`@SerialName`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serial-name/) 注解指定字符串标签，使用 [`@CborLabel`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-label/) 注解指定数字标签。
两者同时存在时，可以通过 [`preferCborLabelsOverNames`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-configuration/prefer-cbor-labels-over-names.html) 属性让数字标签优先于序列化名称。
这样，序列化为 CBOR 时可以使用紧凑的标签，序列化为 JSON 时仍能保留易读的名称。

Kotlin 序列化还提供了符合 COSE 编码要求的预定义实例 [`Cbor.CoseCompliant`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor/-default/-cose-compliant.html)。
它使用确定长度编码，对所有标记进行编码和校验，并优先使用数字标签。

## 自定义 CBOR 专用序列化器 {id=custom-cbor-specific-serializers}

CBOR 编码器和解码器分别实现了 [`CborEncoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-encoder/) 和 [`CborDecoder`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-decoder/) 接口。

这两个接口分别扩展了通用的 `Encoder` 和 `Decoder` 接口，提供 [`cbor`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor-encoder/cbor.html) 属性供你访问 CBOR 专用配置。
自定义序列化器可以通过此属性访问当前的 [`Cbor`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-cbor/kotlinx.serialization.cbor/-cbor/) 实例，生成嵌入式字节数组，并读取 `preferCborLabelsOverNames` 和 `useDefiniteLengthEncoding` 等当前设置。

有关创建自定义序列化器的详细信息，请参阅[创建自定义序列化器](serialization-custom-formats.md)。
