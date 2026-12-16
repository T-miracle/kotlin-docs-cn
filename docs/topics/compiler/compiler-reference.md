[//]: # (title: Kotlin 编译器选项)

<show-structure depth="1"/>

每个 Kotlin 发行版都包含面向各个目标平台的编译器，分别用于生成 JVM 字节码、JavaScript 代码以及[受支持平台](native-overview.md#target-platforms)的原生二进制文件。

以下工具会调用这些编译器：
* IDE：在 Kotlin 项目中点击 __Compile__ 或 __Run__ 按钮时。
* Gradle：在控制台或 IDE 中运行 `gradle build` 时。
* Maven：在控制台或 IDE 中运行 `mvn compile` 或 `mvn test-compile` 时。

也可以按照[命令行编译器使用教程](command-line.md)中的说明，从命令行手动运行 Kotlin 编译器。

## 编译器选项 {id=compiler-options}

Kotlin 编译器提供了多种选项，用于调整编译过程。本页按目标平台列出各个选项并说明其用途。

可以通过以下方式设置编译器选项及其值（即_编译器参数_）：
* 在 IntelliJ IDEA 中，打开 **Settings/Preferences** | **Build, Execution, Deployment** | **Compiler** | **Kotlin Compiler**，在 **Additional command line parameters** 文本框中输入编译器参数。
* 使用 Gradle 时，在 Kotlin 编译任务的 `compilerOptions` 属性中指定编译器参数。详情请参阅 [Gradle 编译器选项](gradle-compiler-options.md#how-to-define-options)。
* 使用 Maven 时，在 Maven 插件节点的 `<configuration>` 元素中指定编译器参数。详情请参阅 [Maven](maven-kotlin-compiler.md#specify-compiler-options)。
* 使用命令行编译器时，可以直接在调用命令中添加编译器参数，也可以将其写入[参数文件](#argfile)。

  例如：

  ```bash
  $ kotlinc hello.kt -include-runtime -d hello.jar
  ```

  > 在 Windows 上，如果编译器参数中含有分隔符（空白字符、`=`、`;` 或 `,`），请用双引号（`"`）将参数括起来。
  > ```
  > $ kotlinc.bat hello.kt -include-runtime -d "My Folder\hello.jar"
  > ```
  {style="note"}

## 编译器选项的架构 {id=schema-for-compiler-options}

所有编译器选项的通用架构以 JAR 构件 [`org.jetbrains.kotlin:kotlin-compiler-arguments-description`](https://central.sonatype.com/artifact/org.jetbrains.kotlin/kotlin-compiler-arguments-description) 的形式发布。该构件包含所有编译器选项说明的代码表示和等价的 JSON 表示（供非 Kotlin 程序使用），还包含各选项的引入版本、稳定版本等元数据。

## 通用选项 {id=common-options}

以下选项适用于所有 Kotlin 编译器。

### -api-version _version_

设置 API 版本，控制代码在运行时可以使用哪些 Kotlin API。例如，使用 Kotlin 2.4.0 编译器时，如果设置 `-api-version=2.1`，代码就能保持与 Kotlin 标准库 2.1.0 的兼容性。

`-api-version` 的值不能高于 `-language-version` 的值。

大多数情况下，API 版本应与[语言版本](#language-version-version)一致。如果你正在开发一个库，而用户必须运行旧版 Kotlin 标准库，则可以设置较低的 API 版本，以免意外使用这些用户无法使用的 API。

有关 API 版本如何影响兼容性的详情，请参阅[库作者的向后兼容性指南](api-guidelines-backward-compatibility.md#choose-compatible-language-and-api-versions)。

### -help (-h)

显示用法信息并退出。默认仅显示标准选项。要显示高级选项，请使用 `-X`。

### -kotlin-home _path_

指定 Kotlin 编译器的自定义路径，用于查找运行时库。

### -language-version _version_

设置语言版本，控制编译时可用的 Kotlin 语言特性。

例如，要在保留原有编译器行为的同时提高编译性能，可以搭配使用新版编译器和旧版语言。选择旧版语言后，无法使用更新的语言特性，也不会看到该版本之后引入的新错误和弃用提示。这对于需要兼容旧版 Kotlin 的库作者尤其有用。详情请参阅[库作者的向后兼容性指南](api-guidelines-backward-compatibility.md#choose-compatible-language-and-api-versions)。

可以选择最新的 Kotlin 稳定版或之前的三个版本之一作为语言版本。例如，Kotlin 2.5.0 支持 2.2 至 2.5 的语言版本。选择支持范围内最旧的版本时，通常会收到弃用警告。详情请参阅[兼容性选项](kotlin-evolution-principles.md#compatibility-options)。

使用较旧的语言版本时，也需要使用较旧的 API 版本。详情请参阅[](#api-version-version)。

> 也可以通过设置更新的语言版本，在即将推出的特性稳定前试用它们。不过，建议按照各项特性的专门说明逐一启用。
>
{style="tip"}

### -opt-in _annotation_

通过指定标记注解的全限定名，允许使用[需要显式选择加入](opt-in-requirements.md)的 API。

### -P plugin:pluginId:optionName=value

向 Kotlin 编译器插件传递一个选项。核心插件及其选项见[核心编译器插件](components-stability.md#core-compiler-plugins)一节。

### -progressive

为编译器启用[渐进模式](whatsnew13.md#progressive-mode)。

在渐进模式下，弃用措施和针对不稳定代码的错误修复会立即生效，无需经过逐步迁移周期。在渐进模式下编写的代码向后兼容，但在其他模式下编写的代码可能会在渐进模式下出现编译错误。

### -script

执行 Kotlin 脚本文件。使用此选项时，编译器会执行参数列表中的第一个 Kotlin 脚本文件（`*.kts`）。

### -verbose

启用详细日志，输出编译过程的详细信息。

### -version

显示编译器版本。

### -X

<primary-label ref="experimental-general"/>

显示高级选项的相关信息并退出。这些选项目前尚未稳定，其名称和行为可能更改，恕不另行通知。

### Kotlin 契约选项 {id=kotlin-contract-options}
<primary-label ref="experimental-general"/>

以下选项可启用实验性的 Kotlin 契约特性。

#### -Xallow-contracts-on-more-functions

允许在更多声明中使用契约，包括属性访问器和特定的运算符函数，并支持对泛型类型进行类型断言。

#### -Xallow-condition-implies-returns-contracts

允许在契约中使用 `returnsNotNull()` 函数，以便在满足指定条件时假定返回值非空。

#### -Xallow-holdsin-contract

允许在契约中使用 `holdsIn` 关键字，以便假定某个布尔条件在 lambda 表达式内为 `true`。

### -Xallow-pre-17-runtime-jdk
<primary-label ref="experimental-general"/>

抑制在低于 17 的 JDK 版本上运行编译器时报告的错误。此选项可在升级到 JDK 17 期间临时使用。Kotlin 2.5.20 将强制要求使用 JDK 17，届时将移除此选项。

### -Xallow-reified-type-in-catch
<primary-label ref="experimental-general"/>

允许在 `inline` 函数的 `catch` 子句中使用具体化的 `Throwable` 类型形参。

### -Xcollection-literals
<primary-label ref="experimental-general"/>

启用方括号语法 `[]` 的[集合字面量](whatsnew24.md#support-for-collection-literals)。

### -Xcompiler-plugin-order={plugin.before>plugin.after}
<primary-label ref="experimental-general"/>

配置编译器插件的执行顺序。编译器先运行 `plugin.before`，再运行 `plugin.after`：

对于三个或更多插件，可以定义多条排序规则。例如：

```bash
kotlinc -Xcompiler-plugin-order=plugin.first>plugin.middle
kotlinc -Xcompiler-plugin-order=plugin.middle>plugin.last
```

最终的执行顺序如下：

1. `plugin.first`
2. `plugin.middle`
3. `plugin.last`

如果某个编译器插件不存在，则忽略相应的规则。

可以通过 ID 配置以下插件：

| 编译器插件 | 插件 ID |
|-----------------------------|--------------------------------------------|
| `all-open`, `kotlin-spring` | `org.jetbrains.kotlin.allopen`             |
| AtomicFU                    | `org.jetbrains.kotlinx.atomicfu`           |
| Compose                     | `androidx.compose.compiler.plugins.kotlin` |
| `js-plain-objects`          | `org.jetbrains.kotlinx.jspo`               |
| `jvm-abi-gen`               | `org.jetbrains.kotlin.jvm.abi`             |
| kapt                        | `org.jetbrains.kotlin.kapt3`               |
| Lombok                      | `org.jetbrains.kotlin.lombok`              |
| `no-arg`, `kotlin-jpa`      | `org.jetbrains.kotlin.noarg`               |
| Parcelize                   | `org.jetbrains.kotlin.parcelize`           |
| Power-assert                | `org.jetbrains.kotlin.powerassert`         |
| SAM with receiver           | `org.jetbrains.kotlin.samWithReceiver`     |
| Serialization               | `org.jetbrains.kotlinx.serialization`      |

此执行顺序只影响编译器插件的后端，不影响前端。

### -Xcompanion-blocks
<primary-label ref="experimental-opt-in"/>

启用[伴生块](whatsnew25.md#companion-extensions-and-blocks)，无需声明伴生对象即可声明能通过类型名称访问的函数和属性。

### -Xcompanion-blocks-and-extensions
<primary-label ref="experimental-opt-in"/>

启用[伴生扩展和伴生块](whatsnew25.md#companion-extensions-and-blocks)，无需声明伴生对象即可声明能通过类型名称访问的函数、属性和扩展。

### -Xdata-flow-based-exhaustiveness
<primary-label ref="experimental-general"/>

为 `when` 表达式启用基于数据流的穷尽性检查。

### -Xexplicit-context-arguments
<primary-label ref="experimental-general"/>

允许为上下文形参显式传递[上下文实参](context-parameters.md#pass-context-arguments-explicitly)。

这样就可以在调用处传递上下文实参，消除重载解析的歧义。

### -Xfull-value-classes
<primary-label ref="experimental-general"/>

启用对完整值类的支持，包括具有多个属性的类型、抽象值类和值对象。

详情请参阅[完整值类](whatsnew25.md#full-value-classes)。

### -Xklib-ir-inliner
<primary-label ref="experimental-general"/>

配置是否为 Kotlin/Native、Kotlin/JS 和 Kotlin/Wasm 启用[模块内内联](whatsnew24.md#consistent-intra-module-function-inlining-during-klib-compilation)。默认启用。

此选项支持以下模式：

* `disabled`：为 Kotlin/Native、Kotlin/JS 和 Kotlin/Wasm 禁用模块内内联。
* `full`：启用跨模块内联。

### -Xname-based-destructuring
<primary-label ref="experimental-opt-in"/>

配置编译器在处理圆括号简写形式的[解构声明](destructuring-declarations.md)时，按位置或按名称解构。

此选项支持以下模式：

* `only-syntax`：对圆括号简写形式的声明按位置解构（默认）。
* `name-mismatch`：对圆括号简写形式的声明按位置解构。如果解构数据类时使用的变量名与对应的属性名不同，则发出警告。
* `complete`：对圆括号简写形式的声明按名称解构。

默认的 `only-syntax` 模式启用显式按名称解构，这项特性已[稳定](components-stability.md#stability-levels-explained)。`name-mismatch` 和 `complete` 模式均为[实验性](components-stability.md#stability-levels-explained)功能，需要显式选择加入。

### -Xphases-to-dump-before
<primary-label ref="experimental-general"/>

设为 `ExternalPackageParentPatcherLowering` 可在中间表示（IR）降级转换阶段之后生成转储文件。在 Kotlin/JVM 中，使用 [`-Xdump-directory`](#xdump-directory) 编译器选项配置输出目录。

### -Xreturn-value-checker

配置编译器如何[报告被忽略的返回值](unused-return-value-checker.md)：

* `check`：启用检查器，忽略已标记函数的返回值时发出警告（默认）。
* `full`：启用检查器，将项目中的所有函数视为已标记，忽略返回值时发出警告。
* `disable`：禁用未使用返回值检查器。

### -Xstrict-equality-for-structural-classes
<primary-label ref="experimental-opt-in"/>

为结构类启用严格相等性检查。编译器会根据操作数的已知类型，报告结果恒为 `false` 的 `==` 比较或结果恒为 `true` 的 `!=` 比较。

### 警告管理 {id=warning-management}

#### -nowarn

抑制编译期间的所有警告。

#### -Werror

将所有警告视为编译错误。

#### -Wextra

启用[针对声明、表达式和类型的额外编译器检查](whatsnew21.md#extra-compiler-checks)，在满足相应条件时发出警告。

#### -Xrender-internal-diagnostic-names
<primary-label ref="experimental-general"/>

在警告旁显示内部诊断名称，方便确定 `-Xwarning-level` 选项所需的 `DIAGNOSTIC_NAME`。

#### -Xwarning-level
<primary-label ref="experimental-general"/>

配置特定编译器警告的严重级别：

```bash
kotlinc -Xwarning-level=DIAGNOSTIC_NAME:(error|warning|disabled)
```

* `error`：仅将指定的警告提升为错误。
* `warning`：针对指定的诊断发出警告，默认启用。
* `disabled`：在整个模块中仅抑制指定的警告。

可以结合模块级规则和特定规则调整项目中的警告报告方式：

| 命令 | 说明 |
|----------------------------------------------------|-------------------------------------------------------------|
| `-nowarn -Xwarning-level=DIAGNOSTIC_NAME:warning` | 仅保留指定的警告，抑制其余警告。 |
| `-Werror -Xwarning-level=DIAGNOSTIC_NAME:warning` | 将指定警告以外的所有警告提升为错误。 |
| `-Wextra -Xwarning-level=DIAGNOSTIC_NAME:disabled` | 启用指定检查以外的所有额外检查。 |

如果要从通用规则中排除许多警告，可以使用 [`@argfile`](#argfile) 将它们单独列在一个文件中。

使用 [`-Xrender-internal-diagnostic-names`](#xrender-internal-diagnostic-names) 可以查找 `DIAGNOSTIC_NAME`。

### @argfile

从指定文件读取编译器选项。文件中可以包含编译器选项及其值和源文件路径。选项与路径之间用空白字符分隔。例如：

```
-include-runtime -d hello.jar hello.kt
```

如果要传递的值包含空白字符，请用单引号（**'**）或双引号（**"**）将其括起来。如果值本身包含引号，请使用反斜杠（**\\**）转义。

```
-include-runtime -d 'My folder'
```

还可以传入多个参数文件，例如将编译器选项与源文件列表分开存放。

```bash
$ kotlinc @compiler.options @classes
```

如果文件位于其他目录，请使用相对路径。

```bash
$ kotlinc @options/compiler.options hello.kt
```

## Kotlin/JVM 编译器选项 {id=kotlinjvm-compiler-options}

Kotlin/JVM 编译器将 Kotlin 源文件编译为 Java 类文件。命令行工具 `kotlinc` 和 `kotlinc-jvm` 既可用于编译，也可用于执行 Kotlin 脚本文件。

除[通用选项](#common-options)外，Kotlin/JVM 编译器还提供以下选项。

### -classpath _path_ (-cp _path_)

在指定路径中查找类文件。类路径可包含文件和目录路径、ZIP 文件或 JAR 文件。各项之间使用系统路径分隔符（Windows 上为 **;**，macOS 和 Linux 上为 **:**）。

### -d _path_

将生成的类文件放在指定位置。该位置可以是目录、ZIP 文件或 JAR 文件。

### -include-runtime

将 Kotlin 运行时打包到输出的 JAR 文件中，使其可以在任何支持 Java 的环境中运行。

### -jdk-home _path_

如果使用的 JDK 主目录与默认的 `JAVA_HOME` 不同，请指定要加入类路径的自定义 JDK 主目录。

### -Xjdk-release=version

<primary-label ref="experimental-general"/>

指定生成的 JVM 字节码的目标版本，并将类路径中的 JDK API 限制在指定的 Java 版本内。此选项会自动设置 [`-jvm-target version`](#jvm-target-version)。可选值为 `1.8`、`9`、`10`、……、`28`。

> 此选项[不保证](https://youtrack.jetbrains.com/issue/KT-29974)在所有 JDK 发行版上都有效。
>
{style="note"}

### -jvm-default _mode_

控制如何将接口中声明的函数编译为 JVM 默认方法。

| 模式 | 说明 |
|--------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| `enable` | 在接口中生成默认实现，并在子类中生成桥接函数，同时生成 `DefaultImpls` 类（默认）。 |
| `no-compatibility` | 仅在接口中生成默认实现，跳过兼容性桥接方法和 `DefaultImpls` 类。 |
| `disable` | 仅生成兼容性桥接方法和 `DefaultImpls` 类，跳过默认方法。 |

### -jvm-target _version_

指定生成的 JVM 字节码的目标版本。可选值为 `1.8`、`9`、`10`、……、`28`。默认值为 `%defaultJvmTargetVersion%`。

### -java-parameters

生成 Java 1.8 反射机制访问方法参数所需的元数据。

### -module-name _name_ (JVM)

为生成的 `.kotlin_module` 文件设置自定义名称。

### -no-jdk

不自动将 Java 运行时加入类路径。

### -no-reflect

不自动将 Kotlin 反射库（`kotlin-reflect.jar`）加入类路径。

### -no-stdlib (JVM)

不自动将 Kotlin/JVM 标准库（`kotlin-stdlib.jar`）和 Kotlin 反射库（`kotlin-reflect.jar`）加入类路径。

### -script-templates _classnames[,]_

指定脚本定义模板类。请使用全限定类名，并用逗号（**,**）分隔。

### -Xadd-modules=module[,]
<primary-label ref="experimental-general"/>

指定除初始模块以外还要解析的根模块。设为 `ALL-MODULE-PATH` 可解析模块路径上的所有模块。多个模块之间用逗号（**,**）分隔。

例如，要解析孵化器模块：

```bash
kotlinc -Xadd-modules=jdk.incubator.vector
```

### -Xdump-directory
<primary-label ref="experimental-general"/>

配置编译器选项 [`-Xphases-to-dump-before`](#xphases-to-dump-before) 所用的转储文件目录。

### -Xjvm-expose-boxed
<primary-label ref="experimental-general"/>

为模块中的所有内联值类生成装箱版本，并为使用这些类的函数生成相应的装箱版本，以便从 Java 访问二者。详情请参阅从 Java 调用 Kotlin 指南中的[内联值类](java-to-kotlin-interop.md#inline-value-classes)一节。

### -Xnullability-annotations
<primary-label ref="experimental-general"/>

配置 Kotlin 编译器如何解读特定 Java 包中的可空性注解。

有关支持的注解和配置选项的完整列表，请参阅[可空性注解](java-interop.md#nullability-annotations)。

## Kotlin/JS 编译器选项 {id=kotlinjs-compiler-options}

Kotlin/JS 编译器将 Kotlin 源文件编译为 JavaScript 代码。对应的命令行工具为 `kotlinc-js`。

除[通用选项](#common-options)外，Kotlin/JS 编译器还提供以下选项。

### -libraries _path_

指定包含 `.meta.js` 和 `.kjsm` 文件的 Kotlin 库的路径，多个路径使用系统路径分隔符分隔。

### -main _{call|noCall}_

指定执行时是否调用 `main` 函数。

### -meta-info

生成包含元数据的 `.meta.js` 和 `.kjsm` 文件。创建 JS 库时请使用此选项。

### -module-kind {umd|commonjs|amd|plain}

指定编译器生成的 JS 模块类型：

- `umd`：[通用模块定义](https://github.com/umdjs/umd)模块
- `commonjs`：[CommonJS](http://www.commonjs.org/) 模块
- `amd`：[异步模块定义](https://en.wikipedia.org/wiki/Asynchronous_module_definition)模块
- `plain`：普通 JS 模块

有关各种 JS 模块及其区别的详情，请参阅[这篇文章](https://www.davidbcalhoun.com/2014/what-is-amd-commonjs-and-umd/)。

### -no-stdlib (JS)

不自动将默认的 Kotlin/JS 标准库加入编译依赖项。

### -output _filepath_

设置编译结果的输出文件。取值必须是包含文件名的 `.js` 文件路径。

### -output-postfix _filepath_

将指定文件的内容追加到输出文件末尾。

### -output-prefix _filepath_

将指定文件的内容插入输出文件开头。

### -source-map

生成源码映射。

### -source-map-base-dirs _path_

使用指定路径作为基准目录，用于计算源码映射中的相对路径。

### -source-map-embed-sources _{always|never|inlining}_

将源文件嵌入源码映射。

### -source-map-names-policy _{simple-names|fully-qualified-names|no}_

将 Kotlin 代码中声明的变量名和函数名加入源码映射。

| 设置 | 说明 | 输出示例 |
|-------------------------|---------------------------------------------------------------|-----------------------------------|
| `simple-names` | 添加变量名和函数的简单名称（默认）。 | `main` |
| `fully-qualified-names` | 添加变量名和函数的全限定名。 | `com.example.kjs.playground.main` |
| `no` | 不添加变量名或函数名。 | 不适用 |

### -source-map-prefix

为源码映射中的路径添加指定前缀。

### -target {es5|es2015|es2020}

生成面向指定 ECMA 版本的 JS 文件。

### -Xenable-implementing-interfaces-from-typescript
<primary-label ref="experimental-general"/>

允许在 JavaScript 或 TypeScript 中[实现 Kotlin 接口](whatsnew2320.md#implementing-kotlin-interfaces-from-javascript-typescript)，前提是该接口通过 `@JsExport` 注解导出。

### -Xdts-use-unknown-instead-any
<primary-label ref="experimental-general"/>

在 `.d.ts` 声明文件中，为 `dynamic`、`Any` 和隐式导出的类型[生成 TypeScript 的 `unknown` 类型](whatsnew25.md#export-types-as-typescript-unknown)。

### -Xes-long-as-bigint

编译为现代 JavaScript（ES2020）时，允许使用 JavaScript 的 `BigInt` 类型表示 Kotlin 的 `Long` 值。仅当目标为 `es5` 或 `es2015` 时才需要显式启用此选项。`es2020` 目标默认启用此选项。

### -Xexport-kdoc
<primary-label ref="experimental-general"/>

允许将导出的 Kotlin 声明中的 [KDoc 注释复制](whatsnew25.md#export-of-kdoc-comments-to-typescript-declaration-files)到生成的 `.d.ts` 声明文件中。

### -Xinteger-division-check
<primary-label ref="experimental-general"/>

启用[整数除零运行时检查](whatsnew25.md#check-for-integer-division-by-zero)。除数为零时，运算会抛出 `ArithmeticException` 异常，避免无提示地返回 `0`。

该检查会为每次整数除法增加一次比较，因此会产生少量运行时开销。

### -Xsuspend-lambda-exporting
<primary-label ref="experimental-general"/>

允许将带有 `@JsExport` 注解的声明中的[挂起 lambda 表达式导出](js-to-kotlin-interop.md#export-suspending-lambdas)为 JavaScript 的 `async` 函数。

## Kotlin/Native 编译器选项 {id=kotlinnative-compiler-options}

Kotlin/Native 编译器将 Kotlin 源文件编译为[受支持平台](native-overview.md#target-platforms)的原生二进制文件。对应的命令行工具为 `kotlinc-native`。

除[通用选项](#common-options)外，Kotlin/Native 编译器还提供以下选项。

### -enable-assertions (-ea)

在生成的代码中启用运行时断言。

### -entry _name_ (-e _name_)

指定入口点的限定名。

### -g

生成调试信息。此选项会降低优化级别，不应与 [`-opt`](#opt) 选项同时使用。

### -generate-test-runner (-tr)

生成用于运行项目单元测试的应用。

### -generate-no-exit-test-runner (-trn)

生成用于运行单元测试的应用，且不显式退出进程。

### -include-binary _path_ (-ib _path_)

将外部二进制文件打包到生成的 klib 文件中。

### -library _path_ (-l _path_)

链接指定的库。有关如何在 Kotlin/Native 项目中使用库，请参阅 [Kotlin/Native 库](native-libraries.md)。

### -library-version _version_ (-lv _version_)

设置库版本。

### -linker-option

在构建二进制文件时向链接器传递一个参数。例如，可以用此选项链接某个原生库。

### -linker-options _args_

在构建二进制文件时向链接器传递多个参数。参数之间用空白字符分隔。

### -list-targets

列出可用的硬件目标。

### -manifest _path_

提供清单补充文件。

### -module-name _name_ (Native)

指定编译模块的名称。也可以用此选项为导出到 Objective-C 的声明指定名称前缀。请参阅[如何为 Kotlin 框架指定自定义的 Objective-C 前缀或名称？](native-faq.md#how-do-i-specify-a-custom-objective-c-prefix-name-for-my-kotlin-framework)

### -native-library _path_ (-nl _path_)

包含原生位码库。

### -no-default-libs

禁止将用户代码与编译器随附的预编译[平台库](native-platform-libs.md)链接。

### -nomain

假定外部库会提供 `main` 入口点。

### -nopack

不将库打包为 klib 文件。

### -nostdlib

不链接标准库。

### -opt

启用编译优化，生成运行时性能更好的二进制文件。不建议与会降低优化级别的 [`-g`](#g) 选项同时使用。

### -output _name_ (-o _name_)

设置输出文件名。

### -produce _output_ (-p _output_)

指定输出文件类型：

- `program`
- `static`
- `dynamic`
- `framework`
- `library`
- `bitcode`

### -repo _path_ (-r _path_)

指定库的搜索路径。详情请参阅[库搜索顺序](native-libraries.md#library-search-sequence)。

### -target _target_

设置硬件目标。要查看可用目标列表，请使用 [`-list-targets`](#list-targets) 选项。

### -Xccall-mode
<primary-label ref="experimental-general"/>

为通过 cinterop 导入的 C 或 Objective-C 库启用[新的互操作模式](whatsnew2320.md#new-interoperability-mode-for-c-or-objective-c-libraries)。

### -Xoverride-konan-properties=min.version.*
<primary-label ref="experimental-general"/>

为 Apple 目标平台设置低于 Kotlin 默认值的最低支持版本。例如：

```bash
kotlinc -Xoverride-konan-properties=minVersion.ios=14.0
kotlinc -Xoverride-konan-properties=minVersion.macos=11.0
kotlinc -Xoverride-konan-properties=minVersion.tvos=14.0
kotlinc -Xoverride-konan-properties=minVersion.watchos=7.0
```
