[//]: # (title: Kotlin 守护进程)

Kotlin 守护进程在后台运行，让编译器及其运行环境随时可以执行编译。借助它，构建系统无需每次编译都启动新的 Java 虚拟机（JVM）实例并重新初始化编译器，从而缩短增量构建或频繁小幅修改后的构建时间。

有些构建系统有自己的守护进程，例如 [Gradle 守护进程](https://docs.gradle.org/current/userguide/gradle_daemon.html)和 [Maven 守护进程](https://maven.apache.org/tools/mvnd.html)，可以降低启动开销。使用 Kotlin 守护进程还能将构建系统进程与编译器完全隔离。在系统设置可能于运行时发生变化的动态环境中，这种隔离尤其有用。

Kotlin 守护进程没有直接面向用户的界面，你可以通过构建系统或[构建工具 API](build-tools-api.md) 使用它。

## 配置 Kotlin 守护进程 {id=kotlin-daemon-configuration}

使用 Gradle 或 Maven 时，可以调整 Kotlin 守护进程的部分设置。

### 内存管理 {id=memory-management}

Kotlin 守护进程是独立的进程，拥有与客户端隔离的内存空间。默认情况下，它会尝试沿用启动它的 JVM 进程的最大堆大小（`-Xmx`）。

要设置 `-Xmx` 和 `-XX:MaxMetaspaceSize` 等内存限制，请使用以下属性：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin.daemon.jvmargs=-Xmx1500m
```

详情请参阅 [`kotlin.daemon.jvmargs` 属性](gradle-compilation-and-caches.md#kotlin-daemon-jvmargs-property)。

</tab>
<tab title="Maven" group-key="maven">

```xml
<kotlin.compiler.daemon.jvmArgs>-Xmx1500m</kotlin.compiler.daemon.jvmArgs>
```

</tab>
</tabs>

### 生命周期 {id=lifetime}

Kotlin 守护进程有两种常见的生命周期管理策略：

* **附着式守护进程**。客户端进程退出后不久，或守护进程闲置一段时间后，守护进程就会关闭。适用于长时间运行的客户端。
* **分离式守护进程**。守护进程会继续运行较长时间，等待可能到来的后续请求。适用于运行时间短的客户端。

可以使用以下选项配置生命周期策略：

| 选项 | 说明 | 默认值 |
|-----------------------------|----------------------------------------------------------------------------------------------------|---------------|
| `autoshutdownIdleSeconds` | 仍有客户端连接时，守护进程自上次编译结束起继续运行的时间。 | 2 小时 |
| `autoshutdownUnusedSeconds` | 新启动的守护进程等待首个客户端连接的时间。超时仍未使用就会关闭。 | 1 分钟 |
| `shutdownDelayMilliseconds` | 所有客户端断开连接后，守护进程在关闭前等待的时间。 | 1 秒 |

要使用附着式策略，请将 `autoshutdownIdleSeconds` 设为**较大的值**，将 `shutdownDelayMilliseconds` 设为**较小的值**。

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

在 `gradle.properties` 文件中添加以下配置：

```none
org.gradle.jvmargs=-Dkotlin.daemon.jvm.options=autoshutdownIdleSeconds=7200,shutdownDelayMilliseconds=1000
```

</tab>
<tab title="Maven" group-key="maven">

使用以下命令：

```bash
 mvn package -Dkotlin.daemon.options=autoshutdownIdleSeconds=7200,shutdownDelayMilliseconds=1000
```

</tab>
</tabs>

要使用分离式策略，请将 `shutdownDelayMilliseconds` 设为**较大的值**。

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

在 `gradle.properties` 文件中添加以下配置：

```none
org.gradle.jvmargs=-Dkotlin.daemon.jvm.options=shutdownDelayMilliseconds=7200
```

</tab>
<tab title="Maven" group-key="maven">

在 `pom.xml` 文件中添加以下属性：

```xml
<kotlin.compiler.daemon.shutdownDelayMs>7200</kotlin.compiler.daemon.shutdownDelayMs>
```

</tab>
</tabs>
