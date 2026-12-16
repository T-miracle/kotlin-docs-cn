[//]: # (title: 中级：开放类和特殊类)

<no-index/>


本章将介绍开放类、如何将开放类与接口配合使用，以及 Kotlin 提供的其他特殊类。

## 开放类 {id=open-classes}

如果接口和抽象类都不适用，可以将普通类显式声明为**开放类**，允许其他类继承它。为此，在类声明前加上 `open` 关键字：

```kotlin
open class Vehicle(val make: String, val model: String)
```

要声明一个继承自其他类的子类，可以在子类的主构造函数后加上冒号，再调用超类的构造函数。在下面的例子中，`Car` 类继承自 `Vehicle` 类：

```kotlin
open class Vehicle(val make: String, val model: String)

class Car(make: String, model: String, val numberOfDoors: Int) : Vehicle(make, model)

fun main() {
    // Creates an instance of the Car class
    val car = Car("Toyota", "Corolla", 4)

    // Prints the details of the car
    println("Car Info: Make - ${car.make}, Model - ${car.model}, Number of doors - ${car.numberOfDoors}")
    // Car Info: Make - Toyota, Model - Corolla, Number of doors - 4
}
```
{kotlin-runnable="true" id="kotlin-tour-classes-open-class"}

与直接创建普通类的实例一样，创建子类实例时也要为超类构造函数的各个参数提供值。在本例中，创建 `Car` 类的实例 `car` 时，要为超类的 `make` 和 `model` 参数提供值。

### 重写继承的行为 {id=overriding-inherited-behavior}

如果想继承某个类并改变它的部分行为，可以重写继承来的成员。

默认情况下，子类不能重写超类的成员函数或属性。与使用抽象类时一样，你需要添加特定的关键字。

#### 成员函数 {id=member-functions}

要允许子类重写超类的某个函数，请在超类的函数声明前加上 `open` 关键字：

```kotlin
open fun displayInfo() {}
```
{validate="false"}

要在子类中重写继承来的成员函数，请在函数声明前加上 `override` 关键字：

```kotlin
override fun displayInfo() {}
```
{validate="false"}

例如：

```kotlin
open class Vehicle(val make: String, val model: String) {
    open fun displayInfo() {
        println("Vehicle Info: Make - $make, Model - $model")
    }
}

class Car(make: String, model: String, val numberOfDoors: Int) : Vehicle(make, model) {
    override fun displayInfo() {
        println("Car Info: Make - $make, Model - $model, Number of Doors - $numberOfDoors")
    }
}

fun main() {
    val car1 = Car("Toyota", "Corolla", 4)
    val car2 = Car("Honda", "Civic", 2)

    // Uses the overridden displayInfo() function
    car1.displayInfo()
    // Car Info: Make - Toyota, Model - Corolla, Number of Doors - 4
    car2.displayInfo()
    // Car Info: Make - Honda, Model - Civic, Number of Doors - 2
}
```
{kotlin-runnable="true" id="kotlin-tour-class-override-function"}

在这个例子中：

* `Car` 类继承自 `Vehicle` 类。程序创建了两个 `Car` 实例，分别是 `car1` 和 `car2`。
* `Car` 类重写了 `displayInfo()` 函数，使它还能输出车门数量。
* 程序在 `car1` 和 `car2` 上分别调用了重写后的 `displayInfo()` 函数。

#### 属性 {id=properties}

在 Kotlin 中，通常很少用 `open` 关键字将某个属性声明为可重写，再在子类中重写它。更常见的做法是使用抽象类或接口，在其中声明需要由子类实现的抽象属性。

子类可以直接访问开放类中对它可见的属性。通常，直接使用这些属性比另行声明属性来重写它们更合适。

例如，假设你想在子类中重写 `transmissionType` 属性。重写属性与重写成员函数的语法相同，可以这样写：

```kotlin
open class Vehicle(val make: String, val model: String) {
    open val transmissionType: String = "Manual"
}

class Car(make: String, model: String, val numberOfDoors: Int) : Vehicle(make, model) {
    override val transmissionType: String = "Automatic"
}
```

不过，这种写法并不理想。可以改为在超类的构造函数中声明该属性，定义子类 `Car` 时再传入相应的值：

```kotlin
open class Vehicle(val make: String, val model: String, val transmissionType: String = "Manual")

class Car(make: String, model: String, val numberOfDoors: Int) : Vehicle(make, model, "Automatic")
```

在超类中只声明一次属性，通过构造函数传入属性值，子类就能直接访问该属性，无需重复重写。这样代码更简单，也更容易阅读。

有关类继承和重写类行为的更多信息，请参阅[继承](inheritance.md)。

### 开放类和接口 {id=open-classes-and-interfaces}

一个类可以继承一个超类，**同时**实现多个接口。这种情况下，需要在冒号之后先写超类，再列出各个接口：

```kotlin
// Define interfaces
interface EcoFriendly {
    val emissionLevel: String
}

interface ElectricVehicle {
    val batteryCapacity: Double
}

// Parent class
open class Vehicle(val make: String, val model: String)

// Child class
open class Car(make: String, model: String, val numberOfDoors: Int) : Vehicle(make, model)

// New class that inherits from Car and implements two interfaces
class ElectricCar(
    make: String,
    model: String,
    numberOfDoors: Int,
    val capacity: Double,
    val emission: String
) : Car(make, model, numberOfDoors), EcoFriendly, ElectricVehicle {
    override val batteryCapacity: Double = capacity
    override val emissionLevel: String = emission
}
```

## 特殊类 {id=special-classes}

除了抽象类、开放类和数据类，Kotlin 还提供了一些为特定用途设计的类，例如用来限制继承，或减少创建小对象带来的性能开销。

### 密封类 {id=sealed-classes}

如果希望限制继承，可以使用密封类。密封类是一种特殊的[抽象类](kotlin-tour-intermediate-classes-interfaces.md#abstract-classes)。将一个类声明为密封类后，只能在同一模块的同一个包内声明它的直接子类，其他地方的类不能直接继承这个密封类。

> 包可以将相关的类、函数等代码组织在一起，通常对应一个目录。详情请参阅[包和导入](packages.md)。
> 
{style="tip"}

使用 `sealed` 关键字声明密封类：

```kotlin
sealed class Mammal
```

密封类特别适合与 `when` 表达式配合使用。你可以在 `when` 表达式中为所有可能的子类分别定义处理方式。例如：

```kotlin
sealed class Mammal(val name: String)

class Cat(val catName: String) : Mammal(catName)
class Human(val humanName: String, val job: String) : Mammal(humanName)

fun greetMammal(mammal: Mammal): String {
    when (mammal) {
        is Human -> return "Hello ${mammal.name}; You're working as a ${mammal.job}"
        is Cat -> return "Hello ${mammal.name}"   
    }
}

fun main() {
    println(greetMammal(Cat("Snowy")))
    // Hello Snowy
}
```
{kotlin-runnable="true" id="kotlin-tour-sealed-classes"}

在这个例子中：

* 密封类 `Mammal` 的构造函数有一个 `name` 参数。
* `Cat` 类继承自密封类 `Mammal`，将自身构造函数中的 `catName` 传给 `Mammal` 的 `name` 参数。
* `Human` 类也继承自密封类 `Mammal`，将自身构造函数中的 `humanName` 传给 `Mammal` 的 `name` 参数。它的构造函数还有一个 `job` 参数。
* `greetMammal()` 函数接收一个 `Mammal` 类型的实参，返回一个字符串。
* `greetMammal()` 函数体内的 `when` 表达式使用 [`is` 运算符](typecasts.md#is-and-is-operators)检查 `mammal` 的类型，决定要执行的操作。
* `main()` 函数调用 `greetMammal()`，传入一只名为 `Snowy` 的猫（`Cat` 实例）。

> [空安全](kotlin-tour-intermediate-null-safety.md)一章将详细介绍 `is` 运算符。
> 
{style ="tip"}

有关密封类及其推荐使用场景的更多信息，请参阅[密封类和密封接口](sealed-classes.md)。

### 枚举类 {id=enum-classes}

如果要用一个类表示一组数量有限、互不相同的值，可以使用枚举类。枚举类包含若干枚举常量，每个常量本身就是这个枚举类的一个实例。

使用 `enum` 关键字声明枚举类：

```kotlin
enum class State
```

假设你要创建一个枚举类，表示某个过程的不同状态。各枚举常量之间必须用逗号 `,` 分隔：

```kotlin
enum class State {
    IDLE, RUNNING, FINISHED
}
```

枚举类 `State` 包含三个枚举常量，分别是 `IDLE`、`RUNNING` 和 `FINISHED`。要访问枚举常量，先写类名，再写点号 `.` 和常量名：

```kotlin
val state = State.RUNNING
```

可以将这个枚举类与 `when` 表达式配合使用，根据枚举常量的值决定要执行的操作：

```kotlin
enum class State {
    IDLE, RUNNING, FINISHED
}

fun main() {
    val state = State.RUNNING
    val message = when (state) {
        State.IDLE -> "It's idle"
        State.RUNNING -> "It's running"
        State.FINISHED -> "It's finished"
    }
    println(message)
    // It's running
}
```
{kotlin-runnable="true" id="kotlin-tour-enum-classes"}

和普通类一样，枚举类也可以有属性和成员函数。

例如，假设你正在编写 HTML，想创建一个包含几种颜色的枚举类。每种颜色都有一个 `rgb` 属性，用于存储以十六进制表示的 RGB 值。创建每个枚举常量时，都必须为这个属性提供初始值：

```kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF),
    YELLOW(0xFFFF00)
}
```

> Kotlin 将十六进制整数字面量表示为整数，因此这里的 `rgb` 属性类型是 `Int`，而非 `String`。
>
{style="note"}

要为这个类添加成员函数，请用分号 `;` 将枚举常量列表与成员函数分隔开：

```kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF),
    YELLOW(0xFFFF00);

    fun containsRed() = (this.rgb and 0xFF0000 != 0)
}

fun main() {
    val red = Color.RED
    
    // Calls containsRed() function on enum constant
    println(red.containsRed())
    // true

    // Calls containsRed() function on enum constants via class names
    println(Color.BLUE.containsRed())
    // false
  
    println(Color.YELLOW.containsRed())
    // true
}
```
{kotlin-runnable="true" id="kotlin-tour-interface-enum-classes-members"}

在这个例子中，成员函数 `containsRed()` 使用 `this` 关键字访问当前枚举常量的 `rgb` 属性。它用十六进制掩码 `0xFF0000` 取出红色分量，再判断该分量是否非零，返回一个布尔值。

详情请参阅[枚举类](enum-classes.md)。

### 内联值类 {id=inline-value-classes}

有时，你需要创建一些只会短暂使用的小对象。频繁分配这些对象可能影响性能。内联值类是专门用来包装单个值的一种类，可以减少这类开销。

要创建内联值类，请使用 `value` 关键字和 `@JvmInline` 注解：

```kotlin
@JvmInline
value class Email
```

> `@JvmInline` 注解指示 Kotlin 在面向 JVM 编译时对值类进行内联优化。详情请参阅[注解](annotations.md)。
> 
{style="tip"}

内联值类的主构造函数**必须恰好声明并初始化一个属性**。

假设你想创建一个封装电子邮箱地址的类：

```kotlin
// The address property is initialized in the class header.
@JvmInline
value class Email(val address: String)

fun sendEmail(email: Email) {
    println("Sending email to ${email.address}")
}

fun main() {
    val myEmail = Email("example@example.com")
    sendEmail(myEmail)
    // Sending email to example@example.com
}
```
{kotlin-runnable="true" id="kotlin-tour-inline-value-class"}

在这个例子中：

* `Email` 是一个内联值类，在类头中只声明了一个属性 `address`。
* `sendEmail()` 函数接收一个 `Email` 类型的对象，并将一个字符串写到标准输出。
* `main()` 函数执行以下操作：
    * 创建一个名为 `myEmail` 的 `Email` 实例。
    * 将 `myEmail` 作为实参传给 `sendEmail()` 函数。

使用内联值类时，编译器在条件允许时能直接使用底层值，无需额外创建包装对象。这可以显著减少内存占用，提高运行时性能。

详情请参阅[内联值类](inline-classes.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="用密封类表示配送状态" id="special-classes-exercise-1">

你负责管理一项配送服务，需要跟踪包裹状态。请创建一个名为 `DeliveryStatus` 的密封类，在其中用数据类分别表示 `Pending`、`InTransit`、`Delivered` 和 `Canceled` 四种状态。补全 `DeliveryStatus` 类的声明，让 `main()` 函数中的代码能够正常运行：

```kotlin
sealed class // Write your code here

fun printDeliveryStatus(status: DeliveryStatus) {
    when (status) {
        is DeliveryStatus.Pending -> {
            println("The package is pending pickup from ${status.sender}.")
        }
        is DeliveryStatus.InTransit -> {
            println("The package is in transit and expected to arrive by ${status.estimatedDeliveryDate}.")
        }
        is DeliveryStatus.Delivered -> {
            println("The package was delivered to ${status.recipient} on ${status.deliveryDate}.")
        }
        is DeliveryStatus.Canceled -> {
            println("The delivery was canceled due to: ${status.reason}.")
        }
    }
}

fun main() {
    val status1: DeliveryStatus = DeliveryStatus.Pending("Alice")
    val status2: DeliveryStatus = DeliveryStatus.InTransit("2024-11-20")
    val status3: DeliveryStatus = DeliveryStatus.Delivered("2024-11-18", "Bob")
    val status4: DeliveryStatus = DeliveryStatus.Canceled("Address not found")

    printDeliveryStatus(status1)
    // The package is pending pickup from Alice.
    printDeliveryStatus(status2)
    // The package is in transit and expected to arrive by 2024-11-20.
    printDeliveryStatus(status3)
    // The package was delivered to Bob on 2024-11-18.
    printDeliveryStatus(status4)
    // The delivery was canceled due to: Address not found.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/DeliveryStatusTest.kt" validate="false" id="kotlin-tour-special-classes-exercise-1"}

```kotlin
sealed class DeliveryStatus {
    data class Pending(val sender: String) : DeliveryStatus()
    data class InTransit(val estimatedDeliveryDate: String) : DeliveryStatus()
    data class Delivered(val deliveryDate: String, val recipient: String) : DeliveryStatus()
    data class Canceled(val reason: String) : DeliveryStatus()
}

fun printDeliveryStatus(status: DeliveryStatus) {
    when (status) {
        is DeliveryStatus.Pending -> {
            println("The package is pending pickup from ${status.sender}.")
        }
        is DeliveryStatus.InTransit -> {
            println("The package is in transit and expected to arrive by ${status.estimatedDeliveryDate}.")
        }
        is DeliveryStatus.Delivered -> {
            println("The package was delivered to ${status.recipient} on ${status.deliveryDate}.")
        }
        is DeliveryStatus.Canceled -> {
            println("The delivery was canceled due to: ${status.reason}.")
        }
    }
}

fun main() {
    val status1: DeliveryStatus = DeliveryStatus.Pending("Alice")
    val status2: DeliveryStatus = DeliveryStatus.InTransit("2024-11-20")
    val status3: DeliveryStatus = DeliveryStatus.Delivered("2024-11-18", "Bob")
    val status4: DeliveryStatus = DeliveryStatus.Canceled("Address not found")

    printDeliveryStatus(status1)
    // The package is pending pickup from Alice.
    printDeliveryStatus(status2)
    // The package is in transit and expected to arrive by 2024-11-20.
    printDeliveryStatus(status3)
    // The package was delivered to Bob on 2024-11-18.
    printDeliveryStatus(status4)
    // The delivery was canceled due to: Address not found.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/DeliveryStatusTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-special-classes-solution-1"}

</def>
<def title="用枚举类定义问题类型" id="special-classes-exercise-2">

你希望程序能够处理不同的状态和错误类型。已有的密封类使用数据类或对象表示各种状态。请补全下面的代码，创建一个名为 `Problem` 的枚举类，表示 `NETWORK`、`TIMEOUT` 和 `UNKNOWN` 三种问题类型。

```kotlin
sealed class Status {
    data object Loading : Status()
    data class Error(val problem: Problem) : Status() {
        // Write your code here
    }

    data class OK(val data: List<String>) : Status()
}

fun handleStatus(status: Status) {
    when (status) {
        is Status.Loading -> println("Loading...")
        is Status.OK -> println("Data received: ${status.data}")
        is Status.Error -> when (status.problem) {
            Status.Error.Problem.NETWORK -> println("Network issue")
            Status.Error.Problem.TIMEOUT -> println("Request timed out")
            Status.Error.Problem.UNKNOWN -> println("Unknown error occurred")
        }
    }
}

fun main() {
    val status1: Status = Status.Error(Status.Error.Problem.NETWORK)
    val status2: Status = Status.OK(listOf("Data1", "Data2"))

    handleStatus(status1)
    // Network issue
    handleStatus(status2)
    // Data received: [Data1, Data2]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/StatusProblemTest.kt" validate="false" id="kotlin-tour-special-classes-exercise-2"}

```kotlin
sealed class Status {
    data object Loading : Status()
    data class Error(val problem: Problem) : Status() {
        enum class Problem {
            NETWORK,
            TIMEOUT,
            UNKNOWN
        }
    }

    data class OK(val data: List<String>) : Status()
}

fun handleStatus(status: Status) {
    when (status) {
        is Status.Loading -> println("Loading...")
        is Status.OK -> println("Data received: ${status.data}")
        is Status.Error -> when (status.problem) {
            Status.Error.Problem.NETWORK -> println("Network issue")
            Status.Error.Problem.TIMEOUT -> println("Request timed out")
            Status.Error.Problem.UNKNOWN -> println("Unknown error occurred")
        }
    }
}

fun main() {
    val status1: Status = Status.Error(Status.Error.Problem.NETWORK)
    val status2: Status = Status.OK(listOf("Data1", "Data2"))

    handleStatus(status1)
    // Network issue
    handleStatus(status2)
    // Data received: [Data1, Data2]
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/StatusProblemTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-special-classes-solution-2"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-objects.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-properties.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
