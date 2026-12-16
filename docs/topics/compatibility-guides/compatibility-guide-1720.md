[//]: # (title: Kotlin 1.7.20 兼容性指南)

_[保持语言的现代性](kotlin-evolution-principles.md)_ 和 _[轻松升级](kotlin-evolution-principles.md)_ 是 Kotlin 语言设计的两项基本原则。
前者要求移除阻碍语言演进的语法结构，
后者要求提前充分说明这些移除计划，让代码迁移尽可能顺利。

通常只有功能版本才会引入不兼容变更。不过，为了限制 Kotlin 1.7 的变更所引发的问题继续扩散，
本次增量版本不得不引入两项不兼容变更。

本文汇总了这两项变更，供从 Kotlin 1.7.0 或 1.7.10 迁移到 Kotlin 1.7.20 时参考。

## 基本术语 {id=basic-terms}

本文从以下几个方面讨论兼容性。

- _源码兼容性_。如果某项变更使原本能顺利编译（没有错误或警告）的代码无法再通过编译，
  就破坏了源码兼容性。
- _二进制兼容性_。如果两个二进制构件可以相互替换而不会导致加载或链接错误，
  就称它们具有二进制兼容性。
- _行为兼容性_。如果同一程序在某项变更前后表现出不同的行为，
  该变更就破坏了行为兼容性。

以上定义仅适用于纯 Kotlin 代码。
从其他语言（例如 Java）调用 Kotlin 代码时的兼容性问题
不在本文讨论范围内。

## 语言 {id=language}

<!--
### Title

> **Issue**: [KT-NNNNN](https://youtrack.jetbrains.com/issue/KT-NNNNN)
>
> **Component**: Core language
>
> **不兼容变更类型** 源码
>
> **Short summary**:
>
> **Deprecation cycle**:
>
> - 1.5.20: warning
> - 1.7.0: report an error
-->

### 撤销针对约束处理问题的修复 {id=rollback-attempt-to-fix-proper-constraints-processing}

> **问题** [KT-53813](https://youtrack.jetbrains.com/issue/KT-53813)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要**　Kotlin 1.7.0 实现
> [KT-52668](https://youtrack.jetbrains.com/issue/KT-52668) 中所述的变更后，类型推断的约束处理出现了问题。
> Kotlin 1.7.10 尝试修复这个问题，却引入了新问题，因此本版撤销了该修复。
>
> **弃用过程**
>
> - 1.7.20 恢复到 1.7.0 的行为。


### 限制部分构建器推断，以免多个 lambda 表达式干扰解析 {id=forbid-some-builder-inference-cases-to-avoid-problematic-interaction-with-multiple-lambdas-and-resolution}

> **问题** [KT-53797](https://youtrack.jetbrains.com/issue/KT-53797)
>
> **组件** 核心语言
>
> **不兼容变更类型** 源码
>
> **摘要**　Kotlin 1.7 引入了不受限的构建器推断。即使形参没有标注
> `@BuilderInference`，传给它的 lambda 表达式也能使用构建器推断。
> 不过，如果一次函数调用中出现多个这样的 lambda 表达式，就可能引发问题。
> 
> 从 Kotlin 1.7.20 开始，如果一次调用中有多个 lambda 表达式
> 对应的形参没有标注 `@BuilderInference`，且这些表达式都需要借助构建器推断
> 才能完成内部的类型推断，编译器就会报错。
>
> **弃用过程**
>
> - 1.7.20 对此类 lambda 表达式报错。
> 可使用 `-XXLanguage:+NoBuilderInferenceWithoutAnnotationRestriction` 临时恢复到 1.7.20 之前的行为。
