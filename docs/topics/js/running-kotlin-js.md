[//]: # (title: 运行 Kotlin/JS 项目)

Kotlin/JS 项目由 Kotlin Multiplatform Gradle 插件管理，因此执行相应任务就能运行项目。如果从空白项目开始，请先准备一些可执行的示例代码。创建 `src/jsMain/kotlin/App.kt` 文件，写入一段类似 “Hello, World” 的简单代码。

```kotlin
fun main() {
    console.log("Hello, Kotlin/JS!")
}
```

首次运行前，可能需要根据目标平台进行额外配置。

## 运行 Node.js 目标 {id="run-the-nodejs-target"}

如果 Kotlin/JS 的目标平台是 Node.js，执行 Gradle 的 `jsNodeDevelopmentRun` 任务即可。例如，可以在命令行中通过 Gradle Wrapper 执行该任务。

```bash
./gradlew jsNodeDevelopmentRun
```

如果使用 IntelliJ IDEA，可以在 Gradle 工具窗口中找到 `jsNodeDevelopmentRun` 任务。

![IntelliJ IDEA 中的 Gradle 运行任务](run-gradle-task.png){width=700}

首次启动时，`kotlin.multiplatform` Gradle 插件会下载所有必需的依赖。构建完成后，程序开始执行，你可以在终端中看到日志输出。

![在 IntelliJ IDEA 中运行 Kotlin 多平台项目的 JS 目标](cli-output.png){width=700}

## 运行浏览器目标 {id="run-the-browser-target"}

如果目标平台是浏览器，项目中必须有一个 HTML 页面。开发期间，开发服务器会提供这个页面，页面中需要引入编译生成的 Kotlin/JS 文件。创建 HTML 文件 `/src/jsMain/resources/index.html` 并写入以下内容。

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>JS Client</title>
</head>
<body>
<script src="js-tutorial.js"></script>
</body>
</html>
```

默认情况下，webpack 生成的文件以项目名命名（本例为 `js-tutorial`）。如果你的项目名是 `followAlong`，请将页面中引入的脚本从 `js-tutorial.js` 改为 `followAlong.js`。

完成上述调整后，启动内置开发服务器。可以在命令行中通过 Gradle Wrapper 执行以下命令。

```bash
./gradlew jsBrowserDevelopmentRun
```

如果使用 IntelliJ IDEA，可以在 Gradle 工具窗口中找到 `jsBrowserDevelopmentRun` 任务。

项目构建完成后，内置的 `webpack-dev-server` 会启动，并在新打开的浏览器窗口中显示刚才指定的 HTML 页面。页面可能看起来一片空白。要验证程序是否正常运行，请打开浏览器的开发者工具（例如，右键点击页面并选择 _检查_），切换到控制台查看 JavaScript 代码的执行结果。

![浏览器开发者工具中的控制台输出](browser-console-output.png){width=700}

现在，每次修改代码后，重新编译项目就能查看效果。Kotlin/JS 还支持在开发期间自动重新构建应用。要了解如何配置这种 _持续模式_，请参阅[开发服务器与持续编译](dev-server-continuous-compilation.md)。
