[//]: # (title: 高阶函数和 Lambda 表达式)

在 Kotlin 中，函数是[一等公民](https://en.wikipedia.org/wiki/First-class_function)。你可以像处理其他值一样处理函数，例如将函数存入变量或数据结构，作为实参传给[高阶函数](#higher-order-functions)，或作为高阶函数的返回值。

Kotlin 是静态类型语言，它使用一系列[函数类型](#function-types)表示函数，并提供了 [Lambda 表达式](#lambda-expressions-and-anonymous-functions)等专门的语法。

## 高阶函数 {id=higher-order-functions}

高阶函数是一种接受函数作为参数或返回函数的函数。

集合操作中的 [`fold`（折叠）](https://en.wikipedia.org/wiki/Fold_(higher-order_function)) 是典型的高阶函数。`fold` 接收一个初始值和一个组合函数。它从初始值开始遍历集合，每次调用组合函数，将当前累积值和当前元素合并为新的累积值，最后返回累积结果。

```kotlin
fun <T, R> Collection<T>.fold(
    initial: R, 
    combine: (acc: R, nextElement: T) -> R
): R {
    var accumulator: R = initial
    for (element: T in this) {
        accumulator = combine(accumulator, element)
    }
    return accumulator
}
```

上例中，`combine` 参数的[函数类型](#function-types)为 `(R, T) -> R`。它接收一个函数，该函数有两个参数，类型分别为 `R` 和 `T`，并返回一个 `R` 类型的值。`for` 循环每次迭代都会[调用](#invoking-a-function-type-instance)这个函数，将返回值赋给 `accumulator`。

调用 `fold` 时，需要传入一个[函数类型的实例](#instantiating-a-function-type)。调用高阶函数时，通常直接传入 [Lambda 表达式](#lambda-expressions-and-anonymous-functions)。

```kotlin
fun main() {
    //sampleStart
    val items = listOf(1, 2, 3, 4, 5)
    
    // Lambda 是用花括号括起来的代码块。
    items.fold(0, { 
        // 当 lambda 有参数时，它们放在前面，后跟 '->'
        acc: Int, i: Int -> 
        print("acc = $acc, i = $i, ") 
        val result = acc + i
        println("result = $result")
        // lambda 中的最后一个表达式被认为是返回值：
        result
    })
    
    // 如果 lambda 的参数可以推断出类型，则 lambda 中的参数类型是可选的：
    val joinedToString = items.fold("Elements:", { acc, i -> acc + " " + i })
    
    // 函数引用也可以用于高阶函数调用：
    val product = items.fold(1, Int::times)
    //sampleEnd
    println("joinedToString = $joinedToString")
    println("product = $product")
}
```
{kotlin-runnable="true"}

## 函数类型 {id=function-types}

在 Kotlin 中，可以用 `(Int) -> String` 这样的函数类型声明存储函数的变量，例如 `val onClick: () -> Unit = ...`。

函数类型有专门的表示法，用来描述函数的参数类型和返回类型。

- 每个函数类型都包含用圆括号括起来的参数类型列表和一个返回类型。例如，`(A, B) -> C` 表示函数接收类型分别为 `A` 和 `B` 的两个参数，返回类型为 `C`。
  参数类型列表可以为空，比如 `() -> A`。[`Unit` 返回类型](functions.md#返回Unit的函数)不能省略。

- 函数类型还可以在点号前指定**接收者**类型。例如，`A.(B) -> C` 表示可以在类型为 `A` 的接收者对象上调用的函数，它接收一个 `B` 类型的参数，返回一个 `C` 类型的值。
  [带接收者的函数字面量](#function-literals-with-receiver)经常与这些类型一起使用。

- [挂起函数](coroutines-basics.md)具有特殊的函数类型，用 `suspend` 修饰，例如 `suspend () -> Unit` 或 `suspend A.(B) -> C`。

函数类型中还可以写出参数名来说明各参数的含义，例如 `(x: Int, y: Int) -> Point`。

要表示[可空的](null-safety.md#nullable-types-and-non-nullable-types)函数类型，请用圆括号括起整个函数类型，再加上问号，例如 `((Int, Int) -> Int)?`。

函数类型也可以使用括号进行组合：`(Int) -> ((Int) -> Unit)`。

> 箭头表示法是右结合的，`(Int) -> (Int) -> Unit` 等同于前面的例子，但不等同于 `((Int) -> (Int)) -> Unit`。
>
{style="note"}

你还可以用[类型别名](type-aliases.md)为函数类型命名。

```kotlin
typealias ClickHandler = (Button, ClickEvent) -> Unit
```

### 实例化函数类型 {id=instantiating-a-function-type}

有几种方法可以获得函数类型的实例：

* 将代码写成以下两种形式之一的函数字面量。
  * [Lambda 表达式](#lambda-expressions-and-anonymous-functions)：`{ a, b -> a + b }`
  * [匿名函数](#anonymous-functions)：`fun(s: String): Int { return s.toIntOrNull() ?: 0 }`

  [带接收者的函数字面量](#function-literals-with-receiver)可以作为带接收者的函数类型的值使用。

* 使用对现有声明的可调用引用：
  * 顶层、局部、成员或扩展[函数](#function-references)：`::isOdd`、`String::toInt`
  * 顶层、成员或扩展[属性](#property-references)：`List<Int>::size`
  * [构造函数](#constructor-references)：`::Regex`

  也可以使用[绑定到特定实例的可调用引用](#bound-and-unbound-references)，例如 `foo::toString`。

* 将函数类型作为接口，让自定义类实现它，然后创建该类的实例。

```kotlin
class IntTransformer: (Int) -> Int {
    override operator fun invoke(x: Int): Int = TODO()
}

val intFunction: (Int) -> Int = IntTransformer()
```

如果有足够的信息，编译器可以推断出变量的函数类型：

```kotlin
val a = { i: Int -> i + 1 } // 推断出的类型是 (Int) -> Int
```

对于*非字面量*形式的函数值，带接收者和不带接收者的函数类型可以互换。接收者可以充当第一个参数，反之亦然。例如，在需要 `A.(B) -> C` 的地方，可以传入或赋予一个 `(A, B) -> C` 类型的值，反过来也可以。

```kotlin
fun main() {
    //sampleStart
    val repeatFun: String.(Int) -> String = { times -> this.repeat(times) }
    val twoParameters: (String, Int) -> String = repeatFun // OK
    
    fun runTransformation(f: (String, Int) -> String): String {
        return f("hello", 3)
    }
    val result = runTransformation(repeatFun) // OK
    //sampleEnd
    println("result = $result")
}
```
{kotlin-runnable="true"}

> 即使用扩展函数的引用初始化变量，编译器默认也会推断出不带接收者的函数类型。
> 如果需要带接收者的函数类型，请显式指定变量类型。
>
{style="note"}

### 调用函数类型实例 {id=invoking-a-function-type-instance}

可以用 [`invoke(...)` 运算符](operator-overloading.md#invoke-operator)调用函数类型的值，例如 `f.invoke(x)`，也可以简写为 `f(x)`。

如果函数类型带有接收者，可以将接收者对象作为第一个实参传入。也可以像调用[扩展函数](extensions.md)一样，把接收者对象写在点号前，例如 `1.foo(2)`。

示例：

```kotlin
fun main() {
    //sampleStart
    val stringPlus: (String, String) -> String = String::plus
    val intPlus: Int.(Int) -> Int = Int::plus
    
    println(stringPlus.invoke("<-", "->"))
    println(stringPlus("Hello, ", "world!"))
    
    println(intPlus.invoke(1, 1))
    println(intPlus(1, 2))
    println(2.intPlus(3)) // extension-like call
    //sampleEnd
}
```
{kotlin-runnable="true"}

### 内联函数 {id=inline-functions}

如果需要更灵活地控制高阶函数的执行流程，可以使用[内联函数](inline-functions.md)。

## 可调用引用 {id="callable-reference"}

可调用引用让你可以引用函数、属性或构造函数，而无需立即调用函数或访问属性。你可以将引用存入变量，传给其他函数，或留待稍后调用。

使用 `::` 运算符创建可调用引用。

```kotlin
fun isOdd(number: Int) = number % 2 != 0

fun main() {
    val numbers = listOf(1, 2, 3, 4, 5)

    // Pass a reference to isOdd()
    println(numbers.filter(::isOdd))
    // [1, 3, 5]
}
```
{kotlin-runnable="true"}

可调用引用对象实现了 `KFunction`、`KProperty` 等[反射](reflection.md)接口。

### 函数引用 {id="function-references"}

使用函数引用，可以把已有函数作为值传递或存储。要引用顶层或局部的具名函数，请使用 `::functionName`。

```kotlin
fun calculateLength(text: String) = text.length

fun main() {
    val length: (String) -> Int = ::calculateLength

    println(length("Kotlin"))
    // 6
    println(::calculateLength.name)
    // calculateLength
}
```
{kotlin-runnable="true"}

函数引用的类型是 [`KFunction<out R>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-function/) 的某个子类型，具体取决于参数个数。例如，三个参数对应 `KFunction3<T1, T2, T3, R>`。

如果存在多个同名函数，编译器会根据预期的函数类型选择匹配的重载。

```kotlin
fun parse(value: String) = "String: $value"
fun parse(value: Int) = "Int: $value"

fun main() {
    val parseString: (String) -> String = ::parse
    val parseInt: (Int) -> String = ::parse

    println(parseString("Kotlin"))
    // String: Kotlin
    println(parseInt(22))
    // Int: 22
}
```
{kotlin-runnable="true"}

### 属性引用 {id="property-references"}

如果需要传递经过静态检查的属性访问器，可以使用属性引用。例如，其他函数可以根据传入的引用决定读取或更新哪个属性的值。

使用 `::` 运算符创建属性引用。要读取属性值，可以像调用函数一样调用引用，也可以使用 `get()` 函数。可变属性的引用还提供了 `set()` 函数。

```kotlin
var greeting = "Hello"

class User(var name: String)

fun main() {
    // A top-level property reference
    // No receiver is needed
    println(::greeting.get())
    // Hello

    ::greeting.set("Hi")
    println(greeting)
    // Hi

    val user = User("Jane")

    // An unbound member property reference
    // Pass a User receiver explicitly
    val unboundName = User::name
    println(unboundName.get(user))
    // Jane

    unboundName.set(user, "Jane Doe")
    println(user.name)
    // Jane Doe

    // A bound member property reference
    // Captures the user receiver
    val boundName = user::name

    println(boundName.get())
    // Jane Doe

    boundName.set("Jane Smith")
    println(user.name)
    // Jane Smith
}
```
{kotlin-runnable="true"}

属性引用的类型表明需要多少个接收者。

* [`KProperty0<V>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-property0/) 不需要接收者，例如顶层属性的引用和已绑定到对象的属性引用。
* [`KProperty1<T, V>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-property1/) 需要一个接收者。
* [`KProperty2<D, E, V>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-property2/) 表示成员扩展属性的引用，需要两个接收者，一个是声明该属性的类的实例，另一个是被扩展类型的实例。

可变属性对应的引用类型为 [`KMutableProperty0`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-mutable-property0/)、[`KMutableProperty1`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-mutable-property1/) 和 [`KMutableProperty2`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-mutable-property2/)。编译器通常能根据引用推断出这些类型，无需显式写出。

> 要在运行时查找属性，请使用 [Kotlin 反射](reflection.md)。
>
{style="tip"}

### 构造函数引用 {id="constructor-references"}

如果 API 需要一个工厂函数，而现有构造函数的参数和返回类型恰好符合要求，就可以传入构造函数引用。这样，API 就能通过调用这个函数值来创建实例。

使用 `::ClassName` 创建构造函数引用。

```kotlin
data class User(val name: String, val age: Int)

fun createUser(factory: (String, Int) -> User): User =
    factory("Jane Doe", 22)

fun main() {
    val user = createUser(::User)
    println(user)
    // User(name=Jane Doe, age=22)
}
```
{kotlin-runnable="true"}

构造函数引用的类型也是 [`KFunction<out R>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-function/) 的某个子类型，具体取决于参数个数。

### 绑定引用与未绑定引用 {id="bound-and-unbound-references"}

成员引用分为 _绑定引用_ 和 _未绑定引用_。

* 绑定引用会捕获特定实例，调用时只需传入函数声明中指定的实参。每次调用都使用同一对象时，适合使用绑定引用。
* 未绑定引用没有关联到特定实例，因此其函数类型包含接收者。需要由调用方提供对象时，适合使用未绑定引用。

```kotlin
class User(val name: String) {
    fun hasName(prefix: String) = name.startsWith(prefix)
}

fun main() {
    // The first parameter of an unbound reference is the User receiver
    val unbound: (User, String) -> Boolean = User::hasName
    println(unbound(User("Jane"), "Ja"))
    // true

    val jane = User("Jane")

    // Reference captures jane as its receiver
    val bound: (String) -> Boolean = jane::hasName
    println(bound("Doe"))
    // false
}
```
{kotlin-runnable="true"}

扩展函数也遵循相同的规则。例如，`String::isBlank` 是未绑定引用，需要一个 `String` 接收者。`"Kotlin"::isBlank` 是绑定引用，无需传入参数。

## Lambda 表达式和匿名函数 {id=lambda-expressions-and-anonymous-functions}

Lambda 表达式和匿名函数都是 *函数字面量*。你可以直接在表达式中写出函数，无需先为它声明名称。例如：

```kotlin
max(strings, { a, b -> a.length < b.length })
```

`max` 是高阶函数，因为它的第二个参数接收函数值。这里传入的第二个实参是函数字面量，等价于下面的具名函数。

```kotlin
fun compare(a: String, b: String): Boolean = a.length < b.length
```

还可以用 `suspend` 关键字创建 _挂起 Lambda 表达式_。下例中的 Lambda 表达式类型为 `suspend () -> Unit`，可以调用其他挂起函数。

```kotlin
val suspendingTask = suspend { doSuspendingWork() }
```

### Lambda 表达式语法 {id=lambda-expression-syntax}

Lambda 表达式的完整语法形式如下：

```kotlin
val sum: (Int, Int) -> Int = { x: Int, y: Int -> x + y }
```

* Lambda 表达式始终用花括号括起来。
* 参数声明写在花括号内，参数类型可以省略。
* 箭头 `->` 后面是函数体。
* 如果推断出的返回类型不是 `Unit`，就用函数体中最后一个表达式的值作为返回值，即使函数体只有这一个表达式也是如此。

省略所有可选的类型标注后，可以简写为以下形式。

```kotlin
val sum = { x: Int, y: Int -> x + y }
```

### 传递尾随 Lambda 表达式 {id=passing-trailing-lambdas}

按照 Kotlin 的约定，如果最后一个形参是函数类型，就可以把对应的 Lambda 表达式写在圆括号外。

```kotlin
val product = items.fold(1) { acc, e -> acc * e }
```

这种写法称为 *尾随 Lambda 表达式*。

如果 Lambda 表达式是唯一的实参，甚至可以省略圆括号。

```kotlin
run { println("...") }
```

### 单个参数的隐式名称 `it` {id=it-implicit-name-of-a-single-parameter}

Lambda 表达式常常只有一个参数。

如果编译器无需显式的参数声明就能推断出函数签名，可以省略参数声明和 `->`。此时参数的隐式名称为 `it`。

```kotlin
ints.filter { it > 0 } // 这个字面量的类型是 '(it: Int) -> Boolean'
```

### 从 Lambda 表达式返回值 {id=returning-a-value-from-a-lambda-expression}

可以使用[带标签的返回语句](returns.md#return-to-labels)显式地从 Lambda 表达式返回值。
否则，最后一个表达式的值将隐式返回。

因此，以下两个代码片段是等价的：

```kotlin
ints.filter {
    val shouldFilter = it > 0
    shouldFilter
}

ints.filter {
    val shouldFilter = it > 0
    return@filter shouldFilter
}
```

结合这一约定和[尾随 Lambda 表达式](#passing-trailing-lambdas)语法，就可以写出 [LINQ 风格](https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/concepts/linq/)的代码。

```kotlin
strings.filter { it.length == 5 }.sortedBy { it }.map { it.uppercase() }
```

### 用下划线代替未使用的变量 {id=underscore-for-unused-variables}

如果不使用 Lambda 表达式的某个参数，可以用下划线代替参数名。

```kotlin
map.forEach { (_, value) -> println("$value!") }
```

### Lambda 表达式中的解构 {id=destructuring-in-lambdas}

详情请参阅[解构声明](destructuring-declarations.md#destructuring-declarations-in-lambdas)。

### 匿名函数 {id=anonymous-functions}

上面的 Lambda 表达式语法无法显式指定返回类型。大多数情况下，编译器能自动推断出返回类型。如果确实需要显式指定，可以使用**匿名函数**。

```kotlin
fun(x: Int, y: Int): Int = x + y
```

匿名函数的写法与普通函数声明类似，只是省略了函数名。函数体可以是单个表达式（如上例），也可以是代码块。

```kotlin
fun(x: Int, y: Int): Int {
    return x + y
}
```

指定参数和返回类型的方式与普通函数相同，但如果编译器能根据上下文推断出参数类型，就可以省略参数类型。

```kotlin
ints.filter(fun(item) = item > 0)
```

匿名函数和普通函数遵循相同的返回类型推断规则。使用表达式体时，编译器会自动推断返回类型。使用块体时，如果没有显式指定返回类型，返回类型就是 `Unit`。

> 作为实参传递的匿名函数必须写在圆括号内。只有 Lambda 表达式可以写在圆括号外。
>
{style="note"}

Lambda 表达式与匿名函数的另一个区别在于[非局部返回](inline-functions.md#returns)。不带标签的 `return` 总是从用 `fun` 声明的函数返回。因此，在允许非局部返回的 Lambda 表达式中，`return` 会从外层函数返回，而在匿名函数中，`return` 会从匿名函数本身返回。

### 闭包 {id=closures}

Lambda 表达式、匿名函数、[局部函数](functions.md#局部函数)和[对象表达式](object-declarations.md#object-expressions)都能访问外层作用域中声明的变量，形成*闭包*。在 Lambda 表达式中，还可以修改闭包捕获的可变变量。

```kotlin
var sum = 0
ints.filter { it > 0 }.forEach {
    sum += it
}
print(sum)
```

### 带接收者的函数字面量 {id=function-literals-with-receiver}

可以用带接收者的函数字面量创建带接收者的[函数类型](#function-types)（如 `A.(B) -> C`）的实例。

如前所述，调用这类实例时可以提供**接收者对象**。

在函数字面量的函数体内，传入的接收者对象就是隐式的 `this`。你可以直接访问它的成员，也可以通过 [`this` 表达式](this-expressions.md)引用接收者对象本身。

这一点与[扩展函数](extensions.md)类似，在扩展函数体内也能直接访问接收者的成员。

下面的例子展示了带接收者的函数字面量及其类型。函数体在接收者对象上调用了 `plus`。

```kotlin
val sum: Int.(Int) -> Int = { other -> plus(other) }
```

匿名函数语法允许你直接指定函数字面量的接收者类型。在声明变量以保存带接收者的函数供稍后使用时，这种写法很有用。

```kotlin
val sum = fun Int.(other: Int): Int = this + other
```

如果能根据上下文推断出接收者类型，就可以用 Lambda 表达式作为带接收者的函数字面量。[类型安全的构建器](type-safe-builders.md)是这种用法的典型示例。

```kotlin
class HTML {
    fun body() { ... }
}

fun html(init: HTML.() -> Unit): HTML {
    val html = HTML()  // 创建接收者对象
    html.init()        // 将接收者对象传递给 lambda
    return html
}

html {       // 带接收者的 lambda 从这里开始
    body()   // 在接收者对象上调用方法
}
```
