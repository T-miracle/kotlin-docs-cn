[//]: # (title: 初级：空安全)

<no-index/>


在 Kotlin 中，可以用 `null` 表示某个值缺失或尚未设置。你已经在[集合](kotlin-tour-collections.md#kotlin-tour-map-no-key)一章中见过这样的例子。用不存在的键查询映射时，就会得到 `null`。这种表示方式很方便，但如果代码没有考虑空值，就可能出错。

Kotlin 提供了空安全机制，能在编译时发现许多潜在的空值问题。

借助空安全机制，你可以：

* 明确声明哪些值可以为 `null`。
* 检查某个值是否为 `null`。
* 使用安全调用访问可能为 `null` 的对象的属性或调用其方法。
* 指定遇到 `null` 时要执行的操作。

## 可空类型 {id=nullable-types}

在 Kotlin 中，默认情况下类型不允许值为 `null`。要允许空值，请在类型名后加上 `?`，将其声明为**可空类型**。

例如：

```kotlin
fun main() {
    // neverNull 具有 String 类型
    var neverNull: String = "This can't be null"

    // 会抛出编译错误
    neverNull = null

    // nullable 具有可空 String 类型
    var nullable: String? = "You can keep a null here"

    // 这没问题
    nullable = null

    // 默认情况下，null 值是不被接受的
    var inferredNonNull = "The compiler assumes non-nullable"

    // 会抛出编译错误
    inferredNonNull = null

    // notNull 不接受 null 值
    fun strLength(notNull: String): Int {                 
        return notNull.length
    }

    println(strLength(neverNull)) // 18
    println(strLength(nullable))  // 会抛出编译错误
}
```
{kotlin-runnable="true" validate="false" id="kotlin-tour-nullable-type"}

> `length` 是 [`String`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-string/) 类的一个属性，表示字符串中 UTF-16 代码单元的数量。
>
{style="tip"}

## 检查 `null` 值 {id=check-for-null-values}

你可以在条件表达式中检查某个值是否为 `null`。在下面的例子中，`describeString()` 函数使用 `if` 检查 `maybeString` 是否非空且 `length` 大于零：

```kotlin
fun describeString(maybeString: String?): String {
    if (maybeString != null && maybeString.length > 0) {
        return "String of length ${maybeString.length}"
    } else {
        return "Empty or null string"
    }
}

fun main() {
    val nullString: String? = null
    println(describeString(nullString))
    // Empty or null string
}
```
{kotlin-runnable="true" id="kotlin-tour-check-nulls"}

## 使用安全调用 {id=use-safe-calls}

如果对象可能为 `null`，可以使用安全调用运算符 `?.` 访问它的属性。如果对象为 `null`，表达式就会直接返回 `null`，否则返回该属性的值。

在下面的例子中，`lengthString()` 函数使用安全调用来返回字符串的长度或 `null`：

```kotlin
fun lengthString(maybeString: String?): Int? = maybeString?.length

fun main() { 
    val nullString: String? = null
    println(lengthString(nullString))
    // null
}
```
{kotlin-runnable="true" id="kotlin-tour-safe-call-property"}

> 可以将多个安全调用串联起来。如果链中的某个接收者为 `null`，整个表达式就会返回 `null`，避免抛出异常。
> 例如：
>
> ```kotlin
>   person.company?.address?.country
> ```
>
{style="tip"}

也可以用安全调用运算符调用扩展函数或成员函数。它会先检查接收者是否为 `null`。如果为 `null`，就会跳过调用并返回 `null`。

在下面的例子中，`nullString` 为 `null`，因此程序会跳过对 [`.uppercase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/uppercase.html) 的调用，表达式的结果为 `null`：

```kotlin
fun main() {
    val nullString: String? = null
    println(nullString?.uppercase())
    // null
}
```
{kotlin-runnable="true" id="kotlin-tour-safe-call-function"}

## 使用 Elvis 运算符 {id=use-elvis-operator}

你可以使用 **Elvis 运算符** `?:` 提供默认值。在运算符左侧写上要检查的表达式，右侧写上默认值。如果左侧的值为 `null`，就返回右侧的默认值，否则返回左侧的值。

在下面的例子中，`nullString` 为 `null`，因此通过安全调用访问 `length` 属性的结果也是 `null`。这时 Elvis 运算符返回 `0`：

```kotlin
fun main() {
    val nullString: String? = null
    println(nullString?.length ?: 0)
    // 0
}
```
{kotlin-runnable="true" id="kotlin-tour-elvis-operator"}

详情请参阅[空安全](null-safety.md)。

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true">
<def title="计算员工薪资" id="null-safety-basics-exercise-1">

函数 `employeeById` 可以查询公司的员工数据库。它的返回类型是 `Employee?`，因此结果可能为 `null`。请编写一个函数，根据员工的 `id` 返回其薪资。如果数据库中没有这名员工，就返回 `0`。

```kotlin
data class Employee (val name: String, var salary: Int)

fun employeeById(id: Int) = when(id) {
    1 -> Employee("Mary", 20)
    2 -> null
    3 -> Employee("John", 21)
    4 -> Employee("Ann", 23)
    else -> null
}

fun salaryById(id: Int): Int = TODO() // Write your code here

fun main() {
    println((1..5).sumOf { id -> salaryById(id) })
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/SalaryByIdTest.kt" validate="false" id="kotlin-tour-null-safety-exercise"}

```kotlin
data class Employee (val name: String, var salary: Int)

fun employeeById(id: Int) = when(id) {
    1 -> Employee("Mary", 20)
    2 -> null
    3 -> Employee("John", 21)
    4 -> Employee("Ann", 23)
    else -> null
}

fun salaryById(id: Int): Int = employeeById(id)?.salary ?: 0

fun main() {
    println((1..5).sumOf { id -> salaryById(id) })
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/SalaryByIdTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-null-safety-solution"}

</def>
</deflist>

## 下一步是什么？

恭喜你完成了 Kotlin 初级之旅！接下来，你可以通过中级之旅进一步学习 Kotlin：

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-classes.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-intermediate-extension-functions.md" mode="classic" icon="arrow-right" icon-position="right">开始中级 Kotlin 之旅</a>
  </li>
</list>
