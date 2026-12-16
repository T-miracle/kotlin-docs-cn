<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>


[//]: # (title: 使用 IntelliJ IDEA 调试 Kotlin Flow 教程)

本教程演示如何创建 Kotlin 流并使用 IntelliJ IDEA 调试它。

开始之前，请确保你已了解[协程](coroutines-basics.md)和[流](coroutines-flow.md)的基本概念。

## 创建 Kotlin 流 {id="create-a-kotlin-flow"}

创建一个发射器和收集器都比较慢的 Kotlin [流](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/flow.html)。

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

4. 创建 `simple()` 函数，返回一个依次发射三个数字的流。

    * 用 [`delay()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/delay.html) 模拟耗时计算。它会将协程挂起 100 毫秒，期间不会阻塞线程。
    * 在 `for` 循环中使用 [`emit()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-flow-collector/emit.html) 发射值。

    ```kotlin
    import kotlinx.coroutines.*
    import kotlinx.coroutines.flow.*
    import kotlin.system.*
 
    fun simple(): Flow<Int> = flow {
        for (i in 1..3) {
            delay(100)
            emit(i)
        }
    }
    ```

5. 修改 `main()` 函数中的代码。

    * 用 [`runBlocking()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/run-blocking.html) 代码块包裹协程代码。
    * 用 [`collect()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/collect.html) 收集流发射的值。
    * 用 [`delay()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/delay.html) 模拟耗时计算。它会将协程挂起 300 毫秒，期间不会阻塞线程。
    * 用 [`println()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.io/println.html) 打印从流中收集到的值。

    ```kotlin
    fun main() = runBlocking {
        simple()
            .collect { value ->
                delay(300)
                println(value)
            }
    }
    ```

6. 点击 **Build Project** 构建项目。

    ![构建应用](flow-build-project.png)

## 调试协程 {id="debug-the-coroutine"}

1. 在调用 `emit()` 的那一行设置断点。

    ![在发射值的位置设置断点](flow-breakpoint.png)

2. 点击屏幕顶部运行配置旁的 **Debug**，以调试模式运行代码。

    ![启动调试](flow-debug-project.png)

    此时会打开 **Debug** 工具窗口。
    * **Frames** 标签页显示调用栈。
    * **Variables** 标签页显示当前上下文中的变量。从中可以看出，流正在发射第一个值。
    * **Coroutines** 标签页显示正在运行或已经挂起的协程信息。

    ![流正在发射第一个值](flow-debug-1.png)

3. 在 **Debug** 工具窗口中点击 **Resume Program** 继续执行程序。程序会再次停在同一个断点处。

    ![继续执行程序](flow-resume-debug.png)

    此时，流正在发射第二个值。

    ![流正在发射第二个值](flow-debug-2.png)

### 被优化掉的变量 {id="optimized-out-variables"}

使用 `suspend` 函数时，调试器可能会在某些变量名旁显示 “was optimized out”。

![变量 a 已被优化掉](variable-optimised-out.png)

这表示编译器缩短了变量的生命周期，该变量此时已不存在。由于无法查看变量值，调试这类代码比较困难。可以使用编译器选项 `-Xdebug` 禁用这项优化。

> __切勿在生产环境中使用此选项__，因为 `-Xdebug` 可能[导致内存泄漏](https://youtrack.jetbrains.com/issue/KT-48678/Coroutine-debugger-disable-was-optimised-out-compiler-feature#focus=Comments-27-6015585.0-0)。
>
{style="warning"}

## 添加一个并发运行的协程 {id="add-a-concurrently-running-coroutine"}

1. 打开 `src/main/kotlin` 下的 `Main.kt` 文件。

2. 修改代码，让发射器和收集器并发执行。

    * 添加对 [`buffer()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/buffer.html) 的调用。`buffer()` 会缓冲流发射的值，让发射器和收集器在不同的协程中并发运行。
 
    ```kotlin
    fun main() = runBlocking<Unit> {
        simple()
            .buffer()
            .collect { value ->
                delay(300)
                println(value)
            }
    }
    ```

3. 点击 **Build Project** 构建项目。

## 调试使用两个协程的 Kotlin 流 {id="debug-a-kotlin-flow-with-two-coroutines"}

1. 在 `println(value)` 处设置新断点。

2. 点击屏幕顶部运行配置旁的 **Debug**，以调试模式运行代码。

    ![启动调试](flow-debug-3.png)

    此时会打开 **Debug** 工具窗口。

    **Coroutines** 标签页显示有两个协程并发运行。由于 `buffer()` 会缓冲流发射的值，收集器和发射器可以在不同的协程中执行。发射器协程处于 **RUNNING** 状态，收集器协程处于 **SUSPENDED** 状态。

3. 在 **Debug** 工具窗口中点击 **Resume Program**，继续执行程序。

    ![查看协程状态](flow-debug-4.png)

    现在收集器协程处于 **RUNNING** 状态，发射器协程处于 **SUSPENDED** 状态。

    可以进一步查看每个协程的详细信息，帮助调试代码。
