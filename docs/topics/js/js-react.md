[//]: # (title: 使用 React 和 Kotlin/JS 构建 Web 应用)

<no-index/>

本教程介绍如何使用 Kotlin/JS 和 [React](https://reactjs.org/) 框架构建在浏览器中运行的应用。你将学习以下内容。

* 完成构建 React 应用时的常见任务。
* 使用[Kotlin DSL](type-safe-builders.md)简洁、一致地表达概念，同时保持代码的可读性，从而完全用 Kotlin 编写功能完善的应用。
* 使用现成的 npm 组件，集成外部库并发布应用。

最终，你将构建一个名为 **KotlinConf Explorer** 的 Web 应用，汇集 [KotlinConf](https://kotlinconf.com/) 大会的演讲视频链接。用户可以在同一页面观看所有演讲，并将视频标记为已观看或未观看。

本教程假设你已经了解 Kotlin，并具备基本的 HTML 和 CSS 知识。熟悉 React 的基本概念有助于理解部分示例代码，但没有 React 基础也可以跟着操作。

> 可以在[这里](https://github.com/kotlin-hands-on/web-app-react-kotlin-js-gradle/tree/finished)获取最终的应用。
>
{style="note"}

## 开始之前

1. 下载并安装最新版本的 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/)。
2. 克隆[项目模板](https://github.com/kotlin-hands-on/web-app-react-kotlin-js-gradle)并在 IntelliJ IDEA 中打开。模板包含一个基本的 Kotlin Multiplatform Gradle 项目，已配置好必要的设置和依赖项。

    * `build.gradle.kts` 文件中的依赖项和任务：

   ```kotlin
   kotlin {
       sourceSets {
           jsMain.dependencies {
               // React、React DOM + 包装器
               implementation(enforcedPlatform("org.jetbrains.kotlin-wrappers:kotlin-wrappers-bom:2026.11.5"))
               implementation("org.jetbrains.kotlin-wrappers:kotlin-react")
               implementation("org.jetbrains.kotlin-wrappers:kotlin-react-dom")
   
               // Kotlin React Emotion (CSS)
               implementation("org.jetbrains.kotlin-wrappers:kotlin-emotion")
   
               // 视频播放器
               npm("react-player", "^2.12.0")
   
               // 分享按钮
               npm("react-share", "^4.4.1")
   
               // 协程和序列化
               implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesEapVersion%")
               implementation("org.jetbrains.kotlinx:kotlinx-serialization-json:%serializationVersion%")
           }
       }
   }
   ```

    * `src/jsMain/resources/index.html` 中的 HTML 页面模板，用于加载本教程的 JavaScript 代码。

   ```html
   <!doctype html>
   <html lang="en">
   <head>
       <meta charset="UTF-8">
       <title>Hello, Kotlin/JS!</title>
   </head>
   <body>
       <div id="root"></div>
       <script src="confexplorer.js"></script>
   </body>
   </html>
   ```
   {validate="false"}

   构建 Kotlin/JS 项目时，所有代码及其依赖项会自动打包成一个名为 `confexplorer.js` 的 JavaScript 文件。按照常见的[JavaScript 惯例](https://faqs.skillcrush.com/article/176-where-should-js-script-tags-be-linked-in-html-documents)，脚本标签放在 `body` 的末尾，确保浏览器先加载页面元素（包括 ID 为 `root` 的 `div`），再加载脚本。

    * `src/jsMain/kotlin/Main.kt` 中的代码片段：

   ```kotlin
   import kotlinx.browser.document
   
   fun main() {
       document.bgColor = "red"
   }
   ```

### 运行开发服务器

Kotlin Multiplatform Gradle 插件默认支持内嵌的 `webpack-dev-server`，因此可以直接在 IDE 中运行应用，无需手动设置服务器。

要验证程序能否在浏览器中正常运行，请在 IntelliJ IDEA 的 Gradle 工具窗口中执行 `run` 或 `browserDevelopmentRun` 任务，启动开发服务器。可以在 `other` 或 `kotlin browser` 分组下找到这些任务。

![Gradle 任务列表](browser-development-run.png){width=700}

也可以在终端中执行 `./gradlew run` 运行程序。

项目编译并打包完成后，浏览器窗口中会显示一个红色的空白页面。

![空白的红色页面](red-page.png){width=700}

### 启用热重载和持续构建 {id="启用热重载-连续模式"}

配置[持续编译](dev-server-continuous-compilation.md)模式后，每次更改代码就无需再手动编译和运行项目。继续操作之前，请停止所有正在运行的开发服务器实例。

1. 编辑 IntelliJ IDEA 在第一次运行 Gradle `run` 任务后自动生成的运行配置：

   ![编辑运行配置](edit-configurations-continuous.png){width=700}

2. 在 **Run/Debug Configurations** 对话框中，将 `--continuous` 选项添加到运行配置的参数中：

   ![启用持续构建模式](continuous-mode.png){width=700}

   应用更改后，可以使用 IntelliJ IDEA 中的 **Run** 按钮重新启动开发服务器。要在终端中启动 Gradle 持续构建，请执行 `./gradlew run --continuous`。

3. 要测试此功能，请在 Gradle 任务运行期间修改 `Main.kt` 文件，将页面颜色改为蓝色。

   ```kotlin
   document.bgColor = "blue"
   ```

   项目会重新编译。浏览器重新加载页面后，就会显示新的颜色。

开发期间，可以让开发服务器一直以持续构建模式运行。每次修改代码后，服务器都会自动重新构建项目并重新加载页面。

> 可以在[项目的 `master` 分支](https://github.com/kotlin-hands-on/web-app-react-kotlin-js-gradle/tree/master)查看此阶段的代码。
>
{style="note"}

## 搭建 Web 应用原型 {id="web"}

### 使用 React 添加第一个静态页面 {id="react"}

要让应用显示一条简单的消息，请将 `Main.kt` 文件中的代码替换为以下内容。

```kotlin
import kotlinx.browser.document
import react.*
import emotion.react.css
import csstype.Position
import csstype.px
import react.dom.html.ReactHTML.h1
import react.dom.html.ReactHTML.h3
import react.dom.html.ReactHTML.div
import react.dom.html.ReactHTML.p
import react.dom.html.ReactHTML.img
import react.dom.client.createRoot
import kotlinx.serialization.Serializable

fun main() {
    val container = document.getElementById("root") ?: error("Couldn't find root container!")
    createRoot(container).render(Fragment.create {
        h1 {
            +"Hello, React+Kotlin/JS!"
        }
    })
}
```

{validate="false"}

* `render()` 函数指示 [kotlin-react-dom](https://github.com/JetBrains/kotlin-wrappers/tree/master/kotlin-react-dom) 将 [fragment](https://reactjs.org/docs/fragments.html) 中的第一个 HTML 元素渲染到 `root` 容器中。这个容器定义在模板的 `src/jsMain/resources/index.html` 文件中。
* 这里使用类型安全的 DSL 渲染 HTML，页面内容是一个 `<h1>` 标题。
* `h1` 函数接受一个 Lambda 表达式作为实参。字符串字面量前面的 `+` 通过[运算符重载](operator-overloading.md)调用 `unaryPlus()` 函数，将字符串追加到包围它的 HTML 元素中。

项目重新编译后，浏览器将显示这个 HTML 页面：

![HTML 页面示例](hello-react-js.png){width=700}

### 将 HTML 转换为 Kotlin 的类型安全 HTML DSL

React 的[Kotlin 封装库](https://github.com/JetBrains/kotlin-wrappers/blob/master/kotlin-react/README.md)提供了一种[领域特定语言（DSL）](type-safe-builders.md)，让你可以用纯 Kotlin 代码编写 HTML。它的用法类似于 JavaScript 中的 [JSX](https://reactjs.org/docs/introducing-jsx.html)。由于这些标记本身就是 Kotlin 代码，你还可以享受静态类型语言的优势，例如代码自动补全和类型检查。

对比一下传统 HTML 代码与类型安全的 Kotlin 写法。

<tabs>
<tab title="HTML">

```html
<h1>KotlinConf Explorer</h1>
<div>
    <h3>Videos to watch</h3>
    <p>John Doe: Building and breaking things</p>
    <p>Jane Smith: The development process</p>
    <p>Matt Miller: The Web 7.0</p>
    <h3>Videos watched</h3>
    <p>Tom Jerry: Mouseless development</p>
</div>
<div>
    <h3>John Doe: Building and breaking things</h3>
    <img src="https://via.placeholder.com/640x360.png?text=Video+Player+Placeholder">
</div>
```

</tab>
<tab title="Kotlin">

```kotlin
h1 {
    +"KotlinConf Explorer"
}
div {
    h3 {
        +"Videos to watch"
    }
    p {
        + "John Doe: Building and breaking things"
    }
    p {
        +"Jane Smith: The development process"
    }
    p {
        +"Matt Miller: The Web 7.0"
    }
    h3 {
        +"Videos watched"
    }
    p {
        +"Tom Jerry: Mouseless development"
    }
}
div {
    h3 {
        +"John Doe: Building and breaking things"
    }
    img {
       src = "https://via.placeholder.com/640x360.png?text=Video+Player+Placeholder"
    }
}
```

</tab>
</tabs>

复制 Kotlin 选项卡中的代码，在 `main()` 函数的 `Fragment.create()` 调用中替换原来的 `h1` 标签。

等待浏览器重新加载。页面现在应该是这样的：

![Web 应用原型](website-draft.png){width=700}

### 使用 Kotlin 语法在页面中添加视频 {id="kotlin"}

使用这种 DSL 编写 HTML 的好处之一是可以在页面中直接使用循环、条件表达式、集合和字符串插值等常规 Kotlin 语法和功能。

现在，你可以用 Kotlin 对象的列表来替换硬编码的视频列表：

1. 在 `Main.kt` 中创建[数据类](data-classes.md) `Video`，集中存放视频的所有属性。

   ```kotlin
   data class Video(
       val id: Int,
       val title: String,
       val speaker: String,
       val videoUrl: String
   )
   ```

2. 分别为未观看和已观看的视频创建并填充列表。在 `Main.kt` 的文件顶层添加以下声明。

   ```kotlin
   val unwatchedVideos = listOf(
       Video(1, "Opening Keynote", "Andrey Breslav", "https://youtu.be/PsaFVLr8t4E"),
       Video(2, "Dissecting the stdlib", "Huyen Tue Dao", "https://youtu.be/Fzt_9I733Yg"),
       Video(3, "Kotlin and Spring Boot", "Nicolas Frankel", "https://youtu.be/pSiZVAeReeg")
   )
   
   val watchedVideos = listOf(
       Video(4, "Creating Internal DSLs in Kotlin", "Venkat Subramaniam", "https://youtu.be/JzTeAM8N1-o")
   )
   ```

3. 要在页面上显示视频，请使用 Kotlin 的 `for` 循环遍历未观看的 `Video` 对象。将“Videos to watch”下的三个 `p` 标签替换为以下代码。

   ```kotlin
   for (video in unwatchedVideos) {
       p {
           +"${video.speaker}: ${video.title}"
       }
   }
   ```

4. 同样，将“Videos watched”下的单个标签替换为以下代码。

   ```kotlin
   for (video in watchedVideos) {
       p {
           +"${video.speaker}: ${video.title}"
       }
   }
   ```

等待浏览器重新加载，页面布局应与之前一致。可以向列表中添加更多视频，验证循环是否正常工作。

### 使用类型安全的 CSS 添加样式

[kotlin-emotion](https://github.com/JetBrains/kotlin-wrappers/blob/master/kotlin-emotion/) 是 [Emotion](https://emotion.sh/docs/introduction) 库的 Kotlin 封装，支持直接在 HTML 中指定 CSS 属性，包括动态属性。这类似于 Kotlin 版的 [CSS-in-JS](https://reactjs.org/docs/faq-styling.html#what-is-css-in-js)。使用这种 DSL，可以用 Kotlin 语法编写样式规则。

本教程的模板项目已包含 `kotlin-emotion` 所需的依赖项。

```kotlin
dependencies {
    // ...
    // Kotlin React Emotion (CSS) (chapter 3)
    implementation("org.jetbrains.kotlin-wrappers:kotlin-emotion")
    // ...
}
```

使用 `kotlin-emotion` 时，可以在 `div` 和 `h3` 等 HTML 元素中添加 `css` 块来定义样式。

要使用 CSS 将视频播放器移到页面右上角，请修改播放器的代码（片段中的最后一个 `div`）。

```kotlin
div {
    css {
        position = Position.absolute
        top = 10.px
        right = 10.px
    }
    h3 {
        +"John Doe: Building and breaking things"
    }
    img {
        src = "https://via.placeholder.com/640x360.png?text=Video+Player+Placeholder"
    }
}
```

也可以尝试其他样式，例如更改 `fontFamily` 或为界面元素设置 `color`。

## 设计应用组件 {id="设计应用程序组件"}

在 React 中，**[组件](https://reactjs.org/docs/components-and-props.html)** 是构建应用的基本单元。每个组件都可以由更小的组件组合而成。将组件设计得通用、可复用，就能在应用的多个位置使用同一组件，避免重复编写代码或实现相同的逻辑。

`render()` 函数的内容通常描述一个基本组件。当前应用的布局如下图所示。

![当前布局](current-layout.png){width=700}

将应用拆分成独立的组件后，布局的层次更清晰，各个组件也有了明确的职责。

![带有组件的结构化布局](structured-layout.png){width=700}

组件封装特定的功能，有助于精简代码，让代码更易读、易懂。

### 添加主要组件

首先，显式指定 `App` 作为渲染到 `root` 元素中的主组件，搭建应用的基本结构。

1. 在 `src/jsMain/kotlin` 文件夹中创建一个新的 `App.kt` 文件。
2. 在文件中添加以下代码，并将 `Main.kt` 中类型安全的 HTML 代码移到这里。

   ```kotlin
   import kotlinx.coroutines.async
   import react.*
   import react.dom.*
   import kotlinx.browser.window
   import kotlinx.coroutines.*
   import kotlinx.serialization.decodeFromString
   import kotlinx.serialization.json.Json
   import emotion.react.css
   import csstype.Position
   import csstype.px
   import react.dom.html.ReactHTML.h1
   import react.dom.html.ReactHTML.h3
   import react.dom.html.ReactHTML.div
   import react.dom.html.ReactHTML.p
   import react.dom.html.ReactHTML.img
   
   val App = FC<Props> {
       // typesafe HTML goes here, starting with the first h1 tag!
   }
   ```

   `FC` 函数会创建一个[函数组件](https://reactjs.org/docs/components-and-props.html#function-and-class-components)。

3. 在 `Main.kt` 文件中，更新 `main()` 函数如下：

   ```kotlin
   fun main() {
       val container = document.getElementById("root") ?: error("Couldn't find root container!")
       createRoot(container).render(App.create())
   }
   ```

   现在，程序会创建 `App` 组件的实例，并将其渲染到指定容器中。

要了解更多关于 React 概念的信息，请参阅[文档和指南](https://reactjs.org/docs/hello-world.html#how-to-read-this-guide)。

### 提取列表组件

`watchedVideos` 和 `unwatchedVideos` 都是视频列表。可以创建一个可复用的组件，只在使用时指定各自要显示的视频。

`VideoList` 组件与 `App` 组件的写法相同，使用 `FC` 构建器函数，并复用渲染 `unwatchedVideos` 列表的代码。

1. 在 `src/jsMain/kotlin` 文件夹中创建一个新的 `VideoList.kt` 文件，并添加以下代码：

   ```kotlin
   import kotlinx.browser.window
   import react.*
   import react.dom.*
   import react.dom.html.ReactHTML.p
   
   val VideoList = FC<Props> {
       for (video in unwatchedVideos) {
           p {
               +"${video.speaker}: ${video.title}"
           }
       }
   }
   ```

2. 在 `App.kt` 中调用 `VideoList` 组件，暂时不传入实参。

   ```kotlin
   // . . .

   div {
       h3 {
           +"Videos to watch"
       }
       VideoList()
   
       h3 {
           +"Videos watched"
       }
       VideoList()
   }

   // . . .
   ```

   目前，`VideoList` 组件的内容写死在代码中，`App` 组件无法控制它显示什么，因此页面上会出现两个相同的列表。

### 添加属性以在组件之间传递数据

要复用 `VideoList` 组件，需要能为它提供不同的内容。可以将要显示的列表作为属性传给组件。React 将这类属性称为 _props_。当组件的 props 发生变化时，React 会自动重新渲染该组件。

`VideoList` 需要一个属性来接收要显示的视频列表。接下来，定义一个接口，声明可以传给 `VideoList` 组件的所有 props。

1. 将以下定义添加到 `VideoList.kt` 文件中：

   ```kotlin
   external interface VideoListProps : Props {
       var videos: List<Video>
   }
   ```
   [external](js-interop.md#external-modifier) 修饰符告诉编译器，该接口的实现由外部提供，因此编译器不会为这条声明生成 JavaScript 代码。

2. 调整 `VideoList` 组件的定义，通过 `FC` 块的形参接收 props。

   ```kotlin
   val VideoList = FC<VideoListProps> { props ->
       for (video in props.videos) {
           p {
               key = video.id.toString()
               +"${video.speaker}: ${video.title}"
           }
       }
   }
   ```

   当 `props.videos` 的值发生变化时，React 渲染器会根据 `key` 属性判断列表的哪些部分需要更新，哪些部分可以保持不变。有关列表和键的更多信息，请参阅[React 指南](https://reactjs.org/docs/lists-and-keys.html)。

3. 在 `App` 组件中为子组件传入正确的属性。打开 `App.kt`，将两个 `h3` 元素下方的循环分别替换为对 `VideoList` 的调用。在 Kotlin DSL 中，直接在对应的 `VideoList` 块中将 `videos` 属性分别设为 `unwatchedVideos` 和 `watchedVideos`。

   ```kotlin
   h3 {
       +"Videos to watch"
   }
   VideoList {
       videos = unwatchedVideos
   }
   h3 {
       +"Videos watched"
   }
   VideoList {
       videos = watchedVideos
   }
   ```

浏览器重新加载后，两个列表应该会分别显示正确的内容。

### 使列表可交互

首先，让用户单击列表项时弹出提示框。在 `VideoList.kt` 中添加 `onClick` 事件处理函数，弹出提示框显示当前视频的信息。

```kotlin
// . . .

p {
    key = video.id.toString()
    onClick = {
        window.alert("Clicked $video!")
    }
    +"${video.speaker}: ${video.title}"
}

// . . .
```

在浏览器窗口中单击任意列表项，弹出的提示框中就会显示该视频的信息，如下图所示。

![浏览器提示框](alert-window.png){width=700}

> 直接用 Lambda 表达式定义 `onClick` 函数，写法简洁，适合快速制作原型。考虑到 Kotlin/JS 目前判断相等性的方式，如果需要优化渲染性能，可以考虑将函数保存到变量中，再通过变量传递单击事件处理函数。
>
{style="tip"}

### 用状态保存选中值 {id="添加状态以保存数值"}

接下来，在选中的视频前显示三角形标记 ▶，让用户一眼看出选中了哪个视频。为此，需要给组件引入自己的 _状态_。

状态是 React 的核心概念之一。在使用 **Hooks API** 的现代 React 中，可以通过 [`useState` Hook](https://reactjs.org/docs/hooks-state.html)声明状态。

1. 将以下代码添加到 `VideoList` 声明的顶部：

   ```kotlin
   val VideoList = FC<VideoListProps> { props ->
       var selectedVideo: Video? by useState(null)

   // . . .
   ```
   {validate="false"}

   * `VideoList` 函数组件保留了一个状态值，这个值不依赖于当前这次函数调用。其类型为可空的 `Video?`，默认值为 `null`。
   * React 的 `useState()` 函数让框架在多次函数调用之间跟踪状态。即使每次调用都传入默认值，React 也只在初始化时使用它。状态变化时，组件会根据新状态重新渲染。
   * `by` 关键字表示这是一个[委托属性](delegated-properties.md)，其读写操作委托给 `useState()` 返回的对象。你可以像读写普通变量一样操作它，底层实现会负责管理状态。

   有关状态 Hook 的更多信息，请参阅[React 文档](https://reactjs.org/docs/hooks-state.html)。

2. 更改 `VideoList` 组件中的 `onClick` 处理函数和文本，如下所示：

   ```kotlin
   val VideoList = FC<VideoListProps> { props ->
       var selectedVideo: Video? by useState(null)
       for (video in props.videos) {
           p {
               key = video.id.toString()
               onClick = {
                   selectedVideo = video
               }
               if (video == selectedVideo) {
                   +"▶ "
               }
               +"${video.speaker}: ${video.title}"
           }
       }
   }
   ```

   * 用户单击视频时，代码会将对应的 `Video` 对象赋给 `selectedVideo` 变量。
   * 渲染选中的列表项时，代码会在其文本前加上三角形标记。

在浏览器中单击列表项，检查标记是否跟随选择变化。

## 组合组件

目前，两个视频列表各自记录选中的视频。虽然只有一个播放器，用户却可以在未观看和已观看列表中各选中一个视频。

![两个列表各选中了一个视频](two-videos-select.png){width=700}

一个列表无法同时跟踪自身和兄弟列表中的选择。当前选中的视频应由整个应用统一管理，因此需要将这部分状态从各个组件中**提升**到共同的父组件中。

### 提升状态

在 React 中，props 只能从父组件传递给子组件。这样可以避免组件间相互耦合。

如果一个组件需要改变兄弟组件的状态，就必须通过两者共同的父组件来实现。此时，共享状态由父组件持有。

将状态从子组件迁移到共同父组件的过程称为 _状态提升_。在本应用中，要把 `currentVideo` 作为状态添加到 `App` 组件中。

1. 在 `App.kt` 中，在 `App` 组件的定义顶部添加以下内容：

   ```kotlin
   val App = FC<Props> {
       var currentVideo: Video? by useState(null)
   
       // . . .
   }
   ```

   `VideoList` 组件不再需要自行跟踪状态。它会通过属性接收当前视频。

2. 在 `VideoList.kt` 中删除 `useState()` 调用。
3. 在 `VideoListProps` 接口中添加 `selectedVideo` 属性，让 `VideoList` 组件能够接收选中的视频。

   ```kotlin
   external interface VideoListProps : Props {
       var videos: List<Video>
       var selectedVideo: Video?
   }
   ```

4. 修改显示三角形标记的条件，改用 `props` 中的值进行判断。

   ```kotlin
   if (video == props.selectedVideo) {
       +"▶ "
   }
   ```

### 传递处理函数

目前，子组件无法直接给收到的属性赋值，所以原有的 `onClick` 函数无法正常工作。为了让子组件能够改变父组件的状态，还需要提升处理单击事件的逻辑。

在 React 中，状态始终从父组件流向子组件。因此，要让子组件改变 _应用_ 状态，需要将处理用户交互的逻辑移到父组件中，再将处理函数作为属性传回子组件。Kotlin 支持声明具有[函数类型](lambdas.md#function-types)的变量。

1. 再次扩展 `VideoListProps` 接口，添加名为 `onSelectVideo` 的属性。该属性是一个接受 `Video` 并返回 `Unit` 的函数。

   ```kotlin
   external interface VideoListProps : Props {
       // ...
       var onSelectVideo: (Video) -> Unit
   }
   ```

2. 在 `VideoList` 组件的 `onClick` 处理函数中使用新属性。

   ```kotlin
   onClick = {
       props.onSelectVideo(video)
   }
   ```

   你现在可以删除 `VideoList` 组件中的 `selectedVideo` 变量。

3. 回到 `App` 组件，为视频列表传入 `selectedVideo` 属性和 `onSelectVideo` 处理函数。

   ```kotlin
   VideoList {
       videos = unwatchedVideos // and watchedVideos respectively
       selectedVideo = currentVideo
       onSelectVideo = { video ->
           currentVideo = video
       }
   }
   ```

4. 对于已观看的视频列表，重复上一步。

回到浏览器，依次选择两个列表中的视频，确认选中标记会随之移动，且始终只有一个视频处于选中状态。

## 添加更多组件 {id=add-more-components}

### 提取视频播放器组件

现在可以将暂时用占位图表示的视频播放器提取为独立组件。播放器需要演讲标题、演讲者和视频链接。每个 `Video` 对象都包含这些信息，因此只需将该对象作为属性传给组件，即可在组件中读取各个字段。

1. 创建一个名为 `VideoPlayer.kt` 的新文件，并添加以下 `VideoPlayer` 组件的实现：

   ```kotlin
   import csstype.*
   import react.*
   import emotion.react.css
   import react.dom.html.ReactHTML.button
   import react.dom.html.ReactHTML.div
   import react.dom.html.ReactHTML.h3
   import react.dom.html.ReactHTML.img
   
   external interface VideoPlayerProps : Props {
       var video: Video
   }
   
   val VideoPlayer = FC<VideoPlayerProps> { props ->
       div {
           css {
               position = Position.absolute
               top = 10.px
               right = 10.px
           }
           h3 {
               +"${props.video.speaker}: ${props.video.title}"
           }
           img {
               src = "https://via.placeholder.com/640x360.png?text=Video+Player+Placeholder"              
           }
       }
   }
   ```

2. `VideoPlayerProps` 接口要求 `VideoPlayer` 组件接收一个非空的 `Video` 对象，因此需要在 `App` 组件中处理尚未选中视频的情况。

   在 `App.kt` 中，将原先表示视频播放器的 `div` 替换为以下代码。

   ```kotlin
   currentVideo?.let { curr ->
       VideoPlayer {
           video = curr
       }
   }
   ```

   [`let` 作用域函数](scope-functions.md#let)确保只有在 `currentVideo` 不为 `null` 时才添加 `VideoPlayer` 组件。

现在，单击列表项就会显示视频播放器，其中包含所选视频的信息。

### 添加按钮并绑定事件 {id="添加按钮并连接"}

在 `VideoPlayer` 组件中添加按钮，让用户可以将视频标记为已观看或未观看，并将视频移到相应的列表。

按钮需要在两个列表之间移动视频，因此应由父组件负责更新状态，并将处理函数作为属性传给 `VideoPlayer`。按钮的外观还应随观看状态变化，所以也要将视频是否已观看作为属性传入。

1. 在 `VideoPlayer.kt` 中扩展 `VideoPlayerProps` 接口，添加这两个属性。

   ```kotlin
   external interface VideoPlayerProps : Props {
       var video: Video
       var onWatchedButtonPressed: (Video) -> Unit
       var unwatchedVideo: Boolean
   }
   ```

2. 将以下代码复制到 `VideoPlayer` 组件的主体中，放在 `h3` 和 `img` 标签之间，添加按钮。

   ```kotlin
   button {
       css {
           display = Display.block
           backgroundColor = if (props.unwatchedVideo) NamedColor.lightgreen else NamedColor.red
       }
       onClick = {
           props.onWatchedButtonPressed(props.video)
       }
       if (props.unwatchedVideo) {
           +"标记为已观看"
       } else {
           +"标记为未观看"
       }
   }
   ```

   使用 Kotlin CSS DSL 时，只需一个简单的 Kotlin `if` 表达式即可动态更改按钮颜色。

### 将视频列表移到应用状态中 {id="将视频列表移到应用程序状态中"}

接下来，调整 `App` 组件中调用 `VideoPlayer` 的代码。单击按钮时，视频应从未观看列表移到已观看列表，或反向移动。由于两个列表的内容都可能发生变化，需要将它们纳入应用状态。

1. 在 `App.kt` 中的 `App` 组件开头添加以下属性和 `useState()` 调用。

   ```kotlin
   val App = FC<Props> {
       var currentVideo: Video? by useState(null)
       var unwatchedVideos: List<Video> by useState(listOf(
           Video(1, "Opening Keynote", "Andrey Breslav", "https://youtu.be/PsaFVLr8t4E"),
           Video(2, "Dissecting the stdlib", "Huyen Tue Dao", "https://youtu.be/Fzt_9I733Yg"),
           Video(3, "Kotlin and Spring Boot", "Nicolas Frankel", "https://youtu.be/pSiZVAeReeg")
       ))
       var watchedVideos: List<Video> by useState(listOf(
           Video(4, "Creating Internal DSLs in Kotlin", "Venkat Subramaniam", "https://youtu.be/JzTeAM8N1-o")
       ))

       // . . .
   }
   ```

2. 所有演示数据都已包含在 `watchedVideos` 和 `unwatchedVideos` 的默认值中。请删除 `Main.kt` 中这两个列表的顶层声明。
3. 在 `App` 组件中，按如下方式修改对 `VideoPlayer` 的调用。

   ```kotlin
   VideoPlayer {
       video = curr
       unwatchedVideo = curr in unwatchedVideos
       onWatchedButtonPressed = {
           if (video in unwatchedVideos) {
               unwatchedVideos = unwatchedVideos - video
               watchedVideos = watchedVideos + video
           } else {
               watchedVideos = watchedVideos - video
               unwatchedVideos = unwatchedVideos + video
           }
       }
   }
   ```

回到浏览器，选中一个视频并多次单击按钮。视频应在两个列表之间来回移动。

## 使用 npm 包

要让应用真正可用，还需要能播放视频的播放器和方便用户分享内容的按钮。

React 生态系统提供了丰富的现成组件，可以直接利用它们实现这些功能。

### 添加视频播放器组件

要将占位图替换为真正的 YouTube 播放器，请使用 npm 中的 `react-player` 包。它既能播放视频，也支持自定义播放器的外观。

有关组件文档和 API 描述，请参阅其在 GitHub 上的 [README](https://www.npmjs.com/package/react-player)。

1. 检查 `build.gradle.kts` 文件。`react-player` 包应该已经包含在内：

   ```kotlin
   kotlin {
       sourceSets {
           jsMain.dependencies {
               // ...
               // 视频播放器
               npm("react-player", "^2.12.0")
               // ...
           }
       }
   }
   ```

   在相应源码集的 `dependencies` 块中调用 `npm()` 函数，即可为 Kotlin/JS 项目添加 npm 依赖项。
   Gradle 插件会使用自带的 [Yarn](https://yarnpkg.com/) 包管理器下载并安装这些依赖项。

2. 要在 React 应用中使用 JavaScript 包，需要通过[外部声明](js-interop.md)告知 Kotlin 编译器这个包提供了哪些接口。

   创建一个新的 `ReactYouTube.kt` 文件，并添加以下内容：

   ```kotlin
   @file:JsModule("react-player")
   @file:JsNonModule
   
   import react.*
   
   @JsName("default")
   external val ReactPlayer: ComponentClass<dynamic>
   ```

   遇到 `ReactPlayer` 这样的外部声明时，编译器会假定依赖项已提供相应的实现，因此不会为其生成代码。

   最后两行相当于 JavaScript 的 `require("react-player").default;` 导入。它们告诉编译器，在运行时可以使用类型为 `ComponentClass<dynamic>` 的组件。

目前，`ReactPlayer` 的 props 类型设为 `dynamic`。编译器不会检查这些属性，错误可能直到运行时才暴露出来。

更好的做法是定义外部接口，明确声明该组件接受哪些属性以及各属性的类型。可以在组件的 [README](https://www.npmjs.com/package/react-player) 中查看 props 接口的说明。本例使用 `url` 和 `controls` 两个属性。

1. 修改 `ReactYouTube.kt`，将 `dynamic` 替换为外部接口。

   ```kotlin
   @file:JsModule("react-player")
   @file:JsNonModule
   
   import react.*
   
   @JsName("default")
   external val ReactPlayer: ComponentClass<ReactPlayerProps>
   
   external interface ReactPlayerProps : Props {
       var url: String
       var controls: Boolean
   }
   ```

2. 用新的 `ReactPlayer` 替换 `VideoPlayer` 组件中的灰色矩形占位图。在 `VideoPlayer.kt` 中，将 `img` 标签替换为以下代码。

   ```kotlin
   ReactPlayer {
       url = props.video.videoUrl
       controls = true
   }
   ```

### 添加社交分享按钮

要方便用户通过 Messenger 和电子邮件分享应用内容，可以使用 [react-share](https://github.com/nygardk/react-share/blob/master/README.md) 等现成的 React 组件添加分享按钮。

1. 检查 `build.gradle.kts` 文件。这个 npm 库应该已经包含在内：

   ```kotlin
   kotlin {
       sourceSets {
           jsMain.dependencies {
               // ...
               // 分享按钮
               npm("react-share", "^4.4.1")
               // ...
           }
       }
   }
   ```

2. 要在 Kotlin 中使用 `react-share`，只需编写一些更简单的外部声明。从 GitHub 上的[示例](https://github.com/nygardk/react-share/blob/master/demo/Demo.tsx#L61)可以看出，每个分享按钮都由两个 React 组件组成，例如 `EmailShareButton` 和 `EmailIcon`。不同平台的分享按钮共用一套接口，图标也共用一套接口。可以沿用为视频播放器编写外部声明的方法，逐个声明这些组件。

   将以下代码添加到一个新的 `ReactShare.kt` 文件中：

   ```kotlin
   @file:JsModule("react-share")
   @file:JsNonModule
   
   import react.ComponentClass
   import react.Props
   
   @JsName("EmailIcon")
   external val EmailIcon: ComponentClass<IconProps>
   
   @JsName("EmailShareButton")
   external val EmailShareButton: ComponentClass<ShareButtonProps>
   
   @JsName("TelegramIcon")
   external val TelegramIcon: ComponentClass<IconProps>
   
   @JsName("TelegramShareButton")
   external val TelegramShareButton: ComponentClass<ShareButtonProps>
   
   external interface ShareButtonProps : Props {
       var url: String
   }
   
   external interface IconProps : Props {
       var size: Int
       var round: Boolean
   }
   ```

3. 将新组件添加到应用界面。在 `VideoPlayer.kt` 中，调用 `ReactPlayer` 之前，添加一个包含两个分享按钮的 `div`。

   ```kotlin
   // . . .

   div {
       css {
            position = Position.absolute
            top = 10.px
            right = 10.px
        }
       EmailShareButton {
           url = props.video.videoUrl
           EmailIcon {
               size = 32
               round = true
           }
       }
       TelegramShareButton {
           url = props.video.videoUrl
           TelegramIcon {
               size = 32
               round = true
           }
       }
   }

   // . . .
   ```

在浏览器中单击按钮，检查是否弹出包含视频 URL 的分享窗口。如果看不到按钮或单击后没有反应，请检查广告或社交媒体拦截工具是否阻止了这些组件。

![分享窗口](social-buttons.png){width=700}

也可以按照同样的步骤，添加 [react-share](https://github.com/nygardk/react-share/blob/master/README.md#features) 提供的其他社交平台分享按钮。

## 使用外部 REST API

接下来，用 REST API 提供的真实数据替换硬编码的演示数据。

本教程提供了一个[小型 API](https://my-json-server.typicode.com/kotlin-hands-on/kotlinconf-json/videos/1)，只有一个端点 `videos`。它接受一个数字参数，用于从列表中获取指定的视频。访问该 API 后可以看到，它返回的对象与 `Video` 对象具有相同的结构。

### 在 Kotlin 中调用 JavaScript API {id="kotlin-js"}

浏览器内置了大量 [Web API](https://developer.mozilla.org/en-US/docs/Web/API)。Kotlin/JS 已封装这些 API，因此可以直接使用它们，例如通过 [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)发送 HTTP 请求。

第一个潜在问题是，使用 `fetch()` 等浏览器 API 执行非阻塞操作时，通常需要使用[回调](https://developer.mozilla.org/en-US/docs/Glossary/Callback_function)。如果多个回调依次执行，往往需要一层层嵌套。随着缩进加深，代码也会越来越难读。

使用 Kotlin 协程可以简化这类异步代码。

第二个问题源于 JavaScript 的动态类型特性。外部 API 返回的数据类型没有保证。可以使用 `kotlinx.serialization` 库来解决这个问题。

检查 `build.gradle.kts` 文件。相关的代码段应该已经存在：

```kotlin
dependencies {
    // . . .

    // 协程 & 序列化
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesEapVersion%")
}
```

### 添加序列化

调用外部 API 得到的是 JSON 文本，需要先将它转换为 Kotlin 对象，再进一步处理。

[`kotlinx.serialization`](https://github.com/Kotlin/kotlinx.serialization) 库可以将 JSON 字符串转换为 Kotlin 对象。

1. 检查 `build.gradle.kts` 文件。相关的代码段应该已经存在：

   ```kotlin
   plugins {
       // . . .
       kotlin("plugin.serialization") version "%kotlinVersion%"
   }
   
   dependencies {
       // . . .

       // 序列化
       implementation("org.jetbrains.kotlinx:kotlinx-serialization-json:%serializationVersion%")
   }
   ```

2. 获取第一个视频之前，需要让序列化库识别 `Video` 类。请在 `Main.kt` 中为该类添加 `@Serializable` 注解。

   ```kotlin
   @Serializable
   data class Video(
       val id: Int,
       val title: String,
       val speaker: String,
       val videoUrl: String
   )
   ```

### 获取视频

要从 API 中获取视频，请在 `App.kt`（或一个新文件）中添加以下函数：

```kotlin
suspend fun fetchVideo(id: Int): Video {
    val response = window
        .fetch("https://my-json-server.typicode.com/kotlin-hands-on/kotlinconf-json/videos/$id")
        .await()
        .text()
        .await()
    return Json.decodeFromString(response)
}
```

* 挂起函数 `fetchVideo()` 调用 `window.fetch()`，向 API 请求指定 `id` 的视频。第一次调用 `await()` 等待响应。接着调用 `text()` 读取响应体，再次调用 `await()` 等待文本读取完毕。
* 返回结果之前，函数调用 `kotlinx.serialization` 库的 `Json.decodeFromString()`，将响应中的 JSON 文本转换为具有相应字段的 Kotlin 对象。
* `window.fetch()` 返回一个 `Promise` 对象。通常需要定义一个回调，在 `Promise` 成功完成、结果就绪时处理结果。使用协程时，可以直接对这些 `Promise` 对象调用 `await()`。如果结果尚未就绪，协程就会挂起，等到 `Promise` 完成后再恢复执行。

为了给用户提供多个视频供其选择，请定义 `fetchVideos()` 函数，从同一个 API 获取 25 个视频。使用 Kotlin 协程提供的 [`async`](https://kotlin.github.io/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/async.html) 函数可以并发发起所有请求。

1. 将以下实现添加到你的 `App.kt`：

   ```kotlin
   suspend fun fetchVideos(): List<Video> = coroutineScope {
       (1..25).map { id ->
           async {
               fetchVideo(id)
           }
       }.awaitAll()
   }
   ```

   按照[结构化并发原则](https://kotlinlang.org/docs/coroutines-basics.html#structured-concurrency)，这段代码放在 `coroutineScope` 中。它会启动 25 个异步任务（每个请求对应一个任务），并等待所有任务完成。

2. 接下来，为应用加载数据。添加 `mainScope` 定义，并按以下代码修改 `App` 组件的开头。记得用 `emptyList()` 替换演示数据。

   ```kotlin
   val mainScope = MainScope()
   
   val App = FC<Props> {
       var currentVideo: Video? by useState(null)
       var unwatchedVideos: List<Video> by useState(emptyList())
       var watchedVideos: List<Video> by useState(emptyList())
   
       useEffectOnce {
           mainScope.launch {
               unwatchedVideos = fetchVideos()
           }
       }

   // . . .
   ```
   {validate="false"}

   * [`MainScope()`](https://kotlin.github.io/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-main-scope.html) 是 Kotlin 结构化并发模型的一部分，用于创建运行异步任务的协程作用域。
   * `useEffectOnce` 是另一个 React **Hook**，也是 [useEffect](https://reactjs.org/docs/hooks-effect.html) Hook 的简化版本。它表示组件会执行 _副作用_，在本例中，组件除了渲染自身，还会通过网络获取数据。

查看浏览器，此时应用应该会显示真实数据。

![从 API 获取的数据](website-api-data.png){width=700}

加载页面时会发生以下事情。

* React 调用 `App` 组件的代码，注册 `useEffectOnce` 中的副作用。
* `App` 组件首次渲染时，已观看和未观看的视频列表都为空。
* `useEffectOnce` 块启动网络请求。请求完成后，代码将获取的视频列表赋给 `App` 组件中的 `unwatchedVideos` 状态，触发重新渲染。
* React 再次调用 `App` 组件的代码，但 `useEffectOnce` 块 _不会_ 再次运行。

要深入了解协程的工作原理，请参阅[协程教程](coroutines-and-flows-tutorial.md)。

## 部署到生产环境和云端

现在可以将应用发布到云端，供其他人访问。

### 打包生产版本

要打包生产环境所需的全部资源，请在 IntelliJ IDEA 的 Gradle 工具窗口中执行 `build` 任务，或在终端中运行 `./gradlew build`。构建过程会执行死代码消除（DCE）等优化。

构建完成后，可以在 `/build/dist` 中找到部署所需的全部文件，包括 JavaScript、HTML 和运行应用所需的其他资源。可以将它们放在静态 HTTP 服务器上，通过 GitHub Pages 发布，或托管在你选择的云平台上。

### 部署到 Heroku

下面以 Heroku 为例，介绍如何部署应用并通过独立域名访问。实际可用的套餐和构建包请以 Heroku 当前提供的选项为准。

1. [创建一个账号](https://signup.heroku.com/)。
2. [安装 Heroku CLI 并登录](https://devcenter.heroku.com/articles/heroku-cli)。
3. 在终端中进入项目根目录，运行以下命令创建 Git 仓库并关联 Heroku 应用。

   ```bash
   git init
   heroku create
   git add .
   git commit -m "initial commit"
   ```

4. 使用 Ktor 或 Spring Boot 编写的应用通常在 Heroku 上运行 JVM 服务。本教程的应用生成静态 HTML 页面和 JavaScript 文件，因此需要调整构建包（buildpack），让 Heroku 提供静态文件服务。

   ```bash
   heroku buildpacks:set heroku/gradle
   heroku buildpacks:add https://github.com/heroku/heroku-buildpack-static.git
   ```

5. `heroku/gradle` 构建包要求 `build.gradle.kts` 文件中有一个 `stage` 任务。本例中的 `stage` 等同于 `build`，文件底部已定义了相应的别名。

   ```kotlin
   // Heroku 部署
   tasks.register("stage") {
       dependsOn("build")
   }
   ```

6. 在项目根目录中添加一个新的 `static.json` 文件以配置 `buildpack-static`。
7. 在文件中添加 `root` 属性：

   ```xml
   {
       "root": "build/distributions"
   }
   ```
   {validate="false"}

8. 运行以下命令即可触发部署。

   ```bash
   git add -A
   git commit -m "add stage task and static content root configuration"
   git push heroku master
   ```

> 如果本地分支不是主分支，请将其推送到远端的 `main` 分支，例如 `git push heroku feature-branch:main`。
>
{style="tip"}

部署成功后，终端会显示应用的公网访问地址。

![将 Web 应用部署到生产环境](deployment-to-production.png){width=700}

> 可以在[项目的 `finished` 分支](https://github.com/kotlin-hands-on/web-app-react-kotlin-js-gradle/tree/finished)查看此阶段的代码。
>
{style="note"}

## 接下来做什么

### 添加更多功能 {collapsible="true"}

可以在这个应用的基础上进一步探索 React、Kotlin/JS 等领域的进阶主题。

* **搜索**。添加搜索框，按标题或演讲者筛选演讲列表。了解[React 中 HTML 表单元素的工作原理](https://reactjs.org/docs/forms.html)。
* **数据持久化**。目前，每次重新加载页面后，用户的观看列表都会丢失。可以使用 [Ktor](https://ktor.io/) 等 Kotlin Web 框架构建自己的后端，也可以探索[在客户端存储数据的方法](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)。
* **更复杂的 API**。可以利用现有的数据集和 API 为应用引入更多类型的数据。例如，使用[猫咪照片 API](https://thecatapi.com/)或[免费图库 API](https://unsplash.com/developers)构建图片浏览器。

### 改进样式：响应式和网格 {collapsible="true"}

应用的布局还比较简单，在移动设备或较窄的窗口中可能显示不佳。试着进一步探索 CSS DSL，让应用在不同屏幕上都方便使用。

### 加入社区并获取帮助 {collapsible="true"}

如需报告问题或寻求帮助，建议先查看[kotlin-wrappers 问题跟踪器](https://github.com/JetBrains/kotlin-wrappers/issues)。如果没有找到相关问题，可以新建一条。也可以加入官方 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up) 中的 `#javascript` 和 `#react` 等频道。

### 了解更多关于协程的知识 {collapsible="true"}

要学习如何编写并发代码，请参阅[协程教程](coroutines-and-flows-tutorial.md)。

### 了解更多关于 React 的知识 {collapsible="true" id="了解更多关于React的知识"}

现在你已经了解 React 的基本概念及其在 Kotlin 中的用法。接下来，可以试着用 Kotlin 实现[React 文档](https://react.dev/learn)介绍的其他概念。
