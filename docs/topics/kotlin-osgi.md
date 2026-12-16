[//]: # (title: Kotlin 与 OSGi)

要在 Kotlin 项目中启用 [OSGi](https://www.osgi.org/) 支持，请用 `kotlin-osgi-bundle` 替换常规 Kotlin 库。该包已包含 `kotlin-runtime`、`kotlin-stdlib` 和 `kotlin-reflect`，建议移除对这三个库的单独依赖。引入外部 Kotlin 库时也要注意，大多数常规 Kotlin 依赖项都未针对 OSGi 打包，应从项目中移除。

## Maven

在 Maven 项目中引入 Kotlin OSGi 包：

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-osgi-bundle</artifactId>
        <version>${kotlin.version}</version>
    </dependency>
</dependencies>
```

从外部库的传递依赖中排除标准库（仅 Maven 3 支持用星号通配符排除依赖）：

```xml
<dependency>
    <groupId>some.group.id</groupId>
    <artifactId>some.library</artifactId>
    <version>some.library.version</version>

    <exclusions>
        <exclusion>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>*</artifactId>
        </exclusion>
    </exclusions>
</dependency>
```

## Gradle

在 Gradle 项目中引入 `kotlin-osgi-bundle`：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    implementation(kotlin("osgi-bundle"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    implementation "org.jetbrains.kotlin:kotlin-osgi-bundle:%kotlinVersion%"
}
```

</tab>
</tabs>

可以用以下方式排除通过传递依赖引入的默认 Kotlin 库：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    implementation("some.group.id:some.library:someversion") {
        exclude(group = "org.jetbrains.kotlin")
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    implementation('some.group.id:some.library:someversion') {
        exclude group: 'org.jetbrains.kotlin'
    }
}
```

</tab>
</tabs>

## 常见问题 {id=faq}

### 为什么不直接在所有 Kotlin 库的清单中添加必要的配置项？ {id=why-not-just-add-required-manifest-options-to-all-kotlin-libraries}

虽然这是支持 OSGi 的首选方式，但目前仍难以解决[拆分包（split package）问题](https://docs.osgi.org/specification/osgi.core/7.0.0/framework.module.html#d0e5999)，暂时也没有计划进行如此大规模的改动。另一种方案是使用 `Require-Bundle`，但这种做法也有局限，因此不推荐。基于这些考虑，Kotlin 为 OSGi 单独提供了一个制品。
