[//]: # (title: 预期声明与实际声明)

借助预期声明与实际声明，你可以在 Kotlin Multiplatform 模块中访问平台专属 API，同时在通用代码中提供与平台无关的 API。

> 本文介绍预期声明与实际声明这一语言机制。有关使用平台专属 API 的不同方式及一般建议，请参阅[使用平台专属 API](multiplatform-connect-to-apis.md)。
>
{style="tip"}

## 预期声明与实际声明的规则 {id=rules-for-expected-and-actual-declarations}

定义预期声明与实际声明时，请遵循以下规则：

1. 在通用源码集中声明一个标准的 Kotlin 结构。它可以是函数、属性、类、接口、
   枚举或注解。
2. 用 `expect` 关键字标记这个结构。这就是_预期声明_。通用代码可以使用这些声明，
   但声明本身不应包含任何实现。实现由平台专属代码提供。
3. 在各个平台专属源码集的同一个包中声明相同的结构，并使用 `actual`
   关键字标记它。这就是_实际声明_，其中通常包含使用平台专属库编写的实现。

为某个目标编译时，编译器会尝试将找到的每个_实际_声明与通用代码中相应的_预期_声明匹配起来。编译器会确保：

* 通用源码集中的每个预期声明，在每个平台专属源码集中都有
  与之匹配的实际声明。
* 预期声明不包含任何实现。
* 每个实际声明都与对应的预期声明位于同一个包中，例如两者的完全限定名均为 `org.mygroup.myapp.MyType`。

在为不同平台生成最终代码时，Kotlin 编译器会合并相互对应的预期声明与实际声明，为每个平台生成一个包含该平台实际实现的声明。通用代码中每个使用预期声明的地方，在最终的平台代码中都会调用正确的实际声明。

如果多个目标平台共享一个中间源码集，也可以在其中提供实际声明。例如，`iosMain` 是平台源码集 `iosArm64Main` 和 `iosSimulatorArm64Main` 共享的中间源码集。通常只需在 `iosMain` 中提供实际声明，无需分别在两个平台源码集中提供。Kotlin 编译器会使用这些实际声明为相应平台生成最终代码。

IDE 可以帮你发现以下常见问题：

* 缺少声明
* 预期声明包含实现
* 声明的签名不匹配
* 声明位于不同的包中

你还可以在 IDE 中从预期声明跳转到实际声明。点击编辑器边栏中的图标可查看实际声明，也可以使用[快捷键](https://www.jetbrains.com/help/idea/navigating-through-the-source-code.html#go_to_implementation)。

![在 IDE 中从预期声明跳转到实际声明](expect-actual-gutter.png){width=500}

## 使用预期声明与实际声明的不同方式 {id=different-approaches-for-using-expected-and-actual-declarations}

下面探索如何以不同方式使用 expect/actual 机制，既能访问平台 API，又能在通用代码中使用这些 API。

假设你正在开发一个 Kotlin Multiplatform 项目，需要实现一个包含用户登录名和当前进程 ID 的 `Identity` 类型。为了让应用能在 JVM 和 iOS 等原生环境中运行，项目包含 `commonMain`、`jvmMain` 和 `nativeMain` 三个源码集。

### 预期函数与实际函数 {id=expected-and-actual-functions}

你可以定义一个 `Identity` 类型和一个工厂函数 `buildIdentity()`。在通用源码集中声明该函数，再在各平台源码集中分别实现它：

1. 在 `commonMain` 中声明一个简单类型，并提供工厂函数的预期声明：

   ```kotlin
   package identity

   class Identity(val userName: String, val processID: Long)
  
   expect fun buildIdentity(): Identity
   ```

2. 在 `jvmMain` 源码集中，使用 Java 标准库实现该函数：

   ```kotlin
   package identity
  
   import java.lang.System
   import java.lang.ProcessHandle

   actual fun buildIdentity() = Identity(
       System.getProperty("user.name") ?: "None",
       ProcessHandle.current().pid()
   )
   ```

3. 在 `nativeMain` 源码集中，通过原生依赖项使用 [POSIX](https://en.wikipedia.org/wiki/POSIX)
   实现该函数：

   ```kotlin
   package identity
  
   import kotlinx.cinterop.toKString
   import platform.posix.getlogin
   import platform.posix.getpid

   actual fun buildIdentity() = Identity(
       getlogin()?.toKString() ?: "None",
       getpid().toLong()
   )
   ```

  这里，各平台函数返回相应平台的 `Identity` 实例。

> 从 Kotlin 1.9.0 开始，使用 `getlogin()` 和 `getpid()` 函数需要添加 `@OptIn` 注解。
>
{style="note"}

### 将接口与预期函数和实际函数结合使用 {id=interfaces-with-expected-and-actual-functions}

如果工厂函数过于庞大，可以考虑定义一个通用的 `Identity` 接口，并在不同平台上分别实现它。

`buildIdentity()` 工厂函数仍应返回 `Identity`，但这次返回的是实现了通用接口的对象：

1. 在 `commonMain` 中定义 `Identity` 接口和 `buildIdentity()` 工厂函数：

   ```kotlin
   // In the commonMain source set:
   expect fun buildIdentity(): Identity
   
   interface Identity {
       val userName: String
       val processID: Long
   }
   ```

2. 为各个平台分别实现该接口。接口的实现本身无需额外使用预期声明和实际声明：

   ```kotlin
   // In the jvmMain source set:
   actual fun buildIdentity(): Identity = JVMIdentity()

   class JVMIdentity(
       override val userName: String = System.getProperty("user.name") ?: "none",
       override val processID: Long = ProcessHandle.current().pid()
   ) : Identity
   ```

   ```kotlin
   // In the nativeMain source set:
   actual fun buildIdentity(): Identity = NativeIdentity()
  
   class NativeIdentity(
       override val userName: String = getlogin()?.toKString() ?: "None",
       override val processID: Long = getpid().toLong()
   ) : Identity
   ```

这些平台函数返回各平台专属的 `Identity` 实例，具体类型分别为 `JVMIdentity` 和 `NativeIdentity`。

#### 预期属性与实际属性 {id=expected-and-actual-properties}

你可以修改上一个示例，声明一个预期的 `val` 属性来存储 `Identity` 实例。

将该属性标记为 `expect val`，然后在各平台源码集中提供实际声明：

```kotlin
//In commonMain source set:
expect val identity: Identity

interface Identity {
    val userName: String
    val processID: Long
}
```

```kotlin
//In jvmMain source set:
actual val identity: Identity = JVMIdentity()

class JVMIdentity(
    override val userName: String = System.getProperty("user.name") ?: "none",
    override val processID: Long = ProcessHandle.current().pid()
) : Identity
```

```kotlin
//In nativeMain source set:
actual val identity: Identity = NativeIdentity()

class NativeIdentity(
    override val userName: String = getlogin()?.toKString() ?: "None",
    override val processID: Long = getpid().toLong()
) : Identity
```

#### 预期对象与实际对象 {id=expected-and-actual-objects}

如果希望 `IdentityBuilder` 在每个平台上都是单例，可以将它定义为预期对象，再由各个平台提供实际对象：

```kotlin
// In the commonMain source set:
expect object IdentityBuilder {
    fun build(): Identity
}

class Identity(
    val userName: String,
    val processID: Long
)
```

```kotlin
// In the jvmMain source set:
actual object IdentityBuilder {
    actual fun build() = Identity(
        System.getProperty("user.name") ?: "none",
        ProcessHandle.current().pid()
    )
}
```

```kotlin
// In the nativeMain source set:
actual object IdentityBuilder {
    actual fun build() = Identity(
        getlogin()?.toKString() ?: "None",
        getpid().toLong()
    )
}
```

#### 依赖注入建议 {id=recommendations-on-dependency-injection}

为了构建松耦合的架构，许多 Kotlin 项目采用了依赖注入（DI）框架。DI 框架可以根据当前环境向组件注入依赖项。

例如，测试环境和生产环境可以注入不同的依赖项，部署到云端和在本地托管时也可以如此。只要通过接口表示依赖项，就可以在编译时或运行时从任意多种实现中选择并注入所需的实现。

这一原则同样适用于平台专属依赖项。在通用代码中，组件可以通过普通的 [Kotlin 接口](https://kotlinlang.org/docs/interfaces.html)表示它的依赖项。然后，可以配置 DI 框架来注入平台专属实现，例如来自 JVM 或 iOS 模块的实现。

这意味着只有在配置 DI 框架时才需要用到预期声明与实际声明。示例请参阅[使用平台专属 API](multiplatform-connect-to-apis.md#dependency-injection-framework)。

采用这种方式，只需使用接口和工厂函数就能引入 Kotlin Multiplatform。如果项目已使用 DI 框架管理依赖项，我们建议用同样的方式管理平台依赖项。

### 预期类与实际类 {id=expected-and-actual-classes}

> 预期类与实际类处于 [Beta 阶段](supported-platforms.md#general-kotlin-stability-levels)。这项特性已接近稳定，但未来可能仍需执行一些迁移步骤。我们会尽力减少你后续需要做的改动。
>
{style="warning"}

你可以使用预期类与实际类来实现同样的功能：

```kotlin
// In the commonMain source set:
expect class Identity() {
    val userName: String
    val processID: Int
}
```

```kotlin
// In the jvmMain source set:
actual class Identity {
    actual val userName: String = System.getProperty("user.name") ?: "None"
    actual val processID: Long = ProcessHandle.current().pid()
}
```

```kotlin
// In the nativeMain source set:
actual class Identity {
    actual val userName: String = getlogin()?.toKString() ?: "None"
    actual val processID: Long = getpid().toLong()
}
```

你可能已经在演示材料中见过这种方式。不过，对于接口就能满足需求的简单场景，我们_不建议_使用预期类与实际类。

使用接口可以避免将设计限制为每个目标平台只能有一种实现。这样，在测试中换用测试替身或在同一平台上提供多种实现也容易得多。

一般来说，只要标准语言结构能够满足需求，就应优先使用它们，无需引入预期声明与实际声明。

如果你决定使用预期类与实际类，Kotlin 编译器会发出警告，提醒你此功能仍处于 Beta 阶段。要抑制此警告，请将以下编译器选项添加到 Gradle 构建文件中：

```kotlin
kotlin {
    compilerOptions {
        // Common compiler options applied to all Kotlin source sets
        freeCompilerArgs.add("-Xexpect-actual-classes")
    }
}
```

#### 继承平台类 {id=inheritance-from-platform-classes}

在某些特殊情况下，对类使用 `expect` 关键字可能是最佳方案。假设 JVM 上已有如下 `Identity` 类型：

```kotlin
open class Identity {
    val login: String = System.getProperty("user.name") ?: "none"
    val pid: Long = ProcessHandle.current().pid()
}
```

为了适配现有代码库和框架，你可以在实现 `Identity` 类型时继承这个已有类型，复用其功能：

1. 在 `commonMain` 中使用 `expect` 关键字声明一个类：

   ```kotlin
   expect class CommonIdentity() {
       val userName: String
       val processID: Long
   }
   ```

2. 在 `nativeMain` 中提供实际声明，实现所需功能：

   ```kotlin
   actual class CommonIdentity {
       actual val userName = getlogin()?.toKString() ?: "None"
       actual val processID = getpid().toLong()
   }
   ```

3. 在 `jvmMain` 中提供继承平台专属基类的实际声明：

   ```kotlin
   actual class CommonIdentity : Identity() {
       actual val userName = login
       actual val processID = pid
   }
   ```

这里，`CommonIdentity` 类型既符合你的设计，又利用了 JVM 上已有的类型。

#### 在框架中的应用 {id=application-in-frameworks}

如果你是框架作者，预期声明与实际声明也可以在框架中派上用场。

如果上面的示例是某个框架的一部分，框架用户需要从 `CommonIdentity` 派生一个类型，以提供显示名称。

此时，预期声明是一个抽象类，其中声明了一个抽象属性：

```kotlin
// In commonMain of the framework codebase:
expect abstract class CommonIdentity() {
    val userName: String
    val processID: Long
    abstract val displayName: String
}
```

同样，实际实现也是抽象类，并声明了 `displayName` 属性：

```kotlin
// In nativeMain of the framework codebase:
actual abstract class CommonIdentity {
    actual val userName = getlogin()?.toKString() ?: "None"
    actual val processID = getpid().toLong()
    actual abstract val displayName: String
}
```

```kotlin
// In jvmMain of the framework codebase:
actual abstract class CommonIdentity : Identity() {
    actual val userName = login
    actual val processID = pid
    actual abstract val displayName: String
}
```

框架用户需要在通用代码中继承预期声明所定义的类，并自行实现该抽象属性：

```kotlin
// In commonMain of the users' codebase:
class MyCommonIdentity : CommonIdentity() {
    override val displayName = "Admin"
}
```

<!-- 为 Android 或 iOS 开发提供通用 `ViewModel` 的库也可以采用类似方案。
此类库通常会提供一个预期类 `CommonViewModel`，其对应的 Android 实际类继承 Android 框架中的 `ViewModel` 类。有关此示例的详细说明，请参阅[使用平台专属 API](multiplatform-connect-to-apis.md#adapting-to-an-existing-hierarchy-using-expected-actual-classes)。 -->

## 进阶用法 {id=advanced-use-cases}

使用预期声明与实际声明时，还会遇到一些特殊情况。

### 使用类型别名提供实际声明 {id=using-type-aliases-to-satisfy-actual-declarations}

实际声明的实现不必从头编写，也可以使用已有的类型，例如第三方库提供的类。

只要已有的类型满足预期声明的所有要求，就可以使用它。请看下面两个预期声明：

```kotlin
expect enum class Month {
    JANUARY, FEBRUARY, MARCH, APRIL, MAY, JUNE, JULY,
    AUGUST, SEPTEMBER, OCTOBER, NOVEMBER, DECEMBER
}

expect class MyDate {
    fun getYear(): Int
    fun getMonth(): Month
    fun getDayOfMonth(): Int
}
```

在 JVM 模块中，可以使用 `java.time.Month` 枚举实现第一个预期声明，使用 `java.time.LocalDate` 类实现第二个预期声明。然而，无法直接为这些类型添加 `actual` 关键字。

此时，可以使用[类型别名](https://kotlinlang.org/docs/type-aliases.html)将预期声明与平台专属类型关联起来：

```kotlin
actual typealias Month = java.time.Month
actual typealias MyDate = java.time.LocalDate
```

在这种情况下，请将 `typealias` 声明与预期声明放在同一个包中，而它引用的类则可以在其他位置创建。

> 由于 `LocalDate` 类型使用了 `Month` 枚举，因此需要在通用代码中将两者都声明为预期类。
>
{style="note"}

<!-- 请参阅[使用平台专属 API](multiplatform-connect-to-apis.md#actualizing-an-interface-or-a-class-with-an-existing-platform-class-using-typealiases)，
了解这种模式在 Android 上的应用示例。 -->

### 扩大实际声明的可见范围 {id=expanded-visibility-in-actual-declarations}

实际实现可以比对应的预期声明具有更大的可见范围。如果你不想向使用通用代码的调用方公开 API，这种做法就很有用。

在 Kotlin 2.0 之前，如果可见性发生变化，Kotlin 编译器会报错。你可以为实际类型别名声明添加 `@Suppress("ACTUAL_WITHOUT_EXPECT")` 来抑制此错误。从 Kotlin 2.0 开始，这项限制已取消。

例如，假设你在通用源码集中提供了以下预期声明：

```kotlin
internal expect class Messenger {
    fun sendMessage(message: String)
}
```

那么在平台专属源码集中，也可以使用以下实际实现：

```kotlin
@Suppress("ACTUAL_WITHOUT_EXPECT")
public actual typealias Messenger = MyMessenger
```

这里，通过类型别名将已有的公开类型 `MyMessenger` 用作内部预期类的实际实现。

### 在实际声明中添加额外的枚举项 {id=additional-enumeration-entries-on-actualization}

如果通用源码集使用 `expect` 声明了一个枚举，每个平台模块都应提供对应的 `actual` 声明。这些声明必须包含预期声明中所有的枚举常量，但也可以包含额外的常量。

使用平台上已有的枚举来实现预期枚举时，这一点很有用。例如，假设通用源码集中有以下枚举：

```kotlin
// In the commonMain source set:
expect enum class Department { IT, HR, Sales }
```

在平台源码集中为 `Department` 提供实际声明时，可以添加额外的常量：

```kotlin
// In the jvmMain source set:
actual enum class Department { IT, HR, Sales, Legal }
```

```kotlin
// In the nativeMain source set:
actual enum class Department { IT, HR, Sales, Marketing }
```

但这些额外的常量在通用代码中没有对应项。因此，编译器要求你处理所有额外情况。

在以下函数中，对 `Department` 使用的 `when` 表达式必须包含 `else` 分支：

```kotlin
// An else clause is required:
fun matchOnDepartment(dept: Department) {
    when (dept) {
        Department.IT -> println("The IT Department")
        Department.HR -> println("The HR Department")
        Department.Sales -> println("The Sales Department")
        else -> println("Some other department")
    }
}
```

<!-- 如果你希望禁止在实际枚举中添加新常量，请为该问题投票 [TODO]。 -->

### 预期注解类 {id=expected-annotation-classes}

预期声明与实际声明也适用于注解。例如，可以声明一个 `@XmlSerializable` 注解，各平台源码集都必须为它提供对应的实际声明：

```kotlin
@Target(AnnotationTarget.CLASS)
@Retention(AnnotationRetention.RUNTIME)
expect annotation class XmlSerializable()

@XmlSerializable
class Person(val name: String, val age: Int)
```

有时，复用特定平台上的已有类型会很方便。例如，在 JVM 上，可以使用 [JAXB 规范](https://javaee.github.io/jaxb-v2/)中的已有类型定义注解：

```kotlin
import javax.xml.bind.annotation.XmlRootElement

actual typealias XmlSerializable = XmlRootElement
```

将 `expect` 用于注解类时，还需考虑一点。注解用于为代码附加元数据，不会作为类型出现在签名中。如果某个平台完全不需要某个预期注解，就没有必要在该平台上为它提供实际类。

你可以只在使用该注解的平台上提供 `actual` 声明。此行为默认未启用，需要使用 [`OptionalExpectation`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-optional-expectation/) 标记该类型。

以上面声明的 `@XmlSerializable` 注解为例，为它添加 `OptionalExpectation`：

```kotlin
@OptIn(ExperimentalMultiplatform::class)
@Target(AnnotationTarget.CLASS)
@Retention(AnnotationRetention.RUNTIME)
@OptionalExpectation
expect annotation class XmlSerializable()
```

如果某个平台不需要该注解，即使缺少实际声明，编译器也不会报错。

## 下一步 {id=what-s-next}

有关使用平台专属 API 的不同方式及一般建议，请参阅[使用平台专属 API](multiplatform-connect-to-apis.md)。
