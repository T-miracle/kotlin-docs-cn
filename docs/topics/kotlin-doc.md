[//]: # (title: 用 KDoc 编写 Kotlin 代码文档)

**KDoc** 是用于编写 Kotlin 代码文档的语言，相当于 Java 的 Javadoc。KDoc 沿用 Javadoc 的块标签语法，并加以扩展以支持 Kotlin 特有的语言结构。行内标记则采用 Markdown 语法。

> Kotlin 文档引擎 Dokka 可以解析 KDoc 并生成多种格式的文档。
> 详情请参阅 [Dokka 文档](dokka-introduction.md)。
>
{style="note"}

## KDoc 语法 {id=kdoc-syntax}

与 Javadoc 一样，KDoc 注释以 `/**` 开头，以 `*/` 结尾。注释的每一行都可以用星号开头，行首的星号不计入注释内容。

按照惯例，文档的第一段（首个空行之前的文字）用于概述所描述的元素，后续段落提供详细说明。

每个块标签都要另起一行，以 `@` 字符开头。

下面的示例用 KDoc 为一个类编写文档：

```kotlin
/**
 * A group of *members*.
 *
 * This class has no useful logic; it's just a documentation example.
 *
 * @param T the type of a member in this group.
 * @property name the name of this group.
 * @constructor Creates an empty group.
 */
class Group<T>(val name: String) {
    /**
     * Adds a [member] to this group.
     * @return the new size of the group.
     */
    fun add(member: T): Int { ... }
}
```

### 块标签 {id=block-tags}

KDoc 目前支持以下块标签：

### @param _name_

描述函数的值参数，或类、属性、函数的类型形参。为了让参数名与说明文字更容易区分，可以用方括号括起参数名。以下两种写法等价：

```none
@param name description.
@param[name] description.
```

### @return

描述函数的返回值。

### @constructor

描述类的主构造函数。

### @receiver

描述扩展函数的接收者。

### @property _name_

描述类中具有指定名称的属性。对于在主构造函数中声明的属性，在属性定义前直接插入文档注释可能影响可读性，这时就可以使用该标签。

### @throws _class_, @exception _class_

描述方法可能抛出的异常。Kotlin 没有受检异常，因此无需列出所有可能抛出的异常。如果某种异常对类的使用者有参考价值，可以用这个标签加以说明。

### @sample _identifier_

将指定限定名对应的函数体嵌入当前元素的文档中，演示如何使用该元素。

### @see _identifier_

在文档的 **See also**（另请参阅）部分添加指向指定类或方法的链接。

### @author

指明该元素的作者。

### @since

指明首次引入该元素的软件版本。

### @suppress

从生成的文档中排除该元素。对于必须对外可见、但不属于模块正式 API 的元素，可以使用这个标签。

> KDoc 不支持 `@deprecated` 标签。请使用 [`@Deprecated`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-deprecated/) 注解。
>
{style="note"}

## 行内标记 {id=inline-markup}

KDoc 的行内标记采用常规 [Markdown](https://daringfireball.net/projects/markdown/syntax) 语法，并额外提供了链接到其他代码元素的简写语法。

### 指向代码元素的链接 {id=links-to-elements}

要链接到另一个元素（类、方法、属性或参数），只需用方括号括起元素名：

```none
Use the method [foo] for this purpose.
```

要自定义链接文本，请在元素链接前再加一对方括号，并在其中写入链接文本：

```none
Use [this method][foo] for this purpose.
```

元素链接中也可以使用限定名。与 Javadoc 不同，KDoc 始终用点号分隔限定名的各个部分，方法名前也一样：

```none
Use [kotlin.reflect.KClass.properties] to enumerate the properties of the class.
```

元素链接中的名称遵循与当前元素内部相同的名称解析规则。因此，如果当前文件已经导入某个名称，在 KDoc 注释中使用它时就无需再写出完全限定名。

KDoc 没有提供在链接中区分重载成员的语法。Kotlin 文档生成工具会将同一函数的所有重载放在同一页，因此链接无需指明具体的重载。

### 外部链接 {id=external-links}

添加外部链接时，使用常规 Markdown 语法：

```none
For more information about KDoc syntax, see [KDoc](<example-URL>).
```

## 下一步 {id=what-s-next}

学习使用 Kotlin 文档生成工具 [Dokka](dokka-introduction.md)。
