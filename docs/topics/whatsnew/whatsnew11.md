[//]: # (title: Kotlin 1.1 新特性)

<web-summary>阅读 Kotlin 1.1 发行说明，了解新的语言特性、Kotlin/JVM 和 Kotlin/JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2017 年 3 月 1 日](https://github.com/JetBrains/kotlin/releases/tag/v1.1)_

## 目录 {id=table-of-contents}

* [协程](#coroutines-experimental)
* [其他语言特性](#other-language-features)
* [标准库](#standard-library)
* [JVM 后端](#jvm-backend)
* [JavaScript 后端](#javascript-backend)

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## JavaScript

从 Kotlin 1.1 开始，JavaScript 目标平台已结束实验阶段。它支持所有语言特性，还新增了许多与前端开发环境集成的工具。详细变更列表见[下文](#javascript-backend)。

## 协程（实验性） {id=coroutines-experimental}

Kotlin 1.1 最重要的新特性是*协程*，它支持 `async`/`await`、`yield` 等编程模式。Kotlin 在设计上的关键之处在于将协程的执行机制交给库来实现，这样你就可以自由选择编程范式和并发库。

协程可以看作一种能挂起、稍后再恢复执行的轻量级线程。Kotlin 通过_[挂起函数](coroutines-basics.md)_支持协程。调用此类函数可能会挂起协程，而启动新协程通常使用匿名挂起函数（即挂起 lambda 表达式）。

下面看看外部库 [kotlinx.coroutines](https://github.com/kotlin/kotlinx.coroutines) 实现的 `async`/`await`：

```kotlin
// runs the code in the background thread pool
fun asyncOverlay() = async(CommonPool) {
    // start two async operations
    val original = asyncLoadImage("original")
    val overlay = asyncLoadImage("overlay")
    // and then apply overlay to both results
    applyOverlay(original.await(), overlay.await())
}

// launches new coroutine in UI context
launch(UI) {
    // wait for async overlay to complete
    val image = asyncOverlay().await()
    // and then show it in UI
    showImage(image)
}
```

这里，`async { ... }` 启动一个协程。调用 `await()` 时，发起等待的协程会挂起，直到所等待的操作完成后才恢复执行。恢复执行时可能会切换到另一个线程。

标准库通过协程和 `yield`、`yieldAll` 函数支持*惰性生成的序列*。每取出一个元素，返回序列元素的代码块就会挂起，直到请求下一个元素时才恢复执行。例如：

```kotlin
import kotlin.coroutines.experimental.*

fun main(args: Array<String>) {
    val seq = buildSequence {
      for (i in 1..5) {
          // yield a square of i
          yield(i * i)
      }
      // yield a range
      yieldAll(26..28)
    }

    // print the sequence
    println(seq.toList())
}
```

运行上面的代码查看结果。也可以修改代码后再次运行！

更多信息请参阅[协程文档](coroutines-overview.md)和[教程](coroutines-and-flows-tutorial.md)。

请注意，在此版本中，协程仍是**实验性特性**。Kotlin 团队不承诺在 1.1 正式版发布后保持该特性的向后兼容性。

## 其他语言特性 {id=other-language-features}

### 类型别名 {id=type-aliases}

类型别名可以为现有类型指定另一个名称，特别适合用在集合等泛型类型及函数类型上。例如：

```kotlin
//sampleStart
typealias OscarWinners = Map<String, String>

fun countLaLaLand(oscarWinners: OscarWinners) =
        oscarWinners.count { it.value.contains("La La Land") }

// Note that the type names (initial and the type alias) are interchangeable:
fun checkLaLaLandIsTheBestMovie(oscarWinners: Map<String, String>) =
        oscarWinners["Best picture"] == "La La Land"
//sampleEnd

fun oscarWinners(): OscarWinners {
    return mapOf(
            "Best song" to "City of Stars (La La Land)",
            "Best actress" to "Emma Stone (La La Land)",
            "Best picture" to "Moonlight" /* ... */)
}

fun main(args: Array<String>) {
    val oscarWinners = oscarWinners()

    val laLaLandAwards = countLaLaLand(oscarWinners)
    println("LaLaLandAwards = $laLaLandAwards (in our small example), but actually it's 6.")

    val laLaLandIsTheBestMovie = checkLaLaLandIsTheBestMovie(oscarWinners)
    println("LaLaLandIsTheBestMovie = $laLaLandIsTheBestMovie")
}
```
{kotlin-runnable="true"}

详情请参阅[类型别名文档](type-aliases.md)和 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/type-aliases.md)。

### 绑定的可调用引用 {id=bound-callable-references}

现在，可以使用 `::` 运算符获取指向特定对象实例的方法或属性的[成员引用](lambdas.md#function-references)。以前只能用 lambda 表达式来实现。例如：

```kotlin
//sampleStart
val numberRegex = "\\d+".toRegex()
val numbers = listOf("abc", "123", "456").filter(numberRegex::matches)
//sampleEnd

fun main(args: Array<String>) {
    println("Result is $numbers")
}
```
{kotlin-runnable="true"}

详情请参阅[文档](reflection.md)和 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/bound-callable-references.md)。

### 密封类和数据类 {id=sealed-and-data-classes}

Kotlin 1.1 取消了 Kotlin 1.0 对密封类和数据类的部分限制。现在，顶层密封类的子类既可以嵌套在密封类中，也可以定义在同一文件的顶层。数据类现在也可以继承其他类。利用这些改进，可以简洁地定义表示表达式的类层次结构：

```kotlin
//sampleStart
sealed class Expr

data class Const(val number: Double) : Expr()
data class Sum(val e1: Expr, val e2: Expr) : Expr()
object NotANumber : Expr()

fun eval(expr: Expr): Double = when (expr) {
    is Const -> expr.number
    is Sum -> eval(expr.e1) + eval(expr.e2)
    NotANumber -> Double.NaN
}
val e = eval(Sum(Const(1.0), Const(2.0)))
//sampleEnd

fun main(args: Array<String>) {
    println("e is $e") // 3.0
}
```
{kotlin-runnable="true"}

详情请参阅[密封类文档](sealed-classes.md)，或阅读有关[密封类](https://github.com/Kotlin/KEEP/blob/master/proposals/sealed-class-inheritance.md)和[数据类](https://github.com/Kotlin/KEEP/blob/master/proposals/data-class-inheritance.md)的 KEEP 提案。

### 在 lambda 表达式中解构 {id=destructuring-in-lambdas}

现在可以使用[解构声明](destructuring-declarations.md)语法拆解传给 lambda 表达式的实参。例如：

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val map = mapOf(1 to "one", 2 to "two")
    // before
    println(map.mapValues { entry ->
      val (key, value) = entry
      "$key -> $value!"
    })
    // now
    println(map.mapValues { (key, value) -> "$key -> $value!" })
//sampleEnd
}
```
{kotlin-runnable="true"}

详情请参阅[解构声明文档](destructuring-declarations.md)和 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/destructuring-in-parameters.md)。

### 用下划线代替未使用的形参 {id=underscores-for-unused-parameters}

对于具有多个形参的 lambda 表达式，可以用下划线 `_` 代替未使用的形参名称：

```kotlin
fun main(args: Array<String>) {
    val map = mapOf(1 to "one", 2 to "two")

//sampleStart
    map.forEach { _, value -> println("$value!") }
//sampleEnd
}
```
{kotlin-runnable="true"}

[解构声明](destructuring-declarations.md)也支持这种写法：

```kotlin
data class Result(val value: Any, val status: String)

fun getResult() = Result(42, "ok").also { println("getResult() returns $it") }

fun main(args: Array<String>) {
//sampleStart
    val (_, status) = getResult()
//sampleEnd
    println("status is '$status'")
}
```
{kotlin-runnable="true"}

详情请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/underscore-for-unused-parameters.md)。

### 数值字面量中的下划线 {id=underscores-in-numeric-literals}

与 Java 8 一样，Kotlin 现在允许在数值字面量中使用下划线分隔各组数字：

```kotlin
//sampleStart
val oneMillion = 1_000_000
val hexBytes = 0xFF_EC_DE_5E
val bytes = 0b11010010_01101001_10010100_10010010
//sampleEnd

fun main(args: Array<String>) {
    println(oneMillion)
    println(hexBytes.toString(16))
    println(bytes.toString(2))
}
```
{kotlin-runnable="true"}

详情请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/underscores-in-numeric-literals.md)。

### 更简洁的属性语法 {id=shorter-syntax-for-properties}

如果属性的 getter 采用表达式函数体，现在就可以省略属性类型：

```kotlin
//sampleStart
    data class Person(val name: String, val age: Int) {
    val isAdult get() = age >= 20 // Property type inferred to be 'Boolean'
}
//sampleEnd
fun main(args: Array<String>) {
    val akari = Person("Akari", 26)
    println("$akari.isAdult = ${akari.isAdult}")
}
```
{kotlin-runnable="true"}

### 内联属性访问器 {id=inline-property-accessors}

如果属性没有幕后字段，现在可以使用 `inline` 修饰符标记其访问器。这些访问器的编译方式与[内联函数](inline-functions.md)相同。

```kotlin
//sampleStart
public val <T> List<T>.lastIndex: Int
    inline get() = this.size - 1
//sampleEnd

fun main(args: Array<String>) {
    val list = listOf('a', 'b')
    // the getter will be inlined
    println("Last index of $list is ${list.lastIndex}")
}
```
{kotlin-runnable="true"}

也可以将整个属性标记为 `inline`，这样两个访问器都会应用此修饰符。

详情请参阅[内联函数文档](inline-functions.md#inline-properties)和 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/inline-properties.md)。

### 局部委托属性 {id=local-delegated-properties}

现在可以对局部变量使用[委托属性](delegated-properties.md)语法。例如，可以定义惰性求值的局部变量：

```kotlin
import java.util.Random

fun needAnswer() = Random().nextBoolean()

fun main(args: Array<String>) {
//sampleStart
    val answer by lazy {
        println("Calculating the answer...")
        42
    }
    if (needAnswer()) {                     // returns the random value
        println("The answer is $answer.")   // answer is calculated at this point
    }
    else {
        println("Sometimes no answer is the answer...")
    }
//sampleEnd
}
```
{kotlin-runnable="true"}

详情请参阅 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/local-delegated-properties.md)。

### 拦截委托属性的绑定 {id=interception-of-delegated-property-binding}

对于[委托属性](delegated-properties.md)，现在可以使用 `provideDelegate` 运算符拦截将委托绑定到属性的过程。例如，如果希望在绑定前检查属性名，可以这样写：

```kotlin
class ResourceLoader<T>(id: ResourceID<T>) {
    operator fun provideDelegate(thisRef: MyUI, prop: KProperty<*>): ReadOnlyProperty<MyUI, T> {
        checkProperty(thisRef, prop.name)
        ... // property creation
    }

    private fun checkProperty(thisRef: MyUI, name: String) { ... }
}

fun <T> bindResource(id: ResourceID<T>): ResourceLoader<T> { ... }

class MyUI {
    val image by bindResource(ResourceID.image_id)
    val text by bindResource(ResourceID.text_id)
}
```

创建 `MyUI` 实例时，会为每个属性调用 `provideDelegate` 方法，因此可以立即执行必要的验证。

详情请参阅[委托属性文档](delegated-properties.md)。

### 通过泛型访问枚举值 {id=generic-enum-value-access}

现在可以使用泛型列举枚举类的所有值。

```kotlin
//sampleStart
enum class RGB { RED, GREEN, BLUE }

inline fun <reified T : Enum<T>> printAllValues() {
    print(enumValues<T>().joinToString { it.name })
}
//sampleEnd

fun main(args: Array<String>) {
    printAllValues<RGB>() // prints RED, GREEN, BLUE
}
```
{kotlin-runnable="true"}

### 控制 DSL 中隐式接收者的作用域 {id=scope-control-for-implicit-receivers-in-dsls}

使用 [`@DslMarker`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-dsl-marker/index.html) 注解可以限制在 DSL 上下文中使用外层作用域的接收者。以经典的 [HTML 构建器示例](type-safe-builders.md)为例：

```kotlin
table {
    tr {
        td { + "Text" }
    }
}
```

在 Kotlin 1.0 中，传给 `td` 的 lambda 表达式可以访问三个隐式接收者，分别对应 `table`、`tr` 和 `td`。因此，代码可以调用一些在当前上下文中没有意义的方法，例如在 `td` 内调用 `tr`，将 `<tr>` 标签放入 `<td>` 中。

在 Kotlin 1.1 中，可以限制传给 `td` 的 lambda 表达式，使其只能访问 `td` 的隐式接收者上定义的方法。为此，请自定义一个带有 `@DslMarker` 元注解的注解，并将它应用于各标签类的基类。

详情请参阅[类型安全构建器文档](type-safe-builders.md)和 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/scope-control-for-implicit-receivers.md)。

### rem 运算符 {id=rem-operator}

`mod` 运算符现已弃用，请改用 `rem`。变更原因见[此问题](https://youtrack.jetbrains.com/issue/KT-14650)。

## 标准库 {id=standard-library}

### 将字符串转换为数值 {id=string-to-number-conversions}

`String` 类新增了一组将字符串转换为数值的扩展函数，例如 `String.toIntOrNull(): Int?` 和 `String.toDoubleOrNull(): Double?`。遇到无效数值时，它们会返回 `null`，避免抛出异常。

```kotlin
val port = System.getenv("PORT")?.toIntOrNull() ?: 80
```

此外，`Int.toString()`、`String.toInt()`、`String.toIntOrNull()` 等整数转换函数都新增了带有 `radix` 参数的重载，可以指定转换时使用的进制（2 至 36）。

### onEach()

`onEach` 是一个适用于集合和序列的实用扩展函数。它可以在链式操作中对每个元素执行某个操作，该操作可以有副作用。对可迭代对象使用时，它的行为与 `forEach` 类似，还会返回该对象本身。对序列使用时，它会返回一个包装原序列的新序列，在遍历元素时惰性地执行指定操作。

```kotlin
inputDir.walk()
        .filter { it.isFile && it.name.endsWith(".txt") }
        .onEach { println("Moving $it to $outputDir") }
        .forEach { moveFile(it, File(outputDir, it.toRelativeString(inputDir))) }
```

### also()、takeIf() 和 takeUnless() {id=also-takeif-and-takeunless}

这三个通用扩展函数适用于任何接收者。
 
与 `apply` 类似，`also` 会对接收者执行某些操作，再返回接收者本身。区别在于，`apply` 的代码块通过 `this` 访问接收者，而 `also` 的代码块通过 `it` 访问接收者，也可以为它指定其他名称。要避免遮蔽外层作用域的 `this` 时，`also` 很方便：

```kotlin
class Block {
    lateinit var content: String
}

//sampleStart
fun Block.copy() = Block().also {
    it.content = this.content
}
//sampleEnd

// using 'apply' instead
fun Block.copy1() = Block().apply {
    this.content = this@copy1.content
}

fun main(args: Array<String>) {
    val block = Block().apply { content = "content" }
    val copy = block.copy()
    println("Testing the content was copied:")
    println(block.content == copy.content)
}
```
{kotlin-runnable="true"}

`takeIf` 类似于针对单个值的 `filter`。它检查接收者是否满足谓词，满足时返回接收者本身，否则返回 `null`。结合 Elvis 运算符（`?:`）和提前返回，可以写出如下代码：

```kotlin
val outDirFile = File(outputDir.path).takeIf { it.exists() } ?: return false
// do something with existing outDirFile
```

```kotlin
fun main(args: Array<String>) {
    val input = "Kotlin"
    val keyword = "in"

//sampleStart
    val index = input.indexOf(keyword).takeIf { it >= 0 } ?: error("keyword not found")
    // do something with index of keyword in input string, given that it's found
//sampleEnd
    
    println("'$keyword' was found in '$input'")
    println(input)
    println(" ".repeat(index) + "^")
}
```
{kotlin-runnable="true"}

`takeUnless` 与 `takeIf` 的判断条件相反。接收者_不满足_谓词时返回接收者本身，否则返回 `null`。因此，上面的一个示例可以用 `takeUnless` 改写为：

```kotlin
val index = input.indexOf(keyword).takeUnless { it < 0 } ?: error("keyword not found")
```

使用可调用引用代替 lambda 表达式时，`takeUnless` 也很方便：

```kotlin
private fun testTakeUnless(string: String) {
//sampleStart
    val result = string.takeUnless(String::isEmpty)
//sampleEnd

    println("string = \"$string\"; result = \"$result\"")
}

fun main(args: Array<String>) {
    testTakeUnless("")
    testTakeUnless("abc")
}
```
{kotlin-runnable="true"}

### groupingBy()

使用此 API，可以按键对集合进行分组，同时对每组执行折叠操作。例如，可以统计以各个字母开头的单词数量：

```kotlin
fun main(args: Array<String>) {
    val words = "one two three four five six seven eight nine ten".split(' ')
//sampleStart
    val frequencies = words.groupingBy { it.first() }.eachCount()
//sampleEnd
    println("Counting first letters: $frequencies.")

    // The alternative way that uses 'groupBy' and 'mapValues' creates an intermediate map, 
    // while 'groupingBy' way counts on the fly.
    val groupBy = words.groupBy { it.first() }.mapValues { (_, list) -> list.size }
    println("Comparing the result with using 'groupBy': ${groupBy == frequencies}.")
}
```
{kotlin-runnable="true"}

### Map.toMap() 和 Map.toMutableMap() {id=maptomap-and-maptomutablemap}

使用这些函数可以方便地复制映射：

```kotlin
class ImmutablePropertyBag(map: Map<String, Any>) {
    private val mapCopy = map.toMap()
}
```

### Map.minus(key)

`plus` 运算符可以向只读映射中添加一个或多个键值对，生成新的映射。但以前没有同样简便的反向操作。要移除某个键，只能借助 `Map.filter()` 或 `Map.filterKeys()` 等较为间接的方式。现在可以使用 `minus` 运算符。它提供四个重载，分别接受单个键、键的集合、键的序列或键的数组。

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val map = mapOf("key" to 42)
    val emptyMap = map - "key"
//sampleEnd
    
    println("map: $map")
    println("emptyMap: $emptyMap")
}
```
{kotlin-runnable="true"}

### minOf() 和 maxOf() {id=minof-and-maxof}

对于两个或三个基本数值或 `Comparable` 对象，可以使用这两个函数找出其中的最小值和最大值。如果对象本身不可比较，可以使用这两个函数各自提供的重载，额外传入一个 `Comparator` 实例。

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val list1 = listOf("a", "b")
    val list2 = listOf("x", "y", "z")
    val minSize = minOf(list1.size, list2.size)
    val longestList = maxOf(list1, list2, compareBy { it.size })
//sampleEnd
    
    println("minSize = $minSize")
    println("longestList = $longestList")
}
```
{kotlin-runnable="true"}

### 类似数组构造函数的 List 创建函数 {id=array-like-list-instantiation-functions}

与 `Array` 构造函数类似，现在可以使用函数创建 `List` 和 `MutableList` 实例，并通过调用 lambda 表达式初始化每个元素：

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val squares = List(10) { index -> index * index }
    val mutable = MutableList(10) { 0 }
//sampleEnd

    println("squares: $squares")
    println("mutable: $mutable")
}
```
{kotlin-runnable="true"}

### Map.getValue()

`Map` 的这个扩展函数会返回指定键对应的值。若键不存在，则抛出异常并指出未找到的键。如果映射由 `withDefault` 创建，则会返回默认值，避免抛出异常。

```kotlin
fun main(args: Array<String>) {
//sampleStart    
    val map = mapOf("key" to 42)
    // returns non-nullable Int value 42
    val value: Int = map.getValue("key")

    val mapWithDefault = map.withDefault { k -> k.length }
    // returns 4
    val value2 = mapWithDefault.getValue("key2")

    // map.getValue("anotherKey") // <- this will throw NoSuchElementException
//sampleEnd
    
    println("value is $value")
    println("value2 is $value2")
}
```
{kotlin-runnable="true"}

### 抽象集合类 {id=abstract-collections}

实现 Kotlin 集合类时，可以将这些抽象类用作基类。只读集合可使用 `AbstractCollection`、`AbstractList`、`AbstractSet` 和 `AbstractMap`，可变集合可使用 `AbstractMutableCollection`、`AbstractMutableList`、`AbstractMutableSet` 和 `AbstractMutableMap`。在 JVM 上，这些抽象可变集合的大部分功能继承自 JDK 的抽象集合类。

### 数组操作函数 {id=array-manipulation-functions}

标准库新增了一组逐个处理数组元素的函数，支持比较（`contentEquals` 和 `contentDeepEquals`）、计算哈希码（`contentHashCode` 和 `contentDeepHashCode`）以及转换为字符串（`contentToString` 和 `contentDeepToString`）。JVM 和 JS 均支持这些函数。在 JVM 上，它们是 `java.util.Arrays` 中相应函数的别名。在 JS 上，Kotlin 标准库提供了相应实现。

```kotlin
fun main(args: Array<String>) {
//sampleStart
    val array = arrayOf("a", "b", "c")
    println(array.toString())  // JVM implementation: type-and-hash gibberish
    println(array.contentToString())  // nicely formatted as list
//sampleEnd
}
```
{kotlin-runnable="true"}

## JVM 后端 {id=jvm-backend}

### 支持 Java 8 字节码 {id=java-8-bytecode-support}

Kotlin 现在可以生成 Java 8 字节码。使用命令行选项 `-jvm-target 1.8`，或在 Maven 或 Gradle 中设置相应选项即可。目前该选项不会改变字节码的语义，特别是接口默认方法和 lambda 表达式的生成方式仍与 Kotlin 1.0 完全相同。我们计划在后续版本中进一步利用这一能力。

### 支持 Java 8 标准库 {id=java-8-standard-library-support}

Kotlin 现在提供单独的标准库版本，支持 Java 7 和 8 新增的 JDK API。如果需要使用新 API，请将常规的 `kotlin-stdlib` 替换为相应的 Maven 构件 `kotlin-stdlib-jre7` 或 `kotlin-stdlib-jre8`。它们是对 `kotlin-stdlib` 的小幅扩展，会将其作为传递依赖项引入项目。

### 在字节码中保留形参名 {id=parameter-names-in-the-bytecode}

Kotlin 现在支持在字节码中存储形参名。使用命令行选项 `-java-parameters` 即可启用。

### 常量内联 {id=constant-inlining}

编译器现在会将 `const val` 属性的值直接内联到使用该属性的位置。

### 闭包中的可变变量 {id=mutable-closure-variables}

lambda 表达式中用于捕获闭包可变变量的包装类不再含有 `volatile` 字段。这一变化提高了性能，但在极少数场景下可能引入新的竞态条件。如果受到影响，请自行同步对这些变量的访问。

### 支持 javax.script {id=javaxscript-support}

Kotlin 现已集成 [javax.script API](https://docs.oracle.com/javase/8/docs/api/javax/script/package-summary.html)（JSR-223）。该 API 可以在运行时执行代码片段：

```kotlin
val engine = ScriptEngineManager().getEngineByExtension("kts")!!
engine.eval("val x = 3")
println(engine.eval("x + 2"))  // Prints out 5
```

更完整的用法请参阅[使用此 API 的示例项目](https://github.com/JetBrains/kotlin/tree/1.1.0/libraries/examples/kotlin-jsr223-local-example)。

### kotlin.reflect.full

为[支持 Java 9 做准备](https://blog.jetbrains.com/kotlin/2017/01/kotlin-1-1-whats-coming-in-the-standard-library/)，`kotlin-reflect.jar` 库中的扩展函数和扩展属性已移至 `kotlin.reflect.full` 包。旧包（`kotlin.reflect`）中的名称已弃用，将在 Kotlin 1.2 中移除。核心反射接口（例如 `KClass`）属于 Kotlin 标准库，独立于 `kotlin-reflect`，不受此次迁移影响。

## JavaScript 后端 {id=javascript-backend}

### 统一标准库 {id=unified-standard-library}

现在，编译为 JavaScript 的代码可以使用 Kotlin 标准库中更多的功能。其中，集合类（如 `ArrayList`、`HashMap`）、异常类（如 `IllegalArgumentException`）以及 `StringBuilder`、`Comparator` 等重要类型现在都在 `kotlin` 包中定义。在 JVM 上，这些名称是相应 JDK 类的类型别名。在 JS 上，这些类由 Kotlin 标准库实现。

### 改进代码生成 {id=better-code-generation}

JavaScript 后端生成的代码现在有更多部分可以进行静态检查，方便压缩器、优化器和代码检查器等 JS 工具处理。

### external 修饰符 {id=the-external-modifier}

如果要在 Kotlin 中以类型安全的方式访问用 JavaScript 实现的类，可以使用 `external` 修饰符编写 Kotlin 声明（Kotlin 1.0 使用的是 `@native` 注解）。与 JVM 目标平台不同，JS 目标平台允许对类和属性使用 `external` 修饰符。例如，可以这样声明 DOM 的 `Node` 类：

```kotlin
external class Node {
    val firstChild: Node

    fun appendChild(child: Node): Node

    fun removeChild(child: Node): Node

    // etc
}
```

### 改进导入处理 {id=improved-import-handling}

现在可以更准确地描述要从 JavaScript 模块导入的声明。在外部声明上添加 `@JsModule("<module-name>")` 注解后，编译器会根据模块系统（CommonJS 或 AMD）正确导入该声明。例如，使用 CommonJS 时会通过 `require(...)` 函数导入。如果希望既可以将声明作为模块导入，也可以将其作为 JavaScript 全局对象使用，请添加 `@JsNonModule` 注解。

例如，可以这样将 jQuery 导入 Kotlin 模块：

```kotlin
external interface JQuery {
    fun toggle(duration: Int = definedExternally): JQuery
    fun click(handler: (Event) -> Unit): JQuery
}

@JsModule("jquery")
@JsNonModule
@JsName("$")
external fun jquery(selector: String): JQuery
```

此时，jQuery 会作为名为 `jquery` 的模块导入，也可以作为全局对象 `$` 使用，具体取决于 Kotlin 编译器配置的模块系统。

在应用中可以这样使用这些声明：

```kotlin
fun main(args: Array<String>) {
    jquery(".toggle-button").click {
        jquery(".toggle-panel").toggle(300)
    }
}
```