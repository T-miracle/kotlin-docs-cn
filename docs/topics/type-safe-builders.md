[//]: # (title: 类型安全的构建器)

在 Kotlin 中，你可以用命名清晰的函数配合[带接收者的函数字面量](lambdas.md#function-literals-with-receiver)来创建构建器，让编译器通过静态类型检查来保证类型安全。

类型安全的构建器可以用来创建基于 Kotlin 的领域特定语言（DSL），以半声明式的写法构建复杂的层次结构。例如：

* 使用 Kotlin 代码生成 [HTML](https://github.com/Kotlin/kotlinx.html) 或 XML 等标记文档
* 为 [Ktor](https://ktor.io/docs/routing.html) Web 服务器配置路由

请考虑以下代码：

```kotlin
package html

fun main() {
    //sampleStart
    val result = html {
        head {
            title { +"HTML encoding with Kotlin" }
        }
        body {
            h1 { +"HTML encoding with Kotlin" }
            p {
                +"this format can be used as an"
                +"alternative markup to HTML"
            }

            // An element with attributes and text content
            a(href = "http://kotlinlang.org") { +"Kotlin" }

            // 混合内容
            p {
                +"This is some"
                b { +"mixed" }
                +"text. For more see the"
                a(href = "http://kotlinlang.org") {
                    +"Kotlin"
                }
                +"project"
            }
            p {
                +"some text"
                ul {
                    for (i in 1..5)
                        li { +"${i}*2 = ${i*2}" }
                }
            }
        }
    }
    //sampleEnd
    println(result)
}

interface Element {
    fun render(builder: StringBuilder, indent: String)
}

class TextElement(val text: String) : Element {
    override fun render(builder: StringBuilder, indent: String) {
        builder.append("$indent$text\n")
    }
}

@DslMarker
annotation class HtmlTagMarker

@HtmlTagMarker
abstract class Tag(val name: String) : Element {
    val children = arrayListOf<Element>()
    val attributes = hashMapOf<String, String>()

    protected fun <T : Element> initTag(tag: T, init: T.() -> Unit): T {
        tag.init()
        children.add(tag)
        return tag
    }

    override fun render(builder: StringBuilder, indent: String) {
        builder.append("$indent<$name${renderAttributes()}>\n")
        for (c in children) {
            c.render(builder, indent + "  ")
        }
        builder.append("$indent</$name>\n")
    }

    private fun renderAttributes(): String {
        val builder = StringBuilder()
        for ((attr, value) in attributes) {
            builder.append(" $attr=\"$value\"")
        }
        return builder.toString()
    }

    override fun toString(): String {
        val builder = StringBuilder()
        render(builder, "")
        return builder.toString()
    }
}

abstract class TagWithText(name: String) : Tag(name) {
    operator fun String.unaryPlus() {
        children.add(TextElement(this))
    }
}
class HTML() : TagWithText("html") {
    fun head(init: Head.() -> Unit) = initTag(Head(), init)
    fun body(init: Body.() -> Unit) = initTag(Body(), init)
}


class Head() : TagWithText("head") {
    fun title(init: Title.() -> Unit) = initTag(Title(), init)
}

class Title() : TagWithText("title")

abstract class BodyTag(name: String) : TagWithText(name) {
    fun b(init: B.() -> Unit) = initTag(B(), init)
    fun p(init: P.() -> Unit) = initTag(P(), init)
    fun h1(init: H1.() -> Unit) = initTag(H1(), init)
    fun ul(init: UL.() -> Unit) = initTag(UL(), init)
    fun a(href: String, init: A.() -> Unit) {
        val a = initTag(A(), init)
        a.href = href
    }
}

class Body() : BodyTag("body")
class UL() : BodyTag("ul") {
    fun li(init: LI.() -> Unit) = initTag(LI(), init)
}

class B() : BodyTag("b")
class LI() : BodyTag("li")
class P() : BodyTag("p")
class H1() : BodyTag("h1")

class A : BodyTag("a") {
    var href: String
        get() = attributes["href"]!!
        set(value) {
            attributes["href"] = value
        }
}

fun html(init: HTML.() -> Unit): HTML {
    val html = HTML()
    html.init()
    return html
}
```
{kotlin-runnable="true" id="kotlin-type-safe-builders"}

```
<html>
  <head>
    <title>
      HTML encoding with Kotlin
    </title>
  </head>
  <body>
    <h1>
      HTML encoding with Kotlin
    </h1>
    <p>
      this format can be used as an
      alternative markup to HTML
    </p>
    <a href="http://kotlinlang.org">
      Kotlin
    </a>
    <p>
      This is some
      <b>
        mixed
      </b>
      text. For more see the
      <a href="http://kotlinlang.org">
        Kotlin
      </a>
      project
    </p>
    <p>
      some text
      <ul>
        <li>
          1*2 = 2
        </li>
        <li>
          2*2 = 4
        </li>
        <li>
          3*2 = 6
        </li>
        <li>
          4*2 = 8
        </li>
        <li>
          5*2 = 10
        </li>
      </ul>
    </p>
  </body>
</html>
```
{collapsible="true" collapsed-title="示例输出"}

## 原理 {id=how-it-works}

要在 Kotlin 中实现类型安全的构建器，首先需要定义要构建的模型。本例用一组类为 HTML 标签建模。例如，`HTML` 类表示 `<html>` 标签，并定义 `<head>`、`<body>` 等子元素，详见[下方的声明](#full-definition-of-the-comexamplehtml-package)。

下面看看为什么可以这样写：

```kotlin
html {
 // ...
}
```

这里调用了 `html` 函数，并传入一个 [Lambda 表达式](lambdas.md)。函数定义如下：

```kotlin
fun html(init: HTML.() -> Unit): HTML {
    val html = HTML()
    html.init()
    return html
}
```

参数 `init` 的类型是 `HTML.() -> Unit`，这是一种**带接收者的函数类型**。调用 `init` 时，需要提供一个 `HTML` 实例作为**接收者**。在函数体内可以直接调用该实例的成员。

接收者可以通过 `this` 关键字访问：

```kotlin
html {
    this.head { ... }
    this.body { ... }
}
```

（`head` 和 `body` 是 `HTML` 的成员函数。）

和往常一样，你可以省略 `this`，这样代码就有了构建器的形式：

```kotlin
html {
    head { ... }
    body { ... }
}
```

再看 `html` 的函数体。它先创建一个 `HTML` 实例，接着在该实例上调用传入的 `init` 函数来完成初始化，最后返回这个实例。在本例中，`init` 会调用 `HTML` 实例的 `head` 和 `body` 函数。

`HTML` 类中的 `head` 和 `body` 函数的定义与 `html` 类似。
唯一的区别是它们将构建的实例添加到外部 `HTML` 实例的 `children` 集合中：

```kotlin
fun head(init: Head.() -> Unit): Head {
    val head = Head()
    head.init()
    children.add(head)
    return head
}

fun body(init: Body.() -> Unit): Body {
    val body = Body()
    body.init()
    children.add(body)
    return body
}
```

这两个函数的处理逻辑相同，可以提取为泛型函数 `initTag`：

```kotlin
protected fun <T : Element> initTag(tag: T, init: T.() -> Unit): T {
    tag.init()
    children.add(tag)
    return tag
}
```

现在就能简化这两个函数的定义：

```kotlin
fun head(init: Head.() -> Unit) = initTag(Head(), init)

fun body(init: Body.() -> Unit) = initTag(Body(), init)
```

你可以用它们来构建 `<head>` 和 `<body>` 标签。

那么，如何在标签内添加文本？回顾上面的写法：

```kotlin
html {
    head {
        title {+"用 Kotlin 进行 XML 编码"}
    }
    // ...
}
```

在字符串前加上一元运算符 `+`，就会调用 `unaryPlus()`。这是一个为 `String` 定义的扩展函数，声明在 `Title` 的超类、抽象类 `TagWithText` 中：

```kotlin
operator fun String.unaryPlus() {
    children.add(TextElement(this))
}
```

这里的前缀 `+` 将字符串包装为 `TextElement` 实例并添加到 `children` 集合中。这样，文本也成了标签树中的节点。

所有这些都定义在 `com.example.html` 包中，该包在上述构建器示例的顶部导入。
在最后一节，你可以阅读该包的完整定义。

## 作用域控制：`@DslMarker` {id=scope-control}

使用领域特定语言（DSL）时，当前作用域内可调用的函数有时过多。默认情况下，在 Lambda 表达式内可以调用所有可用的[隐式接收者](lambdas.md#function-literals-with-receiver)的方法。这可能导致结构不合理，例如在 `head` 标签内又嵌套一个 `head` 标签。

```kotlin
html {
    head {
        head {} // 应该被禁止
    }
    // ...
}
```

这里应当只能直接调用最近的隐式接收者 `this@head` 的成员。`head()` 属于外层接收者 `this@html`，因此编译器应当拒绝对它的隐式调用。

Kotlin 提供了专门的机制来控制接收者的作用域。

要让编译器开始控制作用域，你只需要用相同的标记注解标注 DSL 中使用的所有接收者的类型。
例如，对于 HTML 构建器，你可以声明一个注解 `@HtmlTagMarker`：

```kotlin
@DslMarker
@Target(AnnotationTarget.CLASS)
annotation class HtmlTagMarker
```

一个带有 `@DslMarker` 注解的注解类被称为 DSL 标记。

`@Target` 注解限制了 `@HtmlTagMarker` 的适用位置。只有将 DSL 标记用于以下目标时，它才会影响作用域。

* 类型声明（`CLASS`），即用作 DSL 接收者的类或接口。
* 类型使用处（`TYPE`），例如函数类型签名中的接收者类型。
* 类型别名（`TYPEALIAS`），即展开后为 DSL 接收者类型的别名。

将 DSL 标记用于函数、属性等其他目标不会影响作用域。

> 有关 DSL 标记的工作原理，详见相应的 [Kotlin 演进与改进提案（KEEP）](https://github.com/Kotlin/KEEP/blob/main/notes/0005-dsl-marker.md)。
>
{style="note"}

在这个 DSL 中，所有标签类都继承自 `Tag`。只需用 `@HtmlTagMarker` 标注这个超类，Kotlin 编译器就会将它的所有子类视为带有同一标记：

```kotlin
@HtmlTagMarker
abstract class Tag(val name: String) { ... }
```

你不需要为 `HTML` 或 `Head` 类添加 `@HtmlTagMarker` 注解，因为它们的超类已经被注解过了：

```kotlin
class HTML() : Tag("html") { ... }

class Head() : Tag("head") { ... }
```

添加了这个注解后，Kotlin 编译器就知道哪些隐式接收者属于同一个 DSL，并且只允许调用最近接收者的成员：

```kotlin
html {
    head {
        head { } // 错误：外部接收者的成员
    }
    // ...
}
```

注意，仍然可以调用外部接收者的成员，但需要显式指定该接收者：

```kotlin
html {
    head {
        this@html.head { } // 可行
    }
    // ...
}
```

你也可以直接用 DSL 标记注解标注[函数类型](lambdas.md#function-types)。为此，需要在注解目标中包含 `AnnotationTarget.TYPE`：

```kotlin
@DslMarker
@Target(AnnotationTarget.CLASS, AnnotationTarget.TYPE)
annotation class HtmlTagMarker
```

现在就可以用这个标记标注函数类型了。最常见的用法是标注带接收者的 Lambda 表达式的类型。例如：

```kotlin
fun html(init: @HtmlTagMarker HTML.() -> Unit): HTML { ... }

fun HTML.head(init: @HtmlTagMarker Head.() -> Unit): Head { ... }

fun Head.title(init: @HtmlTagMarker Title.() -> Unit): Title { ... }
```

调用这些函数时，要在带标记的 Lambda 表达式中访问外层接收者，就必须显式指定该接收者：

```kotlin
html {
    head {
        title {
            // 这里对外部接收者（title、head 或其他函数）的访问受到限制
        }
    }
}
```

在 Lambda 表达式中，同一 DSL 的多个接收者里，只有最近的接收者的成员和扩展可以直接访问。这样可以避免意外调用外层作用域中的函数。

如果同一作用域内，隐式接收者的成员与通过[上下文参数](context-parameters.md)提供的声明同名，上下文参数就会遮蔽隐式接收者，编译器会发出警告。

要明确指定调用目标，可以用 `this` 调用接收者的成员，或用 `contextOf<T>()` 获取上下文中的值，再调用它的成员。

```kotlin
interface HtmlTag {
    fun setAttribute(name: String, value: String)
}

// Declares a top-level function with the same name,
// which is available through a context parameter
context(tag: HtmlTag)
fun setAttribute(name: String, value: String) { tag.setAttribute(name, value) }

fun test(head: HtmlTag, extraInfo: HtmlTag) {
    with(head) {
        // Introduces a context value of the same type in an inner scope
        context(extraInfo) {
            // Reports a warning:
            // Uses an implicit receiver shadowed by a context parameter
            setAttribute("user", "1234")

            // Calls the receiver's member explicitly
            this.setAttribute("user", "1234")

            // Calls the context declaration explicitly
            contextOf<HtmlTag>().setAttribute("user", "1234")
        }
    }
}
```

### com.example.html 包的完整定义 {id=full-definition-of-the-comexamplehtml-package}

以下是 `com.example.html` 包的定义，仅包含上述示例用到的元素。它大量使用[扩展函数](extensions.md)和[带接收者的 Lambda 表达式](lambdas.md#function-literals-with-receiver)来构建 HTML 树。

```kotlin
package com.example.html

interface Element {
    fun render(builder: StringBuilder, indent: String)
}

class TextElement(val text: String) : Element {
    override fun render(builder: StringBuilder, indent: String) {
        builder.append("$indent$text\n")
    }
}

@DslMarker
@Target(AnnotationTarget.CLASS, AnnotationTarget.TYPE)
annotation class HtmlTagMarker

@HtmlTagMarker
abstract class Tag(val name: String) : Element {
    val children = arrayListOf<Element>()
    val attributes = hashMapOf<String, String>()

    protected fun <T : Element> initTag(tag: T, init: T.() -> Unit): T {
        tag.init()
        children.add(tag)
        return tag
    }

    override fun render(builder: StringBuilder, indent: String) {
        builder.append("$indent<$name${renderAttributes()}>\n")
        for (c in children) {
            c.render(builder, indent + "  ")
        }
        builder.append("$indent</$name>\n")
    }

    private fun renderAttributes(): String {
        val builder = StringBuilder()
        for ((attr, value) in attributes) {
            builder.append(" $attr=\"$value\"")
        }
        return builder.toString()
    }

    override fun toString(): String {
        val builder = StringBuilder()
        render(builder, "")
        return builder.toString()
    }
}

abstract class TagWithText(name: String) : Tag(name) {
    operator fun String.unaryPlus() {
        children.add(TextElement(this))
    }
}

class HTML : TagWithText("html") {
    fun head(init: Head.() -> Unit) = initTag(Head(), init)

    fun body(init: Body.() -> Unit) = initTag(Body(), init)
}

class Head : TagWithText("head") {
    fun title(init: Title.() -> Unit) = initTag(Title(), init)
}

class Title : TagWithText("title")

abstract class BodyTag(name: String) : TagWithText(name) {
    fun b(init: B.() -> Unit) = initTag(B(), init)
    fun p(init: P.() -> Unit) = initTag(P(), init)
    fun h1(init: H1.() -> Unit) = initTag(H1(), init)
    fun a(href: String, init: A.() -> Unit) {
        val a = initTag(A(), init)
        a.href = href
    }
}

class Body : BodyTag("body")
class B : BodyTag("b")
class P : BodyTag("p")
class H1 : BodyTag("h1")

class A : BodyTag("a") {
    var href: String
        get() = attributes["href"]!!
        set(value) {
            attributes["href"] = value
        }
}

fun html(init: HTML.() -> Unit): HTML {
    val html = HTML()
    html.init()
    return html
}
```
