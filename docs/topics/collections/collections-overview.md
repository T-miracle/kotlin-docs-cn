[//]: # (title: 集合概览)

Kotlin 标准库提供了一整套处理集合的工具。集合把解决某个问题时经常需要一起处理的对象组织在一起。这些对象称为 _元素_ 或 _项_，通常属于同一类型或其子类型。

集合 API 使用泛型，因此内置类型和自定义类型可以共用同一套函数和接口。集合接口及相关函数位于 `kotlin.collections` 包中。

Kotlin 提供三种主要的集合类型。

* [列表（List）](collection-types.md#list)按顺序存储元素，支持按索引访问，允许元素重复。例如，可以用列表存储电话号码中的各位数字。
* [集（Set）](collection-types.md#set)中的元素互不重复。接口不保证迭代顺序，但某些实现会保留插入顺序或对元素排序。例如，可以用集存储一张彩票上选取的号码。
* [映射（Map）](collection-types.md#map)也称为 _字典_，由键值对组成。每个键都是唯一的，对应一个值。例如，可以用映射记录员工编号与职位的对应关系。

Kotlin 还提供了双端队列 [`ArrayDeque`](collection-types.md#arraydeque)，既可用作队列，也可用作栈。

> 数组不属于集合类型。有关如何在数组和集合之间做出选择，请参阅[何时使用数组](arrays.md#when-to-use-arrays)。
>
{style="note"}

要了解 `List`、`Set` 和 `Map`，可以阅读相应章节，或观看 Kotlin 开发者布道师 Sebastian Aigner 录制的视频。

<video src="https://www.youtube.com/v/F8jj7e-_jFA" title="Kotlin 集合概览"/>

## 只读集合与可变集合 {id="read-only-and-mutable-collections"}

每种主要的集合类型都有一个只读接口（如 `List`）和相应的可变接口（如 `MutableList`）。只读接口提供访问元素的操作，可变接口还提供添加、移除和更新元素的操作。

如果调用方无需修改集合，建议使用只读接口。这样既能在 API 中明确表达意图，也能防止调用方通过该接口意外修改集合。只读接口并不保证集合本身不可变。不可变集合一旦创建，就不能再增删或替换元素。如需不可变集合或持久化集合的实现，可以使用 [`kotlinx-collections-immutable`](https://kotlinlang.org/api/kotlinx.collections.immutable/) 库。

这些接口的层次结构如下图所示。

![集合接口的层次结构](collections-diagram.png){width="500"}

[`Collection<T>`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-collection/index.html) 是 `List` 和 `Set` 的共同父接口，提供获取集合大小等操作。`Collection` 继承自 `Iterable<T>` 接口，因此可以遍历其中的元素。`Map` 没有继承 `Collection`。

如果一个函数适用于多种集合类型，可以将参数类型声明为 `Collection`。如果需要某种集合类型特有的操作，请使用继承自 `Collection` 的接口，例如 [`List`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-list/index.html) 或 [`Set`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-set/index.html)。
