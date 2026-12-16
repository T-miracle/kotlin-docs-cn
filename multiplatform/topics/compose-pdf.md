[//]: # (title: 在 Compose Multiplatform 应用中显示 PDF 文件)

可以使用第三方库在 Compose Multiplatform 应用中显示、编辑或生成 PDF。平台支持情况和版本要求可能发生变化，请查看各库的文档，了解支持的平台和所需的 Kotlin 及 Compose Multiplatform 版本。

请根据用户在应用中需要对 PDF 执行的操作选择合适的方案。

* 要显示已有的 PDF，请使用 [PDF 查看器](#add-a-pdf-viewer)。
* 要创建和编辑 PDF，请使用[文档引擎](#display-a-pdf-with-a-document-engine)。
* 要根据应用数据生成 PDF，请使用 [PDF 生成器](#generate-and-display-a-pdf)。

如果用户可以在 Compose 界面之外打开 PDF，请[使用平台查看器](#use-a-platform-viewer)。

## 显示已有的 PDF {id=display-an-existing-pdf}

要显示已有的 PDF，可以使用现成的查看器或带有查看器组件的文档引擎。

### 添加 PDF 查看器 {id=add-a-pdf-viewer}

[Nucleus PDF 阅读器](https://nucleusframework.dev/en/docs/pdf/)在 Android、iOS、桌面和 Web 平台上使用 PDFium。它通过原生二进制文件集成 PDFium，在 Web 平台上则通过运行在 Web Worker 中的 WebAssembly 模块进行集成。

要显示已加载到内存中的 PDF，请将其字节数据传给阅读器状态，并将 `PdfReader()` 添加到布局中。

```kotlin
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.ui.Modifier
import dev.nucleusframework.pdfium.PdfReader
import dev.nucleusframework.pdfium.rememberPdfReaderState

@Composable
fun PdfScreen(bytes: ByteArray) {
    val reader = rememberPdfReaderState()

    LaunchedEffect(bytes) {
        reader.open(bytes)
    }

    PdfReader(
        state = reader,
        modifier = Modifier.fillMaxSize(),
    )
}
```

![Compose Multiplatform 应用中的 PDF 文件](compose-pdf.png){width=300 style="block"}

详情请参见 [Nucleus PDF 阅读器文档](https://nucleusframework.dev/en/docs/pdf/)。

### 使用文档引擎显示 PDF {id=display-a-pdf-with-a-document-engine}

[KitePDF](https://github.com/yuroyami/KitePDF) 提供文档引擎和 Compose 查看器，用于阅读、创建和编辑 PDF。它支持 Android、iOS、Web 和桌面目标。

使用 `PdfDocument.open(bytes)` 打开 PDF，然后将文档传给查看器。

```kotlin
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import androidx.compose.ui.Modifier
import io.github.yuroyami.kitepdf.PdfDocument
import io.github.yuroyami.kitepdf.compose.PdfView
import io.github.yuroyami.kitepdf.compose.rememberPdfViewState

@Composable
fun PdfScreen(bytes: ByteArray) {
    val document = remember(bytes) {
        PdfDocument.open(bytes)
    }

    PdfView(
        state = rememberPdfViewState(document),
        modifier = Modifier.fillMaxSize(),
    )
}
```

支持的文档输入方式取决于库版本和目标平台。详情请参见 [KitePDF 文档](https://yuroyami.github.io/KitePDF/)。

## 生成并显示 PDF {id=generate-and-display-a-pdf}

[PdfKmp](https://github.com/ConaMobileDev/PdfKmp) 可以根据应用中的食谱、发票或收据等数据创建 PDF。它支持 Android、iOS 和桌面平台，还通过 Kotlin/Wasm 支持 Web。

可选的 `pdfkmp-viewer` 模块可在 Android、iOS 和桌面平台上嵌入 Compose 查看器。此查看器模块目前不支持 Web。对于 Web 应用，请参阅在浏览器中[查看和保存](https://conamobiledev.github.io/PdfKmp/guides/web/#viewing-saving) PDF 的指南。

以下示例根据应用数据生成 PDF，并使用 Compose 查看器显示它。

```kotlin
import androidx.compose.runtime.Composable
import androidx.compose.runtime.remember
import com.conamobile.pdfkmp.pdf
import com.conamobile.pdfkmp.viewer.KmpPdfViewer

@Composable
fun RecipePdfScreen(
    recipeTitle: String,
    ingredients: String,
    instructions: String,
    onBack: () -> Unit,
) {
    val document = remember(recipeTitle, ingredients, instructions) {
        pdf {
            page {
                text(recipeTitle)
                text(ingredients)
                text(instructions)
            }
        }
    }

    KmpPdfViewer(
        document = document,
        title = recipeTitle,
        fileName = "recipe.pdf",
        onBack = onBack,
    )
}
```

详情请参见 [PdfKmp 查看器文档](https://conamobiledev.github.io/PdfKmp/guides/viewer/)。

## 使用平台查看器 {id=use-a-platform-viewer}

如果无须在应用中嵌入 Compose 查看器，可以使用平台 API 展示、打开或分享 PDF 文档。

例如，桌面应用可以使用 `java.awt.Desktop.open()` 打开已保存的 PDF。在移动端，可以使用 iOS 的 PDFKit 或 Android 的文件分享 Intent 等平台 API 展示或分享文档。Web 应用可以让用户通过浏览器打开或下载 PDF。

各平台的示例请参见 [PdfKmp 保存与分享指南](https://conamobiledev.github.io/PdfKmp/getting-started/#save-share-per-platform)。这些示例将文档交给平台 API 处理，不需要 PdfKmp 的 Compose 查看器。

## 下一步 {id=what-s-next}

* 了解如何[添加对多平台库的依赖](multiplatform-add-dependencies.md)。
* 了解如何[使用多平台资源](compose-multiplatform-resources.md)。
