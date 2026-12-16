[//]: # (title: 编译器执行策略)

_Kotlin 编译器执行策略_决定 Kotlin 编译器在哪个进程中运行。可以通过 [Gradle](gradle.md) 或 [Maven](maven.md) 等构建工具配置该策略。

编译器有两种执行策略：

| 策略 | Kotlin 编译器运行的位置 | 特点及注意事项 |
|-----------------------------------|---------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Kotlin 守护进程](kotlin-daemon.md) | 独立的守护进程 | Gradle 和 Maven 中_默认且最快的策略_。不同的构建系统进程和多个并行编译任务可以共享同一个守护进程。 |
| 进程内执行 | 构建工具的进程 | 内存管理最简单。由于编译器与同一进程中的其他逻辑共享 JVM 系统属性等状态，隔离性较弱。 |

## 在 Gradle 中配置 {id=configure-in-gradle}

可以通过以下任一属性设置 Kotlin 编译器执行策略：

* Gradle 属性 `kotlin.compiler.execution.strategy`。
* 编译任务属性 `compilerExecutionStrategy`。

### 使用 Gradle 属性 {id=use-the-gradle-property}

`kotlin.compiler.execution.strategy` 属性的可选值如下：

* `daemon`（默认）
* `in-process`

在 `gradle.properties` 中设置 `kotlin.compiler.execution.strategy` 属性：

```none
kotlin.compiler.execution.strategy=in-process
```

### 使用编译任务属性 {id=use-the-compile-task-property}

任务属性 `compilerExecutionStrategy` 优先于 Gradle 属性 `kotlin.compiler.execution.strategy`。

任务属性 `compilerExecutionStrategy` 的可选值如下：

* [`DAEMON`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compiler-execution-strategy/-d-a-e-m-o-n/)（默认）
* [`IN_PROCESS`](https://kotlinlang.org/api/kotlin-gradle-plugin/kotlin-gradle-plugin-api/org.jetbrains.kotlin.gradle.tasks/-kotlin-compiler-execution-strategy/-i-n_-p-r-o-c-e-s-s/)

在构建脚本中设置任务属性 `compilerExecutionStrategy`：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.tasks.CompileUsingKotlinDaemon
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilerExecutionStrategy

// ...

tasks.withType<CompileUsingKotlinDaemon>().configureEach {
    compilerExecutionStrategy.set(KotlinCompilerExecutionStrategy.IN_PROCESS)
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.tasks.CompileUsingKotlinDaemon
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilerExecutionStrategy

// ...

tasks.withType(CompileUsingKotlinDaemon).configureEach {
    compilerExecutionStrategy = KotlinCompilerExecutionStrategy.IN_PROCESS
}
```

</tab>
</tabs>

### 回退策略 {id=fallback-strategy}

如果与 Kotlin 守护进程通信失败，编译器会回退到进程内执行策略。

发生回退时，Gradle 会在构建输出中显示以下警告：

```none
Failed to compile with Kotlin daemon: java.lang.RuntimeException: Could not connect to Kotlin compile daemon
[exception stacktrace]
Using fallback strategy: Compile without Kotlin daemon
Try ./gradlew --stop if this issue persists.
```

静默回退可能会消耗大量系统资源，或导致构建结果不确定。详情请参阅这条 [YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-48843/Add-ability-to-disable-Kotlin-daemon-fallback-strategy)。

要阻止回退，请使用 Gradle 属性 `kotlin.daemon.useFallbackStrategy`。该属性默认为 `true`。将其设为 `false` 后，守护进程启动或通信出现问题时，构建就会失败。在 `gradle.properties` 中声明该属性：

```none
kotlin.daemon.useFallbackStrategy=false
```

Kotlin 编译任务也提供了 `useDaemonFallbackStrategy` 属性。如果同时设置这两个属性，优先使用 `useDaemonFallbackStrategy`。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks {
    compileKotlin {
        useDaemonFallbackStrategy.set(false)
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
tasks.named("compileKotlin").configure {
    useDaemonFallbackStrategy = false
}
```

</tab>
</tabs>

如果没有足够的内存来执行编译，日志中会显示相应的消息。

## 在 Maven 中配置 {id=configure-in-maven}

<include from ="maven-kotlin-compiler.md" element-id="maven-configure-execution-strategy"/>
