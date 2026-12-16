[//]: # (title: 自定义编译器插件)

> Kotlin 编译器插件 API 尚未稳定，每个版本都会引入破坏性变更。
>
{style="warning"}

<include from="compiler-plugins-overview.md" element-id="compiler-plugin-description"/>

在创建自定义编译器插件之前，先查阅[可用的编译器插件列表](compiler-plugins-overview.md)，看看是否已有满足需求的插件。

也可以考虑使用 [Kotlin 符号处理（KSP）API](ksp-overview.md) 或 [Android lint](https://developer.android.com/studio/write/lint) 等外部代码检查工具来实现目标。

如果_仍然_找不到合适的解决方案，可以创建自定义编译器插件。请注意，Kotlin 编译器插件 API **尚未稳定**。每个编译器新版本都会引入破坏性变更，因此维护自定义插件需要持续投入大量精力。

### Kotlin 编译器与编译器插件 {id=the-kotlin-compiler-and-compiler-plugins}

<p></p> <!-- workaround for MRK057: Paragraph can only contain inline elements-->
<list columns="2">
    <li>
        <p></p>
        <br/>
        <img src="compiler-stages.svg" width="400" alt="Kotlin 编译器的各个阶段"/>
    </li>
    <li>
        <p>Kotlin 编译器依次执行以下操作：</p>
        <ol>
            <li>解析源代码，构建结构化的语法树。</li>
            <li>分析代码语义、解析名称、检查类型并实施可见性规则。</li>
            <li>生成中间表示（IR），这是一种衔接源代码与机器码的数据结构。</li>
            <li>对 IR 逐步执行降级转换，将其转为更简单的形式。</li>
            <li>将转换后的 IR 翻译为特定目标平台的输出，例如 JVM 字节码、JavaScript 或原生机器码。</li>
        </ol>
    </li>
</list>

插件可以通过前端 API 介入编译的早期阶段，改变编译器解析代码的方式。例如，插件可以添加注解、引入没有函数体的新方法，或更改可见性修饰符。这些变化在 IDE 中可见。

插件还可以通过后端 API 介入编译的后期阶段，修改声明的行为。这些变化体现在编译完成后生成的二进制文件中。

在实践中，编译器插件可以影响从分析和解析到代码生成的多个阶段，覆盖前端和后端。例如，插件的前端部分生成声明，后端部分为这些声明添加实现。

![编译器插件参与的 Kotlin 编译阶段](compiler-stages-with-plugins.svg){width=650}

[Kotlin 序列化插件](https://github.com/Kotlin/kotlinx.serialization)就是一个很好的例子。插件的前端部分会添加伴生对象和序列化器函数，并检查名称冲突。后端部分则通过 `KSerializer` 对象实现所需的序列化行为。

### Kotlin 编译器插件模板 {id=kotlin-compiler-plugin-template}

要开始编写自定义编译器插件，可以使用 [Kotlin 编译器插件模板](https://github.com/Kotlin/compiler-plugin-template)，然后注册前端和后端插件 API 提供的扩展点。

> 目前只能使用 [Gradle](gradle.md) 开发自定义编译器插件。
>
{style="note"}

### 前端插件 API {id=frontend-plugin-api}

前端插件 API（也称为前端中间表示，即 FIR）提供以下专用扩展点，可用于定制解析过程：

| 扩展名称 | 说明 |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------|
| [`FirAdditionalCheckersExtension`](https://github.com/JetBrains/kotlin/blob/master/compiler/fir/checkers/src/org/jetbrains/kotlin/fir/analysis/extensions/FirAdditionalCheckersExtension.kt) | 添加自定义编译器检查器。 |
| [`FirDeclarationGenerationExtension`](https://github.com/JetBrains/kotlin/blob/master/compiler/fir/providers/src/org/jetbrains/kotlin/fir/extensions/FirDeclarationGenerationExtension.kt) | 生成新的声明。 |
| [`FirExtensionSessionComponent`](https://github.com/JetBrains/kotlin/blob/master/compiler/fir/tree/src/org/jetbrains/kotlin/fir/extensions/FirExtensionSessionComponent.kt) | 在 `FirSession` 中注册自定义组件，供插件的其他部分使用。 |
| [`FirFunctionTypeKindExtension`](https://github.com/JetBrains/kotlin/blob/master/compiler/fir/tree/src/org/jetbrains/kotlin/fir/extensions/FirFunctionTypeKindExtension.kt) | 定义新的函数类型族。 |
| [`FirMetadataSerializerPlugin`](https://github.com/JetBrains/kotlin/blob/master/compiler/fir/fir-serialization/src/org/jetbrains/kotlin/fir/serialization/FirMetadataSerializerPlugin.kt) | 读写声明的元数据。 |
| [`FirStatusTransformerExtension`](https://github.com/JetBrains/kotlin/blob/master/compiler/fir/resolve/src/org/jetbrains/kotlin/fir/extensions/FirStatusTransformerExtension.kt) | 修改声明的状态属性，例如可见性或开放性（modality）。 |
| [`FirSupertypeGenerationExtension`](https://github.com/JetBrains/kotlin/blob/master/compiler/fir/resolve/src/org/jetbrains/kotlin/fir/extensions/FirSupertypeGenerationExtension.kt) | 为现有类添加新的超类型。 |
| [`FirTypeAttributeExtension`]( https://github.com/JetBrains/kotlin/blob/master/compiler/fir/tree/src/org/jetbrains/kotlin/fir/extensions/FirTypeAttributeExtension.kt) | 根据类型注解为特定类型添加特殊属性。 |

#### IDE 集成 {id=ide-integration}

解析过程的变化会影响 IDE 中的代码高亮和建议等功能，因此确保插件兼容 IDE 很重要。IntelliJ IDEA 和 Android Studio 的每个版本都包含一份 IDE 专用的 Kotlin 编译器开发版，它与正式发布的 Kotlin 编译器不具备二进制兼容性。因此，更新 IDE 时也需要更新编译器插件，才能确保插件继续正常工作。这也是默认不加载社区插件的原因。

要确保自定义编译器插件兼容不同版本的 IDE，请针对每个 IDE 版本分别测试插件并修复发现的问题。

为了简化对多个 IDE 版本的支持，我们正在开发[实验性的 Kotlin 编译器插件开发工具包](https://github.com/Kotlin/compiler-plugin-dev-kit)。现在就可以试用该工具包，并通过[问题跟踪系统](https://youtrack.jetbrains.com/issue/KT-82617)提供反馈。

### 后端插件 API {id=backend-plugin-api}

> 开发后端插件时，既要保证实现正确，又要避免影响 IDE 或调试器的性能，这并不容易。请谨慎修改，尽量缩小改动范围。
>
{style="warning"}

后端插件 API（也称为 IR）只有一个扩展点 [`IrGenerationExtension`](https://github.com/JetBrains/kotlin/blob/master/compiler/ir/backend.common/src/org/jetbrains/kotlin/backend/common/extensions/IrGenerationExtension.kt)。使用此扩展点并重写 `generate()` 函数，可以为前端已生成的声明添加实现，或修改已有的声明体。

编译器**不会检查**通过该扩展点所做的更改。你必须确保这些更改符合编译器在此阶段的要求。例如，要避免意外引入无效类型、错误的函数引用或超出作用域的引用。

#### 了解后端插件代码 {id=explore-backend-plugin-code}

可以查看 Kotlin 序列化插件的源码，了解后端插件的实际写法。例如，[`SerializableCompanionIrGenerator.kt`](https://github.com/JetBrains/kotlin/blob/master/plugins/kotlinx-serialization/kotlinx-serialization.backend/src/org/jetbrains/kotlinx/serialization/compiler/backend/ir/SerializerIrGenerator.kt) 会为序列化器的关键成员补全缺失的实现。其中的 [`generateChildSerializersGetter()`](https://github.com/JetBrains/kotlin/blob/9cfa558902abc13d245c825717026af63ef82dd2/plugins/kotlinx-serialization/kotlinx-serialization.backend/src/org/jetbrains/kotlinx/serialization/compiler/backend/ir/SerializerIrGenerator.kt#L242) 函数会收集一组 `KSerializer` 表达式，并以数组形式返回。

#### 排查后端插件代码中的问题 {id=check-your-backend-plugin-code-for-problems}

可以通过以下三种方式检查后端插件代码：

1. **验证 IR**

    构建 IR 树并启用 `Xverify-ir` 编译器选项。该选项会降低编译速度，请仅在测试期间使用。

2. **转储并比较 IR 输出**

    使用 `-Xphases-to-dump-before=ExternalPackageParentPatcherLowering` 编译器选项，在 IR 降级转换阶段结束后创建转储文件。对于 JVM 后端，请使用 `-Xdump-directory=<your-file-directory>` 编译器选项配置转储目录。然后手动编写预期的代码，生成另一份转储文件，比较两份文件是否存在差异。

3. **调试编译器代码**

    在 `convertToIr.kt` 文件的 `convertToIrAndActualize()` 函数中设置断点，并以调试模式运行编译器，以便在编译期间获取更详细的信息。

### 测试插件 {id=test-your-plugin}

实现插件后，请对其进行充分测试。[Kotlin 编译器插件模板](https://github.com/Kotlin/compiler-plugin-template)已配置好 [Kotlin 编译器测试框架](https://github.com/JetBrains/kotlin/blob/master/compiler/test-infrastructure/ReadMe.md)。可以在以下目录中添加测试：

* `compiler-plugin/testData`
* `compiler-plugin/testData/box` 用于代码生成测试
* `compiler-plugin/testData/diagnostics` 用于诊断测试

运行测试时，框架会执行以下操作：

1. 解析测试源文件，例如 [`anotherBoxTest.kt`](https://github.com/Kotlin/compiler-plugin-template/blob/master/compiler-plugin/testData/box/anotherBoxTest.kt)。
2. 为每个文件构建 FIR 和 IR。
3. 将它们写入文本格式的转储文件，例如 [`anotherBoxTest.fir.txt`](https://github.com/Kotlin/compiler-plugin-template/blob/master/compiler-plugin/testData/box/anotherBoxTest.fir.txt) 和 [`anotherBoxTest.fir.ir.txt`](https://github.com/Kotlin/compiler-plugin-template/blob/master/compiler-plugin/testData/box/anotherBoxTest.fir.ir.txt)。
4. 如果已有先前生成的文件，则将新文件与之比较。

可以检查文件差异，判断其中是否包含意料之外的更改。如果没有问题，新的转储文件就成为最新的_基准文件_（golden files），可作为后续比较变更时经过确认的可靠依据。

### 获取帮助 {id=get-help}

如果在开发自定义编译器插件时遇到问题，请通过 [Kotlin Slack](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up) 中的 [#compiler](https://slack-chats.kotlinlang.org/c/compiler) 频道联系我们。我们无法保证一定能解决问题，但会尽力提供帮助。
