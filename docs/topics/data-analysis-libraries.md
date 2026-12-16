[//]: # (title: 用于数据分析的 Kotlin 和 Java 库)

从数据采集到模型构建，Kotlin 都有相应的库来支持数据处理流程中的不同任务。

Kotlin 还可以与 Java 完全互操作，因此你可以充分利用 Java 生态系统中久经验证的高性能库。在 Kotlin 数据项目中，使用 Kotlin 库和 Java 库都很方便。

## Kotlin 库 {id=kotlin-libraries}

### Kotlin DataFrame

[Kotlin DataFrame 库](https://kotlin.github.io/dataframe/home.html)用于在 Kotlin 项目中处理结构化数据，支持从数据创建和清洗到深入分析和特征工程的各个环节。

Kotlin DataFrame 支持多种文件格式和数据库：

* [JSON](https://kotlin.github.io/dataframe/json.html)
* [CSV / TSV](https://kotlin.github.io/dataframe/csv-tsv.html)
* [Excel](https://kotlin.github.io/dataframe/excel.html)
* [Apache Arrow](https://kotlin.github.io/dataframe/apachearrow.html)
* [Parquet](https://kotlin.github.io/dataframe/parquet.html)
* SQL:

  * [PostgreSQL](https://kotlin.github.io/dataframe/postgresql.html)
  * [MySQL](https://kotlin.github.io/dataframe/mysql.html)
  * [Microsoft SQL Server](https://kotlin.github.io/dataframe/microsoft-sql-server.html)
  * [SQLite](https://kotlin.github.io/dataframe/sqlite.html)
  * [H2](https://kotlin.github.io/dataframe/h2.html)
  * [MariaDB](https://kotlin.github.io/dataframe/mariadb.html)
  * [DuckDB](https://kotlin.github.io/dataframe/duckdb.html)

你可以用 Kotlin DataFrame 选择列、筛选行并排序、转换值、添加计算列，以及对数据进行分组和聚合。每次转换都会返回一个新数据框，保留原始数据框不变，并尽可能复用底层存储。

Kotlin DataFrame 还支持与 Kotlin 集合及数据类互操作，方便你直接使用应用中已有的数据。

![Kotlin DataFrame](data-analysis-dataframe-example.png){width=700}

### Kandy

[Kandy](https://kotlin.github.io/kandy/welcome.html) 是一个开源 Kotlin 库，提供灵活的 DSL 来绘制条形图、折线图、散点图等多种图表。你可以在一张图中叠加多个图层，将数据映射到位置、颜色等属性，并自定义坐标轴、图例、标题和工具提示。

Kandy 提供了一种简洁易读、符合 Kotlin 习惯且类型安全的数据可视化方式。结合 [Kotlin DataFrame](https://kotlin.github.io/dataframe/home.html)，还可以在同一个 Kotlin 工作流程中完成数据准备和可视化。

![Kandy](data-analysis-kandy-example.png){width=700}

### Lets-Plot for Kotlin

[Lets-Plot for Kotlin](https://lets-plot.org/kotlin/get-started.html)（LPK）是一个多平台绘图库，将 [R 语言的 ggplot2 库](https://ggplot2.tidyverse.org/)移植到 Kotlin。LPK 为 Kotlin 生态系统带来了功能丰富的 ggplot2 API，适合需要复杂数据可视化功能的科研人员和统计学家。

LPK 支持多个平台和 UI 框架，包括 [Kotlin/JS](js-overview.md)、[JVM 上的 Swing](https://docs.oracle.com/javase/8/docs/technotes/guides/swing/)、[JavaFX](https://openjfx.io/) 和 [Compose Multiplatform](https://www.jetbrains.com/lp/compose-multiplatform/)。
LPK 还可以与 [IntelliJ IDEA](https://www.jetbrains.com/idea/)、[DataGrip](https://www.jetbrains.com/datagrip/)、[DataSpell](https://www.jetbrains.com/dataspell/) 和 [PyCharm](https://www.jetbrains.com/pycharm/) 无缝集成。

### 其他库 {id=other-libraries}

<table>
  <tr>
    <td><strong>库</strong></td>
    <td><strong>用途</strong></td>
    <td><strong>功能</strong></td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/jetbrains/kotlindl"><strong>KotlinDL</strong></a>
    </td>
    <td>
      <list>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>用 Kotlin 编写、受 <a href="https://keras.io/">Keras</a> 启发的深度学习 API</li>
                <li>从头训练深度学习模型，或导入现有的 Keras 和 ONNX 模型进行推理</li>
                <li>通过迁移学习让已有的预训练模型适应你的任务</li>
                <li>支持 <a href="https://developer.android.com/about">Android 平台</a></li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/Kotlin/multik"><strong>Multik</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>对多维数组进行线性代数、统计、算术等数学运算</li>
                <li>支持创建、复制、索引、切片等数组操作</li>
                <li>采用 Kotlin 惯用写法，提供类型和维度安全保障，计算引擎可替换，既能在 JVM 上运行，也能作为原生代码运行</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/mipt-npm/kmath"><strong>KMath</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
        <li>数据探索与可视化</li>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>用于在 <a href="https://kotlinlang.org/multiplatform/">Kotlin Multiplatform</a>（JVM、JS、Native 和 Wasm）中处理数学抽象的模块化库</li>
                <li>提供代数结构、数学表达式、直方图和流式操作的 API</li>
                <li>为 <a href="https://github.com/eclipse/deeplearning4j/tree/master/nd4j">ND4J</a>、<a href="https://commons.apache.org/proper/commons-math/">Apache Commons Math</a>、<a href="https://github.com/Kotlin/multik">Multik</a> 等现有 Java 和 Kotlin 库提供可互换的封装</li>
                <li>借鉴 Python 的 <a href="https://numpy.org/">NumPy</a>，并提供类型安全等额外特性</li>
      </list>
    </td>
  </tr>
</table>

## Java 库 {id=java-libraries}

Kotlin 为 Java 互操作提供了完善的支持。下面列出了一些可以直接在 Kotlin 代码中用于数据处理的 Java 库。

<table>
  <tr>
    <td><strong>库</strong></td>
    <td><strong>用途</strong></td>
    <td><strong>功能</strong></td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/jtablesaw/tablesaw"><strong>Tablesaw</strong></a>
    </td>
    <td>
      <list>
        <li>数据采集</li>
        <li>数据清洗与处理</li>
        <li>数据探索与可视化</li>
      </list>
    </td>
    <td>
      <list>
                <li>提供加载、清洗、转换、筛选和汇总数据的工具</li>
                <li>设计灵感来自 <a href="https://plotly.com/">Plot.ly</a></li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://stanfordnlp.github.io/CoreNLP/"><strong>CoreNLP</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
      </list>
    </td>
    <td>
      <list>
                <li>自然语言处理工具包</li>
                <li>为文本添加情感、引语归属等语言学标注</li>
                <li>支持八种语言</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/haifengl/smile"><strong>Smile</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
        <li>数据探索与可视化</li>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>提供现成的机器学习和自然语言处理算法</li>
                <li>提供线性代数、图论、插值和可视化工具</li>
                <li>提供函数式 <a href="https://github.com/haifengl/smile/tree/master/kotlin">Kotlin API</a>、<a href="https://github.com/haifengl/smile/tree/master/scala">Scala API</a>、<a href="https://github.com/haifengl/smile/tree/master/clojure">Clojure API</a> 等</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/eclipse/deeplearning4j/tree/master/nd4j"><strong>ND4J</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>面向 JVM 的矩阵运算库</li>
                <li>支持 500 多种数学、线性代数和深度学习运算</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://commons.apache.org/proper/commons-math/"><strong>Apache Commons Math</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>为 Java 提供数学和统计运算</li>
                <li>支持相关性、概率分布、线性代数、几何等运算</li>
                <li>提供机器学习模型</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://nm.dev/products/nmdev"><strong>NM Dev</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>提供数值算法的 Java 数学库</li>
                <li>采用面向对象的数值计算方法</li>
                <li>支持线性代数、优化、统计和微积分等运算</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://opennlp.apache.org/"><strong>Apache OpenNLP</strong></a>
    </td>
    <td>
      <list>
        <li>数据清洗与处理</li>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>基于机器学习的自然语言文本处理工具包</li>
                <li>支持分词、分句、词性标注等任务</li>
                <li>内置数据建模和模型验证工具</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/HanSolo/charts"><strong>Charts</strong></a>
    </td>
    <td>
      <list>
        <li>数据探索与可视化</li>
      </list>
    </td>
    <td>
      <list>
                <li>用于绘制科学图表的 <a href="https://openjfx.io/">JavaFX</a> 库</li>
                <li>支持对数坐标图、热力图和力导向图等复杂图表</li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://deeplearning4j.konduit.ai"><strong>DeepLearning4J</strong></a>
    </td>
    <td>
      <list>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>面向 Java 的深度学习库</li>
                <li>导入并重新训练模型（<a href="https://pytorch.org/">PyTorch</a>、<a href="https://www.tensorflow.org/">TensorFlow</a>、<a href="https://keras.io/">Keras</a>）</li>
                <li>支持部署到 JVM 微服务环境、移动设备、物联网设备和 <a href="https://spark.apache.org/">Apache Spark</a></li>
      </list>
    </td>
  </tr>
  <tr>
    <td>
      <a href="https://github.com/TimefoldAI/"><strong>Timefold</strong></a>
    </td>
    <td>
      <list>
        <li>模型构建</li>
      </list>
    </td>
    <td>
      <list>
                <li>用于求解规划优化问题的工具</li>
                <li>兼容面向对象和函数式编程</li>
      </list>
    </td>
  </tr>
</table>
