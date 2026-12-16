[//]: # (title: 函数式接口（SAM 接口）)

只有一个抽象成员函数的接口称为**函数式接口**，也称为**单抽象方法（SAM）接口**。它可以包含多个有实现的成员函数。要在 Kotlin 中声明函数式接口，请在 `interface` 前加上 `fun` 修饰符。

```kotlin
fun interface KRunnable {
    fun invoke()
}
```

## SAM 转换 {id=sam-转换}

对于函数式接口，可以使用 [lambda 表达式](lambdas.md#lambda-expressions-and-anonymous-functions)进行 **SAM 转换**。只要 lambda 表达式的签名与接口中唯一的抽象方法匹配，Kotlin 就可以用它创建接口实例。这样就无需手写实现类，代码也更简洁易读。

例如，考虑下面的 Kotlin 函数式接口。

```kotlin
fun interface IntPredicate {
    fun accept(i: Int): Boolean
}
```

如果不使用 SAM 转换，可以通过对象表达式实现该接口。

```kotlin
// 创建类的实例
val isEven = object : IntPredicate {
    override fun accept(i: Int): Boolean {
        return i % 2 == 0
    }
}
```

使用 SAM 转换，可以将上面的实现简化为以下等价写法。

```kotlin
// 使用 lambda 创建实例
val isEven = IntPredicate { it % 2 == 0 }
```

只需一个简短的 lambda 表达式，就能表达判断一个数是否为偶数的逻辑。

```kotlin
fun interface IntPredicate {
    fun accept(i: Int): Boolean
}

val isEven = IntPredicate { it % 2 == 0 }

fun main() {
    println("Is 7 even? - ${isEven.accept(7)}")
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

用 SAM 转换替换[对象表达式](object-declarations.md#object-expressions)可能会改变对象的引用同一性。对象表达式每次求值都会创建新实例，而 SAM 转换既可能创建新实例，也可能复用已有实例。选择写法时要考虑这一差别。

* 如果每次都需要不同的实例，例如每次注册都需要一个新对象，请使用对象表达式或显式创建类的实例。
* 如果之后需要再次引用同一个实例，例如移除监听器，请用变量保存它。

Kotlin 也支持[对 Java 接口进行 SAM 转换](java-interop.md#sam-conversions)。

## 从带同名工厂函数的接口迁移到函数式接口 {id=从带构造函数的接口迁移到函数式接口}

### 向 SAM 参数传递可调用引用 {id=pass-callable-references-to-sam-parameters}

如果已有具名函数实现了所需的行为，可以直接传入[可调用引用](lambdas.md#callable-reference)。Kotlin 会将兼容的可调用引用适配为所需的函数式接口。

```kotlin
fun interface Action {
    fun run()
}

fun execute(action: Action) {
    action.run()
}

fun start() {
    println("Run from a callable reference")
}

fun main() {
    // Kotlin converts the lambda to an Action instance
    execute { start() }
    // Run from a callable reference

    // Kotlin adapts the reference to an Action instance
    execute(::start)
    // Run from a callable reference
}
```
{kotlin-runnable="true"}

在 `execute { start() }` 中，`{ start() }` 是函数字面量，Kotlin 通过 SAM 转换创建 `Action` 实例。在 `execute(::start)` 中，`::start` 则是指向已有函数 `start()` 的可调用引用。由于 `execute()` 需要一个 `Action`，编译器会创建一个兼容的 `Action` 实例，用 `start()` 实现 `Action.run()`。这一过程称为 **SAM 适配**。

从 Kotlin 1.6.20 开始，可以使用[可调用引用](lambdas.md#callable-reference)引用函数式接口的构造函数。因此，原来依靠同名工厂函数创建实例的接口，可以在保持源码兼容性的前提下迁移到函数式接口。例如，以下代码定义了 `Printer` 接口和同名工厂函数。

```kotlin
interface Printer { 
    fun print() 
}

fun Printer(block: () -> Unit): Printer = object : Printer {
    override fun print() = block()
}
```

可以把这段代码替换为一个函数式接口声明。

```kotlin
fun interface Printer { 
    fun print()
}
```

Kotlin 会隐式提供相应的构造函数，原来通过 `::Printer` 引用同名工厂函数的代码仍能通过编译。例如：

```kotlin
documentsStorage.addPrinter(::Printer)
```

为了保持二进制兼容性，请保留原来的 `Printer` 函数，使用 [`@Deprecated`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-deprecated/) 注解标记它，并将弃用级别设为 `DeprecationLevel.HIDDEN`。

```kotlin
@Deprecated(message = "关于弃用的消息", level = DeprecationLevel.HIDDEN)
fun Printer(...) {...}
```

## 函数式接口与类型别名 {id=vs}

也可以使用[类型别名](type-aliases.md)为函数类型取一个名字，表达类似的需求。

```kotlin
typealias IntPredicate = (i: Int) -> Boolean

val isEven: IntPredicate = { it % 2 == 0 }

fun main() {
    println("Is 7 even? - ${isEven(7)}")
}
```

函数式接口会定义一个新类型，[类型别名](type-aliases.md)只为已有类型提供另一个名称。因此，你可以为特定的函数式接口定义专用扩展。这些扩展不会自动适用于签名相同的普通函数类型或其别名。

类型别名本身不能声明新成员。函数式接口除了唯一的抽象成员函数，还能声明多个有实现的成员函数，也可以继承其他接口。

函数式接口更灵活，但可能需要更多语法，并因类型适配产生额外的运行时开销。选择时可以根据 API 的需求判断。

* 如果 API 接受任何具有指定参数类型和返回类型的函数，可以直接使用函数类型，或通过类型别名为其提供简短的名称。
* 如果 API 对调用方还有额外约定，或需要提供无法用函数类型签名表达的操作，通常更适合单独声明函数式接口。
