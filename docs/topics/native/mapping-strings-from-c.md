[//]: # (title: 映射 C 字符串)

> C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}
 
在本系列教程的最后一部分，我们来看看如何在 Kotlin/Native 中处理 C 字符串。

你将学习以下内容。

* [将 Kotlin 字符串传给 C](#pass-kotlin-strings-to-c)
* [在 Kotlin 中读取 C 字符串](#read-c-strings-in-kotlin)
* [在 Kotlin 中接收 C 字符串的字节并转换为字符串](#receive-c-string-bytes-from-kotlin)

## 处理 C 字符串 {id="working-with-c-strings"}

C 没有专门的字符串类型。在具体场景中，可以通过函数签名或文档判断 `char *` 是否指向 C 字符串。

C 字符串以空字符结尾，即在字节序列末尾添加一个值为零的字符 `\0`，标记字符串结束。通常使用[UTF-8 编码的字符串](https://en.wikipedia.org/wiki/UTF-8)。UTF-8 是一种变长字符编码，向后兼容 [ASCII](https://en.wikipedia.org/wiki/ASCII)。Kotlin/Native 默认使用 UTF-8 编码。

要了解 Kotlin 和 C 之间如何映射字符串，首先需要准备库的头文件。在[本系列教程的第一部分](mapping-primitive-data-types-from-c.md)中，你已经创建了 C 库和所需文件。接下来，请按以下步骤操作。

1. 更新 `lib.h` 文件，添加以下处理 C 字符串的函数声明。

   ```c
   #ifndef LIB2_H_INCLUDED
   #define LIB2_H_INCLUDED
   
   void pass_string(char* str);
   char* return_string();
   int copy_string(char* str, int size);
   
   #endif
   ```

   本例展示了 C 语言中传递和接收字符串的常见方式。请谨慎处理 `return_string()` 的返回值，确保使用正确的 `free()` 函数释放返回的 `char*` 指向的内存。

2. 更新 `interop.def` 文件中 `---` 分隔符之后的声明。

   ```c
   ---
   
   void pass_string(char* str) {
   }
   
   char* return_string() {
     return "C string";
   }
   
   int copy_string(char* str, int size) {
       *str++ = 'C';
       *str++ = ' ';
       *str++ = 'K';
       *str++ = '/';
       *str++ = 'N';
       *str++ = 0;
       return 0;
   }
   ```

`interop.def` 文件提供了编译、运行应用或在 IDE 中打开应用所需的全部信息。

## 查看为 C 库生成的 Kotlin API {id="inspect-generated-kotlin-apis-for-a-c-library"}

接下来，看看 C 字符串声明如何映射到 Kotlin/Native。

1. 将[上一篇教程](mapping-function-pointers-from-c.md)中位于 `src/nativeMain/kotlin` 目录下的 `hello.kt` 文件更新为以下内容。

   ```kotlin
   import interop.*
   import kotlinx.cinterop.ExperimentalForeignApi
  
   @OptIn(ExperimentalForeignApi::class)
   fun main() {
       println("Hello Kotlin/Native!")

       pass_string(/*fix me*/)
       val useMe = return_string()
       val useMe2 = copy_string(/*fix me*/)
   }
   ```

2. 使用 IntelliJ IDEA 的 [Go to Declaration](https://www.jetbrains.com/help/rider/Navigation_and_Search__Go_to_Declaration.html)命令（<shortcut>Cmd + B</shortcut>/<shortcut>Ctrl + B</shortcut>），跳转到为 C 函数生成的以下 API。

   ```kotlin
   fun pass_string(str: kotlinx.cinterop.CValuesRef<kotlinx.cinterop.ByteVarOf<kotlin.Byte> /* from: kotlinx.cinterop.ByteVar */>?)
   fun return_string(): kotlinx.cinterop.CPointer<kotlinx.cinterop.ByteVarOf<kotlin.Byte> /* from: kotlinx.cinterop.ByteVar */>?
   fun copy_string(str: kotlinx.cinterop.CValuesRef<kotlinx.cinterop.ByteVarOf<kotlin.Byte> /* from: kotlinx.cinterop.ByteVar */>?, size: kotlin.Int): kotlin.Int
   ```

这些声明的映射关系很直观。C 语言的 `char *` 指针用作形参时，在 Kotlin 中映射为 `CValuesRef<ByteVarOf<Byte>>?`，用作返回类型时则映射为 `CPointer<ByteVarOf<Byte>>?`。由于 `char` 通常是 8 位有符号值，Kotlin 用 `kotlin.Byte` 表示它。

在生成的 Kotlin 声明中，`str` 的类型是可空的 `CValuesRef<ByteVarOf<Byte>>?`，因此可以传入 `null` 作为实参。

## 将 Kotlin 字符串传给 C {id="pass-kotlin-strings-to-c"}

试着在 Kotlin 中使用这些 API。首先调用 `pass_string()` 函数。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.cstr

@OptIn(ExperimentalForeignApi::class)
fun passStringToC() {
    val str = "This is a Kotlin string"
    pass_string(str.cstr)
}
```

借助 `String.cstr` [扩展属性](extensions.md#扩展属性)，可以轻松地将 Kotlin 字符串传给 C。如果需要处理 UTF-16 字符，还可以使用 `String.wcstr` 属性。

## 在 Kotlin 中读取 C 字符串 {id="read-c-strings-in-kotlin"}

接下来，将 `return_string()` 函数返回的 `char *` 指向的字符串转换为 Kotlin 字符串。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.toKString

@OptIn(ExperimentalForeignApi::class)
fun passStringToC() {
    val stringFromC = return_string()?.toKString()

    println("Returned from C: $stringFromC")
}
```

这里，[`.toKString()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/to-k-string.html) 扩展函数将 `return_string()` 函数返回的 C 字符串转换为 Kotlin 字符串。

Kotlin 提供了多个扩展函数，可以根据编码选择相应的函数，将 C 语言中 `char *` 指向的字符串转换为 Kotlin 字符串。

```kotlin
fun CPointer<ByteVarOf<Byte>>.toKString(): String // Standard function for UTF-8 strings
fun CPointer<ByteVarOf<Byte>>.toKStringFromUtf8(): String // Explicitly converts UTF-8 strings
fun CPointer<ShortVarOf<Short>>.toKStringFromUtf16(): String // Converts UTF-16 encoded strings
fun CPointer<IntVarOf<Int>>.toKStringFromUtf32(): String // Converts UTF-32 encoded strings
```

## 在 Kotlin 中接收 C 字符串的字节 {id="receive-c-string-bytes-from-kotlin"}

这次，使用 C 函数 `copy_string()` 将 C 字符串写入指定的缓冲区。该函数接受两个实参，分别是指向写入位置的指针和允许使用的缓冲区大小。

该函数还应返回一个值，指示操作是否成功。假设返回 `0` 表示操作成功，提供的缓冲区足够大。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.addressOf
import kotlinx.cinterop.usePinned

@OptIn(ExperimentalForeignApi::class)
fun sendString() {
    val buf = ByteArray(255)
    buf.usePinned { pinned ->
        if (copy_string(pinned.addressOf(0), buf.size - 1) != 0) {
            throw Error("Failed to read string from C")
        }
    }

    val copiedStringFromC = buf.decodeToString()
    println("Message from C: $copiedStringFromC")
}
```

这里先向 C 函数传入原生指针。[`.usePinned()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/use-pinned.html) 扩展函数会暂时固定字节数组的内存地址，以便 C 函数向数组中写入数据。另一个扩展函数 `ByteArray.decodeToString()` 按 UTF-8 编码将字节数组解码为 Kotlin 字符串。

## 更新 Kotlin 代码 {id="update-kotlin-code"}

了解如何在 Kotlin 代码中使用 C 声明后，试着在项目中使用它们。最终的 `hello.kt` 文件内容可以如下所示。
 
```kotlin
import interop.*
import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
fun main() {
    println("Hello Kotlin/Native!")

    val str = "This is a Kotlin string"
    pass_string(str.cstr)

    val useMe = return_string()?.toKString() ?: error("null pointer returned")
    println(useMe)

    val copyFromC = ByteArray(255).usePinned { pinned ->
        val useMe2 = copy_string(pinned.addressOf(0), pinned.get().size - 1)
        if (useMe2 != 0) throw Error("Failed to read a string from C")
        pinned.get().decodeToString()
    }

    println(copyFromC)
}
```

要验证程序能否正常运行，请[在 IDE 中](native-get-started.md#build-and-run-the-application)执行 Gradle 任务 `runDebugExecutable<YourTargetName>`，或者在终端中运行相应命令。本例使用以下命令。

```bash
./gradlew runDebugExecutableMacosArm64
```

<list id="tour-nav">
  <li>
    <a as="button" href="mapping-function-pointers-from-c.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
</list>

## 后续步骤 {id="what-s-next"}

有关更高级的用法，请参阅[与 C 互操作](native-c-interop.md)文档。
