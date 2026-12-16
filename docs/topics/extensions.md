[//]: # (title: 扩展)

Kotlin 的 _扩展_ 机制让你无需使用继承或 _装饰器_ 等设计模式，就能为类或接口添加新功能。使用无法直接修改的第三方库时，这一点尤其有用。定义扩展后，你可以像使用原有的类或接口成员一样使用它。

最常见的两种扩展是[_扩展函数_](#extension-functions)和[_扩展属性_](#扩展属性)。

定义扩展不会修改被扩展的类或接口，也不会向其中添加成员。扩展让你能用与访问成员相同的语法调用新函数或访问新属性。

## 接收者 {id="receivers"}

使用扩展时总会有一个接收者。接收者的类型必须与被扩展的类或接口兼容。使用扩展时，先写接收者，再写点号 `.` 和函数名或属性名。

例如，标准库中的 [`.appendLine()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/append-line.html) 扩展函数扩展了 `StringBuilder` 类。因此，接收者是一个 `StringBuilder` 实例，_接收者类型_ 为 `StringBuilder`。

```kotlin
fun main() { 
//sampleStart
    // builder is an instance of StringBuilder
    val builder = StringBuilder()
        // Calls .appendLine() extension function on builder
        .appendLine("Hello")
        .appendLine()
        .appendLine("World")
    println(builder.toString())
    // Hello
    //
    // World
}
//sampleEnd
```
{kotlin-runnable="true" id="kotlin-extension-function-stringbuilder"}

## 扩展函数 {id=extension-functions}

在自己编写扩展函数之前，可以先查看 Kotlin [标准库](https://kotlinlang.org/api/core/kotlin-stdlib/)，看看是否已有所需的功能。标准库提供了许多实用的扩展函数。

* 操作集合，例如 [`.map()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/map.html)、[`.filter()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/filter.html)、[`.reduce()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/reduce.html)、[`.fold()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/fold.html) 和 [`.groupBy()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/group-by.html)。
* 转换为字符串，例如 [`.joinToString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/join-to-string.html)。
* 处理空值，例如 [`.filterNotNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/filter-not-null.html)。

要声明扩展函数，请在函数名前加上接收者类型和点号 `.`。下面的 `.truncate()` 函数扩展了 `String` 类，因此接收者类型为 `String`。

```kotlin
fun String.truncate(maxLength: Int): String {
    return if (this.length <= maxLength) this else take(maxLength - 3) + "..."
}

fun main() {
    val shortUsername = "KotlinFan42"
    val longUsername = "JetBrainsLoverForever"

    println("Short username: ${shortUsername.truncate(15)}") 
    // KotlinFan42
    println("Long username:  ${longUsername.truncate(15)}")
    // JetBrainsLov...
}
```
{kotlin-runnable="true" id="kotlin-extension-function-truncate"}

如果字符串长度超过 `maxLength`，`.truncate()` 会截取前 `maxLength - 3` 个字符，再加上省略号 `...`。如果长度不超过 `maxLength`，函数会返回原字符串。

下面的 `.displayInfo()` 函数扩展了 `User` 接口。

```kotlin
interface User {
    val name: String
    val email: String
}

fun User.displayInfo(): String = "User(name=$name, email=$email)"

// Inherits from and implements the properties of the User interface
class RegularUser(override val name: String, override val email: String) : User

fun main() {
    val user = RegularUser("Alice", "alice@example.com")
    println(user.displayInfo()) 
    // User(name=Alice, email=alice@example.com)
}
```
{kotlin-runnable="true" id="kotlin-extension-function-interface"}

`.displayInfo()` 返回一个包含 `RegularUser` 实例的 `name` 和 `email` 的字符串。只需在接口上定义一次扩展，就能为实现该接口的所有类型提供相同的功能。

下面的 `.mostVoted()` 函数扩展了 `Map<String, Int>` 类型。

```kotlin
fun Map<String, Int>.mostVoted(): String? {
    return maxByOrNull { (key, value) -> value }?.key
}

fun main() {
    val poll = mapOf(
        "Cats" to 37,
        "Dogs" to 58,
        "Birds" to 22
    )

    println("Top choice: ${poll.mostVoted()}") 
    // Dogs
}
```
{kotlin-runnable="true" id="kotlin-extension-function-mostvoted"}

`.mostVoted()` 使用 [`maxByOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/max-by-or-null.html) 函数遍历映射中的键值对，找出值最大的键值对并返回对应的键。如果映射为空，`maxByOrNull()` 会返回 `null`。`mostVoted()` 使用安全调用 `?.`，仅在 `maxByOrNull()` 返回非空值时访问 `key` 属性。

### 泛型扩展函数 {id="generic-extension-functions"}

要创建泛型扩展函数，请在接收者类型之前声明类型参数，这样就能在接收者类型中使用它。下面的 `.endpoints()` 函数扩展了 `List<T>`，其中 `T` 可以是任意类型。

```kotlin
fun <T> List<T>.endpoints(): Pair<T, T> {
    return first() to last()
}

fun main() {
    val cities = listOf("Paris", "London", "Berlin", "Prague")
    val temperatures = listOf(21.0, 19.5, 22.3)

    val cityEndpoints = cities.endpoints()
    val tempEndpoints = temperatures.endpoints()

    println("First and last cities: $cityEndpoints")
    // (Paris, Prague)
    println("First and last temperatures: $tempEndpoints") 
    // (21.0, 22.3)
}
```
{kotlin-runnable="true" id="kotlin-extension-function-endpoints"}

`.endpoints()` 返回一个包含列表首尾元素的二元组。它先调用 `first()` 和 `last()`，再用中缀函数 `to` 将两个返回值组合成一个 `Pair`。

有关泛型的更多信息，请参阅[泛型函数](generics.md)。

### 可空接收者 {id="nullable-receivers"}

如果将扩展函数的接收者类型声明为可空类型，即使变量的值为 `null`，也可以在该变量上调用扩展函数。当接收者为 `null` 时，`this` 也是 `null`。请在函数体内妥善处理这种情况，例如检查 `this == null`，使用[安全调用 `?.`](null-safety.md#safe-call-operator) 或 [Elvis 运算符 `?:`](null-safety.md#elvis-operator)。

在下面的例子中，调用 `.toString()` 前无需检查接收者是否为 `null`，因为扩展函数内部已经做了检查。

```kotlin
fun main() {
    //sampleStart
    // Extension function on nullable Any
    fun Any?.toString(): String {
        if (this == null) return "null"
        // After null check, `this` is smart-cast to non-nullable Any
        // So this call resolves to the regular toString() function
        return toString()
    }
    
    val number: Int? = 42
    val nothing: Any? = null
    
    println(number.toString())
    // 42
    println(nothing.toString()) 
    // null
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-extension-function-nullable-receiver"}

### 如何选择扩展函数和成员函数 {id="extension-or-member-functions"}

扩展函数和成员函数的调用语法相同，编译器如何决定调用哪一个？扩展函数采用 _静态分派_，即编译器在编译时根据接收者的类型确定要调用的函数。

```kotlin
fun main() {
//sampleStart
    open class Shape
    class Rectangle: Shape()
    
    fun Shape.getName() = "Shape"
    fun Rectangle.getName() = "Rectangle"
    
    fun printClassName(shape: Shape) {
        println(shape.getName())
    }
    
    printClassName(Rectangle())
    // Shape
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-extension-function-shape"}

在这个例子中，参数 `shape` 声明为 `Shape` 类型，因此编译器选择了 `Shape.getName()` 扩展函数。静态解析扩展函数时，编译器依据的是接收者的声明类型。

因此，即使实际传入的是 `Rectangle` 实例，只要变量声明为 `Shape` 类型，`.getName()` 仍会解析为 `Shape.getName()`。

如果某个类的成员函数与该类的扩展函数同名，而且两者都能接收传入的实参，成员函数优先。

```kotlin
fun main() {
//sampleStart
    class Example {
        fun printFunctionType() { println("Member function") }
    }
    
    fun Example.printFunctionType() { println("Extension function") }
    
    Example().printFunctionType()
    // Member function
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-extension-function-member-function"}

不过，扩展函数可以通过 _不同_ 的签名重载同名成员函数。

```kotlin
fun main() {
//sampleStart
    class Example {
        fun printFunctionType() { println("Member function") }
    }
    
    // Same name but different signature
    fun Example.printFunctionType(index: Int) { println("Extension function #$index") }
    
    Example().printFunctionType(1)
    // Extension function #1
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-extension-function-member-function-overload"}

上例调用 `.printFunctionType()` 时传入了一个 `Int` 实参。编译器会选择签名匹配的扩展函数，忽略不接收实参的成员函数。

### 匿名扩展函数 {id="anonymous-extension-functions"}

声明扩展函数时也可以不为它命名。如果希望避免占用全局命名空间，或需要把某种扩展行为作为参数传递，就可以使用匿名扩展函数。

例如，可以为数据类定义一个只用一次的匿名扩展函数来计算运费。

```kotlin
fun main() {
    //sampleStart
    data class Order(val weight: Double)
    val calculateShipping = fun Order.(rate: Double): Double = this.weight * rate
    
    val order = Order(2.5)
    val cost = order.calculateShipping(3.0)
    println("Shipping cost: $cost") 
    // Shipping cost: 7.5
}
```
{kotlin-runnable="true" id="kotlin-extension-function-anonymous"}

要把扩展行为作为参数传递，可以使用带类型标注的 [Lambda 表达式](lambdas.md#lambda-expression-syntax)。例如，下面的代码无需声明具名函数，就能检查一个数是否位于指定区间内。

```kotlin
fun main() {
    val isInRange: Int.(min: Int, max: Int) -> Boolean = { min, max -> this in min..max }

    println(5.isInRange(1, 10))
    // true
    println(20.isInRange(1, 10))
    // false
}
```
 {kotlin-runnable="true" id="kotlin-extension-function-anonymous-lambda"}

变量 `isInRange` 存储了一个类型为 `Int.(min: Int, max: Int) -> Boolean` 的函数。这是一个以 `Int` 为接收者类型的扩展函数，接收 `min` 和 `max` 两个参数，返回 `Boolean` 值。

Lambda 表达式 `{ min, max -> this in min..max }` 检查作为接收者的 `Int` 值是否在从 `min` 到 `max` 的闭区间内。如果在这个区间内，就返回 `true`。

详情请参阅 [Lambda 表达式和匿名函数](lambdas.md)。

## 扩展属性 {id=扩展属性}

Kotlin 支持扩展属性。你可以用扩展属性转换数据或辅助界面显示，让原有的类保持简洁。

声明扩展属性时，先写要扩展的类名，再写点号 `.` 和属性名。

假设有一个表示用户的数据类，分别存储用户的名和姓。要添加一个属性，让它在读取时返回类似电子邮件地址的用户名，可以这样写。

```kotlin
data class User(val firstName: String, val lastName: String)

// An extension property to get a username-style email handle
val User.emailUsername: String
    get() = "${firstName.lowercase()}.${lastName.lowercase()}"

fun main() {
    val user = User("Mickey", "Mouse")
    // Calls extension property
    println("Generated email username: ${user.emailUsername}")
    // Generated email username: mickey.mouse
}
```
{kotlin-runnable="true" id="kotlin-extension-function-property"}

由于扩展不会向类中添加成员，扩展属性无法高效地使用[幕后字段](properties.md#backing-fields)，因此不能为它编写初始化表达式。要定义扩展属性的行为，必须显式提供 getter，可变属性还需要提供 setter。

```kotlin
data class House(val streetName: String)

// Doesn't compile because there is no getter and setter
// var House.number = 1
// Error: Initializers are not allowed for extension properties

// Compiles successfully
val houseNumbers = mutableMapOf<House, Int>()
var House.number: Int
    get() = houseNumbers[this] ?: 1
    set(value) {
        println("Setting house number for ${this.streetName} to $value")
        houseNumbers[this] = value
    }

fun main() {
    val house = House("Maple Street")

    // Shows the default
    println("Default number: ${house.number} ${house.streetName}") 
    // Default number: 1 Maple Street
    
    house.number = 99
    // Setting house number for Maple Street to 99

    // Shows the updated number
    println("Updated number: ${house.number} ${house.streetName}") 
    // Updated number: 99 Maple Street
}
```
{kotlin-runnable="true" id="kotlin-extension-function-property-error"}

上例中的 getter 使用 [Elvis 运算符](null-safety.md#elvis-operator)。如果在 `houseNumbers` 映射中找到对应的门牌号，就返回该门牌号，否则返回 `1`。有关访问器的写法，请参阅[自定义 getter 和 setter](properties.md#custom-getters-and-setters)。

## 伴生对象扩展

如果类定义了[伴生对象](object-declarations.md#companion-objects)，你也可以为它定义扩展函数和扩展属性。和访问伴生对象的普通成员一样，使用这些扩展时只需用类名作为限定符。编译器为伴生对象指定的默认名称是 `Companion`。

```kotlin
class Logger {
    companion object { }
}

fun Logger.Companion.logStartupMessage() {
    println("Application started.")
}

fun main() {
    Logger.logStartupMessage()
    // Application started.
}
```
{kotlin-runnable="true" id="kotlin-extension-function-companion-object"}

## 将扩展声明为成员 {id=declaring-extensions-as-members}

可以在一个类中为另一个类声明扩展。这类扩展有多个 _隐式接收者_。如果无需用 [`this`](this-expressions.md#qualified-this) 限定就能直接访问某个对象的成员，该对象就是隐式接收者。

* 声明扩展的类的实例是 _分派接收者_。
* 调用扩展函数时的接收者对象是 _扩展接收者_。

在下面的示例中，`Connection` 类为 `Host` 类声明了扩展函数 `printConnectionString()`。

```kotlin
class Host(val hostname: String) {
    // 构造函数
    fun printHostname() { print(hostname) }  // 方法

}

class Connection(val host: Host, val port: Int) {
    // 构造函数
    fun printPort() { print(port) }  // 方法

    // Host is the extension receiver
    fun Host.printConnectionString() {
        // Calls Host.printHostname()
        printHostname() 
        print(":")
        // Calls Connection.printPort()
        // Connection is the dispatch receiver
        printPort()
    }

    fun connect() {
        /*...*/
        // Calls the extension function
        host.printConnectionString() 
    }
}

fun main() {
    Connection(Host("kotl.in"), 443).connect()
    // kotl.in:443
    
    // Triggers an error because the extension function isn't available outside Connection
    // Host("kotl.in").printConnectionString()
    // Unresolved reference 'printConnectionString'.
}
```
{kotlin-runnable="true" id="kotlin-extension-function-members"}

`printConnectionString()` 声明在 `Connection` 类中，因此 `Connection` 实例是分派接收者。该函数的接收者类型为 `Host`，因此 `Host` 实例是扩展接收者。

如果分派接收者和扩展接收者有同名成员，扩展接收者的成员优先。要显式访问分派接收者，请使用[带限定符的 `this` 表达式](this-expressions.md#qualified-this)。

```kotlin
class Connection {
    fun Host.getConnectionString() {
        // Calls Host.toString()
        toString()
        // Calls Connection.toString()
        this@Connection.toString()
    }
}
```

### 重写成员扩展 {id="overriding-member-extensions"}

可以将成员扩展声明为 `open`，然后在子类中重写它，从而为不同子类定制扩展行为。编译器对两种接收者的处理方式有所不同。

| 接收者类型 | 解析时机 | 分派方式 |
|--------------------|-----------------|---------------|
| 分派接收者 | 运行时 | 虚分派 |
| 扩展接收者 | 编译时 | 静态分派 |

在下面的示例中，`User` 类声明为 `open`，`Admin` 类继承自它。`NotificationSender` 类分别为 `User` 和 `Admin` 定义了 `sendNotification()` 扩展函数，`SpecialNotificationSender` 类则重写了这两个函数。

```kotlin
open class User

class Admin : User()

open class NotificationSender {
    open fun User.sendNotification() {
        println("Sending user notification from normal sender")
    }

    open fun Admin.sendNotification() {
        println("Sending admin notification from normal sender")
    }

    fun notify(user: User) {
        user.sendNotification()
    }
}

class SpecialNotificationSender : NotificationSender() {
    override fun User.sendNotification() {
        println("Sending user notification from special sender")
    }

    override fun Admin.sendNotification() {
        println("Sending admin notification from special sender")
    }
}

fun main() {
    // Dispatch receiver is NotificationSender
    // Extension receiver is User
    // Resolves to User.sendNotification() in NotificationSender
    NotificationSender().notify(User())
    // Sending user notification from normal sender
    
    // Dispatch receiver is SpecialNotificationSender
    // Extension receiver is User
    // Resolves to User.sendNotification() in SpecialNotificationSender
    SpecialNotificationSender().notify(User())
    // Sending user notification from special sender 
    
    // Dispatch receiver is SpecialNotificationSender
    // Extension receiver is User NOT Admin
    // The notify() function declares user as type User
    // Statically resolves to User.sendNotification() in SpecialNotificationSender
    SpecialNotificationSender().notify(Admin())
    // Sending user notification from special sender 
}
```
{kotlin-runnable="true" id="kotlin-extension-open"}

前两次调用的结果不同，是因为分派接收者在运行时通过虚分派确定。第三次调用虽然向 `notify()` 传入了 `Admin` 实例，但编译器会静态解析扩展接收者。因此，它根据形参声明 `user: User` 选择了为 `User` 定义的扩展函数。

## 扩展和可见性修饰符 {id="extensions-and-visibility-modifiers"}

扩展与同一作用域中的普通函数使用相同的[可见性修饰符](visibility-modifiers.md)。作为其他类的成员声明的扩展也遵循这一规则。

例如，在文件顶层声明的扩展可以访问同一文件中的其他 `private` 顶层声明。

```kotlin
// File: StringUtils.kt

private fun removeWhitespace(input: String): String {
    return input.replace("\\s".toRegex(), "")
}

fun String.cleaned(): String {
    return removeWhitespace(this)
}

fun main() {
    val rawEmail = "  user @example. com  "
    val cleaned = rawEmail.cleaned()
    println("Raw:     '$rawEmail'")
    // Raw:     '  user @example. com  '
    println("Cleaned: '$cleaned'")
    // Cleaned: 'user@example.com'
    println("Looks like an email: ${cleaned.contains("@") && cleaned.contains(".")}") 
    // Looks like an email: true
}
```
{kotlin-runnable="true" id="kotlin-extension-visibility-top-level"}

如果扩展声明在接收者类型之外，就不能访问接收者的 `private` 或 `protected` 成员。

```kotlin
class User(private val password: String) {
    fun isLoggedIn(): Boolean = true
    fun passwordLength(): Int = password.length
}

// Extension declared outside the class
fun User.isSecure(): Boolean {
    // Can't access password because it's private:
    // return password.length >= 8

    // Instead, we rely on public members:
    return passwordLength() >= 8 && isLoggedIn()
}

fun main() {
    val user = User("supersecret")
    println("Is user secure: ${user.isSecure()}") 
    // Is user secure: true
}
```
{kotlin-runnable="true" id="kotlin-extension-visibility-outside-receiver"}

如果将扩展标记为 `internal`，就只能在它所属的[模块](visibility-modifiers.md#modules)中访问它。

```kotlin
// Networking module
// JsonParser.kt
internal fun String.parseJson(): Map<String, Any> {
    return mapOf("fakeKey" to "fakeValue")
}
```

## 扩展的作用域 {id="scope-of-extensions"}

通常在文件顶层声明扩展，使其直接属于某个包。

```kotlin
package org.example.declarations

fun List<String>.getLongestString() { /*...*/}
```

要在其他包中使用扩展，请在调用处所在的文件中导入它。

```kotlin
package org.example.usage

import org.example.declarations.getLongestString

fun main() {
    val list = listOf("red", "green", "blue")
    list.getLongestString()
}
```

详情请参阅[导入](packages.md#导入)。
