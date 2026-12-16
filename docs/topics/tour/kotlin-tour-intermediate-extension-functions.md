[//]: # (title: 中级：扩展函数)

<no-index/>


本章介绍如何使用扩展函数简化代码，以及如何通过面向扩展的设计，让核心功能与可选功能各自独立。

## 扩展函数 {id=extension-functions}

开发软件时，你可能需要在不改动源码的情况下为现有类增加功能。例如，这个类可能来自第三方库。

你可以为类定义 _扩展函数_。调用扩展函数时，和调用成员函数一样，使用点号 `.` 即可。

要理解扩展函数的语法，先来认识**接收者**。你在哪个对象上调用函数，哪个对象就是这次调用的接收者。


![发送者与接收者示例](receiver-highlight.png){width="500"}

在这个例子中，`main()` 函数调用 [`.first()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/first.html) 获取列表的第一个元素。由于调用写作 `readOnlyShapes.first()`，`readOnlyShapes` 引用的列表就是接收者。

声明扩展函数时，在 `fun` 后写出要扩展的类名，再写点号 `.` 和函数名。之后像声明普通函数一样写出参数列表、返回类型和函数体。

例如：

```kotlin
fun String.bold(): String = "<b>$this</b>"

fun main() {
    // “hello” 是接收者
    println("hello".bold())
    // <b>hello</b>
}
```
{kotlin-runnable="true" id="kotlin-tour-extension-function"}

在这个示例中：

* `String` 是被扩展的类。
* `bold` 是扩展函数的名称。
* `.bold()` 扩展函数的返回类型是 `String`。
* `"hello"` 是 `String` 的一个实例，作为接收者。
* 在函数体内，可以通过 [`this` 关键字](keyword-reference.md)访问接收者。
* 字符串模板（`$`）将 `this` 的值插入字符串中。
* `.bold()` 扩展函数用 HTML 的 `<b>` 元素包裹接收者字符串，使文本以粗体显示。

## 面向扩展的设计 {id=extension-oriented-design}

扩展函数可以在类的外部定义。利用这一点，你可以采用**面向扩展的设计**，将核心功能与实用但非必需的功能分开，让代码更易读、更易维护。

以 Ktor 库中负责发起网络请求的 [`HttpClient`](https://api.ktor.io/ktor-client-core/io.ktor.client/-http-client/index.html) 类为例。它的核心功能集中在 `request()` 函数中，该函数接收发起 HTTP 请求所需的全部信息：

```kotlin
class HttpClient {
    fun request(method: String, url: String, headers: Map<String, String>): HttpResponse {
        // 网络相关代码
    }
}
```
{validate="false"}

最常见的 HTTP 请求是 GET 和 POST。为这两种操作提供简短的调用方式会更方便。它们只是以特定方式调用 `request()`，无需编写新的网络通信代码，因此很适合分别定义为 `.get()` 和 `.post()` 扩展函数：

```kotlin
fun HttpClient.get(url: String): HttpResponse = request("GET", url, emptyMap())
fun HttpClient.post(url: String): HttpResponse = request("POST", url, emptyMap())
```
{validate="false"}

`.get()` 和 `.post()` 都扩展了 `HttpClient` 类。它们以 `HttpClient` 实例为接收者，因此可以直接调用该实例的 `request()` 函数，并传入对应的 HTTP 方法。这样，调用方的代码就简洁多了：

```kotlin
class HttpClient {
    fun request(method: String, url: String, headers: Map<String, String>): HttpResponse {
        println("向 $url 发起 $method 请求，携带的 headers 为：$headers")
        return HttpResponse("来自 $url 的响应")
    }
}

fun HttpClient.get(url: String): HttpResponse = request("GET", url, emptyMap())

fun main() {
    val client = HttpClient()

    // 直接使用 request() 发起 GET 请求
    val getResponseWithMember = client.request("GET", "https://example.com", emptyMap())

    // 使用 get() 扩展函数发起 GET 请求
    // client 实例是接收者
    val getResponseWithExtension = client.get("https://example.com")
}
```
{validate="false"}

Kotlin [标准库](https://kotlinlang.org/api/latest/jvm/stdlib/)和其他库广泛采用面向扩展的设计。例如，标准库为 `String` 类提供了大量[扩展函数](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-string/#extension-functions)，让字符串处理更加方便。

详情请参阅[扩展](extensions.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="判断整数是否为正数" id="extension-functions-exercise-1">

为整数类型编写一个名为 `isPositive` 的扩展函数，检查接收者是否为正数。

```kotlin
fun Int.// 在这里编写你的代码

fun main() {
    println(1.isPositive())
    // true
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/IsPositiveTest.kt" validate="false" id="kotlin-tour-extension-functions-exercise-1"}

```kotlin
fun Int.isPositive(): Boolean = this > 0

fun main() {
    println(1.isPositive())
    // true
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/IsPositiveTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-extension-functions-solution-1"}

</def>
<def title="将字符串转换为小写" id="extension-functions-exercise-2">

为字符串编写一个名为 `toLowercaseString` 的扩展函数，返回接收者的小写形式。

<deflist collapsible="true">
    <def title="提示">
        对于 <code>String</code> 类型，使用 <a href="https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/lowercase.html"><code>.lowercase()</code></a>
        函数。
    </def>
</deflist>

```kotlin
fun // 在这里编写你的代码

fun main() {
    println("Hello World!".toLowercaseString())
    // hello world!
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/ToLowercaseStringTest.kt" validate="false" id="kotlin-tour-extension-functions-exercise-2"}

```kotlin
fun String.toLowercaseString(): String = this.lowercase()

fun main() {
    println("Hello World!".toLowercaseString())
    // hello world!
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/ToLowercaseStringTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-extension-functions-solution-2"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-null-safety.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-scope-functions.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
