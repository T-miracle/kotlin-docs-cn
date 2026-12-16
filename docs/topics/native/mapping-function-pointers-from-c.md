[//]: # (title: 映射 C 函数指针)

> C 库导入功能处于 [Beta](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) 阶段。cinterop 工具根据 C 库生成的所有 Kotlin 声明都应带有 `@ExperimentalForeignApi` 注解。
>
> Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX）只有部分 API 需要选择加入。
>
{style="note"}

本教程介绍在 Kotlin 中可以访问哪些 C 函数指针，并探讨 Kotlin/Native 和[多平台](gradle-configure-project.md#targeting-multiple-platforms)Gradle 构建中与 C 互操作的进阶用法。

你将学习以下内容。

* [将 Kotlin 函数作为 C 函数指针传递](#pass-kotlin-function-as-a-c-function-pointer)
* [在 Kotlin 中使用 C 函数指针](#use-the-c-function-pointer-from-kotlin)

## 映射 C 函数指针类型 {id="mapping-function-pointer-types-from-c"}

为了理解 Kotlin 和 C 之间的映射关系，我们来声明两个函数。一个函数接受函数指针作为参数，另一个函数返回函数指针。

在[本系列教程的第一部分](mapping-primitive-data-types-from-c.md)中，你已经创建了 C 库和所需文件。现在，请更新 `interop.def` 文件中 `---` 分隔符之后的声明。

```c 

---

int myFun(int i) {
  return i+1;
}

typedef int  (*MyFun)(int);

void accept_fun(MyFun f) {
  f(42);
}

MyFun supply_fun() {
  return myFun;
}
``` 

`interop.def` 文件提供了编译、运行应用或在 IDE 中打开应用所需的全部信息。

## 查看为 C 库生成的 Kotlin API {id="inspect-generated-kotlin-apis-for-a-c-library"}

接下来，更新项目并查看 C 函数指针如何映射到 Kotlin/Native。

1. 将[上一篇教程](mapping-struct-union-types-from-c.md)中位于 `src/nativeMain/kotlin` 目录下的 `hello.kt` 文件更新为以下内容。

   ```kotlin
   import interop.*
   import kotlinx.cinterop.ExperimentalForeignApi
   
   @OptIn(ExperimentalForeignApi::class)
   fun main() {
       println("Hello Kotlin/Native!")
      
       accept_fun(/* fix me*/)
       val useMe = supply_fun()
   }
   ```

2. 使用 IntelliJ IDEA 的 [Go to Declaration](https://www.jetbrains.com/help/rider/Navigation_and_Search__Go_to_Declaration.html)命令（<shortcut>Cmd + B</shortcut>/<shortcut>Ctrl + B</shortcut>），跳转到为 C 函数生成的以下 API。

   ```kotlin
   fun myFun(i: kotlin.Int): kotlin.Int
   fun accept_fun(f: kotlinx.cinterop.CPointer<kotlinx.cinterop.CFunction<(kotlin.Int) -> kotlin.Int>>? /* from: interop.MyFun? */)
   fun supply_fun(): kotlinx.cinterop.CPointer<kotlinx.cinterop.CFunction<(kotlin.Int) -> kotlin.Int>>? /* from: interop.MyFun? */
   ```

可以看到，Kotlin 使用 `CPointer<CFunction<...>>` 表示 C 函数指针。`accept_fun()` 接受一个可空的函数指针作为参数，而 `supply_fun()` 返回一个函数指针。

`CFunction<(Int) -> Int>` 表示函数签名，`CPointer<CFunction<...>>?` 表示可空的函数指针。所有 `CPointer<CFunction<...>>` 类型都可以使用 [`.invoke()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlinx.cinterop/invoke.html) 运算符扩展函数，因此可以像调用普通 Kotlin 函数一样调用函数指针所指的函数。

## 将 Kotlin 函数作为 C 函数指针传递 {id="pass-kotlin-function-as-a-c-function-pointer"}

现在尝试在 Kotlin 代码中使用 C 函数。调用 `accept_fun()`，传入一个指向 Kotlin Lambda 表达式的 C 函数指针。

```kotlin
import interop.*
import kotlinx.cinterop.staticCFunction
import kotlinx.cinterop.ExperimentalForeignApi

@OptIn(ExperimentalForeignApi::class)
fun myFun() {
    accept_fun(staticCFunction<Int, Int> { it + 1 })
}
```

这里使用 Kotlin/Native 提供的辅助函数 `staticCFunction {}` 将 Kotlin Lambda 表达式包装为 C 函数指针。它只接受未绑定且不捕获外部变量的 Lambda 表达式。例如，Lambda 表达式可以引用全局可见的声明，但不能捕获所在函数的局部变量。

请确保函数不会抛出任何异常。从 `staticCFunction {}` 中抛出异常会导致不可预测的副作用。

## 在 Kotlin 中使用 C 函数指针 {id="use-the-c-function-pointer-from-kotlin"}

下一步，调用 `supply_fun()` 返回的 C 函数指针所指的函数。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.invoke

@OptIn(ExperimentalForeignApi::class)
fun myFun2() {
    val functionFromC = supply_fun() ?: error("No function is returned")

    functionFromC(42)
}
```

Kotlin 将返回的函数指针表示为可空的 `CPointer<CFunction<...>>?`。调用前需要显式检查它是否为 `null`，因此上面的代码使用了[Elvis 运算符](null-safety.md)。借助 cinterop 工具，可以像调用普通 Kotlin 函数一样使用 C 函数指针，例如 `functionFromC(42)`。

## 更新 Kotlin 代码 {id="update-kotlin-code"}

了解了这些定义后，试着在项目中使用它们。`hello.kt` 文件的内容可以如下所示。

```kotlin
import interop.*
import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.invoke
import kotlinx.cinterop.staticCFunction

@OptIn(ExperimentalForeignApi::class)
fun main() {
    println("Hello Kotlin/Native!")

    val cFunctionPointer = staticCFunction<Int, Int> { it + 1 }
    accept_fun(cFunctionPointer)

    val funFromC = supply_fun() ?: error("No function is returned")
    funFromC(42)
}
```

要验证程序能否正常运行，请[在 IDE 中](native-get-started.md#build-and-run-the-application)执行 Gradle 任务 `runDebugExecutable<YourTargetName>`，或者在终端中运行相应命令。本例使用以下命令。

```bash
./gradlew runDebugExecutableMacosArm64
```

## 下一步 {id="next-step"}

在本系列教程的下一部分，你将了解 Kotlin 和 C 之间如何映射字符串。

<list columns="2" id="tour-nav">
  <li>
    <a as="button" href="mapping-struct-union-types-from-c.md" mode="outline" icon="arrow-left" icon-position="left">上一步</a>
  </li>
  <li>
    <a as="button" href="mapping-strings-from-c.md" mode="classic" icon="arrow-right" icon-position="right">下一步</a>
  </li>
</list>

### 另请参阅 {id="see-also"}

有关更高级的用法，请参阅[与 C 互操作](native-c-interop.md)文档。
