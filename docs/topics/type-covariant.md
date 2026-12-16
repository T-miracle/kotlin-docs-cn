# 什么是类型协变

假设 `Cat` 是 `Animal` 的子类型。如果 `Box<Cat>` 也是 `Box<Animal>` 的子类型，就说 `Box` 对它的类型参数是**协变**的。

Kotlin 的只读列表 `List<out E>` 就是一个例子。`out` 表示类型参数 `E` 协变，因此可以把猫的列表传给需要动物列表的函数。

```kotlin
open class Animal
class Cat : Animal()
class Dog : Animal()

fun firstAnimal(animals: List<Animal>): Animal = animals.first()

val cats: List<Cat> = listOf(Cat())
val animal: Animal = firstAnimal(cats)
```

如果函数接收的是 `MutableList<Animal>`，它就能向列表中添加 `Dog`。为了避免猫的列表中出现狗，Kotlin 禁止把 `MutableList<Cat>` 当作 `MutableList<Animal>` 使用。`MutableList<E>` 对 `E` 是**不变**的。
