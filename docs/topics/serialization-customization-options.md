[//]: # (title: 序列化类)

默认情况下，[`@Serializable`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serializable/) 注解会让类中所有具有[幕后字段](properties.md#backing-fields)的属性参与序列化。
你可以根据需要自定义这一行为。
本页介绍如何指定参与序列化的属性，以及如何控制序列化过程。

开始前，请确保已添加[必要的库依赖项](serialization-get-started.md)。

## @Serializable 注解 {id=the-serializable-annotation}

`@Serializable` 注解可以让类的属性自动参与序列化，
从而实现类实例与 JSON 等数据格式之间的双向转换。

在 Kotlin 中，默认只有具备幕后字段的属性才会被序列化。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(
    // Property with a backing field – serialized
    var name: String
) {
    // Property with a backing field – serialized
    var stars: Int = 0

    // Getter-only property without a backing field - not serialized
    val path: String
        get() = "kotlin/$name"

    // Delegated property - not serialized
    var id by ::name
}

fun main() {
    val data = Project("kotlinx.serialization").apply { stars = 9000 }
    // Prints only the name and the stars properties
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","stars":9000}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-annotation-example"}

### 序列化对其他类实例的引用 {id=serialize-class-references}

标有 `@Serializable` 的类可以包含引用其他类实例的属性。
默认情况下，被引用的类也必须标有 `@Serializable`。
编码为 JSON 后，就会得到嵌套的 JSON 对象。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
// The owner property references another serializable class User
class Project(val name: String, val owner: User)

// The referenced class must also be annotated with @Serializable
@Serializable
class User(val name: String)

fun main() {
    val owner = User("kotlin")
    val data = Project("kotlinx.serialization", owner)
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","owner":{"name":"kotlin"}}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-class-references-example"}

> 要引用不支持序列化的类，可以用 [`@Transient`](#exclude-properties-with-the-transient-annotation) 标记相应属性，或
> 为其提供[自定义序列化器](serialization-create-and-use-serializers.md)。
>
{style="tip"}

### 序列化对同一对象的多次引用 {id=serialization-of-repeated-object-references}

Kotlin 序列化主要用于对普通数据进行编码和解码。对于包含重复对象引用的任意对象图，
它无法保证还原原有的引用关系。
例如，如果一个对象两次引用同一个实例，那么序列化这个对象时，该实例就会被编码两次。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(val name: String, val owner: User, val maintainer: User)

@Serializable
class User(val name: String)

fun main() {
    val owner = User("kotlin")
    // References owner twice
    val data = Project("kotlinx.serialization", owner, owner)
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","owner":{"name":"kotlin"},"maintainer":{"name":"kotlin"}}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-repeated-references"}

> 尝试序列化包含循环引用的结构会导致栈溢出。
> 要在序列化时排除某个引用，请使用 [`@Transient` 注解](#exclude-properties-with-the-transient-annotation)。
>
{style="tip"}

### 序列化泛型类 {id=serialize-generic-classes}

Kotlin 的泛型类支持参数多态，Kotlin 序列化会在编译期检查
类型实参是否满足序列化要求。以下面的可序列化泛型类 `Payload<T>` 为例。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
// The Payload<T> class can be used with built-in types like Int
// or with @Serializable user-defined types like Repository
class Payload<T>(val value: T)

@Serializable
data class Repository(val name: String, val language: String)

@Serializable
class BackupData(
    val issueCount: Payload<Int>,
    val mainRepo: Payload<Repository>
)

fun main() {
    val backup = BackupData(
        Payload(42),
        Payload(Repository("kotlinx.serialization", "Kotlin"))
    )
    println(Json.encodeToString(backup))
    // {"issueCount":{"value":42},"mainRepo":{"value":{"name":"kotlinx.serialization","language":"Kotlin"}}}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-generic-classes-example"}

序列化 `Payload<T>` 这样的泛型类的实例时，输出的 JSON 取决于编译期为 `T` 指定的实际类型。
如果该类型不支持序列化，就会出现编译错误。

## 可选属性 {id=optional-properties}

具有_默认值_的属性在反序列化时是可选的。序列化时，如果属性值等于默认值，
则可以根据格式配置省略该属性。
例如，JSON 的默认配置会跳过默认值的编码。

### 为可选属性设置默认值 {id=set-default-values-for-optional-properties}

默认情况下，输入必须包含对象的所有必需属性，才能将其反序列化。
要将某个属性设为可选，请为其指定默认值。输入缺少该属性时，就会使用这个默认值。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
// Sets a default value for the optional language property
data class Project(val name: String, val language: String = "Kotlin")

fun main() {
    val data = Json.decodeFromString<Project>("""
        {"name":"kotlinx.serialization"}
    """)
    println(data)
    // Project(name=kotlinx.serialization, language=Kotlin)
}
//sampleEnd
```
{kotlin-runnable="true" id="deserialize-optional-properties"}

### 序列化可空属性 {id=serialize-nullable-properties}

Kotlin 序列化原生支持可空属性。
[与其他默认值一样](#manage-the-serialization-of-default-properties-with-encodedefault)，如果属性的默认值为 `null` 且实际值也是 `null`，默认生成的 JSON 就会省略该属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
// Defines a class with the renamedTo nullable property that has a null default value
class Project(val name: String, val renamedTo: String? = null)

fun main() {
    val data = Project("kotlinx.serialization")
    // The renamedTo property isn't encoded because its value is null
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization"}
}
//sampleEnd
```
{kotlin-runnable="true" id="nullable-properties-example"}

此外，反序列化过程也会严格遵守 Kotlin 的[空安全](null-safety.md)规则。
如果 JSON 对象为不可空属性提供了 `null` 值，
即使该属性有默认值，也会抛出异常。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Project(val name: String, val language: String = "Kotlin")

fun main() {
    val data = Json.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","language":null}
    """)
    println(data)
    // JsonDecodingException
}
//sampleEnd
```
{kotlin-runnable="true" validate="false" id="deserialize-nullable-exception-example"}

> 如果需要处理第三方 JSON 中的 `null` 值，可以[将其强制转换为默认值](serialization-json-configuration.md#coerce-input-values)。
>
> 还可以使用 `explicitNulls` 属性在编码后的 JSON 中[省略显式的 `null` 值](serialization-json-configuration.md#omit-explicit-nulls)。
>
{style="tip"}

### 可选属性的初始化表达式 {id=initializers-in-optional-properties}

如果反序列化的输入中包含某个可选属性的值，就不会执行该属性的初始化表达式。
因此，请避免在属性初始化表达式中使用有副作用的代码。

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
fun computeLanguage(): String {
    println("Computing")
    return "Kotlin"
}

@Serializable
// Skips the initializer if language is in the input
data class Project(val name: String, val language: String = computeLanguage())

fun main() {
    val data = Json.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","language":"Java"}
    """)
    println(data)
    // Project(name=kotlinx.serialization, language=Java)
}
//sampleEnd
```
{kotlin-runnable="true" id="deserialize-initializer-example"}

在此示例中，输入已指定 `language` 属性的值，因此程序不会输出字符串 `Computing`。

### 使用 `@EncodeDefault` 控制默认值的序列化 {id=manage-the-serialization-of-default-properties-with-encodedefault}

默认情况下，序列化为 JSON 时会省略值等于默认值的属性。
这样既能减小序列化数据的体积，也能让输出更易读。

在以下示例中，由于 `language` 属性的值等于默认值，输出中就省略了该属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
data class Project(val name: String, val language: String = "Kotlin")

fun main() {
    val data = Project("kotlinx.serialization")
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization"}
}
//sampleEnd
```
{kotlin-runnable="true" id="default-properties-example"}

> 也可以配置 `Json` 实例，对所有属性都[编码默认值](serialization-json-configuration.md#encode-default-values)。
>
{style="tip"}

如果希望无论属性值和格式设置如何都序列化某个属性，请使用 [`@EncodeDefault`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-encode-default/) 注解。
还可以设置 [`EncodeDefault.Mode`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-encode-default/-mode/) 参数来调整这一行为。

在以下示例中，序列化结果始终包含 `language` 属性，
而 `projects` 属性的值为空列表时会被省略。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.EncodeDefault.Mode.NEVER

//sampleStart
@Serializable
data class Project(
    val name: String,
    // Always includes the language property in the serialized output
    // even if it has the default value "Kotlin"
    @EncodeDefault val language: String = "Kotlin"
)

@Serializable
data class User(
    val name: String,
    // Excludes projects when it's an empty list, even if it has a default value
    @EncodeDefault(NEVER) val projects: List<Project> = emptyList()
)

fun main() {
    val adminUser = User("Alice", listOf(Project("kotlinx.serialization")))
    val guestUser = User("Bob")
    // Serializes projects because it contains a value
    // language is always serialized
    println(Json.encodeToString(adminUser))
    // {"name":"Alice","projects":[{"name":"kotlinx.serialization","language":"Kotlin"}]}

    // Excludes projects because it's an empty list
    // and EncodeDefault.Mode is set to NEVER, so it's not serialized
    println(Json.encodeToString(guestUser))
    // {"name":"Bob"}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-encode-default"}

### 使用 `@Required` 注解将属性设为必填 {id=make-properties-required-with-the-required-annotation}

用 [`@Required`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-required/) 标记属性，即可要求输入中必须包含该属性。
即使属性有[默认值](#set-default-values-for-optional-properties)，也必须在输入中提供它的值。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.Required

//sampleStart
@Serializable
// Marks the language property as required
data class Project(val name: String, @Required val language: String = "Kotlin")

fun main() {
    val data = Json.decodeFromString<Project>("""
        {"name":"kotlinx.serialization"}
    """)
    println(data)
    // MissingFieldException
}
//sampleEnd
```
{kotlin-runnable="true" id="required-annotation-example"}

## 自定义类的序列化方式 {id=customize-class-serialization}

Kotlin 序列化提供了多种方式来调整类实例的序列化行为。
本节介绍如何自定义属性名称、控制哪些属性参与序列化等。

### 自定义序列化名称 {id=customize-serial-names}

默认情况下，JSON 等序列化结果中的属性名称与源代码中的名称一致。

输出中的名称称为_序列化名称_，可以使用
[`@SerialName`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serial-name/) 注解自定义。
例如，可以用它让序列化结果中的属性名称更清楚地表达属性的含义。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
// Changes the lang property to language using @SerialName
class Project(val name: String, @SerialName("language") val lang: String)

fun main() {
    val data = Project("kotlinx.serialization", "Kotlin")
    // Prints the more descriptive property name in the JSON output
    println(Json.encodeToString(data))
    // {"name":"kotlinx.serialization","language":"Kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true" id="serial-names"}

### 为序列化定义构造函数属性 {id=define-constructor-properties-for-serialization}

标有 `@Serializable` 的类必须将主构造函数的所有参数都声明为属性。

如果需要在为属性赋值前执行额外的初始化逻辑，可以使用[次构造函数](classes.md#secondary-constructors)。
主构造函数可以保持为 `private`，负责初始化属性。

在以下示例中，次构造函数将一个字符串解析为两个值，再传给主构造函数，用于初始化待序列化的属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project private constructor(val owner: String, val name: String) {
    // Creates a Project object using a path string
    constructor(path: String) : this(
        owner = path.substringBefore('/'),
        name = path.substringAfter('/')
    )

    val path: String
        get() = "$owner/$name"
}
fun main() {
    println(Json.encodeToString(Project("kotlin/kotlinx.serialization")))
    // {"owner":"kotlin","name":"kotlinx.serialization"}
}
//sampleEnd
```
{kotlin-runnable="true" id="serialize-constructor-properties"}

### 在主构造函数中验证数据 {id=validate-data-in-the-primary-constructor}

反序列化得到属性值后，`kotlinx.serialization` 插件会执行类的[初始化块](classes.md#initializer-blocks)，
与正常创建实例时一样。
这样就可以在反序列化过程中验证构造函数参数，拒绝无效数据。

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
class Project(val name: String) {
    // Validates that the name is not empty
    init {
        require(name.isNotEmpty()) { "name cannot be empty" }
    }
}

fun main() {
    val data = Json.decodeFromString<Project>("""
        {"name":""}
    """)
    println(data)
    // Exception in thread "main" java.lang.IllegalArgumentException: name cannot be empty
}
//sampleEnd
```
{kotlin-runnable="true" id="validate-constructor-example"}

### 使用 `@Transient` 注解排除属性 {id=exclude-properties-with-the-transient-annotation}

使用 [`@Transient`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-transient/) 注解可以让某个属性不参与序列化。
这类属性必须具有默认值。

在默认配置下，如果在输入中显式指定了这类属性的值，即使它与默认值相同，也会抛出 `JsonDecodingException`。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.Transient
import kotlinx.serialization.json.*

//sampleStart
@Serializable
// Excludes the language property from serialization
data class Project(val name: String, @Transient val language: String = "Kotlin")

fun main() {
    // Throws an exception even though input matches the default value
    val data = Json.decodeFromString<Project>("""
        {"name":"kotlinx.serialization","language":"Kotlin"}
    """)
    println(data)
    // JsonDecodingException
}
//sampleEnd
```
{kotlin-runnable="true" validate="false" id="transient-annotation-example"}

> 要避免 JSON 中的未知键（包括标有 `@Transient` 的属性对应的键）引发异常，请启用 [`ignoreUnknownKeys`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json-builder/ignore-unknown-keys.html) 配置项。
> 详情请参阅[忽略未知键](serialization-json-configuration.md#ignore-unknown-keys)一节。
>
{style="tip"}

## 下一步 {id=what-s-next}

* 阅读 [JSON 序列化概览](serialization-configure-json-serialization.md)，探索更复杂的 JSON 序列化场景。
* 阅读[创建和使用序列化器](serialization-create-and-use-serializers.md)，学习如何获取编译器生成的序列化器、创建自定义序列化器以及使用序列化器。
