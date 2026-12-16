[//]: # (title: 上下文参数)

> 上下文参数取代了早期的实验性功能[上下文接收者](whatsnew1620.md#prototype-of-context-receivers-for-kotlin-jvm)。
> 两者的主要区别见[上下文参数设计文档](https://github.com/Kotlin/KEEP/blob/master/proposals/context-parameters.md#summary-of-changes-from-the-previous-proposal)。
> 从上下文接收者迁移到上下文参数时，可以借助 IntelliJ IDEA 提供的迁移支持。具体步骤见[相关博客文章](https://blog.jetbrains.com/kotlin/2025/04/update-on-context-parameters/)。
>
{style="tip"}

通过上下文参数，函数和属性可以声明所需的依赖项，由调用处的上下文隐式提供这些值。

如果一系列函数调用共用同一个服务或其他很少变化的依赖项，就可以使用上下文参数，省去逐层手动传递这些值的工作。

要为属性或函数声明上下文参数，请在 `context` 关键字后用圆括号列出各个参数，每个参数都写成 `name: Type` 的形式。下面的示例依赖 `UserService` 接口。

```kotlin
// UserService defines the dependency required in context 
interface UserService {
    fun log(message: String)
    fun findUserById(id: Int): String
}

// Declares a function with a context parameter
context(users: UserService)
fun outputMessage(message: String) {
    // Uses log from the context
    users.log("Log: $message")
}

// Declares a property with a context parameter
context(users: UserService)
val firstUser: String
    // Uses findUserById from the context    
    get() = users.findUserById(1)

fun main() {
    val users = object : UserService {
        override fun log(message: String) {
            println(message)
        }

        override fun findUserById(id: Int): String {
            return "User $id"
        }
    }

    context(users) {
        outputMessage("Looking up the first user")
        println(firstUser)
        // User 1
    }
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="2.4"}

如果不需要直接引用某个上下文参数，可以用 `_` 代替参数名。这样的匿名上下文参数仍能满足被调用函数对上下文的要求，但无法通过名称访问。要显式获取它的值，可以使用 `contextOf<T>()`。

```kotlin
// Uses "_" as context parameter name
context(_: UserService)
fun logWelcome() {
    // The anonymous parameter satisfies the UserService context parameter
    // required by outputMessage()
    outputMessage("Welcome!")

    // Retrieves the UserService value explicitly
    contextOf<UserService>().log("Hi!")
}
```

## 上下文参数的解析 {id=context-parameters-resolution}

Kotlin 在调用处按类型查找当前作用域中与上下文参数匹配的值。如果同一作用域层级中存在多个类型兼容的值，编译器就会报告歧义。

```kotlin
// UserService defines the dependency required in context
interface UserService {
    fun log(message: String)
}

// Declares a function with a context parameter
context(users: UserService)
fun outputMessage(message: String) {
    users.log("Log: $message")
}

fun main() {
    // Implements UserService 
    val serviceA = object : UserService {
        override fun log(message: String) = println("A: $message")
    }

    // Implements UserService
    val serviceB = object : UserService {
        override fun log(message: String) = println("B: $message")
    }

    // Both serviceA and serviceB match the expected UserService type at the call site
    context(serviceA, serviceB) {
        // This results in an ambiguity error
        outputMessage("This will not compile")
    }
}
```

### 显式传递上下文实参 {id=pass-context-arguments-explicitly}
<primary-label ref="experimental-opt-in"/>

如果多个重载之间只有上下文参数不同，且调用处同时存在多个匹配的上下文值，调用就可能产生歧义。

要消除歧义，可以在调用处显式传入上下文实参。

```kotlin
class EmailSender
class SmsSender

context(emailSender: EmailSender)
fun sendNotification() {
    println("Sent email notification")
}

context(smsSender: SmsSender)
fun sendNotification() {
    println("Sent SMS notification")
}

context(defaultEmailSender: EmailSender, defaultSmsSender: SmsSender)
fun notifyUser() {
    // Selects the overload with the EmailSender context parameter
    sendNotification(emailSender = defaultEmailSender)

    // Selects the overload with the SmsSender context parameter
    sendNotification(smsSender = defaultSmsSender)
}
```

显式传递上下文实参还可以减少某些函数调用的嵌套层级。

* 只调用一次时，显式传入上下文实参可以让调用更易读。
* 多次调用共用相同的上下文实参时，请使用 `context()` 函数。

显式传递上下文实参是[实验性功能](components-stability.md#stability-levels-explained)。要选择加入，请在构建文件中添加以下编译器选项。

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xexplicit-context-arguments")
    }
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xexplicit-context-arguments</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

## 限制 {id=restrictions}

上下文参数仍在不断完善。目前的限制包括以下几项。

* 构造函数不能声明上下文参数。
* 带上下文参数的属性不能有幕后字段或初始化表达式。
* 带上下文参数的属性不能使用委托。

即使存在这些限制，上下文参数仍能简化依赖注入，改进 DSL 设计，并让你更方便地在特定作用域内管理操作所需的依赖项。
