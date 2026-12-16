[//]: # (title: 接口)

Kotlin 接口可以声明抽象方法，也可以为方法提供默认实现。接口与抽象类的一个重要区别是接口不能保存实例状态。接口可以声明属性，但属性必须是抽象的，或由接口提供访问器实现。

使用 `interface` 关键字定义接口。

```kotlin
interface MyInterface {
    fun bar()
    fun foo() {
        // 可选的方法体
    }
}
```

## 实现接口

一个类或对象可以实现一个或多个接口。

```kotlin
class Child : MyInterface {
    override fun bar() {
        // 具体实现
    }
}
```

## 接口中的属性

接口中的属性可以是抽象的，也可以自定义访问器。由于接口属性不能有幕后字段，访问器中不能用 `field` 引用幕后字段。

```kotlin
interface MyInterface {
    val prop: Int // 抽象

    val propertyWithImplementation: String
        get() = "foo"

    fun foo() {
        print(prop)
    }
}

class Child : MyInterface {
    override val prop: Int = 29
}
```

## 接口继承

接口可以继承其他接口，为继承来的成员提供实现，还可以声明新的函数和属性。实现该接口的具体类只需补齐仍然缺少的实现。

```kotlin
interface Named {
    val name: String
}

interface Person : Named {
    val firstName: String
    val lastName: String
    
    override val name: String get() = "$firstName $lastName"
}

data class Employee(
    // 不需要实现 'name'
    override val firstName: String,
    override val lastName: String,
    val position: Position
) : Person
```

## 解决重写冲突 {id=解决覆盖冲突}

如果<tooltip term="超类型列表">超类型列表</tooltip>中有多个类型，就可能从不同的超类型继承同一方法的多个实现。

```kotlin
interface A {
    fun foo() { print("A") }
    fun bar()
}

interface B {
    fun foo() { print("B") }
    fun bar() { print("bar") }
}

class C : A {
    override fun bar() { print("bar") }
}

class D : A, B {
    override fun foo() {
        super<A>.foo()
        super<B>.foo()
    }

    override fun bar() {
        super<B>.bar()
    }
}
```

接口 `A` 和 `B` 都声明了 `foo()` 和 `bar()`。两个接口都实现了 `foo()`，但只有 `B` 实现了 `bar()`。接口中没有方法体的函数默认为抽象函数，因此 `A.bar()` 即使没有标记 `abstract` 也是抽象的。只实现 `A` 的具体类 `C` 必须重写 `bar()` 并提供实现。

`D` 同时实现了 `A` 和 `B`，因此必须显式重写两个接口共同声明的方法，明确采用哪种实现。无论继承到的是多个实现（`foo()`），还是一个抽象声明和一个实现（`bar()`），都需要这样处理。

## 在 JVM 上为接口函数生成默认方法 {id=jvm-default-method-generation-for-interface-functions}

在 JVM 上，接口中有函数体的函数默认会编译为 JVM 默认方法。可以通过编译器选项 `-jvm-default` 控制这一行为。

* `enable`（默认值）在接口中生成默认实现，同时生成子类中的桥接方法及 `DefaultImpls` 类。需要与旧版 Kotlin 保持二进制兼容时，使用此模式。
* `no-compatibility` 只在接口中生成默认实现，省略兼容性桥接方法和 `DefaultImpls` 类，适合新编写的 Kotlin 代码。
* `disable` 不生成默认方法，只生成兼容性桥接方法和 `DefaultImpls` 类。

要在 Gradle Kotlin DSL 中配置 `-jvm-default` 编译器选项，请设置 `jvmDefault` 属性。

```kotlin
kotlin {
    compilerOptions {
        jvmDefault = JvmDefaultMode.NO_COMPATIBILITY
    }
}
```
