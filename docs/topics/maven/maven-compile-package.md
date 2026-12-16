[//]: # (title: 使用 Maven 打包应用)

使用 Maven 打包 Kotlin 应用时，可以创建标准 JAR 文件，也可以创建包含所有依赖项的自包含 JAR 文件（fat JAR）。打包后的应用可以分发到任何安装了 Java 运行时环境（JRE）的计算机上运行。

## 创建 JAR 文件 {id=create-jar-files}

要创建仅包含本模块代码的小型 JAR 文件，请在 Maven 项目的 `pom.xml` 文件的 `<build><plugins>` 下添加以下配置。其中，`main.class` 属性指定 Kotlin 或 Java 主类：

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-jar-plugin</artifactId>
    <version>3.5.0</version>
    <configuration>
        <archive>
            <manifest>
                <addClasspath>true</addClasspath>
                <mainClass>${main.class}</mainClass>
            </manifest>
        </archive>
    </configuration>
</plugin>
```

## 创建自包含 JAR 文件 {id=create-self-contained-jar-files}

要创建同时包含本模块代码和依赖项的自包含 JAR 文件，请在 Maven 项目的 `pom.xml` 文件的 `<build><plugins>` 下添加以下配置。其中，`main.class` 属性指定 Kotlin 或 Java 主类：

```xml
<plugin>
    <groupId>org.apache.maven.plugins</groupId>
    <artifactId>maven-assembly-plugin</artifactId>
    <version>3.8.0</version>
    <executions>
        <execution>
            <id>make-assembly</id>
            <phase>package</phase>
            <goals> <goal>single</goal> </goals>
            <configuration>
                <archive>
                    <manifest>
                        <mainClass>${main.class}</mainClass>
                    </manifest>
                </archive>
                <descriptorRefs>
                    <descriptorRef>jar-with-dependencies</descriptorRef>
                </descriptorRefs>
            </configuration>
        </execution>
    </executions>
</plugin>
```

将这个自包含 JAR 文件直接传给 JRE 即可运行应用：

``` bash
java -jar target/mymodule-0.0.1-SNAPSHOT-jar-with-dependencies.jar
```
