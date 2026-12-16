[//]: # (title: 选择加入要求)

Kotlin 标准库提供了一套机制，让库作者可以要求用户在使用特定 API 元素前明确表示同意，用户则可以显式选择加入。例如，某个 API 仍处于实验阶段，以后很可能发生变化，库作者就可以借此告知用户相关条件。

为了提醒用户，编译器会根据设置的级别发出警告，或要求用户先选择加入才能使用该 API。

## 选择加入 API {id=opt-in-to-api}

如果库作者将某个 API 声明标记为**[要求选择加入](#require-opt-in-to-use-api)**，你就需要显式表明愿意接受相应的使用条件。选择加入有多种方式，可以根据具体场景决定采用哪一种。

### 在局部选择加入 {id=opt-in-locally}

要在使用某个 API 元素的地方选择加入，可以使用 [`@OptIn`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-opt-in/) 注解，并传入对实验性 API 标记注解类的引用。例如，假设你想使用以下要求选择加入的 `DateProvider` 类：

```kotlin
// Library code
@RequiresOptIn(message = "This API is experimental. It could change in the future without notice.")
@Retention(AnnotationRetention.BINARY)
@Target(AnnotationTarget.CLASS, AnnotationTarget.FUNCTION)
annotation class MyDateTime

@MyDateTime
// A class requiring opt-in
class DateProvider
```

在使用 `DateProvider` 的函数声明前添加 `@OptIn` 注解，并传入对 `MyDateTime` 注解类的引用：

```kotlin
// Client code
@OptIn(MyDateTime::class)

// Uses DateProvider
fun getDate(): Date {
    val dateProvider: DateProvider
    // ...
}
```

采用这种方式后，无论是你在代码的其他地方调用 `getDate()`，还是其他开发者使用该函数，都无需再选择加入：

```kotlin
// Client code
@OptIn(MyDateTime::class)

// Uses DateProvider
fun getDate(): Date {
    val dateProvider: DateProvider
    // ...
}

fun displayDate() {
    // OK: No opt-in is required
    println(getDate()) 
}
```

这种方式不会传递选择加入要求，因此其他人可能在不知情的情况下使用实验性 API。要避免这种情况，更稳妥的做法是将要求传递下去。

#### 传递选择加入要求 {id=propagate-opt-in-requirements}

如果在供第三方使用的代码（例如库）中调用了要求选择加入的 API，可以让自己的 API 也带上这一要求。为此，请使用与原库相同的**[选择加入要求注解](#create-opt-in-requirement-annotations)**标注你的声明。

例如，在使用 `DateProvider` 类的函数声明前添加 `@MyDateTime` 注解：

```kotlin
// Client code
@MyDateTime
fun getDate(): Date {
    // OK: the function requires opt-in as well
    val dateProvider: DateProvider
    // ...
}

fun displayDate() {
    println(getDate())
    // Error: getDate() requires opt-in
}
```

这样，带注解的函数就成了 `@MyDateTime` 所标记的 API 的一部分，选择加入要求也会传递给 `getDate()` 的调用者。

如果 API 元素的签名包含要求选择加入的类型，该签名本身也必须满足相应的选择加入要求。即使 API 元素本身未标记，使用签名中受此限制的类型也可能引发编译错误。

```kotlin
// Client code
@MyDateTime
fun getDate(dateProvider: DateProvider = DateProvider()): Date

@MyDateTime
fun displayDate() {
    // OK: the function requires opt-in as well
    println(getDate())
}
```

同样，如果声明的签名中包含要求选择加入的类型，即使给该声明添加 `@OptIn`，签名中的选择加入要求仍会传递给调用者：

```kotlin
// Client code
@OptIn(MyDateTime::class)
// Propagates opt-in due to DateProvider in the signature
fun getDate(dateProvider: DateProvider = DateProvider()): Date

fun displayDate() {
    println(getDate())
    // Error: getDate() requires opt-in
}
```

传递选择加入要求时需要注意，即使原 API 元素已进入稳定阶段，不再要求选择加入，仍带有该标记的其他 API 元素也会继续被视为实验性 API。例如，假设库作者认为 `getDate()` 已经稳定，因此移除了它的选择加入要求：

```kotlin
// Library code
// No opt-in requirement
fun getDate(): Date {
    val dateProvider: DateProvider
    // ...
}
```

如果没有从 `displayDate()` 中移除相应的标记注解，即使调用 `getDate()` 已经无需选择加入，`displayDate()` 仍属于实验性 API：

```kotlin
// Client code

// Still experimental!
@MyDateTime 
fun displayDate() {
    // Uses a stable library function
    println(getDate())
}
```

#### 选择加入多个 API {id=opt-in-to-multiple-apis}

要同时传递多个 API 的选择加入要求，请用相应的所有标记注解标注声明。例如：

```kotlin
@ExperimentalCoroutinesApi
@FlowPreview
```

如果只想在本地选择加入这些 API，也可以使用 `@OptIn`：

```kotlin
@OptIn(ExperimentalCoroutinesApi::class, FlowPreview::class)
```

### 在文件级别选择加入 {id=opt-in-a-file}

要让文件中的所有函数和类都能使用要求选择加入的 API，请在文件开头、包声明和导入语句之前添加文件级注解 `@file:OptIn`。

 ```kotlin
 // Client code
 @file:OptIn(MyDateTime::class)
 ```

### 在模块级别选择加入 {id=opt-in-a-module}

> 从 Kotlin 1.6.0 起可以使用 `-opt-in` 编译器选项。更早的 Kotlin 版本请使用 `-Xopt-in`。
>
{style="note"}

如果不想在每个使用相关 API 的位置都添加注解，可以为整个模块选择加入。编译模块时，使用 `-opt-in` 参数指定该 API 的选择加入要求注解的完全限定名，例如 `-opt-in=org.mylibrary.OptInAnnotation`。这相当于为模块中的每个声明添加 `@OptIn(OptInAnnotation::class)` 注解。

如果使用 Gradle 构建模块，可以按以下方式添加参数：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named<KotlinCompilationTask<*>>("compileKotlin").configure {
    compilerOptions.optIn.add("org.mylibrary.OptInAnnotation")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
import org.jetbrains.kotlin.gradle.tasks.KotlinCompilationTask
// ...

tasks.named('compileKotlin', KotlinCompilationTask) {
    compilerOptions {
        optIn.add('org.mylibrary.OptInAnnotation')
    }
}
```

</tab>
</tabs>

如果 Gradle 模块是多平台模块，请使用 `optIn` 方法：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    compilerOptions {
        optIn.add("org.mylibrary.OptInAnnotation")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    compilerOptions {
        optIn.add('org.mylibrary.OptInAnnotation')
    }
}
```

</tab>
</tabs>

使用 Maven 时，配置如下：

```xml
<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <version>${kotlin.version}</version>
            <executions>...</executions>
            <configuration>
                <args>
                    <arg>-opt-in=org.mylibrary.OptInAnnotation</arg>                    
                </args>
            </configuration>
        </plugin>
    </plugins>
</build>
```

要在模块级别选择加入多个 API，请为模块中用到的每个选择加入标记分别添加一个上述参数。

### 选择加入以继承类或接口 {id=opt-in-to-inherit-from-a-class-or-interface}

有时，库作者只希望用户在扩展 API 前显式选择加入。例如，某个 API 已可稳定调用，但以后可能增加新的抽象函数，因此继承它仍有风险。库作者可以在[开放类](inheritance.md)、[抽象类](classes.md#abstract-classes)和[非函数式接口](interfaces.md)上添加 [`@SubclassOptInRequired`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-subclass-opt-in-required/) 注解来提出这一要求。

如果希望扩展这样的 API 元素，并要求后续继承者也选择加入，请使用 `@SubclassOptInRequired` 注解并引用相应的标记注解类。假设有一个要求继承者选择加入的 `CoreLibraryApi` 接口：

```kotlin
// Library code
@RequiresOptIn(
 level = RequiresOptIn.Level.WARNING,
 message = "Interfaces in this library are experimental"
)
annotation class UnstableApi()

@SubclassOptInRequired(UnstableApi::class)
// An interface requiring opt-in to extend
interface CoreLibraryApi 
```

声明继承 `CoreLibraryApi` 的新接口时，在声明前添加 `@SubclassOptInRequired`，并引用 `UnstableApi` 注解类：

```kotlin
// Client code
@SubclassOptInRequired(UnstableApi::class)
interface SomeImplementation : CoreLibraryApi
```

注意，在类上添加 `@SubclassOptInRequired` 不会把选择加入要求传递给任何[内部类或嵌套类](nested-classes.md)：

```kotlin
// Library code
@RequiresOptIn
annotation class ExperimentalFeature

@SubclassOptInRequired(ExperimentalFeature::class)
open class FileSystem {
    open class File
}

// Client code

// Opt-in is required
class NetworkFileSystem : FileSystem()

// Nested class
// No opt-in required
class TextFile : FileSystem.File()
```

也可以直接使用 `@OptIn` 选择加入。如果想让代码中所有使用该类的地方都需要选择加入，则可以使用实验性 API 的标记注解：

```kotlin
// Client code
// With @OptIn annotation
@OptInRequired(UnstableApi::class)
interface SomeImplementation : CoreLibraryApi

// With annotation referencing annotation class
// Propagates the opt-in requirement further
@UnstableApi
interface SomeImplementation : CoreLibraryApi
```

## 要求用户在使用 API 前选择加入 {id=require-opt-in-to-use-api}

作为库作者，你可以要求用户先选择加入才能使用你的 API。还可以告知用户使用 API 的特殊条件，直到你决定移除该要求。

### 创建选择加入要求注解 {id=create-opt-in-requirement-annotations}

要求用户在使用模块的 API 前选择加入，首先需要创建一个注解类，用作**选择加入要求注解**。必须用 [`@RequiresOptIn`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-requires-opt-in/) 标注这个类：

```kotlin
@RequiresOptIn
@Retention(AnnotationRetention.BINARY)
@Target(AnnotationTarget.CLASS, AnnotationTarget.FUNCTION)
annotation class MyDateTime
```

选择加入要求注解必须满足以下条件：

* [保留策略](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-retention/)为 `BINARY` 或 `RUNTIME`。
* [注解目标](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.annotation/-target/)不能包含 `EXPRESSION`、`FILE`、`TYPE` 或 `TYPE_PARAMETER`。
* 不接受任何参数。

选择加入要求有两个可选的[严重级别](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-requires-opt-in/-level/)：

* `RequiresOptIn.Level.ERROR`（默认）：必须选择加入，否则使用已标记 API 的代码无法通过编译。
* `RequiresOptIn.Level.WARNING`：建议选择加入，但不强制要求。未选择加入时，编译器会发出警告。

通过 `@RequiresOptIn` 注解的 `level` 参数指定所需级别。

还可以通过 `message` 向 API 用户提供说明。如果用户没有选择加入就尝试使用 API，编译器会显示这条消息：

```kotlin
@RequiresOptIn(level = RequiresOptIn.Level.WARNING, message = "This API is experimental. It can be incompatibly changed in the future.")
@Retention(AnnotationRetention.BINARY)
@Target(AnnotationTarget.CLASS, AnnotationTarget.FUNCTION)
annotation class ExperimentalDateTime
```

如果发布的多个独立功能都需要用户选择加入，请为每个功能分别声明注解。这样，用户只需接受自己明确选择的功能，使用 API 时更安全。你也可以单独移除某个功能的选择加入要求，便于维护 API。

### 标记 API 元素 {id=mark-api-elements}

要求用户在使用某个 API 元素前选择加入，只需用选择加入要求注解标注该元素的声明：

```kotlin
@MyDateTime
class DateProvider

@MyDateTime
fun getTime(): Time {}
```

有些语言元素不能使用选择加入要求注解：

* 对于属性，只能标注属性本身，不能标注其幕后字段或 getter。
* 不能标注局部变量或值参数。

## 要求用户在扩展 API 前选择加入 {id=require-opt-in-to-extend-api}

有时你可能想更精细地控制 API 中哪些部分可以使用、哪些部分可以扩展。例如，某个 API 已可稳定调用，但扩展它时可能面临以下问题：

* **实现要求尚不稳定**。例如，一组接口仍在演进，你预计会添加没有默认实现的新抽象函数。
* **实现时需要格外谨慎，稍有不慎就会出错**。例如，多个函数的行为必须相互协调。
* **未来可能放宽契约**，导致外部实现无法保持向后兼容。例如，将输入参数类型从 `T` 改为可空的 `T?`，而已有实现此前没有考虑 `null` 值。

在这些情况下，可以要求用户先选择加入，才能通过继承或实现抽象函数来扩展 API。使用 [`@SubclassOptInRequired`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-subclass-opt-in-required/) 注解，可以对[开放类](inheritance.md)、[抽象类](classes.md#abstract-classes)和[非函数式接口](interfaces.md)施加这一要求。

要为某个 API 元素添加选择加入要求，请使用 [`@SubclassOptInRequired`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-subclass-opt-in-required/) 注解，并引用相应的标记注解类：

```kotlin
@RequiresOptIn(
 level = RequiresOptIn.Level.WARNING,
 message = "Interfaces in this library are experimental"
)
annotation class UnstableApi()

@SubclassOptInRequired(UnstableApi::class)
// An interface requiring opt-in to extend
interface CoreLibraryApi 
```

通过 `@SubclassOptInRequired` 提出的选择加入要求不会传递给任何[内部类或嵌套类](nested-classes.md)。

要了解 `@SubclassOptInRequired` 在实际 API 中的用法，请参阅 `kotlinx.coroutines` 库的 [`SharedFlow`](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines.flow/-shared-flow/) 接口。

## 尚未稳定的 API 的选择加入要求 {id=opt-in-requirements-for-pre-stable-apis}

如果对尚未稳定的功能设置了选择加入要求，在 API 转为稳定版时需要谨慎处理，以免破坏客户端代码的兼容性。

API 正式以稳定版发布后，请从相关声明上移除选择加入要求注解，让客户端可以不受限制地使用这些 API。不过，应在模块中保留注解类，以便继续兼容现有的客户端代码。

为了提示 API 用户移除代码中不再需要的注解并重新编译模块，请用 [`@Deprecated`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-deprecated/) 标记这些注解类，并在弃用消息中说明原因。

```kotlin
@Deprecated("This opt-in requirement is not used anymore. Remove its usages from your code.")
@RequiresOptIn
annotation class ExperimentalDateTime
```
