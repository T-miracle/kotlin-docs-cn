[//]: # (title: 配置构建以使用 EAP 版本)

<tldr>
 <p>目前没有可用的预览版本。</p>
 <!-- <p>最新的 Kotlin EAP 版本：<strong>%kotlinEapVersion%</strong></p> -->
 <!-- <p><a href="eap.md#build-details">查看 Kotlin EAP 版本详情</a></p> -->
</tldr>

要在构建中使用 Kotlin 抢先体验计划（EAP）版本，需要完成两项配置：

* 指定 Kotlin 的 EAP 版本。请查看[可用的 EAP 版本列表](eap.md#build-details)。
* 将依赖项切换到相应的 EAP 版本。Kotlin 的 EAP 版本可能与上一正式版配套的库不兼容。

以下分别介绍如何配置 Gradle 和 Maven 构建：

* [在 Gradle 中配置](#configure-in-gradle)
* [在 Maven 中配置](#configure-in-maven)

## 在 Gradle 中配置 {id=configure-in-gradle}

本节介绍如何进行以下调整：

* [调整 Kotlin 版本](#adjust-the-kotlin-version)
* [调整依赖版本](#adjust-versions-in-dependencies)

### 调整 Kotlin 版本 {id=adjust-the-kotlin-version}

在 `build.gradle(.kts)` 的 `plugins` 块中，将 `KOTLIN-EAP-VERSION` 替换为实际的 EAP 版本号，例如 `%kotlinEapVersion%`。请查看[可用的 EAP 版本列表](eap.md#build-details)。

也可以在 `settings.gradle(.kts)` 的 `pluginManagement` 块中指定 EAP 版本。详情请参阅 [Gradle 文档](https://docs.gradle.org/current/userguide/plugins.html#sec:plugin_version_management)。

以下是多平台项目的配置示例：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
plugins {
    java
    kotlin("multiplatform") version "KOTLIN-EAP-VERSION"
}

repositories {
    mavenCentral()
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
plugins {
    id 'java'
    id 'org.jetbrains.kotlin.multiplatform' version 'KOTLIN-EAP-VERSION'
}

repositories {
    mavenCentral()
}
```

</tab>
</tabs>

### 调整依赖版本 {id=adjust-versions-in-dependencies}

如果项目使用了 kotlinx 库，当前的库版本可能与 Kotlin 的 EAP 版本不兼容。

请在依赖项中指定兼容的库版本。兼容库列表见 [EAP 构建详情](eap.md#build-details)。

> 通常，我们只为某个发布系列的首个 EAP 版本构建配套的库。这些库也适用于该系列后续的 EAP 版本。
> 
> 如果后续的 EAP 版本引入了不兼容的变更，我们会发布新版的库。
>
{style="note"}

以 **kotlinx.coroutines** 为例，请指定与 `%kotlinEapVersion%` 兼容的库版本 `%coroutinesEapVersion%`。

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
dependencies {
    implementation("org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesEapVersion%")
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
dependencies {
    implementation "org.jetbrains.kotlinx:kotlinx-coroutines-core:%coroutinesEapVersion%"
}
```

</tab>
</tabs>

## 在 Maven 中配置 {id=configure-in-maven}

在下面的 Maven 项目配置示例中，将 `KOTLIN-EAP-VERSION` 替换为实际版本号，例如 `%kotlinEapVersion%`。请查看[可用的 EAP 版本列表](eap.md#build-details)。

```xml
<project ...>
    <properties>
        <kotlin.version>KOTLIN-EAP-VERSION</kotlin.version>
    </properties>

    <repositories>
        <repository>
           <id>mavenCentral</id>
           <url>https://repo1.maven.org/maven2/</url>
        </repository>
    </repositories>

    <pluginRepositories>
       <pluginRepository>
          <id>mavenCentral</id>
          <url>https://repo1.maven.org/maven2/</url>
       </pluginRepository>
    </pluginRepositories>

    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-stdlib</artifactId>
            <version>${kotlin.version}</version>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.jetbrains.kotlin</groupId>
                <artifactId>kotlin-maven-plugin</artifactId>
                <version>${kotlin.version}</version>
                ...
            </plugin>
        </plugins>
    </build>
</project>
```

## 遇到问题时如何处理 {id=if-you-run-into-any-problems}

* 在[问题跟踪系统 YouTrack](https://kotl.in/issue) 中报告问题。
* 在 [Kotlin Slack 的 #eap 频道](https://app.slack.com/client/T09229ZC6/C0KLZSCHF)寻求帮助（[获取邀请](https://surveys.jetbrains.com/s3/kotlin-slack-sign-up)）。
* [修改构建脚本](#adjust-the-kotlin-version)，回退到最新稳定版。
