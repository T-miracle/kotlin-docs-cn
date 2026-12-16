[//]: # (title: Kotlin 1.5.20 新特性)

<web-summary>阅读 Kotlin 1.5.20 发行说明，了解新的语言特性、Kotlin Multiplatform、JVM、Native 和 JS 的更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2021 年 6 月 24 日](releases.md#release-history)_

Kotlin 1.5.20 修复了在 1.5.0 新特性中发现的问题，并对工具做了多项改进。

可以阅读[发布公告](https://blog.jetbrains.com/kotlin/2021/06/kotlin-1-5-20-released/)或观看以下视频，了解主要变更：

<video src="https://www.youtube.com/v/SV8CgSXQe44" title="Kotlin 1.5.20"/>

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## Kotlin/JVM

Kotlin 1.5.20 在 JVM 平台上带来了以下更新：
* [通过 invokedynamic 拼接字符串](#string-concatenation-via-invokedynamic)
* [支持 JSpecify 可空性注解](#support-for-jspecify-nullness-annotations)
* [支持在 Kotlin 与 Java 混合模块中调用 Lombok 为 Java 生成的方法](#support-for-calling-java-s-lombok-generated-methods-within-modules-that-have-kotlin-and-java-code)

### 通过 invokedynamic 拼接字符串 {id=string-concatenation-via-invokedynamic}

当目标为 JVM 9 或更高版本时，Kotlin 1.5.20 会将字符串拼接编译为[动态调用](https://docs.oracle.com/javase/7/docs/technotes/guides/vm/multiple-language-support.html#invokedynamic)（`invokedynamic`），与新版 Java 保持一致。具体来说，它使用 [`StringConcatFactory.makeConcatWithConstants()`](https://docs.oracle.com/javase/9/docs/api/java/lang/invoke/StringConcatFactory.html#makeConcatWithConstants-java.lang.invoke.MethodHandles.Lookup-java.lang.String-java.lang.invoke.MethodType-java.lang.String-java.lang.Object...-) 拼接字符串。

要切换回早期版本通过 [`StringBuilder.append()`](https://docs.oracle.com/javase/9/docs/api/java/lang/StringBuilder.html#append-java.lang.String-) 拼接字符串的方式，请添加编译器选项 `-Xstring-concat=inline`。

了解如何在 [Gradle](gradle-compiler-options.md)、[Maven](maven-kotlin-compiler.md#specify-compiler-options) 和[命令行编译器](compiler-reference.md#compiler-options)中添加编译器选项。

### 支持 JSpecify 可空性注解 {id=support-for-jspecify-nullness-annotations}

Kotlin 编译器可以读取多种[可空性注解](java-interop.md#nullability-annotations)，将 Java 代码中的可空性信息传递给 Kotlin。1.5.20 新增了对 [JSpecify 项目](https://jspecify.dev/)的支持，该项目提供了一组统一的 Java 可空性标准注解。

使用 JSpecify 可以提供更详细的可空性信息，帮助 Kotlin 在与 Java 互操作时保持空安全。例如，可以为声明、包或模块的作用域设置默认可空性，也可以指定参数化的可空性。详情请参阅 [JSpecify 用户指南](https://jspecify.dev/docs/user-guide)。

以下示例展示了 Kotlin 如何处理 JSpecify 注解：

```java
// JavaClass.java
import org.jspecify.nullness.*;

@NullMarked
public class JavaClass {
  public String notNullableString() { return ""; }
  public @Nullable String nullableString() { return ""; }
}
```

```kotlin
// Test.kt
fun kotlinFun() = with(JavaClass()) {
  notNullableString().length // OK
  nullableString().length    // Warning: receiver nullability mismatch
}
```

在 1.5.20 中，根据 JSpecify 提供的信息检测到的所有可空性不匹配都会以警告形式报告。要在使用 JSpecify 时启用严格模式，将这些警告提升为错误，请使用编译器选项 `-Xjspecify-annotations=strict` 和 `-Xtype-enhancement-improvements-strict-mode`。
请注意，JSpecify 项目正在积极开发中，其 API 和实现随时可能发生重大变化。

[详细了解空安全和平台类型](java-interop.md#null-safety-and-platform-types)。

### 支持在 Kotlin 与 Java 混合模块中调用 Lombok 为 Java 生成的方法 {id=support-for-calling-java-s-lombok-generated-methods-within-modules-that-have-kotlin-and-java-code}

> Lombok 编译器插件处于[实验阶段](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-7112) 反馈。
>
{style="warning"}

Kotlin 1.5.20 引入了实验性的 [Lombok 编译器插件](lombok.md)。借助此插件，可以在 Kotlin 和 Java 混合模块中生成和使用 Java 的 [Lombok](https://projectlombok.org/) 声明。此版本中，Lombok 注解只在 Java 源码中生效，在 Kotlin 代码中使用时会被忽略。

该插件支持以下注解：
* `@Getter`, `@Setter`
* `@NoArgsConstructor`、`@RequiredArgsConstructor` 和 `@AllArgsConstructor`
* `@Data`
* `@With`
* `@Value`

我们会继续开发此插件。有关当前进展的详情，请参阅 [Lombok 编译器插件的 README 文件](https://github.com/JetBrains/kotlin/tree/master/plugins/lombok)。

目前我们没有支持 `@Builder` 注解的计划。如果你在 [YouTrack 中为 `@Builder` 投票](https://youtrack.jetbrains.com/issue/KT-46959)，我们会考虑增加支持。

[了解如何配置 Lombok 编译器插件](lombok.md#gradle)。

## Kotlin/Native

Kotlin/Native 1.5.20 带来了新功能预览和工具改进：

* [可选择将 KDoc 注释导出到生成的 Objective-C 头文件中](#opt-in-export-of-kdoc-comments-to-generated-objective-c-headers)
* [编译器错误修复](#compiler-bug-fixes)
* [提高 Array.copyInto() 在同一数组内复制时的性能](#improved-performance-of-array-copyinto-inside-one-array)

### 可选择将 KDoc 注释导出到生成的 Objective-C 头文件中 {id=opt-in-export-of-kdoc-comments-to-generated-objective-c-headers}

> 将 KDoc 注释导出到生成的 Objective-C 头文件中的功能处于[实验阶段](components-stability.md)，随时可能更改或移除。此功能需显式启用（详见下文），请仅用于评估。欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-38600) 反馈。
>
{style="warning"}

现在可以配置 Kotlin/Native 编译器，将 Kotlin 代码中的[文档注释（KDoc）](kotlin-doc.md)导出到生成的 Objective-C 框架中，让框架用户也能看到这些注释。

例如，以下 Kotlin 代码包含 KDoc 注释：

```kotlin
/**
 * Prints the sum of the arguments.
 * Properly handles the case when the sum doesn't fit in 32-bit integer.
 */
fun printSum(a: Int, b: Int) = println(a.toLong() + b)
```

生成的 Objective-C 头文件如下：

```objc
/**
 * Prints the sum of the arguments.
 * Properly handles the case when the sum doesn't fit in 32-bit integer.
 */
+ (void)printSumA:(int32_t)a b:(int32_t)b __attribute__((swift_name("printSum(a:b:)")));
```

此功能同样适用于 Swift。

要试用将 KDoc 注释导出到 Objective-C 头文件的功能，请使用 `-Xexport-kdoc` 编译器选项。在需要导出注释的 Gradle 项目的 `build.gradle(.kts)` 中添加以下内容：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget> {
        compilations.get("main").kotlinOptions.freeCompilerArgs += "-Xexport-kdoc"
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    targets.withType(org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget) {
        compilations.get("main").kotlinOptions.freeCompilerArgs += "-Xexport-kdoc"
    }
}
```

</tab>
</tabs>

欢迎通过这条 [YouTrack 工单](https://youtrack.jetbrains.com/issue/KT-38600)反馈。

### 编译器错误修复 {id=compiler-bug-fixes}

1.5.20 修复了 Kotlin/Native 编译器的多个错误。完整列表请参阅[变更日志](https://github.com/JetBrains/kotlin/releases/tag/v1.5.20)。

其中一项重要修复会影响兼容性。早期版本中，包含无效 UTF [代理对](https://en.wikipedia.org/wiki/Universal_Character_Set_characters#Surrogates)的字符串常量会在编译期间丢失其值。现在这些值会被保留。应用开发者可以放心更新到 1.5.20，现有应用不受影响。不过，使用 1.5.20 编译的库与早期版本的编译器不兼容。详情请参阅[这条 YouTrack 问题记录](https://youtrack.jetbrains.com/issue/KT-33175)。

### 提高 Array.copyInto() 在同一数组内复制时的性能 {id=improved-performance-of-array-copyinto-inside-one-array}

当 `Array.copyInto()` 的源数组和目标数组是同一个数组时，针对这一场景的内存管理优化可使复制速度最高达到原来的 20 倍，具体取决于复制的对象数量。

## Kotlin/JS

随着 1.5.20 的发布，我们也提供了一份指南，帮助你将项目迁移到 Kotlin/JS [基于 IR 的新后端](js-ir-compiler.md)。

### JS IR 后端迁移指南 {id=migration-guide-for-the-js-ir-backend}

新版 JS IR 后端迁移指南列出了迁移期间可能遇到的问题，并提供了解决方案。如果遇到指南未涵盖的问题，请通过[问题跟踪系统](http://kotl.in/issue)报告。

## Gradle

Kotlin 1.5.20 引入了以下特性，改善了 Gradle 的使用体验：

* [在 kapt 中缓存注解处理器的类加载器](#caching-for-annotation-processors-classloaders-in-kapt)
* [弃用 `kotlin.parallel.tasks.in.project` 构建属性](#deprecation-of-the-kotlin-parallel-tasks-in-project-build-property)

### 在 kapt 中缓存注解处理器的类加载器 {id=caching-for-annotation-processors-classloaders-in-kapt}

> 在 kapt 中缓存注解处理器的类加载器是一项[实验性特性](components-stability.md)，随时可能更改或移除。请仅用于评估，欢迎通过 [YouTrack](https://youtrack.jetbrains.com/issue/KT-28901) 反馈。
>
{style="warning"}

新增的实验性特性允许在 [kapt](kapt.md) 中缓存注解处理器的类加载器。连续运行 Gradle 时，此特性可以提高 kapt 的执行速度。

要启用此特性，请在 `gradle.properties` 文件中设置以下属性：

```none
# positive value will enable caching
# use the same value as the number of modules that use kapt
kapt.classloaders.cache.size=5

# disable for caching to work
kapt.include.compile.classpath=false
```

详细了解 [kapt](kapt.md)。

### 弃用 kotlin.parallel.tasks.in.project 构建属性 {id=deprecation-of-the-kotlin-parallel-tasks-in-project-build-property}

从此版本开始，Kotlin 的并行编译由 [Gradle 并行执行标志 `--parallel`](https://docs.gradle.org/current/userguide/performance.html#parallel_execution) 控制。使用该标志后，Gradle 会并发执行任务，加快编译速度并提高资源利用率。

无需再使用 `kotlin.parallel.tasks.in.project` 属性。该属性已弃用，将在下一个主要版本中移除。

## 标准库 {id=standard-library}

Kotlin 1.5.20 修改了多个字符处理函数的平台专用实现，统一了它们在不同平台上的行为：
* [Kotlin/Native 和 Kotlin/JS 的 Char.digitToInt() 支持所有 Unicode 数字字符](#support-for-all-unicode-digits-in-char-digittoint-in-kotlin-native-and-kotlin-js)。
* [统一各平台的 Char.isLowerCase() 和 Char.isUpperCase() 实现](#unification-of-char-islowercase-isuppercase-implementations-across-platforms)。

### Kotlin/Native 和 Kotlin/JS 的 Char.digitToInt() 支持所有 Unicode 数字字符 {id=support-for-all-unicode-digits-in-char-digittoint-in-kotlin-native-and-kotlin-js}

[`Char.digitToInt()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/digit-to-int.html) 返回字符所表示的十进制数字的值。在 1.5.20 之前，只有 Kotlin/JVM 的实现支持全部 Unicode 数字字符，Native 和 JS 平台的实现只支持 ASCII 数字。

现在，在 Kotlin/Native 和 Kotlin/JS 中，都可以对任意 Unicode 十进制数字字符调用 `Char.digitToInt()` 来获取其数值。

```kotlin
fun main() {
//sampleStart
    val ten = '\u0661'.digitToInt() + '\u0039'.digitToInt() // ARABIC-INDIC DIGIT ONE + DIGIT NINE
    println(ten)
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}


### 统一各平台的 Char.isLowerCase() 和 Char.isUpperCase() 实现 {id=unification-of-char-islowercase-isuppercase-implementations-across-platforms}

[`Char.isUpperCase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-upper-case.html) 和 [`Char.isLowerCase()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.text/is-lower-case.html) 根据字符的大小写返回布尔值。在 Kotlin/JVM 中，它们会同时检查 `General_Category` 和 `Other_Uppercase` 或 `Other_Lowercase` 这两项 [Unicode 属性](https://en.wikipedia.org/wiki/Unicode_character_property)。

在 1.5.20 之前，其他平台的实现只检查字符的通用类别。从 1.5.20 开始，各平台的实现已统一，都使用这两项属性判断字符的大小写：

```kotlin
fun main() {
//sampleStart
    val latinCapitalA = 'A' // has "Lu" general category
    val circledLatinCapitalA = 'Ⓐ' // has "Other_Uppercase" property
    println(latinCapitalA.isUpperCase() && circledLatinCapitalA.isUpperCase())
//sampleEnd
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.5"}
