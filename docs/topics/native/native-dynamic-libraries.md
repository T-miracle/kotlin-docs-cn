[//]: # (title: 将 Kotlin/Native 用作动态库)

可以创建动态库，在现有程序中使用 Kotlin 代码。这样就能在 JVM、Python、Android 等多种平台和语言环境之间共享代码。

> 对于 iOS 和其他 Apple 目标平台，建议生成框架。请参阅[将 Kotlin/Native 用作 Apple 框架](apple-framework.md)教程。
> 
{style="tip"}

要在现有的原生应用或库中使用 Kotlin/Native 代码，需要将 Kotlin 代码编译为 `.so`、`.dylib` 或 `.dll` 格式的动态库。

本教程介绍以下内容。

* [将 Kotlin 代码编译为动态库](#create-a-kotlin-library)
* [查看生成的 C 头文件](#generated-header-file)
* [在 C 中使用 Kotlin 动态库](#use-generated-headers-from-c)
* [编译并运行项目](#compile-and-run-the-project)

可以直接在命令行中生成 Kotlin 库，也可以使用脚本文件（例如 `.sh` 或 `.bat`）来完成。但对包含数百个文件和库的大型项目而言，这种方法难以维护。使用构建系统可以简化这一过程。它可以下载并缓存 Kotlin/Native 编译器二进制文件、库及其传递依赖项，还可以运行编译器和测试。Kotlin/Native 支持使用 [Gradle](https://gradle.org) 构建系统，具体通过[Kotlin Multiplatform 插件](gradle-configure-project.md#targeting-multiple-platforms)实现。

下面探讨使用 Gradle 构建 Kotlin/Native 和 [Kotlin Multiplatform](gradle-configure-project.md#targeting-multiple-platforms) 项目时与 C 互操作的进阶用法。

> 如果使用 Mac 并希望为 macOS 或其他 Apple 目标平台创建和运行应用，还需要先安装[Xcode 命令行工具](https://developer.apple.com/download/)，启动 Xcode 并接受许可条款。
>
{style="note"}

## 创建 Kotlin 库 {id="create-a-kotlin-library"}

Kotlin/Native 编译器可以将 Kotlin 代码编译为动态库。动态库通常附带一个 `.h` 头文件，供 C 程序调用已编译的代码。

下面创建一个 Kotlin 库，并在 C 程序中使用它。

> 有关详细的入门步骤，以及如何创建 Kotlin/Native 项目并在 IntelliJ IDEA 中打开它，请参阅[Kotlin/Native 入门](native-get-started.md#using-gradle)教程。
>
{style="tip"}

1. 进入 `src/nativeMain/kotlin` 目录，创建 `lib.kt` 文件并写入以下库代码。

   ```kotlin
   package example
    
   object Object { 
       val field = "A"
   }
    
   class Clazz {
       fun memberFunction(p: Int): ULong = 42UL
   }
    
   fun forIntegers(b: Byte, s: Short, i: UInt, l: Long) { }
   fun forFloats(f: Float, d: Double) { }
    
   fun strings(str: String) : String? {
       return "That is '$str' from C"
   }
    
   val globalString = "A global String"
   ```

2. 将 Gradle 构建文件 `build.gradle(.kts)` 更新为以下内容。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    import org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget

    plugins {
        kotlin("multiplatform") version "%kotlinVersion%"
    }
    
    repositories {
        mavenCentral()
    }
    
    kotlin {
        macosArm64()    // macOS on Apple Silicon
        // linuxArm64() // Linux on ARM64 platforms
        // linuxX64()   // Linux on x86_64 platforms
        // mingwX64()   // on Windows

        targets.withType<KotlinNativeTarget>().configureEach {
            binaries {
                sharedLib {
                    baseName = "native"       // macOS
                    // baseName = "native"    // Linux
                    // baseName = "libnative" // Windows
                }
            }
        }
    }
    
    tasks.wrapper {
        gradleVersion = "%gradleVersion%"
        distributionType = Wrapper.DistributionType.ALL
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    import org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget

    plugins {
        id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
    }
    
    repositories {
        mavenCentral()
    }
    
    kotlin {
        macosArm64()    // Apple Silicon macOS
        // linuxArm64() // Linux on ARM64 platforms
        // linuxX64()   // Linux on x86_64 platforms
        // mingwX64()   // Windows

        targets.withType(KotlinNativeTarget).configureEach {
            binaries {
                sharedLib {
                    baseName = "native"       // macOS
                    // baseName = "native"    // Linux
                    // baseName = "libnative" // Windows
                }
            }
        }
    }
    
    wrapper {
        gradleVersion = "%gradleVersion%"
        distributionType = "ALL"
    }
    ```

    </tab>
    </tabs>

    * `binaries {}` 块将项目配置为生成动态库（也称共享库）。
    * 库名 `libnative` 既是生成的头文件名的前缀，也是头文件中各项声明的前缀。

3. 要构建库，请在 IDE 中执行 Gradle 任务 `linkDebugShared<YourTargetName>`，或者在终端中运行相应命令。本例使用以下命令。

   ```bash
   ./gradlew linkDebugSharedMacosArm64
   ```

构建会在 `build/bin/<yourTargetName>/debugShared` 目录中生成库及相关文件。各平台的文件如下。

* macOS：`libnative_api.h` 和 `libnative.dylib`
* Linux：`libnative_api.h` 和 `libnative.so`
* Windows：`libnative_api.h`、`libnative.def` 和 `libnative.dll`

> 也可以使用 Gradle 任务 `linkNative` 同时生成库的 `debug` 和 `release` 两个变体。
> 
{style="tip"}

Kotlin/Native 编译器在所有平台上都使用相同的规则生成 `.h` 文件。下面看看这个 Kotlin 库提供的 C API。

## 生成的头文件 {id="generated-header-file"}

接下来，看看 Kotlin/Native 声明如何映射到 C 函数。

打开 `build/bin/<yourTargetName>/debugShared` 目录中的 `libnative_api.h` 头文件。首先看文件开头和结尾的标准 C/C++ 代码。

```c
#ifndef KONAN_LIBNATIVE_H
#define KONAN_LIBNATIVE_H
#ifdef __cplusplus
extern "C" {
#endif

/// The rest of the generated code

#ifdef __cplusplus
}  /* extern "C" */
#endif
#endif  /* KONAN_LIBNATIVE_H */
```

接下来，`libnative_api.h` 中有一段通用类型定义。

```c
#ifdef __cplusplus
typedef bool            libnative_KBoolean;
#else
typedef _Bool           libnative_KBoolean;
#endif
typedef unsigned short     libnative_KChar;
typedef signed char        libnative_KByte;
typedef short              libnative_KShort;
typedef int                libnative_KInt;
typedef long long          libnative_KLong;
typedef unsigned char      libnative_KUByte;
typedef unsigned short     libnative_KUShort;
typedef unsigned int       libnative_KUInt;
typedef unsigned long long libnative_KULong;
typedef float              libnative_KFloat;
typedef double             libnative_KDouble;
typedef float __attribute__ ((__vector_size__ (16))) libnative_KVector128;
typedef void*              libnative_KNativePtr;
``` 

Kotlin 在生成的 `libnative_api.h` 文件中为所有声明添加 `libnative_` 前缀。完整的类型映射关系如下表所示。

| Kotlin 类型定义 | C 类型 |
|------------------------|-----------------------------------------------|
| `libnative_KBoolean`   | `bool` 或 `_Bool`                             |
| `libnative_KChar`      | `unsigned short`                              |
| `libnative_KByte`      | `signed char`                                 |
| `libnative_KShort`     | `short`                                       |
| `libnative_KInt`       | `int`                                         |
| `libnative_KLong`      | `long long`                                   |
| `libnative_KUByte`     | `unsigned char`                               |
| `libnative_KUShort`    | `unsigned short`                              |
| `libnative_KUInt`      | `unsigned int`                                |
| `libnative_KULong`     | `unsigned long long`                          |
| `libnative_KFloat`     | `float`                                       |
| `libnative_KDouble`    | `double`                                      |
| `libnative_KVector128` | `float __attribute__ ((__vector_size__ (16)))` |
| `libnative_KNativePtr` | `void*`                                       |

`libnative_api.h` 文件中的这些定义展示了 Kotlin 基本类型如何映射为 C 基本类型。Kotlin/Native 编译器会自动为每个库生成这些条目。反向映射请参阅[映射 C 基本数据类型](mapping-primitive-data-types-from-c.md)教程。

在自动生成的通用类型定义之后，可以看到本库专用的类型定义。

```c
struct libnative_KType;
typedef struct libnative_KType libnative_KType;

/// Automatically generated type definitions

typedef struct {
  libnative_KNativePtr pinned;
} libnative_kref_example_Object;
typedef struct {
  libnative_KNativePtr pinned;
} libnative_kref_example_Clazz;
```

在 C 中，`typedef struct { ... } TYPE_NAME` 语法声明一个结构体并为其指定类型别名。

> 有关这种写法的更多说明，请参阅[Stack Overflow 上的讨论](https://stackoverflow.com/questions/1675351/typedef-struct-vs-struct-definitions)。
>
{style="tip"}

可以看到，Kotlin 类型的映射都遵循相同的模式。`Object` 映射为 `libnative_kref_example_Object`，`Clazz` 映射为 `libnative_kref_example_Clazz`。每个结构体都只有一个存放指针的 `pinned` 字段。该字段的类型是 `libnative_KNativePtr`，在文件前面定义为 `void*`。

由于 C 不支持命名空间，Kotlin/Native 编译器会生成较长的名称，以免与现有原生项目中的其他符号发生冲突。

### 运行时辅助函数 {id="service-runtime-functions"}

`libnative_ExportedSymbols` 结构体定义了 Kotlin/Native 和你的库提供的全部函数。它大量使用嵌套的匿名结构体来模拟包结构。前缀 `libnative_` 来自库名。

头文件中的 `libnative_ExportedSymbols` 包含以下几个辅助函数。

```c
typedef struct {
  /* Service functions. */
  void (*DisposeStablePointer)(libnative_KNativePtr ptr);
  void (*DisposeString)(const char* string);
```

这些函数用于处理 Kotlin/Native 对象。调用 `DisposeStablePointer` 可以释放对 Kotlin 对象的引用，调用 `DisposeString` 可以释放在 C 中以 `char*` 表示的 Kotlin 字符串。

`libnative_api.h` 文件的下一部分是运行时函数的结构体声明。

```c
libnative_KBoolean (*IsInstance)(libnative_KNativePtr ref, const libnative_KType* type);
libnative_KBoolean (*IsInstance)(libnative_KNativePtr ref, const libnative_KType* type);
libnative_kref_kotlin_Byte (*createNullableByte)(libnative_KByte);
libnative_KByte (*getNonNullValueOfByte)(libnative_kref_kotlin_Byte);
libnative_kref_kotlin_Short (*createNullableShort)(libnative_KShort);
libnative_KShort (*getNonNullValueOfShort)(libnative_kref_kotlin_Short);
libnative_kref_kotlin_Int (*createNullableInt)(libnative_KInt);
libnative_KInt (*getNonNullValueOfInt)(libnative_kref_kotlin_Int);
libnative_kref_kotlin_Long (*createNullableLong)(libnative_KLong);
libnative_KLong (*getNonNullValueOfLong)(libnative_kref_kotlin_Long);
libnative_kref_kotlin_Float (*createNullableFloat)(libnative_KFloat);
libnative_KFloat (*getNonNullValueOfFloat)(libnative_kref_kotlin_Float);
libnative_kref_kotlin_Double (*createNullableDouble)(libnative_KDouble);
libnative_KDouble (*getNonNullValueOfDouble)(libnative_kref_kotlin_Double);
libnative_kref_kotlin_Char (*createNullableChar)(libnative_KChar);
libnative_KChar (*getNonNullValueOfChar)(libnative_kref_kotlin_Char);
libnative_kref_kotlin_Boolean (*createNullableBoolean)(libnative_KBoolean);
libnative_KBoolean (*getNonNullValueOfBoolean)(libnative_kref_kotlin_Boolean);
libnative_kref_kotlin_Unit (*createNullableUnit)(void);
libnative_kref_kotlin_UByte (*createNullableUByte)(libnative_KUByte);
libnative_KUByte (*getNonNullValueOfUByte)(libnative_kref_kotlin_UByte);
libnative_kref_kotlin_UShort (*createNullableUShort)(libnative_KUShort);
libnative_KUShort (*getNonNullValueOfUShort)(libnative_kref_kotlin_UShort);
libnative_kref_kotlin_UInt (*createNullableUInt)(libnative_KUInt);
libnative_KUInt (*getNonNullValueOfUInt)(libnative_kref_kotlin_UInt);
libnative_kref_kotlin_ULong (*createNullableULong)(libnative_KULong);
libnative_KULong (*getNonNullValueOfULong)(libnative_kref_kotlin_ULong);
```

使用 `IsInstance` 函数可以检查通过 `.pinned` 指针引用的 Kotlin 对象是否为某个类型的实例。生成的具体操作取决于实际用法。

> Kotlin/Native 有自己的垃圾回收器，但通过 C 访问 Kotlin 对象时，需要自行释放相应的引用。Kotlin/Native 还支持[与 Swift/Objective-C 互操作](native-objc-interop.md)，并且垃圾回收器已[与 Swift/Objective-C 的 ARC 集成](native-arc-integration.md)。
>
{style="tip"}

### 库中的函数 {id="your-library-functions"}

接下来查看本库专用的结构体声明。嵌套的 `kotlin.root.example` 字段模拟 Kotlin 代码中的包结构，而对象引用的类型名使用 `libnative_kref_example_` 前缀。

```c
typedef struct {
  /* User functions. */
  struct {
    struct {
      struct {
        struct {
          libnative_KType* (*_type)(void);
          libnative_kref_example_Object (*_instance)();
          const char* (*get_field)(libnative_kref_example_Object thiz);
        } Object;
        struct {
          libnative_KType* (*_type)(void);
          libnative_kref_example_Clazz (*Clazz)();
          libnative_KULong (*memberFunction)(libnative_kref_example_Clazz thiz, libnative_KInt p);
        } Clazz;
        const char* (*get_globalString)();
        void (*forFloats)(libnative_KFloat f, libnative_KDouble d);
        void (*forIntegers)(libnative_KByte b, libnative_KShort s, libnative_KUInt i, libnative_KLong l);
        const char* (*strings)(const char* str);
      } example;
    } root;
  } kotlin;
} libnative_ExportedSymbols;
```

这里使用了匿名结构体声明。`struct { ... } foo` 在外层结构体中声明了一个名为 `foo` 的字段，字段类型是一个没有名称的结构体。

C 也不支持面向对象语言中的对象，因此这里使用函数指针模拟对象的行为。函数指针的声明形式为 `RETURN_TYPE (* FIELD_NAME)(PARAMETERS)`。

`Clazz` 字段对应 Kotlin 的 `Clazz` 类，其实例由 `libnative_kref_example_Clazz` 表示。字段 `memberFunction` 指向一个返回 `libnative_KULong` 的函数。由于 C 没有隐式的对象接收者，调用时需要将 `thiz` 引用作为第一个实参显式传入。

`Clazz` 字段中还包含一个同名的构造函数指针。调用 `Clazz.Clazz()` 即可创建 `Clazz` 实例。

Kotlin 的 `object Object` 对应 `libnative_kref_example_Object` 类型。调用 `_instance` 函数可以获取该对象的唯一实例。

属性会转换为函数。getter 和 setter 函数分别使用 `get_` 和 `set_` 前缀。例如，Kotlin 中的只读属性 `globalString` 在 C 中转换为 `get_globalString` 函数。

全局函数 `forFloats`、`forIntegers` 和 `strings` 转换为 `example` 字段所对应的匿名结构体中的函数指针。

### 入口点 {id="entry-point"}

了解 API 的生成方式后，就可以从初始化 `libnative_ExportedSymbols` 结构体开始使用这个库。请看 `libnative_api.h` 的最后一部分。

```c
extern libnative_ExportedSymbols* libnative_symbols(void);
```

`libnative_symbols` 函数是原生代码访问 Kotlin/Native 库的入口点。函数名使用库名作为前缀。

> 可能需要为每个线程分别保存返回的 `libnative_ExportedSymbols*` 指针。
>
{style="note"}

## 在 C 中使用生成的头文件 {id="use-generated-headers-from-c"}

在 C 中使用生成的头文件很简单。请在库目录下创建 `main.c` 文件，并写入以下代码。

```c
#include "libnative_api.h"
#include "stdio.h"

int main(int argc, char** argv) {
  // Obtain reference for calling Kotlin/Native functions
  libnative_ExportedSymbols* lib = libnative_symbols();

  lib->kotlin.root.example.forIntegers(1, 2, 3, 4);
  lib->kotlin.root.example.forFloats(1.0f, 2.0);

  // Use C and Kotlin/Native strings
  const char* str = "Hello from Native!";
  const char* response = lib->kotlin.root.example.strings(str);
  printf("in: %s\nout:%s\n", str, response);
  lib->DisposeString(response);

  // Create Kotlin object instance
  libnative_kref_example_Clazz newInstance = lib->kotlin.root.example.Clazz.Clazz();
  long x = lib->kotlin.root.example.Clazz.memberFunction(newInstance, 42);
  lib->DisposeStablePointer(newInstance.pinned);

  printf("DemoClazz returned %ld\n", x);

  return 0;
}
```

## 编译并运行项目 {id="compile-and-run-the-project"}

### 在 macOS 上 {id="on-macos"}

要编译 C 代码并将其与动态库链接，请进入库目录并运行以下命令。

```bash
clang main.c libnative.dylib
```

编译器会生成名为 `a.out` 的可执行文件。运行它，即可通过 C 程序执行库中的 Kotlin 代码。

### 在 Linux 上 {id="on-linux"}

要编译 C 代码并将其与动态库链接，请进入库目录并运行以下命令。

```bash
gcc main.c libnative.so
```

编译器会生成名为 `a.out` 的可执行文件。运行它，即可通过 C 程序执行库中的 Kotlin 代码。在 Linux 上，需要将 `.` 加入 `LD_LIBRARY_PATH`，让应用从当前目录加载 `libnative.so` 库。

### 在 Windows 上 {id="on-windows"}

首先，需要安装支持 x86_64 目标的 Microsoft Visual C++ 编译器。

最简单的方法是在 Windows 计算机上安装 Microsoft Visual Studio。安装时选择 C++ 开发所需的组件，例如 **Desktop development with C++**。

在 Windows 上，既可以通过生成静态导入库来使用动态库，也可以通过 [LoadLibrary](https://learn.microsoft.com/en-gb/windows/win32/api/libloaderapi/nf-libloaderapi-loadlibrarya) 等 Win32 API 函数手动加载动态库。

下面采用第一种方式，为 `libnative.dll` 生成静态导入库。

1. 调用工具链中的 `lib.exe` 生成静态导入库 `libnative.lib`。这样就无需在代码中手动加载 DLL。

   ```bash
   lib /def:libnative.def /out:libnative.lib
   ```

2. 将 `main.c` 编译为可执行文件。在构建命令中包含刚才生成的 `libnative.lib`，然后执行命令。

   ```bash
   cl.exe main.c libnative.lib
   ```

   该命令会生成可直接运行的 `main.exe` 文件。

## 后续步骤 {id="what-s-next"}

* [深入了解与 Swift/Objective-C 的互操作](native-objc-interop.md)
* [查看将 Kotlin/Native 用作 Apple 框架的教程](apple-framework.md)
