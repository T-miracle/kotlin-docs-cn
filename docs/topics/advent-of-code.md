[//]: # (title: 用 Kotlin 惯用写法解答 Advent of Code 谜题)

[Advent of Code](https://adventofcode.com/) 是每年 12 月举办的编程解谜活动。按传统，从 12 月 1 日到 25 日，每天都会发布一道节日主题的谜题。经活动创办人 [Eric Wastl](http://was.tl/) 许可，我们将在这里演示如何用地道的 Kotlin 代码解答这些谜题：

* [Advent of Code 2025](https://www.youtube.com/playlist?list=PLlFc5cFwUnmx9-VIcfxqhjHrwD3Lab4o4)
* [Advent of Code 2024](https://www.youtube.com/playlist?list=PLlFc5cFwUnmwHaD3-qeoLHnho_PY2g9JX)
* [Advent of Code 2023](https://www.youtube.com/playlist?list=PLlFc5cFwUnmzk0wvYW4aTl57F2VNkFisU)
* [](#advent-of-code-2022)
* [](#advent-of-code-2021)
* [](#advent-of-code-2020)

## 为 Advent of Code 做准备 {id=get-ready-for-advent-of-code}

下面两项资源能帮你快速上手，用 Kotlin 挑战 Advent of Code：

* 使用[这个 GitHub 模板](https://github.com/kotlin-hands-on/advent-of-code-kotlin-template)创建项目。
* 观看 Kotlin 开发者布道师 Sebastian Aigner 录制的入门视频：

<video width="560" height="315" src="https://www.youtube.com/v/6-XSehwRgSY" title="准备参加 Advent of Code 2021"/>

## Advent of Code 2022

### 第 1 天：统计热量 {id=day-1-calorie-counting}

了解 [Kotlin Advent of Code 模板](https://github.com/kotlin-hands-on/advent-of-code-kotlin-template)和 Kotlin 中处理字符串、集合的便捷函数，例如 [`maxOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/max-of.html) 和 [`sumOf()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/sum-of.html)。学习如何用扩展函数清晰地组织解题代码。

* 在 [Advent of Code](https://adventofcode.com/2022/day/1) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 1 天 | Kotlin](https://www.youtube.com/watch?v=ntbsbqLCKDs)

### 第 2 天：石头剪刀布 {id=day-2-rock-paper-scissors}

学习 Kotlin 中 `Char` 类型的操作，了解如何将 `Pair` 类型和用于构造序对的 `to` 中缀函数与模式匹配结合使用。还将学习如何用 [`compareTo()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-comparable/compare-to.html) 函数为自定义对象定义排序规则。

* 在 [Advent of Code](https://adventofcode.com/2022/day/2) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 2 天 | Kotlin](https://www.youtube.com/watch?v=Fn0SY2yGDSA)

### 第 3 天：整理背包 {id=day-3-rucksack-reorganization}

了解如何借助 [kotlinx.benchmark](https://github.com/Kotlin/kotlinx-benchmark) 库分析代码性能，用 `intersect` 等集合操作找出重叠的数据，并比较同一种解法的不同实现的性能。

* 在 [Advent of Code](https://adventofcode.com/2022/day/3) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 3 天 | Kotlin](https://www.youtube.com/watch?v=IPLfo4zXNjk)

### 第 4 天：清理营地 {id=day-4-camp-cleanup}

学习如何用 `infix` 和 `operator` 函数增强代码的表现力，以及如何通过 `String` 和 `IntRange` 的扩展函数简化输入解析。

* 在 [Advent of Code](https://adventofcode.com/2022/day/4) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 4 天 | Kotlin](https://www.youtube.com/watch?v=dBIbr55YS0A)

### 第 5 天：堆放补给品 {id=day-5-supply-stacks}

学习如何用工厂函数构造较复杂的对象、使用正则表达式，以及操作双端队列 [`ArrayDeque`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/-array-deque/)。

* 在 [Advent of Code](https://adventofcode.com/2022/day/5) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 5 天 | Kotlin](https://www.youtube.com/watch?v=lKq6r5Nt8Yo)

### 第 6 天：调谐故障 {id=day-6-tuning-trouble}

使用 [kotlinx.benchmark](https://github.com/Kotlin/kotlinx-benchmark) 库深入分析性能，对比同一种解法的 16 种变体。

* 在 [Advent of Code](https://adventofcode.com/2022/day/6) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 6 天 | Kotlin](https://www.youtube.com/watch?v=VbBhaQhW0zk)

### 第 7 天：设备空间不足 {id=day-7-no-space-left-on-device}

学习如何为树形结构建模，观看通过程序生成 Kotlin 代码的演示。

* 在 [Advent of Code](https://adventofcode.com/2022/day/7) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 7 天 | Kotlin](https://www.youtube.com/watch?v=Q819VW8yxFo)

### 第 8 天：树梢上的树屋 {id=day-8-treetop-tree-house}

与特邀嘉宾 Roman Elizarov 一起了解 `sequence` 构建器的实际用法，看看程序初稿与采用 Kotlin 惯用写法的解法之间能有多大差别。

* 在 [Advent of Code](https://adventofcode.com/2022/day/8) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 8 天 | Kotlin](https://www.youtube.com/watch?v=6d6FXFh-UdA)

### 第 9 天：绳桥 {id=day-9-rope-bridge}

了解 `run` 函数、带标签的返回以及 `coerceIn`、`zipWithNext` 等实用的标准库函数。学习如何用 `List` 和 `MutableList` 构造函数创建指定大小的列表，并看看用 Kotlin 实现的题意可视化演示。

* 在 [Advent of Code](https://adventofcode.com/2022/day/9) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 9 天 | Kotlin](https://www.youtube.com/watch?v=ShU9dNUa_3g)

### 第 10 天：阴极射线管 {id=day-10-cathode-ray-tube}

了解如何结合区间和 `in` 运算符判断值是否落在指定范围内，学习将函数参数改为接收者，并初步认识 `tailrec` 修饰符。

* 在 [Advent of Code](https://adventofcode.com/2022/day/10) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 10 天 | Kotlin](https://www.youtube.com/watch?v=KVyeNmFHoL4)

### 第 11 天：猴子抢球 {id=day-11-monkey-in-the-middle}

将依赖可变状态的命令式代码改写为使用不可变和只读数据结构的函数式代码。了解上下文接收者，以及嘉宾如何专为 Advent of Code 开发自己的可视化库。

* 在 [Advent of Code](https://adventofcode.com/2022/day/11) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 11 天 | Kotlin](https://www.youtube.com/watch?v=1eBSyPe_9j0)

### 第 12 天：爬山算法 {id=day-12-hill-climbing-algorithm}

使用队列、`ArrayDeque`、函数引用和 `tailrec` 修饰符，在 Kotlin 中解决寻路问题。

* 在 [Advent of Code](https://adventofcode.com/2022/day/12) 上阅读题目。
* 观看视频解答：

![YouTube](youtube.svg){width=25}{type="joined"} [Advent of Code 2022 第 12 天 | Kotlin](https://www.youtube.com/watch?v=tJ74hi_3sk8)

## Advent of Code 2021

> 阅读我们[介绍 Advent of Code 2021 的博文](https://blog.jetbrains.com/kotlin/2021/11/advent-of-code-2021-in-kotlin/)。
> 
{style="tip"}

### 第 1 天：声呐扫描 {id=day-1-sonar-sweep}

用 `windowed()` 和 `count()` 函数处理由两个或三个整数组成的组。

* 在 [Advent of Code](https://adventofcode.com/2021/day/1) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/12/advent-of-code-2021-in-kotlin-day-1) 上阅读 Anton Arhipov 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [用 Kotlin 解答 Advent of Code 2021 第 1 天：声呐扫描](https://www.youtube.com/watch?v=76IzmtOyiHw)

### 第 2 天：下潜！ {id=day-2-dive}

学习解构声明和 `when` 表达式。

* 在 [Advent of Code](https://adventofcode.com/2021/day/2) 上阅读题目。
* 在 [GitHub](https://github.com/asm0dey/aoc-2021/blob/main/src/Day02.kt) 上阅读 Pasha Finkelshteyn 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [用 Kotlin 解答 Advent of Code 2021 第 2 天：下潜！](https://www.youtube.com/watch?v=4A2WwniJdNc)

### 第 3 天：二进制诊断 {id=day-3-binary-diagnostic}

探索处理二进制数的不同方法。

* 在 [Advent of Code](https://adventofcode.com/2021/day/3) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/12/advent-of-code-2021-in-kotlin-day-3/) 上阅读 Sebastian Aigner 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [用 Kotlin 解答 Advent of Code 2021 第 3 天：二进制诊断](https://www.youtube.com/watch?v=mF2PTnnOi8w)

### 第 4 天：巨型鱿鱼 {id=day-4-giant-squid}

学习如何解析输入，并引入领域类来简化数据处理。

* 在 [Advent of Code](https://adventofcode.com/2021/day/4) 上阅读题目。
* 在 [GitHub](https://github.com/antonarhipov/advent-of-code-2021/blob/main/src/Day04.kt) 上阅读 Anton Arhipov 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [用 Kotlin 解答 Advent of Code 2021 第 4 天：巨型鱿鱼](https://www.youtube.com/watch?v=wL6sEoLezPQ)

## Advent of Code 2020

> 你可以在我们的 [GitHub 仓库](https://github.com/kotlin-hands-on/advent-of-code-2020/)中找到 Advent of Code 2020 全部谜题的解答。
>
{style="tip"}

### 第 1 天：修复报告 {id=day-1-report-repair}

探索如何处理输入、遍历列表、用不同方式构建映射，以及通过 [`let`](scope-functions.md#let) 函数简化代码。

* 在 [Advent of Code](https://adventofcode.com/2020/day/1) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/07/advent-of-code-in-idiomatic-kotlin/) 上阅读 Svetlana Isakova 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin： Advent of Code 2020 #1](https://www.youtube.com/watch?v=o4emra1xm88)

### 第 2 天：密码规则 {id=day-2-password-philosophy}

了解字符串工具函数、正则表达式和集合操作，学习如何使用 [`let`](scope-functions.md#let) 函数改写表达式。

* 在 [Advent of Code](https://adventofcode.com/2020/day/2) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/07/advent-of-code-in-idiomatic-kotlin-day2/) 上阅读 Svetlana Isakova 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #2](https://www.youtube.com/watch?v=MyvJ7G6aErQ)

### 第 3 天：雪橇轨迹 {id=day-3-toboggan-trajectory}

对比命令式与函数式风格的代码，使用序对和 [`reduce()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/reduce.html) 函数，在列选择模式下编辑代码，并解决整数溢出问题。

* 在 [Advent of Code](https://adventofcode.com/2020/day/3) 上阅读题目。
* 在 [GitHub](https://github.com/kotlin-hands-on/advent-of-code-2020/blob/master/src/day03/day3.kt) 上阅读 Mikhail Dvorkin 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #3](https://www.youtube.com/watch?v=ounCIclwOAw)

### 第 4 天：护照处理 {id=day-4-passport-processing}

使用 [`when`](control-flow.md#when-expressions-and-statements) 表达式，尝试通过工具函数、区间、集合成员检查和正则表达式匹配等方式验证输入。

* 在 [Advent of Code](https://adventofcode.com/2020/day/4) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/09/validating-input-advent-of-code-in-kotlin/) 上阅读 Sebastian Aigner 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #4](https://www.youtube.com/watch?v=-kltG4Ztv1s)

### 第 5 天：二进制登机 {id=day-5-binary-boarding}

使用 Kotlin 标准库函数 `replace()`、`toInt()` 和 `find()` 处理数字的二进制表示，探索局部函数的用法，并学习如何在 Kotlin 1.5 中使用 `max()` 函数。

* 在 [Advent of Code](https://adventofcode.com/2020/day/5) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/09/idiomatic-kotlin-binary-representation/) 上阅读 Svetlana Isakova 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #5](https://www.youtube.com/watch?v=XEFna3xyxeY)

### 第 6 天：海关问卷 {id=day-6-custom-customs}

使用标准库函数 `map()`、`reduce()`、`sumOf()`、`intersect()` 和 `union()` 对字符串与集合中的字符进行分组和计数。

* 在 [Advent of Code](https://adventofcode.com/2020/day/6) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/09/idiomatic-kotlin-set-operations/) 上阅读 Anton Arhipov 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #6](https://www.youtube.com/watch?v=QLAB0kZ-Tqc)

### 第 7 天：便携背包 {id=day-7-handy-haversacks}

学习使用正则表达式，在 Kotlin 中调用 Java 的 `HashMap.compute()` 方法动态计算映射中的值，用 `forEachLine()` 逐行读取文件，并比较深度优先搜索与广度优先搜索。

* 在 [Advent of Code](https://adventofcode.com/2020/day/7) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/09/idiomatic-kotlin-traversing-trees/) 上阅读 Pasha Finkelshteyn 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #7](https://www.youtube.com/watch?v=KyZiveDXWHw)

### 第 8 天：掌机停机 {id=day-8-handheld-halting}

使用密封类和 Lambda 表达式表示指令，借助 Kotlin 集合检测程序执行过程中的循环，用序列和 `sequence { }` 构建器实现惰性求值，并试用当时处于实验阶段的 `measureTimedValue()` 函数测量性能。

* 在 [Advent of Code](https://adventofcode.com/2020/day/8) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/10/idiomatic-kotlin-simulating-a-console/) 上阅读 Sebastian Aigner 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #8](https://www.youtube.com/watch?v=0GWTTSMatO8)

### 第 9 天：编码错误 {id=day-9-encoding-error}

通过 `any()`、`firstOrNull()`、`firstNotNullOfOrNull()`、`windowed()`、`takeIf()` 和 `scan()` 函数，学习以符合 Kotlin 习惯的多种方式处理列表。

* 在 [Advent of Code](https://adventofcode.com/2020/day/9) 上阅读题目。
* 在 [Kotlin Blog](https://blog.jetbrains.com/kotlin/2021/10/idiomatic-kotlin-working-with-lists/) 上阅读 Svetlana Isakova 的解答，或观看视频：

![YouTube](youtube.svg){width=25}{type="joined"} [跟 Kotlin 团队学 Kotlin：Advent of Code 2020 #9](https://www.youtube.com/watch?v=vj3J9MuF1mI)

## 下一步 {id=what-s-next}

* 通过 [Kotlin Koans](koans.md) 完成更多练习。
* 通过 JetBrains Academy 的免费 [Kotlin 核心课程](https://hyperskill.org/tracks?category=4&utm_source=jbkotlin_hs&utm_medium=referral&utm_campaign=kotlinlang-docs&utm_content=button_1&utm_term=22.03.23)构建可运行的应用。
