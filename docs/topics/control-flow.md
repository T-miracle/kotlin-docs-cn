[//]: # (title: 条件和循环)

Kotlin 提供了灵活的控制流语法。通过 `if`、`when` 和循环，你可以清晰地表达程序中的条件判断和执行逻辑。

## `if` 表达式 {id=if-expression}

使用 `if` 时，将要检查的条件写在圆括号 `()` 中，将条件成立时要执行的代码写在花括号 `{}` 中。可以用 `else` 和 `else if` 添加其他分支和条件。

你也可以将 `if` 用作表达式，把它的返回值直接赋给变量。这时必须提供 `else` 分支。`if` 表达式的作用相当于其他语言中的三元运算符（`condition ? then : else`）。

例如：

```kotlin
fun main() {
    val heightAlice = 160
    val heightBob = 175

    //sampleStart
    var taller = heightAlice
    if (heightAlice < heightBob) taller = heightBob

    // Uses an else branch
    if (heightAlice > heightBob) {
        taller = heightAlice
    } else {
        taller = heightBob
    }

    // Uses if as an expression
    taller = if (heightAlice > heightBob) heightAlice else heightBob

    // Uses else if as an expression:
    val heightLimit = 150
    val heightOrLimit = if (heightLimit > heightAlice) heightLimit else if (heightAlice > heightBob) heightAlice else heightBob

    println("Taller height is $taller")
    // Taller height is 175
    println("Height or limit is $heightOrLimit")
    // Height or limit is 175
    //sampleEnd
}
```
{kotlin-runnable="true" id="if-else-if-kotlin"}

`if` 表达式的每个分支都可以是一个代码块，块中最后一个表达式的值就是该分支的结果：

```kotlin
fun main() {
    //sampleStart
    val heightAlice = 160
    val heightBob = 175

    val taller = if (heightAlice > heightBob) {
        print("Choose Alice\n")
        heightAlice
    } else {
        print("Choose Bob\n")
        heightBob
    }

    println("Taller height is $taller")
    //sampleEnd
}
```
{kotlin-runnable="true" id="if-else-blocks-kotlin"}

## `when` 表达式和语句 {id=when-expressions-and-statements}

`when` 可以根据多个可能的值或条件选择要执行的代码，类似于 Java、C 等语言中的 `switch` 语句。`when` 先对传入的表达式求值，再将结果依次与各个分支的条件进行匹配，直到找到第一个匹配的分支。例如：

```kotlin
fun main() {
    //sampleStart
    val userRole = "Editor"
    when (userRole) {
        "Viewer" -> print("User has read-only access")
        "Editor" -> print("User can edit content")
        else -> print("User role is not recognized")
    }
    // User can edit content
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-conditions-when-statement"}

`when` 可以用作**表达式**或**语句**。用作表达式时，`when` 会返回一个值，供后续代码使用。用作语句时，`when` 只执行相应的操作，无需返回结果：

<table>
   <tr>
       <td>表达式</td>
       <td>语句</td>
   </tr>
   <tr>
<td>

```kotlin
// 返回一个字符串并将其赋值给 text 变量
val text = when (x) {
    1 -> "x == 1"
    2 -> "x == 2"
    else -> "x is neither 1 nor 2"
}
```

</td>
<td>

```kotlin
// Returns no result but triggers a 
// print statement
when (x) {
    1 -> print("x == 1")
    2 -> print("x == 2")
    else -> print("x is neither 1 nor 2")
}
```

</td>
</tr>
</table>

此外，`when` 可以带有主体（即要检查的值），也可以不带主体。两种写法都会按顺序匹配分支。指定主体通常能让读者一眼看出正在检查什么，使代码更易读、更易维护。

<table>
   <tr>
       <td>带主体 <code>x</code></td>
       <td>不带主体</td>
   </tr>
   <tr>
<td>

```kotlin
when(x) { ... }
```

</td>
<td>

```kotlin
when { ... }
```

</td>
</tr>
</table>

各分支是否需要覆盖所有可能的情况，取决于 `when` 的用法。覆盖所有可能的情况称为 _穷尽_。

### 语句 {id=statements}

将 `when` 用作语句时，通常不需要穷尽所有情况。在下面的例子中，有些情况没有对应的分支，因此这次执行时没有任何分支匹配，但也不会报错：

```kotlin
fun main() {
    //sampleStart
    val deliveryStatus = "OutForDelivery"
    when (deliveryStatus) {
        // 并未覆盖所有情况
        "Pending" -> print("Your order is being prepared")
        "Shipped" -> print("Your order is on the way")
    }
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-when-statement"}

与 `if` 一样，每个分支都可以是一个代码块，其值取自块中的最后一个表达式。

### 表达式 {id=expressions}

将 `when` 用作表达式时，**必须**穷尽所有情况，否则编译器会报错。第一个匹配的分支的值就是整个表达式的值。

如果 `when` 表达式有主体，可以用 `else` 分支覆盖剩余情况，也可以逐一列出所有情况。例如，当主体的类型为 `Boolean`、[`enum` 类](enum-classes.md)、[`sealed` 类](sealed-classes.md)或它们的可空类型时，可以省略 `else` 分支并穷尽所有情况：

```kotlin
import kotlin.random.Random
//sampleStart
enum class Bit {
    ZERO, ONE
}

fun getRandomBit(): Bit {
    return if (Random.nextBoolean()) Bit.ONE else Bit.ZERO
}

fun main() {
    val numericValue = when (getRandomBit()) {
        // 不需要 else 分支，因为所有情况都已覆盖
        Bit.ZERO -> 0
        Bit.ONE -> 1
    }

    println("Random bit as number: $numericValue")
    // Random bit as number: 0
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-when-expression-subject"}

> 要简化 `when` 表达式、减少重复代码，可以尝试上下文敏感解析（目前处于预览阶段）。如果预期类型已知，那么在 `when` 表达式中使用枚举项或密封类成员时，就可以省略类型名。
>
> 详情请参阅[上下文敏感解析预览](whatsnew22.md#preview-of-context-sensitive-resolution)或相关的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/improved-resolution-expected-type/proposals/context-sensitive-resolution.md)。
>
{style="tip"}

如果 `when` 表达式**没有主体**，则**必须**包含 `else` 分支，否则编译器会报错。其他分支的条件都不成立时，就会执行 `else` 分支：

```kotlin
fun main() {
    //sampleStart
    val localFileSize = 1200
    val remoteFileSize = 1200

    val message = when {
        localFileSize > remoteFileSize -> "Local file is larger than remote file"
        localFileSize < remoteFileSize -> "Local file is smaller than remote file"
        else -> "Local and remote files are the same size"
    }

    println(message)
    // Local and remote files are the same size
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-when-no-subject"}

### `when` 的其他用法 {id=other-ways-to-use-when}

`when` 表达式和语句还可以用来简化代码、处理多个条件和检查类型。

用逗号分隔多个条件，将它们合并到同一个分支中：

```kotlin
fun main() {
    val ticketPriority = "High"
    //sampleStart
    when (ticketPriority) {
        "Low", "Medium" -> print("Standard response time")
        else -> print("High-priority handling")
    }
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-when-multiple-cases"}

将求值结果为 `true` 或 `false` 的表达式用作分支条件：

```kotlin
fun main() {
    val storedPin = "1234"
    val enteredPin = 1234
  
    //sampleStart
    when (enteredPin) {
        // Expression
        storedPin.toInt() -> print("PIN is correct")
        else -> print("Incorrect PIN")
    }
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-when-branch-expression"}

用 `in` 或 `!in` 关键字检查某个值是否属于某个[区间](ranges.md)或集合：

```kotlin
fun main() {
    val x = 7
    val validNumbers = setOf(15, 16, 17)

    //sampleStart
    when (x) {
        in 1..10 -> print("x is in the range")
        in validNumbers -> print("x is valid")
        !in 10..20 -> print("x is outside the range")
        else -> print("none of the above")
    }
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-when-ranges"}

用 `is` 或 `!is` 关键字检查值的类型。借助[智能转换](typecasts.md#smart-casts)，你可以直接访问相应类型的成员函数和属性：

```kotlin
fun hasPrefix(input: Any): Boolean = when (input) {
    is String -> input.startsWith("ID-")
    else -> false
}

fun main() {
    val testInput = "ID-98345"
    println(hasPrefix(testInput))
    // true
}
```
{kotlin-runnable="true" id="kotlin-when-type-checks"}

你还可以用 `when` 替代一连串的 `if` 和 `else if`。如果不指定主体，各分支的条件就是布尔表达式。`when` 会执行第一个条件为 `true` 的分支：

```kotlin
fun Int.isOdd() = this % 2 != 0
fun Int.isEven() = this % 2 == 0

fun main() {
    //sampleStart
    val x = 5
    val y = 8

    when {
        x.isOdd() -> print("x is odd")
        y.isEven() -> print("y is even")
        else -> print("x+y is odd")
    }
    // x is odd
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-when-replace-if"}

最后，你还可以使用以下语法将主体保存到变量中：

```kotlin
fun main() {
    val message = when (val input = "yes") {
        "yes" -> "You said yes"
        "no" -> "You said no"
        else -> "Unrecognized input: $input"
    }

    println(message)
    // You said yes
}
```
{kotlin-runnable="true" id="kotlin-when-capture-subject"}

这样声明的变量只能在当前 `when` 表达式或语句内使用。

### 守卫条件 {id="guard-conditions-in-when-expressions"}

对于带主体的 `when` 表达式或语句，可以使用守卫条件为分支添加额外的判断，让复杂的控制流更清晰、简洁。

将守卫条件写在同一分支的主条件之后，两者用 `if` 分隔：

```kotlin
sealed interface Animal {
    data class Cat(val mouseHunter: Boolean) : Animal
    data class Dog(val breed: String) : Animal
}

fun feedDog() = println("Feeding a dog")
fun feedCat() = println("Feeding a cat")

//sampleStart
fun feedAnimal(animal: Animal) {
    when (animal) {
        // Branch with only primary condition
        // Calls feedDog() when animal is Dog
        is Animal.Dog -> feedDog()
        // Branch with both primary and guard conditions
        // Calls feedCat() when animal is Cat and not mouseHunter
        is Animal.Cat if !animal.mouseHunter -> feedCat()
        // 如果上述条件都不匹配，则打印 "Unknown animal"
        else -> println("Unknown animal")
    }
}

fun main() {
    val animals = listOf(
        Animal.Dog("Beagle"),
        Animal.Cat(mouseHunter = false),
        Animal.Cat(mouseHunter = true)
    )

    animals.forEach { feedAnimal(it) }
    // Feeding a dog
    // Feeding a cat
    // Unknown animal
}
//sampleEnd
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.2" id="kotlin-when-guard-conditions"}

如果一个分支中有多个用逗号分隔的条件，就不能再使用守卫条件。例如：

```kotlin
0, 1 -> print("x == 0 or x == 1")
```

同一个 `when` 表达式或语句中，有些分支可以带守卫条件，有些则可以不带。对于带守卫条件的分支，只有主条件和守卫条件都为 `true` 时，才会执行该分支的代码。主条件不匹配时，守卫条件不会求值。

如果 `when` 语句无需穷尽所有情况，就可以使用守卫条件并省略 `else` 分支。此时如果没有分支匹配，就不会执行任何分支的代码。

`when` 表达式必须穷尽所有情况。即使使用了守卫条件，只要省略了 `else` 分支，编译器就会检查其他分支是否覆盖了所有可能的情况，以免在运行时出错。

在同一个分支中，可以使用布尔运算符 `&&`（逻辑与）或 `||`（逻辑或）组合多个守卫条件。请用圆括号括起布尔表达式，以[避免混淆](coding-conventions.md#guard-conditions-in-when-expression)：

```kotlin
when (animal) {
    is Animal.Cat if (!animal.mouseHunter && animal.hungry) -> feedCat()
}
```

守卫条件也支持 `else if`：

```kotlin
when (animal) {
    // 检查 `animal` 是否是 `Dog`
    is Animal.Dog -> feedDog()
    // 守卫条件检查 `animal` 是否是 `Cat` 且不是 `mouseHunter`
    is Animal.Cat if !animal.mouseHunter -> feedCat()
    // 如果上述条件都不匹配且 animal.eatsPlants 为 true，调用 giveLettuce()
    else if animal.eatsPlants -> giveLettuce()
    // 如果上述条件都不匹配，打印 "Unknown animal"
    else -> println("Unknown animal")
}
```

### JVM 上的字节码生成 {id=bytecode-generation-on-the-jvm}

将 Kotlin 代码编译为面向 JVM 21 或更高版本的字节码时，编译器会为符合条件的 `when` 表达式生成 [`invokedynamic`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/invoke/package-summary.html) 指令。这样生成的字节码更紧凑，类似于 Java 的 `switch` 语句生成的字节码。

同时满足以下所有条件时，编译器会将 `invokedynamic` 与 [`SwitchBootstraps.typeSwitch()`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/runtime/SwitchBootstraps.html) 方法结合使用：

* 除 `else` 外，所有条件都是 `is` 检查或 `null` 检查。
* `when` 表达式不包含[守卫条件（`if`）](#guard-conditions-in-when-expressions)。
* 条件中不包含无法直接进行类型检查的类型，例如 Kotlin 可变集合（`MutableList`）或函数类型（`kotlin.Function1`、`kotlin.Function2` 等）。
* 除 `else` 外，`when` 表达式至少还有两个条件。
* 各分支检查的都是同一个 `when` 主体。

例如：

```kotlin
open class Shape

class Circle : Shape()
class Rectangle : Shape()
class Triangle : Shape()

fun countCorners(shape: Shape) = when (shape) {
    is Circle -> 0
    is Rectangle -> 4
    is Triangle -> 3
    else -> -1
}
```

这里的 `when (shape)` 表达式会编译为一条用于按类型选择分支的 `invokedynamic` 指令，从而省去字节码中的多次 `instanceof` 检查。

## `for` 循环 {id=for-loops}

使用 `for` 循环可以遍历[集合](collections-overview.md)、[数组](arrays.md)或[区间](ranges.md)：

```kotlin
for (item in collection) print(item)
```

`for` 循环的循环体可以是用花括号 `{}` 括起来的代码块。

```kotlin
fun main() {
    val shoppingList = listOf("Milk", "Bananas", "Bread")
    //sampleStart
    println("Things to buy:")
    for (item in shoppingList) {
        println("- $item")
    }
    // Things to buy:
    // - Milk
    // - Bananas
    // - Bread
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-for-loop"}

### 区间 {id=ranges}

要遍历一段数值区间，可以用 `..` 或 `..<` 运算符构造[区间表达式](ranges.md)：

```kotlin
fun main() {
//sampleStart
    println("Range with an inclusive upper bound:")
    for (i in 1..6) {
        print(i)
    }
    // Range with an inclusive upper bound:
    // 123456
  
    println("\nRange with an exclusive upper bound:")
    for (i in 1..<6) {
        print(i)
    }
    // Range with an exclusive upper bound:
    // 12345
  
    println("\nReverse order in steps of 2:")
    for (i in 6 downTo 0 step 2) {
        print(i)
    }
    // Reverse order in steps of 2:
    // 6420
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-for-loop-range"}

### 数组 {id=arrays}

要按索引遍历数组或列表，可以使用 `indices` 属性：

```kotlin
fun main() {
    val routineSteps = arrayOf("Wake up", "Brush teeth", "Make coffee")
    //sampleStart
    for (i in routineSteps.indices) {
        println(routineSteps[i])
    }
    // Wake up
    // Brush teeth
    // Make coffee
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-for-loop-array"}

也可以使用标准库中的 [`.withIndex()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/with-index.html) 函数：

```kotlin
fun main() {
    val routineSteps = arrayOf("Wake up", "Brush teeth", "Make coffee")
    //sampleStart
    for ((index, value) in routineSteps.withIndex()) {
        println("The step at $index is \"$value\"")
    }
    // The step at 0 is "Wake up"
    // The step at 1 is "Brush teeth"
    // The step at 2 is "Make coffee"
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-for-loop-array-index"}

### 迭代器 {id=iterators}

`for` 循环可以遍历任何提供[迭代器](iterators.md)的对象。集合默认提供迭代器，而对区间和数组的遍历会被编译为基于索引的循环。

要提供自定义迭代器，可以定义一个名为 `iterator()` 的成员函数或扩展函数，返回一个 `Iterator<T>` 实例。返回的迭代器必须提供 `next()` 函数和返回 `Boolean` 值的 `hasNext()` 函数。

为类提供自定义迭代器，最简单的方法是实现 [`Iterable<T>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-iterable/) 接口并重写 `iterator()` 函数，再在返回的迭代器中重写 `next()` 和 `hasNext()` 函数。例如：

```kotlin
class Booklet(val totalPages: Int) : Iterable<Int> {
    override fun iterator(): Iterator<Int> {
        return object : Iterator<Int> {
            var current = 1
            override fun hasNext() = current <= totalPages
            override fun next() = current++
        }
    }
}

fun main() {
    val booklet = Booklet(3)
    for (page in booklet) {
        println("Reading page $page")
    }
    // Reading page 1
    // Reading page 2
    // Reading page 3
}
```
{kotlin-runnable="true" id="kotlin-for-loop-inherit-iterator"}

> 进一步了解[接口](interfaces.md)和[继承](inheritance.md)。
>
{style="tip"}

你也可以自行定义这些函数。此时需要为它们添加 `operator` 关键字：

```kotlin
//sampleStart
class Booklet(val totalPages: Int) {
    operator fun iterator(): Iterator<Int> {
        return object {
            var current = 1

            operator fun hasNext() = current <= totalPages
            operator fun next() = current++
        }.let {
            object : Iterator<Int> {
                override fun hasNext() = it.hasNext()
                override fun next() = it.next()
            }
        }
    }
}
//sampleEnd

fun main() {
    val booklet = Booklet(3)
    for (page in booklet) {
        println("Reading page $page")
    }
    // Reading page 1
    // Reading page 2
    // Reading page 3
}
```
{kotlin-runnable="true" id="kotlin-for-loop-iterator-from-scratch"}

## `while` 循环 {id=while-loops}

`while` 和 `do-while` 循环都会在条件成立时反复执行循环体。两者的区别在于检查条件的时机：

* `while` 先检查条件。如果条件成立，就执行循环体，然后再次检查条件。
* `do-while` 先执行循环体，再检查条件。如果条件成立，就继续循环。因此无论条件是否成立，`do-while` 的循环体都至少执行一次。

编写 `while` 循环时，将条件写在圆括号 `()` 中，将循环体写在花括号 `{}` 中：

```kotlin
fun main() {
    var carsInGarage = 0
    val maxCapacity = 3
//sampleStart
    while (carsInGarage < maxCapacity) {
        println("Car entered. Cars now in garage: ${++carsInGarage}")
    }
    // Car entered. Cars now in garage: 1
    // Car entered. Cars now in garage: 2
    // Car entered. Cars now in garage: 3

    println("Garage is full!")
    // Garage is full!
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-while-loop"}

编写 `do-while` 循环时，先将循环体写在花括号 `{}` 中，再将条件写在圆括号 `()` 中：

```kotlin
import kotlin.random.Random

fun main() {
    var roll: Int
//sampleStart
    do {
        roll = Random.nextInt(1, 7)
        println("Rolled a $roll")
    } while (roll != 6)
    // Rolled a 2
    // Rolled a 6
    
    println("Got a 6! Game over.")
    // Got a 6! Game over.
//sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-do-while-loop"}

## 循环中的 `break` 和 `continue` {id=break-and-continue-in-loops}

Kotlin 支持在循环中使用 `break` 和 `continue` 跳转表达式。详见[返回和跳转](returns.md)。