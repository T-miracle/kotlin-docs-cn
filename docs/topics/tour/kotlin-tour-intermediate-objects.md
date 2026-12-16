[//]: # (title: 中级：对象)

<no-index/>


本章将通过对象声明进一步介绍 Kotlin 中的类。你将学习如何在整个项目中统一管理某些行为。

## 对象声明 {id=object-declarations}

在 Kotlin 中，可以使用**对象声明**来声明一个只有一个实例的类。从语法上看，这相当于同时声明类并定义它的唯一实例。如果程序需要一个统一的访问入口，或者要协调系统中多个部分的行为，就可以考虑使用对象声明。

> 只有一个实例且能方便地访问该实例的类称为**单例**。
>
{style="tip"}

Kotlin 的对象声明采用**延迟初始化**，即在第一次访问对象时才创建实例。Kotlin 保证初始化过程是线程安全的，无需你手动处理同步。

使用 `object` 关键字声明对象：

```kotlin
object DoAuth {}
```

在 `object` 和对象名之后，用花括号 `{}` 括起对象体，并在其中声明属性或成员函数。

> 对象不能声明构造函数，因此对象名后没有像类那样的构造参数列表。
>
{style="note"}

例如，假设你要创建一个负责身份验证的对象 `DoAuth`：

```kotlin
object DoAuth {
    fun takeParams(username: String, password: String) {
        println("input Auth parameters = $username:$password")
    }
}

fun main(){
    // The object is created when the takeParams() function is called
    DoAuth.takeParams("coding_ninja", "N1njaC0ding!")
    // input Auth parameters = coding_ninja:N1njaC0ding!
}
```
{kotlin-runnable="true" id="kotlin-tour-object-declarations"}

这个对象有一个名为 `takeParams` 的成员函数，接收 `username` 和 `password` 两个参数，并向控制台输出一个字符串。在本例中，首次调用该函数时才会创建 `DoAuth` 对象。

> 对象可以继承类，也可以实现接口。例如：
> 
> ```kotlin
> interface Auth {
>     fun takeParams(username: String, password: String)
> }
>
> object DoAuth : Auth {
>     override fun takeParams(username: String, password: String) {
>         println("input Auth parameters = $username:$password")
>     }
> }
> ```
>
{style="note"}

#### 数据对象 {id=data-objects}

为了方便输出对象的可读表示，Kotlin 提供了**数据对象**。与初级之旅介绍的数据类类似，编译器也会为数据对象自动生成 `toString()` 和 `equals()` 等成员函数。

> 数据对象只有一个实例，不能通过复制创建新实例，因此编译器不会像对数据类那样为它生成 `copy()` 成员函数。
>
{type ="note"}

要声明数据对象，只需在普通对象声明的 `object` 关键字前加上 `data`：

```kotlin
data object AppConfig {}
```

例如：

```kotlin
data object AppConfig {
    var appName: String = "My Application"
    var version: String = "1.0.0"
}

fun main() {
    println(AppConfig)
    // AppConfig
    
    println(AppConfig.appName)
    // My Application
}
```
{kotlin-runnable="true" id="kotlin-tour-data-objects"}

有关数据对象的更多信息，请参阅[](object-declarations.md#data-objects)。

#### 伴生对象 {id=companion-objects}

在 Kotlin 中，每个类最多可以声明**一个伴生对象**。伴生对象在首次引用其所在的类时创建。

类的所有实例共享伴生对象中声明的属性和函数。

要在类中声明伴生对象，请在普通对象声明的 `object` 关键字前加上 `companion`：

```kotlin
companion object Bonger {}
```

> 可以省略伴生对象的名称。此时，默认名称为 `Companion`。
> 
{style="note"}

你可以直接通过类名访问伴生对象的属性和函数。例如：

```kotlin
class BigBen {
    companion object Bonger {
        fun getBongs(nTimes: Int) {
            repeat(nTimes) { print("BONG ") }
            }
        }
    }

fun main() {
    // Companion object is created when the class is referenced for the
    // first time.
    BigBen.getBongs(12)
    // BONG BONG BONG BONG BONG BONG BONG BONG BONG BONG BONG BONG 
}
```
{kotlin-runnable="true" id="kotlin-tour-classes-companion-object"}

在这个例子中，`BigBen` 类包含一个名为 `Bonger` 的伴生对象。它的成员函数 `getBongs()` 接收一个整数，按这个整数指定的次数向控制台输出 `"BONG"`。

在 `main()` 函数中，程序通过类名调用 `getBongs()`，传入实参 `12`。此时会创建伴生对象。

详情请参阅[](object-declarations.md#companion-objects)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="使用数据对象跟踪订单" id="objects-exercise-1">

你经营着一家咖啡店，用一套系统跟踪顾客订单。请阅读以下代码，补全第二个数据对象的声明，让 `main()` 函数中的代码能够正常运行：

```kotlin
interface Order {
    val orderId: String
    val customerName: String
    val orderTotal: Double
}

data object OrderOne: Order {
    override val orderId = "001"
    override val customerName = "Alice"
    override val orderTotal = 15.50
}

data object // Write your code here

fun main() {
    // Print the name of each data object
    println("Order name: $OrderOne")
    // Order name: OrderOne
    println("Order name: $OrderTwo")
    // Order name: OrderTwo

    // Check if the orders are identical
    println("Are the two orders identical? ${OrderOne == OrderTwo}")
    // Are the two orders identical? false

    if (OrderOne == OrderTwo) {
        println("The orders are identical.")
    } else {
        println("The orders are unique.")
        // The orders are unique.
    }

    println("Do the orders have the same customer name? ${OrderOne.customerName == OrderTwo.customerName}")
    // Do the orders have the same customer name? false
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/OrderTwoTest.kt" validate="false" id="kotlin-tour-objects-exercise-1"}

```kotlin
interface Order {
    val orderId: String
    val customerName: String
    val orderTotal: Double
}

data object OrderOne: Order {
    override val orderId = "001"
    override val customerName = "Alice"
    override val orderTotal = 15.50
}

data object OrderTwo: Order {
    override val orderId = "002"
    override val customerName = "Bob"
    override val orderTotal = 12.75
}

fun main() {
    // Print the name of each data object
    println("Order name: $OrderOne")
    // Order name: OrderOne
    println("Order name: $OrderTwo")
    // Order name: OrderTwo

    // Check if the orders are identical
    println("Are the two orders identical? ${OrderOne == OrderTwo}")
    // Are the two orders identical? false

    if (OrderOne == OrderTwo) {
        println("The orders are identical.")
    } else {
        println("The orders are unique.")
        // The orders are unique.
    }

    println("Do the orders have the same customer name? ${OrderOne.customerName == OrderTwo.customerName}")
    // Do the orders have the same customer name? false
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/OrderTwoTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-objects-solution-1"}

</def>
<def title="创建对象声明" id="objects-exercise-2">

使用对象声明创建一个独一无二的交通工具 `FlyingSkateboard`，让它实现 `Vehicle` 接口。请实现对象的 `name` 属性和 `move()` 函数，让下面的 `main()` 函数能够正常运行：

```kotlin
interface Vehicle {
    val name: String
    fun move(): String
}

object // Write your code here

fun main() {
    println("${FlyingSkateboard.name}: ${FlyingSkateboard.move()}")
    // Flying Skateboard: Glides through the air with a hover engine
    println("${FlyingSkateboard.name}: ${FlyingSkateboard.fly()}")
    // Flying Skateboard: Woooooooo
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/FlyingSkateboardTest.kt" validate="false" id="kotlin-tour-objects-exercise-2"}

```kotlin
interface Vehicle {
    val name: String
    fun move(): String
}

object FlyingSkateboard : Vehicle {
    override val name = "Flying Skateboard"
    override fun move() = "Glides through the air with a hover engine"

   fun fly(): String = "Woooooooo"
}

fun main() {
    println("${FlyingSkateboard.name}: ${FlyingSkateboard.move()}")
    // Flying Skateboard: Glides through the air with a hover engine
    println("${FlyingSkateboard.name}: ${FlyingSkateboard.fly()}")
    // Flying Skateboard: Woooooooo
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/FlyingSkateboardTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-objects-solution-2"}

</def>
<def title="在创建用户前验证电子邮箱地址" id="objects-exercise-3">

你正在为应用开发用户注册模块。你希望将电子邮箱地址的验证逻辑放在 `User` 类中，并且只在地址有效时才创建 `User` 实例。

在这道练习中，只要电子邮箱地址同时包含 `@` 和 `.`，就视为有效。请补全数据类，让下面的 `main()` 函数能够正常运行：

<deflist collapsible="true">
    <def title="提示">
        在 <code>User</code> 类的伴生对象中添加验证电子邮箱地址的函数，这样就可以直接通过类名 <code>User</code> 调用它。
    </def>
</deflist>

```kotlin
data class User(val name: String, val email: String) {
    // Write your code here
}

fun main() {
    val candidates = listOf(
        Pair("Alice", "alice@example.com"),
        Pair("Bob", "bob2example-com")
    )

    for ((name, email) in candidates) {
        if (User.isValidEmail(email)) {
            val user = User(name, email)
            println("Registered: ${user.name}, ${user.email}")
            // Registered: Alice, alice@example.com
        } else {
            println("Error: '${email}' is not valid. The email should contain '@' and '.'")
            // Error: 'bob2example-com' is not valid. The email should contain '@' and '.'
        }
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/UserTest.kt" validate="false" id="kotlin-tour-objects-exercise-3"}

```kotlin
data class User(val name: String, val email: String) {
    companion object {
        fun isValidEmail(email: String): Boolean =
            email.contains('@') && email.contains('.')
    }
}

fun main() {
    val candidates = listOf(
        Pair("Alice", "alice@example.com"),
        Pair("Bob", "bob2example-com")
    )

    for ((name, email) in candidates) {
        if (User.isValidEmail(email)) {
            val user = User(name, email)
            println("Registered: ${user.name}, ${user.email}")
            // Registered: Alice, alice@example.com
        } else {
            println("Error: '${email}' is not valid. The email should contain '@' and '.'")
            // Error: 'bob2example-com' is not valid. The email should contain '@' and '.'
        }
    }
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/UserTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-objects-solution-3"}

> 作为拓展练习，尝试将伴生对象中的函数用作工厂方法，创建类的实例。有关这一模式的示例和更多信息，请参阅[](object-declarations.md#companion-objects)。
>
{style="tip"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-classes-interfaces.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-open-special-classes.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
