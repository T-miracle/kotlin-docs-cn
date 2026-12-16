<contribute-url>https://github.com/Kotlin/kotlinx.coroutines/edit/master/docs/topics/</contribute-url>

[//]: # (title: 调试协程)

调试使用协程的应用可能颇有难度。多个协程可以并发运行，还可以在一个线程上挂起、在另一个线程上恢复执行。每次运行时，协程的执行顺序和所用线程都可能变化，因此很难跟踪某个协程的执行过程。

在 JVM 上，可以用以下功能简化协程调试。

* [调试模式](#enable-debug-mode)为每个协程分配唯一的名称，便于在调试器和诊断输出中识别它。
* [堆栈跟踪恢复](#stack-trace-recovery)补充协程在何处收到异常而未得到预期结果的信息。
* [调试代理](#the-debug-agent)跟踪活动协程、报告协程状态等。

调试模式和堆栈跟踪恢复由 [`kotlinx-coroutines-core`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/) 模块提供。调试代理由 [`kotlinx-coroutines-debug`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/) 模块提供。

> Android 不支持调试代理。
>
>
{style="note"}

## 启用调试模式 {id="enable-debug-mode"}

调试模式为每个启动的协程分配唯一的名称。你可以在 Java 调试器、协程的字符串表示以及执行协程时的线程名中看到协程名。调试模式的运行时开销很小，可以一直启用，方便记录日志和诊断问题。

如果运行代码时启用了 Java 断言，`kotlinx.coroutines` 库会自动启用调试模式。单元测试默认启用断言，因此无需单独启用调试模式。

要显式启用调试模式，请通过构建工具（如 [Gradle](https://docs.gradle.org/current/userguide/application_plugin.html#sec:application_usage) 或 [Maven](https://maven.apache.org/configure)）或 IDE 的运行配置，将 `-Dkotlinx.coroutines.debug` 参数传给运行应用的 JVM。

在 IntelliJ IDEA 中，可以按以下步骤启用调试模式。

1. 在 **Run** 小组件中选择要修改的运行或调试配置，然后选择 **More Actions** | **Edit**。

   ![在 IntelliJ IDEA 运行配置的 More Actions 菜单中选择 Edit](coroutines-debug-mode-more-options.png){width="600"}

   > 如果还没有运行或调试配置，请在 **Run** 小组件中选择 **Current File**，然后选择 **More Actions** | **Run with Parameters** 打开运行配置设置。
   >
   > ![从 More Actions 菜单中选择 Run with Parameters](coroutines-debug-mode-run-with-parms.png){width="600"}
   >
   {style="note"}

2. 在 **Run/Debug Configurations** 对话框的 **VM options** 字段中输入 `-Dkotlinx.coroutines.debug`，然后点击 **OK**。

   ![将 -Dkotlinx.coroutines.debug 添加到运行或调试配置中](run-debug-configuration.png){width="600"}

## 恢复堆栈跟踪 {id="stack-trace-recovery"}

当协程通过 `Deferred.await()` 等挂起函数收到来自另一个协程的异常时，异常的堆栈跟踪中没有接收方协程的栈帧。因此，你看不到调用 `Deferred.await()` 的位置，也不知道哪些函数引发了这次调用，给调试带来困难。

`kotlinx.coroutines` 库通过 _堆栈跟踪恢复_ 补充这些信息，即创建一个异常副本，并为它添加缺失的栈帧。

接收方协程恢复执行时，会抛出这个副本。原始异常作为副本的原因（`cause`）保留下来。如果原始异常带有受抑制异常，它们仍附加在原始异常上，不会复制到副本中。这样可以避免异常链出现循环，防止某些框架崩溃。

调试模式默认启用堆栈跟踪恢复。要在调试模式下禁用它，请传入虚拟机选项 `-Dkotlinx.coroutines.stacktrace.recovery=false`。

下面的示例展示了启用和禁用堆栈跟踪恢复时的区别。

```kotlin
import kotlinx.coroutines.*

object UserProfileService :
    CoroutineScope by CoroutineScope(CoroutineName("UserProfileService")) {

    private fun parseUserProfile(): String {
        error("Invalid user profile")
    }

    private fun loadUserProfile(): String {
        return parseUserProfile()
    }

    // Runs in the coroutine that calls this function
    suspend fun awaitUserProfile() {
        // Starts a new coroutine
        val userProfile = async(Dispatchers.Default) {
            // The new coroutine throws the exception
            loadUserProfile()
        }

        // The coroutine running awaitUserProfile()
        // receives the exception through the await() function
        userProfile.await()
    }
}

suspend fun main() {
    UserProfileService.awaitUserProfile()
}
```

在本例中，`parseUserProfile()` 在 `.async()` 启动的协程中抛出异常。调用 `awaitUserProfile()` 的协程通过 `Deferred.await()` 收到这个异常。

禁用恢复功能时，堆栈跟踪只显示 `parseUserProfile()` 在 `.async()` 创建的协程中抛出异常的位置，不包含 `awaitUserProfile()` 中的 `Deferred.await()` 调用。

![异常的堆栈跟踪缺少接收方协程的栈帧](without-stack-trace-recovery.png){width="600"}

启用恢复功能后，堆栈跟踪还会包含 `awaitUserProfile()` 中的 `Deferred.await()` 调用。

![恢复后的堆栈跟踪包含接收方协程的栈帧](with-stack-trace-recovery.png){width="600"}

### 恢复自定义异常的堆栈跟踪 {id="stack-trace-recovery-for-custom-exceptions"}
<primary-label ref="experimental-opt-in"/>

如果异常类有公开的构造函数，且该构造函数只接收消息、只接收异常原因、同时接收两者或不接收任何参数，堆栈跟踪恢复机制就可以自动复制该异常。

如果异常的构造函数还需要行号、错误码等其他参数，要让 `kotlinx.coroutines` 库恢复其堆栈跟踪，请实现 [`StackTraceRecoverable`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines.debug/-stack-trace-recoverable/) 接口。

`StackTraceRecoverable` 属于 Kotlin 标准库，实现它无需添加对 `kotlinx.coroutines` 库的依赖。

> 所有目标平台都提供 `StackTraceRecoverable` 接口，但 `kotlinx.coroutines` 库仅在 JVM 上使用它恢复堆栈跟踪。
>
{style="note"}

要实现该接口，请重写 [`copyForStackTraceRecovery()`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.coroutines.debug/-stack-trace-recoverable/copy-for-stack-trace-recovery.html) 函数，返回一个用于恢复堆栈跟踪的新异常实例。如果不希望 `kotlinx.coroutines` 库复制该异常，请返回 `null`。

这些 API 属于[实验性功能](components-stability.md#stability-levels-explained)，需要使用 `@OptIn(ExperimentalStdlibCoroutineSupportApi::class)` 注解显式选择加入。

下面的自定义异常在为堆栈跟踪恢复创建新实例时，会保留 `line` 属性。

```kotlin
import kotlinx.coroutines.*
import kotlin.coroutines.ExperimentalStdlibCoroutineSupportApi
import kotlin.coroutines.debug.StackTraceRecoverable

@OptIn(ExperimentalStdlibCoroutineSupportApi::class)
class FileEditException
// The implementation requires a private constructor
// to pass the cause to the IllegalStateException constructor
private constructor(
    val line: Int,
    private val detail: String,
    cause: Throwable?,
) : IllegalStateException("When editing line $line: $detail", cause),
    // Implements StackTraceRecoverable for stack trace recovery
    StackTraceRecoverable<FileEditException> {

    constructor(line: Int, detail: String) : this(line, detail, null)

    // Copies the line number and message details
    override fun copyForStackTraceRecovery(): FileEditException =
        FileEditException(line, detail, this)
}

private fun editFile() {
    throw FileEditException(15, "Unexpected token")
}

suspend fun main() {
    supervisorScope {
        // Starts a new coroutine
        val fileEdit = async(Dispatchers.Default) {
            // Throws the original exception
            editFile()
        }

        // Stack trace recovery creates a copy of the exception,
        // adds the calling coroutine's stack frames, and throws the copy
        fileEdit.await()
    }
}
```

启用调试模式后，输出中先显示恢复了堆栈跟踪的异常副本，随后显示作为其原因的原始异常。

```text
Exception in thread "main" com.example.FileEditException: When editing line 15: Unexpected token
	at com.example.RecoveryExampleKt.editFile(RecoveryExample.kt:54)
	at com.example.RecoveryExampleKt.access$editFile(RecoveryExample.kt:1)
	at com.example.RecoveryExampleKt$main$2$fileEdit$1.invokeSuspend(RecoveryExample.kt:62)
	at _COROUTINE._BOUNDARY._(CoroutineDebugging.kt:42)
	at com.example.RecoveryExampleKt$main$2.invokeSuspend(RecoveryExample.kt:67)
Caused by: com.example.FileEditException: When editing line 15: Unexpected token
	at com.example.RecoveryExampleKt.editFile(RecoveryExample.kt:54)
	at com.example.RecoveryExampleKt.access$editFile(RecoveryExample.kt:1)
	at com.example.RecoveryExampleKt$main$2$fileEdit$1.invokeSuspend(RecoveryExample.kt:62)
	at kotlin.coroutines.jvm.internal.BaseContinuationImpl.resumeWith(ContinuationImpl.kt:34)
	at kotlinx.coroutines.DispatchedTask.run(DispatchedTask.kt:100)
	at kotlinx.coroutines.scheduling.CoroutineScheduler.runSafely(CoroutineScheduler.kt:586)
	at kotlinx.coroutines.scheduling.CoroutineScheduler$Worker.executeTask(CoroutineScheduler.kt:807)
	at kotlinx.coroutines.scheduling.CoroutineScheduler$Worker.runWorker(CoroutineScheduler.kt:717)
	at kotlinx.coroutines.scheduling.CoroutineScheduler$Worker.run(CoroutineScheduler.kt:704)
```
{collapsible="true" collapsed-title="StackTraceRecoverable 示例输出"}

## 调试代理 {id="the-debug-agent"}
<primary-label ref="experimental-opt-in"/>

[`kotlinx-coroutines-debug`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/) 模块为 JVM 应用提供调试代理，用于跟踪协程的创建、挂起和恢复。

[`DebugProbes`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug/-debug-probes/) API 是调试代理的主要入口。你可以用它打印活动协程及其当前状态。输出中的堆栈跟踪会显示每个协程的创建位置和挂起位置。还可以针对特定 `Job` 或 `CoroutineScope` 的层次结构打印协程转储。

如果在生产环境中启用 `DebugProbes`，为每个新协程生成堆栈跟踪可能会显著降低应用性能。要避免这项开销，请将 [`DebugProbes.enableCreationStackTraces`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug/-debug-probes/enable-creation-stack-traces.html) 设为 `false`。

> `kotlinx-coroutines-debug` 模块自动集成了 [BlockHound](https://github.com/reactor/BlockHound)。
> 可以用它检测在不允许阻塞的协程上下文中执行的阻塞操作。
>
> 配置方法请参阅 [BlockHound 快速入门指南](https://github.com/reactor/BlockHound/blob/1.0.8.RELEASE/docs/quick_start.md)。
>
{style="note"}

### 添加调试代理依赖 {id="add-the-debug-agent-dependency"}

要在项目中使用调试代理，请添加 `kotlinx-coroutines-debug` 依赖。

<tabs group="build-tool">
<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle.kts
dependencies {
    testImplementation("org.jetbrains.kotlinx:kotlinx-coroutines-debug:%coroutinesVersion%")
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<dependency>
    <groupId>org.jetbrains.kotlinx</groupId>
    <artifactId>kotlinx-coroutines-debug</artifactId>
    <version>%coroutinesVersion%</version>
    <scope>test</scope>
</dependency>
```

</tab>
</tabs>

### 使用调试代理跟踪协程 {id="track-coroutines-with-the-debug-agent"}

可以通过以下任一方式启动调试代理，跟踪协程。

* 在虚拟机选项中添加 `-javaagent:/path/to/kotlinx-coroutines-debug-%coroutinesVersion%.jar`，让应用在启动时加载调试代理。
* 在启动需要跟踪的协程之前，调用 [`DebugProbes.install()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug/-debug-probes/install.html) 函数。

> 从 JDK 21 开始，使用 `DebugProbes.install()` 动态加载调试代理可能会产生警告。
> 要避免这条警告，请用虚拟机选项 `-javaagent` 加载代理。
>
{style="note"}

调试代理启用后，可以使用以下 API。

* [`DebugProbes.dumpCoroutines()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug/-debug-probes/dump-coroutines.html) 打印所有活动协程。
* [`DebugProbes.dumpCoroutinesInfo()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug/-debug-probes/dump-coroutines-info.html) 返回活动协程的信息。
* [`DebugProbes.printJob()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug/-debug-probes/print-job.html) 打印某个 `Job` 层次结构的协程转储。
* [`DebugProbes.printScope()`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug/-debug-probes/print-scope.html) 打印某个 `CoroutineScope` 层次结构的协程转储。

下面的示例使用调试代理打印活动协程以及指定 `Job` 的协程层次结构。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.debug.*
import kotlin.time.Duration.Companion.seconds

private suspend fun loadAccount() {
    delay(5.seconds)
}

private suspend fun loadPreferences() {
    delay(5.seconds)
}

private suspend fun loadUserProfile() = coroutineScope {
    launch { loadAccount() }
    launch { loadPreferences() }
}

@OptIn(ExperimentalCoroutinesApi::class)
fun main() {
    // Installs the debug agent
    // This is only required if you don't use the -javaagent VM option
    DebugProbes.install()

    runBlocking {
        // Starts a coroutine with two child coroutines
        val loadingJob = launch {
            loadUserProfile()
        }

        // Gives the child coroutines time to suspend
        delay(1.seconds)

        // Prints all active coroutines
        DebugProbes.dumpCoroutines()

        println("============")

        // Prints the loading job and its child coroutines
        DebugProbes.printJob(loadingJob)
    }
}
```

启用[调试模式](#enable-debug-mode)后，运行示例会产生以下输出。

```text
Coroutines dump 2026/08/18 14:00:08

Coroutine "coroutine#1":BlockingCoroutine{Active}@146ba0ac, state: RUNNING
	at java.base/java.lang.Thread.getStackTrace(Thread.java:2389)
	at kotlinx.coroutines.debug.internal.DebugProbesImpl.enhanceStackTraceWithThreadDumpImpl(DebugProbesImpl.kt:339)
	at kotlinx.coroutines.debug.internal.DebugProbesImpl.dumpCoroutinesSynchronized(DebugProbesImpl.kt:294)
	at kotlinx.coroutines.debug.internal.DebugProbesImpl.dumpCoroutines(DebugProbesImpl.kt:266)
	at kotlinx.coroutines.debug.DebugProbes.dumpCoroutines(DebugProbes.kt:181)
	at kotlinx.coroutines.debug.DebugProbes.dumpCoroutines$default(DebugProbes.kt:181)
	at DebugAgentExampleKt$main$1.invokeSuspend(DebugAgentExample.kt:34)

Coroutine "coroutine#2":StandaloneCoroutine{Active}@4dfa3a9d, state: SUSPENDED
	at DebugAgentExampleKt$main$1$loadingJob$1.invokeSuspend(DebugAgentExample.kt:27)

Coroutine "coroutine#3":StandaloneCoroutine{Active}@6eebc39e, state: SUSPENDED
	at DebugAgentExampleKt$loadUserProfile$2$1.invokeSuspend(DebugAgentExample.kt:14)

Coroutine "coroutine#4":StandaloneCoroutine{Active}@464bee09, state: SUSPENDED
	at DebugAgentExampleKt$loadUserProfile$2$2.invokeSuspend(DebugAgentExample.kt:15)============
"coroutine#2":StandaloneCoroutine{Active}, continuation is SUSPENDED at line DebugAgentExampleKt$main$1$loadingJob$1.invokeSuspend(DebugAgentExample.kt:27)
	"coroutine#3":StandaloneCoroutine{Active}, continuation is SUSPENDED at line DebugAgentExampleKt$loadUserProfile$2$1.invokeSuspend(DebugAgentExample.kt:14)
	"coroutine#4":StandaloneCoroutine{Active}, continuation is SUSPENDED at line DebugAgentExampleKt$loadUserProfile$2$2.invokeSuspend(DebugAgentExample.kt:15)
```
{collapsible="true" collapsed-title="调试模式示例输出"}

### JUnit 测试超时时打印活动协程 {id="print-active-coroutines-when-junit-tests-time-out"}

可以根据 JUnit 版本选择相应的 `CoroutinesTimeout` API 来设置测试超时。该 API 会自动安装调试探针。如果测试未在规定时间内完成，它会打印所有活动协程及其堆栈跟踪，并让测试失败。

#### JUnit 4 {id="junit-4"}

对于 JUnit 4 测试，可以使用 [`CoroutinesTimeout`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug.junit4/-coroutines-timeout/) 规则设置超时，并在超时时打印所有活动协程及其堆栈跟踪。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.debug.junit4.CoroutinesTimeout
import org.junit.Rule
import org.junit.Test
import kotlin.time.Duration

@OptIn(ExperimentalCoroutinesApi::class)
class UserProfileTest {
    @get:Rule
    val timeout = CoroutinesTimeout.seconds(1)

    private suspend fun loadUserProfile() {
        withContext(Dispatchers.IO) {
            // Simulates an operation that doesn't complete
            delay(Duration.INFINITE)
        }
    }

    @Test
    fun loadsUserProfile() = runBlocking {
        val loadingJob = launch {
            loadUserProfile()
        }

        // Waits for the coroutine, so the test doesn't complete
        loadingJob.join()
    }
}
```

一秒后，这条规则会报告测试超时，并打印所有活动协程及其堆栈跟踪。随后，测试因 `TestTimedOutException` 失败。

```text
Test loadsUserProfile timed out after 1 seconds

Coroutines dump 2026/08/18 13:48:21

Coroutine "coroutine#1":BlockingCoroutine{Active}@bf1ec20, state: SUSPENDED
	at UserProfileTest$loadsUserProfile$1.invokeSuspend(UserProfileTest.kt:27)
	at _COROUTINE._CREATION._(CoroutineDebugging.kt:30)
	at kotlin.coroutines.intrinsics.IntrinsicsKt__IntrinsicsJvmKt.createCoroutineUnintercepted(IntrinsicsJvm.kt:161)
	at kotlinx.coroutines.intrinsics.CancellableKt.startCoroutineCancellable(Cancellable.kt:26)
	at kotlinx.coroutines.BuildersKt__Builders_concurrentKt.runBlockingK$default(Builders.concurrent.kt:157)
	at kotlinx.coroutines.BuildersKt.runBlockingK$default(Unknown Source)
	at UserProfileTest.loadsUserProfile(UserProfileTest.kt:21)
	at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at org.junit.runners.model.FrameworkMethod$1.runReflectiveCall(FrameworkMethod.java:59)
	at org.junit.internal.runners.model.ReflectiveCallable.run(ReflectiveCallable.java:12)
	at org.junit.runners.model.FrameworkMethod.invokeExplosively(FrameworkMethod.java:56)
	at org.junit.internal.runners.statements.InvokeMethod.evaluate(InvokeMethod.java:17)
	at kotlinx.coroutines.debug.junit4.CoroutinesTimeoutStatement$evaluate$$inlined$runWithTimeoutDumpingCoroutines$1.call(CoroutinesTimeoutImpl.kt:79)
	at kotlinx.coroutines.debug.junit4.CoroutinesTimeoutStatement$evaluate$$inlined$runWithTimeoutDumpingCoroutines$1.call(CoroutinesTimeoutImpl.kt:79)
	at java.base/java.util.concurrent.FutureTask.run(FutureTask.java:317)
	at java.base/java.lang.Thread.run(Thread.java:1575)

Coroutine "coroutine#2":StandaloneCoroutine{Active}@70efb718, state: SUSPENDED
	at UserProfileTest$loadUserProfile$2.invokeSuspend(UserProfileTest.kt:16)
	at UserProfileTest$loadsUserProfile$1$loadingJob$1.invokeSuspend(UserProfileTest.kt:23)
	at _COROUTINE._CREATION._(CoroutineDebugging.kt:30)
	at kotlin.coroutines.intrinsics.IntrinsicsKt__IntrinsicsJvmKt.createCoroutineUnintercepted(IntrinsicsJvm.kt:161)
	at kotlinx.coroutines.intrinsics.CancellableKt.startCoroutineCancellable(Cancellable.kt:26)
	at kotlinx.coroutines.BuildersKt__Builders_commonKt.launch$default(Builders.common.kt:200)
	at kotlinx.coroutines.BuildersKt.launch$default(Unknown Source)
	at UserProfileTest$loadsUserProfile$1.invokeSuspend(UserProfileTest.kt:22)
	at kotlin.coroutines.jvm.internal.BaseContinuationImpl.resumeWith(ContinuationImpl.kt:34)
	at kotlinx.coroutines.DispatchedTask.run(DispatchedTask.kt:100)
	at kotlinx.coroutines.BuildersKt__Builders_concurrentKt.runBlockingK$default(Builders.concurrent.kt:157)
	at kotlinx.coroutines.BuildersKt.runBlockingK$default(Unknown Source)
	at UserProfileTest.loadsUserProfile(UserProfileTest.kt:21)
	at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at org.junit.runners.model.FrameworkMethod$1.runReflectiveCall(FrameworkMethod.java:59)
	at org.junit.internal.runners.model.ReflectiveCallable.run(ReflectiveCallable.java:12)
	at org.junit.runners.model.FrameworkMethod.invokeExplosively(FrameworkMethod.java:56)
	at org.junit.internal.runners.statements.InvokeMethod.evaluate(InvokeMethod.java:17)
	at kotlinx.coroutines.debug.junit4.CoroutinesTimeoutStatement$evaluate$$inlined$runWithTimeoutDumpingCoroutines$1.call(CoroutinesTimeoutImpl.kt:79)
	at kotlinx.coroutines.debug.junit4.CoroutinesTimeoutStatement$evaluate$$inlined$runWithTimeoutDumpingCoroutines$1.call(CoroutinesTimeoutImpl.kt:79)
	at java.base/java.util.concurrent.FutureTask.run(FutureTask.java:317)
	at java.base/java.lang.Thread.run(Thread.java:1575)
test timed out after 1000 milliseconds
org.junit.runners.model.TestTimedOutException: test timed out after 1000 milliseconds
	at java.base/jdk.internal.misc.Unsafe.park(Native Method)
	at java.base/java.util.concurrent.locks.LockSupport.parkNanos(LockSupport.java:269)
	at kotlinx.coroutines.BlockingCoroutine.joinBlocking(Builders.kt:57)
	at kotlinx.coroutines.BuildersKt__BuildersKt.runBlockingImpl(Builders.kt:30)
	at kotlinx.coroutines.BuildersKt.runBlockingImpl(Unknown Source)
	at kotlinx.coroutines.BuildersKt__Builders_concurrentKt.runBlockingK(Builders.concurrent.kt:172)
	at kotlinx.coroutines.BuildersKt.runBlockingK(Unknown Source)
	at kotlinx.coroutines.BuildersKt__Builders_concurrentKt.runBlockingK$default(Builders.concurrent.kt:157)
	at kotlinx.coroutines.BuildersKt.runBlockingK$default(Unknown Source)
	at UserProfileTest.loadsUserProfile(UserProfileTest.kt:21)
	at java.base/jdk.internal.reflect.DirectMethodHandleAccessor.invoke(DirectMethodHandleAccessor.java:103)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at org.junit.runners.model.FrameworkMethod$1.runReflectiveCall(FrameworkMethod.java:59)
	at org.junit.internal.runners.model.ReflectiveCallable.run(ReflectiveCallable.java:12)
	at org.junit.runners.model.FrameworkMethod.invokeExplosively(FrameworkMethod.java:56)
	at org.junit.internal.runners.statements.InvokeMethod.evaluate(InvokeMethod.java:17)
	at kotlinx.coroutines.debug.junit4.CoroutinesTimeoutStatement$evaluate$$inlined$runWithTimeoutDumpingCoroutines$1.call(CoroutinesTimeoutImpl.kt:79)
	at java.base/java.util.concurrent.FutureTask.run(FutureTask.java:317)
	at java.base/java.lang.Thread.run(Thread.java:1575)
```
{collapsible="true" collapsed-title="CoroutinesTimeout JUnit4 示例输出"}

#### JUnit 5 {id="junit-5"}

要为类中的所有测试函数设置超时，请为该类添加 [`@CoroutinesTimeout`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/kotlinx.coroutines.debug.junit5/-coroutines-timeout/) 注解。

```kotlin
import kotlinx.coroutines.*
import kotlinx.coroutines.debug.junit5.CoroutinesTimeout
import org.junit.jupiter.api.Test
import kotlin.time.Duration

@OptIn(ExperimentalCoroutinesApi::class)
// Sets a one-second timeout for all test functions in the class
@CoroutinesTimeout(testTimeoutMs = 1_000)
class UserProfileTest {
    private suspend fun loadUserProfile() {
        withContext(Dispatchers.IO) {
            // Simulates an operation that doesn't complete
            delay(Duration.INFINITE)
        }
    }

    @Test
    fun loadsUserProfile() = runBlocking {
        val loadingJob = launch {
            loadUserProfile()
        }

        // Waits for the coroutine, so the test doesn't complete
        loadingJob.join()
    }
}
```
{validate="false"}

一秒后，`CoroutinesTimeout` API 会报告超时，并打印所有活动协程及其堆栈跟踪。随后，测试因 `CoroutinesTimeoutException` 失败。

```text
Test loadsUserProfile timed out after 1 seconds

Coroutines dump 2026/08/18 13:46:15

Coroutine "coroutine#1":BlockingCoroutine{Active}@5c77053b, state: SUSPENDED
	at UserProfileTest$loadsUserProfile$1.invokeSuspend(UserProfileTest.kt:24)

Coroutine "coroutine#2":StandaloneCoroutine{Active}@26b894bd, state: SUSPENDED
	at UserProfileTest$loadUserProfile$2.invokeSuspend(UserProfileTest.kt:13)
	at UserProfileTest$loadsUserProfile$1$loadingJob$1.invokeSuspend(UserProfileTest.kt:20)
test timed out after 1000 ms
kotlinx.coroutines.debug.junit5.CoroutinesTimeoutException: test timed out after 1000 ms
	at java.base/jdk.internal.misc.Unsafe.park(Native Method)
	at java.base/java.util.concurrent.locks.LockSupport.parkNanos(LockSupport.java:269)
	at kotlinx.coroutines.BlockingCoroutine.joinBlocking(Builders.kt:57)
	at kotlinx.coroutines.BuildersKt__BuildersKt.runBlockingImpl(Builders.kt:30)
	at kotlinx.coroutines.BuildersKt.runBlockingImpl(Unknown Source)
	at kotlinx.coroutines.BuildersKt__Builders_concurrentKt.runBlockingK(Builders.concurrent.kt:172)
	at kotlinx.coroutines.BuildersKt.runBlockingK(Unknown Source)
	at kotlinx.coroutines.BuildersKt__Builders_concurrentKt.runBlockingK$default(Builders.concurrent.kt:157)
	at kotlinx.coroutines.BuildersKt.runBlockingK$default(Unknown Source)
	at UserProfileTest.loadsUserProfile(UserProfileTest.kt:18)
	at java.base/java.lang.reflect.Method.invoke(Method.java:580)
	at kotlinx.coroutines.debug.junit5.CoroutinesTimeoutExtension$interceptInvocation$$inlined$runWithTimeoutDumpingCoroutines$1.call(CoroutinesTimeoutImpl.kt:79)
	at java.base/java.util.concurrent.FutureTask.run(FutureTask.java:317)
	at java.base/java.lang.Thread.run(Thread.java:1575)
```
{collapsible="true" collapsed-title="CoroutinesTimeout JUnit5 示例输出"}

### 解决 Android 上的 `kotlinx-coroutines-debug` 资源冲突 {id="resolve-kotlinx-coroutines-debug-resource-conflicts-on-android"}

Android 不支持调试代理。

`kotlinx-coroutines-debug` 模块间接依赖 JNA、JNA Platform、Byte Buddy 和 Byte Buddy Agent。其中一些依赖包含路径相同的资源。Android 合并依赖中的资源时，重复的路径可能引发 `DuplicateRelativeFileException`，导致构建失败。

如果需要保留 `kotlinx-coroutines-debug` 依赖，可以在 `build.gradle.kts` 文件中使用以下 `packaging` 配置排除冲突的资源，解决构建失败的问题。

```kotlin
// build.gradle.kts
android {
    packaging {
        resources {
            // Excludes license files from JNA and JNA Platform
            excludes += setOf(
                "META-INF/AL2.0",
                "META-INF/LGPL2.1",
            )

            // Excludes the ASM license file from Byte Buddy
            excludes += "META-INF/licenses/ASM"

            // Retains one copy of each Byte Buddy Agent file
            pickFirsts += setOf(
                "win32-x86-64/attach_hotspot_windows.dll",
                "win32-x86/attach_hotspot_windows.dll",
            )
        }
    }
}
```

## 下一步 {id="what-s-next"}

要学习如何在 IntelliJ IDEA 中调试协程，请参阅[使用 IntelliJ IDEA 调试协程](debug-coroutines-with-idea.md)和[使用 IntelliJ IDEA 调试 Kotlin Flow](debug-flow-with-idea.md)。
