[//]: # (title: Kotlin/Native 常见问题)

## 如何运行程序？ {id="how-do-i-run-my-program"}

在根包中定义顶层函数 `fun main(args: Array<String>)`。如果无需处理传入的实参，也可以直接定义 `fun main()`。请确保文件中没有包声明。还可以使用编译器选项 `-entry` 指定其他入口函数。该函数必须返回 `Unit`，并且只接受一个 `Array<String>` 类型的参数或不接受任何参数。

## Kotlin/Native 使用哪种内存管理模型？ {id="what-is-kotlinnative-memory-management-model"}

Kotlin/Native 使用类似于 Java 或 Swift 的自动内存管理方案。

[了解 Kotlin/Native 内存管理器](native-memory-manager.md)

## 如何创建共享库？ {id="how-do-i-create-a-shared-library"}

使用编译器选项 `-produce dynamic`，或在 Gradle 构建文件中调用 `binaries.sharedLib()`。

```kotlin
kotlin {
    iosArm64("mylib") {
        binaries.sharedLib()
    }
}
```

这会生成目标平台的共享库（Linux 上为 `.so`，macOS 上为 `.dylib`，Windows 上为 `.dll`）和一个 C 头文件，供 C/C++ 代码调用 Kotlin/Native 程序中所有公开的 API。

[完成将 Kotlin/Native 用作动态库的教程](native-dynamic-libraries.md)

## 如何创建静态库或目标文件？ {id="how-do-i-create-a-static-library-or-an-object-file"}

使用编译器选项 `-produce static`，或在 Gradle 构建文件中调用 `binaries.staticLib()`。

```kotlin
kotlin {
    iosArm64("mylib") {
        binaries.staticLib()
    }
}
```

这会生成目标平台的静态库（`.a` 格式）和一个 C 头文件，供 C/C++ 代码调用 Kotlin/Native 程序中所有公开的 API。

## 如何通过企业代理运行 Kotlin/Native？ {id="how-do-i-run-kotlinnative-behind-a-corporate-proxy"}

Kotlin/Native 需要下载与平台对应的工具链，因此请将 `-Dhttp.proxyHost=xxx -Dhttp.proxyPort=xxx` 作为实参传给编译器或 `gradlew`，也可以通过 `JAVA_OPTS` 环境变量设置这些选项。

## 如何为 Kotlin 框架自定义 Objective-C 前缀或名称？
{id=how-do-i-specify-a-custom-objective-c-prefix-name-for-my-kotlin-framework}

使用编译器选项 `-module-name` 或相应的 Gradle DSL 语句。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    iosArm64("myapp") {
        binaries.framework {
            freeCompilerArgs += listOf("-module-name", "TheName")
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    iosArm64("myapp") {
        binaries.framework {
            freeCompilerArgs += ["-module-name", "TheName"]
        }
    }
}
```

</tab>
</tabs>

## 如何重命名 iOS 框架？ {id="how-do-i-rename-the-ios-framework"}

iOS 框架的默认名称为 `<project name>.framework`。要自定义名称，请使用 `baseName` 选项。该选项也会设置模块名。

```kotlin
kotlin {
    iosArm64("myapp") {
       binaries {
          framework {
              baseName = "TheName"
          }
       }
    }
}
```

## 如何为 Kotlin 框架启用位码？ {id="how-do-i-enable-bitcode-for-my-kotlin-framework"}

对于所有 Apple 目标平台，Xcode 14 弃用了位码（bitcode）嵌入功能，Xcode 15 移除了该功能。从 Kotlin 2.0.20 开始，Kotlin/Native 编译器不再支持嵌入位码。

如果使用较早版本的 Xcode，但希望升级到 Kotlin 2.0.20 或更高版本，请在 Xcode 项目中停用位码嵌入功能。

## 如何获取更详细的 iOS 崩溃报告？ {id="how-do-i-get-better-crash-reports-for-ios"}

未处理的 Kotlin 异常传播到 iOS 代码时，崩溃报告工具可能只会笼统地报告 Kotlin/Native 内部问题，无法指明实际抛出异常的代码行。这是因为记录崩溃时，原始的 Kotlin 堆栈跟踪已经丢失。

可以使用 [NSExceptionKt](https://github.com/rickclephas/NSExceptionKt) 等第三方方案解决这个问题。该库将未捕获的 Kotlin 异常转换为 `NSException` 实例，让崩溃报告工具捕获正确的堆栈跟踪。它为以下常用崩溃报告工具提供了专门的集成支持。

* [Bugsnag](https://github.com/rickclephas/NSExceptionKt/blob/master/NSExceptionKtBugsnag/README.md)
* [Firebase Crashlytics](https://github.com/rickclephas/NSExceptionKt/blob/master/NSExceptionKtCrashlytics/README.md)

## 如何在不同协程中安全地引用对象？ {id="how-do-i-reference-objects-safely-from-different-coroutines"}

要在 Kotlin/Native 的多个协程中安全地访问或更新同一个对象，可以考虑使用 `@Volatile` 和 `AtomicReference` 等并发安全机制。

使用 [`@Volatile`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent/-volatile/) 标注 `var` 属性，可以确保对该属性的幕后字段的每次读写都是原子操作，且写入会立即对其他线程可见。其他线程读取该属性时，既能看到更新后的值，也能看到此次更新之前发生的更改。

也可以使用 [AtomicReference](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.concurrent.atomics/-atomic-reference/)，它支持原子读取和更新。在 Kotlin/Native 上，它封装了一个易失性变量，并对其执行原子操作。Kotlin 还为特定数据类型提供了一组支持原子操作的类型，包括 `AtomicInt`、`AtomicLong`、`AtomicBoolean`、`AtomicArray`、`AtomicIntArray` 和 `AtomicLongArray`。

有关访问共享可变状态的更多信息，请参阅[协程文档](shared-mutable-state-and-concurrency.md)。

## 如何使用尚未发布的 Kotlin/Native 版本编译项目？ {id="how-can-i-compile-my-project-with-unreleased-versions-of-kotlinnative"}

建议先尝试[预览版本](eap.md)。

如果需要更新的开发版本，可以从源码构建 Kotlin/Native。请克隆[Kotlin 仓库](https://github.com/JetBrains/kotlin)，然后按照[这些步骤](https://github.com/JetBrains/kotlin/blob/master/kotlin-native/README.md#building-from-source)操作。
