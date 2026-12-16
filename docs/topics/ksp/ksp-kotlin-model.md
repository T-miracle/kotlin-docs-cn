[//]: # (title: KSP 如何为 Kotlin 代码建模)

<web-summary>了解 KSP API 如何将 Kotlin 源代码表示为符号层次结构，
以及如何避免开销过大的分析。</web-summary>

KSP 将源代码表示为符号层次结构。处理器可以遍历该结构，查看源代码中的声明、
类型、注解及其他元素。
以下面的顶层函数为例。

```kotlin
import com.example.annotations.HelloWorldAnnotation

@HelloWorldAnnotation
fun main() {
    helloWorld()
}
```

KSP 使用以下符号层次结构表示该函数。

```text
KSFile: packageName = "" (root package)
└── declarations
    └── KSFunctionDeclaration: main
        ├── simpleName = "main"
        ├── qualifiedName = "main"
        ├── parentDeclaration = null
        ├── functionKind = TOP_LEVEL
        ├── annotations
        │   └── KSAnnotation: @HelloWorldAnnotation
        │       ├── shortName = "HelloWorldAnnotation"
        │       └── annotationType: KSTypeReference
        │           └── resolve().declaration.qualifiedName
        │               → com.example.annotations.HelloWorldAnnotation
        ├── parameters = []
        ├── typeParameters = []
        ├── extensionReceiver = null
        └── returnType: KSTypeReference
            └── resolve() → kotlin.Unit, NOT_NULL
```

层次结构中的 `resolve()` 调用表示完整的类型解析。直接查看源码中写出的类型引用无需分析上下文，
但解析引用时，KSP 必须分析上下文并确定引用指向的类型。这些额外的分析
使类型解析成为 KSP API 中开销最大的操作之一。

## 类型解析 {id=type-resolution}

`KSAnnotation.annotationType` 和 `KSFunctionDeclaration.returnType` 等引用类型的属性会返回
`KSTypeReference`。有些属性（例如 `returnType`）的返回值可为空。处理器可以直接检查
这些引用，也可以解析它们，以获取有关底层类型的更多信息。

```kotlin
interface KSFunctionDeclaration : ... {
    val returnType: KSTypeReference?
    // ...
}

interface KSTypeReference : KSAnnotated, KSModifierListOwner {
    val element: KSReferenceElement?
    fun resolve(): KSType
}
```

`KSTypeReference` 表示尚未解析的类型。它保留类型在源代码中的语法形式，
包括注解和修饰符。它的 `element` 属性包含一个 `KSReferenceElement`，
用于表示 Kotlin 语法中对应的类型元素。

无需解析类型就可以检查 `KSReferenceElement`。最常见的引用元素有以下两种。

* `KSClassifierReference` 提供 `referencedName()` 等信息。
* `KSCallableReference` 提供 `receiverType`、`functionParameters` 和 `returnType` 等信息。

如果处理器生成的代码引用的类型与源代码相同，就无需解析这些类型。
处理器可以直接使用 `KSTypeReference` 提供的类型名称，生成语法形式相同的类型引用。
KSP 将生成的源文件加入编译过程，随后 Kotlin 编译器会将这些类型引用与其余源代码一起
进行解析和类型检查。

`KSTypeReference.resolve()` 将引用解析为 `KSType`，通过它可以访问
定义该类型的声明。

```kotlin
val ksTypeReference = functionDeclaration.returnType ?: return
val ksType: KSType = ksTypeReference.resolve()
val ksDeclaration: KSDeclaration = ksType.declaration
```

对于函数类型引用，大多数信息都可以直接从 `KSCallableReference` 获取。解析函数类型
会得到 `Function0`、`Function1` 等系列中的某个类型，通常无需这样做。不过，
类型解析有时能提供额外信息，例如确定函数对应的原型。

### 何时解析类型 {id=when-to-resolve-types}

类型解析是 KSP API 中开销最大的操作之一。为了减少不必要的解析，KSP 通常
不会隐式解析类型引用。如果处理器需要解析后的类型，请显式调用 `KSTypeReference.resolve()`。

尽可能在解析类型之前先检查 `KSReferenceElement`。例如，可以使用
`KSClassifierReference.referencedName()` 过滤掉与处理器无关的引用。

处理器是否需要解析类型，取决于它需要哪些信息。下面的示例用两种方式检查
同一组属性的类型，对比解析和不解析时的结果。示例使用以下顶层属性作为输入。

```kotlin
import java.sql.Date as SqlDate

val birthday: SqlDate? = null
val names: List<String> = emptyList()
```

处理器提供者将 `resolveTypes` 选项传给处理器，以选择要使用的方式。

```kotlin
import com.google.devtools.ksp.processing.*
import com.google.devtools.ksp.symbol.*

class TypeInventoryProcessor(
    private val logger: KSPLogger,
    private val resolveTypes: Boolean,
) : SymbolProcessor {

    override fun process(resolver: Resolver): List<KSAnnotated> {
        val deferred = mutableListOf<KSAnnotated>()

        // This example inspects only top-level properties.
        val properties = resolver.getAllFiles()
            .flatMap { it.declarations }
            .filterIsInstance<KSPropertyDeclaration>()

        for (property in properties) {
            val name = property.simpleName.asString()
            val reference = property.type

            if (!resolveTypes) {
                // Inspects the reference without explicitly resolving it.
                val element =
                    reference.element as? KSClassifierReference ?: continue

                logger.info(
                    "$name: writtenName=${element.referencedName()}, " +
                        "arguments=${element.typeArguments.size}",
                    property,
                )
            } else {
                // Resolves the reference once, then reuses the resulting type.
                val type = reference.resolve()

                if (type.isError) {
                    deferred += property
                    continue
                }

                logger.info(
                    "$name: declaration=" +
                        "${type.declaration.qualifiedName?.asString()}, " +
                        "nullability=${type.nullability}",
                    property,
                )
            }
        }
        return deferred
    }
}
```

当 `resolveTypes = false` 时，输出如下。

```text
birthday: writtenName=SqlDate, arguments=0
names: writtenName=List, arguments=1
```

当 `resolveTypes = true` 时，输出如下。

```text
birthday: declaration=java.sql.Date, nullability=NULLABLE
names: declaration=kotlin.collections.List, nullability=NOT_NULL
```

不解析类型时，处理器可以查看类型名和类型实参等语法信息。例如，
处理器会按源码中的写法处理导入别名 `SqlDate`。解析后，处理器还可以访问
类型的语义信息，例如声明的完全限定名和类型的可空性。

## KSP 模型参考 {id=ksp-model-reference}

下图展示了 KSP API 中主要类型之间的关系。

![KSP 2 模型的完整类图。](ksp-class-diagram.svg){thumbnail="true" width="700" thumbnail-same-file="true"}

> [查看原尺寸图](https://kotlinlang.org/docs/images/ksp-class-diagram.svg)。
>
{style="tip"}

完整的 API 定义请参阅 KSP GitHub 仓库中的 [KSP API 源代码](https://github.com/google/ksp/tree/main/api/src/main/kotlin/com/google/devtools/ksp/symbol/)。

## 另请参阅 {id=see-also}

* 阅读 [KSP 入门](ksp-quickstart.md)，了解如何在项目中添加处理器或创建自己的处理器。
* 查阅
  [Java 注解处理与 KSP 对照表](ksp-reference.md)，查找 Java 注解处理 API 在 KSP 中的对应项。
* 了解 KSP 如何跟踪类型解析，以[确定需要重新处理的文件](ksp-incremental.md#dirtiness-propagation)。
* 浏览 KSP 仓库中的[示例项目](https://github.com/google/ksp/tree/main/examples)。
* 在 Kotlin by JetBrains 的 YouTube 频道观看 [Kotlin 符号处理（KSP）](https://www.youtube.com/watch?v=bv-VyGM3HCY)
  视频。
