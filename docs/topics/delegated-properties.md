[//]: # (title: 委托属性)

有些属性的访问逻辑会在不同的类中反复出现。把这些逻辑实现一次，放进库中，就能在需要时直接复用。以下是几个常见的例子。

* **延迟初始化属性**只在首次访问时计算值。
* **可观察属性**在赋值后通知监听器。
* 将属性值集中存储在**映射**中，省去为每个属性单独维护字段的工作。

Kotlin 提供了**委托属性**来支持这些用法。

```kotlin
class Example {
    var p: String by Delegate()
}
```

委托属性的语法是 `val/var <property name>: <Type> by <expression>`。在这个例子中，`by` 后的表达式提供一个**委托对象**。读取属性时，getter 会调用委托对象的 `getValue()`。写入可变属性时，setter 会调用 `setValue()`。委托对象无需实现特定接口，只要提供符合约定的 `getValue()` 即可。对于 `var`，还需要提供 `setValue()`。

例如：

```kotlin
import kotlin.reflect.KProperty

class Delegate {
    operator fun getValue(thisRef: Any?, property: KProperty<*>): String {
        return "$thisRef, thank you for delegating '${property.name}' to me!"
    }
 
    operator fun setValue(thisRef: Any?, property: KProperty<*>, value: String) {
        println("$value has been assigned to '${property.name}' in $thisRef.")
    }
}
```

读取 `p` 时，Kotlin 会调用 `Delegate` 实例的 `getValue()`。第一个实参是你从中读取 `p` 的对象，第二个实参描述属性 `p` 本身，例如可以通过它获取属性名。

```kotlin
val e = Example()
println(e.p)
```

这将打印：

```
Example@33a17727, thank you for delegating 'p' to me!
```

给 `p` 赋值时，Kotlin 会调用 `setValue()`。前两个实参与读取时相同，第三个实参是要写入的新值。

```kotlin
e.p = "NEW"
```

这将打印：

```
NEW has been assigned to 'p' in Example@33a17727.
```

有关委托对象必须提供哪些函数，请参阅[属性委托要求](#property-delegate-requirements)。

除了类成员，函数或代码块中的局部变量也可以使用委托。详见[局部委托属性](#local-delegated-properties)。

## 标准委托

Kotlin 标准库提供了多个用于创建常用委托的工厂函数。

### 延迟初始化属性 {id=lazy-properties}

[`lazy()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/lazy.html) 接收一个 lambda 表达式，返回一个可以用作属性委托的 `Lazy<T>` 实例。首次读取属性时，委托会执行传入的 lambda 表达式并缓存结果。之后再读取属性时，直接返回缓存的结果。

```kotlin
val lazyValue: String by lazy {
    println("computed!")
    "Hello"
}

fun main() {
    println(lazyValue)
    println(lazyValue)
}
```
{kotlin-runnable="true"}

默认情况下，延迟初始化采用同步机制。初始化成功时，只有一个线程执行计算，所有线程都能看到同一个结果。如果允许多个线程同时执行初始化逻辑，可以将 `LazyThreadSafetyMode.PUBLICATION` 传给 `lazy()`。这种模式可能计算多次，但只会选取其中一个结果供所有线程使用。

如果能确定初始化和后续访问都发生在同一线程，可以使用 `LazyThreadSafetyMode.NONE`。该模式不提供线程安全保证，也没有相应的同步开销。

### 可观察属性 {id=observable-properties}

[`Delegates.observable()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.properties/-delegates/observable.html) 接收两个参数，分别是初始值和处理变更的回调函数。

每次赋值**完成后**都会调用回调函数，并依次传入属性本身、旧值和新值。

```kotlin
import kotlin.properties.Delegates

class User {
    var name: String by Delegates.observable("<no name>") {
        prop, old, new ->
        println("$old -> $new")
    }
}

fun main() {
    val user = User()
    user.name = "first"
    user.name = "second"
}
```
{kotlin-runnable="true"}

如果希望在赋值之前检查新值，并在必要时拒绝这次赋值，请改用 [`vetoable()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.properties/-delegates/vetoable.html)。它会在写入新值之前调用回调函数。如果回调返回 `false`，属性就保留原值。

## 委托给另一个属性

可以将一个属性的 getter 和 setter 委托给另一个属性。顶层属性、成员属性和扩展属性都可以使用这种写法。作为委托的属性可以是以下几种。
* 顶层属性
* 同一类的成员或扩展属性
* 另一个类的成员或扩展属性

使用 `::` 创建指向目标属性的引用，例如 `this::delegate` 或 `MyClass::delegate`。

```kotlin
var topLevelInt: Int = 0
class ClassWithDelegate(val anotherClassInt: Int)

class MyClass(var memberInt: Int, val anotherClassInstance: ClassWithDelegate) {
    var delegatedToMember: Int by this::memberInt
    var delegatedToTopLevel: Int by ::topLevelInt
    
    val delegatedToAnotherClass: Int by anotherClassInstance::anotherClassInt
}
var MyClass.extDelegated: Int by ::topLevelInt
```

这种方式尤其适合在保持向后兼容的同时重命名属性。先引入新属性，再用 `@Deprecated` 标注旧属性，并将旧属性委托给新属性。

```kotlin
class MyClass {
   var newName: Int = 0
   @Deprecated("Use 'newName' instead", ReplaceWith("newName"))
   var oldName: Int by this::newName
}
fun main() {
   val myClass = MyClass()
   // Notification: 'oldName: Int' is deprecated.
   // Use 'newName' instead
   myClass.oldName = 42
   println(myClass.newName) // 42
}
```
{kotlin-runnable="true" kotlin-min-compiler-version="1.4"}

## 将属性存储在映射中

解析 JSON 或处理动态数据时，常常需要将属性值保存在映射中。这时可以直接用映射实例作为委托对象。

```kotlin
class User(val map: Map<String, Any?>) {
    val name: String by map
    val age: Int     by map
}
```

这里的构造函数接收一个映射。

```kotlin
val user = User(mapOf(
    "name" to "John Doe",
    "age"  to 25
))
```

访问委托属性时，会用属性名作为字符串键在映射中查找对应的值。

```kotlin
class User(val map: Map<String, Any?>) {
    val name: String by map
    val age: Int     by map
}

fun main() {
    val user = User(mapOf(
        "name" to "John Doe",
        "age"  to 25
    ))
//sampleStart
    println(user.name) // 输出 "John Doe"
    println(user.age)  // 输出 25
//sampleEnd
}
```
{kotlin-runnable="true"}

如果将只读的 `Map` 换成 `MutableMap`，还可以把 `var` 属性委托给它。

```kotlin
class MutableUser(val map: MutableMap<String, Any?>) {
    var name: String by map
    var age: Int     by map
}
```

## 局部委托属性 {id=local-delegated-properties}

局部变量也可以使用委托。例如，可以让局部变量延迟初始化。

```kotlin
fun example(computeFoo: () -> Foo) {
    val memoizedFoo by lazy(computeFoo)

    if (someCondition && memoizedFoo.isValid()) {
        memoizedFoo.doSomething()
    }
}
```

`memoizedFoo` 只在首次访问时求值。如果 `someCondition` 为 `false`，就不会计算它的值。

## 属性委托要求 {id=property-delegate-requirements}

对于**只读**属性（`val`），委托必须提供运算符函数 `getValue()`，参数要求如下。

* `thisRef` 的类型必须是属性所属对象的类型或其超类型。对于扩展属性，以扩展接收者的类型为准。
* `property` 必须是 `KProperty<*>` 类型或其超类型。

`getValue()` 的返回类型必须是属性类型或其子类型。

```kotlin
class Resource

class Owner {
    val valResource: Resource by ResourceDelegate()
}

class ResourceDelegate {
    operator fun getValue(thisRef: Owner, property: KProperty<*>): Resource {
        return Resource()
    }
}
```

对于**可变**属性（`var`），委托还必须提供运算符函数 `setValue()`，参数要求如下。

* `thisRef` 的类型必须是属性所属对象的类型或其超类型。对于扩展属性，以扩展接收者的类型为准。
* `property` 必须是 `KProperty<*>` 类型或其超类型。
* `value` 的类型必须是属性类型或其超类型。

```kotlin
class Resource

class Owner {
    var varResource: Resource by ResourceDelegate()
}

class ResourceDelegate(private var resource: Resource = Resource()) {
    operator fun getValue(thisRef: Owner, property: KProperty<*>): Resource {
        return resource
    }
    operator fun setValue(thisRef: Owner, property: KProperty<*>, value: Any?) {
        if (value is Resource) {
            resource = value
        }
    }
}
```

`getValue()` 和 `setValue()` 既可以是委托类的成员函数，也可以是扩展函数。如果现有的类没有提供这些函数，可以通过扩展函数补充。两者都需要用 `operator` 关键字标记。

可以通过实现标准库的 `ReadOnlyProperty` 或 `ReadWriteProperty` 接口，用匿名对象创建委托，省去单独声明类的工作。`ReadOnlyProperty` 声明了 `getValue()`。`ReadWriteProperty` 继承这个接口，并增加了 `setValue()`。因此，需要 `ReadOnlyProperty` 的地方也可以传入 `ReadWriteProperty`。

```kotlin
fun resourceDelegate(resource: Resource = Resource()): ReadWriteProperty<Any?, Resource> =
    object : ReadWriteProperty<Any?, Resource> {
        var curValue = resource 
        override fun getValue(thisRef: Any?, property: KProperty<*>): Resource = curValue
        override fun setValue(thisRef: Any?, property: KProperty<*>, value: Resource) {
            curValue = value
        }
    }

val readOnlyResource: Resource by resourceDelegate()  // ReadWriteProperty as val
var readWriteResource: Resource by resourceDelegate()
```

## 委托属性的编译规则 {id=translation-rules-for-delegated-properties}

对于某些委托属性，Kotlin 编译器会生成一个辅助属性来保存委托对象。

> 作为一项优化，编译器[在某些情况下会省略辅助属性](#optimized-cases-for-delegated-properties)。
> 具体示例见[委托给另一个属性时的编译规则](#translation-rules-when-delegating-to-another-property)。
>
{style="note"}

例如，编译器会为 `prop` 生成隐藏的辅助属性 `prop$delegate`。`prop` 的访问器将读写操作转发给其中保存的委托对象。

```kotlin
class C {
    var prop: Type by MyDelegate()
}

// 编译器生成的代码如下：
class C {
    private val prop$delegate = MyDelegate()
    var prop: Type
        get() = prop$delegate.getValue(this, this::prop)
        set(value: Type) = prop$delegate.setValue(this, this::prop, value)
}
```

编译器通过实参传入与 `prop` 有关的信息。第一个实参 `this` 指向类 `C` 的当前实例，第二个实参 `this::prop` 是描述 `prop` 本身的 `KProperty` 反射对象。

### 编译器可以优化的情形 {id=optimized-cases-for-delegated-properties}

当委托属于以下几种情况时，编译器可以省略 `$delegate` 字段。

* 属性引用：

  ```kotlin
  class C<Type> {
      private var impl: Type = ...
      var prop: Type by ::impl
  }
  ```

* 具名对象：

  ```kotlin
  object NamedObject {
      operator fun getValue(thisRef: Any?, property: KProperty<*>): String = ...
  }

  val s: String by NamedObject
  ```

* 同一模块中具有幕后字段、使用默认 getter 且不可重写的 `val` 属性：

  ```kotlin
  val impl: ReadOnlyProperty<Any?, String> = ...

  class A {
      val s: String by impl
  }
  ```

* 常量表达式、枚举常量、`this` 或 `null`。下面以 `this` 为例：

  ```kotlin
  class A {
      operator fun getValue(thisRef: Any?, property: KProperty<*>) ...

      val s by this
  }
  ```

### 委托给另一个属性时的编译规则 {id=translation-rules-when-delegating-to-another-property}

将一个属性委托给另一个属性时，Kotlin 编译器会直接访问引用的目标属性，省去 `prop$delegate` 字段，从而节约内存。

例如，考虑以下代码：

```kotlin
class C<Type> {
    private var impl: Type = ...
    var prop: Type by ::impl
}
```

`prop` 的访问器直接读写 `impl`，跳过了 `getValue()` 和 `setValue()` 运算符函数，因此无需为这些调用创建 `KProperty` 引用对象。

对于上面的声明，编译器生成的代码相当于：

```kotlin
class C<Type> {
    private var impl: Type = ...

    var prop: Type
        get() = impl
        set(value) {
            impl = value
        }
    
    fun getProp$delegate(): Type = impl // 这个方法只对反射有用
}
```

## 提供委托

通过定义 `provideDelegate` 运算符，可以自定义创建属性委托的过程。如果 `by` 右侧的对象提供了 `provideDelegate` 成员函数或扩展函数，Kotlin 就会调用它来创建实际的委托对象。

`provideDelegate` 的一个典型用途是在属性初始化时检查声明是否符合要求。

例如，可以在绑定委托之前检查属性名称。

```kotlin
class ResourceDelegate<T> : ReadOnlyProperty<MyUI, T> {
    override fun getValue(thisRef: MyUI, property: KProperty<*>): T { ... }
}
    
class ResourceLoader<T>(id: ResourceID<T>) {
    operator fun provideDelegate(
            thisRef: MyUI,
            prop: KProperty<*>
    ): ReadOnlyProperty<MyUI, T> {
        checkProperty(thisRef, prop.name)
        // 创建委托
        return ResourceDelegate()
    }

    private fun checkProperty(thisRef: MyUI, name: String) { ... }
}

class MyUI {
    fun <T> bindResource(id: ResourceID<T>): ResourceLoader<T> { ... }

    val image by bindResource(ResourceID.image_id)
    val text by bindResource(ResourceID.text_id)
}
```

`provideDelegate` 的参数与 `getValue()` 相同。

* `thisRef` 接收要绑定委托的对象。对于顶层属性或扩展属性，绑定时传入的是 `null`，因此相应的参数类型必须允许接收 `null`。
* `property` 必须是 `KProperty<*>` 类型或其超类型。

创建 `MyUI` 实例时，每个使用这种委托的属性都会调用一次 `provideDelegate`，立即完成必要的校验。

如果无法在属性绑定委托时进行检查，就得在每处调用时显式传入属性名。

```kotlin
// 没有"provideDelegate"功能时检查属性名称
class MyUI {
    val image by bindResource(ResourceID.image_id, "image")
    val text by bindResource(ResourceID.text_id, "text")
}

fun <T> MyUI.bindResource(
        id: ResourceID<T>,
        propertyName: String
): ReadOnlyProperty<MyUI, T> {
    checkProperty(this, propertyName)
    // 创建委托
}
```

编译器会生成调用 `provideDelegate` 的代码来初始化辅助属性 `prop$delegate`。对比下面为 `val prop: Type by MyDelegate()` 生成的代码与之前未定义 `provideDelegate` 时生成的代码。

```kotlin
class C {
    var prop: Type by MyDelegate()
}

// 编译器生成的代码 
// 当'provideDelegate'函数可用时：
class C {
    // 调用 "provideDelegate" 来创建额外的 "delegate" 属性
    private val prop$delegate = MyDelegate().provideDelegate(this, this::prop)
    var prop: Type
        get() = prop$delegate.getValue(this, this::prop)
        set(value: Type) = prop$delegate.setValue(this, this::prop, value)
}
```

`provideDelegate` 只影响辅助属性的创建，不会改变生成的 getter 或 setter 的逻辑。

可以使用标准库中的 `PropertyDelegateProvider` 接口创建委托提供者，无需单独声明新类。

```kotlin
val provider = PropertyDelegateProvider { thisRef: Any?, property ->
    ReadOnlyProperty<Any?, Int> {_, property -> 42 }
}
val delegate: Int by provider
```
