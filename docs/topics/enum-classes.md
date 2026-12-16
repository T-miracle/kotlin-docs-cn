[//]: # (title: 枚举类)

枚举类表示一组固定的可选值。当某个值只能是预定义选项中的一个时，例如可用的状态或模式，就可以使用枚举类。

枚举类中预先定义的每个值都称为**枚举常量**。每个常量都像该枚举类的[单例对象](object-declarations.md)一样，可以有自己的属性、函数和行为。

当所有可能的值都预先已知且结构相同时，枚举类最合适。如果每种情况需要携带不同类型的数据或具有不同的结构，请使用[密封类或密封接口](sealed-classes.md)。

## 声明枚举类 {id=declare-enum-classes}

在普通类声明的 `class` 前加上 `enum` 关键字，然后在花括号内列出各个枚举常量，用逗号分隔。

```kotlin
enum class Direction {
    NORTH, SOUTH, WEST, EAST
}
```

这里的 `Direction` 是枚举类，`NORTH`、`SOUTH`、`WEST` 和 `EAST` 是枚举常量。

按照惯例，枚举常量的名称通常用大写字母书写。

在枚举类名后加一个点和常量名，即可访问该常量。

```kotlin
enum class Direction {
    NORTH, SOUTH, WEST, EAST
}

fun main() {
    // `Direction.NORTH` is an enum constant of type `Direction`.
    val direction: Direction = Direction.NORTH

    println(direction)
    // NORTH
}
```
{kotlin-runnable="true" id="create-enum-class-kotlin"}

Kotlin 中的每个枚举类都继承自基类 [`Enum<T>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-enum/)，其中 `T` 是枚举类自身。例如，`Direction` 继承自 `Enum<Direction>`。因此，枚举常量自带 [`name` 和 `ordinal`](#access-enum-constants-and-their-properties) 等属性。

## 使用枚举常量 {id=working-with-enum-constants}

枚举常量是值。你可以把它赋给变量、打印出来、传入函数、与其他常量比较，或用在 `when` 表达式中。

### 声明枚举常量 {id=declare-enum-constants}

要为常量关联数据，请先在枚举类的构造函数中声明属性，再在每个常量名后的圆括号中传入相应的值。Kotlin 不使用 `RED = "#FF0000"` 这样的赋值语法来声明枚举常量。

枚举常量可以关联任意类型的值。字符串和数字最常见，也可以使用 `Boolean`、其他枚举类或自定义类等。

下面的 `Color` 枚举类为每种颜色保存了一个十六进制颜色代码。

```kotlin
enum class Color(val hex: String) {
    RED("#FF0000"),
    GREEN("#00FF00"),
    BLUE("#0000FF")
}
```

为每个枚举常量传入的值都必须与构造函数的参数类型匹配。这里，`hex` 是 `Color` 枚举类的字符串属性，每个枚举常量都为它传入了自己的字符串值。

枚举常量也可以关联数值。例如，在构造函数中声明一个 `Int` 类型的属性，再为每个枚举常量提供一个 `Int` 值。

```kotlin
enum class Priority(val level: Int) {
    LOW(0),
    MEDIUM(1),
    HIGH(2)
}
```

### 访问枚举常量及其属性 {id=access-enum-constants-and-their-properties}

通过枚举类名可以访问枚举常量。要访问常量关联的属性，请使用点号，例如 `color.hex` 或 `Color.GREEN.hex`。

```kotlin
enum class Color(val hex: String) {
    RED("#FF0000"),
    GREEN("#00FF00"),
    BLUE("#0000FF")
}

fun main() {
    val color: Color = Color.RED

    println(color)
    // RED
    println(color.hex)
    // #FF0000
    println(Color.GREEN.hex)
    // #00FF00
}
```
{kotlin-runnable="true" id="access-enum-properties-kotlin"}

这里，`Color.RED` 是一个 `Color` 类型的枚举常量，变量 `color` 保存着这个常量。

除了自行定义的属性，每个枚举常量还自带 `name` 和 `ordinal` 两个属性，分别表示常量名和常量在枚举声明中的位置（从 `0` 开始）。

```kotlin
enum class RGB { RED, GREEN, BLUE }

fun main() {
    println(RGB.RED.name)
    // RED
    println(RGB.RED.ordinal)
    // 0
}
```
{kotlin-runnable="true" id="rgb-enums-properties-kotlin"}

### 将枚举常量传给函数 {id=pass-enum-constants-to-functions}

将函数参数声明为枚举类型后，函数就只能接收该枚举类中预定义的值，从而保证类型安全。

```kotlin
enum class Color(val hex: String) {
    RED("#FF0000"),
    GREEN("#00FF00"),
    BLUE("#0000FF")
}

//sampleStart
fun printColor(color: Color) {
    println("Color: $color")
    println("Hex code: ${color.hex}")
}

fun main() {
    printColor(Color.BLUE)
    // Color: BLUE
    // Hex code: #0000FF
}
//sampleEnd
```
{kotlin-runnable="true" id="pass-enum-to-function-kotlin"}

这里的 `printColor()` 接收 `Color` 类型的值，因此可以向它传入任意一个 `Color` 枚举常量。

虽然每个枚举常量都像单例对象一样工作，但编译器将它视为所属枚举类的一个值。枚举类名可以用作类型名，枚举常量名则不行。

```kotlin
enum class Color {
    RED, GREEN, BLUE
}

fun printColor(color: Color) {
    println(color)
}

fun printRed(color: Color.RED) {
    println(color)
    // Error: enum entry cannot be used as a type
}
```

### 在 `when` 表达式中使用枚举常量 {id=use-enum-constants-in-when-expressions}

如果需要分别处理每个枚举常量，使用 `when` 表达式很方便。

```kotlin
enum class Color(val hex: String) {
    RED("#FF0000"),
    GREEN("#00FF00"),
    BLUE("#0000FF")
}

//sampleStart
fun describeColor(color: Color): String {
    return when (color) {
        Color.RED -> "Red is a warm color"
        Color.GREEN -> "Green is a natural color"
        Color.BLUE -> "Blue is a cool color"
    }
}

fun main() {
    println(describeColor(Color.RED))
    // Red is a warm color
}
//sampleEnd
```
{kotlin-runnable="true" id="enum-when-expression-kotlin"}

如果 `when` 表达式已经覆盖所有枚举常量，就不需要 `else` 分支。

> 要减少重复输入，可以试试上下文敏感解析（目前处于预览阶段）。当预期类型已知时，例如在 `when` 表达式中或给已声明类型的变量赋值时，你可以省略枚举类名。
>
> 详见[上下文敏感解析预览](whatsnew22.md#preview-of-context-sensitive-resolution)或相关的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/improved-resolution-expected-type/proposals/context-sensitive-resolution.md)。
>
{style="tip"}

### 查找枚举常量 {id=find-enum-constants}

有时你需要根据字符串、索引或关联值获取枚举常量。Kotlin 提供的内置 API 可以帮你按名称、位置或自定义属性值查找常量。

假设一个枚举类为每种颜色关联了一个 RGB 值。要按名称查找枚举常量，请使用 `valueOf()` 函数。

```kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF)
}

