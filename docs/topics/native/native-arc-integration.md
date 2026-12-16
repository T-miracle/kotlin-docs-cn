[//]: # (title: 与 Swift/Objective-C ARC 集成)

Kotlin 和 Objective-C 使用不同的内存管理策略。Kotlin 使用追踪式垃圾回收器，而 Objective-C 使用自动引用计数（ARC）。

两种策略通常可以无缝协作，无需额外处理。不过，以下细节值得留意。

## 线程 {id="threads"}

### 析构器 {id="deinitializers"}

如果在主线程上将 Swift/Objective-C 对象传给 Kotlin，这些对象及其引用的对象就会在主线程上执行析构操作。例如：

```kotlin
// Kotlin
class KotlinExample {
    fun action(arg: Any) {
        println(arg)
    }
}
```

```swift
// Swift
class SwiftExample {
    init() {
        print("init on \(Thread.current)")
    }

    deinit {
        print("deinit on \(Thread.current)")
    }
}

func test() {
    KotlinExample().action(arg: SwiftExample())
}
```

输出如下。

```text
init on <_NSMainThread: 0x600003bc0000>{number = 1, name = main}
shared.SwiftExample
deinit on <_NSMainThread: 0x600003bc0000>{number = 1, name = main}
```

在以下情况下，Swift/Objective-C 对象的析构操作会改在专用的垃圾回收（GC）线程上执行。

* 在主线程以外的线程上将 Swift/Objective-C 对象传给 Kotlin。
* 主调度队列中的任务没有得到处理。

如果希望显式指定在专用 GC 线程上执行析构操作，请在 `gradle.properties` 中设置 `kotlin.native.binary.objcDisposeOnMain=false`。启用此配置后，即使在主线程上将 Swift/Objective-C 对象传给 Kotlin，也会在专用 GC 线程上执行析构操作。

专用 GC 线程符合 Objective-C 运行时的要求，具有运行循环（run loop），并会清空自动释放池。

### 完成处理函数 {id="completion-handlers"}

从 Swift 调用 Kotlin 挂起函数时，完成处理函数可能会在主线程以外的线程上调用。例如：

```kotlin
// Kotlin
// coroutineScope, launch, and delay are from kotlinx.coroutines
suspend fun asyncFunctionExample() = coroutineScope {
    launch {
        delay(1000L)
        println("World!")
    }
    println("Hello")
}
```

```swift
// Swift
func test() {
    print("Running test on \(Thread.current)")
    PlatformKt.asyncFunctionExample(completionHandler: { _ in
        print("Running completion handler on \(Thread.current)")
    })
}
```

输出如下。

```text
Running test on <_NSMainThread: 0x600001b100c0>{number = 1, name = main}
Hello
World!
Running completion handler on <NSThread: 0x600001b45bc0>{number = 7, name = (null)}
```

## 垃圾回收与生命周期 {id="garbage-collection-and-lifecycle"}

### 对象回收 {id="object-reclamation"}

对象只有在垃圾回收期间才会被回收。跨越互操作边界传入 Kotlin/Native 的 Swift/Objective-C 对象也遵循这一规则。例如：

```kotlin
// Kotlin
class KotlinExample {
    fun action(arg: Any) {
        println(arg)
    }
}
```

```swift
// Swift
class SwiftExample {
    deinit {
        print("SwiftExample deinit")
    }
}

func test() {
    swiftTest()
    kotlinTest()
}

func swiftTest() {
    print(SwiftExample())
    print("swiftTestFinished")
}

func kotlinTest() {
    KotlinExample().action(arg: SwiftExample())
    print("kotlinTest finished")
}
```

输出如下。

```text
shared.SwiftExample
SwiftExample deinit
swiftTestFinished
shared.SwiftExample
kotlinTest finished
SwiftExample deinit
```

### Objective-C 对象的生命周期 {id="objective-c-objects-lifecycle"}

Objective-C 对象的实际存活时间可能超过预期，有时会导致性能问题。例如，一个长时间运行的循环可能在每次迭代中都创建几个跨越 Swift/Objective-C 互操作边界的临时对象。

[GC 日志](native-memory-manager.md#monitor-gc-performance)会记录根集合中稳定引用的数量。如果这个数字持续增长，可能意味着 Swift/Objective-C 对象没有及时释放。此时，可以尝试用 `autoreleasepool` 块包围执行互操作调用的循环体。

```kotlin
// Kotlin
fun growingMemoryUsage() {
    repeat(Int.MAX_VALUE) {
        NSLog("$it\n")
    }
}

fun steadyMemoryUsage() {
    repeat(Int.MAX_VALUE) {
        autoreleasepool {
            NSLog("$it\n")
        }
    }
}
```

### 回收由 Swift 和 Kotlin 对象组成的引用链 {id="garbage-collection-of-swift-and-kotlin-objects-chains"}

请看以下示例。

```kotlin
// Kotlin
interface Storage {
    fun store(arg: Any)
}

class KotlinStorage(var field: Any? = null) : Storage {
    override fun store(arg: Any) {
        field = arg
    }
}

class KotlinExample {
    fun action(firstSwiftStorage: Storage, secondSwiftStorage: Storage) {
        // Here, we create the following chain:
        // firstKotlinStorage -> firstSwiftStorage -> secondKotlinStorage -> secondSwiftStorage.
        val firstKotlinStorage = KotlinStorage()
        firstKotlinStorage.store(firstSwiftStorage)
        val secondKotlinStorage = KotlinStorage()
        firstSwiftStorage.store(secondKotlinStorage)
        secondKotlinStorage.store(secondSwiftStorage)
    }
}
```

```swift
// Swift
class SwiftStorage : Storage {

    let name: String

    var field: Any? = nil

    init(_ name: String) {
        self.name = name
    }

    func store(arg: Any) {
        field = arg
    }

    deinit {
        print("deinit SwiftStorage \(name)")
    }
}

func test() {
    KotlinExample().action(
        firstSwiftStorage: SwiftStorage("first"),
        secondSwiftStorage: SwiftStorage("second")
    )
}
```

日志中的“deinit SwiftStorage first”和“deinit SwiftStorage second”两条消息之间会有一段时间间隔。这是因为 `firstKotlinStorage` 和 `secondKotlinStorage` 在不同的 GC 周期中被回收。具体过程如下。

1. `KotlinExample.action` 执行完毕。由于没有任何对象引用 `firstKotlinStorage`，它被视为不再存活。此时 `firstSwiftStorage` 仍引用 `secondKotlinStorage`，后者仍然存活。
2. 第一个 GC 周期开始，`firstKotlinStorage` 被回收。
3. 此时已没有任何对象引用 `firstSwiftStorage`，它也不再存活，系统会调用其 `deinit`。
4. 第二个 GC 周期开始。由于 `firstSwiftStorage` 不再引用 `secondKotlinStorage`，后者被回收。
5. 最后，`secondSwiftStorage` 被回收。

回收这四个对象需要两个 GC 周期，因为 Swift 和 Objective-C 对象的析构操作在 GC 周期结束后才执行。这一限制源于 `deinit` 可以调用任意代码，包括在 GC 暂停期间不能运行的 Kotlin 代码。

### 循环强引用 {id="retain-cycles"}

当多个对象通过强引用彼此引用并形成闭环时，就产生了 _循环强引用_（retain cycle）。

```mermaid
graph TD
    A --> B
    B --> C
    C --> A
```

Kotlin 的追踪式 GC 与 Objective-C 的 ARC 处理循环强引用的方式不同。当对象不再可达时，Kotlin 的 GC 可以回收形成循环强引用的 Kotlin 对象，而[Swift/Objective-C 对象形成的循环强引用无法由 ARC 回收](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/automaticreferencecounting/#Strong-Reference-Cycles-Between-Class-Instances)。

请看一个同时包含 Objective-C 和 Kotlin 对象的循环强引用示例。

```mermaid
graph TD
    Kotlin.A --> ObjC.B
    ObjC.B --> Kotlin.A
```

这里混用了 Kotlin 和 Objective-C 的内存管理模型，两者无法协同回收循环强引用。只要循环中至少有一个 Objective-C 对象，整个对象图中的循环强引用就无法被回收，也无法从 Kotlin 端打破这一循环。

目前没有专门的工具可以自动检测 Kotlin/Native 代码中的循环强引用。要避免形成这种循环，请使用[弱引用或无主引用](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/automaticreferencecounting/#Resolving-Strong-Reference-Cycles-Between-Class-Instances)。

## 支持后台状态和应用扩展 {id="support-for-background-state-and-app-extensions"}

当前的内存管理器默认不跟踪应用状态，也没有内置对[应用扩展](https://developer.apple.com/app-extensions/)的集成支持。

这意味着内存管理器不会根据应用状态调整 GC 行为，在某些情况下可能带来不利影响。要更改这一行为，请在 `gradle.properties` 中添加以下[实验性](components-stability.md)二进制选项。

```none
kotlin.native.binary.appStateTracking=enabled
```

应用处于后台时，此选项会停用由计时器触发的垃圾回收。此时只有内存消耗过高才会触发 GC。

## 后续步骤 {id="what-s-next"}

深入了解[与 Swift/Objective-C 的互操作](native-objc-interop.md)。
