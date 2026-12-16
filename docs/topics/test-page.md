[//]: # (title: 测试页)

<web-summary>本页仅用于测试。</web-summary>

<no-index/>

<tldr>
   <p>这是一个带图片的内容块，取自<strong>Compose Multiplatform 入门</strong>教程。</p>
   <p><img src="icon-1-done.svg" width="20" alt="第一步"/> <a href="jvm-create-project-with-spring-boot.md">用 Kotlin 创建 Spring Boot 项目</a><br/>
      <img src="icon-2-done.svg" width="20" alt="第二步"/> <a href="jvm-spring-boot-add-data-class.md">为 Spring Boot 项目添加数据类</a><br/>
      <img src="icon-3.svg" width="20" alt="第三步"/> <strong>为 Spring Boot 项目添加数据库支持</strong><br/>
      <img src="icon-4-todo.svg" width="20" alt="第四步"/> 使用 Spring Data 的 CrudRepository 访问数据库<br/>
    </p>
</tldr>

## 同步选项卡 {id=synchronized-tabs}

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("kapt") version "1.9.23"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.kapt" version "1.9.23"
}
```

</tab>
</tabs>

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("plugin.noarg") version "1.9.23"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.plugin.noarg" version "1.9.23"
}
```

</tab>
</tabs>

## 章节 {id=sections}

### 默认折叠的章节 {id=collapsed-section initial-collapse-state="collapsed" collapsible="true"}

这段正文后面有一个代码块。

```kotlin
plugins {
    kotlin("plugin.noarg") version "1.9.23"
}
```

## 代码块 {id=codeblocks}

普通代码块：

```kotlin
    import java.util.*

@Service
class MessageService(val db: MessageRepository) {
    fun findMessages(): List<Message> = db.findAll().toList()

    fun findMessageById(id: String): List<Message> = db.findById(id).toList()

    fun save(message: Message) {
        db.save(message)
    }

    fun <T : Any> Optional<out T>.toList(): List<T> =
        if (isPresent) listOf(get()) else emptyList()
}
```

### 可展开的代码块 {id=expandable-codeblock}

```kotlin
package com.example.demo

import org.springframework.boot.autoconfigure.SpringBootApplication
import org.springframework.boot.runApplication
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@SpringBootApplication
class DemoApplication

fun main(args: Array<String>) {
    runApplication<DemoApplication>(*args)
}

@RestController
class MessageController {
    @GetMapping("/")
    fun index(@RequestParam("name") name: String) = "Hello, $name!"
}
```
{initial-collapse-state="collapsed" collapsible="true"}

### 可运行的代码块 {id=runnable-codeblock}

```kotlin
data class User(val name: String, val id: Int)

fun main() {
    val user = User("Alex", 1)
    
    //sampleStart
    // Automatically uses toString() function so that output is easy to read
    println(user)            
    // User(name=Alex, id=1)
    //sampleEnd
}
```
{kotlin-runnable="true"}

## 表格 {id=tables}

### Markdown 表格 {id=markdown-table}

