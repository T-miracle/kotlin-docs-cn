[//]: # (title: 实参生成约束)
[//]: # (description: 了解如何在 Lincheck 中配置操作实参的生成方式。)

为了测试并发数据结构，Lincheck 会将各项操作随机分配到不同线程，
并以随机实参调用这些操作，生成一组并发场景。

限制操作实参的取值范围可以提高发现并发缺陷的概率。
例如，在哈希映射中，如果键的取值范围有限，并发操作就更容易访问同一个键。
这样，Lincheck 就能更高效地发现竞态条件和其他并发缺陷。

要限制 Lincheck 生成的实参的取值范围，请按以下步骤操作。

1. 使用 `@Param` 注解声明实参生成器。

   ```kotlin
   ```
   { src="kotlinx-lincheck/ArgumentGenerationTest.kt" include-lines="27-28,39" }

   * `name` 指定实参生成器的名称。
   * `gen` 指定生成器的[类型](#generator-types)。
   * `conf` 指定生成器的配置字符串。本例中，Lincheck 生成的整数为 1 或 2。

   > Lincheck 为多种值类型提供了生成器，每种生成器使用不同的配置字符串模板。
   >
   > 详情请参阅[生成器类型](#generator-types)一节。
   { style = "tip" }

2. 使用 `@Param` 标记操作的形参以应用约束。

   ```kotlin
   ```
   { src="kotlinx-lincheck/ArgumentGenerationTest.kt" include-symbol="MultiMapTest.add,MultiMapTest.get" }

设置约束后，Lincheck 生成场景时只会使用指定范围内的值。

```text
| ---------------------------------- |
|    Thread 1     |     Thread 2     |
| ---------------------------------- |
| add(2, 0): void | add(2, -1): void |
| ---------------------------------- |
| get(2): [-1]    |                  |
| ---------------------------------- |
```

## 生成器类型 {id=generator-types}

Lincheck 提供了以下类型的实参生成器。

<table>
    <tr>
      <th>生成器</th>
      <th>配置模板</th>
      <th>说明</th>
    </tr>
    <tr>
      <td><code>IntGen</code></td>
      <td><code>"min:max"</code></td>
      <td>生成从 <code>min</code> 到 <code>max</code> 的 <code>Int</code> 值，包含两端。<br/><br/>
          如果配置字符串为空，则使用从 <code>Int.MIN_VALUE</code> 到
          <code>Int.MAX_VALUE</code> 的完整整数范围。<br/><br/>
          示例
          <code>"1:3" -> [1, 2, 3]</code></td>
    </tr>
    <tr>
      <td><code>StringGen</code></td>
      <td><code>"maxWordLength:alphabet"</code><br/><code>"maxWordLength"</code><br/><code>""</code></td>
      <td>从指定的 <code>alphabet</code> 字符集中选取字符，生成长度不超过 <code>maxWordLength</code> 的随机字符串。
          <code>alphabet</code> 默认为 <code>[a-zA-Z\d _]</code>。<br/>
          <code>maxWordLength</code> 默认为 <code>15</code>。<br/><br/>
          示例
          <code-block lang="text">"2:abc" -> [
    "a", "b", "c",
    "aa", "bb", "cc",
    "ab", "bc", "ac",
    "ba", "cb", "ca"
]</code-block></td>
    </tr>
    <tr>
      <td><code>EnumGen</code></td>
      <td><code>"Enum.Const1,Enum.Const2,..."</code></td>
      <td>从指定的枚举值列表中随机选取一个值。<br/><br/>
          示例
          <code-block lang="text">"Enum.Const1,Enum.Const2" -> [
    Enum.Const1,
    Enum.Const2
]</code-block></td>
    </tr>
    <tr>
      <td><code>BooleanGen</code></td>
      <td><code>""</code></td>
      <td>生成 <code>true</code> 和 <code>false</code> 值，无需指定配置字符串。<br/><br/>
          示例
          <code>"" -> [true, false]</code></td>
    </tr>
    <tr>
      <td><code>DoubleGen</code></td>
      <td><code>"start:step:end"</code><br/><code>"start:end"</code><br/><code>""</code></td>
      <td>生成从 <code>start</code> 到 <code>end</code> 的 <code>Double</code> 值，步长为
          <code>step</code>。<br/><br/>
          <code>step</code> 的默认值为 <code>(end - start)/100</code>。<br/><br/>
          如果配置字符串为空，则生成从 <code>Int.MIN_VALUE</code> 到
          <code>Int.MAX_VALUE</code> 的值，步长为 <code>step = 0.1</code>。<br/><br/>
          示例
          <code>"0.0:0.1:1.0" -> [0.0, 0.1, 0.2, ..., 0.9, 1.0]</code></td>
    </tr>
    <tr>
      <td><code>FloatGen</code></td>
      <td><code>"start:step:end"</code><br/><code>"start:end"</code><br/><code>""</code></td>
      <td>生成规则同 <code>DoubleGen</code>，将结果转换为 <code>Float</code>。<br/><br/>
          示例
          <code>"0.0:0.1:1.0" -> [0.0, 0.1, 0.2, ..., 0.9, 1.0]</code></td>
    </tr>
    <tr>
      <td><code>LongGen</code></td>
      <td><code>"min:max"</code></td>
      <td>生成规则同 <code>IntGen</code>，将结果转换为 <code>Long</code>。<br/><br/>
          示例
          <code>"1:3" -> [1, 2, 3]</code></td>
    </tr>
    <tr>
      <td><code>ShortGen</code></td>
      <td><code>"min:max"</code></td>
      <td>生成从 <code>min</code> 到 <code>max</code> 的 <code>Short</code> 值，包含两端。<br/><br/>
          如果配置字符串为空，则使用从 <code>-32768</code>
          到 <code>32767</code> 的完整短整数范围。<br/><br/>
          示例
          <code>"1:3" -> [1, 2, 3]</code></td>
    </tr>
    <tr>
      <td><code>ByteGen</code></td>
      <td><code>"min:max"</code></td>
      <td>生成从 <code>min</code> 到 <code>max</code> 的 <code>Byte</code> 值，包含两端。<br/><br/>
          如果配置字符串为空，则使用从 <code>-128</code> 到
          <code>127</code> 的完整字节取值范围。<br/><br/>
          示例
          <code>"1:3" -> [1, 2, 3]</code></td>
    </tr>
    <tr>
      <td><code>ThreadIdGen</code></td>
      <td><code>""</code></td>
      <td>返回当前线程的 ID，无需指定配置字符串。<br/><br/>
          示例
          <code>"" -> [1, 2]</code></td>
    </tr>
</table>

## 下一步 {id=what-s-next}

了解如何在 Lincheck 中[将某些操作限制在同一个线程中执行](lincheck-operation-execution-options.md)。

## 另请参阅 {id=see-also}

* [检查非阻塞进展保证](lincheck-progress-guarantees.md)
* [定义算法的顺序规约](lincheck-results-validation.md)
