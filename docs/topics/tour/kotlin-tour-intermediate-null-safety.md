[//]: # (title: 中级：空安全)

<no-index/>


在初级之旅中，你已经学会了如何在代码中处理 `null` 值。本章将介绍空安全特性的常见应用场景，以及如何充分利用这些特性。

## 智能转换和安全转换 {id=smart-casts-and-safe-casts}

即使没有显式声明类型，Kotlin 有时也能推断出类型。让 Kotlin 将变量或对象视为某个特定类型的实例，称为**类型转换**。当编译器根据已有信息自动完成这种转换时，就称为**智能转换**。

### `is` 和 `!is` 运算符 {id=is-and-is-operators}

在深入了解类型转换之前，先来看看如何检查对象是否属于某个类型。可以在 `when` 或 `if` 条件表达式中使用 `is` 和 `!is` 运算符：

* `is` 检查对象是否属于指定类型，返回一个布尔值。
* `!is` 检查对象是否**不属于**指定类型，返回一个布尔值。

例如：

```kotlin
fun printObjectType(obj: Any) {
    when (obj) {
        is Int -> println("It's an Integer with value $obj")
        !is Double -> println("It's NOT a Double")
        else -> println("Unknown type")
    }
}

fun main() {
    val myInt = 42
    val myDouble = 3.14
    val myList = listOf(1, 2, 3)
  
    // The type is Int
    printObjectType(myInt)
    // It's an Integer with value 42

    // The type is List, so it's NOT a Double.
    printObjectType(myList)
    // It's NOT a Double

    // The type is Double, so the else branch is triggered.
    printObjectType(myDouble)
    // Unknown type
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-casts"}

> [开放类和特殊类](kotlin-tour-intermediate-open-special-classes.md#sealed-classes)一章已经介绍了如何在 `when` 条件表达式中进行这类类型检查。
> 
{style="tip"}

### `as` 和 `as?` 运算符 {id=as-and-as-operators}

要将对象显式转换为其他类型，可以使用 `as` 运算符。你也可以用它将可空类型转换为对应的非空类型。如果转换失败，程序会在**运行时**抛出异常，异常未被捕获时可能导致程序崩溃。因此，`as` 称为**不安全转换运算符**。

```kotlin
fun main() {
//sampleStart
    val a: String? = null
    val b = a as String

    // Triggers an error at runtime
    print(b)
//sampleEnd
}
```
{kotlin-runnable="true" validate="false" id="kotlin-tour-null-safety-as-operator"}

如果希望将对象显式转换为非空类型，同时在转换失败时返回 `null`，可以使用 `as?` 运算符。它在转换失败时不会抛出异常，因此称为**安全转换运算符**。

```kotlin
fun main() {
//sampleStart
    val a: String? = null
    val b = a as? String

    // Returns null value
    print(b)
    // null
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-safe-operator"}

将 `as?` 运算符与 Elvis 运算符 `?:` 结合使用，可以把多行代码简化为一行。例如，下面的 `calculateTotalStringLength()` 函数计算一个混合类型列表中所有字符串的长度之和：

```kotlin
fun calculateTotalStringLength(items: List<Any>): Int {
    var totalLength = 0

    for (item in items) {
        totalLength += if (item is String) {
            item.length
        } else {
            0  // Add 0 for non-String items
        }
    }

    return totalLength
}
```

在这个例子中，函数按以下步骤执行：

* 使用 `totalLength` 变量累计长度。
* 使用 `for` 循环遍历列表中的每个元素。
* 使用 `if` 和 `is` 运算符检查当前元素是否为字符串：
  * 如果是，就将字符串的长度加到累计值上。
  * 如果不是，累计值保持不变。
* 返回变量 `totalLength` 的最终值。

这段代码可以简化为：

```kotlin
fun calculateTotalStringLength(items: List<Any>): Int {
    return items.sumOf { (it as? String)?.length ?: 0 }
}
```

这里使用了 [`.sumOf()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/sum-of.html) 扩展函数，传给它的 Lambda 表达式会执行以下操作：

* 对列表中的每个元素使用 `as?`，尝试将其安全转换为 `String`。
* 使用安全调用 `?.`，在转换结果非空时访问 `length` 属性。
* 如果安全调用返回 `null`，就使用 Elvis 运算符 `?:` 返回 `0`。

## 空值和集合 {id=null-values-and-collections}

处理集合时，常常需要处理空值、筛除不需要的元素。Kotlin 提供了多种实用函数，方便你在操作列表、集、映射等集合时编写简洁、高效且具备空安全保障的代码。

要从列表中过滤掉 `null` 值，请使用 [`filterNotNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/filter-not-null.html) 函数：

```kotlin
fun main() {
//sampleStart
    val emails: List<String?> = listOf("alice@example.com", null, "bob@example.com", null, "carol@example.com")

    val validEmails = emails.filterNotNull()

    println(validEmails)
    // [alice@example.com, bob@example.com, carol@example.com]
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-filternotnull"}

要在创建列表时直接过滤掉 `null` 值，请使用 [`listOfNotNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/list-of-not-null.html) 函数：

```kotlin
fun main() {
//sampleStart
    val serverConfig = mapOf(
        "appConfig.json" to "App Configuration",
        "dbConfig.json" to "Database Configuration"
    )

    val requestedFile = "appConfig.json"
    val configFiles = listOfNotNull(serverConfig[requestedFile])

    println(configFiles)
    // [App Configuration]
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-listofnotnull"}

在这两个示例中，如果所有元素都为 `null`，函数都会返回一个空列表。

Kotlin 还提供了一些在集合中查找值的函数。找不到目标值时，它们会返回 `null`，避免抛出异常：

* [`maxOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/max-or-null.html) 查找最大值。集合为空时返回 `null`。
* [`minOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/min-or-null.html) 查找最小值。集合为空时返回 `null`。

例如：

```kotlin
fun main() {
//sampleStart
    // Temperatures recorded over a week
    val temperatures = listOf(15, 18, 21, 21, 19, 17, 16)
  
    // Find the highest temperature of the week
    val maxTemperature = temperatures.maxOrNull()
    println("Highest temperature recorded: ${maxTemperature ?: "No data"}")
    // Highest temperature recorded: 21

    // Find the lowest temperature of the week
    val minTemperature = temperatures.minOrNull()
    println("Lowest temperature recorded: ${minTemperature ?: "No data"}")
    // Lowest temperature recorded: 15
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-collections"}

本例使用 Elvis 运算符 `?:`，在函数返回 `null` 时输出提示消息。

> `maxOrNull()` 和 `minOrNull()` 适用于元素**不为 `null`** 的集合。否则，就很难区分函数是没有找到目标值，还是找到了一个值为 `null` 的元素。
>
{style="note"}

将 Lambda 表达式传给 [`singleOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/single-or-null.html) 函数，可以查找唯一满足条件的元素。如果没有匹配的元素，或者匹配的元素不止一个，函数都会返回 `null`：

```kotlin
fun main() {
//sampleStart
    // Temperatures recorded over a week
    val temperatures = listOf(15, 18, 21, 21, 19, 17, 16)

    // Check if there was exactly one day with 30 degrees
    val singleHotDay = temperatures.singleOrNull{ it == 30 }
    println("Single hot day with 30 degrees: ${singleHotDay ?: "None"}")
    // Single hot day with 30 degrees: None
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-singleornull"}

> 建议在元素不为 `null` 的集合上使用 `singleOrNull()`，避免将空元素与没有唯一匹配项的情况混淆。
>
{style="note"}

有些函数使用 Lambda 表达式转换集合中的元素，在无法得到所需结果时返回 `null`。

要通过 Lambda 表达式依次转换集合中的元素，并返回第一个非空结果，请使用 [`firstNotNullOfOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/first-not-null-of-or-null.html) 函数。如果没有非空结果，该函数会返回 `null`：

```kotlin
fun main() {
//sampleStart
    data class User(val name: String?, val age: Int?)

    val users = listOf(
        User(null, 25),
        User("Alice", null),
        User("Bob", 30)
    )

    val firstNonNullName = users.firstNotNullOfOrNull { it.name }
    println(firstNonNullName)
    // Alice
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-firstnotnullofornull"}

要使用 Lambda 表达式依次处理集合中的元素并累积结果，可以使用 [`reduceOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/reduce-or-null.html) 函数。集合为空时，该函数返回 `null`：

```kotlin
fun main() {
//sampleStart
    // Prices of items in a shopping cart
    val itemPrices = listOf(20, 35, 15, 40, 10)

    // Calculate the total price using the reduceOrNull() function
    val totalPrice = itemPrices.reduceOrNull { runningTotal, price -> runningTotal + price }
    println("Total price of items in the cart: ${totalPrice ?: "No items"}")
    // Total price of items in the cart: 120

    val emptyCart = listOf<Int>()
    val emptyTotalPrice = emptyCart.reduceOrNull { runningTotal, price -> runningTotal + price }
    println("Total price of items in the empty cart: ${emptyTotalPrice ?: "No items"}")
    // Total price of items in the empty cart: No items
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-reduceornull"}

这个示例同样使用 Elvis 运算符 `?:`，在函数返回 `null` 时输出提示消息。

> 建议在元素不为 `null` 的集合上使用 `reduceOrNull()`，以免空值带来歧义。
>
{style="note"}

浏览 Kotlin [标准库](https://kotlinlang.org/api/core/kotlin-stdlib/)，了解更多有助于提高代码安全性的函数。

## 提前返回和 Elvis 运算符 {id=early-returns-and-the-elvis-operator}

在初级之旅中，你已经学会了如何使用[提前返回](kotlin-tour-functions.md#early-returns-in-functions)来结束函数的执行。将 Elvis 运算符 `?:` 与提前返回结合使用，可以在函数中检查前置条件，省去多层嵌套的判断，让代码更简洁、更易维护。例如：

```kotlin
data class User(
    val id: Int,
    val name: String,
    // List of friend user IDs
    val friends: List<Int>
)

// Function to get the number of friends for a user
fun getNumberOfFriends(users: Map<Int, User>, userId: Int): Int {
    // Retrieves the user or return -1 if not found
    val user = users[userId] ?: return -1
    // Returns the number of friends
    return user.friends.size
}

fun main() {
    // Creates some sample users
    val user1 = User(1, "Alice", listOf(2, 3))
    val user2 = User(2, "Bob", listOf(1))
    val user3 = User(3, "Charlie", listOf(1))

    // Creates a map of users
    val users = mapOf(1 to user1, 2 to user2, 3 to user3)

    println(getNumberOfFriends(users, 1))
    // 2
    println(getNumberOfFriends(users, 2))
    // 1
    println(getNumberOfFriends(users, 4))
    // -1
}
```
{kotlin-runnable="true" id="kotlin-tour-null-safety-early-return"}

在这个例子中：

* 数据类 `User` 的属性分别表示用户的 `id`、`name` 和好友列表。
* `getNumberOfFriends()` 函数执行以下操作：
  * 接收一个存放 `User` 实例的映射和一个整数形式的用户 ID。
  * 用给定的用户 ID 在映射中查找相应的用户。
  * 如果查询结果为 `null`，就借助 Elvis 运算符提前返回 `-1`。
  * 否则，将找到的用户赋给变量 `user`。
  * 通过好友列表的 `size` 属性获取并返回好友数量。
* `main()` 函数执行以下操作：
  * 创建三个 `User` 实例。
  * 用这些实例创建一个映射，并将它赋给变量 `users`。
  * 调用 `getNumberOfFriends()`，传入 `users` 和用户 ID `1` 或 `2`，分别得到 `"Alice"` 有两位好友、`"Bob"` 有一位好友的结果。
  * 再次调用 `getNumberOfFriends()`，传入 `users` 和用户 ID `4`，触发提前返回，得到 `-1`。

你可能已经注意到，省去提前返回可以进一步缩短代码。不过，由于 `users[userId]` 可能返回 `null`，这种写法需要多次安全调用，读起来稍显费力：

```kotlin
fun getNumberOfFriends(users: Map<Int, User>, userId: Int): Int {
    // Retrieve the user or return -1 if not found
    return users[userId]?.friends?.size ?: -1
}
```
{validate="false"}

本例只用 Elvis 运算符检查了一个条件。你也可以添加多项检查，覆盖所有需要处理的错误情况。一旦发现空值或无效输入，就通过 Elvis 运算符提前返回，既能避免不必要的操作，也能让代码更安全。

有关如何使用 `return` 的更多信息，请参阅[返回和跳转](returns.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="用安全转换和 Elvis 运算符验证用户数据" id="null-safety-exercise-1">

你正在为应用开发通知系统，用户可以分别启用或停用不同类型的通知。请按以下要求补全 `getNotificationPreferences()` 函数：

1. 初始化 `validUser` 时，使用 `as?` 运算符尝试将 `user` 转换为 `User` 实例。如果转换失败，就返回空列表。
2. 初始化 `userName` 时，使用 Elvis 运算符 `?:`，确保用户名为 `null` 时使用默认值 `"Guest"`。
3. 在最后的返回语句中使用 `.takeIf()` 函数，只保留已启用的电子邮件和短信通知选项。
4. 确保 `main()` 函数能正常运行并输出预期结果。

> 如果给定条件成立，[`takeIf()` 函数](scope-functions.md#takeif-and-takeunless)就返回原值，否则返回 `null`。例如：
>
> ```kotlin
> fun main() {
>     // The user is logged in
>     val userIsLoggedIn = true
>     // The user has an active session
>     val hasSession = true
> 
>     // Gives access to the dashboard if the user is logged in
>     // and has an active session
>     val canAccessDashboard = userIsLoggedIn.takeIf { hasSession }
> 
>     println(canAccessDashboard ?: "Access denied")
>     // true
> }
> ```
>
{style = "tip"}

```kotlin
data class User(val name: String?)

fun getNotificationPreferences(user: Any, emailEnabled: Boolean, smsEnabled: Boolean): List<String> {
    val validUser = // Write your code here
    val userName = // Write your code here

    return listOfNotNull( /* Write your code here */)
}

fun main() {
    val user1 = User("Alice")
    val user2 = User(null)
    val invalidUser = "NotAUser"

    println(getNotificationPreferences(user1, emailEnabled = true, smsEnabled = false))
    // [Email Notifications enabled for Alice]
    println(getNotificationPreferences(user2, emailEnabled = false, smsEnabled = true))
    // [SMS Notifications enabled for Guest]
    println(getNotificationPreferences(invalidUser, emailEnabled = true, smsEnabled = true))
    // []
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetNotificationPreferencesTest.kt" validate="false" id="kotlin-tour-null-safety-exercise-1"}

```kotlin
data class User(val name: String?)

fun getNotificationPreferences(user: Any, emailEnabled: Boolean, smsEnabled: Boolean): List<String> {
    val validUser = user as? User ?: return emptyList()
    val userName = validUser.name ?: "Guest"

    return listOfNotNull(
        "Email Notifications enabled for $userName".takeIf { emailEnabled },
        "SMS Notifications enabled for $userName".takeIf { smsEnabled }
    )
}

fun main() {
    val user1 = User("Alice")
    val user2 = User(null)
    val invalidUser = "NotAUser"

    println(getNotificationPreferences(user1, emailEnabled = true, smsEnabled = false))
    // [Email Notifications enabled for Alice]
    println(getNotificationPreferences(user2, emailEnabled = false, smsEnabled = true))
    // [SMS Notifications enabled for Guest]
    println(getNotificationPreferences(invalidUser, emailEnabled = true, smsEnabled = true))
    // []
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetNotificationPreferencesTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-null-safety-solution-1"}

</def>
<def title="用 singleOrNull() 查找唯一有效的订阅" id="null-safety-exercise-2">

你正在开发一项订阅制流媒体服务。用户可以拥有多个订阅，但**同一时间只能有一个订阅处于有效状态**。请补全 `getActiveSubscription()` 函数，为 `singleOrNull()` 函数传入一个谓词，确保存在多个有效订阅时返回 `null`：

```kotlin
data class Subscription(val name: String, val isActive: Boolean)

fun getActiveSubscription(subscriptions: List<Subscription>): Subscription? = TODO("Replace the TODO() function")

fun main() {
    val userWithPremiumPlan = listOf(
        Subscription("Basic Plan", false),
        Subscription("Premium Plan", true)
    )

    val userWithConflictingPlans = listOf(
        Subscription("Basic Plan", true),
        Subscription("Premium Plan", true)
    )

    println(getActiveSubscription(userWithPremiumPlan))
    // Subscription(name=Premium Plan, isActive=true)

    println(getActiveSubscription(userWithConflictingPlans))
    // null
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetActiveSubscriptionTest.kt" validate="false" id="kotlin-tour-null-safety-exercise-2"}

```kotlin
data class Subscription(val name: String, val isActive: Boolean)

fun getActiveSubscription(subscriptions: List<Subscription>): Subscription? {
    return subscriptions.singleOrNull { subscription -> subscription.isActive }
}

fun main() {
    val userWithPremiumPlan = listOf(
        Subscription("Basic Plan", false),
        Subscription("Premium Plan", true)
    )

    val userWithConflictingPlans = listOf(
        Subscription("Basic Plan", true),
        Subscription("Premium Plan", true)
    )

    println(getActiveSubscription(userWithPremiumPlan))
    // Subscription(name=Premium Plan, isActive=true)

    println(getActiveSubscription(userWithConflictingPlans))
    // null
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetActiveSubscriptionTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 1" id="kotlin-tour-null-safety-solution-2-1"}

```kotlin
data class Subscription(val name: String, val isActive: Boolean)

fun getActiveSubscription(subscriptions: List<Subscription>): Subscription? =
    subscriptions.singleOrNull { it.isActive }

fun main() {
    val userWithPremiumPlan = listOf(
        Subscription("Basic Plan", false),
        Subscription("Premium Plan", true)
    )

    val userWithConflictingPlans = listOf(
        Subscription("Basic Plan", true),
        Subscription("Premium Plan", true)
    )

    println(getActiveSubscription(userWithPremiumPlan))
    // Subscription(name=Premium Plan, isActive=true)

    println(getActiveSubscription(userWithConflictingPlans))
    // null
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetActiveSubscriptionTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 2" id="kotlin-tour-null-safety-solution-2-2"}

</def>
<def title="用 mapNotNull() 筛选活跃用户的用户名" id="null-safety-exercise-3">

你正在开发一个社交媒体平台，每位用户都有用户名和账号状态。现在需要获取所有活跃用户的用户名。请补全 `getActiveUsernames()` 函数，为 [`mapNotNull()` 函数](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/map-not-null.html)提供转换逻辑。如果用户活跃，就返回用户名，否则返回 `null`：

```kotlin
data class User(val username: String, val isActive: Boolean)

fun getActiveUsernames(users: List<User>): List<String> {
    return users.mapNotNull { /* Write your code here */ }
}

fun main() {
    val allUsers = listOf(
        User("alice123", true),
        User("bob_the_builder", false),
        User("charlie99", true)
    )

    println(getActiveUsernames(allUsers))
    // [alice123, charlie99]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetActiveUsernamesTest.kt" validate="false" id="kotlin-tour-null-safety-exercise-3"}

> 和练习 1 一样，检查用户是否活跃时，可以使用 [`takeIf()` 函数](scope-functions.md#takeif-and-takeunless)。
>
{ style = "tip" }

```kotlin
data class User(val username: String, val isActive: Boolean)

fun getActiveUsernames(users: List<User>): List<String> {
    return users.mapNotNull { user ->
        if (user.isActive) user.username else null
    }
}

fun main() {
    val allUsers = listOf(
        User("alice123", true),
        User("bob_the_builder", false),
        User("charlie99", true)
    )

    println(getActiveUsernames(allUsers))
    // [alice123, charlie99]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetActiveUsernamesTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 1" id="kotlin-tour-null-safety-solution-3-1"}

```kotlin
data class User(val username: String, val isActive: Boolean)

fun getActiveUsernames(users: List<User>): List<String> =
    users.mapNotNull { user -> user.username.takeIf { user.isActive } }

fun main() {
    val allUsers = listOf(
        User("alice123", true),
        User("bob_the_builder", false),
        User("charlie99", true)
    )

    println(getActiveUsernames(allUsers))
    // [alice123, charlie99]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/GetActiveUsernamesTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 2" id="kotlin-tour-null-safety-solution-3-2"}

</def>
<def title="用提前返回和 Elvis 运算符检查库存" id="null-safety-exercise-4">

你正在开发电商平台的库存管理系统。处理销售订单之前，需要根据商品的可用库存检查请求数量是否有效。

请补全 `validateStock()` 函数，使用提前返回，并在适用时借助 Elvis 运算符检查以下情况：

* `requested` 为 `null`。
* `available` 为 `null`。
* `requested` 为负数。
* `requested` 的值大于 `available` 的值。

出现以上任何一种情况时，函数都必须提前返回 `-1`。

```kotlin
fun validateStock(requested: Int?, available: Int?): Int {
    // Write your code here
}

fun main() {
    println(validateStock(5,10))
    // 5
    println(validateStock(null,10))
    // -1
    println(validateStock(-2,10))
    // -1
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/ValidateStockTest.kt" validate="false" id="kotlin-tour-null-safety-exercise-4"}

```kotlin
fun validateStock(requested: Int?, available: Int?): Int {
    val validRequested = requested ?: return -1
    val validAvailable = available ?: return -1

    if (validRequested < 0) return -1
    if (validRequested > validAvailable) return -1

    return validRequested
}

fun main() {
    println(validateStock(5,10))
    // 5
    println(validateStock(null,10))
    // -1
    println(validateStock(-2,10))
    // -1
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/ValidateStockTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-null-safety-solution-4"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-properties.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-libraries-and-apis.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
