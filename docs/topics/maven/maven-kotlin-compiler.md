[//]: # (title: 为 Maven 项目配置 Kotlin 编译器)

使用 `kotlin-maven-plugin` 可以为 Maven 项目配置 Kotlin 编译器，包括指定编译器选项、选择执行策略以及启用增量编译。

## 指定编译器选项 {id=specify-compiler-options}

要向编译器传递其他选项和参数，可以在 Kotlin Maven 插件节点的 `<configuration>` 中添加相应的元素：

```xml
<plugin>
    <groupId>org.jetbrains.kotlin</groupId>
    <artifactId>kotlin-maven-plugin</artifactId>
    <version>${kotlin.version}</version>
    <extensions>true</extensions> <!-- If you want to enable automatic addition of executions to your build -->
    <executions>...</executions>
    <configuration>
        <nowarn>true</nowarn> <!-- Disable warnings -->
        <args>
            <arg>-Xjsr305=strict</arg> <!-- Enable strict mode for JSR-305 annotations -->
            ...
        </args>
    </configuration>
</plugin>
```

许多选项也可以通过属性配置：

```xml
<project>
    <properties>
        <kotlin.compiler.languageVersion>%languageVersion%</kotlin.compiler.languageVersion>
    </properties>
</project>
```

支持以下配置项：

### JVM 专用配置项 {id=attributes-specific-to-jvm}

| 名称 | 属性名 | 说明 | 可选值 | 默认值 |
|-------------------|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------|-----------------------------|
| `nowarn` | | 不生成警告 | true, false | false |
| `languageVersion` | `kotlin.compiler.languageVersion` | 保持与指定 Kotlin 版本的源码兼容性 | "2.2", "2.3", "2.4", "2.5", "2.6"（实验性） | |
| `apiVersion` | `kotlin.compiler.apiVersion` | 仅允许使用指定版本的捆绑库中的声明 | "2.2", "2.3", "2.4", "2.5", "2.6"（实验性） | |
| `sourceDirs` | | 包含待编译源文件的目录 | | 项目的源代码根目录 |
| `compilerPlugins` | | 已启用的编译器插件 | | [] |
| `pluginOptions` | | 编译器插件选项 | | [] |
| `args` | | 其他编译器参数 | | [] |
| `jvmTarget` | `kotlin.compiler.jvmTarget` | 生成的字节码所面向的 JVM 版本。仅控制输出的字节码版本，不限制代码可以使用的 JDK API。 | "1.8", "9", "10", ..., "28" | "%defaultJvmTargetVersion%" |
| `jdkRelease` | `kotlin.compiler.jdkRelease` | 目标 JVM 版本。同时控制字节码版本并将可用 API 限制在指定的 JDK 版本内，防止意外使用新版 API。等同于 Java 编译器的 `--release` 选项。 | "1.8", "9", "10", ..., "28" | |
| `jdkHome` | `kotlin.compiler.jdkHome` | 将指定位置的自定义 JDK 加入类路径，取代默认的 `JAVA_HOME` 所指向的 JDK。 | | |
| `jdkToolchain` | `kotlin.compiler.jdkToolchain` | 设置工具链中要使用的 JDK 版本。仅影响 Kotlin 编译。 | | |
| `-Xadd-modules` | | （实验性）除了初始模块，还解析指定的根模块。设为 `ALL-MODULE-PATH` 可解析模块路径上的所有模块。 | 通过 `<arg>` 传递以逗号分隔的模块名或 `ALL-MODULE-PATH` | |

使用这些 JVM 专用选项时，请注意它们之间的关系：

* 如果没有显式设置 `jvmTarget`，Kotlin Maven 插件会使用 `jdkRelease` 的值。两者均未设置时，使用默认版本 `%defaultJvmTargetVersion%`。
* `jdkHome` 决定编译器使用的 JDK。如果没有显式设置该选项，Kotlin Maven 插件会将工具链的 JDK 作为 `jdkHome` 传给编译器。可以在 `maven-toolchains-plugin` 或 `jdkToolchain` 选项中指定[工具链的 JDK](maven-configure-project.md#set-jdk-version)。显式设置的 `jdkHome` 始终优先于工具链。
* `jdkHome` 和工具链都不会影响 `jvmTarget` 选项。

## 选择执行策略 {id=choose-execution-strategy}

<snippet id="maven-configure-execution-strategy">

默认情况下，Maven 使用 Kotlin 守护进程执行编译。要切换到进程内执行策略，请在 `pom.xml` 中设置以下属性：

```xml
<properties>
    <kotlin.compiler.daemon>false</kotlin.compiler.daemon>
</properties>
```

</snippet>

有关各种策略的详情，请参阅[编译器执行策略](compiler-execution-strategy.md)。

## 启用增量编译 {id=enable-incremental-compilation}

要加快构建速度，可以添加 `kotlin.compiler.incremental` 属性来启用增量编译：

```xml
<properties>
    <kotlin.compiler.incremental>true</kotlin.compiler.incremental>
</properties>
```

也可以在运行构建时传入 `-Dkotlin.compiler.incremental=true` 选项。

## 查看可用的目标和参数 {id=explore-available-goals-and-parameters}

在 IDE 中，可以从 `pom.xml` 中的 Kotlin Maven 插件声明跳转到生成的插件描述文件，查看可用的目标及其参数。

也可以在命令行中使用标准的 Maven Help 插件查看这些信息。请在项目的 `pom.xml` 所在目录中运行：

```bash
mvn help:describe \
  -Dplugin=org.jetbrains.kotlin:kotlin-maven-plugin \
  -Ddetail=true
```

输出会列出所有可用目标及其参数的详细信息。

要查看特定目标的说明，请添加 `-Dgoal` 选项。例如，要查看 `compile` 目标的说明，请运行：

```bash
mvn help:describe \
  -Dplugin=org.jetbrains.kotlin:kotlin-maven-plugin \
  -Ddetail=true \
  -Dgoal=compile
```

## 下一步 {id=what-s-next}

[打包项目](maven-compile-package.md)