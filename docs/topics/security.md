[//]: # (title: 安全性)

<show-structure depth="1"/>

我们尽力避免产品中出现安全漏洞。为降低引入漏洞的风险，建议遵循以下最佳实践：

* 始终使用最新发布的 Kotlin 版本。出于安全考虑，我们使用以下 PGP 密钥为发布到 [Maven Central](https://central.sonatype.com/search?q=g:org.jetbrains.kotlin) 的制品签名：

  * 密钥 ID：**kt-a@jetbrains.com**
  * 指纹：**2FBA 29D0 8D2E 25EE 84C1 32C3 0729 A0AF F899 9A87**
  * 密钥规格：**RSA 3072**

* 使用应用各项依赖的最新版本。如果必须使用某个特定版本，请定期检查是否发现了新的安全漏洞。你可以参考 [GitHub 的指南](https://docs.github.com/en/code-security)，也可以在 [CVE 数据库](https://cve.mitre.org/cgi-bin/cvekey.cgi?keyword=kotlin)中查询已知漏洞。

从 Kotlin 2.4.0 起，Kotlin JVM 标准库的每个发布系列都享有 18 个月的支持期。语言版本（2._x_._0_）与随后的工具版本（2._x_._20_）属于同一发布系列（2._x_）。有关 JVM 标准库安全漏洞的处理方式，请参阅[标准库安全支持](releases.md#standard-library-security-support)。

欢迎向我们反馈发现的安全问题。如果在 Kotlin 中发现漏洞，请直接在[问题跟踪系统](https://youtrack.jetbrains.com/newIssue?project=KT&c=Type%20Security%20Problem)中报告，或给我们[发送邮件](mailto:security@jetbrains.com)。

有关负责任披露流程的详细信息，请参阅 [JetBrains 协调披露政策](https://www.jetbrains.com/legal/docs/terms/coordinated-disclosure/)。

## Kotlin 安全常见问题：Kotlin 制品中的 Protobuf 漏洞 {id=kotlin-security-faq-protobuf-vulnerabilities-in-kotlin-artifacts}
<!-- Separate when another entry added  -->

### 为什么安全扫描器会报告 Kotlin 制品中存在 Protobuf 漏洞？ {id=why-do-security-scanners-report-protobuf-vulnerabilities-in-kotlin-artifacts}

部分 Kotlin 制品内置了 Kotlin 团队在 `protobuf-javalite` 2.6.1 基础上修改的分支版本。因此，安全扫描器可能会报告与该 Protobuf 版本相关的 CVE。

其中两个漏洞会影响 Kotlin。两者都要求类路径中存在攻击者可控的类，可能导致元数据解析变慢，进而造成拒绝服务。

其他常见的 Protobuf 漏洞报告涉及 Kotlin 未使用的代码，或对应的漏洞已在 Kotlin 维护的分支中修复。

### 目前哪些 Protobuf 漏洞会影响 Kotlin？ {id=which-protobuf-cves-currently-affect-kotlin}

* [CVE-2022-3171](https://nvd.nist.gov/vuln/detail/CVE-2022-3171)
* [CVE-2022-3510](https://nvd.nist.gov/vuln/detail/CVE-2022-3510)

这两个漏洞都要求类路径中存在攻击者可控的类。攻击者可使 Protobuf 解析器在解析元数据时耗费过多时间，造成拒绝服务。

这两个漏洞均不会导致数据损坏、远程代码执行或其他类型的安全问题。

**临时解决方案**：避免将不受信任的类用作依赖项。

### 已报告的 Protobuf 漏洞中，哪些目前不影响 Kotlin？ {id=which-reported-protobuf-cves-don-t-currently-affect-kotlin}

* [CVE-2024-7254](https://nvd.nist.gov/vuln/detail/CVE-2024-7254) 已在 Kotlin 2.3 的 Protobuf 分支中修复（见 [KT-80597](https://youtrack.jetbrains.com/issue/KT-80597)）。安全扫描器仍可能对已修复的副本报告此漏洞。部分制品仍依赖受影响的旧版 `kotlin-reflect`，详见[还有其他已知问题吗？](#are-there-any-other-known-problems)。
* [CVE-2022-3509](https://nvd.nist.gov/vuln/detail/CVE-2022-3509) 不影响 Kotlin，因为 Kotlin 未使用受影响的文本格式解析器。
* [CVE-2021-22569](https://nvd.nist.gov/vuln/detail/CVE-2021-22569) 不影响 Kotlin。`kotlin-compiler` 和 `kotlin-compiler-embeddable` 制品内置的完整 `protobuf-java` 库仅用于测试，编译器代码无法访问它。
* [CVE-2015-5237](https://nvd.nist.gov/vuln/detail/CVE-2015-5237) 和 [CVE-2021-22570](https://nvd.nist.gov/vuln/detail/CVE-2021-22570) 仅影响 C++ 代码，因此不影响 Kotlin。

### 为什么 Kotlin 不能直接升级 Protobuf？ {id=why-can-t-kotlin-update-protobuf-to-a-newer-version}

升级 Protobuf 需要对兼容性处理和具体实现做出重大调整。技术细节见 [KT-74258 中的说明](https://youtrack.jetbrains.com/issue/KT-74258/IR-Bump-Protobuf-compiler-version#focus=Change-27-12595819.0-0)。

长期计划是用针对 Kotlin 使用场景优化的自定义生成器，替代编译器、`kotlin-reflect` 和 `kotlin-metadata-jvm` 对 Protobuf 的依赖。可通过以下 YouTrack 工单跟踪进展：

* [KT-80594：实现自定义 Protobuf 生成器](https://youtrack.jetbrains.com/issue/KT-80594)
* [KT-80595：实现针对元数据优化的 Protobuf 生成器](https://youtrack.jetbrains.com/issue/KT-80595)

### 哪些 Kotlin 制品内置了 Protobuf？ {id=which-kotlin-artifacts-bundle-protobuf}

以下制品内置了 Kotlin 团队在 `protobuf-javalite` 2.6.1 基础上修改的分支版本：

* `kotlin-compiler`
* `kotlin-reflect`
* `kotlin-metadata-jvm`
* `kotlin-build-tools-impl`
* `kotlin-compiler-embeddable`
* `kotlin-klib-commonizer-embeddable`

`kotlin-compiler` 和 `kotlin-compiler-embeddable` 制品还内置了完整的 `protobuf-java` 库，供测试使用。编译器代码无法访问该库，生产代码仅使用 `protobuf-javalite`。

### 还有其他已知问题吗？ {id=are-there-any-other-known-problems}

部分 Kotlin 制品（包括 2.4.21 和 2.5.0 版本）依赖 `kotlin-reflect:1.6.10`。这些制品包括 `kotlin-compiler`、`kotlin-compiler-embeddable`、`kotlin-daemon`、`kotlin-main-kts` 和脚本相关制品。

这个版本的 `kotlin-reflect` 受 [CVE-2024-7254](https://nvd.nist.gov/vuln/detail/CVE-2024-7254) 影响。利用该漏洞的前提是类路径中存在攻击者可控的类。

**临时解决方案**：如果项目内嵌 Kotlin 编译器，或通过 `kotlin-main-kts` 或 JSR-223 使用 Kotlin 脚本，请显式添加对 `kotlin-reflect` 2.3 或更高版本的依赖。
