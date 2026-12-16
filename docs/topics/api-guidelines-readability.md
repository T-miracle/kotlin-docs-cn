[//]: # (title: 可读性)

要让 API 易于阅读，除了写出整洁的代码，还需要在设计时考虑如何简化接入和使用过程。本节介绍三种提高可读性的方法。设计库时让各项操作易于组合，使用领域特定语言（DSL）简明地表达配置，并借助扩展函数和扩展属性让代码清晰、易于维护。

## 优先让用户显式组合操作 {id=prefer-explicit-composability}

库往往提供可供定制的高级操作。例如，用户可以为某项操作提供自己的数据结构、网络通道、计时器或生命周期观察者。如果每增加一个定制选项就添加一个函数参数，API 很快就会变得复杂。

更有效的做法是让用户自行组合不同的行为。例如，在协程的 Flow API 中，[缓冲（`buffer`）和仅保留最新值（`conflate`）](coroutines-flow-operators.md#concurrent-processing-operators)分别由独立的函数实现。用户可以将它们与 [`filter`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/filter.html)、[`map`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/map.html) 等基本操作串联起来调用。这样，每个基本操作都无需单独接收控制缓冲和合并的参数。

另一个例子是 [Jetpack Compose 的修饰符 API](https://developer.android.com/develop/ui/compose/modifiers)。可组合项只需接收一个 `Modifier` 参数，就能让用户定制内边距、尺寸和背景色等常用选项。每个可组合项都省去了为这些选项分别声明参数的工作，API 也随之简化。

```kotlin
Box(
    modifier = Modifier
        .padding(10.dp)
        .onClick { println("Box clicked!") }
        .fillMaxWidth()
        .fillMaxHeight()
        .verticalScroll(rememberScrollState())
        .horizontalScroll(rememberScrollState())
) {
    // Box content goes here
}
```

## 使用 DSL {id=use-dsls}

提供构建器 DSL 可以显著提高 Kotlin 库的可读性。需要反复声明特定领域的数据时，DSL 能让写法更加简洁。以下代码来自一个基于 Ktor 的服务端应用。

```kotlin
fun Application.module() {
    install(ContentNegotiation) {
        json(Json {
            prettyPrint = true
            isLenient = true
        })
    }
    routing {
        post("/article") {
            call.respond<String>(HttpStatusCode.Created, ...)
        }
        get("/article/list") {
            call.respond<List<CreateArticle>>(...)
        }
        get("/article/{id}") {
            call.respond<Article>(...)
        }
    }
}
```

这段代码为应用安装了 `ContentNegotiation` 插件，将其配置为使用 JSON 序列化，并设置路由，让应用能响应发往不同 `/article` 端点的请求。

有关如何创建 DSL 的详细说明，请参阅[类型安全的构建器](type-safe-builders.md)。为库设计 DSL 时，以下几点尤其值得注意。

* DSL 中的构建器函数将带接收者的 lambda 表达式作为最后一个参数。如果调用时只需传入这个 lambda 表达式，就可以省略圆括号，让语法更清晰。传入的 lambda 表达式用于配置正在创建的对象。例如，上例传给 `routing` 函数的 lambda 表达式指定了路由的详细配置。
* 创建类实例的工厂函数应与返回类型同名，并以大写字母开头。上例中创建 `Json` 实例的代码就采用了这种写法。这些函数也可以接收用于配置的 lambda 参数。详见[编码规范](coding-conventions.md#function-names)。
* 编译器通常无法保证传给构建器函数的 lambda 表达式已为所有必填属性赋值。因此，建议将必填值作为函数参数传入。

使用 DSL 构建对象还有助于保持向后兼容，并简化文档的编写和维护。以下面的函数为例。

```kotlin
fun Json(prettyPrint: Boolean, isLenient: Boolean): Json
```

这个函数可以替代 `Json {}` DSL 构建器。不过，DSL 方案有两点明显的优势。

* 更容易保持向后兼容。增加配置选项时，只需添加新属性，有时也可以添加新函数。这样的变更通常向后兼容，而修改现有函数的参数列表则可能破坏兼容性。
* 更容易编写和维护文档。每个属性都可以在声明处单独说明，无需在同一个地方解释一个函数的大量参数。

## 使用扩展函数和扩展属性 {id=use-extension-functions-and-properties}

建议使用[扩展函数和扩展属性](extensions.md)提高可读性。

用类和接口定义类型的核心概念，用扩展函数提供附加功能，用扩展属性提供派生信息。这样读者一眼就能看出，附加功能可以在核心概念的基础上实现，派生信息则可以根据类型中已有的数据计算得出。

例如，`String` 实现的 [`CharSequence`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-char-sequence/) 接口只包含最基本的信息和访问内容所需的运算符。

```kotlin
interface CharSequence {
    val length: Int
    operator fun get(index: Int): Char
    fun subSequence(startIndex: Int, endIndex: Int): CharSequence
}
```

大多数常用的字符串操作都定义为扩展函数。仅凭这个类型的核心概念和基本 API，就能实现这些函数。

```kotlin
inline fun CharSequence.isEmpty(): Boolean = length == 0
inline fun CharSequence.isNotEmpty(): Boolean = length > 0

inline fun CharSequence.trimStart(predicate: (Char) -> Boolean): CharSequence {
    for (index in this.indices)
        if (!predicate(this[index]))
           return subSequence(index, length)
    return ""
}
```

可以考虑将计算属性和普通方法声明为扩展。通常，优先声明为成员的只有普通属性、重写的成员和重载的运算符。

## 避免使用布尔类型的参数 {id=avoid-using-the-boolean-type-as-an-argument}

考虑下面的函数。

```kotlin
fun doWork(optimizeForSpeed: Boolean) { ... }
```

如果你的 API 提供这个函数，用户可能会这样调用它。

```kotlin
doWork(true)
doWork(optimizeForSpeed=true)
```

在第一种调用中，除非你使用的 IDE 启用了参数名提示，否则很难看出布尔实参的含义。具名实参可以让意图更明确，但你无法强制用户采用这种写法。为了提高可读性，设计 API 时应尽量避免使用布尔参数。

一种做法是把由布尔参数控制的操作拆分成独立的函数，并为每个函数起一个能说明用途的名字。

例如，[`Iterable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-iterable/) 接口上提供了以下几个扩展函数。

```kotlin
fun <T, R> Iterable<T>.map(transform: (T) -> R): List<R>
fun <T, R : Any> Iterable<T>.mapNotNull(
    transform: (T) -> R?
): List<R>
```

如果把它们合并成一个方法，签名就会变成这样。

```kotlin
fun <T, R> Iterable<T>.map(
    includeNullResults: Boolean = true, 
    transform: (T) -> R
): List<R>
```

另一种做法是用枚举类（`enum class`）定义不同的操作模式。如果操作模式有好几种，或者预计今后还会调整，这种做法尤其合适。

## 恰当使用数值类型 {id=use-numeric-types-appropriately}

Kotlin 提供了多种可用于 API 的数值类型。选择时可以参考以下建议。

* 对于需要参与算术运算的值，使用 `Int`、`Long` 和 `Double`。
* 避免用算术类型表示不参与运算的事物。例如，如果用 `Long` 表示 ID，用户可能会假设 ID 按顺序分配，进而比较 ID 的大小。比较结果可能不可靠或没有实际意义，还可能让代码依赖随时会改变的实现细节。更好的做法是为 ID 单独定义一个类。可以借助[内联值类](inline-classes.md)减少引入抽象带来的运行时开销，具体示例见 [`Duration`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/-duration/) 类。
* 选择 `Byte`、`Float` 和 `Short` 时，主要考虑数据的存储布局。例如，在缓存数据或通过网络传输数据时，可以用这些类型限制每个值占用的空间。仅当数据能可靠地用相应类型表示且无需参与计算时，才建议这样做。
* 在给定的位宽下，如果需要充分利用所有位来表示非负数，可以使用无符号整数类型 `UByte`、`UShort`、`UInt` 和 `ULong`。这些类型适合表示超出对应有符号类型范围的值，也适合与原生库互操作。如果领域规则仅要求数值为[非负整数](unsigned-integer-types.md#non-goals)，则不建议仅凭这一要求选择无符号类型。

## 下一步 {id=next-step}

下一节将介绍如何保持 API 的[一致性](api-guidelines-consistency.md)。
