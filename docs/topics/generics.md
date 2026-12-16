[//]: # (title: 泛型：in、out、where)

与 Java 一样，Kotlin 允许在类声明中定义类型形参。

```kotlin
class Box<T>(t: T) {
    var value = t
}
```

创建泛型类的实例时，可以显式指定类型实参。

```kotlin
val box: Box<Int> = Box<Int>(1)
```

如果编译器能根据上下文（例如传给构造函数的实参）推断出类型实参，就可以省略它们。

```kotlin
val box = Box(1) // 1 的类型是 Int，因此编译器会推断它是 Box<Int>
```

## 型变 {id=型变}

Java 类型系统中，通配符常常让人困惑（参见 [Java 泛型常见问题](http://www.angelikalanger.com/GenericsFAQ/JavaGenericsFAQ.html)）。Kotlin 使用声明处型变和类型投影来解决同类问题。

### 型变与 Java 中的通配符 {id=variance-and-wildcards-in-java}

要理解 Java 为什么需要通配符，先看看泛型的**不变性**。虽然 `String` 是 `Object` 的子类型，但 `List<String>` 并不是 `List<Object>` 的子类型。这里的不变性描述的是类型之间的关系，与列表的内容能否修改无关。

假如 Java 的泛型列表也像数组一样协变，下面的赋值就能通过编译。这样一来，程序就可以把整数放进字符串列表，直到读取元素时才会抛出异常。

```java
// Java
List<String> strs = new ArrayList<String>();

// Java 在编译时报告类型不匹配。
List<Object> objs = strs;

// 如果没有这种限制会怎样？
// 我们将能够把一个 Integer 放入一个 String 列表中。
objs.add(1);

// 然后在运行时，Java 会抛出
// ClassCastException: Integer cannot be cast to String
String s = strs.get(0); 
```

为了保证类型安全，Java 在编译时就禁止这种赋值。不过，这也会限制某些本来安全的用法。以 `Collection` 接口中的 `addAll()` 为例，你可能会想到下面的签名。

```java
// Java
interface Collection<E> ... {
    void addAll(Collection<E> items);
}
```

但如果这样声明，下面这个完全安全的调用也无法通过编译。

```java
// Java

// The following would not compile with the naive declaration of addAll:
// Collection<String> is not a subtype of Collection<Object>
void copyAll(Collection<Object> to, Collection<String> from) {
    to.addAll(from);
}
```

因此，`addAll()` 实际采用的是以下签名。

```java
// Java
interface Collection<E> ... {
    void addAll(Collection<? extends E> items);
}
```

通配符类型实参 `? extends E` 表示元素类型是 `E` 或它的某个子类型。你可以把读出的元素当作 `E` 使用，但由于具体的元素类型未知，不能随意写入 `E` 的实例。

这样，`Collection<String>` 就是 `Collection<? extends Object>` 的子类型。带上界的通配符 `extends` 让我们可以在使用处实现**协变**。例如，从字符串集合中取出的每个字符串都可以当作 `Object` 使用。

反过来，如果只需要写入字符串，那么存放 `Object` 的列表也能满足要求。Java 用 `List<? super String>` 表示元素类型为 `String` 或其某个超类型的列表。这就是**逆变**（contravariance）。

你可以调用 `add()` 或 `set()` 写入字符串。调用 `get()` 时，编译器只能保证读出的值是 `Object`，因为列表中可能还存有其他类型的对象。

Joshua Bloch 在 [Effective Java 第三版](http://www.oracle.com/technetwork/java/effectivejava-136174.html)第 31 条“使用有界通配符提升 API 的灵活性”中解释了这个问题。他将只供调用方读取值的对象称为**生产者**，将只供调用方写入值的对象称为**消费者**，并给出了以下建议。

> 为了尽可能提高灵活性，对于充当生产者或消费者的输入参数，请使用通配符类型。

可以用 **PECS** 记住这条规则。Producer Extends 表示生产者用 `extends`，Consumer Super 表示消费者用 `super`。

> 如果把列表当作生产者使用，就[不能通过 `add()` 或 `set()` 向 `List<? extends Foo>` 写入任意 `Foo` 实例](why-producer-cant-use-set-and-add-function.md)。但你仍然可以调用 `clear()` 删除所有元素，只要列表实现支持这项操作。
>
> 通配符和其他型变机制保证的是**类型安全**。它们无法保证集合不可变。
>

{style="note"}

### 声明处型变 {id=declaration-site-variance}

假设有一个泛型接口 `Source<T>`，该接口没有任何以 `T` 为参数的方法，只有返回 `T` 类型值的方法：

```java
// Java
interface Source<T> {
    T nextT();
}
```

如果一个 `Source` 只能产生 `T`，就可以安全地把产生 `String` 的对象当作产生 `Object` 的对象来使用。但 Java 的泛型默认具有不变性，因此下面的赋值仍然无法通过编译。

```java
// Java
void demo(Source<String> strs) {
    Source<Object> objects = strs; // !!! 在Java中不允许
    // ...
}
```

在 Java 中，可以将变量声明为 `Source<? extends Object>` 来解决这个问题。由于 `Source` 的方法只返回 `T`，加上通配符并没有减少可调用的方法，却需要在使用处反复写出更复杂的类型。

在 Kotlin 中，可以直接在声明 `Source` 时用 `out` 修饰类型形参 `T`，告诉编译器 `Source<T>` 只产生 `T` 类型的值。这称为**声明处型变**。

```kotlin
interface Source<out T> {
    fun nextT(): T
}

fun demo(strs: Source<String>) {
    val objects: Source<Any> = strs // 这是可以的，因为 T 是一个协变参数
    // ...
}
```

如果将类 `C` 的类型形参 `T` 声明为 `out T`，那么在对外公开的成员中，`T` 通常只能出现在输出位置。你可以把 `C` 看作 `T` 的**生产者**。如果 `Derived` 是 `Base` 的子类型，就可以安全地把 `C<Derived>` 当作 `C<Base>` 使用。

换句话说，类 `C` 对类型形参 `T` 是[**协变**](type-covariant.md)的，也可以说 `T` 是[**协变**](type-covariant.md)类型形参。

`out` 是型变修饰符。它写在类型形参的声明中，因此这种方式称为**声明处型变**。Java 则在使用泛型类型时通过通配符表达[协变](type-covariant.md)，这种方式称为**使用处型变**。

与 `out` 对应的是 `in`。它让类型形参**逆变**，表示这个类型的值供对象消费。以 `Comparable` 为例，能够与任意 `Number` 比较的对象，自然也能与 `Double` 比较。

```kotlin
interface Comparable<in T> {
    operator fun compareTo(other: T): Int
}

fun demo(x: Comparable<Number>) {
    x.compareTo(1.0) // 1.0 具有类型 Double，它是 Number 的子类型
    // 因此，你可以将 x 分配给类型为 Comparable<Double> 的变量
    val y: Comparable<Double> = x // OK!
}
```

`in` 和 `out` 直观地表示值的流向。C# 也使用这两个关键字。在 Kotlin 中，可以把前面的 PECS 规则概括得更简单。

借用一下[存在主义](https://en.wikipedia.org/wiki/Existentialism)的说法，把注意力放在对象扮演的角色上。**消费者逆变，生产者协变。**

## 类型投影 {id=type-projections}

### 使用处型变：类型投影 {id=use-site-variance-type-projections}

如果一个类只产生 `T`，在声明时使用 `out` 就能表达协变。但有些类既要产生 `T`，又要消费 `T`，例如 `Array`。

```kotlin
class Array<T>(val size: Int) {
    operator fun get(index: Int): T { ... }
    operator fun set(index: Int, value: T) { ... }
}
```

由于 `Array` 既读取又写入 `T` 类型的值，它对 `T` 是不变的。看看这给下面的函数带来了什么限制。

```kotlin
fun copy(from: Array<Any>, to: Array<Any>) {
    assert(from.size == to.size)
    for (i in from.indices)
        to[i] = from[i]
}
```

这个函数将元素从一个数组复制到另一个数组。试着用它复制下面的数组。

```kotlin
val ints: Array<Int> = arrayOf(1, 2, 3)
val any = Array<Any>(3) { "" } 
copy(ints, any)
//   ^ 类型为 Array<Int>，但期望的是 Array<Any>
```

`Array<T>` 对 `T` 是不变的，因此 `Array<Int>` 和 `Array<Any>` 互相都不是对方的子类型。只看签名，`copy` 完全可以向 `from` 写入一个字符串。如果允许把整数数组当作 `Array<Any>` 传入，这种写入就会破坏类型安全。

要在函数签名中明确限制 `copy` 向 `from` 写入元素，可以这样声明：

```kotlin
fun copy(from: Array<out Any>, to: Array<Any>) { ... }
```

这就是**类型投影**。通过 `Array<out Any>` 访问 `from` 时，可以用 `get()` 读取元素并将结果当作 `Any`，但不能用 `set()` 写入任意值。投影只限制通过这个引用能执行的操作。这里的**使用处型变**与 Java 泛型中的 `? extends Object` 类似。

你也可以使用 `in` 进行类型投影：

```kotlin
fun fill(dest: Array<in String>, value: String) { ... }
```

`Array<in String>` 的含义类似于 Java 泛型中的 `? super String`。可以把 `Array<String>`、`Array<CharSequence>` 或 `Array<Any>` 传给 `fill()`，因为这三种数组都能安全地接收字符串。

### 星投影（`*` 投影） {id=星投影}

有时你不知道具体的类型实参，却仍然需要安全地操作泛型对象。可以使用一种投影，让这个泛型类型的所有具体实例化类型都是该投影的子类型。

Kotlin 为此提供了**星投影**语法。它的含义取决于类型形参的型变方式。

- 对于 `Foo<out T : TUpper>`，其中 `T` 是具有上界 `TUpper` 的协变类型参数，`Foo<*>` 相当于 `Foo<out TUpper>`。
  这意味着当 `T` 是未知的时候，你可以安全地从 `Foo<*>` 中_读取_ `TUpper` 的值。
- 对于 `Foo<in T>`，其中 `T` 是逆变类型参数，`Foo<*>` 相当于 `Foo<in Nothing>`。
  这意味着在 `T` 未知的情况下，没有安全的方式可以_写入_ `Foo<*>`。
- 对于 `Foo<T : TUpper>`，`T` 是上界为 `TUpper` 的不变类型形参。读取时，`Foo<*>` 相当于 `Foo<out TUpper>`。写入时，它相当于 `Foo<in Nothing>`。

如果泛型类型有多个类型参数，则每个参数都可以独立投影。
例如，如果该类型声明为 `interface Function<in T, out U>`，则可以使用以下星投影：

* `Function<*, String>` 意味着 `Function<in Nothing, String>`。
* `Function<Int, *>` 意味着 `Function<Int, out Any?>`。
* `Function<*, *>` 意味着 `Function<in Nothing, out Any?>`。

> 星投影的用法类似于 Java 中省略类型实参的原始类型（raw type），但保留了类型安全检查。
>
{style="note"}

### 捕获类型 {id=captured-types}

使用 `out T` 或 `in T` 等类型投影时，编译器在内部用[*捕获类型*](https://kotlinlang.org/spec/type-system.html#type-capturing)表示具体类型未知、上下界已知的类型。

你无法在 Kotlin 源代码中直接写出捕获类型，但经常能在编译器的诊断信息中看到它，例如 `CapturedType(out X)`。下面这条类型不匹配的诊断信息就包含捕获类型。

```kotlin
val array: Array<out CharSequence> = arrayOf("str")
val item: Int = array.get(0)
// Initializer type mismatch: expected 'Int', actual 'CapturedType(out CharSequence)'
```

编译器根据捕获类型的上界确定读取结果的类型，根据下界判断哪些值可以安全写入。

```kotlin
// The projected type is Array<out CharSequence>
val array: Array<out CharSequence> = arrayOf("Kotlin")

// The get() read operation uses the captured type's upper bound, CharSequence
val item = array.get(0)

// The set() write operation uses the captured type's lower bound, Nothing,
// which results in an error
array.set(0, "New value")
// Receiver type 'Array<out CharSequence>' contains out projection
// which prohibits the use of 'fun set(index: Int, value: T): Unit'
```

在这个例子中，读写操作受到不同的限制。

* `array` 的类型是 `Array<out CharSequence>`。编译器用一个上界为 `CharSequence`、下界为 `Nothing` 的捕获类型表示投影后的类型实参 `out CharSequence`。
* 调用 `get()` 时，编译器用上界 `CharSequence` 近似表示捕获类型，因此将 `item` 的类型推断为 `CharSequence`。
* 调用 `set()` 时，编译器需要确保写入的值符合下界 `Nothing`。由于 `Nothing` 没有实例，编译器无法保证写入操作安全，因此会报错。

## 泛型函数 {id=泛型函数}

函数也可以声明类型形参。类型形参列表写在函数名之前。

```kotlin
fun <T> singletonList(item: T): List<T> {
    // ...
}

fun <T> T.basicToString(): String { // 扩展函数
    // ...
}
```

要调用泛型函数，在调用点的函数名之后指定类型实参：

```kotlin
val l = singletonList<Int>(1)
```

如果编译器能够从上下文推断出类型实参，就可以省略它们。下面的写法同样有效。

```kotlin
val l = singletonList(1)
```

## 泛型约束 {id=泛型约束}

**泛型约束**可以限制哪些类型可以用作某个类型形参的实参。

### 上界 {id=上界}

最常见的约束类型是**上界**，它对应于 Java 的 `extends` 关键字：

```kotlin
fun <T : Comparable<T>> sort(list: List<T>) {  ... }
```

冒号后面的类型是上界。在这里，作为 `T` 传入的类型必须满足 `T` 是 `Comparable<T>` 的子类型这一条件。例如：

```kotlin
sort(listOf(1, 2, 3)) // OK。Int 是 Comparable<Int> 的子类型
sort(listOf(HashMap<Int, String>())) // 错误：HashMap<Int, String> 不是 Comparable<HashMap<Int, String>> 的子类型
```

如果没有显式指定，上界默认为 `Any?`。尖括号内只能为每个类型形参指定一个上界。如果同一个类型形参需要满足多个上界约束，请使用单独的 `where` 子句。

```kotlin
fun <T> copyWhenGreater(list: List<T>, threshold: T): List<String>
    where T : CharSequence,
          T : Comparable<T> {
    return list.filter { it > threshold }.map { it.toString() }
}
```

类型实参必须同时满足 `where` 子句中的所有约束。上例中的 `T` 必须同时实现 `CharSequence` 和 `Comparable<T>`。

## 绝对非空类型 {id=definitely-non-nullable-types}

为了方便与 Java 泛型类和接口互操作，Kotlin 支持用 `T & Any` 表示类型形参 `T` 的**绝对非空类型**。即使 `T` 的实际类型实参可空，`T & Any` 也不接受 `null`。

这种写法要求类型形参具有可空的[上界](#上界)。

一个常见场景是重写 Java 方法，其中的泛型参数或返回值带有 `@NotNull` 注解。例如，考虑下面的 `load()` 方法。

```java
import org.jetbrains.annotations.*;

public interface Game<T> {
    public T save(T x) {}
    @NotNull
    public T load(@NotNull T x) {}
}
```

在 Kotlin 中重写 `load()` 时，使用 `T1 & Any` 表示绝对非空的参数和返回值类型。

```kotlin
interface ArcadeGame<T1> : Game<T1> {
    override fun save(x: T1): T1
    // T1 绝对不可为空
    override fun load(x: T1 & Any): T1 & Any
}
```

在仅使用 Kotlin 的情况下，你不太可能需要显式声明绝对非空类型，因为 Kotlin 的类型推断会为你处理这个问题。

## 类型擦除 {id=类型擦除}

Kotlin 在编译时检查泛型代码的类型安全。运行时，泛型实例通常不保留实际的类型实参信息，这称为**类型擦除**。例如，仅凭运行时类型无法区分 `Foo<Bar>` 和 `Foo<Baz?>` 的实例，只能确定它们都是 `Foo<*>`。

### 泛型类型检查和转换 {id=泛型类型检查和转换}

受类型擦除的限制，运行时通常无法检查某个实例是否具有指定的类型实参。因此，当类型实参在编译时未知时，编译器不允许 `ints is List<Int>` 这样的检查，也不允许用普通类型形参进行 `list is T` 检查。可以改用星投影类型来检查对象。

```kotlin
if (something is List<*>) {
    something.forEach { println(it) } // 项目的类型为 `Any?`
}
```

如果类型实参在编译时已经确定，就可以只检查或转换类型中不涉及泛型的部分。这种情况下可以省略尖括号。

```kotlin
fun handleStrings(list: MutableList<String>) {
    if (list is ArrayList) {
        // `list` 智能转换为 `ArrayList<String>`
    }
}
```

类型转换也可以使用这种省略类型实参的写法，例如 `list as ArrayList`。

泛型函数调用的类型实参通常也只在编译时检查。在函数体内，不能直接用普通类型形参做 `is` 检查，`foo as T` 也属于未经检查的转换。

带有[具化类型参数](https://kotlinlang.org/docs/inline-functions.html#reified-type-parameters)的内联函数是个例外。编译器在各个调用处内联实际的类型实参，从而支持针对该类型的检查和转换。不过，如果 `T` 本身是泛型类型，`arg is T` 也无法恢复 `arg` 实例内部已被擦除的类型实参。

```kotlin
//sampleStart
inline fun <reified A, reified B> Pair<*, *>.asPairOf(): Pair<A, B>? {
    if (first !is A || second !is B) return null
    return first as A to second as B
}

val somePair: Pair<Any?, Any?> = "items" to listOf(1, 2, 3)


val stringToSomething = somePair.asPairOf<String, Any>()
val stringToInt = somePair.asPairOf<String, Int>()
val stringToList = somePair.asPairOf<String, List<*>>()
val stringToStringList = somePair.asPairOf<String, List<String>>() // 编译通过但破坏了类型安全！
// 展开示例以获取更多详细信息

//sampleEnd

fun main() {
    println("stringToSomething = " + stringToSomething)
    println("stringToInt = " + stringToInt)
    println("stringToList = " + stringToList)
    println("stringToStringList = " + stringToStringList)
    //println(stringToStringList?.second?.forEach() {it.length}) // 这会抛出ClassCastException，因为列表项不是String类型。
}
```
{kotlin-runnable="true"}

### 未经检查的强制类型转换 {id=未经检查的强制类型转换}

像 `foo as List<String>` 这样的转换无法在运行时完整验证。有时，程序的整体逻辑能够保证转换安全，但编译器无法推断出这一点。这时可能需要使用未经检查的强制类型转换。

```kotlin
fun readDictionary(file: File): Map<String, *> = file.inputStream().use { 
    TODO("读取字符串到任意元素的映射。")
}

// 我们保存了一个带有`Int`的映射到这个文件
val intsFile = File("ints.dictionary")

// 警告：未经检查的强制类型转换：`Map<String, *>` 到 `Map<String, Int>`
val intsDictionary: Map<String, Int> = readDictionary(intsFile) as Map<String, Int>
```
最后一行的强制类型转换会触发警告。运行时无法完整验证这次转换，编译器也无法保证映射中的值都是 `Int`。

为了避免未经检查的强制类型转换，你可以重新设计程序结构。
在上面的示例中，你可以使用 `DictionaryReader<T>` 和 `DictionaryWriter<T>` 接口，为不同类型提供类型安全的实现。
你可以引入合理的抽象，将未经检查的强制类型转换从调用点移动到实现细节。合理使用 [泛型型变](#型变) 也能有所帮助。

在泛型函数中，[具化类型参数](inline-functions.md#reified-type-parameters)可以让 `arg as T` 这样的转换得到运行时检查，但如果目标类型本身还包含被擦除的类型实参，检查就无法覆盖这些实参。

确认转换安全后，可以在相应的语句或声明上添加 `@Suppress("UNCHECKED_CAST")` 注解，抑制警告。

```kotlin
inline fun <reified T> List<*>.asListOfType(): List<T>? =
    if (all { it is T })
        @Suppress("UNCHECKED_CAST")
        this as List<T> else
        null
```

> **在 JVM 上**，[数组类型](arrays.md)（`Array<Foo>`）会保留元素擦除后的运行时类型，因此可以对数组转换进行部分检查。元素类型的可空性和实际类型实参仍会被擦除。例如，只要 `foo` 在运行时是元素类型为 `List` 的数组，`foo as Array<List<String>?>` 就可能成功。这个检查无法确认列表元素都是字符串。
>
{style="note"}

## 用于类型实参的下划线运算符 {id=用于类型实参的下划线运算符}

显式指定一部分类型实参时，可以用下划线 `_` 占据其他类型实参的位置，让编译器推断它们。

```kotlin
abstract class SomeClass<T> {
    abstract fun execute(): T
}

class SomeImplementation : SomeClass<String>() {
    override fun execute(): String = "Test"
}

class OtherImplementation : SomeClass<Int>() {
    override fun execute(): Int = 42
}

object Runner {
    inline fun <reified S : SomeClass<T>, T> run(): T {
        return S::class.java.getDeclaredConstructor().newInstance().execute()
    }
}

fun main() {
    // T 被推断为 String，因为 SomeImplementation 派生自 SomeClass<String>
    val s = Runner.run<SomeImplementation, _>()
    assert(s == "Test")

    // T 被推断为 Int，因为 OtherImplementation 派生自 SomeClass<Int>
    val n = Runner.run<OtherImplementation, _>()
    assert(n == 42)
}
```
