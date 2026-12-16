<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>


[//]: # (title: 使用 IntelliJ IDEA 调试协程教程)

本教程演示如何创建 Kotlin 协程，并使用 IntelliJ IDEA 调试它们。

开始之前，请确保你已了解[协程](coroutines-guide.md)的基本概念。

## 创建协程 {id="create-coroutines"}

1. 在 IntelliJ IDEA 中打开一个 Kotlin 项目。如果还没有项目，请先[创建项目](jvm-get-started.md#create-a-project)。
2. 如果使用 Gradle，请在 `build.gradle(.kts)` 中添加以下依赖，以使用 `kotlinx.coroutines` 库。

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   dependencies {
       implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%")
   }
   ``` 

   </tab>
   <tab title="Groovy" group-key="groovy">
   
   ```groovy
   dependencies {
       implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesVersion%'
   }
   ```
   
   </tab>
   </tabs>

   如果使用其他构建系统，请参阅 [`kotlinx.coroutines` README](https://github.com/Kotlin/kotlinx.coroutines#using-in-your-projects) 中的说明。
   
3. 打开 `src/main/kotlin` 下的 `Main.kt` 文件。

    `src` 目录包含 Kotlin 源文件和资源。`Main.kt` 中的示例代码会打印 `Hello World!`。

4. 修改 `main()` 函数中的代码。

    * 用 [`runBlocking()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html) 代码块包裹协程代码。
    * 用 [`async()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html) 创建协程，分别执行 `a` 和 `b` 对应的异步计算。
    * 用 [`await()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-deferred/await.html) 等待计算结果。
    * 用 [`println()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/println.html) 打印计算状态和乘法结果。

    ```kotlin
    import kotlinx.coroutines.*
    
    fun main() = runBlocking<Unit> {
        val a = async {
            println("I'm computing part of the answer")
            6
        }
        val b = async {
            println("I'm computing another part of the answer")
            7
        }
        println("The answer is ${a.await() * b.await()}")
    }
    ```

5. 点击 **Build Project** 构建项目。

    ![构建应用](flow-build-project.png)

## 调试协程 {id="debug-coroutines"}

1. 在调用 `println()` 的各行设置断点。

    ![在输出语句处设置断点](coroutine-breakpoint.png)

2. 点击屏幕顶部运行配置旁的 **Debug**，以调试模式运行代码。

    ![启动调试](flow-debug-project.png)

    此时会打开 **Debug** 工具窗口。
    * **Frames** 标签页显示调用栈。
    * **Variables** 标签页显示当前上下文中的变量。
    * **Coroutines** 标签页显示正在运行或已经挂起的协程信息。这里共有三个协程，第一个处于 **RUNNING** 状态，另外两个处于 **CREATED** 状态。

    ![查看三个协程的初始状态](coroutine-debug-1.png)

3. 在 **Debug** 工具窗口中点击 **Resume Program**，继续执行程序。

    ![第二个协程开始执行](coroutine-debug-2.png)
    
    此时，**Coroutines** 标签页中的状态如下。
    * 第一个协程处于 **SUSPENDED** 状态，正在等待两个值就绪，以便将它们相乘。
    * 第二个协程正在计算 `a` 的值，处于 **RUNNING** 状态。
    * 第三个协程处于 **CREATED** 状态，尚未开始计算 `b` 的值。

4. 再次点击 **Debug** 工具窗口中的 **Resume Program**。

    ![第三个协程开始执行](coroutine-debug-3.png)

    此时，**Coroutines** 标签页中的状态如下。
    * 第一个协程仍处于 **SUSPENDED** 状态，正在等待两个值就绪，以便将它们相乘。
    * 第二个协程已经完成计算，从列表中消失。
    * 第三个协程正在计算 `b` 的值，处于 **RUNNING** 状态。

使用 IntelliJ IDEA 调试器可以进一步查看每个协程的详细信息，帮助调试代码。

### 被优化掉的变量 {id="optimized-out-variables"}

使用 `suspend` 函数时，调试器可能会在某些变量名旁显示 “was optimized out”。

![变量 a 已被优化掉](variable-optimised-out.png){width=480}

这表示编译器缩短了变量的生命周期，该变量此时已不存在。由于无法查看变量值，调试这类代码比较困难。可以使用编译器选项 `-Xdebug` 禁用这项优化。

> __切勿在生产环境中使用此选项__，因为 `-Xdebug` 可能[导致内存泄漏](https://youtrack.jetbrains.com/issue/KT-48678/Coroutine-debugger-disable-was-optimised-out-compiler-feature#focus=Comments-27-6015585.0-0)。
>
{style="warning"}