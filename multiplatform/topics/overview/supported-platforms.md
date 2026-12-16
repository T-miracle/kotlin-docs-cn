[//]: # (title: 各平台支持的稳定性级别)

使用 Kotlin Multiplatform，你可以为多种平台创建应用并在平台间共享代码，让用户在自己喜欢的设备上使用应用。对于同一平台，负责代码共享的 Kotlin Multiplatform 核心技术和 Compose Multiplatform 界面框架的支持可能处于不同的稳定性级别。

本页介绍各平台支持的稳定性级别，帮助你判断哪些平台符合项目需求。

## Kotlin 的通用稳定性级别 {id=general-kotlin-stability-levels}

以下简要介绍 Kotlin 的稳定性级别及其含义。

**实验性（Experimental）** 表示仅建议在练手项目中试用。

* 我们正在验证一个想法，希望有用户试用并提供反馈。如果效果不佳，我们随时可能放弃这个想法。

**Alpha** 表示使用时需自行承担风险，并做好应对迁移问题的准备。

* 我们打算将这个想法正式用于产品，但具体形式尚未确定。

**Beta** 表示可以使用，我们会尽力减少迁移问题。

* 功能已接近完成，此时用户的反馈尤为重要。
* 由于尚未完全定型，仍可能发生变化，其中一些变更可能就来自你的反馈。
* 为了顺利升级，请提前留意弃用警告。

我们将 _实验性_、_Alpha_ 和 _Beta_ 统称为**稳定前阶段**。

**稳定（Stable）** 表示即使在对稳定性要求最严格的场景中也可以使用。

* 功能已完成。我们会严格遵循[向后兼容性规则](https://kotlinfoundation.org/language-committee-guidelines/)继续改进。

### Kotlin Multiplatform 核心技术目前对各平台支持的稳定性级别 {id=current-platform-stability-levels-for-the-core-kotlin-multiplatform-technology}

下表列出了 Kotlin Multiplatform 核心技术目前对各平台支持的稳定性级别。

| 平台 | 稳定性级别 |
|--------------------------|-----------------|
| Android | 稳定 |
| iOS | 稳定 |
| 桌面端（JVM） | 稳定 |
| 服务器端（JVM） | 稳定 |
| 基于 Kotlin/Wasm 的 Web | Beta |
| 基于 Kotlin/JS 的 Web | 稳定 |
| watchOS                  | Beta            |
| tvOS                     | Beta            |

* Kotlin Multiplatform 还支持表中未列出的其他原生平台。要了解各平台的支持程度，请参见 [Kotlin/Native 目标支持](https://kotlinlang.org/docs/native-target-support.html)。
* 有关 Kotlin Multiplatform 等 Kotlin 组件稳定性级别的详细信息，请参见 [Kotlin 组件当前的稳定性](https://kotlinlang.org/docs/components-stability.html#current-stability-of-kotlin-components)。

## Compose Multiplatform 界面框架的稳定性级别 {id=compose-multiplatform-ui-framework-stability-levels}

以下简要介绍 Compose Multiplatform 界面框架对各平台支持的稳定性级别及其含义。

**实验性（Experimental）** 表示仍在开发中。

* 部分功能可能尚不可用，已有功能也可能存在性能问题或缺陷。
* 未来仍可能发生变化，破坏性变更可能较为频繁。

**Alpha** 表示使用时需自行承担风险，并做好应对迁移问题的准备。

* 我们已决定正式支持该平台，但具体形式尚未确定。

**Beta** 表示可以使用，我们会尽力减少迁移问题。

* 支持工作已接近完成，此时用户的反馈尤为重要。
* 由于尚未完全定型，仍可能发生变化，其中一些变更可能就来自你的反馈。

我们将**实验性**、**Alpha** 和 **Beta** 统称为**稳定前阶段**。

**稳定（Stable）** 表示即使在对稳定性要求最严格的场景中也可以使用。

* 框架提供全面的 API，让你能够编写美观、可用于生产环境的应用，无须担心框架本身的性能或其他问题。
* 只有在正式宣布弃用某个 API 两个版本后，才允许对它做出破坏性变更。

### Compose Multiplatform 界面框架目前对各平台支持的稳定性级别 {id=current-platform-stability-levels-for-compose-multiplatform-ui-framework}

| 平台 | 稳定性级别 |
|--------------------------|-----------------|
| Android | 稳定 |
| iOS | 稳定 |
| 桌面端（JVM） | 稳定 |
| 基于 Kotlin/Wasm 的 Web | Beta |

## 下一步 {id=what-s-next}

请参见[推荐的 IDE](recommended-ides.md)，了解针对不同的平台组合，哪种 IDE 更适合你的代码共享场景。