| 原始类型数组 | 对应的 Java 类型 |
|---------------------------------------------------------------------------------------|--------------------|
| [`BooleanArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-boolean-array/) | `boolean[]`        |
| [`ByteArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-byte-array/)       | `byte[]`           |
| [`CharArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-char-array/)       | `char[]`           |
| [`DoubleArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-double-array/)   | `double[]`         |
| [`FloatArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-float-array/)     | `float[]`          |
| [`IntArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-int-array/)         | `int[]`            |
| [`LongArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-long-array/)       | `long[]`           |
| [`ShortArray`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-short-array/)     | `short[]`          |

### XML 表格 {id=xml-table}

<table>
    <tr>
    <td><strong>上次修改时间</strong></td>
    <td><strong>2023 年 12 月</strong></td>
    </tr>
    <tr>
    <td><strong>下次更新时间</strong></td>
    <td><strong>2024 年 6 月</strong></td>
    </tr>
</table>

### 包含代码块的 XML 表格 {id=xml-table-with-codeblocks-inside}

简单表格：

<table>
    <tr>
    <td>之前</td>
    <td>现在</td>
    </tr>
    <tr>
<td>

```kotlin
kotlin {
    targets {
        configure(['windows',
            'linux']) {
        }
    }
}
```

</td>
<td>

```kotlin
kotlin {
    targets {
        configure([findByName('windows'),
            findByName('linux')]) {
        }
    }
}
```

</td>
    </tr>
</table>

结构较复杂的表格：

<table>
    <tr>
        <td></td>
    <td>之前</td>
    <td>现在</td>
    </tr>
    <tr>
    <td rowspan="2"><code>jvmMain</code> 编译单元的依赖项</td>
<td>

```kotlin
jvm<Scope>
```

</td>
<td>

```kotlin
jvmCompilation<Scope>
```

</td>
    </tr>
    <tr>
<td>

```kotlin
dependencies {
    add("jvmImplementation",
        "foo.bar.baz:1.2.3")
}
```

</td>
<td>

```kotlin
dependencies {
    add("jvmCompilationImplementation",
        "foo.bar.baz:1.2.3")
}
```

</td>
    </tr>
    <tr>
    <td><code>jvmMain</code> 源码集的依赖项</td>
<td colspan="2">

```kotlin
jvmMain<Scope>
```

</td>
    </tr>
    <tr>
    <td><code>jvmTest</code> 编译单元的依赖项</td>
<td>

```kotlin
jvmTest<Scope>
```

</td>
<td>

```kotlin
jvmTestCompilation<Scope>
```

</td>
    </tr>
    <tr>
    <td><code>jvmTest</code> 源码集的依赖项</td>
<td colspan="2">

```kotlin
jvmTest<Scope>
```

</td>
    </tr>
</table>

## 列表 {id=lists}

### 有序列表 {id=ordered-list}

1. 第一项
2. 第二项
3. 第三项
   1. 第三个条目的第一个子项
   2. 第三个条目的第二个子项
   3. 第三个条目的第三个子项
      1. 再嵌套一层的条目
4. 包含代码块的条目：

   ```kotlin
   jvmTest<Scope>
   ```

### 无序列表 {id=non-ordered-list}

* 第一项
* 第二项
* 第三项
  * 一个子项
  * 另一个子项
    * 再嵌套一层的条目
* 包含代码块的条目：

   ```kotlin
   jvmTest<Scope>
   ```

### 定义列表 {id=definition-list}

<deflist collapsible="true">
   <def title="可折叠条目 #1">
   <p><code>CrudRepository</code> 接口中的 <code>findById()</code> 函数返回 <code>Optional</code> 实例。为了统一返回类型，可以将找到的消息放进只有一个元素的 <code>List</code> 中。为此，需要在 <code>Optional</code> 有值时取出该值，再返回包含该值的列表。可以为 <code>Optional</code> 类型编写一个<a href="extensions.md#extension-functions">扩展函数</a>来实现。</p>
   <p>在 <code>Optional&lt;out T&gt;.toList()</code> 中，<code>toList()</code> 是 <code>Optional</code> 的扩展函数。扩展函数可以为已有类添加函数，特别适合扩展库中类的功能。</p>
   </def>
   <def title="可折叠条目 #2">
   <p><a href="https://docs.spring.io/spring-data/relational/reference/#jdbc.entity-persistence">这个函数</a>假定新对象在数据库中还没有 ID。因此，插入时 ID <b>应为 null</b>。</p>
   <p>如果 ID 不为 <i>null</i>，<code>CrudRepository</code> 就会认为数据库中已有该对象，执行<i>更新</i>而非<i>插入</i>操作。插入成功后，数据存储系统会生成 <code>id</code> 并写回 <code>Message</code> 实例。因此，应使用 <code>var</code> 声明 <code>id</code> 属性。</p>
      <p></p>
   </def>
</deflist>

### 简洁样式的定义列表 {id=clear-definition-list}

<deflist appearance="clear" collapsible="true">
<def title="可展开条目 #1">

这是一个不带编号的可展开条目。正文只有纯文本，以便单独测试组件的界面元素。

</def>
<def title="可展开条目 #2">

这是第二个可展开条目。展开它时，其他同级条目的状态应保持不变。

</def>
<def title="可展开条目 #3">

这是无编号列表中最后一个可展开条目。

</def>
</deflist>

### 带编号的简洁样式定义列表 {id=numbered-clear-definition-list}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="带编号的条目 #1">

这是自动编号为 1 的条目的说明。

</def>
<def title="带编号的条目 #2">

这是自动编号为 2 的条目的说明。

</def>
<def title="带编号的条目 #3">

这是自动编号为 3 的条目的说明。

</def>
<def title="带编号的条目 #4">

这是自动编号为 4 的条目的说明。

</def>
<def title="带编号的条目 #5">

这是自动编号为 5 的条目的说明。

</def>
<def title="带编号的条目 #6">

这是自动编号为 6 的条目的说明。

</def>
<def title="这是一个特意写得很长的条目标题，在较窄的视口中必须换成多行，以便检查自动生成的编号在标题换行后能否保持正确的悬挂缩进">

这是自动编号为 7 的条目的说明。

</def>
<def title="带编号的条目 #8">

这是自动编号为 8 的条目的说明。

</def>
<def title="带编号的条目 #9">

这是自动编号为 9 的条目的说明。

</def>
<def title="带编号的条目 #10">

这是自动编号为 10 的条目的说明。

</def>
<def title="带编号的条目 #11">

这是自动编号为 11 的条目的说明。

</def>
</deflist>

## 练习 {id=practice completion-point="true"}

<deflist appearance="clear" collapsible="true" numbered="true">
<def title="使用字符串模板打印问候语" id="test-page-practice-1">

补全代码，让程序将 `"Mary is 20 years old"` 打印到标准输出。

```kotlin
fun main() {
    val name = "Mary"
    val age = 20
    // Write your code here
}
```
{validate="false" kotlin-runnable="true" id="test-page-exercise-1"}

```kotlin
fun main() {
    val name = "Mary"
    val age = 20
    println("$name is $age years old")
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考解答" id="test-page-solution-1"}

</def>
<def title="检查两个结果是否相同" id="test-page-practice-2">

使用 `if` 判断两个结果是否相等。相等时打印 `You win :)`，否则打印 `You lose :(`。

> 这道练习中还嵌套了一条提示。展开内层的折叠列表时，练习本身应保持展开状态。
>
{style="tip"}

<deflist collapsible="true">
    <def title="提示">
        用相等运算符（<code>==</code>）比较结果。
    </def>
</deflist>

```kotlin
fun main() {
    val firstResult = 3
    val secondResult = 3
    // Write your code here
}
```
{validate="false" kotlin-runnable="true" id="test-page-exercise-2"}

```kotlin
fun main() {
    val firstResult = 3
    val secondResult = 3
    if (firstResult == secondResult)
        println("You win :)")
    else
        println("You lose :(")
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考解答" id="test-page-solution-2"}

</def>
<def title="过滤数字列表" id="test-page-practice-3">

使用 `filter()` 筛选列表，只打印其中的偶数。

```kotlin
fun main() {
    val numbers = listOf(1, 2, 3, 4, 5)
    println(numbers)
    // Write your code here
}
```
{validate="false" kotlin-runnable="true" id="test-page-exercise-3"}

```kotlin
fun main() {
    val numbers = listOf(1, 2, 3, 4, 5)
    println(numbers)
    println(numbers.filter { it % 2 == 0 })
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="参考解答" id="test-page-solution-3"}

</def>
</deflist>

## 文本元素 {id=text-elements}

* **粗体文本**
* _斜体文本_
* `行内代码`
* [页内锚点](#lists)
* [内部链接](roadmap.md)
* [外部链接](https://jetbrains.com)
* 表情符号 ❌✅🆕

## 变量 {id=variables}
* 变量用法示例：最新的 Kotlin 版本为 %kotlinVersion%

## 嵌入元素 {id=embedded-elements}

### YouTube 视频 {id=video-from-youtube}

<video src="https://www.youtube.com/v/Ol_96CHKqg8" title="Kotlin 1.9.20 新特性"/>

### 图片 {id=pictures}

普通图片（Markdown）：

![创建测试](create-test.png){width="700"}

普通图片（XML）：

<img src="multiplatform-web-wizard.png" alt="多平台项目创建向导" width="400"/>

行内图片：

![YouTrack](youtrack-logo.png){width=30}{type="joined"}

可缩放图片：

![类图](ksp-class-diagram.svg){thumbnail="true" width="700" thumbnail-same-file="true"}

按钮样式：

<a href="https://kmp.jetbrains.com">
   <img src="multiplatform-create-project-button.png" alt="创建项目" style="block"/>
</a>

## 提示框 {id=notes}

警告：

> kapt 编译器插件对 K2 的支持属于[实验性功能](components-stability.md)。
> 使用前需要显式选择加入（详见下文），且仅建议用于评估。
>
{style="warning"}

注意：

> 对于 Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX），只有部分 API 要求通过 `@ExperimentalForeignApi` 选择加入。遇到这种情况时，编译器会发出警告，提示你选择加入。
>
{style="note"}

提示：

> 对于 Kotlin/Native 随附的原生平台库（如 Foundation、UIKit 和 POSIX），只有部分 API 要求通过 `@ExperimentalForeignApi` 选择加入。遇到这种情况时，编译器会发出警告，提示你选择加入。
>
{style="tip"}
