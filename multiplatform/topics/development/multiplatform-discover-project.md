[//]: # (title: Kotlin Multiplatform 项目结构基础)

Kotlin Multiplatform 让你可以在不同平台间共享代码。本文将介绍共享代码有哪些限制，如何区分共享代码和平台专属代码，以及如何指定共享代码适用的平台。

你还将了解配置 Kotlin Multiplatform 项目的核心概念，包括通用代码、目标、平台专属源码集、中间源码集和测试集成。这些知识有助于你今后配置多平台项目。

本文介绍的模型对 Kotlin 实际使用的模型做了简化。这个基础模型足以应对大多数场景。

## 通用代码 {id=common-code}

_通用代码_是指在不同平台间共享的 Kotlin 代码。

以简单的“Hello, World”程序为例：

```kotlin
fun greeting() {
    println("Hello, Kotlin Multiplatform!")
}
```

跨平台共享的 Kotlin 代码通常位于 `commonMain` 目录中。代码文件的位置很重要，因为它会影响这些代码将编译到哪些平台。

Kotlin 编译器接收源码作为输入，生成一组平台专属的二进制文件。编译多平台项目时，它可以用同一份代码生成多个二进制文件。例如，编译器可以用同一个 Kotlin 文件生成 JVM `.class` 文件和原生可执行文件：

![通用代码](common-code-diagram.svg){width=700}

并非所有 Kotlin 代码都能编译到所有平台。如果使用某个平台专属的函数或类会导致通用代码无法编译到其他平台，Kotlin 编译器就会禁止你在通用代码中使用它。

例如，通用代码不能依赖 `java.io.File`。这个类属于 JDK，而通用代码还要编译为原生代码，原生平台上没有 JDK 类：

![无法解析的 Java 引用](unresolved-java-reference.png){width=500}

在通用代码中，你可以使用 Kotlin Multiplatform 库。这些库提供通用 API，可以在不同平台上采用不同的实现。库还可以额外提供平台专属 API，但如果尝试在通用代码中使用这些 API，就会报错。

例如，`kotlinx.coroutines` 是一个支持所有目标的 Kotlin Multiplatform 库。它还包含一个平台专属部分，用于将 `kotlinx.coroutines` 的并发原语转换为 JDK 的并发原语，例如将协程调度器转换为执行器的扩展函数 `fun CoroutineDispatcher.asExecutor(): Executor`。这一额外的 API 在 `commonMain` 中不可用。

要查找可用的 Kotlin Multiplatform 库，请访问 [klibs.io](https://klibs.io)。

## 目标 {id=targets}

目标指定了 Kotlin 将通用代码编译到哪些平台，例如 JVM、JS、Android、iOS 或 Linux。在上面的示例中，通用代码会编译到 JVM 和原生目标。

_Kotlin 目标_是描述编译目标的标识符。它决定了生成的二进制文件的格式、可用的语言结构以及允许使用的依赖项。

> 目标有时也称为平台。请查看[支持的目标](multiplatform-dsl-reference.md#targets)的完整列表。
>
{style="note"}

要让 Kotlin 为某个目标编译代码，首先需要_声明_该目标。在 Gradle 中，可以在 `kotlin {}` 块内调用预定义的 DSL 函数来声明目标：

```kotlin
kotlin {
    jvm() // Declares a JVM target
    iosArm64() // Declares a target that corresponds to 64-bit iPhones
}
```

每个多平台项目都通过这种方式定义自己支持的一组目标。有关如何在构建脚本中声明目标，请参阅[分层项目结构](multiplatform-hierarchy.md)。

声明 `jvm` 和 `iosArm64` 目标后，`commonMain` 中的通用代码就会编译到这两个目标：

![目标](target-diagram.svg){width=700}

要判断哪些代码会编译到某个目标，可以把目标看作贴在 Kotlin 源文件上的标签。Kotlin 根据这些标签决定如何编译代码、生成哪些二进制文件，以及代码中允许使用哪些语言结构和依赖项。

> 如果项目只有一个目标（如 JVM），你可以在通用代码中访问可见性允许的目标专属符号。一旦添加第二个目标，通用代码就无法再访问目标专属符号。迁移期间或项目处于其他过渡状态时，请留意这一限制。
> 
{style="note"}

如果还想将 `greeting.kt` 文件编译为 `.js` 文件，只需声明 JS 目标。这样，`commonMain` 中的代码就会多一个与 JS 目标对应的 `js` 标签，指示 Kotlin 生成 `.js` 文件：

![目标标签](target-labels-diagram.svg){width=700}

这就是 Kotlin 编译器将通用代码编译到所有已声明目标的方式。要了解如何编写平台专属代码，请参阅[源码集](#source-sets)。

## 源码集 {id=source-sets}

_Gradle 源码集_是一组拥有自己的目标、依赖项和编译器选项的源文件。源码集是多平台项目中共享代码的主要方式。

多平台项目中的每个源码集都具有以下特点：

* 在所属项目中具有唯一的名称。
* 包含一组源文件和资源，通常存放在与源码集同名的目录中。
* 指定其中的代码要编译到的一组目标。这些目标决定了该源码集中
  可用的语言结构和依赖项。
* 定义自己的依赖项和编译器选项。

Kotlin Multiplatform 提供了多个预定义源码集。其中之一是 `commonMain`，它存在于所有多平台项目中，会编译到所有已声明的目标。

在 Kotlin Multiplatform 项目中，你可以通过 `src` 下的目录来使用源码集。例如，包含 `commonMain`、`iosMain` 和 `androidMain` 源码集的 `shared` 模块具有以下结构：

![共享源码](src-directory-diagram.png){width=350}

将共享模块构建为 Android 库时，通用 Kotlin 代码会按 Kotlin/JVM 代码处理。将其构建为 iOS 框架时，通用 Kotlin 代码会按 Kotlin/Native 代码处理：

![通用 Kotlin 代码、Kotlin/JVM 和 Kotlin/Native](modules-structure.png)

在 Gradle 脚本中，可以在 `kotlin.sourceSets {}` 块内按名称访问源码集：

```kotlin
kotlin {
    // Targets declaration:
    // …

    // Source set declaration:
    sourceSets {
        commonMain {
            // Configure the commonMain source set
        }
    }
}
```

除 `commonMain` 以外，其他源码集可以是平台专属源码集或中间源码集。

### 平台专属源码集 {id=platform-specific-source-sets}

只写通用代码固然方便，但并非总能做到。`commonMain` 中的代码会编译到所有已声明的目标，因此 Kotlin 不允许你在其中使用任何平台专属 API。

在包含原生目标和 JS 目标的多平台项目中，以下代码放在 `commonMain` 中就无法编译：

```kotlin
// commonMain/kotlin/common.kt
// Doesn't compile in common code
fun greeting() {
    java.io.File("greeting.txt").writeText("Hello, Multiplatform!")
}
```

为解决这一问题，Kotlin 会创建平台专属源码集，也称为平台源码集。每个目标都有一个对应的平台源码集，其中的代码只会编译到该目标。例如，`jvm` 目标对应的 `jvmMain` 源码集只会编译到 JVM。Kotlin 允许在这些源码集中使用平台专属依赖项，例如在 `jvmMain` 中使用 JDK：

```kotlin
// jvmMain/kotlin/jvm.kt
// You can use Java dependencies in the `jvmMain` source set
fun jvmGreeting() {
    java.io.File("greeting.txt").writeText("Hello, Multiplatform!")
}
```

### 编译到特定目标 {id=compilation-to-a-specific-target}

编译到特定目标时会涉及多个源码集。Kotlin 将多平台项目编译到某个目标时，会收集所有带有该目标标签的源码集，并用它们生成二进制文件。

以包含 `jvm`、`iosArm64` 和 `js` 目标的项目为例。Kotlin 会为通用代码创建 `commonMain` 源码集，并为各目标分别创建 `jvmMain`、`iosArm64Main` 和 `jsMain` 源码集：

![编译到特定目标](specific-target-diagram.svg){width=700}

编译到 JVM 时，Kotlin 会选取所有带有“JVM”标签的源码集，即 `jvmMain` 和 `commonMain`，然后将它们一起编译成 JVM 类文件：

![编译到 JVM](compilation-jvm-diagram.svg){width=700}

由于 Kotlin 会将 `commonMain` 和 `jvmMain` 一起编译，生成的二进制文件既包含 `commonMain` 中的声明，也包含 `jvmMain` 中的声明。

开发多平台项目时，请记住：

* 要让 Kotlin 将代码编译到某个平台，请声明相应的目标。
* 选择存放代码的目录或源文件时，先确定要在哪些目标之间共享代码：

    * 如果所有目标都共享这段代码，应在 `commonMain` 中声明它。
    * 如果只有一个目标使用这段代码，应在该目标专属的平台源码集中定义它
      （例如 JVM 的 `jvmMain`）。
* 平台专属源码集中的代码可以访问通用源码集中的声明。例如，
  `jvmMain` 中的代码可以使用 `commonMain` 中的代码。反过来则不行，`commonMain` 不能使用
  `jvmMain` 中的代码。
* 平台专属源码集中的代码可以使用相应的平台依赖项。例如，
  `jvmMain` 中的代码可以使用 [Guava](https://github.com/google/guava)
  或 [Spring](https://spring.io/) 等仅适用于 Java 的库。

### 中间源码集 {id=intermediate-source-sets}

简单的多平台项目通常只有通用代码和平台专属代码。`commonMain` 源码集包含所有已声明目标共享的通用代码。`jvmMain` 等平台专属源码集则包含仅编译到相应目标的平台专属代码。

在实际开发中，你经常需要更细致地控制代码的共享范围。

假设项目需要面向所有新款 Apple 设备和 Android 设备：

```kotlin
kotlin {
    android()
    iosArm64()   // 64-bit iPhone devices
    macosArm64() // Modern Apple Silicon-based Macs
    watchosArm64() // Modern 64-bit Apple Watch devices
    tvosArm64()  // Modern Apple TV devices  
}
```

现在，你需要选择一个源码集，在其中添加一个为所有 Apple 设备生成 UUID 的函数：

```kotlin
import platform.Foundation.NSUUID

fun randomUuidString(): String {
    // You want to access Apple-specific APIs
    return NSUUID().UUIDString()
}
```

不能将这个函数添加到 `commonMain`。`commonMain` 会编译到所有已声明的目标，包括 Android，而 `platform.Foundation.NSUUID` 是 Apple 专属 API，在 Android 上不可用。如果尝试在 `commonMain` 中引用 `NSUUID`，Kotlin 就会报错。

你可以将这段代码复制粘贴到每个 Apple 平台专属的源码集中，即 `iosArm64Main`、`macosArm64Main`、`watchosArm64Main` 和 `tvosArm64Main`。但我们不推荐这样做，因为重复代码容易出错。

要解决这个问题，可以使用_中间源码集_。中间源码集是只编译到项目中部分目标的 Kotlin 源码集。有时也称为分层源码集，或简称为层次结构。

Kotlin 默认会创建一些中间源码集。在这个例子中，生成的项目结构如下：

![中间源码集](intermediate-source-sets-diagram.svg){width=700}

图中底部的彩色方块是平台专属源码集。为便于阅读，图中省略了目标标签。

`appleMain` 方块表示 Kotlin 创建的一个中间源码集，用于共享编译到 Apple 平台专属目标的代码。`appleMain` 源码集只会编译到 Apple 目标，因此 Kotlin 允许在 `appleMain` 中使用 Apple 专属 API。你可以将 `randomUUID()` 函数添加到这里。

> 请参阅[分层项目结构](multiplatform-hierarchy.md)，查看 Kotlin 默认创建并配置的所有中间源码集，以及在 Kotlin 默认未提供所需中间源码集时该如何处理。
>
{style="tip"}

编译到特定目标时，Kotlin 会获取所有带有该目标标签的源码集，包括中间源码集。因此，编译到 `iosArm64` 平台目标时，`commonMain`、`appleMain` 和 `iosArm64Main` 源码集中的所有代码都会合并在一起：

![原生可执行文件](multiplatform-executables-diagram.svg){width=700}

> 有些源码集没有源文件也没关系。例如，开发 iOS 应用时，通常无需编写仅适用于 iOS 真机而不适用于 iOS 模拟器的代码，因此很少用到 `iosArm64Main`。
>
{style="tip"}

#### Apple 真机和模拟器目标 {id=apple-device-and-simulator-targets initial-collapse-state="collapsed" collapsible="true"}

使用 Kotlin Multiplatform 开发 iOS 移动应用时，通常会用到 `iosMain` 源码集。你可能会以为它是 `ios` 目标的平台专属源码集，但实际上并不存在一个统一的 `ios` 目标。大多数移动项目至少需要两个目标：

* **真机目标**用于生成可在 iOS 设备上执行的二进制文件。目前 iOS 只有一个
  真机目标，即 `iosArm64`。
* **模拟器目标**用于生成供本机 iOS 模拟器使用的二进制文件。如果你使用的是搭载 Apple
  芯片的 Mac，请选择 `iosSimulatorArm64` 作为模拟器目标。

如果只声明 `iosArm64` 真机目标，就无法在本机的模拟器上运行和调试应用及测试。

`iosArm64Main` 和 `iosSimulatorArm64Main` 等平台专属源码集通常为空，因为 iOS 真机和模拟器所用的 Kotlin 代码一般相同。只需使用 `iosMain` 中间源码集就能在它们之间共享代码。

其他非 Mac 的 Apple 目标同样如此。例如，如果项目有面向 Apple TV 的真机目标 `tvosArm64` 和面向 Apple 芯片设备上的 Apple TV 模拟器的目标 `tvosSimulatorArm64`，就可以使用 `tvosMain` 中间源码集为两者共享代码。

## 集成测试代码 {id=integration-with-tests}

实际项目除了主要的生产代码，还需要测试。因此，默认创建的源码集都有 `Main` 或 `Test` 后缀。`Main` 包含生产代码，`Test` 包含针对这些代码的测试。两者之间的关联会自动建立，测试无需额外配置即可使用 `Main` 代码提供的 API。

与 `Main` 对应的 `Test` 同样是源码集。例如，`commonTest` 与 `commonMain` 对应，会编译到所有已声明的目标，因此你可以在其中编写通用测试。`jvmTest` 等平台专属测试源码集用于编写平台专属测试，例如 JVM 专属测试或需要使用 JVM API 的测试。

除了用于编写通用测试的源码集，你还需要一个多平台测试框架。Kotlin 默认提供 [`kotlin.test`](https://kotlinlang.org/api/latest/kotlin.test/) 库，其中包含 `@kotlin.test.Test` 注解以及 `assertEquals`、`assertTrue` 等多种断言方法。

你可以在相应的源码集中，按照各平台常规的测试写法编写平台专属测试。与生产代码一样，每个源码集都可以有平台专属依赖项，例如 JVM 的 `JUnit` 和 iOS 的 `XCTest`。要运行特定目标的测试，请使用 `<targetName>Test` 任务。

请参阅[测试多平台应用教程](multiplatform-run-tests.md)，了解如何创建和运行多平台测试。

## 下一步 {id=what-s-next}

* [详细了解如何在 Gradle 脚本中声明和使用预定义源码集](multiplatform-hierarchy.md)
* [探索多平台项目结构的进阶概念](multiplatform-advanced-project-structure.md)
* [详细了解如何为目标编译以及创建自定义编译单元](multiplatform-configure-compilations.md)
