[//]: # (title: 中级：作用域函数)

<no-index/>


本章将在扩展函数的基础上介绍作用域函数，帮助你写出更符合 Kotlin 惯用写法的代码。

## 作用域函数 {id=scope-functions}

编程中的作用域是指可以通过名称访问变量或对象的代码范围。常见的作用域包括全局作用域和局部作用域：

* **全局作用域**中的变量或对象可以在整个程序中访问。
* **局部作用域**中的变量或对象只能在声明它们的代码块或函数内部访问。

Kotlin 提供了作用域函数，让你可以围绕某个对象创建临时作用域，并在其中执行一段代码。

在临时作用域中，无需反复写出对象名称。根据所用的作用域函数，你可以通过 `this` 访问作为接收者的对象，或通过默认参数名 `it` 访问作为实参传入的对象。

Kotlin 提供了五个作用域函数，分别是 `let`、`apply`、`run`、`also` 和 `with`。

每个作用域函数都接收一个 Lambda 表达式，返回对象本身或 Lambda 表达式的结果。下面逐一介绍它们的用法。

> 你也可以观看 Kotlin 开发者布道师 Sebastian Aigner 关于作用域函数的演讲[回归标准库：充分利用 Kotlin 标准库](https://youtu.be/DdvgvSHrN9g?feature=shared&t=1511)。
> 
{style="tip"}

### `let` {id=let}

如果你想在确认对象非空后对它执行操作，再使用操作的结果，可以将安全调用与 `let` 结合使用。

请看下面的示例：

```kotlin
fun sendNotification(recipientAddress: String): String {
    println("Yo $recipientAddress!")
    return "Notification sent!"
}

fun getNextAddress(): String {
    return "sebastian@jetbrains.com"
}

fun main() {
    val address: String? = getNextAddress()
    sendNotification(address)
}
```
{validate = "false"}

该示例包含两个函数：
* `sendNotification()` 接收参数 `recipientAddress`，返回一个字符串。
* `getNextAddress()` 不接收参数，返回一个字符串。

示例将变量 `address` 声明为可空类型 `String?`。然而，`sendNotification()` 要求传入非空字符串，因此直接将 `address` 传给它会导致编译错误：

```text
Argument type mismatch: actual type is 'String?', but 'String' was expected.
```

在初级之旅中，你已经学会了用 `if` 检查空值，也学习了 [Elvis 运算符 `?:`](kotlin-tour-null-safety.md#use-elvis-operator)。如果后续代码需要使用调用结果，该怎么办？一种方法是使用带 `else` 分支的 `if` 表达式：

```kotlin
fun sendNotification(recipientAddress: String): String {
    println("Yo $recipientAddress!")
    return "Notification sent!"
}

fun getNextAddress(): String {
    return "sebastian@jetbrains.com"
}

fun main() { 
    //sampleStart
    val address: String? = getNextAddress()
    val confirm = if(address != null) {
        sendNotification(address)
    } else { null }
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-let-non-null-if"}

不过，更加简洁的方式是使用 `let` 作用域函数：

```kotlin
fun sendNotification(recipientAddress: String): String {
    println("Yo $recipientAddress!")
    return "Notification sent!"
}

fun getNextAddress(): String {
    return "sebastian@jetbrains.com"
}

fun main() {
    //sampleStart
    val address: String? = getNextAddress()
    val confirm = address?.let {
        sendNotification(it)
    }
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-let-non-null"}

示例的执行过程如下：
* 创建了名为 `address` 和 `confirm` 的变量。
* 使用安全调用在 `address` 上调用 `let`。
* 仅当 `address` 非空时，才进入 `let` 创建的临时作用域。
* 执行传给 `let` 的 Lambda 表达式，在其中调用 `sendNotification()`。
* 在 Lambda 表达式中使用 `it` 引用非空的地址字符串。
* 将整个安全调用表达式的结果赋给变量 `confirm`。

这样既能处理 `address` 为 `null` 的情况，又能在后续代码中使用 `confirm`。

### `apply` {id=apply}

如果想在创建对象时就完成配置，可以使用 `apply`，把初始化代码集中在一起，让代码更易读、更易维护。

请看下面的示例：

```kotlin
class Client() {
    var token: String? = null
    fun connect() = println("connected!")
    fun authenticate() = println("authenticated!")
    fun getData() : String {
        println("getting data!")
        return "Mock data"
    }
}

val client = Client()

fun main() {
    client.token = "asdf"
    client.connect()
    // connected!
    client.authenticate()
    // authenticated!
    client.getData()
    // getting data!
}
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-apply-before"}

该示例中有一个 `Client` 类，它包含一个名为 `token` 的属性和三个成员函数：`connect()`、`authenticate()` 和 `getData()`。

示例在 `main()` 函数中创建了 `client` 作为 `Client` 类的实例，然后再初始化它的 `token` 属性并调用其成员函数。

在实际项目中，创建实例和配置实例的代码可能相隔很远。使用 `apply` 可以把创建实例、配置属性和调用成员函数的代码写在一起：

```kotlin
class Client() {
    var token: String? = null
    fun connect() = println("connected!")
    fun authenticate() = println("authenticated!")
    fun getData() : String {
        println("getting data!")
        return "Mock data"
    }
}
//sampleStart
val client = Client().apply {
    token = "asdf"
    connect()
    // connected!
    authenticate()
    // authenticated!
}

fun main() {
    client.getData()
    // getting data!
}
//sampleEnd
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-apply-after"}

该示例：

* 创建了 `client` 作为 `Client` 类的实例。
* 在 `client` 实例上使用了 `apply` 作用域函数。
* 在 `apply` 作用域函数内部创建了一个临时作用域，因此在访问属性或函数时无需显式引用 `client` 实例。
* 将一个 Lambda 表达式传入 `apply` 作用域函数，在其中更新 `token` 属性并调用 `connect()` 和 `authenticate()` 函数。
* 在 `main()` 函数中对 `client` 实例调用 `getData()` 成员函数。

当初始化代码较长时，这种写法尤其方便。

### `run` {id=run}

与 `apply` 一样，`run` 也能用来初始化对象。如果你还需要立即计算并返回一个结果，就更适合使用 `run`。

我们继续前面 `apply` 函数的示例，这一次，你希望将 `connect()` 和 `authenticate()` 函数组合在一起，以便在每次请求时都调用它们。

例如：

```kotlin
class Client() {
    var token: String? = null
    fun connect() = println("connected!")
    fun authenticate() = println("authenticated!")
    fun getData() : String {
        println("getting data!")
        return "Mock data"
    }
}

//sampleStart
val client: Client = Client().apply {
    token = "asdf"
}

fun main() {
    val result: String = client.run {
        connect()
        // connected!
        authenticate()
        // authenticated!
        getData()
        // getting data!
    }
}
//sampleEnd
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-run"}

该示例：

* 创建了 `client` 作为 `Client` 类的实例。
* 在 `client` 实例上使用了 `apply` 作用域函数。
* 在 `apply` 作用域函数内部创建了一个临时作用域，因此在访问属性或函数时无需显式引用 `client` 实例。
* 将一个 Lambda 表达式传入 `apply` 作用域函数，在其中更新 `token` 属性。

`main()` 函数：

* 创建了一个类型为 `String` 的 `result` 变量。
* 在 `client` 实例上使用了 `run` 作用域函数。
* 在 `run` 作用域函数内部创建了一个临时作用域，因此在访问属性或函数时无需显式引用 `client` 实例。
* 将一个 Lambda 表达式传入 `run` 作用域函数，在其中调用 `connect()`、`authenticate()` 和 `getData()` 函数。
* 将最后一个表达式 `getData()` 的返回值赋给 `result`。

现在，你可以在代码的后续部分继续使用返回的结果。

### `also` {id=also}

如果想在继续使用对象前执行记录日志之类的额外操作，可以使用 `also`。它会在操作完成后返回对象本身。

请看下面的示例：

```kotlin
fun main() {
    val medals: List<String> = listOf("Gold", "Silver", "Bronze")
    val reversedLongUppercaseMedals: List<String> =
        medals
            .map { it.uppercase() }
            .filter { it.length > 4 }
            .reversed()
    println(reversedLongUppercaseMedals)
    // [BRONZE, SILVER]
}
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-also-before"}

该示例：

* 创建了 `medals` 变量，包含一个字符串列表。
* 创建了 `reversedLongUpperCaseMedals` 变量，类型为 `List<String>`。
* 在 `medals` 变量上使用了 `.map()` 扩展函数。
* 传给 `.map()` 的 Lambda 表达式用 `it` 指代当前元素，并调用它的 `.uppercase()` 扩展函数。
* 对转换后的列表调用 `.filter()` 扩展函数。
* 传给 `.filter()` 的 Lambda 表达式用作谓词，通过 `it` 引用当前元素，检查其长度是否大于 4。
* 使用 `.reversed()` 扩展函数对结果进行反转。
* 将最终结果赋值给 `reversedLongUpperCaseMedals` 变量。
* 打印 `reversedLongUpperCaseMedals` 变量中的列表。

要了解每一步生成的列表是什么样的，可以用 `also` 在链式调用之间插入日志：

```kotlin
fun main() {
    val medals: List<String> = listOf("Gold", "Silver", "Bronze")
    val reversedLongUppercaseMedals: List<String> =
        medals
            .map { it.uppercase() }
            .also { println(it) }
            // [GOLD, SILVER, BRONZE]
            .filter { it.length > 4 }
            .also { println(it) }
            // [SILVER, BRONZE]
            .reversed()
    println(reversedLongUppercaseMedals)
    // [BRONZE, SILVER]
}
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-also-after"}

修改后的示例执行以下操作：

* 在链式调用的不同位置插入 `also`。
* 每次调用 `also` 都会为当前步骤的结果创建一个临时作用域。
* 传给 `also` 的 Lambda 表达式使用 `println(it)` 输出当前列表。

`also` 返回接收者本身，因此很适合在链式调用中记录日志、调试或执行其他不改变调用链结果的操作。

### `with` {id=with}

与其他作用域函数不同，`with` 不是扩展函数，因此语法有所不同。你需要将接收者对象作为参数传入 `with`。

当你希望对一个对象调用多个函数时，可以使用 `with` 作用域函数。

请看下面的示例：

```kotlin
class Canvas {
    fun rect(x: Int, y: Int, w: Int, h: Int): Unit = println("$x, $y, $w, $h")
    fun circ(x: Int, y: Int, rad: Int): Unit = println("$x, $y, $rad")
    fun text(x: Int, y: Int, str: String): Unit = println("$x, $y, $str")
}

fun main() {
    val mainMonitorPrimaryBufferBackedCanvas = Canvas()

    mainMonitorPrimaryBufferBackedCanvas.text(10, 10, "Foo")
    mainMonitorPrimaryBufferBackedCanvas.rect(20, 30, 100, 50)
    mainMonitorPrimaryBufferBackedCanvas.circ(40, 60, 25)
    mainMonitorPrimaryBufferBackedCanvas.text(15, 45, "Hello")
    mainMonitorPrimaryBufferBackedCanvas.rect(70, 80, 150, 100)
    mainMonitorPrimaryBufferBackedCanvas.circ(90, 110, 40)
    mainMonitorPrimaryBufferBackedCanvas.text(35, 55, "World")
    mainMonitorPrimaryBufferBackedCanvas.rect(120, 140, 200, 75)
    mainMonitorPrimaryBufferBackedCanvas.circ(160, 180, 55)
    mainMonitorPrimaryBufferBackedCanvas.text(50, 70, "Kotlin")
}
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-with-before"}

该示例创建了一个 `Canvas` 类，它包含三个成员函数：`rect()`、`circ()` 和 `text()`。
每个成员函数都会根据提供的函数参数打印一条语句。

示例先创建 `Canvas` 实例 `mainMonitorPrimaryBufferBackedCanvas`，再依次调用它的多个成员函数，每次传入不同的实参。

你可以看到，这段代码可读性较差。如果使用 `with` 函数，代码会更加简洁明了：

```kotlin
class Canvas {
    fun rect(x: Int, y: Int, w: Int, h: Int): Unit = println("$x, $y, $w, $h")
    fun circ(x: Int, y: Int, rad: Int): Unit = println("$x, $y, $rad")
    fun text(x: Int, y: Int, str: String): Unit = println("$x, $y, $str")
}

fun main() {
    //sampleStart
    val mainMonitorSecondaryBufferBackedCanvas = Canvas()
    with(mainMonitorSecondaryBufferBackedCanvas) {
        text(10, 10, "Foo")
        rect(20, 30, 100, 50)
        circ(40, 60, 25)
        text(15, 45, "Hello")
        rect(70, 80, 150, 100)
        circ(90, 110, 40)
        text(35, 55, "World")
        rect(120, 140, 200, 75)
        circ(160, 180, 55)
        text(50, 70, "Kotlin")
    }
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-scope-function-with-after"}

该示例：
* 使用 `with` 作用域函数，并将 `mainMonitorSecondaryBufferBackedCanvas` 实例作为接收者。
* 在 `with` 作用域函数内部创建了一个临时作用域，因此在调用成员函数时无需显式引用 `mainMonitorSecondaryBufferBackedCanvas` 实例。
* 将一个 Lambda 表达式传入 `with` 作用域函数，在其中依次调用多个成员函数，并使用不同的函数参数。

现在，这段代码可读性大大提高，你也就不太可能出错了。

## 使用场景概览 {id=use-case-overview}

下表汇总了五种作用域函数及其典型用法。即使还不熟悉它们的内部实现，也可以参考这张表选择适合当前场景的函数。

| 函数 | 如何访问对象 `x` | 返回值 | 使用场景 |
|---------|-----------|-----------|------------------------------|
| `let` | `it` | Lambda 表达式的结果 | 配合安全调用处理非空值，并使用处理结果。 |
| `apply` | `this`    | `x`       | 在对象创建时进行初始化。                 |
| `run` | `this` | Lambda 表达式的结果 | 配置对象并计算结果。 |
| `also`  | `it`      | `x`       | 在返回对象之前完成额外操作。               |
| `with`  | `this`    | Lambda 结果 | 对一个对象调用多个函数。                 |

有关作用域函数的更多信息，请参阅 [作用域函数](scope-functions.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="用安全调用和 let 改写函数" id="scope-functions-exercise-1">

请将 `.getPriceInEuros()` 改写为单表达式函数，使用安全调用运算符 `?.` 和作用域函数 `let`。

<deflist collapsible="true">
    <def title="提示">
        使用安全调用运算符 <code>?.</code> 访问 <code>getProductInfo()</code> 返回的对象的 <code>priceInDollars</code> 属性。
        然后，使用 <code>let</code> 作用域函数将 <code>priceInDollars</code> 的值转换为欧元。
    </def>
</deflist>

```kotlin
data class ProductInfo(val priceInDollars: Double?)

class Product {
    fun getProductInfo(): ProductInfo? {
        return ProductInfo(100.0)
    }
}

// 重写这个函数
fun Product.getPriceInEuros(): Double? {
    val info = getProductInfo()
    if (info == null) return null
    val price = info.priceInDollars
    if (price == null) return null
    return convertToEuros(price)
}

fun convertToEuros(dollars: Double): Double {
    return dollars * 0.85
}

fun main() {
    val product = Product()
    val priceInEuros = product.getPriceInEuros()

    if (priceInEuros != null) {
        println("Price in Euros: €$priceInEuros")
        // Price in Euros: €85.0
    } else {
        println("Price information is not available.")
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetPriceInEurosTest.kt" validate="false" id="kotlin-tour-scope-functions-exercise-1"}

```kotlin
data class ProductInfo(val priceInDollars: Double?)

class Product {
    fun getProductInfo(): ProductInfo? {
        return ProductInfo(100.0)
    }
}

fun Product.getPriceInEuros() = getProductInfo()?.priceInDollars?.let { convertToEuros(it) }

fun convertToEuros(dollars: Double): Double {
    return dollars * 0.85
}

fun main() {
    val product = Product()
    val priceInEuros = product.getPriceInEuros()

    if (priceInEuros != null) {
        println("Price in Euros: €$priceInEuros")
        // Price in Euros: €85.0
    } else {
        println("Price information is not available.")
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetPriceInEurosTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-scope-functions-solution-1"}

</def>
<def title="链式调用 apply 和 also" id="scope-functions-exercise-2">

你有一个 `updateEmail()` 函数，用于更新用户的电子邮件地址。
使用 `apply` 作用域函数更新电子邮件地址，然后使用 `also` 作用域函数打印日志信息：`Updating email for user with ID: ${it.id}`。

```kotlin
data class User(val id: Int, var email: String)

fun updateEmail(user: User, newEmail: String): User = TODO("Replace the TODO() function")

fun main() {
    val user = User(1, "old_email@example.com")
    val updatedUser = updateEmail(user, "new_email@example.com")
    // Updating email for user with ID: 1

    println("Updated User: $updatedUser")
    // Updated User: User(id=1, email=new_email@example.com)
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/UpdateEmailTest.kt" validate="false" id="kotlin-tour-scope-functions-exercise-2"}

```kotlin
data class User(val id: Int, var email: String)

fun updateEmail(user: User, newEmail: String): User = user.apply {
    this.email = newEmail
}.also { println("Updating email for user with ID: ${it.id}") }

fun main() {
    val user = User(1, "old_email@example.com")
    val updatedUser = updateEmail(user, "new_email@example.com")
    // Updating email for user with ID: 1

    println("Updated User: $updatedUser")
    // Updated User: User(id=1, email=new_email@example.com)
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/UpdateEmailTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-scope-functions-solution-2"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-extension-functions.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-lambdas-receiver.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
