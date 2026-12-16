[//]: # (title: 在 Spring Boot 项目中处理集合)

<tldr>
    <p>本节是<strong>Spring Boot 和 Kotlin 入门</strong>教程的一部分。继续之前，请确保已完成前面的步骤。</p><br/>
    <p><a href="jvm-create-project-with-spring-boot.md">使用 Kotlin 创建 Spring Boot 项目</a><br/><a href="jvm-spring-boot-add-data-class.md">为 Spring Boot 项目添加数据类</a><br/><strong>为 Spring Boot 项目添加数据库支持</strong><br/></p>
</tldr>

本节介绍如何在 Kotlin 中对集合执行各种操作。虽然筛选、排序等操作通常可以用 SQL 完成，但在实际应用中，我们也经常需要直接操作集合来处理数据。

下面以示例应用中已有的数据对象为例，介绍一些实用的集合处理技巧。每个示例都先调用 `service.findMessages()` 函数，获取数据库中存储的全部消息，然后对消息列表进行筛选、排序、分组或转换。

## 获取元素 {id=retrieving-elements}

Kotlin 集合提供了一组用于获取单个元素的函数。可以按位置获取元素，也可以按条件查找匹配的元素。

例如，使用 `first()` 和 `last()` 函数可以分别获取集合中的第一个和最后一个元素：

```kotlin
@GetMapping("/firstAndLast")
fun firstAndLast(): List<Message> {
    val messages = service.findMessages()
    return listOf(messages.first(), messages.last())
}
```

上例取出集合中的首尾元素，用它们创建一个包含两个元素的新列表。随后，这个列表会被序列化为 JSON 文档。

要获取指定位置的元素，可以使用 [`elementAt()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/element-at.html) 函数。

`first()` 和 `last()` 函数还可以根据给定的谓词在集合中查找元素。例如，要找出列表中第一个消息文本长度大于 10 的 `Message` 实例，可以这样写：

```kotlin
@GetMapping("/firstMessageLongerThan10")
fun firstMessageLongerThan10(): Message {
    val messages = service.findMessages()
    return messages.first { it.text.length > 10 }
}
```

消息列表中可能没有文本长度超过指定限制的消息。这时，上面的代码会抛出 `NoSuchElementException`。可以改用 `firstOrNull()` 函数，在没有匹配元素时返回 `null`。此时需要自行检查结果是否为 `null`：

```kotlin
@GetMapping("/retrieveFirstMessageLongerThan10")
fun firstMessageOrNull(): Message {
    val messages = service.findMessages()
    return messages.firstOrNull { 
        it.text.length > 10 
    } ?: Message(null, "Default message")
}

```

## 筛选元素 {id=filtering-elements}

_筛选_ 是最常见的集合操作之一。标准库提供了一组扩展函数，只需调用一次就能筛选集合。这些函数保留原集合不变，返回一个只包含筛选结果的新集合：

```kotlin
@GetMapping("/filterMessagesLongerThan10")
fun filterMessagesLongerThan10(): List<Message> {
    val messages = service.findMessages()
    return messages.filter { it.text.length > 10 }
}
```

这段代码与前面使用 `first()` 查找文本长度大于 10 的第一条消息的代码很相似。区别在于，`filter()` 会返回包含所有匹配元素的列表。

## 元素排序 {id=sorting-elements}

对于某些集合类型，元素的排列顺序十分重要。Kotlin 标准库提供了多种排序函数，支持自然顺序、自定义顺序、逆序和随机顺序。

例如，要按消息文本的最后一个字符对列表排序，可以使用 `sortedBy()` 函数。它会通过选择器从每个元素中提取排序依据，然后使用提取出的值比较元素：

```kotlin
@GetMapping("/sortByLastLetter")
fun sortByLastLetter(): List<Message> {
    val messages = service.findMessages()
    return messages.sortedBy { it.text.last() }
}
```

## 元素分组 {id=grouping-elements}

元素的分组规则有时相当复杂。[`groupBy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/group-by.html) 函数接收一个 Lambda 表达式，返回一个 `Map`。映射中的每个键都是 Lambda 表达式的一个计算结果，对应的值则是一个 `List`，包含产生该结果的所有元素。

下面根据消息中包含的单词来分组。例如，查找 `"hello"` 和 `"bye"`。如果消息文本中没有出现任何指定的单词，就将它放入单独的 `"other"` 组：

```kotlin
@GetMapping("/groups")
fun groups(): Map<String, List<Message>> {
    val messages = service.findMessages()
    val groups = listOf("hello", "bye")

    val map = messages.groupBy { message ->
        groups.firstOrNull {
            message.text.contains(it, ignoreCase = true)
        } ?: "other"
    }

    return map
}
```

## 转换操作 {id=transformation-operations}

将集合元素从一种类型转换为另一种类型是常见的集合操作。Kotlin 标准库为此提供了多种[转换函数](collection-transformations.md)。

例如，我们可以将 `Message` 对象列表转换为字符串列表，每个字符串由相应消息的 `id` 和 `text` 拼接而成。调用 `map()` 函数即可对每个元素依次应用给定的 Lambda 表达式，并返回由计算结果组成的列表：

```kotlin
@GetMapping("/transformMessagesToListOfStrings")
fun transformMessagesToListOfStrings(): List<String> {
    val messages = service.findMessages()
    return messages.map { "${it.id} ${it.text}" }
}
```

## 聚合操作 {id=aggregate-operations}

聚合操作将集合中的多个值汇总为一个值。例如，计算所有消息的平均长度：

```kotlin
@GetMapping("/averageMessageLength")
fun averageMessageLength(): Double {
    val messages = service.findMessages()
    return messages.map { it.text.length }.average()
}
```

先使用 `map()` 函数将消息列表转换为消息长度列表，再使用 `average()` 函数计算平均值。

其他常见的聚合函数包括 `min()`、`max()`、`sum()` 和 `count()`。

如果需要自定义聚合逻辑，可以使用 [`reduce()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/reduce.html) 和 [`fold()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/fold.html) 函数。它们依次对集合元素应用给定的操作，并返回累积结果。

例如，找出文本最长的消息：

```kotlin
@GetMapping("findTheLongestMessage")
fun reduce(): Message {
    val messages = service.findMessages()
    return messages.reduce { first, second ->
        if (first.text.length > second.text.length) first else second
    }
}
```

## 下一步 {id=next-step}

前往[下一节](jvm-spring-boot-using-crudrepository.md)。
