[//]: # (title: 运行代码片段)

通常，你会在 IDE、文本编辑器或其他工具中以项目为单位编写 Kotlin 代码。如果只是想快速了解某个函数的行为，或查看某个表达式的值，就无需新建并构建项目。以下三种方式都能直接运行 Kotlin 代码：

* 在 IDE 中使用[临时文件](#ide-scratches-and-worksheets)。
* 在浏览器中使用 [Kotlin Playground](#browser-kotlin-playground)。
* 在命令行中使用 [ki shell](#command-line-ki-shell)。

## IDE：临时文件 {id="ide-scratches-and-worksheets"}

IntelliJ IDEA 和 Android Studio 都支持 Kotlin [临时文件](https://www.jetbrains.com/help/idea/kotlin-repl.html#efb8fb32)。

使用_临时文件_（scratch file，简称 scratch），你可以在项目所在的 IDE 窗口中编写代码草稿并随时运行。临时文件不绑定特定项目，因此在同一操作系统的任意 IntelliJ IDEA 窗口中都能访问和运行这些文件。

要创建 Kotlin 临时文件，请依次点击 **File** | **New** | **Scratch File**，然后选择 **Kotlin** 类型。

临时文件支持语法高亮、自动补全等 IntelliJ IDEA 代码编辑功能。无需声明 `main()` 函数，你编写的所有代码都会像放在 `main()` 函数体内一样执行。

在临时文件中写好代码后，点击 **Run**。执行结果会显示在相应代码行的右侧。

![运行临时文件](scratch-run.png){width=700}

### 交互模式 {id=interactive-mode}

IDE 可以自动运行临时文件中的代码。要在停止输入后立即看到执行结果，请开启 **Interactive mode**。

![临时文件的交互模式](scratch-interactive.png){width=700}

### 使用模块 {id=use-modules}

可以在临时文件中使用 Kotlin 项目里的类和函数。

像平常一样，先用 `import` 语句将项目中的类或函数导入临时文件，然后编写代码，在 **Use classpath of module** 列表中选中对应模块并运行。

临时文件使用关联模块编译后的版本。因此，修改模块源码后，需要重新构建模块才能让改动在临时文件中生效。要在每次运行临时文件前自动重新构建模块，请选中 **Make module before Run**。

![为临时文件选择模块](scratch-select-module.png){width=700}

## 浏览器：Kotlin Playground {id=browser-kotlin-playground}

[Kotlin Playground](https://play.kotlinlang.org/) 是一款在线应用，可用于在浏览器中编写、运行和分享 Kotlin 代码。

### 编写和编辑代码 {id=write-and-edit-code}

在 Playground 的编辑区中，你可以像在源文件中一样编写代码：
* 按任意顺序添加类、函数和其他顶层声明。
* 将需要执行的代码写在 `main()` 函数体中。

和普通 Kotlin 项目一样，Playground 中的 `main()` 函数可以带有 `args` 参数，也可以不带参数。要在执行时传入程序实参，请在 **Program arguments** 字段中填写。

![Playground 的代码补全功能](playground-completion.png){width=700}

输入时，Playground 会高亮显示代码并提供补全选项。它还会自动导入标准库和 [`kotlinx.coroutines`](coroutines-overview.md) 中的声明。

### 选择执行环境 {id=choose-execution-environment}

Playground 允许你自定义执行环境：
* 可选择多个 Kotlin 版本，包括可用的[预览版本](eap.md)。
* 可选择不同的执行后端，包括 JVM、JS（旧版编译器、[IR 编译器](js-ir-compiler.md)或 Canvas）和 JUnit。

![Playground 环境设置](playground-env-setup.png){width=700}

如果选择 JS 后端，还可以查看生成的 JS 代码。

![Playground 生成的 JS 代码](playground-generated-js.png){width=700}

### 在线分享代码 {id=share-code-online}

要通过 Playground 分享代码，请点击 **Copy link**，然后将链接发给对方。

你还可以将 Playground 中的代码片段嵌入其他网站，甚至允许读者直接运行。点击 **Share code**，即可将示例嵌入任意网页或 [Medium](https://medium.com/) 文章。

![通过 Playground 分享代码](playground-share.png){width=700}

## 命令行：ki shell {id=command-line-ki-shell}

[ki shell](https://github.com/Kotlin/kotlin-interactive-shell)（Kotlin Interactive Shell，Kotlin 交互式 Shell）是一款在终端中运行 Kotlin 代码的命令行工具，支持 Linux、macOS 和 Windows。

除了基本的代码求值功能，ki shell 还提供以下高级功能：
* 代码补全
* 类型检查
* 外部依赖
* 代码片段粘贴模式
* 脚本支持

详情请参阅 [ki shell 的 GitHub 仓库](https://github.com/Kotlin/kotlin-interactive-shell)。

### 安装和运行 ki shell {id=install-and-run-ki-shell}

从 [GitHub](https://github.com/Kotlin/kotlin-interactive-shell) 下载最新版 ki shell，解压到你选择的目录即可完成安装。

在 macOS 上，也可以运行以下命令，通过 Homebrew 安装 ki shell：

```shell
brew install ki
```

在 Linux 和 macOS 上，运行 `bin/ki.sh` 启动 ki shell（通过 Homebrew 安装时只需运行 `ki`）。在 Windows 上，请运行 `bin\ki.bat`。

启动后即可在终端中编写 Kotlin 代码。输入 `:help`（或 `:h`）可查看所有可用命令。

### 代码补全与高亮 {id=code-completion-and-highlighting}

按 **Tab** 键，ki shell 会显示代码补全选项。输入时还会自动高亮显示语法。输入 `:syntax off` 可关闭语法高亮。

![ki shell 的高亮与补全功能](ki-shell-highlight-completion.png){width=700}

按 **Enter** 键后，ki shell 会对输入的代码行求值并打印结果。表达式的值以变量的形式显示，变量名自动生成，形如 `res*`。你可以在后续代码中使用这些变量。如果输入的语法结构不完整（例如 `if` 只有条件而缺少分支主体），ki shell 会显示三个点，等待你继续输入。

![ki shell 的执行结果](ki-shell-results.png){width=700}

### 查看表达式的类型 {id=check-an-expression-s-type}

遇到复杂表达式或不熟悉的 API 时，可以用 ki shell 的 `:type`（或 `:t`）命令查看表达式的类型：

![在 ki shell 中查看类型](ki-shell-type.png){width=700}

### 加载代码 {id=load-code}

如果所需代码保存在其他地方，可以通过以下两种方式将它加载到 ki shell 中：
* 使用 `:load`（或 `:l`）命令加载源文件。
* 使用 `:paste`（或 `:p`）命令进入粘贴模式，再复制并粘贴代码片段。

![在 ki shell 中加载文件](ki-shell-load.png){width=700}

`ls` 命令列出可用的符号（变量和函数）。

### 添加外部依赖 {id=add-external-dependencies}

除标准库外，ki shell 还支持外部依赖，因此你无需创建完整的项目就可以试用第三方库。

要在 ki shell 中添加第三方库，请使用 `:dependsOn` 命令。ki shell 默认使用 Maven Central，也可以通过 `:repository` 命令连接其他仓库：

![ki shell 中的外部依赖](ki-shell-dependency.png){width=700}
