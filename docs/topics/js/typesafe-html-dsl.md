[//]: # (title: 类型安全的 HTML DSL)

[kotlinx.html 库](https://www.github.com/kotlin/kotlinx.html)支持使用静态类型的 HTML 构建器生成 DOM 元素。除了 JavaScript，它也支持 JVM 目标。要使用该库，请在 `build.gradle.kts` 文件中添加相应的仓库和依赖。

```kotlin
repositories {
    // ...
    mavenCentral()
}

dependencies {
    implementation(kotlin("stdlib-js"))
    implementation("org.jetbrains.kotlinx:kotlinx-html-js:0.8.0")
    // ...
}
```

添加依赖后，就可以通过库提供的多种接口生成 DOM。例如，只需以下代码即可渲染一个标题、一段文字和一个链接。

```kotlin
import kotlinx.browser.*
import kotlinx.html.*
import kotlinx.html.dom.*

fun main() {
    document.body!!.append.div {
        h1 {
            +"Welcome to Kotlin/JS!"
        }
        p {
            +"Fancy joining this year's "
            a("https://kotlinconf.com/") {
                +"KotlinConf"
            }
            +"?"
        }
    }
}
```

在浏览器中运行示例时，代码会按指定的结构构建 DOM。可以打开浏览器开发者工具，在 **Elements** 面板中查看生成的页面元素。

![使用 kotlinx.html 渲染网页](rendering-example.png){width=700}

有关 `kotlinx.html` 库的更多信息，请参阅 [GitHub Wiki](https://github.com/Kotlin/kotlinx.html/wiki/Getting-started)。其中介绍了如何在不将元素添加到 DOM 的情况下[创建元素](https://github.com/Kotlin/kotlinx.html/wiki/DOM-trees)、如何[绑定事件](https://github.com/Kotlin/kotlinx.html/wiki/Events)（例如 `onClick`），还提供了为 HTML 元素[应用 CSS 类](https://github.com/Kotlin/kotlinx.html/wiki/Elements-CSS-classes)等操作的示例。
