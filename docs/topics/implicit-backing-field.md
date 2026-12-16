# 什么是隐式幕后字段

普通属性只要有一个访问器使用默认实现，或者自定义访问器使用了 `field`，编译器就会为它生成存储值的**幕后字段**。这种由编译器自动生成的字段称为隐式幕后字段。

```kotlin
class Counter {
    var value: Int = 0
        set(newValue) {
            if (newValue >= 0) {
                field = newValue
            }
        }

    val doubled: Int
        get() = value * 2
}
```

`value` 的默认 getter 读取幕后字段，自定义 setter 通过 `field` 更新该字段。如果在 setter 中写成 `value = newValue`，就会再次调用同一个 setter。`doubled` 每次都根据 `value` 计算结果，因此不需要自己的幕后字段。

## 幕后属性与显式幕后字段

下面的 `_items` 是单独声明的私有[幕后属性](properties.md#backing-properties)。它有自己的隐式幕后字段。公开属性 `items` 只提供只读视图，自身没有幕后字段。

```kotlin
class Catalog {
    private val _items = mutableListOf<String>()
    val items: List<String>
        get() = _items

    fun add(item: String) {
        _items.add(item)
    }
}
```

也可以直接在 `items` 的声明中指定[显式幕后字段](properties.md#explicit-backing-fields)的类型。这样，类内部可以修改列表，调用方通过 `items` 访问时只能使用 `List` 接口。

```kotlin
class Catalog {
    val items: List<String>
        field: MutableList<String> = mutableListOf()

    fun add(item: String) {
        items.add(item)
    }
}
```
