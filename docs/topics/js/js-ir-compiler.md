[//]: # (title: Kotlin/JS 编译器功能)

Kotlin/JS 编译器会先将 Kotlin 代码转换为中间表示（IR），再生成 JavaScript 代码。这个中间步骤使编译器能够优化运行性能、减小输出体积并加快开发速度。你还可以控制生成的 JavaScript 的目标版本、模块系统、TypeScript 声明文件和输出粒度等。

## 设置目标 JavaScript 版本 {id="set-the-target-javascript-version"}

Kotlin/JS 编译器支持生成符合 ECMAScript 标准 ES5、ES2015 和 ES2020 版本的 JavaScript 代码。请选择目标环境支持的最新版本，在 `build.gradle.kts` 文件中设置 `target` 属性。例如，以下配置将目标版本设为 ES2020。

```kotlin
tasks.withType<KotlinJsCompile>().configureEach {
    compilerOptions {
        target = "es2020"
    }
}
```

各个目标版本支持的功能请参阅[设置 ECMAScript 目标版本](js-project-setup.md#set-an-ecmascript-target)。

## 配置模块系统 {id="configure-the-module-system"}

Kotlin/JS 编译器可以为 UMD、CommonJS、AMD 和 ES 模块等不同模块系统生成代码。要选择目标模块系统，请在 `build.gradle.kts` 文件中设置 `moduleKind` 编译器选项。

```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.targets.js.ir.KotlinJsIrLink> {
    compilerOptions.moduleKind.set(org.jetbrains.kotlin.gradle.dsl.JsModuleKind.MODULE_COMMONJS)
}
```

有关 `moduleKind` 支持的值和配置详情，请参阅 [JavaScript 模块](js-modules.md)。

## 生成 TypeScript 声明文件（`d.ts`） {id="generate-typescript-declaration-files-dts"}
<primary-label ref="experimental-opt-in"/>

Kotlin/JS 编译器可以根据 Kotlin 代码生成 TypeScript 类型声明。这些声明为 JavaScript 工具和 IDE 的代码补全及静态分析提供类型信息，让你能更方便地在 JavaScript 和 TypeScript 项目中使用 Kotlin API。

要生成声明文件，请为 Kotlin 声明添加 [`@JsExport`](js-to-kotlin-interop.md#jsexport-annotation) 注解，并在 `build.gradle.kts` 文件的 `js {}` 代码块中调用 `generateTypeScriptDefinitions()`。

```kotlin
kotlin {
    js {
        binaries.executable()
        browser {
        }
        generateTypeScriptDefinitions()
    }
}
```

编译器会收集标有 `@JsExport` 的顶层声明，并在 `.d.ts` 文件中生成对应的 TypeScript 声明。

详情请参阅[生成 TypeScript 声明文件（`d.ts`）](js-project-setup.md#generation-of-typescript-declaration-files-d-ts)。

## 配置输出粒度 {id="configure-output-granularity"}

可以选择编译器在项目中输出 `.js` 文件的方式。

* **按模块**为每个项目模块生成一个独立的 `.js` 文件（默认）。
* **按整个程序**为整个程序生成一个 `.js` 文件。
* **按文件**为每个 Kotlin 文件生成一个 `.js` 文件。如果文件包含导出的声明，则生成两个。此方式适用于目标版本为 `es2015` 或 `es2020` 的项目。

要更改粒度，请在 `gradle.properties` 文件中设置 `kotlin.js.ir.output.granularity` 属性。

```properties
# Default: per-module
kotlin.js.ir.output.granularity=whole-program
```

配置详情及按文件输出的要求请参阅[配置输出粒度](js-project-setup.md#configure-output-granularity)。

## 顶层属性的惰性初始化 {id="lazy-initialization-of-top-level-properties"}

为提高应用启动性能，Kotlin/JS 编译器对顶层属性采用惰性初始化。应用加载时只初始化启动所需的顶层属性，其他属性要等到实际运行用到它们的代码时才会初始化。

```kotlin
val a = run {
    val result = // intensive computations
    println(result)
    result
} // value is computed upon the first usage
```

如果某个属性需要在应用启动时立即初始化，请为它添加 [`@EagerInitialization`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.js/-eager-initialization/){nullable="true"} 注解。

## 开发版二进制文件的增量编译 {id="incremental-compilation-for-development-binaries"}

为了加快开发速度，Kotlin/JS 编译器提供了 _开发版二进制文件的增量编译模式_。在此模式下，编译器会按模块缓存 Gradle 任务 `compileDevelopmentExecutableKotlinJs` 的结果。后续编译时，未修改的源文件会复用缓存中的编译结果。这样可以缩短编译时间，尤其是在改动较小时。

默认启用增量编译。要禁用开发版二进制文件的增量编译，请在项目的 `gradle.properties` 或 `local.properties` 文件中添加以下一行。

```none
# Default: true
kotlin.incremental.js.ir=false
```

> 在增量编译模式下，从头开始的全量构建通常会更慢，因为需要创建并填充缓存。
>
{style="note"}

## 压缩生产版本中的成员名称 {id="minification-of-member-names-in-production"}

Kotlin/JS 编译器利用内部掌握的 Kotlin 类与函数之间的关系，更高效地缩短函数、属性和类的名称，从而减小应用打包后的体积。

使用[生产模式](js-project-setup.md#building-executables)构建 Kotlin/JS 应用时，默认会自动压缩成员名称。要禁用此功能，请使用 `-Xir-minimized-member-names` 编译器选项。

```kotlin
kotlin {
    js {
        compilations.all {
            compileTaskProvider.configure {
                compilerOptions.freeCompilerArgs.add("-Xir-minimized-member-names=false")
            }
        }
    }
}
```

## 死代码消除 {id="dead-code-elimination"}

[死代码消除](https://wikipedia.org/wiki/Dead_code_elimination)（DCE）通过移除未使用的属性、函数和类来减小生成的 JavaScript 代码的体积。

以下情况可能产生未使用的声明。

* 函数已被内联，没有任何地方再直接调用它。除少数例外情况，内联函数通常都如此。
* 模块使用了共享库。如果不执行 DCE，未用到的库代码也会包含在最终的包中。例如，Kotlin 标准库提供了处理列表、数组和字符序列的函数、DOM 适配器等。将全部功能生成 JavaScript 文件需要约 1.3 MB，而一个简单的 “Hello, world” 应用只需要控制台相关的函数，整个文件仅几 KB。

Kotlin/JS 编译器会自动控制是否执行 DCE。

* 构建 _开发版本_ 时禁用 DCE，对应以下 Gradle 任务。

  * `jsBrowserDevelopmentRun`
  * `jsBrowserDevelopmentWebpack`
  * `jsNodeDevelopmentRun`
  * `compileDevelopmentExecutableKotlinJs`
  * `compileDevelopmentLibraryKotlinJs`
  * 名称中包含 “development” 的其他 Gradle 任务

* 构建 _生产版本_ 时启用 DCE，对应以下 Gradle 任务。

  * `jsBrowserProductionRun`
  * `jsBrowserProductionWebpack`
  * `compileProductionExecutableKotlinJs`
  * `compileProductionLibraryKotlinJs`
  * 名称中包含 “production” 的其他 Gradle 任务

可以用 [`@JsExport`](js-to-kotlin-interop.md#jsexport-annotation) 注解指定 DCE 应视为根节点的声明。
