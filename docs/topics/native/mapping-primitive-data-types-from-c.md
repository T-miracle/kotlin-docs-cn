[//]: # (title: 映射 C 基本数据类型)

> C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}

本教程介绍 C 与 Kotlin/Native 之间相互可见的数据类型，并探讨 Kotlin/Native 和[多平台](gradle-configure-project.md#targeting-multiple-platforms)Gradle 构建中与 C 互操作的进阶用法。

你将学习以下内容。

* [了解 C 语言中的数据类型](#types-in-c-language)
* [创建在导出声明中使用这些类型的 C 库](#create-a-c-library)
* [查看为 C 库生成的 Kotlin API](#inspect-generated-kotlin-apis-for-a-c-library)

可以直接在命令行中生成 Kotlin 库，也可以使用脚本文件（例如 `.sh` 或 `.bat`）来完成。但对包含数百个文件和库的大型项目而言，这种方法难以维护。使用构建系统可以简化这一过程。它可以下载并缓存 Kotlin/Native 编译器二进制文件、库及其传递依赖项，还可以运行编译器和测试。Kotlin/Native 支持使用 [Gradle](https://gradle.org) 构建系统，具体通过[Kotlin Multiplatform 插件](gradle-configure-project.md#targeting-multiple-platforms)实现。

## C 语言中的类型 {id="types-in-c-language"}

C 语言支持以下[数据类型](https://en.wikipedia.org/wiki/C_data_types)。

* 基本类型：`char`、`int`、`float` 和 `double`，以及修饰符 `signed`、`unsigned`、`short` 和 `long`。
* 结构体、联合体和数组。
* 指针。
* 函数指针。

还有一些更专门的类型。

* 布尔类型（自 [C99](https://en.wikipedia.org/wiki/C99) 起）。
* `size_t` 和 `ptrdiff_t`，以及 `ssize_t`。
* 固定位宽的整数类型，例如 `int32_t` 或 `uint64_t`（自 [C99](https://en.wikipedia.org/wiki/C99) 起）。

C 语言中还有以下类型限定符：`const`、`volatile`、`restrict` 和 `_Atomic`。

接下来，看看在 Kotlin 中可以访问哪些 C 数据类型。

## 创建 C 库 {id="create-a-c-library"}

本教程无需创建 `lib.c` 源文件。只有在需要单独编译并运行 C 库时才需要它。这里仅需准备运行[cinterop 工具](native-c-interop.md)所需的 `.h` 头文件。

cinterop 工具会为每组 `.h` 文件生成一个 Kotlin/Native 库（`.klib` 文件）。库中包含与头文件中的定义相对应的 Kotlin 声明，使 Kotlin/Native 能够调用 C 代码。

请按以下步骤创建 C 库。

1. 为项目创建一个空文件夹。
2. 在文件夹中创建 `lib.h` 文件，写入以下内容，以便查看 C 函数如何映射到 Kotlin。

   ```c
   #ifndef LIB2_H_INCLUDED
   #define LIB2_H_INCLUDED

   void ints(char c, short d, int e, long f);
   void uints(unsigned char c, unsigned short d, unsigned int e, unsigned long f);
   void doubles(float a, double b);
   
   #endif
   ```

   本例无需使用 `extern "C"` 块，因此文件中没有包含它。如果使用 C++ 和重载函数，则可能需要此代码块。详情请参阅[Stack Overflow 上的讨论](https://stackoverflow.com/questions/1041866/what-is-the-effect-of-extern-c-in-c)。

3. 创建[定义文件](native-definition-file.md) `lib.def`，并写入以下内容。

   ```c
   headers = lib.h
   ```

4. 有时，在 cinterop 工具生成的代码中加入宏或其他 C 定义很有用。这样，函数体也会被编译并完整包含在二进制文件中。借助这一功能，无需单独使用 C 编译器即可创建可运行的示例。

   为此，请新建 `interop.def` 文件，在 `---` 分隔符之后添加 `lib.h` 文件中声明的 C 函数的实现。

   ```c
   
   ---
    
   void ints(char c, short d, int e, long f) { }
   void uints(unsigned char c, unsigned short d, unsigned int e, unsigned long f) { }
   void doubles(float a, double b) { }
   ```

`interop.def` 文件提供了编译、运行应用或在 IDE 中打开应用所需的全部信息。

## 创建 Kotlin/Native 项目 {id="create-a-kotlinnative-project"}

> 有关详细的入门步骤，以及如何创建 Kotlin/Native 项目并在 IntelliJ IDEA 中打开它，请参阅[Kotlin/Native 入门](native-get-started.md#using-gradle)教程。
>
{style="tip"}

按以下步骤创建项目文件。

1. 在项目文件夹中创建 Gradle 构建文件 `build.gradle(.kts)`，并写入以下内容。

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
        // mingwX64()   // Windows on x86_64 platforms

        targets.withType<KotlinNativeTarget>().configureEach {
            val main by compilations.getting
            val interop by main.cinterops.creating

            binaries {
                executable()
            }
        }
    }

    tasks.wrapper {
        gradleVersion = "%gradleVersion%"
        distributionType = Wrapper.DistributionType.BIN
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
            compilations.main.cinterops {
                interop
            }

            binaries {
                executable()
            }
        }
    }

    wrapper {
        gradleVersion = '%gradleVersion%'
        distributionType = 'BIN'
    }
    ```

    </tab>
    </tabs>

   该项目文件将 C 互操作配置为额外的构建步骤。有关其他配置方式，请参阅[多平台 Gradle DSL 参考](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html)。

2. 将 `interop.def`、`lib.h` 和 `lib.def` 文件移到 `src/nativeInterop/cinterop` 目录。
3. 创建 `src/nativeMain/kotlin` 目录。按照 Gradle 推荐的“约定优于配置”原则，所有源码文件都应放在此目录中。

   默认情况下，所有来自 C 的符号都会导入 `interop` 包。

4. 在 `src/nativeMain/kotlin` 中创建占位文件 `hello.kt`，并写入以下内容。

    ```kotlin
    import interop.*
    import kotlinx.cinterop.ExperimentalForeignApi

    @OptIn(ExperimentalForeignApi::class)
    fun main() {
        println("Hello Kotlin/Native!")

        ints(/* fix me*/)
        uints(/* fix me*/)
        doubles(/* fix me*/)
    }
    ```

稍后了解 C 基本类型声明在 Kotlin 中的表示方式后，再补全这段代码。

## 查看为 C 库生成的 Kotlin API {id="inspect-generated-kotlin-apis-for-a-c-library"}

接下来，看看 C 基本类型如何映射到 Kotlin/Native，并相应地更新示例项目。

使用 IntelliJ IDEA 的 [Go to Declaration](https://www.jetbrains.com/help/rider/Navigation_and_Search__Go_to_Declaration.html)命令（<shortcut>Cmd + B</shortcut>/<shortcut>Ctrl + B</shortcut>），跳转到为 C 函数生成的以下 API。

```kotlin
fun ints(c: kotlin.Byte, d: kotlin.Short, e: kotlin.Int, f: kotlin.Long)
fun uints(c: kotlin.UByte, d: kotlin.UShort, e: kotlin.UInt, f: kotlin.ULong)
fun doubles(a: kotlin.Float, b: kotlin.Double)
```

大多数 C 类型都可以直接映射。需要特别注意的是，`char` 通常是 8 位有符号值，因此映射为 `kotlin.Byte`。

| C                  | Kotlin        |
|--------------------|---------------|
| char               | kotlin.Byte   |
| unsigned char      | kotlin.UByte  |
| short              | kotlin.Short  |
| unsigned short     | kotlin.UShort |
| int                | kotlin.Int    |
| unsigned int       | kotlin.UInt   |
| long long          | kotlin.Long   |
| unsigned long long | kotlin.ULong  |
| float              | kotlin.Float  |
| double             | kotlin.Double |

## 更新 Kotlin 代码 {id="update-kotlin-code"}

了解了 C 定义后，就可以更新 Kotlin 代码了。最终的 `hello.kt` 文件内容可以如下所示。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi

@OptIn(ExperimentalForeignApi::class)
fun main() {
    println("Hello Kotlin/Native!")

    ints(1, 2, 3, 4)
    uints(5u, 6u, 7u, 8u)
    doubles(9.0f, 10.0)
}
```

要验证程序能否正常运行，请[在 IDE 中](native-get-started.md#build-and-run-the-application)执行 Gradle 任务 `runDebugExecutable<YourTargetName>`，或者在终端中运行相应命令。本例使用以下命令。

```bash
./gradlew runDebugExecutableMacosArm64
```

## 下一步 {id="next-step"}

在本系列教程的下一部分，你将了解 Kotlin 和 C 之间如何映射结构体和联合体类型。

<list id="tour-nav">
  <li>
    <a as="button" href="mapping-struct-union-types-from-c.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>

### 另请参阅 {id="see-also"}

有关更高级的用法，请参阅[与 C 互操作](native-c-interop.md)文档。
