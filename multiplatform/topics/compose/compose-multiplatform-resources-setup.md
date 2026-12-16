[//]: # (title: 设置和配置多平台资源)
<web-summary>了解如何配置 Compose Multiplatform 项目以使用多平台资源。</web-summary>

<show-structure depth="3"/>

要在项目中使用多平台资源，请按以下步骤配置项目。

1. 添加资源库依赖项。
2. 为每种类型的资源创建所需的目录。
3. 为带限定符的资源创建额外目录，例如用于深色主题的图片或本地化字符串文件。

## 构建脚本与目录设置 {id="build-script-and-directory-setup"}

要在多平台项目中访问资源，请添加资源库依赖项，并按以下方式组织文件。

1. 打开存放资源的模块（例如 `shared`）的 `build.gradle.kts` 文件，为 `commonMain` 源码集添加以下依赖项。

   ```kotlin
   kotlin {
       //...
       sourceSets {
           commonMain.dependencies {
               implementation("org.jetbrains.compose.components:components-resources:%org.jetbrains.compose%")
           }
       }
   }
   ```

2. 在需要添加资源的源码集目录（本例中为 `commonMain`）下创建 `composeResources` 目录。

   ![Compose 资源项目结构](compose-resources-structure.png){width=250}

3. 按照以下规则来组织 `composeResources` 目录结构：

   * 图片放在 `drawable` 目录中。Compose Multiplatform 支持位图（JPEG、PNG、BMP 和 WebP）、Android XML 矢量图（不支持引用 Android 资源）以及 SVG 图片（Android 除外）。
     
     请将 SVG 图片放到不参与 Android 编译的源码集的 `drawable` 目录中。如果将 SVG 图片放在 `commonMain` 中，项目虽然可以构建，但应用在 Android 设备上运行时会出错。
   * 字体文件应该放在 `font` 目录中。
   * 字符串放在 `values` 目录中。
   * 其他文件放在 `files` 目录中，可以自行组织子目录。

### 自定义资源目录 {id="custom-resource-directories"}

在 `build.gradle.kts` 文件的 `compose.resources {}` 部分，你可以为每个源码集指定自定义资源目录。自定义目录会替换该源码集所对应的默认 `composeResources` 目录。

自定义目录的结构应与默认的 `composeResources` 目录相同，例如使用 `drawable` 子目录存放图片，使用 `font` 子目录存放字体。

要指定自定义资源目录，请将其指向项目中的某个目录。

```kotlin
compose.resources {
    customDirectory(
        sourceSetName = "jvmMain",
        directoryProvider = provider { layout.projectDirectory.dir("desktopResources") }
    )
}
```

也可以指定由 Gradle 任务生成内容的目录，例如存放下载文件的目录。在处理源码集中的资源之前，Gradle 会自动运行这些任务。

```kotlin
abstract class DownloadRemoteFiles : DefaultTask() {

    @get:OutputDirectory
    abstract val outputDir: DirectoryProperty

    @TaskAction
    fun run() { /* your code for downloading files into outputDir */ }
}

compose.resources {
    customDirectory(
        sourceSetName = "iosMain",
        directoryProvider = tasks.register<DownloadRemoteFiles>("downloadedRemoteFiles") {
            outputDir.set(layout.buildDirectory.dir("downloadedRemoteFiles"))
        }.flatMap { it.outputDir }
    )
}
```
{initial-collapse-state="collapsed" collapsible="true"  collapsed-title="directoryProvider = tasks.register<DownloadRemoteFiles>"}

有关自定义资源访问方式的更多信息，请参见[访问和使用资源](compose-multiplatform-resources-usage.md#customizing-accessor-class-generation)。

### Android 库目标中的资源 {id="resources-in-an-android-library-target"}

要为 Android 库目标打包多平台资源，请在 `kotlin.android {}` 块中启用 Android 资源支持。

```kotlin
kotlin {
    android {
        androidResources.enable = true
    }
}
```

无论是否启用此设置，构建时都会生成 `Res` 类和资源访问器，项目也能编译通过。但如果禁用该设置，Android 制品中将不包含这些资源，运行时访问它们会抛出 `MissingResourceException`。

## 自定义 Web 资源路径 {id="custom-web-resource-paths"}

可以使用 `configureWebResources()` 自定义 Web 资源路径。这是 `org.jetbrains.compose.resources` 包中的 Kotlin 运行时函数。请在 Web 应用的 `main()` 函数中、首次组合之前调用它。

```kotlin
// Maps resources to an application-specific path
configureWebResources {
    resourcePathMapping { path -> "/myApp/resources/$path" }
}

// Maps resources to an external CDN
configureWebResources {
    resourcePathMapping { path -> "https://mycdn.com/myApp/res/$path" }
}
```

`resourcePathMapping` Lambda 表达式接收资源的完整内部路径，例如 `composeResources/<package of the Res class>/files/myDir/someFile.bin`，并返回用于加载资源的路径或 URL。默认映射为 `path -> "./$path"`。

浏览器按照与 HTML 链接相同的规则解析返回的路径并加载资源。

* 以 `/` 开头的路径相对于域名根目录解析。
* 以 `http://` 或 `https://` 开头的绝对 URL 可直接使用，适用于托管在外部域名或 CDN 上的资源。
* 其他值（如 `./my-resources/`）相对于当前页面所在目录解析。

> `configureWebResources()` 会将映射应用于所有模块的资源，每次调用都会覆盖此前的映射。要恢复默认行为，请显式设置 `configureWebResources { resourcePathMapping { path -> "./$path" } }`。
> 
{style="note"}

## 限定符 {id="qualifiers"}

有时，同一资源需要根据区域设置、屏幕密度或界面主题等环境条件采用不同的呈现方式。为此，资源库提供了限定符。

> 要了解如何设置资源相关参数，请参见[管理本地资源环境](compose-resource-environment.md)。
>
{style="tip"}

除 `files` 目录中的原始文件外，所有资源类型都支持限定符。请在目录名后添加连字符，再接上限定符。

![多平台资源目录中的限定符](compose-resources-qualifiers.png){width=250}

资源库按优先级从高到低依次支持以下限定符：[语言](#language-and-regional-qualifiers)（包括地区和文字系统）、[主题](#theme-qualifier)和[密度](#density-qualifier)。

不同类型的限定符可以组合使用。例如，`drawable-en-rUS-mdpi-dark` 表示适用于美国英语、160 DPI 屏幕密度和深色主题的图片资源。

Compose Multiplatform 按以下规则查找符合条件的资源。
* 如果没有资源匹配请求的语言或主题，则使用默认资源（即不带限定符的资源）。对于使用多种文字系统的语言，请参见[多种文字系统的回退规则](#fallback-for-languages-with-multiple-scripts)。
* 如果没有资源匹配请求的密度，Compose Multiplatform 会查找[最接近该密度的资源](#density-qualifier)。如果没有任何指定了密度的资源，则使用默认资源。
* 按限定符的优先级依次筛选资源，直到只剩一个匹配项。

  例如，如果只有一个资源匹配请求的语言，即使主题或密度不匹配，也会使用该资源。假设项目中只有 `drawable` 和 `drawable-en-rUS-mdpi-dark` 两个目录，使用美国英语和浅色主题的设备仍会从 `drawable-en-rUS-mdpi-dark` 目录加载图片。

### 语言和地区限定符 {id="language-and-regional-qualifiers"}

你可以将语言限定符和地区限定符结合起来使用：

* 语言由两个字母（ISO 639-1）或三个字母（ISO 639-2）的[语言代码](https://www.loc.gov/standards/iso639-2/php/code_list.php)表示。
* 可以在语言代码后附加一个由两个字母组成的 [ISO 3166-1-alpha-2](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2) 地区代码。地区代码前必须加上小写的 `r`，例如 `drawable-es-rMX`。
* 限定符必须匹配平台报告的语言代码。平台通常报告双字母代码。同一语言的双字母代码和三字母代码不会自动互相匹配。例如，设置为墨西哥西班牙语的设备会报告 `es-MX`，因此永远不会选用 `drawable-spa-rMX` 目录中的资源。
* 语言代码和地区代码都是区分大小写的。

要指定文字系统或其他 [BCP 47](https://www.rfc-editor.org/info/bcp47) 子标签，请使用 `b+` 前缀，并将后续所有连字符 `-` 替换为 `+`，例如 `values-b+zh+Hans` 和 `values-b+zh+Hant`。

三位数字的地区代码也使用相同的语法。例如，拉丁美洲西班牙语应使用 `values-b+es+419`。带 `r` 前缀的 `values-es-r419` 无法正确解析。

> 有关如何使用地区特有的格式，请参见[本地化](compose-regional-format.md)。
>
{style="tip"}

#### 多种文字系统的回退规则 {id="fallback-for-languages-with-multiple-scripts"}

平台报告的区域设置经常不含文字系统信息，例如报告 `zh` 或 `zh-CN`，而非 `zh-Hans` 或 `zh-Hant`。Android、桌面和 Web 平台都可能出现这种情况。尤其是浏览器，通常会将中文区域设置报告为 `zh-CN` 或 `zh-TW`。

指定了文字系统的目录（如 `values-b+zh+Hans`）也可以匹配同一语言中未指定文字系统的请求。最终结果取决于该语言有多少个指定了文字系统的目录。

* 如果只有一个此类目录，例如 `values-b+zh+Hans`，则 `zh` 等未指定文字系统的请求会使用该目录。
* 如果有多个目录，例如 `values-b+zh+Hans` 和 `values-b+zh+Hant` 都能匹配 `zh`，资源库就无法从中选择一个。此时不会回退到默认资源（不带限定符的资源），应用会抛出 `IllegalStateException`，错误消息为 `Resource with ID='...' has more than one file`。

为避免此异常，如果某种语言有多个指定了文字系统的目录，请为该语言再创建一个不指定文字系统的目录。这样，`zh` 或 `zh-CN` 等未指定文字系统的请求将使用这个目录，而 `zh-Hans` 等指定了文字系统的请求仍会使用对应的专属目录。

```
commonMain/composeResources/
├── values/                 # Default resources
├── values-zh/              # Resources for `zh` without a script
├── values-b+zh+Hans/
└── values-b+zh+Hant/
```

### 主题限定符 {id="theme-qualifier"}

可以添加 `light` 或 `dark` 限定符。Compose Multiplatform 会根据当前系统主题自动选择相应的资源。

### 密度限定符 {id="density-qualifier"}

可以使用以下密度限定符。

* `ldpi` – 120 DPI，密度为 0.75 倍
* `mdpi` – 160 DPI，密度为 1 倍
* `hdpi` – 240 DPI，密度为 1.5 倍
* `xhdpi` – 320 DPI，密度为 2 倍
* `xxhdpi` – 480 DPI，密度为 3 倍
* `xxxhdpi` – 640 DPI，密度为 4 倍

系统设置的屏幕密度决定了要使用的资源。

如果找不到完全匹配的资源，资源库会先查找密度更高的资源，再查找密度更低的资源，最后才使用默认资源（不带密度限定符的资源）。例如，设备的屏幕密度为 1.5 倍时，如果只有 `drawable`、`drawable-mdpi` 和 `drawable-xxhdpi` 三个资源目录，Compose 会优先使用 `drawable-xxhdpi` 中的图片。

## 发布 {id="publication"}

从 Compose Multiplatform 1.6.10 开始，所有必要的资源都会打包到 Maven 制品中。

要启用此功能，你的项目需要使用 Kotlin 2.0.0 或更高版本，以及 Gradle 7.6 或更高版本。

## 下一步 {id="what-s-next"}

* 通过 [](compose-multiplatform-resources-usage.md) 了解如何访问已配置的资源，以及如何自定义默认生成的资源访问器。
* 查看官方[演示项目](https://github.com/JetBrains/compose-multiplatform/tree/master/components/resources/demo)，了解如何在面向 iOS、Android 和桌面的 Compose Multiplatform 项目中处理资源。
