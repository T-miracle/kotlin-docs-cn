[//]: # (title: 数据类)

<web-summary>了解如何在 Kotlin 中使用数据类、编译器会自动生成哪些成员，以及何时应为数据定义专门的类而非直接使用 Pair 或 Triple。</web-summary>

**数据类**让你更方便地处理类中保存的数据。它体现了面向数据编程的思路，即用简单的数据结构保存值，用独立的函数处理这些数据。你可以用数据类表示需要存储或在程序的不同部分之间传递的值，例如以下几类数据。

* 从数据库或服务器响应中获取的用户资料等实体。
* 用户界面中的点、尺寸或颜色。
* 系统中某个命令或事件的描述。
* 包含多个值的结果，例如除法的商和余数。

与[普通类](classes.md)相比，数据类更关注实例保存的**数据**。这体现在编译器为数据类[自动生成的函数](#generated-functions)中。打印实例时，默认会显示主构造函数中声明的所有属性。比较相等性时，只要同一数据类的两个实例的这些属性都相等，它们就被视为相等。

与普通类一样，数据类的实例也是对象。数据类类型的变量保存对实例的引用。Kotlin 不保证实例在栈上还是堆上分配，数据类也不等同于结构体或值类型。如果只需包装一个值，并希望编译器在条件允许时省去对象分配，可以使用[内联值类](inline-classes.md)。

## 声明数据类 {id=declare-a-data-class}

在 `class` 前加上 `data` 关键字，并将要保存的数据声明为主构造函数的属性参数，就能定义一个数据类。

```kotlin
data class User(val name: String, val age: Int)
```

为了使自动生成的函数行为一致、含义明确，数据类必须满足以下要求。

* 主构造函数必须至少有一个参数。
* 主构造函数的所有参数都必须标记为 `val` 或 `var`。
* 数据类始终是 `final` 的，因此[不能被继承](#inheritance)。
* 不能自行实现编译器负责生成的 `componentN()` 和 `copy()` 函数。你仍然可以编写自己的 `equals()`、`hashCode()` 和 `toString()` 函数，取代对应的[自动生成的实现](#generated-functions)。

创建数据类实例的方式与其他[类](classes.md)相同。可以按构造函数参数的声明顺序传入实参，也可以使用具名实参按任意顺序传入，例如 `User(age = 35, name = "Jane")`。

和普通类一样，数据类的构造函数参数也可以有默认值，调用时可以省略相应的实参。还可以添加次构造函数，根据其他输入构造数据，再委托给主构造函数。

```kotlin
data class Point(val x: Int = 0, val y: Int = 0) {
    // Creates a point from a pair of values
    constructor(pair: Pair<Int, Int>) : this(pair.first, pair.second)
}

fun main() {
    println(Point())
    // Point(x=0, y=0)
    println(Point(y = 5))
    // Point(x=0, y=5)
}
```
{kotlin-runnable="true"}

> 在 JVM 上，如果希望编译器自动生成无参构造函数，请为主构造函数中的所有属性参数指定默认值。
>
> ```kotlin
> data class User(val name: String = "", val age: Int = 0)
> ```
>
> 详见[构造函数和初始化块](classes.md#constructors-and-initializer-blocks)。
>
{style="note"}

你还可以像在普通类中一样，添加函数、计算属性等其他成员，并在 `init` 块中校验数据。

```kotlin
data class User(val name: String, val age: Int) {
    init {
        require(age >= 0) { "Age must not be negative" }
    }

    val isAdult: Boolean
        get() = age >= 18

    fun greet() = "Hello, $name!"
}
```

[自动生成的函数](#generated-functions)只使用主构造函数中声明的[属性](#properties)。

你也可以在其他文件中为数据类声明[扩展函数](extensions.md#extension-functions)，例如 `fun User.canVote(): Boolean = age >= 18`。

## 自动生成的函数 {id=generated-functions}

下表列出了编译器会为数据类自动生成的成员。

| 成员 | 说明 |
|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`equals()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-any/equals.html) | 如果另一个实例的类型相同，且主构造函数声明的所有属性都对应相等，则返回 `true`。`==` 运算符基于此函数进行比较。 |
| [`hashCode()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-any/hash-code.html) | 根据主构造函数声明的属性计算并返回哈希码，让实例可以用作集合的元素或映射的键。 |
| [`toString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-any/to-string.html) | 返回包含类名和主构造函数所声明属性的字符串，例如 `User(name=John, age=42)`。 |
| [`copy()`](#copying) | 返回一个新实例。通过实参指定的属性使用传入的值，其他主构造函数属性沿用原值。 |
| [`componentN()`](destructuring-declarations.md) | 返回指定位置上属性的值，支持[按位置解构声明](#destructuring)。 |

下面的简短示例展示了这些函数的用法。

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    val u1 = User("John", 42)
    val u2 = u1.copy(age = 43)

    // Prints the instance with the toString() function
    println(u1)
    // User(name=John, age=42)

    // Compares instances using equals() and destructures the copy with componentN() functions
    println(u1 == User("John", 42))
    // true
    [val name, val age] = u2
    println("$name is $age")
    // John is 43
}
```
{kotlin-runnable="true"}

> 自动生成的 `equals()`、`hashCode()` 和 `toString()` 会递归处理主构造函数中声明的属性。如果实例相互引用，这些函数可能无限递归，最终引发 `StackOverflowError`。
>
> 对于图、双向链表或带父节点引用的树等可能出现循环引用的数据结构，可以将关联关系与数据分开保存，例如通过标识符关联，也可以改用普通类，自行实现这些函数以避免无限递归。
>
{style="warning"}

### 属性 {id=properties}

编译器生成函数时只考虑主构造函数中声明的属性。如果希望某个属性不参与这些函数的操作，请将它声明在类体中。

```kotlin
data class Person(val name: String) {
    var age: Int = 0
}
```

在下面的示例中，编译器只使用 `name` 属性生成 `toString()`、`equals()`、`hashCode()` 和 `copy()`，也只生成一个分量函数 `component1()`。由于 `age` 在类体中声明，`equals()` 比较时会忽略它。因此，即使两个 `Person` 对象的 `age` 不同，只要 `name` 相同，它们就相等。

```kotlin
data class Person(val name: String) {
    var age: Int = 0
}

fun main() {
    val person1 = Person("John")
    val person2 = Person("John")
    person1.age = 10
    person2.age = 20

    println("person1 == person2: ${person1 == person2}")
    // person1 == person2: true

    println("person1 with age ${person1.age}: ${person1}")
    // person1 with age 10: Person(name=John)

    println("person2 with age ${person2.age}: ${person2}")
    // person2 with age 20: Person(name=John)
}
```
{kotlin-runnable="true"}

> 在数据类的主构造函数中，优先使用 `val` 声明属性。状态不变的实例更容易管理，用作集合元素或映射的键时，`hashCode()` 也能保持稳定。要更改某个值，可以用 [`copy()` 函数](#copying)创建新实例。
>
{style="tip"}

#### 私有属性 {id=private-properties}

主构造函数中的属性可以是 `private` 的。编译器生成的函数仍会使用它。`toString()` 会输出它的值，`equals()` 和 `hashCode()` 会将它纳入计算，`copy()` 也接受对应的具名实参。只有相应的 `componentN()` 函数会变为私有。

```kotlin
data class Secret(val id: Int, private val token: String)

fun main() {
    val secret = Secret(1, "abc")

    // The private property is part of the generated toString()
    println(secret)
    // Secret(id=1, token=abc)

    // ... and of the generated equals() and hashCode()
    println(secret == Secret(1, "abc"))
    // true

    // copy() is public and takes the private property by name
    println(secret.copy(token = "xyz"))
    // Secret(id=1, token=xyz)
}
```
{kotlin-runnable="true"}

由于 `component2()` 也是私有的，只有在声明它的类内部才能通过解构取得第二个分量。

自动生成的 `toString()` 也会输出主构造函数中私有属性的值。如果属性包含敏感数据，请重写 `toString()`。

```kotlin
data class Credentials(val user: String, private val password: String) {
    override fun toString(): String = "Credentials(user=$user, password=***)"
}
```

#### 属性访问器 {id=property-accessors}

数据类的[属性访问器](properties.md#custom-getters-and-setters)与普通类相同。默认情况下，编译器为 `val` 属性生成 getter，为 `var` 属性生成 getter 和 setter。在 JVM 上，Java 代码可以通过 `getName()`、`getAge()` 和 `setAge()` 访问 `data class User(val name: String, var age: Int)` 的属性。

只有在类体中声明的属性才能自定义 `get()` 和 `set()`。主构造函数中声明的属性不能自定义访问器，因此以下代码无法通过编译。

```kotlin
data class Temperature(val celsius: Double) {
    // Error: expecting member declaration
    // get() = celsius
}
```

如果需要根据已有属性计算一个值，请在类体中另行声明一个属性，并为它自定义 getter。

```kotlin
data class Temperature(val celsius: Double) {
    val fahrenheit: Double
        get() = celsius * 9 / 5 + 32
}

fun main() {
    val temperature = Temperature(100.0)

    println(temperature.fahrenheit)
    // 212.0

    // Prints only the primary constructor property
    println(temperature)
    // Temperature(celsius=100.0)
}
```
{kotlin-runnable="true"}

如果调用方需要的是转换后的值，可以将主构造函数中的属性设为 `private`，然后通过带有自定义 getter 的属性公开转换结果。自动生成的函数仍然使用原来存储的值。

```kotlin
data class Name(private val raw: String) {
    val value: String
        get() = raw.trim()
}

fun main() {
    val name = Name("  Jane  ")

    println(name.value)
    // Jane

    // Prints the stored value with toString()
    println(name)
    // Name(raw=  Jane  )
}
```
{kotlin-runnable="true"}

#### 集合和数组 {id=collections-and-arrays}

数据类的属性可以是任意类型，包括以下集合和数组类型。

* `List`、`Set` 和 `Map`，其中的元素、键或值可以是任意类型，包括其他数据类。
* `Array`。注意，自动生成的 `equals()` 按引用比较数组。
* 可空的集合类型，例如 `List<String>?`。也可以用 `emptyList()` 等提供空集合或其他默认值。

存在属性中的列表与普通列表的用法相同。

```kotlin
data class Article(val title: String, val tags: List<String>)

fun main() {
    val article = Article("Data classes", listOf("kotlin", "classes"))

    // Prints the list content using toString()
    println(article)
    // Article(title=Data classes, tags=[kotlin, classes])

    println(article.tags.size)
    // 2
    println(article.tags.contains("kotlin"))
    // true
}
```
{kotlin-runnable="true"}

你也可以为 `Set` 和 `Map` 属性提供默认值，让调用方省略相应的构造函数实参。

```kotlin
data class Config(
    val name: String,
    val features: Set<String> = emptySet(),
    val options: Map<String, String> = emptyMap()
)

fun main() {
    val config = Config("server", setOf("logging", "logging"), mapOf("port" to "8080"))

    // The set keeps only unique elements
    println(config.features)
    // [logging]
    println(config.options["port"])
    // 8080

    // The default values make both collections optional
    println(Config("client"))
    // Config(name=client, features=[], options={})
}
```
{kotlin-runnable="true"}

在数据类中存储对象列表，是表示嵌套数据的一种常见方式。

```kotlin
data class Track(val title: String, val seconds: Int)
data class Album(val name: String, val tracks: List<Track>)

fun main() {
    val album = Album(
        "Kotlin Hits",
        listOf(Track("Data classes", 210), Track("Sealed classes", 185))
    )

    // Reads a property of a nested instance
    println(album.tracks.first().title)
    // Data classes

    // Uses the list with the standard collection functions
    println(album.tracks.map { it.seconds }.sum())
    // 395

    // toString() prints the nested instances as well
    println(album)
    // Album(name=Kotlin Hits, tracks=[Track(title=Data classes, seconds=210), Track(title=Sealed classes, seconds=185)])
}
```
{kotlin-runnable="true"}

> 优先使用 `List` 和 `Set` 等只读集合接口。可变集合在实例创建后仍可能发生变化，进而改变实例的 `hashCode()`。默认情况下，原实例与它的[副本](#copying)共享同一个集合对象。只读接口也无法阻止其他引用修改底层集合。
>
{style="tip"}

自动生成的 `equals()` 和 `hashCode()` 根据主构造函数声明的属性计算结果。`List`、`Set` 和 `Map` 按内容比较，因此其他属性相等时，包含相等集合的两个实例也相等。但 `Array` 在 `equals()` 中按引用比较，因此两个实例即使持有元素完全相同的数组，只要数组是不同对象，这两个实例就**不相等**。

```kotlin
data class ListTags(val items: List<String>)
data class ArrayTags(val items: Array<String>)

fun main() {
    // The lists have equal content, so the instances are equal
    println(ListTags(listOf("kotlin", "classes")) == ListTags(listOf("kotlin", "classes")))
    // true

    // The arrays are different objects, so the instances are not equal
    println(ArrayTags(arrayOf("kotlin", "classes")) == ArrayTags(arrayOf("kotlin", "classes")))
    // false
}
```
{kotlin-runnable="true"}

因此，在数据类中应优先使用 `List`。如果必须存储数组，例如外部 API 返回的就是数组，请自行实现 `equals()`、`hashCode()` 和 `toString()`，显式地按数组内容进行比较、计算哈希码和生成字符串。

```kotlin
data class ArrayTags(val items: Array<String>) {
    override fun equals(other: Any?): Boolean {
        if (this === other) return true
        if (other == null || this::class != other::class) return false
        other as ArrayTags
        return items.contentEquals(other.items)
    }

    override fun hashCode(): Int = items.contentHashCode()

    override fun toString(): String = "ArrayTags(items=${items.contentToString()})"
}

fun main() {
    val tags = ArrayTags(arrayOf("kotlin", "classes"))

    println(tags)
    // ArrayTags(items=[kotlin, classes])
    println(tags == ArrayTags(arrayOf("kotlin", "classes")))
    // true
}
```
{kotlin-runnable="true"}

> IntelliJ IDEA 可以帮你生成这些函数。将光标放在类体中，选择 **Code** | **Generate**（<shortcut>Cmd + N</shortcut>/<shortcut>Alt + Insert</shortcut>），再选择 `equals()` 和 `hashCode()` 或 `toString()`。对于数组属性，IDE 会建议按内容比较。
>
{style="tip"}

### 相等性 {id=equality}

对于数据类，`==` 运算符默认调用自动生成的 `equals()` 比较内容，`===` 则判断两个引用是否指向同一个对象。因此，保存相同值的两个实例可以相等，同时仍是两个不同的对象。

```kotlin
data class User(val name: String, var age: Int)

fun main() {
    val user1 = User("Jane", 35)
    val user2 = User("Jane", 35)

    // Compares property values using equals()
    println(user1 == user2)
    // true

    // The instances are different objects
    println(user1 === user2)
    // false

    // Both variables refer to the same object,
    // so the change is visible through both of them
    val sameUser = user1
    sameUser.age = 36
    println(user1.age)
    // 36
}
```
{kotlin-runnable="true"}

有关这两种比较方式的详细信息，请参阅[相等性](equality.md)。

### 复制 {id=copying}

`copy()` 可以在复制对象时替换部分属性的值，让其余主构造函数属性保持不变。对于 `data class User(val name: String, val age: Int)`，自动生成的实现等价于以下代码。

```kotlin
fun copy(name: String = this.name, age: Int = this.age) = User(name, age)
```

下面是一个示例。

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    val jack = User(name = "Jack", age = 1)
    val olderJack = jack.copy(age = 2)

    println(jack)
    // User(name=Jack, age=1)
    println(olderJack)
    // User(name=Jack, age=2)
}
```
{kotlin-runnable="true"}

`copy()` 创建的是实例的**浅拷贝**。它不会递归复制各个分量，因此原实例和副本中的引用可能指向同一个对象。

例如，如果某个属性保存的是可变列表，通过原实例修改列表时，副本也能看到这些改动，反过来也一样。

```kotlin
data class Employee(val name: String, val roles: MutableList<String>)

fun main() {
    val original = Employee("Jamie", mutableListOf("developer"))
    val duplicate = original.copy()

    duplicate.roles.add("team lead")

    println(original) 
    // Employee(name=Jamie, roles=[developer, team lead])
    println(duplicate) 
    // Employee(name=Jamie, roles=[developer, team lead])
}
```
{kotlin-runnable="true"}

修改 `duplicate.roles` 也会改变 `original.roles` 的内容，因为两个属性引用同一个列表。如果希望分别修改两个列表，可以显式复制嵌套数据，例如 `original.copy(roles = original.roles.toMutableList())`。

要在泛型代码中更新实例，可以通过接口声明所需的函数，再在各个数据类中用 `copy()` 实现它们。

```kotlin
interface Identified<T> {
    fun withId(id: Int): T
}

data class Task(val id: Int, val title: String) : Identified<Task> {
    override fun withId(id: Int): Task = copy(id = id)
}

fun <T : Identified<T>> reset(item: T): T = item.withId(0)

fun main() {
    println(reset(Task(7, "Write docs")))
    // Task(id=0, title=Write docs)
}
```
{kotlin-runnable="true"}

编译器为每个数据类单独生成 `copy()` 函数。由于这个函数并非来自共同的超类型，当一个值的类型是没有指定约束的[类型形参](generics.md)时，你无法直接对它调用 `copy()`。

```kotlin
// Error: unresolved reference 'copy'
fun <T> duplicate(value: T): T = value.copy()
```

### 解构 {id=destructuring}

自动生成的 `componentN()` 函数让数据类实例支持[按位置解构](destructuring-declarations.md#position-based-destructuring)。你可以用一行代码将实例的各个分量分别赋给不同的变量。

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    val jane = User("Jane", 35)
    [val name, val age] = jane
    println("$name, $age years of age")
    // Jane, 35 years of age

    // Destructuring also works in a loop
    val users = listOf(User("Jane", 35), User("John", 42))
    for ([userName, userAge] in users) {
        println("$userName: $userAge")
    }
    // Jane: 35
    // John: 42
}
```
{kotlin-runnable="true"}

> Kotlin 也支持[按名称解构](destructuring-declarations.md#name-based-destructuring)，即按名称而非位置将变量与属性匹配。
>
{style="tip"}

## 继承 {id=inheritance}

数据类始终是 `final` 的，因此其他类无法继承它。

```kotlin
data class User(val name: String, val age: Int)

// Error: this type is final, so it can't be inherited from
// class Admin(name: String, age: Int) : User(name, age)
```

这带来了以下限制。

* 数据类不能标记为 `open`、`abstract` 或 `sealed`。
* 数据类不能作为其他类的超类型，即使另一个类也是数据类。

这些限制保证了自动生成的 `equals()`、`hashCode()` 和 `copy()` 行为一致。如果允许继承，子类就可能添加这些函数未考虑的属性。

数据类本身可以有超类型，但编译器生成 `toString()`、`equals()`、`hashCode()`、`copy()` 和 `componentN()` 时，只使用该数据类自己的主构造函数中声明的属性，不会纳入从超类或接口继承的其他属性。

```kotlin
open class Entity {
    var id: Int = 0
}

data class Note(val text: String) : Entity()

fun main() {
    val note1 = Note("Buy milk")
    val note2 = Note("Buy milk")
    note1.id = 1
    note2.id = 2

    // The inherited id property is not part of toString()
    println(note1)
    // Note(text=Buy milk)

    // Compares only text, so the two notes are equal
    println(note1 == note2)
    // true
}
```
{kotlin-runnable="true"}

要让某个属性参与比较并出现在打印结果中，请在数据类的主构造函数中声明它，例如在这里重写超类型的属性。

如果多个数据类需要共享数据或行为，可以声明一个共同的超类型，也可以将共享数据封装到另一个数据类中，再把它的实例作为属性。

```kotlin
interface Named {
    val name: String
}

// Both data classes share the name property through the interface
data class User(override val name: String, val age: Int) : Named
data class Company(override val name: String, val employees: Int) : Named
```

数据类可以通过以下方式声明超类型。

* 实现任意数量的接口，包括[密封接口](sealed-classes.md)。
* 继承一个[标记为 `open` 或 `abstract` 的类](inheritance.md)。
* 继承一个[密封类](sealed-classes.md)。

如果超类型已经声明了数据类通常会自动生成的某些函数，编译器会逐个处理这些函数，具体规则如下。

* 如果在数据类的类体中显式实现了 `equals()`、`hashCode()` 或 `toString()`，编译器就会使用你提供的实现，并继续生成其余函数。例如，只编写 `equals()` 时，编译器仍会生成 `hashCode()` 和 `toString()`。
* 如果超类为 `equals()`、`hashCode()` 或 `toString()` 提供了 `final` 实现，编译器就不会生成对应函数，数据类将沿用继承的实现。
* 如果超类的实现是 `open` 的，编译器仍会生成相应的函数，重写超类的实现。
* 如果超类型中的 `componentN()` 函数是 `open` 的，且返回类型兼容，编译器就会为数据类生成相应的函数，重写超类型中的实现。如果签名不兼容，或超类型中的函数是 `final` 的，导致无法生成有效的重写，编译器就会报错。

下面的示例展示了超类提供 `open` 实现和 `final` 实现时的区别。

```kotlin
open class OpenBase {
    override fun toString(): String = "OpenBase"
}

open class FinalBase {
    final override fun toString(): String = "FinalBase"
}

data class WithOpenBase(val x: Int) : OpenBase()
data class WithFinalBase(val x: Int) : FinalBase()

fun main() {
    // The generated toString() overrides the open implementation
    println(WithOpenBase(1))
    // WithOpenBase(x=1)

    // The final implementation of the superclass is used, so nothing is generated
    println(WithFinalBase(1))
    // FinalBase
}
```
{kotlin-runnable="true"}

### 密封继承层次结构 {id=sealed-hierarchies}

[密封类或密封接口](sealed-classes.md)可以表示一组范围受限的情况。对于每种需要携带数据的情况，都可以用一个数据类来表示。编译器知道密封超类型的各个直接子类型，因此能检查 [`when` 表达式](control-flow.md#when-expressions-and-statements)是否穷尽了所有情况。覆盖全部情况后，可以省略 `else` 分支。各分支中的 `is` 检查还能触发智能转换。

```kotlin
sealed class Result

data class Success(val data: String) : Result()
data class Failure(val code: Int, val message: String) : Result()
object Loading : Result()

// The when expression covers all the subclasses, so no else branch is needed
fun describe(result: Result): String = when (result) {
    // Smart casts give access to the properties of each subclass
    is Success -> "Data: ${result.data}"
    is Failure -> "Error ${result.code}: ${result.message}"
    Loading -> "Loading..."
}

fun main() {
    println(describe(Success("Hello")))
    // Data: Hello
    println(describe(Failure(404, "Not found")))
    // Error 404: Not found
    println(describe(Loading))
    // Loading...

    // Uses the generated toString() and equals() functions
    println(Failure(404, "Not found"))
    // Failure(code=404, message=Not found)
    println(Success("Hello") == Success("Hello"))
    // true
}
```
{kotlin-runnable="true"}

如果某种情况不需要携带数据，请像上例的 `Loading` 一样将它声明为 `object`。数据类的主构造函数至少要有一个参数，不能用空的数据类表示这种情况。如果希望 `toString()` 输出易读的内容，可以使用[数据对象](object-declarations.md#data-objects)。

密封接口的用法类似。数据类可以实现密封接口，从而拥有多个超类型。接口不能有构造函数。密封类或密封接口的直接子类型必须与它声明在同一个包和模块中。

> 比较不同数据类的实例时，即使它们保存的值相同且具有共同的超类型，自动生成的 `equals()` 也会返回 `false`，因为只有具体类型完全相同的实例才可能相等。
>
{style="note"}

更多 `when` 示例见[在 `when` 表达式中使用密封类](sealed-classes.md#use-sealed-classes-with-when-expression)。

## 嵌套数据类 {id=nested-data-classes}

你可以在一个类中声明数据类。如果只有外部类需要使用它，可以将它标记为 `private`，对其他代码隐藏它。一个典型用途是为内部缓存定义键。

```kotlin
class SearchCache {
    // The data class is only visible inside SearchCache
    private data class Key(val query: String, val page: Int)

    private val results = mutableMapOf<Key, List<String>>()

    fun put(query: String, page: Int, value: List<String>) {
        results[Key(query, page)] = value
    }

    // Looks up cached results using the generated equals() and hashCode()
    fun get(query: String, page: Int): List<String>? = results[Key(query, page)]
}

fun main() {
    val cache = SearchCache()
    cache.put("kotlin", 1, listOf("Data classes"))

    println(cache.get("kotlin", 1))
    // [Data classes]
    println(cache.get("kotlin", 2))
    // null
}
```
{kotlin-runnable="true"}

也可以将一个数据类嵌套在另一个数据类中。嵌套的数据类同样可以是 `private` 的。

```kotlin
data class Request(val url: String) {
    // Only Request works with this type
    private data class CacheKey(val url: String, val etag: String)

    fun cacheKeyFor(etag: String): String = CacheKey(url, etag).toString()
}

fun main() {
    println(Request("https://kotlinlang.org").cacheKeyFor("v1"))
    // CacheKey(url=https://kotlinlang.org, etag=v1)
}
```
{kotlin-runnable="true"}

这种[嵌套类](nested-classes.md)不能隐式访问外部类的实例成员。数据类也不能标记为 `inner`，因此不会自动持有外部类实例的引用。

## `Pair` 和 `Triple` 数据类 {id=pair-and-triple-data-classes}

标准库提供了两个现成的数据类，方便你在不另行声明类的情况下组合多个值。[`Pair`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-pair/) 保存两个值，[`Triple`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-triple/) 保存三个值。与其他数据类一样，它们提供 `toString()`、`equals()`、`hashCode()` 和 `copy()` 函数，也支持解构。

```kotlin
fun main() {
    val pair = Pair("Jane", 35)
    // The .to() infix function also creates a Pair
    val samePair = "Jane" to 35
    val triple = Triple("Jane", 35, "Berlin")

    println(pair)
    // (Jane, 35)
    println(pair == samePair)
    // true
    println(triple.third)
    // Berlin
}
```
{kotlin-runnable="true"}

`Pair` 和 `Triple` 的局限在于，它们的名称只说明有**几个值**，没有说明**各个值的含义**。属性名是 `first`、`second` 和 `third`，读者需要根据上下文推断其含义。

```kotlin
data class User(val name: String, val age: Int)

fun main() {
    val pair: Pair<String, Int> = Pair("Jane", 35)
    val user = User("Jane", 35)

    // What do first and second stand for?
    println("${pair.first} is ${pair.second} years old")
    // Jane is 35 years old

    // The property names describe the data
    println("${user.name} is ${user.age} years old")
    // Jane is 35 years old
}
```
{kotlin-runnable="true"}

如果只需要临时组合几个值，且上下文足以说明它们的含义，就可以使用 `Pair` 和 `Triple`。例如，从一个简短的局部函数返回两个值，或用 `to` 为映射创建键值对。在大多数其他情况下，优先定义名称明确的数据类。

## 接下来读什么 {id=what-s-next}

* [解构声明](destructuring-declarations.md)介绍如何把实例的各个分量分别赋给变量。
* [类](classes.md)介绍如何声明类、构造函数和成员。
* [密封类和密封接口](sealed-classes.md)介绍如何用数据类表示受限继承层次结构中的各种情况。
* [相等性](equality.md)介绍比较内容和判断引用是否指向同一对象的区别。
* [内联值类](inline-classes.md)介绍如何包装单个值，同时尽可能避免创建额外的对象。
* [Kotlin 语言规范](https://kotlinlang.org/spec/declarations.html#data-class-declaration)详细说明了自动生成的函数的签名。
