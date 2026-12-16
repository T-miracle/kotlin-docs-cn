[//]: # (title: Kotlin/Native 二进制选项)

本页列出了一些配置 Kotlin/Native [最终二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)时常用的二进制选项，并介绍如何在项目中设置它们。

## 如何启用 {id="how-to-enable"}

可以在 `gradle.properties` 文件或构建文件中启用二进制选项，也可以将其作为编译器实参传入。

### 在 Gradle 属性中设置 {id="in-gradle-properties"}

可以在项目的 `gradle.properties` 文件中通过 `kotlin.native.binary` 属性设置二进制选项。例如：

```none
kotlin.native.binary.latin1Strings=true
```

### 在构建文件中设置 {id="in-your-build-file"}

在项目的 `build.gradle.kts` 文件中，可以通过以下方式设置二进制选项。

* 使用 `binaryOption` 属性为特定二进制文件设置选项。例如：

  ```kotlin
  kotlin {
      iosArm64 {
          binaries {
              framework {
                  binaryOption("smallBinary", "true")
              }
          }
      }
  }
  ```

* 在 `freeCompilerArgs` 属性中以 `-Xbinary=$option=$value` 的形式指定编译器选项。例如：

  ```kotlin
  kotlin {
      iosArm64 {
          compilations.configureEach {
              compilerOptions.configure {
                  freeCompilerArgs.add("-Xbinary=smallBinary=true")
              }
          }
      }
  }
  ```

### 在命令行编译器中设置 {id="in-the-command-line-compiler"}

在命令行中运行[Kotlin/Native 编译器](native-get-started.md#using-the-command-line-compiler)时，可以直接用 `-Xbinary=$option=$value` 的形式传入二进制选项。例如：

```bash
kotlinc-native main.kt -Xbinary=enableSafepointSignposts=true
```

## 二进制选项 {id="binary-options"}

> 下表仅列出主要选项，未涵盖所有可用选项。
>
{style="note"}

<table sticky-header="true">
    <tr>
        <td width="100">选项</td>
        <td width="50">可选值</td>
        <td width="150">说明</td>
        <td width="80">状态</td>
    </tr>
    <tr>
        <td><a href="native-improving-compilation-time.md#enable-caches-for-release-binaries"><code>enableReleaseBinaryCache</code></a></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>允许编译器在发布模式下使用缓存，舍弃部分编译器优化以加快构建速度。</td>
        <td>自 2.4.20 起提供，处于实验阶段</td>
    </tr>
    <tr>
        <td><a href="native-objc-interop.md#explicit-parameter-names-in-objective-c-block-types"><code>objcExportBlockExplicitParameterNames</code></a></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>为导出的 Objective-C 头文件中的函数类型添加显式形参名。</td>
        <td>自 2.2.20 起提供，处于实验阶段</td>
    </tr>
    <tr>
        <td><a href="whatsnew2220.md#smaller-binary-size-for-release-binaries"><code>smallBinary</code></a></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>减小发布版二进制文件的体积。</td>
        <td>自 2.2.20 起提供，处于实验阶段</td>
    </tr>
    <tr>
        <td><a href="whatsnew2220.md#support-for-stack-canaries-in-binaries"><code>stackProtector</code></a></td>
        <td>
            <list>
                <li><code>yes</code></li>
                <li><code>strong</code></li>
                <li><code>all</code></li>
                <li><code>no</code>（默认值）</li>
            </list>
        </td>
        <td>启用栈金丝雀（stack canary）保护。使用 <code>yes</code> 保护易受攻击的函数，使用 <code>all</code> 保护所有函数，使用 <code>strong</code> 则采用更严格的启发式判定规则。</td>
        <td>自 2.2.20 起可用</td>
    </tr>
    <tr>
        <td><a href="native-memory-manager.md#disable-allocator-paging"><code>pagedAllocator</code></a></td>
        <td>
            <list>
                <li><code>true</code>（默认值）</li>
                <li><code>false</code></li>
            </list>
        </td>
        <td>控制内存分配的分页（缓冲）机制。设为 <code>false</code> 时，内存分配器按对象逐个预留内存。</td>
        <td>自 2.2.0 起提供，处于实验阶段</td>
    </tr>
    <tr>
        <td><a href="native-memory-manager.md#enable-support-for-latin-1-strings"><code>latin1Strings</code></a></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>控制是否支持 Latin-1 编码的字符串，以减小应用二进制文件的体积并调整内存消耗。</td>
        <td>自 2.2.0 起提供，处于实验阶段</td>
    </tr>
    <tr>
        <td><a href="native-memory-manager.md#track-memory-consumption-on-apple-platforms"><code>mmapTag</code></a></td>
        <td><code>UInt</code></td>
        <td>控制内存标记。在 Apple 平台上跟踪内存消耗需要此功能。可用值为 <code>240</code> 到 <code>255</code>，默认值为 <code>246</code>。设为 <code>0</code> 时停用标记。</td>
        <td>自 2.2.0 起可用</td>
    </tr>
    <tr>
        <td><code>disableMmap</code></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>控制默认分配器。设为 <code>true</code> 时，使用 <code>malloc</code> 分配内存，取代 <code>mmap</code>。</td>
        <td>自 2.2.0 起可用</td>
    </tr>
    <tr>
        <td><a href="native-memory-manager.md#garbage-collector"><code>gc</code></a></td>
        <td>
            <list>
                <li><code>cms</code>（默认值）</li>
                <li><code>pmcs</code></li>
                <li><code>stwms</code></li>
                <li><a href="native-memory-manager.md#disable-garbage-collection"><code>noop</code></a></li>
            </list>
        </td>
        <td>控制垃圾回收行为。
            <list>
                <li><code>cms</code> 使用并发标记清除。</li>
                <li><code>pmcs</code> 使用并行标记、并发清除。</li>
                <li><code>stwms</code> 暂停所有应用线程，执行简单的标记清除。</li>
                <li><code>noop</code> 停用垃圾回收。</li>
            </list>
        </td>
        <td>自 2.4.0 起默认使用 <code>cms</code></td>
    </tr>
    <tr>
        <td><a href="native-memory-manager.md#garbage-collector"><code>gcMarkSingleThreaded</code></a></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>停用垃圾回收标记阶段的并行处理。当堆较大时，可能会延长 GC 暂停时间。</td>
        <td>自 1.7.20 起可用</td>
    </tr>
    <tr>
        <td><a href="native-memory-manager.md#monitor-gc-performance"><code>enableSafepointSignposts</code></a></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>启用对项目中 GC 相关暂停的跟踪，方便使用 Xcode Instruments 调试。</td>
        <td>自 2.0.20 起可用</td>
    </tr>
    <tr>
        <td><code>preCodegenInlineThreshold</code></td>
        <td><code>UInt</code></td>
        <td>
            <p>配置 Kotlin IR 编译器在实际生成代码前执行的内联优化步骤（默认停用）。</p>
            <p>建议将词法单元（编译器解析的代码单位）数量设为 40。</p>
        </td>
        <td>自 2.1.20 起提供，处于实验阶段</td>
    </tr>
    <tr>
        <td><a href="native-arc-integration.md#deinitializers"><code>objcDisposeOnMain</code></a></td>
        <td>
            <list>
                <li><code>true</code>（默认值）</li>
                <li><code>false</code></li>
            </list>
        </td>
        <td>控制 Swift/Objective-C 对象的析构操作。设为 <code>false</code> 时，析构操作从主线程移到专用 GC 线程上执行。</td>
        <td>自 1.9.0 起可用</td>
    </tr>
    <tr>
        <td><a href="native-arc-integration.md#support-for-background-state-and-app-extensions"><code>appStateTracking</code></a></td>
        <td>
            <list>
                <li><code>enabled</code></li>
                <li><code>disabled</code>（默认值）</li>
            </list>
        </td>
        <td>
            <p>控制应用在后台运行时是否由计时器触发垃圾回收。</p>
            <p>设为 <code>enabled</code> 时，仅在内存消耗过高时触发 GC。</p>
       </td>
        <td>自 1.7.20 起提供，处于实验阶段</td>
    </tr>
    <tr>
        <td><code>bundleId</code></td>
        <td>
            <list>
                <li><code>String</code></li>
            </list>
        </td>
        <td>设置 <code>Info.plist</code> 文件中的包标识符（<code>CFBundleIdentifier</code>）。</td>
        <td>自 1.7.20 起可用</td>
    </tr>
    <tr>
        <td><code>bundleShortVersionString</code></td>
        <td>
            <list>
                <li><code>String</code></li>
            </list>
        </td>
        <td>设置 <code>Info.plist</code> 文件中的短版本号（<code>CFBundleShortVersionString</code>）。</td>
        <td>自 1.7.20 起可用</td>
    </tr>
    <tr>
        <td><code>bundleVersion</code></td>
        <td>
            <list>
                <li><code>String</code></li>
            </list>
        </td>
        <td>设置 <code>Info.plist</code> 文件中的包版本号（<code>CFBundleVersion</code>）。</td>
        <td>自 1.7.20 起可用</td>
    </tr>
    <tr>
        <td><code>sourceInfoType</code></td>
        <td>
            <list>
                <li><code>libbacktrace</code></li>
                <li><code>coresymbolication</code>（Apple 目标平台）</li>
                <li><code>noop</code>（默认值）</li>
            </list>
        </td>
        <td>
            <p>在异常的堆栈跟踪中添加文件位置和行号。</p>
            <p><code>coresymbolication</code> 仅适用于 Apple 目标平台，在 macOS 和 Apple 模拟器的调试模式下默认启用。</p>
        </td>
        <td>自 1.6.20 起提供，处于实验阶段</td>
    </tr>
    <!-- <tr>
        <td><code>objcExportReportNameCollisions</code></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>设为 <code>enabled</code> 时，如果导出到 Objective-C 期间发生名称冲突，则报告警告。</td>
        <td></td>
    </tr>
    <tr>
        <td><code>objcExportErrorOnNameCollisions</code></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>设为 <code>true</code> 时，如果导出到 Objective-C 期间发生名称冲突，则报告错误。</td>
        <td></td>
    </tr>
    <tr>
        <td><code>debugCompilationDir</code></td>
        <td><code>String</code></td>
        <td>指定已编译二进制文件中调试信息使用的目录路径。</td>
        <td></td>
    </tr>
    <tr>
        <td><code>fixedBlockPageSize</code></td>
        <td><code>UInt</code></td>
        <td>控制内存分配器中固定大小内存块使用的页大小。此项会影响内存分配性能和内存碎片。</td>
        <td></td>
    </tr>
    <tr>
        <td><code>gcMutatorsCooperate</code></td>
        <td>
            <list>
                <li><code>true</code></li>
                <li><code>false</code>（默认值）</li>
            </list>
        </td>
        <td>控制应用线程与垃圾回收器之间的协作。</td>
        <td></td>
    </tr>
    <tr>
        <td><code>auxGCThreads</code></td>
        <td><code>UInt</code></td>
        <td>指定用于垃圾回收的辅助线程数。</td>
        <td></td>
    </tr>
    <tr>
        <td><code>sanitizer</code></td>
        <td>
            <list>
                <li><code>address</code></li>
                <li><code>thread</code></li>
            </list>
        </td>
        <td>启用运行时检测工具，用于检测内存错误、数据竞争和未定义行为等问题。</td>
        <td>实验性</td>
    </tr> -->
</table>

> 有关稳定性级别的更多信息，请参阅相关[文档](components-stability.md#stability-levels-explained)。
> 
{style="tip"}

## 后续步骤 {id="what-s-next"}

了解如何[构建最终的原生二进制文件](https://kotlinlang.org/docs/multiplatform/multiplatform-build-native-binaries.html)。
