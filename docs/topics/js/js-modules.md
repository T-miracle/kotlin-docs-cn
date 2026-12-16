[//]: # (title: JavaScript 模块)

可以将 Kotlin 项目编译为适用于多种常用模块系统的 JavaScript 模块。目前支持以下配置。

- [ES Modules](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Modules) 是 JavaScript 声明模块的标准方式，使用 `import/export` 语法。将 `target` 设为 `es2015` 时，默认使用这种方式。
- [通用模块定义（UMD）](https://github.com/umdjs/umd)同时兼容 *AMD* 和 *CommonJS*。UMD 模块即使未被导入，或在没有模块系统的环境中，也能执行。这是 `browser` 和 `nodejs` 目标的默认选项。
- [异步模块定义（AMD）](https://github.com/amdjs/amdjs-api/wiki/AMD)是 [RequireJS](https://requirejs.org/) 等库使用的模块格式。
- [CommonJS](http://wiki.commonjs.org/wiki/Modules/1.1) 广泛用于 Node.js 和 npm，通过 `require` 函数和 `module.exports` 对象使用模块。
- Plain 模式不针对任何模块系统编译。可以在全局作用域中通过模块名访问模块。

## 浏览器目标 {id="browser-targets"}

如果要在浏览器环境中运行代码，并希望使用 UMD 以外的模块系统，可以在 `webpackTask` 配置块中指定模块类型。例如，下面的配置切换到 CommonJS。

```groovy
kotlin {
    js {
        browser {
            webpackTask {
                output.libraryTarget = "commonjs2"
            }
        }
        binaries.executable()
    }
}

```

webpack 提供了 `commonjs` 和 `commonjs2` 两种 CommonJS 变体，它们公开声明的方式不同。大多数情况下，建议使用 `commonjs2`，它会在生成的库中加入 `module.exports` 语法。也可以选择严格遵守 CommonJS 规范的 `commonjs`。有关这两种配置的区别，请参阅 [webpack 仓库](https://github.com/webpack/webpack/issues/1114)。

## JavaScript 库和 Node.js 文件 {id="javascript-libraries-and-nodejs-files"}

如果要创建供 JavaScript 或 Node.js 环境使用的库，切换模块系统的步骤略有不同。

### 选择目标模块系统 {id="choose-the-target-module-system"}

要选择目标模块系统，请在 Gradle 构建脚本中设置 `moduleKind` 编译器选项。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
tasks.withType<org.jetbrains.kotlin.gradle.targets.js.ir.KotlinJsIrLink> {
    compilerOptions.moduleKind.set(org.jetbrains.kotlin.gradle.dsl.JsModuleKind.MODULE_COMMONJS)
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
compileKotlinJs.compilerOptions.moduleKind = org.jetbrains.kotlin.gradle.dsl.JsModuleKind.MODULE_COMMONJS
```

</tab>
</tabs>

可选值包括 `umd`（默认）、`es`、`commonjs`、`amd` 和 `plain`。

> 注意区分这项配置与 `webpackTask.output.libraryTarget`。后者改变的是代码编译完成后由 _webpack_ 生成的输出，`compilerOptions.moduleKind` 则改变由 _Kotlin 编译器_ 生成的输出。
>
{style="note"}  

Kotlin Gradle DSL 还提供了将模块类型设为 CommonJS 或 ESM 的简便写法。

```kotlin
kotlin {
    js {
        useCommonJs()
        // OR
        useEsModules()
        // ...
    }
}
```

## `@JsModule` 注解 {id="jsmodule-annotation"}

可以通过 `@JsModule` 注解告诉 Kotlin，某个外部类、包、函数或属性对应一个 JavaScript 模块。假设有一个名为 “hello” 的 CommonJS 模块。

```javascript
module.exports.sayHello = function (name) { alert("Hello, " + name); }
```

在 Kotlin 中应这样声明它。

```kotlin
@JsModule("hello")
external fun sayHello(name: String)
```

### 将 `@JsModule` 应用于包 {id="apply-jsmodule-to-packages"}

有些 JavaScript 库导出的是包（命名空间）。在 JavaScript 中，这样的包是一个 *对象*，它的 *成员* 包括类、函数和属性。直接将这些包作为 Kotlin 对象导入往往不够自然。可以使用以下写法，让编译器将导入的 JavaScript 包映射为 Kotlin 包。

```kotlin
@file:JsModule("extModule")

package ext.jspackage.name

external fun foo()

external class C
```

对应的 JavaScript 模块声明如下。

```javascript
module.exports = {
  foo: { /* some code here */ },
  C: { /* some code here */ }
}
```

标有 `@file:JsModule` 注解的文件只能声明外部成员。下面的代码会产生编译错误。

```kotlin
@file:JsModule("extModule")

package ext.jspackage.name

external fun foo()

fun bar() = "!" + foo() + "!" // error here
```

### 导入层次更深的包 {id="import-deeper-package-hierarchies"}

上例中的 JavaScript 模块只导出一个包。有些 JavaScript 库会从同一个模块中导出多个包。Kotlin 也支持这种情况，但需要为每个导入的包单独创建一个 `.kt` 文件。

下面在前面的示例中增加一层结构。

```javascript
module.exports = {
  mylib: {
    pkg1: {
      foo: function () { /* some code here */ },
      bar: function () { /* some code here */ }
    },
    pkg2: {
      baz: function () { /* some code here */ }
    }
  }
}
```

要在 Kotlin 中导入这个模块，需要编写两个 Kotlin 源文件。

```kotlin
@file:JsModule("extModule")
@file:JsQualifier("mylib.pkg1")

package extlib.pkg1

external fun foo()

external fun bar()
```

第二个文件的内容如下。

```kotlin
@file:JsModule("extModule")
@file:JsQualifier("mylib.pkg2")

package extlib.pkg2

external fun baz()
```

### `@JsNonModule` 注解 {id="jsnonmodule-annotation"}

如果没有将 Kotlin 代码编译为 JavaScript 模块，默认就不能使用标有 `@JsModule` 的声明。开发者通常同时提供 JavaScript 模块和可下载的 `.js` 文件。后者可以复制到项目的静态资源目录，通过 `<script>` 标签引入。要告诉 Kotlin 某个 `@JsModule` 声明也能用于非模块环境，请再为它添加 `@JsNonModule` 注解。以下面的 JavaScript 代码为例。

```javascript
function topLevelSayHello (name) { alert("Hello, " + name); }

if (module && module.exports) {
  module.exports = topLevelSayHello;
}
```

在 Kotlin 中可以这样描述它。

```kotlin
@JsModule("hello")
@JsNonModule
@JsName("topLevelSayHello")
external fun sayHello(name: String)
```

### Kotlin 标准库使用的模块系统 {id="module-system-used-by-the-kotlin-standard-library"}

Kotlin/JS 标准库随 Kotlin 一起分发，采用编译为 UMD 模块的单个文件，因此可以在上述各种模块系统中使用。大多数 Kotlin/JS 项目建议通过 Gradle 依赖引入 `kotlin-stdlib-js`。它也以 [`kotlin`](https://www.npmjs.com/package/kotlin) 包的形式发布在 npm 上。
