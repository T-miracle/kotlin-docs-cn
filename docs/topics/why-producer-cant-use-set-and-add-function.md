# 为什么 List&lt;? extends Foo&gt; 不能调用 add() 或 set() 方法

在 Java 中，`List<? extends Foo>` 表示元素类型为某个未知类型的列表。这个类型可能是 `Foo`，也可能是它的某个子类型。读取元素时，可以安全地把它当作 `Foo`。写入时，编译器需要确定要写入的值符合列表实际的元素类型。

假设 `Cat` 和 `Dog` 都继承自 `Foo`。下面的 `animals` 实际引用的是猫的列表。

```java
List<Cat> cats = new ArrayList<>();
cats.add(new Cat());
List<? extends Foo> animals = cats;

Foo first = animals.get(0);
// animals.add(new Dog());    // 编译错误
// animals.set(0, new Cat()); // 编译错误
```

即使写入一只猫，编译器也会拒绝。仅凭 `animals` 的声明，它无法排除列表元素类型为 `Dog` 的可能性。

这个限制只涉及类型安全。编译器仍允许调用 `clear()`，也允许向 `add()` 或 `set()` 传入 `null`。具体列表实现可能不支持修改或不接受 `null`。

如果需要写入任意 `Foo` 实例，可以将参数声明为 `List<? super Foo>`。此时读出的元素只能保证是 `Object`。
