[//]: # (title: 构建多平台 Kotlin 库)

创建 Kotlin 库时，可以考虑构建并[发布支持 Kotlin Multiplatform 的版本](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-publish-lib-setup.html)。这样，面向多个平台的项目也能使用你的库，从而扩大库的用户群。

> 在 [klibs.io](https://klibs.io/) 上，你可以按使用场景和目标平台查找现有的 Kotlin Multiplatform 库。
>
{style="tip"}

以下建议有助于你高效地构建 Kotlin Multiplatform 库。

## 覆盖更多平台 {id=maximize-your-reach}

要让尽可能多的项目能将你的库用作依赖项，请尽量支持更多 Kotlin Multiplatform [目标平台](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-dsl-reference.html#targets)。

如果你的库只支持某个多平台项目所面向的部分平台，无论这个项目本身是库还是应用，都很难直接依赖你的库。项目可能只在部分平台上使用你的库，为其他平台单独实现解决方案，也可能直接改用一个支持全部目标平台的库。

为了简化构件生成流程，可以通过[交叉编译](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-publish-lib-setup.html#host-requirements)从任意主机发布 Kotlin Multiplatform 库。这样，即使没有 Apple 设备，也能为 Apple 目标平台生成 `.klib` 构件。

> 对于 Kotlin/Native，可以考虑采用[分级支持策略](native-target-support.md#for-library-authors)，尽可能覆盖所有目标平台。
>
{style="note"}

## 设计可在通用代码中使用的 API {id=design-apis-for-use-from-common-code}

设计库的 API 时，要让用户可以直接从 Kotlin 通用代码调用 API，避免要求用户为每个平台单独编写实现。

尽量提供合理的默认配置，同时提供平台专属的配置选项。默认值选择得当，用户就能在 Kotlin 通用代码中使用库的 API，无需为配置库而编写平台专属代码。

按以下优先顺序选择适用范围最广的源码集来放置 API。

* **`commonMain` 源码集**。库支持的所有平台都能使用这里的 API。尽量将库的大部分 API 放在这里。
* **中间源码集**。如果部分平台不支持某些 API，可以使用[中间源码集](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-discover-project.html#intermediate-source-sets)指定适用的平台。例如，为支持多线程的目标平台创建 `concurrent` 源码集，或为所有非 JVM 目标平台创建 `nonJvm` 源码集。
* **平台专属源码集**。平台专属 API 应放在 `androidMain` 等对应的源码集中。

> 有关 Kotlin Multiplatform 项目源码集的详细信息，请参阅[分层项目结构](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-hierarchy.html)。
>
{style="tip"}

## 确保各平台行为一致 {id=ensure-consistent-behavior-across-platforms}

多平台库的 API 应在所有受支持的平台上接受相同范围的有效输入，执行相同操作并返回相同结果。对于无效输入，库也应采用统一的处理方式，在各平台上一致地报告错误或抛出异常。

平台间的行为差异会增加库的使用难度，迫使用户在通用代码中添加条件判断来处理这些差异。

使用 [`expect` 和 `actual` 声明](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-expect-actual.html)，可以在通用代码中声明函数，再为各平台提供能充分访问该平台原生 API 的实现。这些实现也必须保持行为一致，通用代码才能可靠地使用它们。

只要 API 在各平台上的行为一致，你就只需在 `commonMain` 源码集中为它编写一份文档。

> 如果平台差异无法避免，请尽量缩小差异。例如，某个平台可能支持更广泛的输入，你也许希望保留这一能力。遇到这种情况，请在文档中明确说明具体差异。
>
{style="note"}

## 在所有平台上测试 {id=test-on-all-platforms}

你可以在通用代码中编写能在所有平台上运行的[多平台测试](https://www.jetbrains.com/help/kotlin-multiplatform-dev/multiplatform-run-tests.html)。定期在各个受支持的平台上运行这套通用测试，有助于确保库的行为正确且一致。

在发布库的所有平台上定期测试 Kotlin/Native 目标可能有一定难度。为了让更多平台能使用这个库，可以考虑为所有能支持的目标平台发布构件，并在测试兼容性时采用[分级测试策略](native-target-support.md#for-library-authors)。

使用 [`kotlin-test`](https://kotlinlang.org/api/latest/kotlin.test/) 库在通用代码中编写测试，再通过各平台的测试运行器执行。

## 考虑使用其他语言的用户 {id=consider-non-kotlin-users}

Kotlin Multiplatform 支持与各目标平台的原生 API 和语言互操作。创建多平台库时，要考虑用户是否需要从 Kotlin 以外的语言访问库中的类型和声明。

例如，如果库中的某些类型会通过互操作机制暴露给 Swift 代码，设计时就要让 Swift 用户能方便地访问它们。通过 [Kotlin-Swift interopedia](https://github.com/kotlin-hands-on/kotlin-swift-interopedia)，你可以了解在 Swift 中调用 Kotlin API 时，这些 API 会呈现为什么形式。

## 推广你的库 {id=promote-your-library}

你可以在 [klibs.io](https://klibs.io/) 上展示你的库。开发者通过这个搜索平台查找和评估 Kotlin Multiplatform 库。

[klibs.io](https://klibs.io/) 会自动收录符合条件的库。要了解你的库是否符合收录条件，请查看[常见问题](https://klibs.io/faq)。
