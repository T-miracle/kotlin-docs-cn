[//]: # (title: 在 Kotlin/JVM 中读取标准输入)

> Java 的 `Scanner` 读取数据相对较慢。如果不需要它提供的分词或格式解析等功能，通常建议使用 Kotlin 的 `readln()` 函数[读取标准输入](basic-syntax.md#read-from-the-standard-input)。
>
{style="note"}

在 Java 中，可以使用 `Scanner` 类读取标准输入。在 Kotlin/JVM 中，既可以继续使用 Java 的 `Scanner`，也可以使用 Kotlin 标准库提供的 `readln()` 函数。

## 使用 Java Scanner 读取标准输入 {id=read-from-the-standard-input-with-java-scanner}

Java 通常通过 `System.in` 访问标准输入。导入 `Scanner` 类并创建实例后，就可以用 `nextLine()` 读取一行文本，用 `nextInt()` 读取整数。

```java
// Java 实现
import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        // 读取一行输入。例如：Hi there!
        System.out.print("Enter a line: ");
        String line = scanner.nextLine();
        System.out.println("You entered: " + line);
        // 打印：You entered: Hi there!

        // 读取一个整数。例如：08081990
        System.out.print("Enter an integer: ");
        int number = scanner.nextInt();
        System.out.println("You entered: " + number);
        // 打印：You entered: 08081990

        scanner.close();
    }
}
```

### 在 Kotlin 中使用 Java Scanner {id=use-java-scanner-in-kotlin}

借助 Kotlin 与 Java 的互操作能力，你可以在 Kotlin/JVM 代码中直接使用 Java 的 `Scanner`。

导入 `Scanner` 类，将标准输入流 `System.in` 传给它的构造函数。然后根据需要选择[读取方法](https://docs.oracle.com/javase/8/docs/api/java/util/Scanner.html)。例如，`nextLine()` 读取当前行剩余的文本，`next()` 读取下一个标记，`nextInt()` 将下一个标记解析为整数。

```kotlin
// 导入 Java Scanner
import java.util.Scanner

fun main() {
    // 初始化 Scanner
    val scanner = Scanner(System.`in`)

    // 读取一整行字符串。例如："Hello, Kotlin"
    val line = scanner.nextLine()
    print(line)
    // Hello, Kotlin

    // 读取一个字符串。例如："Hello"
    val string = scanner.next()
    print(string)
    // Hello

    // 读取一个数字。例如：123
    val num = scanner.nextInt()
    print(num)
    // 123
}
```

下面几个方法在使用 `Scanner` 时也很有用。

* `hasNext()` 检查是否还有下一个标记。有则返回 `true`，否则返回 `false`。等待输入时，这个方法可能会阻塞。

* `useDelimiter()` 设置用于分隔标记的模式。默认情况下，`Scanner` 按空白字符分隔输入。调用 `useDelimiter(",")` 后，会改用逗号分隔。

* `close()` 关闭 `Scanner`。如果底层输入源支持关闭，它也会一并关闭。

> 使用完 `Scanner` 后应释放资源。注意，关闭用 `System.in` 创建的 `Scanner` 也会关闭标准输入流。如果程序后续还需要读取标准输入，请等到读取全部完成后再关闭。
>
{style="note"}

## 使用 `readln()` 读取标准输入 {id=read-from-the-standard-input-with-readln}

在 Kotlin 中，按行读取标准输入最简单的方式是调用 `readln()`。它读取一行文本，返回不含行尾换行符的字符串。

```kotlin
// 读取一个字符串。例如：Charlotte
val name = readln()

// 读取一个字符串并将其转换为整数。例如：43
val age = readln().toInt()

println("Hello, $name! You are $age years old.")
// 打印：Hello, Charlotte! You are 43 years old.
```

详见[读取标准输入](read-standard-input.md)。
