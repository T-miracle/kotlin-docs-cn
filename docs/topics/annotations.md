[//]: # (title: 注解)

注解是附加在代码元素上的元数据标记。工具和框架可以在编译期或运行时读取这些元数据，并据此执行相应操作。

使用注解可以简化常见任务并实现自动化，例如生成样板代码、检查编码规范或编写文档。

> 如果想开发自己的注解处理器，可以使用 [Kotlin 符号处理（KSP）](ksp-overview.md) API。
>
{style="tip"}

## 声明 {id=declaration}

注解是一种特殊的类。要声明注解，请在 `class` 前加上 `annotation` 关键字。

```kotlin
annotation class Fancy
```

可以用元注解标记注解类，进一步规定注解的使用方式。

* [`@Target`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-target/index.html) 指定可以用该注解标记哪些代码元素，例如类、函数、属性和表达式。
* [`@Retention`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-retention/index.html) 指定是否将注解保存在编译后的类文件中，以及能否在运行时通过反射访问它。默认情况下，注解会保存在类文件中，并且在运行时可见。
* [`@Repeatable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-repeatable/index.html) 允许在同一个元素上多次使用同一种注解。
* [`@MustBeDocumented`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-must-be-documented/index.html) 表明该注解是公开 API 的一部分，生成 API 文档时应在类或方法签名中显示它。

```kotlin
@Target(AnnotationTarget.CLASS, AnnotationTarget.FUNCTION,
        AnnotationTarget.TYPE_PARAMETER, AnnotationTarget.VALUE_PARAMETER,
        AnnotationTarget.EXPRESSION)
@Retention(AnnotationRetention.SOURCE)
@MustBeDocumented
annotation class Fancy
```

## 用法 {id=usage}

```kotlin
@Fancy class Foo {
    @Fancy fun baz(@Fancy foo: Int): Int {
        return (@Fancy 1)
    }
}
```

要为类的主构造函数添加注解，必须显式写出 `constructor` 关键字，并把注解放在它之前。

```kotlin
class Foo @Inject constructor(dependency: MyDependency) { ... }
```

你还可以给属性访问器添加注解：

```kotlin
class Foo {
    var x: MyDependency? = null
        @Inject set
}
```

## 构造函数 {id=constructors}

注解类的构造函数可以有参数。

```kotlin
annotation class Special(val why: String)

@Special("example") class Foo {}
```

允许的参数类型有：

* 与 Java 原始类型对应的 Kotlin 类型，例如 `Int` 和 `Long`
* 字符串
* 类引用（如 `Foo::class`）
* 枚举类型
* 其他注解
* 上述类型的数组

注解参数不能使用可空类型，因为 JVM 不支持将 `null` 存储为注解属性值。

如果将一个注解作为另一个注解的实参，内层注解的名称前无需添加 `@`。

```kotlin
annotation class ReplaceWith(val expression: String)

annotation class Deprecated(
        val message: String,
        val replaceWith: ReplaceWith = ReplaceWith(""))

@Deprecated("This function is deprecated, use === instead", ReplaceWith("this === other"))
```

如果要将类作为注解实参，请将相应参数声明为 [`KClass`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect/-k-class/index.html) 类型。Kotlin 编译器会自动将其转换为 Java 的 `Class` 类型，让 Java 代码可以正常访问该注解及其参数。

```kotlin
import kotlin.reflect.KClass

annotation class Ann(val arg1: KClass<*>, val arg2: KClass<out Any>)

@Ann(String::class, Int::class) class MyClass
```

## 实例化 {id=instantiation}

在 Java 中，注解类型是一种特殊的接口，可以通过实现该接口来创建实例。在 Kotlin 中，你可以直接在普通代码中调用注解类的构造函数，使用返回的实例。

```kotlin
annotation class InfoMarker(val info: String)

fun processInfo(marker: InfoMarker): Unit = TODO()

fun main(args: Array<String>) {
    if (args.isNotEmpty())
        processInfo(getAnnotationReflective(args))
    else
        processInfo(InfoMarker("default"))
}
```

有关注解类实例化的详细信息，请参阅[相应的 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/annotation-instantiation.md)。

## Lambda 表达式 {id=lambdas}

还可以为 lambda 表达式添加注解。编译器会将注解应用到承载 lambda 函数体的 `invoke()` 方法上。对于 [Quasar](https://docs.paralleluniverse.co/quasar/) 这类通过注解控制并发的框架，这种写法很有用。

```kotlin
annotation class Suspendable

val f = @Suspendable { Fiber.sleep(10) }
```

## 注解的使用处目标 {id=annotation-use-site-targets}

一个 Kotlin 属性或主构造函数参数在编译后可能对应多个 Java 元素。因此，添加注解时，生成的 Java 字节码中可能有多个位置可以放置这个注解。要精确指定注解的目标，可以使用以下语法。

```kotlin
class Example(@field:Ann val foo,    // annotate only the Java field
              @get:Ann val bar,      // annotate only the Java getter
              @param:Ann val quux)   // annotate only the Java constructor parameter
```

同样的语法也能为整个文件添加注解。将以 `file` 为目标的注解写在文件顶部、`package` 声明之前。如果文件位于默认包中，请将它放在所有 `import` 声明之前。

```kotlin
@file:JvmName("Foo")

package org.jetbrains.demo
```

如果多个注解具有相同的目标，可以在目标后加上方括号，将注解一起写在括号内，避免重复指定目标。元目标 `all` 不支持这种分组写法。

```kotlin
class Example {
     @set:[Inject VisibleForTesting]
     var collaborator: Collaborator
}
```

支持的使用处目标如下。

 * `file` 表示整个文件。
 * `field` 表示字段。
 * `property` 表示属性本身。Java 看不到以它为目标的注解。
 * `get` 表示属性的 getter。
 * `set` 表示属性的 setter。
 * `all` 是用于属性的元目标，详见 [`all` 元目标](#all-meta-target)。
 * `receiver` 表示扩展函数或扩展属性的接收者参数。

   例如，可以用以下语法为扩展函数的接收者参数添加注解。

    ```kotlin
    fun @receiver:Fancy String.myExtension() { ... }
    ```

 * `param` 表示构造函数参数。
 * `setparam` 表示属性 setter 的参数。
 * `delegate` 表示保存委托属性的委托实例的字段。

### 未指定使用处目标时的默认行为 {id=defaults-when-no-use-site-targets-are-specified}

如果没有显式指定使用处目标，编译器会根据注解声明上的 `@Target` 判断哪些目标适用，再按照以下顺序选择一个或多个目标。

* 构造函数参数（`param`）。
* 属性（`property`）。
* 字段（`field`），前提是字段适用而属性（`property`）不适用。

如果 `param`、`property` 和 `field` 都不适用，这种写法就无效。此时需要显式指定使用处目标。

以 [Jakarta Bean Validation 的 `@Email` 注解](https://jakarta.ee/specifications/bean-validation/3.0/apidocs/jakarta/validation/constraints/email)为例。

```java
@Target(value={METHOD,FIELD,ANNOTATION_TYPE,CONSTRUCTOR,PARAMETER,TYPE_USE})
public @interface Email { }
```

下面的示例使用了这个注解。

```kotlin
data class User(val username: String,
                // @Email is now equivalent to @param:Email @field:Email
                @Email val email: String) {
    // @Email is still equivalent to @field:Email
    @Email val secondaryEmail: String? = null
}
```

对于 `email` 属性，`@Email` 同时应用到构造函数参数和字段上，原因如下。

* 该属性声明在主构造函数中。
* 它使用默认的访问器，因此编译器会为它生成幕后字段。

对于 `secondaryEmail` 属性，`@Email` 只应用到字段上，原因如下。

* 该属性没有声明在主构造函数中。
* 它使用默认的访问器，因此编译器会为它生成幕后字段。

### `all` 元目标 {id=all-meta-target}

使用 `all` 可以一次将同一个注解应用到多个位置，包括构造函数参数、属性、字段以及相关的 getter 和 setter 参数。

具体来说，标记为 `all` 的注解会传播到下列目标中适用的各项。

* 构造函数参数（`param`），前提是属性定义在主构造函数中。
* 属性本身（`property`）。
* 幕后字段（`field`），前提是属性有幕后字段。
* getter（`get`）。
* setter 的参数（`setparam`），前提是属性声明为 `var`。
* Java 特有的 `RECORD_COMPONENT` 目标，前提是类带有 `@JvmRecord` 注解。

仍以 [Jakarta Bean Validation 的 `@Email` 注解](https://jakarta.ee/specifications/bean-validation/3.0/apidocs/jakarta/validation/constraints/email)为例，其定义如下。

```java
@Target(value={METHOD,FIELD,ANNOTATION_TYPE,CONSTRUCTOR,PARAMETER,TYPE_USE})
public @interface Email { }
```

在下面的示例中，`@Email` 会应用到所有适用的目标上。

```kotlin
data class User(
    val username: String,
    // Applies @Email to param, field, and get
    @all:Email val email: String,
    // Applies @Email to param, field, get, and setparam
    @all:Email var name: String,
) {
    // Applies @Email to field and getter (not param since it's not in the constructor)
    @all:Email val secondaryEmail: String? = null
}
```

无论属性声明在主构造函数之内还是之外，都可以使用 `all` 元目标，但需要注意下列限制。

#### 限制 {id=limitations}

`all` 目标有以下限制。

* 注解不会传播到类型、可能存在的扩展接收者、上下文接收者或上下文参数。
* 不能在一对方括号内给多个注解共同指定 `all` 目标。
    ```kotlin
    @all:[A B] // forbidden, use @all:A @all:B
    val x: Int = 5
    ```
* 不能用于[委托属性](delegated-properties.md)。

## Java 注解 {id=java-annotations}

可以在 Kotlin 中直接使用 Java 注解。

```kotlin
import org.junit.Test
import org.junit.Assert.*
import org.junit.Rule
import org.junit.rules.*

class Tests {
    // 应用 @Rule 注解到属性 getter
    @get:Rule val tempFolder = TemporaryFolder()

    @Test fun simple() {
        val f = tempFolder.newFile()
        assertEquals(42, getTheAnswer())
    }
}
```

由于 Java 编写的注解没有定义参数顺序，通常需要使用具名实参，不能像调用普通函数那样按位置传参。

```java
// Java
public @interface Ann {
    int intValue();
    String stringValue();
}
```

```kotlin
// Kotlin
@Ann(intValue = 1, stringValue = "abc") class C
```

与 Java 一样，名为 `value` 的参数是个例外，传入实参时可以省略参数名。

```java
// Java
public @interface AnnWithValue {
    String value();
}
```

```kotlin
// Kotlin
@AnnWithValue("abc") class C
```

### 数组作为注解参数 {id=arrays-as-annotation-parameters}

如果 Java 注解的 `value` 参数是数组类型，它在 Kotlin 中会成为 `vararg` 参数。

``` java
// Java
public @interface AnnWithArrayValue {
    String[] value();
}
```

```kotlin
// Kotlin
@AnnWithArrayValue("abc", "foo", "bar") class C
```

为其他数组类型的参数传值时，可以使用数组字面量语法或 `arrayOf(...)`。

``` java
// Java
public @interface AnnWithArrayMethod {
    String[] names();
}
```

```kotlin
@AnnWithArrayMethod(names = ["abc", "foo", "bar"])
class C
```

### 访问注解实例的属性 {id=accessing-properties-of-an-annotation-instance}

在 Kotlin 代码中，可以通过属性读取注解实例中的值。

```java
// Java
public @interface Ann {
    int value();
}
```

```kotlin
// Kotlin
fun foo(ann: Ann) {
    val i = ann.value
}
```

### 禁用 JVM 1.8 引入的注解目标 {id=ability-to-not-generate-jvm-18-annotation-targets}

编译到 JVM 时，Kotlin 注解目标 `TYPE` 映射到 `java.lang.annotation.ElementType.TYPE_USE`，`TYPE_PARAMETER` 映射到 `java.lang.annotation.ElementType.TYPE_PARAMETER`。Android API 级别低于 26 时不存在这两个目标，因此会出现兼容性问题。

要避免生成 `TYPE_USE` 和 `TYPE_PARAMETER` 注解目标，请使用编译器选项 `-Xno-new-java-annotation-targets`。

## 可重复注解 {id=repeatable-annotations}

和 [Java](https://docs.oracle.com/javase/tutorial/java/annotations/repeating.html) 一样，Kotlin 允许在同一个代码元素上多次使用可重复注解。用 [`@kotlin.annotation.Repeatable`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-repeatable/) 元注解标记注解声明后，Kotlin 和 Java 代码就都能重复使用这个注解。Kotlin 也支持 Java 定义的可重复注解。

在 Kotlin 中，无需手动声明容器注解。编译器会按预定义的命名规则自动生成一个。例如，下面的 `@Tag` 会得到容器注解 `@Tag.Container`。

```kotlin
@Repeatable
annotation class Tag(val name: String)

// 编译器生成 @Tag.Container 包含注解
```

如果要自定义容器注解的名称，可以显式声明容器注解类，再将它传给 [`@kotlin.jvm.JvmRepeatable`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.jvm/-jvm-repeatable/) 元注解。

```kotlin
@JvmRepeatable(Tags::class)
annotation class Tag(val name: String)

annotation class Tags(val value: Array<Tag>)
```

要通过反射获取 Kotlin 或 Java 的可重复注解，请使用 [`KAnnotatedElement.findAnnotations()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.full/find-annotations.html) 函数。

更多信息请参阅[关于可重复注解的 KEEP 提案](https://github.com/Kotlin/KEEP/blob/master/proposals/repeatable-annotations.md)。
