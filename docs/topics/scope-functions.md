[//]: # (title: 作用域函数)

Kotlin 标准库提供了一组专门用于在对象的上下文中执行代码块的函数。调用这些函数并传入 [Lambda 表达式](lambdas.md)时，就会形成一个临时作用域。在这个作用域中，无需写出对象的名称就能访问它。这类函数称为_作用域函数_。
作用域函数共有五个：[`let`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/let.html)、[`run`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/run.html)、[`with`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/with.html)、[`apply`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/apply.html) 和 [`also`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/also.html)。

这些函数的基本用途相同，都是围绕一个对象执行一段代码。区别在于代码块内如何引用该对象，以及整个表达式返回什么。

下面是作用域函数的典型用法：

```kotlin
data class Person(var name: String, var age: Int, var city: String) {
    fun moveTo(newCity: String) { city = newCity }
    fun incrementAge() { age++ }
}

fun main() {
//sampleStart
    Person("Alice", 20, "Amsterdam").let {
        println(it)
        it.moveTo("London")
        it.incrementAge()
        println(it)
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

如果不用 `let` 实现相同的逻辑，就需要引入一个新变量，并在每次使用它时重复写出变量名。

```kotlin
data class Person(var name: String, var age: Int, var city: String) {
    fun moveTo(newCity: String) { city = newCity }
    fun incrementAge() { age++ }
}

fun main() {
//sampleStart
    val alice = Person("Alice", 20, "Amsterdam")
    println(alice)
    alice.moveTo("London")
    alice.incrementAge()
    println(alice)
//sampleEnd
}
```
{kotlin-runnable="true"}

作用域函数没有引入新的语言能力，但能让代码更简洁、更易读。

作用域函数彼此相似，选择时难免犹豫。主要考虑你想表达的意图，以及项目中已有的使用习惯。下文介绍各个函数的区别和惯用写法。

## 选择作用域函数 {id=function-selection}

下表汇总了各个作用域函数的主要区别，方便你按需选择。

| 函数 | 引用对象的方式 | 返回值 | 是否为扩展函数 |
|---------------------------------------------------------------------------|------------------|----------------|----------------------------------------------|
| [`let`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/let.html) | `it` | Lambda 的结果 | 是 |
| [`run`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/run.html) | `this` | Lambda 的结果 | 是 |
| [`run`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/run.html) | 无 | Lambda 的结果 | 否，调用时无需上下文对象 |
| [`with`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/with.html) | `this` | Lambda 的结果 | 否，以上下文对象作为实参 |
| [`apply`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/apply.html) | `this` | 上下文对象 | 是 |
| [`also`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/also.html) | `it` | 上下文对象 | 是 |

下文会逐一介绍这些函数。

你可以根据用途初步选择：

* 仅当对象非空时执行 Lambda 表达式：配合安全调用使用 `let`。
* 在局部作用域内用一个变量引用表达式的结果：`let`。
* 配置对象：`apply`。
* 配置对象并计算结果：`run`。
* 在需要表达式的位置执行多条语句：非扩展形式的 `run`。
* 执行附加操作：`also`。
* 集中调用同一对象的多个函数：`with`。

不同作用域函数的适用场景有所重叠，可以根据项目或团队的具体约定进行选择。

作用域函数能让代码更简洁，但过度使用会降低可读性，也容易出错。建议避免嵌套使用作用域函数，链式调用时也要谨慎，否则很容易混淆当前的上下文对象以及 `this` 或 `it` 所指的值。

## 作用域函数的区别 {id=distinctions}

要区分这些用法相似的函数，主要看两点：
* 如何引用上下文对象。
* 返回什么值。

### 上下文对象：this 还是 it {id=context-object-this-or-it}

在传给作用域函数的 Lambda 表达式中，可以用简短的引用代替上下文对象的实际名称。上下文对象可以作为 Lambda 的[接收者](lambdas.md#function-literals-with-receiver)（`this`），也可以作为传给 Lambda 的实参（`it`）。两种方式都能完成相同的操作，下面分别介绍各自的优缺点和适用场景。

```kotlin
fun main() {
    val str = "Hello"
    // this
    str.run {
        println("The string's length: $length")
        //println("The string's length: ${this.length}") // does the same
    }

    // it
    str.let {
        println("The string's length is ${it.length}")
    }
}
```
{kotlin-runnable="true"}

#### this

`run`、`with` 和 `apply` 将上下文对象作为 Lambda 的[接收者](lambdas.md#function-literals-with-receiver)，通过 `this` 关键字引用。因此，在 Lambda 中访问对象的方式与在普通成员函数中相同。

访问接收者的成员时，大多可以省略 `this`，让代码更简短。不过，省略 `this` 后，有时很难区分哪些是接收者的成员，哪些是外部的对象或函数。因此，如果 Lambda 主要操作对象的成员，例如调用其函数或为其属性赋值，建议将上下文对象作为接收者（`this`）。

```kotlin
data class Person(var name: String, var age: Int = 0, var city: String = "")

fun main() {
//sampleStart
    val adam = Person("Adam").apply { 
        age = 20                       // same as this.age = 20
        city = "London"
    }
    println(adam)
//sampleEnd
}
```
{kotlin-runnable="true"}

#### it

`let` 和 `also` 将上下文对象作为[实参](lambdas.md#lambda-expression-syntax)传给 Lambda 表达式。没有显式指定参数名时，可以通过默认的隐式参数名 `it` 访问该对象。`it` 比 `this` 简短，使用它的表达式通常也更易读。

但在调用对象的函数或访问属性时，不能像省略 `this` 一样省略 `it`。因此，如果主要把上下文对象作为实参传给其他函数，或代码块涉及多个变量，使用 `it` 往往更合适。

```kotlin
import kotlin.random.Random

fun writeToLog(message: String) {
    println("INFO: $message")
}

fun main() {
//sampleStart
    fun getRandomInt(): Int {
        return Random.nextInt(100).also {
            writeToLog("getRandomInt() generated value $it")
        }
    }
    
    val i = getRandomInt()
    println(i)
//sampleEnd
}
```
{kotlin-runnable="true"}

下例显式指定 Lambda 参数名 `value`，用它引用上下文对象。

```kotlin
import kotlin.random.Random

fun writeToLog(message: String) {
    println("INFO: $message")
}

fun main() {
//sampleStart
    fun getRandomInt(): Int {
        return Random.nextInt(100).also { value ->
            writeToLog("getRandomInt() generated value $value")
        }
    }
    
    val i = getRandomInt()
    println(i)
//sampleEnd
}
```
{kotlin-runnable="true"}

### 返回值 {id=return-value}

根据返回值，作用域函数分为两类：
* `apply` 和 `also` 返回上下文对象。
* `let`、`run` 和 `with` 返回 Lambda 表达式的结果。

先考虑后续代码需要什么返回值，就更容易选出合适的作用域函数。

#### 上下文对象 {id=context-object}

`apply` 和 `also` 返回上下文对象本身，因此可以在调用链中插入一些附加操作，随后继续对同一个对象进行链式调用。

```kotlin
fun main() {
//sampleStart
    val numberList = mutableListOf<Double>()
    numberList.also { println("Populating the list") }
        .apply {
            add(2.71)
            add(3.14)
            add(1.0)
        }
        .also { println("Sorting the list") }
        .sort()
//sampleEnd
    println(numberList)
}
```
{kotlin-runnable="true"}

如果函数需要返回上下文对象，也可以在 `return` 语句中直接调用这两个函数。

```kotlin
import kotlin.random.Random

fun writeToLog(message: String) {
    println("INFO: $message")
}

fun main() {
//sampleStart
    fun getRandomInt(): Int {
        return Random.nextInt(100).also {
            writeToLog("getRandomInt() generated value $it")
        }
    }
    
    val i = getRandomInt()
//sampleEnd
}
```
{kotlin-runnable="true"}

#### Lambda 表达式的结果 {id=lambda-result}

`let`、`run` 和 `with` 返回 Lambda 表达式的结果。因此，可以将结果赋给变量，也可以对结果继续进行链式调用。

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three")
    val countEndsWithE = numbers.run { 
        add("four")
        add("five")
        count { it.endsWith("e") }
    }
    println("There are $countEndsWithE elements that end with e.")
//sampleEnd
}
```
{kotlin-runnable="true"}

还可以忽略返回值，只用作用域函数为局部变量创建一个临时作用域。

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three")
    with(numbers) {
        val firstItem = first()
        val lastItem = last()        
        println("First item: $firstItem, last item: $lastItem")
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

## 各个作用域函数的用法 {id=functions}

下面逐一介绍各个作用域函数及其推荐用法。很多情况下，这些函数经过适当改写可以相互替换，因此示例主要展示惯用写法。

### let

- **上下文对象**作为 Lambda 的实参（`it`）。
- **返回值**为 Lambda 表达式的结果。

使用 [`let`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/let.html) 可以对调用链的结果执行一个或多个函数。例如，以下代码会打印对集合执行两项操作后得到的结果：

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "four", "five")
    val resultList = numbers.map { it.length }.filter { it > 3 }
    println(resultList)    
//sampleEnd
}
```
{kotlin-runnable="true"}

使用 `let` 改写上例，就不必将列表操作的结果赋给变量：

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "four", "five")
    numbers.map { it.length }.filter { it > 3 }.let { 
        println(it)
        // and more function calls if needed
    } 
//sampleEnd
}
```
{kotlin-runnable="true"}

