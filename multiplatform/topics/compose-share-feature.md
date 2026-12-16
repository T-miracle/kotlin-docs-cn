[//]: # (title: 在 Compose Multiplatform 中分享内容)

在 Compose Multiplatform 应用中，可以将文本、网址、文件和其他内容分享给系统或其他应用。

各平台支持的分享功能有所不同。

* Android 和 iOS 提供原生系统分享对话框。
* 桌面应用通常没有统一的系统分享对话框。常见的替代方式包括使用剪贴板、通过默认应用打开文件或网址，以及调用平台专属 API。
* Web 应用可以使用 [Web Share API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Share_API)，具体取决于浏览器的支持情况。

要在 Compose Multiplatform 应用中分享内容，可以使用[社区库](#community-libraries)或直接调用[平台专属 API](#platform-specific-sharing-apis)。要在任意平台上通过默认关联应用打开链接，请使用[通用的 `UriHandler` API](#related-features)。

## 社区库 {id=community-libraries}

社区库封装了原生分享 API，提供可以从 `commonMain` 源码集调用的通用 API。

[KMP Sharing](https://klibs.io/project/software-mansion/kmp-sharing) 为 Android 和 iOS 的系统分享对话框提供了通用 API。它支持分享文本或网址，还可以附加文件 URI。

```kotlin
val share = rememberShare()
val sharingOptions = SharingOptions(androidDialogTitle = "Share with")

Button(onClick = { share("https://kotlinlang.org", sharingOptions) }) {
    Text("Share link")
}

Button(onClick = { share("Kotlin programming language", sharingOptions) }) {
    Text("Share text")
}
```

[FileKit](https://klibs.io/project/vinceglb/FileKit) 通过原生对话框提供跨平台文件选择、保存和其他文件操作功能。可以将这两个库配合使用，例如先用 FileKit 选择文件，再用 KMP Sharing 分享文件。

```kotlin
val share = rememberShare()
val sharingOptions = SharingOptions(androidDialogTitle = "Share with")

val photosPicker = rememberFilePickerLauncher(
    type = FileKitType.Image,
    mode = FileKitMode.Multiple(),
    onError = {},
    onResult = { photos ->
        photos?.takeIf { it.isNotEmpty() }?.let { selectedPhotos ->
            share(selectedPhotos.map(PlatformFile::sharingUri), sharingOptions)
        }
    },
)

Button(onClick = photosPicker::launch) {
    Text("Pick and share photos")
}
```

KMP Sharing 要求用 URI 表示文件。如果从 FileKit 获取的是本地路径，请在分享前将 `PlatformFile` 的路径转换为 URI。请在 `commonMain` 中将以下辅助函数定义为顶层函数。

```kotlin
private fun PlatformFile.sharingUri(): String = path.let { filePath ->
    when {
        filePath.startsWith("content://") || filePath.startsWith("file://") -> filePath
        else -> "file://$filePath"
    }
}
```

可以在 [klibs.io](https://klibs.io/) 上浏览其他库。对于这些库未覆盖的场景，可以通过[平台专属 API](#platform-specific-sharing-apis) 实现分享功能。

## 平台专属分享 API {id=platform-specific-sharing-apis}

可以直接使用各平台的原生 API 实现分享功能，以便控制内容类型、分享选项或分享流程。

### Android {id=android}

在 `androidMain` 源码集中，使用 `ACTION_SEND` Intent 分享文本、网址或文件。对于文本或网址，请通过 `Intent.EXTRA_TEXT` 传递内容。

```kotlin
val intent = Intent(Intent.ACTION_SEND).apply {
    type = "text/plain"
    putExtra(Intent.EXTRA_TEXT, "https://kotlinlang.org")
}

context.startActivity(Intent.createChooser(intent, "Share with"))
```

要分享文件，请使用 `content://` URI 并授予临时读取权限。

```kotlin
val intent = Intent(Intent.ACTION_SEND).apply {
    type = "image/jpeg"
    putExtra(Intent.EXTRA_STREAM, contentUri)
    addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
}

context.startActivity(Intent.createChooser(intent, "Share with"))
```

对于应用私有文件，请通过 `FileProvider`、`MediaStore` 或其他内容提供程序让外部应用能够访问该文件。要分享多个文件，请配合使用 `ACTION_SEND_MULTIPLE` 和 `Intent.EXTRA_STREAM`，并传入 `ArrayList<Uri>`。

```kotlin
val intent = Intent(Intent.ACTION_SEND_MULTIPLE).apply {
    type = "image/jpeg"
    putParcelableArrayListExtra(Intent.EXTRA_STREAM, ArrayList(contentUris))
    addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
}

context.startActivity(Intent.createChooser(intent, "Share with"))
```

详情请参见 Android 开发者文档中的[在应用间分享数据](https://developer.android.com/develop/ui/compose/sharing)。

### iOS {id=ios}

对于[基于 UIKit 的界面](compose-uikit-integration.md)，请在原生 `iosApp` 项目中呈现 `UIActivityViewController`。

```swift
let items: [Any] = [URL(string: "https://kotlinlang.org")!]

let controller = UIActivityViewController(
    activityItems: items,
    applicationActivities: nil
)

viewController.present(controller, animated: true)
```

在原生应用的 [SwiftUI](compose-swiftui-integration.md) 代码中，对于 `Transferable` 协议支持的值，可以使用 `ShareLink`。

对于自定义文件或大型文件，可以实现 `Transferable` 表示形式，或通过平台桥接使用 `UIActivityViewController`。

详情请参见 Apple 开发者文档中的[协作与分享数据副本](https://developer.apple.com/documentation/uikit/collaborating-and-sharing-copies-of-your-data)。

### 桌面端 {id=desktop}

桌面应用没有统一的分享对话框。常用方法如下。

* 将内容复制到剪贴板。
* 使用默认应用打开文件。
* 使用平台专属 API，例如 macOS 上的 `NSSharingServicePicker` 类，可以列出可用的分享服务。

例如，如果某个文件类型有关联应用，可以通过 `java.awt.Desktop` 在该应用中打开文件。

```kotlin
val file = java.io.File("/path/to/document.pdf")

if (java.awt.Desktop.isDesktopSupported()) {
    val desktop = java.awt.Desktop.getDesktop()
    if (desktop.isSupported(java.awt.Desktop.Action.OPEN)) {
        desktop.open(file)
    }
}
```

### Web {id=web}

如果浏览器和操作系统支持，Web 应用可以通过 [JavaScript 互操作](https://kotlinlang.org/docs/wasm-js-interop.html)使用 Web Share API。通常需要使用 HTTPS，并由用户手势（例如点击按钮）触发。

调用 API 之前，请检查当前环境是否支持，并提供备用方案，例如将内容复制到剪贴板。

```javascript
if (navigator.share) {
    await navigator.share({
        title: "Kotlin",
        text: "Kotlin programming language",
        url: "https://kotlinlang.org"
    })
} else {
    await navigator.clipboard.writeText("https://kotlinlang.org")
}
```

对于文件，请使用 `navigator.canShare()` 检查是否支持分享。

```javascript
if (navigator.canShare && navigator.canShare({ files })) {
    await navigator.share({
        files,
        title: "Photos"
    })
}
```

能否分享文件取决于浏览器、平台、文件类型和文件大小。如果无法分享文件，常见的备用方案是提供文件下载或复制指向该内容的链接。

## 相关功能 {id=related-features}

* **打开链接和深层链接**。Compose Multiplatform 提供通用 API `UriHandler`，用于请求平台打开 URI，包括 `https://` 链接、自定义应用 URI 方案、`mailto:`、`geo:` 等。通过 `LocalUriHandler.current` 获取处理程序，然后在事件处理程序中调用 `openUri()`。

  ```kotlin
  val uriHandler = LocalUriHandler.current

  Button(onClick = { uriHandler.openUri("mailto:user@example.com?subject=Hello") }) {
      Text("Send email")
  }
  ```
  
* **拖放**。Compose Multiplatform 提供了通用 API，允许用户通过将内容拖动到目标位置来分享内容。请参见[拖放](compose-drag-drop.md)。
* **剪贴板**。Compose Multiplatform 支持 Jetpack Compose 的 [Clipboard](https://developer.android.com/reference/kotlin/androidx/compose/ui/platform/Clipboard) 接口。不过，目前通用代码中的剪贴板操作仍有局限。可在 [CMP-7624](https://youtrack.jetbrains.com/issue/CMP-7624) 中跟踪进度。
