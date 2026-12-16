[//]: # (title: 类型别名)

类型别名为现有类型提供另一个名称。对于冗长或经常用到的类型表达式，使用别名可以让代码更易读。

例如，你可以为泛型类型、函数类型、嵌套类或内部类创建别名。

```kotlin
// Generic types
typealias UserIndex = Map<Long, User>
typealias FileTable<K> = MutableMap<K, MutableList<File>>

// Function types
typealias RequestHandler = (Request) -> Response
typealias Predicate<T> = (T) -> Boolean

// Inner and nested classes
class Database {
    inner class Transaction
}
typealias DatabaseTransaction = Database.Transaction
```

类型别名不会创建新类型，别名与它所代表的类型可以互换。例如，按上例声明 `typealias Predicate<T>` 后，编译器会将 `Predicate<Int>` 展开为 `(Int) -> Boolean`。凡是需要原类型的地方，都可以使用以别名声明的值，反之亦然。

```kotlin
typealias Predicate<T> = (T) -> Boolean

fun evaluate(predicate: Predicate<Int>) = predicate(42)

fun main() {
    val isPositive: (Int) -> Boolean = { it > 0 }
    println(evaluate(isPositive))
    // true

    val isValid: Predicate<Int> = { it > 0 }
    println(listOf(1, -2).filter(isValid))
    // [1]
}
```
{kotlin-runnable="true"}

## 声明类型别名 {id=declare-type-aliases}

类型别名可以在以下两个位置声明。

* 在 Kotlin 文件的顶层声明，称为[顶层类型别名](#top-level-type-aliases)。
* 在类、接口或对象内部声明，称为[嵌套类型别名](#nested-type-aliases)。

不能在局部作用域中声明类型别名，例如在函数或 [Lambda 表达式](lambdas.md#lambda-expressions-and-anonymous-functions)内部。

类型别名的声明位置决定了它的作用域，可见性则决定了哪些代码可以访问它。类型别名的默认可见性为 `public`。要访问[嵌套类型别名](#nested-type-aliases)，必须能访问它所在的类、接口或对象。例如，在 `internal` 类中声明的 `public` 别名在模块外部不可见。

类型别名不能暴露[可见性](visibility-modifiers.md)比自身更受限的类型。例如，`public` 类型别名不能指向 `private` 类。

### 顶层类型别名 {id=top-level-type-aliases}

顶层类型别名是包级声明。在同一个包中，可以直接使用别名，无需加上限定符。在其他包中，可以先导入别名，也可以使用它的限定名。

```kotlin
// UserId.kt
package org.example.users

typealias UserId = Long

// Refers to the alias within the same package by its unqualified name
fun createUser(id: UserId) {
    // ...
}

// UserService.kt
package org.example.services

import org.example.users.UserId

// Uses the imported alias by its unqualified name
fun findUser(id: UserId) {
    // ...
}

// Uses the fully qualified name
fun deleteUser(id: org.example.users.UserId) {
    // ...
}
```

### 嵌套类型别名 {id=nested-type-aliases}

嵌套类型别名可以加强封装，减少包级作用域中的名称，简化内部实现，从而让代码更简洁、更易维护。嵌套类型别名与[嵌套类](nested-classes.md)遵循相同的作用域规则和名称解析规则。

如果某个别名只在特定的类、接口或对象中才有意义，可以在其内部声明这个别名。这样，别名就紧邻使用它的代码，也不会占用包级作用域中的名称。

在声明别名的类、接口或对象内部，可以直接使用别名。在外部，则需要在别名前加上外层类、接口或对象的名称作为限定符。

```kotlin
class UserRepository {
    typealias UserIndex = Map<UserId, User>

    // Refers to the alias by its unqualified name inside UserRepository
    fun saveAll(users: UserIndex) {
        // ...
    }
}

// Refers to the alias by its qualified name outside UserRepository
fun synchronizeUsers(users: UserRepository.UserIndex) {
    // ...
}
```

> Kotlin 多平台项目中的 [`expect/actual` 声明](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)不支持嵌套类型别名。
>
{style="note"}

#### 类型参数 {id=type-parameters}

要在嵌套类型别名中使用类型参数，请在别名声明中添加相应的类型参数。

```kotlin
class Graph<Node> {
    typealias Path<T> = List<T>
}

val cityPath: Graph.Path<String> = listOf("London", "Berlin")
```

在这个例子中，`Path` 声明了自己的类型参数 `T`。在 `Graph.Path<String>` 中，`String` 是传给 `T` 的类型实参，与 `Graph` 声明的类型参数 `Node` 无关。

如果在别名中引用外层类或接口声明的类型参数，编译器就会报错。

```kotlin
class Graph<Node> {
    typealias Path = List<Node>
    // Unresolved reference 'Node'.
}
```

这里的 `Path` 直接引用了 `Graph` 的类型参数 `Node`，没有声明自己的类型参数。
