[//]: # (title: 函数)

在 Kotlin 中声明函数时：
* 使用 `fun` 关键字。
* 在圆括号 `()` 中指定参数。
* 如果需要，指定[返回类型](#return-types)。

例如：

```kotlin
//sampleStart
// 'double' is the name of the function
// 'x' is a parameter of Int type
// The expected return value is of Int type too
fun double(x: Int): Int {
    return 2 * x
}
//sampleEnd

fun main() {
    println(double(5))
    // 10
}
```
{kotlin-runnable="true" validate="false" id="kotlin-function-double"}

## 函数用法

调用函数时，在函数名后加上圆括号。

```kotlin
val result = double(2)
```

调用[成员函数](classes.md)或[扩展函数](extensions.md#extension-functions)时，使用点号 `.`。

```kotlin
// Creates an instance of the Stream class and calls read()
Stream().read()
```

### 参数

函数形参采用 Pascal 记法 `name: Type` 声明。各形参之间必须用逗号分隔，并且必须显式指定每个形参的类型。

```kotlin
fun powerOf(number: Int, exponent: Int): Int { /*...*/ }
```

向函数传入对象时，传递的是对象引用的副本。这个副本仍指向同一个对象，因此函数可以修改该对象的可变状态。

函数体内的形参是只读的（隐式声明为 `val`），不能重新赋值。

```kotlin
class Counter(var value: Int)

fun reset(counter: Counter) {
    counter.value = 0    // Allowed: modifies the object
    counter = Counter(0) // Error: 'val' cannot be reassigned
}
```

声明函数形参时，可以使用[尾随逗号](coding-conventions.md#trailing-commas)。

```kotlin
fun powerOf(
    number: Int,
    exponent: Int, // 尾随逗号
) { /*...*/ }
```

尾随逗号有助于重构和维护代码。调整形参顺序时，无需考虑哪个形参会排在最后。

> Kotlin 函数可以接收其他函数作为参数，也可以作为实参传给其他函数。
> 详情请参阅[](lambdas.md)。
>
{style="note"}

### 带默认值的参数 {id="parameters-with-default-values"}

为形参指定默认值后，它就成了 _可选参数_。调用函数时，如果没有传入对应的实参，Kotlin 就会使用默认值。

可选参数能减少函数重载的数量。只要为参数设置合理的默认值，就能让调用方省略它，无需为此声明多个版本的函数。

在形参声明后加上 `=` 和默认值即可。

```kotlin
fun read(
    b: ByteArray,
    // The default value of 'off' is 0
    off: Int = 0,
    // The default value of 'len' is calculated
    // as the size of the 'b' array
    len: Int = b.size,
) { /*...*/ }
```

如果**有**默认值的形参排在**没有**默认值的形参之前，要使用前者的默认值，就必须为后者[指定实参名称](#named-arguments)。

```kotlin
fun greeting(
    userId: Int = 0,
    message: String,
) { /*...*/ }

fun main() {
    // Uses 0 as the default value for 'userId'
    greeting(message = "Hello!")

    // Error: No value passed for parameter 'message'
    greeting("Hello!")
}
```
{kotlin-runnable="true" validate="false" id="default-before-ordinary"}

[尾随 Lambda 表达式](lambdas.md#passing-trailing-lambdas)是个例外，因为传入的函数必然对应最后一个形参。

```kotlin
fun main() {
//sampleStart
fun greeting(
    userId: Int = 0,
    message: () -> Unit,
) {
    println(userId)
    message()
}

// Uses the default value for 'userId'
greeting() {
    println("Hello!")
}
// 0
// Hello!
//sampleEnd
}
```
{kotlin-runnable="true" id="default-before-trailing-lambda"}

[重写方法](inheritance.md#overriding-methods)时，始终沿用基类方法的参数默认值。因此，重写带默认参数值的方法时，必须在签名中省略这些默认值。

```kotlin
open class Shape {
    open fun draw(width: Int = 10, height: Int = 5) { /*...*/ }
}

class Rectangle : Shape() {
    // It's not allowed to specify default values here
    // but this function also uses 10 for 'width' and 5 for 'height'
    // by default.
    override fun draw(width: Int, height: Int) { /*...*/ }
}
```

#### 使用非常量表达式作为默认值 {id="non-constant-expressions-as-default-values"}

参数的默认值可以是非常量表达式，例如函数调用的结果，或根据其他参数值计算出的结果。下面的 `len` 参数就是一个例子。

```kotlin
fun read(
    b: ByteArray,
    off: Int = 0,
    len: Int = b.size,
) { /*...*/ }
```

如果某个参数的默认值引用了其他参数，就必须在这些参数之后声明它。在上例中，必须先声明 `b`，再声明 `len`。

通常可以用任意表达式作为参数的默认值。只有在调用函数时**没有**传入对应的实参、需要使用默认值时，才会对该表达式求值。例如，只有在调用下列函数时省略 `print` 参数，它才会打印一行文本。

```kotlin
fun main() {
//sampleStart
    fun read(
        b: Int,
        print: Unit? = println("No argument passed for 'print'")
    ) { println(b) }

    // Prints "No argument passed for 'print'", then "1"
    read(1)
    // Prints only "1"
    read(1, null)
//sampleEnd
}
```
{kotlin-runnable="true" id="non-constant-default"}

如果最后一个形参是函数类型，可以将对应的 [Lambda 表达式](lambdas.md#lambda-expression-syntax)作为具名实参传入，也可以将其写在[圆括号外](lambdas.md#passing-trailing-lambdas)。

```kotlin
fun main() {
    //sampleStart
    fun log(
        level: Int = 0,
        code:  Int = 1,
        action: () -> Unit,
    ) { println (level)
        println (code)
        action() }

    // Passes 1 for 'level' and uses the default value 1 for 'code'
    log(1) { println("Connection established") }

    // Uses both default values, 0 for 'level' and 1 for 'code'
    log(action = { println("Connection established") })

    // Equivalent to the previous call, uses both default values
    log { println("Connection established") }
    //sampleEnd
}
```
{kotlin-runnable="true" id="lambda-outside-parentheses"}

### 具名实参 {id=named-arguments}

调用函数时，可以为一个或多个实参指定名称。当实参较多时，这样做尤其有用，因为这时很难一眼看出各个值对应哪个形参，特别是 `null` 和布尔值。

调用函数时，具名实参可以按任意顺序排列。

以 `reformat()` 函数为例，它有四个带默认值的参数。

```kotlin
fun reformat(
    str: String,
    normalizeCase: Boolean = true,
    upperCaseFirstLetter: Boolean = true,
    divideByCamelHumps: Boolean = false,
    wordSeparator: Char = ' ',
) { /*...*/ }
```

调用这个函数时，可以只为部分实参指定名称。

```kotlin
reformat(
    "String!",
    normalizeCase = false,
    upperCaseFirstLetter = false,
    divideByCamelHumps = true,
    '_'
)
```

可以省略所有带默认值的参数。

```kotlin
reformat("This is a long String!")
```

也可以只省略 _部分_ 带默认值的参数。但从第一个被省略的参数开始，后续传入的实参都必须指定名称。

```kotlin
reformat(
    "This is a short String!",
    upperCaseFirstLetter = false,
    wordSeparator = '_'
)
```

对于[可变参数](#可变参数数量varargs)（`vararg`），也可以通过指定名称传入实参。在下面的例子中，传入的是一个数组。

```kotlin
fun mergeStrings(vararg strings: String) { /*...*/ }

mergeStrings(strings = arrayOf("a", "b", "c"))
```

<!-- Rationale for named arguments interaction with varargs is here https://youtrack.jetbrains.com/issue/KT-52505#focus=Comments-27-6147916.0-0 -->

> 在 JVM 上调用 Java 函数时，不能使用具名实参语法，因为 Java 字节码不一定保留形参名称。
>
{style="note"}

### 返回类型 {id="return-types"}

声明使用块体的函数时（即把语句写在花括号 `{}` 内），必须显式指定返回类型。唯一的例外是函数返回 `Unit` 时，[可以省略返回类型](#返回Unit的函数)。

Kotlin 不会根据块体中的语句推断返回类型。块体内的控制流可能很复杂，读者有时难以判断返回类型，甚至编译器也难以确定。不过，如果没有显式指定[单表达式函数](#single-expression-functions)的返回类型，Kotlin 可以自行推断。

Kotlin 函数只返回一个值，但这个值可以包含多项数据。有关如何表示这些数据，请参阅[返回多个值](#return-multiple-values)。

#### 返回多个值 {id="return-multiple-values"}

如果要返回多个彼此相关但含义不同的值，请声明一个[数据类](data-classes.md)，即使只有一个函数会用到它。

```kotlin
data class OrderSummary(
    val subtotal: Double,
    val tax: Double,
)

fun calculateOrderSummary(prices: List<Double>): OrderSummary {
    val subtotal = prices.sum()
    val tax = subtotal * 0.2
    return OrderSummary(subtotal, tax)
}

fun main() {
    val summary = calculateOrderSummary(listOf(12.50, 8.00, 4.50))

    println(summary.subtotal)
    // 25.0
    println(summary.tax)
    // 5.0
}
```
{kotlin-runnable="true" id="return-multiple-values-data-class"}

数据类适合表示含义不同的多个返回值。如果返回的值属于同一类，而且需要作为一组处理，可以考虑返回集合。

```kotlin
data class Person(val name: String)

val friendGroups = listOf(
    listOf(Person("Alice"), Person("Bob")),
    listOf(Person("Charlie"), Person("Diana"), Person("Eve")),
    listOf(Person("Frank"))
)

fun findLargestGroupOfFriends(): List<Person> {
    return friendGroups.maxByOrNull { it.size } ?: emptyList()
}

fun main() {
    val largestGroup = findLargestGroupOfFriends()

    println(largestGroup.map { it.name })
    // [Charlie, Diana, Eve]
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4" id="return-multiple-values-list"}

如果返回值的数量固定，也可以使用标准库中的 [`Pair`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-pair/) 或 [`Triple`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-triple/) 数据类。不过，它们的属性名称比较笼统，例如 `first`、`second` 和 `third`，可能让人难以理解结果的含义。

例如，虽然 `calculateOrderTotals()` 函数返回一个 `Pair`，但很难看出其中的两个 `Double` 值各自代表什么。

```kotlin
fun calculateOrderTotals(prices: List<Double>): Pair<Double, Double> {
    val subtotal = prices.sum()
    val tax = subtotal * 0.2
    return Pair(subtotal, tax)
}

fun main() {
    val totals = calculateOrderTotals(listOf(12.50, 8.00, 4.50))

    // What does 'first' mean?
    println(totals.first)
    // 25.0

    // What does 'second' mean?
    println(totals.second)
    // 5.0
}
```
{kotlin-runnable="true" id="return-multiple-values-pair"}

如果各项结果的含义不同，建议使用属性名称能说明其含义的数据类，如 [`OrderSummary` 数据类示例](#return-multiple-values)所示。

### 单表达式函数 {id=single-expression-functions}

如果函数体只有一个表达式，可以省略花括号，将表达式写在 `=` 后面。

```kotlin
fun double(x: Int): Int = x * 2
```

多数情况下无需显式声明[返回类型](#return-types)。

```kotlin
// Compiler infers that the function returns Int
fun double(x: Int) = x * 2
```

有时编译器难以从单个表达式推断出返回类型，这时应显式指定返回类型。例如，递归函数、相互递归的函数（彼此调用的函数），以及函数体是无明确类型的表达式的函数（如 `fun empty() = null`），都需要指定返回类型。

使用类型推断时，请检查编译器实际推断出的返回类型是否符合需求。例如，如果希望上例中的 `double()` 函数返回 `Number`，就必须显式声明，否则编译器会推断为 `Int`。

如果在表达式体中使用 `return` 语句，必须显式指定返回类型。

```kotlin
fun getDisplayNameOrDefault(userId: String?): String =
    getDisplayName(userId ?: return "default")
```

### 返回 `Unit` 的函数 {id=返回Unit的函数}

如果函数使用块体且未显式指定返回类型，编译器就会将返回类型视为 `Unit`。

`Unit` 类型只有一个值，也叫 `Unit`。这个值是一个[对象](object-declarations.md)，因此只有一个 `Unit` 实例。与其他编程语言中的 `void` 不同，`Unit` 是一种真正的类型，代码需要时可以使用它的值。这样，产生结果的函数和只执行操作的函数就能采用同一套类型模型。两者都返回一个值，都能用函数类型表示，也都能用于泛型 API。

在函数声明中可以省略返回类型 `Unit`，也不必显式返回 `Unit` 值。但如果 `Unit` 是函数类型的一部分，例如 `() -> Unit`，就必须写出来。下面的 `printHello()` 函数没有显式返回 `Unit`。

```kotlin
// The declaration of the functional type parameter ('action') still
// needs an explicit return type
fun printHello(name: String?, action: () -> Unit) {
    if (name != null)
        println("Hello $name")
    else
        println("Hi there!")

    action()
}

fun main() {
    printHello("Kodee") {
        println("This runs after the greeting.")
        // Hello Kodee
        // This runs after the greeting.
    }

    printHello(null) {
        println("No name provided, but action still runs.")
        // Hi there!
        // No name provided, but action still runs.
    }
}
```
{kotlin-runnable="true" validate="false" id="return-unit-implicit"}

下面的写法与上例等价，它显式指定了返回类型和返回值。

```kotlin
//sampleStart
// `Unit` is required in the `() -> Unit` function type,
// but declaring `: Unit` as the return type of `printHello()` is optional
fun printHello(name: String?, action: () -> Unit): Unit {
    if (name != null)
        println("Hello $name")
    else
        println("Hi there!")

    action()
    // Returning the `Unit` value explicitly is optional
    return Unit
}
//sampleEnd
fun main() {
    printHello("Kodee") {
        println("This action runs when a name is given.")
        // Hello Kodee
        // This action runs when a name is given.
    }
    printHello(null) {
        println("This action runs when no name is provided.")
        // Hi there!
        // This action runs when no name is provided.
    }
}
```
{kotlin-runnable="true" validate="false" id="return-unit-explicit"}

### 可变参数（vararg） {id=可变参数数量varargs}

要让函数接收数量可变的实参，可以用 `vararg` 修饰其中一个形参（通常是最后一个）。在函数体内，可以将元素类型为 `T` 的 `vararg` 参数当作 `T` 类型的数组使用。

```kotlin
fun <T> asList(vararg ts: T): List<T> {
    val result = ArrayList<T>()
    for (t in ts) // ts 是一个数组
        result.add(t)
    return result
}
```

这样，调用函数时就可以传入数量不定的实参。

```kotlin
fun <T> asList(vararg ts: T): List<T> {
    val result = ArrayList<T>()
    for (t in ts) // ts 是一个数组
        result.add(t)
    return result
}

fun main() {
    //sampleStart
    val list = asList(1, 2, 3)
    println(list)
    // [1, 2, 3]
    //sampleEnd
}
```
{kotlin-runnable="true" validate="false" id="varargs-aslist"}

一个函数只能有一个 `vararg` 参数。如果它不是最后一个形参，就必须用具名实参为后面的形参传值。如果最后一个形参是函数类型，还可以将 Lambda 表达式写在圆括号外。

调用带 `vararg` 参数的函数时，可以像 `asList(1, 2, 3)` 那样逐个传入实参。如果已有一个数组，想把它的元素作为可变参数的全部或部分实参传入，可以在数组名前加上[展开运算符](arrays.md#pass-variable-number-of-arguments-to-a-function) `*`。

```kotlin
fun <T> asList(vararg ts: T): List<T> {
    val result = ArrayList<T>()
    for (t in ts)
        result.add(t)
    return result
}

fun main() {
    //sampleStart
    val a = arrayOf(1, 2, 3)

    // The function receives the array [-1, 0, 1, 2, 3, 4]
    list = asList(-1, 0, *a, 4)

    println(list)
    // [-1, 0, 1, 2, 3, 4]
    //sampleEnd
}
```
{kotlin-runnable="true" validate="false" id="varargs-aslist-with-array"}

要把[基本类型数组](arrays.md#原始类型数组)传给这里的泛型可变参数，需要先调用 [`.toTypedArray()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/to-typed-array.html) 函数将其转换为普通的泛型数组。

```kotlin
// 'a' is an IntArray, which is a primitive type array
val a = intArrayOf(1, 2, 3)
val list = asList(-1, 0, *a.toTypedArray(), 4)
```

### 中缀表示法 {id=infix-notation}

用 `infix` 关键字声明函数后，调用时就可以省略圆括号和点号。对于简单的函数调用，这种写法可以提高可读性。

```kotlin
infix fun Int.shl(x: Int): Int { /*...*/ }

// Calls the function using the general notation
1.shl(2)

// Calls the function using the infix notation
1 shl 2
```

中缀函数必须满足以下要求。

* 必须是类的成员函数或[扩展函数](extensions.md)。
* 必须恰好有一个参数。
* 该参数不能是[可变参数](#可变参数数量varargs)（`vararg`），也不能有[默认值](#parameters-with-default-values)。

> 中缀函数调用的优先级低于算术运算符、类型转换和 `rangeTo` 运算符。下列每组表达式都等价。
> * `1 shl 2 + 3` 等同于 `1 shl (2 + 3)`
> * `0 until n * 2` 等同于 `0 until (n * 2)`
> * `xs union ys as Set<*>` 等同于 `xs union (ys as Set<*>)`
>
> 另一方面，中缀函数调用的优先级高于布尔运算符 `&&` 和 `||`、`is` 和 `in` 检查，以及其他一些运算符。这些表达式也等效：
> * `a && b xor c` 等同于 `a && (b xor c)`
> * `a xor b in c` 等同于 `(a xor b) in c`
>
{style="note"}

调用中缀函数时，必须同时指定接收者和实参。使用中缀表示法调用当前接收者的方法时，必须显式写出 `this`，以免解析时产生歧义。

```kotlin
class MyStringCollection {
    val items = mutableListOf<String>()

    infix fun add(s: String) {
        println("Adding: $s")
        items += s
    }

    fun build() {
        add("first")      // Correct: ordinary function call
        this add "second" // Correct: infix call with an explicit receiver
        // add "third"    // Compiler error: needs an explicit receiver
    }

    fun printAll() = println("Items = $items")
}

fun main() {
    val myStrings = MyStringCollection()
    // Adds "first" and "second" to the list
    myStrings.build()

    myStrings.printAll()
    // Adding: first
    // Adding: second
    // Items = [first, second]
}
```
{kotlin-runnable="true" id="infix-notation-example"}

## 函数作用域 {id=function-scope}

Kotlin 允许在文件顶层声明函数，无需专门创建类来容纳函数。也可以声明局部函数、_成员函数_ 和 _扩展函数_。

### 局部函数 {id=局部函数}

Kotlin 支持在函数内部声明其他函数，即局部函数。下面的代码对给定的图执行深度优先搜索。在外层 `dfs()` 函数中声明同名的局部函数，可以隐藏实现细节，并由局部函数负责递归调用。

```kotlin
class Person(val name: String) {
    val friends = mutableListOf<Person>()
}
class SocialGraph(val people: List<Person>)
//sampleStart
fun dfs(graph: SocialGraph) {
    fun dfs(current: Person, visited: MutableSet<Person>) {
        if (!visited.add(current)) return
        println("Visited ${current.name}")
        for (friend in current.friends)
            dfs(friend, visited)
    }
    dfs(graph.people[0], HashSet())
}
//sampleEnd
fun main() {
    val alice = Person("Alice")
    val bob = Person("Bob")
    val charlie = Person("Charlie")
    alice.friends += bob
    bob.friends += charlie
    charlie.friends += alice
    val network = SocialGraph(listOf(alice, bob, charlie))
    dfs(network)
}
```
{kotlin-runnable="true" id="local-functions-dfs"}

局部函数可以访问外层函数的局部变量，形成闭包。因此，上例中的 `visited` 参数可以改为外层函数的局部变量。

```kotlin
class Person(val name: String) {
    val friends = mutableListOf<Person>()
}
class SocialGraph(val people: List<Person>)
//sampleStart
fun dfs(graph: SocialGraph) {
    val visited = HashSet<Person>()
    fun dfs(current: Person) {
        if (!visited.add(current)) return
        println("Visited ${current.name}")
        for (friend in current.friends)
            dfs(friend)
    }
    dfs(graph.people[0])
}
//sampleEnd
fun main() {
    val alice = Person("Alice")
    val bob = Person("Bob")
    val charlie = Person("Charlie")
    alice.friends += bob
    bob.friends += charlie
    charlie.friends += alice
    val network = SocialGraph(listOf(alice, bob, charlie))
    dfs(network)
}
```
{kotlin-runnable="true" id="local-functions-dfs-with-local-variable"}

### 成员函数 {id=成员函数}

成员函数是在类或对象内部定义的函数：

```kotlin
class Sample {
    fun foo() { print("Foo") }
}
```

调用成员函数时，先写实例名或对象名，再写点号 `.` 和函数名。

```kotlin
// Creates an instance of the Stream class and calls read()
Stream().read()
```

有关类和成员重写的更多信息，请参阅[类](classes.md)和[继承](classes.md#inheritance)。

## 泛型函数

在函数名前用尖括号 `<>` 括起类型参数，就可以声明泛型函数。

```kotlin
fun <T> singletonList(item: T): List<T> { /*...*/ }
```

有关泛型函数的更多信息，请参阅[泛型](generics.md)。

## 尾递归函数 {id=尾递归函数}

Kotlin 支持一种称为[尾递归](https://en.wikipedia.org/wiki/Tail_call)的函数式编程技巧。对于一些通常用循环实现的算法，你可以改用递归函数，同时避免栈溢出。如果函数带有 `tailrec` 修饰符且符合尾递归的条件，编译器就会将递归调用优化为高效的循环。

```kotlin
import kotlin.math.cos
import kotlin.math.abs

// An arbitrary "good enough" precision
val eps = 1E-10

tailrec fun findFixPoint(x: Double = 1.0): Double =
    if (abs(x - cos(x)) < eps) x else findFixPoint(cos(x))
```

这段代码计算余弦函数的不动点（一个数学常数）。函数从 `1.0` 开始，反复调用 `cos()`，直到结果在 `eps` 指定的精度下不再变化，最终得到 `0.7390851332151611`。下面是与之等价的传统写法。

```kotlin
import kotlin.math.cos
import kotlin.math.abs

// An arbitrary "good enough" precision
val eps = 1E-10

private fun findFixPoint(): Double {
    var x = 1.0
    while (true) {
        val y = cos(x)
        if (abs(x - y) < eps) return x
        x = cos(x)
    }
}
```

只有当函数的最后一个操作是调用自身时，才能使用 `tailrec` 修饰符。如果递归调用后还要执行其他代码，递归调用位于 [`try`、`catch` 或 `finally` 块](exceptions.md#handle-exceptions-using-try-catch-blocks)中，或者函数标记为 [`open`](inheritance.md)，就不能使用尾递归优化。

**另请参阅**：
- [内联函数](inline-functions.md)
- [扩展函数](extensions.md)
- [高阶函数和 Lambda 表达式](lambdas.md)
