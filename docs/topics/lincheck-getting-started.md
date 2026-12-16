[//]: # (title: Lincheck 入门)
[//]: # (description: 本快速入门指南将带你配置 Lincheck、编写第一批 Lincheck 测试并解读测试报告。)

本快速入门指南将带你配置 Lincheck、编写第一批 Lincheck 测试，
并解读测试报告。

你将完成以下任务。
* 创建 IntelliJ IDEA 项目并安装 Lincheck。
* 编写第一个并发测试，使用 Lincheck 运行它。
* 创建并发数据结构，了解 Lincheck 提供的两种测试策略并运行测试。

## 创建项目 {id=create-a-project}

在 IntelliJ IDEA 中打开已有的 Kotlin 项目，或
[创建新项目](https://kotlinlang.org/docs/jvm-get-started.html)。

## 添加依赖项 {id=add-dependencies}

要在项目中使用 Lincheck，请在构建配置中添加相应的依赖项。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
// build.gradle.kts
repositories {
    mavenCentral()
}

dependencies {
    testImplementation("org.jetbrains.lincheck:lincheck:%lincheckVersion%")
    testImplementation(kotlin("test"))
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
// build.gradle
repositories {
    mavenCentral()
}

dependencies {
    testImplementation "org.jetbrains.lincheck:lincheck:%lincheckVersion%"
    testImplementation "org.jetbrains.kotlin:kotlin-test"
}
```

</tab>
<tab title="Maven" group-key="maven">

```xml
<!-- pom.xml -->
<project>
    <dependencies>
         <dependency>
             <groupId>org.jetbrains.lincheck</groupId>
             <artifactId>lincheck</artifactId>
             <version>%lincheckVersion%</version>
             <scope>test</scope>
         </dependency>
         <dependency>
             <groupId>org.jetbrains.kotlin</groupId>
             <artifactId>kotlin-test</artifactId>
             <scope>test</scope>
         </dependency>
    </dependencies>
    ...
</project>
```

</tab>
</tabs>

## 编写第一个测试 {id=write-your-first-test}

要编写基本的并发测试，请创建一个测试函数，说明每个线程应执行的操作，
并用断言说明预期结果。Lincheck 会通过
[模型检查](lincheck-testing-strategies.md#model-checking)探索程序中各种可能的线程交错执行方式，
若发现异常行为，就会生成错误报告。

1. 在 `src/test` 目录中创建 `CounterTest.kt` 文件。
2. 从 `org.jetbrains.lincheck`、`kotlin.test` 和 `kotlin.concurrent` 包导入所需的声明。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterTest.kt" include-lines="3-5" }

3. 编写测试，创建一个变量和两个操作该变量的线程。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterTest.kt" include-symbol="CounterTest" }

4. 运行测试。Lincheck 会生成报告，给出一种导致错误的线程交错执行顺序。

    > 安装 [Lincheck 插件](https://plugins.jetbrains.com/plugin/24171-lincheck)后，
    > 可以直观地查看导致错误的执行轨迹。
    >
    {style="note"}

    ```text
    | ------------------------------------------------------------------------------- |
    |                   Main Thread                   |   Thread 1    |   Thread 2    |
    | ------------------------------------------------------------------------------- |
    | thread(block = Lambda#2): Thread#1              |               |               |
    | thread(block = Lambda#3): Thread#2              |               |               |
    | switch (reason: waiting for Thread 1 to finish) |               |               |
    |                                                 |               | run()         |
    |                                                 |               |   counter ➜ 0 |
    |                                                 |               |   switch      |
    |                                                 | run()         |               |
    |                                                 |   counter ➜ 0 |               |
    |                                                 |   counter = 1 |               |
    |                                                 |               |   counter = 1 |
    | Thread#1.join()                                 |               |               |
    | Thread#2.join()                                 |               |               |
    | counter.element ➜ 1                             |               |               |
    | assertEquals(2, 1): threw AssertionFailedError  |               |               |
    | ------------------------------------------------------------------------------- |
    ```

    Lincheck 找到了一种线程交错执行顺序，其中一次自增操作覆盖了另一次对 `counter` 的更新。
    <deflist collapsible="true">
        <def title="逐步解读报告" default-state="collapsed">
        <list type="decimal">
            <li>在线程 2 中，JVM 读取 <code>counter</code> 的初始值。</li>
            <li>执行权从线程 2 切换到线程 1。</li>
            <li>在线程 1 中，JVM 将计数器加一。整个自增操作未被中断，
                 它依次读取变量的值、将值加一，
                 然后把新值写回变量。</li>
            <li>执行权切换回线程 2。</li>
            <li>在线程 2 中，JVM 将第 1 步读取的值加一，然后将结果写入
                 <code>counter</code> 变量。</li>
            </list>
            </def>
    </deflist>

## 为数据结构编写测试 {id=write-a-test-for-a-data-structure}

除了基本的并发测试，Lincheck 还支持用[声明式方式](lincheck-how-to-test-data-structures.md)
测试并发数据结构。

使用 Lincheck 测试数据结构时，只需声明数据结构的并发方法和一个测试函数。
Lincheck 会生成并运行随机并发场景，并在出错时提供报告。

在本节中，你将测试一个简单的计数器。

1. 在 `src/test` 目录中创建 `CounterStructureTest.kt` 文件。
2. 导入 Lincheck 及其 `datastructures` 包和 `kotlin.test` 包中的相关声明。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterStructureTest.kt" include-lines="3,5-6" }

3. 创建 `Counter` 数据结构。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterStructureTest.kt" include-symbol="Counter" }

4. 创建 `CounterStructureTest` 类，设置数据结构的初始状态，
   用 `@Operation` 注解标记它的并发操作。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterStructureTest.kt" include-lines="15-22,37" }

5. 在 `CounterStructureTest` 类中声明一个调用 `Lincheck.runConcurrentTest()` 的测试函数。

   ```kotlin
   ```
   { src="kotlinx-lincheck/CounterStructureTest.kt" include-symbol="CounterStructureTest.test" }

6. 运行测试。如果 Lincheck 检测到异常行为，就会报告暴露该缺陷的并发场景。

    ```text
    | ------------------- |
    | Thread 1 | Thread 2 |
    | ------------------- |
    | inc(): 1 | inc(): 1 |
    | ------------------- |
    ```

## 下一步 {id=what-s-next}

了解 Lincheck 如何[以声明式方式测试并发数据结构](lincheck-how-to-test-data-structures.md)。
