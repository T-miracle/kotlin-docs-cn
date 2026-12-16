[//]: # (title: Kotlin 技巧)

Kotlin Tips 是 Kotlin 团队制作的系列短视频。团队成员会在视频中演示更高效、更地道的 Kotlin 写法，让编程变得更有趣。

[订阅我们的 YouTube 频道](https://www.youtube.com/channel/UCP7uiEZIqci43m22KDl0sNw)，及时观看最新的 Kotlin Tips 视频。

## Kotlin 中的 null + null {id=null-null-in-kotlin}

在 Kotlin 中执行 `null + null` 会发生什么？结果是什么？Sebastian Aigner 会在这段短视频中揭晓答案，并说明为什么可空类型并不可怕：

<video width="560" height="315" src="https://www.youtube.com/v/wwplVknTza4" title="Kotlin 技巧：Kotlin 中的 null + null"/>

## 去除集合中的重复元素 {id=deduplicating-collection-items}

Kotlin 集合中有重复元素，怎样才能只保留不重复的元素？Sebastian Aigner 会演示如何为列表去重，或将列表转换为 Set：

<video width="560" height="315" src="https://www.youtube.com/v/ECOf0PeSANw" title="Kotlin 技巧：集合元素去重"/>

## suspend 与 inline 的关系 {id=the-suspend-and-inline-mystery}

[`repeat()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/repeat.html)、[`map()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/map.html) 和 [`filter()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/filter.html) 等函数的签名中没有协程相关的声明，为什么传给它们的 Lambda 表达式却能调用挂起函数？Sebastian Aigner 将揭示其中的奥秘，答案与 `inline` 修饰符有关：

<video width="560" height="315" src="https://www.youtube.com/v/R2395u7SdcI" title="Kotlin 技巧：挂起与内联的奥秘"/>

## 用完全限定名访问被遮蔽的声明 {id=unshadowing-declarations-with-their-fully-qualified-name}

同一个作用域中出现两个同名声明时，其中一个可能会遮蔽另一个。怎样才能选中需要的那个？Sebastian Aigner 将演示如何使用完全限定名准确调用目标函数：

<video width="560" height="315" src="https://www.youtube.com/v/mJRzF9WtCpU" title="Kotlin 技巧：访问被遮蔽的声明"/>

## 配合 Elvis 运算符使用 return 和 throw {id=return-and-throw-with-the-elvis-operator}

[Elvis 运算符](null-safety.md#elvis-operator)又登场了！Sebastian Aigner 将解释为什么这个运算符以一位著名歌手命名，并演示如何在 Kotlin 中配合 `?:` 提前返回或抛出异常。背后的关键是 [`Nothing` 类型](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-nothing.html)。

<video width="560" height="315" src="https://www.youtube.com/v/L8aFK7QrbA8" title="Kotlin 技巧：用 Elvis 运算符返回值或抛出异常"/>

## 解构声明 {id=destructuring-declarations}

借助 Kotlin 的[解构声明](destructuring-declarations.md)，你可以从一个对象一次性创建多个变量。Sebastian Aigner 将演示如何解构序对、列表、映射等。至于如何解构自己定义的对象，答案就在 Kotlin 的 `componentN()` 函数中：

<video width="560" height="315" src="https://www.youtube.com/v/zu1PUAvk_Lw" title="Kotlin 技巧：解构声明"/>

## 处理可空值的运算符函数 {id=operator-functions-with-nullable-values}

在 Kotlin 中，你可以为自己的类重载加减等运算符，实现自定义逻辑。如果希望运算符左右两边都允许出现空值，该怎么做？Sebastian Aigner 将在视频中解答：

<video width="560" height="315" src="https://www.youtube.com/v/x2bZJv8i0vw" title="Kotlin 技巧：处理可空值的运算符函数"/>

## 测量代码执行时间 {id=timing-code}

Sebastian Aigner 将简要介绍 [`measureTimedValue()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.time/measure-timed-value.html) 函数，演示如何测量代码的执行时间：

<video width="560" height="315" src="https://www.youtube.com/v/j_LEcry7Pms" title="Kotlin 技巧：测量代码执行时间"/>

## 改进循环 {id=improving-loops}

Sebastian Aigner 将演示如何改写[循环](control-flow.md#for-loops)，让代码更简洁、更易读懂：

<video width="560" height="315" src="https://www.youtube.com/v/i-kyPp1qFBA" title="Kotlin 技巧：改进循环"/>

## 字符串 {id=strings}

本期视频中，Kate Petrova 将介绍在 Kotlin 中处理[字符串](strings.md)的三个技巧：

<video width="560" height="315" src="https://www.youtube.com/v/IL3RLKvWJF4" title="Kotlin 技巧：字符串"/>

## Elvis 运算符的更多用法 {id=doing-more-with-the-elvis-operator}

Sebastian Aigner 将演示如何为 [Elvis 运算符](null-safety.md#elvis-operator)添加更多逻辑，例如在运算符右侧记录日志：

<video width="560" height="315" src="https://www.youtube.com/v/L9wqYQ-fXaM" title="Kotlin 技巧：Elvis 运算符"/>

## Kotlin 集合 {id=kotlin-collections}

本期视频中，Kate Petrova 将分享使用 [Kotlin 集合](collections-overview.md)的三个技巧：

<video width="560" height="315" src="https://www.youtube.com/v/ApXbm1T_eI4" title="Kotlin 技巧：Kotlin 集合"/>

## 下一步 {id=what-s-next}

* 在 [YouTube 播放列表](https://youtube.com/playlist?list=PLlFc5cFwUnmyDrc-mwwAL9cYFkSHoHHz7)中查看 Kotlin Tips 的全部视频。
* 学习[常见场景下的 Kotlin 惯用写法](idioms.md)。
