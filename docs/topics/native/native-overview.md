[//]: # (title: Kotlin/Native)

Kotlin/Native 是一种将 Kotlin 代码编译为原生二进制文件的技术。生成的文件无需虚拟机即可运行。Kotlin/Native 包含基于 [LLVM](https://llvm.org/) 的 Kotlin 编译器后端和 Kotlin 标准库的原生实现。

## 为什么使用 Kotlin/Native？ {id="why-kotlinnative"}

Kotlin/Native 主要面向不适合或无法使用 _虚拟机_ 的平台，例如嵌入式设备和 iOS。如果需要生成自包含的程序，无需额外的运行时或虚拟机就能运行，Kotlin/Native 是理想选择。

你可以轻松将编译后的 Kotlin 代码集成到现有的 C、C++、Swift、Objective-C 等语言编写的项目中。也可以在 Kotlin/Native 中直接使用已有的原生代码、C 静态库或动态库、Swift/Objective-C 框架、图形引擎等。

<a href="native-get-started.md" as="button" mode="rock" icon="arrow-right" icon-position="right">Kotlin/Native 入门</a>

## 目标平台 {id="target-platforms"}

Kotlin/Native 支持以下平台。

* Linux
* Windows（通过 [MinGW](https://www.mingw-w64.org/)）
* [Android NDK](https://developer.android.com/ndk)
* Apple 平台，包括 macOS、iOS、tvOS 和 watchOS

  > 要面向 Apple 平台编译，需要安装 [Xcode](https://apps.apple.com/us/app/xcode/id497799835) 及其命令行工具。
  >
  {style="note"}

[查看受支持的目标平台和主机的完整列表](native-target-support.md)。

## 互操作性 {id="interoperability"}

Kotlin/Native 支持与不同操作系统上的原生编程语言双向互操作。编译器可以生成适用于多种平台的可执行文件、C 静态库或动态库，以及 Swift/Objective-C 框架。

### 与 C 互操作 {id="interoperability-with-c"}

Kotlin/Native 支持[与 C 互操作](native-c-interop.md)，可以在 Kotlin 代码中直接使用已有的 C 库。

如需深入了解，请完成以下教程。

* [为 C/C++ 项目创建带有 C 头文件的动态库](native-dynamic-libraries.md)
* [了解 C 类型如何映射到 Kotlin](mapping-primitive-data-types-from-c.md)
* [使用 C 互操作和 libcurl 创建原生 HTTP 客户端](native-app-with-c-and-libcurl.md)

### 与 Swift/Objective-C 互操作 {id="interoperability-with-swiftobjective-c"}

Kotlin/Native 可以[通过 Objective-C 与 Swift 互操作](native-objc-interop.md)。在 macOS 和 iOS 上，你可以在 Swift/Objective-C 应用中直接使用 Kotlin 代码。

如需深入了解，请完成[将 Kotlin/Native 用作 Apple 框架](apple-framework.md)教程。

## 在不同平台间共享代码 {id="sharing-code-between-platforms"}

Kotlin/Native 提供一组预构建的[平台库](native-platform-libs.md)，方便在不同项目之间共享 Kotlin 代码。POSIX、gzip、OpenGL、Metal、Foundation 等常用库和 Apple 框架已预先导入，并作为 Kotlin/Native 库随编译器一起分发。

Kotlin/Native 是 [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform/get-started.html) 技术的一部分。借助 Kotlin Multiplatform，可以在 Android、iOS、JVM、Web 和原生平台等多个平台之间共享通用代码。多平台库为通用 Kotlin 代码提供必要的 API，让你能够集中使用 Kotlin 编写项目的共享部分。

## 内存管理器 {id="memory-manager"}

Kotlin/Native 使用与 JVM 和 Go 类似的自动[内存管理器](native-memory-manager.md)。它自带追踪式垃圾回收器，还与 Swift/Objective-C 的自动引用计数（ARC）机制集成。

Kotlin/Native 使用自定义内存分配器控制内存消耗，优化内存使用并防止内存分配量突然激增。
