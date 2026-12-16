[//]: # (title: 在 Maven 项目中设置仓库和依赖项)

在 Kotlin Maven 项目中，除了默认的 Maven Central 仓库，还可以指定 Maven 查找构件的其他位置，并声明项目依赖的库。

## 声明仓库 {id=declare-repositories}

默认情况下，所有 Maven 项目都可以使用 `mavenCentral` 仓库。要访问其他仓库中的构件，请在 `<repositories>` 中指定仓库的自定义 ID 和 URL：

```xml
<repositories>
    <repository>
        <id>spring-repo</id>
        <url>https://repo.spring.io/release</url>
    </repository>
</repositories>
```

> 如果在 Gradle 项目中将 `mavenLocal()` 声明为仓库，在 Gradle 与 Maven 项目之间切换时可能会遇到问题。详情请参阅[声明仓库](gradle-configure-project.md#declare-repositories)。
>
{style="note"}

通常，要添加对某个库的依赖，请在 `<dependencies>` 中新增一个 `<dependency>` 条目：

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-serialization-json</artifactId>
        <version>%serializationVersion%</version>
    </dependency>
</dependencies>
```

## 设置依赖项 {id=set-dependencies}

### 依赖标准库 {id=dependency-on-the-standard-library}

Kotlin 提供了功能丰富的标准库，可供应用使用。你可以手动添加标准库依赖项，也可以启用 `<extensions>` 选项，在缺少此依赖项时自动添加。

#### 自动配置 {id=automatic-setup}

使用 Kotlin Maven 插件提供的 [`<extensions>` 选项](maven-configure-project.md#automatic-configuration)即可免去手动配置。例如，新建 Kotlin Maven 项目或向现有 Java Maven 项目引入 Kotlin 时，如果项目中未声明 `kotlin-stdlib` 依赖项，插件就会自动添加。

如果已声明 `kotlin-stdlib` 依赖项，即便指定了其他版本，启用 `<extensions>` 的 Kotlin Maven 插件也会保留原有声明。

要关闭自动添加标准库的功能，请在 `<properties>` 中添加以下配置：

```xml
<project>
    <properties>
        <kotlin.smart.defaults.enabled>false</kotlin.smart.defaults.enabled>
    </properties>
</project>
```

> 该属性还会禁用源代码根目录路径的自动注册。`<extensions>` 的其他功能不受影响。
>
{style="note"}

#### 手动配置 {id=manual-configuration}

要手动向项目添加 Kotlin 标准库，请在 `pom.xml` 的 `dependencies` 中添加以下内容：

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-stdlib</artifactId>
        <!-- Uses kotlin.version specified in <properties/>: -->
        <version>${kotlin.version}</version>
    </dependency>
</dependencies>
```

> 如果目标平台为 JDK 7 或 8，请根据 Kotlin 版本选择相应的构件：
> * 低于 1.8 时，分别使用 `kotlin-stdlib-jdk7` 或 `kotlin-stdlib-jdk8`。
> * 低于 1.2 时，分别使用 `kotlin-stdlib-jre7` 或 `kotlin-stdlib-jre8`。
>
{style="note"}

### 依赖测试库 {id=dependencies-on-test-libraries}

如果项目使用 [Kotlin 反射](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin.reflect.full/)或测试框架，请添加相应的依赖项。反射库使用 `kotlin-reflect`，测试库使用 `kotlin-test` 和 `kotlin-test-junit5`：

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-reflect</artifactId>
        <version>${kotlin.version}</version>
    </dependency>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-test-junit5</artifactId>
        <scope>test</scope>
    </dependency>
</dependencies>
```

### 依赖 kotlinx 库 {id=dependency-on-a-kotlinx-library}

对于 kotlinx 库，可以使用构件的基本名称，也可以使用带 `-jvm` 后缀的名称。详情请参阅 [klibs.io](https://klibs.io/) 上相应库的 README 文件。

例如，按以下方式添加对 [`kotlinx.coroutines`](https://kotlinlang.org/api/kotlinx.coroutines/) 库的依赖：

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-coroutines-core</artifactId>
        <version>%coroutinesVersion%</version>
    </dependency>
</dependencies>
```

按以下方式添加对 [`kotlinx-datetime`](https://kotlinlang.org/api/kotlinx-datetime/) 库的依赖：

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-datetime-jvm</artifactId>
        <version>%dateTimeVersion%</version>
    </dependency>
</dependencies>
```

## 使用 BOM 管理依赖项 {id=manage-dependencies-with-a-bom}

[物料清单（BOM）](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html#bill-of-materials-bom-poms)是一种特殊的 POM 文件，用于管理项目中的依赖项版本，确保相关构件版本一致，避免版本冲突。

Kotlin 发布的 [`kotlin-bom`](https://mvnrepository.com/artifact/org.jetbrains.kotlin/kotlin-bom) 构件指定了同一 Kotlin 发行版中各个库的版本，例如 `kotlin-stdlib`、`kotlin-reflect` 和 `kotlin-test`。当项目中的其他库间接依赖 Kotlin 构件时，这一点尤其有用，因为它能确保所有依赖项都解析到同一 Kotlin 版本。

要使用 Kotlin BOM，请在 `pom.xml` 的 `<dependencyManagement>` 中按如下方式导入：

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-bom</artifactId>
            <version>%kotlinVersion%</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
```

导入 BOM 后，在 `<dependencies>` 中声明 Kotlin 依赖项时可以省略版本号。Maven 会自动从 BOM 文件中获取版本。

* 导入 BOM 本身不会向项目添加依赖项。它仅控制显式声明的依赖项和传递依赖项的版本。
* 如果仍为某个依赖项指定了 `<version>`，该值会覆盖 BOM 中的版本。

如果项目同时发布多个库，可以提供自己的 BOM，方便用户以同样的方式统一这些库的版本。有关如何编写 BOM，请参阅 [Maven 文档](https://maven.apache.org/guides/introduction/introduction-to-dependency-mechanism.html#bill-of-materials-bom-poms)。

## 下一步 {id=what-s-next}

[配置 Kotlin 编译器](maven-kotlin-compiler.md)
