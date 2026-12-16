[//]: # (title: 增量处理)

<web-summary>了解 KSP 增量处理的工作原理，以及它如何缩短构建时间。</web-summary>

KSP 支持增量处理。只有文件本身或其依赖项发生变化时，KSP 才会重新处理该文件。
这样可以避免不必要的重复处理，缩短编译时间。

默认情况下，KSP 会启用增量处理。排查问题或需要强制完整重新构建时，可以禁用它。
要禁用增量处理，请在 `gradle.properties` 文件中添加以下内容。

```properties
ksp.incremental=false
```

## 脏文件 {id=dirty-files}

需要 KSP 重新处理的文件称为_脏文件_（dirty file）。如果开发者直接修改了某个文件，或者
其他脏文件的变化间接影响了该文件，它就会被标记为脏文件。

为了确定哪些源文件是脏文件，KSP 需要处理器将生成的输出与相应的输入源文件关联起来。
发生变更时，KSP 会根据这些关联关系
确定必须重新处理的源文件。

KSP 只要求处理器声明最小的一组_根源文件_（root sources）。处理器以这些文件为入口，
遍历代码结构。

如果某个源文件中的符号是直接通过以下任一方法获取的，该文件就是根源文件。

* `Resolver.getAllFiles()`
* `Resolver.getSymbolsWithAnnotation()`
* `Resolver.getClassDeclarationByName()`
* `Resolver.getDeclarationsFromPackage()`

处理器还可以通过解析根源文件中的信息获取其他源文件中的符号。KSP
会自动跟踪这些依赖关系。

生成输出时，处理器必须声明参与生成该输出的根源文件。KSP 会根据这些
根源文件及其跟踪到的依赖项，确定何时需要重新生成输出。

> 使用 `CodeGenerator` 接口创建输出文件，并关联输入与输出。详情请参阅
> [KSP 源码中的 `CodeGenerator.kt`](https://github.com/google/ksp/blob/main/api/src/main/kotlin/com/google/devtools/ksp/processing/CodeGenerator.kt)。
>
{style="tip"}

### 聚合型输出和隔离型输出 {id=aggregating-and-isolating-outputs}

KSP 将生成的输出分为聚合型和隔离型两类。

> Gradle 注解处理以整个处理器为单位分类，
> KSP 则对每个输出单独分类。
>
{style="note"}

<deflist collapsible="true">
<def title="聚合型（aggregating）">

任意源文件的变化都可能影响聚合型输出。
例如，收集所有带有特定注解的符号所生成的输出就属于这一类。

任何输入变化（包括删除文件）都会触发所有聚合型输出的重新生成，并重新处理所有与之关联的已注册源文件、
新增源文件和修改过的源文件。

</def>
<def title="隔离型（isolating）">

隔离型输出只依赖指定的源文件。例如，为实现特定接口而生成的类
就属于隔离型输出。

除指定的源文件外，其他源文件的变化不会影响该输出。同一个输出
可以关联多个源文件。

</def>
</deflist>

### 脏状态的传播 {id=dirtiness-propagation}

文件被标记为脏文件后，KSP 会按以下方式传播脏状态。

* **跟踪解析过程**。处理器解析类型引用时，KSP 会在包含该引用的文件与
  每个可能影响解析结果的文件之间记录依赖关系。如果其中任何一个文件发生变化，包含该引用的文件
  就会被标记为脏文件。这条规则既适用于显式类型解析，也适用于隐式类型解析。

  处理器只能通过解析类型从一个文件访问另一个文件，所以这些就是 KSP 需要跟踪的
  全部跨文件依赖关系。

* **共享输出**。如果某个脏文件参与了某项输出的生成，则参与生成同一输出的其他所有文件
  也都会被标记为脏文件。这样，相关文件就会根据共享的输出划分为等价类。

KSP 会反复应用这两条规则，直到不再出现新的脏文件。例如，因跟踪解析过程而被标记为脏文件的文件，
可以通过共享输出将脏状态传播给其他文件。这些文件又可以
通过解析依赖关系继续传播脏状态。

## 实现原理 {id=implementation}

输入文件与输出文件之间的多对多关系决定了依赖关系。

KSP 根据以下规则确定需要重新处理的文件。

* 只要输入文件发生变化，就一定会重新处理它，因为变更可能为处理器提供新信息。
* 如果发生变化的输入文件与某个输出关联，KSP 也会重新处理与同一输出关联的其他所有输入文件。
  这是因为处理器可能需要全部输入才能重新生成该输出。
  KSP 会反复执行这一过程，直到不再出现新的脏文件。
* 如果上述规则均不适用，KSP 就不会重新处理那些未发生变化且未与任何聚合型输出关联的输入文件，
  因为这些文件不会影响任何输出。

例如，考虑下面的项目结构，其中 `sourceA` 和 `sourceB` 相互独立，
`outputA` 是隔离型输出。

```text
.
├── src
│   ├── sourceA.kt
│   └── sourceB.kt
└── generated
    ├── outputA
    └── outputB
```

处理器执行以下操作。

* 读取 `sourceA` 并生成 `outputA`。
* 读取 `sourceB` 并生成 `outputB`。

如果修改了 `sourceA`，处理方式如下。
* 如果 `outputB` 是聚合型输出，KSP 会重新处理 `sourceA` 和 `sourceB`。
* 如果 `outputB` 是隔离型输出，KSP 只会重新处理 `sourceA`。

如果新增了 `sourceC`，处理方式如下。
* 如果 `outputB` 是聚合型输出，KSP 会处理 `sourceC` 和 `sourceB`。
* 如果 `outputB` 是隔离型输出，KSP 只会处理 `sourceC`。

如果删除了 `sourceA`，处理方式如下。
* 如果 `outputB` 是聚合型输出，KSP 会重新处理 `sourceB`。
* 如果 `outputB` 是隔离型输出，KSP 无需重新处理任何文件。

如果删除了 `sourceB`，两种情况下 KSP 都无需重新处理任何文件，因为 `sourceB` 是
`outputB` 唯一的源文件。

## 处理器示例 {id=example-processor}

以下项目包含 `A` 和 `B` 两个类，其中 `A` 继承了 `B`。

```kotlin
// A.kt
@Interesting
class A : B()

// B.kt
open class B

// Example1Processor.kt
class Example1Processor(private val codeGenerator: CodeGenerator) : SymbolProcessor {
    override fun process(resolver: Resolver): List<KSAnnotated> {
        val declA = resolver.getSymbolsWithAnnotation("Interesting")
            .firstOrNull() as? KSClassDeclaration
            // Returns early in later rounds, when no new annotated symbols are found
            ?: return emptyList()
        val declB = declA.superTypes.first().resolve().declaration
        // B.kt isn't required, because it can be deduced as a dependency by KSP
        val dependencies = Dependencies(aggregating = true, declA.containingFile!!)
        // outputForA.kt
        val outputName = "outputFor${declA.simpleName.asString()}"
        // outputForA depends on A.kt and B.kt
        val output = codeGenerator.createNewFile(dependencies, "com.example", outputName, "kt")
        output.write("// $declA : $declB\n".toByteArray())
        output.close()
        return emptyList()
    }
    // ...
}
```

要生成 `outputForA`，处理器会执行以下步骤。

1. 调用 `Resolver.getSymbolsWithAnnotation()` 获取 `A`。
2. 解析 `A` 的 `superTypes` 中的父类型引用，获取 `B`。

KSP 会跟踪解析过程，自动将 `B` 记录为 `A` 的依赖项。因此，
无需显式将 `B.kt` 声明为 `outputForA` 的依赖项。

## 报告缺陷 {id=reporting-bugs}

如果遇到仅在启用增量处理时才出现的错误，请在
[KSP GitHub 仓库](https://github.com/google/ksp/issues)中创建问题并附上相关日志文件。

要收集日志文件并将其附到问题中，请按以下步骤操作。

1. 在 `gradle.properties` 文件中添加以下内容，记录增量处理日志。

   ```properties
   ksp.incremental.log=true
   ```

2. 清理后重新构建项目，确保构建成功。
3. 将生成的日志文件复制到其他位置保存。

   * `build/kspCaches/<source set>/logs/kspDirtySet.log`
   * `build/kspCaches/<source set>/logs/kspSourceToOutputs.log`

4. 修改能触发问题的源文件，然后重新构建。
5. 将成功构建和复现问题的构建所生成的两组日志文件都附到 GitHub 问题中。

### 可视化符号依赖图 {id=visualizing-the-symbol-dependency-graph}

为了便于调试增量处理过程，KSP 可以生成 Graphviz DOT 文件，直观地展示
从指定符号出发的符号依赖图。

启用增量日志记录，并指定起始符号的[完全限定名](packages.md#package-headers)，
以该符号为起点绘制依赖图。

```properties
ksp.incremental.log=true
ksp.incremental.log.graph.origin=<fully-qualified-name>
```

如果你通过命令行运行 KSP，请添加以下选项。

```bash
-incremental-log=true -incremental-log-graph-origin=<fully-qualified-name>
```

KSP 将依赖图写入 `kspLookupGraphOrigin.dot` 文件。该文件与其他增量处理日志
位于同一个 `logs` 目录。

## 另请参阅 {id=see-also}

* 了解处理器如何[声明输出的依赖项](ksp-quickstart.md#create-and-register-a-processor)。
* 了解 KSP 如何[分多轮运行处理器](ksp-multi-round.md)。
* 了解 [KSP 如何为 Kotlin 代码建模](ksp-kotlin-model.md)以及何时解析类型。
* 了解如何在不使用 KSP Gradle 插件的情况下[通过命令行运行 KSP](ksp-command-line.md)。
