[//]: # (title: 包和导入)

在 Kotlin 项目中，可以用包和导入来组织代码。

* **包**可以包含一个或多个 Kotlin 文件。用 `package` 声明指定文件所属的包。
* **导入**指令让你可以在当前文件中使用其他包中的实体。

## 包声明 {id=package-headers}

可以在源文件开头声明它所属的包。

```kotlin
package org.example

fun printMessage() { /*...*/ }
class Message(val text: String) { /*...*/ }
```

源文件中的所有内容（包括类和函数）都属于这个包。实体的全限定名由包名和实体名组成。上例中两个实体的全限定名如下。

* `printMessage()` 的全限定名是 `org.example.printMessage`。
* `Message` 的全限定名是 `org.example.Message`。

如果文件没有包声明，其中的内容就属于根包。

## 导入 {id=导入}

要使用其他包中的实体，可以通过 `import` 指令将其导入。除了默认导入项，每个文件还可以声明自己的导入项。

### 导入单个实体 {id=import-a-single-entity}

导入某个实体后，就可以直接使用它的名称，无需加上限定符。

```kotlin
// Message is accessible without qualification
import org.example.Message

fun main() {
    val message = Message("Hello")
    println(message.text)
}
```

### 导入作用域中的所有内容 {id=import-the-contents-of-a-scope}

以星号 `*` 结尾的导入指令称为星号导入。它会导入相应作用域中的所有具名实体。

```kotlin
// Everything in org.example is accessible
import org.example.*

fun main() {
    printMessage()
    val message = Message("Hi")
}
```

如果同时通过星号导入和显式导入引入了同一个实体，编译器在解析重载时会优先考虑显式导入。

### 用别名解决名称冲突 {id=resolve-name-clashes-with-aliases}

如果导入的两个实体同名，可以用 `as` 关键字为其中一个指定仅在当前文件中生效的别名。

```kotlin
// Message refers to org.example.Message
import org.example.Message

// TestMessage refers to org.test.Message
import org.test.Message as TestMessage

fun main() {
    val a = Message("from example")
    val b = TestMessage("from test")
}
```

### 可以导入哪些实体 {id=what-you-can-import}

除了类，`import` 还可以导入包、类、对象或枚举中的以下实体。

* 直接在包中声明的顶层函数和属性
    ```kotlin
    import org.example.printMessage // Top-level function
    import org.example.VERSION      // Top-level property
    ```
* [对象声明](object-declarations.md#object-declarations-overview)中的函数和属性
    ```kotlin
    import org.example.Config.DEFAULT_TIMEOUT // Property from an object
    import org.example.Config.loadSettings    // Function from an object
    ```
* [伴生对象](object-declarations.md#companion-objects)的成员，导入时通过伴生对象所在的类名引用
    ```kotlin
    import org.example.MyClass.create // Refers to MyClass.Companion.create
    ```
* [枚举常量](enum-classes.md)
    ```kotlin
    import org.example.Color.RED
    import org.example.Color.GREEN
    ```
* 嵌套类
    ```kotlin
    import org.example.Outer.Nested
    ```

## 默认导入

Kotlin 默认导入以下包中的内容。

* [kotlin.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/index.html)
* [kotlin.annotation.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.annotation/index.html)
* [kotlin.collections.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/index.html)
* [kotlin.comparisons.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.comparisons/index.html)
* [kotlin.io.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.io/index.html)
* [kotlin.ranges.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.ranges/index.html)
* [kotlin.sequences.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.sequences/index.html)
* [kotlin.text.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.text/index.html)
* [kotlin.math.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.math/index.html)

根据目标平台的不同，Kotlin 还会导入以下包中的内容。

* JVM:
  * [java.lang.*](https://docs.oracle.com/javase/8/docs/api/java/lang/package-summary.html)
  * [kotlin.jvm.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.jvm/index.html)

* JS:
  * [kotlin.js.*](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.js/index.html)

## 可见性与导入 {id=visibility-and-imports}

能否导入某个实体取决于它的[可见性修饰符](visibility-modifiers.md)。

* `public` 实体可以在任何地方导入。
* `internal` 实体只能在同一模块内导入。
* `protected` 实体不能导入。
* 顶层 `private` 实体只能在声明它的文件中访问。
* 其他 `private` 实体不能导入。
