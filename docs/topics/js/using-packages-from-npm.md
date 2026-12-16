[//]: # (title: 使用 npm 依赖)

在 Kotlin/JS 项目中，可以通过 Gradle 插件管理所有依赖，包括 `kotlinx.coroutines`、`kotlinx.serialization` 和 `ktor-client` 等 Kotlin 多平台库。

要依赖来自 [npm](https://www.npmjs.com/) 的 JavaScript 包，可以用 Gradle DSL 提供的 `npm()` 函数指定要引入的包。下面以引入 [`is-sorted`](https://www.npmjs.com/package/is-sorted) 包为例。

在 Gradle 构建文件中，将 npm 依赖声明在相应源码集的 `dependencies {}` 代码块中。

<tabs group="npm-dsl">
<tab title="Kotlin 2.5.0 及更高版本" group-key="new-dsl">

```kotlin
kotlin {
    sourceSets {
        jsMain.dependencies {
            // ...
            npm("is-sorted", "^1.0.5")
        }
    }
}
```

新版 DSL 从 Kotlin 2.5.0 起可用。详情请参阅 [npm 依赖](js-project-setup.md#npm-dependencies)。

</tab>
<tab title="Kotlin 2.4.21 及更早版本" group-key="old-npm">

```kotlin
kotlin {
    sourceSets {
        jsMain {
            dependencies {
                // ...
                implementation(npm("is-sorted", "^1.0.5"))
            }
        }
    }
}
```

</tab>
</tabs>

JavaScript 模块通常采用动态类型，而 Kotlin 是静态类型语言，因此需要提供一层适配。在 Kotlin 中，这种适配通过 _外部声明_ 实现。`is-sorted` 包只提供一个函数，声明很简单。在源代码目录中新建 `is-sorted.kt` 文件，写入以下内容。

```kotlin
@JsModule("is-sorted")
@JsNonModule
external fun <T> sorted(a: Array<T>): Boolean
```

如果目标模块系统是 CommonJS，请相应调整 `@JsModule` 和 `@JsNonModule` 注解。

现在可以像调用普通 Kotlin 函数一样调用这个 JavaScript 函数。由于声明文件给出了具体的参数类型和返回类型，没有简单地将它们都设为 `dynamic`，编译器就能提供相应的支持并执行类型检查。

```kotlin
console.log("Hello, Kotlin/JS!")
console.log(sorted(arrayOf(1,2,3)))
console.log(sorted(arrayOf(3,1,2)))
```

在浏览器或 Node.js 中运行这三行代码，从输出可以看出，`sorted` 调用已正确映射到 `is-sorted` 包导出的函数。

```kotlin
Hello, Kotlin/JS!
true
false
```

JavaScript 包公开函数的方式有多种，例如具名导出和默认导出。因此，为其他 npm 包编写外部声明时，可能需要略微调整声明结构。

要进一步了解如何编写声明，请参阅[在 Kotlin 中调用 JavaScript](js-interop.md)。
