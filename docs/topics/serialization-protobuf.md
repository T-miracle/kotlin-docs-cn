[//]: # (title: ProtoBuf 格式)
<primary-label ref="experimental-general"/>

[Protocol Buffers](https://developers.google.com/protocol-buffers)（ProtoBuf）是一种与编程语言无关的二进制格式，通常
使用单独的 [`.proto` 文件](#generate-a-protobuf-schema)定义协议模式（schema）。
它使用整数编号标识字段，省去了字段名，因此通常比 CBOR 更紧凑。

Kotlin 序列化采用 [proto2 语义](https://protobuf.dev/programming-guides/proto2/)，每个字段都明确标记为必填或可选。

## 添加 ProtoBuf 依赖项 {id=add-dependencies-for-protobuf}

要在项目中使用 ProtoBuf，请在构建文件中添加对 ProtoBuf 序列化库的依赖。

<tabs group="build-script">
<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle(.kts)
dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-serialization-protobuf:%serializationVersion%")
}
```

</tab>

<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->

<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-serialization-protobuf</artifactId>
        <version>%serializationVersion%</version>
    </dependency>
</dependencies>
```

</tab>
</tabs>

## 使用 ProtoBuf 进行二进制序列化 {id=use-protobuf-for-binary-serialization}

要使用 ProtoBuf 序列化和反序列化对象，请调用
[`ProtoBuf`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-buf/) 类的 [`.encodeToByteArray()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-buf/encode-to-byte-array.html) 和 [`.decodeFromByteArray()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-buf/decode-from-byte-array.html) 函数。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.protobuf.*

fun ByteArray.toAsciiHexString() = joinToString("") {
    if (it in 32..127) it.toInt().toChar().toString() else
        "{${it.toUByte().toString(16).padStart(2, '0').uppercase()}}"
}

@Serializable
data class Project(val name: String, val language: String)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", "Kotlin")
    // Serializes the Project instance into a ProtoBuf byte array
    val bytes = ProtoBuf.encodeToByteArray(data)

    // Prints the byte array in a readable mixed form
    println(bytes.toAsciiHexString())
    // {0A}{15}kotlinx.serialization{12}{06}Kotlin

    // Deserializes the ProtoBuf byte array back to an object
    val obj = ProtoBuf.decodeFromByteArray<Project>(bytes)
    println(obj)
    // Project(name=kotlinx.serialization, language=Kotlin)
}
```

在此示例中，程序将字符串值输出为可读文本，其余字节则以十六进制形式输出。
用 [ProtoBuf 十六进制表示法](https://protogen.marcgravell.com/decode)表示同一组字节，结果如下。

```text
Field #1: 0A String Length = 21, Hex = 15, UTF8 = "kotlinx.serialization"
Field #2: 12 String Length = 6, Hex = 06, UTF8 = "Kotlin"
```

## 为 ProtoBuf 序列化指定字段编号 {id=assign-field-numbers-for-protobuf-serialization}

默认情况下，ProtoBuf 自动分配字段编号。

要让模式长期保持稳定，可以使用 [`@ProtoNumber`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-number/) 注解显式指定字段编号，无需单独创建 `.proto` 文件。
例如，`@ProtoNumber(1)` 将属性的字段编号指定为 1。这样，Kotlin 序列化在使用 ProtoBuf 格式进行编码和解码时就会采用该编号，不再自动分配。

如果今后需要调整属性顺序，显式指定字段编号能保持模式稳定，符合 Protobuf 对模式演进的兼容性要求。

示例如下。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.protobuf.*

@OptIn(ExperimentalSerializationApi::class)
@Serializable
data class Project(
    // Assigns field number 1 to the name property
    @ProtoNumber(1)
    val name: String,

    // Assigns field number 3 to the language property
    @ProtoNumber(3)
    val language: String
)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Project("kotlinx.serialization", "Kotlin")
    val bytes = ProtoBuf.encodeToByteArray(data)

    println(bytes.toAsciiHexString())
    // {0A}{15}kotlinx.serialization{1A}{06}Kotlin

    val obj = ProtoBuf.decodeFromByteArray<Project>(bytes)

    println(obj)
    // Project(name=kotlinx.serialization, language=Kotlin)
}
```

在此示例中，`name` 属性的字段编号为 1，编码后的标签为 `0A`。
`language` 属性的字段编号为 3，编码后的标签为 `1A`。

用 ProtoBuf 十六进制表示法表示上述输出，结果如下。

```text
Field #1: 0A String Length = 21, Hex = 15, UTF8 = "kotlinx.serialization" (total 21 chars)
Field #3: 1A String Length = 6, Hex = 06, UTF8 = "Kotlin"
```

> 有关 Protobuf 字段编号的详细信息，请参阅 [Protobuf 官方语言指南](https://protobuf.dev/programming-guides/proto2/#assigning)。
>
{style="tip"}

## 在 ProtoBuf 中指定整数编码方式 {id=specify-integer-encoding-in-protobuf}

默认情况下，ProtoBuf 对整数属性使用[变长整数编码（varint）](https://protobuf.dev/programming-guides/encoding/#varints)。

要为某个属性指定其他整数编码方式，请添加 [`@ProtoType`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-type/) 注解，并传入一个 [`ProtoIntegerType`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-integer-type/) 值。
此注解对 `Byte`、`Short`、`Int`、`Long` 和 `Char` 类型的属性生效。

`ProtoIntegerType` 枚举提供三个选项。

* [`DEFAULT`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-integer-type/-d-e-f-a-u-l-t/) 使用变长整数编码（`intXX`），适合
  较小的非负整数。例如，`1` 只需一个字节，编码为 `01`。
* [`SIGNED`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-integer-type/-s-i-g-n-e-d/) 使用有符号整数的 ZigZag 编码（`sintXX`），适合
  绝对值较小的有符号整数。例如，`-2` 只需一个字节，编码为 `03`。
* [`FIXED`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-integer-type/-f-i-x-e-d/) 使用定长编码（`fixedXX`），同一类型始终占用固定数量的字节。
  例如，32 位整数 `3` 编码为四个字节 `03 00 00 00`。

> 目前不支持 Protocol Buffers 的 `uintXX` 和 `sfixedXX` 类型。
>
{style="note"}

以下示例展示了这三种选项。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.protobuf.*

@OptIn(ExperimentalSerializationApi::class)
@Serializable
class Data(
    // Uses DEFAULT encoding, optimized for small non-negative numbers
    @ProtoType(ProtoIntegerType.DEFAULT)
    val a: Int,

    // Uses SIGNED encoding, optimized for small signed integers
    @ProtoType(ProtoIntegerType.SIGNED)
    val b: Int,

    // Uses FIXED encoding, which always uses a fixed number of bytes
    @ProtoType(ProtoIntegerType.FIXED)
    val c: Int
)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val data = Data(1, -2, 3)
    println(ProtoBuf.encodeToByteArray(data).toAsciiHexString())
    // {08}{01}{10}{03}{1D}{03}{00}{00}{00}
}
```

## 将数值集合编码为打包字段 {id=encode-numeric-collections-as-packed-fields}

在 ProtoBuf 中，打包字段（packed field）可以更高效地存储重复的原始数值。它将整个列表写成一个带长度前缀的条目，
从而无须为每个元素重复写入字段标签。

可以使用 [`@ProtoPacked`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-packed/) 注解
将映射以外的集合类型序列化为这种形式。
打包编码仅适用于原始数值类型的重复字段。对于其他元素类型，此注解会被忽略。

根据 [Protobuf 编码规范](https://developers.google.com/protocol-buffers/docs/encoding#packed)，
解析器应同时接受打包和未打包的重复数值字段，因此解码不依赖于是否添加了 `@ProtoPacked`。

示例如下。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.protobuf.*

@OptIn(ExperimentalSerializationApi::class)
@Serializable
data class DataPacked(
    // Uses packed encoding for the values list
    @ProtoPacked
    val values: List<Int>
)

@Serializable
data class DataRepeated(
    val values: List<Int>
)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val packed = ProtoBuf.encodeToByteArray(
        DataPacked.serializer(),
        DataPacked(listOf(1, 2, 3))
    )
    println(packed.toAsciiHexString())
    // {0A}{03}{01}{02}{03}

    val repeated = ProtoBuf.encodeToByteArray(
        DataRepeated.serializer(),
        DataRepeated(listOf(1, 2, 3))
    )
    println(repeated.toAsciiHexString())
    // {08}{01}{08}{02}{08}{03}

    println(ProtoBuf.decodeFromByteArray(DataRepeated.serializer(), packed))
    // DataRepeated(values=[1, 2, 3])

    println(ProtoBuf.decodeFromByteArray(DataPacked.serializer(), repeated))
    // DataPacked(values=[1, 2, 3])
}
```

## 表示 `oneof` 字段 {id=represent-oneof-fields}

[`oneof`](https://protobuf.dev/programming-guides/proto2/#oneof) 声明定义了一组字段，其中一次只能为一个字段设置值。

在 Kotlin 序列化中，可以用[多态](serialization-polymorphism.md)类型表示这种结构。

以下面的 ProtoBuf 消息定义为例。

```text
message Data {
    required string name = 1;
    oneof phone {
        string home_phone = 2;
        string work_phone = 3;
    }
}
```

要在 Kotlin 中表示这条消息，可以按以下步骤操作。

1. 创建一个 `sealed interface` 或 `abstract class`，表示 `oneof` 声明中的各个字段。

    ```kotlin
    @Serializable
    sealed interface IPhoneType
    ```

2. 定义一个表示整条消息的类。添加 `name` 属性并标注 `@ProtoNumber(1)`。
   再添加类型为多态类型 `IPhoneType` 的 `phone` 属性，并标注 [`@ProtoOneOf`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf/-proto-one-of/)。

    ```kotlin
    @Serializable
    data class Data(
        @ProtoNumber(1)
        val name: String,

        @ProtoOneOf
        val phone: IPhoneType?,
    )
    ```

3. 为 `oneof` 声明中的每个字段创建一个子类。每个子类只有一个与该字段对应的属性。子类可以是普通类、数据类或值类。

    ```kotlin
    @Serializable
    @JvmInline
    value class HomePhone(
        val number: String
    ) : IPhoneType

    @Serializable
    data class WorkPhone(
        val number: String
    ) : IPhoneType
    ```

4. 为每个子类的属性添加 `@ProtoNumber` 注解，传入 `oneof` 声明中对应的字段编号。

    ```kotlin
    @Serializable
    @JvmInline
    value class HomePhone(
        @ProtoNumber(2) val number: String
    ) : IPhoneType

    @Serializable
    data class WorkPhone(
        @ProtoNumber(3) val number: String
    ) : IPhoneType
    ```

以下示例更详细地展示了如何使用 `oneof` 存储家庭或工作电话号码。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.protobuf.*

// Represents the oneof group
@Serializable
sealed interface IPhoneType

// Represents the home_phone field
@OptIn(ExperimentalSerializationApi::class)
@Serializable @JvmInline value class HomePhone(@ProtoNumber(2) val number: String): IPhoneType

// Represents the work_phone field as a data class
@OptIn(ExperimentalSerializationApi::class)
@Serializable data class WorkPhone(@ProtoNumber(3) val number: String): IPhoneType

// Defines the data class with a oneof property
@OptIn(ExperimentalSerializationApi::class)
@Serializable
data class Data(
    // Assigns field number 1 to the name property
    @ProtoNumber(1) val name: String,

    // Maps the polymorphic property to the oneof declaration
    @ProtoOneOf val phone: IPhoneType?,
)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val dataTom = Data("Tom", HomePhone("123"))
    val stringTom = ProtoBuf.encodeToHexString(dataTom)
    val dataJerry = Data("Jerry", WorkPhone("789"))
    val stringJerry = ProtoBuf.encodeToHexString(dataJerry)

    println(stringTom)
    // 0a03546f6d1203313233

    println(stringJerry)
    // 0a054a657272791a03373839

    println(ProtoBuf.decodeFromHexString<Data>(stringTom))
    // Data(name=Tom, phone=HomePhone(number=123))

    println(ProtoBuf.decodeFromHexString<Data>(stringJerry))
    // Data(name=Jerry, phone=WorkPhone(number=789))
}
```

从输出可以看出，ProtoBuf 在每条消息中只编码了 `oneof` 声明中的一个字段。

* `0a03546f6d1203313233` 表示 `"Tom"` 及其家庭电话 `home_phone`。
* `0a054a657272791a03373839` 表示 `"Jerry"` 及其工作电话 `work_phone`。

> 为避免字段编号冲突或在运行时抛出 `IllegalArgumentException`，请将每个 `oneof` 类型层次结构仅映射到一个数据类。
>
{style="note"}

如果只需要反序列化数据，也可以定义一个不带 `@ProtoOneOf` 注解的类。

示例如下。

```kotlin
@Serializable
data class Data(
    @ProtoNumber(1) val name: String,
    @ProtoNumber(2) val homeNumber: String? = null,
    @ProtoNumber(3) val workNumber: String? = null,
)
```

这样，无需使用密封的类型层次结构就可以反序列化 `oneof` 字段。

不过，这种方式无法保证序列化时 `homeNumber` 和 `workNumber` 互斥。
如果两个字段都有值，序列化结果可能不符合原有的 `oneof` 模式，
其他 ProtoBuf 解析器可能只保留最后读到的字段。

## 生成 ProtoBuf 模式 {id=generate-a-protobuf-schema}

使用 ProtoBuf 时，通常需要借助 `.proto` 文件和代码生成器来生成序列化与反序列化代码。
使用 Kotlin 序列化时，可以直接用标有 `@Serializable` 的 Kotlin 类定义模式，此时 `.proto` 文件是可选的。

如果所有相关代码都用 Kotlin 编写，这种做法可以简化流程。
不过，与其他语言互操作时通常仍需要 `.proto` 模式。

要生成这种模式，请使用 [`ProtoBufSchemaGenerator`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-protobuf/kotlinx.serialization.protobuf.schema/-proto-buf-schema-generator/)。
它可以根据一个或多个 `SerialDescriptor` 实例生成兼容 Proto2 的模式。

生成的 `.proto` 模式可以配合其他 ProtoBuf 工具使用。

以下示例展示了如何从 Kotlin 数据类生成 `.proto` 模式。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.protobuf.*
import kotlinx.serialization.protobuf.schema.ProtoBufSchemaGenerator

@Serializable
data class SampleData(
    val amount: Long,
    val description: String?,
    val department: String = "QA"
)

@OptIn(ExperimentalSerializationApi::class)
fun main() {
    val descriptors = listOf(SampleData.serializer().descriptor)
    val schemas = ProtoBufSchemaGenerator.generateSchemaText(descriptors)
    println(schemas)
}
```

上述代码会生成以下 `.proto` 模式。

```text
syntax = "proto2";


// serial name 'example.exampleFormats09.SampleData'
message SampleData {
  required int64 amount = 1;
  optional string description = 2;
  // WARNING: a default value decoded when value is missing
  optional string department = 3;
}
```

> `.proto` 文件不包含 Kotlin 中的默认值，因此对于具有默认值的属性，生成的模式会带有警告注释。
>
{style="note"}
