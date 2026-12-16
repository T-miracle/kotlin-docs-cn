[//]: # (title: 可预测性)

要设计健壮、易用的 Kotlin 库，需要预先考虑常见的使用场景，留出扩展空间，并通过 API 约束用户的使用方式。妥善设置默认值、处理错误和管理状态，既能让用户顺利完成任务，也有助于保持库的设计完整性和质量。

## 让默认行为符合预期 {id=do-the-right-thing-by-default}

针对每种使用场景，先想清楚在一切顺利时用户通常会怎样操作，再据此设置默认值。即使用户没有手动填写这些值，库也应该能正常工作。

例如，使用 [Ktor 的 `HttpClient`](https://ktor.io/docs/client-create-new-application.html) 时，最常见的需求是向服务器发送 GET 请求。只需提供必要的信息即可完成这项任务。

```kotlin
val client = HttpClient(CIO)
val response: HttpResponse = client.get("https://ktor.io/")
```

用户无需手动填写必需的 HTTP 请求头，也无需为响应中可能出现的各种状态码自定义事件处理器。

如果某个场景没有明显的常规操作流程，或者某个参数应该有默认值，却找不到一个大家都能接受的选项，就可能需要重新分析需求。

## 留出扩展空间 {id=allow-opportunities-for-extension}

如果无法预先判断哪种做法最合适，就让用户自行选择。库也应该允许用户提供自己的实现或使用第三方扩展。

例如，使用 [Ktor 的 `HttpClient`](https://ktor.io/docs/client-serialization.html) 时，建议用户在配置客户端时安装内容协商插件，并指定希望使用的序列化格式。

```kotlin
val client = HttpClient(CIO) {
    install(ContentNegotiation) {
        json(Json {
            prettyPrint = true
            isLenient = true
        })
    }
}
```

用户可以自行选择安装哪些插件，也可以通过[专门用于定义客户端插件的 API](https://ktor.io/docs/client-custom-plugins.html) 创建自己的插件。

此外，用户还可以为库中的类型定义扩展函数和扩展属性。作为库作者，你可以在[设计时就考虑扩展的需求](api-guidelines-readability.md#use-extension-functions-and-properties)，并确保每种类型所表达的核心概念都很清晰，方便用户编写扩展。

## 避免不符合设计意图或无效的扩展 {id=prevent-unwanted-and-invalid-extensions}

限制库的扩展方式，避免用户通过扩展违背原有设计，或构造出违反领域规则的情况。

例如，在数据与 JSON 之间转换时，JSON 格式只支持六种值，分别是 `object`、`array`、`number`、`string`、`boolean` 和 `null`。

如果你将 `JsonElement` 定义为开放类或普通接口，用户就能定义 `JsonDate` 这样的无效子类型。可以将 `JsonElement` 声明为密封接口，再为每种合法的值提供一个实现。

```kotlin
sealed interface JsonElement

class JsonNumber(val value: Number) : JsonElement
class JsonObject(val values: Map<String, JsonElement>) : JsonElement
class JsonArray(val values: List<JsonElement>) : JsonElement
class JsonBoolean(val value: Boolean) : JsonElement
class JsonString(val value: String) : JsonElement
object JsonNull : JsonElement
```

使用密封类型后，即使没有 `else` 分支，编译器也能检查 `when` 表达式是否穷尽了所有情况。这有助于提高代码的可读性和一致性。

## 避免暴露可变状态 {id=avoid-exposing-mutable-state}

处理多个值时，API 应尽量使用只读集合作为参数类型或返回类型。普通的可变集合不保证线程安全，还会使库的行为更复杂、更难预测。

例如，用户修改 API 返回的可变集合时，可能无法判断自己改动的是库内部的数据结构还是它的副本。同样，如果用户把集合传给库后仍能修改其中的值，他们也很难判断这些改动是否会影响库的内部行为。

数组的元素可以修改，因此应尽量避免在 API 中使用数组。如果必须使用，请先进行防御性复制，再与用户共享数据，防止内部数据结构被意外修改。

使用展开运算符将已有数组传给 `vararg` 参数时，编译器会自动进行防御性复制。

在下面的示例中，修改原数组不会改变 `demo()` 返回的数组。

```kotlin
fun main() {
    fun demo(vararg input: String): Array<out String> = input

    val originalArray = arrayOf("one", "two", "three", "four")
    val newArray = demo(*originalArray)

    originalArray[1] = "ten"

    //prints "one, ten, three, four"
    println(originalArray.joinToString())

    //prints "one, two, three, four"
    println(newArray.joinToString())
}
```

## 验证输入和状态 {id=validate-inputs-and-state}

为了确保调用方式正确，请在执行实际操作之前验证输入和当前状态。用 [`require`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/require.html) 验证输入，用 [`check`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/check.html) 验证当前状态。

当条件为 `false` 时，`require` 会抛出 [`IllegalArgumentException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-argument-exception/#kotlin.IllegalArgumentException)，立即中止函数执行并给出相应的错误消息。

```kotlin
fun saveUser(username: String, password: String) {
    require(username.isNotBlank()) { "Username should not be blank" }
    require(username.all { it.isLetterOrDigit() }) {
        "Username can only contain letters and digits, was: $username"
    }
    require(password.isNotBlank()) { "Password should not be blank" }
    require(password.length >= 7) {
        "Password must contain at least 7 characters"
    }

    /* Implementation can proceed */
}

```

错误消息应包含有助于用户定位问题的输入值。例如，上面的用户名包含非法字符时，错误消息会显示用户输入的名称。如果显示某个值可能泄露敏感信息，让攻击者有机可乘，就应省略该值。因此，提示密码长度不足的消息中没有包含密码本身。

同样，当条件为 `false` 时，`check` 会抛出 [`IllegalStateException`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-illegal-state-exception/#kotlin.IllegalStateException)。可以用它检查实例的状态，例如在结算之前检查购物车是否为空。

```kotlin
class ShoppingCart {
    private val contents = mutableListOf<Item>()

    fun addItem(item: Item) {
       contents.add(item)
    }

    fun purchase(): Amount {
       check(contents.isNotEmpty()) {
           "Cannot purchase an empty cart"
       }
       // Calculate and return amount
    }
}
```

## 下一步 {id=next-step}

下一节将介绍如何提高库的[可调试性](api-guidelines-debuggability.md)。
