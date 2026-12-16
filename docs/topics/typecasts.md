[//]: # (title: 类型检查和强制转换)

在 Kotlin 中，你可以在运行时执行**类型检查**，判断对象是否属于某个类型，也可以尝试进行**强制类型转换**，将对象视为另一种类型的实例。

> 有关泛型（如 `List<T>` 和 `Map<K,V>`）的类型检查和转换，参阅[泛型类型检查和转换](generics.md#泛型类型检查和转换)。
>
{style="tip"}

## 使用 `is` 和 `!is` 运算符检查类型 {id="is-and-is-operators"}

在运行时，使用 `is` 运算符检查对象是否属于某个类型，使用 `!is` 对检查结果取反：

```kotlin
fun main() {
    val input: Any = "Hello, Kotlin"

    if (input is String) {
        println("Message length: ${input.length}")
        // Message length: 13
    }

    if (input !is String) { // 和 !(input is String) 一样
        println("Input is not a valid message")
    } else {
        println("Processing message: ${input.length} characters")
        // Processing message: 13 characters
    }
}
```
{kotlin-runnable="true" id="kotlin-typecasts-is-operator"}

你也可以用 `is` 和 `!is` 检查对象是否属于某个子类型：

```kotlin
interface Animal {
    val name: String
    fun speak()
}

class Dog(override val name: String) : Animal {
    override fun speak() = println("$name says: Woof!")
}

class Cat(override val name: String) : Animal {
    override fun speak() = println("$name says: Meow!")
}
//sampleStart
fun handleAnimal(animal: Animal) {
    println("Handling animal: ${animal.name}")
    animal.speak()
    
    // Use is operator to check for subtypes
    if (animal is Dog) {
        println("Special care instructions: This is a dog.")
    } else if (animal is Cat) {
        println("Special care instructions: This is a cat.")
    }
}
//sampleEnd
fun main() {
    val pets: List<Animal> = listOf(
        Dog("Buddy"),
        Cat("Whiskers"),
        Dog("Rex")
    )

    for (pet in pets) {
        handleAnimal(pet)
        println("---")
    }
    // Handling animal: Buddy
    // Buddy says: Woof!
    // Special care instructions: This is a dog.
    // ---
    // Handling animal: Whiskers
    // Whiskers says: Meow!
    // Special care instructions: This is a cat.
    // ---
    // Handling animal: Rex
    // Rex says: Woof!
    // Special care instructions: This is a dog.
    // ---
}
```
{kotlin-runnable="true" id="kotlin-typecasts-is-operator-subtype"}

在这个例子中，程序使用 `is` 运算符判断 `Animal` 类型的对象是 `Dog` 还是 `Cat` 的实例，然后打印相应的照料说明。

你还可以检查对象是否属于其声明类型的某个超类型。不过，这种检查没有实际意义，因为每个类的实例也都是其所有超类型的实例，检查结果始终为真。

> 要了解如何在运行时确定对象的类型，请参阅[反射](reflection.md)。
>
{type="tip"}

## 强制类型转换 {id=type-casts}

在 Kotlin 中，将对象视为另一种类型的实例称为**强制类型转换**。

有时编译器可以自动完成类型转换，这称为智能转换。

要显式转换类型，请使用 `as?` 或 `as` [类型转换运算符](#unsafe-cast-operator)。

## 智能转换 {id=smart-casts}

编译器会跟踪对不可变值进行的类型检查和[显式转换](#unsafe-cast-operator)，并在安全的情况下自动插入隐式转换：

```kotlin
fun logMessage(data: Any) {
    // data is automatically cast to String
    if (data is String) {
        println("Received text: ${data.length} characters")
    }
}

fun main() {
    logMessage("Server started")
    // Received text: 14 characters
    logMessage(404)
}
```
{kotlin-runnable="true" id="kotlin-typecasts-smartcast"}

即使代码在否定条件成立时提前返回，编译器也能判断出后续的类型转换是安全的：

```kotlin
fun logMessage(data: Any) {
    // data is automatically cast to String
    if (data !is String) return

    println("Received text: ${data.length} characters")
}

fun main() {
    logMessage("User signed in")
    // Received text: 14 characters
    logMessage(true)
}
```
{kotlin-runnable="true" id="kotlin-typecasts-smartcast-negative"}

### 控制流 {id=control-flow}

智能转换既适用于 `if` 条件表达式，也适用于 [`when` 表达式](control-flow.md#when-expressions-and-statements)：

```kotlin
fun processInput(data: Any) {
    when (data) {
        // data is automatically cast to Int
        is Int -> println("Log: Assigned new ID ${data + 1}")
        // data is automatically cast to String
        is String -> println("Log: Received message \"$data\"")
        // data is automatically cast to IntArray
        is IntArray -> println("Log: Processed scores, total = ${data.sum()}")
    }
}

fun main() {
    processInput(1001)
    // Log: Assigned new ID 1002
    processInput("System rebooted")
    // Log: Received message "System rebooted"
    processInput(intArrayOf(10, 20, 30))
    // Log: Processed scores, total = 60
}
```
{kotlin-runnable="true" id="kotlin-typecasts-smartcast-when"}

[`while` 循环](control-flow.md#while-loops)同样支持智能转换：

```kotlin
sealed interface Status
data class Ok(val currentRoom: String) : Status
data object Error : Status

class RobotVacuum(val rooms: List<String>) {
    var index = 0

    fun status(): Status =
        if (index < rooms.size) Ok(rooms[index])
        else Error

    fun clean(): Status {
        println("Finished cleaning ${rooms[index]}")
        index++
        return status()
    }
}

fun main() {
    //sampleStart
    val robo = RobotVacuum(listOf("Living Room", "Kitchen", "Hallway"))

    var status: Status = robo.status()
    while (status is Ok) {
        // The compiler smart casts status to OK type, so the currentRoom
        // property is accessible.
        println("Cleaning ${status.currentRoom}...")
        status = robo.clean()
    }
    // Cleaning Living Room...
    // Finished cleaning Living Room
    // Cleaning Kitchen...
    // Finished cleaning Kitchen
    // Cleaning Hallway...
    // Finished cleaning Hallway
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-typecasts-smartcast-while"}

在这个例子中，密封接口 `Status` 有两个实现，分别是数据类 `Ok` 和数据对象 `Error`。只有数据类 `Ok` 具有 `currentRoom` 属性。当 `while` 循环的条件为真时，编译器会将变量 `status` 智能转换为 `Ok` 类型，因此可以在循环体内访问 `currentRoom` 属性。

如果先声明一个 `Boolean` 变量，再将它用作 `if`、`when` 或 `while` 的条件，编译器就能在相应的代码块中利用此前收集到的条件信息进行智能转换。

这样，你可以将布尔条件提取到变量中，为变量取一个有意义的名称，让代码更易读，也方便后续复用。例如：

```kotlin
class Cat {
    fun purr() {
        println("Purr purr")
    }
}
//sampleStart
fun petAnimal(animal: Any) {
    val isCat = animal is Cat
    if (isCat) {
        // 编译器可以访问有关
        // isCat 的信息，因此知道 animal 已经被智能转换
        // 为 Cat 类型。
        // 因此，可以调用 purr() 函数。
        animal.purr()
    }
}

fun main(){
    val kitty = Cat()
    petAnimal(kitty)
    // Purr purr
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-smart-casts-local-variables" validate="false"}

### 逻辑运算符 {id=logical-operators}

如果 `&&` 或 `||` 运算符的左侧包含类型检查，无论是确认还是排除某个类型，编译器都可以根据检查结果在右侧进行智能转换：

```kotlin
// 在 `||` 的右侧，x 会自动转换为 String
if (x !is String || x.length == 0) return

// 在 `&&` 的右侧，x 会自动转换为 String
if (x is String && x.length > 0) {
    print(x.length) // x 会自动转换为 String
}
```

使用逻辑与运算符（`&&`）组合同一对象的多个类型检查时，编译器可以将对象智能转换为同时满足所有检查条件的类型。详见[交集类型](#intersection-types)。

使用 `||` 运算符组合同一对象的多个类型检查时，编译器会将对象智能转换为这些类型最近的共同超类型：

```kotlin
interface Status {
    fun signal() {}
}

interface Ok : Status
interface Postponed : Status
interface Declined : Status

fun signalCheck(signalStatus: Any) {
    if (signalStatus is Postponed || signalStatus is Declined) {
        // signalStatus 被智能转换为共同超类型 Status
        signalStatus.signal()
    }
}
```

> 共同超类型是对**联合类型**的一种近似表示。
> Kotlin [目前不支持](https://youtrack.jetbrains.com/issue/KT-13108/Denotable-union-and-intersection-types)联合类型。
>
{style="note"}

### 交集类型 {id=intersection-types}

当编译器根据 `&&` 组合的多项检查对对象进行智能转换时，会推断出一个[*交集类型*](https://kotlinlang.org/spec/type-system.html#intersection-types)。这种内部类型同时满足所有检查条件：

```kotlin
interface Bird {
    fun fly()
}

interface Fish {
    fun swim()
}

fun describe(animal: Any) {
    // Infers the Bird and Fish types
    if (animal is Bird && animal is Fish) {
        // Accesses fly() and swim() without additional checks or casts
        animal.fly()
        animal.swim()
    }
}
```

交集类型属于不可直接表示的类型。它们只存在于编译器的内部类型系统中，用于在类型检查期间保留类型信息。你无法直接在 Kotlin 代码中写出这类类型，但可能在编译器错误消息和 IDE 提示中看到它们，通常显示为 `A & B`。
唯一的例外是用于声明[绝对非空类型](generics.md#definitely-non-nullable-types)的 `T & Any`。这种语法专门用于将类型参数与 `Any` 组合。

```kotlin
fun  <T> T.assertNotNull(): T & Any = this ?: throw IllegalStateException("null value")
```

### 内联函数 {id=inline-functions}

如果传给[内联函数](inline-functions.md)的 Lambda 表达式捕获了变量，编译器可以对这些变量进行智能转换。

编译器将内联函数视为具有隐式的 [`callsInPlace`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.contracts/-contract-builder/calls-in-place.html) 契约。这意味着内联的 Lambda 表达式会在调用该函数期间执行，因此编译器知道，Lambda 表达式捕获的变量引用不会通过它逃逸到调用范围之外。

编译器会结合这一信息和其他分析结果，判断能否安全地对捕获的变量进行智能转换。例如：

```kotlin
interface Processor {
    fun process()
}

inline fun inlineAction(f: () -> Unit) = f()

fun nextProcessor(): Processor? = null

fun runProcessor(): Processor? {
    var processor: Processor? = null
    inlineAction {
        // 编译器知道 processor 是一个局部变量，并且 inlineAction()
        // 是一个内联函数，因此对 processor 的引用不能泄漏。
        // 因此，可以安全地对 processor 进行智能转换。
      
        // 如果 processor 不为 null，编译器就会对它进行智能转换
        if (processor != null) {
            // 编译器知道 processor 不为 null，所以不需要安全调用
            processor.process()
        }

        processor = nextProcessor()
    }

    return processor
}
```

### 异常处理 {id=exception-handling}

智能转换所用的类型信息也会传递到 `catch` 和 `finally` 块。编译器会跟踪对象的类型是否可空，从而提高代码的安全性。例如：

```kotlin
//sampleStart
fun testString() {
    var stringInput: String? = null
    // stringInput 被智能转换为 String 类型
    stringInput = ""
    try {
        // 编译器知道 stringInput 不是 null
        println(stringInput.length)
        // 0

        // 编译器拒绝之前关于 stringInput 的智能转换信息。
        // 现在 stringInput 的类型是 String?。
        stringInput = null

        // 触发异常
        if (2 > 1) throw Exception()
        stringInput = ""
    } catch (exception: Exception) {
        // 编译器知道 stringInput 可能为 null，
        // 所以 stringInput 保持可空类型。
        println(stringInput?.length)
        // null
    }
}
//sampleEnd
fun main() {
    testString()
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-smart-casts-exception-handling"}

### 智能转换的前提条件 {id=smart-cast-prerequisites}

只有当编译器能保证从检查变量到使用变量期间它的值不会改变时，才能进行智能转换。具体条件如下：

<table style="none">
    <tr>
        <td>
            <code>val</code> 局部变量
        </td>
        <td>
            除了<a href='delegated-properties.md'>局部委托属性</a>，都可以进行智能转换。
        </td>
    </tr>
    <tr>
        <td>
            <code>val</code> 属性
        </td>
        <td>
            属性的可见性为 <code>private</code> 或 <code>internal</code>，或者检查与属性声明位于同一<a href="visibility-modifiers.md#modules">模块</a>时，可以进行智能转换。无论哪种情况，<code>open</code> 属性和具有自定义 getter 的属性都不支持智能转换。
        </td>
    </tr>
    <tr>
        <td>
            <code>var</code> 局部变量
        </td>
        <td>
            从检查到使用期间变量的值没有改变，没有会修改该变量的 Lambda 表达式捕获它，且该变量不是局部委托属性时，可以进行智能转换。
        </td>
    </tr>
    <tr>
        <td>
            <code>var</code> 属性
        </td>
        <td>
            不能进行智能转换，因为其他代码随时可能修改属性的值。
        </td>
    </tr>
</table>

## 类型转换运算符 `as` 和 `as?` {id="unsafe-cast-operator"}

Kotlin 提供了两个类型转换运算符，分别是 `as` 和 `as?`。二者在转换失败时的行为不同。

使用 `as` 运算符进行转换时，如果类型不匹配，运行时会抛出 `ClassCastException`，因此它也称为**不安全转换运算符**。
可以使用 `as` 将值转换为非空类型：

```kotlin
fun main() {
    val rawInput: Any = "user-1234"

    // Casts to String successfully
    val userId = rawInput as String
    println("Logging in user with ID: $userId")
    // Logging in user with ID: user-1234

    // Triggers ClassCastException
    val wrongCast = rawInput as Int
    println("wrongCast contains: $wrongCast")
    // Exception in thread "main" java.lang.ClassCastException
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-unsafe-cast-operator" validate="false"}

如果改用 `as?` 运算符，转换失败时会返回 `null`，因此它也称为**安全转换运算符**：

```kotlin
fun main() {
    val rawInput: Any = "user-1234"

    // Casts to String successfully
    val userId = rawInput as? String
    println("Logging in user with ID: $userId")
    // Logging in user with ID: user-1234

    // Assigns a null value to wrongCast
    val wrongCast = rawInput as? Int
    println("wrongCast contains: $wrongCast")
    // wrongCast contains: null
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-safe-cast-operator"}

转换可空类型的值时，可以使用 `as?` 运算符，避免在转换失败时抛出 `ClassCastException`。

你也可以将 `as` 的目标类型指定为可空类型。这样，转换结果可以为 `null`，但如果类型不匹配，仍会抛出 `ClassCastException`。因此，使用 `as?` 更安全：

```kotlin
fun main() {
    val config: Map<String, Any?> = mapOf(
        "username" to "kodee",
        "alias" to null,
        "loginAttempts" to 3
    )

    // Unsafely casts to a nullable String
    val username: String? = config["username"] as String?
    println("Username: $username")
    // Username: kodee

    // Unsafely casts a null value to a nullable String
    val alias: String? = config["alias"] as String?
    println("Alias: $alias")
    // Alias: null

    // Fails to cast to nullable String and throws ClassCastException
    // val unsafeAttempts: String? = config["loginAttempts"] as String?
    // println("Login attempts (unsafe): $unsafeAttempts")
    // Exception in thread "main" java.lang.ClassCastException

    // Fails to cast to nullable String and returns null
    val safeAttempts: String? = config["loginAttempts"] as? String
    println("Login attempts (safe): $safeAttempts")
    // Login attempts (safe): null
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-cast-nullable-types"}

### 向上转换和向下转换 {id=up-and-downcasting}

在 Kotlin 中，可以将对象转换为其超类型或子类型。

将对象转换为其超类的实例称为**向上转换**。向上转换不需要特殊语法或类型转换运算符。例如：

```kotlin
interface Animal {
    fun makeSound()
}

class Dog : Animal {
    // Implements behavior for makeSound()
    override fun makeSound() {
        println("Dog says woof!")
    }
}

fun printAnimalInfo(animal: Animal) {
    animal.makeSound()
}

fun main() {
    val dog = Dog()
    // Upcasts Dog instance to Animal
    printAnimalInfo(dog)  
    // Dog says woof!
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-upcast"}

在这个例子中，将 `Dog` 实例传给 `printAnimalInfo()` 函数时，编译器会将它向上转换为形参要求的 `Animal` 类型。由于实际对象仍是 `Dog` 实例，运行时会通过动态分派调用 `Dog` 类的 `makeSound()` 函数，打印出 `"Dog says woof!"`。

在依赖抽象类型来定义行为的 Kotlin API 中，经常可以看到显式向上转换。Jetpack Compose 等界面工具包也常用这种方式，先将所有界面元素视为某个超类型的实例，之后再针对具体子类执行操作：

```kotlin
    val textView = TextView(this)
    textView.text = "Hello, View!"

    // Upcasts from TextView to View
    val view: View = textView  

    // Use View functions
    view.setPadding(20, 20, 20, 20)
    // Activity expects a View type
    setContentView(view)
```

将对象转换为某个子类的实例称为**向下转换**。由于向下转换可能不安全，需要显式使用类型转换运算符。建议使用安全转换运算符 `as?`，这样转换失败时就会返回 `null`，避免抛出异常：

```kotlin
interface Animal {
    fun makeSound()
}

class Dog : Animal {
    override fun makeSound() {
        println("Dog says woof!")
    }

    fun bark() {
        println("BARK!")
    }
}

fun main() {
    // Creates animal as a Dog instance with Animal
    // type
    val animal: Animal = Dog()
    
    // Safely downcasts animal to Dog type
    val dog: Dog? = animal as? Dog

    // Uses a safe call to call bark() if dog isn't null
    dog?.bark()
    // "BARK!"
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.0" id="kotlin-downcast"}

在这个例子中，`animal` 的声明类型为 `Animal`，实际存储的是一个 `Dog` 实例。代码先将 `animal` 安全转换为 `Dog` 类型，再通过[安全调用](null-safety.md#safe-call-operator)运算符（`?.`）调用 `bark()` 函数。

反序列化时，如果要将基类对象转换为具体子类型的实例，就会用到向下转换。调用 Java 库时也常见这种情况。有些库以超类型返回对象，你可能需要在 Kotlin 中对这些对象进行向下转换。