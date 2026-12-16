[//]: # (title: 在 Kotlin 中使用 Java 记录类)

_记录类_（record）是 Java 中用于存储不可变数据的[类](https://openjdk.java.net/jeps/395)。每个记录类都包含一组固定的值，称为 _记录组件_（record component）。Java 为记录类提供了简洁的声明语法，省去了大量样板代码：

```java
// Java
public record Person (String name, int age) {}
```

编译器会自动生成一个继承自 [`java.lang.Record`](https://docs.oracle.com/en/java/javase/16/docs/api/java.base/java/lang/Record.html) 的 `final` 类，其中包含以下成员：
* 每个记录组件对应的 `private final` 字段
* 一个以所有记录组件为参数的 `public` 构造函数
* 用于比较实例、计算哈希值和获取字符串表示的 `equals()`、`hashCode()` 和 `toString()` 方法
* 每个记录组件对应的 `public` 访问器方法

记录类与 Kotlin 的[数据类](data-classes.md)非常相似。

## 在 Kotlin 代码中使用 Java 记录类 {id=using-java-records-from-kotlin-code}

在 Kotlin 中，可以像使用带有属性的普通类一样使用 Java 记录类。访问记录组件时，像访问 [Kotlin 属性](properties.md)一样直接使用组件名即可：

```kotlin
val newPerson = Person("Kotlin", 10)
val firstName = newPerson.name
```

## 在 Kotlin 中声明记录类 {id=declare-records-in-kotlin}

在 Kotlin 中，只有符合[要求](#requirements)的数据类才能声明为记录类。

要在 Kotlin 中声明一个记录类，可以使用 `@JvmRecord` 注解：

> 为现有类添加 `@JvmRecord` 注解会改变属性访问器的命名约定，因此会破坏二进制兼容性。
>
{style="note"}

```kotlin
@JvmRecord
data class Person(val name: String, val age: Int)
```

这个 JVM 专属注解会让编译器生成以下内容：

* 类文件中与类属性对应的记录组件
* 遵循 Java 记录类命名约定的属性访问器方法

数据类还提供了 `equals()`、`hashCode()` 和 `toString()` 方法的实现。

### 使用要求 {id=requirements}

要使用 `@JvmRecord` 注解，数据类必须满足以下条件：

* 所在模块的 JVM 字节码目标版本为 16 或更高（启用 `-Xjvm-enable-preview` 编译器选项时也可以是 15）。
* 不能显式继承任何类（包括 `Any`），因为所有 JVM 记录类都隐式继承 `java.lang.Record`。不过，记录类可以实现接口。
* 除了由主构造函数参数初始化的属性，不能声明其他带有幕后字段的属性。
* 不能声明带有幕后字段的可变属性。
* 不能是局部类。
* 主构造函数的可见性必须与类本身相同。

### 启用 JVM 记录类 {id=enable-jvm-records}

通常，要使用 JVM 记录类，生成的 JVM 字节码目标版本应为 `16` 或更高。

可以在 [Gradle](gradle-compiler-options.md#attributes-specific-to-jvm) 或 [Maven](maven-kotlin-compiler.md#attributes-specific-to-jvm) 中使用 `jvmTarget` 编译器选项显式指定目标版本。

## 在 Kotlin 中为记录组件添加注解 {id=annotate-record-components-in-kotlin}

<primary-label ref="experimental-general"/>

在 Java 中，记录组件上的[注解](annotations.md)会根据适用目标自动传播到相应的幕后字段、访问器和构造函数参数。在 Kotlin 中，可以通过 [`all`](annotations.md#all-meta-target) 使用处目标实现类似的效果。

例如：

```kotlin
@JvmRecord
data class Person(val name: String, @all:Positive val age: Int)
```

将 `@JvmRecord` 和 `@all:` 配合使用时，Kotlin 会：

* 根据注解的适用目标，将其传播到属性、幕后字段、构造函数参数、getter 以及适用的 setter 参数。
* 如果注解支持 Java 的 `RECORD_COMPONENT` 目标，还会将注解应用到记录组件。

## 让注解支持记录组件 {id=make-annotations-work-with-record-components}

要让一个[注解](annotations.md)既可用于 Kotlin 属性，又可用于 Java 记录组件，请在注解声明中添加以下元注解：

* 用于 Kotlin 的 [`@Target`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-target/index.html)
* 用于 Java 记录组件的 [`@java.lang.annotation.Target`](https://docs.oracle.com/javase/8/docs/api/java/lang/annotation/Target.html)

例如：

```kotlin
@Target(AnnotationTarget.CLASS, AnnotationTarget.PROPERTY)
@java.lang.annotation.Target(ElementType.CLASS, ElementType.RECORD_COMPONENT)
annotation class ExampleClass
```

现在，`@ExampleClass` 既可以应用于 Kotlin 类和属性，也可以应用于 Java 类和记录组件。

## 深入讨论 {id=further-discussion}

有关更多技术细节和讨论，请参阅 [JVM 记录的语言提案](https://github.com/Kotlin/KEEP/blob/master/proposals/jvm-records.md)。
