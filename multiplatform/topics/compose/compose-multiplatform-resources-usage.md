[//]: # (title: 在应用中使用多平台资源)
<web-summary>了解如何在 Compose Multiplatform 中访问图片、字符串、字体和原始文件，并将这些资源传给其他库。</web-summary>

<show-structure depth="2"/>

[配置项目资源](compose-multiplatform-resources-setup.md)后，请构建项目，生成用于访问资源的 `Res` 类。如需重新生成 `Res` 类及所有资源访问器，请再次构建项目，或在 IDE 中重新导入项目。

之后，就可以利用生成的类，在自己的代码中或通过外部库访问多平台资源。

本文介绍以下内容。

* [导入生成的 `Res` 类及其访问器](#importing-the-generated-class)。
* [自定义访问器的生成方式](#customizing-accessor-class-generation)，包括公开生成的类、重命名类、指定所属包及控制生成时机。
* 使用[图片](#images)、[图标](#icons)、[字符串](#strings)、[字体](#fonts)和[原始文件](#raw-files)。
* [按字符串 ID 查找资源](#generated-maps-for-resources-and-string-ids)。
* [将多平台资源用作 Android 资产文件](#compose-multiplatform-resources-as-android-assets)。
* 处理 Web 资源。
  * 利用浏览器功能和预加载 API [预加载资源](compose-web-resources.md#preloading-of-resources-for-web-targets)。
  * 使用[自动字体回退机制](compose-web-resources.md#automatic-font-fallback)显示缺失的字符。
  * [缓存 Web 资源](compose-web-resources.md#caching-web-resources)。
* 与外部库和资源交互，包括[使用外部库](#accessing-multiplatform-resources-from-external-libraries)、[远程文件](#remote-files)和 [Java 资源](#using-java-resources)。

## 导入生成的类 {id="importing-the-generated-class"}

要使用配置好的资源，请先导入生成的类。例如，导入以下内容。

```kotlin
import project.shared.generated.resources.Res
import project.shared.generated.resources.example_image
```

其中各名称的含义如下。
* `project` 是项目名称。
* `shared` 是存放资源目录的模块。
* `Res` 是生成的类的默认名称。
* `example_image` 是 `composeResources/drawable` 目录中某个图片文件的名称，不含扩展名（例如 `example_image.png`）。

除了 `Res` 类和资源访问器，这个包还包含[自动生成的映射](#generated-maps-for-resources-and-string-ids)，例如 `allDrawableResources`。通过这些映射，可以按字符串 ID 访问资源。

## 自定义访问器的生成方式 {id="customizing-accessor-class-generation"}

可以通过 Gradle 设置自定义生成的类。

在 `build.gradle.kts` 文件的 `compose.resources {}` 块中，可以通过以下设置控制类的生成方式。

```kotlin
compose.resources {
    publicResClass = true
    packageOfResClass = "me.sample.library.resources"
    nameOfResClass = "MyRes"
    generateResClass = always
}
```

* 将 `publicResClass` 设为 `true` 可以公开生成的类。默认情况下，该类的可见性为 [internal](https://kotlinlang.org/docs/visibility-modifiers.html)。
* `packageOfResClass` 指定生成的类所在的包。默认包名为 `{group name}.{module name}.generated.resources`。
* `nameOfResClass` 指定生成的类的名称，默认为 `Res`。
* `generateResClass` 控制类的生成时机。
  * `auto` 是默认值。仅当项目通过 `implementation` 或 `api` 显式声明对资源库的依赖时才生成该类。
  * `always` 无条件生成该类。如果项目仅间接依赖资源库，这个选项会很有用。
  * `never` 禁止生成该类。

## 使用资源 {id="resource-usage"}

### 图片 {id="images"}

可绘制资源可以作为普通图片、位图或 XML 矢量图使用。**除 Android 外**，所有平台均支持 SVG 图片。

> 如果将 SVG 图片放入 `commonMain`，虽然项目能为 Android 构建成功，但应用会在运行时抛出 `IllegalStateException`，错误消息为 `Android platform doesn't support SVG format`。
> 
> 请将 SVG 图片放入不参与 Android 编译的源码集的 `composeResources/drawable` 目录。例如，可以像[演示项目](https://github.com/JetBrains/compose-multiplatform/tree/master/components/resources/demo)那样，创建自定义的 `nonAndroidMain` 源码集来存放这些图片。
>
{style="note"}

* 要将可绘制资源加载为 `Painter`，请调用 `painterResource()`。

  ```kotlin
  @Composable
  fun painterResource(resource: DrawableResource): Painter {...}
  ```
  
  例如：

  ```kotlin
  Image(
      painter = painterResource(Res.drawable.my_image),
      contentDescription = null
  )
  ```

  * 除 Web 目标外，`painterResource()` 在所有目标上都同步执行。在 Web 目标上，首次组合时会返回一个空的 `Painter`，之后在重组时将其替换为已加载的图片。

    从 Compose Multiplatform 1.13.0 开始，可以使用实验性挂起函数 `awaitPendingResourceStateLoads()` 等待所有待处理的异步资源加载操作结束。这对截图测试尤其有用。失败或取消的加载操作也视为已完成。

  * 对于 `.png`、`.jpg`、`.bmp` 和 `.webp` 等位图格式，`painterResource()` 会加载 `BitmapPainter`。对于 Android XML 矢量可绘制资源，则会加载 `VectorPainter`。

    XML 矢量可绘制资源与 [Android 中的格式](https://developer.android.com/reference/android/graphics/drawable/VectorDrawable)相同，唯一区别是不能引用外部 Android 资源。

* 要将可绘制资源加载为 `ImageBitmap` 位图，请调用 `imageResource()`。

  ```kotlin
  @Composable
  fun imageResource(resource: DrawableResource): ImageBitmap {...}
  ```

  例如：

  ```kotlin
  Image(
      bitmap = imageResource(Res.drawable.my_image),
      contentDescription = null
  )
  ```
  
* 要将可绘制资源加载为 `ImageVector` XML 矢量图，请调用 `vectorResource()`。

  ```kotlin
  @Composable
  fun vectorResource(resource: DrawableResource): ImageVector {...}
  ```

  例如：

  ```kotlin
  Image(
      imageVector = vectorResource(Res.drawable.ic_sample_icon),
      contentDescription = null
  )
  ```

#### 在画布上绘制图像 {id="drawing-images-on-a-canvas"}

如果希望自行绘制资源图片而不使用可组合函数 `Image()`，请将图片加载为 `ImageBitmap` 或 `ImageVector`，然后在 `DrawScope` 中绘制。

* 要绘制一个 `ImageBitmap`，请使用 `DrawScope.drawImage()` 方法。
* 要绘制一个 `ImageVector`，首先需要使用 `rememberVectorPainter()` 方法创建一个 `Painter` 对象，然后使用 `Painter.draw()` 方法进行绘制。

在 `DrawScope` 中以像素为单位指定偏移量及尺寸：

```kotlin
import androidx.compose.foundation.Canvas
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.drawscope.translate
import androidx.compose.ui.graphics.vector.rememberVectorPainter

val myImageRaster = imageResource(Res.drawable.my_image_raster)
val myImageVectorPainter = rememberVectorPainter(vectorResource(Res.drawable.my_image_vector))

Canvas(modifier = Modifier.fillMaxSize()) {
    // Inside the lambda, `this` is an instance of `DrawScope`,
    // which provides `drawImage()` and `translate()`
    drawImage(image = myImageRaster, topLeft = Offset(20f, 20f))
    translate(left = 20f, top = myImageRaster.height + 40f) {
        // The `Painter.draw()` function uses both the 
        // `DrawScope` and `Painter` as receivers
        with(myImageVectorPainter) {
            draw(Size(200f, 200f))
        }
    }
}
```

### 图标 {id="icons"}

你可以使用 Material Symbols 库中提供的 Android 矢量 XML 图标：

1. 打开 [Google Fonts 图标库](https://fonts.google.com/icons)，选择一个图标，切换到 Android 选项卡，然后点击 **Download**。

2. 将下载的 XML 图标文件放入多平台资源目录下的 `drawable` 子目录中。

3. 打开 XML 图标文件，将 `android:fillColor` 设为 `#000000`。Compose Multiplatform 仅支持十六进制颜色值。如果使用 `@android:color/white` 等 Android 资源引用，应用会因 `java.lang.IllegalArgumentException: Invalid color value` 而崩溃。

   Compose Multiplatform 也会忽略 `android:tint` 属性。如果要调整图标的颜色，可以使用 `Image.colorFilter` 参数，具体方法如下所示。

   <compare>
        <code-block lang="xml"><![CDATA[
            <vector xmlns:android="..."
                android:width="24dp"
                android:height="24dp"
                android:viewportWidth="960"
                android:viewportHeight="960"
                android:tint="?attr/colorControlNormal">
                <path
                    android:fillColor="@android:color/white"
                    android:pathData="..."/>
            </vector>
        ]]></code-block>
        <code-block lang="xml"><![CDATA[
            <vector xmlns:android="..."
                android:width="24dp"
                android:height="24dp"
                android:viewportWidth="960"
                android:viewportHeight="960">
   
                <path
                    android:fillColor="#000000"
                    android:pathData="..."/>
            </vector>
        ]]></code-block>
   </compare>
   
4. 构建项目以生成资源访问器，也可以让 [Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)自动完成这一步。

以下示例展示如何在 Compose Multiplatform 中访问图标并通过 `colorFilter` 参数调整颜色。

```kotlin
Image(
    painter = painterResource(Res.drawable.ic_sample_icon),
    contentDescription = "Sample icon",
    modifier = Modifier.size(24.dp),
    colorFilter = ColorFilter.tint(Color.Blue)
)
```

### 字符串 {id="strings"}

将字符串资源存放在 `composeResources/values` 目录下的 XML 文件中。每个文件中的每个条目都会生成一个静态访问器。

要为不同的区域设置提供本地化字符串，请参见[字符串本地化指南](compose-localize-strings.md)。

#### 简单字符串 {id="simple-strings"}

如果要存储一个简单的字符串，只需在 XML 中添加一个 `<string>` 元素即可：

```XML
<resources>
    <string name="app_name">My awesome app</string>
    <string name="title">Some title</string>
</resources>
```

要以 `String` 的形式获取字符串资源，请使用以下代码。

<tabs>
<tab title= "在可组合代码中">

```kotlin
@Composable
fun stringResource(resource: StringResource): String {...}

@Composable
fun stringResource(resource: StringResource, vararg formatArgs: Any): String {...}
```

例如：

```kotlin
Text(stringResource(Res.string.app_name))
```

</tab>
<tab title= "在非可组合代码中">

```kotlin
suspend fun getString(resource: StringResource): String

suspend fun getString(resource: StringResource, vararg formatArgs: Any): String
```

例如：

```kotlin
coroutineScope.launch {
    val appName = getString(Res.string.app_name)
}
```

</tab>
</tabs>

字符串资源支持以下特殊符号。

* `\n` – 表示换行
* `\t` – 用于表示制表符。
* `\uXXXX` – 用于表示某个特定的 Unicode 字符

与 [Android 字符串](https://developer.android.com/guide/topics/resources/string-resource#escaping_quotes)不同，这里无须转义“@”和“?”等特殊字符。

> 在安装了 [Kotlin Multiplatform 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)的 IDE 中，可以使用类似 Emmet 的简写语法，直接在 XML 文件中添加字符串、字符串数组和复数字符串资源。
> 
> 在 `strings.xml` 文件中输入缩写并按 **Tab** 键，即可将缩写展开为对应的字符串标签。
> * `test` → `<string name="test"></string>`
> * `test{Example}` 或 `s.test{Example}` → `<string name="test">Example</string>`
>
{style="tip"}

#### 字符串模板 {id="string-templates"}

目前，字符串资源对参数提供基本支持。创建模板时，用 `%<number>` 指定参数在字符串中的位置，再添加 `$d` 或 `$s` 后缀，表示这里是变量占位符。举个例子：

```XML
<resources>
    <string name="str_template">Hello, %2$s! You have %1$d new messages.</string>
</resources>
```

创建并导入字符串模板资源后，就可以引用该资源，并按顺序传入占位符对应的实参。

```kotlin
Text(stringResource(Res.string.str_template, 100, "User_name"))
```

`$s` 后缀和 `$d` 后缀之间没有任何区别，也不支持其他后缀。你可以在资源字符串中使用 `%1$s` 占位符来显示小数，例如：

```XML
<resources>
    <string name="price">Price: %1$s</string>
</resources>
```

```kotlin
Text(stringResource(Res.string.price, 100.1f))
// "Price: 100.1"
```

> 在安装了 [Kotlin Multiplatform 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)的 IDE 中，可以使用内联数字缩写，无须手动输入 `%1$s` 或 `%2$d`。例如，在字符串值中输入 `1` 或 `1s` 会展开为 `%1$s`，输入 `2d` 会展开为 `%2$d`。
> 
{style="tip"}

#### 字符串数组 {id="string-arrays"}

可以将相关字符串组成数组，以 `List<String>` 的形式访问。

```XML
<resources>
    <string name="app_name">My awesome app</string>
    <string name="title">Some title</string>
    <string-array name="str_arr">
        <item>item \u2605</item>
        <item>item \u2318</item>
        <item>item \u00BD</item>
    </string-array>
</resources>
```

要获取相应的列表，请使用以下代码：

<tabs>
<tab title= "在可组合代码中">

```kotlin
@Composable
fun stringArrayResource(resource: StringArrayResource): List<String> {...}
```

例如：

```kotlin
val arr = stringArrayResource(Res.array.str_arr)
if (arr.isNotEmpty()) Text(arr[0])
```

</tab>
<tab title= "在非可组合代码中">

```kotlin
suspend fun getStringArray(resource: StringArrayResource): List<String>
```

例如：

```kotlin
coroutineScope.launch {
    val items = getStringArray(Res.array.str_arr)
}
```

</tab>
</tabs>

> 在安装了 [Kotlin Multiplatform 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)的 IDE 中，可以通过类似 Emmet 的语法快速定义字符串数组。使用 `string-array`、`sa` 或 `>` 可生成空数组模板。要创建指定名称、元素数量和初始文本的数组，请输入 `test>2{Hello}`，然后按 **Tab** 键。
> ```xml
> <string-array name="test">
>    <item>Hello</item>
>    <item>Hello</item>
> </string-array>
> ```
>
{style="tip"}

#### 复数字符串 {id="plurals"}

在界面中显示数量时，通常要根据数量选择符合语法的表达方式，例如英语中的“one book”和“many books”。使用复数字符串，便无须在代码中手动拼接各个字符串片段。

Compose Multiplatform 的复数字符串与 Android 数量字符串的概念和底层实现相同。有关最佳实践和注意事项，请参见 [Android 官方文档](https://developer.android.com/guide/topics/resources/string-resource#Plurals)。

* 支持的数量类别包括 `zero`、`one`、`two`、`few`、`many` 和 `other`。各种语言使用的类别不同。例如，英语会忽略 `zero` 类别，因为 0 与 1 以外的其他数量一样使用复数形式。建议咨询语言专家，确认目标语言实际需要区分哪些类别。
* 如果不影响用户体验，可以使用“图书数量：1”这样不随数量改变措辞的表达，避免使用复数字符串。

要定义复数字符串，请在 `composeResources/values` 目录下的任意 `.xml` 文件中添加 `<plurals>` 元素。`plurals` 集合是一种通过 name 属性而非 XML 文件名引用的简单资源。因此，可以将 `plurals` 与其他简单资源放在同一个 XML 文件的 `<resources>` 元素下。

```xml
<resources>
    <string name="app_name">My awesome app</string>
    <string name="title">Some title</string>
    <plurals name="new_message">
        <item quantity="one">%1$d new message</item>
        <item quantity="other">%1$d new messages</item>
    </plurals>
</resources>
```

要以 `String` 的形式获取复数字符串，请使用以下代码。

<tabs>
<tab title= "在可组合代码中">

```kotlin
@Composable
// `quantity` selects the grammatical form
fun pluralStringResource(resource: PluralStringResource, quantity: Int): String {...}

@Composable
// `formatArgs` sets the actual value that replaces the `%1$d` placeholder
fun pluralStringResource(resource: PluralStringResource, quantity: Int, vararg formatArgs: Any): String {...}
```

例如：

```kotlin
Text(pluralStringResource(Res.plurals.new_message, 1, 1))
```

</tab>
<tab title= "在非可组合代码中">

```kotlin
// `quantity` selects the grammatical form
suspend fun getPluralString(resource: PluralStringResource, quantity: Int): String

// `formatArgs` sets the actual value that replaces the `%1$d` placeholder
suspend fun getPluralString(resource: PluralStringResource, quantity: Int, vararg formatArgs: Any): String
```

例如：

```kotlin
coroutineScope.launch {
    val message = getPluralString(Res.plurals.new_message, 1, 1)
}
```

</tab>
</tabs>

> 在安装了 [Kotlin Multiplatform 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)的 IDE 中，可以通过类似 Emmet 的语法生成复数字符串资源。例如，使用 `plurals`、`p` 或 `:` 可以生成默认的空模板。
> 
> 编辑 `values-en/strings.xml` 时，IDE 会自动识别当前区域设置及所需的数量类别，提示英语只需配置 `one` 和 `other`。输入 `p.test` 或 `plurals.test ` 并按 **Tab** 键，即可将缩写展开为完整的 `plurals` 条目。
> ```xml
> <plurals name="test">
>     <item quantity="one"></item>
>     <item quantity="other"></item>
> </plurals>
> ```
>
{style="tip"}

#### 在可组合函数外按资源环境加载字符串 {id="environment-specific-strings-in-non-composable-code"}

在可组合函数外，也可以根据资源环境加载不同的字符串。`getString()`、`getStringArray()` 和 `getPluralString()` 都提供以 `ResourceEnvironment` 对象为第一个参数的重载。

可以使用以下任一函数创建资源环境。

* `getSystemResourceEnvironment()` 根据当前系统设置返回相应的资源环境。

  ```kotlin
  coroutineScope.launch {
      val appName = getString(getSystemResourceEnvironment(), Res.string.app_name)
  }
  ```

  `getString()`、`getStringArray()` 和 `getPluralString()` 默认使用此函数。

* `rememberResourceEnvironment()` 返回当前组合的资源环境，其中包含[应用中覆盖的设置](compose-resource-environment.md)。由于它是可组合函数，请在可组合代码中调用，再将结果传给其他代码，例如协程。

  ```kotlin
  val environment = rememberResourceEnvironment()

  LaunchedEffect(environment) {
      val appName = getString(environment, Res.string.app_name)
  }
  ```

### 字体 {id="fonts"}

将自定义字体保存在 `composeResources/font` 目录中。Compose Multiplatform 在所有平台上都支持 TTF、OTF、TTC 以及可变字体格式。

Web 和 iOS 支持 WOFF 和 WOFF2 格式。桌面应用是否支持这两种格式取决于实际运行应用的操作系统，与构建时指定的目标无关。在 macOS 上能正常使用的 WOFF 或 WOFF2 字体，在 Windows 或 Linux 上可能无法加载。如果不支持某种字体格式，Compose Multiplatform 会回退到默认字体，不会报错。

要将字体加载为 `Font`，请使用可组合函数 `Font()`。

```kotlin
@Composable
fun Font(
    resource: FontResource,
    weight: FontWeight = FontWeight.Normal,
    style: FontStyle = FontStyle.Normal,
    variationSettings: FontVariation.Settings = FontVariation.Settings(weight, style)
): Font
```

例如：

```kotlin
@Composable
private fun InterTypography(): Typography {
    val interFont = FontFamily(
        Font(Res.font.Inter_24pt_Regular, FontWeight.Normal),
        Font(Res.font.Inter_24pt_SemiBold, FontWeight.Bold),
    )

    return with(MaterialTheme.typography) {
        copy(
            titleLarge = titleLarge.copy(fontFamily = interFont, fontWeight = FontWeight.Bold),
            bodyLarge = bodyLarge.copy(fontFamily = interFont, fontWeight = FontWeight.Normal),
            // Apply the font family to other text styles in the same way
        )
    }
}
```

> `Font()` 是可组合函数，必须在组合中调用。你可以在 `@Composable` 函数中使用 `Font()` 创建 `FontFamily`、`TextStyle` 和 `Typography` 对象。
>
{style="note"}

在 Web 目标上，[自动字体回退机制](compose-web-resources.md#automatic-font-fallback)会按需下载相应的 Noto 字体，以支持表情符号和阿拉伯文字等字符。

如果你需要完全控制使用哪种字体，可以将特定的字体打包起来，然后通过[预加载 API](compose-web-resources.md#preload-resources-using-the-compose-multiplatform-preload-api)手动进行注册。

### 原始文件 {id="raw-files"}

要将任何原始文件作为字节数组加载，请使用 `Res.readBytes(path)` 函数：

```kotlin
suspend fun readBytes(path: String): ByteArray
```

你可以将原始文件放置在 `composeResources/files` 目录中，并在该目录内创建任意层次的文件结构。

例如，如果要访问原始文件，请使用以下代码：

<tabs>
<tab title= "在可组合代码中">

```kotlin
var bytes by remember {
    mutableStateOf(ByteArray(0))
}
LaunchedEffect(Unit) {
    bytes = Res.readBytes("files/myDir/someFile.bin")
}
Text(bytes.decodeToString())
```

</tab>
<tab title= "在非可组合代码中">

```kotlin
coroutineScope.launch {
    val bytes = Res.readBytes("files/myDir/someFile.bin")
}
```

</tab>
</tabs>

#### 将字节数组转换为图像 {id="convert-byte-arrays-into-images"}

对于位图（JPEG、PNG、BMP、WebP）和 XML 矢量图，可以分别使用 `decodeToImageBitmap()` 和 `decodeToImageVector()` 将字节数据解码为可供 `Image()` 使用的图片对象。

按照[原始文件](#raw-files)一节的说明读取文件，再将结果传给可组合函数。解码前请确保已加载字节数据，解码空字节数组会抛出异常。

```kotlin
var bytesBitmap by remember { mutableStateOf(ByteArray(0)) }
var bytesVector by remember { mutableStateOf(ByteArray(0)) }
LaunchedEffect(Unit) {
    bytesBitmap = Res.readBytes("files/example.png")
    bytesVector = Res.readBytes("files/example.xml")
}

if (bytesBitmap.isNotEmpty()) {
    Image(bytesBitmap.decodeToImageBitmap(), null)
}

if (bytesVector.isNotEmpty()) {
    Image(bytesVector.decodeToImageVector(LocalDensity.current), null)
}
```

在除了 Android 之外的所有平台上，你都可以将 SVG 文件转换为 `Painter` 对象：

```kotlin
var bytesSvg by remember { mutableStateOf(ByteArray(0)) }
LaunchedEffect(Unit) {
    bytesSvg = Res.readBytes("files/example.svg")
}
if (bytesSvg.isNotEmpty()) {
    Image(bytesSvg.decodeToSvgPainter(LocalDensity.current), null)
}
```

由于 Android 上没有 `decodeToSvgPainter()`，因此无法在 `commonMain` 中使用它。请在不参与 Android 编译的源码集中调用此函数，或使用 `expect`/`actual` 机制提供相应的实现。

### 自动生成的字符串 ID 与资源映射 {id="generated-maps-for-resources-and-string-ids"}

为了方便访问，Compose Multiplatform 还会根据资源文件名生成字符串 ID 到资源的映射。

```kotlin
val Res.allDrawableResources: Map<String, DrawableResource>
val Res.allStringResources: Map<String, StringResource>
val Res.allStringArrayResources: Map<String, StringArrayResource>
val Res.allPluralStringResources: Map<String, PluralStringResource>
val Res.allFontResources: Map<String, FontResource>
```

Compose Multiplatform 不会为原始文件生成映射。

以下示例将通过映射查找的资源传给可组合函数。

```kotlin
import project.shared.generated.resources.allDrawableResources
// ...

// The key is the filename without the extension, with hyphens replaced by underscores:
// for example, `compose-multiplatform.xml` can be accessed by the `compose_multiplatform` key.
//
// For strings, string arrays, and plurals, the key is the value of the `name` attribute.
Res.allDrawableResources["compose_multiplatform"]?.let { resource ->
    Image(painterResource(resource), null)
}
```

Compose Multiplatform 生成的映射是扩展属性，位于与 `Res` 类相同的包中。请显式导入这些映射。

这些映射与 `Res` 类的可见性相同。除非将 [`publicResClass`](#customizing-accessor-class-generation) 设为 `true`，否则它们仅在模块内部可见。

### 将 Compose Multiplatform 资源用作 Android 资产文件 {id="compose-multiplatform-resources-as-android-assets"}

所有多平台资源都会打包为 Android 资产文件（assets），因此 Android Studio 能为 Android 源码集中的 Compose Multiplatform 可组合函数生成预览。

> Android Studio 的预览功能仅适用于 Android 源码集中的可组合项。同时，使用这些预览功能还需要确保所使用的 Android Gradle 插件版本与你的 Compose Multiplatform 版本[兼容](compose-compatibility-and-versioning.md)。
>
{style="warning"}

这种打包方式还让 Android 上的 WebView 和媒体播放器组件可以通过简单的路径直接访问多平台资源，例如调用 `Res.getUri("files/index.html")`。

以下 Android 可组合函数会显示一个 HTML 资源页面，其中引用了图片资源。

```kotlin
// androidMain/kotlin/com/example/webview/ResourceWebView.kt
@Composable
@Preview
fun ResourceWebView() {
    MaterialTheme {
        val uri = Res.getUri("files/webview/index.html")

        // Adding a WebView inside AndroidView with layout as full screen.
        AndroidView(factory = {
            WebView(it).apply {
                layoutParams = ViewGroup.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT,
                    ViewGroup.LayoutParams.MATCH_PARENT
                )
            }
        }, update = {
            it.loadUrl(uri)
        })
    }
}
```
{initial-collapse-state="collapsed" collapsible="true"  collapsed-title="AndroidView(factory = { WebView(it).apply"}

可以使用以下简单的 HTML 文件测试该示例。

```html
<html>
<header>
    <title>
        Cat Resource
    </title>
</header>
<body>
    <img src="cat.jpg">
</body>
</html>
```
{initial-collapse-state="collapsed" collapsible="true"  collapsed-title="<title>Cat Resource</title>"}

在这个例子中，这两个资源文件都位于 `commonMain` 源码集中：

![composeResources 目录的文件结构](compose-resources-android-webview.png){width="230"}

## 与其他库及资源的交互 {id="interaction-with-other-libraries-and-resources"}

### 通过外部库来访问多平台资源 {id="accessing-multiplatform-resources-from-external-libraries"}

如果要使用项目中的其他库处理多平台资源，可以将资源文件的平台专属 URI 传给相应的 API。将资源在项目中的路径传给 `Res.getUri()` 函数即可获取此 URI。

```kotlin
val uri = Res.getUri("files/myDir/someFile.bin")
```

URI 的格式取决于所使用的平台：

| 平台 | URI 示例 |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Android  | `file:///android_asset/composeResources/<package of the Res class>/files/myDir/someFile.bin`                                                                                                                            |
| 桌面端 | 打包后的应用使用 `jar:file:/<path to the application JAR>!/composeResources/<package of the Res class>/files/myDir/someFile.bin`。 </br> 若资源未打包到 JAR 中（如测试时），则使用 `file:/<path to the resources directory>/composeResources/<package of the Res class>/files/myDir/someFile.bin`。 |
| iOS      | `file:///<path to the application bundle>/compose-resources/composeResources/<package of the Res class>/files/myDir/someFile.bin`                                                                                       |
| Web | `<page origin><page path>./composeResources/<package of the Res class>/files/myDir/someFile.bin`，或[自定义路径映射](compose-multiplatform-resources-setup.md#custom-web-resource-paths)生成的 URL |

在 Web 上，`Res.getUri()` 会直接拼接当前页面的路径。如果页面网址以文件名结尾，例如 `https://example.com/index.html`，默认路径映射会生成无效的资源地址 `https://example.com/index.html./composeResources/...`。此时请使用以 `/` 或 `http` 开头的[自定义路径映射](compose-multiplatform-resources-setup.md#custom-web-resource-paths)。

在桌面端，`jar:` URI 可以指向应用 JAR 包内的文件。这类文件无法用 `java.io.File` 等方式当作普通文件打开，但可以通过 URL 读取，例如 `java.net.URI(uri).toURL().openStream()`。如果某个库要求提供文件路径，请先用 `Res.readBytes()` 读取资源，再将数据写入文件。

在 Android 和桌面端，如果资源不存在，`Res.getUri()` 会抛出 `MissingResourceException`。在 iOS 和 Web 上，此方法不会检查资源是否存在，即使资源缺失也会返回 URI。要在这两个平台上检查资源是否存在，可以用相同路径调用 `Res.readBytes()`。如果资源缺失，它会抛出 `MissingResourceException`。

对于 Android 专属场景，多平台资源还会被[打包为 Android 资产文件](#compose-multiplatform-resources-as-android-assets)。

### 远程文件 {id="remote-files"}

在资源库中，只有随应用提供的文件才算作资源。

可以使用以下专用库，通过 URL 加载远程文件。

* [Compose ImageLoader](https://github.com/qdsfdhvh/compose-imageloader)
* [Kamel](https://github.com/Kamel-Media/Kamel)
* [Ktor 客户端](https://ktor.io/)

如果自行下载或读取图片的字节数据，可以使用资源库中的[解码函数](#convert-byte-arrays-into-images)将数据转换为图片。有关桌面应用从网络加载图片的示例，请参见 [Compose Multiplatform 桌面版图片教程](compose-desktop-images.md#loading-images-from-the-file-system-or-the-network)。

### 使用 Java 资源 {id="using-java-resources"}

Compose Multiplatform 支持使用 Java 资源，但 Java 资源无法使用自动生成的访问器、多模块支持和本地化等扩展功能。要充分利用这些功能，建议迁移到 Compose Multiplatform 资源库。

以下实现仅使用 JVM API，应放在桌面端源码集中。

```kotlin
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.graphics.painter.BitmapPainter
import androidx.compose.ui.graphics.painter.Painter
import androidx.compose.ui.graphics.vector.rememberVectorPainter
import androidx.compose.ui.platform.LocalDensity
import org.jetbrains.compose.resources.decodeToImageBitmap
import org.jetbrains.compose.resources.decodeToImageVector
import org.jetbrains.compose.resources.decodeToSvgPainter

@Composable
internal fun painterResource(
    resourcePath: String
): Painter = when (resourcePath.substringAfterLast(".")) {
    "svg" -> rememberSvgResource(resourcePath)
    "xml" -> rememberVectorXmlResource(resourcePath)
    else -> rememberBitmapResource(resourcePath)
}

@Composable
internal fun rememberBitmapResource(path: String): Painter {
    return remember(path) { BitmapPainter(readResourceBytes(path).decodeToImageBitmap()) }
}

@Composable
internal fun rememberVectorXmlResource(path: String): Painter {
    val density = LocalDensity.current
    val imageVector = remember(density, path) { readResourceBytes(path).decodeToImageVector(density) }
    return rememberVectorPainter(imageVector)
}

@Composable
internal fun rememberSvgResource(path: String): Painter {
    val density = LocalDensity.current
    return remember(density, path) { readResourceBytes(path).decodeToSvgPainter(density) }
}

private object ResourceLoader
private fun readResourceBytes(resourcePath: String): ByteArray =
    ResourceLoader.javaClass.classLoader.getResourceAsStream(resourcePath)
        ?.use { it.readAllBytes() }
        ?: error("Resource not found: $resourcePath")
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="internal fun painterResource(resourcePath: String): Painter"}

> `painterResource(String)` 函数与 `org.jetbrains.compose.resources.painterResource()` 函数的名称相同。请检查你文件中的导入语句，以确保确实调用了正确的函数。
>
{style="note"}

## 下一步 {id="what-s-next"}

* 查看官方[演示项目](https://github.com/JetBrains/compose-multiplatform/tree/master/components/resources/demo)，了解如何在面向 iOS、Android 和桌面的 Compose Multiplatform 项目中处理资源。
* 了解如何管理应用的[资源环境](compose-resource-environment.md)，例如应用内的主题和语言。
