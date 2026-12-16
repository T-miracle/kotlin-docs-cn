[//]: # (title: SAM-with-receiver 编译器插件)

*sam-with-receiver* 编译器插件会将带有指定注解的 Java 单一抽象方法（SAM）接口的方法的第一个形参转换为 Kotlin 中的接收者。仅当通过 Kotlin lambda 表达式传递 SAM 接口实例时，才会进行这一转换。SAM 适配器和 SAM 构造函数都支持此转换，详情请参阅 [SAM 转换](java-interop.md#sam-conversions)。

例如：

```java
public @interface SamWithReceiver {}

@SamWithReceiver
public interface TaskRunner {
    void run(Task task);
}
```

```kotlin
fun test(context: TaskContext) {
    val runner = TaskRunner {
        // Here 'this' is an instance of 'Task'

        println("$name is started")
        context.executeTask(this)
        println("$name is finished")
    }
}
```

## Gradle

用法与 [`all-open`](all-open-plugin.md) 和 [`no-arg`](no-arg-plugin.md) 类似。不过，sam-with-receiver 没有内置预设，需要自行指定应特殊处理的注解列表。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    kotlin("plugin.sam.with.receiver") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id "org.jetbrains.kotlin.plugin.sam.with.receiver" version "%kotlinVersion%"
}
```

</tab>
</tabs>

然后指定 sam-with-receiver 要处理的注解列表：

```groovy
samWithReceiver {
    annotation("com.my.SamWithReceiver")
}
```

## Maven

```xml
<plugin>
    <artifactId>kotlin-maven-plugin</artifactId>
    <groupId>org.jetbrains.kotlin</groupId>
    <version>${kotlin.version}</version>

    <configuration>
        <compilerPlugins>
            <plugin>sam-with-receiver</plugin>
        </compilerPlugins>

        <pluginOptions>
            <option>
                sam-with-receiver:annotation=com.my.SamWithReceiver
            </option>
        </pluginOptions>
    </configuration>

    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-sam-with-receiver</artifactId>
            <version>${kotlin.version}</version>
        </dependency>
    </dependencies>
</plugin>
```

## 命令行编译器 {id=command-line-compiler}

将插件的 JAR 文件加入编译器插件类路径，并指定 sam-with-receiver 要处理的注解列表：

```bash
-Xplugin=$KOTLIN_HOME/lib/sam-with-receiver-compiler-plugin.jar
-P plugin:org.jetbrains.kotlin.samWithReceiver:annotation=com.my.SamWithReceiver
```
