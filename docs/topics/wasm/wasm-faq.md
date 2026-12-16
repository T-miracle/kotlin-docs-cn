[//]: # (title: Kotlin/Wasm 常见问题)

<web-summary>了解有关 Kotlin/Wasm 浏览器兼容性、WebAssembly 特性、编译器配置和故障排查的常见问题及其解答。</web-summary>

## 我的库应该支持哪些 Kotlin/Wasm 目标？ {id="which-kotlinwasm-targets-should-my-library-support"}

如果库的功能和依赖项允许，建议同时支持 `wasmJs` 和 `wasmWasi`。这样，库既可用于 JavaScript 环境，也可用于兼容 WASI 的运行时。

如果准备逐步添加对 Kotlin/Wasm 的支持，建议按以下顺序进行。

1. 先添加 `wasmJs`，这个目标更成熟，工具支持也更全面。
2. 再添加对 `wasmWasi` 的支持，让与平台无关的功能也能在 JavaScript 环境之外使用。

各个目标可用的 API 和运行环境可能有所不同，请在库支持的每个目标上进行测试。

## 哪些浏览器支持 Kotlin/Wasm？ {id=which-browsers-support-kotlin-wasm}

为了在 WebAssembly 上支持 Kotlin 的语言特性，Kotlin/Wasm 依赖垃圾回收（WasmGC）和异常处理等[WebAssembly 特性](#which-webassembly-features-does-kotlin-wasm-use)。

在下表列出的浏览器版本及更高版本中，无需额外配置即可运行应用。

| 浏览器 | 支持的最低版本 |
|----------------|---------------------------|
| Chrome         | 119                       |
| 基于 Chromium 的浏览器 | 119 |
| Firefox        | 120                       |
| Safari         | 18.2                      |


> 要获得最佳性能和开发体验，请使用可用的最新版浏览器。
>
{style="tip"}

## Kotlin/Wasm 使用了哪些 WebAssembly 特性？ {id=which-webassembly-features-does-kotlin-wasm-use}

Kotlin/Wasm 依赖以下[WebAssembly 特性](https://webassembly.org/features/)。

* [垃圾回收（WasmGC）](https://github.com/WebAssembly/gc)，为 WebAssembly 中的托管对象提供支持。
* 异常处理，工具链同时支持[旧版](https://github.com/WebAssembly/exception-handling/blob/main/proposals/exception-handling/legacy/Exceptions.md)和[新版](https://github.com/WebAssembly/exception-handling/blob/main/proposals/exception-handling/Exceptions.md)提案。

> 请使用最新版 Kotlin 和兼容的浏览器或运行时，充分利用当前支持的功能。
>
{style="tip"}

## 如何选择异常处理版本？ {id="how-do-i-choose-the-exception-handling-version"}

默认的异常处理版本取决于所选目标。

| 目标 | 默认版本 |
|------------|---------------------------|
| `wasmJs` | 旧版异常处理 |
| `wasmWasi` | 新版异常处理 |

要为 `wasmJs` 启用新版异常处理，请在 `build.gradle.kts` 文件中添加以下内容。

```kotlin
kotlin {
    wasmJs {
        compilerOptions {
            freeCompilerArgs.add("-Xwasm-use-new-exception-proposal")
        }
    }
}
```

`wasmWasi` 默认启用新版异常处理。如果你的运行时要求使用旧版提案，请按如下方式配置。

```kotlin
kotlin {
    wasmWasi {
        compilerOptions {
            freeCompilerArgs.add("-Xwasm-use-new-exception-proposal=false")
        }
    }
}
```

## 如何使用 JavaScript 默认导入？ {id="how-can-i-use-a-default-javascript-import"}

Kotlin/Wasm 使用具名导出。要使用默认导入，可以创建一个 JavaScript 封装模块，将这些导出项合并成一个对象再导出。

1. 创建一个 `.mjs` 文件，并写入以下内容。

   ```javascript
   import * as moduleExports from "./wasm-test.mjs";

   export { moduleExports as default };
   ```
2. 将 `wasm-test.mjs` 替换为生成的模块文件名。

将封装模块放在源码集的资源目录中，构建时就会自动将它复制到生成的 `.mjs` 文件所在的目录。如果将封装模块放在其他位置，请调整导入路径，或将它复制到生成的模块所在的目录。

## Kotlin/Wasm 支持增量编译吗？ {id="does-kotlinwasm-support-incremental-compilation"}

支持。Kotlin/Wasm 目标默认启用增量编译，只重新编译受更改影响的文件，从而缩短编译时间。

要停用增量编译，请在项目的 `gradle.properties` 或 `local.properties` 文件中添加以下内容。

```properties
kotlin.incremental.wasm=false
```

## 可以在运行时访问类的完全限定名吗？ {id="can-i-access-fully-qualified-class-names-at-runtime"}

可以。从 Kotlin 2.3.0 开始，Kotlin/Wasm 目标默认启用 `KClass.qualifiedName`。

完全限定名包含包名。它可以让运行时错误信息更加详尽，也方便你复用依赖这些信息的代码。

如果使用较早版本的 Kotlin，请在 `build.gradle.kts` 文件中显式启用此功能。

```kotlin
kotlin {
    wasmJs {
        compilerOptions {
            freeCompilerArgs.add("-Xwasm-kclass-fqn")
        }
    }
}
```

在较早版本的 Kotlin 中启用此选项会增大应用体积。

## Kotlin/Wasm 如何处理数组越界访问？ {id="how-does-kotlinwasm-handle-out-of-bounds-array-access"}

Kotlin/Wasm 默认启用数组边界检查。如果使用超出数组范围的索引访问元素，编译器生成的代码会抛出 `IndexOutOfBoundsException`。

显式边界检查可能带来性能开销。要停用这些检查，请在 `build.gradle.kts` 文件中添加 `-Xwasm-enable-array-range-checks=false` 选项。

停用后，越界访问会触发 WebAssembly 陷阱（trap），中止当前调用栈的执行。在 JavaScript 环境中，陷阱表现为 `WebAssembly.RuntimeError`，可以在 JavaScript 端捕获。

## 如何直接在 Wasm 模块之间导入和导出函数？ {id="how-can-i-import-and-export-functions-directly-between-wasm-modules"}

可以使用以下实验性 WebAssembly 互操作注解。

* [`@WasmImport`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.wasm/-wasm-import/) 从宿主环境或其他 Wasm 模块导入函数。
* [`@WasmExport`](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.wasm/-wasm-export/) 将 Kotlin 函数导出到宿主环境或其他 Wasm 模块。

这些注解直接作用于 Wasm 模块边界，无需 JavaScript 类型适配器。

这些注解的设计和行为可能在未来的 Kotlin 版本中发生变化。使用前必须显式[选择加入](opt-in-requirements.md)。

## 为什么应用在调试期间反复重新加载？ {id="why-does-my-application-reload-repeatedly-during-debugging"}

运行面向开发的 Gradle 任务（`*DevRun`）时，Kotlin 会自动向浏览器提供源文件，方便调试。监听这些文件的变化可能会导致浏览器在编译和打包完成前就重新加载页面。

要避免此问题，请配置 webpack，使其忽略 Kotlin 源文件并停止监听服务器提供的静态文件。在项目根目录下的 `webpack.config.d` 目录中创建一个 `.js` 文件，内容如下。

```javascript
config.watchOptions = config.watchOptions || {
    ignored: ["**/*.kt", "**/node_modules"]
};

if (config.devServer) {
    config.devServer.static = config.devServer.static.map(file => {
        if (typeof file === "string") {
            return {
                directory: file,
                watch: false,
            };
        } else {
            return file;
        }
    });
}
```

有关调试的更多信息，请参阅[调试 Kotlin/Wasm 代码](wasm-debugging.md)。

## 在哪里可以找到 Kotlin/Wasm 配置示例？ {id="where-can-i-find-kotlinwasm-configuration-examples"}

浏览[Kotlin/Wasm 示例](https://github.com/Kotlin/kotlin-wasm-examples)，查看示例项目、依赖项配置和集成方式。
