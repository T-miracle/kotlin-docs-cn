[//]: # (title: 编译器插件)

<snippet id="compiler-plugin-description">
编译器插件可以接入编译流程，在编译期间分析或更改代码，无需修改编译器本身。例如，插件可以为代码添加注解或生成新代码，使其兼容其他框架或 API。
</snippet>

本页介绍现有的 Kotlin 编译器插件，以及当它们都无法满足需求时可以采用的方法。

Kotlin 团队维护以下编译器插件：

| 插件 | 说明 |
|------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| [All-open](all-open-plugin.md) | 自动将带有指定注解的类及其成员设为 `open`，让框架能够在运行时扩展它们。 |
| [AtomicFU](https://github.com/Kotlin/kotlinx-atomicfu) | 将原子操作转换为高效的平台专用实现，支持无锁并发。 |
| [DataFrame](https://kotlin.github.io/dataframe/compiler-plugin.html) | 生成带有类型信息的 API，让你以符合 Kotlin 习惯的方式安全地操作 [`DataFrame`](https://kotlin.github.io/dataframe/home.html)。 |
| [JPA](kotlin-jpa-plugin.md) | 封装 `all-open` 和 `no-arg`，将带有 JPA 注解的实体类设为 `open`，并为其生成无参构造函数。 |
| [`js-plain-objects`](https://github.com/JetBrains/kotlin/tree/master/plugins/js-plain-objects) | 将 Kotlin 类暴露为普通 JavaScript 对象，改善与 JS 工具和库的互操作性。 |
| [`jvm-abi-gen`](https://github.com/JetBrains/kotlin/tree/master/plugins/jvm-abi-gen) | 生成应用程序二进制接口（ABI）JAR 文件。 |
| [kapt](kapt.md) | 针对 Kotlin 代码运行 Java 注解处理器并生成额外的源文件。 |
| [Lombok](lombok.md) | 使 Kotlin 代码能够识别和使用 Java 源码中的 Lombok 注解生成的代码。 |
| [`no-arg`](no-arg-plugin.md) | 为带有指定注解的类生成无参构造函数，以满足某些框架的要求。 |
| [Power-assert](power-assert.md) | 断言失败时，显示表达式各部分的具体值。 |
| [SAM with receiver](sam-with-receiver-plugin.md) | 允许 SAM 接口使用带接收者的 lambda 表达式，使语法更接近 DSL。 |
| [Serialization](serialization.md) | 生成无需反射即可序列化和反序列化 Kotlin 对象的代码。 |
| [Spring](kotlin-spring-plugin.md) | 封装并预先配置 `all-open`，将带有 Spring 注解的类及其成员设为 `open`。 |

Google 的 Android 团队维护以下插件：

| 插件 | 说明 |
|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| [Compose 编译器 Gradle 插件](https://developer.android.com/develop/ui/compose/compiler) | 将 Compose 编译器与 Gradle 集成，启用声明式 UI 特性和 Compose 专用优化。 |
| [Parcelize 插件](https://plugins.gradle.org/plugin/org.jetbrains.kotlin.plugin.parcelize) | 自动生成 `Parcelable` 的实现，方便在 Android 组件之间传递 Kotlin 对象。 |

如果上述插件无法满足你对编译流程的定制需求，请先考虑能否使用 [Kotlin 符号处理（KSP）API](ksp-overview.md) 或 [Android lint](https://developer.android.com/studio/write/lint) 等外部代码检查工具。也可以浏览 [Kotlin Slack](https://slack-chats.kotlinlang.org/c/compiler)，或[联系我们](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)，就你的使用场景寻求建议。

如果_仍然_找不到合适的解决方案，可以考虑[创建自定义编译器插件](custom-compiler-plugins.md)。建议仅在其他方法都不可行时才这样做，因为 Kotlin 编译器插件 API **尚未稳定**。每个编译器新版本都会引入破坏性变更，维护自定义插件需要持续投入大量精力。
