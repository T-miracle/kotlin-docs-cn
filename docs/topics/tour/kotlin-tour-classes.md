[//]: # (title: 初级：类)

<no-index/>


Kotlin 通过类和对象支持面向对象编程。你可以用对象存储数据，在类中统一声明这些对象共有的特征。这样，每次创建新对象时就不必重复声明这些特征。

要声明一个类，请使用 `class` 关键字：

```kotlin
class Customer
```

## 属性 {id=properties}

属性用来描述对象的特征。你可以在以下两个位置声明属性：

* 在类名后的圆括号 `()` 中。
```kotlin
class Contact(val id: Int, var email: String)
```

* 在花括号 `{}` 括起来的类体中。
```kotlin
class Contact(val id: Int, var email: String) {
    val category: String = ""
}
```

除非需要在创建实例后给属性重新赋值，否则建议使用 `val` 声明只读属性。

你也可以在圆括号中声明不带 `val` 或 `var` 的构造参数。这些参数不会自动成为属性，因此不能通过创建好的实例访问它们。

> * 类名、圆括号 `()` 中的构造参数等构成**类头**。
> * 声明类的构造参数时，可以使用[尾随逗号](coding-conventions.md#trailing-commas)。
>
{style="note"}

与函数参数类似，类属性也可以有默认值：
```kotlin
class Contact(val id: Int, var email: String = "example@gmail.com") {
    val category: String = "work"
}
```

## 创建实例 {id=create-instance}

要创建一个类的**实例**（即对象），需要调用这个类的**构造函数**。

默认情况下，Kotlin 使用类头中声明的参数生成主构造函数。

例如：
```kotlin
class Contact(val id: Int, var email: String)

fun main() {
    val contact = Contact(1, "mary@gmail.com")
}
```
{kotlin-runnable="true" id="kotlin-tour-class-create-instance"}

在这个例子中：

* `Contact` 是一个类。
* `contact` 是 `Contact` 类的一个实例。
* `id` 和 `email` 是属性。
* 创建 `contact` 时，主构造函数接收 `id` 和 `email` 的值。

Kotlin 类可以有多个构造函数，包括你自己定义的构造函数。
要了解更多关于如何声明多个构造函数的信息，请参见 [构造函数](classes.md#constructors-and-initializer-blocks)。

## 访问属性 {id=access-properties}

要访问实例的属性，先写实例名，再写点号 `.` 和属性名：

```kotlin
class Contact(val id: Int, var email: String)

fun main() {
    val contact = Contact(1, "mary@gmail.com")
    
    // 打印属性 email 的值
    println(contact.email)           
    // mary@gmail.com

    // 更新属性 email 的值
    contact.email = "jane@gmail.com"
    
    // 打印属性 email 的新值
    println(contact.email)           
    // jane@gmail.com
}
```
{kotlin-runnable="true" id="kotlin-tour-access-property"}

> 要在字符串中插入属性值，可以使用字符串模板（`$`）。
> 例如：
> ```kotlin
> println("他们的电子邮件地址是：${contact.email}")
> ```
>
{style="tip"}

## 成员函数 {id=member-functions}

除了用属性描述对象的特征，还可以用成员函数定义对象的行为。

在 Kotlin 中，成员函数必须在类体内声明。
要调用实例的成员函数，先写实例名，再写点号 `.` 和函数调用。例如：

```kotlin
class Contact(val id: Int, var email: String) {
    fun printId() {
        println(id)
    }
}

fun main() {
    val contact = Contact(1, "mary@gmail.com")
    // 调用成员函数 printId()
    contact.printId()           
    // 1
}
```
{kotlin-runnable="true" id="kotlin-tour-member-function"}

## 数据类 {id=data-classes}

Kotlin 的**数据类**特别适合存储数据。除了普通类的功能，数据类还提供了一些由编译器自动生成的成员函数。借助这些函数，你可以用易读的格式打印实例、比较实例或复制实例，无需为每个类重复编写相同的代码。

要声明数据类，请使用关键字 `data`：

```kotlin
data class User(val name: String, val id: Int)
```

Kotlin 编译器生成这些成员函数时，只考虑[主构造函数](classes.md#primary-constructor)中声明的属性。类体中声明的属性不会参与这些函数的计算。

数据类常用的自动生成的成员函数如下：

| **函数**            | **描述**                        |
|-------------------|-------------------------------|
| `toString()` | 返回描述实例及其属性的可读字符串。 |
| `equals()` 或 `==` | 比较两个实例是否相等。 |
| `copy()` | 复制实例，可以为部分属性指定新值。 |

参见以下章节以了解如何使用每个函数：

* [打印为字符串](#print-as-string)
* [比较实例](#compare-instances)
* [复制实例](#copy-instance)

### 打印为字符串 {id=print-as-string}

要以易读的形式打印实例，可以显式调用 `toString()` 函数，也可以让 `println()` 或 `print()` 自动调用 `toString()`：

```kotlin
data class User(val name: String, val id: Int)

fun main() {
    //sampleStart
    val user = User("Alex", 1)
    
    // 自动调用 toString() 函数，使输出易于阅读
    println(user)            
    // User(name=Alex, id=1)
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-data-classes-print-string"}

这在调试或创建日志时特别有用。

### 比较实例 {id=compare-instances}

可以使用相等运算符 `==` 比较数据类的实例：

```kotlin
data class User(val name: String, val id: Int)

fun main() {
    //sampleStart
    val user = User("Alex", 1)
    val secondUser = User("Alex", 1)
    val thirdUser = User("Max", 2)

    // 比较 user 和 secondUser
    println("user == secondUser: ${user == secondUser}") 
    // user == secondUser: true
    
    // 比较 user 和 thirdUser
    println("user == thirdUser: ${user == thirdUser}")   
    // user == thirdUser: false
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-data-classes-compare-instances"}

### 复制实例 {id=copy-instance}

调用实例的 `copy()` 函数，可以创建一个具有相同主构造属性值的新实例。

如果希望副本的某些属性具有不同的值，可以在调用 `copy()` 时传入相应的实参。

例如：

```kotlin
data class User(val name: String, val id: Int)

fun main() {
    //sampleStart
    val user = User("Alex", 1)

    // 创建 user 的精确副本
    println(user.copy())       
    // User(name=Alex, id=1)

    // 创建一个 name 为 "Max" 的 user 副本
    println(user.copy("Max"))  
    // User(name=Max, id=1)

    // 创建一个 id 为 3 的 user 副本
    println(user.copy(id = 3)) 
    // User(name=Alex, id=3)
    //sampleEnd
}
```
{kotlin-runnable="true" id="kotlin-tour-data-classes-copy-instance"}

通过复制创建新实例，可以避免直接修改原实例的属性，减少对其他代码的影响。请注意，`copy()` 执行的是浅复制。如果属性引用了可变对象，原实例和副本仍会共享该对象。

有关数据类的更多信息，请参见 [数据类](data-classes.md)。

初级之旅的最后一章将介绍 Kotlin 的[空安全](kotlin-tour-null-safety.md)。

## 练习 {id=实践 completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="声明数据类" id="classes-exercise-1">

定义数据类 `Employee`，包含姓名和薪资两个属性。请将薪资声明为可变属性，方便年末加薪。`main` 函数演示了这个数据类的用法。

```kotlin
// 在这里写下你的代码

fun main() {
    val emp = Employee("Mary", 20)
    println(emp)
    emp.salary += 10
    println(emp)
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/EmployeeTest.kt" validate="false" id="kotlin-tour-classes-exercise-1"}

```kotlin
data class Employee(val name: String, var salary: Int)

fun main() {
    val emp = Employee("Mary", 20)
    println(emp)
    emp.salary += 10
    println(emp)
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/EmployeeTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-classes-solution-1"}

</def>
<def title="声明嵌套数据类" id="classes-exercise-2">

补充必要的数据类声明，让下面的代码可以通过编译。

```kotlin
data class Person(val name: Name, val address: Address, val ownsAPet: Boolean = true)
// 在这里写下你的代码
// data class Name(...)

fun main() {
    val person = Person(
        Name("John", "Smith"),
        Address("123 Fake Street", City("Springfield", "US")),
        ownsAPet = false
    )
    println(person)
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/PersonTest.kt" validate="false" id="kotlin-tour-classes-exercise-2"}

```kotlin
data class Person(val name: Name, val address: Address, val ownsAPet: Boolean = true)
data class Name(val first: String, val last: String)
data class Address(val street: String, val city: City)
data class City(val name: String, val countryCode: String)

fun main() {
    val person = Person(
        Name("John", "Smith"),
        Address("123 Fake Street", City("Springfield", "US")),
        ownsAPet = false
    )
    println(person)
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/PersonTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-classes-solution-2"}

</def>
<def title="用类随机生成员工信息" id="classes-exercise-3">

为了测试代码，你需要一个随机生成员工信息的工具。请定义一个 `RandomEmployeeGenerator` 类，在类内保存一个固定的备选姓名列表。在类头中设置薪资的下限和上限，在类体中定义 `generateEmployee()` 函数。`main` 函数演示了这个类的用法。

> 在这个练习中，你会通过导入声明使用 [`Random.nextInt()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.random/-random/next-int.html) 函数。
> 详情请参阅[包和导入](packages.md)。
>
{style="tip"}

<deflist collapsible="true" id="kotlin-tour-classes-exercise-3-hint-1">
    <def title="提示 1">
        列表的扩展函数 <a href="https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/random.html"><code>.random()</code></a> 会随机返回列表中的一个元素。
    </def>
</deflist>

<deflist collapsible="true" id="kotlin-tour-classes-exercise-3-hint-2">
    <def title="提示 2">
        <code>Random.nextInt(from = ..., until = ...)</code> 会返回一个随机的 <code>Int</code> 值，范围包含下限，但不包含上限。
    </def>
</deflist>

```kotlin
import kotlin.random.Random

data class Employee(val name: String, var salary: Int)

// 在这里写下你的代码

fun main() {
    val empGen = RandomEmployeeGenerator(10, 30)
    println(empGen.generateEmployee())
    println(empGen.generateEmployee())
    println(empGen.generateEmployee())
    empGen.minSalary = 50
    empGen.maxSalary = 100
    println(empGen.generateEmployee())
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/RandomEmployeeGeneratorTest.kt" validate="false" id="kotlin-tour-classes-exercise-3"}

```kotlin
import kotlin.random.Random

data class Employee(val name: String, var salary: Int)

class RandomEmployeeGenerator(var minSalary: Int, var maxSalary: Int) {
    val names = listOf("John", "Mary", "Ann", "Paul", "Jack", "Elizabeth")
    fun generateEmployee() =
        Employee(names.random(),
            Random.nextInt(from = minSalary, until = maxSalary))
}

fun main() {
    val empGen = RandomEmployeeGenerator(10, 30)
    println(empGen.generateEmployee())
    println(empGen.generateEmployee())
    println(empGen.generateEmployee())
    empGen.minSalary = 50
    empGen.maxSalary = 100
    println(empGen.generateEmployee())
}
```
{kotlin-runnable="true" kotlin-target-platform="exercise" kotlin-hidden-files="ExerciseUtils.kt,tour/basics/RandomEmployeeGeneratorTest.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考答案" id="kotlin-tour-classes-solution-3"}

</def>
</deflist>

<seealso></seealso>

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="kotlin-tour-functions.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="kotlin-tour-null-safety.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>
