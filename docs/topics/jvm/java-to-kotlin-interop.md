[//]: # (title: 在 Java 中调用 Kotlin)

在 Java 中可以轻松地调用 Kotlin 代码。比如，可以在 Java 方法中无缝创建和操作 Kotlin 类的实例。
然而，在将 Kotlin 代码集成到 Java 中时，需要注意 Java 和 Kotlin 之间的一些差异。
在本页中，我们将描述如何调整 Kotlin 代码与其 Java 客户端的互操作性。

## 属性 {id=properties}

Kotlin 属性会被编译为以下 Java 元素：

 * 一个 getter 方法，名称是在属性名前加上前缀 `get`。
 * 一个 setter 方法，名称是在属性名前加上前缀 `set`（仅适用于 `var` 属性）。
 * 一个与属性同名的私有字段（仅适用于具有幕后字段的属性）。

例如，`var firstName: String` 会编译为以下 Java 声明：

```java
private String firstName;

public String getFirstName() {
    return firstName;
}

public void setFirstName(String firstName) {
    this.firstName = firstName;
}
```

如果属性名以 `is` 开头，命名规则会有所不同。getter 与属性同名，setter 的名称则通过将开头的 `is` 替换为 `set` 得到。例如，属性 `isOpen` 对应的 getter 为 `isOpen()`，setter 为 `setOpen()`。此规则适用于所有类型的属性，包括 `Boolean`。

## 包级函数 {id=package-level-functions}

在 `org.example` 包中的文件 `app.kt` 中声明的所有函数和属性，包括扩展函数，
都会被编译成一个名为 `org.example.AppKt` 的 Java 类的静态方法。

```kotlin
// app.kt
package org.example

class Util

fun getTime() { /*...*/ }

```

```java
// Java
new org.example.Util();
org.example.AppKt.getTime();
```

要为生成的 Java 类设置自定义名称，可以使用 `@JvmName` 注解：

```kotlin
@file:JvmName("DemoUtils")

package org.example

class Util

fun getTime() { /*...*/ }

```

```java
// Java
new org.example.Util();
org.example.DemoUtils.getTime();
```

如果多个文件具有相同的生成的 Java 类名称（相同的包和名称，或使用相同的
[`@JvmName`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-name/index.html) 注解），通常会报错。
但是，编译器可以生成一个单一的 Java Facade 类，该类具有指定的名称，并包含所有具有该名称的文件中的所有声明。
要启用生成这样的 Facade 类，可以在所有相关文件中使用
[`@JvmMultifileClass`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-multifile-class/index.html) 注解。

```kotlin
// oldutils.kt
@file:JvmName("Utils")
@file:JvmMultifileClass

package org.example

fun getTime() { /*...*/ }
```

```kotlin
// newutils.kt
@file:JvmName("Utils")
@file:JvmMultifileClass

package org.example

fun getDate() { /*...*/ }
```

```java
// Java
org.example.Utils.getTime();
org.example.Utils.getDate();
```

## 实例字段 {id=instance-fields}

要将 Kotlin 属性作为字段暴露给 Java，可以为其添加 [`@JvmField`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-field/index.html) 注解。生成的字段与属性的可见性相同。要使用 `@JvmField`，属性必须满足以下条件：
* 具有幕后字段
* 非私有
* 不带 `open`、`override` 或 `const` 修饰符
* 非委托属性

```kotlin
class User(id: String) {
    @JvmField val ID = id
}
```

```java
// Java
class JavaClient {
    public String getID(User user) {
        return user.ID;
    }
}
```

[延迟初始化](properties.md#late-initialized-properties-and-variables)的属性也会作为字段暴露。字段的可见性与 `lateinit` 属性的 setter 相同。

## 静态字段 {id=static-fields}

在具名对象或伴生对象中声明的 Kotlin 属性具有静态幕后字段。该字段分别位于具名对象本身或包含伴生对象的类中。

这些字段通常是私有的，可以通过以下任一方式对外公开：

- [`@JvmField`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-field/index.html) 注解
- `lateinit` 修饰符
- `const` 修饰符
 
为此类属性添加 `@JvmField` 注解会使其成为一个静态字段，且具有与属性本身相同的可见性。

```kotlin
class Key(val value: Int) {
    companion object {
        @JvmField
        val COMPARATOR: Comparator<Key> = compareBy<Key> { it.value }
    }
}
```

```java
// Java
Key.COMPARATOR.compare(key1, key2);
// Key 类中的 public static final 字段
```

在对象或伴生对象中的 [延迟初始化](properties.md#late-initialized-properties-and-variables) 属性具有静态的幕后字段，且其可见性与属性 setter 的可见性相同。

```kotlin
object Singleton {
    lateinit var provider: Provider
}
```

```java
// Java
Singleton.provider = new Provider();
// 在 Singleton 类中的 public static 非-final 字段
```

声明为 `const` 的属性（无论是在类中还是在顶层）都会在 Java 中转换为静态字段：

```kotlin
// file example.kt

object Obj {
    const val CONST = 1
}

class C {
    companion object {
        const val VERSION = 9
    }
}

const val MAX = 239
```

在 Java 中:

```java
int constant = Obj.CONST;
int max = ExampleKt.MAX;
int version = C.VERSION;
```

## 静态方法 {id=static-methods}

Kotlin 将包级函数编译为静态方法。对于具名对象或伴生对象中的函数，也可以添加 [`@JvmStatic`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.jvm/-jvm-static/) 注解来生成静态方法。

如果为伴生对象中的函数添加 `@JvmStatic`，编译器会同时在外围类中生成静态方法，在伴生对象中生成实例方法：

```kotlin
// Kotlin
class C {
    companion object {
        @JvmStatic fun callStatic() {}
        fun callNonStatic() {}
    }
}
```

在 Java 中，既可以通过外层类调用 `callStatic()`，也可以通过伴生对象调用它，而 `callNonStatic()` 只能通过伴生对象调用：

```java
// Java
C.callStatic();              // Success
C.callNonStatic();           // Error: not a static method
C.Companion.callStatic();    // Instance method remains
C.Companion.callNonStatic(); // Success
```

对于具名对象（单例），`@JvmStatic` 会将函数编译为对象所属类的静态方法，不会另行生成实例方法：

```kotlin
// Kotlin
object Obj {
    @JvmStatic fun callStatic() {}
    fun callNonStatic() {}
}
```

在 Java 中，可以通过具名对象调用 `callStatic()` 方法，而 `callNonStatic()` 只能通过单例实例调用：

```java
// Java
Obj.callStatic();             // Success
Obj.callNonStatic();          // Error: not a static method
Obj.INSTANCE.callNonStatic(); // Success, the call passed through the singleton instance
```

你还可以使用 `@JvmStatic` 注解接口伴生对象中的函数。这些函数会编译为接口中的静态方法：

```kotlin
interface ChatBot {
    companion object {
        @JvmStatic fun greet(username: String) {
            println("Hello, $username")
        }
    }
}
```

也可以为具名对象或伴生对象的属性添加 `@JvmStatic` 注解，使其 getter 和 setter 成为具名对象或包含该伴生对象的类的静态成员。

## 接口中的默认方法 {id=default-methods-in-interfaces}

以 JVM 为目标平台时，Kotlin 会将接口中有实现的函数编译为[默认方法](https://docs.oracle.com/javase/tutorial/java/IandI/defaultmethods.html)，除非[另有配置](#compatibility-modes-for-default-methods)。Java 类可以直接继承接口中的这些具体方法，无需重新实现。

以下是一个带有默认方法的 Kotlin 接口示例：

```kotlin
interface Robot {
    fun move() { println("~walking~") }  // 在 Java 接口中将成为默认方法
    fun speak(): Unit
}
```

该默认实现对于实现该接口的 Java 类是可用的。

```java
// Java 实现
public class C3PO implements Robot {
    // Robot 中的 move() 实现隐式可用
    @Override
    public void speak() {
        System.out.println("I beg your pardon, sir");
    }
}
```

```java
C3PO c3po = new C3PO();
c3po.move(); // 来自 Robot 接口的默认实现
c3po.speak();
```

接口的实现类可以重写默认方法。

```java
//Java
public class BB8 implements Robot {
    // 自定义的默认方法实现
    @Override
    public void move() {
        System.out.println("~rolling~");
    }

    @Override
    public void speak() {
        System.out.println("Beep-beep");
    }
}
```

### 默认方法的兼容模式 {id=compatibility-modes-for-default-methods}

Kotlin 提供三种模式来控制如何将接口中的函数编译为 JVM 默认方法。这些模式决定了编译器是否生成兼容性桥接方法以及 `DefaultImpls` 类中的静态方法。

可以通过 `-jvm-default` 编译器选项选择模式：

> `-jvm-default` 编译器选项取代了已弃用的 `-Xjvm-default` 选项。
>
{style="note"}

了解更多关于兼容模式的信息：

#### enable {initial-collapse-state="collapsed" collapsible="true"}

这是默认模式。编译器会在接口中生成默认实现，并生成兼容性桥接方法和 `DefaultImpls` 类，以兼容旧版编译器生成的 Kotlin 代码。

#### no-compatibility {initial-collapse-state="collapsed" collapsible="true"}

仅在接口中生成默认实现，跳过兼容性桥接方法和 `DefaultImpls` 类。如果新项目无需与依赖 `DefaultImpls` 类的代码交互，可以使用此模式。它可能破坏与旧版 Kotlin 代码的二进制兼容性。

> 使用接口委托时，所有接口方法都会委托给相应的对象。
>
{style="note"}

#### disable {initial-collapse-state="collapsed" collapsible="true"}

禁用接口中的默认实现，仅生成兼容性桥接方法和 `DefaultImpls` 类。

## 可见性 {id=visibility}

Kotlin 的可见性修饰符映射到 Java 时遵循以下规则：

* `private` 成员仍为 `private`。
* `private` 顶层声明在 Java 中仍为 `private` 顶层声明。如果从类内部访问，还会生成包私有的访问器。
* `protected` 成员仍为 `protected`。

  Java 允许同一包中的其他类访问受保护成员，Kotlin 则不允许。
* `internal` 声明在 Java 中变为 `public`。

  Kotlin 编译器会在字节码中改编 `internal` 成员的名称。这既能避免意外的跨模块重写（例如从 Java 继承 Kotlin 类时），也允许对签名相同的成员进行重载。

  `internal` 类的公有成员名称保持不变，仍可从 Java 调用。
* `public` 成员仍为 `public`。

## KClass {id=kclass}

有时你需要调用一个 Kotlin 方法，该方法的参数类型是 `KClass`。  
从 `Class` 到 `KClass` 没有自动转换，因此你需要通过调用等效的
`Class<T>.kotlin` 扩展属性来手动进行转换：

```kotlin
kotlin.jvm.JvmClassMappingKt.getKotlinClass(MainView.class)
```

## 使用 @JvmName 处理签名冲突 {id=handling-signature-clashes-with-jvmname}

有时需要为 Kotlin 具名函数在 JVM 字节码中指定不同的名称。最典型的场景与*类型擦除*有关：

```kotlin
fun List<String>.filterValid(): List<String>
fun List<Int>.filterValid(): List<Int>
```

这两个函数不能并排定义，因为它们的 JVM 签名是相同的：`filterValid(Ljava/util/List;)Ljava/util/List;`。  
如果我们确实希望它们在 Kotlin 中具有相同的名称，可以通过
[`@JvmName`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-name/index.html)
注解其中一个（或两个），并指定一个不同的名称作为参数：

```kotlin
fun List<String>.filterValid(): List<String>

@JvmName("filterValidInt")
fun List<Int>.filterValid(): List<Int>
```

在 Kotlin 中，这两个函数都可以通过 `filterValid` 调用。在 Java 中，它们的名称分别为 `filterValid` 和 `filterValidInt`。

如果需要同时声明属性 `x` 和函数 `getX()`，也可以使用相同的技巧：

```kotlin
val x: Int
    @JvmName("getX_prop")
    get() = 15

fun getX() = 10
```

为了更改没有显式实现 getter 和 setter 的属性的生成访问器方法名称，
可以使用 `@get:JvmName` 和 `@set:JvmName`：

```kotlin
@get:JvmName("x")
@set:JvmName("changeX")
var x: Int = 23
```

## 重载生成 {id=overloads-generation}

通常，即使 Kotlin 函数的参数有默认值，Java 也只能看到包含所有参数的完整签名。

可以使用 [`@IntroducedAt`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-introduced-at/) 或 [`@JvmOverloads`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-overloads/index.html) 注解为可选参数生成重载。

为已发布的 API 添加可选参数时，如果希望按各参数的引入版本生成重载，请使用 `@IntroducedAt`。编译器会根据版本信息自动生成相应的隐藏重载。

按版本生成重载有助于保持二进制兼容性，让针对旧版库编译的调用方仍能正常工作。

在下面的示例中，`Button()` 函数在多个 API 版本中陆续增加了可选参数：

```kotlin
fun Button(
    label: String = "",
    color: Color = DefaultColor,
    @IntroducedAt("1.1") borderColor: Color = DefaultBorderColor,
    @IntroducedAt("1.2") borderStyle: Style = DefaultBorderStyle,
    @IntroducedAt("1.2") borderWidth: Int = 1,
    onClick: () -> Unit
) {
    // Function body
}
```

根据这些版本信息，编译器会为原始 API 和每个引入新可选参数的 API 版本生成隐藏重载：

```kotlin
// Original API
Button(
    label: String,
    color: Color,
    onClick: () -> Unit
)

// Version 1.1
Button(
    label: String,
    color: Color,
    borderColor: Color,
    onClick: () -> Unit
)

// Version 1.2
Button(
    label: String,
    color: Color,
    borderColor: Color,
    borderStyle: Style,
    borderWidth: Int,
    onClick: () -> Unit
)
```

要向 Java 调用方公开多个重载，也可以使用 [`@JvmOverloads`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.jvm/-jvm-overloads/index.html) 注解。

这个注解同样适用于构造函数、静态方法等。但是，它不能用于抽象方法，包括在接口中定义的方法。例如，考虑以下具有默认参数值的 `Circle` 类：

```kotlin
class Circle @JvmOverloads constructor(centerX: Int, centerY: Int, radius: Double = 1.0) {
    @JvmOverloads fun draw(label: String, lineWidth: Int = 1, color: String = "red") { /*...*/ }
}
```

对于每个有默认值的参数，编译器都会额外生成一个重载，省略该参数及其右侧所有带默认值的参数。本例会生成以下代码：

```java
// 构造函数：
Circle(int centerX, int centerY, double radius)
Circle(int centerX, int centerY)

// 方法：
void draw(String label, int lineWidth, String color) { }
void draw(String label, int lineWidth) { }
void draw(String label) { }
```

`@IntroducedAt` 和 `@JvmOverloads` 都会生成重载，同时使用可能导致重载冲突，因此编译器会发出警告。如果抑制了警告，编译器会优先采用 `@IntroducedAt` 生成的重载。

如[次构造函数](classes.md#secondary-constructors)一节所述，如果类的主构造函数的所有参数都有默认值，即使没有添加 `@JvmOverloads` 注解，编译器也会生成一个公有的无参构造函数。

## 受检异常 {id=checked-exceptions}

Kotlin 没有受检异常。
因此，Kotlin 函数的 Java 签名通常不会声明抛出的异常。
例如，如果你在 Kotlin 中有一个如下的函数：

```kotlin
// example.kt
package demo

fun writeToFile() {
    /*...*/
    throw IOException()
}
```

并且你想从 Java 中调用它并捕获这个异常：

```java
// Java
try {
    demo.Example.writeToFile();
} catch (IOException e) { 
    // 错误：writeToFile() 没有在 throws 列表中声明 IOException
    // ...
}
```

你会收到来自 Java 编译器的错误消息，因为 `writeToFile()` 没有声明 `IOException`。
为了绕过这个问题，可以在 Kotlin 中使用 [`@Throws`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-throws/index.html)
注解：

```kotlin
@Throws(IOException::class)
fun writeToFile() {
    /*...*/
    throw IOException()
}
```

## 空安全 {id=null-safety}

当从 Java 调用 Kotlin 函数时，没有任何机制阻止我们将 `null` 作为一个非空参数传递。
因此，Kotlin 会为所有期望非空参数的公共函数生成运行时检查。
通过这种方式，我们可以在 Java 代码中立即得到 `NullPointerException`。

## 型变泛型 {id=variant-generics}

当 Kotlin 类使用 [声明处型变](generics.md#declaration-site-variance) 时，有两种方式可以从 Java 代码中看到它们的使用。
例如，假设你有以下类和两个使用它的函数：

```kotlin
class Box<out T>(val value: T)

interface Base
class Derived : Base

fun boxDerived(value: Derived): Box<Derived> = Box(value)
fun unboxBase(box: Box<Base>): Base = box.value
```

将这些函数翻译成 Java 的一种简单方法如下：

```java
Box<Derived> boxDerived(Derived value) { ... }
Base unboxBase(Box<Base> box) { ... }
```

问题在于，在 Kotlin 中你可以写 `unboxBase(boxDerived(Derived()))`，但在 Java 中这是不可能的，
因为在 Java 中，`Box` 类的参数 `T` 是 *不型变* 的，因此 `Box<Derived>` 不是 `Box<Base>` 的子类型。
为了在 Java 中实现这一点，你必须将 `unboxBase` 定义如下：

```java
Base unboxBase(Box<? extends Base> box) { ... }  
```

这个声明使用了 Java 的 *通配符类型* (`? extends Base`)，通过使用站点使用型变来模拟声明处型变，
因为这正是 Java 所提供的。

为了使 Kotlin API 在 Java 中工作，编译器会将协变定义的 `Box`（或者逆变定义的 `Foo`）在作为参数时生成 `Box<Super>` 为
`Box<? extends Super>`（或 `Foo<? super Bar>`）。
当它作为返回值时，则不会生成通配符，因为否则 Java 客户端必须处理它们（这与常见的 Java 编程风格不符）。
因此，我们示例中的函数实际上被翻译如下：

```java

// 返回类型 - 无通配符
Box<Derived> boxDerived(Derived value) { ... }
 
// 参数 - 通配符
Base unboxBase(Box<? extends Base> box) { ... }
```

> 当参数类型是 `final` 时，通常没有必要生成通配符，因此 `Box<String>` 始终是 `Box<String>`，无论它处于什么位置。
>
> {style="note"}

如果你需要在默认情况下没有生成的通配符，可以使用 `@JvmWildcard` 注解：

```kotlin
fun boxDerived(value: Derived): Box<@JvmWildcard Derived> = Box(value)
// 会被翻译成
// Box<? extends Derived> boxDerived(Derived value) { ... }
```

相反，如果你不需要生成通配符的地方，可以使用 `@JvmSuppressWildcards` 注解：

```kotlin
fun unboxBase(box: Box<@JvmSuppressWildcards Base>): Base = box.value
// 会被翻译成
// Base unboxBase(Box<Base> box) { ... }
```

>`@JvmSuppressWildcards` 不仅可以用于单个类型实参，还可以用于整个声明，比如函数或类，从而抑制其中所有通配符的生成。
>
{style="note"}

### `Nothing` 类型的翻译 {id=translation-of-type-nothing}
 
类型 [`Nothing`](exceptions.md#nothing-type) 是特殊的，因为它在 Java 中没有自然的对应类型。
实际上，所有 Java 引用类型，包括 `java.lang.Void`，都接受 `null` 作为值，而 `Nothing` 甚至不接受 `null`。
因此，这个类型在 Java 中无法准确表示。这就是为什么 Kotlin 在使用 `Nothing` 类型的参数时，会生成一个原始类型：

```kotlin
fun emptyList(): List<Nothing> = listOf()
// 会被翻译成
// List emptyList() { ... }
```

## 内联值类 {id=inline-value-classes}

<primary-label ref="experimental-general"/>

为了让 Java 代码能够方便地使用 Kotlin 的[内联值类](inline-classes.md)，可以使用 [`@JvmExposeBoxed`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.jvm/-jvm-expose-boxed/) 注解或 `-Xjvm-expose-boxed` 编译器选项，让 Kotlin 为 Java 互操作生成所需的装箱表示。

默认情况下，Kotlin 编译内联值类时使用**未装箱表示**，Java 通常无法直接访问。例如，无法从 Java 调用 `MyInt` 类的构造函数：

```kotlin
@JvmInline
value class MyInt(val value: Int)
```

因此以下 Java 代码会编译失败：

```java
MyInt input = new MyInt(5);
```

可以使用 `@JvmExposeBoxed` 注解让 Kotlin 生成可从 Java 直接调用的公有构造函数。可以在以下层级应用此注解，精确控制向 Java 公开的内容：

* 类
* 构造函数
* 函数

使用 `@JvmExposeBoxed` 前，必须先通过 `@OptIn(ExperimentalStdlibApi::class)` 显式选择使用这项实验性 API。例如：

```kotlin
@OptIn(ExperimentalStdlibApi::class)
@JvmExposeBoxed
@JvmInline
value class MyInt(val value: Int)

@OptIn(ExperimentalStdlibApi::class)
@JvmExposeBoxed
fun MyInt.timesTwoBoxed(): MyInt = MyInt(this.value * 2)
```

添加这些注解后，Kotlin 会为 `MyInt` 类生成 Java 可访问的构造函数，**还会**为扩展函数生成使用值类装箱表示的版本。因此以下 Java 代码可以正常运行：

```java
MyInt input = new MyInt(5);
MyInt output = ExampleKt.timesTwoBoxed(input);
```

要对模块中的所有内联值类以及使用这些类的函数应用此行为，请使用 `-Xjvm-expose-boxed` 选项编译模块。其效果相当于为模块中的每个声明添加 `@JvmExposeBoxed` 注解。

### 继承的函数 {id=inherited-functions}

`@JvmExposeBoxed` 注解不会自动为继承的函数生成装箱表示。
 
要为继承的函数生成所需的装箱表示，请在实现类或子类中重写该函数：
 
```kotlin
interface IdTransformer {
    fun transformId(rawId: UInt): UInt = rawId
}

// Doesn't generate a boxed representation for the transformId() function
@OptIn(ExperimentalStdlibApi::class)
@JvmExposeBoxed
class LightweightTransformer : IdTransformer

// Generates a boxed representation for the transformId() function
@OptIn(ExperimentalStdlibApi::class)
@JvmExposeBoxed
class DefaultTransformer : IdTransformer {
    override fun transformId(rawId: UInt): UInt = super.transformId(rawId)
}
```

要了解 Kotlin 的继承机制以及如何用 `super` 关键字调用超类的实现，请参阅[继承](inheritance.md#调用超类实现)。
