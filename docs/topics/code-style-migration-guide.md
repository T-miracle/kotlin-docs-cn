[//]: # (title: 迁移到 Kotlin 官方代码风格)

<no-index/>

> 从 Kotlin 1.4.0 起，IntelliJ IDEA 默认对所有项目启用官方代码格式。
> 
{style="note"}

## Kotlin 编码规范与 IntelliJ IDEA 格式化工具 {id=kotlin-coding-conventions-and-intellij-idea-formatter}

[Kotlin 编码规范](coding-conventions.md)涵盖编写地道 Kotlin 代码的多个方面，其中包括一系列旨在提高代码可读性的格式建议。

IntelliJ IDEA 内置的代码格式化工具过去采用的默认设置，与现在推荐的格式有所不同。

为了使 IntelliJ IDEA 的默认格式与 Kotlin 编码规范保持一致，我们实施了以下迁移计划：

* 从 Kotlin 1.3.0 起，先只对新项目默认启用官方代码格式，也可以手动切换回旧格式。
* 现有项目的维护者可以选择迁移到 Kotlin 编码规范。
* 现有项目的维护者也可以在项目中显式指定使用旧代码风格，这样日后默认设置的变更就不会影响该项目。
* 从 Kotlin 1.4.0 起，所有项目默认采用符合 Kotlin 编码规范的格式。

## Kotlin 编码规范与 IntelliJ IDEA 原有默认代码风格的区别 {id=differences-between-kotlin-coding-conventions-and-intellij-idea-default-code-style}

最明显的变化是续行缩进规则。对于跨行表达式，将后续行缩进两级，可以直观地表示上一行的表达式还没结束。这条规则简单通用，但某些 Kotlin 结构按这种方式排版会显得不自然。对于过去强制使用较长续行缩进的情况，Kotlin 编码规范建议只缩进一级。

<img src="code-formatting-diff.png" alt="代码格式化前后的差异" width="700"/>

在实际项目中，这项变化会影响相当多的代码，因此可以视为一次重大的代码风格更新。

## 迁移前需要讨论的问题 {id=migration-to-a-new-code-style-discussion}

新项目中没有按旧风格排版的代码，采用新风格很自然。因此，从 1.3.0 版开始，IntelliJ IDEA 的 Kotlin 插件为新项目默认启用[编码规范](coding-conventions.md)中建议的格式。

更改现有项目的格式要复杂得多，建议先和团队讨论可能遇到的问题。

主要问题是，使用版本控制系统（VCS）的 blame 或 annotate 功能追溯代码时，更容易定位到与逻辑无关的格式化提交。各种版本控制系统都有相应的处理办法，例如在 IntelliJ IDEA 中可以使用 [Annotate Previous Revision](https://www.jetbrains.com/help/idea/investigate-changes.html) 查看上一修订版的逐行注释。不过，团队仍需权衡采用新风格是否值得投入这些精力。将纯格式化改动与实质性修改分开提交，能让日后的追溯工作轻松很多。

大型团队迁移起来可能更困难。一次提交涉及多个子系统的大量文件，可能导致开发者各自的分支出现合并冲突。虽然单个冲突通常容易解决，但最好还是事先了解当前是否有改动范围较大的功能分支正在开发。

对于小型项目，一般建议一次性转换所有文件。

对于中大型项目，选择迁移方式可能更难。如果暂时不宜一次更新大量文件，可以逐个模块迁移，也可以只处理日常开发中改动的文件，逐步完成迁移。

## 迁移到新代码风格 {id=migration-to-a-new-code-style}

在 **Settings/Preferences** | **Editor** | **Code Style** | **Kotlin** 中，将方案切换为 **Project**，再选择 **Set from...** | **Kotlin style guide**，即可改用 Kotlin 编码规范规定的代码风格。

要让所有项目开发者共享这些设置，请将 `.idea/codeStyle` 目录提交到版本控制系统。

如果项目由外部构建系统配置，且团队决定不共享 `.idea/codeStyle` 目录，可以通过以下附加属性强制使用 Kotlin 编码规范。

### 在 Gradle 中配置 {id=in-gradle}

在项目根目录下的 `gradle.properties` 文件中添加 `kotlin.code.style=official`，并将该文件提交到版本控制系统。

### 在 Maven 中配置 {id=in-maven}

在项目根目录的 `pom.xml` 文件中，将 `kotlin.code.style` 属性设为 `official`。

```
<properties>
  <kotlin.code.style>official</kotlin.code.style>
</properties>
```

> 设置 **kotlin.code.style** 后，导入项目时可能会更改代码风格方案及其设置。
>
{style="warning"}

更新代码风格设置后，在项目视图中选中要处理的范围，执行 **Reformat Code**。

<img src="reformat-code.png" alt="重新格式化代码的选项" width="500"/>

如果打算逐步迁移，可以启用 **File is not formatted according to project settings** 检查。它会高亮显示需要重新格式化的位置。选中 **Apply only to modified files** 后，检查只会报告已修改文件中的格式问题。通常，这些文件本来就会在近期提交。

## 在项目中保留旧代码风格 {id=store-old-code-style-in-project}

你也可以随时将 IntelliJ IDEA 原有的代码风格显式设为项目采用的风格：

1. 在 **Settings/Preferences** | **Editor** | **Code Style** | **Kotlin** 中切换到 **Project** 方案。
2. 打开 **Load/Save** 选项卡，在 **Use defaults from** 中选择 **Kotlin obsolete IntelliJ IDEA codestyle**。

要让项目开发者共享这些改动，请将 `.idea/codeStyle` 目录提交到版本控制系统。
对于使用 Gradle 或 Maven 配置的项目，也可以将 `kotlin.code.style` 设为 `obsolete`。
