[//]: # (title: Kotlin 序列化入门)

[序列化](serialization.md)将对象转换为便于存储或传输的格式，以便日后还原对象。

Kotlin 序列化支持多种格式。
本教程将介绍如何添加 Kotlin 序列化所需的插件和依赖项，以及如何使用 JSON 格式序列化和反序列化对象。

## 添加插件和依赖项 {id="add-plugins-and-dependencies"}

要在项目中使用 Kotlin 序列化，请根据所用的构建工具添加相应的插件和依赖配置。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
plugins {
    kotlin("plugin.serialization") version "%kotlinVersion%"
}

dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-serialization-json:%serializationVersion%")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
plugins {
    id 'org.jetbrains.kotlin.plugin.serialization' version '%kotlinVersion%'
}

dependencies {
    implementation 'org.jetbrains.kotlinx:kotlinx-serialization-json:%serializationVersion%'
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<properties>
    <kotlin.version>%kotlinVersion%</kotlin.version>
    <serialization.version>%serializationVersion%</serialization.version>
</properties>

<build>
    <plugins>
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <version>${kotlin.version}</version>
            <executions>
                <execution>
                    <id>compile</id>
                    <phase>compile</phase>
                    <goals>
                        <goal>compile</goal>
                    </goals>
                </execution>
            </executions>
            <configuration>
                <compilerPlugins>
                    <plugin>kotlinx-serialization</plugin>
                </compilerPlugins>
            </configuration>
            <dependencies>
                <dependency>
                    <groupId>org.jetbrains.kotlin</groupId>
                    <artifactId>kotlin-maven-serialization</artifactId>
                    <version>${kotlin.version}</version>
                </dependency>
            </dependencies>
        </plugin>
    </plugins>
</build>

<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-serialization-json</artifactId>
        <version>${serialization.version}</version>
    </dependency>
</dependencies>
```

</tab>
</tabs>

> 如果使用 Bazel，请参照 [rules_kotlin 仓库](https://github.com/bazelbuild/rules_kotlin/tree/master/examples/plugin/src/serialization)中的示例配置 Kotlin 编译器插件。
> Kotlin 团队未正式支持 Bazel，该仓库由其他维护者独立维护。
>
{style="tip"}

### 向多平台项目添加库 {id="add-the-library-to-a-multiplatform-project"}

要在多平台项目中使用 Kotlin 序列化处理 JSON，请将 JSON 序列化库添加到通用源码集的依赖项中。

```kotlin
commonMain {
    dependencies {
        implementation("org.jetbrains.kotlinx:kotlinx-serialization-json:%serializationVersion%")
    }
}
```

添加此依赖项时也会自动引入核心序列化库。

### 在 Android 项目中为 Kotlin 序列化配置 R8 {id="configure-r8-for-kotlin-serialization-in-android-projects" initial-collapse-state="collapsed" collapsible="true"}

Kotlin 序列化自带默认的 [ProGuard 规则](https://github.com/Kotlin/kotlinx.serialization/blob/master/rules/common.pro)，因此无需额外配置，[代码缩减](https://developer.android.com/topic/performance/app-optimization/enable-app-optimization)后也会保留所有可序列化类的序列化器。
不过，这些规则不适用于包含具名伴生对象的类。

要保留包含具名伴生对象的类的序列化器，请根据所用的[兼容模式](https://r8.googlesource.com/r8/+/refs/heads/master/compatibility-faq.md)，将相应规则添加到 `proguard-rules.pro` 文件中。

<tabs>
<tab id="compatibility" title="R8 兼容模式">

```bash
# Serializer for classes with named companion objects are retrieved using getDeclaredClasses
# If you have any such classes, replace the examples below with your own
-keepattributes InnerClasses # Required for getDeclaredClasses

-if @kotlinx.serialization.Serializable class
com.example.myapplication.HasNamedCompanion, # <-- List serializable classes with named companions
com.example.myapplication.HasNamedCompanion2
{
    static **$* *;
}
-keepnames class <1>$$serializer { # Using -keepnames is enough for the serializer() call to reference the class correctly
    static <1>$$serializer INSTANCE;
}
```

</tab>

<tab id="full" title="R8 完整模式">

```bash
# Serializer for classes with named companion objects are retrieved using getDeclaredClasses
# If you have any such classes, replace the examples below with your own
-keepattributes InnerClasses # Required for getDeclaredClasses

-if @kotlinx.serialization.Serializable class
com.example.myapplication.HasNamedCompanion, # <-- List serializable classes with named companions
com.example.myapplication.HasNamedCompanion2
{
    static **$* *;
}
-keepnames class <1>$$serializer { # Using -keepnames is enough for the serializer() call to reference the class correctly
    static <1>$$serializer INSTANCE;
}

# Keep both serializer and serializable classes to save the attribute InnerClasses
-keepclasseswithmembers, allowshrinking, allowobfuscation, allowaccessmodification class
com.example.myapplication.HasNamedCompanion, # <-- List serializable classes with named companions
com.example.myapplication.HasNamedCompanion2
{
    *;
}
```

</tab>
</tabs>

> 对于运行时从不进行序列化的可序列化类，可以自定义 ProGuard 规则，缩小[类的匹配范围](https://www.guardsquare.com/manual/configuration/usage)，将这些类排除在外。
>
{style="tip"}

## 将对象序列化为 JSON {id="serialize-objects-to-json"}

在 Kotlin 中，可以使用 `kotlinx-serialization-json` 库将对象序列化为 JSON。

要让类支持序列化，需要用 [`@Serializable`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-core/kotlinx.serialization/-serializable/) 注解标记该类。
该注解会指示编译器生成序列化和反序列化该类实例所需的代码。
详情请参阅 [`@Serializable` 注解](serialization-customization-options.md#the-serializable-annotation)。

下面通过一个示例来演示具体步骤。

1. 从所需的序列化库中导入相关声明。

    ```kotlin
    import kotlinx.serialization.*
    import kotlinx.serialization.json.*
    ```

2. 为类添加 `@Serializable` 注解，使其支持序列化。

    ```kotlin
    @Serializable
    data class Book(val yearPublished: Int, val title: String)
    ```

   > 默认情况下，`@Serializable` 注解会让所有具有幕后字段的属性参与序列化。
   > 你可以通过属性级注解、可选属性等方式自定义序列化行为。
   >
   > 详情请参阅[序列化类](serialization-customization-options.md)。
   >
   {style="note"}

3. 使用 [`Json.encodeToString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/encode-to-string.html) 函数序列化该类的实例。

    ```kotlin
    // Imports declarations from the serialization and JSON handling libraries
    import kotlinx.serialization.*
    import kotlinx.serialization.json.*

    // Marks the Book class as serializable
    @Serializable
    data class Book(val yearPublished: Int, val title: String)

    fun main() {
        // Serializes an instance of the Book class into a JSON string
        val json = Json.encodeToString(Book(1937, "The Hobbit"))
        println(json)
        // {"yearPublished":1937,"title":"The Hobbit"}
    }
    ```
   {kotlin-runnable="true" id="serialize-get-started"}

   得到的字符串以 JSON 格式表示该对象的状态，即 `{"yearPublished":1937,"title":"The Hobbit"}`。

   > 你也可以通过一次调用序列化整个对象集合。
   >
   > ```kotlin
   > val bookList = listOf(Book(1937, "The Hobbit"), Book(1867, "War and Peace"))
   > val jsonList = Json.encodeToString(bookList)
   > ```
   >
   {style="tip"}

## 从 JSON 反序列化对象 {id="deserialize-objects-from-json"}

反序列化会将 JSON 字符串还原为对象。

在 Kotlin 中，可以按以下步骤从 JSON 反序列化对象。

1. 从所需的序列化库中导入相关声明。

    ```kotlin
    import kotlinx.serialization.*
    import kotlinx.serialization.json.*
    ```

2. 为类添加 `@Serializable` 注解，使其支持序列化。

    ```kotlin
    @Serializable
    data class Book(val yearPublished: Int, val title: String)
    ```

3. 使用 [`Json.decodeFromString()`](https://kotlinlang.org/api/kotlinx.serialization/kotlinx-serialization-json/kotlinx.serialization.json/-json/decode-from-string.html) 函数从 JSON 反序列化对象。

    ```kotlin
    // Imports declarations from the serialization and JSON handling libraries
    import kotlinx.serialization.*
    import kotlinx.serialization.json.*

    // Marks the Book class as serializable
    @Serializable
    data class Book(val yearPublished: Int, val title: String)

    fun main() {
        // Deserializes a JSON string into an instance of the Book class
        val obj = Json.decodeFromString<Book>("""{"yearPublished":1937, "title": "The Hobbit"}""")
        println(obj)
        // Book(yearPublished=1937, title=The Hobbit)
    }
    ```
   {kotlin-runnable="true" id="deserialize-get-started"}

恭喜你！你已成功在 Kotlin 中将对象序列化为 JSON，并通过反序列化将其还原为对象。

## 下一步 {id="what-s-next"}

* 阅读[序列化内置类型](serialization-serialize-builtin-types.md)，学习如何序列化基本类型、字符串以及部分标准库类的实例。
* 阅读[序列化类](serialization-customization-options.md)，了解如何自定义类的序列化方式，以及如何调整 `@Serializable` 注解的默认行为。
* 阅读 [JSON 序列化概览](serialization-configure-json-serialization.md)，深入了解如何处理 JSON 数据和配置 JSON 序列化。
