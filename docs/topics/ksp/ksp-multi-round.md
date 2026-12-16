[//]: # (title: 多轮处理)

<web-summary>了解 KSP 如何分多轮运行处理器，以及处理器如何将符号留到后续轮次处理。</web-summary>

KSP 分多轮运行处理器。在每一轮中，处理器都可以使用之前各轮生成的源文件。

要将符号留到下一轮处理，请从 `SymbolProcessor.process()` 返回包含这些符号的 `List<KSAnnotated>`。
KSP 会在下一轮将这些符号再次传给处理器。

例如，要推迟处理无效的符号，可以使用 `KSAnnotated.validate()` 将它们筛选出来。

```kotlin
override fun process(resolver: Resolver): List<KSAnnotated> {
    val symbols = resolver.getSymbolsWithAnnotation("com.example.annotation.Builder")
    val result = symbols.filter { !it.validate() }.toList()
    symbols
        .filter { it is KSClassDeclaration && it.validate() }
        .forEach { it.accept(BuilderVisitor(), Unit) }
    return result
}
```

> 完整的[多轮处理示例](https://github.com/google/ksp/blob/main/examples/playground/processors/src/main/kotlin/BuilderProcessor.kt)
> 可在 KSP 仓库中查看。
>
{style="note"}

如果整整一轮都没有生成新文件，多轮处理就会结束。如果此时仍有推迟处理的符号未得到处理，
KSP 会为每个留有此类符号的处理器记录一条错误。

## 将符号留到下一轮处理 {id=defer-symbols-to-the-next-round}

如果处理某个符号还需要其他处理器提供额外信息，处理器可以将该符号留到后续轮次处理。
处理器可以连续多轮推迟处理同一个符号，
直到所需信息就绪后再处理它。

只有同时满足以下条件时，才应推迟处理符号。

* 处理该符号还需要额外信息。
* 该符号来自源代码。

    > 不要推迟处理来自类路径的符号。KSP 会自动将它们过滤掉。
    >
    {style="note"}

例如，为带有注解的类生成构建器时，处理器可能要求所有构造函数参数的类型都能解析为具体类型。
在第一轮中，其中一个参数的类型可能还无法解析。后续轮次中，随着新文件的生成，
该类型可能变得可以解析。此时，处理器就能处理这个类了。

## 验证符号 {id=validate-symbols}

通过验证可以确定是否应将符号留到后续轮次处理。处理器应明确
正确处理一个符号需要哪些信息。

> 验证通常涉及类型解析，开销可能较大。请只检查处理该符号所需的信息。
>
{style="tip"}

默认的验证行为未必适合所有场景。如需自定义验证，请使用 `KSValidateVisitor`，
并传入一个 `predicate` lambda 表达式来选择需要验证的符号。

实现自定义验证时，可以使用 `KSType.isError` 判断类型是否有效。如果 `isError` 为 `true`，
说明 KSP 未能解析该类型。可以据此决定是否推迟到后续轮次处理。

## 访问文件和符号 {id=accessing-files-and-symbols}

可以通过 `Resolver` 访问新生成的文件和已有文件。

KSP 提供两个用于访问文件的 API。

* `Resolver.getAllFiles()` 返回所有已有文件和新生成的文件。
* `Resolver.getNewFiles()` 只返回上一轮生成的文件。

获取相关符号时，请优先使用 `Resolver.getSymbolsWithAnnotation()`。

在后续每一轮中，`Resolver.getSymbolsWithAnnotation()` 只返回新生成文件中的符号，以及
上一轮推迟处理的符号，从而避免不必要的重复处理。

## 处理器实例化 {id=processor-instantiation}

KSP 只为每个处理器创建一次实例。你可以在处理器实例中保存信息，
供多个轮次复用。

不过，并非所有 KSP 符号都能跨轮次复用。处理器生成新文件后，符号解析的结果可能发生变化，
从而影响之前已解析符号的有效性。

> 只使用当前轮次传给处理器的 `Resolver` 实例。不要保存 `Resolver`
> 并在后续轮次中复用它。
>
{style="note"}

## 错误与异常处理 {id=error-and-exception-handling}

### 错误 {id=errors}

处理器通过调用 `KSPLogger.error()` 报告错误。

当处理器报告错误时，KSP 会调用 `SymbolProcessor.onError()`，不再调用 `SymbolProcessor.finish()`。
当前轮次结束后，处理过程就会停止。

本轮中的其他处理器仍会继续正常工作。KSP 会等到所有处理器都完成
当前轮次后再处理错误。

### 异常 {id=exceptions}

KSP 会区分由自身抛出的异常和由处理器抛出的异常。两类异常都会立即终止处理过程，
并通过 `KSPLogger` 记录为错误。

如果异常由 KSP 抛出，请在
[KSP 问题跟踪系统](https://github.com/google/ksp/issues)中创建问题，供 KSP 开发者排查。

在发生错误或异常的轮次结束时，KSP 会对所有处理器调用 `SymbolProcessor.onError()`。
`SymbolProcessor` 为 `onError()` 提供的默认实现不执行任何操作。可以重写该方法，
实现自定义错误处理逻辑。

## 另请参阅 {id=see-also}

* 了解源代码更改后，KSP 如何[确定需要重新处理的文件](ksp-incremental.md)。
* 了解 KSP 如何为 Kotlin 代码建模，以及[何时需要解析类型](ksp-kotlin-model.md#when-to-resolve-types)。
