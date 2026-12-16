[//]: # (title: 内联函数)

使用[高阶函数](lambdas.md)会带来一定的运行时开销。作为实参传入的函数通常以对象的形式表示，还可能通过闭包捕获外部作用域的变量。为函数对象和闭包分配内存，以及通过虚调用执行函数，都会产生开销。

在很多情况下，内联 Lambda 表达式可以消除这些开销。以 `lock()` 为例，编译器很容易在调用处将它内联。假设有下面的调用。

```kotlin
lock(l) { foo() }
```

编译器可以省去创建和调用函数对象的步骤，直接生成下面的代码。

```kotlin
l.lock()
try {
    foo()
} finally {
    l.unlock()
}
```

要让编译器进行这种优化，请用 `inline` 修饰符标记 `lock()` 函数。

```kotlin
inline fun <T> lock(lock: Lock, body: () -> T): T { ... }
```

`inline` 修饰符既作用于函数本身，也作用于传给它的 Lambda 表达式。默认情况下，两者都会被内联到调用处。

内联可能增大生成的代码量。只要合理使用，例如避免内联大型函数，通常就能提高性能。对于循环中可能调用许多不同实现的高度多态（megamorphic）调用点，效果尤其明显。

## `noinline` {id=noinline}

如果希望某些 Lambda 表达式保留为函数对象，请用 `noinline` 修饰相应的函数类型参数。

```kotlin
inline fun foo(inlined: () -> Unit, noinline notInlined: () -> Unit) { ... }
```

可内联的 Lambda 表达式只能在内联函数内部调用，或传给其他可内联的参数。标记为 `noinline` 的 Lambda 表达式则可以像普通函数值一样使用，例如存入字段或传给其他函数。

> 如果内联函数既没有可内联的函数类型参数，也没有[具化类型参数](#reified-type-parameters)，
> 编译器就会发出警告，因为内联这样的函数通常收益很小。
> 如果确定需要内联，可以使用 `@Suppress("NOTHING_TO_INLINE")` 注解抑制警告。
>
{style="note"}

## 非局部跳转表达式 {id=non-local-jump-expressions}

### 返回 {id=returns}

在 Kotlin 中，不带标签的 `return` 只能从具名函数或匿名函数返回。要从 Lambda 表达式本身返回，请使用[标签](returns.md#return-to-labels)。通常，Lambda 表达式不能让外层函数返回，因此不能在其中使用不带标签的 `return`。

```kotlin
fun ordinaryFunction(block: () -> Unit) {
    println("hi!")
}
//sampleStart
fun foo() {
    ordinaryFunction {
        return // ERROR: 无法让 `foo` 返回这里
    }
}
//sampleEnd
fun main() {
    foo()
}
```
{kotlin-runnable="true" validate="false"}

如果接收 Lambda 表达式的函数是内联函数，并且该表达式也会被内联，那么其中的 `return` 也可以一起内联。因此，下面的写法是允许的。

```kotlin
inline fun inlined(block: () -> Unit) {
    println("hi!")
}
//sampleStart
fun foo() {
    inlined {
        return // OK：lambda 是内联的
    }
}
//sampleEnd
fun main() {
    foo()
}
```
{kotlin-runnable="true"}

在 Lambda 表达式中使用 `return` 退出外层函数，称为**非局部返回**。这种写法常见于通过内联函数实现的循环。

```kotlin
fun hasZeros(ints: List<Int>): Boolean {
    ints.forEach {
        if (it == 0) return true // 从 hasZeros 返回
    }
    return false
}
```

有些内联函数会在其他执行上下文中调用传入的 Lambda 表达式，例如在局部对象或嵌套函数中调用。此时，Lambda 表达式不能执行非局部跳转。要禁止某个 Lambda 表达式使用非局部返回，请用 `crossinline` 修饰相应的参数。

```kotlin
inline fun f(crossinline body: () -> Unit) {
    val f = object: Runnable {
        override fun run() = body()
    }
    // ...
}
```

### `break` 和 `continue` {id=break-and-continue}

与非局部 `return` 类似，在循环内调用内联函数时，传给它的可内联 Lambda 表达式也可以使用 `break` 和 `continue` [跳转表达式](returns.md)来控制外层循环。

```kotlin
fun processList(elements: List<Int>): Boolean {
    for (element in elements) {
        val variable = element.nullableMethod() ?: run {
            log.warning("Element is null or invalid, continuing...")
            continue
        }
        if (variable == 0) return true
    }
    return false
}
```

## 具化类型参数 {id=reified-type-parameters}

有时需要在函数体内访问调用方传入的具体类型。

```kotlin
fun <T> TreeNode.findParentOfType(clazz: Class<T>): T? {
    var p = parent
    while (p != null && !clazz.isInstance(p)) {
        p = p.parent
    }
    @Suppress("UNCHECKED_CAST")
    return p as T?
}
```

这段代码遍历一棵树，并通过反射检查节点是否属于指定类型。这种方法可行，但调用时需要显式传入类对象。

```kotlin
treeNode.findParentOfType(MyTreeNode::class.java)
```

如果能直接传入类型实参，调用就会简洁得多。

```kotlin
treeNode.findParentOfType<MyTreeNode>()
```

内联函数支持**具化类型参数**，因此可以这样实现上面的调用。

```kotlin
inline fun <reified T> TreeNode.findParentOfType(): T? {
    var p = parent
    while (p != null && p !is T) {
        p = p.parent
    }
    return p as T?
}
```

使用 `reified` 修饰类型参数后，就可以在函数体内像使用普通类一样使用该类型。由于函数会被内联，因此可以直接使用 `!is` 和 `as` 等运算符，无需借助反射。调用时只需写 `myTree.findParentOfType<MyTreeNodeType>()`。

如果确实需要反射，也可以对具化类型参数使用反射。

```kotlin
inline fun <reified T> membersOf() = T::class.members

fun main(s: Array<String>) {
    println(membersOf<StringBuilder>().joinToString("\n"))
}
```

只有内联函数才能声明具化类型参数。没有运行时表示的类型（例如未具化的类型参数和 `Nothing`）不能用作具化类型参数的实参。

## 内联属性 {id=inline-properties}

如果属性没有[幕后字段](properties.md#backing-fields)，就可以用 `inline` 修饰它的访问器。你可以单独标记某个访问器。

```kotlin
val foo: Foo
    inline get() = Foo()

var bar: Bar
    get() = ...
    inline set(v) { ... }
```

也可以用 `inline` 修饰整个属性，这相当于将它的两个访问器都标记为 `inline`。

```kotlin
inline var bar: Bar
    get() = ...
    set(v) { ... }
```

与其他内联函数一样，内联访问器会在调用处展开。

## 公共 API 内联函数的限制 {id=restrictions-for-public-api-inline-functions}

如果内联函数的可见性是 `public` 或 `protected`，且不属于任何 `private` 或 `internal` 声明，它就是[模块](visibility-modifiers.md#modules)的公共 API。其他模块可以调用它，编译器也会在这些调用处将它内联。

如果声明内联函数的模块发生变化，而调用它的模块没有重新编译，就可能出现二进制兼容性问题。

为了避免这种风险，公共 API 内联函数的函数体不能使用非公共 API 声明，包括 `private` 和 `internal` 声明及其成员。

可以用 `@PublishedApi` 注解标记 `internal` 声明，使公共 API 内联函数可以使用它。如果用 `@PublishedApi` 标记 `internal` 内联函数，编译器也会按 `public` 内联函数的规则检查其函数体。
