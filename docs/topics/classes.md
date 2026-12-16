[//]: # (title: 类)

> 如果创建类主要是为了存储数据，可以考虑使用[数据类](data-classes.md)。
> 如果只是要为现有类添加功能，也可以考虑使用[扩展](extensions.md)，省去从头创建类的工作。
>
{style="tip"}

与其他面向对象语言一样，Kotlin 使用**类**封装数据（属性）和行为（函数），让代码结构清晰、易于复用。

类定义了对象的结构和行为。通过[构造函数](#constructors-and-initializer-blocks)[创建类的实例](#creating-instances)时，你会得到一个符合该定义的具体对象。

Kotlin 声明类的语法很简洁。只需在 `class` 关键字后写上类名。

```kotlin
class Person { /*...*/ }
```

类声明包含以下部分。
* **类头**，其中可以包含以下内容。
  * `class` 关键字
  * 类名
  * 类型形参（如有）
  * [主构造函数](#primary-constructor)（可选）
* **类体**（可选），用花括号 `{}` 括起来，可以包含以下**类成员**。
  * [次构造函数](#secondary-constructors)
  * [初始化块](#initializer-blocks)
  * [函数](functions.md)
  * [属性](properties.md)
  * [嵌套类和内部类](nested-classes.md)
  * [对象声明](object-declarations.md)

类头和类体都可以写得很简短。如果没有类体，还可以省略花括号 `{}`。

```kotlin
// Class with primary constructor, but without a body 
class Person(val name: String, var age: Int)
```

下面的示例声明了一个包含类头和类体的类，然后[创建了它的实例](#creating-instances)。

```kotlin
// Person class with a primary constructor 
// that initializes the name property
class Person(val name: String) {
    // Class body with age property
    var age: Int = 0
}

fun main() {
    // Creates an instance of the Person class by calling the constructor
    val person = Person("Alice")

    // Accesses the instance's properties
    println(person.name)
    // Alice
    println(person.age)
    // 0
}
```
{kotlin-runnable="true" id="class-with-header-and-body"}

## 创建实例 {id=creating-instances}

根据类的定义创建的具体对象称为这个类的实例，你可以直接在程序中使用它。

要创建类的实例，请在类名后加上圆括号 `()`，写法与调用[函数](functions.md)类似。

```kotlin
// Creates an instance of the Person class
val anonymousUser = Person()
```

创建实例时，可以根据构造函数的声明选择是否传入实参。

* **不传实参**（`Person()`）。调用无参构造函数，或使用构造函数为所有参数指定的默认值。
* **传入实参**（`Person(value)`）。使用指定的值创建实例。

可以将新建的实例赋给可重新赋值的[变量](basic-syntax.md#variables)（`var`），也可以赋给只读变量（`val`）。

```kotlin
// Creates an instance using the default value 
// and assigns it to a mutable variable
var anonymousUser = Person()

// Creates an instance by passing a specific value 
// and assigns it to a read-only variable
val namedUser = Person("Joe")
```

你可以在 [`main()` 函数](basic-syntax.md#program-entry-point)、其他函数或另一个类中创建实例。也可以先在其他函数中创建实例，再从 `main()` 调用该函数。

下面的 `Person` 类用一个属性存储姓名。示例分别使用构造函数参数的默认值和显式传入的值创建实例。

```kotlin
// Class header with a primary constructor 
// that initializes name with a default value
class Person(val name: String = "Sebastian")

fun main() {
    // Creates an instance using the default constructor's value
    val anonymousUser = Person()

    // Creates an instance by passing a specific value
    val namedUser = Person("Joe")

    // Accesses the instances' name property
    println(anonymousUser.name)
    // Sebastian
    println(namedUser.name)
    // Joe
}
```
{kotlin-runnable="true" id="create-instance-of-a-class"}

> 在 Kotlin 中，创建类的实例无需使用 `new` 关键字。
>
{style="note"}

要了解如何创建嵌套类、内部类和匿名内部类的实例，请参阅[嵌套类和内部类](nested-classes.md)。

## 构造函数和初始化块 {id=constructors-and-initializer-blocks}

创建类的实例时，会调用该类的某个构造函数。Kotlin 类可以有一个[主构造函数](#primary-constructor)和一个或多个[次构造函数](#secondary-constructors)。

主构造函数在类头中声明，是初始化实例的主要途径。次构造函数在类体中声明，可以提供其他初始化方式。

主构造函数和次构造函数都可以省略。如果两者都没有声明，编译器会为普通类提供一个隐式的无参主构造函数。

### 主构造函数 {id=primary-constructor}

主构造函数在[创建实例](#creating-instances)时设置实例的初始状态。

要声明主构造函数，请把它写在类头中的类名之后。

```kotlin
class Person constructor(name: String) { /*...*/ }
```

如果主构造函数没有[注解](annotations.md)或[可见性修饰符](visibility-modifiers.md#构造函数)，就可以省略 `constructor` 关键字。

```kotlin
class Person(name: String) { /*...*/ }
```

可以直接将主构造函数的参数声明为属性。在参数名前加 `val` 表示只读属性，加 `var` 表示可变属性。

```kotlin
class Person(val name: String, var age: Int) { /*...*/ }
```

这些属性是实例的一部分。只要可见性允许，就能从类外访问它们。

如果参数名前没有 `val` 或 `var`，该参数就不会自动成为实例的属性。你可以在属性初始化表达式和初始化块中使用它，但不能直接在普通成员函数中按参数名访问它。

```kotlin
// Primary constructor parameter that is also a property
class PersonWithProperty(val name: String) {
    fun greet() {
        println("Hello, $name")
    }
}

// Primary constructor parameter only (not stored as a property)
class PersonWithAssignment(name: String) {
    // Must be assigned to a property to be usable later
    val displayName: String = name
    
    fun greet() {
        println("Hello, $displayName")
    }
}
```

类的[成员函数](functions.md)可以直接访问主构造函数中声明的属性。

```kotlin
// Class with a primary constructor declaring properties
class Person(val name: String, var age: Int) {
    // Member function accessing class properties
    fun introduce(): String {
        return "Hi, I'm $name and I'm $age years old."
    }
}
```

还可以在主构造函数中为属性参数指定默认值。

```kotlin
class Person(val name: String = "John", var age: Int = 30) { /*...*/ }
```

[创建实例](#creating-instances)时，如果省略了相应的实参，属性就会使用默认值。

```kotlin
// Class with a primary constructor 
// including default values for name and age
class Person(val name: String = "John", var age: Int = 30)

fun main() {
    // Creates an instance using default values
    val person = Person()
    println("Name: ${person.name}, Age: ${person.age}")
    // Name: John, Age: 30
}
```
{kotlin-runnable="true" id="class-with-primary-constructor"}

在类体中声明其他属性时，可以直接使用主构造函数的参数进行初始化。

```kotlin
// Class with a primary constructor 
// including default values for name and age
class Person(
    val name: String = "John",
    var age: Int = 30
) {
    // Initializes the description property 
    // from the primary constructor parameters
    val description: String = "Name: $name, Age: $age"
}

fun main() {
    // Creates an instance of the Person class
    val person = Person()
    // Accesses the description property
    println(person.description)
    // Name: John, Age: 30
}
```
{kotlin-runnable="true" id="class-with-default-values"}

与函数声明一样，构造函数声明也支持[尾随逗号](coding-conventions.md#trailing-commas)。

```kotlin
class Person(
    val name: String,
    val lastName: String,
    var age: Int,
) { /*...*/ }
```

### 初始化块 {id=initializer-blocks}

主构造函数负责初始化实例并设置属性。大多数情况下，简单的初始化表达式就够用了。

如果需要在[创建实例](#creating-instances)时执行更复杂的操作，可以把逻辑写在类体中的**初始化块**里。调用主构造函数时，这些初始化块也会执行。

使用 `init` 关键字和一对花括号 `{}` 声明初始化块，把初始化时要执行的代码写在花括号内。

```kotlin
// Class with a primary constructor that initializes name and age
class Person(val name: String, var age: Int) {
    init {
        // Initializer block runs when an instance is created
        println("Person created: $name, age $age.")
    }
}

fun main() {
    // Creates an instance of the Person class
    Person("John", 30)
    // Person created: John, age 30.
}
```
{kotlin-runnable="true" id="class-with-initializer-block"}

一个类可以有多个初始化块（`init {}`）。初始化块与属性初始化表达式按它们在类体中出现的先后顺序依次执行。

```kotlin
//sampleStart
// Class with a primary constructor that initializes name and age
class Person(val name: String, var age: Int) {
    // First initializer block
    init {
        // Runs first when an instance is created
        println("Person created: $name, age $age.")
    }

    // Second initializer block
    init {
        // Runs after the first initializer block
        if (age < 18) {
            println("$name is a minor.")
        } else {
            println("$name is an adult.")
        }
    }
}

fun main() {
    // Creates an instance of the Person class
    Person("John", 30)
    // Person created: John, age 30.
    // John is an adult.
}
//sampleEnd
```
{kotlin-runnable="true" id="class-with-second-initializer-block"}

初始化块可以使用主构造函数的参数。例如，上例中的两个初始化块用到了主构造函数的 `name` 和 `age` 参数。

`init` 块常用于校验数据，例如调用 [`require` 函数](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/require.html)检查参数。

```kotlin
class Person(val age: Int) {
    init {
        require(age > 0) { "age must be positive" }
    }
}
```

### 次构造函数 {id=secondary-constructors}

次构造函数为类提供额外的构造方式。当你需要多种初始化方式，或需要[与 Java 互操作](java-to-kotlin-interop.md)时，次构造函数很有用。

在类体中使用 `constructor` 关键字声明次构造函数，把参数写在圆括号 `()` 中，把构造逻辑写在花括号 `{}` 中。

```kotlin
// Class header with a primary constructor that initializes name and age
class Person(val name: String, var age: Int) {

    // Secondary constructor that takes age as a
    // String and converts it to an Int
    constructor(name: String, age: String) : this(name, age.toIntOrNull() ?: 0) {
        println("$name created with converted age: ${this.age}")
    }
}

fun main() {
    // Uses the secondary constructor with age as a String
    Person("Bob", "8")
    // Bob created with converted age: 8
}
```
{kotlin-runnable="true" id="class-with-secondary-constructor"}

> 表达式 `age.toIntOrNull() ?: 0` 使用了 Elvis 运算符。详见[空安全](null-safety.md#elvis-operator)。
>
{style="tip"}

上例中的次构造函数使用 `this` 委托给主构造函数，传入 `name` 以及转换为整数后的 `age` 值。

如果类有主构造函数，每个次构造函数都必须直接或间接委托给它。这样，在执行次构造函数体之前，主构造函数的初始化逻辑就已经执行完毕。

构造函数有两种委托方式。
* **直接委托**。次构造函数直接调用主构造函数。
* **间接委托**。次构造函数先调用另一个次构造函数，最终由调用链中的某个次构造函数调用主构造函数。

下面的示例展示了直接委托和间接委托。

```kotlin
// Class header with a primary constructor that initializes name and age
class Person(
    val name: String,
    var age: Int
) {
    // Secondary constructor with direct delegation 
    // to the primary constructor
    constructor(name: String) : this(name, 0) {
        println("Person created with default age: $age and name: $name.")
    }

    // Secondary constructor with indirect delegation: 
    // this("Bob") -> constructor(name: String) -> primary constructor
    constructor() : this("Bob") {
        println("New person created with default age: $age and name: $name.")
    }
}

fun main() {
    // Creates an instance based on the direct delegation
    Person("Alice")
    // Person created with default age: 0 and name: Alice.

    // Creates an instance based on the indirect delegation
    Person()
    // Person created with default age: 0 and name: Bob.
    // New person created with default age: 0 and name: Bob.
}
```
{kotlin-runnable="true" id="class-delegation"}

如果类有主构造函数，初始化块（`init {}`）中的代码就是主构造函数的一部分。由于次构造函数会先委托给主构造函数，所有初始化块和属性初始化表达式都会在次构造函数体之前执行。即使类没有主构造函数，编译器也会确保这些初始化操作先于次构造函数体执行。

```kotlin
// Class header with no primary constructor
class Person {
    // Initializer block runs when an instance is created
    init {
        // Runs before the secondary constructor
        println("1. First initializer block runs")
    }

    // Secondary constructor that takes an integer parameter
    constructor(i: Int) {
        // Runs after the initializer block
        println("2. Person $i is created")
    }
}

fun main() {
    // Creates an instance of the Person class
    Person(1)
    // 1. First initializer block runs
    // 2. Person 1 created
}
```
{kotlin-runnable="true" id="class-delegation-sequence"}

### 未显式声明构造函数的类 {id=classes-without-constructors}

如果一个普通类既没有声明主构造函数，也没有声明次构造函数，就会有一个隐式的无参主构造函数。

```kotlin
// Class with no explicit constructors
class Person {
    // No primary or secondary constructors declared
}

fun main() {
    // Creates an instance of the Person class 
    // using the implicit primary constructor
    val person = Person()
}
```

隐式主构造函数默认为公有，在能访问该类的地方都可以调用它。如果你不希望类提供公有构造函数，可以显式声明一个无参主构造函数，并为它指定其他可见性。

```kotlin
class Person private constructor() { /*...*/ }
```

> 在 JVM 上，如果主构造函数的所有参数都有默认值，编译器会隐式提供一个使用这些默认值的无参构造函数。
> 
> [Jackson](https://github.com/FasterXML/jackson) 和 [Spring Data JPA](https://spring.io/projects/spring-data-jpa) 等库会通过无参构造函数创建实例，因此这一特性可以方便 Kotlin 与这些库配合使用。
>
> 在下面的示例中，Kotlin 隐式提供了无参构造函数 `Person()`，它使用默认值 `""`。
> 
> ```kotlin
> class Person(val personName: String = "")
> ```
>
{style="note"}

## 继承 {id=inheritance}

通过继承，可以在已有类（基类）的基础上创建新类（派生类）。派生类继承基类的属性和函数，还可以添加新行为或修改已有行为。

有关继承层次结构和 `open` 关键字的用法，请参阅[继承](inheritance.md)。

## 抽象类 {id=abstract-classes}

Kotlin 中的抽象类无法直接实例化。其他类可以继承它并定义具体行为，这些具体行为称为**实现**。

抽象类可以声明抽象属性和抽象函数。非抽象子类必须实现它们。

抽象类也可以有构造函数，用来初始化属性，并要求子类提供必要的参数。
使用 `abstract` 关键字声明抽象类。

```kotlin
abstract class Person(val name: String, val age: Int)
```

抽象类可以同时包含抽象成员和非抽象成员，包括属性和函数。声明抽象成员时，必须显式使用 `abstract` 关键字。

抽象类默认可以继承，抽象成员默认可以重写，因此无需再加 `open` 关键字。有关 `open` 的详细信息，请参阅[继承](inheritance.md#open-keyword)。

抽象成员在声明它的抽象类中没有实现。要在子类中提供实现，请用 `override` 修饰相应的函数或属性。

```kotlin
// Abstract class with a primary constructor that declares name and age
abstract class Person(
    val name: String,
    val age: Int
) {
    // Abstract member 
    // Doesn't provide implementation,
    // and it must be implemented by subclasses
    abstract fun introduce()

    // Non-abstract member (has an implementation)
    fun greet() {
        println("Hello, my name is $name.")
    }
}

// Subclass that provides an implementation for the abstract member
class Student(
    name: String,
    age: Int,
    val school: String
) : Person(name, age) {
    override fun introduce() {
        println("I am $name, $age years old, and I study at $school.")
    }
}

fun main() {
    // Creates an instance of the Student class
    val student = Student("Alice", 20, "Engineering University")
    
    // Calls the non-abstract member
    student.greet()
    // Hello, my name is Alice.
    
    // Calls the overridden abstract member
    student.introduce()
    // I am Alice, 20 years old, and I study at Engineering University.
}
```
{kotlin-runnable="true" id="abstract-class"}

## 伴生对象 {id=companion-objects}

Kotlin 中的每个类都可以有一个[伴生对象](object-declarations.md#companion-objects)。伴生对象是一种特殊的对象声明。你可以直接通过类名访问伴生对象的成员，无需先创建类的实例。

如果一个函数在逻辑上属于某个类，但调用时无需先创建该类的实例（例如工厂函数），就可以在类中通过[对象声明](object-declarations.md)定义伴生对象，并将该函数放在其中。

```kotlin
// Class with a primary constructor that declares the name property
class Person(
    val name: String
) {
    // Class body with a companion object
    companion object {
        fun createAnonymous() = Person("Anonymous")
    }
}

fun main() {
    // Calls the function without creating an instance of the class
    val anonymous = Person.createAnonymous()
    println(anonymous.name)
    // Anonymous
}
```
{kotlin-runnable="true" id="class-with-companion-object"}

在类中声明伴生对象后，只需用类名作为限定符就能访问它的成员。

详见[伴生对象](object-declarations.md#companion-objects)。
