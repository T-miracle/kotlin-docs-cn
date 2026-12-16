[//]: # (title: 序列化多态类)

多态允许通过共同的接口或基类处理不同类型的对象。
Kotlin 序列化支持子类型多态，可以将不同类型的对象声明为同一个父类型，并通过它进行序列化。

有关 Kotlin 中接口与继承的工作原理，请参阅[接口](interfaces.md)和[继承](inheritance.md)。

默认情况下，Kotlin 序列化采用_静态_方式。
它根据待序列化的值的_静态类型_（即变量声明时指定的类型）决定要编码哪些属性。

因此，即使这个值在运行时是某个子类的实例，也只有静态类型中定义的属性会参与序列化。

以下示例使用了一个多态类层次结构。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
open class Project(val name: String)

class OwnedProject(name: String, val owner: String) : Project(name)

fun main() {
    // Uses Project as the declared static type
    val data: Project = OwnedProject("kotlinx.coroutines", "kotlin")

    // Serializes only properties defined in the static type
    println(Json.encodeToString(data))
    // {"name":"kotlinx.coroutines"}
}
//sampleEnd
```
{kotlin-runnable="true"}

在此示例中，虽然运行时的值是子类 `OwnedProject` 的实例，但只有声明的静态类型 `Project` 的属性会被序列化。

对于多态类层次结构中的值，Kotlin 序列化提供了两种序列化方式。

* [封闭多态](#serialize-closed-polymorphic-classes)使用 `sealed` 基类或接口，确保在编译期就能确定所有子类。
* [开放多态](#serialize-open-polymorphic-classes)需要为 `open` 或 `abstract` 基类显式指定子类。

## 序列化封闭多态类 {id=serialize-closed-polymorphic-classes}

如果能够保证在编译期就确定所有可能的子类，这样的类层次结构就采用了封闭多态。

要提供这种保证，请[使用 `sealed class` 或 `sealed interface`](sealed-classes.md) 作为基类型。
用 `@Serializable` 标记基类型，并用 `@Serializable` 标记所有子类。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Defines a sealed class as the base type
@Serializable
sealed class Project {
    abstract val name: String
}

// Marks the subclass as serializable
@Serializable
class OwnedProject(override val name: String, val owner: String) : Project()

// Serializes data using the base type as the static type
fun main() {
    // Uses the base type as the static type
    val data: Project = OwnedProject("kotlinx.coroutines", "kotlin")

    // A type property is added to identify the serialized subclass
    println(Json.encodeToString(data))
    // {"type":"OwnedProject","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

默认情况下，JSON 输出中的 `type` 属性充当类判别器，用于标识被序列化的子类。
只有在序列化时使用基类作为静态类型，输出中才会包含此属性。

> 也可以在 JSON 配置中为类判别器指定其他键名。
> 详情请参阅[为多态类型指定类判别器](serialization-json-configuration.md#specify-class-discriminator-for-polymorphism)一节。
>
{style="tip"}

在以下示例中，静态类型是子类，因此输出中省略了 `type` 属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
sealed class Project {
    abstract val name: String
}

@Serializable
class OwnedProject(override val name: String, val owner: String) : Project()

fun main() {
    // The inferred static type is OwnedProject
    val data = OwnedProject("kotlinx.coroutines", "kotlin")

    // The type property is omitted because the static type is OwnedProject
    println(Json.encodeToString(data))
    // {"name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

要确保输出中包含 `type` 属性，可以在序列化对象时显式指定基类型。
具体做法是将基类型作为类型实参传给 `encodeToString()` 函数。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*


@Serializable
sealed class Project {
    abstract val name: String
}

@Serializable
class OwnedProject(override val name: String, val owner: String) : Project()

//sampleStart
fun main() {
    // The inferred static type is OwnedProject
    val data = OwnedProject("kotlinx.coroutines", "kotlin")

    // Specifies the base type explicitly to make use of polymorphism
    println(Json.encodeToString<Project>(data))
    // {"type":"OwnedProject","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

## 为子类自定义序列化名称 {id=define-custom-serial-names-for-subclasses}

无论采用封闭多态还是开放多态，Kotlin 序列化默认都使用子类的完全限定类名作为类判别器的值。
重构类时，这个值可能会发生变化。

要让类判别器的值保持稳定，请使用 [`@SerialName`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serial-name/) 注解自定义序列化名称。

> 每个可序列化类的 `@SerialName` 都必须唯一。
> 即使两个类分属不同的多态层次结构，也不要使用相同的名称。
>
> 在同一层次结构中重复使用同一个名称，会导致编码或解码函数抛出 `IllegalStateException`。
> 在不同层次结构中重复使用同一个名称，则可能引发难以察觉的序列化问题。
>
{style="warning"}

使用 `@SerialName` 可以为子类定义稳定的标识符，使其不随源代码中的类名变化。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
sealed class Project {
    abstract val name: String
}

// Assigns a custom serial name to the subclass
@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project()

fun main() {
    val data: Project = OwnedProject("kotlinx.coroutines", "kotlin")
    println(Json.encodeToString(data))
    // {"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

## 基类中具有幕后字段的属性 {id=base-class-properties-with-backing-fields}

在多态类层次结构中，基类可以定义具有幕后字段的属性。这些属性会与子类属性一起被序列化，如下例所示。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
@Serializable
sealed class Project {
    abstract val name: String
    var status = "open"
}

@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project()

fun main() {
    // Configures a Json instance to encode default values
    val json = Json { encodeDefaults = true }

    val data: Project = OwnedProject("kotlinx.coroutines", "kotlin")
    // Serializes base class properties together with subclass properties
    println(json.encodeToString(data))
    // {"type":"owned","status":"open","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

## 序列化多态类层次结构中的单例对象 {id=serialize-objects-in-polymorphic-class-hierarchies}

在多态类层次结构中，单例对象也可以作为子类。
序列化时，单例对象的处理方式与没有属性的类相似，默认使用其类名作为 `type` 属性的值。

要让这些单例对象参与序列化，请为它们添加 `@Serializable` 注解。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*

//sampleStart
// Defines a sealed base class
@Serializable
sealed class Response

// Defines an object subclass
@Serializable
object EmptyResponse : Response()

// Defines a class that extends Response
@Serializable
class TextResponse(val text: String) : Response()

// Serializes a list containing different subclasses
fun main() {
    val list = listOf(EmptyResponse, TextResponse("OK"))
    println(Json.encodeToString(list))
    // [{"type":"EmptyResponse"},{"type":"TextResponse","text":"OK"}]
}
//sampleEnd
```
{kotlin-runnable="true"}

## 序列化开放多态类 {id=serialize-open-polymorphic-classes}

Kotlin 序列化支持为 `open` 类、`abstract` 类和接口使用开放多态。
在这种模型中，子类可以定义在代码库的任何位置，甚至可以位于其他模块中。
编译器无法在编译期确定所有子类，因此必须显式指定它们。

如果无法在编译期确定所有子类，可以使用开放多态。
要在运行时注册所有子类，必须在 [`SerializersModule`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-serializers-module/) 中指定基类型和每个子类。

1. 使用 [`SerializersModule()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-serializers-module.html) 构建器函数创建 `SerializersModule`。
2. 在 `SerializersModule` 中，使用 [`polymorphic()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/polymorphic.html) 函数指定基类型。
3. 在 `polymorphic()` 代码块中，使用 [`subclass()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/subclass.html) 函数逐一_注册_子类。
   注册后，子类就会加入与基类型关联的子类集合，可以参与多态序列化和反序列化。

4. 通过 `serializersModule` 属性将 `SerializersModule` 添加到 `Json` 实例中。
5. 如有需要，可以使用 `@SerialName` 注解为子类定义稳定的标识符，替代其完全限定类名。

要使输出中包含 `type` 属性，请使用基类型作为静态类型，如下例所示。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

//sampleStart
// Defines a SerializersModule
val module = SerializersModule {

    // Specifies Project as the base type
    polymorphic(Project::class) {

        // Registers OwnedProject as a subclass of Project
        subclass(OwnedProject::class)
    }
}

// Adds the SerializersModule to a Json instance
val format = Json { serializersModule = module }

// Defines the base type used as the static type during serialization
@Serializable
abstract class Project {
    abstract val name: String
}

// Defines a serializable subclass of Project
@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project()

fun main() {
    // Uses Project as the static type to make use of polymorphism
    val data: Project = OwnedProject("kotlinx.coroutines", "kotlin")

    println(format.encodeToString(data))
    // {"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

此配置生成的 JSON 结构与[序列化封闭多态类](#serialize-closed-polymorphic-classes)一节的示例相同，同时支持 `open` 类和 `abstract` 类。

> 受 `serializer()` 函数的限制，此示例仅适用于 JVM。
> 在 Kotlin/JS 和 Kotlin/Native 中，请用 `format.encodeToString(PolymorphicSerializer(Project::class), data)` 显式指定序列化器。
>
> 可以在 [GitHub](https://github.com/Kotlin/kotlinx.serialization/issues/1077) 上跟踪此问题。
>
{style="note"}

### 序列化开放多态层次结构中的接口 {id=serialize-interfaces-in-open-polymorphic-hierarchies}

不能用 `@Serializable` 标记非密封接口。Kotlin 序列化默认将这类接口视为多态类型，使用 [`PolymorphicSerializer`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-polymorphic-serializer/) 作为其序列化器。

要在开放多态序列化中使用接口作为基类型，请用 `@Serializable` 标记实现该接口的类，并在 `SerializersModule` 中注册它们。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

//sampleStart
// Defines a SerializersModule
val module = SerializersModule {
    polymorphic(Project::class) {
        subclass(OwnedProject::class)
    }
}

val format = Json { serializersModule = module }

// Defines an interface for polymorphic serialization
interface Project {
    val name: String
}

// OwnedProject implements the Project interface
@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project

fun main() {
    // Uses the interface for serialization
    val data: Project = OwnedProject("kotlinx.coroutines", "kotlin")
    println(format.encodeToString(data))
    // {"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

> 由于平台的反射能力有限，在 Kotlin/JS 和 Kotlin/Native 中必须通过
> `format.encodeToString(PolymorphicSerializer(Project::class), data)` 显式指定序列化器。
>
{style="note"}

还可以在可序列化类中使用接口作为属性类型。
这种情况下，Kotlin 序列化同样会将 `PolymorphicSerializer` 应用于该属性。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

val module = SerializersModule {
    polymorphic(Project::class) {
        subclass(OwnedProject::class)
    }
}

val format = Json { serializersModule = module }

//sampleStart
interface Project {
    val name: String
}

@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project

// Defines a serializable class with an interface property
@Serializable
class Data(val project: Project)

fun main() {
    val data = Data(OwnedProject("kotlinx.coroutines", "kotlin"))
    println(format.encodeToString(data))
    // {"project":{"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 选择多态层次结构的基类型 {id=select-the-base-type-of-a-polymorphic-hierarchy}

Kotlin 序列化采用静态方式，在编译期确定多态层次结构的基类型。
只要显式配置，就可以选择任意基类型，包括 `Any`。

具体步骤如下。

1. 在 `SerializersModule` 中指定基类型及其子类。
2. 如果基类型没有自己的序列化器，调用 [`encodeToString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/encode-to-string.html) 函数时，请传入该类型的 `PolymorphicSerializer`。

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

//sampleStart
val module = SerializersModule {
    // Registers OwnedProject for the Any base type
    polymorphic(Any::class) {
        subclass(OwnedProject::class)
    }
}

val format = Json { serializersModule = module }

@Serializable
abstract class Project {
    abstract val name: String
}

@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project()

fun main() {
    // Uses Any as the static type
    val data: Any = OwnedProject("kotlinx.coroutines", "kotlin")

    // Specifies a PolymorphicSerializer for the Any base type
    println(format.encodeToString(PolymorphicSerializer(Any::class), data))
    // {"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true"}

如果没有提供 `PolymorphicSerializer`，就会抛出以下异常。

```text
Exception in thread "main" kotlinx.serialization.SerializationException: Serializer for class 'Any' is not found.
Please ensure that class is marked as '@Serializable' and that the serialization compiler plugin is applied.
```

同一个子类可以对应多个基类型，但必须为每个基类型显式注册该子类。

为避免针对每个基类型重复调用 `subclass()`，可以定义一个注册子类的辅助函数，并在各个 `polymorphic()` 代码块中调用它。

以下示例同时使用 `Project` 和 `BaseProject` 作为基类型。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

//sampleStart
val module = SerializersModule {
    // Defines a helper function that registers subclasses
    fun PolymorphicModuleBuilder<Project>.registerProjectSubclasses() {
        subclass(OwnedProject::class)
    }

    // Registers the same subclass for each base type Project and  BaseProject
    polymorphic(BaseProject::class) { registerProjectSubclasses() }
    polymorphic(Project::class) { registerProjectSubclasses() }
}
//sampleEnd

val format = Json { serializersModule = module }

interface BaseProject {
    val name: String
}

interface Project : BaseProject

@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project

@Serializable
class Data(
    val project: Project,
    val baseProject: BaseProject
)

fun main() {
    val project = OwnedProject("kotlinx.coroutines", "kotlin")
    val data = Data(project, project)
    println(format.encodeToString(data))
    // {"project":{"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"},"baseProject":{"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}}
}
```
{kotlin-runnable="true"}

### 以多态方式序列化属性 {id=serialize-properties-polymorphically}

接口和抽象类默认采用多态序列化。

如果属性的类型本身不支持序列化（例如 `Any`），
或者属性的类型是 `open` 类，请为属性添加 [`@Polymorphic`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-polymorphic/) 注解。

这样就会将 `PolymorphicSerializer` 应用于该属性。

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

val module = SerializersModule {
    polymorphic(Any::class) {
        subclass(OwnedProject::class)
    }
}

val format = Json { serializersModule = module }

interface Project {
    val name: String
}

@Serializable
@SerialName("owned")
class OwnedProject(override val name: String, val owner: String) : Project

//sampleStart
@Serializable
class Data(
    // Applies PolymorphicSerializer to the property
    @Polymorphic
    val project: Any
)

fun main() {
    val data = Data(OwnedProject("kotlinx.coroutines", "kotlin"))
    println(format.encodeToString(data))
    // {"project":{"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 以多态方式序列化开放类 {id=serialize-open-classes-polymorphically}

要以多态方式序列化 `open` 类，请同时为该类添加 `@Serializable` 和 `@Polymorphic` 注解。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

val module = SerializersModule {
    polymorphic(Project::class) {
        subclass(OwnedProject::class)
    }
}

val format = Json { serializersModule = module }

//sampleStart
// Applies PolymorphicSerializer to the open class
@Serializable
@Polymorphic
open class Project

@Serializable
@SerialName("owned")
class OwnedProject(val name: String, val owner: String) : Project()

@Serializable
class Data(val project: Project)

fun main() {
    val project = OwnedProject("kotlinx.coroutines", "kotlin")

    val data = Data(project)
    println(format.encodeToString(data))
    // {"project":{"type":"owned","name":"kotlinx.coroutines","owner":"kotlin"}}
}
//sampleEnd
```
{kotlin-runnable="true"}

### 注册密封类或密封接口的实现 {id=register-implementations-of-a-sealed-class-or-interface}
<primary-label ref="experimental-opt-in"/>

在同一个类型层次结构中，可以结合使用开放多态和封闭多态。例如，以 `interface` 为根类型，使用密封类分别表示各个分支。
通过 [`subclassesOfSealed()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-polymorphic-module-builder/subclasses-of-sealed.html) 函数可以一次性注册密封类或密封接口的所有实现，无需逐个注册子类。

如果某个子类本身也是可序列化的密封类，此函数还会递归注册它的子类。
密封类或密封接口的所有子类都必须是具体类型或密封类型，否则会抛出 `IllegalArgumentException`。

示例如下。

```kotlin
@file:OptIn(ExperimentalSerializationApi::class)

// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

interface Base

@Serializable
sealed interface Sub: Base

@Serializable
class Sub1(val data: String): Sub

val module1 = SerializersModule {
    polymorphic(Base::class) {
        subclassesOfSealed(Sub.serializer())
    }
}

val format1 = Json { serializersModule = module1 }

val module2 = SerializersModule {
    polymorphic(Base::class) {
        // Uses the reified version of subclassesOfSealed() to specify the same sealed type
        subclassesOfSealed<Sub>()
    }
}

val format2 = Json { serializersModule = module2 }


fun main() {
    val data: Base = Sub1("kotlin")
    println(format1.encodeToString(data))
    // {"type":"Sub1","data":"kotlin"}

    println(format2.encodeToString(data))
    // {"type":"Sub1","data":"kotlin"}
}
```
<!--{kotlin-runnable="true"} -->

### 序列化多态层次结构中的泛型子类型 {id=serialize-generic-subtypes-in-a-polymorphic-hierarchy}

Kotlin 序列化无法在运行时自动确定泛型类型参数对应的具体类型。
因此，如果没有显式配置，它就无法为该参数选择序列化器。

要为多态层次结构中的泛型子类型提供此配置，请在 `SerializersModule` 中注册该子类型并显式指定序列化器。
`PolymorphicSerializer(Any::class)` 的适用范围最广。如果知道泛型值可能具有哪些具体类型，也可以使用更具体的序列化器。

> 密封基类型不需要此配置，因为只要基类型提供了类型实参的序列化器，
> 编译器插件就能推断出子类型的序列化器。
>
{style="note"}

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

//sampleStart
@Serializable
abstract class Response<out T>

// Defines a generic polymorphic subtype
@Serializable
@SerialName("OkResponse")
data class OkResponse<out T>(val data: T) : Response<T>()

@Serializable
abstract class Project {
    abstract val name: String
}

// Defines a subtype used as a generic value
@Serializable
@SerialName("OwnedProject")
data class OwnedProject(override val name: String, val owner: String) : Project()

// Defines serializers for a polymorphic hierarchy with generic subtypes
val responseModule = SerializersModule {
    polymorphic(Response::class) {
        // Registers the generic subtype
        // with a serializer that specifies a PolymorphicSerializer
        subclass(OkResponse.serializer(PolymorphicSerializer(Any::class)))
    }
    polymorphic(Any::class) {
        // Registers the subtype used as the generic value
        subclass(OwnedProject::class)
    }
    polymorphic(Project::class) {
        // Registers the same subtype for the static base type
        subclass(OwnedProject::class)
    }
}

// Creates a Json instance with the registered serializers
val format = Json { serializersModule = responseModule }

fun main() {
    // Uses a generic polymorphic type with a concrete subtype
    val data: Response<Project> = OkResponse(OwnedProject("kotlinx.serialization", "kotlin"))

    val jsonString = format.encodeToString(data)
    println(jsonString)
    // {"type":"OkResponse","data":{"type":"OwnedProject","name":"kotlinx.serialization","owner":"kotlin"}}

    val deserializedData = format.decodeFromString<Response<Project>>(jsonString)
    println(deserializedData)
    // OkResponse(data=OwnedProject(name=kotlinx.serialization, owner=kotlin))
}
//sampleEnd
```
{kotlin-runnable="true"}

在此示例中，使用 `PolymorphicSerializer(Any::class)` 后，泛型子类型 `OkResponse` 就可以携带
任何已按多态方式注册为 `Any` 子类型的值进行序列化。

### 合并多个 `SerializersModule` 实例 {id=merge-multiple-serializersmodule-instances}

随着应用程序逐渐扩大、源码拆分为多个模块，在单个 `SerializersModule` 中管理所有类层次结构会变得困难。

可以使用 [`plus`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/plus.html) 操作符合并多个 `SerializersModule` 实例，
在同一个 `Json` 格式实例中使用它们。

示例如下。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

@Serializable
abstract class Response<out T>

@Serializable
data class OkResponse<out T>(val data: T) : Response<T>()

val responseModule = SerializersModule {
    polymorphic(Response::class) {
        subclass(OkResponse.serializer(PolymorphicSerializer(Any::class)))
    }
}

@Serializable
abstract class Project {
   abstract val name: String
}

@Serializable
data class OwnedProject(override val name: String, val owner: String) : Project()


val projectModule = SerializersModule {
    fun PolymorphicModuleBuilder<Project>.registerProjectSubclasses() {
        subclass(OwnedProject::class)
    }
    polymorphic(Any::class) { registerProjectSubclasses() }
    polymorphic(Project::class) { registerProjectSubclasses() }
}
//sampleStart
// Merges the SerializersModule instances from both hierarchies
val format = Json { serializersModule = projectModule + responseModule }
//sampleEnd

fun main() {
    val data: Response<Project> = OkResponse(OwnedProject("kotlinx.serialization", "kotlin"))
    val string = format.encodeToString(data)
    println(string)
    // {"type":"OkResponse","data":{"type":"OwnedProject","name":"kotlinx.serialization","owner":"kotlin"}}

    println(format.decodeFromString<Response<Project>>(string))
    // OkResponse(data=OwnedProject(name=kotlinx.serialization, owner=kotlin))
}
```
{kotlin-runnable="true"}

要在 `SerializersModule` 代码块内合并模块，请使用 [`include()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-serializers-module-builder/include.html) 函数。

```kotlin
// Merges multiple SerializersModule instances using include()
val combinedModule = SerializersModule {
    include(projectModule)
    include(responseModule)
}
```

> 如果公开库或共享模块的 `SerializersModule`，使用方就可以将其与自己的 `SerializersModule` 合并。
>
{style="tip"}

### 使用默认反序列化器处理未知的多态子类型 {id=deserialize-unknown-polymorphic-subtypes-with-a-default-deserializer}

反序列化多态数据时，Kotlin 序列化根据 `type` 属性确定子类型。
如果该子类型尚未注册，反序列化就会失败并抛出 `SerializationException`。

可以定义默认反序列化器来处理未注册或未知的多态子类型。

在以下示例中，`Project` 是基类型，`OwnedProject` 是已注册的子类型，`BasicProject` 用于表示未知的项目子类型。

```kotlin
@Serializable
abstract class Project {
    abstract val name: String
}

// Represents unknown project types
@Serializable
data class BasicProject(override val name: String, val type: String): Project()

@Serializable
@SerialName("OwnedProject")
data class OwnedProject(override val name: String, val owner: String) : Project()
```

要处理 `Project` 的未知多态子类型，请为该基类型配置默认反序列化器。
在 `polymorphic()` 代码块中使用 [`defaultDeserializer()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-polymorphic-module-builder/default-deserializer.html) 函数，指定遇到未注册子类型时使用的反序列化器。

```kotlin
val module = SerializersModule {
    polymorphic(Project::class) {
        subclass(OwnedProject::class)
        defaultDeserializer { BasicProject.serializer() }
    }
}
```

使用此 `SerializersModule` 配置，可以同时反序列化已注册和未注册的子类型。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.modules.*

@Serializable
abstract class Project {
    abstract val name: String
}

// Represents unknown project types
@Serializable
data class BasicProject(override val name: String, val type: String): Project()

@Serializable
@SerialName("OwnedProject")
data class OwnedProject(override val name: String, val owner: String) : Project()

// Registers a default deserializer for unknown Project subtypes
val module = SerializersModule {
    polymorphic(Project::class) {
        subclass(OwnedProject::class)
        defaultDeserializer { BasicProject.serializer() }
    }
}

//sampleStart
val format = Json { serializersModule = module }

fun main() {
    // Deserializes both a known and an unknown Project subtype
    println(format.decodeFromString<List<Project>>("""
        [
            {"type":"unknown","name":"example"},
            {"type":"OwnedProject","name":"kotlinx.serialization","owner":"kotlin"}
        ]
    """))
    // [BasicProject(name=example, type=unknown), OwnedProject(name=kotlinx.serialization, owner=kotlin)]
}
//sampleEnd
```
{kotlin-runnable="true"}

在此示例中，对于未知子类型，默认反序列化器不再根据 `type` 字段区分它们，而是统一使用插件为 `BasicProject` 生成的序列化器。
这种做法的前提是未知子类型符合某种已知的结构。

对于 JSON，如果未知子类型包含额外属性，但其余结构符合默认反序列化器的要求，还可以将格式配置为[忽略未知键](serialization-json-configuration.md#ignore-unknown-keys)。
如果未知输入的结构各不相同，请使用[自定义序列化器](serialization-create-and-use-serializers.md#create-custom-serializers)。

> 如需在反序列化期间更灵活地处理 JSON 输入，请参阅[修改 JSON 结构](serialization-transform-json.md#modify-json-structure)。
>
{style="tip"}

### 使用默认序列化器序列化多态类型 {id=serialize-polymorphic-types-with-a-default-serializer}

无需逐一注册所有具体子类型，也可以序列化声明为多态基类型的值。
如果无法访问完整的类型层次结构，或者层次结构经常变化，这种方式就很有用。

具体步骤如下。

1. 在 `SerializersModule` 代码块中调用 [`polymorphicDefaultSerializer()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization.modules/-serializers-module-builder/polymorphic-default-serializer.html) 函数。
2. 向 `polymorphicDefaultSerializer()` 传入一个 lambda 表达式，根据运行时的值返回相应的 [`SerializationStrategy`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serialization-strategy/)。

下面的示例中有两个私有类 `CatImpl` 和 `DogImpl`。
为了保持它们的可见性不变，可以为 `Animal` 注册默认序列化器，通过公开接口判断运行时类型并选择相应的序列化器。

```kotlin
interface Animal

interface Cat : Animal {
    val catType: String
}

interface Dog : Animal {
    val dogType: String
}

private class CatImpl : Cat {
    override val catType: String = "Tabby"
}

private class DogImpl : Dog {
    override val dogType: String = "Husky"
}

object AnimalProvider {
    fun createCat(): Cat = CatImpl()
    fun createDog(): Dog = DogImpl()
}

// Registers a default serializer for unknown Animal subtypes
val module = SerializersModule {
    polymorphicDefaultSerializer(Animal::class) { instance ->
        @Suppress("UNCHECKED_CAST")
        // Determines the appropriate serializer using a when block
        when (instance) {
            is Cat -> CatSerializer as SerializationStrategy<Animal>
            is Dog -> DogSerializer as SerializationStrategy<Animal>
            else -> null
        }
    }
}
```

先为 `Cat` 和 `Dog` 定义序列化器，再创建一个 `Json` 实例，通过 `serializersModule` 属性为它指定上述 `SerializersModule`。这样就能以多态方式序列化 `Animal` 类型的值。

```kotlin
// Imports declarations from the serialization library
import kotlinx.serialization.*
import kotlinx.serialization.json.*
import kotlinx.serialization.descriptors.*
import kotlinx.serialization.encoding.*
import kotlinx.serialization.modules.*

interface Animal

interface Cat : Animal {
    val catType: String
}

interface Dog : Animal {
    val dogType: String
}

private class CatImpl : Cat {
    override val catType: String = "Tabby"
}

private class DogImpl : Dog {
    override val dogType: String = "Husky"
}

object AnimalProvider {
    fun createCat(): Cat = CatImpl()
    fun createDog(): Dog = DogImpl()
}

// Registers a default serializer for unknown Animal subtypes
val module = SerializersModule {
    polymorphicDefaultSerializer(Animal::class) { instance ->
        @Suppress("UNCHECKED_CAST")
        // Determines the appropriate serializer using a when block based on the runtime value
        when (instance) {
            is Cat -> CatSerializer as SerializationStrategy<Animal>
            is Dog -> DogSerializer as SerializationStrategy<Animal>
            else -> null
        }
    }
}

//sampleStart
// Defines custom serializers
object CatSerializer : SerializationStrategy<Cat> {
    override val descriptor = buildClassSerialDescriptor("Cat") {
        element<String>("catType")
    }

    override fun serialize(encoder: Encoder, value: Cat) {
        encoder.encodeStructure(descriptor) {
            encodeStringElement(descriptor, 0, value.catType)
        }
    }
}

object DogSerializer : SerializationStrategy<Dog> {
    override val descriptor = buildClassSerialDescriptor("Dog") {
        element<String>("dogType")
    }

    override fun serialize(encoder: Encoder, value: Dog) {
        encoder.encodeStructure(descriptor) {
            encodeStringElement(descriptor, 0, value.dogType)
        }
    }
}

val format = Json { serializersModule = module }

fun main() {
    // Serializes an instance of Cat
    println(format.encodeToString<Animal>(AnimalProvider.createCat()))
    // {"type":"Cat","catType":"Tabby"}
}
//sampleEnd
```
{kotlin-runnable="true"}

## 下一步 {id=what-s-next}

* 阅读[创建和使用序列化器](serialization-create-and-use-serializers.md)，学习如何获取编译器生成的序列化器、创建自定义序列化器以及使用序列化器。
