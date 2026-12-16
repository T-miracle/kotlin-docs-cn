[//]: # (title: 对象声明与对象表达式)

Kotlin 的 `object` 关键字可以在定义类的同时创建其实例。如果需要一个可反复使用的单例，请使用**对象声明**。如果只需要在某处临时创建一个匿名对象，请使用**对象表达式**。

> 单例模式让一个类只有一个实例，并为这个实例提供统一的访问点。

{style="tip"}

以下场景适合使用对象声明或对象表达式。

* **管理共享资源**。例如，用一个单例管理整个应用的数据库连接池。
* **提供工厂方法**。通过[伴生对象](#companion-objects)定义与类相关的函数和属性，方便调用方创建和管理实例。
* **临时定制行为**。如果只在某个场景下需要调整现有类的行为，可以通过对象表达式创建匿名子类的实例，无需为子类单独命名。
* **在使用处提供类型安全的实现**。例如，用对象表达式实现某个接口或继承[抽象类](classes.md#abstract-classes)，为按钮提供点击事件处理器。

## 对象声明
{id="object-declarations-overview"}

在 `object` 关键字后写出对象名，就能声明一个单例。这个声明同时定义了类，并提供了该类的唯一实例。

```kotlin
//sampleStart
// 声明一个单例对象来管理数据提供者
object DataProviderManager {
    private val providers = mutableListOf<DataProvider>()

    // 注册新的数据提供者
    fun registerDataProvider(provider: DataProvider) {
        providers.add(provider)
    }

    // 获取所有注册的数据提供者
    val allDataProviders: Collection<DataProvider> 
        get() = providers
}
//sampleEnd

// 示例数据提供者接口
interface DataProvider {
    fun provideData(): String
}

// 示例数据提供者实现
class ExampleDataProvider : DataProvider {
    override fun provideData(): String {
        return "Example data"
    }
}

fun main() {
    // 创建 ExampleDataProvider 的实例
    val exampleProvider = ExampleDataProvider()

    // 直接使用对象名称来引用该对象
    DataProviderManager.registerDataProvider(exampleProvider)

    // 获取并打印所有数据提供者
    println(DataProviderManager.allDataProviders.map { it.provideData() })
    // [Example data]
}
```

{kotlin-runnable="true" id="object-declaration-register-provider"}

> 对象声明在首次访问时初始化。初始化过程是线程安全的。
{style="tip"}

引用这个对象时，直接使用它的名称即可。

```kotlin
DataProviderManager.registerDataProvider(exampleProvider)
```

与[匿名对象](#inherit-anonymous-objects-from-supertypes)一样，通过对象声明定义的对象也可以继承已有类或实现接口。

```kotlin
object DefaultListener : MouseAdapter() {
    override fun mouseClicked(e: MouseEvent) { ... }

    override fun mouseEntered(e: MouseEvent) { ... }
}
```

与变量声明一样，对象声明本身不能用作表达式，因此不能写在赋值号右侧。

```kotlin
// 语法错误：对象表达式不能绑定名称。
val myObject = object MySingleton {
    val name = "Singleton"
}
```

对象声明可以嵌套在其他对象声明或非内部类中，但不能直接写在函数体内，因为它不能是局部声明。嵌套的对象声明依然表示一个单例，可以通过外层对象名或类名访问它。

如果要在函数中创建对象，可以改用[对象表达式](#object-expressions)。这样创建的对象是匿名的。你可以将它赋给局部变量，但不能在 `object` 关键字后给它命名。

```kotlin
// Declares an object nested inside another object declaration
object Outer {
    val name = "Outer"

    object Nested {
        val name = "Nested in Outer"
    }
}

// Declares an object nested inside a class
class Server {
    object Config {
        const val port = 8080
    }
}

fun main() {
    // To access a nested object, refer to it
    // using the name of its enclosing object
    println(Outer.Nested.name)
    // Nested in Outer

    println(Server.Config.port)
    // 8080

    // An object expression can be nested inside a function
    val local = object {
        val name = "Nested in main()"
    }
    println(local.name)
    // Nested in main()

    // An object declaration can't be nested inside a function
    // object Local {
    //     val name = "Nested in main()"
    // }
}
```
{kotlin-runnable="true" id="object-declaration-nested"}



### 数据对象 {id="data-objects"}

如果没有重写 `toString()`，在 JVM 上打印普通对象声明的实例时，默认的字符串表示通常包含类名和十六进制的哈希码。

```kotlin
object MyObject

fun main() {
    println(MyObject) 
    // MyObject@hashcode
}
```
{kotlin-runnable="true" id="object-declaration-plain"}

在对象声明前加上 `data` 修饰符后，编译器会像处理[数据类](data-classes.md)一样为它生成易读的 `toString()` 实现。对数据对象而言，返回值就是对象名。

```kotlin
data object MyDataObject {
    val number: Int = 3
}

fun main() {
    println(MyDataObject) 
    // MyDataObject
}
```
{kotlin-runnable="true" id="object-declaration-dataobject"}

编译器会为 `data object` 生成以下函数。

* `toString()` 返回数据对象的名称。
* `equals()` 和 `hashCode()` 用于相等性比较，并支持在基于哈希的集合中使用该对象。

    > 不能为 `data object` 自定义 `equals()` 或 `hashCode()`。
  >
  {style="note"}

自动生成的 `equals()` 把**同一个数据对象类型**的所有实例视为相等。由于 `data object` 声明的是单例，运行时通常只有一个实例。即使在特殊情况下，例如通过 `java.lang.reflect` 或在内部使用该 API 的 JVM 序列化库创建了同一类型的另一个实例，两个实例也仍然相等。

> 比较数据对象时，请使用 `==` 判断结构相等，避免用 `===` 判断引用相等。如果运行时出现同一数据对象类型的多个实例，它们虽然相等，但引用不同。
>
{style="warning"}

```kotlin
import java.lang.reflect.Constructor

data object MySingleton

fun main() {
    val evilTwin = createInstanceViaReflection()

    println(MySingleton) 
    // MySingleton

    println(evilTwin) 
    // MySingleton

    // 即使库强制创建了 MySingleton 的第二个实例， 
    // 它的 equals() 函数仍然返回 true：
    println(MySingleton == evilTwin) 
    // true

    // 不要使用 === 比较 data objects
    println(MySingleton === evilTwin) 
    // false
}

fun createInstanceViaReflection(): MySingleton {
    // Kotlin 反射不允许实例化 data objects。
    // 这通过 Java 平台反射“强制”创建了一个新的 MySingleton 实例。
    // 切勿自己这样做！
    return (MySingleton.javaClass.declaredConstructors[0].apply { isAccessible = true } as Constructor<MySingleton>).newInstance()
}
```

生成的 `hashCode()` 与 `equals()` 遵循一致的规则，同一个数据对象类型的所有实例都具有相同的哈希码。

#### 数据对象与数据类的区别 {id="differences-between-data-objects-and-data-classes"}

`data object` 和 `data class` 经常一起使用，但编译器不会为数据对象生成以下两类函数。

* `copy()`。数据对象代表单例，创建副本会违背这一设计。
* `componentN()`。数据对象没有主构造函数中的属性参数，因此不存在可供按位置解构的分量。

#### 在密封继承层次结构中使用数据对象 {id="use-data-objects-with-sealed-hierarchies"}

使用[密封类或密封接口](sealed-classes.md)表示多种情况时，可以用数据类表示需要携带数据的情况，用数据对象表示无需携带数据的情况。这样各个分支的写法和输出形式更一致。

下面的 `EndOfFile` 声明为 `data object` 后，就能自动获得可读的 `toString()` 实现，无需手动重写。

```kotlin
sealed interface ReadResult
data class Number(val number: Int) : ReadResult
data class Text(val text: String) : ReadResult
data object EndOfFile : ReadResult

fun main() {
    println(Number(7)) 
    // Number(number=7)
    println(EndOfFile) 
    // EndOfFile
}
```
{kotlin-runnable="true" id="data-objects-sealed-hierarchies"}

### 伴生对象 {id="companion-objects"}

**伴生对象**可以为类提供工厂方法、常量和共享的实用函数等，让调用方直接通过类名访问它们。

在类内部声明对象时，可以加上 `companion` 关键字。

```kotlin
class MyClass {
    companion object Factory {
        fun create(): MyClass = MyClass()
    }
}
```

只需用类名作为限定符，就能直接访问伴生对象的成员。

```kotlin
class User(val name: String) {
    // 定义一个伴生对象，充当创建 User 实例的工厂
    companion object Factory {
        fun create(name: String): User = User(name)
    }
}

fun main(){
    // 使用类名作为限定符调用伴生对象的工厂方法，创建一个新的 User 实例
    val userInstance = User.create("John Doe")
    println(userInstance.name)
    // John Doe
}
```
{kotlin-runnable="true" id="object-expression-companion-object"}

如果省略伴生对象的名称，默认名称就是 `Companion`。

```kotlin
class User(val name: String) {
    // 定义一个没有名称的伴生对象
    companion object { }
}

// 访问伴生对象
val companionUser = User.Companion
```

类的成员可以访问该类伴生对象中的 `private` 成员。

```kotlin
class User(val name: String) {
    companion object {
        private val defaultGreeting = "Hello"
    }

    fun sayHi() {
        println(defaultGreeting)
    }
}
User("Nick").sayHi()
// Hello
```

如果类有伴生对象，那么在需要值的表达式中单独使用类名，就会引用该伴生对象，无论你是否为它显式命名。

```kotlin
//sampleStart
class User1 {
    // 定义一个命名的伴生对象
    companion object Named {
        fun show(): String = "User1's Named Companion Object"
    }
}

// 使用类名引用 User1 的伴生对象
val reference1 = User1

class User2 {
    // 定义一个没有名称的伴生对象
    companion object {
        fun show(): String = "User2's Companion Object"
    }
}

// 使用类名引用 User2 的伴生对象
val reference2 = User2
//sampleEnd

fun main() {
    // 调用 User1 的伴生对象中的 show() 函数
    println(reference1.show()) 
    // User1's Named Companion Object

    // 调用 User2 的伴生对象中的 show() 函数
    println(reference2.show()) 
    // User2's Companion Object
}
```
{kotlin-runnable="true" id="object-expression-companion-object-names"}

尽管调用方式类似于其他语言的静态成员，伴生对象的成员实际上属于伴生对象这个实例。因此，伴生对象也可以实现接口。

```kotlin
interface Factory<T> {
    fun create(name: String): T
}

class User(val name: String) {
    // 定义一个实现 Factory 接口的伴生对象
    companion object : Factory<User> {
        override fun create(name: String): User = User(name)
    }
}

fun main() {
    // 将伴生对象作为工厂使用
    val userFactory: Factory<User> = User
    val newUser = userFactory.create("Example User")
    println(newUser.name)
    // Example User
}
```
{kotlin-runnable="true" id="object-expression-factory"}

在 JVM 上，可以使用 `@JvmStatic` 为伴生对象的函数或属性访问器额外生成静态方法。若要将符合条件的属性直接暴露为静态字段，可以使用 `@JvmField`。详见 [Java 互操作](java-to-kotlin-interop.md#static-fields)。


## 对象表达式 {id="object-expressions"}

对象表达式定义一个没有名称的类，并立即创建它的实例。这样的实例称为**匿名对象**，适合只用一次的场景。匿名对象可以直接定义自己的成员，也可以继承已有类或实现接口。

### 从头创建匿名对象 {id="create-anonymous-objects-from-scratch"}

对象表达式以 `object` 关键字开始。

如果无需显式指定超类型，可以直接在 `object` 后的花括号中定义成员。

```kotlin
fun main() {
//sampleStart
    val helloWorld = object {
        val hello = "Hello"
        val world = "World"
        // 对象表达式扩展了 Any 类，Any 类已经有一个 toString() 函数，
        // 所以必须重写
        override fun toString() = "$hello $world"
    }

    print(helloWorld)
    // Hello World
//sampleEnd
}
```
{kotlin-runnable="true" id="object-expression-object"}

### 创建继承已有类型的匿名对象 {id="inherit-anonymous-objects-from-supertypes"}

要指定匿名对象的超类型，请在 `object` 后加上冒号 `:`，再写出超类型，然后按通常的[继承规则](inheritance.md)实现或重写成员。

```kotlin
window.addMouseListener(object : MouseAdapter() {
    override fun mouseClicked(e: MouseEvent) { /*...*/ }

    override fun mouseEntered(e: MouseEvent) { /*...*/ }
})
```

如果继承某个类，需要调用它的构造函数并传入所需实参。匿名对象最多只能继承一个类，但可以实现多个接口。多个超类型之间用逗号分隔。

```kotlin
//sampleStart
// 创建一个带有余额属性的开放类 BankAccount
open class BankAccount(initialBalance: Int) {
    open val balance: Int = initialBalance
}

// 定义一个接口 Transaction，包含一个 execute() 函数
interface Transaction {
    fun execute()
}

// 执行特殊交易的函数
fun specialTransaction(account: BankAccount) {
    // 创建一个匿名对象，继承自 BankAccount 类并实现 Transaction 接口
    // 提供的 account 的余额会传递给 BankAccount 超类的构造函数
    val temporaryAccount = object : BankAccount(account.balance), Transaction {

        override val balance = account.balance + 500  // 临时奖金

        // 实现 Transaction 接口中的 execute() 函数
        override fun execute() {
            println("Executing special transaction. New balance is $balance.")
        }
    }
    // 执行交易
    temporaryAccount.execute()
}
//sampleEnd
fun main() {
    // 创建一个初始余额为 1000 的 BankAccount
    val myAccount = BankAccount(1000)
    // 对创建的账户执行特殊交易
    specialTransaction(myAccount)
    // Executing special transaction. New balance is 1500.
}
```
{kotlin-runnable="true" id="object-expression-anonymous-object"}

### 匿名对象的返回类型和值类型 {id="use-anonymous-objects-as-return-and-value-types"}

如果局部或 [`private`](visibility-modifiers.md#packages) 函数或属性返回匿名对象，并让编译器推断类型，就可以通过返回值访问匿名对象的所有成员。

```kotlin
//sampleStart
class UserPreferences {
    private fun getPreferences() = object {
        val theme: String = "Dark"
        val fontSize: Int = 14
    }

    fun printPreferences() {
        val preferences = getPreferences()
        println("Theme: ${preferences.theme}, Font Size: ${preferences.fontSize}")
    }
}
//sampleEnd

fun main() {
    val userPreferences = UserPreferences()
    userPreferences.printPreferences()
    // Theme: Dark, Font Size: 14
}
```
{kotlin-runnable="true" id="object-expression-object-return"}

这样可以把相关数据和行为封装到一个对象中，无需单独声明具名类。

如果函数或属性的可见性为 `public`、`protected` 或 `internal`，匿名对象对外暴露的类型遵循以下规则。

* 没有显式声明超类型时，推断出的类型为 `Any`。
* 只声明了一个超类型时，推断出的类型为该超类型。
* 声明了多个超类型时，需要显式指定函数的返回类型或属性类型。

在这些情况下，调用方无法访问只在匿名对象内部新增的成员。如果对外暴露的类型声明了某个成员，调用方就可以访问匿名对象重写的实现。例如：

```kotlin
//sampleStart
interface Notification {
    // 在 Notification 接口中声明 notifyUser()
    fun notifyUser()
}

interface DetailedNotification

class NotificationManager {
    // 返回类型是 Any。message 属性不可访问。
    // 当返回类型是 Any 时，只能访问 Any 类的成员。
    fun getNotification() = object {
        val message: String = "General notification"
    }

    // 返回类型是 Notification，因为匿名对象只实现了一个接口
    // notifyUser() 函数可访问，因为它是 Notification 接口的一部分
    // message 属性不可访问，因为它没有在 Notification 接口中声明
    fun getEmailNotification() = object : Notification {
        override fun notifyUser() {
            println("Sending email notification")
        }
        val message: String = "You've got mail!"
    }

    // 返回类型是 DetailedNotification。notifyUser() 函数和 message 属性都不可访问
    // 只能访问 DetailedNotification 接口中声明的成员
    fun getDetailedNotification(): DetailedNotification = object : Notification, DetailedNotification {
        override fun notifyUser() {
            println("Sending detailed notification")
        }
        val message: String = "Detailed message content"
    }
}
//sampleEnd
fun main() {
    // 这里没有输出
    val notificationManager = NotificationManager()

    // message 属性不可访问，因为返回类型是 Any
    // 这里没有输出
    val notification = notificationManager.getNotification()

    // notifyUser() 函数可访问
    // message 属性不可访问，因为返回类型是 Notification
    val emailNotification = notificationManager.getEmailNotification()
    emailNotification.notifyUser()
    // Sending email notification

    // notifyUser() 函数和 message 属性不可访问，因为返回类型是 DetailedNotification
    // 这里没有输出
    val detailedNotification = notificationManager.getDetailedNotification()
}
```
{kotlin-runnable="true" id="object-expression-object-override"}

### 在匿名对象中访问外层变量 {id="access-variables-from-anonymous-objects"}

对象表达式中的代码可以访问外层作用域中的变量。

```kotlin
import java.awt.event.MouseAdapter
import java.awt.event.MouseEvent

fun countClicks(window: JComponent) {
    var clickCount = 0
    var enterCount = 0

    // MouseAdapter 提供了鼠标事件函数的默认实现
    // 模拟 MouseAdapter 处理鼠标事件
    window.addMouseListener(object : MouseAdapter() {
        override fun mouseClicked(e: MouseEvent) {
            clickCount++  // 访问封闭作用域中的变量
        }

        override fun mouseEntered(e: MouseEvent) {
            enterCount++  // 访问封闭作用域中的变量
        }
    })
    // clickCount 和 enterCount 变量在对象表达式中是可访问的
}
```

这段代码展示了如何在匿名对象中访问和修改外部作用域中的变量（如 `clickCount` 和 `enterCount`）。

## 对象声明与对象表达式的行为差异 {id="behavior-difference-between-object-declarations-and-expressions"}

对象声明和对象表达式的初始化时机不同。

* **对象表达式**每次求值时都会立即创建并初始化对象。
* **对象声明**在首次访问时延迟初始化。
* **伴生对象**随其所属类的初始化而初始化。在 JVM 上，这与 Java 的静态初始化语义一致。
