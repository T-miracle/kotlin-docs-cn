[//]: # (title: Kotlin 组件的稳定性)

<web-summary>了解 Kotlin 中实验性、Alpha、Beta 和稳定版的含义，查看编译器、库和构建工具的稳定性级别。</web-summary>

Kotlin 语言和工具集由多个组件组成，包括面向 JVM、JS 和 Native 等目标的编译器、标准库及各种配套工具。许多组件已达到**稳定版**级别。它们遵循[平稳升级与保持语言现代化](kotlin-evolution-principles.md)两项原则，在保持向后兼容的前提下持续演进。

根据_反馈循环_原则，我们会尽早发布许多功能供社区试用。有些组件因此还未达到**稳定版**级别。它们的成熟度各不相同，我们根据演进速度和使用风险，将其标记为**实验性**、**Alpha** 或 **Beta**。

## 稳定性级别说明 {id=stability-levels-explained}

以下是对这些稳定性级别及其含义的简要说明：

**实验性（Experimental）** 表示“仅在试验项目中尝试”：
* 我们正在验证想法的可行性，希望用户试用并反馈。功能范围很小，随时可能改变或移除。我们不保证稳定性或兼容性。

**Alpha** 表示“正在验证此功能是否适合投入生产”：
* 我们计划将这个想法产品化，正在验证它对用户的价值和市场需求，以确定最终形态。
  功能尚不完整，预计会有破坏性变更。如果假设不成立，我们可能大幅修改或停用该功能。

**Beta** 表示“可以开始使用，我们会尽力减少迁移问题”：
* 功能已接近完成，这时用户反馈尤为重要。
* 仍有部分工作尚未完成，功能还可能调整，包括根据你的反馈进行调整。
* 为了顺利升级，请尽早留意弃用警告。

我们将_实验性_、_Alpha_ 和 _Beta_ 统称为**稳定前阶段**。

<a name="stable"/>

**稳定版（Stable）**表示“即使在对稳定性要求最严格的场景下也可以使用”：
* 功能已经完成，后续演进将遵循严格的[向后兼容规则](https://kotlinfoundation.org/language-committee-guidelines/)。

稳定性级别只反映组件的演进速度和用户升级时面临的风险。它无法预测组件何时会达到稳定版级别，也无法预测在此之前还会发生多少变化。

## Kotlin 组件的 GitHub 徽章 {id=github-badges-for-kotlin-components}

[Kotlin 的 GitHub 组织](https://github.com/Kotlin)托管了多个相关项目。其中一些由我们全职开发，另一些则是业余项目。

每个 Kotlin 项目都有两个 GitHub 徽章，描述其稳定性和支持状态：

* **稳定性**徽章反映项目的演进速度和用户采用它时面临的风险。其分级与 [Kotlin 语言特性及组件的稳定性级别](#stability-levels-explained)一致：
  * ![实验性](https://kotl.in/badges/experimental.svg){type="joined"} 表示**实验性**
  * ![Alpha 阶段](https://kotl.in/badges/alpha.svg){type="joined"} 表示 **Alpha**
  * ![Beta 阶段](https://kotl.in/badges/beta.svg){type="joined"} 表示 **Beta**
  * ![稳定版](https://kotl.in/badges/stable.svg){type="joined"} 表示**稳定版**

* **支持**徽章说明我们对项目维护和用户支持的承诺。所有 JetBrains 产品都采用统一的支持级别。详情请参阅 [JetBrains 开源文档](https://github.com/JetBrains#jetbrains-on-github)。

## 子组件的稳定性 {id=stability-of-subcomponents}

稳定的组件也可能包含实验性的子组件。例如：
* 稳定版编译器可能提供实验性功能。
* 稳定的 API 可能包含实验性的类或函数。
* 稳定版命令行工具可能提供实验性选项。

我们会明确记录哪些子组件尚未稳定，尽可能提醒用户，并在条件允许时要求用户显式选择加入，防止无意中使用尚未稳定的功能。

## 当前 Kotlin 组件的稳定性 {id=current-stability-of-kotlin-components}

> 默认情况下，所有新组件的状态为实验性。
{style="note"}

### Kotlin 编译器

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|---------------------------------------------------------------------|------------|--------------------------|--------------|
| Kotlin/JVM                                                    | 稳定版    | 1.0.0      |        |
| Kotlin/Native                                                 | 稳定版    | 1.9.0      |        |
| Kotlin/JS                                                     | 稳定版    | 1.3.0      |        |
| Kotlin/Wasm | 稳定版 | 2.5.0 | |
| [分析 API](https://kotlin.github.io/analysis-api/index_md.html) | 稳定版    |            |        |

### 核心编译器插件 {id=core-compiler-plugins}

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|--------------------------------------------------|--------------|--------------------------|--------------|
| [All-open](all-open-plugin.md)                   | 稳定版    | 1.3.0      |        |
| [No-arg](no-arg-plugin.md)                       | 稳定版    | 1.3.0      |        |
| [SAM-with-receiver](sam-with-receiver-plugin.md) | 稳定版    | 1.3.0      |        |
| [kapt](kapt.md)                                  | 稳定版    | 1.3.0      |        |
| [Lombok](lombok.md)                              | Alpha        | 2.3.20                   |              |
| [Power-assert](power-assert.md)                  | 实验性    | 2.0.0      |        |

### Kotlin 库 {id=kotlin-libraries}

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|-------------------------------|------------|--------------------------|--------------|
| kotlin-stdlib (JVM)   | 稳定     | 1.0.0    |        |
| kotlinx-coroutines    | 稳定     | 1.3.0    |        |
| kotlinx-serialization | 稳定     | 1.0.0    |        |
| kotlin-metadata-jvm   | 稳定     | 2.0.0    |        |
| kotlin-reflect (JVM)          | Beta       | 1.0.0                    |              |
| kotlinx-datetime              | Alpha      | 0.2.0                    |              |
| kotlinx-io                    | Alpha      | 0.2.0                    |              |
| kotlinx-collections-immutable | Alpha      | 0.3.5                    |              |

### Kotlin Multiplatform {id=kotlin-multiplatform}

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|---------------------------------|------------|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Kotlin Multiplatform | 稳定版 | 1.9.20 | |
| Kotlin Multiplatform IDE 插件 | 稳定版 | 0.9 | [版本号独立于语言版本](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-plugin-releases.html) |

### Kotlin/Native {id=kotlin-native}

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|----------------------------------------------|------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------|
| Kotlin/Native 运行时                    | 稳定版    | 1.9.20     |                        |
| Kotlin/Native 与 C 和 Objective-C 的互操作 | Beta | 1.3.0 | [导入 C 和 Objective-C 库的稳定性](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) |
| klib 二进制文件 | 稳定版 | 1.9.20 | 不包括下文列出的 cinterop klib 文件 |
| cinterop klib 二进制文件 | Beta | 1.3.0 | [导入 C 和 Objective-C 库的稳定性](native-lib-import-stability.md#stability-of-c-and-objective-c-library-import) |
| CocoaPods 集成                         | 稳定版    | 1.9.20     |                        |
| Swift 导出 | Beta | 2.5.0 | |

有关各个目标平台支持级别的更多信息，请参阅[](native-target-support.md)。

### 构建工具 {id=build-tools}

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|-----------------------------------------------------|------------|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [Kotlin Gradle 插件](gradle-configure-project.md) | 稳定版 | 1.1.1 | [Kotlin Multiplatform Gradle 插件](https://kotlinlang.org/docs/multiplatform/multiplatform-dsl-reference.html#id-and-version)从 Kotlin 1.9.20 起达到稳定版级别。 |
| [Kotlin Maven 插件](maven-configure-project.md) | 稳定版 | 1.0.0 | |

### 构建工具 API（BTA） {id=build-tools-api-bta}

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|---------------|------------|--------------------------|--------------|
| 面向 JVM 的 BTA | Beta | 2.4.20 | |
| 面向 JS 的 BTA | Alpha | 2.4.20 | |
| 面向 Wasm 的 BTA | Alpha | 2.4.20 | |

> 构建工具 API 目前尚不支持 Kotlin/Native。
>
{style="note"}

### 语言工具 {id=language-tools}

| **组件** | **状态** | **进入该状态的版本** | **备注** |
|-------------|--------|------------|--------------------------------|
| 脚本语法和语义     | Alpha  | 1.2.0      |                                |
| 脚本嵌入和扩展 API | Beta   | 1.5.0      |                                |
| IDE 对脚本的支持 | Beta | | 从 IntelliJ IDEA 2023.1 起可用 |
| 命令行脚本       | Alpha  | 1.2.0      |                                |

## 语言特性和设计提案 {id=language-features-and-design-proposals}

有关语言特性和新设计提案，请参阅 [](kotlin-language-features-and-proposals.md)。
