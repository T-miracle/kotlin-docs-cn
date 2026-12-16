[//]: # (title: 在 Compose Multiplatform 中调度和管理后台任务)

即使用户没有在操作应用，应用也可能需要同步数据、上传文件或执行其他工作。各平台提供的任务调度 API 各不相同。

* Android 提供了 [WorkManager](https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started)，以及用于精确闹钟和前台服务的专用 API。
* iOS 提供了 [Background Tasks 框架](https://developer.apple.com/documentation/backgroundtasks)，用于执行后台刷新和处理任务。
* 桌面应用可以使用 [`ScheduledExecutorService`](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/ScheduledExecutorService.html) 等 JVM API 在应用进程中执行任务。如果应用退出后仍需继续执行任务，则可以与操作系统服务集成。
* Web 应用可以使用 [Web Workers](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API)、[Service Workers](https://developer.mozilla.org/en-US/docs/Web/API/Service_Worker_API) 或 [Background Sync](https://developer.mozilla.org/en-US/docs/Web/API/Background_Synchronization_API) 等浏览器 API。具体的可用性和执行行为取决于浏览器。

在移动平台上，操作系统会根据电池状态、网络可用性和系统资源限制等因素决定何时允许后台任务运行。因此，调度时指定的时间只是最早可能开始执行的时间，实际执行时间可能更晚。

Compose Multiplatform 没有提供通用的后台任务 API。对于 Android 和 iOS，可以使用社区库 [KMP WorkManager](https://github.com/brewkits/kmpworkmanager) 提供的通用 API 来调度后台任务。

## 在 Android 和 iOS 上使用 KMP WorkManager {id=use-kmp-workmanager-on-android-and-ios}

KMP WorkManager 在 Android WorkManager 和 iOS 的 `BGTaskScheduler` 之上提供了一套共享 API，让你可以统一管理后台任务，无须在各平台分别实现调度逻辑。

该库目前仅支持 Android 和 iOS。支持的平台版本、设置要求和 API 都可能发生变化，使用前请查看该库的[安装和平台设置指南](https://github.com/brewkits/kmpworkmanager/blob/main/docs/platform-setup.md)。

可以在 `commonMain` 代码中实现后台逻辑，但需要在 `androidMain` 和 `iosMain` 中的相应文件中定义工作器（worker）。以下示例使用 `scheduleSync()` 调度已注册的 `SyncWorker`，使其在网络连接可用时运行。请在应用的协程作用域中启动它。

```kotlin
suspend fun scheduleSync() {
    val workManager = KmpWorkManager.getInstance()
    val scheduler = workManager.backgroundTaskScheduler

    val result = scheduler.enqueue(
        id = "sync-pending-changes",
        trigger = TaskTrigger.OneTime(initialDelayMs = 0),
        workerClassName = "SyncWorker",
        constraints = Constraints(
            requiresNetwork = true,
        ),
        policy = ExistingPolicy.KEEP,
    )

    if (result == ScheduleResult.ACCEPTED) {
        println("Sync scheduled")
    }
}
```

使用 `ExistingPolicy.KEEP` 时，复用同一个 `id` 可以防止调度器重复添加任务实例。要取消任务，请使用相同的 `id` 调用 `cancel()`。

```kotlin
fun cancelSync() {
    val workManager = KmpWorkManager.getInstance()
    val scheduler = workManager.backgroundTaskScheduler
    scheduler.cancel("sync-pending-changes")
}
```

KMP WorkManager 还支持周期性任务、执行约束、重试、任务状态观察、任务链和分组取消。有关工作器注册和调度选项，请参见该库的[快速入门指南](https://github.com/brewkits/kmpworkmanager/blob/main/docs/quickstart.md)。

Android 和 iOS 都对任务执行有所限制。有关平台差异，请参见该库的[约束和触发条件指南](https://github.com/brewkits/kmpworkmanager/blob/main/docs/constraints-triggers.md)，另请参见 [iOS 最佳实践](https://github.com/brewkits/kmpworkmanager/blob/main/docs/ios-best-practices.md)和[问题排查指南](https://github.com/brewkits/kmpworkmanager/blob/main/docs/TROUBLESHOOTING.md)。

## 下一步 {id=what-s-next}

* 了解如何[添加对多平台库的依赖](multiplatform-add-dependencies.md)。
