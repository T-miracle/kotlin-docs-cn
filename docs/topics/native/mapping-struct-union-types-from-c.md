[//]: # (title: 映射 C 结构体和联合体类型)

> C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}

本教程介绍在 Kotlin 中可以访问哪些 C 结构体和联合体声明，并探讨 Kotlin/Native 和[多平台](gradle-configure-project.md#targeting-multiple-platforms)Gradle 构建中与 C 互操作的进阶用法。

你将学习以下内容。

* [结构体和联合体类型的映射方式](#mapping-struct-and-union-c-types)
* [在 Kotlin 中使用结构体和联合体类型](#use-struct-and-union-types-from-kotlin)

## 映射 C 结构体和联合体类型 {id="mapping-struct-and-union-c-types"}

为了了解 Kotlin 如何映射结构体和联合体类型，先在 C 中声明这些类型，再查看它们在 Kotlin 中的表示方式。

在[上一篇教程](mapping-primitive-data-types-from-c.md)中，你已经创建了 C 库和所需文件。现在，请更新 `interop.def` 文件中 `---` 分隔符之后的声明。

```c

---

typedef struct {
  int a;
  double b;
} MyStruct;

void struct_by_value(MyStruct s) {}
void struct_by_pointer(MyStruct* s) {}

typedef union {
  int a;
  MyStruct b;
  float c;
} MyUnion;

void union_by_value(MyUnion u) {}
void union_by_pointer(MyUnion* u) {}
``` 

`interop.def` 文件提供了编译、运行应用或在 IDE 中打开应用所需的全部信息。

## 查看为 C 库生成的 Kotlin API {id="inspect-generated-kotlin-apis-for-a-c-library"}

接下来，更新项目并查看 C 结构体和联合体类型如何映射到 Kotlin/Native。

1. 将[上一篇教程](mapping-primitive-data-types-from-c.md)中位于 `src/nativeMain/kotlin` 目录下的 `hello.kt` 文件更新为以下内容。

   ```kotlin
   import interop.*
   import kotlinx.cinterop.ExperimentalForeignApi

   @OptIn(ExperimentalForeignApi::class)
   fun main() {
       println("Hello Kotlin/Native!")

       struct_by_value(/* fix me*/)
       struct_by_pointer(/* fix me*/)
       union_by_value(/* fix me*/)
       union_by_pointer(/* fix me*/)
   }
   ```

2. 为避免编译器报错，请将互操作步骤加入构建流程。将 `build.gradle(.kts)` 构建文件更新为以下内容。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    kotlin {
        macosArm64()    // macOS on Apple Silicon
        // linuxArm64() // Linux on ARM64 platforms
        // linuxX64()   // Linux on x86_64 platforms
        // mingwX64()   // on Windows

        targets.withType<KotlinNativeTarget>().configureEach {
            val main by compilations.getting
            val interop by main.cinterops.creating {
                definitionFile.set(project.file("src/nativeInterop/cinterop/interop.def"))
            }

            binaries {
                executable()
            }
        }
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    kotlin {
        macosArm64()    // Apple Silicon macOS
        // linuxArm64() // Linux on ARM64 platforms
        // linuxX64()   // Linux on x86_64 platforms
        // mingwX64()   // Windows

        targets.withType(KotlinNativeTarget).configureEach {
            compilations.main.cinterops {
                interop {
                    definitionFile = project.file('src/nativeInterop/cinterop/interop.def')
                }
            }

            binaries {
                executable()
            }
        }
    }
    ```

    </tab>
    </tabs> 

3. 使用 IntelliJ IDEA 的 [Go to Declaration](https://www.jetbrains.com/help/rider/Navigation_and_Search__Go_to_Declaration.html)命令（<shortcut>Cmd + B</shortcut>/<shortcut>Ctrl + B</shortcut>），跳转到为 C 函数、结构体和联合体生成的以下 API。

   ```kotlin
   fun struct_by_value(s: kotlinx.cinterop.CValue<interop.MyStruct>)
   fun struct_by_pointer(s: kotlinx.cinterop.CValuesRef<interop.MyStruct>?)
   
   fun union_by_value(u: kotlinx.cinterop.CValue<interop.MyUnion>)
   fun union_by_pointer(u: kotlinx.cinterop.CValuesRef<interop.MyUnion>?)
   ```

从 Kotlin 端看，结构体和联合体类型的使用方式并无区别。cinterop 工具会为 C 中的结构体和联合体声明分别生成对应的 Kotlin 类型。

生成的 API 使用 `CValue<T>` 和 `CValuesRef<T>` 的完全限定名，表明它们位于 `kotlinx.cinterop` 包中。`CValue<T>` 表示按值传递的结构体参数，而 `CValuesRef<T>?` 用于传递指向结构体或联合体的指针。

## 在 Kotlin 中使用结构体和联合体类型 {id="use-struct-and-union-types-from-kotlin"}

借助生成的 API，在 Kotlin 中使用 C 结构体和联合体类型很简单。接下来要解决的问题是如何创建这些类型的实例。

先看看生成的函数中以 `MyStruct` 和 `MyUnion` 为参数的那些函数。按值传递的形参使用 `kotlinx.cinterop.CValue<T>` 表示，指针类型的形参则使用 `kotlinx.cinterop.CValuesRef<T>?`。

Kotlin 提供了方便创建和操作这些类型的 API。下面看看实际用法。

### 创建 `CValue<T>` {id="create-a-cvalue-t"}

`CValue<T>` 用于在调用 C 函数时按值传递参数。使用 `cValue` 函数可以创建 `CValue<T>` 实例。该函数需要一个[带接收者的 Lambda 表达式](lambdas.md#function-literals-with-receiver)来就地初始化底层 C 类型。函数声明如下。

```kotlin
fun <reified T : CStructVar> cValue(initialize: T.() -> Unit): CValue<T>
```

以下示例展示如何使用 `cValue` 按值传递参数。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.cValue

@OptIn(ExperimentalForeignApi::class)
fun callValue() {

    val cStruct = cValue<MyStruct> {
        a = 42
        b = 3.14
    }
    struct_by_value(cStruct)

    val cUnion = cValue<MyUnion> {
        b.a = 5
        b.b = 2.7182
    }

    union_by_value(cUnion)
}
```

### 创建以 `CValuesRef<T>` 表示的结构体和联合体 {id="create-struct-and-union-as-cvaluesref-t"}

Kotlin 使用 `CValuesRef<T>` 向 C 函数传递指针类型的参数。要在原生内存中为 `MyStruct` 和 `MyUnion` 分配空间，请使用 `kotlinx.cinterop.NativePlacement` 类型的以下扩展函数。

```kotlin
fun <reified T : kotlinx.cinterop.CVariable> alloc(): T
```

`NativePlacement` 表示原生内存，提供类似于 `malloc` 和 `free` 的函数。它有多种实现。

* 全局实现为 `kotlinx.cinterop.nativeHeap`。使用完毕后，必须调用 `nativeHeap.free()` 释放内存。
* 更安全的方式是使用 `memScoped()`。它会创建一个生命周期较短的内存作用域，在代码块结束时自动释放其中分配的所有内存。

  ```kotlin
  fun <R> memScoped(block: kotlinx.cinterop.MemScope.() -> R): R
  ```

使用 `memScoped()` 后，可以按如下方式调用接受指针的函数。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.memScoped
import kotlinx.cinterop.alloc
import kotlinx.cinterop.ptr

@OptIn(ExperimentalForeignApi::class)
fun callRef() {
    memScoped {
        val cStruct = alloc<MyStruct>()
        cStruct.a = 42
        cStruct.b = 3.14

        struct_by_pointer(cStruct.ptr)

        val cUnion = alloc<MyUnion>()
        cUnion.b.a = 5
        cUnion.b.b = 2.7182

        union_by_pointer(cUnion.ptr)
    }
}
```

在 `memScoped {}` 块内，可以使用 `ptr` 扩展属性将 `MyStruct` 和 `MyUnion` 实例转换为原生指针。

由于内存由 `memScoped {}` 块管理，代码块结束时就会自动释放。不要在此作用域之外使用这些指针，以免访问已释放的内存。如果需要让分配的内存存活更久（例如供 C 库缓存数据），可以考虑使用 `Arena()` 或 `nativeHeap`。

### 在 `CValue<T>` 和 `CValuesRef<T>` 之间转换 {id="conversion-between-cvalue-t-and-cvaluesref-t"}

有时，需要在一次函数调用中按值传递结构体，再在另一次调用中按引用传递同一个结构体。

这需要用到 `NativePlacement`。先来看看如何将 `CValue<T>` 转换为指针。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.cValue
import kotlinx.cinterop.memScoped

@OptIn(ExperimentalForeignApi::class)
fun callMix_ref() {
    val cStruct = cValue<MyStruct> {
        a = 42
        b = 3.14
    }

    memScoped {
        struct_by_pointer(cStruct.ptr)
    }
}
```

这里同样使用 `memScoped {}` 中的 `ptr` 扩展属性将 `MyStruct` 实例转换为原生指针。这些指针只在 `memScoped {}` 块内有效。

要将指针指向的内容重新转换为按值传递的变量，请调用 `.readValue()` 扩展函数。

```kotlin
import interop.*
import kotlinx.cinterop.alloc
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.memScoped
import kotlinx.cinterop.readValue

@OptIn(ExperimentalForeignApi::class)
fun callMix_value() {
    memScoped {
        val cStruct = alloc<MyStruct>()
        cStruct.a = 42
        cStruct.b = 3.14

        struct_by_value(cStruct.readValue())
    }
}
```

## 更新 Kotlin 代码 {id="update-kotlin-code"}

了解如何在 Kotlin 代码中使用 C 声明后，试着在项目中使用它们。最终的 `hello.kt` 文件内容可以如下所示。

```kotlin
import interop.*
import kotlinx.cinterop.alloc
import kotlinx.cinterop.cValue
import kotlinx.cinterop.memScoped
import kotlinx.cinterop.ptr
import kotlinx.cinterop.readValue
import kotlinx.cinterop.ExperimentalForeignApi

@OptIn(ExperimentalForeignApi::class)
fun main() {
    println("Hello Kotlin/Native!")

    val cUnion = cValue<MyUnion> {
        b.a = 5
        b.b = 2.7182
    }

    memScoped {
        union_by_value(cUnion)
        union_by_pointer(cUnion.ptr)
    }

    memScoped {
        val cStruct = alloc<MyStruct> {
            a = 42
            b = 3.14
        }

        struct_by_value(cStruct.readValue())
        struct_by_pointer(cStruct.ptr)
    }
}
```

要验证程序能否正常运行，请[在 IDE 中](native-get-started.md#build-and-run-the-application)执行 Gradle 任务 `runDebugExecutable<YourTargetName>`，或者在终端中运行相应命令。本例使用以下命令。

```bash
./gradlew runDebugExecutableMacosArm64
```

## 下一步 {id="next-step"}

在本系列教程的下一部分，你将了解 Kotlin 和 C 之间如何映射函数指针。

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="mapping-primitive-data-types-from-c.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="mapping-function-pointers-from-c.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>

### 另请参阅 {id="see-also"}

有关更高级的用法，请参阅[与 C 互操作](native-c-interop.md)文档。