如果传给 `let` 的代码块只包含一次函数调用，且只传入 `it`，就可以用函数引用（`::`）替代 Lambda 表达式：

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three", "four", "five")
    numbers.map { it.length }.filter { it > 3 }.let(::println)
//sampleEnd
}
```
{kotlin-runnable="true"}

`let` 常用于只对非空值执行某段代码。要处理可空对象，可以通过[安全调用运算符 `?.`](null-safety.md#safe-call-operator) 调用 `let`，并在 Lambda 中写入要执行的操作。

```kotlin
fun processNonNullString(str: String) {}

fun main() {
//sampleStart
    val str: String? = "Hello"   
    //processNonNullString(str)       // compilation error: str can be null
    val length = str?.let { 
        println("let() called on $it")        
        processNonNullString(it)      // OK: 'it' is not null inside '?.let { }'
        it.length
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

也可以用 `let` 引入作用域有限的局部变量，让代码更易读。要为上下文对象起一个更有意义的名字，只需显式指定 Lambda 的参数名，替代默认的 `it`。

```kotlin
fun main() {
//sampleStart
    val numbers = listOf("one", "two", "three", "four")
    val modifiedFirstItem = numbers.first().let { firstItem ->
        println("The first item of the list is '$firstItem'")
        if (firstItem.length >= 5) firstItem else "!" + firstItem + "!"
    }.uppercase()
    println("First item after modifications: '$modifiedFirstItem'")
//sampleEnd
}
```
{kotlin-runnable="true"}

### with

- **上下文对象**作为 Lambda 的接收者（`this`）。
- **返回值**为 Lambda 表达式的结果。

[`with`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/with.html) 是普通函数。调用时需要把上下文对象作为实参传入，进入 Lambda 后则通过接收者（`this`）访问该对象。

如果只需调用上下文对象的函数，无需使用返回结果，建议使用 `with`。可以把 `with` 理解为“对这个对象执行以下操作”。

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three")
    with(numbers) {
        println("'with' is called with argument $this")
        println("It contains $size elements")
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

还可以用 `with` 引入一个辅助对象，利用它的属性或函数计算某个值。

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three")
    val firstAndLast = with(numbers) {
        "The first element is ${first()}," +
        " the last element is ${last()}"
    }
    println(firstAndLast)
//sampleEnd
}
```
{kotlin-runnable="true"}

### run

- **上下文对象**作为 Lambda 的接收者（`this`）。
- **返回值**为 Lambda 表达式的结果。

[`run`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/run.html) 的作用与 `with` 相同，但它采用扩展函数的形式，因此可以像 `let` 一样通过点号在上下文对象上调用。

当 Lambda 既要初始化对象又要计算返回值时，`run` 很有用。

```kotlin
class MultiportService(var url: String, var port: Int) {
    fun prepareRequest(): String = "Default request"
    fun query(request: String): String = "Result for query '$request'"
}

fun main() {
//sampleStart
    val service = MultiportService("https://example.kotlinlang.org", 80)

    val result = service.run {
        port = 8080
        query(prepareRequest() + " to port $port")
    }
    
    // the same code written with let() function:
    val letResult = service.let {
        it.port = 8080
        it.query(it.prepareRequest() + " to port ${it.port}")
    }
//sampleEnd
    println(result)
    println(letResult)
}
```
{kotlin-runnable="true"}

`run` 还有一种非扩展形式。这种形式没有上下文对象，仍然返回 Lambda 的结果，适合在需要表达式的位置执行包含多条语句的代码块。可以把它理解为“运行这段代码并计算结果”。

```kotlin
fun main() {
//sampleStart
    val hexNumberRegex = run {
        val digits = "0-9"
        val hexDigits = "A-Fa-f"
        val sign = "+-"
        
        Regex("[$sign]?[$digits$hexDigits]+")
    }
    
    for (match in hexNumberRegex.findAll("+123 -FFFF !%*& 88 XYZ")) {
        println(match.value)
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

### apply

- **上下文对象**作为 Lambda 的接收者（`this`）。
- **返回值**为上下文对象本身。

[`apply`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/apply.html) 返回上下文对象本身，适用于主要操作接收者成员、无需另外返回结果的代码块。它最常用于配置对象，可以理解为“对这个对象执行以下赋值操作”。

```kotlin
data class Person(var name: String, var age: Int = 0, var city: String = "")

fun main() {
//sampleStart
    val adam = Person("Adam").apply {
        age = 32
        city = "London"        
    }
    println(adam)
//sampleEnd
}
```
{kotlin-runnable="true"}

还可以在多段链式调用中穿插使用 `apply`，完成更复杂的处理。

### also

- **上下文对象**作为 Lambda 的实参（`it`）。
- **返回值**为上下文对象本身。

[`also`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/also.html) 适用于需要将上下文对象作为实参传入的操作。如果主要使用对象本身的引用，很少访问其属性或函数，或者希望避免遮蔽外层作用域中的 `this`，就可以选择 `also`。

阅读代码时，可以把 `also` 理解为“顺便用这个对象执行以下操作”。

```kotlin
fun main() {
//sampleStart
    val numbers = mutableListOf("one", "two", "three")
    numbers
        .also { println("The list elements before adding new one: $it") }
        .add("four")
//sampleEnd
}
```
{kotlin-runnable="true"}

## takeIf 和 takeUnless {id=takeif-and-takeunless}

除了作用域函数，标准库还提供了 [`takeIf`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/take-if.html) 和 [`takeUnless`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/take-unless.html)，方便你在调用链中检查对象的状态。

调用 `takeIf` 并传入一个谓词时，如果对象满足该谓词，就返回对象本身，否则返回 `null`。因此，`takeIf` 相当于对单个对象进行过滤。

`takeUnless` 的逻辑与 `takeIf` 相反。对象满足谓词时返回 `null`，否则返回对象本身。

使用 `takeIf` 或 `takeUnless` 时，Lambda 表达式通过参数 `it` 访问对象。

```kotlin
import kotlin.random.*

fun main() {
//sampleStart
    val number = Random.nextInt(100)

    val evenOrNull = number.takeIf { it % 2 == 0 }
    val oddOrNull = number.takeUnless { it % 2 == 0 }
    println("even: $evenOrNull, odd: $oddOrNull")
//sampleEnd
}
```
{kotlin-runnable="true"}

> `takeIf` 和 `takeUnless` 的返回值可空，因此继续链式调用其他函数之前，记得检查空值或使用安全调用（`?.`）。
>
{style="tip"}

```kotlin
fun main() {
//sampleStart
    val str = "Hello"
    val caps = str.takeIf { it.isNotEmpty() }?.uppercase()
   //val caps = str.takeIf { it.isNotEmpty() }.uppercase() //compilation error
    println(caps)
//sampleEnd
}
```
{kotlin-runnable="true"}

`takeIf` 和 `takeUnless` 特别适合与作用域函数配合使用。例如，将它们与 `let` 串联起来，就可以只对符合筛选条件的对象执行代码块。先对对象调用 `takeIf`，再通过安全调用（`?.`）调用 `let`。如果对象不满足谓词，`takeIf` 就会返回 `null`，因此不会调用 `let`。

```kotlin
fun main() {
//sampleStart
    fun displaySubstringPosition(input: String, sub: String) {
        input.indexOf(sub).takeIf { it >= 0 }?.let {
            println("The substring $sub is found in $input.")
            println("Its start position is $it.")
        }
    }

    displaySubstringPosition("010000011", "11")
    displaySubstringPosition("010000011", "12")
//sampleEnd
}
```
{kotlin-runnable="true"}

作为对照，下面展示不使用 `takeIf` 和作用域函数时，如何实现同一函数：

```kotlin
fun main() {
//sampleStart
    fun displaySubstringPosition(input: String, sub: String) {
        val index = input.indexOf(sub)
        if (index >= 0) {
            println("The substring $sub is found in $input.")
            println("Its start position is $index.")
        }
    }

    displaySubstringPosition("010000011", "11")
    displaySubstringPosition("010000011", "12")
//sampleEnd
}
```
{kotlin-runnable="true"}
