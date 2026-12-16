[//]: # (title: 配置 Maven 项目)

无论是向现有 Java Maven 项目引入 Kotlin，还是创建新的 Kotlin Maven 项目，都需要添加 Kotlin Maven 插件来编译 Kotlin 源码和模块。

目前仅支持 Maven 3。

> 如果计划将项目迁移到 Maven 4，可以使用 Maven 升级工具 [`mvnup`](https://maven.apache.org/tools/mvnup.html) 自动迁移构建配置。有关迁移的详情，请参阅 [Maven 4 入门指南](https://maven.apache.org/guides/mini/guide-migration-to-mvn4.html)。
>
{style="note"}

## 自动配置 {id=automatic-configuration}

无论是 Java 与 Kotlin 混合项目还是纯 Kotlin 项目，都可以使用 `<extensions>` 选项简化 Maven 配置，省去手动配置 Maven 编译器插件的步骤。

要应用 Kotlin Maven 插件并启用 `<extensions>`，请按以下步骤修改构建文件 `pom.xml`：

1. 在 `<properties>` 中指定 Kotlin 和 JVM 的目标版本：

   ```xml
   <properties>
       <maven.compiler.release>17</maven.compiler.release>
       <kotlin.version>%kotlinVersion%</kotlin.version>
   </properties>
   ```

2. 在 `<build><plugins>` 中添加 Kotlin Maven 插件并启用 `<extensions>` 选项：

   ```xml
   <build>
       <plugins>
           <!-- Kotlin compiler plugin configuration -->
           <plugin>
               <groupId>org.jetbrains.kotlin</groupId>
               <artifactId>kotlin-maven-plugin</artifactId>
               <version>${kotlin.version}</version>
               <extensions>true</extensions> <!-- Enable the extension -->
           </plugin>
           <!-- No need to configure Maven compiler plugin with extensions -->
       </plugins>
   </build>
   ```

启用 `<extensions>` 选项后，插件会执行以下操作：

* 如果 `src/main/kotlin` 和 `src/test/kotlin` 目录已存在但未在插件配置中指定，则将其注册为源代码根目录。
* 如果项目尚未声明 [`kotlin-stdlib` 依赖项](maven-set-dependencies.md#dependency-on-the-standard-library)，则自动添加。
* 向构建中添加 `compile`、`test-compile`、`kapt` 和 `test-kapt` 执行项，并将其绑定到相应的[生命周期阶段](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html)。这样就无需在 `<executions>` 中手动设置 `<id>` 和 `<goals>` 来确保 `kapt`、Kotlin 的 `compile` 和 Java 的 `compile` 按正确顺序执行。
* [根据项目中配置的 Java 编译器版本自动调整 JVM 目标版本](#jvm-target-version)。

对于 Java 与 Kotlin 混合项目，该配置可确保：

* 先编译 Kotlin 代码。
* 随后编译 Java 代码，使其可以引用 Kotlin 类。
* Maven 的默认行为不会改变插件的执行顺序。

扩展配置会替换整个 `<executions>` 部分。如需配置某个执行项，请参阅[编译 Kotlin 和 Java 源码](#compile-kotlin-and-java-sources)中的示例。

> 如果多个构建插件都覆盖了默认生命周期，并且启用了 `<extensions>` 选项，只有 `<build>` 中最后一个插件的生命周期设置会生效。之前对生命周期设置的更改都会被忽略。
>
{style="note"}

<anchor name="maven-compiler-extensions-version"/>

目前，启用 `<extensions>` 时使用的 Maven 编译器插件默认版本为 **%mavenExtensionsVersion%**。可以单独指定其他版本：

```xml
<build>
    <plugins>
        <!-- Kotlin compiler plugin configuration -->
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <version>${kotlin.version}</version>
            <extensions>true</extensions>
        </plugin>
        <!-- Maven compiler plugin configuration for Java classes -->
        <plugin>
            <groupId>org.apache.maven.plugins</groupId>
            <artifactId>maven-compiler-plugin</artifactId>
            <version>%mavenPluginVersion%</version>
        </plugin>
    </plugins>
</build>
```

### JVM 目标版本 {id=jvm-target-version}

`<extensions>` 选项可确保 Kotlin 编译器和 Maven 编译器生成相同版本的字节码。

Kotlin Maven 插件按以下优先级自动确定 JVM 目标版本：

```mermaid
graph TD
    A["<b>Priority 1</b><br/>kotlin.compiler.jdkRelease</br>or kotlin.compiler.jvmTarget"]
    B["<b>Priority 2</b><br/>maven.compiler.release"]
    C["<b>Priority 3</b><br/>maven.compiler.target"]

    A --> B
    B --> C
```

#### Kotlin 编译器的版本设置 {id=kotlin-compiler-versions}

如果项目定义了 `kotlin.compiler.jdkRelease` 或 `kotlin.compiler.jvmTarget` 属性，插件会优先采用其中指定的版本。

这两个 Kotlin 编译器选项的作用有所不同：

| Kotlin 编译器选项 | 控制输出的字节码版本 | 将 API 限制在指定的 JDK 版本内 |
|------------------------------|-----------------------------------------|-----------------------------------------------------------------------------------------------|
| `kotlin.compiler.jvmTarget` | 是 | 否，代码可使用的 JDK API 不受限制 |
| `kotlin.compiler.jdkRelease` | 是 | 是，仅允许使用指定版本的 API，等同于 Java 编译器的 `--release` 选项 |

> 同时设置 `kotlin.compiler.jdkRelease` 和 `kotlin.compiler.jvmTarget` 时，两者必须指定相同的 JDK 版本，否则会报错。
>
{style="note"}

#### Maven 编译器的版本设置 {id=maven-compiler-versions}

* 如果既未设置 `kotlin.compiler.jdkRelease`，也未设置 `kotlin.compiler.jvmTarget`，插件会采用 `maven.compiler.release` 指定的版本。

  可以通过项目属性或 `maven-compiler-plugin` 的配置指定 `maven.compiler.release`。
* 如果未设置 Maven 的 `release` 版本，插件会采用 `maven.compiler.target` 指定的版本。

  同样可以通过项目属性或 `maven-compiler-plugin` 的配置指定该版本。

Maven 编译器的 `target` 和 `release` 选项也有不同的作用：

| Maven 编译器选项 | 设置 Kotlin 的 `jvmTarget` | 设置 Kotlin 的 `jdkRelease` | 将 API 限制在指定的 JDK 版本内 |
|--------------------------|---------------------------|----------------------------|----------------------------------------------|
| `maven.compiler.target` | 是 | 否 | 否，构建所用 JDK 的类路径仍然可见 |
| `maven.compiler.release` | 是 | 是 | 是，仅允许使用指定版本的 API |

> `<extensions>` 选项只检查项目级属性和 `maven-compiler-plugin` 的全局配置，不检查插件的 `<executions>` 中定义的配置。
>
{style="note"}

## 手动配置 {id=manual-configuration}

如果没有在 Kotlin Maven 插件中启用 `<extensions>`，则需要手动配置项目，确保源码能正确编译。

可以配置 Maven 项目来编译 [Java 和 Kotlin 混合源码](#compile-kotlin-and-java-sources)，也可以[只编译 Kotlin 源码](#compile-kotlin-only-sources)。

### 编译 Kotlin 和 Java 源码 {id=compile-kotlin-and-java-sources}

要编译同时包含 Kotlin 和 Java 源文件的项目，请确保 Kotlin 编译器先于 Java 编译器运行。

只有将 Kotlin 声明编译为 `.class` 文件，Java 编译器才能看到它们。如果 Java 代码用到了 Kotlin 类，必须先编译这些类，以免出现 `cannot find symbol` 错误。

Maven 主要根据以下两个因素决定插件的执行顺序：

* 插件在 `pom.xml` 中的声明顺序。
* 内置的默认执行项，例如 `default-compile` 和 `default-testCompile`。无论它们在 `pom.xml` 中的位置如何，总是先于用户定义的执行项运行。

要控制执行顺序，请按以下方式配置：

* 在 `maven-compiler-plugin` 之前声明 `kotlin-maven-plugin`。
* 禁用 Java 编译器插件的默认执行项。
* 添加自定义执行项，显式控制编译阶段。

> 在 Maven 中，可以使用特殊的 `none` 阶段来禁用默认执行项。
>
{style="note"}

要应用 Kotlin Maven 插件，请按以下示例修改构建文件 `pom.xml`：

```xml
<build>
    <plugins>
        <!-- Kotlin compiler plugin configuration -->
        <plugin>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-maven-plugin</artifactId>
            <version>${kotlin.version}</version>
            <executions>
                <execution>
                    <id>kotlin-compile</id>
                    <phase>compile</phase>
                    <goals>
                        <goal>compile</goal>
                    </goals>
                    <configuration>
                        <sourceDirs>
                            <sourceDir>${project.basedir}/src/main/kotlin</sourceDir>
                            <!-- Ensure Kotlin code can reference Java code -->
                            <sourceDir>${project.basedir}/src/main/java</sourceDir>
                        </sourceDirs>
                    </configuration>
                </execution>
                <execution>
                    <id>kotlin-test-compile</id>
                    <phase>test-compile</phase>
                    <goals>
                        <goal>test-compile</goal>
                    </goals>
                    <configuration>
                        <sourceDirs>
                            <sourceDir>${project.basedir}/src/test/kotlin</sourceDir>
                            <sourceDir>${project.basedir}/src/test/java</sourceDir>
                        </sourceDirs>
                    </configuration>
                </execution>
            </executions>
        </plugin>

        <!-- Maven compiler plugin configuration -->
        <plugin>
            <groupId>org.apache.maven.plugins</groupId>
            <artifactId>maven-compiler-plugin</artifactId>
            <version>3.15.0</version>
            <executions>
                <!-- Disable default executions -->
                <execution>
                    <id>default-compile</id>
                    <phase>none</phase>
                </execution>
                <execution>
                    <id>default-testCompile</id>
                    <phase>none</phase>
                </execution>

                <!-- Define custom executions -->
                <execution>
                    <id>java-compile</id>
                    <phase>compile</phase>
                    <goals>
                        <goal>compile</goal>
                    </goals>
                </execution>
                <execution>
                    <id>java-test-compile</id>
                    <phase>test-compile</phase>
                    <goals>
                        <goal>testCompile</goal>
                    </goals>
                </execution>
            </executions>
        </plugin>
    </plugins>
</build>
```

此配置可确保：

* 先编译 Kotlin 代码。
* 随后编译 Java 代码，使其可以引用 Kotlin 类。
* Maven 的默认行为不会改变插件的执行顺序。

有关 Maven 如何处理插件执行项的详情，请参阅 Maven 官方文档中的[默认插件执行 ID 指南](https://maven.apache.org/guides/mini/guide-default-execution-ids.html)。

### 仅编译 Kotlin 源码 {id=compile-kotlin-only-sources}

要编译仅包含 Kotlin 源文件的项目，请声明源代码根目录并配置 Kotlin Maven 插件：

1. 在 `<build>` 中指定源码目录：

    ```xml
    <build>
        <sourceDirectory>src/main/kotlin</sourceDirectory>
        <testSourceDirectory>src/test/kotlin</testSourceDirectory>
    </build>
    ```

2. 确保已应用 Kotlin Maven 插件：

    ```xml
    <build>
        <plugins>
            <plugin>
                <groupId>org.jetbrains.kotlin</groupId>
                <artifactId>kotlin-maven-plugin</artifactId>
                <version>${kotlin.version}</version>
                <executions>
                    <execution>
                        <id>compile</id>
                        <goals>
                            <goal>compile</goal>
                        </goals>
                    </execution>
                    <execution>
                        <id>test-compile</id>
                        <goals>
                            <goal>test-compile</goal>
                        </goals>
                    </execution>
                </executions>
            </plugin>
        </plugins>
    </build>
    ```

### 设置 JDK 版本 {id=set-jdk-version}

Kotlin 支持使用 [Maven 工具链](https://maven.apache.org/guides/mini/guide-using-toolchains.html)管理构建所用的 JDK 版本。

在构建中配置 `maven-toolchains-plugin` 后，可以单独指定编译 Kotlin 所用的 JDK，不受运行 Maven 的 JVM 版本（由环境变量 `JAVA_HOME` 设置）的限制。Kotlin Maven 插件会自动选用指定的 JDK 工具链，并通过 [`-jdk-home` 选项](compiler-reference.md#jdk-home-path)将 JDK 的主目录传给编译器。

这样只需配置一个工具链，就能统一控制构建中所有插件所用的 JDK，包括编译 Kotlin 时使用的 JDK。例如：

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-toolchains-plugin</artifactId>
    <version>3.2.0</version>
    <executions>
        <execution>
            <goals>
                <goal>toolchain</goal>
            </goals>
        </execution>
    </executions>
    <configuration>
        <toolchains>
            <jdk>
                <version>21</version>
            </jdk>
        </toolchains>
    </configuration>
</plugin>
```

编译 Kotlin 所用的 JDK 有多种配置方式。插件按以下优先级确定 JDK 版本：

```Mermaid
graph TD
    A["<b>Priority 1</b><br/>jdkHome option of the kotlin-maven-plugin"]
    B["<b>Priority 2</b><br/>JDK version set in the <br/>maven-toolchains-plugin"]
    C["<b>Priority 3</b><br/>JAVA_HOME version"]

    A --> B
    B --> C
```

* 在 `kotlin-maven-plugin` 配置中通过 `jdkHome` 选项设置的 JDK 版本始终优先于工具链指定的版本。
* `maven-toolchains-plugin` 中设置的 JDK 版本优先于环境变量 `JAVA_HOME` 指定的版本。

还可以使用插件专用的 `<jdkToolchain>` 选项，直接为 `kotlin-maven-plugin` 的工具链指定 JDK 版本。与 `maven-toolchains-plugin` 相比，此参数仅影响 Kotlin 编译，不影响构建中的其他插件。

通过 `maven-toolchains-plugin` 或 `<jdkToolchain>` 指定的工具链 JDK 版本只决定 Kotlin 编译器使用哪个 JDK，不会改变生成的字节码版本。

要控制字节码版本，请显式设置 [`jvmTarget`](maven-kotlin-compiler.md#attributes-specific-to-jvm) 选项。如果未设置，Kotlin Maven 插件会使用 [`jdkRelease`](maven-kotlin-compiler.md#attributes-specific-to-jvm) 选项的值。两者均未设置时，使用默认版本 `%defaultJvmTargetVersion%`。

> 目前，通过 `maven-toolchains-plugin` 指定 JDK 版本[不会影响 `kotlin-maven-plugin` 的 `kapt` 和 `test-kapt` 目标](https://youtrack.jetbrains.com/issue/KT-79897)。请通过环境变量 `JAVA_HOME` 为这两个目标设置所需的版本。
>
{style="note"}

## 配置 Java 模块（JPMS） {id=configure-java-modules-jpms}

Kotlin Maven 插件支持 [Java 平台模块系统（JPMS）](https://dev.java/learn/modules/)，因此可以将 Kotlin 代码与模块描述文件 `module-info.java` 一起编译，并像使用其他 Java 模块一样使用生成的模块。

无需在构建文件中添加 JPMS 专用选项，只需配置 Kotlin 编译器先于 Maven 编译器运行。

如果存在 `module-info.java`，Kotlin 编译器会将其视为源文件，并使用模块路径代替类路径进行编译。Kotlin 编译器读取描述文件来解析模块依赖图，随后由 Maven 编译器将描述文件编译为 `module-info.class`。

要配置 Java 模块，请在 `${project.basedir}/src/main/java` 目录下创建 `module-info.java` 文件，并在其中声明模块所需的全部依赖项以及要导出的包。例如：

```java
module org.example.myapp {
    requires transitive kotlin.stdlib;
    requires java.net.http;

    exports org.example.myapp;
}
```

请注意以下几点：

* Java 模块只能使用已声明的依赖项。由于编译时使用模块路径，描述文件必须列出 Kotlin 代码用到的所有依赖项，包括标准库、JDK 模块（`java.base` 除外）和其他库。否则可能出现 `Unresolved reference` 错误。
* 模块中 Kotlin 文件的包名必须与 `module-info.java` 中的包名一致，否则构建可能失败并报告 `Package is empty or does not exist`。
* 在构建文件 `pom.xml` 中配置[先编译 Kotlin，再编译 Java](#compile-kotlin-and-java-sources)。如果使用[自动项目配置](#automatic-configuration)，`<extensions>` 选项已确保这一顺序。

## 下一步 {id=what-s-next}

[在 Kotlin Maven 项目中设置依赖项](maven-set-dependencies.md)