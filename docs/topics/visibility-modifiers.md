[//]: # (title: 可见性修饰符)

类、对象、接口、构造函数、方法、属性以及属性的 setter 都可以使用**可见性修饰符**。getter 的可见性始终与所属属性相同。

Kotlin 有四种可见性修饰符，分别是 `private`、`protected`、`internal` 和 `public`。通常，默认可见性是 `public`。

修饰符的含义取决于声明所在的作用域。

## 包 {id=packages}

可以直接在包的顶层声明函数、属性、类、对象和接口。

```kotlin
// 文件名: example.kt
package foo

fun baz() { ... }
class Bar { ... }
```

* 如果省略可见性修饰符，顶层声明默认为 `public`，在任何地方都可见。
* `private` 声明只在声明它的文件中可见。
* `internal` 声明在同一[模块](#modules)中可见。
* 顶层声明不能使用 `protected`。

> 要在其他包中通过短名称使用可见的顶层声明，可以先[导入](packages.md#导入)它。
>
{style="note"}

示例：

```kotlin
// 文件名: example.kt
package foo

private fun foo() { ... } // 在 example.kt 中可见

public var bar: Int = 5 // 属性在任何地方都可见
    private set         // 设置器仅在 example.kt 中可见
    
internal val baz = 6    // 在同一模块中可见
```

<anchor name="class-members"/>
## 类成员 {id=类成员}

类成员的可见性规则如下。

* `private` 成员只在声明它的类内部可见。
* `protected` 成员在声明它的类及其子类中可见。
* `internal` 成员在同一模块中对能访问该类的代码可见。
* `public` 成员对所有能访问该类的代码可见。

> 在 Kotlin 中，外部类不能访问其内部类的私有成员。
>
{style="note"}

重写 `protected` 或 `internal` 成员时，如果没有显式指定可见性，重写后的成员会沿用原成员的可见性。

示例：

```kotlin
open class Outer {
    private val a = 1
    protected open val b = 2
    internal open val c = 3
    val d = 4  // 默认情况下是 public
    
    protected class Nested {
        public val e: Int = 5
    }
}

class Subclass : Outer() {
    // a 不可见
    // b, c 和 d 可见
    // Nested 和 e 可见

    override val b = 5   // 'b' 是 protected
    override val c = 7   // 'c' 是 internal
}

class Unrelated(o: Outer) {
    // o.a, o.b 不可见
    // o.c 和 o.d 可见（同一模块）
    // Outer.Nested 不可见，Nested::e 也不可见
}
```

### 构造函数 {id=构造函数}

可以用下面的语法指定主构造函数的可见性。

> 指定可见性时，必须显式写出 `constructor` 关键字。
>
{style="note"}

```kotlin
class C private constructor(a: Int) { ... }
```

本例的构造函数是私有的。普通类的构造函数默认为 `public`，在能访问该类的地方都可以调用。例如，`internal` 类的公有构造函数也只能在同一模块中访问。

密封类的构造函数默认为 `protected`。详见[密封类](sealed-classes.md#constructors)。

### 局部声明 {id=局部声明}

局部变量、局部函数和局部类不能使用可见性修饰符。

## 模块 {id=modules}

标记为 `internal` 的声明只在同一模块中可见。这里的**模块**是指一起编译的一组 Kotlin 文件，例如：

* 一个 IntelliJ IDEA 模块。
* 一个 Maven 项目。
* 一个 Gradle 源码集。这里有一个例外，`test` 源码集可以访问 `main` 源码集中的 `internal` 声明。
* 由一次 Ant `<kotlinc>` 任务编译的一组文件。
