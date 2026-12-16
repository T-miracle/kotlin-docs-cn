[//]: # (title: 密封类和密封接口)

**密封类**和**密封接口**让你可以控制哪些类型能直接继承或实现它们。直接子类型必须与密封超类型声明在同一个模块和包中，因此编译器在编译时就能知道所有直接子类型。其他模块不能再添加直接子类型。

> 直接子类直接继承自指定的类。间接子类则通过一个或多个中间类继承自它。
>
{style="note"}

将密封类型与 `when` 表达式配合使用时，编译器可以检查分支是否覆盖所有可能的情况。以后添加新的子类型时，重新编译就能发现遗漏的分支。

密封类型尤其适合以下场景。

* **限制继承范围**。允许的直接子类型数量有限，且在编译时就能确定。
* **以类型安全的方式处理多种情况**。例如管理应用状态，或在复杂的条件逻辑中根据类型进行匹配。详见[在 `when` 表达式中使用密封类](#use-sealed-classes-with-when-expression)。
* **控制公开 API 的扩展方式**。库需要提供易于维护的公开 API，同时限制第三方代码可以添加的实现。

更多示例见[应用场景](#use-case-scenarios)。

> Java 15 以预览形式引入了[类似的概念](https://docs.oracle.com/en/java/javase/15/language/sealed-classes-and-interfaces.html#GUID-0C709461-CC33-419A-82BF-61461336E65F)。在 Java 中，可以使用 `sealed` 关键字和 `permits` 子句限制继承层次结构。
>
{style="tip"}

## 声明密封类或密封接口 {id=declare-a-sealed-class-or-interface}

使用 `sealed` 修饰符声明密封类或密封接口。

```kotlin
// 创建一个密封接口
sealed interface Error

// 创建一个实现密封接口 Error 的密封类
sealed class IOError(): Error

// 定义扩展密封类 'IOError' 的子类
class FileReadError(val file: File): IOError()
class DatabaseError(val source: DataSource): IOError()

// 创建一个实现 'Error' 密封接口的单例对象
object RuntimeError : Error
```

例如，一个库可以在 API 中定义一组错误类型，让调用方处理库可能抛出的错误。如果这组类型包含公开的普通接口或抽象类，其他开发者就能在调用方代码中实现这些接口或继承这些类。库无法预先知道外部定义的错误类型，也就很难用统一的方式处理它们。将这个层次结构设计为**密封**结构后，库作者就可以控制所有直接错误类型，并通过限制各个分支的继承来确定完整的错误类型集合。

上例中的继承关系如下图所示。

![密封类和接口的层次结构插图](sealed-classes-interfaces.svg){width=700 style=block}

### 构造函数 {id=constructors}

密封类本身始终是[抽象类](classes.md#abstract-classes)，不能直接实例化。它可以声明构造函数，供子类在创建实例时调用。下面的示例定义了密封类 `Error` 及其几个子类，并创建了子类的实例。

```kotlin
sealed class Error(val message: String) {
    class NetworkError : Error("网络故障")
    class DatabaseError : Error("数据库无法访问")
    class UnknownError : Error("发生未知错误")
}

fun main() {
    val errors = listOf(Error.NetworkError(), Error.DatabaseError(), Error.UnknownError())
    errors.forEach { println(it.message) }
}
// 网络故障
// 数据库无法访问
// 发生未知错误
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

可以在密封类中使用[枚举类](enum-classes.md)，用枚举常量描述状态或提供额外信息。每个枚举常量只有一个实例，而密封类的普通子类可以创建多个实例。下例用 `ErrorSeverity` 枚举表示错误的严重程度。各子类型在调用 `Error` 的构造函数时为只读属性 `severity` 指定相应的值。

```kotlin
enum class ErrorSeverity { MINOR, MAJOR, CRITICAL }

sealed class Error(val severity: ErrorSeverity) {
    class FileReadError(val file: File): Error(ErrorSeverity.MAJOR)
    class DatabaseError(val source: DataSource): Error(ErrorSeverity.CRITICAL)
    object RuntimeError : Error(ErrorSeverity.CRITICAL)
    // 可以在这里添加更多的错误类型
}
```

密封类构造函数的[可见性](visibility-modifiers.md)只能是 `protected`（默认值）或 `private`。

```kotlin
sealed class IOError {
    // 密封类的构造函数默认具有受保护的可见性。它在这个类及其子类中可见
    constructor() { /*...*/ }

    // 私有构造函数，仅在这个类内部可见。  
    // 在密封类中使用私有构造函数可以对实例化进行更严格的控制，允许在类内部进行特定的初始化过程。
    private constructor(description: String): this() { /*...*/ }

    // 这将引发错误，因为密封类不允许公共和内部构造函数
    // public constructor(code: Int): this() {} 
}
```

## 继承 {id=inheritance}

密封类和密封接口的直接子类型必须与它们声明在同一个包和模块中。直接子类型可以是顶层声明，也可以嵌套在任意层级的具名类、接口或对象中。
只要符合 Kotlin 常规的继承规则（包括[重写属性](inheritance.md#重写属性)的规则），子类就可以具有任意[可见性](visibility-modifiers.md)。

直接子类型必须有完全限定名，因此不能是局部类或匿名对象。

> 枚举类不能显式继承密封类或其他类，但可以实现密封接口。
>
> ```kotlin
> sealed interface Error
> 
> // enum 类实现密封接口 Error
> enum class ErrorType : Error {
>     FILE_ERROR, DATABASE_ERROR
> }
> 
> ```
> 
{style="note"}

这些限制不会自动延伸到间接子类。如果直接子类本身没有标记为 `sealed`，能否继续继承它就取决于它自己的修饰符。

```kotlin
// 密封接口 'Error' 只有在同一个包和模块中有实现
sealed interface Error

// 密封类 'IOError' 扩展了 'Error'，并且仅在同一个包内可扩展
sealed class IOError(): Error

// 开放类 'CustomError' 扩展了 'Error'，可以在任何可见的地方进行扩展
open class CustomError(): Error
```

### 多平台项目中的继承 {id=inheritance-in-multiplatform-projects}

在[多平台项目](https://kotlinlang.org/docs/multiplatform/get-started.html)中，密封类的直接子类还必须与它位于同一个[源码集](https://kotlinlang.org/docs/multiplatform/multiplatform-discover-project.html#source-sets)中。这项限制适用于不带 [`expect` 和 `actual` 修饰符](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)的密封类。

如果密封类在通用源码集中声明为 `expect`，在平台源码集中提供 `actual` 实现，那么 `expect` 和 `actual` 声明各自所在的源码集都可以定义子类。采用分层项目结构时，还可以在这两个声明之间的任一中间源码集中定义子类。

详见[多平台项目的分层结构](https://kotlinlang.org/docs/multiplatform/multiplatform-hierarchy.html)。

## 在 `when` 表达式中使用密封类 {id=use-sealed-classes-with-when-expression}

密封类的一个主要优势是编译器可以对 [`when` 表达式](control-flow.md#when-expressions-and-statements)进行穷尽性检查。只要各个分支已经覆盖所有可能的情况，就无需添加 `else` 分支。

```kotlin
// 密封类及其子类
sealed class Error {
    class FileReadError(val file: String): Error()
    class DatabaseError(val source: String): Error()
    object RuntimeError : Error()
}

//sampleStart
// 记录错误的函数
fun log(e: Error) = when(e) {
    is Error.FileReadError -> println("读取文件 ${e.file} 时出错")
    is Error.DatabaseError -> println("从数据库 ${e.source} 读取时出错")
    Error.RuntimeError -> println("运行时错误")
    // 不需要 `else` 子句，因为所有情况都已覆盖
}
//sampleEnd

// 列出所有错误
fun main() {
    val errors = listOf(
        Error.FileReadError("example.txt"),
        Error.DatabaseError("usersDatabase"),
        Error.RuntimeError
    )

    errors.forEach { log(it) }
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}

> 要减少 `when` 表达式中的重复代码，可以试试上下文敏感解析（目前处于预览阶段）。匹配密封类的成员时，如果预期类型已知，就可以省略类型名。
>
> 详见[上下文敏感解析预览](whatsnew22.md#preview-of-context-sensitive-resolution)或相关的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/improved-resolution-expected-type/proposals/context-sensitive-resolution.md)。
> 
{style="tip"}

结合密封类使用 `when` 表达式时，还可以用守卫条件在同一个分支中执行额外检查。详见[`when` 表达式中的守卫条件](control-flow.md#guard-conditions-in-when-expressions)。

> 在多平台项目的通用代码中，如果 `when` 表达式匹配的密封类是 [`expect` 声明](https://kotlinlang.org/docs/multiplatform/multiplatform-expect-actual.html)，仍然需要 `else` 分支。这是因为平台上的 `actual` 实现可能还有通用代码不知道的子类。
>
{style="note"}

## 使用反射查看密封类型的子类 {id=inspect-sealed-subclasses-with-reflection}

你可以通过[反射](reflection.md)在运行时查看密封类或密封接口的直接子类型。框架代码可以据此找出密封层次结构中的各种情况，例如为相应类型注册序列化器，或检查每种情况是否都有对应的处理器。

使用 [`sealedSubclasses`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/sealed-subclasses.html) 属性可以取得直接子类型的列表。列表中的每个 [`KClass`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/) 既可能代表普通类，也可能代表对象声明。对于对象声明，[`objectInstance`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.reflect/-k-class/object-instance.html) 会返回相应的单例实例。

```kotlin
sealed interface Status
data class Send(val message: String) : Status
data object Start : Status
data object Stop : Status

fun main() {
    // Get the direct subclasses known to the sealed hierarchy
    val subclasses = Status::class.sealedSubclasses
    println(subclasses.mapNotNull { it.simpleName })
    // [Send, Start, Stop]

    val singletonStatus = subclasses.mapNotNull { subclass ->
        // Return null for Send because it is a regular class
        subclass.objectInstance
    }
    println(singletonStatus)
    // [Start, Stop]
}
```

每个 `Send` 实例都需要单独构造，因此它的 `objectInstance` 为 `null`，被 `mapNotNull` 过滤掉了。`Start` 和 `Stop` 是对象声明，`objectInstance` 会返回它们已有的单例实例。

> 如果某个直接子类型也是密封类型，可以递归遍历它的 `sealedSubclasses`，收集整个密封层次结构。
>
{style="tip"}

## 应用场景 {id=use-case-scenarios}

以下示例展示了密封类和密封接口在实际应用中的用法。

### 管理界面状态 {id=state-management-in-ui-applications}

用密封类表示不同的界面状态，可以让每种状态只携带它需要的数据，并以类型安全的方式处理状态变化。

```kotlin
sealed class UIState { 
    data object Loading : UIState()
    data class Success(val data: String) : UIState()
    data class Error(val exception: Exception) : UIState()
}

fun updateUI(state: UIState) { 
    when (state) {
        is UIState.Loading -> showLoadingIndicator()
        is UIState.Success -> showData(state.data)
        is UIState.Error -> showError(state.exception) 
    }
}
```

### 处理不同的支付方式 {id=payment-method-handling}

在业务应用中，可以用密封类的不同子类表示各种支付方式，再用 `when` 表达式为每种方式选择相应的处理逻辑。

```kotlin
sealed class Payment {
    data class CreditCard(val number: String, val expiryDate: String) : Payment()
    data class PayPal(val email: String) : Payment()
    data object Cash : Payment()
}

fun processPayment(payment: Payment) { 
    when (payment) {
        is Payment.CreditCard -> processCreditCardPayment(payment.number, payment.expiryDate)
        is Payment.PayPal -> processPayPalPayment(payment.email)
        is Payment.Cash -> processCashPayment() 
    }
}
```

密封类 `Payment` 表示电子商务系统支持的三种支付方式，分别是 `CreditCard`、`PayPal` 和 `Cash`。各子类可以有自己的属性，例如 `CreditCard` 有 `number` 和 `expiryDate`，`PayPal` 有 `email`。

`processPayment()` 分别处理各种支付方式。以后增加支付方式时，编译器能帮你发现尚未处理的新情况。

### 处理 API 请求和响应 {id=api-request-response-handling}

下面的用户认证示例用密封接口 `ApiRequest` 描述两种请求，登录使用 `LoginRequest`，退出登录使用 `LogoutRequest`。密封类 `ApiResponse` 表示可能的响应。`UserSuccess` 包含用户数据，`UserNotFound` 表示用户不存在，`Error` 表示操作失败。`handleRequest` 函数通过 `when` 表达式以类型安全的方式处理请求，`getUserById` 则模拟用户查询。

```kotlin
// 导入必要的模块
import io.ktor.server.application.*
import io.ktor.server.resources.*

import kotlinx.serialization.*

// 使用 Ktor 资源定义 API 请求的密封接口
@Resource("api")
sealed interface ApiRequest

@Serializable
@Resource("login")
data class LoginRequest(val username: String, val password: String) : ApiRequest

@Serializable
@Resource("logout")
object LogoutRequest : ApiRequest

// 定义带有详细响应类型的 ApiResponse 密封类
sealed class ApiResponse {
    data class UserSuccess(val user: UserData) : ApiResponse()
    data object UserNotFound : ApiResponse()
    data class Error(val message: String) : ApiResponse()
}

// 用于成功响应的用户数据类
data class UserData(val userId: String, val name: String, val email: String)

// 验证用户凭据的函数（用于演示）
fun isValidUser(username: String, password: String): Boolean {
    // 一些验证逻辑（仅为占位符）
    return username == "validUser" && password == "validPass"
}

// 处理 API 请求并提供详细响应的函数
fun handleRequest(request: ApiRequest): ApiResponse {
    return when (request) {
        is LoginRequest -> {
            if (isValidUser(request.username, request.password)) {
                ApiResponse.UserSuccess(UserData("userId", "userName", "userEmail"))
            } else {
                ApiResponse.Error("无效的用户名或密码")
            }
        }
        is LogoutRequest -> {
            // 假设登出操作在此示例中总是成功
            ApiResponse.UserSuccess(UserData("userId", "userName", "userEmail")) // 用于演示
        }
    }
}

// 模拟 getUserById 调用的函数
fun getUserById(userId: String): ApiResponse {
    return if (userId == "validUserId") {
        ApiResponse.UserSuccess(UserData("validUserId", "John Doe", "john@example.com"))
    } else {
        ApiResponse.UserNotFound
    }
    // 错误处理也会导致 Error 响应。
}

// 主函数以演示用法
fun main() {
    val loginResponse = handleRequest(LoginRequest("user", "pass"))
    println(loginResponse)

    val logoutResponse = handleRequest(LogoutRequest)
    println(logoutResponse)

    val userResponse = getUserById("validUserId")
    println(userResponse)

    val userNotFoundResponse = getUserById("invalidId")
    println(userNotFoundResponse)
}
```

## 接下来读什么 {id=what-s-next}

进一步了解 [Kotlin 中的继承](inheritance.md)。
