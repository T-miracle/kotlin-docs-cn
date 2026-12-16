[//]: # (title: 中级：属性)

<no-index/>


在初级之旅中，你学习了如何使用属性描述类实例的特征，以及如何访问这些属性。本章将深入介绍 Kotlin 中属性的工作原理和更多用法。

## 幕后字段 {id=backing-fields}

在 Kotlin 中，属性默认通过 `get()` 函数读取值，可变属性还通过 `set()` 函数修改值。这些函数称为属性访问器。即使代码中没有显式写出默认访问器，编译器也会自动生成它们。默认访问器使用**幕后字段**来存储属性的实际值。

只要满足以下任一条件，普通属性就会有幕后字段：

* 属性使用了默认的 `get()` 或 `set()` 函数。
* 在访问器中使用 `field` 关键字访问属性的值。

> `get()` 和 `set()` 函数也分别称为 getter 和 setter。
>
{style="tip"}

例如，下面的 `category` 属性没有自定义 `get()` 或 `set()` 函数，因此会使用默认实现：

```kotlin
class Contact(val id: Int, var email: String) {
    var category: String = ""
}
```

其工作原理相当于下面的伪代码：

```kotlin
class Contact(val id: Int, var email: String) {
    var category: String = ""
        get() = field
        set(value) {
            field = value
        }
}
```
{validate="false"}

在这个例子中：

* `get()` 函数从幕后字段读取属性值，初始值为 `""`。
* `set()` 函数接收参数 `value`，并将其值赋给幕后字段。

如果要在 `get()` 或 `set()` 函数中添加额外逻辑，直接访问幕后字段可以避免无限递归。例如，假设 `Person` 类有一个 `name` 属性：


```kotlin
class Person {
    var name: String = ""
}
```

为了让 `name` 的首字母始终大写，你编写了一个自定义 `set()` 函数，在其中使用 [`.replaceFirstChar()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/replace-first-char.html) 和 [`.uppercase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/uppercase-char.html) 扩展函数。但如果在 `set()` 函数中直接给属性本身赋值，就会反复调用同一个 `set()` 函数，导致无限递归，并在运行时抛出 `StackOverflowError`：

```kotlin
class Person {
    var name: String = ""
        set(value) {
            // This causes a runtime error
            name = value.replaceFirstChar { firstChar -> firstChar.uppercase() }
        }
}

fun main() {
    val person = Person()
    person.name = "kodee"
    println(person.name)
    // Exception in thread "main" java.lang.StackOverflowError
}
```
{validate="false" kotlin-runnable="true" id="kotlin-tour-properties-stackoverflow"}

要解决这个问题，可以在 `set()` 函数中使用 `field` 关键字直接给幕后字段赋值：

```kotlin
class Person {
    var name: String = ""
        set(value) {
            field = value.replaceFirstChar { firstChar -> firstChar.uppercase() }
        }
}

fun main() {
    val person = Person()
    person.name = "kodee"
    println(person.name)
    // Kodee
}
```
{kotlin-runnable="true" id="kotlin-tour-properties-backingfield"}

如果希望在属性值发生变化时记录日志、发送通知，或比较新旧值并执行相应操作，也可以使用幕后字段。

详情请参阅[幕后字段](properties.md#backing-fields)。

## 扩展属性 {id=extension-properties}

与扩展函数类似，扩展属性让你无需修改已有类的源码就能为它添加新属性。不过，Kotlin 的扩展属性**没有幕后字段**，因此自身无法存储状态。你需要自行实现 `get()` 函数。如果属性可变，还要实现 `set()` 函数。

声明扩展属性时，先写出要扩展的类名，再写点号 `.` 和属性名。与普通类属性一样，还需要指定属性类型。例如：

```kotlin
val String.lastChar: Char
```
{validate="false"}

如果想通过属性访问计算结果，又不想使用继承，扩展属性就很有用。可以把扩展属性的 getter 看成一个只有一个参数的函数，这个参数就是接收者。

例如，假设有一个名为 `Person` 的数据类，包含 `firstName` 和 `lastName` 两个属性：

```kotlin
data class Person(val firstName: String, val lastName: String)
```

如果想获取某个人的全名，同时不修改或继承 `Person` 数据类，可以为它定义一个扩展属性，并自定义 `get()` 函数：

```kotlin
data class Person(val firstName: String, val lastName: String)

// Extension property to get the full name
val Person.fullName: String
    get() = "$firstName $lastName"

fun main() {
    val person = Person(firstName = "John", lastName = "Doe")

    // Use the extension property
    println(person.fullName)
    // John Doe
}
```
{kotlin-runnable="true" id="kotlin-tour-properties-extension"}

> 扩展属性无法重写类中已有的属性。
> 
{style="note"}

和扩展函数一样，扩展属性在 Kotlin 标准库中也很常见。例如，`CharSequence` 就有一个 [`lastIndex` 扩展属性](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/last-index.html)。

## 委托属性 {id=delegated-properties}

你已经在[类和接口](kotlin-tour-intermediate-classes-interfaces.md#delegation)一章中学习了委托。属性也可以使用委托，将读写操作交给另一个对象处理。如果简单的幕后字段无法满足存储需求，例如需要将值保存在数据库表、浏览器会话或映射中，就可以考虑这种方式。读写逻辑集中在委托对象中，还能减少样板代码。

属性委托和类委托的语法相似，只是委托的对象不同。在属性声明后写上 `by` 关键字和委托对象即可。例如：

```kotlin
val displayName: String by Delegate
```

这里，委托属性 `displayName` 将访问器的工作交给了 `Delegate` 对象。

每个委托对象都**必须**提供运算符函数 `getValue()`，供 Kotlin 读取委托属性的值。如果属性可变，还必须提供运算符函数 `setValue()`，供 Kotlin 设置属性的值。

`getValue()` 和 `setValue()` 函数的典型声明如下：

```kotlin
operator fun getValue(thisRef: Any?, property: KProperty<*>): String {}

operator fun setValue(thisRef: Any?, property: KProperty<*>, value: String) {}
```
{validate="false"}

在这两个函数中：

* `operator` 关键字将函数标记为运算符函数，使 Kotlin 可以在属性的 `get()` 和 `set()` 访问器中调用它们。
* 参数 `thisRef` 指向**声明委托属性的对象**。这里使用了 `Any?` 类型，你也可以根据需要指定更具体的类型。
* 参数 `property` 表示正在读取或修改的属性。通过它可以获取属性名、属性类型等信息。通常使用 `KProperty<*>` 作为参数类型，也可以使用 `Any?`。一般无需调整这个参数的类型。

本例中，`getValue()` 的返回类型为 `String`。你可以根据所委托的属性类型进行调整。

`setValue()` 函数还有一个参数 `value`，表示要赋给属性的新值。

实际上该如何使用委托属性呢？假设应用对性能十分敏感，而计算用户的显示名称又很耗时，你希望只计算一次。可以用委托属性缓存显示名称，这样以后每次访问它时都无需重新计算。

首先创建委托对象。本例使用 `CachedStringDelegate` 类的实例：

```kotlin
class CachedStringDelegate {
    var cachedValue: String? = null
}
```

`cachedValue` 属性用于保存缓存值。在 `CachedStringDelegate` 类中，将委托属性的 `get()` 访问器需要执行的逻辑写入运算符函数 `getValue()` 的函数体：

```kotlin
class CachedStringDelegate {
    var cachedValue: String? = null

    operator fun getValue(thisRef: Any?, property: Any?): String {
        if (cachedValue == null) {
            cachedValue = "Default Value"
            println("Computed and cached: $cachedValue")
        } else {
            println("Accessed from cache: $cachedValue")
        }
        return cachedValue ?: "Unknown"
    }
}
```

`getValue()` 函数先检查 `cachedValue` 是否为 `null`。如果是，就将其设为 `"Default value"` 并输出一条日志。如果之前已经计算过，`cachedValue` 就不为 `null`，这时会输出另一条日志。最后，函数通过 Elvis 运算符返回缓存值，如果值为 `null` 则返回 `"Unknown"`。

现在可以将需要缓存的属性（`val displayName`）委托给 `CachedStringDelegate` 类的实例：

```kotlin
class CachedStringDelegate {
    var cachedValue: String? = null

    operator fun getValue(thisRef: User, property: Any?): String {
        if (cachedValue == null) {
            cachedValue = "${thisRef.firstName} ${thisRef.lastName}"
            println("Computed and cached: $cachedValue")
        } else {
            println("Accessed from cache: $cachedValue")
        }
        return cachedValue ?: "Unknown"
    }
}

class User(val firstName: String, val lastName: String) {
    val displayName: String by CachedStringDelegate()
}

fun main() {
    val user = User("John", "Doe")

    // First access computes and caches the value
    println(user.displayName)
    // Computed and cached: John Doe
    // John Doe

    // Subsequent accesses retrieve the value from cache
    println(user.displayName)
    // Accessed from cache: John Doe
    // John Doe
}
```
{kotlin-runnable="true" id="kotlin-tour-properties-delegated"}

这个示例执行以下操作：

* 声明 `User` 类，在类头中定义 `firstName` 和 `lastName` 两个属性，在类体中定义 `displayName` 属性。
* 将 `displayName` 属性委托给 `CachedStringDelegate` 类的实例。
* 创建名为 `user` 的 `User` 实例。
* 读取并输出 `user` 实例的 `displayName` 属性值。

注意，`getValue()` 函数中 `thisRef` 参数的类型已从 `Any?` 缩小到 `User`。这样就可以直接访问 `User` 类的 `firstName` 和 `lastName` 属性。

### 标准委托 {id=standard-delegates}

Kotlin 标准库提供了一些实用的委托，无需每次都从头编写。使用这些委托时，标准库会提供相应的 `getValue()` 和 `setValue()` 函数，无需自行定义。

#### 延迟初始化属性 {id=lazy-properties}

如果希望在首次访问属性时才初始化它，可以使用延迟初始化属性。标准库为此提供了 `Lazy` 接口。

调用 `lazy()` 函数并传入一个 Lambda 表达式，即可创建实现了 `Lazy` 接口的实例。首次调用属性的 `get()` 函数时，会执行这个 Lambda 表达式。初始化成功后，再次调用 `get()` 都会返回同一个结果。这里使用[尾随 Lambda 表达式](kotlin-tour-functions.md#trailing-lambdas)语法传入初始化逻辑。

例如：

```kotlin
class Database {
    fun connect() {
        println("Connecting to the database...")
    }

    fun query(sql: String): List<String> {
        return listOf("Data1", "Data2", "Data3")
    }
}

val databaseConnection: Database by lazy {
    val db = Database()
    db.connect()
    db
}

fun fetchData() {
    val data = databaseConnection.query("SELECT * FROM data")
    println("Data: $data")
}

fun main() {
    // First time accessing databaseConnection
    fetchData()
    // Connecting to the database...
    // Data: [Data1, Data2, Data3]

    // Subsequent access uses the existing connection
    fetchData()
    // Data: [Data1, Data2, Data3]
}
```
{kotlin-runnable="true" id="kotlin-tour-properties-lazy"}

在这个例子中：

* `Database` 类有两个成员函数，分别是 `connect()` 和 `query()`。
* `connect()` 向控制台输出一个字符串，`query()` 接收一条 SQL 查询语句并返回一个列表。
* `databaseConnection` 是一个延迟初始化属性。
* 传给 `lazy()` 函数的 Lambda 表达式执行以下操作：
  * 创建一个 `Database` 实例。
  * 在该实例（`db`）上调用成员函数 `connect()`。
  * 返回该实例。
* `fetchData()` 函数执行以下操作：
  * 在 `databaseConnection` 上调用 `query()` 函数，执行 SQL 查询。
  * 将查询结果赋给变量 `data`。
  * 将 `data` 的值输出到控制台。
* `main()` 函数调用了两次 `fetchData()`。第一次调用时，延迟初始化属性完成初始化。第二次调用时，直接复用第一次创建的数据库实例。

当初始化开销很大，或者程序可能根本不会用到某个属性时，延迟初始化特别有用。此外，默认情况下，延迟初始化过程是线程安全的，这对于并发编程尤其有利。

详情请参阅[延迟初始化属性](delegated-properties.md#lazy-properties)。

#### 可观察属性 {id=observable-properties}

要监测属性值的变化并做出相应处理，可以使用可观察属性。标准库中的 `Delegates` 对象提供了相应的委托。

要创建可观察属性，先导入 `kotlin.properties.Delegates.observable`。然后调用 `observable()` 函数，传入一个每次给属性赋值后都会执行的 Lambda 表达式。与延迟初始化属性一样，这里也使用[尾随 Lambda 表达式](kotlin-tour-functions.md#trailing-lambdas)语法。

例如：

```kotlin
import kotlin.properties.Delegates.observable

class Thermostat {
    var temperature: Double by observable(20.0) { _, old, new ->
        if (new > 25) {
            println("Warning: Temperature is too high! ($old°C -> $new°C)")
        } else {
            println("Temperature updated: $old°C -> $new°C")
        }
    }
}

fun main() {
    val thermostat = Thermostat()
    thermostat.temperature = 22.5
    // Temperature updated: 20.0°C -> 22.5°C

    thermostat.temperature = 27.0
    // Warning: Temperature is too high! (22.5°C -> 27.0°C)
}
```
{kotlin-runnable="true" id="kotlin-tour-properties-observable"}

在这个例子中：

* `Thermostat` 类包含一个可观察属性 `temperature`。
* `observable()` 函数接收实参 `20.0`，用它初始化该属性。
* 传给 `observable()` 函数的 Lambda 表达式：
  * 有三个参数：
    * 第一个参数表示属性本身，本例不使用它，因此用 `_` 忽略。
    * `old` 是属性的旧值。
    * `new` 是属性的新值。
  * 检查 `new` 是否大于 `25`，并根据结果向控制台输出相应的消息。
* `main()` 函数执行以下操作：
  * 创建名为 `thermostat` 的 `Thermostat` 实例。
  * 将实例的 `temperature` 属性更新为 `22.5`，触发回调，输出温度更新消息。
  * 将该属性更新为 `27.0`，再次触发回调，这次输出警告。

除了记录日志和调试，可观察属性还能用来更新界面，或执行额外检查，例如验证数据是否有效。

详情请参阅[可观察属性](delegated-properties.md#observable-properties)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="找出缺货的图书" id="properties-exercise-1">

你负责管理书店的库存系统。库存保存在一个列表中，每个元素表示一种书的库存量。例如，`listOf(3, 0, 7, 12)` 表示第一种书有 3 本，第二种书有 0 本，第三种书有 7 本，第四种书有 12 本。

编写一个名为 `findOutOfStockBooks()` 的函数，返回所有缺货图书在列表中的索引组成的列表。

<deflist collapsible="true">
    <def title="提示 1">
        使用标准库中的 <a href="https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/indices.html"><code>indices</code></a> 扩展属性。
    </def>
</deflist>

<deflist collapsible="true">
    <def title="提示 2">
        可以使用 <a href="https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/build-list.html"><code>buildList()</code></a> 函数构建列表，无需手动创建并返回可变列表。<code>buildList()</code> 使用了前面章节介绍的带接收者的 Lambda 表达式。
    </def>
</deflist>

```kotlin
fun findOutOfStockBooks(inventory: List<Int>): List<Int> {
    // Write your code here
}

fun main() {
    val inventory = listOf(3, 0, 7, 0, 5)
    println(findOutOfStockBooks(inventory))
    // [1, 3]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/FindOutOfStockBooksTest.kt" validate="false" id="kotlin-tour-properties-exercise-1"}

```kotlin
fun findOutOfStockBooks(inventory: List<Int>): List<Int> {
    val outOfStockIndices = mutableListOf<Int>()
    for (index in inventory.indices) {
        if (inventory[index] == 0) {
            outOfStockIndices.add(index)
        }
    }
    return outOfStockIndices
}

fun main() {
    val inventory = listOf(3, 0, 7, 0, 5)
    println(findOutOfStockBooks(inventory))
    // [1, 3]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/FindOutOfStockBooksTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 1" id="kotlin-tour-properties-solution-1-1"}

```kotlin
fun findOutOfStockBooks(inventory: List<Int>): List<Int> = buildList {
    for (index in inventory.indices) {
        if (inventory[index] == 0) {
            add(index)
        }
    }
}

fun main() {
    val inventory = listOf(3, 0, 7, 0, 5)
    println(findOutOfStockBooks(inventory))
    // [1, 3]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/FindOutOfStockBooksTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案 2" id="kotlin-tour-properties-solution-1-2"}

</def>
<def title="将千米转换为英里" id="properties-exercise-2">

你的旅行应用需要同时以千米和英里显示距离。请为 `Double` 类型创建一个名为 `asMiles` 的扩展属性，将以千米表示的距离转换为英里：

> 千米转换为英里的公式是 `miles = kilometers * 0.621371`。
>
{style="note"}

<deflist collapsible="true">
    <def title="提示">
        别忘了，扩展属性需要自定义 <code>get()</code> 函数。
    </def>
</deflist>

```kotlin
val // Write your code here

fun main() {
    val distanceKm = 5.0
    println("$distanceKm km is ${distanceKm.asMiles} miles")
    // 5.0 km is 3.106855 miles

    val marathonDistance = 42.195
    println("$marathonDistance km is ${marathonDistance.asMiles} miles")
    // 42.195 km is 26.218749345 miles
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/AsMilesTest.kt" validate="false" id="kotlin-tour-properties-exercise-2"}

```kotlin
val Double.asMiles: Double
    get() = this * 0.621371

fun main() {
    val distanceKm = 5.0
    println("$distanceKm km is ${distanceKm.asMiles} miles")
    // 5.0 km is 3.106855 miles

    val marathonDistance = 42.195
    println("$marathonDistance km is ${marathonDistance.asMiles} miles")
    // 42.195 km is 26.218749345 miles
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/AsMilesTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-properties-solution-2"}

</def>
<def title="延迟初始化健康检查" id="properties-exercise-3">

你有一个用于判断云系统运行状态的健康检查工具。它提供了两个检查函数，但运行开销都很大。请使用延迟初始化属性，让这两个函数仅在需要时运行：

```kotlin
fun checkAppServer(): Boolean {
    println("Performing application server health check...")
    return true
}

fun checkDatabase(): Boolean {
    println("Performing database health check...")
    return false
}

fun main() {
    // Write your code here

    when {
        isAppServerHealthy -> println("Application server is online and healthy")
        isDatabaseHealthy -> println("Database is healthy")
        else -> println("System is offline")
    }
    // Performing application server health check...
    // Application server is online and healthy
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/LazyHealthCheckTest.kt" validate="false" id="kotlin-tour-properties-exercise-3"}

```kotlin
fun checkAppServer(): Boolean {
    println("Performing application server health check...")
    return true
}

fun checkDatabase(): Boolean {
    println("Performing database health check...")
    return false
}

fun main() {
    val isAppServerHealthy by lazy { checkAppServer() }
    val isDatabaseHealthy by lazy { checkDatabase() }

    when {
        isAppServerHealthy -> println("Application server is online and healthy")
        isDatabaseHealthy -> println("Database is healthy")
        else -> println("System is offline")
    }
   // Performing application server health check...
   // Application server is online and healthy
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/LazyHealthCheckTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-properties-solution-3"}

</def>
<def title="跟踪预算变化" id="properties-exercise-4">

你正在开发一款简单的预算跟踪应用，需要监测用户剩余预算的变化，在预算低于某个阈值时通知用户。`Budget` 类的 `totalBudget` 属性保存初始预算。请在类中创建名为 `remainingBudget` 的可观察属性，让它按以下要求输出消息：

* 当余额低于初始预算的 20% 时，输出警告。
* 当余额比上一次增加时，输出一条鼓励消息。

```kotlin
import kotlin.properties.Delegates.observable

class Budget(val totalBudget: Int) {
    var remainingBudget: Int // Write your code here
}

fun main() {
    val myBudget = Budget(totalBudget = 1000)
    myBudget.remainingBudget = 800
    myBudget.remainingBudget = 150
    // Warning: Your remaining budget (150) is below 20% of your total budget.
    myBudget.remainingBudget = 50
    // Warning: Your remaining budget (50) is below 20% of your total budget.
    myBudget.remainingBudget = 300
    // Good news: Your remaining budget increased to 300.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/BudgetTest.kt" validate="false" id="kotlin-tour-properties-exercise-4"}

```kotlin
import kotlin.properties.Delegates.observable

class Budget(val totalBudget: Int) {
    var remainingBudget: Int by observable(totalBudget) { _, oldValue, newValue ->
        if (newValue < totalBudget * 0.2) {
            println("Warning: Your remaining budget ($newValue) is below 20% of your total budget.")
        } else if (newValue > oldValue) {
            println("Good news: Your remaining budget increased to $newValue.")
        }
    }
}

fun main() {
    val myBudget = Budget(totalBudget = 1000)
    myBudget.remainingBudget = 800
    myBudget.remainingBudget = 150
    // Warning: Your remaining budget (150) is below 20% of your total budget.
    myBudget.remainingBudget = 50
    // Warning: Your remaining budget (50) is below 20% of your total budget.
    myBudget.remainingBudget = 300
    // Good news: Your remaining budget increased to 300.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/BudgetTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-properties-solution-4"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-open-special-classes.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-null-safety.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
