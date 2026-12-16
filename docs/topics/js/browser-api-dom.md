[//]: # (title: 浏览器和 DOM API)

[`kotlinx-browser`](https://github.com/Kotlin/kotlinx-browser) 库可以让你访问浏览器特有的功能。它包含 `document`、`window` 等常用顶层对象，并尽可能为它们的功能提供类型安全的封装。

对于难以映射到 Kotlin 类型系统的函数，还可以通过 `dynamic` 类型访问。

要使用浏览器和 DOM API，请在项目的 `build.gradle(.kts)` 文件中添加对 `kotlinx-browser` 库的依赖。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
repositories {
    mavenCentral()
}

kotlin {
    js {
        browser()
    }

    sourceSets {
        commonMain {
            dependencies {
                implementation("org.jetbrains.kotlinx:kotlinx-browser:%kotlinxBrowserVersion%")
            }
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
repositories {
    mavenCentral()
}

kotlin {
    js {
        browser()
    }

    sourceSets {
        commonMain {
            dependencies {
                implementation 'org.jetbrains.kotlinx:kotlinx-browser:%kotlinxBrowserVersion%'
            }
        }
    }
}
```

</tab>
</tabs>

## 与 DOM 交互 {id="interaction-with-the-dom"}

可以通过 `document` 变量与文档对象模型（DOM）交互。例如，下面的代码通过该对象设置网页的背景色。

```kotlin
document.bgColor = "FFAA12" 
```

`document` 对象还支持按 ID、名称、类名、标签名等查找元素。例如，按 ID 查找元素时，返回类型为 `Element?`。要访问特定元素类型的属性，需要先进行相应的类型转换。假设有一个 HTML 页面，其中包含一个用于输入电子邮件地址的 `<input>` 元素。

```html
<body>
    <input type="text" name="email" id="email"/>

    <script type="text/javascript" src="tutorial.js"></script>
</body>
```

注意，脚本放在 `body` 元素的末尾，以便加载脚本时页面中的 DOM 元素都已可用。

现在可以访问 DOM 元素了。要读取 `input` 元素的属性，请调用 `getElementById`，将结果转换为 `HTMLInputElement`。随后就可以通过该类型访问 `value` 等属性。

```kotlin
val email = document.getElementById("email") as HTMLInputElement
email.value = "hadi@jetbrains.com"
```

也可以用同样的方式访问页面上的其他元素，并将它们转换为相应类型。

## 下一步 {id="what-s-next"}

要了解如何用简洁的代码创建和组织 DOM 元素，请参阅[类型安全的 HTML DSL](typesafe-html-dsl.md)。
