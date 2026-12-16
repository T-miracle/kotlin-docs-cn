[//]: # (title: Kotlin 惯用写法)

本文汇集了一些常用的 Kotlin 写法。欢迎提交拉取请求，分享你喜欢的写法。

## 创建数据传输对象（DTO、POJO、POCO） {id=dtos-pojospocos}

```kotlin
data class Customer(val name: String, val email: String)
```

编译器为 `Customer` 类生成以下成员：

* 所有属性的 getter，以及 `var` 属性的 setter
* `equals()`
* `hashCode()`
* `toString()`
* `copy()`
* `component1()`、`component2()` 等，对应于所有属性（参见[数据类](data-classes.md)）

## 函数参数的默认值

```kotlin
fun foo(a: Int = 0, b: String = "") { ... }
```

## 过滤列表

```kotlin
val positives = list.filter { x -> x > 0 }
```

还可以简写为：

```kotlin
val positives = list.filter { it > 0 }
```

了解 [Java 和 Kotlin 在过滤列表方面的区别](java-to-kotlin-collections-guide.md#filter-elements)。

## 检查集合中元素是否存在

```kotlin
if ("john@example.com" in emailsList) { ... }

if ("jane@example.com" !in emailsList) { ... }
```

## 字符串插值

```kotlin
println("Name $name")
```

了解 [Java 和 Kotlin 在拼接字符串方面的区别](java-to-kotlin-idioms-strings.md#concatenate-strings)。

## 安全地读取标准输入 {id=read-standard-input-safely}

```kotlin
// 读取字符串，如果输入无法转换为整数，则返回 null。例如：Hi there!
val wrongInt = readln().toIntOrNull()
println(wrongInt)
// null

// 读取可以转换为整数的字符串，并返回整数。例如：13
val correctInt = readln().toIntOrNull()
println(correctInt)
// 13
```

有关更多信息，请参见 [读取标准输入](read-standard-input.md)。

## 实例检查 {id=instance-checks}

```kotlin
when (x) {
    is Foo -> ...
    is Bar -> ...
    else   -> ...
}
```

## 只读列表

```kotlin
val list = listOf("a", "b", "c")
```
## 只读映射

```kotlin
val map = mapOf("a" to 1, "b" to 2, "c" to 3)
```

## 访问映射条目

```kotlin
println(map["key"])
map["key"] = value
```

## 遍历映射或键值对列表 {id=遍历映射或键值对列表}

```kotlin
for ((k, v) in map) {
    println("$k -> $v")
}
```

`k` 和 `v` 可以是任何方便的名称，比如 `name` 和 `age`。

## 迭代一个区间

```kotlin
for (i in 1..100) { ... }  // includes 100
for (i in 1..<100) { ... } // excludes 100
for (x in 2..10 step 2) { ... }
for (x in 10 downTo 1) { ... }
(1..10).forEach { ... }
```

## 延迟属性

```kotlin
val p: String by lazy { // 该值仅在第一次访问时计算
    // 计算字符串
}
```

## 扩展函数 {id=扩展功能}

```kotlin
fun String.spaceToCamelCase() { ... }

"Convert this to camelcase".spaceToCamelCase()
```

## 创建单例

```kotlin
object Resource {
    val name = "Name"
}
```

## 使用内联值类实现类型安全的值 {id=use-inline-value-classes-for-type-safe-values}

```kotlin
@JvmInline
value class EmployeeId(private val id: String)

@JvmInline
value class CustomerId(private val id: String)
```

如果你不小心混淆了 `EmployeeId` 和 `CustomerId`，将会触发编译错误。

> `@JvmInline` 注解仅用于 JVM 后端。
>
{style="note"}

## 实例化抽象类 {id=instantiate-an-abstract-class}

```kotlin
abstract class MyAbstractClass {
    abstract fun doSomething()
    abstract fun sleep()
}

fun main() {
    val myObject = object : MyAbstractClass() {
        override fun doSomething() {
            // ...
        }

        override fun sleep() { // ...
        }
    }
    myObject.doSomething()
}
```

## 值非空时的简写 {id=if-not-null简写}

```kotlin
val files = File("Test").listFiles()

println(files?.size) // 如果文件不为空，则打印大小
```

## 值为空时提供默认值 {id=if-not-null-else}

```kotlin
val files = File("Test").listFiles()

// 对于简单的备用值：
println(files?.size ?: "empty") // 如果 `files` 为 null，则打印 "empty"。

// 要在代码块中计算更复杂的备用值，请使用 `run`。
val filesSize = files?.size ?: run { 
    val someSize = getSomeSize()
    someSize * 2
}
println(filesSize)
```

## 值为空时执行表达式 {id=execute-an-expression-if-null}

```kotlin
val values = ...
val email = values["email"] ?: throw IllegalStateException("Email is missing!")
```

## 获取可能为空的集合的第一个元素

```kotlin
val emails = ... // 可能是空的集合
val mainEmail = emails.firstOrNull() ?: ""
```

了解 [Java 和 Kotlin 在获取首个元素方面的区别](java-to-kotlin-collections-guide.md#get-the-first-and-the-last-items-of-a-possibly-empty-collection)。

## 值非空时执行语句 {id=非空执行语句}

```kotlin
val value = ...

value?.let {
    ... // 如果不为空则执行此块
}
```

## 仅转换非空值 {id=映射可空值If-not-null转换}

```kotlin
val value = ...

val mapped = value?.let { transformValue(it) } ?: defaultValue 
// 如果值或转换结果为 null，则返回 defaultValue。
```

## 返回 when 表达式

```kotlin
fun transform(color: String): Int {
    return when (color) {
        "Red" -> 0
        "Green" -> 1
        "Blue" -> 2
        else -> throw IllegalArgumentException("Invalid color param value")
    }
}
```

## try-catch 表达式

```kotlin
fun test() {
    val result = try {
        count()
    } catch (e: ArithmeticException) {
        throw IllegalStateException(e)
    }

    // 处理结果
}
```

## if 表达式

```kotlin
val y = if (x == 1) {
    "one"
} else if (x == 2) {
    "two"
} else {
    "other"
}
```

## 返回 Unit 类型的方法的构建器风格用法

```kotlin
fun arrayOfMinusOnes(size: Int): IntArray {
    return IntArray(size).apply { fill(-1) }
}
```

## 单表达式函数

```kotlin
fun theAnswer() = 42
```

这相当于

```kotlin
fun theAnswer(): Int {
    return 42
}
```

将单表达式函数与其他惯用写法结合起来，可以进一步简化代码。例如，配合 `when` 表达式使用：

```kotlin
fun transform(color: String): Int = when (color) {
    "Red" -> 0
    "Green" -> 1
    "Blue" -> 2
    else -> throw IllegalArgumentException("Invalid color param value")
}
```

## 在一个对象实例上调用多个方法（with）

```kotlin
class Turtle {
    fun penDown()
    fun penUp()
    fun turn(degrees: Double)
    fun forward(pixels: Double)
}

val myTurtle = Turtle()
with(myTurtle) { // 画一个100像素的正方形
    penDown()
    for (i in 1..4) {
        forward(100.0)
        turn(90.0)
    }
    penUp()
}
```

## 配置对象的属性（apply）

```kotlin
val myRectangle = Rectangle().apply {
    length = 4
    breadth = 5
    color = 0xFAFAFA
}
```

如果对象的构造函数没有提供某些属性对应的参数，就可以用这种方式设置这些属性。

## Java 7 的 try-with-resources

```kotlin
val stream = Files.newInputStream(Paths.get("/some/file.txt"))
stream.buffered().reader().use { reader ->
    println(reader.readText())
}
```

## 需要泛型类型信息的泛型函数

```kotlin
//  public final class Gson {
//     ...
//     public <T> T fromJson(JsonElement json, Class<T> classOfT) throws JsonSyntaxException {
//     ...

inline fun <reified T: Any> Gson.fromJson(json: JsonElement): T = this.fromJson(json, T::class.java)
```

## 交换两个变量

```kotlin
var a = 1
var b = 2
a = b.also { b = a }
```

## 将代码标记为不完整 (TODO)

Kotlin 标准库中的 `TODO()` 函数总是抛出 `NotImplementedError`。
它的返回类型是 `Nothing`，因此即使还不清楚此处需要什么类型，也可以使用它。
另一个重载可以接受一个说明原因的参数：

```kotlin
fun calcTaxes(): BigDecimal = TODO("Waiting for feedback from accounting")
```

IntelliJ IDEA 的 Kotlin 插件能识别 `TODO()`，并在 TODO 工具窗口中自动列出相应的代码位置。

## 下一步 {id=下一步是什么}

* 用 Kotlin 惯用写法解答 [Advent of Code 谜题](advent-of-code.md)。
* 了解如何[在 Java 和 Kotlin 中执行常见的字符串操作](java-to-kotlin-idioms-strings.md)。
* 了解如何[在 Java 和 Kotlin 中执行常见的集合操作](java-to-kotlin-collections-guide.md)。
* 学习如何[在 Java 和 Kotlin 中处理可空性](java-to-kotlin-nullability-guide.md)。
