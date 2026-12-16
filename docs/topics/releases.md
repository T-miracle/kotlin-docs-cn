[//]: # (title: Kotlin 版本发布与升级)

<web-summary>了解 Kotlin 的版本类型、各类版本的升级方法以及历次发布记录。</web-summary>

<tldr>
    <p>Kotlin 最新版本：<strong>%kotlinVersion%</strong></p>
    <p>请参阅 <a href="%kotlinLatestWhatsnew%">Kotlin 2.5.0 新特性</a><!--，并在<a href="%kotlinLatestUrl%">变更日志</a>中查看修复详情-->。</p>
</tldr>

本文介绍 Kotlin 的发布周期和版本类型，列出历史版本和后续发布计划，并说明如何升级到指定版本。

从 Kotlin 2.0.0 起，我们发布以下几类版本：

* **语言版本**（2._x_._0_）：带来语言的重大变更，并包含工具更新。每 6 个月发布一次。
* **工具版本**（2._x_._20_）：在相应语言版本发布 3 个月后推出，包含工具更新、性能改进和缺陷修复。
* **修复版本**（2._x_._yz_）：修复已发布版本中的缺陷，没有固定的发布时间表。

> 例如，语言版本 2.2.0 之后只发布了一个工具版本 2.2.20 和一个修复版本 2.2.21。
>
{style="tip"}

每次发布语言和工具版本时，我们还会提供多个预览版（_EAP_），方便你在新功能正式发布之前试用。详情请参阅[参与 Kotlin 抢先体验计划](eap.md)。

> 要接收 Kotlin 新版本通知，可以订阅 [Kotlin 电子通讯](https://lp.jetbrains.com/subscribe-to-kotlin-news/)，关注 [Kotlin 在 X 上的账号](https://x.com/kotlin)，或在 [Kotlin 的 GitHub 仓库](https://github.com/JetBrains/kotlin)中启用 **Watch | Custom | Releases**。
>
{style="note"}

## 后续版本发布计划 {id=upcoming-kotlin-releases}

Kotlin 稳定版的预计发布时间如下：

* **2.5.20**：计划于 2027 年 3 月发布。
* **2.6.0**：计划于 2027 年 6 月发布。

## 升级 Kotlin 版本 {id=update-to-a-new-kotlin-version}

要将项目升级到新版本，请在构建系统中更新 Kotlin 版本。

### Gradle

要升级到 Kotlin %kotlinVersion%，请在 `build.gradle(.kts)` 文件中修改 Kotlin Gradle 插件的版本：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    // 将 `<...>` 替换为适合你目标环境的插件名称
    kotlin("<...>") version "%kotlinVersion%"
    // 例如，如果你的目标环境是 JVM：
    // kotlin("jvm") version "%kotlinVersion%"
    // If your target is Kotlin Multiplatform:
    // kotlin("multiplatform") version "%kotlinVersion%"
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    // 将 `<...>` 替换为适合你目标环境的插件名称
    id 'org.jetbrains.kotlin.<...>' version '%kotlinVersion%'
    // 例如，如果你的目标环境是 JVM：
    // id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
    // If your target is Kotlin Multiplatform:
    // id 'org.jetbrains.kotlin.multiplatform' version '%kotlinVersion%'
}
```

</tab>
</tabs>

如果项目是用早期 Kotlin 版本创建的，请检查是否还需要[更新项目中使用的 kotlinx 库](gradle-configure-project.md#set-a-dependency-on-a-kotlinx-library)。

迁移到新的语言版本时，可以使用 Kotlin 插件提供的迁移工具。

> 有关在项目中使用 Gradle 的更多信息，请参阅[配置 Gradle 项目](gradle-configure-project.md)。
>
{style="tip"}

### Maven

要升级到 Kotlin %kotlinVersion%，请在 `pom.xml` 文件中修改版本号：

```xml
<properties>
    <kotlin.version>%kotlinVersion%</kotlin.version>
</properties>
```

也可以在 `pom.xml` 文件中修改 `kotlin-maven-plugin` 的版本：

```xml
<plugins>
    <plugin>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-maven-plugin</artifactId>
        <version>%kotlinVersion%</version>
    </plugin>
</plugins>
```

如果项目是用早期 Kotlin 版本创建的，请检查是否还需要[更新项目中使用的 kotlinx 库](maven-set-dependencies.md#dependency-on-a-kotlinx-library)。

> 有关在项目中使用 Maven 的更多信息，请参阅 [Maven](maven.md)。
>
{style="tip"}

## IDE 支持 {id=ide-support}

[IntelliJ IDEA](https://www.jetbrains.com/idea/download/) 和 [Android Studio](https://developer.android.com/kotlin/get-started) 均内置完整的 Kotlin 支持。

## 标准库安全支持 {id=standard-library-security-support}

从 Kotlin 2.4.0 起，Kotlin JVM 标准库的每个发布系列都有 18 个月的支持期。语言版本（2._x_._0_）与随后的工具版本（2._x_._20_）属于同一发布系列（2._x_）。

如果发现影响 Kotlin JVM 标准库的安全漏洞，我们会同时发布以下修复版本：

* 基于该系列的最新 Kotlin 版本发布包含安全修复的版本。
* 为仍在支持期内的其他发布系列分别发布修复版本。

例如，假设发现安全漏洞时最新的 Kotlin 版本是 2.5.20，那么在 2.5 系列中，我们只针对 2.5.20 发布修复版本，不再单独为 2.5.0 发布修复版本。

下表列出了 Kotlin 的各个版本及其支持期限：

<table>
    <tr>
        <th>Kotlin 发布系列</th>
        <th>发布日期</th>
        <th>支持结束日期</th>
        <th>最新版本</th>
    </tr>
    <tr>
        <td><strong>2.5</strong>
        </td>
        <td>
            <p>2026 年 12 月 2 日</p>
        </td>
        <td>
            <p>2028 年 6 月 2 日</p>
        </td>
        <td>
            <p>2.5.0</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.4</strong>
        </td>
        <td>
            <p>2026 年 6 月 3 日</p>
        </td>
        <td>
            <p>2027 年 12 月 3 日</p>
        </td>
        <td>
            <p>2.4.21</p>
        </td>
    </tr>
</table>

> 欢迎反馈你发现的安全问题。如果在 Kotlin 中发现问题，请直接在[问题跟踪系统](https://youtrack.jetbrains.com/newIssue?project=KT&c=Type%20Security%20Problem)中报告，或给我们[发送邮件](mailto:security@jetbrains.com)。
>
{style="tip"}

<anchor name="release-details"/>
## 发布历史 {id=release-history}

下表列出了以往 Kotlin 版本的详细信息：

> 你也可以试用 [Kotlin 抢先体验计划（EAP）版本](eap.md#build-details)。
>
{style="tip"}

<table>
    <tr>
        <th>构建信息</th>
        <th>构建亮点</th>
    </tr>
    <tr>
        <td><strong>2.5.0</strong>
            <p>发布日期：<strong>2026 年 12 月 2 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.5.0" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>语言版本。Kotlin/Wasm 进入稳定阶段。此版本引入新的语言特性，部分已有特性也趋于稳定。此外，还包含工具更新、多平台性能改进及重要修复。</p>
            <p>详情请参阅 <a href="whatsnew25.md" target="_blank">Kotlin 2.5.0 新特性</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.4.21</strong>
            <p>发布日期：<strong>2026 年 10 月 8 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.21" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>Kotlin 2.4 系列的修复版本。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.21">变更日志</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.4.20</strong>
            <p>发布日期：<strong>2026 年 9 月 7 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.20" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>工具版本。新增实验性功能和稳定功能，改进性能，修复缺陷并更新工具。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.20">变更日志</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.4.10</strong>
            <p>发布日期：<strong>2026 年 7 月 14 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.10" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>Kotlin 2.4.0 的修复版本。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.10">变更日志</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.4.0</strong>
            <p>发布日期：<strong>2026 年 6 月 3 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.4.0" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>语言版本。引入新的语言特性，部分已有特性进入稳定阶段。还包含工具更新、各平台的性能改进和重要修复。</p>
            <p>详情请参阅 <a href="whatsnew24.md" target="_blank">Kotlin 2.4.0 新特性</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.3.21</strong>
            <p>发布日期：<strong>2026 年 4 月 23 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.21" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>Kotlin 2.3.20 的修复版本。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.21">变更日志</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.3.20</strong>
            <p>发布日期：<strong>2026 年 3 月 16 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.20" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>工具版本，包含性能改进、缺陷修复和工具更新。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.20">变更日志</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.3.10</strong>
            <p>发布日期：<strong>2026 年 2 月 5 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.10" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>Kotlin 2.3.0 的修复版本，改进了性能，并修复了一个涉及 <a href="https://youtrack.jetbrains.com/issue/KT-83984"><code>kotlinx.serialization</code> 的罕见竞态条件问题</a>。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.10">变更日志</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.3.0</strong>
            <p>发布日期：<strong>2025 年 12 月 16 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.3.0" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>语言版本。引入新的语言特性，部分已有特性进入稳定阶段。还包含工具更新、各平台的性能改进和重要修复。</p>
            <p>详情请参阅 <a href="whatsnew23.md" target="_blank">Kotlin 2.3.0 新特性</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.2.21</strong>
            <p>发布日期：<strong>2025 年 10 月 23 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.2.21" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>修复版本。新增对 Xcode 26 的支持，并包含其他改进和缺陷修复。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.2.21">变更日志</a>。</p>
    </td>
    </tr>
    <tr>
        <td><strong>2.2.20</strong>
            <p>发布日期：<strong>2025 年 9 月 10 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.2.20" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>Kotlin 2.2.0 对应的工具版本，包含 Web 开发方面的重要变更和其他改进。</p>
            <p>详情请参阅 <a href="whatsnew2220.md" target="_blank">Kotlin 2.2.20 新特性</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.2.10</strong>
            <p>发布日期：<strong>2025 年 8 月 14 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.2.10" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>Kotlin 2.2.0 的修复版本。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.2.10">变更日志</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.2.0</strong>
            <p>发布日期：<strong>2025 年 6 月 23 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.2.0" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>语言版本。引入新的语言特性，部分已有特性进入稳定阶段。还包含工具更新、各平台的性能改进和重要修复。</p>
            <p>详情请参阅 <a href="whatsnew22.md" target="_blank">Kotlin 2.2.0 新特性</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.1.21</strong>
            <p>发布日期：<strong>2025 年 5 月 13 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.1.21" target="_blank">GitHub 发布页</a></p>
        </td>
        <td>
            <p>Kotlin 2.1.20 的修复版本。</p>
            <p>详情请参阅<a href="https://github.com/JetBrains/kotlin/releases/tag/v2.1.21">变更日志</a>。</p>
        </td>
    </tr>
   <tr>
        <td><strong>2.1.20</strong>
            <p>发布日期: <strong>2025.3.20</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.1.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
           <p>Kotlin 2.1.0 的工具版本，包含新的实验性功能、性能改进和缺陷修复。</p>
            <p>了解更多关于 Kotlin 2.1.20 的信息，请参阅 <a href="whatsnew2120.md" target="_blank">Kotlin 2.1.20 新特性</a> 。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.1.10</strong>
            <p>发布日期: <strong>2025.1.27</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.1.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 2.1.0 的修复版本</p>
            <p>更多详情，请参阅 <a href="https://github.com/JetBrains/kotlin/releases/tag/v2.1.10">更新日志</a> 。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.1.0</strong>
            <p>发布日期: <strong>2024 年 11 月 27 日</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.1.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>本次版本更新引入了新的语言特性。</p>
            <p>了解更多关于 Kotlin 2.1.0 的信息，请参阅 <a href="whatsnew21.md" target="_blank">Kotlin 2.1.0 新特性</a> 。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.0.21</strong>
            <p>发布日期： <strong>2024.10.10</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.0.21" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>这是 Kotlin 2.0.20 的修复版本</p>
            <p>更多详情，请参考 <a href="https://github.com/JetBrains/kotlin/releases/tag/v2.0.21">更新日志</a> 。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.0.20</strong>
            <p>发布日期: <strong>2024.8.22</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.0.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 2.0.0 的工具版本，包含性能改进和缺陷修复。新增特性还包括 Kotlin/Native 垃圾回收器中的并发标记、Kotlin 通用标准库中对 UUID 的支持、Compose 编译器更新，以及对 Gradle 8.8 的支持。</p>
            <p>在 <a href="whatsnew2020.md" target="_blank">Kotlin 2.0.20 的新特性</a> 中了解更多信息。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.0.10</strong>
            <p>发布日期: <strong>2024.8.6</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.0.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 2.0.0 的修复版本。</p>
            <p>在 <a href="whatsnew20.md" target="_blank">Kotlin 2.0.0 的新特性</a> 中了解更多信息。</p>
        </td>
    </tr>
    <tr>
        <td><strong>2.0.0</strong>
            <p>发布日期： <strong>2024.5.21</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v2.0.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>语言版本。Kotlin K2 编译器进入稳定阶段。</p>
            <p>在 <a href="whatsnew20.md" target="_blank">Kotlin 2.0.0 新特性</a> 中了解更多关于 Kotlin 2.0.0 的信息。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.9.25</strong>
            <p>发布日期： <strong>2024.7.19</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.25" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.9.20、1.9.21、1.9.22、1.9.23 和 1.9.24 的修复版本。</p>
            <p>了解有关 Kotlin 1.9.20 的更多信息，请参阅 <a href="whatsnew1920.md" target="_blank">Kotlin 1.9.20 的新增功能</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.9.24</strong>
            <p>发布日期： <strong>2024.5.7</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.24" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.9.20、1.9.21、1.9.22 和 1.9.23 的修复版本。</p>
            <p>了解有关 Kotlin 1.9.20 的更多信息： <a href="whatsnew1920.md" target="_blank">Kotlin 1.9.20 的新增功能</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.9.23</strong>
            <p>发布日期： <strong>2024.3.7</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.23" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.9.20、1.9.21 和 1.9.22 的修复版本。</p>
            <p>了解有关 Kotlin 1.9.20 的更多信息： <a href="whatsnew1920.md" target="_blank">Kotlin 1.9.20 的新增功能</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.9.22</strong>
            <p>发布日期： <strong>2023.12.21</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.22" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.9.20 和 1.9.21 的修复版本。</p>
            <p>了解有关 Kotlin 1.9.20 的更多信息： <a href="whatsnew1920.md" target="_blank">Kotlin 1.9.20 的新增功能</a>。</p>
        </td>
    </tr>
    <tr>
      <td><strong>1.9.21</strong>
          <p>发布日期： <strong>2023年11月23日</strong></p>
          <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.21" target="_blank">GitHub 上的发布</a></p>
      </td>
      <td>
          <p>Kotlin 1.9.20 的修复版本。</p>
          <p>了解有关 Kotlin 1.9.20 的更多信息： <a href="whatsnew1920.md" target="_blank">Kotlin 1.9.20 的新增功能</a>。</p>
      </td>
  </tr>
    <tr>
        <td><strong>1.9.20</strong>
            <p>发布日期: <strong>2023.11.1</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>功能版本。Kotlin K2 编译器进入 Beta 阶段，Kotlin Multiplatform 进入稳定阶段。</p>
            <p>了解更多信息：</p>
            <list>
                <li><a href="whatsnew1920.md" target="_blank">Kotlin 1.9.20 的新增功能</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.9.10</strong>
            <p>发布日期: <strong>2023.8.23</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.9.0 的修复版本。</p>
            <p>要详细了解 Kotlin 1.9.0，请参阅 <a href="whatsnew19.md" target="_blank">Kotlin 1.9.0 的新增功能</a>。</p>
            <note>对于 Android Studio Giraffe 和 Hedgehog，Kotlin 插件 1.9.10 将随下一次 Android Studio 更新提供。</note>
        </td>
    </tr>
    <tr>
        <td><strong>1.9.0</strong>
            <p>发布日期: <strong>2023.7.6</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.9.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>一个功能版本，包括 Kotlin K2 编译器更新、用于获取枚举条目的新 API、创建左闭右开区间的新运算符、
                Kotlin Multiplatform 中 Gradle 配置缓存的预览、Kotlin Multiplatform 中 Android 目标支持的变更，
                以及 Kotlin/Native 中自定义内存分配器的预览。
            </p>
            <p>更多信息请参阅：</p>
            <list>
                <li><a href="whatsnew19.md" target="_blank">Kotlin 1.9.0 的新增功能</a></li>
                <li><a href="https://www.youtube.com/embed/fvwTZc-dxsM" target="_blank">Kotlin 新特性介绍视频（YouTube）</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.8.22</strong>
            <p>发布日期: <strong>2023.6.8</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.8.22" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.8.20 的修复版本。</p>
            <p>要详细了解 Kotlin 1.8.20，请参阅 <a href="whatsnew1820.md" target="_blank">Kotlin 1.8.20 的新增功能</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.8.21</strong>
            <p>发布日期: <strong>2023.4.25</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.8.21" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.8.20 的修复版本。</p>
            <p>要详细了解 Kotlin 1.8.20，请参阅 <a href="whatsnew1820.md" target="_blank">Kotlin 1.8.20 的新增功能</a>。</p>
            <note>对于 Android Studio Flamingo 和 Giraffe，Kotlin 插件 1.8.21 将随下一次 Android Studio 更新提供。</note>
        </td>
    </tr>
    <tr>
        <td><strong>1.8.20</strong>
            <p>发布日期: <strong>2023.4.3</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.8.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>一个功能版本，包括 Kotlin K2 编译器更新、`AutoCloseable` 接口和标准库中的
                Base64 编码、新的默认启用的 JVM 增量编译，以及新的 Kotlin/Wasm 编译器后端。
            </p>
            <p>更多信息请参阅：</p>
            <list>
                <li><a href="whatsnew1820.md" target="_blank">Kotlin 1.8.20 的新增功能</a></li>
                <li><a href="https://youtu.be/R1JpkpPzyBU" target="_blank">Kotlin 新特性介绍视频（YouTube）</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.8.10</strong>
            <p>发布日期: <strong>2023.2.2</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.8.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.8.0 的修复版本。</p>
            <p>详细了解 <a href="https://github.com/JetBrains/kotlin/releases/tag/v1.8.0" target="_blank">Kotlin 1.8.0</a>。</p>
            <note>对于 Android Studio Electric Eel 和 Flamingo，Kotlin 插件 1.8.10 将随下一次 Android Studio 更新提供。</note>
        </td>
    </tr>
    <tr>
        <td><strong>1.8.0</strong>
            <p>发布日期: <strong>2022.12.28</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.8.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>功能版本。提升 kotlin-reflect 性能，为 JVM 新增递归复制或删除目录内容的实验性函数，并改进与 Objective-C 和 Swift 的互操作。</p>
            <p>了解更多信息：</p>
            <list>
                <li><a href="whatsnew18.md" target="_blank">Kotlin 1.8.0 的新增功能</a></li>
                <li><a href="compatibility-guide-18.md" target="_blank">Kotlin 1.8.0 兼容性指南</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.7.21</strong>
            <p>发布日期: <strong>2022.11.9</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.7.21" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.7.20 的修复版本。</p>
            <p>要详细了解 Kotlin 1.7.20，请参阅 <a href="whatsnew1720.md" target="_blank">Kotlin 1.7.20 的新增功能</a>。</p>
            <note>对于 Android Studio Dolphin、Electric Eel 和 Flamingo，Kotlin 插件 1.7.21 将随下一次 Android Studio 更新提供。</note>
        </td>
    </tr>
    <tr>
        <td><strong>1.7.20</strong>
            <p>发布日期: <strong>2022.9.29</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.7.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>一个增量版本，包含新的语言特性、Kotlin K2 编译器对多个编译器插件的支持、新的默认启用的
                Kotlin/Native 内存管理器，以及对 Gradle 7.1 的支持。
            </p>
            <p>更多信息请参阅：</p>
            <list>
                <li><a href="whatsnew1720.md" target="_blank">Kotlin 1.7.20 的新增功能</a></li>
                <li><a href="https://youtu.be/OG9npowJgE8" target="_blank">Kotlin 新特性介绍视频（YouTube）</a></li>
                <li><a href="compatibility-guide-1720.md" target="_blank">Kotlin 1.7.20 兼容性指南</a></li>
            </list>
            <p>详细了解 <a href="https://github.com/JetBrains/kotlin/releases/tag/v1.7.20" target="_blank">Kotlin 1.7.20</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.7.10</strong>
            <p>发布日期: <strong>2022.7.7</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.7.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.7.0 的修复版本。</p>
            <p>详细了解 <a href="https://github.com/JetBrains/kotlin/releases/tag/v1.7.0" target="_blank">Kotlin 1.7.0</a>。</p>
            <note>对于 Android Studio Dolphin（213）和 Android Studio Electric Eel（221），Kotlin 插件 1.7.10 将随下一次 Android Studio 更新提供。</note>
        </td>
    </tr>
    <tr>
        <td><strong>1.7.0</strong>
            <p>发布日期: <strong>2022.6.9</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.7.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>功能版本。面向 JVM 的 Kotlin K2 编译器进入 Alpha 阶段，部分语言特性和实验性 API 进入稳定阶段，并包含多项性能改进。</p>
            <p>了解更多信息：</p>
            <list>
                <li><a href="whatsnew17.md" target="_blank">Kotlin 1.7.0 的新增功能</a></li>
                <li><a href="https://youtu.be/54WEfLKtCGk" target="_blank">Kotlin 新特性介绍视频（YouTube）</a></li>
                <li><a href="compatibility-guide-17.md" target="_blank">Kotlin 1.7.0 兼容性指南</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.6.21</strong>
            <p>发布日期: <strong>2022.4.20</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.6.21" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.6.20 的修复版本。</p>
            <p>详细了解 <a href="whatsnew1620.md" target="_blank">Kotlin 1.6.20</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.6.20</strong>
            <p>发布日期: <strong>2022.4.4</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.6.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>增量版本，主要改进包括：</p>
            <list>
                <li>上下文接收者原型</li>
                <li>支持对函数式接口构造函数的可调用引用</li>
                <li>Kotlin/Native：新内存管理器的性能改进</li>
                <li>多平台项目默认采用分层结构</li>
                <li>Kotlin/JS：IR 编译器改进</li>
                <li>Gradle：编译器执行策略</li>
            </list>
            <p>详细了解 <a href="whatsnew1620.md" target="_blank">Kotlin 1.6.20</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.6.10</strong>
            <p>发布日期: <strong>2021.12.14</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.6.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.6.0 的修复版本。</p>
            <p>详细了解 <a href="https://github.com/JetBrains/kotlin/releases/tag/v1.6.0" target="_blank">Kotlin 1.6.0</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.6.0</strong>
            <p>发布日期: <strong>2021.11.16</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.6.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>功能版本。新增语言特性，改进性能，并将部分实验性 API 提升为稳定 API。</p>
            <p>了解更多信息：</p>
            <list>
                <li><a href="https://blog.jetbrains.com/kotlin/2021/11/kotlin-1-6-0-is-released/" target="_blank">发布博文</a></li>
                <li><a href="whatsnew16.md" target="_blank">Kotlin 1.6.0 的新增功能</a></li>
                <li><a href="compatibility-guide-16.md" target="_blank">兼容性指南</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.5.32</strong>
            <p>发布日期: <strong>2021.11.29</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.5.32" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.5.31 的修复版本。</p>
            <p>详细了解 <a href="whatsnew1530.md" target="_blank">Kotlin 1.5.30</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.5.31</strong>
            <p>发布日期: <strong>2021.9.20</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.5.31" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.5.30 的修复版本。</p>
            <p>详细了解 <a href="whatsnew1530.md" target="_blank">Kotlin 1.5.30</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.5.30</strong>
            <p>发布日期: <strong>2021.8.23</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.5.30" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>增量版本，主要改进包括：</p>
            <list>
                <li>支持在 JVM 上实例化注解类</li>
                <li>改进的选择加入要求机制和类型推断</li>
                <li>Beta 版 Kotlin/JS IR 后端</li>
                <li>支持 Apple Silicon 目标</li>
                <li>改进了 CocoaPods 支持</li>
                <li>Gradle：Java 工具链支持和改进的守护进程配置</li>
            </list>
            <p>了解更多信息：</p>
            <list>
                <li><a href="https://blog.jetbrains.com/kotlin/2021/08/kotlin-1-5-30-released/" target="_blank">发布博文</a></li>
                <li><a href="whatsnew1530.md" target="_blank">Kotlin 1.5.30 新特性</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.5.21</strong>
            <p>发布日期: <strong>2021.7.13</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.5.21" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.5.20 的修复版本。</p>
            <p>详细了解 <a href="whatsnew1520.md" target="_blank">Kotlin 1.5.20</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.5.20</strong>
            <p>发布日期: <strong>2021.6.24</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.5.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>增量版本，主要改进包括：</p>
            <list>
                <li>默认情况下通过 JVM 上的 <code>invokedynamic</code> 进行字符串连接</li>
                <li>改进了对 Lombok 的支持和对 JSpecify 的支持</li>
                <li>Kotlin/Native：支持将 KDoc 导出到 Objective-C 头文件，并提高在同一数组内调用 <code>Array.copyInto()</code> 的性能</li>
                <li>Gradle：注解处理器的类加载器缓存以及对 <code>--parallel</code> Gradle 属性的支持</li>
                <li>统一标准库函数在不同平台上的行为</li>
            </list>
            <p>了解更多信息：</p>
            <list>
                <li><a href="https://blog.jetbrains.com/kotlin/2021/06/kotlin-1-5-20-released/" target="_blank">发布博文</a></li>
                <li><a href="whatsnew1520.md" target="_blank">Kotlin 1.5.20 的新增功能</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.5.10</strong>
            <p>发布日期: <strong>2021.5.24</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.5.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.5.0 的修复版本。</p>
            <p>详细了解 <a href="https://blog.jetbrains.com/kotlin/2021/05/kotlin-1-5-0-released/" target="_blank">Kotlin 1.5.0</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.5.0</strong>
            <p>发布日期: <strong>2021.5.5</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.5.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>功能版本。新增语言特性，改进性能，并将部分实验性 API 提升为稳定 API。</p>
            <p>了解更多信息：</p>
            <list>
                <li><a href="https://blog.jetbrains.com/kotlin/2021/05/kotlin-1-5-0-released/" target="_blank">发布博文</a></li>
                <li><a href="whatsnew15.md" target="_blank">Kotlin 1.5.0 的新增功能</a></li>
                <li><a href="compatibility-guide-15.md" target="_blank">兼容性指南</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.4.32</strong>
            <p>发布日期: <strong>2021.3.22</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.4.32" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.4.30 的修复版本。</p>
            <p>详细了解 <a href="whatsnew1430.md" target="_blank">Kotlin 1.4.30</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.4.31</strong>
            <p>发布日期: <strong>2021.2.25</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.4.31" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.4.30 的修复版本</p>
            <p>详细了解 <a href="whatsnew1430.md" target="_blank">Kotlin 1.4.30</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.4.30</strong>
            <p>发布日期: <strong>2021.2.3</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.4.30" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>增量版本，主要改进包括：</p>
            <list>
                <li>新的 JVM 后端，现已推出 Beta 版</li>
                <li>新语言功能预览</li>
                <li>改进了 Kotlin/Native 性能</li>
                <li>标准库 API 改进</li>
            </list>
            <p>了解更多信息：</p>
            <list>
                <li><a href="https://blog.jetbrains.com/kotlin/2021/02/kotlin-1-4-30-released/" target="_blank">发布博文</a></li>
                <li><a href="whatsnew1430.md" target="_blank">Kotlin 1.4.30 的新增功能</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.4.21</strong>
            <p>发布日期: <strong>2020.12.7</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.4.21" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.4.20 的修复版本</p>
            <p>详细了解 <a href="whatsnew1420.md" target="_blank">Kotlin 1.4.20</a>。</p>
        </td>
    </tr>
    <tr>
        <td><strong>1.4.20</strong>
            <p>发布日期: <strong>2020.11.23</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.4.20" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>增量版本，主要改进包括：</p>
            <list>
                <li>支持新的 JVM 功能，例如通过 <code>invokedynamic</code> 进行字符串连接</li>
                <li>改进了 Kotlin 跨平台移动项目的性能和异常处理</li>
                <li>JDK 路径扩展：<code>Path("dir") / "file.txt"</code></li>
            </list>
            <p>了解更多信息：</p>
            <list>
                <li><a href="https://blog.jetbrains.com/kotlin/2020/11/kotlin-1-4-20-released/" target="_blank">发布博文</a></li>
                <li><a href="whatsnew1420.md" target="_blank">Kotlin 1.4.20 的新增功能</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.4.10</strong>
            <p>发布日期: <strong>2020.9.7</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.4.10" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.4.0 的修复版本。</p>
            <p>了解有关 <a href="https://blog.jetbrains.com/kotlin/2020/08/kotlin-1-4-released-with-a-focus-on-quality-and-performance/" target=" 的更多信息_blank">Kotlin 1.4.0</a>。</p>
         </td>
    </tr>
    <tr>
        <td><strong>1.4.0</strong>
            <p> 发布日期: <strong>2020.8.17</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.4.0" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>该功能版本包含许多功能和改进，主要关注质量和性能。</p>
            <p>了解更多信息：</p>
            <list>
                <li><a href="https://blog.jetbrains.com/kotlin/2020/08/kotlin-1-4-released-with-a-focus-on-quality-and-performance/" target="_blank">发布博文</a></li>
                <li><a href="whatsnew14.md" target="_blank">Kotlin 1.4.0 的新增功能</a></li>
                <li><a href="compatibility-guide-14.md" target="_blank">兼容性指南</a></li>
                <li><a href="whatsnew14.md#migrating-to-kotlin-1-4-0" target="_blank">迁移到 Kotlin 1.4.0</a></li>
            </list>
        </td>
    </tr>
    <tr>
        <td><strong>1.3.72</strong>
            <p> 发布日期: <strong>2020.4.15</strong></p>
            <p><a href="https://github.com/JetBrains/kotlin/releases/tag/v1.3.72" target="_blank">GitHub 上的发布</a></p>
        </td>
        <td>
            <p>Kotlin 1.3.70 的修复版本。</p>
            <p>详细了解 <a href="https://blog.jetbrains.com/kotlin/2020/03/kotlin-1-3-70-released/" target="_blank">Kotlin 1.3.70</a>。</p>
        </td>
    </tr>
</table>
