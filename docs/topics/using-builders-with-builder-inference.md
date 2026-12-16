[//]: # (title: 在泛型构建器中使用构建器推断)

Kotlin 支持**构建器类型推断**（简称构建器推断）。调用泛型构建器时，编译器可以分析传入的 Lambda 表达式，根据其中各次调用提供的类型信息推断构建器的类型实参。

以 [`buildMap()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-map.html) 为例：

```kotlin
fun addEntryToMap(baseMap: Map<String, Number>, additionalEntry: Pair<String, Int>?) {
   val myMap = buildMap {
       putAll(baseMap)
       if (additionalEntry != null) {
           put(additionalEntry.first, additionalEntry.second)
       }
   }
}
```

在这个例子中，常规类型推断所需的信息不足。借助构建器推断，编译器可以分析 Lambda 中的 `putAll()` 和 `put()` 调用，推断出 `buildMap()` 的两个类型实参分别为 `String` 和 `Number`，因此你可以省略它们。

## 编写你自己的构建器 {id=writing-your-own-builders}

### 启用构建器推断的要求 {id=requirements-for-enabling-builder-inference}

> 在 Kotlin 1.7.0 之前，启用构建器函数的构建器推断需要 `-Xenable-builder-inference` 编译器选项。
> 从 Kotlin 1.7.0 起，该选项默认启用。
>
{style="note"}

要让自定义构建器支持构建器推断，请将接收 Lambda 的形参声明为带接收者的函数类型。
接收者类型还有两个要求：

1. 接收者类型必须用到待推断的类型实参。例如：
   ```kotlin
   fun <V> buildList(builder: MutableList<V>.() -> Unit) { ... }
   ```

 > 目前还不支持直接将类型形参用作接收者类型，例如 `fun <T> myBuilder(builder: T.() -> Unit)`。
   >
   {style="note"}

2. 接收者必须提供公开的成员或扩展，且其签名中必须用到相应的类型形参。例如：
   ```kotlin
   class ItemHolder<T> {
       private val items = mutableListOf<T>()

       fun addItem(x: T) {
           items.add(x)
       }

       fun getLastItem(): T? = items.lastOrNull()
   }
   
   fun <T> ItemHolder<T>.addAllItems(xs: List<T>) {
       xs.forEach { addItem(it) }
   }

   fun <T> itemHolderBuilder(builder: ItemHolder<T>.() -> Unit): ItemHolder<T> = 
       ItemHolder<T>().apply(builder)

   fun test(s: String) {
       val itemHolder1 = itemHolderBuilder { // itemHolder1 的类型是 ItemHolder<String>
           addItem(s)
       }
       val itemHolder2 = itemHolderBuilder { // itemHolder2 的类型是 ItemHolder<String>
           addAllItems(listOf(s)) 
       }
       val itemHolder3 = itemHolderBuilder { // itemHolder3 的类型是 ItemHolder<String?>
           val lastItem: String? = getLastItem()
           // ...
       }
   }
   ```

### 支持的功能 {id=supported-features}

构建器推断支持以下功能：

* 推断多个类型实参
  ```kotlin
  fun <K, V> myBuilder(builder: MutableMap<K, V>.() -> Unit): Map<K, V> { ... }
  ```
* 在一次调用中为多个构建器 Lambda 推断类型实参，即使这些类型相互依赖
  ```kotlin
  fun <K, V> myBuilder(
      listBuilder: MutableList<V>.() -> Unit,
      mapBuilder: MutableMap<K, V>.() -> Unit
  ): Pair<List<V>, Map<K, V>> =
      mutableListOf<V>().apply(listBuilder) to mutableMapOf<K, V>().apply(mapBuilder)
  
  fun main() {
      val result = myBuilder(
          { add(1) },
          { put("key", 2) }
      )
      // result 的类型是 Pair<List<Int>, Map<String, Int>>
  }
  ```
* 当类型形参用作 Lambda 的参数类型或返回类型时，推断对应的类型实参
  ```kotlin
  fun <K, V> myBuilder1(
      mapBuilder: MutableMap<K, V>.() -> K
  ): Map<K, V> = mutableMapOf<K, V>().apply { mapBuilder() }
  
  fun <K, V> myBuilder2(
      mapBuilder: MutableMap<K, V>.(K) -> Unit
  ): Map<K, V> = mutableMapOf<K, V>().apply { mapBuilder(2 as K) }
  
  fun main() {
      // result1 的类型被推断为 Map<Long, String>
      val result1 = myBuilder1 {
          put(1L, "value")
          2
      }
      val result2 = myBuilder2 {
          put(1, "value 1")
          // 你可以将 `it` 用作“推迟类型变量”类型
          // 详情见下节
          put(it, "value 2")
      }
  }
  ```

## 构建器推断的工作原理 {id=how-builder-inference-works}

### 推迟类型变量 {id=postponed-type-variables}

在分析构建器 Lambda 时，如果编译器暂时无法确定某个类型实参，就会用**推迟类型变量**（postponed type variable）代替它。编译器会根据这个变量的使用方式收集类型约束。

考虑 [`buildList()`](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.collections/build-list.html) 的这个示例：

```kotlin
val result = buildList {
    val x = get(0)
}
```

`get()` 返回 `E` 类型的值。由于此时尚未确定 `E`，编译器用推迟类型变量表示 `x` 的类型。

每当某个表达式将推迟类型变量与具体类型联系起来时，编译器就会记录相应的约束。分析结束后，编译器根据这些约束推断类型实参。例如：

```kotlin
val result = buildList {
    val x = get(0)
    val y: String = x
} // result 的类型被推断为 List<String>
```

将 `x` 赋给 `String` 类型的变量，意味着 `x` 的类型必须是 `String` 的子类型。这是构建器 Lambda 的最后一条语句。分析至此结束，编译器将 `E` 推断为 `String`。

即使接收者的类型仍由推迟类型变量表示，也始终可以调用 `equals()`、`hashCode()` 和 `toString()`。

### 哪些信息会影响构建器推断？ {id=contributing-to-builder-inference-results}

编译器可以从以下操作中收集类型信息：

* 调用 Lambda 接收者的方法，向类型由类型形参指定的参数传值
  ```kotlin
  val result = buildList {
      // 类型实参根据传递的 "value" 参数被推断为 String
      add("value")
  } // result 的类型被推断为 List<String>
  ```
* 为返回类型是类型形参的调用指定预期类型
  ```kotlin
  val result = buildList {
      // 类型实参数根据预期类型被推断为 Float
      val x: Float = get(0)
  } // result 的类型是 List<Float>
  ```
  ```kotlin
  class Foo<T> {
      val items = mutableListOf<T>()
  }

  fun <K> myBuilder(builder: Foo<K>.() -> Unit): Foo<K> = Foo<K>().apply(builder)

  fun main() {
      val result = myBuilder {
          val x: List<CharSequence> = items
          // ...
      } // result 的类型是 Foo<CharSequence>
  }
  ```
* 将类型尚未确定的值传给要求具体类型的方法
  ```kotlin
  fun takeMyLong(x: Long) { ... }

  fun String.isMoreThan3() = length > 3

  fun takeListOfStrings(x: List<String>) { ... }

  fun main() {
      val result1 = buildList {
          val x = get(0)
          takeMyLong(x)
      } // result1 的类型被推断为 List<Long>

      val result2 = buildList {
          val x = get(0)
          val isLong = x.isMoreThan3()
          // ...
      } // result2 的类型被推断为 List<String>
  
      val result3 = buildList {
          takeListOfStrings(this)
      } // result3 的类型被推断为 List<String>
  }
  ```
* 获取 Lambda 接收者成员的可调用引用
  ```kotlin
  fun main() {
      val result = buildList {
          val x: KFunction1<Int, Float> = ::get
      } // result 的类型被推断为 List<Float>
  }
  ```
  ```kotlin
  fun takeFunction(x: KFunction1<Int, Float>) { ... }

  fun main() {
      val result = buildList {
          takeFunction(::get)
      } // result 的类型被推断为 List<Float>
  }
  ```

分析结束时，编译器会综合所有收集到的类型信息，尝试推断出最终类型。例如：

```kotlin
val result = buildList { // 推断推迟类型变量 E
    // 认为 E 是 Number 或其子类型
    val n: Number? = getOrNull(0)
    // 认为 E 是 Int 或其超类型
    add(1)
    // E 被推断为 Int
} // result 的类型为 List<Int>
```

编译器选择满足所有约束的最具体类型。如果约束相互矛盾，找不到这样的类型，编译器就会报错。

只有当常规类型推断无法确定类型实参时，Kotlin 编译器才会使用构建器推断。如果在构建器 Lambda 外部提供了足够的类型信息，就无需再分析其内部调用来推断类型实参。例如：

```kotlin
fun someMap() = mutableMapOf<CharSequence, String>()

fun <E> MutableMap<E, String>.f(x: MutableMap<E, String>) { ... }

fun main() {
    val x: Map<in String, String> = buildMap {
        put("", "")
        f(someMap()) // 类型不匹配（要求 String，找到 CharSequence）
    }
}
```

这里，`x` 的声明在 Lambda 外部指定了结果的预期类型 `Map<in String, String>`。编译器在分析 Lambda 内的语句前就已将构建器接收者的键类型确定为 `String`。而 `someMap()` 返回的可变映射以 `CharSequence` 为键，因此调用 `f()` 时会出现类型不匹配。
