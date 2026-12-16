[//]: # (title: this 表达式)

`this` 表达式指向当前接收者，也就是函数所操作的对象。它具体指向谁，取决于使用它的上下文。

* 在[类](classes.md)的成员中，`this` 指向该类的当前实例。

  例如，下面的 `this.name` 表示当前 `Language` 对象的 `name` 属性。

  ```kotlin
  class Language(val name: String) {
      fun printName() {
          println(this.name)
      }
  }

  fun main() {
      val language = Language("Kotlin")
      language.printName()
      // Kotlin
  }
  ```
  {kotlin-runnable="true"}

* 在[扩展函数](extensions.md)或[带接收者的函数字面量](lambdas.md#function-literals-with-receiver)中，`this` 指向相应的接收者。

  下面的示例在字符串 `"Kotlin"` 上调用 `lastCharacter()`，因此接收者是 `"Kotlin"`。在这个扩展函数中，`this` 指向 `"Kotlin"`，`this.length` 就是这个字符串的长度。

  ```kotlin
  fun String.lastCharacter(): Char {
      println(this.length)
      // 6
      return this[this.length - 1]
  }

  fun main() {
      println("Kotlin".lastCharacter())
      // n
  }
  ```
  {kotlin-runnable="true"}

> 在简单的情况下，可以省略 `this`。Kotlin 会根据当前作用域确定接收者。详见[隐式 `this`](#implicit-this)。
>
{style="tip"}

## 带限定符的 `this` {id=qualified-this}

接收者的作用域相互嵌套时，同一位置可能有多个可用的接收者。Kotlin 可以隐式访问这些接收者的成员，内层作用域的接收者优先级更高。如果多个接收者有同名成员，而你需要访问外层接收者的成员，可以通过带限定符的 `this` 指定接收者。

在 `this` 后加上[标签](returns.md)作为限定符。

```kotlin
this@label
```

标签告诉编译器要访问哪个接收者。你可以使用外层类或扩展函数的名称作为标签。例如，`this@foo` 指向名为 `foo` 的外层扩展函数的接收者。

### 在内部类中访问外部类实例 {id=access-an-outer-class-from-an-inner-class}

在[内部类](nested-classes.md#内部类)中，不带限定符的 `this` 指向内部类实例。要访问外部类实例，请使用带限定符的 `this`。

```kotlin
class User(val name: String) {
    inner class Age(val value: Int) {
        fun printInfo() {

            // Refers to the value property of the current Age object
            println(this.value)
            // 22

            // Refers to the name property of the outer User object
            println(this@User.name)
            // Jane Doe
        }
    }
}

fun main() {
    val user = User("Jane Doe")
    val age = user.Age(22)
    age.printInfo()
}
```
{kotlin-runnable="true"}

> 只有内部类才会自动持有对外部类实例的引用。普通的[嵌套类](nested-classes.md)无法直接访问外部类的 `this`。
>
{style="note"}

### 在扩展函数中访问类实例 {id=access-a-class-from-an-extension-function}

在类中声明扩展函数时，有两个可用的接收者。

* **扩展接收者**是调用扩展函数时所作用的值。
* **分派接收者**是声明该扩展函数的类的当前实例。

用带限定符的 `this` 可以指定要访问的接收者。

```kotlin
class User(val name: String) {
    val prefix = "Name"

    fun String.formatName(): String {
        return "${this@User.prefix}: ${this.uppercase()}"
    }

    fun printName() {
        println(name.formatName())
    }
}

fun main() {
    val user = User("Jane Doe")
    user.printName()
    // Name: JANE DOE
}
```
{kotlin-runnable="true"}

在这个示例中：

* `this` 指向扩展接收者（`String`），因此 `this.uppercase()` 将字符串转换为大写。
* `this@User` 指向当前 `User` 对象。
* `this@User.prefix` 访问当前 `User` 对象的 `prefix` 属性。

### 在 lambda 表达式中访问接收者 {id=access-from-a-lambda}

普通 lambda 表达式不会引入新的接收者，而[带接收者的 lambda 表达式](lambdas.md#function-literals-with-receiver)有自己的接收者。因此，表达式内部的 `this` 默认指向它自己的接收者。当它嵌套在其他接收者的作用域中时，可以给它加上标签，再通过带限定符的 `this` 明确引用当前或外层的接收者。

```kotlin
class User(val name: String) {
    fun printWithPrefix() {
        val printString: String.() -> Unit = stringLabel@ {
            println("${this@stringLabel}: ${this@User.name}")
        }

        printString("User")
    }
}

fun main() {
    val user = User("Jane Doe")
    user.printWithPrefix()
    // User: Jane Doe
}
```
{kotlin-runnable="true"}

在这个示例中：

* `stringLabel@` 为 lambda 表达式指定标签。
* `this@stringLabel` 指向该 lambda 表达式的字符串接收者。
* `this@User` 指向当前 `User` 对象。

标签只用于标识接收者，不会触发调用，也不会改变 lambda 表达式的行为。

### 访问匿名对象或其外部类实例 {id=access-an-anonymous-object-or-its-outer-class}

[匿名对象](object-declarations.md#object-expressions)有自己的接收者作用域。在对象体内，不带限定符的 `this` 指向匿名对象本身。匿名对象没有类名，无法用类名限定 `this`，所以这里直接使用 `this` 引用匿名对象。

```kotlin
interface UserPrinter {
    fun print()
}

fun main() {
    val printer = object : UserPrinter {
        val prefix = "User"

        override fun print() {
            // `this` refers to the anonymous object
            // `this.prefix` accesses its `prefix` property
            println(this.prefix)
        }
    }
    printer.print()
    // User
}
```
{kotlin-runnable="true"}

如果匿名对象声明在另一个类中，可以通过带限定符的 `this` 访问外部类实例。

```kotlin

interface UserPrinter {
    fun print()
}

class User(val name: String) {
    fun createPrinter(): UserPrinter {
        return object : UserPrinter {
            override fun print() {
                // `this@User` refers to the enclosing `User` object
                // `this@User.name` accesses its `name` property
                println(this@User.name)
            }
        }
    }
}

fun main() {
    val printer = User("Jane Doe").createPrinter()
    printer.print()
    // Jane Doe
}
```

{kotlin-runnable="true"}

## 隐式 `this` {id=implicit-this}

调用 `this` 的成员函数时，通常可以省略 `this.`。但如果更近的词法作用域中有同名的可调用声明，Kotlin 就会将不带限定符的调用解析为对该声明的调用。要明确调用成员函数，请加上 `this.`。

```kotlin
fun main() {
    class A {
        fun printLine() {
            println("Member function")
        }

        fun invokePrintLine() {
            fun printLine() {
                println("Local function")
            }

            printLine()
            // Local function

            this.printLine()
            // Member function
        }
    }

    A().invokePrintLine()
}
```
{kotlin-runnable="true"}
