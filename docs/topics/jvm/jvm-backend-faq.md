[//]: # (title: Kotlin 后端开发常见问题解答)

本页解答使用 Maven 构建、测试和发布 Kotlin 后端应用时的常见问题。每个回答都附有 Kotlin 文档或外部文档的链接，方便查阅详细说明。

## 多模块构建、BOM 和版本管理 {id=multi-module-builds-bom-and-version-management}

### 如何在多模块构建中统一指定 Kotlin 版本？ {id=how-to-pin-a-single-kotlin-version-across-a-multi-module-build}

在父 POM 文件中声明一个 `kotlin.version` 属性，然后在各处复用：

* 在父项目的 `pom.xml` 文件中统一设置 `kotlin-maven-plugin` 的版本。先在 `<properties>` 部分指定 Kotlin 版本，再在 `<build><plugins>` 或 `<build><pluginManagement>` 部分通过 `${kotlin.version}` 引用它。详情请参阅[项目配置](mixing-java-kotlin-intellij.md#maven)。
* 通过 Kotlin BOM 文件对齐各个 Kotlin 库的版本，确保所有模块中的 `kotlin-stdlib`、`kotlin-reflect`、`kotlin-test` 等构件始终解析为同一发行版。详情请参阅[使用 BOM 管理依赖项](maven-set-dependencies.md#manage-dependencies-with-a-bom)。

### 什么是 Kotlin BOM？如何使用？ {id=what-is-the-kotlin-bom-and-how-to-use-it}

Kotlin BOM（`org.jetbrains.kotlin:kotlin-bom`）是用于管理 Kotlin 库版本的特殊 POM 文件。即使相关构件是通过传递依赖引入的，它也能确保这些构件与同一 Kotlin 发行版对齐。

在 `pom.xml` 的 `<dependencyManagement>` 部分使用 `<type>pom</type>` 和 `<scope>import</scope>` 导入该文件。之后，声明 Kotlin 依赖项时即可省略 `<version>`，版本由 BOM 文件自动提供。

详情请参阅[使用 BOM 管理依赖项](maven-set-dependencies.md#manage-dependencies-with-a-bom)。

### Kotlin Maven 插件版本需要与 Kotlin 库版本保持一致吗？ {id=do-i-need-to-keep-the-kotlin-maven-plugin-version-aligned-with-kotlin-library-versions}

需要。将编译器与不兼容的 Kotlin 库混用，可能导致“Mixed Kotlin versions”（混用多个 Kotlin 版本）错误和元数据不兼容。最简单的办法是只定义一次 Kotlin 版本，并在各处使用同一个版本。例如：

* 在父项目的 `pom.xml` 中统一设置 [`kotlin-maven-plugin`](maven-kotlin-compiler.md) 的版本，然后在各处用 `${kotlin.version}` 引用它。
* 导入 [Kotlin BOM](maven-set-dependencies.md#manage-dependencies-with-a-bom)，使所有 Kotlin 库使用相同的发行版。

### 如何统一配置所有模块的 Kotlin 编译器选项？ {id=how-to-configure-kotlin-compiler-options-across-all-modules}

要为所有 Maven 模块配置 Kotlin 编译器，请通过以下任一方式在父项目的 `pom.xml` 中集中设置选项：

* 在父项目的 `<properties>` 部分设置 `kotlin.compiler.languageVersion`、`kotlin.compiler.apiVersion` 和 `kotlin.compiler.jvmTarget` 等编译器选项。
* 在父项目的 `pom.xml` 中共享同一份 `kotlin-maven-plugin` 的 `<configuration>` 配置（例如额外的 `<args>`），使所有模块都使用相同的设置编译。

可以为个别模块覆盖这些设置，但应尽量减少例外。完整的选项和属性名列表请参阅[编译器选项](maven-kotlin-compiler.md)。

### 为什么多模块构建中会出现字节码版本不匹配的问题？ {id=why-do-i-get-bytecode-level-mismatches-in-a-multi-module-build}

`UnsupportedClassVersionError` 等错误表明，生成字节码的目标 JVM 版本高于实际运行代码的 JVM 版本。为避免此类问题，请确保所有模块与 CI 环境的以下设置保持一致：

* 运行 Maven 的 JDK。
* Java 编译器的目标版本。
* Kotlin 的 `jvmTarget` 选项。

如果项目启用了 `<extensions>` 选项，Kotlin 和 Java 编译器就会自动采用相同的目标字节码版本。有关 Kotlin Maven 插件如何根据构建文件中的各个选项确定 JVM 目标版本，请参阅 [JVM 目标版本](maven-configure-project.md#jvm-target-version)。

手动设置时，请使用 `maven-toolchains-plugin` 配置统一的工具链，控制构建中所有插件使用的 JDK 版本。详情请参阅[设置 JDK 版本](maven-configure-project.md#set-jdk-version)。

## 使用 Surefire、Failsafe 和 JUnit 测试 {id=testing-surefire-failsafe-and-junit}

### 为什么 `mvn test` 会跳过 Kotlin 测试？ {id=why-does-mvn-test-skip-kotlin-tests}

运行 `mvn test` 命令后，输出中可能会显示“Tests run: 0”。常见原因如下：

* **测试发现机制**。Surefire 会运行名称匹配 `*Test` 模式的测试。执行 `mvn verify` 时，Failsafe 插件会运行名称匹配 `*IT` 模式的集成测试。详情请参阅[运行测试](jvm-test-maven.md#run-tests)。
* **类路径中缺少引擎**。请添加 JUnit 测试依赖项，让 JUnit 能够发现并运行测试。最简单的方式是使用 [`kotlin-test-junit5`](jvm-test-maven.md#junit-5-and-later)，它会引入必需的 JUnit 构件。详情请参阅[测试库依赖项](maven-set-dependencies.md#dependencies-on-test-libraries)。
* **测试源码没有编译**。请确保 Kotlin 的 `test-compile` 执行配置生效，让 Kotlin 测试源码在测试执行前完成编译。

### 如何配置 Surefire 插件来运行 JUnit 测试？ {id=how-to-configure-the-surefire-plugin-to-run-junit-tests}

请按以下步骤配置：

1. 添加 [`kotlin-test-junit5`](jvm-test-maven.md#junit-5-and-later) 等 JUnit 测试依赖项，指定 `<scope>test</scope>`，将 JUnit 加入测试类路径。
2. 将 [Surefire 插件](jvm-test-maven.md#with-surefire-plugin)添加到 `pom.xml` 中。
3. 检查类路径中的测试提供程序是否存在冲突。冲突可能造成“missing engine / wrong provider”（缺少引擎或提供程序不正确）错误。

完整配置和示例项目请参阅[使用 Maven 测试 Kotlin 项目](jvm-test-maven.md)。

### 如何将使用 Maven 的 Kotlin 后端项目升级到 JUnit 6？ {id=how-to-upgrade-a-maven-kotlin-backend-to-junit-6}

Kotlin/JVM 支持最新的 JUnit 稳定版，包括 JUnit 6。使用 JUnit 6 时，保留 `pom.xml` 中原有的 [`kotlin-test-junit5`](jvm-test-maven.md#junit-5-and-later) 依赖项即可。

升级时，请确认以下事项：

* Java 版本设置符合新版 JUnit 的最低要求。
* 所有 JUnit 相关依赖项的版本均已对齐。
* 测试代码中没有使用已弃用的组件。

详情请参阅[使用 JUnit 创建测试](jvm-test-maven.md#create-tests-with-junit)。

### 如何分别运行单元测试和集成测试？ {id=how-to-split-unit-and-integration-tests}

使用两个插件分别执行两类测试。对于单元测试，在 `test` 阶段使用 [Surefire 插件](jvm-test-maven.md#with-surefire-plugin)，测试类按 `*Test` 模式命名。

对于集成测试，在 `integration-test` 和 `verify` 阶段使用 [Failsafe 插件](jvm-test-maven.md#with-failsafe-plugin)，测试类按 `*IT` 模式命名。

运行 `mvn test` 只执行单元测试，运行 `mvn verify` 则两者都执行。

详情请参阅[使用 Maven 测试 Kotlin 项目](jvm-test-maven.md)。

## 注解处理工具 kapt 和 KSP {id=annotation-processing-kapt-and-ksp}

### Maven 可以使用 KSP 吗？ {id=can-i-use-ksp-with-maven}

KSP 目前只为 Gradle 提供官方支持，因此建议所有 Maven 项目使用 [kapt](kapt.md)。你也可以尝试社区提供的 KSP Maven 插件，但这些插件的支持和维护由各自的社区负责。

另一种方式是在 Maven 的某个构建阶段通过[命令行](ksp-command-line.md)运行 KSP，将 KSP 代码生成集成到 Maven 生命周期中。在 `generate-sources` 等较早的阶段运行 KSP，将生成的代码输出到固定目录，再将该目录添加到编译源码根目录列表中。确保生成步骤在 Kotlin 编译**之前**运行，以便编译代码时能够找到生成的源文件。

详情请参阅[在 Kotlin 项目中使用注解处理器](jvm-annotation-processors.md)。

### 基于 Gradle 的 Kotlin 后端项目应如何选择 kapt 和 KSP？ {id=when-should-i-use-kapt-versus-ksp-in-a-gradle-based-kotlin-backend}

如果要在 Kotlin Gradle 项目中使用现有的 Java 注解处理器，请先检查 [KSP 是否已支持这些处理器](ksp-overview.md#supported-libraries)。对于尚不支持的处理器，请使用 [kapt](kapt.md)。

如果要自行编写注解处理器，请使用 [KSP](ksp-quickstart.md#create-your-own-processor)。

详情请参阅 [Kotlin 项目中的注解处理器](jvm-annotation-processors.md)。

### 如何配置 kapt？ {id=how-to-configure-kapt}

在 Kotlin Maven 项目中配置 kapt 时，请在 `kotlin-maven-plugin` 的 `compile` 执行配置**之前**添加 `kapt` 目标的执行配置，并在 `<annotationProcessorPaths>` 下显式列出注解处理器。这样可以确保先生成源文件，再编译引用这些文件的代码。

详情请参阅[在 Maven 中设置 kapt](kapt.md#set-up-in-maven)以及[将 kapt 与 MapStruct 结合使用的示例](jvm-annotation-processors.md#use-kapt-with-java-annotation-processors)。

### 为什么 kapt 在新版 JDK 上运行失败？ {id=why-does-kapt-fail-on-newer-jdks}

如果 Kotlin 项目集成了 kapt，使用新版 JDK 时可能出现 `IllegalAccessError` 或 `InaccessibleObjectException`。原因可能是 JDK 对内部包实施了强封装，而 kapt 处理注解时需要访问这些包。

可以将 Kotlin 更新到最新版本，并为运行 Maven 的 JVM 添加必要的 `--add-opens` 参数。

`--add-opens` 参数指示 JVM 开放 JDK 内部包，允许执行强封装默认禁止的深度反射访问。其格式为 `--add-opens <module>/<package>=<target-module>`。对于从类路径运行的代码（如构建工具），`<target-module>` 通常为 `ALL-UNNAMED`。例如，要让 kapt 访问所需的编译器内部实现，可以使用以下参数：

```bash
--add-opens jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED
```

最简单的设置方式是将这些 JVM 参数添加到项目根目录的 `.mvn/jvm.config` 文件中，每行一个参数。Maven 会自动将文件中的各个选项传给运行构建的 JVM，让所有开发者和 CI 运行器使用相同的设置。

kapt 的详细配置请参阅 [kapt 编译器插件](kapt.md)。

### kapt 在哪里生成源文件？如何修复 IDE 中的导入问题？ {id=where-does-kapt-generate-sources-and-how-to-fix-their-ide-imports}

kapt 在模块的 `target/` 目录下生成源文件，并将生成目录添加为源码根目录，使这些文件参与构建和编译。

如果 IDE 将导入语句标红，请重新导入 Kotlin Maven 项目，让 IDE 识别生成的源文件所在的目录。

kapt 的详细配置请参阅 [kapt 编译器插件](kapt.md)。

## 质量检查：格式和覆盖率 {id=quality-gates-formatting-and-coverage}

### 如何强制检查 Kotlin 代码格式？ {id=how-to-enforce-kotlin-formatting-checks}

在构建文件 `pom.xml` 中将 ktlint 的 `check` 目标绑定到 `verify` 阶段，让 CI 在代码违反格式规则时失败。`format` 操作应由开发者显式执行。可以在 `.editorconfig` 文件中调整格式规则。

详情请参阅[使用 ktlint 设置代码格式](jvm-code-analysis.md#code-formatting-with-ktlint)。
还可以将 [detekt](jvm-code-analysis.md#code-analysis-with-detekt) 静态分析纳入项目的质量检查流程。

### 为什么 Kotlin 代码检查工具或格式化工具在 Java 17 及更高版本上会运行失败？ {id=why-do-kotlin-linters-or-formatters-fail-on-java-17}

在 Java 17 及更高版本上使用 Kotlin 代码检查工具或格式化工具时，可能会遇到模块访问错误。

这些工具在运行 Maven 的 JVM 中执行，因此在新版 JDK 上可能需要额外的 `--add-opens` 参数。每个参数采用 `--add-opens <module>/<package>=ALL-UNNAMED` 格式，开放一个 JDK 内部包供反射访问。将这些参数逐行写入仓库根目录的 `.mvn/jvm.config` 文件并提交到仓库，使本地和 CI 使用相同的设置。详见[为什么 kapt 在新版 JDK 上运行失败？](#why-does-kapt-fail-on-newer-jdks)。

### 推荐使用哪些代码覆盖率工具？ {id=which-code-coverage-tools-are-recommended}

[Kover](https://github.com/Kotlin/kotlinx-kover) 是 JetBrains 官方提供的 Kotlin 代码覆盖率工具。它能识别 Kotlin 特有的语言结构，并提供内置验证规则的 Maven 插件，因此是以 Kotlin 为主的项目的推荐选择。

如果已经围绕 Java 建立了成熟的覆盖率统计和报告流程，也可以使用 [JaCoCo](https://github.com/jacoco/jacoco)。

详情请参阅[使用 Kover 统计代码覆盖率](jvm-code-analysis.md#code-coverage-with-kover)。

### 如何为多模块项目生成汇总的覆盖率报告？ {id=how-to-generate-an-aggregated-coverage-report-for-a-multi-module-project}

要为 Maven 项目的所有模块生成覆盖率报告，请收集每个模块的覆盖率数据，并在一个依赖其他模块的专用报告模块中进行汇总。这样可以保证汇总操作在各模块生成执行数据之后运行。可以使用 [`kover-maven-plugin`](https://kotlin.github.io/kotlinx-kover/maven-plugin/) 实现这一流程。

详情请参阅[使用 Kover 统计代码覆盖率](jvm-code-analysis.md#code-coverage-with-kover)。

## 构建应用：打包与运行 {id=building-applications-packaging-and-runtime}

### 如何构建可运行的 JAR 文件并设置入口？ {id=how-to-build-a-runnable-jar-and-set-the-entry-point}

构建可运行的 JAR 文件时，需要设置 `Main-Class` 入口。它的值应是包含顶层 `main()` 函数的 Kotlin 文件编译后生成的 JVM 类名。例如，`Main.kt` 文件中的 `main()` 函数会被编译到 `MainKt` 类中。

请在 `maven-jar-plugin` 的清单配置中，将这个类名设为 `Main-Class` 入口。

详情请参阅[创建 JAR 文件](maven-compile-package.md#create-jar-files)。

### 为什么打包后的应用会出现主类错误？ {id=why-does-the-packaged-application-fail-with-main-class-errors}

构建应用后运行时，尤其是在容器中，可能会出现“Could not find or load main class”（找不到或无法加载主类）错误。可以依次检查以下几点：

* 检查清单中的 `Main-Class` 是否指向[编译后生成的正确类](#how-to-build-a-runnable-jar-and-set-the-entry-point)。
* 确认运行的构件是否正确。精简型 [JAR](maven-compile-package.md#create-jar-files) 需要在类路径中提供依赖项，而[自包含 JAR](maven-compile-package.md#create-self-contained-jar-files) 已经打包了依赖项。
* 检查容器入口点使用的 `java -jar` 命令和类路径是否正确。

### 如何构建包含 Kotlin 运行时类的胖 JAR？ {id=how-to-build-a-fat-jar-together-with-kotlin-runtime-classes}

要构建胖 JAR（fat JAR，也称 uber JAR）并避免缺少 Kotlin 运行时类，请创建包含依赖项的自包含 JAR，确保 Kotlin 标准库位于运行时类路径中。由于胖 JAR 会打包依赖项，只要将 [`kotlin-stdlib`](maven-set-dependencies.md#dependency-on-the-standard-library) 声明为依赖项，就能将 Kotlin 运行时一并打包。

详情请参阅[创建自包含 JAR 文件](maven-compile-package.md#create-self-contained-jar-files)。

### JVM 参数应该在哪里设置？ {id=where-should-jvm-arguments-be}

请分别为 Maven 构建进程、测试 JVM 和应用运行时设置 JVM 参数：

* **Maven 构建 JVM** 的共享参数放在仓库根目录的 `.mvn/jvm.config` 文件中。
* **测试 JVM** 的参数放在 [Surefire](jvm-test-maven.md#with-surefire-plugin) 和 [Failsafe](jvm-test-maven.md#with-failsafe-plugin) 插件的配置中。
* **应用运行时**的参数放在启动[打包后的应用](maven-compile-package.md)的容器命令或部署配置中。

## 发布库：源码和签名 {id=publishing-libraries-sources-and-signing}

### 发布到 Maven 中央仓库有哪些要求？ {id=what-are-the-requirements-to-publish-to-maven-central}

要将 Kotlin 库发布到 [Maven 中央仓库](https://central.sonatype.com/)，请执行以下步骤：

1. **准备构件**。构建主构件、[源码 JAR](#how-to-attach-and-deploy-a-source-jar) 和文档（Javadoc）JAR。
2. **补全 POM 元数据**。填写名称、描述、许可证、开发者和源码管理（SCM）信息。
3. **为构件签名**。用[适合 CI 的方式](#how-to-sign-artifacts-for-maven-central-in-a-ci-friendly-way)为每个构件生成 GPG 签名。
4. **部署构件**。使用 [`central-publishing-maven-plugin`](https://central.sonatype.org/publish/publish-portal-maven/) 运行 `mvn deploy`，生成部署包并将其上传到 Maven 中央仓库进行验证。

   插件不会自动生成源码 JAR、Javadoc JAR 或 GPG 签名，因此需要提前单独配置这些步骤。

请注意，Maven 中央仓库中的发行版不可变。版本一旦发布，就不能替换。

有关如何生成文档 JAR，请参阅 [Dokka 文档引擎](dokka-maven.md)。
完整的发布流程及要求请参阅 [Sonatype 官方文档](https://central.sonatype.org/publish/publish-portal-maven/)。

### 如何附加并部署源码 JAR？ {id=how-to-attach-and-deploy-a-source-jar}

要为基于 Maven 的 Kotlin 库附加并部署源码 JAR，请将 [`maven-source-plugin`](https://maven.apache.org/plugins/maven-source-plugin/) 绑定到构建生命周期。这样可以自动附加源码构件，并将其与主构件一起部署。

如果项目包含多个一起发布的库，可以考虑提供自己的 [BOM](maven-set-dependencies.md#manage-dependencies-with-a-bom) 文件，让使用者能够像对齐 Kotlin 构件那样对齐各库的版本。

### 如何在 CI 中为发布到 Maven 中央仓库的构件签名？ {id=how-to-sign-artifacts-for-maven-central-in-a-ci-friendly-way}

要让 Maven 中央仓库的构件签名流程适用于 CI，建议采用以下做法：

* 使用 [`maven-gpg-plugin`](https://maven.apache.org/plugins/maven-gpg-plugin/) 为项目的所有附加构件签名。
* 通过 CI 密钥管理功能或环境变量提供密钥材料和口令，避免将它们提交到仓库。
* 确保签名步骤在部署之前运行，使所有发布的构件都带有签名，包括源码 JAR 和 Javadoc JAR。

## 排查问题 {id=troubleshooting}

### 如何解决 JDK 17 上的插件运行失败问题？ {id=how-to-fix-the-plugin-failure-on-jdk-17}

在 JDK 17 上运行 Kotlin Maven 插件时，可能会遇到插件运行失败，并提示为运行 Maven 的 JVM 添加 `--add-opens` 参数。

要在项目层级解决这一问题，请将所需的 JVM 参数添加到仓库根目录的 `.mvn/jvm.config` 文件中，每行一个参数，并及时更新 [Kotlin 版本](maven-kotlin-compiler.md)。这样，每位开发者和 CI 运行器都使用相同设置，本地和 CI 的行为也能保持一致。

每个 `--add-opens` 参数都采用 `--add-opens <module>/<package>=ALL-UNNAMED` 格式，开放一个 JDK 内部包供反射访问。详情请参阅[为什么 kapt 在新版 JDK 上运行失败？](#why-does-kapt-fail-on-newer-jdks)。

### 为什么会出现 Kotlin 版本或 API 版本不匹配的错误？ {id=why-do-i-get-mismatch-errors-for-kotlin-or-api-versions}

你可能会遇到“API version X is no longer supported”或“module was compiled with an incompatible version of Kotlin”错误。这表明 Kotlin 编译器与类路径中的 Kotlin 库版本不匹配。可以通过以下方式解决：

* 对齐编译器和所有 Kotlin 库的版本。在 `<properties>` 中统一声明 Kotlin 版本，通过 `${kotlin.version}` 引用它，并使用 [Kotlin BOM](maven-set-dependencies.md#manage-dependencies-with-a-bom) 文件。
* 移除以传递依赖方式引入的、不兼容的旧版 Kotlin 构件。
* 核对 [`languageVersion` 和 `apiVersion`](maven-kotlin-compiler.md#attributes-specific-to-jvm) 是否与目标 Kotlin 版本匹配。