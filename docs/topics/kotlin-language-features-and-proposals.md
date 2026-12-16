[//]: # (title: Kotlin 语言特性与提案)

<web-summary>了解 Kotlin 语言特性的生命周期，查看 Kotlin 语言特性和设计提案的完整列表。</web-summary>

JetBrains 遵循务实的设计理念，根据 [Kotlin 语言演进原则](kotlin-evolution-principles.md)逐步改进 Kotlin。

> 本页列出自 Kotlin 1.7.0 起的语言特性提案。
>
> 关于各项语言特性所处阶段的说明，请参阅 [Kotlin 演进原则](kotlin-evolution-principles.md#pre-stable-features)。

{style="note"}

<tabs>
<tab id="all-proposals" title="全部">

<!-- <include element-id="all-proposals" from="all-proposals.topic"/> -->

<snippet id="source">
<table style="header-column">

<!-- the first td element should have the width="200" attribute -->

<!-- EXPLORATION AND DESIGN BLOCK -->

<tr filter="exploration-and-design">
<td width="200">

**探索与设计**

</td>
<td>

**支持不可变性**

* KEEP 说明：[不可变性](https://github.com/Kotlin/KEEP/blob/master/notes/value-classes.md#immutability-and-value-classes)
* YouTrack 工单：[KT-77734](https://youtrack.jetbrains.com/issue/KT-77734)

</td>
</tr>

<!-- END OF EXPLORATION AND DESIGN BLOCK -->

<!-- KEEP DISCUSSION BLOCK -->

<tr filter="keep">
<td width="200">

**KEEP 讨论**

</td>
<td>

**将 `CoroutineContext` 用作上下文参数**

* KEEP 提案：[CoroutineContext-context-parameter.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0443-suspend-CoroutineContext-context-parameter.md)
* YouTrack 工单：[KT-15555](https://youtrack.jetbrains.com/issue/KT-15555)

</td>
</tr>

<tr filter="keep">
<td>

**KEEP 讨论**

</td>
<td>

**丰富的错误信息（Rich Errors）：动机与设计依据**

* KEEP 提案：[rich-errors-motivation.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0441-rich-errors-motivation.md)
* YouTrack 工单：[KT-68296](https://youtrack.jetbrains.com/issue/KT-68296)

</td>
</tr>

<tr filter="keep">
<td>

**KEEP 讨论**

</td>
<td>

**简化 KDoc 中歧义链接的处理**

* KEEP 提案：[streamline-KDoc-ambiguity-references.md](https://github.com/Kotlin/KEEP/blob/kdoc/Streamline-KDoc-ambiguity-references/proposals/kdoc/streamline-KDoc-ambiguity-references.md)
* GitHub 议题：[dokka/#3451](https://github.com/Kotlin/dokka/issues/3451), [dokka/#3179](https://github.com/Kotlin/dokka/issues/3179), [dokka/#3334](https://github.com/Kotlin/dokka/issues/3334)

</td>
</tr>

<tr filter="keep">
<td>

**KEEP 讨论**

</td>
<td>

**解析 KDoc 中指向扩展的链接**

* KEEP 提案：[links-to-extensions.md](https://github.com/Kotlin/KEEP/blob/kdoc/extension-links/proposals/kdoc/links-to-extensions.md)
* GitHub 议题：[dokka/#3555](https://github.com/Kotlin/dokka/issues/3555)

</td>
</tr>

<!-- END OF KEEP DISCUSSION BLOCK -->

<!-- IN PREVIEW BLOCK -->

<tr filter="in-preview">
<td width="200">

**预览中**

</td>
<td>

**Kotlin 伴生块与扩展（静态成员）**

* KEEP 提案：[companion-blocks.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0449-companions-block-extension.md)
* YouTrack 工单：[KT-11968](https://youtrack.jetbrains.com/issue/KT-11968)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.5.0

</td>
</tr>

<tr filter="in-preview">
<td>

**预览中**

</td>
<td>

**完整的值类支持**

* KEEP 提案：[better-immutability-value-classes-MFVC.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0454-better-immutability-value-classes-MFVC.md)
* YouTrack 工单：[KT-77734](https://youtrack.jetbrains.com/issue/KT-77734)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.5.0

</td>
</tr>

<tr filter="in-preview">
<td>

**预览中**

</td>
<td>

**对结构类进行严格相等性检查**

* KEEP 提案：[equals.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0456-equals.md)
* YouTrack 工单：[KT-83683](https://youtrack.jetbrains.com/issue/KT-83683)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.5.0

</td>
</tr>

<tr filter="in-preview">
<td>

**预览中**

</td>
<td>

**集合字面量**

* KEEP 提案：[collection-literals.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0416-collection-literals.md)
* YouTrack 工单：[KT-43871](https://youtrack.jetbrains.com/issue/KT-43871)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.4.0

</td>
</tr>

<tr filter="in-preview">
<td>

**预览中**

</td>
<td>

**上下文相关的解析**

* KEEP 提案：[context-sensitive-resolution.md](https://github.com/Kotlin/KEEP/blob/improved-resolution-expected-type/proposals/context-sensitive-resolution.md)
* YouTrack 工单：[KT-16768](https://youtrack.jetbrains.com/issue/KT-16768)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.2.0

</td>
</tr>

<tr filter="in-preview">
<td>

**预览中**

</td>
<td>

**在 JVM 上公开装箱后的内联值类**

* KEEP 提案：[jvm-expose-boxed.md](https://github.com/Kotlin/KEEP/blob/jvm-expose-boxed/proposals/jvm-expose-boxed.md)
* YouTrack 工单：[KT-28135](https://youtrack.jetbrains.com/issue/KT-28135)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.2.0

</td>
</tr>

<tr filter="in-preview">
<td>

**预览中**

</td>
<td>

**多平台通用的原子类型和原子数组**

* KEEP 提案：[通用原子类型](https://github.com/Kotlin/KEEP/blob/main/proposals/stdlib/KEEP-0398-common-atomics.md)
* YouTrack 工单：[KT-62423](https://youtrack.jetbrains.com/issue/KT-62423)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.2.0

</td>
</tr>

<tr filter="in-preview">
<td>

**预览中**

</td>
<td>

**在 Kotlin Multiplatform 中用 Java 直接实现 Kotlin 的预期声明**

* KEEP 提案：[kmp-kotlin-to-java-direct-actualization.md](https://github.com/Kotlin/KEEP/blob/kotlin-to-java-direct-actualization/proposals/kmp-kotlin-to-java-direct-actualization.md)
* YouTrack 工单：[KT-67202](https://youtrack.jetbrains.com/issue/KT-67202)
* 稳定性级别：[实验性](components-stability.md#stability-levels-explained)
* 首次提供版本：2.1.0

</td>
</tr>

<!-- END OF IN PREVIEW BLOCK -->

<!-- STABLE BLOCK -->

<tr filter="stable">
<td width="200">

**稳定**

</td>
<td>

**按名称解构**

* KEEP 提案：[name-based-destructuring.md](https://github.com/Kotlin/KEEP/blob/name-based-destructuring/proposals/name-based-destructuring.md)
* YouTrack 工单：[KT-19627](https://youtrack.jetbrains.com/issue/KT-19627)
* 首次提供版本：2.3.20，进入稳定阶段的版本：2.5.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**未使用返回值检查器**

* KEEP 提案：[unused-return-value-checker.md](https://github.com/Kotlin/KEEP/blob/underscore-for-unused-local/proposals/unused-return-value-checker.md)
* YouTrack 工单：[KT-12719](https://youtrack.jetbrains.com/issue/KT-12719)
* 首次提供版本：2.3.0，进入稳定阶段的版本：2.5.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**改进编译期常量**

* KEEP 提案：[improve-compile-time-constants.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0444-improve-compile-time-constants.md)
* YouTrack 工单：[KT-22505](https://youtrack.jetbrains.com/issue/KT-22505)
* 首次提供版本：2.4.0，进入稳定阶段的版本：2.5.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**版本重载**

* KEEP 提案：[version-overloading.md](https://github.com/Kotlin/KEEP/blob/version-overloading-proposal/proposals/version-overloading.md)
* YouTrack 工单：[KT-86090](https://youtrack.jetbrains.com/issue/KT-86090)
* 首次提供版本：2.4.0，进入稳定阶段的版本：2.5.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**上下文参数：支持依赖上下文的声明**

* KEEP 提案：[context-parameters.md](https://github.com/Kotlin/KEEP/blob/context-parameters/proposals/context-parameters.md)
* YouTrack 工单：[KT-10468](https://youtrack.jetbrains.com/issue/KT-10468)
* 首次提供版本：2.2.0，进入稳定阶段的版本：2.4.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**改进属性的注解使用处目标**

* KEEP 提案：[改进属性的注解使用处目标](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0402-annotation-target-in-properties.md)
* YouTrack 工单：[KT-73255](https://youtrack.jetbrains.com/issue/KT-73255)
* 首次提供版本：2.2.0，进入稳定阶段的版本：2.4.0

</td>
</tr>

<tr filter="stable">
<td width="200">

**稳定**

</td>
<td>

**显式幕后字段**

* KEEP 提案：[explicit-backing-fields.md](https://github.com/Kotlin/KEEP/blob/explicit-backing-fields/proposals/explicit-backing-fields.md)
* YouTrack 工单：[KT-14663](https://youtrack.jetbrains.com/issue/KT-14663)
* 首次提供版本：2.3.0，进入稳定阶段的版本：2.4.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**Uuid**

* KEEP 提案：[uuid.md](https://github.com/Kotlin/KEEP/blob/uuid/proposals/stdlib/uuid.md)
* YouTrack 工单：[KT-31880](https://youtrack.jetbrains.com/issue/KT-31880)
* 首次提供版本：2.0.20，进入稳定阶段的版本：2.4.0

</td>
</tr>

<tr filter="stable">
<td width="200">

**稳定**

</td>
<td>

**基于数据流的穷尽性检查**

* KEEP 提案：[dfa-exhaustiveness.md](https://github.com/Kotlin/KEEP/blob/main/proposals/KEEP-0442-dfa-exhaustiveness.md)
* YouTrack 工单：[KT-8781](https://youtrack.jetbrains.com/issue/KT-8781)
* 首次提供版本：2.2.20，进入稳定阶段的版本：2.3.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**嵌套类型别名（不捕获外层类型形参）**

* KEEP 提案：[嵌套类型别名（不捕获外层类型形参）](https://github.com/Kotlin/KEEP/blob/master/proposals/nested-typealias.md)
* YouTrack 工单：[KT-45285](https://youtrack.jetbrains.com/issue/KT-45285)
* 首次提供版本：2.2.0，进入稳定阶段的版本：2.3.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**kotlin.time.Instant**

* KEEP 提案：[Instant and Clock](https://github.com/Kotlin/KEEP/blob/master/proposals/stdlib/instant.md)
* YouTrack 工单：[KT-80778](https://youtrack.jetbrains.com/issue/KT-80778)
* 首次提供版本：2.1.0，进入稳定阶段的版本：2.3.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**带主体的 when 表达式中的守卫条件**

* KEEP 提案：[guards.md](https://github.com/Kotlin/KEEP/blob/guards/proposals/guards.md)
* YouTrack 工单：[KT-13626](https://youtrack.jetbrains.com/issue/KT-13626)
* 首次提供版本：2.2.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**多美元符号插值：改进字符串字面量中 `$` 的处理**

* KEEP 提案：[dollar-escape.md](https://github.com/Kotlin/KEEP/blob/master/proposals/dollar-escape.md)
* YouTrack 工单：[KT-2425](https://youtrack.jetbrains.com/issue/KT-2425)
* 首次提供版本：2.2.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**非局部 `break` 和 `continue`**

* KEEP 提案：[break-continue-in-inline-lambdas.md](https://github.com/Kotlin/KEEP/blob/master/proposals/break-continue-in-inline-lambdas.md)
* YouTrack 工单：[KT-1436](https://youtrack.jetbrains.com/issue/KT-1436)
* 首次提供版本：2.2.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**`@SubclassOptInRequired` 进入稳定阶段**

* KEEP 提案：[subclass-opt-in-required.md](https://github.com/Kotlin/KEEP/blob/master/proposals/subclass-opt-in-required.md)
* YouTrack 工单：[KT-54617](https://youtrack.jetbrains.com/issue/KT-54617)
* 首次提供版本：2.1.0

</td>
</tr>

<tr filter="stable">
<td width="200">

**稳定**

</td>
<td>

**`Enum.entries`：性能更好的 `Enum.values()` 替代方案**

* KEEP 提案：[enum-entries.md](https://github.com/Kotlin/KEEP/blob/master/proposals/enum-entries.md)
* YouTrack 工单：[KT-48872](https://youtrack.jetbrains.com/issue/KT-48872)
* 首次提供版本：2.0.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**数据对象**

* KEEP 提案：[data-objects.md](https://github.com/Kotlin/KEEP/blob/master/proposals/data-objects.md)
* YouTrack 工单：[KT-4107](https://youtrack.jetbrains.com/issue/KT-4107)
* 首次提供版本：1.9.0

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**左闭右开区间运算符 `..<`**

* KEEP 提案：[open-ended-ranges.md](https://github.com/kotlin/KEEP/blob/open-ended-ranges/proposals/open-ended-ranges.md)
* YouTrack 工单：[KT-15613](https://youtrack.jetbrains.com/issue/KT-15613)
* 首次提供版本：1.7.20

</td>
</tr>

<tr filter="stable">
<td>

**稳定**

</td>
<td>

**绝对非空类型**

* KEEP 提案：[definitely-non-nullable-types.md](https://github.com/Kotlin/KEEP/blob/master/proposals/definitely-non-nullable-types.md)
* YouTrack 工单：[KT-26245](https://youtrack.jetbrains.com/issue/KT-26245)
* 首次提供版本：1.7.0

</td>
</tr>

<!-- END OF STABLE BLOCK -->

<!-- REVOKED BLOCK -->

<tr filter="revoked">
<td width="200">

**已撤回**

</td>
<td>

**上下文接收者**

* KEEP 提案：[context-receivers.md](https://github.com/Kotlin/KEEP/blob/master/proposals/context-receivers.md)
* YouTrack 工单：[KT-10468](https://youtrack.jetbrains.com/issue/KT-10468)
* 替代提案：[context-parameters.md](https://github.com/Kotlin/KEEP/blob/context-parameters/proposals/context-parameters.md)

</td>
</tr>

<tr filter="revoked">
<td>

**已撤回**

</td>
<td>

**Java 合成属性引用**

* KEEP 提案：[references-to-java-synthetic-properties.md](https://github.com/Kotlin/KEEP/blob/master/proposals/references-to-java-synthetic-properties.md)
* YouTrack 工单：[KT-8575](https://youtrack.jetbrains.com/issue/KT-8575)

</td>
</tr>

</table>
</snippet>

<!-- END OF REVOKED BLOCK -->

</tab>

<tab id="exploration-and-design" title="探索与设计">

<include element-id="source" use-filter="empty,exploration-and-design" from="kotlin-language-features-and-proposals.md"/>

</tab>

<tab id="keep-preparation" title="KEEP 讨论">

<include element-id="source" use-filter="empty,keep" from="kotlin-language-features-and-proposals.md"/>

</tab>

<tab id="in-preview" title="预览中">

<include element-id="source" use-filter="empty,in-preview" from="kotlin-language-features-and-proposals.md"/>

</tab>

<tab id="stable" title="稳定">

<include element-id="source" use-filter="empty,stable" from="kotlin-language-features-and-proposals.md"/>

</tab>

<tab id="revoked" title="已撤回">

<include element-id="source" use-filter="empty,revoked" from="kotlin-language-features-and-proposals.md"/>

</tab>
</tabs>
