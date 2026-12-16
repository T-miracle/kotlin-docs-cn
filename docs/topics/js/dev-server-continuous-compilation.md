[//]: # (title: 开发服务器与持续编译)

使用 _持续编译_ 模式，就不必在每次查看代码改动的效果前手动编译和运行 Kotlin/JS 项目。通过 Gradle Wrapper 执行 `jsBrowserDevelopmentRun`（适用于 `browser`）或 `jsNodeDevelopmentRun`（适用于 `nodejs`）任务时，请启用持续模式。

```bash
 # For `browser` project
./gradlew jsBrowserDevelopmentRun --continuous

 # For `nodejs` project
./gradlew jsNodeDevelopmentRun --continuous
```

如果使用 IntelliJ IDEA，也可以通过运行配置传入同一个选项。首次在 IDE 中执行 Gradle 的 `jsBrowserDevelopmentRun` 任务后，IntelliJ IDEA 会自动为该任务生成运行配置。可以从顶部工具栏打开并编辑它。

![在 IntelliJ IDEA 中编辑运行配置](edit-configurations.png){width=700}

在 **Run/Debug Configurations** 对话框中，将 `--continuous` 添加到运行配置的参数中，启用持续模式。

![在 IntelliJ IDEA 运行配置中添加持续模式选项](run-debug-configurations.png){width=700}

使用这个配置运行时，可以看到 Gradle 进程一直在监视程序的变化。

![Gradle 正在等待代码发生变化](waiting-for-changes.png){width=700}

检测到变化后，程序会自动重新编译。如果浏览器仍然打开着该页面，开发服务器会触发页面自动重新加载，让你看到改动的效果。这项功能由内置的 [`webpack-dev-server`](https://webpack.js.org/configuration/dev-server/) 提供，该服务器由 [Kotlin Multiplatform Gradle plugin](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html) 管理。
