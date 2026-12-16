[//]: # (title: 使用平台专属 API)

本文介绍如何在开发多平台应用和库时使用平台专属 API。

<video src="https://www.youtube.com/v/bSNumV04y_w" title="在 KMP 应用中使用平台专属 API"/>

## Kotlin Multiplatform 库 {id=kotlin-multiplatform-libraries}

在编写调用平台专属 API 的代码之前，先看看能否使用多平台库。此类库提供通用的 Kotlin API，并为不同平台分别提供实现。

目前已有许多库可用于网络通信、日志记录、数据分析、访问设备功能等。你可以在 Kotlin Multiplatform 库搜索平台 [klibs.io](https://klibs.io) 上浏览这些库。

## 预期函数与实际函数、预期属性与实际属性 {id=expected-and-actual-functions-and-properties}

Kotlin 提供了一种语言机制，让你在开发通用逻辑时也能访问平台专属 API，即[预期声明与实际声明](multiplatform-expect-actual.md)。

使用这种机制时，在多平台模块的通用源码集中定义预期声明，每个平台源码集都必须提供对应的实际声明。编译器会确保通用源码集中每个标有 `expect` 关键字的声明，在所有目标平台的源码集中都有标有 `actual` 关键字的对应声明。

这种机制适用于大多数 Kotlin 声明，包括函数、类、接口、枚举、属性和注解。本节重点介绍如何将预期声明和实际声明用于函数与属性。

![使用预期函数与实际函数、预期属性与实际属性](expect-functions-properties.svg){width=700}

在此示例中，通用源码集定义了预期函数 `platform()`，各平台源码集则提供了实际实现。在为特定平台生成代码时，Kotlin 编译器会合并预期声明和实际声明，最终得到一个采用目标平台实现的 `platform()` 函数。

预期声明与实际声明必须定义在同一个包中，才能在最终的平台代码中合并为_一个声明_。这样，通用代码中对预期函数 `platform()` 的每次调用都会对应到正确的实际实现。

与预期函数和实际函数类似，预期属性和实际属性让你可以在不同平台上使用不同的值。将预期声明与实际声明用于函数和属性，最适合处理简单的场景。

### 示例：生成 UUID {id=example-generate-a-uuid}

假设你正在使用 Kotlin Multiplatform 开发 iOS 和 Android 应用，需要一种机制来生成通用唯一标识符（UUID）。

为此，请在 Kotlin Multiplatform 模块的通用源码集中使用 `expect` 关键字声明预期函数 `randomUUID()`。**不要**在 `expect` 声明中包含任何实现代码。

```kotlin
// In the common source set:
expect fun randomUUID(): String
```

在各平台专属源码集（iOS 和 Android）中，为通用模块中预期的 `randomUUID()` 函数提供实际实现。使用 `actual` 关键字标记这些实现。

![使用预期声明与实际声明生成 UUID](expect-generate-uuid.svg){width=700}

以下代码片段分别展示了 Android 和 iOS 上的实现。平台专属代码使用 `actual` 关键字，并保持函数名不变：

```kotlin
// In the Android source set:
import java.util.*

actual fun randomUUID() = UUID.randomUUID().toString()
```

```kotlin
// In the iOS source set:
import platform.Foundation.NSUUID

actual fun randomUUID(): String = NSUUID().UUIDString()
```

Android 实现使用 Android 上提供的 API，iOS 实现则使用 iOS 上提供的 API。你可以从 Kotlin/Native 代码中访问 iOS API。

在为 Android 生成最终平台代码时，Kotlin 编译器会自动合并预期声明与实际声明，生成一个包含 Android 专属实现的 `randomUUID()` 函数。生成 iOS 代码时也是如此。

### 进一步了解 `expect`/`actual` 声明 {id=further-reading-on-expect-actual-declarations}

* 要了解 `expect`/`actual` 声明的实际用法，请查看[基础 KMP 应用示例](quickstart.md#create-a-project)，
  其中有一个函数可以为每个目标返回平台名称。
* 要深入了解 `expect`/`actual` 机制，请参阅[预期声明与实际声明](multiplatform-expect-actual.md)。

## 通用代码中的接口 {id=interfaces-in-common-code}

借助 [Kotlin 的继承机制](https://kotlinlang.org/docs/inheritance.html)，你可以更灵活地共享代码。例如，可以在通用代码中定义一个接口，包含与平台无关的抽象声明，然后在各平台源码集中提供该接口的实现。

![使用接口](expect-interfaces.svg){width=700}

无论在哪个平台上，平台名称都存储为 `String`：

```kotlin
// In the commonMain source set:
interface Platform {
    val name: String
}
```

然后，可以重写该声明，通过调用 Android API 为这个 `String` 属性赋值：

```kotlin
// In the androidMain source set:
import android.os.Build

class AndroidPlatform : Platform {
    override val name: String = "Android ${Build.VERSION.SDK_INT}"
}
```

也可以在 iOS 上通过系统调用赋值：

```kotlin
// In the iosMain source set:
import platform.UIKit.UIDevice

class IOSPlatform : Platform {
    override val name: String = UIDevice.currentDevice.systemName() + " " + UIDevice.currentDevice.systemVersion
}
```

使用通用接口时，可以选择以下方式之一注入合适的平台实现：

* [使用预期函数和实际函数](#expected-and-actual-functions)
* [通过不同的入口点提供实现](#different-entry-points)
* [使用依赖注入框架](#dependency-injection-framework)

### 预期函数与实际函数 {id=expected-and-actual-functions}

你可以将通用接口与 [expect/actual 声明](#expected-and-actual-functions-and-properties)结合使用。  
先定义一个 `expect` 函数，其返回类型为该接口，再定义各平台的 `actual` 函数，返回实现了该接口的平台专属类的实例：

```kotlin
// In the commonMain source set:
interface Platform

expect fun platform(): Platform
```

```kotlin
// In the androidMain source set:
class AndroidPlatform : Platform

actual fun platform() = AndroidPlatform()
```

```kotlin
// In the iosMain source set:
class IOSPlatform : Platform

actual fun platform() = IOSPlatform()
```

在通用代码中，调用 `platform()` 函数得到的是 `Platform` 类型的对象。编译器合并预期声明与实际声明后，调用 `platform()` 在 Android 上会返回 `AndroidPlatform` 类的实例，在 iOS 上则会返回 `IOSPlatform` 类的实例。

> Kotlin Multiplatform 的 IDE 向导（也提供[网页版](https://kmp.jetbrains.com/)）生成的项目采用的就是这种方式。请按照 [KMP 快速入门指南](quickstart.md#create-a-project)创建一个简单项目，看看这种实现如何运作。
> 
{style="tip"}

### 不同的入口点 {id=different-entry-points}

如果你可以控制入口点，就可以直接构造各平台的实现，无需使用预期声明与实际声明。为此，请在 Kotlin Multiplatform 共享模块中定义各平台的实现，再在各自的平台模块中将其实例化：

```kotlin
// Shared Kotlin Multiplatform module
// In the commonMain source set:
interface Platform

fun application(p: Platform) {
    // application logic
}
```

```kotlin
// In the androidMain source set:
class AndroidPlatform : Platform
```

```kotlin
// In the iosMain source set:
class IOSPlatform : Platform
```

```kotlin
// In the androidApp platform module:
import android.app.Application
import mysharedpackage.*

class MyApp : Application() {
    override fun onCreate() {
        super.onCreate()
        application(AndroidPlatform())
    }
}
```

```Swift
// In the Swift code of the iOS app:
import shared

@main
struct iOSApp : App {
    init() {
        application(IOSPlatform())
    }
}
```

在 Android 上，创建 `AndroidPlatform` 的实例并将其传给 `application()` 函数。在 iOS 上，同样创建并传入 `IOSPlatform` 的实例。这些入口点不一定是应用的启动入口，只要能在这里调用共享模块中的特定功能即可。

在简单场景中，可以使用预期函数和实际函数提供合适的实现，也可以直接通过入口点传入实现。不过，如果项目已经使用了依赖注入框架，我们建议即使在简单场景中也沿用该框架，以保持一致。

### 依赖注入框架 {id=dependency-injection-framework}

现代应用可以使用依赖注入（DI）框架动态决定采用哪种实现，从而构建松耦合的架构。任何支持 Kotlin Multiplatform 的 DI 框架都可以帮助你在运行时根据平台向组件注入不同的依赖项。

例如，[Koin](https://insert-koin.io/) 就是一个支持 Kotlin Multiplatform 的依赖注入框架。可以像下面这样用 Koin 实现 `Platform` 示例：

```kotlin
// In the common source set:
import org.koin.dsl.module

interface Platform

expect val platformModule: Module
```

```kotlin
// In the androidMain source set:
class AndroidPlatform : Platform

actual val platformModule: Module = module {
    single<Platform> {
        AndroidPlatform()
    }
}
```

```kotlin
// In the iosMain source set:
class IOSPlatform : Platform

actual val platformModule = module {
    single<Platform> { IOSPlatform() }
}
```

在这里，Koin DSL 创建的模块定义了要注入的组件。你在通用代码中使用 `expect` 关键字声明一个模块，再使用 `actual` 关键字为各平台分别提供实现。框架负责在运行时选择正确的实现。

使用 DI 框架时，所有依赖项都通过该框架注入。平台依赖项也遵循这一原则。如果项目已经使用 DI，我们建议继续使用它，避免再手动调用预期函数和实际函数。这样可以避免混用两种不同的依赖注入方式。

通用接口也不一定要用 Kotlin 实现。你可以在另一个_平台模块_中使用 Swift 等其他语言来实现它。如果采用这种方式，就需要在 iOS 平台模块中通过 DI 框架提供实现：

![使用依赖注入框架](expect-di-framework.svg){width=700}

只有将实现放在平台模块中时，这种方式才可行。由于 Kotlin Multiplatform 模块无法独立提供完整功能，必须在另一个模块中实现通用接口，因此这种方式的扩展性有限。

<!-- 如果你希望将此功能扩展到共享模块，请在 YouTrack 中为该问题投票，并描述你的使用场景。 -->
