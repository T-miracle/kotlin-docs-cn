[//]: # (title: Kotlin 项目中的代码质量工具)

<web-summary>了解如何将 ktlint、detekt、SonarQube、SonarCloud 和 Kover 等代码质量工具集成到 Kotlin 后端项目中。</web-summary>

代码质量工具可以帮助你落实编码规范、及早发现缺陷、衡量测试覆盖率，持续维护 Kotlin 项目的代码质量。本指南介绍如何将 [ktlint](https://ktlint.github.io/ktlint/latest/)、[detekt](https://detekt.dev/)、[SonarQube](https://www.sonarsource.com/products/sonarqube/)、[SonarCloud](https://www.sonarsource.com/products/sonarcloud/) 和 [Kover](https://kotlin.github.io/kotlinx-kover/) 等常用工具集成到使用 Maven 或 Gradle 构建的后端项目中。

## 使用 ktlint 设置代码格式 {id=code-formatting-with-ktlint}

[ktlint](https://github.com/ktlint/ktlint) 是 Kotlin 代码风格检查和格式化工具，无需额外配置就能按 Kotlin 官方[编码规范](coding-conventions.md)检查代码。

ktlint 会检查缩进、运算符两侧的空格、导入顺序、尾随逗号等规则。如果发现违规之处，构建就会失败，并显示文件名和行号。除了报告违规情况，ktlint 还能自动修复一些简单的问题。

按以下步骤将 ktlint 集成到项目中：

1. 在构建文件中添加插件：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```xml
   <!-- pom.xml -->
   <plugin>
       <groupId>com.github.gantsign.maven</groupId>
       <artifactId>ktlint-maven-plugin</artifactId>
       <version>3.7.1</version>
       <executions>
           <execution>
               <id>check</id>
               <goals>
                   <goal>check</goal>
               </goals>
           </execution>
       </executions>
   </plugin>
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```kotlin
   // build.gradle.kts
   plugins {
       id("org.jlleitschuh.gradle.ktlint") version "12.3.0"
   }
   ```

   </tab>
   </tabs>

2. 运行检查工具，检查代码风格：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```bash
   mvn ktlint:check
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```bash
   ./gradlew ktlintCheck
   ```

   </tab>
   </tabs>

3. （可选）在项目根目录添加 `.editorconfig` 文件来自定义规则。例如，要允许通配符导入并取消强制使用尾随逗号的要求，可以这样配置：

   ```ini
   [*.{kt,kts}]
   ij_kotlin_imports_layout = *
   ktlint_standard_trailing-comma-on-call-site = disabled
   ktlint_standard_trailing-comma-on-declaration-site = disabled
   ```

   默认情况下，ktlint 遵循 Kotlin 官方编码规范。如果希望使用与之有较大差异的 [Android Kotlin 风格指南](https://developer.android.com/kotlin/style-guide)，请在 `.editorconfig` 文件中将代码风格设为 `android_studio`：

   ```ini
   [*.{kt,kts}]
   ktlint_code_style = android_studio
   ```

4. 要自动修复格式问题，请运行：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```bash
   mvn ktlint:format
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```bash
   ./gradlew ktlintFormat
   ```

   </tab>
   </tabs>

可用功能和规则的详细说明请参阅 [ktlint 文档](https://github.com/ktlint/ktlint/tree/master/documentation)。

## 使用 detekt 分析代码 {id=code-analysis-with-detekt}

[detekt](https://github.com/detekt/detekt) 是一款 Kotlin 静态代码分析工具，可用于检测代码异味、复杂度问题和潜在缺陷。

按以下步骤将 detekt 集成到项目中：

1. 在构建文件中添加插件：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```xml
   <!-- pom.xml -->
   <plugin>
       <groupId>com.github.ozsie</groupId>
       <artifactId>detekt-maven-plugin</artifactId>
       <version>1.23.8</version>
       <executions>
           <execution>
               <phase>verify</phase>
               <goals>
                   <goal>check</goal>
               </goals>
           </execution>
       </executions>
   </plugin>
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```kotlin
   // build.gradle.kts
   plugins {
       id("io.gitlab.arturbosch.detekt") version "1.23.8"
   }
   ```

   </tab>
   </tabs>

2. 生成默认[配置文件](https://detekt.dev/docs/introduction/configurations) `detekt.yml`：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```bash
   mvn detekt:generate-config
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```bash
   ./gradlew detektGenerateConfig
   ```

   </tab>
   </tabs>

3. 打开生成的 `detekt.yml` 文件，自定义其中的规则。例如：

   ```yaml
   complexity:
     LongMethod:
       threshold: 50
   style:
     MagicNumber:
       active: false
   ```

4. 在构建文件中引用该配置文件，让 detekt 应用新规则：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```xml
   <!-- pom.xml -->
   <plugin>
       <groupId>com.github.ozsie</groupId>
       <artifactId>detekt-maven-plugin</artifactId>
       <version>1.23.8</version>
       <configuration>
           <config>detekt.yml</config>
           <report>
               <report>txt:reports/detekt.txt</report>
               <report>xml:reports/detekt.xml</report>
           </report>
       </configuration>
       <executions>
           <execution>
               <phase>verify</phase>
               <goals>
                   <goal>check</goal>
               </goals>
           </execution>
       </executions>
   </plugin>
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```kotlin
   // build.gradle.kts
   detekt {
       toolVersion = "1.23.8"
       config.setFrom(file("config/detekt/detekt.yml"))
       buildUponDefaultConfig = true
   }
   ```

   </tab>
   </tabs>

5. 运行分析：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```bash
   mvn detekt:check
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```bash
   ./gradlew detekt
   ```

   </tab>
   </tabs>

detekt 会生成一份报告，列出所有违反规则的情况，包括严重程度、文件位置和问题描述。默认情况下，Gradle 将报告输出到 `build/reports/detekt`，Maven 将报告输出到项目根目录下的 `reports/detekt`。

详情请参阅 detekt 的 [Gradle](https://detekt.dev/docs/intro) 和 [Maven](https://github.com/Ozsie/detekt-maven-plugin) 文档。

## 使用 SonarSource 工具检查代码质量 {id=code-quality-with-sonarsource}

SonarSource 的 [SonarQube](https://github.com/SonarSource/sonarqube) 和 [SonarCloud](https://github.com/marketplace/sonarcloud) 为 Kotlin 项目提供深入的静态分析功能，包括检测缺陷、扫描漏洞，以及通过 Web 仪表板跟踪代码覆盖率。

按以下步骤使用 SonarQube 分析项目：

1. 在构建文件中添加插件：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```xml
   <!-- pom.xml -->
   <plugin>
       <groupId>org.sonarsource.scanner.maven</groupId>
       <artifactId>sonar-maven-plugin</artifactId>
       <version>5.7.0.6970</version>
   </plugin>
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```kotlin
   // build.gradle.kts
   plugins {
       id("org.sonarqube") version "6.2.0.5505"
   }

   sonar {
       properties {
           property("sonar.projectKey", "my-project")
           property("sonar.host.url", "http://localhost:9000")
       }
   }
   ```

   </tab>
   </tabs>

2. （可选）配置分析属性。例如，要让构建等待质量门禁的检查结果，并在检查不通过时失败，请添加 `sonar.qualitygate.wait` 属性：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```bash
   mvn verify sonar:sonar \
     -Dsonar.qualitygate.wait=true \
     -Dsonar.projectKey=my-project \
     -Dsonar.host.url=http://localhost:9000 \
     -Dsonar.token=YOUR_TOKEN
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```kotlin
   // build.gradle.kts
   sonar {
       properties {
           property("sonar.qualitygate.wait", "true")
       }
   }
   ```

   </tab>
   </tabs>

   > 质量门禁规则（如最低覆盖率阈值和允许的问题数量）需要在 SonarQube 或 SonarCloud 网页的 **Quality Gates** 中设置，构建文件中无需定义这些规则。
   >
   {style="note"}

3. 使用 SonarQube 服务器运行分析：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```bash
   mvn verify sonar:sonar \
     -Dsonar.projectKey=my-project \
     -Dsonar.host.url=http://localhost:9000 \
     -Dsonar.token=YOUR_TOKEN
   ```

   对于 SonarCloud，请将主机 URL 替换为 `https://sonarcloud.io`，并提供组织标识符（organization key）：

   ```bash
   mvn verify sonar:sonar \
     -Dsonar.projectKey=my-project \
     -Dsonar.organization=my-org \
     -Dsonar.host.url=https://sonarcloud.io \
     -Dsonar.token=YOUR_TOKEN
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   要运行分析，请执行 `sonar` 任务并提供身份验证令牌：

   ```bash
   ./gradlew sonar \
     -Dsonar.token=YOUR_TOKEN
   ```

   默认情况下，分析使用本地 SonarQube 服务器。要使用 SonarCloud，请更新 `build.gradle.kts` 的 `sonar {}` 块，将地址设为 `https://sonarcloud.io`，并添加组织标识符：

   ```kotlin
   sonar {
       properties {
           property("sonar.projectKey", "example-project")
           property("sonar.organization", "example-org")
           property("sonar.host.url", "https://sonarcloud.io")
       }
   }
   ```

   </tab>
   </tabs>

4. 打开 SonarQube 或 SonarCloud 仪表板查看结果。仪表板会按类型（缺陷、漏洞、代码异味）和严重程度对问题进行分组。

详情请参阅 [SonarSource 文档](https://docs.sonarsource.com/)。

## 使用 Kover 统计代码覆盖率 {id=code-coverage-with-kover}

[Kover](https://github.com/Kotlin/kotlinx-kover) 是 JetBrains 官方提供的 Kotlin 代码覆盖率工具。它可以统计测试覆盖了哪些代码行和分支，并生成便于阅读的报告。

与 [JaCoCo](https://github.com/jacoco/jacoco) 相比，Kover 能更准确地识别内联函数、数据类等 Kotlin 特有的结构，避免将编译器生成的字节码误判为未覆盖的代码，从而提供更准确的覆盖率数据。

按以下步骤将 Kover 集成到项目中：

1. 在构建文件中添加插件：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```xml
   <!-- pom.xml -->
   <plugin>
       <groupId>org.jetbrains.kotlinx</groupId>
       <artifactId>kover-maven-plugin</artifactId>
       <version>0.9.8</version>
       <executions>
           <execution>
               <id>instr</id>
               <goals>
                   <goal>instrumentation</goal>
               </goals>
           </execution>
           <execution>
               <id>kover-verify</id>
               <goals>
                  <goal>verify</goal>
               </goals>
           </execution>
           <execution>
               <id>kover-report-xml</id>
               <goals>
                   <goal>report-xml</goal>
               </goals>
           </execution>
           <execution>
               <id>kover-report-html</id>
               <goals>
                   <goal>report-html</goal>
               </goals>
           </execution>
       </executions>
   </plugin>
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```kotlin
   // build.gradle.kts
   plugins {
       id("org.jetbrains.kotlinx.kover") version "0.9.8"
   }
   ```

   </tab>
   </tabs>

2. 运行测试以收集覆盖率数据并生成报告：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```bash
   mvn verify
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```bash
   ./gradlew koverVerify koverHtmlReport
   ```

   </tab>
   </tabs>

3. 打开 `target/site/kover/html/` 目录中的 HTML 报告，逐行查看代码覆盖情况。如果使用 Gradle，报告位于 `build/reports/kover/html/`。
4. （可选）如果希望设置最低覆盖率阈值，让构建在不满足要求时失败，可以在构建文件中添加覆盖率验证配置。例如：

   <tabs group="build-system">
   <tab title="Maven" group-key="maven">

   ```xml
   <!-- pom.xml -->
   <configuration>
     <!-- Create new coverage verification rule -->
     <rules>
         <rule>
             <bounds>
                 <bound>
                     <minValue>50</minValue>
                     <coverageUnits>LINE</coverageUnits>
                     <aggregationForGroup>COVERED_PERCENTAGE</aggregationForGroup>
                 </bound>
             </bounds>
         </rule>
     </rules>
   </configuration>
   ```

   </tab>
   <tab title="Gradle" group-key="gradle">

   ```kotlin
   // build.gradle.kts
   // Add a `kover` configuration block
   import kotlinx.kover.gradle.plugin.dsl.*

   kover {
       reports {
           total {
               log {
                   aggregationForGroup = AggregationType.COVERED_PERCENTAGE
                   coverageUnits = CoverageUnit.LINE
               }
               verify {
                   rule {
                       minBound(50)
                   }
               }
           }
       }
   }
   ```

   </tab>
   </tabs>

验证规则的详细配置请参阅 Kover 的 [Maven](https://kotlin.github.io/kotlinx-kover/maven-plugin/) 和 [Gradle](https://kotlin.github.io/kotlinx-kover/gradle-plugin/) 文档。

## 其他工具 {id=other-tools}

除了 ktlint、detekt、SonarQube、SonarCloud 和 Kover，还可以尝试以下工具来提高 Kotlin 代码质量：

| 工具 | 说明 |
|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| [CodeQL](https://codeql.github.com/docs/) | GitHub 提供的语义代码分析引擎。支持 Kotlin，可与 GitHub Actions 集成，自动查找安全漏洞。 |
| [Semgrep](https://semgrep.dev/docs/) | 快速、轻量的静态分析工具，支持自定义规则，可用于检查 Kotlin 代码是否遵循指定模式或检测反模式。 |
| [PMD](https://docs.pmd-code.org/latest/) | 源代码分析器，可检测常见编程问题和重复代码。通过复制粘贴检测器 CPD 支持 Kotlin。 |

## 下一步 {id=what-s-next}

* [在 Maven 项目中运行测试](jvm-test-maven.md)
* [使用 Maven 配置 Kotlin 项目](maven-configure-project.md)
