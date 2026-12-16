[//]: # (title: Kotlin JVM 元数据处理库)

<primary-label ref="advanced"/>

[`kotlin-metadata-jvm`](https://github.com/JetBrains/kotlin/tree/master/libraries/kotlinx-metadata/jvm) 库提供了读取、修改和生成 Kotlin/JVM 类元数据的工具。元数据存储在 `.class` 文件的 [`@Metadata`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-metadata/) 注解中。[`kotlin-reflect`](reflection.md) 等库和工具借助这些元数据，在运行时检查 Kotlin 特有的属性、函数和类等语言结构。

> `kotlin-reflect` 依赖元数据在运行时获取 Kotlin 类特有的信息。
> 如果元数据与 `.class` 文件的实际内容不一致，反射操作就可能产生错误结果。
> 
{style="warning"}

还可以用该库检查声明的可见性、继承和重写限制（modality）等信息，或生成元数据并将其嵌入 `.class` 文件。

## 将库添加到项目中 {id=add-the-library-to-your-project}

根据项目所用的构建工具，添加对应的依赖配置即可引入 `kotlin-metadata-jvm` 库。

> `kotlin-metadata-jvm` 与 Kotlin 编译器和标准库采用相同的版本号。
> 请确保使用的库版本与项目中的 Kotlin 版本一致。
> 
{style="note"}

### Gradle

在 `build.gradle(.kts)` 文件中添加以下依赖：

<tabs group="build-tool">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
repositories {
    mavenCentral()
}

dependencies {
    implementation("org.jetbrains.kotlin:kotlin-metadata-jvm:%kotlinVersion%")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
repositories {
    mavenCentral()
}

dependencies {
    implementation 'org.jetbrains.kotlin:kotlin-metadata-jvm:%kotlinVersion%'
}
```
</tab>
</tabs>

### Maven

在 `pom.xml` 文件中添加以下依赖：

```xml
<project>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-metadata-jvm</artifactId>
            <version>%kotlinVersion%</version>
        </dependency>
    </dependencies>
    ...
</project>
```


## 读取和解析元数据 {id=read-and-parse-metadata}

`kotlin-metadata-jvm` 库可以从 Kotlin 编译生成的 `.class` 文件中提取类名、可见性和签名等结构化信息，适合需要分析已编译的 Kotlin 声明的项目。例如，[二进制兼容性验证器（BCV）](https://github.com/Kotlin/binary-compatibility-validator)就通过 `kotlin-metadata-jvm` 输出公开 API 的声明。

要查看 Kotlin 类的元数据，可以先通过反射从已编译的类中获取 `@Metadata` 注解：

```kotlin
fun main() {
    // Specifies the fully qualified name of the class
    val clazz = Class.forName("org.example.SampleClass")

    // Retrieves the @Metadata annotation
    val metadata = clazz.getAnnotation(Metadata::class.java)

    // Checks if the metadata is present
    if (metadata != null) {
        println("This is a Kotlin class with metadata.")
    } else {
        println("This is not a Kotlin class.")
    }
}
```

获取 `@Metadata` 注解后，可以用 [`readLenient()`](https://kotlinlang.org/api/kotlinx-metadata-jvm/kotlin-metadata-jvm/kotlin.metadata.jvm/-kotlin-class-metadata/-companion/read-lenient.html) 或 [`readStrict()`](https://kotlinlang.org/api/kotlinx-metadata-jvm/kotlin-metadata-jvm/kotlin.metadata.jvm/-kotlin-class-metadata/-companion/read-strict.html) 函数进行解析。这两个函数都由 [`KotlinClassMetadata`](https://kotlinlang.org/api/kotlinx-metadata-jvm/kotlin-metadata-jvm/kotlin.metadata.jvm/-kotlin-class-metadata/) API 提供，能提取类或文件的详细信息，但适用的兼容性要求不同：

* `readLenient()` 用于读取元数据，也能读取较新版本的 Kotlin 编译器生成的元数据。通过此函数读取的元数据不能修改或写回。
* `readStrict()` 适用于需要修改并写回元数据的情况。它只处理项目完全支持的 Kotlin 编译器版本生成的元数据。

  > [`JvmMetadataVersion.LATEST_STABLE_SUPPORTED`](https://kotlinlang.org/api/kotlinx-metadata-jvm/kotlin-metadata-jvm/kotlin.metadata.jvm/-jvm-metadata-version/-companion/-l-a-t-e-s-t_-s-t-a-b-l-e_-s-u-p-p-o-r-t-e-d.html) 对应项目所用库支持的最新 Kotlin 稳定版本。`readStrict()` 最多还可读取再高一个版本的元数据格式。
  > 例如，如果项目依赖 `kotlin-metadata-jvm:2.1.0`，`readStrict()` 最多可以处理 Kotlin `2.2.x` 的元数据。超出这个范围时，函数会报错，以免错误处理未知格式。
    > 
  > 更多信息请参阅 [Kotlin Metadata 的 GitHub 仓库](https://github.com/JetBrains/kotlin/blob/master/libraries/kotlinx-metadata/jvm/ReadMe.md#detailed-explanation)。
    >
    {style="note"}

解析元数据后，`KotlinClassMetadata` 实例会提供类级或文件级声明的结构化信息。
对于类，可以通过 [`kmClass`](https://kotlinlang.org/api/kotlinx-metadata-jvm/kotlin-metadata-jvm/kotlin.metadata.jvm/-kotlin-class-metadata/-class/km-class.html) 属性分析类名、函数、属性和可见性等详细信息。
对于文件级声明，`kmPackage` 属性表示相应的元数据，其中包含 Kotlin 编译器生成的文件门面中的顶层函数和属性。

下例演示如何用 `readLenient()` 解析元数据、用 `kmClass` 分析类的详细信息，以及用 `kmPackage` 获取文件级声明：

```kotlin
// Imports the necessary libraries
import kotlin.metadata.jvm.*
import kotlin.metadata.*

fun main() {
    // Specifies the fully qualified class name
    val className = "org.example.SampleClass"

    try {
        // Retrieves the class object for the specified name
        val clazz = Class.forName(className)

        // Retrieves the @Metadata annotation
        val metadataAnnotation = clazz.getAnnotation(Metadata::class.java)
        if (metadataAnnotation != null) {
            println("Kotlin Metadata found for class: $className")

            // Parses metadata using the readLenient() function
            val metadata = KotlinClassMetadata.readLenient(metadataAnnotation)
            when (metadata) {
                is KotlinClassMetadata.Class -> {
                    val kmClass = metadata.kmClass
                    println("Class name: ${kmClass.name}")

                    // Iterates over functions and checks visibility
                    kmClass.functions.forEach { function ->
                        val visibility = function.visibility
                        println("Function: ${function.name}, Visibility: $visibility")
                    }
                }
                is KotlinClassMetadata.FileFacade -> {
                    val kmPackage = metadata.kmPackage

                    // Iterates over functions and checks visibility
                    kmPackage.functions.forEach { function ->
                        val visibility = function.visibility
                        println("Function: ${function.name}, Visibility: $visibility")
                    }
                }
                else -> {
                    println("Unsupported metadata type: $metadata")
                }
            }
        } else {
            println("No Kotlin Metadata found for class: $className")
        }
    } catch (e: ClassNotFoundException) {
        println("Class not found: $className")
    } catch (e: Exception) {
        println("Error processing metadata: ${e.message}")
        e.printStackTrace()
    }
}
```

### 读写元数据中的注解 {id=write-and-read-annotations-in-metadata}

Kotlin 会将注解同时存储在字节码和 Kotlin 元数据中。通过 `kotlin-metadata-jvm` 库读写注解时，操作的是注解在元数据中的表示。

> 从 Kotlin 2.4.0 起，Kotlin 才会将注解存入元数据。检查用更早版本编译的类文件时，元数据中没有这些注解。
>
{style="note"}

修改元数据中的注解时，请确保它们与字节码中的注解保持一致。否则，依赖反射或字节码分析的工具可能会得到与读取 Kotlin 元数据的工具不同的结果。

`kotlin-metadata-jvm` 库提供以下用于访问注解的 API：

* `KmClass.annotations`
* `KmFunction.annotations`
* `KmProperty.annotations`
* `KmConstructor.annotations`
* `KmPropertyAccessorAttributes.annotations`
* `KmValueParameter.annotations`
* `KmFunction.extensionReceiverAnnotations`
* `KmProperty.extensionReceiverAnnotations`
* `KmProperty.backingFieldAnnotations`
* `KmProperty.delegateFieldAnnotations`
* `KmEnumEntry.annotations`

以下示例从 Kotlin 元数据中读取注解：

```kotlin
import kotlin.metadata.ExperimentalAnnotationsInMetadata
import kotlin.metadata.jvm.KotlinClassMetadata

annotation class Label(val value: String)

@Label("Message class")
class Message

fun main() {
    val metadata = Message::class.java.getAnnotation(Metadata::class.java)
    val kmClass = (KotlinClassMetadata.readStrict(metadata) as KotlinClassMetadata.Class).kmClass
    println(kmClass.annotations)
    // [@Label(value = StringValue("Message class"))]
}
```

### 从字节码中提取元数据 {id=extract-metadata-from-bytecode}

除了使用反射，还可以通过 [ASM](https://asm.ow2.io/) 等字节码处理框架直接从字节码中提取元数据。

具体步骤如下：

1. 使用 ASM 库中的 `ClassReader` 类读取 `.class` 文件的字节码。该类处理编译后的文件，将类的结构信息填入 `ClassNode` 对象。
2. 从 `ClassNode` 对象中提取 `@Metadata` 注解。下例使用自定义扩展函数 `findAnnotation()` 完成此操作。
3. 使用 `KotlinClassMetadata.readLenient()` 函数解析提取的元数据。
4. 通过 `kmClass` 和 `kmPackage` 属性检查解析后的元数据。

例如：

```kotlin
// Imports the necessary libraries
import kotlin.metadata.jvm.*
import kotlin.metadata.*
import org.objectweb.asm.*
import org.objectweb.asm.tree.*
import java.io.File

// Checks if an annotation refers to a specific name
fun AnnotationNode.refersToName(name: String) =
    desc.startsWith('L') && desc.endsWith(';') && desc.regionMatches(1, name, 0, name.length)

// Retrieves annotation values by key
private fun List<Any>.annotationValue(key: String): Any? {
    for (index in (0 until size / 2)) {
        if (this[index * 2] == key) {
            return this[index * 2 + 1]
        }
    }
    return null
}

// Defines a custom extension function to locate an annotation by its name in a ClassNode
fun ClassNode.findAnnotation(annotationName: String, includeInvisible: Boolean = false): AnnotationNode? {
    val visible = visibleAnnotations?.firstOrNull { it.refersToName(annotationName) }
    if (!includeInvisible) return visible
    return visible ?: invisibleAnnotations?.firstOrNull { it.refersToName(annotationName) }
}

// Operator to simplify retrieving annotation values
operator fun AnnotationNode.get(key: String): Any? = values.annotationValue(key)

// Extracts Kotlin metadata from a class node
fun ClassNode.readMetadataLenient(): KotlinClassMetadata? {
    val metadataAnnotation = findAnnotation("kotlin/Metadata", false) ?: return null
    @Suppress("UNCHECKED_CAST")
    val metadata = Metadata(
        kind = metadataAnnotation["k"] as Int?,
        metadataVersion = (metadataAnnotation["mv"] as List<Int>?)?.toIntArray(),
        data1 = (metadataAnnotation["d1"] as List<String>?)?.toTypedArray(),
        data2 = (metadataAnnotation["d2"] as List<String>?)?.toTypedArray(),
        extraString = metadataAnnotation["xs"] as String?,
        packageName = metadataAnnotation["pn"] as String?,
        extraInt = metadataAnnotation["xi"] as Int?
    )
    return KotlinClassMetadata.readLenient(metadata)
}

// Converts a file to a ClassNode for bytecode inspection
fun File.toClassNode(): ClassNode {
    val node = ClassNode()
    this.inputStream().use { ClassReader(it).accept(node, ClassReader.SKIP_CODE) }
    return node
}

fun main() {
    val classFilePath = "build/classes/kotlin/main/org/example/SampleClass.class"
    val classFile = File(classFilePath)

    // Reads the bytecode and processes it into a ClassNode object
    val classNode = classFile.toClassNode()

    // Locates the @Metadata annotation and reads it leniently
    val metadata = classNode.readMetadataLenient()
    if (metadata != null && metadata is KotlinClassMetadata.Class) {
        // Inspects the parsed metadata
        val kmClass = metadata.kmClass

        // Prints class details
        println("Class name: ${kmClass.name}")
        println("Functions:")
        kmClass.functions.forEach { function ->
            println("- ${function.name}, Visibility: ${function.visibility}")
        }
    }
}
```

## 修改元数据 {id=modify-metadata}

使用 [ProGuard](https://github.com/Guardsquare/proguard) 等工具精简和优化字节码时，工具可能会从 `.class` 文件中移除某些声明。ProGuard 会自动更新元数据，使其与修改后的字节码保持一致。

如果你正在开发以类似方式修改 Kotlin 字节码的自定义工具，就需要自行确保元数据同步更新。借助 `kotlin-metadata-jvm` 库，你可以更新声明、调整属性和移除特定元素。

例如，如果使用 JVM 工具从 Java 类文件中删除私有方法，还必须从 Kotlin 元数据中删除相应的私有函数，以保持两者一致：

1. 使用 `readStrict()` 函数解析元数据，将 `@Metadata` 注解加载为结构化的 `KotlinClassMetadata` 对象。
2. 直接在 `kmClass` 或其他元数据结构中修改元数据，例如筛选函数或更改属性。
3. 使用 [`write()`](https://kotlinlang.org/api/kotlinx-metadata-jvm/kotlin-metadata-jvm/kotlin.metadata.jvm/-kotlin-class-metadata/write.html) 函数将修改后的元数据编码为新的 `@Metadata` 注解。

下例从类的元数据中移除私有函数：

```kotlin
// Imports the necessary libraries
import kotlin.metadata.jvm.*
import kotlin.metadata.*

fun main() {
    // Specifies the fully qualified class name
    val className = "org.example.SampleClass"

    try {
        // Retrieves the class object for the specified name
        val clazz = Class.forName(className)

        // Retrieves the @Metadata annotation
        val metadataAnnotation = clazz.getAnnotation(Metadata::class.java)
        if (metadataAnnotation != null) {
            println("Kotlin Metadata found for class: $className")

            // Parses metadata using the readStrict() function
            val metadata = KotlinClassMetadata.readStrict(metadataAnnotation)
            if (metadata is KotlinClassMetadata.Class) {
                val kmClass = metadata.kmClass

                // Removes private functions from the class metadata
                kmClass.functions.removeIf { it.visibility == Visibility.PRIVATE }
                println("Removed private functions. Remaining functions: ${kmClass.functions.map { it.name }}")

                // Serializes the modified metadata back
                val newMetadata = metadata.write()
                // After modifying the metadata, you need to write it into the class file
                // To do so, you can use a bytecode manipulation framework such as ASM
                
                println("Modified metadata: ${newMetadata}")
            } else {
                println("The metadata is not a class.")
            }
        } else {
            println("No Kotlin Metadata found for class: $className")
        }
    } catch (e: ClassNotFoundException) {
        println("Class not found: $className")
    } catch (e: Exception) {
        println("Error processing metadata: ${e.message}")
        e.printStackTrace()
    }
}
```

> 也可以使用 [`transform()`](https://kotlinlang.org/api/kotlinx-metadata-jvm/kotlin-metadata-jvm/kotlin.metadata.jvm/-kotlin-class-metadata/-companion/transform.html) 函数，无需分别调用 `readStrict()` 和 `write()`。
> 该函数会解析元数据，通过 Lambda 应用转换，然后自动写回修改后的元数据。
> 
{style="tip"}

## 从头创建元数据 {id=create-metadata-from-scratch}

使用 `kotlin-metadata-jvm` 库从头为 Kotlin 类文件创建元数据的步骤如下：

1. 根据要生成的元数据类型，创建 `KmClass`、`KmPackage` 或 `KmLambda` 的实例。
2. 为实例添加类名、可见性、构造函数和函数签名等信息。

   > 设置属性时，可以用 `apply()` [作用域函数](scope-functions.md)减少样板代码。
    >
    {style="tip"}

3. 用该实例创建 `KotlinClassMetadata` 对象，以便生成 `@Metadata` 注解。
4. 指定元数据版本，例如 `JvmMetadataVersion.LATEST_STABLE_SUPPORTED`，并设置标志位。没有标志时用 `0`，必要时也可从现有文件复制标志位。
5. 使用 [ASM](https://asm.ow2.io/) 中的 `ClassWriter` 类，将 `kind`、`data1` 和 `data2` 等元数据字段嵌入 `.class` 文件。

以下示例演示如何为一个简单的 Kotlin 类创建元数据：

```kotlin
// Imports the necessary libraries
import kotlin.metadata.*
import kotlin.metadata.jvm.*
import org.objectweb.asm.*

fun main() {
    // Creates a KmClass instance
    val klass = KmClass().apply {
        name = "Hello"
        visibility = Visibility.PUBLIC
        constructors += KmConstructor().apply {
            visibility = Visibility.PUBLIC
            signature = JvmMethodSignature("<init>", "()V")
        }
        functions += KmFunction("hello").apply {
            visibility = Visibility.PUBLIC
            returnType = KmType().apply {
                classifier = KmClassifier.Class("kotlin/String")
            }
            signature = JvmMethodSignature("hello", "()Ljava/lang/String;")
        }
    }

    // Serializes a KotlinClassMetadata.Class instance, including the version and flags, into a @kotlin.Metadata annotation
    val annotationData = KotlinClassMetadata.Class(
        klass, JvmMetadataVersion.LATEST_STABLE_SUPPORTED, 0
    ).write()

    // Generates a .class file with ASM
    val classBytes = ClassWriter(0).apply {
        visit(Opcodes.V1_6, Opcodes.ACC_PUBLIC, "Hello", null, "java/lang/Object", null)
        // Writes @kotlin.Metadata instance to the .class file
        visitAnnotation("Lkotlin/Metadata;", true).apply {
            visit("mv", annotationData.metadataVersion)
            visit("k", annotationData.kind)
            visitArray("d1").apply {
                annotationData.data1.forEach { visit(null, it) }
                visitEnd()
            }
            visitArray("d2").apply {
                annotationData.data2.forEach { visit(null, it) }
                visitEnd()
            }
            visitEnd()
        }
        visitEnd()
    }.toByteArray()

    // Writes the generated .class file to disk
    java.io.File("Hello.class").writeBytes(classBytes)

    println("Metadata and .class file created successfully.")
}
```

> 更详细的示例见 [Kotlin Metadata JVM 的 GitHub 仓库](https://github.com/JetBrains/kotlin/blob/50331fb1496378c82c862db04af597e4198ec645/libraries/kotlinx-metadata/jvm/test/kotlin/metadata/test/MetadataSmokeTest.kt#L43)。
> 
{style="tip"}

## 下一步 {id=what-s-next}

* [查阅 Kotlin Metadata JVM 库的 API 参考](https://kotlinlang.org/api/kotlinx-metadata-jvm/)。
* [浏览 Kotlin Metadata JVM 的 GitHub 仓库](https://github.com/JetBrains/kotlin/tree/master/libraries/kotlinx-metadata/jvm)。
* [了解模块元数据以及如何处理 `.kotlin_module` 文件](https://github.com/JetBrains/kotlin/blob/master/libraries/kotlinx-metadata/jvm/ReadMe.md#module-metadata)。
