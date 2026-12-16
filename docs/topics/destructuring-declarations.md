[//]: # (title: 解构声明)

使用**解构声明**可以一次从一个对象中提取多个值，分别赋给不同的变量。

解构声明有两种：

* [按名称解构](#name-based-destructuring)，通过名称将变量与属性匹配。
* [按位置解构](#position-based-destructuring)，根据变量的位置依次调用 `component1()`、`component2()` 等 `componentN()` 函数。

解构对象时，可以使用简写形式，也可以使用显式形式。

使用简写形式时，在圆括号前写一次 `val` 或 `var`，在括号内列出多个变量名。

```kotlin
val (name, age) = person
```

简写形式按位置还是按名称匹配，取决于配置的模式。详见[配置解构声明的简写形式](#configure-short-form-destructuring)。

使用显式形式时，需要分别声明每个变量。

```kotlin
// Matches variables to properties by name
(val name, val age) = person

// Matches variables to components by position
[val name, val age] = person
```

## 按名称解构 {id=name-based-destructuring}

> 有关按名称解构的详细信息，请参阅这项特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0438-name-based-destructuring.md)。
>
{style="tip"}

按名称解构时，根据属性名确定每个变量接收哪个属性的值。

```kotlin
(val name, var age) = person
```

这条声明等价于：

```kotlin
val name = person.name
var age = person.age
```

变量名和属性名可以不同。在显式形式中，将变量名写在 `=` 左边，将要读取的属性名写在右边即可。

```kotlin
(val personName = name, var personAge = age) = person
```

从按位置解构迁移到按名称解构时，这种写法尤其有用。

由于按名称匹配属性，调整变量的声明顺序不会改变各变量取得的值。

```kotlin
data class User(val username: String, val email: String)

fun main() {
    val user = User("alice", "alice@example.com")

    // Uses name-based destructuring with the explicit form
    (val mail = email, val name = username) = user

    println(name)
    // alice

    println(mail)
    // alice@example.com
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.5.0"}

## 按位置解构 {id=position-based-destructuring}

要显式按位置解构，请在方括号内分别声明各个变量。

```kotlin
[val name, val age] = person
```

这条声明等价于：

```kotlin
val name = person.component1()
val age = person.component2()
```

`componentN()` 函数遵循 Kotlin 广泛采用的**约定**机制，`+`、`*` 等运算符和 `for` 循环也采用这一机制。只要能对某个值调用解构所需的各个 `componentN()` 函数，就能把这个值放在按位置解构的声明右侧。

> 要让 `componentN()` 函数可用于解构声明，请用 `operator` 关键字标记它。
>
{style="note"}

### 解构声明与映射 {id=destructuring-declarations-and-maps}

映射中的每个条目都按键在前、值在后的顺序提供分量，因此可以通过按位置解构来遍历映射。

```kotlin
for ((key, value) in map) {
    // Uses the key and value
}
```

这种写法之所以可行，是因为标准库为 `Map` 提供了 `iterator()` 函数，并为 `Map.Entry` 提供了 `component1()` 和 `component2()` 函数。

```kotlin
operator fun <K, V> Map<K, V>.iterator(): Iterator<Map.Entry<K, V>> = entrySet().iterator()
operator fun <K, V> Map.Entry<K, V>.component1() = getKey()
operator fun <K, V> Map.Entry<K, V>.component2() = getValue()
```

### 跳过不需要的变量 {id=unused-variables}

按位置解构时，如果不需要某个位置上的值，可以用下划线代替变量名。

```kotlin
val (_, status) = getResult()
```

对于以这种方式跳过的位置，Kotlin 不会调用相应的 `componentN()` 函数。

## 在 `for` 循环中使用解构声明 {id=destructuring-declarations-in-for-loops}

在 `for` 循环中，可以用解构声明为每个元素的各个分量声明变量。

```kotlin
data class Person(val name: String, val age: Int)

fun main() {
    val people = listOf(
        Person("Alice", 29),
        Person("Bob", 31)
    )

    // Destructures each element by property name
    for ((val name, val age) in people) {
        println("$name is $age years old")
    }

    val scores = mapOf("Alice" to 10, "Bob" to 8)

    // Destructures each map entry by position
    for ([name, score] in scores) {
        println("$name: $score")
    }
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.5.0"}

每次迭代时，解构声明都会解构集合中的下一个元素。

## 从函数返回两个值 {id=return-two-values-from-a-function}

如果需要从函数返回两个相关的值，可以把它们存入数据类，再返回这个数据类的实例。

```kotlin
enum class Status {
    SUCCESS
}

data class Result(val result: Int, val status: Status)

fun calculateResult(): Result = Result(42, Status.SUCCESS)

fun main() {
    val calculation = calculateResult()

    // Uses the descriptive result property
    println(calculation.result)
    // 42

    // Uses the descriptive status property
    println(calculation.status)
    // SUCCESS

    (val result, val status) = calculation
    println("$result: $status")
    // 42: SUCCESS
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.5.0"}

也可以返回一个 `Pair`，然后按位置解构。不过，`Pair` 的两个属性只有 `first` 和 `second` 这样的通用名称。

```kotlin
enum class Status {
    SUCCESS
}

//sampleStart
fun calculateResult(): Pair<Int, Status> = 42 to Status.SUCCESS

fun main() {
    val calculation = calculateResult()

    // Uses the generic first property
    println(calculation.first)
    // 42

    // Uses the generic second property
    println(calculation.second)
    // SUCCESS

    val [result, status] = calculation
    println("$result: $status")
    // 42: SUCCESS
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.5.0"}

## 在 lambda 表达式中使用解构声明 {id=destructuring-declarations-in-lambdas}

lambda 表达式的参数也可以使用解构声明。

要按位置解构 lambda 参数，其类型必须提供所需的 `componentN()` 函数，例如 `Pair` 或 `Map.Entry`。

```kotlin
fun main() {
    val map = mapOf(1 to "one", 2 to "two")

    // Uses a regular lambda parameter
    val firstResult = map.map { entry ->
        "${entry.key}: ${entry.value}"
    }

    // Destructures the lambda parameter
    val secondResult = map.map { [key, value] ->
        "$key: $value"
    }

    println(firstResult)
    // [1: one, 2: two]

    println(secondResult)
    // [1: one, 2: two]
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.5.0"}

即使解构后得到多个变量，原来的 lambda 参数也仍然只算一个参数。

```kotlin
{ a -> ... }           // One parameter
{ a, b -> ... }        // Two parameters
{ [a, b] -> ... }      // One parameter destructured by position
{ [a, b], c -> ... }   // One destructured parameter and one regular parameter
```

可以为整个待解构的参数指定类型，也可以单独指定某个变量的类型。

```kotlin
map.mapValues { [_, value]: Map.Entry<Int, String> -> "$value!" }

map.mapValues { [_, value: String] -> "$value!" }
```

## 配置解构声明的简写形式 {id=configure-short-form-destructuring}

编译器选项 `-Xname-based-destructuring` 控制使用圆括号的简写形式按位置还是按名称解构。

* `only-syntax` 是默认模式，简写形式按位置解构。
* `name-mismatch` 模式下，简写形式仍按位置解构。解构数据类时，如果变量名与对应的属性名不匹配，编译器会发出警告。
* `complete` 模式下，简写形式按名称解构。

`name-mismatch` 和 `complete` 模式均为[实验性功能](components-stability.md#stability-levels-explained)。要启用其中一种模式，请在构建配置文件中添加 `-Xname-based-destructuring` 编译器选项，并将选项值设为相应的模式名称。

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xname-based-destructuring=name-mismatch")
    }
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xname-based-destructuring=name-mismatch</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

> 启用 `complete` 模式之前，请先查看并解决 `name-mismatch` 模式报告的警告。这些警告会指出哪些解构声明在 `complete` 模式下的含义会发生变化，并提供改写建议。
>
{style="tip"}

启用 `complete` 模式后，使用圆括号的简写形式会根据变量名匹配属性，变量的位置不再决定取值。

```kotlin
val (email, username) = user
```
