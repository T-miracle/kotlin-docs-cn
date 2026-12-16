[//]: # (title: 中级：类和接口)

<no-index/>


在初级之旅中，你学习了如何用类和数据类存储数据、描述对象的共同特征。随着项目不断扩展，你可能希望通过类型层次结构复用代码。本章将介绍 Kotlin 中几种复用代码的方式，以及它们如何帮助你提高代码的安全性和可维护性。

## 类继承 {id=class-inheritance}

此前，我们介绍了如何在不修改类源码的情况下，通过扩展函数为类增加功能。如果多个类需要共享更复杂的实现，可以考虑使用**类继承**。

Kotlin 中的类默认不能被继承。这样可以避免意料之外的继承关系，让类更易于维护，行为也更可预测。

Kotlin 的类只支持**单继承**，即一个类最多只能有一个直接超类。被继承的类称为**超类**，继承它的类称为**子类**。

超类也可以继承其他类，从而形成层次结构。Kotlin 类层次结构的根是 `Any`。所有类都直接或间接继承自 `Any`：

![一个以 Any 类型为顶层的类层级结构示例](any-type-class.png){width="200"}

`Any` 提供了成员函数 `toString()`，因此你可以在任何自定义类中使用这个继承来的函数。例如：

```kotlin
class Car(val make: String, val model: String, val numberOfDoors: Int)

fun main() {
    //sampleStart
    val car1 = Car("Toyota", "Corolla", 4)

    // 通过 字符串模板 使用 .toString() 函数 来打印 类属性
    println("Car1: make=${car1.make}, model=${car1.model}, numberOfDoors=${car1.numberOfDoors}")
    // Car1: make=Toyota, model=Corolla, numberOfDoors=4
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-any-class"}

如果你希望通过继承在类之间共享一部分代码，首先应该考虑使用抽象类。

### 抽象类 {id=abstract-classes}

抽象类允许其他类继承或实现它的成员。它可以有构造函数，但不能直接实例化。在子类中，使用 `override` 关键字为继承来的属性和函数提供具体实现，这称为**重写**。

> 当你为继承而来的函数或属性定义具体行为时，这被称为一次**实现**。
> 
{style="tip"}

抽象类既可以包含已有实现的函数和属性，也可以包含没有实现的**抽象函数**和**抽象属性**。

使用 `abstract` 关键字声明抽象类：

```kotlin
abstract class Animal
```

声明没有实现的函数或属性时，也要使用 `abstract` 关键字：

```kotlin
abstract fun makeSound()
abstract val sound: String
```

假设你想声明一个抽象类 `Product`，再通过它的子类表示不同类别的产品：

```kotlin
abstract class Product(val name: String, var price: Double) {
    // 产品分类的抽象属性
    abstract val category: String

    // 所有产品都可以共享的函数
    fun productInfo(): String {
        return "Product: $name, Category: $category, Price: $price"
    }
}
```

在这个抽象类中：

* 构造函数接收两个参数，分别表示产品名称 `name` 和价格 `price`。
* 定义了一个抽象属性，用字符串表示产品分类。
* 定义了一个函数，用于输出产品的相关信息。

现在为电子产品创建一个子类，使用 `override` 关键字为 `category` 属性提供具体实现：

```kotlin
class Electronic(name: String, price: Double, val warranty: Int) : Product(name, price) {
    override val category = "Electronic"
}
```

`Electronic` 类具有以下特点：

* 继承自抽象类 `Product`。
* 构造函数新增了参数 `warranty`，表示电子产品的保修期。
* 重写了 `category` 属性，将其值设为 `"Electronic"`。

现在，你可以像下面这样使用这些类：

```kotlin
abstract class Product(val name: String, var price: Double) {
    // 产品分类的抽象属性
    abstract val category: String

    // 所有产品都可以共享的函数
    fun productInfo(): String {
        return "Product: $name, Category: $category, Price: $price"
    }
}

class Electronic(name: String, price: Double, val warranty: Int) : Product(name, price) {
    override val category = "Electronic"
}

//sampleStart
fun main() {
    // 创建Electronic类的一个实例
    val laptop = Electronic(name = "Laptop", price = 1000.0, warranty = 2)

    println(laptop.productInfo())
    // Product: Laptop, Category: Electronic, Price: 1000.0
}
//sampleEnd
```
{kotlin-runnable="true" id="kotlin-tour-abstract-class"}

抽象类适合共享代码，但 Kotlin 的类只支持单继承。如果需要从多个来源继承行为，可以考虑使用接口。

## 接口 {id=interfaces}

接口与类类似，但也存在一些区别：

* 接口没有构造函数，不能直接实例化。
* 接口中可继承的函数和属性默认允许重写，即具有 `open` 的效果。
* 没有提供实现的函数默认为抽象函数，无需显式标记为 `abstract`。

和抽象类一样，接口可以定义一组供其他类继承和实现的函数与属性。接口让你可以专注于类型具备哪些能力，暂时不必考虑实现细节。使用接口有以下好处：

* 提高模块化程度，让不同模块可以独立演进。
* 将相关函数组织在一起，让代码更易理解。
* 方便测试，可以在测试时用模拟对象替换具体实现。

使用 `interface` 关键字声明接口：

```kotlin
interface PaymentMethod
```

### 接口实现 {id=interface-implementation}

一个类可以同时实现多个接口。我们先看只实现一个接口的情况。

在类名和构造参数之后加上冒号，再写出要实现的接口名。由于接口没有构造函数，接口名后无需加圆括号 `()`：

```kotlin
class CreditCardPayment : PaymentMethod
```

例如：

```kotlin
interface PaymentMethod {
    // 函数默认是可继承的
    fun initiatePayment(amount: Double): String
}

class CreditCardPayment(val cardNumber: String, val cardHolderName: String, val expiryDate: String) : PaymentMethod {
    override fun initiatePayment(amount: Double): String {
        // 模拟使用信用卡处理支付
        return "Payment of $$amount initiated using Credit Card ending in ${cardNumber.takeLast(4)}."
    }
}

fun main() {
    val paymentMethod = CreditCardPayment("1234 5678 9012 3456", "John Doe", "12/25")
    println(paymentMethod.initiatePayment(100.0))
    // Payment of $100.0 initiated using Credit Card ending in 3456.
}
```
{kotlin-runnable="true" id="kotlin-tour-interface-inheritance"}

在这个例子中：

* 接口 `PaymentMethod` 声明了 `initiatePayment()` 函数，但没有提供实现。
* `CreditCardPayment` 类实现了 `PaymentMethod` 接口。
* `CreditCardPayment` 类重写了继承来的 `initiatePayment()` 函数。
* `paymentMethod` 是 `CreditCardPayment` 类的实例。
* 在 `paymentMethod` 实例上调用重写后的 `initiatePayment()` 函数，传入实参 `100.0`。

如果要让一个类实现**多个**接口，请在类头的冒号后依次写出接口名，用逗号分隔：

```kotlin
class CreditCardPayment : PaymentMethod, PaymentType
```

例如：

```kotlin
interface PaymentMethod {
    fun initiatePayment(amount: Double): String
}

interface PaymentType {
    val paymentType: String
}

class CreditCardPayment(val cardNumber: String, val cardHolderName: String, val expiryDate: String) : PaymentMethod,
    PaymentType {
    override fun initiatePayment(amount: Double): String {
        // Simulate processing payment with credit card
        return "Payment of $$amount initiated using Credit Card ending in ${cardNumber.takeLast(4)}."
    }

    override val paymentType: String = "Credit Card"
}

fun main() {
    val paymentMethod = CreditCardPayment("1234 5678 9012 3456", "John Doe", "12/25")
    println(paymentMethod.initiatePayment(100.0))
    // Payment of $100.0 initiated using Credit Card ending in 3456.

    println("Payment is by ${paymentMethod.paymentType}")
    // Payment is by Credit Card
}
```
{kotlin-runnable="true" id="kotlin-tour-interface-multiple-inheritance"}

在这个例子中：

* 接口 `PaymentMethod` 声明了 `initiatePayment()` 函数，但没有提供实现。
* 接口 `PaymentType` 声明了 `paymentType` 属性，但没有给出初始值。
* `CreditCardPayment` 类同时实现了 `PaymentMethod` 和 `PaymentType` 接口。
* `CreditCardPayment` 类重写了继承来的 `initiatePayment()` 函数和 `paymentType` 属性。
* `paymentMethod` 是 `CreditCardPayment` 类的实例。
* 在该实例上调用重写后的 `initiatePayment()` 函数，传入实参 `100.0`。
* 通过该实例访问重写后的 `paymentType` 属性。

有关接口和接口继承的更多信息，请参阅[接口](interfaces.md)。

## 委托 {id=delegation}

接口很有用，但如果接口包含大量函数，实现它的类中就可能出现许多样板代码。即使只想重写某个类的一小部分行为，也要重复编写大量代码。

> 样板代码指的是在项目的多个位置重复使用、几乎无需修改的代码。
> 
{style="tip"}

假设有一个名为 `DrawingTool` 的接口，其中包含若干函数和一个名为 `color` 的属性：

```kotlin
interface DrawingTool {
    val color: String
    fun draw(shape: String)
    fun erase(area: String)
    fun getToolInfo(): String
}
```

你创建了 `PenTool` 类来实现 `DrawingTool` 接口，并为接口的所有成员提供了实现：

```kotlin
class PenTool : DrawingTool {
    override val color: String = "black"

    override fun draw(shape: String) {
        println("Drawing $shape using a pen in $color")
    }

    override fun erase(area: String) {
        println("Erasing $area with pen tool")
    }

    override fun getToolInfo(): String {
        return "PenTool(color=$color)"
    }
}
```

现在，你想创建一个新类，让它的行为与 `PenTool` 相同，只有 `color` 的值不同。一种做法是让新类接收一个实现了 `DrawingTool` 接口的对象作为参数，例如 `PenTool` 实例，然后在新类中重写 `color` 属性。

但这样一来，你就得为 `DrawingTool` 接口的每个成员提供实现：

```kotlin
interface DrawingTool {
    val color: String
    fun draw(shape: String)
    fun erase(area: String)
    fun getToolInfo(): String
}

class PenTool : DrawingTool {
    override val color: String = "black"

    override fun draw(shape: String) {
        println("Drawing $shape using a pen in $color")
    }

    override fun erase(area: String) {
        println("Erasing $area with pen tool")
    }

    override fun getToolInfo(): String {
        return "PenTool(color=$color)"
    }
}
//sampleStart
class CanvasSession(val tool: DrawingTool) : DrawingTool {
    override val color: String = "blue"

    override fun draw(shape: String) {
        tool.draw(shape)
    }

    override fun erase(area: String) {
        tool.erase(area)
    }

    override fun getToolInfo(): String {
        return tool.getToolInfo()
    }
}
//sampleEnd
fun main() {
    val pen = PenTool()
    val session = CanvasSession(pen)

    println("Pen color: ${pen.color}")
    // Pen color: black

    println("Session color: ${session.color}")
    // Session color: blue

    session.draw("circle")
    // Drawing circle with pen in black

    session.erase("top-left corner")
    // Erasing top-left corner with pen tool

    println(session.getToolInfo())
    // PenTool(color=black)
}
```
{kotlin-runnable="true" id="kotlin-tour-interface-non-delegation"}

如果 `DrawingTool` 接口有很多成员函数，`CanvasSession` 类中就会出现大量样板代码。还有一种更简洁的写法。

在 Kotlin 中，你可以用 `by` 关键字将接口的实现委托给一个类实例。例如：

```kotlin
class CanvasSession(val tool: DrawingTool) : DrawingTool by tool
```

这里，`tool` 指向一个 `PenTool` 实例，成员函数的调用会转发给它。

现在，编译器会自动生成将调用转发给 `PenTool` 实例的代码。你无需在 `CanvasSession` 类中逐一实现这些成员函数，只需为想要改变的行为编写代码。

例如，如果只想改变 `color` 属性的值，可以这样写：

```kotlin
interface DrawingTool {
    val color: String
    fun draw(shape: String)
    fun erase(area: String)
    fun getToolInfo(): String
}

class PenTool : DrawingTool {
    override val color: String = "black"

    override fun draw(shape: String) {
        println("Drawing $shape using a pen in $color")
    }

    override fun erase(area: String) {
        println("Erasing $area with pen tool")
    }

    override fun getToolInfo(): String {
        return "PenTool(color=$color)"
    }
}

//sampleStart
class CanvasSession(val tool: DrawingTool) : DrawingTool by tool {
    // No boilerplate code!
    override val color: String = "blue"
}
//sampleEnd
fun main() {
    val pen = PenTool()
    val session = CanvasSession(pen)

    println("Pen color: ${pen.color}")
    // Pen color: black

    println("Session color: ${session.color}")
    // Session color: blue

    session.draw("circle")
    // Drawing circle with pen in black

    session.erase("top-left corner")
    // Erasing top-left corner with pen tool

    println(session.getToolInfo())
    // PenTool(color=black)
}
```
{kotlin-runnable="true" id="kotlin-tour-interface-delegation"}

你仍然可以在 `CanvasSession` 类中重写任意一个继承来的成员函数，无需为其他成员函数编写额外的代码。

详情请参阅[委托](delegation.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="用抽象类实现智能设备" id="classes-interfaces-exercise-1">

假设你在开发一个智能家居系统。各类设备既有共同的基本功能，也有各自独特的行为。请补全以下代码中的抽象类（`abstract`）`SmartDevice`，让子类 `SmartLight` 能够通过编译。

接着创建另一个继承自 `SmartDevice` 的子类 `SmartThermostat`。实现 `turnOn()` 和 `turnOff()` 函数，分别输出哪台恒温器正在加热、哪台已关闭。最后添加 `adjustTemperature()` 函数，接收一个温度值并输出以下内容：
`$name thermostat set to $temperature°C.`

<deflist collapsible="true">
    <def title="提示">
        在 <code>SmartDevice</code> 类中添加 <code>turnOn()</code> 和 <code>turnOff()</code> 函数，以便在 <code>SmartThermostat</code> 类中重写它们。
    </def>
</deflist>

```kotlin
abstract class // Write your code here

class SmartLight(name: String) : SmartDevice(name) {
    override fun turnOn() {
        println("$name is now ON.")
    }

    override fun turnOff() {
        println("$name is now OFF.")
    }

   fun adjustBrightness(level: Int) {
        println("Adjusting $name brightness to $level%.")
    }
}

class SmartThermostat // Write your code here

fun main() {
    val livingRoomLight = SmartLight("Living Room Light")
    val bedroomThermostat = SmartThermostat("Bedroom Thermostat")
    
    livingRoomLight.turnOn()
    // Living Room Light is now ON.
    livingRoomLight.adjustBrightness(10)
    // Adjusting Living Room Light brightness to 10%.
    livingRoomLight.turnOff()
    // Living Room Light is now OFF.

    bedroomThermostat.turnOn()
    // Bedroom Thermostat thermostat is now heating.
    bedroomThermostat.adjustTemperature(5)
    // Bedroom Thermostat thermostat set to 5°C.
    bedroomThermostat.turnOff()
    // Bedroom Thermostat thermostat is now off.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/SmartDeviceTest.kt" validate="false" id="kotlin-tour-classes-interfaces-exercise-1"}

```kotlin
abstract class SmartDevice(val name: String) {
    abstract fun turnOn()
    abstract fun turnOff()
}

class SmartLight(name: String) : SmartDevice(name) {
    override fun turnOn() {
        println("$name is now ON.")
    }

    override fun turnOff() {
        println("$name is now OFF.")
    }

   fun adjustBrightness(level: Int) {
        println("Adjusting $name brightness to $level%.")
    }
}

class SmartThermostat(name: String) : SmartDevice(name) {
    override fun turnOn() {
        println("$name thermostat is now heating.")
    }

    override fun turnOff() {
        println("$name thermostat is now off.")
    }

   fun adjustTemperature(temperature: Int) {
        println("$name thermostat set to $temperature°C.")
    }
}


fun main() {
    val livingRoomLight = SmartLight("Living Room Light")
    val bedroomThermostat = SmartThermostat("Bedroom Thermostat")
    
    livingRoomLight.turnOn()
    // Living Room Light is now ON.
    livingRoomLight.adjustBrightness(10)
    // Adjusting Living Room Light brightness to 10%.
    livingRoomLight.turnOff()
    // Living Room Light is now OFF.

    bedroomThermostat.turnOn()
    // Bedroom Thermostat thermostat is now heating.
    bedroomThermostat.adjustTemperature(5)
    // Bedroom Thermostat thermostat set to 5°C.
    bedroomThermostat.turnOff()
    // Bedroom Thermostat thermostat is now off.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/SmartDeviceTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-classes-interfaces-solution-1"}

</def>
<def title="实现媒体接口" id="classes-interfaces-exercise-2">

创建一个名为 `Media` 的接口，供 `Audio`、`Video`、`Podcast` 等具体媒体类实现。接口必须包含以下成员：

* 表示媒体标题的 `title` 属性。
* 播放媒体的 `play()` 函数。

然后创建实现 `Media` 接口的 `Audio` 类。在构造函数中声明 `title` 属性，并增加一个类型为 `String` 的 `composer` 属性。实现 `play()` 函数，输出 `"Playing audio: $title, composed by $composer"`。

<deflist collapsible="true">
    <def title="提示">
        可以在类头中使用 <code>override</code> 关键字，直接在构造函数中实现接口声明的属性。
    </def>
</deflist>

```kotlin
interface // Write your code here

class // Write your code here

fun main() {
    val audio = Audio("Symphony No. 5", "Beethoven")
    audio.play()
   // Playing audio: Symphony No. 5, composed by Beethoven
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/AudioTest.kt" validate="false" id="kotlin-tour-classes-interfaces-exercise-2"}

```kotlin
interface Media {
    val title: String
    fun play()
}

class Audio(override val title: String, val composer: String) : Media {
    override fun play() {
        println("Playing audio: $title, composed by $composer")
    }
}

fun main() {
    val audio = Audio("Symphony No. 5", "Beethoven")
    audio.play()
   // Playing audio: Symphony No. 5, composed by Beethoven
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/AudioTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-classes-interfaces-solution-2"}

</def>
<def title="结合使用接口和抽象类" id="classes-interfaces-exercise-3">

你正在为电商应用构建支付处理系统。每种支付方式都必须支持支付授权和交易处理，有些还需要支持退款。

1. 在 `Refundable` 接口中添加用于处理退款的 `refund()` 函数。

2. 在抽象类 `PaymentMethod` 中：
   * 添加 `authorize()` 函数，接收一个金额并输出一条包含该金额的消息。
   * 添加抽象函数 `processPayment()`，同样接收一个金额。

3. 创建一个继承抽象类 `PaymentMethod` 并实现接口 `Refundable` 的 `CreditCard` 类。在该类中实现 `refund()` 和 `processPayment()` 函数，让它们分别输出以下内容：
   * `"Refunding $amount to the credit card."`
   * `"Processing credit card payment of $amount."`

```kotlin
interface Refundable {
    // Write your code here
}

abstract class PaymentMethod(val name: String) {
    // Write your code here
}

class CreditCard // Write your code here

fun main() {
    val visa = CreditCard("Visa")
    
    visa.authorize(100.0)
    // Authorizing payment of $100.0.
    visa.processPayment(100.0)
    // Processing credit card payment of $100.0.
    visa.refund(50.0)
    // Refunding $50.0 to the credit card.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/CreditCardTest.kt" validate="false" id="kotlin-tour-classes-interfaces-exercise-3"}

```kotlin
interface Refundable {
    fun refund(amount: Double)
}

abstract class PaymentMethod(val name: String) {
    fun authorize(amount: Double) {
        println("Authorizing payment of $$amount.")
    }

    abstract fun processPayment(amount: Double)
}

class CreditCard(name: String) : PaymentMethod(name), Refundable {
    override fun processPayment(amount: Double) {
        println("Processing credit card payment of $$amount.")
    }

    override fun refund(amount: Double) {
        println("Refunding $$amount to the credit card.")
    }
}

fun main() {
    val visa = CreditCard("Visa")
    
    visa.authorize(100.0)
    // Authorizing payment of $100.0.
    visa.processPayment(100.0)
    // Processing credit card payment of $100.0.
    visa.refund(50.0)
    // Refunding $50.0 to the credit card.
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/CreditCardTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-classes-interfaces-solution-3"}

</def>
<def title="通过接口委托自定义行为" id="classes-interfaces-exercise-4">

你有一个具备基本功能的即时通信应用。现在想为它添加 _智能_ 消息功能，同时尽量避免重复代码。

在下面的代码中定义一个名为 `SmartMessenger` 的类，让它实现 `Messenger` 接口，并将接口的实现委托给 `BasicMessenger` 类的一个实例。

在 `SmartMessenger` 类中重写 `sendMessage()` 函数以发送智能消息。该函数接收参数 `message`，输出 `"Sending a smart message: $message"`，然后给消息加上 `[smart]` 前缀，并调用 `BasicMessenger` 的 `sendMessage()` 函数发送消息。

> 无需在 `SmartMessenger` 类中重写 `receiveMessage()` 函数。
> 
{style="note"}

```kotlin
interface Messenger {
    fun sendMessage(message: String)
    fun receiveMessage(): String
}

class BasicMessenger : Messenger {
    override fun sendMessage(message: String) {
        println("Sending message: $message")
    }

    override fun receiveMessage(): String {
        return "You've got a new message!"
    }
}

class SmartMessenger // Write your code here

fun main() {
    val basicMessenger = BasicMessenger()
    val smartMessenger = SmartMessenger(basicMessenger)
    
    basicMessenger.sendMessage("Hello!")
    // Sending message: Hello!
    println(smartMessenger.receiveMessage())
    // You've got a new message!
    smartMessenger.sendMessage("Hello from SmartMessenger!")
    // Sending a smart message: Hello from SmartMessenger!
    // Sending message: [smart] Hello from SmartMessenger!
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/SmartMessengerTest.kt" validate="false" id="kotlin-tour-classes-interfaces-exercise-4"}

```kotlin
interface Messenger {
    fun sendMessage(message: String)
    fun receiveMessage(): String
}

class BasicMessenger : Messenger {
    override fun sendMessage(message: String) {
        println("Sending message: $message")
    }

    override fun receiveMessage(): String {
        return "You've got a new message!"
    }
}

class SmartMessenger(val basicMessenger: BasicMessenger) : Messenger by basicMessenger {
    override fun sendMessage(message: String) {
        println("Sending a smart message: $message")
        basicMessenger.sendMessage("[smart] $message")
    }
}

fun main() {
    val basicMessenger = BasicMessenger()
    val smartMessenger = SmartMessenger(basicMessenger)
    
    basicMessenger.sendMessage("Hello!")
    // Sending message: Hello!
    println(smartMessenger.receiveMessage())
    // You've got a new message!
    smartMessenger.sendMessage("Hello from SmartMessenger!")
    // Sending a smart message: Hello from SmartMessenger!
    // Sending message: [smart] Hello from SmartMessenger!
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/intermediate/SmartMessengerTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-classes-interfaces-solution-4"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-intermediate-lambdas-receiver.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-objects.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
