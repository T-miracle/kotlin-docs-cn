[//]: # (title: Kotlin 2.3.20 新特性)

<show-structure depth="1"/>

<web-summary>阅读 Kotlin 2.3.20 版本说明，了解新的语言特性、Kotlin 多平台、JVM、Native、JS 和 Wasm 更新，以及对 Gradle 和 Maven 构建工具的支持。</web-summary>

_[发布日期：2026 年 3 月 16 日](releases.md#release-history)_

<tldr>
    <p>有关错误修复版本 2.3.21 的详情，请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.21">更新日志</a>。</p>
</tldr>

Kotlin 2.3.20 已发布！本次发布的主要亮点如下：

* **Gradle**：[兼容 Gradle 9.3.0](#compatibility-with-gradle-9-3-0)，[Kotlin/JVM 编译默认使用 BTA](#kotlin-jvm-compilation-uses-build-tools-api-by-default)
* **Maven**：[简化 Kotlin 项目的配置](#simplified-setup-for-kotlin-projects)
* **Kotlin 编译器插件**：[Lombok 进入 Alpha 阶段](#lombok-is-now-alpha)，[`kotlin.plugin.jpa` 插件改进 JPA 支持](#improved-jpa-support-in-the-kotlin-plugin-jpa-plugin)
* **语言**：[支持基于名称的解构声明](#name-based-destructuring)
* **标准库**：[新增用于创建 `Map.Entry` 不可变副本的 API](#new-api-for-creating-immutable-copies-of-map-entry)
* **Kotlin/Native**：[为 C 和 Objective-C 库引入新的互操作模式](#new-interoperability-mode-for-c-or-objective-c-libraries)

> 有关 Kotlin 发布周期的信息，请参阅 [Kotlin 发布流程](releases.md)。
>
{style="tip"}

## 更新到 Kotlin 2.3.20 {id=update-to-kotlin-2320}

最新版 [IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 和 [Android Studio](https://developer.android.com/studio) 已内置最新版 Kotlin。

要更新到新版 Kotlin，请确保 IDE 已更新到最新版本，并在构建脚本中[将 Kotlin 版本](releases.md#update-to-a-new-kotlin-version)改为 2.3.20。

## 新的稳定特性 {id=new-stable-features}
<primary-label ref="stable"/>

以下特性在此版本中已进入[稳定阶段](components-stability.md#stability-levels-explained)：

<snippet id="simplified-setup-for-kotlin-projects-content">

<var name="id1" value="simplified-setup-for-kotlin-projects"/>

<var name="id2" value="simplified-setup-for-kotlin-projects-how-to-enable"/>

### 简化 Kotlin 项目的配置 {id="%id1%"}
<secondary-label ref="maven"/>

Kotlin 2.3.20 简化了在 Maven 项目中配置 Kotlin 的步骤。Kotlin 现在支持自动配置源代码根目录和 Kotlin 标准库。

使用新配置后，无论你是通过 Maven 构建系统创建新的 Kotlin 项目，还是将 Kotlin 引入已有的 Java Maven 项目，
都无须在 POM 构建文件中手动指定源代码根目录的路径或添加 `kotlin-stdlib` 依赖项。

#### 如何启用 {id="%id2%"}

在 `pom.xml` 文件的 `<build><plugins>` 部分，向 Kotlin Maven 插件的配置中添加 `<extensions>true</extensions>`：

```xml
<build>
    <plugins>
         <plugin>
             <groupId>org.jetbrains.kotlin</groupId>
             <artifactId>kotlin-maven-plugin</artifactId>
             <version>%kotlinVersion%</version>
             <extensions>true</extensions> <!-- Add this extension  -->
         </plugin>
    </plugins>
</build>
```

此处的 `<extensions>` 选项新增了以下功能：

* 如果 `src/main/kotlin` 和 `src/test/kotlin` 目录已存在，但未在插件配置中指定，则将它们注册为源代码根目录。
* 如果尚未显式定义 `kotlin-stdlib` 依赖项，则自动添加。

你也可以停用自动添加 Kotlin 标准库的功能。为此，请在 `<properties>` 部分添加以下内容：

```xml
<project>
    <properties>
        <!-- Disable smart defaults via property -->
        <kotlin.smart.defaults.enabled>false</kotlin.smart.defaults.enabled>
    </properties>
</project>
```

请注意，该属性会同时禁用标准库的自动添加和源代码根目录的自动注册。
`<extensions>` 的其他功能不受影响。

有关配置 Kotlin Maven 项目的更多信息，请参阅[配置 Maven 项目](maven-configure-project.md)。

</snippet>

## 尚未稳定的新特性 {id=new-experimental-features}
<primary-label ref="experimental-exp"/>

此版本提供了以下尚未稳定的特性，
涵盖 [Beta](components-stability.md#stability-levels-explained)、[Alpha](components-stability.md#stability-levels-explained) 和[实验阶段](components-stability.md#stability-levels-explained)：

* [编译器：Lombok 进入 Alpha 阶段](#lombok-is-now-alpha)
* [语言：基于名称的解构](#name-based-destructuring)
* [标准库：新增用于创建 `Map.Entry` 不可变副本的 API](#new-api-for-creating-immutable-copies-of-map-entry)
* [Kotlin/Native：为 C 或 Objective-C 库引入新的互操作模式](#new-interoperability-mode-for-c-or-objective-c-libraries)

<snippet id="lombok-is-now-alpha-content">

<var name="id3" value="lombok-is-now-alpha"/>

### Lombok 进入 Alpha 阶段 {id="%id3%"}
<primary-label ref="alpha"/>
<secondary-label ref="compiler"/>

Kotlin 1.5.20 引入了实验性的 [Lombok 编译器插件](lombok.md)，用于在混合 Kotlin 和 Java 代码的模块中生成和使用 [Java 的 Lombok 声明](https://projectlombok.org/)。

2.3.20 将 Lombok 编译器插件提升到了 [Alpha 阶段](components-stability.md#stability-levels-explained)。我们计划让此功能满足生产环境的要求，但它仍在开发中。

</snippet>

<snippet id="name-based-destructuring-content">

<var name="id4" value="name-based-destructuring"/>

<var name="id5" value="name-based-destructuring-how-to-enable"/>

### 基于名称的解构 {id="%id4%"}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="language"/>

Kotlin 2.3.20 引入了*基于名称的解构声明*，
通过名称将变量与属性匹配，无须依赖按位置调用的 `componentN()` 函数。

此前，[解构声明](destructuring-declarations.md)按位置解构：

```kotlin
data class User(val username: String, val email: String)

fun main() {
    val user = User("alice", "alice@example.com")

    val (email, username) = user

    println(email)
    // alice

    println(username)
    // alice@example.com
}
```
{kotlin-runnable="true"}

在此示例中，解构依赖 `componentN()` 函数的顺序，因此 `email` 得到了 `username` 的值，而 `username` 得到了 `email` 的值。

从 Kotlin 2.3.20 开始，你可以使用基于名称的解构，让每个变量按名称引用属性：

```kotlin
fun main() {
    val user = User("alice", "alice@example.com")

    // Uses name-based destructuring with explicit form
    (val mail = email, val name = username) = user

    println(name)
    // alice

    println(mail)
    // alice@example.com
}
```

基于名称的解构处于[实验阶段](components-stability.md#stability-levels-explained)。
可以通过编译器选项 `-Xname-based-destructuring` 控制编译器如何解释解构声明。

该选项有以下几种模式：

* `only-syntax` 启用基于名称的显式解构语法，不改变现有解构声明的行为。
* `name-mismatch` 在数据类中按位置解构时，如果变量名与属性名不匹配，则发出警告。
* `complete` 启用使用圆括号的简写形式，按名称解构，同时继续支持使用方括号按位置解构。

在 `complete` 模式下，使用圆括号的简写解构语法会按名称匹配变量和属性，不再依赖位置：

```kotlin
val (email, username) = user
```
#### 如何启用 {id="%id5%"}

要在项目中使用基于名称的解构，请在构建配置文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xname-based-destructuring=only-syntax")
    }
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xname-based-destructuring=only-syntax</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

</tab>
</tabs>

选择加入基于名称的解构后，还可使用新的方括号语法按位置解构：

```kotlin
// Uses explicit position-based destructuring
val [username, email] = user
```

我们计划逐步将按名称匹配设为解构声明的默认行为，同时通过新的方括号语法保留按位置解构的能力。

更多信息见该特性的 [KEEP 提案](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0438-name-based-destructuring.md)。

欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-19627) 上提供反馈。

</snippet>

<snippet id="new-api-for-creating-immutable-copies-of-map-entry-content">

<var name="id6" value="new-api-for-creating-immutable-copies-of-map-entry"/>

### 新增用于创建 `Map.Entry` 不可变副本的 API {id="%id6%"}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="standard-library"/>

Kotlin 2.3.20 引入了 `Map.Entry.copy()` 扩展函数，用于创建 [`Map.Entry`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-map/-entry/) 的不可变副本。
使用该函数先复制从 [`Map.entries`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-map/entries.html) 获取的条目，修改映射后就可以继续使用这些条目的副本。

`Map.Entry.copy()` 处于[实验阶段](components-stability.md#stability-levels-explained)。
要选择加入，请使用 `@OptIn(ExperimentalStdlibApi::class)` 注解或以下编译器选项：

```bash
-opt-in=kotlin.ExperimentalStdlibApi
```

以下示例展示了从可变映射中移除条目时如何使用 `Map.Entry.copy()`：

```kotlin
@OptIn(ExperimentalStdlibApi::class)
fun main() {
    val map = mutableMapOf(1 to 1, 2 to 2, 3 to 3, 4 to 4)

    val toRemove = map.entries
        .filter { it.key % 2 == 0 }
        .map { it.copy() }

    map.entries.removeAll(toRemove)

    println("map = $map")
    // map = {1=1, 3=3}
}
```

</snippet>

<snippet id="new-interoperability-mode-for-c-or-objective-c-libraries-content">

<var name="id7" value="new-interoperability-mode-for-c-or-objective-c-libraries"/>

<var name="id8" value="new-interoperability-mode-for-c-or-objective-c-libraries-how-to-enable"/>

<var name="id9" value="new-interoperability-mode-for-c-or-objective-c-libraries-report-your-results"/>

### 为 C 或 Objective-C 库引入新的互操作模式 {id="%id7%"}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="native"/>

如果你的 Kotlin 多平台（KMP）库或应用使用了 C 或 Objective-C 库，欢迎测试新的互操作模式并分享结果。

Kotlin/Native 支持将 C 和 Objective-C 库导入 Kotlin。
但对于 KMP 库，此功能目前会[受到影响](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import)，原因在于 KMP 与旧版编译器之间存在兼容性问题。

例如，如果你用某一版本的 Kotlin 编译并发布了 KMP 库，导入 C 或 Objective-C 库可能导致使用较早 Kotlin 版本的项目无法使用该 KMP 库。

为解决这个问题和其他相关问题，Kotlin 团队一直在改进底层互操作机制。
从 Kotlin 2.3.20 开始，你可以通过编译器选项试用新模式。

#### 如何启用 {id="%id8%"}

1. 在 Gradle 构建文件中检查是否存在 `cinterops {}` 块或 `pod()` 依赖项。
   如果存在，说明项目使用了 C 或 Objective-C 库。

2. 确保项目使用的是 Kotlin `2.3.20` 或更高版本。
3. 在同一个构建文件中，为 cinterop 工具调用添加编译器选项 `-Xccall-mode`：

   ```kotlin
   kotlin {
       targets.withType<org.jetbrains.kotlin.gradle.plugin.mpp.KotlinNativeTarget>().configureEach {
           compilations.configureEach {
               cinterops.configureEach {
                   extraOpts += listOf("-Xccall-mode", "direct")
               }
           }
       }
   }
   ```

4. 照常构建并测试项目，例如运行单元测试和应用。
   还可以使用 `--continue` 选项，让 Gradle 在发生失败后继续执行任务，以便一次发现更多问题。

> 新互操作模式仍处于[实验阶段](components-stability.md#stability-levels-explained)，请**暂勿**发布使用该模式编译的库。
>
{style="warning"}

#### 报告测试结果 {id="%id9%"}

在大多数情况下，新互操作模式应能直接替代旧模式。
我们计划最终默认启用新模式。为此，需要在各类项目中测试，确保新模式尽可能稳定可靠，原因如下：

* 新模式尚不支持某些 C 和 Objective-C 声明（主要受兼容性问题影响）。我们希望进一步了解实际影响，据此安排后续工作的优先级。
* 新模式可能存在缺陷，或有我们尚未考虑到的情况。一门语言中就有大量相互影响的特性，测试已属不易，而要测试各具特色的多种语言之间的交互则更为困难。

请帮助我们在实际项目中验证新模式，找出难以处理的情况。
无论你是否遇到问题，都欢迎在 [YouTrack](https://youtrack.jetbrains.com/issue/KT-83218) 的评论中分享测试结果。

</snippet>

## 语言 {id=language}

Kotlin 2.3.20 新增基于名称的解构声明，通过名称将变量与属性匹配，无须依赖位置。
本次发布还更改了带有上下文形参的声明的重载解析方式。

### 上下文形参的重载解析变化 {id=changes-to-overload-resolution-for-context-parameters}
<secondary-label ref="language"/>

Kotlin 2.3.20 更改了带有上下文形参的声明的重载解析方式。

此前，重载解析会将带有上下文形参的声明视为比不带上下文形参的声明更具体。

从 Kotlin 2.3.20 开始，此规则不再适用，重载选择方式更加一致。
因此，如果重载之间的差别仅在于上下文形参，原先能解析的调用现在会产生歧义，导致编译错误。
在此类情况下，编译器会发出警告，提示潜在的歧义。

例如：

```kotlin
class Logger {
    fun info(msg: String) = println("INFO: $msg")
}

fun saveUser(id: Int) {
    println("Saving user $id (no logger)")
}

// Reports a warning: Contextual declaration is shadowed
context(logger: Logger)
fun saveUser(id: Int) {
    logger.info("Saving user $id")
}

fun main() {
    val logger = Logger()

    context(logger) {
        // Reports an ambiguity error in 2.3.20
        saveUser(1)
    }
}
```

此外，Kotlin 2.3.20 将 `kotlin.context` 的重载数量从 22 个减至 6 个，减少解析和代码补全时多余的候选项。

<include from="whatsnew2320.md" element-id="name-based-destructuring-content">
<var name="id4" value="language-name-based-destructuring"/>
<var name="id5" value="language-name-based-destructuring-how-to-enable"/>
</include>

## 标准库 {id=standard-library}

Kotlin 2.3.20 为标准库引入了一项新的实验性功能。

<include from="whatsnew2320.md" element-id="new-api-for-creating-immutable-copies-of-map-entry-content">
<var name="id6" value="standard-library-new-api-for-creating-immutable-copies-of-map-entry"/>
</include>

## Kotlin 编译器插件 {id=kotlin-compiler-plugins}

Kotlin 2.3.20 对 Lombok 和 `kotlin.plugin.jpa` 编译器插件进行了重要更新。

### 改进 `kotlin.plugin.jpa` 插件对 JPA 的支持 {id=improved-jpa-support-in-the-kotlin-plugin-jpa-plugin}
<secondary-label ref="compiler"/>

`kotlin.plugin.jpa` 插件现在会自动应用启用了新增内置 JPA 预设的 [`all-open`](all-open-plugin.md) 编译器插件，
同时继续应用原有的 [`no-arg`](no-arg-plugin.md) 编译器插件。

此前，使用 `kotlin("plugin.jpa")` 仅会启用带有 JPA 预设的 `no-arg` 插件。

在此版本中，我们改进了 `kotlin.plugin.jpa` 预设，使其自动配置 `all-open` 插件。
这样可以确保延迟加载的关联按预期工作，避免因提前加载而触发额外查询。

从 Kotlin 2.3.20 开始：

* `all-open` 编译器插件提供 JPA 预设。
* Gradle 插件 `org.jetbrains.kotlin.plugin.jpa` 自动应用启用了 JPA 预设的 `org.jetbrains.kotlin.plugin.all-open` 插件。
* [Maven 的 JPA 配置](kotlin-jpa-plugin.md#maven)默认启用带有 JPA 预设的 `all-open`（IntelliJ IDEA 从 2026.1 开始支持）。
* Maven 依赖项 `org.jetbrains.kotlin:kotlin-maven-noarg` 现在隐式包含 `org.jetbrains.kotlin:kotlin-maven-allopen`，因此无须再在 `<plugin><dependencies>` 块中显式添加它。

因此，带有以下注解的 JPA 实体
将自动被视为 `open`，并获得无参构造函数，无须额外配置：

* `javax.persistence.Entity`
* `javax.persistence.Embeddable`
* `javax.persistence.MappedSuperclass`
* `jakarta.persistence.Entity`
* `jakarta.persistence.Embeddable`
* `jakarta.persistence.MappedSuperclass`

此变更简化了构建配置，让 Kotlin 与 JPA 框架的配合使用更加方便。

> 即将发布的 [IntelliJ IDEA 2026.1](https://www.jetbrains.com/idea/whatsnew/) 会在为项目设置 Kotlin 时自动配置 `kotlin.plugin.jpa` 插件。IDE 提供了快速修复操作，可以添加该插件并移除冗余的 `no-arg` 构造函数声明。
>
{style="tip"}

<include from="whatsnew2320.md" element-id="lombok-is-now-alpha-content">
<var name="id3" value="compiler-lombok-is-now-alpha"/>
</include>

## Kotlin/JVM

Kotlin 2.3.20 对 Java 互操作性进行了多项改进。编译器现在会在可空性检查中识别 Vert.x 的 `@Nullable` 注解。
本次发布还新增了对 Java 的 `@Unmodifiable` 和 `@UnmodifiableView` 注解的支持，Kotlin 会将标有这些注解的集合视为只读集合。

### 支持 Vert.x 的 `@Nullable` 注解 {id=support-for-vertx-nullable-annotation}
<secondary-label ref="jvm"/>

Kotlin 2.3.20 新增了对 [`io.vertx.codegen.annotations.Nullable`](https://www.javadoc.io/doc/io.vertx/vertx-codegen/3.5.0/io/vertx/codegen/annotations/Nullable.html) 注解的支持。
编译器现在能识别该注解，默认情况下会对可空性不匹配发出警告。

要强制执行严格的可空性检查并将这些警告升级为错误，请在构建文件中添加以下编译器选项：

<tabs group="build-system">
<tab title="Gradle" group-key="gradle">

```kotlin
// build.gradle(.kts)
kotlin {
    compilerOptions {
        freeCompilerArgs.add("-Xnullability-annotations=@io.vertx.codegen.annotations:strict")
    }
}
```
</tab>
<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <configuration>
                <args>
                    <arg>-Xnullability-annotations=@io.vertx.codegen.annotations:strict</arg>
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```
</tab>
</tabs>

### 支持 Java 的不可修改集合注解 {id=support-for-java-unmodifiable-collection-annotations}
<secondary-label ref="jvm"/>

Kotlin 2.3.20 新增了对 Java 注解 [`org.jetbrains.annotations.Unmodifiable`](https://javadoc.io/doc/org.jetbrains/annotations/20.1.0/org/jetbrains/annotations/Unmodifiable.html) 和 [`org.jetbrains.annotations.UnmodifiableView`](https://javadoc.io/doc/org.jetbrains/annotations/24.0.1/org/jetbrains/annotations/UnmodifiableView.html) 的支持。

从 Kotlin 2.3.20 开始，Kotlin 会将标有这些注解的 Java 声明所返回的集合视为只读集合。将它们赋给可变集合类型的变量时会触发类型不匹配警告。计划在 Kotlin 2.5.0 中将此警告升级为错误。

例如：

```java
// Java
public class Java {
    public static @UnmodifiableView List<Object> unmodifiableView() {
        return List.of();
    }

    public static @Unmodifiable List<Object> unmodifiable() {
        return List.of();
    }
}
```

```kotlin
// Kotlin

fun main() {
    // Reports a warning: Java type mismatch
    val mutableView: MutableList<Any> = Java.unmodifiableView()
    val mutableCopy: MutableList<Any> = Java.unmodifiable()
}
```

## Kotlin/Native

Kotlin 2.3.20 为 C 和 Objective-C 库引入了新的实验性互操作模式，新增了交叉编译检查器，还为 Kotlin/Native 项目提供了用于禁用编译缓存的新 DSL。

### 交叉编译检查器 {id=cross-compilation-checker}
<secondary-label ref="native"/>

Kotlin 2.3.20 新增了一种判断指定目标是否支持交叉编译的方法。
对于需要跟踪编译任务状态的第三方插件，这项功能非常有用。

通常，Kotlin/Native 允许交叉编译，也就是说，任何受支持的主机都能为受支持的目标生成 `.klib` 构件。
但是，如果项目使用了 [cinterop 依赖项](native-c-interop.md)，为 Apple 目标生成构件仍会受到限制。

新增的 `crossCompilationSupported` API 可用于检查是否支持交叉编译。主机管理器必须已启用该目标，并且该目标的所有编译都不得涉及 cinterop 依赖项。
此检查器默认启用。

有关受支持的目标和主机的更多信息，请参阅 [Kotlin/Native 文档](native-target-support.md)。

### 禁用编译缓存的新 DSL {id=new-dsl-for-disabling-compilation-cache}
<secondary-label ref="native"/>

Kotlin 2.3.20 为 Kotlin/Native 项目提供了用于禁用编译缓存的新 DSL。
其设计目的是让开发者在禁用缓存前仔细权衡，并明确记录这一决定。

由于禁用缓存会显著降低 Kotlin/Native 的构建速度，因此只应在特殊情况下临时禁用。
为此，现在必须针对特定 Kotlin 版本禁用缓存，并提供原因，供日后查阅。

如果确实需要在项目中禁用编译缓存，请按如下方式更新 Gradle 构建文件中的 `binaries {}` 块：

```kotlin
kotlin {
    listOf(
        iosX64(),
        iosArm64(),
        iosSimulatorArm64()
    ).forEach {
        // Specify your binary kind
        it.binaries.framework {
            baseName = "CacheKind"
            isStatic = true

            // Disable cache with the new DSL
            disableNativeCache(
                 version = DisableCacheInKotlinVersion.2_3_0,
                 reason = "Cache bug",
                 issue = URI("https://youtrack.com/YY-1111")
            )
        }
    }
}
```

* `version` 指定要禁用编译缓存的 Kotlin 版本。
* `reason`（必填）说明禁用编译缓存的原因。
* `issue`（可选）指向缺陷跟踪器中相应问题的 URL。

新 DSL 取代了已弃用的 Gradle 属性 `kotlin.native.cacheKind`。你可以放心地从 `gradle.properties` 文件中移除该属性。

更多缩短编译时间的技巧见 [Kotlin/Native 文档](native-improving-compilation-time.md)。

<include from="whatsnew2320.md" element-id="new-interoperability-mode-for-c-or-objective-c-libraries-content">
<var name="id7" value="native-new-interoperability-mode-for-c-or-objective-c-libraries"/>
<var name="id8" value="native-new-interoperability-mode-for-c-or-objective-c-libraries-how-to-enable"/>
<var name="id9" value="native-new-interoperability-mode-for-c-or-objective-c-libraries-report-your-results"/>
</include>

## Kotlin/Wasm

Kotlin 2.3.20 提升了字符串操作性能，缩短了编译时间，并优化了内存使用。
此版本还支持实验性注解 `@nativeInvoke`，允许你像调用 JavaScript 函数一样调用 Kotlin 对象或类。

### 提升字符串操作性能 {id=improved-string-performance}
<secondary-label ref="wasm"/>

Kotlin/Wasm 现在使用 JS String 内置函数操作 `kotlin.String` 值。
在支持该提案的浏览器和 Wasm 运行时中，Kotlin/Wasm 可以利用 JavaScript 引擎对字符串操作的优化。
优化覆盖字符串拼接、插值、`StringBuilder.append()` 和数字转字符串等操作。

具体效果如下：

* 在专项基准测试中，字符串插值速度最高达到原来的 4.6 倍。
* 在 [KotlinConf 应用](https://github.com/JetBrains/kotlinconf-app)构建中，Wasm 二进制文件的体积缩小了约 5%。
* 所有 Wasm 基准测试的性能提升中位数约为 1%。
* 在频繁追加字符串的工作负载中，`StringBuilder.append()` 和 `kotlin.String` 实例拼接的速度至少提升了 20%。

### 缩短编译时间并优化内存使用 {id=improved-compilation-time-and-memory-optimizations}
<secondary-label ref="wasm"/>

Kotlin 2.3.20 新增了多项编译器优化，显著降低了编译期间的内存消耗，对大型项目尤其有效。
这些优化也提升了增量构建性能。

在我们的测试中，全新构建的耗时缩短了 65%，增量构建的耗时缩短了 21%。

### 支持 `@nativeInvoke` 注解 {id=support-for-nativeinvoke-annotation}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="wasm"/>

Kotlin 2.3.20 为 `wasmJs` 目标引入了对 `@nativeInvoke` 注解的支持。
使用该注解，可以把 Kotlin 对象或类当作 JavaScript 函数调用。
它用于将 `external` 声明（类或接口）中的成员函数标记为 JavaScript 对象的“调用运算符”。

为函数添加该注解后，Kotlin 中对该函数的每次调用都会转换为对 JavaScript 对象本身的直接调用：

```kotlin
import kotlin.js.nativeInvoke

@OptIn(ExperimentalWasmJsInterop::class)
external class JsAction {
    @nativeInvoke
    operator fun invoke(data: String)
}

fun main() {
    val action = JsAction()
    action("Run task")
}
```

在 Kotlin/Wasm 与 JavaScript 之间的稳定互操作方案设计完成之前，这是一种临时解决方案。
该方案可能在未来版本中修改或移除，使用时编译器会发出警告。

有关 Kotlin/Wasm 与 JavaScript 互操作的更多信息，请参阅[与 JavaScript 互操作](wasm-js-interop.md)。

## Kotlin/JS

Kotlin 2.3.20 允许在 TypeScript 中实现 Kotlin 接口，并引入了对 SWC 编译平台的实验性支持。

### 在 JavaScript/TypeScript 中实现 Kotlin 接口 {id=implementing-kotlin-interfaces-from-javascript-typescript}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="js"/>

Kotlin 2.3.20 取消了在 JavaScript/TypeScript 端实现 Kotlin 接口的限制。以前，只能将 Kotlin 接口作为 TypeScript 接口导出到 TypeScript，不能在 TypeScript 中实现这些接口。

现在，你可以按如下方式实现任何 Kotlin 接口：

```kotlin
// Kotlin
@JsExport
interface DataProcessor {
    suspend fun process(): String
}


@JsExport
fun registerProcessor(processor: DataProcessor) { ... }
```

```TypeScript
// TypeScript
import { DataProcessor, registerProcessor } from "my-kmp-library"


class JsonProcessor implements DataProcessor {
    readonly [DataProcessor.Symbol] = true


    async process(): Promise<string> {
        return "processed JSON data"
    }
}

registerProcessor(new JsonProcessor())
```

也可以在 TypeScript 中复用 Kotlin 的默认实现。
虽然 TypeScript 的接口没有默认实现的概念，但你可以通过委托给 `DefaultImpls` 对象来实现：

```kotlin
// Kotlin
@JsExport
interface Logger {
    fun log(): String = "[INFO] Default log entry"
    val prefix: String get() = "LOG"
}
```

```TypeScript
// TypeScript
import { Logger, acceptLogger } from "my-kmp-library"

class ConsoleLogger implements Logger {
    readonly [Logger.Symbol] = true


    // Delegates to the default method implementation
    log(): string {
        return Logger.DefaultImpls.log(this);
    }

    // Delegates to the default property implementation
    get prefix(): string {
        return Logger.DefaultImpls.prefix.get(this);
    }
}

acceptLogger(new ConsoleLogger())
```

#### 如何启用 {id="how-to-enable-implementing-interfaces-from-typescript"}

在构建文件中添加新的编译器选项：

```kotlin
kotlin {
    js {
        // ...
        generateTypeScriptDefinitions()
        compilerOptions {
            freeCompilerArgs.add("-Xenable-implementing-interfaces-from-typescript")
        }
    }
}
```

更多信息见 [`@JsExport` 注解](js-to-kotlin-interop.md#jsexport-annotation)。

### 支持 SWC 编译平台 {id=support-for-swc-compilation-platform}
<primary-label ref="experimental-opt-in"/>
<secondary-label ref="js"/>

从 Kotlin 2.3.20 开始，Kotlin/JS 支持 [SWC](https://swc.rs/) 编译平台。
它可以将较新版本的 JavaScript/TypeScript 代码转译为版本更旧、兼容性更好的 JavaScript 代码。

将代码转换交给外部工具后，Kotlin/JS 编译器需要生成的变体更少，我们可以专注于支持最新的 JavaScript 特性，加快编译器的现代化进程。
目前，支持的最新 ECMAScript 版本仍是 `es2015`。

此外，将转译工作交给外部工具也有助于改进[内联 JavaScript](js-interop.md#inline-javascript) 功能。
目前这一功能仅支持 ES5 语法（这一点将在 2.4.0 中改变）。
面向较低版本的目标时，支持新语法存在一定难度，因为编译器必须自行转译内联 JS 块中的 JS 代码。
借助 SWC，我们可以添加现代 JS 语法支持，由该工具将代码转译为最终用户所用版本要求的语法。

迁移到 SWC 后，还可以在 Kotlin Gradle 插件中实现基于 [browserlist](https://browsersl.ist/) 的 DSL。
这样，你就可以声明目标浏览器或运行环境，无须指定具体的 JS 版本。

#### 如何启用 {id="how-to-enable-swc-compilation"}

在 `gradle.properties` 文件中添加以下选项：

```properties
kotlin.js.delegated.transpilation=true
```

我们计划在未来的 Kotlin 版本中将通过 SWC 进行转译的功能提升到稳定阶段。
等它成为默认选项后，面向多个 JS 目标的编译工作将从 Kotlin/JS 编译器完全移交给转译器。

更多信息见 SWC 平台的[官方文档](https://swc.rs/docs/getting-started)。

## Gradle

Kotlin 2.3.20 兼容新版 Gradle，还改变了 Kotlin Gradle 插件中 Kotlin/JVM 的编译方式。

### 兼容 Gradle 9.3.0 {id=compatibility-with-gradle-9-3-0}
<secondary-label ref="gradle"/>

Kotlin 2.3.20 与 Gradle 7.6.3 至 9.3.0 完全兼容。你也可以使用更高版本的 Gradle，直至最新版本。
不过，这样做可能会触发弃用警告，某些新的 Gradle 功能也可能无法正常工作。

### 改进 KGP 中的二进制兼容性验证 {id=improvements-to-binary-compatibility-validation-in-kgp}
<secondary-label ref="gradle"/>

Kotlin 2.2.0 首次支持[在 Kotlin Gradle 插件中验证二进制兼容性](gradle-binary-compatibility-validation.md)。Kotlin 2.3.20 在此基础上进行了两项改进。

首先，二进制兼容性验证相关的 Gradle 任务名称中不再包含“Legacy”。
我们做出此更改是因为旧的命名方式容易让 Kotlin 开发者感到困惑：

| 旧名称 | 新名称 |
|--------------------|--------------------------|
| `checkLegacyAbi`   | `checkKotlinAbi`         |
| `updateLegacyAbi`  | `updateKotlinAbi`        |
| `dumpLegacyAbi`    | `internalDumpKotlinAbi`  |

为了便于过渡到新名称，Kotlin 2.3.20 仍保留旧的任务名称。

其次，如果在项目中启用了二进制兼容性验证，执行 `check` 任务时，Gradle 现在会自动运行 `checkKotlinAbi` 任务。
此前，虽然 `check` 任务理应运行所有验证任务，Gradle 却没有运行 `checkKotlinAbi` 任务。
这导致 Gradle 项目中的行为不一致。

### Kotlin/JVM 编译默认使用构建工具 API {id=kotlin-jvm-compilation-uses-build-tools-api-by-default}
<primary-label ref="experimental-general"/>
<secondary-label ref="gradle"/>

在 Kotlin 2.3.20 中，Kotlin Gradle 插件默认使用[构建工具 API](build-tools-api.md)
（BTA）执行 Kotlin/JVM 编译。这项内部编译基础设施的变更有助于更快地为 Kotlin 编译器开发构建工具支持。

如遇问题，请通过[问题跟踪器](https://youtrack.jetbrains.com/newIssue?project=KT&summary=Kotlin+Gradle+plugin+BTA+migration+issue&description=Describe+the+problem+you+encountered+here.&c=tag+kgp-bta-migration)反馈。

## Maven

Kotlin 2.3.20 引入了一项重要变更，让 Maven 项目的配置更加简单。

<include from="whatsnew2320.md" element-id="simplified-setup-for-kotlin-projects-content">
<var name="id1" value="maven-simplified-setup-for-kotlin-projects"/>
<var name="id2" value="maven-simplified-setup-for-kotlin-projects-how-to-enable"/>
</include>

## 构建工具 API {id=build-tools-api}

对于希望使用构建工具 API（BTA）将构建系统与 Kotlin 编译器集成的开发者，Kotlin 2.3.20 带来了更多改进。

### 改进构建操作 {id=improvements-to-build-operations}
<secondary-label ref="bta"/>

本次发布中，BTA 改进了构建工具管理构建操作的方式。
构建工具通过构建操作与 Kotlin 编译器交互。
每个构建操作都是 [`BuildOperation`](https://github.com/JetBrains/kotlin/blob/v2.3.20/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/BuildOperation.kt#L25) 接口的一个实现。

现在，对于实现了 [`CancellableBuildOperation`](https://github.com/JetBrains/kotlin/blob/v2.3.20/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/BuildOperation.kt#L94) 接口的构建操作，你可以使用 [`cancel()`](https://github.com/JetBrains/kotlin/blob/v2.3.20/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/BuildOperation.kt#L108) 函数取消它们。

`cancel()` 函数会尽力取消操作，但不保证一定能取消。

例如：

```kotlin
val operation = toolchains.jvm.jvmCompilationOperationBuilder(sources, destination) {}

toolchains.createBuildSession().use {
    try {
        it.executeOperation(operation.build())
    } catch (e: OperationCancelledException) {
        println("Build operation has been cancelled.")
    }
}

// ...

// From another thread:
operation.cancel()
```

此外，你现在可以创建一经启动就无法修改的构建操作，从而提高其可靠性。为此，构建工具必须使用构建器模式：

1. 使用可变构建器配置对象。
2. 调用 [`build()`](https://github.com/JetBrains/kotlin/blob/v2.3.20/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/jvm/operations/JvmCompilationOperation.kt#L59) 函数创建该对象的不可变实例。

例如：

```kotlin
fun prepareBuildOperation(toolchains: KotlinToolchains, sources: List<Path>, destination: Path): JvmCompilationOperation {
    val builder = toolchains.jvm.jvmCompilationOperationBuilder(sources, destination)

    // Configure the operation using the builder
    builder.compilerArguments[CommonToolArguments.VERBOSE] = true
    builder[COMPILER_ARGUMENTS_LOG_LEVEL] = CompilerArgumentsLogLevel.ERROR

    // Return an immutable operation
    return builder.build()
}
```

### 统一不同构建工具的指标收集方式 {id=consistent-metric-collection-across-build-tools}
<secondary-label ref="bta"/>

在 Kotlin 2.3.20 之前，构建指标基础设施以 Gradle 为中心，其部分设计（如指标名称）也受到 Gradle 的影响。
此外，不同的[编译器执行策略](compiler-execution-strategy.md)下，可用的指标也不完全相同。

在 Kotlin 2.3.20 中，BTA 为 JVM 提供了与构建工具无关的指标收集机制。
无论采用哪种编译器执行策略，BTA 都提供一套一致的指标。
特定编译方式或编译器执行策略专有的指标仅在适用时报告。
例如，增量编译指标仅在增量构建时可用，守护进程专有的指标仅在使用 Kotlin 守护进程时可用。

构建工具现在可以为构建操作配置 [`BuildMetricsCollector`](https://github.com/JetBrains/kotlin/blob/v2.3.20/compiler/build-tools/kotlin-build-tools-api/src/main/kotlin/org/jetbrains/kotlin/buildtools/api/trackers/BuildMetricsCollector.kt#L16) 对象，收集构建指标，帮助用户了解构建性能：

```kotlin
val operation =
    kotlinToolchains.jvm.jvmCompilationOperationBuilder(sources, outputDirectory)
operation[BuildOperation.METRICS_COLLECTOR] = object : BuildMetricsCollector {
    override fun collectMetric(
        name: String,
        type: BuildMetricsCollector.ValueType,
        value: Long
    ) {
        // ...
    }
}
```

### 简化构建工具配置编译器插件的方式 {id=easier-configuration-of-compiler-plugins-by-build-tools}
<secondary-label ref="bta"/>

在 Kotlin 2.3.20 中，BTA 提供了一种更简单的新方式，让构建工具配置编译器插件。
借助这种方式，构建工具可以将配置直接传递给用户。

构建工具无须再使用实验性编译器选项通过命令行配置编译器插件，
现在可以使用 `kotlin.buildtools.api.arguments.CommonCompilerArguments.COMPILER_PLUGINS` 选项配置一个对象列表，其中每个对象代表一项编译器插件配置：

```kotlin
import org.jetbrains.kotlin.buildtools.api.KotlinToolchains
import org.jetbrains.kotlin.buildtools.api.arguments.CompilerPlugin
import org.jetbrains.kotlin.buildtools.api.arguments.CompilerPluginOption
import org.jetbrains.kotlin.buildtools.api.arguments.CommonCompilerArguments.Companion.COMPILER_PLUGINS
import org.jetbrains.kotlin.buildtools.api.arguments.CompilerPlugin
import org.jetbrains.kotlin.buildtools.api.arguments.CompilerPluginOption
import org.jetbrains.kotlin.buildtools.api.jvm.JvmPlatformToolchain
import org.jetbrains.kotlin.buildtools.api.jvm.JvmPlatformToolchain.Companion.jvm
import org.jetbrains.kotlin.buildtools.api.jvm.operations.JvmCompilationOperation
import java.nio.file.Path

...

val toolchains: KotlinToolchains = ...
val jvmToolchain: JvmPlatformToolchain = toolchains.jvm
val operation: JvmCompilationOperation.Builder = jvmToolchain.jvmCompilationOperationBuilder(...)
val noArgPluginClasspath: List<Path> = ...
operation.compilerArguments[COMPILER_PLUGINS] = listOf(
    CompilerPlugin(
        pluginId = "org.jetbrains.kotlin.noarg",
        classpath = noArgPluginClasspath,
        rawArguments = listOf(CompilerPluginOption("annotation", "GenerateNoArgsConstructor")),
        orderingRequirements = emptySet(),
    )
)
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="示例代码"}

## 破坏性变更和弃用项 {id=breaking-changes-and-deprecations}

本节介绍重要的破坏性变更和弃用项。有关 Kotlin 2.3.0 和 2.3.20 弃用项的更多信息，请参阅[兼容性指南](compatibility-guide-23.md)。

* 在 Kotlin 2.3.20 中，Kotlin/Wasm 在实例化 Wasm 模块时直接完成模块初始化，无须再依赖外部 JavaScript 在实例化后调用 `_initialize()` 函数。
  此变更让 Kotlin/Wasm 更加独立，也为 [ES 模块集成提案](https://github.com/WebAssembly/esm-integration)做好了准备。

  如果使用了 [`@EagerInitialization`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/-eager-initialization/) 注解，相关代码可能因在模块初始化完成前运行而失败。除非确有必要，否则建议避免使用 `@EagerInitialization` 注解。
* 实验性上下文接收者已不再受支持，由[上下文形参](context-parameters.md)取代。
* 本次发布进一步推进了[基于 Intel 芯片的 Apple 目标的弃用过程](whatsnew2220.md#deprecation-of-x86-64-apple-targets)。从 Kotlin 2.3.20 开始，`macosX64`、`tvosX64` 和 `watchosX64` 目标已弃用。我们计划在下一个 Kotlin 版本中完全移除对这些目标的支持。

  由于许多第三方库仍然依赖 `iosX64` 目标，我们暂时将其保留在第 3 支持级别。这意味着我们不保证在 CI 中测试该目标，也不一定保证不同编译器版本之间的源码和二进制兼容性。有关支持级别的更多信息，请参阅 [Kotlin/Native 目标支持](native-target-support.md)。
* 在 Kotlin 2.3.20 中，Kotlin 多平台采用了更严格的依赖项匹配规则。如果公共源码集与平台源码集的依赖项解析结果不同，元数据编译可能会失败。详情和临时解决方法见 [YouTrack](https://youtrack.jetbrains.com/issue/KT-84533#tldr-workaround) 中的相关问题。

## 文档更新 {id=documentation-updates}

我们对 Kotlin 生态系统中的文档进行了以下更新：

* [Kotlin 路线图](roadmap.md)列出了 Kotlin 语言和生态系统演进的最新优先事项。
* [升级到 AGP 9](https://kotlinlang.org/docs/multiplatform/multiplatform-project-agp-9-migration.html)介绍了如何将包含 Android 应用的多平台项目迁移到 AGP 9。
* [为 KMP 应用配置 CI](https://kotlinlang.org/docs/multiplatform/kmp-ci-tutorial.html)教程介绍了如何在多平台项目中配置 GitHub Actions 以实现持续集成。
* [Compose UI 预览](https://kotlinlang.org/docs/multiplatform/compose-previews.html)介绍了如何在 IDE 中预览可组合函数，无须运行模拟器。
* [处理 Web 资源](https://kotlinlang.org/docs/multiplatform/compose-web-resources.html)介绍了如何在 Compose 多平台中处理 Web 资源。
* [设置视口](https://kotlinlang.org/docs/multiplatform/compose-css-styles.html)介绍了如何在面向 Web 的 Compose 多平台项目中使用 `ComposeViewport()` 函数在 HTML 画布上渲染 UI。
* [自定义编译器插件](custom-compiler-plugins.md)介绍了编译器插件的工作原理，以及找不到合适的插件时可以采取的做法。
* [应用结构](https://ktor.io/docs/server-application-structure.html)帮助你为 Ktor 服务端应用选择合适的结构。
* [HTTP 请求生命周期](https://ktor.io/docs/server-http-request-lifecycle.html)介绍了如何在客户端断开连接时利用 HTTP 请求生命周期取消 Ktor 的请求处理。
* [依赖注入](https://ktor.io/docs/server-dependency-injection.html)通过更新的指南和实用示例，介绍了如何在 Ktor 服务端配置依赖注入。
* [Exposed 的 Spring Boot 集成](https://www.jetbrains.com/help/exposed/spring-boot-integration.html#requirements)介绍了如何在 Spring Boot 3 和 4 中使用 Exposed。
