[//]: # (title: 序列化内置类型)

Kotlin 序列化支持多种内置类型，包括原始类型、字符串等基本类型以及部分标准库类。
下文将逐一介绍这些类型及其序列化方法。

## 基本类型 {id=basic-types}

对于在序列化数据中表示为单个值的类型，Kotlin 序列化提供了内置的序列化器。
这些类型包括原始类型、字符串和枚举。

例如，可以像下面这样序列化 `Long` 类型的值。

```kotlin
// Imports the necessary library declarations
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Data(val signature: Long)

fun main() {
    val data = Data(0x1CAFE2FEED0BABE0)
    println(Json.encodeToString(data))
    // {"signature":2067120338512882656}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-long-class"}

### 数值 {id=numbers}

Kotlin 的所有数值类型（包括整数和浮点数）都可以直接序列化为对应的 JSON 数字。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlin.math.PI

//sampleStart
@Serializable
class Data(
    val answer: Int,
    val pi: Double
)

fun main() {
    val data = Data(42, PI)
    println(Json.encodeToString(data))
    // {"answer":42,"pi":3.141592653589793}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-numbers"}

### 无符号数 {id=unsigned-numbers}

Kotlin 序列化支持 `UByte` 和 `UInt` 等[无符号整数类型](unsigned-integer-types.md)。
这些值会序列化为普通的 JSON 数字，保留无符号整数的完整取值范围。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Counter(val counted: UByte, val description: String)

fun main() {
    val counted = 239.toUByte()
    println(Json.encodeToString(Counter(counted, "tries")))
    // {"counted":239,"description":"tries"}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-unsigned-numbers"}

> JSON 可以保留无符号数的完整取值范围，其他序列化格式则可能采用不同的处理方式。
> 例如，ProtoBuf 和 CBOR 使用相应的有符号类型来序列化这些值。
>
{style="note"}

### 将 `Long` 值表示为字符串 {id=long-numbers-as-strings}

在 JSON 中，可以用字符串表示 `Long` 值。
这在 JavaScript 环境中特别有用，因为 JavaScript 的 `Number` 类型无法精确表示 Kotlin 中的所有 `Long` 值，可能造成精度损失。

在 `@Serializable` 注解中指定 [`LongAsStringSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.builtins/-long-as-string-serializer/)，即可将 `Long` 值编码为 JSON 字符串。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Data(
    @Serializable(LongAsStringSerializer::class)
    val signature: Long
)

