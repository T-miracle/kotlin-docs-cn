[//]: # (title: 序列化)

**序列化**是将应用程序使用的数据转换为适合通过网络传输或存入数据库或文件的格式的过程。
反序列化则是逆向过程，即将外部数据还原为运行时对象。
大多数需要与第三方交换数据的应用程序都离不开这两个过程。

[JSON](https://www.json.org/json-en.html) 和 [Protocol Buffers](https://protobuf.dev/) 是两种常见的数据序列化格式。
这些格式独立于编程语言和平台，因此用不同现代编程语言编写的系统也能借助它们交换数据。
Kotlin 通过 [`kotlinx.serialization` 系列库](#kotlin-serialization-libraries) 提供序列化和反序列化功能，
支持多种平台和数据格式。

如果你刚开始接触 Kotlin 序列化，建议先阅读[序列化入门](serialization-get-started.md)教程。
教程将带你在项目中配置 Kotlin 序列化，并演示如何序列化和反序列化第一个类的实例。

<a href="serialization-get-started.md"><img src="get-started-serialization.svg" width="700" alt="序列化入门" style="block"/></a>

## Kotlin 序列化库 {id="kotlin-serialization-libraries"}

Kotlin 序列化支持所有平台，包括 JVM、JavaScript 和 Native。
无论目标平台是什么，都可以使用相同的[依赖声明](serialization-get-started.md#add-plugins-and-dependencies)。

Kotlin 序列化通过不同的格式库支持 JSON、CBOR 和 Protocol Buffers 等序列化格式。
这些库都基于 `kotlinx-serialization-core` 构建。
如需查看完整列表，请参阅[支持的序列化格式](#supported-serialization-formats)。

所有 `kotlinx.serialization` 格式库都属于 `org.jetbrains.kotlinx:` 组，
库名均以 `kotlinx-serialization-` 开头，后缀表示相应的序列化格式。
以下是两个示例。

* `org.jetbrains.kotlinx:kotlinx-serialization-json` 提供 JSON 序列化功能。
* `org.jetbrains.kotlinx:kotlinx-serialization-cbor` 提供 CBOR 序列化功能。

`kotlinx.serialization` 系列库的版本号独立于 Kotlin 版本号。
你可以在 [GitHub](https://github.com/Kotlin/kotlinx.serialization/releases) 上查看最新发布的版本。

> 如果不使用特定的格式库，例如在实现自己的序列化格式时，
> 请将 `kotlinx-serialization-core` 添加为依赖项。
>
{style="tip"}

## 支持的序列化格式 {id="supported-serialization-formats"}

`kotlinx.serialization` 项目为以下序列化格式提供了相应的库。

| 格式 | 构件 ID | 平台 | 状态 |
|--------------|--------------------------------------------------------------------------------------------------------------------------------|-------------------------|--------------|
| [JSON](https://www.json.org/json-en.html)            | [`kotlinx-serialization-json`](https://github.com/Kotlin/kotlinx.serialization/blob/master/formats/README.md#json)             | 所有受支持的平台 | 稳定       |
| [HOCON](https://github.com/lightbend/config/blob/master/HOCON.md) | [`kotlinx-serialization-hocon`](https://github.com/Kotlin/kotlinx.serialization/blob/master/formats/README.md#hocon)           | 仅 JVM                | 实验性 |
| [Protocol Buffers](https://protobuf.dev/)            | [`kotlinx-serialization-protobuf`](https://github.com/Kotlin/kotlinx.serialization/blob/master/formats/README.md#protobuf)     | 所有受支持的平台 | 实验性 |
| [CBOR](https://cbor.io/)                             | [`kotlinx-serialization-cbor`](https://github.com/Kotlin/kotlinx.serialization/blob/master/formats/README.md#cbor)             | 所有受支持的平台 | 实验性 |
| [Properties](https://en.wikipedia.org/wiki/.properties) | [`kotlinx-serialization-properties`](https://github.com/Kotlin/kotlinx.serialization/blob/master/formats/README.md#properties) | 所有受支持的平台 | 实验性 |

除 JSON 序列化库（`kotlinx-serialization-json`）外，其他序列化格式库均处于[实验阶段](components-stability.md#stability-levels-explained)，其 API 随时可能发生变化。
有关 JSON 序列化的详细信息，请参阅 [JSON 序列化概览](serialization-configure-json-serialization.md)。

社区维护的库还支持更多序列化格式，例如 [YAML](https://yaml.org/) 和 [Apache Avro](https://avro.apache.org/)。

如需了解其他实验性序列化格式以及如何自定义格式，请参阅[自定义序列化格式](serialization-custom-formats.md)。

## 支持序列化的类型 {id="supported-serialization-types"}

Kotlin 序列化支持多种内置类型，包括所有基本类型以及 Kotlin 标准库中的大多数复合类型（如 `List`）。
详情请参阅[序列化内置类型](serialization-serialize-builtin-types.md)。

Kotlin 序列化还完全支持标有 `@Serializable` 的类，可以将其实例转换为 JSON 等格式，也可以从这些格式还原实例。
详情请参阅[序列化类](serialization-customization-options.md)。

## 下一步 {id="what-s-next"}

* 跟随[序列化入门教程](serialization-get-started.md)学习 Kotlin 序列化的基础知识。
* 了解 Kotlin 序列化如何处理[基本类型、集合及其他内置类型](serialization-serialize-builtin-types.md)。
* 阅读 [JSON 序列化概览](serialization-configure-json-serialization.md)，探索更复杂的 JSON 序列化场景。
* 阅读[序列化类](serialization-customization-options.md)，了解如何序列化类的实例，以及如何修改 `@Serializable` 注解的默认行为。
* 阅读[创建和使用序列化器](serialization-create-and-use-serializers.md)，学习如何获取编译器生成的序列化器、创建自定义序列化器以及使用序列化器。
* 阅读[序列化多态类](serialization-polymorphism.md)，了解如何通过共同的基类型序列化不同类型的实例。
* 阅读[自定义序列化格式](serialization-custom-formats.md)，学习如何创建自己的格式。
* 探索 [CBOR](serialization-cbor.md) 和 [ProtoBuf](serialization-protobuf.md) 等实验性序列化格式。