fun main() {
    val color = Color.valueOf("RED")

    println(color)
    // RED
}
```
{kotlin-runnable="true" id="find-enum-valueof-kotlin"}

传给 `valueOf()` 的名称必须与枚举常量名完全一致。如果没有同名常量，`valueOf()` 会抛出 `IllegalArgumentException`。

要按声明中的位置查找枚举常量，请对枚举类的 `entries` 属性调用 [`getOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/get-or-null.html) 函数。

```kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF)
}

//sampleStart
fun main() {
    val color = Color.entries.getOrNull(0)

    println(color)
    // RED
}
//sampleEnd
```
{kotlin-runnable="true" id="find-enum-getornull-kotlin"}

枚举常量的位置从 `0` 开始。上例中，`RED` 的位置为 `0`，`GREEN` 为 `1`，`BLUE` 为 `2`。

如果你从文件或用户输入中得到一个表示枚举常量位置的整数，就可以使用这种方法。Kotlin 不允许直接将 `Int` 强制转换为枚举常量。请把整数当作索引，用 `entries.getOrNull(index)` 查找相应常量。

如果整数代表的含义需要在调整常量声明顺序后保持不变，请显式定义 `rgb` 或 `code` 这样的数值属性，按属性值匹配常量。

`entries` 是一种专用的 `List`，因此可以对它使用标准集合 API。例如，使用 [`first()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/first.html) 遍历各项，查找关联值匹配的第一个常量。

```kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF)
}

