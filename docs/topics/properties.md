[//]: # (title: 属性)

在 Kotlin 中，属性让你可以存储和管理数据，无需自己编写读写数据的函数。你可以在[类](classes.md)、[接口](interfaces.md)、[对象](object-declarations.md)和[伴生对象](object-declarations.md#companion-objects)中声明属性，也可以在这些结构之外声明顶层属性。

每个属性都有名称、类型和一个自动生成的 `get()` 函数。这个函数称为 getter，用于读取属性值。可变属性还有一个 `set()` 函数，称为 setter，用于修改属性值。

> getter 和 setter 统称为 _访问器_。
> 
{style="tip"}

## 声明属性 {id=声明属性}

属性分为可变属性（`var`）和只读属性（`val`）。在 `.kt` 文件的顶层声明的属性称为顶层属性，可以把它看作属于某个包的全局变量。

```kotlin
// File: Constants.kt
package my.app

val pi = 3.14159
var counter = 0
```

你也可以在类、接口或对象中声明属性。

```kotlin
// Class with properties
class Address {
    var name: String = "Holmes, Sherlock"
    var street: String = "Baker"
    var city: String = "London"
}

// Interface with a property
interface ContactInfo {
    val email: String
}

// Object with properties
object Company {
    var name: String = "Detective Inc."
    val country: String = "UK"
}

// Class implementing the interface
class PersonContact : ContactInfo {
    override val email: String = "sherlock@example.com"
}
```

使用属性时，直接引用它的名称即可。

```kotlin
class Address {
    var name: String = "Holmes, Sherlock"
    var street: String = "Baker"
    var city: String = "London"
}

interface ContactInfo {
    val email: String
}

object Company {
    var name: String = "Detective Inc."
    val country: String = "UK"
}

class PersonContact : ContactInfo {
    override val email: String = "sherlock@example.com"
}

//sampleStart
fun copyAddress(address: Address): Address {
    val result = Address()
    // Accesses properties in the result instance
    result.name = address.name
    result.street = address.street
    result.city = address.city
    return result
}

fun main() {
    val sherlockAddress = Address()
    val copy = copyAddress(sherlockAddress)
    // Accesses properties in the copy instance
    println("Copied address: ${copy.name}, ${copy.street}, ${copy.city}")
    // Copied address: Holmes, Sherlock, Baker, London

    // Accesses properties in the Company object
    println("Company: ${Company.name} in ${Company.country}")
    // Company: Detective Inc. in UK
    
    val contact = PersonContact()
    // Access properties in the contact instance
    println("Email: ${contact.email}")
    // Email: sherlock@email.com
}
//sampleEnd
```
{kotlin-runnable="true" id="kotlin-access-properties"}

为了让代码更安全、更易读，建议在声明属性时就对其进行初始化。特殊情况下，也可以[延迟初始化](#late-initialized-properties-and-variables)。

如果编译器能根据初始化表达式或 getter 的返回类型推断出属性类型，就可以省略类型声明。

```kotlin
var initialized = 1 // The inferred type is Int
var allByDefault    // ERROR: Property must be initialized.
```
{validate="false"}

## 自定义 getter 和 setter {id="custom-getters-and-setters"}

默认情况下，Kotlin 会自动生成 getter 和 setter。如果需要添加额外的逻辑，例如验证数据、格式化数据或根据其他属性计算值，可以自定义访问器。

每次读取属性值时，都会调用自定义 getter。

```kotlin
//sampleStart
class Rectangle(val width: Int, val height: Int) {
    val area: Int
        get() = this.width * this.height
}
//sampleEnd
fun main() {
    val rectangle = Rectangle(3, 4)
    println("Width=${rectangle.width}, height=${rectangle.height}, area=${rectangle.area}")
}
```
{kotlin-runnable="true" id="kotlin-custom-getter"}

如果编译器能根据 getter 推断出属性类型，就可以省略类型声明。

```kotlin
val area get() = this.width * this.height
```

除了初始化时的赋值，每次给属性赋值都会调用自定义 setter。按照惯例，setter 的参数名为 `value`，也可以使用其他名称。

```kotlin
class Point(var x: Int, var y: Int) {
    var coordinates: String
        get() = "$x,$y"
        set(value) {
            val parts = value.split(",")
            x = parts[0].toInt()
            y = parts[1].toInt()
        }
}

fun main() {
    val location = Point(1, 2)
    println(location.coordinates) 
    // 1,2

    location.coordinates = "10,20"
    println("${location.x}, ${location.y}") 
    // 10, 20
}
```
{kotlin-runnable="true" id="kotlin-custom-setter"}

### 更改可见性或添加注解 {id="changing-visibility-or-adding-annotations"}

可以更改访问器的可见性或为其添加[注解](annotations.md)，同时保留默认实现。这样做无需编写访问器的函数体 `{}`。

要指定访问器的可见性，请在 `get` 或 `set` 关键字前添加可见性修饰符。

```kotlin
class BankAccount(initialBalance: Int) {
    var balance: Int = initialBalance
        // Only the class can modify the balance
        private set 

    fun deposit(amount: Int) {
        if (amount > 0) balance += amount
    }

    fun withdraw(amount: Int) {
        if (amount > 0 && amount <= balance) balance -= amount
    }
}

fun main() {
    val account = BankAccount(100)
    println("Initial balance: ${account.balance}") 
    // 100

    account.deposit(50)
    println("After deposit: ${account.balance}") 
    // 150

    account.withdraw(70)
    println("After withdrawal: ${account.balance}") 
    // 80

    // account.balance = 1000  
    // Error: cannot assign because setter is private
}
```
{kotlin-runnable="true" id="kotlin-private-setter"}

要为访问器添加注解，请将注解写在 `get` 或 `set` 关键字前。

```kotlin
// Defines an annotation that can be applied to a getter
@Target(AnnotationTarget.PROPERTY_GETTER)
annotation class Inject

class Service {
    var dependency: String = "Default Service"
        // Annotates the getter
        @Inject get 
}

fun main() {
    val service = Service()
    println(service.dependency)
    // Default service
    println(service::dependency.getter.annotations)
    // [@Inject()]
    println(service::dependency.setter.annotations)
    // []
}
```
{validate="false"}

这个示例通过[反射](reflection.md)展示了 getter 和 setter 上分别有哪些注解。

## 幕后字段 {id=backing-fields}

当属性需要在内存中存储值时，编译器会自动为它生成幕后字段。

例如，默认的 `get()` 和 `set()` 函数需要读写存储的值，因此使用这些函数时，编译器会创建幕后字段。

```kotlin
var count = 0
```

在[自定义的 `get()` 或 `set()` 函数](#custom-getters-and-setters)中，可以用 `field` 关键字访问幕后字段。这样就可以在 getter 或 setter 中加入额外的处理逻辑，或在属性值变化时触发其他操作。

在下面的示例中，`score` 属性的 `set()` 函数在更新幕后字段的同时还会记录日志。

```kotlin
class Scoreboard {
    var score: Int = 0
        set(value) {
            field = value
            // Adds logging when updating the value
            println("Score updated to $field")
        }
}

fun main() {
    val board = Scoreboard()
    board.score = 10  
    // Score updated to 10
    board.score = 20  
    // Score updated to 20
}
```
{kotlin-runnable="true" id="kotlin-backing-field"}

只有需要存储值的属性才会有幕后字段。例如，每次读取 `isEmpty` 属性时，都会根据 `size` 属性计算出它的值，因此 `isEmpty` 没有幕后字段。

```kotlin
val isEmpty: Boolean
    get() = this.size == 0
```

### 显式幕后字段 {id="explicit-backing-fields"}

有时，API 需要更灵活地控制属性的使用方式。例如，你可能希望在内部修改属性的内容，同时只允许外部读取。这时可以使用 _显式幕后字段_。

下面的示例中，`ShoppingCart` 类的 `items` 属性表示购物车中的所有商品。这个属性对外提供只读的字符串列表，在类内部则通过显式幕后字段用可变列表存储数据。

```kotlin
class ShoppingCart {
    // Public read-only view with explicit backing field
    val items: List<String>
        field = mutableListOf()

    fun addItem(item: String) {
        items.add(item)
    }

    fun removeItem(item: String) {
        items.remove(item)
    }
}

fun main() {
    val cart = ShoppingCart()
    cart.addItem("Apple")
    cart.addItem("Banana")

    println(cart.items) 
    // [Apple, Banana]
    
    cart.removeItem("Apple")
    println(cart.items) 
    // [Banana]
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4" id="kotlin-explicit-backing-field"}

在这个示例中，编译器根据 `mutableListOf()` 调用推断出幕后字段的类型为 `MutableList<String>`。也可以显式声明幕后字段的类型。

```kotlin
val items: List<String>
    // Explicit backing field with explicit type
    field: MutableList<String> = mutableListOf()
```
{validate="false"}

在 `ShoppingCart` 类内部，编译器会将 `items` 属性智能转换为 `MutableList<String>`，因此可以调用 `add()` 和 `remove()` 添加和移除商品。在类外部，编译器使用属性公开的类型 `List<String>`，因此 API 使用者只能读取 `items` 列表中的内容。

#### 限制 {id="limitations"}

使用显式幕后字段时，属性和字段本身都必须符合一定的规则。属性必须满足以下所有条件。

* 没有自定义 getter。
* 是只读属性（`val`）。
* 未标记为 `open`。
* 不是[委托属性](delegated-properties.md)。
* 不是[编译时常量](#编译时常量)。

此外，幕后字段的类型必须是属性类型的子类型，字段的[可见性](visibility-modifiers.md)必须为 `private`。

如果需要避开这些限制，可以改用幕后属性。

### 幕后属性 {id=backing-properties}

如果显式幕后字段无法满足需求，可以尝试使用一种称为 _幕后属性_ 的编程模式。

例如，如果属性需要自定义 getter，可以采用下面的写法。

```kotlin
class UserDirectory {
    private val _users = mutableListOf(
        "sarah",
        "mike",
        "emma"
    )

    val users: List<String>
        get() = _users.sorted()

    fun addUser(username: String) {
        _users.add(username)
    }
}

fun main() {
    val directory = UserDirectory()

    directory.addUser("alex")
    println(directory.users)
    // [alex, emma, mike, sarah]
}
```
{kotlin-runnable="true" id="kotlin-backing-property-custom-getter"}

> 根据 Kotlin [编码规范](coding-conventions.md#names-for-backing-properties)，幕后属性的名称应以下划线开头。
>
{style="tip"}

在这个示例中，`UserDirectory` 类通过只读属性 `users` 列出目录中的所有用户。私有幕后属性 `_users` 存储实际的用户列表。公开属性 `users` 的 getter 会先对列表中的条目排序，再返回排序结果。

## 编译时常量 {id=编译时常量}

如果只读属性的值在编译时就能确定，可以用 `const` 修饰符将其标记为 _编译时常量_。编译器会在编译时对属性的初始化表达式求值，并在每个引用该属性的位置直接内联这个值，无需调用 getter。

```kotlin
// File: AppConfig.kt
package com.example

// Compile-time constant
const val MAX_LOGIN_ATTEMPTS = 3
```

编译时常量必须满足以下条件。

* 必须是顶层属性，或是 [`object` 声明](object-declarations.md#object-declarations-overview)或[伴生对象](object-declarations.md#companion-objects)的成员。
* 类型必须是 `String`、[基本类型](types-overview.md)或[无符号整数类型](unsigned-integer-types.md)。
* 初始化表达式必须能在编译时求值。
* 不能有自定义 getter。

可以使用编译器支持的运算来初始化编译时常量，例如算术运算、比较运算、位运算和字符串拼接。

编译器还可以在编译时对部分标准库函数的调用求值，包括 `.trim()`、`.trimIndent()`、`.lowercase()` 和 `.uppercase()` 等字符串函数。在编译时常量的初始化表达式中，还可以使用[枚举常量的 `name` 属性](enum-classes.md#access-enum-constants-and-their-properties)和[可调用引用](lambdas.md#callable-reference)。下面是一些示例。

```kotlin
const val SECONDS_PER_DAY = 60u * 60u * 24u

const val APP_NAME = "  Kotlin App  ".trim()

fun main() {
    println(SECONDS_PER_DAY)
    // 86400
    println(APP_NAME)
    // Kotlin App
}
```
{kotlin-runnable="true" id="kotlin-compile-time-constants" validate="false"}

并非所有表达式都能在编译时求值。例如，在编译时常量的初始化表达式中，不能调用用户自定义的函数，也不能使用 `if` 等控制流表达式。

编译时常量仍然有幕后字段，因此可以通过[反射](reflection.md)访问它们。

也可以在注解中使用这些常量。

```kotlin
const val SUBSYSTEM_DEPRECATED: String = "This subsystem is deprecated"

@Deprecated(SUBSYSTEM_DEPRECATED) fun processLegacyOrders() { ... }
```

下面的 Java 示例用 `foo()` 演示 `processLegacyOrders()` 上的注解在编译后的形式。两段示例使用了不同的函数名，编译器不会将函数重命名为 `foo()`。

```Java
@NotNull
public static final String SUBSYSTEM_DEPRECATED = "This subsystem is deprecated";

@Deprecated(
  message = "This subsystem is deprecated"
)
public static final void foo() { ... }
```

编译器将 `@Deprecated` 的 `message` 参数替换为实际的字符串值，同时保留了常量 `SUBSYSTEM_DEPRECATED`。

## 延迟初始化的属性和变量 {id=late-initialized-properties-and-variables}

通常需要在构造函数中初始化属性。但在某些情况下，这样做并不方便。例如，你可能需要通过依赖注入来初始化属性，或在单元测试的准备方法中初始化属性。

在这些情况下，可以用 `lateinit` 修饰符标记属性。

```kotlin
public class OrderServiceTest {
    lateinit var orderService: OrderService

    @SetUp fun setup() {
        orderService = OrderService()
    }

    @Test fun processesOrderSuccessfully() {
        // Calls orderService directly without checking for null
        // or initialization
        orderService.processOrder()  
    }
}
```

用 `var` 声明以下属性或变量时，可以添加 `lateinit` 修饰符。

* 顶层属性。
* 局部变量。
* 类体中声明的属性。

对于类的属性，还有以下限制。

* 不能在主构造函数中声明。
* 不能有自定义 getter 或 setter。

无论在哪种情况下，属性或变量的类型都必须是非空类型，且不能是[基本类型](types-overview.md)。

如果在初始化之前访问 `lateinit` 属性，Kotlin 会抛出异常，并在异常消息中指出哪个属性尚未初始化。

```kotlin
class ReportGenerator {
    lateinit var report: String

    fun printReport() {
        // Throws an exception as it's accessed before
        // initialization
        println(report)
    }
}

fun main() {
    val generator = ReportGenerator()
    generator.printReport()
    // Exception in thread "main" kotlin.UninitializedPropertyAccessException: lateinit property report has not been initialized
}
```
{kotlin-runnable="true" id="kotlin-lateinit-property" validate="false"}

要检查 `lateinit var` 是否已初始化，请读取 [`isInitialized`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/is-initialized.html) 属性。该属性位于[目标属性的引用](lambdas.md#property-references)上。

```kotlin
class WeatherStation {
    lateinit var latestReading: String

    fun printReading() {
        // Checks whether the property is initialized
        if (this::latestReading.isInitialized) {
            println("Latest reading: $latestReading")
        } else {
            println("No reading available")
        }
    }
}

fun main() {
    val station = WeatherStation()

    station.printReading()
    // No reading available
    station.latestReading = "22°C, sunny"
    station.printReading()
    // Latest reading: 22°C, sunny
}
```
{kotlin-runnable="true" id="kotlin-lateinit-property-check-initialization"}

只有当代码本身就能访问目标属性时，才能对它使用 `isInitialized`。此外，该属性必须声明在同一个类中或外层类中，或者是同一文件中的顶层属性。

## 重写属性 {id=覆盖属性}

请参阅[重写属性](inheritance.md#重写属性)。

## 委托属性 {id=委托属性}

为了复用逻辑、减少重复代码，可以将属性的读写操作委托给单独的对象。

通过委托，可以集中管理属性的访问逻辑，便于复用。这种方式适合实现以下行为。

* 需要用到值时才计算它。
* 根据给定的键从映射中读取值。
* 访问数据库。
* 在访问属性时通知监听器。

可以在自己的库中实现这些常用行为，也可以使用第三方库提供的现成委托。详情请参阅[委托属性](delegated-properties.md)。
