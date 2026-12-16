[//]: # (title: Kotlin/Native 二进制文件的许可证文件)

与许多其他开源项目一样，Kotlin 依赖第三方代码。也就是说，Kotlin 项目中有一部分代码来自 JetBrains 和 Kotlin 编程语言贡献者之外的第三方。其中还可能包含衍生作品，例如从 C++ 改写为 Kotlin 的代码。

> 可以在我们的 GitHub 仓库中找到 Kotlin 所用第三方作品的许可证。
>
> * [Kotlin 编译器](https://github.com/JetBrains/kotlin/tree/master/license/third_party)
> * [Kotlin/Native](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/licenses/third_party)
>
{style="note"}

具体而言，Kotlin/Native 编译器生成的二进制文件可能包含第三方代码、数据或衍生作品。因此，这些二进制文件受相应第三方许可证条款和条件的约束。

在分发由 Kotlin/Native 编译的[最终二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)时，应始终在二进制发行包中附上必要的许可证文件，并确保用户能够访问和阅读这些文件。

对于下列各项目，请务必附上相应的许可证文件。

<table>
   <tr>
      <th>项目</th>
      <th>需附上的文件</th>
   </tr>
   <tr>
        <td><a href="https://kotlinlang.org/">Kotlin</a></td>
        <td rowspan="4">
         <list>
            <li><a href="https://github.com/JetBrains/kotlin/blob/master/license/LICENSE.txt">Apache License 2.0</a></li>
            <li><a href="https://github.com/JetBrains/kotlin/blob/master/kotlin-native/licenses/third_party/harmony_NOTICE.txt">Apache Harmony 版权声明</a></li>
         </list>
        </td>
   </tr>
   <tr>
        <td><a href="https://harmony.apache.org/">Apache Harmony</a></td>
   </tr>
   <tr>
        <td><a href="https://www.gwtproject.org/">GWT</a></td>
   </tr>
   <tr>
        <td><a href="https://guava.dev">Guava</a></td>
   </tr>
   <tr>
        <td><a href="https://github.com/ianlancetaylor/libbacktrace">libbacktrace</a></td>
        <td><a href="https://github.com/JetBrains/kotlin/blob/master/kotlin-native/licenses/third_party/libbacktrace_LICENSE.txt">附带版权声明的 BSD 三条款许可证</a></td>
   </tr>
   <tr>
        <td><a href="https://github.com/microsoft/mimalloc">mimalloc</a></td>
        <td>
          <p><a href="https://github.com/JetBrains/kotlin/blob/master/kotlin-native/licenses/third_party/mimalloc_LICENSE.txt">MIT 许可证</a></p>
          <p>如果设置了 <code>-Xallocator=mimalloc</code> 编译器选项，使用 mimalloc 替换默认的内存分配器，请附上此许可证。</p>
        </td>
   </tr>
   <tr>
        <td><a href="https://www.unicode.org/">Unicode 字符数据库</a></td>
        <td><a href="https://github.com/JetBrains/kotlin/blob/master/kotlin-native/licenses/third_party/unicode_LICENSE.txt">Unicode 许可证</a></td>
   </tr>
   <tr>
        <td>多生产者、多消费者有界队列</td>
        <td><a href="https://github.com/JetBrains/kotlin/blob/master/kotlin-native/licenses/third_party/mpmc_queue_LICENSE.txt">版权声明</a></td>
   </tr>
</table>

`mingwX64` 目标还需要附上以下许可证文件。

| 项目 | 需附上的文件 |
|---|---|
| [MinGW-w64 头文件和运行时库](https://www.mingw-w64.org/) | <list><li><a href="https://sourceforge.net/p/mingw-w64/mingw-w64/ci/master/tree/COPYING.MinGW-w64-runtime/COPYING.MinGW-w64-runtime.txt">MinGW-w64 运行时许可证</a></li><li><a href="https://sourceforge.net/p/mingw-w64/mingw-w64/ci/master/tree/mingw-w64-libraries/winpthreads/COPYING">Winpthreads 许可证</a></li></list> |

> 上述库均未要求将分发的 Kotlin/Native 二进制文件对应的源码开源。
>
{style="note"}
