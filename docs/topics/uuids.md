[//]: # (title: 通用唯一标识符（UUID）)
<web-summary>学习在 Kotlin 中生成、解析、格式化和序列化 UUID，以及在多平台代码和 JVM 代码中使用 UUID。</web-summary>

[`Uuid`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/) 类表示通用唯一标识符（UUID），也称为全局唯一标识符（GUID）。

`Uuid` 是一个 128 位的值，可用于唯一标识某个实体，无需依赖集中分配 ID 的系统。这使得 UUID 很适合分布式应用、数据库、客户端生成的记录以及 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 应用。

处理 UUID 时，请使用 `Uuid` 类。与普通字符串相比，专用类型更能明确表达代码的意图，也能防止误用无效值。

要在项目中使用 UUID，请从 `kotlin.uuid` 包导入 `Uuid` 类：

```kotlin
import kotlin.uuid.Uuid
```

## 生成 UUID {id=generate-uuids}

对于用户 ID、数据库记录 ID 等常规标识符，可以用 [`Uuid.random()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/random.html) 函数随机生成版本 4 的 UUID：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val id = Uuid.random()
    println(id)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0"}

也可以通过以下[实验性](components-stability.md#stability-levels-explained)函数生成指定版本的 UUID：

* [`Uuid.generateV4()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/generate-v4.html) 与 `Uuid.random()` 生成的 UUID 类型相同，函数名明确指出生成的是版本 4 的 UUID。
* [`Uuid.generateV7()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/generate-v7.html) 生成版本 7 的 UUID，其中包含可用于排序的时间戳。
* [`Uuid.generateV7NonMonotonicAt()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/generate-v7-non-monotonic-at.html) 生成对应指定时刻的版本 7 UUID。

这三个生成函数仍处于实验阶段。要选择加入，请使用 `@OptIn(ExperimentalUuidApi::class)` 注解，或在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-opt-in=kotlin.uuid.ExperimentalUuidApi")
    }
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-opt-in=kotlin.uuid.ExperimentalUuidApi</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

以下示例展示如何生成指定版本的 UUID：

```kotlin
import kotlin.time.Instant
import kotlin.time.ExperimentalTime
import kotlin.uuid.Uuid

@OptIn(kotlin.uuid.ExperimentalUuidApi::class, ExperimentalTime::class)
fun main() {
    // Generates a version 4 UUID
    val idVersion4 = Uuid.generateV4()
    println(idVersion4)

    // Generates a version 7 UUID
    val idVersion7 = Uuid.generateV7()
    println(idVersion7)

    // Generates a version 7 UUID for the specified timestamp
    val timestamp = Instant.fromEpochMilliseconds(1757440583000L)
    val idVersion7SpecificTime = Uuid.generateV7NonMonotonicAt(timestamp)
    println(idVersion7SpecificTime)
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.3"}

## 解析 UUID {id=parse-uuids}

在 URL 参数或数据库记录等场景中，UUID 常以字符串表示。

要将 `String` 值转换为 `Uuid` 值，请使用 [`Uuid.parse()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/parse.html) 函数：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val id = Uuid.parse("de2bc56c-ea73-4f3c-8a37-5a46fdb2d79a")
    println(id)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0"}

`Uuid.parse()` 既接受带连字符的标准十六进制格式，也接受不带连字符的十六进制格式。

如果输入无效，`Uuid.parse()` 会抛出 `IllegalArgumentException`：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val id = Uuid.parse("10")
    println(id)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0"}

如果应用只接受一种表示形式，请使用对应格式的解析函数：

* [`Uuid.parseHexDash()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/parse-hex-dash.html) 解析带连字符的十六进制字符串。
* [`Uuid.parseHex()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/parse-hex.html) 解析不带连字符的十六进制字符串。

例如：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val standard = Uuid.parseHexDash("de2bc56c-ea73-4f3c-8a37-5a46fdb2d79a")
    val compact = Uuid.parseHex("de2bc56cea734f3c8a375a46fdb2d79a")

    println(standard)
    println(compact)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.3"}

如果 UUID 来自外部，且需要安全地处理无效输入，请使用 [`Uuid.parseOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/parse-or-null.html)、[`Uuid.parseHexDashOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/parse-hex-dash-or-null.html) 或 [`Uuid.parseHexOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/parse-hex-or-null.html)。输入无效时，这些函数会返回 `null`：

```kotlin
fun parseId(input: String): Uuid? {
    return Uuid.parseOrNull(input)
}
```

## 将 UUID 转换为字符串 {id=convert-uuids-to-strings}

以下函数可将 `Uuid` 值转换为 `String` 值：

* [`toString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/to-string.html) 返回标准字符串表示。
* [`toHexDashString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/to-hex-dash-string.html) 返回带连字符的十六进制字符串。
* [`toHexString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/to-hex-string.html) 返回不带连字符的十六进制字符串。

例如：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val id = Uuid.parse("de2bc56c-ea73-4f3c-8a37-5a46fdb2d79a")

    println(id.toString())
    // de2bc56c-ea73-4f3c-8a37-5a46fdb2d79a
    println(id.toHexDashString())
    // de2bc56c-ea73-4f3c-8a37-5a46fdb2d79a
    println(id.toHexString())
    // de2bc56cea734f3c8a375a46fdb2d79a
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.3"}

## 比较 UUID {id=compare-uuids}

可以用 `==` 运算符判断两个 `Uuid` 值是否相等。