//sampleStart
fun main() {
    val color = Color.entries.first { it.rgb == 0xFF0000 }

    println(color)
    // RED
}
//sampleEnd
```
{kotlin-runnable="true" id="find-enum-first-kotlin"}

如果找不到匹配的常量，`first()` 会抛出 `NoSuchElementException`。如果希望此时返回 `null`，请改用 [`firstOrNull()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/first-or-null.html)。

使用 [`size`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-list/size.html) 属性可以获取枚举常量的数量。例如：

```kotlin
enum class RGB { RED, GREEN, BLUE }

fun main() {
    println(RGB.entries)
    // [RED, GREEN, BLUE]
    println(RGB.entries.size)
    // 3
    println("The first color is: ${RGB.valueOf("RED")}")
    // "The first color is: RED"
}
```
{kotlin-runnable="true" id="rgb-enums-entries-kotlin"}


如果经常需要按名称、位置或关联值查找枚举常量，可以在[伴生对象](object-declarations.md#companion-objects)中添加辅助函数。

```kotlin
enum class Color(val rgb: Int) {
    RED(0xFF0000),
    GREEN(0x00FF00),
    BLUE(0x0000FF);

    companion object {
        fun fromName(name: String): Color? =
            entries.find { it.name == name }

        fun fromPosition(position: Int): Color? =
            entries.getOrNull(position)

        fun fromRgb(rgb: Int): Color? =
            entries.find { it.rgb == rgb }
    }
}

fun main() {
    println(Color.fromName("RED"))
    // RED
    println(Color.fromPosition(1))
    // GREEN
    println(Color.fromRgb(0x0000FF))
    // BLUE
    println(Color.fromRgb(0xABCDEF))
    // null
}
```
{kotlin-runnable="true" id="find-enum-companion-object-kotlin"}

如果你希望查找失败时返回 `null` 而非抛出异常，在伴生对象中封装辅助函数尤其方便。

以上查找操作用到的 `entries` 和 `valueOf()` 都是**合成成员**。这里的“合成”指 Kotlin 会自动提供这些成员，无需你亲自声明。因此，任何枚举类都可以通过 `entries` 列出所有常量，或用 `valueOf()` 按名称查找常量。

还可以通过 [`enumEntries<T>()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.enums/enum-entries.html) 和 [`enumValueOf<T>()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/enum-value-of.html) 等泛型辅助函数访问枚举常量。这些函数使用[具化类型参数](inline-functions.md#reified-type-parameters)，让泛型内联函数在函数体内仍能获取实际的枚举类型，直接对 `T` 所代表的枚举类型执行操作。

| 函数 | 说明 |
|----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| [`enumEntries<T>()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.enums/enum-entries.html) | 推荐使用。返回枚举类型 `T` 的所有常量，每次调用都返回同一个列表。 |
| [`enumValues<T>()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/enum-values.html) | 返回包含枚举类型 `T` 所有常量的数组，每次调用都会创建新数组。 |
| [`enumValueOf<T>()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/enum-value-of.html) | 按名称返回一个枚举常量。如果找不到匹配项，则抛出 `IllegalArgumentException`。 |

例如：

```kotlin
import kotlin.enums.enumEntries

enum class RGB { RED, GREEN, BLUE }

inline fun <reified T : Enum<T>> printAllValues() {
    println(enumEntries<T>().joinToString { it.name })
}

inline fun <reified T : Enum<T>> findByName(name: String): T = enumValueOf<T>(name)

fun main() {
    printAllValues<RGB>()
    // RED, GREEN, BLUE
    println(findByName<RGB>("GREEN"))
    // GREEN
}
```
{kotlin-runnable="true" id="enum-reified-type-parameters-kotlin"}

有关内联函数和具化类型参数的详细信息，请参阅[内联函数](inline-functions.md)。

### 比较枚举常量并排序 {id=compare-and-sort-enum-constants}

使用[结构相等](equality.md#structural-equality)运算符 `==` 比较枚举常量。

```kotlin
enum class Color(val hex: String) {
    RED("#FF0000"),
    GREEN("#00FF00"),
    BLUE("#0000FF")
}

//sampleStart
fun main() {
    val color = Color.RED

    println(color == Color.RED)
    // true
    println(color == Color.BLUE)
    // false
}
//sampleEnd
```
{kotlin-runnable="true" id="compare-enum-constants-kotlin"}

每个枚举常量的行为都类似于单例对象，因此比较时实际检查的是两个值是否指向同一个常量。

枚举类默认实现 [`Comparable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-comparable/index.html) 接口，因此同一枚举类中的常量可以比较大小和排序。自然顺序由它们在声明中的位置（`ordinal` 值）决定，最先声明的常量最小。

```kotlin
enum class Priority {
    LOW, MEDIUM, HIGH
}

fun main() {
    println(Priority.LOW < Priority.HIGH)
    // true
    println(Priority.HIGH > Priority.MEDIUM)
    // true
}
```
{kotlin-runnable="true" id="compare-enum-comparable-kotlin"}

默认排序同样遵循声明顺序。例如，`entries.sorted()` 按声明顺序返回常量，与常量名称无关。

```kotlin
enum class Priority {
    HIGH, LOW, MEDIUM
}

fun main() {
    println(Priority.entries.sorted())
    // [HIGH, LOW, MEDIUM]
}
```
{kotlin-runnable="true" id="sort-enum-declaration-order-kotlin"}

`Enum<T>` 提供了 `compareTo()`、`equals()` 和 `hashCode()` 函数。枚举类不能通过重写这些函数来改变其行为，因此自然顺序始终与声明顺序一致。

如果需要其他顺序，可以显式定义一个属性并按该属性排序。例如，按亮度排列颜色。

```kotlin
enum class Color(val brightness: Int) {
    RED(1),
    GREEN(3),
    BLUE(2)
}

fun main() {
    println(Color.entries.sortedBy { it.brightness })
    // [RED, BLUE, GREEN]
}
```
{kotlin-runnable="true" id="sort-enum-brightness-kotlin"}

详见[排序](collection-ordering.md)。

## 为枚举类添加函数 {id=add-functions-to-enum-classes}

枚举类既可以有属性，也可以有函数。你可以为所有枚举常量定义共用的函数，在函数中使用属性，或定义运算符函数。

### 添加所有常量共用的函数 {id=add-functions-shared-by-all-constants}

要让每个枚举常量都具有相同的行为，可以在枚举类的类体中定义函数。如果枚举类还声明了其他成员，必须用分号将常量列表与成员声明分隔开。

```kotlin
enum class Direction {
    NORTH, SOUTH, WEST, EAST;

    fun isVertical(): Boolean = this == NORTH || this == SOUTH
}

fun main() {
    println(Direction.NORTH.isVertical())
    // true
    println(Direction.EAST.isVertical())
    // false
}
```
{kotlin-runnable="true" id="enum-shared-function-kotlin"}

每个枚举常量都可以调用这个共用的函数。函数中的 `this` 指向调用该函数的枚举常量。

可以用构造函数中的属性为每个常量关联数据，再定义使用这些数据的函数。

```kotlin
enum class Color(val hex: String) {
    RED("#FF0000"),
    GREEN("#00FF00"),
    BLUE("#0000FF");

    fun describe(): String = "$name has hex code $hex"
}

fun main() {
    println(Color.RED.describe())
    // RED has hex code #FF0000
}
```
{kotlin-runnable="true" id="enum-properties-functions-kotlin"}

这里每个常量都保存自己的 `hex` 值。共用的 `describe()` 函数同时使用内置属性 `name` 和自定义属性 `hex`。

### 添加运算符函数 {id=add-operator-functions}

枚举类也可以定义[运算符函数](operator-overloading.md)，让你能对枚举常量使用运算符。例如，定义 `not()` 函数后，就可以用 `!` 运算符取得相反的方向。

```kotlin
enum class Direction {
    NORTH, SOUTH, WEST, EAST;

    operator fun not(): Direction = when (this) {
        NORTH -> SOUTH
        SOUTH -> NORTH
        WEST -> EAST
        EAST -> WEST
    }
}

fun main() {
    println(!Direction.NORTH)
    // SOUTH
}
```
{kotlin-runnable="true" id="enum-operator-function-kotlin"}

## 使用匿名类 {id=use-anonymous-classes}

每个枚举常量都可以声明自己的匿名类，在其中定义函数或重写基类的函数。只需将类体直接写在枚举常量名之后，Kotlin 就会将枚举类推断为这个匿名类的超类型。

如果在枚举类中声明了抽象函数，要求每个常量提供自己的实现，就可以让各个常量在自己的匿名类中重写该函数。

```kotlin
enum class ProtocolState {
    WAITING {
        override fun signal() = TALKING
    },

    TALKING {
        override fun signal() = WAITING
    };

    abstract fun signal(): ProtocolState
}

fun main() {
    var state = ProtocolState.WAITING

    println(state)
    // WAITING
    state = state.signal()
    println(state)
    // TALKING
}
```
{kotlin-runnable="true" id="enum-abstract-function-kotlin"}

这里每个常量对抽象函数 `signal()` 的实现各不相同，因此调用 `signal()` 返回的下一个状态取决于当前常量。

虽然枚举常量的行为类似于单例对象，但从类外访问时，常量的静态类型是所属的枚举类。因此，不能直接访问只在匿名类体内声明的成员。

```kotlin
enum class ProtocolState {
    WAITING {
        val waitingMessage = "Waiting for a signal"
        override fun signal() = TALKING
    },

    TALKING {
        override fun signal() = WAITING
    };

    abstract fun signal(): ProtocolState
}

fun main() {
    println(ProtocolState.WAITING.waitingMessage)
    // Error: unresolved reference 'waitingMessage'
}
```

要为每个常量公开数据或行为，请在枚举类的类体中声明相应的成员。如果每个常量需要自己的实现，可以将该成员声明为抽象成员。

## 在枚举类中实现接口 {id=implement-interfaces-in-enum-classes}

枚举类可以实现接口，但不能显式继承其他类。你可以为所有枚举常量提供一份共用的接口成员实现，也可以让每个常量在自己的匿名类中分别实现。

要实现接口，请将它添加到枚举类声明的超类型列表中。

```kotlin
import java.util.function.BinaryOperator
import java.util.function.IntBinaryOperator

//sampleStart
enum class IntArithmetics : BinaryOperator<Int>, IntBinaryOperator {
    PLUS {
        override fun apply(t: Int, u: Int): Int = t + u
    },
    TIMES {
        override fun apply(t: Int, u: Int): Int = t * u
    };

    override fun applyAsInt(t: Int, u: Int) = apply(t, u)
}
//sampleEnd

fun main() {
    val a = 13
    val b = 31
    for (f in IntArithmetics.entries) {
        println("$f($a, $b) = ${f.apply(a, b)}")
    }
}
```
{kotlin-runnable="true" id="implement-interfaces-enum-kotlin"}

本例中的 `IntArithmetics` 枚举类实现了 `BinaryOperator<Int>` 和 `IntBinaryOperator` 两个接口。每个常量可以在自己的匿名类体中重写接口成员，例如 `PLUS` 和 `TIMES` 分别重写了 `apply()`。所有常量则共用 `applyAsInt()` 的实现。