fun main() {
    val data = Data(0x1CAFE2FEED0BABE0)
    println(Json.encodeToString(data))
    // {"signature":"2067120338512882656"}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-long-as-string"}

> 也可以为文件中所有适用的属性统一指定 `LongAsStringSerializer` 等序列化器。
> 详情请参阅[为文件指定序列化器](serialization-create-and-use-serializers.md#specify-a-serializer-for-a-file)。
>
{style="tip"}

### 枚举类 {id=enum-classes}

所有 `enum` 类默认都支持序列化，无需添加 `@Serializable` 注解。
序列化为 JSON 时，`enum` 值会编码为字符串。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// The @Serializable annotation isn't required for enum classes
enum class Status { SUPPORTED }

@Serializable
class Project(val name: String, val status: Status)

fun main() {
    val data = Project("kotlinx.serialization", Status.SUPPORTED)
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","status":"SUPPORTED"}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-enum"}

> 以 Kotlin/JS 或 Kotlin/Native 为目标平台时，若要将 `enum` 类的实例用作根对象，必须为该类添加 `@Serializable` 注解。
> 例如，调用 `encodeToString<Status>(Status.SUPPORTED)` 时就需要这样做。
>
{style="note"}

#### 自定义枚举项的序列化名称 {id=customize-serial-names-of-enum-entries}

要自定义枚举项的序列化名称，请为枚举项添加 `@SerialName` 注解，并用 `@Serializable` 标记枚举类。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Requires the @Serializable annotation because of @SerialName
@Serializable
enum class Status { @SerialName("maintained") SUPPORTED }

@Serializable
class Project(val name: String, val status: Status)

fun main() {
    val data = Project("kotlinx.serialization", Status.SUPPORTED)
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","status":"maintained"}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-enum-serialname"}

详情请参阅[自定义序列化名称](serialization-customization-options.md#customize-serial-names)。

## 标准库类型 {id=standard-library-types}

Kotlin 序列化支持多种标准库类型，但仍有部分类型不受支持，
例如区间类型和 [`Regex`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/-regex/) 类。

### Pair 和 Triple {id=pair-and-triple}

可以序列化 Kotlin 标准库中 [`Pair`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-pair/) 和 [`Triple`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-triple/) 类的实例。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(val name: String)

fun main() {
    val pair = 1 to Project("kotlinx.serialization")
    println(Json.encodeToString(pair))
    // {"first":1,"second":{"name":"kotlinx.serialization"}}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-pair"}

### 集合 {id=collections}

Kotlin 序列化支持 [`List`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/)、[`Set`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-set/) 和 [`Map`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-map/) 的只读形式和可变形式。
它还支持 [`ArrayList`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-array-list/) 和 [`LinkedHashSet`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-linked-hash-set/) 等具体实现，以及泛型数组和原始类型数组。
这些集合的表示方式取决于序列化格式。

在 JSON 中，列表和集会序列化为 JSON 数组，映射则表示为 JSON 对象。

Kotlin 根据声明的类型反序列化 JSON。
反序列化结果的类型由源代码中指定的静态类型决定。
这个类型可以是属性的类型，也可以是传给解码函数的类型实参。

#### 序列化列表 {id=serialize-lists}

Kotlin 序列化将 [`List`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/) 序列化为 JSON 数组。
以下示例展示了如何序列化由类实例组成的列表。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(val name: String)

fun main() {
    val list = listOf(
        Project("kotlinx.serialization"),
        Project("kotlinx.coroutines")
    )
    println(Json.encodeToString(list))
    // [{"name":"kotlinx.serialization"},{"name":"kotlinx.coroutines"}]
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-list"}

#### 序列化集 {id=serialize-sets}

与列表一样，[`Set`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-set/) 类型也会序列化为 JSON 数组。参见 [`List` 类型](#serialize-lists)的示例。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(val name: String)

fun main() {
    val set = setOf(
        Project("kotlinx.serialization"),
        Project("kotlinx.coroutines")
    )
    println(Json.encodeToString(set))
    // [{"name":"kotlinx.serialization"},{"name":"kotlinx.coroutines"}]
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-set"}

> 默认情况下，即使输入中有重复元素，也可以将其反序列化为集。重复元素的处理方式取决于具体实现。
>
{style="tip"}

#### 序列化映射 {id=serialize-maps}

Kotlin 序列化支持键为原始类型或枚举类型的 [`Map`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-map/)。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(val name: String)

fun main() {
    // Creates a map with Int keys
    val map = mapOf(
        1 to Project("kotlinx.serialization"),
        2 to Project("kotlinx.coroutines")
    )
    println(Json.encodeToString(map))
    // {"1":{"name":"kotlinx.serialization"},"2":{"name":"kotlinx.coroutines"}}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-map"}

映射的序列化方式取决于所用的格式。
在 JSON 中，映射表示为对象。由于 JSON 对象的键必须是字符串，即使 Kotlin 中的键是数字，也会编码为字符串。
CBOR 等其他格式支持使用非原始类型的键，并能保留这些键的原有结构。

> JSON 本身不支持复杂键或复合键。
> 如需将结构化对象编码为映射的键，请参阅[允许结构化映射键](serialization-json-configuration.md#allow-structured-map-keys)。
>
{style="note"}

#### 集合的反序列化行为 {id=deserialization-behavior-of-collections}

Kotlin 根据声明的类型反序列化 JSON。
例如，将相同的数据反序列化为 `List` 会保留重复元素，而反序列化为 `Set` 则会确保元素互不重复。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Data(
    val a: List<Int>,
    val b: Set<Int>
)

fun main() {
    val data = Json.decodeFromString<Data>("""
        {
            "a": [42, 42],
            "b": [42, 42]
        }
    """)
    // Duplicates are removed from data.b because the Set type enforces unique elements
    println(data)
    // Data(a=[42, 42], b=[42])
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-collections"}

> 有关 Kotlin 集合的详细信息，请参阅[集合概览](collections-overview.md)。
>
{style="tip"}

### Unit 和单例对象 {id=unit-and-singleton-objects}

Kotlin 的 [`Unit`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-unit/) 类型和其他单例对象都支持序列化。
[单例](object-declarations.md)类只有一个实例，其状态由对象自身决定，无需通过外部属性指定。
在 JSON 中，单例对象会序列化为空对象。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
object SerializationVersion {
    val libraryVersion: String = "1.0.0"
}

fun main() {
    println(Json.encodeToString(SerializationVersion))
    // {}
    println(Json.encodeToString(Unit))
    // {}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-singleton"}

> 在[封闭的多态层次结构](serialization-polymorphism.md#serialize-closed-polymorphic-classes)中，可以使用可序列化的单例对象
> 表示无需额外字段的情况。
>
{style="tip"}

### Duration 和 Instant {id=duration-and-instant}

Kotlin 的 [`Duration`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/) 类型会序列化为 ISO-8601-2 格式的字符串。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlin.time.*

//sampleStart
fun main() {
    val duration = 1000.toDuration(DurationUnit.SECONDS)
    println(Json.encodeToString(duration))
    // "PT16M40S"
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-duration"}

Kotlin 的 [`Instant`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.time/-instant/) 类型也可以序列化为字符串，
该字符串以 ISO-8601-1 格式表示某个时间点。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlin.time.*

//sampleStart
fun main() {
    val instant = Instant.fromEpochMilliseconds(1607505416124)
    println(Json.encodeToString(instant))
    // "2020-12-09T09:16:56.124Z"
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.2" id="serialize-instant"}

### Nothing {id=nothing}

[`Nothing`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-nothing.html) 类型默认支持序列化。
由于它没有实例，尝试编码或解码该类型的值都会抛出异常。
如果语法上需要指定类型，但该类型并不参与序列化，可以使用 `Nothing`，例如在[基类型为泛型的多态层次结构](serialization-polymorphism.md#serialize-generic-subtypes-in-a-polymorphic-hierarchy)中。

```kotlin
import kotlinx.serialization.*
import kotlinx.serialization.builtins.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
sealed class ParametrizedParent<out R> {
    @Serializable
    data class ChildWithoutParameter(val value: Int) : ParametrizedParent<Nothing>()
}

fun main() {
    println(Json.encodeToString(ParametrizedParent.ChildWithoutParameter(42)))
    // {"value":42}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-nothing"}

## 下一步 {id=what-s-next}

* 阅读[序列化类](serialization-customization-options.md)，了解如何序列化类的实例，以及如何修改 `@Serializable` 注解的默认行为。
* 阅读 [JSON 序列化概览](serialization-configure-json-serialization.md)，探索更复杂的 JSON 序列化场景。
* 阅读[序列化多态类](serialization-polymorphism.md)，深入了解多态以及如何通过共同的基类型序列化不同类型的实例。