Kotlin 比较的是 UUID 的数值。只要表示的是同一个 128 位的值，即使文本格式不同，两个 UUID 也相等：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val first = Uuid.parse("de2bc56c-ea73-4f3c-8a37-5a46fdb2d79a")
    val second = Uuid.parse("de2bc56cea734f3c8a375a46fdb2d79a")

    println(first == second)
    // true
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.3"}

直接比较字符串会把格式不同的同一个标识符视为两个不同的值。比较 `Uuid` 时检查的是标识符的实际值，因此更可靠。

`Uuid` 实现了 `Comparable<Uuid>` 接口，因此可以使用 `sorted()` 等标准集合函数对 UUID 排序。此时 Kotlin 按字典序从最高有效位到最低有效位依次比较：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val first = Uuid.generateV7()
    val second = Uuid.generateV7()

    val sorted = listOf(first, second).sorted()
    println(sorted)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.3"}

## 处理二进制表示 {id=work-with-binary-representations}

有些 API、存储格式和二进制协议使用以下两种形式之一来存储 128 位的 UUID 值：

* 长度为 16 的字节数组
* 两个 64 位的值

与要求使用二进制 UUID 数据的系统交换 UUID 时，可以采用这些表示形式。

使用 [`.toByteArray()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/to-byte-array.html) 和 [`Uuid.fromByteArray()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/from-byte-array.html) 函数，可以在 UUID 和 16 字节的二进制表示之间相互转换：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val id = Uuid.random()

    val bytes = id.toByteArray()
    val original = Uuid.fromByteArray(bytes)

    println(id)

    println(bytes)
    println(original)

    println(id == original)
    // true
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0"}

Kotlin 没有内置的 128 位整数类型，因此也可以用两个 `Long` 值分别存储同一个 UUID 的两部分：

* `mostSignificantBits` 参数对应 UUID 的高 64 位。
* `leastSignificantBits` 参数对应 UUID 的低 64 位。

要用两个 `Long` 值创建 `Uuid` 值，请使用 [`Uuid.fromLongs()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/-companion/from-longs.html) 函数：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val id = Uuid.fromLongs(
        mostSignificantBits = -4653685776373167443,
        leastSignificantBits = -6288180676521310383.toLong()
    )
    println(id)
    // bf6ac971-52fd-4aad-a8bb-e4fdac78c751
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0"}

要从已有的 `Uuid` 值中提取这两部分，请使用 [`Uuid.toLongs()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/-uuid/to-longs.html) 函数：

```kotlin
import kotlin.uuid.Uuid

fun main() {
//sampleStart
    val id = Uuid.random()

    id.toLongs { mostSignificantBits, leastSignificantBits ->
        println(mostSignificantBits)
        println(leastSignificantBits)
    }
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0"}

## 序列化 UUID {id=serialize-uuids}

Kotlin 支持序列化 `Uuid` 值，方便你在 Kotlin 代码之外存储或传输 UUID，例如在配置文件中存储，或通过 JSON API 传输。

除非应用要求使用其他格式，否则建议将 `Uuid` 序列化为字符串。[`kotlinx.serialization`](serialization.md) 库采用带连字符的十六进制格式：

```kotlin
//sampleStart
import kotlin.uuid.Uuid
import kotlinx.serialization.Serializable
import kotlinx.serialization.encodeToString
import kotlinx.serialization.json.Json

@Serializable
data class User(
    val id: Uuid,
    val name: String
)

fun main() {
    val user = User(
        id = Uuid.parse("de2bc56cea734f3c8a375a46fdb2d79a"),
        name = "Kotlin"
    )

    println(Json.encodeToString(user))
    // {"id":"de2bc56c-ea73-4f3c-8a37-5a46fdb2d79a","name":"Kotlin"}
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.3"}

## 在 Java API 中使用 UUID {id=use-uuids-with-java-apis}

Java 使用 `java.util.UUID` 类表示 UUID。在 JVM 上，Java API 可能接受或返回这种类型的值。虽然 `java.util.UUID` 和 `kotlin.uuid.Uuid` 都表示 UUID，但它们是两种不同的类型。

在 Kotlin 和 Java 之间传递 UUID 时，请显式转换类型：

* 用 [`.toKotlinUuid()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/to-kotlin-uuid.html) 扩展函数将 Java UUID 转换为 Kotlin UUID：

  ```kotlin
  import kotlin.uuid.toKotlinUuid

  val kotlinId: Uuid = javaId.toKotlinUuid()
  ```

* 用 [`.toJavaUuid()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/to-java-uuid.html) 扩展函数将 Kotlin UUID 转换为 Java UUID：

  ```kotlin
  import kotlin.uuid.toJavaUuid

  val javaId: java.util.UUID = kotlinId.toJavaUuid()
  ```

借助这些函数，即使在 JVM 上与 Java 互操作，也可以在 Kotlin 代码中统一用 `Uuid` 表示 UUID。

> `java.util.UUID` 和 `kotlin.uuid.Uuid` 各自都支持比较，但排序结果可能不同。
> 从 Java API 迁移到 Kotlin API 前，请检查所有依赖 UUID 排序的代码。
>
{style="note"}

Kotlin 还支持操作 Java 缓冲区。可以用以下 JVM 专属函数读写 `ByteBuffer` 中的 UUID：

* [`.getUuid()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/get-uuid.html) 从缓冲区读取 UUID。
* [`.putUuid()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.uuid/put-uuid.html) 将 UUID 写入缓冲区。
