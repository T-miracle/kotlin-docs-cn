[//]: # (title: 模块配置)

<web-summary>比较使用单个 Kotlin Multiplatform 共享模块和多个功能模块的方案，了解如何通过聚合模块支持 iOS。</web-summary>

本页介绍如何将共享代码组织为 Kotlin Multiplatform 模块。你可以将所有代码放在一个模块中，也可以将其分散到多个共享模块中。

## 单个共享模块 {id=single-shared-module}

最简单的模块配置是在项目中只使用一个 Kotlin Multiplatform 共享模块：

![单个共享模块](single-shared-module.svg){width=700}

Android 应用可以像依赖常规 Kotlin 模块一样依赖 Kotlin Multiplatform 共享模块。由于 iOS 无法直接使用 Kotlin，iOS 应用必须依赖由 Kotlin Multiplatform 模块生成的 iOS 框架。要了解如何将该框架接入 iOS 应用，请参阅 [](multiplatform-ios-integration-overview.md)。

<table>
  <tr>
     <th>优点</th>
     <th>缺点</th>
  </tr>
  <tr>
  <td>
    <list>
       <li>单模块设计简单，可以减轻认知负担。你无需考虑功能代码该放在哪里，或如何按逻辑拆分它们。</li>
       <li>非常适合作为起点。</li>
</list>
</td>
<td>
<list>
  <li>随着共享模块不断增大，编译时间也会变长。</li>
  <li>无法分离各项功能，也无法让应用只依赖它需要的功能。</li>
</list>
</td>
</tr>
</table>

## 多个共享模块 {id=several-shared-modules}

随着共享模块不断增大，建议按功能将其拆分为多个模块。这有助于避免单模块设计带来的扩展性问题。

Android 应用既可以直接依赖所有功能模块，也可以根据需要仅依赖其中一部分。

iOS 应用可以依赖由 Kotlin Multiplatform 模块生成的一个框架。使用多个模块时，需要额外添加一个依赖所有所用模块的模块，称为_聚合模块_。然后，还需要配置一个包含所有这些模块的框架，称为_聚合框架_。[下文将详细说明原因](#why-do-you-need-an-umbrella-framework)。

聚合框架包中包含项目的所有共享模块，将它导入 iOS 应用即可。

<table>
  <tr>
     <th>优点</th>
     <th>缺点</th>
  </tr>
  <tr>
  <td>
    <list>
       <li>共享代码可以按职责分离。</li>
       <li>扩展性更好。</li>
       </list>
</td>
<td>
<list>
  <li>配置更复杂，还需要配置聚合框架。</li>
 <li>模块间的依赖关系更难管理。</li>
</list>
</td>
</tr>
</table>

要配置聚合模块，请单独添加一个依赖所有功能模块的模块，并用它生成框架：

![聚合框架](umbrella-framework.svg){width=700}

为保持一致，Android 应用也可以依赖聚合模块，或者分别依赖各功能模块。聚合模块通常还包含实用工具函数和配置依赖注入的代码。

你可以只将部分模块导出到聚合框架中，这种方式常用于将框架构件作为远程依赖项的场景。主要目的是排除不必要的自动生成代码，减小最终构件的体积。

聚合框架方案有一个已知限制：iOS 应用会自动引入其中的所有功能模块，无法只选用一部分。如果多个 iOS 应用需要不同的功能模块组合，请为每个应用分别创建聚合模块。若希望改进此功能，欢迎在 [KT-42247](https://youtrack.jetbrains.com/issue/KT-42247) 和 [KT-42250](https://youtrack.jetbrains.com/issue/KT-42250) 中描述你的使用场景。

> 在 [](multiplatform-project-repository-configurations.md) 页面的示例中，如果看到 iOS 应用依赖某个聚合模块，实际含义是它依赖由该模块生成的聚合框架。
>
{style="tip"}

聚合模块不必与功能模块放在同一个仓库中。如果功能模块由不同团队开发并作为独立的库发布，可以将聚合模块放在 iOS 应用的仓库中。详情请参阅 [](multiplatform-ios-umbrella-module-placement.md)。

### 为什么需要聚合框架？ {id=why-do-you-need-an-umbrella-framework initial-collapse-state="collapsed" collapsible="true"}

尽管你可以在 iOS 应用中引入由不同 Kotlin Multiplatform 共享模块生成的多个框架，但我们不推荐这种做法。将 Kotlin Multiplatform 模块编译为框架时，生成的框架包含该模块的所有依赖项。如果两个或更多模块使用同一依赖项，并作为独立框架提供给 iOS，Kotlin/Native 编译器就会为各个框架分别生成该依赖项的副本。

这种重复会带来一系列问题。首先，iOS 应用的体积会无谓地增大。其次，同一个依赖项的不同副本之间，代码结构并不兼容。这使得在 iOS 应用中集成具有相同依赖项的两个模块时会出现问题。例如，不同模块通过同一依赖项传递的状态实际上彼此独立，可能导致意外行为和缺陷。具体限制请参阅 [TouchLab 文档](https://touchlab.co/multiple-kotlin-frameworks-in-application/)。

Kotlin 不会为多个框架生成共用的依赖项。为了减少重复，每个添加到应用中的 Kotlin 二进制文件都应尽可能小。如果把整个 Kotlin 运行时和所有依赖项的全部代码都包含进来，就会浪费空间。Kotlin 编译器可以针对特定构建裁剪二进制文件，只保留必需的部分，但无法知道其他构建需要什么，因此很难让不同构建共享依赖项。我们正在探索多种方案，尽可能减小这一问题的影响。

解决办法是使用聚合框架。它可以避免重复依赖项导致 iOS 应用体积膨胀，有助于优化最终构件，也能消除依赖项之间不兼容带来的麻烦。

## 另请参阅 {id=see-also}

* [项目配置概览](multiplatform-project-configuration.md)
* [了解仓库配置](multiplatform-project-repository-configurations.md)
* [了解代码共享工作流](multiplatform-project-code-sharing-workflow.md)
* [选择聚合模块的存放位置](multiplatform-ios-umbrella-module-placement.md)
