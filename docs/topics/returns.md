[//]: # (title: 返回和跳转)

Kotlin 提供三种结构化跳转表达式。

* `return` 默认从包围它的最近一层具名函数或[匿名函数](lambdas.md#anonymous-functions)返回。
* `break` 终止最内层循环。
* `continue` 跳过本次迭代的剩余部分，继续最内层循环的下一次迭代。

这些跳转表达式都可以嵌入更大的表达式中。

```kotlin
val s = person.name ?: return
```

这些跳转表达式的类型都是 [`Nothing`](exceptions.md#nothing-type)。

## 为 `break` 和 `continue` 指定标签 {id=中断和继续标签}

Kotlin 中的任何表达式都可以加上**标签**。标签由标识符和紧随其后的 `@` 组成，例如 `abc@` 或 `fooBar@`。把标签写在要标记的表达式之前即可。

```kotlin
loop@ for (i in 1..100) {
    // ...
}
```

现在可以使用标签指定 `break` 或 `continue` 的目标循环。

```kotlin
loop@ for (i in 1..100) {
    for (j in 1..100) {
        if (...) break@loop
    }
}
```

带标签的 `break` 会跳出指定的循环，从该循环之后的代码继续执行。带标签的 `continue` 则让指定的循环直接进入下一次迭代。

> 如果循环中调用了[内联函数](inline-functions.md#break-and-continue)，在满足内联条件时，传给它的 lambda 表达式可以直接使用 `break` 或 `continue` 跳转到外层循环。这种**非局部跳转**不一定需要显式标签。
>
{style="note"}

## 使用标签指定返回目标 {id=return-to-labels}

通过函数字面量、局部函数和对象表达式，Kotlin 中的函数可以相互嵌套。给 `return` 加上标签，就可以指定要从哪一层返回。

最常见的用法是只退出当前 lambda 表达式。下面的示例先给 lambda 表达式加上标签，再用该标签限定 `return`。

```kotlin
//sampleStart
fun foo() {
    listOf(1, 2, 3, 4, 5).forEach lit@{
        if (it == 3) return@lit // 局部返回给 lambda 的调用者 - `forEach` 循环。
        print(it)
    }
    print(" 使用显式标签完成")
}
//sampleEnd

fun main() {
    foo()
}
```
{kotlin-runnable="true"}

这样，`return` 就只会结束本次 lambda 调用。通常使用**隐式标签**更方便，它与接收该 lambda 表达式的函数同名。

```kotlin
//sampleStart
fun foo() {
    listOf(1, 2, 3, 4, 5).forEach {
        if (it == 3) return@forEach // 局部返回给 lambda 的调用者 - `forEach` 循环。
        print(it)
    }
    print(" 使用隐式标签完成")
}
//sampleEnd

fun main() {
    foo()
}
```
{kotlin-runnable="true"}

也可以用[匿名函数](lambdas.md#anonymous-functions)替换 lambda 表达式。匿名函数中不带标签的 `return` 会从匿名函数本身返回。

```kotlin
//sampleStart
fun foo() {
    listOf(1, 2, 3, 4, 5).forEach(fun(value: Int) {
        if (value == 3) return  // 局部返回给匿名函数的调用者 - `forEach` 循环。
        print(value)
    })
    print(" 使用匿名函数完成")
}
//sampleEnd

fun main() {
    foo()
}
```
{kotlin-runnable="true"}

前三个示例中的局部返回，效果都类似于普通循环中的 `continue`。

`forEach` 没有直接对应于 `break` 的操作。要提前结束整次遍历，可以在外层加一个 `run`，再从内层 lambda 表达式非局部返回，退出 `run` 的 lambda 表达式。

```kotlin
//sampleStart
fun foo() {
    run loop@{
        listOf(1, 2, 3, 4, 5).forEach {
            if (it == 3) return@loop // 从传递给 run 的 lambda 进行非局部返回
            print(it)
        }
    }
    print(" 使用嵌套循环完成")
}
//sampleEnd

fun main() {
    foo()
}
```
{kotlin-runnable="true"}

之所以能这样返回，是因为 `forEach()` 是[内联函数](inline-functions.md)，它接收的 lambda 表达式可以内联到调用处。

如果需要返回一个值，解析器会优先将紧跟在 `return` 后的标签解析为返回目标。

```kotlin
return@a 1
```

也就是说，`return@a 1` 表示从标签 `a` 指定的位置返回值 `1`。这里的标签限定的是 `return`，并没有给表达式 `1` 加标签。

> 在某些情况下，传给[内联函数](inline-functions.md#returns)的 lambda 表达式可以使用不带标签的 `return`。这种**非局部返回**会退出包含该调用的外层函数。
>
{style="note"}
