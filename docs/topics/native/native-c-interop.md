[//]: # (title: 与 C 互操作)

> C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}

本文介绍 Kotlin 与 C 互操作的基本概念。Kotlin/Native 自带 cinterop 工具，能快速生成与外部 C 库交互所需的全部内容。

该工具分析 C 头文件，将 C 类型、函数和字符串直接映射到 Kotlin。将生成的存根导入 IDE 后，就能使用代码补全和导航功能。

> Kotlin 也支持与 Objective-C 互操作。导入 Objective-C 库时同样使用 cinterop 工具。详情请参阅[与 Swift/Objective-C 互操作](native-objc-interop.md)。
>
{style="tip"}

## 配置项目 {id="setting-up-your-project"}

要在项目中使用 C 库，通常需要以下步骤。

1. 创建并配置[定义文件](native-definition-file.md)，说明 cinterop 工具应将哪些内容包含在 Kotlin [绑定](#bindings)中。
2. 配置 Gradle 构建文件，将 cinterop 加入构建流程。
3. 编译并运行项目，生成最终的可执行文件。

> 要动手实践，请完成[使用 C 互操作创建应用](native-app-with-c-and-libcurl.md)教程。
>
{style="note"}

很多情况下，无需为 C 库单独配置互操作。可以直接使用目标平台提供的标准化绑定，即[平台库](native-platform-libs.md)中的 API。例如，可以通过平台库使用 Linux 和 macOS 上的 POSIX、Windows 上的 Win32，以及 macOS 和 iOS 上的 Apple 框架。

## 绑定 {id="bindings"}

### 基本互操作类型 {id="basic-interop-types"}

所有受支持的 C 类型在 Kotlin 中都有对应的表示形式。

* 有符号整数、无符号整数和浮点类型会映射为 Kotlin 中位宽相同的对应类型。
* 指针和数组映射为 `CPointer<T>?`。
* 枚举可以映射为 Kotlin 枚举或整数值，具体取决于启发式规则和[定义文件设置](native-definition-file.md#configure-enums-generation)。
* 结构体和联合体映射为可以通过点号访问字段的类型，例如 `someStructInstance.field1`。
* `typedef` 用 `typealias` 表示。

此外，每种 C 类型都有一个对应的 Kotlin 类型来表示该类型的左值（lvalue）。左值对应内存中具有具体位置的值，有别于简单、不可变的独立值。C++ 中的引用是一个类似的概念。对于结构体（以及指向结构体类型的 `typedef`），左值是主要的表示形式，名称与结构体本身相同。对于 Kotlin 枚举，左值类型名为 `${type}.Var`。对于 `CPointer<T>`，左值类型为 `CPointerVar<T>`。其他大多数类型的左值类型名为 `${type}Var`。

如果某个类型同时具有两种表示形式，就可以通过左值类型的可变属性 `.value` 读写实际的值。

#### 指针类型 {id="pointer-types"}

`CPointer<T>` 的类型实参 `T` 必须是上述左值类型之一。例如，C 类型 `struct S*` 映射为 `CPointer<S>`，`int8_t*` 映射为 `CPointer<int8_tVar>`，`char**` 映射为 `CPointer<CPointerVar<ByteVar>>`。

C 空指针用 Kotlin 的 `null` 表示。指针类型 `CPointer<T>` 不可空，而 `CPointer<T>?` 可空。对于可空指针，可以使用 Kotlin 中所有处理 `null` 的操作，例如 `?:`、`?.` 和 `!!`。

```kotlin
val path = getenv("PATH")?.toKString() ?: ""
```

由于数组也映射为 `CPointer<T>`，因此可以使用 `[]` 运算符按索引访问元素。

```kotlin
import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
fun shift(ptr: CPointer<ByteVar>, length: Int) {
    for (index in 0 .. length - 2) {
        ptr[index] = ptr[index + 1]
    }
}
```

`CPointer<T>` 的 `.pointed` 属性返回指针所指向的 `T` 类型左值。反向操作使用 `.ptr`，它返回指向该左值的指针。

`void*` 映射为 `COpaquePointer`。这是一个特殊的指针类型，是其他所有指针类型的超类型。因此，如果 C 函数接受 `void*`，相应的 Kotlin 绑定就可以接受任意 `CPointer`。

可以使用 `.reinterpret<T>` 转换指针类型（包括 `COpaquePointer`）。例如：

```kotlin
import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
val intPtr = bytePtr.reinterpret<IntVar>()
```

也可以这样写：

```kotlin
import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
val intPtr: CPointer<IntVar> = bytePtr.reinterpret()
```

与 C 中的指针类型转换一样，`.reinterpret` 转换并不安全，可能在应用中引发难以察觉的内存问题。

此外，还可以使用扩展函数 `.toLong()` 和 `.toCPointer<T>()` 在 `CPointer<T>?` 与 `Long` 之间进行不安全的转换。

```kotlin
val longValue = ptr.toLong()
val originalPtr = longValue.toCPointer<T>()
```

> 如果可以从上下文推断出结果类型，就可以省略类型实参。
> 
{style="tip"}

### 分配内存 {id="memory-allocation"}

可以通过 `NativePlacement` 接口分配原生内存。例如：

```kotlin
@file:OptIn(ExperimentalForeignApi::class)
import kotlinx.cinterop.*

val placement: NativePlacement = // See below for placement examples
val byteVar = placement.alloc<ByteVar>()
val bytePtr = placement.allocArray<ByteVar>(5)
```

最直接的方式是使用 `nativeHeap` 对象。它相当于使用 `malloc` 分配原生内存，还提供 `.free()` 操作来释放已分配的内存。

```kotlin
@file:OptIn(ExperimentalForeignApi::class)
import kotlinx.cinterop.*

fun main() {
    val size: Long = 0
    val buffer = nativeHeap.allocArray<ByteVar>(size)
    nativeHeap.free(buffer)
}
```

使用 `nativeHeap` 时必须手动释放内存。但很多时候，我们希望分配的内存在离开词法作用域后就自动释放。

这时可以使用 `memScoped {}`。在花括号内，临时的内存分配区域作为隐式接收者，因此可以直接调用 `alloc` 和 `allocArray` 来分配原生内存。离开作用域后，已分配的内存会自动释放。

例如，如果某个 C 函数通过指针参数返回值，可以这样调用它：

```kotlin
@file:OptIn(ExperimentalForeignApi::class)
import kotlinx.cinterop.*
import platform.posix.*

val fileSize = memScoped {
    val statBuf = alloc<stat>()
    val error = stat("/", statBuf.ptr)
    statBuf.st_size
}
```

### 向绑定传递指针 {id="pass-pointers-to-bindings"}

C 指针通常映射为 `CPointer<T>`，而 C 函数的指针类型形参则映射为 `CValuesRef<T>`。传入 `CPointer<T>` 时，指针会原样传给 C 函数。也可以传入一系列值，此时采用“按值传递”的方式，即 C 函数收到一个指向这组值的临时副本的指针，该指针仅在函数返回前有效。

将指针参数表示为 `CValuesRef<T>`，是为了在无需显式分配原生内存的情况下支持 C 数组字面量。可以通过以下方法构造独立、不可变的 C 值序列。

* `${type}Array.toCValues()`，其中 `type` 是 Kotlin 基本类型。
* `Array<CPointer<T>?>.toCValues()`, `List<CPointer<T>?>.toCValues()`
* `cValuesOf(vararg elements: ${type})`，其中 `type` 是基本类型或指针类型。

例如：

```c
// C:
void foo(int* elements, int count);
...
int elements[] = {1, 2, 3};
foo(elements, 3);
```

```kotlin
// Kotlin:

foo(cValuesOf(1, 2, 3), 3)
```

### 字符串 {id="strings"}

与其他指针不同，`const char*` 类型的形参在 Kotlin 中用 `String` 表示。因此，可以向需要 C 字符串的绑定传入任意 Kotlin 字符串。

也可以使用以下 API 手动转换 Kotlin 字符串和 C 字符串。

* `fun CPointer<ByteVar>.toKString(): String`
* `val String.cstr: CValuesRef<ByteVar>`

要获取指针，需要在原生内存中为 `.cstr` 分配空间。例如：

```kotlin
val cString = kotlinString.cstr.getPointer(nativeHeap)
```

以上方式都假定 C 字符串使用 UTF-8 编码。

要跳过自动转换，确保绑定使用原始指针，请在 `.def` 文件中添加[`noStringConversion` 属性](native-definition-file.md#set-up-string-conversion)。

```c
noStringConversion = LoadCursorA LoadCursorW
```

这样就可以将任意 `CPointer<ByteVar>` 类型的值作为 `const char*` 类型的实参传入。如果需要传递 Kotlin 字符串，可以使用以下写法。

```kotlin
import kotlinx.cinterop.*

@OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)
memScoped {
    LoadCursorA(null, "cursor.bmp".cstr.ptr)  // for ASCII or UTF-8 version
    LoadCursorW(null, "cursor.bmp".wcstr.ptr) // for UTF-16 version
}
```

### 作用域内的局部指针 {id="scope-local-pointers"}

在 `memScoped {}` 中，可以通过 `CValues<T>.ptr` 扩展属性获取指向 `CValues<T>` 实例的 C 表示的指针，该指针在当前作用域内保持稳定。这样便能调用要求 C 指针的生命周期与特定 `MemScope` 绑定的 API。例如：

```kotlin
import kotlinx.cinterop.*

@OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)
memScoped {
    items = arrayOfNulls<CPointer<ITEM>?>(6)
    arrayOf("one", "two").forEachIndexed { index, value -> items[index] = value.cstr.ptr }
    menu = new_menu("Menu".cstr.ptr, items.toCValues().ptr)
    // ...
}
```

本例中，传给 C API `new_menu()` 的所有值的生命周期都与所在的最内层内存作用域一致。控制流一旦离开 `memScoped` 作用域，C 指针就会失效。

### 按值传递和接收结构体 {id="pass-and-receive-structs-by-value"}

当 C 函数按值接收或返回结构体或联合体 `T` 时，相应的形参类型或返回类型用 `CValue<T>` 表示。

`CValue<T>` 是不透明类型，无法通过相应的 Kotlin 属性直接访问结构体字段。如果 API 仅将结构体用作不透明句柄，这并不影响使用。如果需要访问字段，可以使用以下转换方法。

* [`fun T.readValue(): CValue<T>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/read-value.html) 将左值 `T` 转换为 `CValue<T>`。因此，要构造 `CValue<T>`，可以先为 `T` 分配内存并填充字段，再将其转换为 `CValue<T>`。
* [`CValue<T>.useContents(block: T.() -> R): R`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/use-contents.html) 将 `CValue<T>` 临时存入内存，再以存入的值 `T` 为接收者执行传入的 Lambda 表达式。例如，可以使用以下代码读取单个字段。

  ```kotlin
  val fieldValue = structValue.useContents { field }
  ```
  
* [`fun cValue(initialize: T.() -> Unit): CValue<T>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/c-value.html) 在内存中为 `T` 分配空间，使用传入的 `initialize` 函数初始化它，再将结果转换为 `CValue<T>`。
* [`fun CValue<T>.copy(modify: T.() -> Unit): CValue<T>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/copy.html) 创建现有 `CValue<T>` 的修改版副本。它将原始值放入内存，使用 `modify()` 函数修改该值，再将结果转换为新的 `CValue<T>`。
* [`fun CValues<T>.placeTo(scope: AutofreeScope): CPointer<T>`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/place-to.html) 将 `CValues<T>` 放入 `AutofreeScope`，返回指向所分配内存的指针。释放 `AutofreeScope` 时，这些内存会自动释放。

### 回调 {id="callbacks"}

使用 `staticCFunction(::kotlinFunction)` 可以将 Kotlin 函数转换为 C 函数指针。也可以传入 Lambda 表达式来代替函数引用。无论使用函数还是 Lambda 表达式，都不能捕获任何外部值。

#### 向回调传递用户数据 {id="pass-user-data-to-callbacks"}

C API 通常允许向回调传递用户数据。用户在配置回调时提供这些数据，例如以 `void*` 的形式传给某个 C 函数或写入结构体。不过，Kotlin 对象的引用无法直接传给 C。要让引用安全地从 Kotlin 经由 C 再传回 Kotlin，需要在配置回调前用 `StableRef` 类包装引用，再在回调中解包。

可以这样包装引用：

```kotlin
import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
val stableRef = StableRef.create(kotlinReference)
val voidPtr = stableRef.asCPointer()
```

这里，`voidPtr` 的类型是 `COpaquePointer`，可以将它传给 C 函数。

可以这样解包引用：

```kotlin
@OptIn(ExperimentalForeignApi::class)
val stableRef = voidPtr.asStableRef<KotlinClass>()
val kotlinReference = stableRef.get()
```

这里的 `kotlinReference` 是最初被包装的引用。

使用完毕后，必须手动调用 `.dispose()` 方法释放创建的 `StableRef`，以免发生内存泄漏。

```kotlin
stableRef.dispose()
```

释放后，引用就会失效，不能再对 `voidPtr` 解包。

### 宏 {id="macros"}

可以展开为常量的 C 宏都会表示为 Kotlin 属性。

对于无参宏，只要编译器能够推断出类型，就可以使用。例如：

```c
int foo(int);
#define FOO foo(42)
```

此时可以在 Kotlin 中使用 `FOO`。

对于其他宏，可以手动用受支持的声明包装它们，再公开给 Kotlin。例如，可以向库中[添加自定义声明](native-definition-file.md#add-custom-declarations)，将函数式宏 `FOO` 公开为函数 `foo()`。

```c
headers = library/base.h

---

static inline int foo(int arg) {
    return FOO(arg);
}
```

### 可移植性 {id="portability"}

C 库中一些函数形参或结构体字段的类型取决于平台，例如 `long` 和 `size_t`。Kotlin 本身既不支持隐式整数转换，也不支持 C 风格的整数强制转换（例如 `(size_t) intValue`）。为方便在这些情况下编写可移植代码，Kotlin 提供了 `convert` 方法。

```kotlin
fun ${type1}.convert<${type2}>(): ${type2}
```

这里，`type1` 和 `type2` 都必须是整数类型，可以有符号，也可以无符号。

根据 `type` 的不同，`.convert<${type}>` 的语义与以下某个方法相同：`.toByte`、`.toShort`、`.toInt`、`.toLong`、`.toUByte`、`.toUShort`、`.toUInt` 或 `.toULong`。

以下是使用 `convert` 的示例。

```kotlin
import kotlinx.cinterop.*
import platform.posix.*

@OptIn(ExperimentalForeignApi::class)
fun zeroMemory(buffer: COpaquePointer, size: Int) {
    memset(buffer, 0, size.convert<size_t>())
}
```

在某些情况下，编译器可以自动推断类型实参，因此可将其省略。

### 固定对象 {id="object-pinning"}

可以固定 Kotlin 对象，让它在解除固定前始终保持相同的内存地址。这样就可以将指向对象内部数据的指针传给 C 函数。

有两种常用方式。

* 使用 [`.usePinned()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/use-pinned.html) 扩展函数。它会先固定对象，再执行代码块。无论代码块正常结束还是抛出异常，都会解除固定。

  ```kotlin
  import kotlinx.cinterop.*
  import platform.posix.*

  @OptIn(ExperimentalForeignApi::class)
  fun readData(fd: Int) {
      val buffer = ByteArray(1024)
      buffer.usePinned { pinned ->
          while (true) {
              val length = recv(fd, pinned.addressOf(0), buffer.size.convert(), 0).toInt()
              if (length <= 0) {
                  break
              }
              // Now `buffer` has raw data obtained from the `recv()` call.
          }
      }
  }
  ```

  这里的 `pinned` 是一个特殊的 `Pinned<T>` 类型的对象。该类型提供了一些实用的扩展函数，例如 [`.addressOf()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/address-of.html)，可用于获取已固定数组中元素的地址。

* 使用 [`.refTo()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/ref-to.html) 扩展函数。它的底层机制与前一种方式类似，在某些场景下可以减少样板代码。

  ```kotlin
  import kotlinx.cinterop.*
  import platform.posix.*
    
  @OptIn(ExperimentalForeignApi::class)
  fun readData(fd: Int) { 
      val buffer = ByteArray(1024)
      while (true) {
          val length = recv(fd, buffer.refTo(0), buffer.size.convert(), 0).toInt()

          if (length <= 0) {
              break
          }
          // Now `buffer` has raw data obtained from the `recv()` call.
      }
  }
  ```

  这里，`buffer.refTo(0)` 返回的值类型为 `CValuesRef`。它会在进入 `recv()` 函数前固定数组，将下标为 0 的元素的地址传给函数，并在退出函数后解除固定。

### 前向声明 {id="forward-declarations"}

使用 `cnames` 包可以导入前向声明。例如，某个 C 库的包名为 `library.package`，其中包含 `cstructName` 的前向声明。要导入它，请使用专门的前向声明包，即 `import cnames.structs.cstructName`。

假设有两个 cinterop 库，其中一个包含某个结构体的前向声明，另一个在不同的包中提供该结构体的实际定义。

```C
// First C library
#include <stdio.h>

struct ForwardDeclaredStruct;

void consumeStruct(struct ForwardDeclaredStruct* s) {
    printf("Struct consumed\n");
}
```

```C
// Second C library
// Header:
#include <stdlib.h>

struct ForwardDeclaredStruct {
    int data;
};

// Implementation:
struct ForwardDeclaredStruct* produceStruct() {
    struct ForwardDeclaredStruct* s = malloc(sizeof(struct ForwardDeclaredStruct));
    s->data = 42;
    return s;
}
```

要在两个库之间传递对象，请在 Kotlin 代码中使用 `as` 进行显式类型转换。

```kotlin
// Kotlin code:
fun test() {
    consumeStruct(produceStruct() as CPointer<cnames.structs.ForwardDeclaredStruct>)
}
```

## 后续步骤 {id="what-s-next"}

完成以下教程，了解 Kotlin 和 C 之间如何映射类型、函数和字符串。

<p><img src="icon-1.svg" width="20" alt="第一步"/> <a href="mapping-primitive-data-types-from-c.md">映射 C 基本数据类型</a><br/>
   <img src="icon-2.svg" width="20" alt="第二步"/> <a href="mapping-struct-union-types-from-c.md">映射 C 结构体和联合体类型</a><br/>
   <img src="icon-3.svg" width="20" alt="第三步"/> <a href="mapping-function-pointers-from-c.md">映射 C 函数指针</a><br/>
   <img src="icon-4.svg" width="20" alt="第四步"/> <a href="mapping-strings-from-c.md">映射 C 字符串</a><br/>
</p>

<a href="mapping-primitive-data-types-from-c.md" as="button" mode="classic" icon="arrow-right" icon-position="right">开始</a>
