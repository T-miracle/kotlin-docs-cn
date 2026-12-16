[//]: # (title: 与 SwiftUI 集成)

<show-structure depth="3"/>

Compose Multiplatform 可以与 [SwiftUI](https://developer.apple.com/swiftui/) 框架互操作。本页通过示例介绍如何在 SwiftUI 应用中嵌入 Compose Multiplatform，以及如何在 Compose Multiplatform 界面中嵌入原生 SwiftUI 组件。

> 有关 UIKit 互操作，请参阅[](compose-uikit-integration.md)。
>
{style="tip"}

## 在 SwiftUI 应用中使用 Compose Multiplatform {id="use-compose-multiplatform-inside-a-swiftui-application"}

要在 SwiftUI 应用中使用 Compose Multiplatform，请创建 Kotlin 函数 `MainViewController()`，在其中编写 Compose Multiplatform 代码并返回 UIKit 的 [`UIViewController`](https://developer.apple.com/documentation/uikit/uiviewcontroller/)：

```kotlin
fun MainViewController(): UIViewController =
    ComposeUIViewController {
        Box(Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
            Text("This is Compose code", fontSize = 20.sp)
        }
    }
```

[`ComposeUIViewController()`](https://github.com/JetBrains/compose-multiplatform-core/blob/5b487914cc20df24187f9ddf54534dfec30f6752/compose/ui/ui/src/uikitMain/kotlin/androidx/compose/ui/window/ComposeWindow.uikit.kt) 是 Compose Multiplatform 库中的一个函数，它接受一个可组合函数作为 `content` 参数。通过这种方式传入的函数可以调用其他可组合函数，例如 `Text()`。

> 使用 Compose Multiplatform 渲染时，必须显式启用高刷新率。请在应用的 `Info.plist` 文件中添加 `CADisableMinimumFrameDurationOnPhone` 键，否则应用会在运行时崩溃。
>
{style="note"}

接下来，创建一个结构体，将 `UIViewController` 实例封装为 SwiftUI 视图，以便在 SwiftUI 中展示 Compose Multiplatform 内容。

```swift
struct ComposeViewController: UIViewControllerRepresentable {
    func makeUIViewController(context: Context) -> UIViewController {
        return Main_iosKt.MainViewController()
    }

    func updateUIViewController(_ uiViewController: UIViewController, context: Context) {
    }
}
```

现在可以在其他 SwiftUI 代码中使用 `ComposeViewController` 结构体了。

`Main_iosKt.MainViewController` 是一个自动生成的名称。你可以在[与 Swift/Objective-C 的互操作性](https://kotlinlang.org/docs/native-objc-interop.html#top-level-functions-and-properties)页面上了解更多关于如何从 Swift 访问 Kotlin 代码的信息。

应用的显示效果如下。

![ComposeView](compose-view.png){width=300}

例如，可以参考我们的[示例项目](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/interop/ios-compose-in-swiftui)。

### 让 Compose 视图适应内容大小 {id="size-compose-views-to-fit-their-content"}
<primary-label ref="Experimental"/>

嵌入 SwiftUI 的 Compose 视图可以根据 SwiftUI 建议的尺寸测量内容，并报告所需的尺寸。如果尺寸发生变化，承载它的 `UIView` 会使原有的固有内容尺寸失效，让 SwiftUI 重新布局并应用新尺寸。

在使用 `UIViewRepresentable` 的示例中，先在 `main.ios.kt` 文件中定义 Kotlin 函数 `MainComposeView()`。

```kotlin
fun MainComposeView(): UIView = ComposeUIView {
    Text(
        "This Compose view wraps text to fit the available width",
        modifier = Modifier.fillMaxWidth().padding(16.dp)
    )
}
```

#### 在 iOS 16 及更高版本中 {id="on-ios-16-and-later"}

在 Swift 代码中，将 SwiftUI 建议的尺寸传给 Compose 视图的 `sizeThatFits()` 方法。如果 SwiftUI 未指定某个维度的尺寸，请在该维度使用 `UIView.noIntrinsicMetric`。

选择能在所需维度上根据内容自动调整尺寸的 Compose 组件，例如本节的 `Text`。如果沿用[在 SwiftUI 应用中使用 Compose Multiplatform](#use-compose-multiplatform-inside-a-swiftui-application) 一节的示例，请用该组件替换 `Box(Modifier.fillMaxSize())`。

这个 `UIViewRepresentable` 的示例使用了固定的宽度以及根据内容自动调整的高度。如果需要使用固定的高度，可以使用 `.frame(height: 100)`，同时取消调用 `Modifier.fillMaxWidth()`。

```swift
struct ComposeView: UIViewRepresentable {
    let makeComposeUIView: () -> UIView

    func makeUIView(context: Context) -> UIView {
        makeComposeUIView()
    }

    func updateUIView(_ uiView: UIView, context: Context) {}

    @available(iOS 16.0, *)
    func sizeThatFits(
        _ proposal: ProposedViewSize,
        uiView: UIView,
        context: Context
    ) -> CGSize? {
        uiView.sizeThatFits(
            CGSize(
                // noIntrinsicMetric marks a dimension as unspecified by SwiftUI
                width: proposal.width ?? UIView.noIntrinsicMetric,
                height: proposal.height ?? UIView.noIntrinsicMetric
            )
        )
    }
}

struct ContentView: View {
    var body: some View {
        // Uses the bridge name generated for your Kotlin file
        // for example, main.ios.kt -> Main_iosKt
        ComposeView(makeComposeUIView: { Main_iosKt.MainComposeView() })
            .frame(width: 240)
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="func sizeThatFits(_ proposal: ProposedViewSize, uiView: UIView, context: Context)"}

##### 调整视图控制器所承载内容的大小 {id="size-content-hosted-in-a-view-controller"}

[在 SwiftUI 应用中使用 Compose Multiplatform](#use-compose-multiplatform-inside-a-swiftui-application) 一节的示例中，Kotlin 函数 `MainViewController()` 返回 `UIViewController`。要在 iOS 16 及更高版本上调整该控制器所承载内容的大小，需要与直接返回 `UIView` 时稍作区别。先修改 `main.ios.kt` 中的 `MainViewController()`，使高度由内容决定。

```kotlin
fun MainViewController(): UIViewController = ComposeUIViewController {
    Text(
        "This Compose view wraps text to fit the available width",
        modifier = Modifier.fillMaxWidth().padding(16.dp)
    )
}
```

在 Swift 代码中，修改示例中基于 `UIViewControllerRepresentable` 的 `ComposeViewController` 包装结构体，它负责将控制器嵌入 SwiftUI。为该结构体添加 `sizeThatFits(_:uiViewController:context:)` 方法，将 SwiftUI 建议的尺寸转发给控制器的 Compose 视图。

```swift
struct ComposeViewController: UIViewControllerRepresentable {
    func makeUIViewController(context: Context) -> UIViewController {
        // Uses the bridge name generated for your Kotlin file
        // for example, main.ios.kt -> Main_iosKt
        Main_iosKt.MainViewController()
    }

    func updateUIViewController(_ uiViewController: UIViewController, context: Context) {}

    @available(iOS 16.0, *)
    func sizeThatFits(
        _ proposal: ProposedViewSize,
        uiViewController: UIViewController,
        context: Context
    ) -> CGSize? {
        uiViewController.view.sizeThatFits(
            CGSize(
                // noIntrinsicMetric marks a dimension as unspecified by SwiftUI
                width: proposal.width ?? UIView.noIntrinsicMetric,
                height: proposal.height ?? UIView.noIntrinsicMetric
            )
        )
    }
}

struct ContentView: View {
    var body: some View {
        ComposeViewController()
            .frame(width: 240)
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="func sizeThatFits(_ proposal: ProposedViewSize, uiViewController: UIViewController,"}

文本在固定宽度内排版，SwiftUI 根据视图报告的高度为内容分配空间。

#### iOS 16 之前的版本 {collapsible="true" id="before-ios-16"}

如果 SwiftUI 应用需要支持 iOS 16 之前的版本，请在 `main.ios.kt` 中为 `MainComposeView()` 指定固有内容尺寸。

```kotlin
fun MainComposeView(): UIView = ComposeUIView(
    configure = {
        preferredSizeReportingStrategy = PreferredSizeReportingStrategy.IntrinsicContentSize
    }
) {
    Text(
        "This Compose view wraps text to fit the available width",
        modifier = Modifier.fillMaxWidth().padding(16.dp)
    )
}
```

此示例采用固定宽度，高度由 Compose 内容决定。在 Swift 代码的 `updateUIView()` 方法中，将固定宽度传给 `sizeThatFits()`，并在 SwiftUI 的 frame 中使用相同的宽度。SwiftUI 会通过 `intrinsicContentSize` 获取最终尺寸。

```swift
struct IntrinsicComposeView: UIViewRepresentable {
    let makeComposeUIView: () -> UIView
    let width: CGFloat

    func makeUIView(context: Context) -> UIView {
        makeComposeUIView()
    }

    func updateUIView(_ uiView: UIView, context: Context) {
        _ = uiView.sizeThatFits(
            // noIntrinsicMetric marks a dimension as unspecified by SwiftUI
            CGSize(width: width, height: UIView.noIntrinsicMetric)
        )
    }
}

struct ContentView: View {
    private let width: CGFloat = 240

    var body: some View {
        // Uses the bridge name generated for your Kotlin file
        // for example, main.ios.kt -> Main_iosKt
        IntrinsicComposeView(
            makeComposeUIView: { Main_iosKt.MainComposeView() },
            width: width
        )
        .frame(width: width)
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="uiView.sizeThatFits(CGSize(width: width, height: UIView.noIntrinsicMetric)"}

要固定高度，请将建议尺寸和 SwiftUI 的 frame 中的宽度与高度互换。

## 在 Compose Multiplatform 中使用 SwiftUI {id="use-swiftui-inside-compose-multiplatform"}

要在 Compose Multiplatform 中使用 SwiftUI，需要用 [`UIViewController`](https://developer.apple.com/documentation/uikit/uiviewcontroller/) 封装 Swift 代码，作为中间层。目前无法直接用 Kotlin 编写 SwiftUI 结构体。你需要先用 Swift 编写，再将其传给 Kotlin 函数。

首先，在你的入口函数中添加一个参数，以便创建一个 `ComposeUIViewController` 组件：

```kotlin
@OptIn(ExperimentalForeignApi::class)
fun ComposeEntryPointWithUIViewController(
    createUIViewController: () -> UIViewController
): UIViewController =
    ComposeUIViewController {
        Column(
            Modifier
                .fillMaxSize()
                .windowInsetsPadding(WindowInsets.systemBars),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text("How to use SwiftUI inside Compose Multiplatform")
            UIKitViewController(
                factory = createUIViewController,
                modifier = Modifier.size(300.dp).border(2.dp, Color.Blue),
            )
        }
    }
```

在 Swift 代码中，将 `createUIViewController` 方法传给入口函数。可以用 `UIHostingController` 实例封装 SwiftUI 视图。

```swift
Main_iosKt.ComposeEntryPointWithUIViewController(createUIViewController: { () -> UIViewController in
    let swiftUIView = VStack {
        Text("SwiftUI in Compose Multiplatform")
    }
    return UIHostingController(rootView: swiftUIView)
})
```

应用的显示效果如下。

![UIView](uiview.png){width=300}

你可以在[示例项目](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/interop/ios-swiftui-in-compose)中查看这个示例的代码实现。

### 地图视图 {id="map-view"}

在 Compose Multiplatform 中，你可以使用 SwiftUI 的 [`Map`](https://developer.apple.com/documentation/mapkit/map) 组件来实现地图视图。这样一来，你的应用就能显示出完全交互式的 SwiftUI 地图了。

沿用前面的 [Kotlin 入口函数](#use-swiftui-inside-compose-multiplatform)。在 Swift 中，用 `UIHostingController` 封装 `Map` 视图，并将其作为 `UIViewController` 传入。

```swift
import SwiftUI
import MapKit

Main_iosKt.ComposeEntryPointWithUIViewController(createUIViewController: {
    let region = Binding.constant(
        MKCoordinateRegion(
            center: CLLocationCoordinate2D(latitude: 37.7749, longitude: -122.4194),
            span: MKCoordinateSpan(latitudeDelta: 0.05, longitudeDelta: 0.05)
        )
    )

    let mapView = Map(coordinateRegion: region)
    return UIHostingController(rootView: mapView)
})
```

下面的进阶示例为 SwiftUI 地图添加自定义标注，并展示如何用 Swift 更新视图状态。

```swift
import SwiftUI
import MapKit

struct AnnotatedMapView: View {
    // Manages map region state
    @State private var region = MKCoordinateRegion(
        center: CLLocationCoordinate2D(latitude: 51.5074, longitude: -0.1278),
        span: MKCoordinateSpan(latitudeDelta: 0.1, longitudeDelta: 0.1)
    )
    // Displays a map with a custom annotation
    var body: some View {
        Map(coordinateRegion: $region, annotationItems: [Landmark.example]) { landmark in
            MapMarker(coordinate: landmark.coordinate, tint: .blue)
        }
    }
}

struct Landmark: Identifiable {
    let id = UUID()
    let name: String
    let coordinate: CLLocationCoordinate2D

    static let example = Landmark(
        name: "Big Ben",
        coordinate: CLLocationCoordinate2D(latitude: 51.5007, longitude: -0.1246)
    )
}
```

接下来，用 `UIHostingController` 封装带标注的地图视图，再将其传给 Compose Multiplatform 代码。

```swift
Main_iosKt.ComposeEntryPointWithUIViewController(createUIViewController: {
    return UIHostingController(rootView: AnnotatedMapView())
})
```

`AnnotatedMapView` 执行以下功能：

* 定义了一个 SwiftUI 的 `Map` 视图，并将其嵌入到一个名为 `AnnotatedMapView` 的自定义视图中。
* 通过使用 `@State` 和 `MKCoordinateRegion` 来管理地图定位的内部状态，从而使 Compose Multiplatform 能够显示出一个具有交互功能且能够感知状态变化的地图。
* 使用实现了 `Identifiable` 协议的静态 `Landmark` 模型，在地图上显示 `MapMarker`。SwiftUI 要求标注数据符合该协议。
* 使用 `annotationItems` 在地图上以声明式的方式添加自定义标记。
* 将 SwiftUI 视图封装在 `UIHostingController` 中，然后再将其作为 `UIViewController` 类型传递给 Compose Multiplatform。

### 相机视图 {id="camera-view"}

在 Compose Multiplatform 中，你可以使用 SwiftUI 以及 UIKit 中的 [`UIImagePickerController`](https://developer.apple.com/documentation/uikit/uiimagepickercontroller)，并将其封装在一个与 SwiftUI 兼容的组件中，从而实现相机视图的功能。这样一来，你的应用就能够启动系统的摄像头并拍摄照片了。

沿用前面的 [Kotlin 入口函数](#use-swiftui-inside-compose-multiplatform)。在 Swift 中，使用 `UIImagePickerController` 定义基本的 `CameraView`，再通过 `UIHostingController` 嵌入应用。

```swift
Main_iosKt.ComposeEntryPointWithUIViewController(createUIViewController: {
    return UIHostingController(rootView: CameraView { image in
        // Handle captured image here
    })
})
```

为了使这一功能正常工作，需按如下方式定义 `CameraView`：

```swift
import SwiftUI
import UIKit

struct CameraView: UIViewControllerRepresentable {
    let imageHandler: (UIImage) -> Void
    @Environment(\.presentationMode) private var presentationMode

    init(imageHandler: @escaping (UIImage) -> Void) {
        self.imageHandler = imageHandler
    }

    func makeCoordinator() -> Coordinator {
        Coordinator(self)
    }

    func makeUIViewController(context: Context) -> UIImagePickerController {
        let picker = UIImagePickerController()
        picker.sourceType = .camera
        picker.delegate = context.coordinator
        return picker
    }

    func updateUIViewController(_ uiViewController: UIImagePickerController, context: Context) {}

    class Coordinator: NSObject, UINavigationControllerDelegate, UIImagePickerControllerDelegate {
        let parent: CameraView

        init(_ parent: CameraView) {
            self.parent = parent
        }

        func imagePickerController(_ picker: UIImagePickerController,
                                   didFinishPickingMediaWithInfo info: [UIImagePickerController.InfoKey : Any]) {
            if let image = info[.originalImage] as? UIImage {
                parent.imageHandler(image)
            }
            parent.presentationMode.wrappedValue.dismiss()
        }

        func imagePickerControllerDidCancel(_ picker: UIImagePickerController) {
            parent.presentationMode.wrappedValue.dismiss()
        }
    }
}
```

下面的进阶示例在同一个 SwiftUI 视图中显示相机画面和所拍照片的缩略图。

```swift
import SwiftUI
import UIKit

struct CameraPreview: View {
    // Controls the camera sheet visibility
    @State private var showCamera = false
    // Stores the captured image
    @State private var capturedImage: UIImage?

    var body: some View {
        VStack {
            if let image = capturedImage {
                // Displays the captured image
                Image(uiImage: image)
                    .resizable()
                    .scaledToFit()
                    .frame(height: 200)
            } else {
                // Shows placeholder text when no image is captured
                Text("No image captured")
            }

            // Adds a button to open the camera
            Button("Open Camera") {
                showCamera = true
            }
            // Presents CameraView as a modal sheet
            .sheet(isPresented: $showCamera) {
                CameraView { image in
                    capturedImage = image
                }
            }
        }
    }
}
```

`CameraPreview` 视图负责执行以下任务：

* 当用户点击某个按钮时，会在一个模态窗口 `.sheet` 中显示一个 `CameraView`。
* 使用 `@State` 属性包装器来存储并显示捕获到的图像。
* 嵌入 SwiftUI 的原生 `Image` 视图来预览照片。
* 仍然使用之前基于 `UIViewControllerRepresentable` 实现的 `CameraView`，但将其更深入地整合到了 SwiftUI 的状态系统中。

> 若要在真实设备上进行测试，你需要将 `NSCameraUsageDescription` 这个键添加到你的应用的 `Info.plist` 文件中。如果没有这个键，应用在运行时就会崩溃。
>
{style="note"}

### 网页视图 {id="web-view"}

在 Compose Multiplatform 中，你可以通过使用 SwiftUI 将 UIKit 的 [`WKWebView`](https://developer.apple.com/documentation/webkit/wkwebview) 组件包装在 `UIViewRepresentable` 中来实现网页视图。这样，你就可以以原生方式显示嵌入的网页内容了。

沿用前面的 [Kotlin 入口函数](#use-swiftui-inside-compose-multiplatform)。在 Swift 中，通过 `UIHostingController` 嵌入基本的 `WebView` 视图。

```swift
Main_iosKt.ComposeEntryPointWithUIViewController(createUIViewController: {
    let url = URL(string: "https://www.jetbrains.com")!
    return UIHostingController(rootView: WebView(url: url))
})
```

下面的进阶示例为网页视图添加导航跟踪和加载状态提示。

```swift
import SwiftUI
import UIKit
import WebKit

struct AdvancedWebView: UIViewRepresentable {
    let url: URL
    @Binding var isLoading: Bool
    @Binding var currentURL: String

    // Creates WKWebView with navigation delegate
    func makeUIView(context: Context) -> WKWebView {
        let webView = WKWebView()
        webView.navigationDelegate = context.coordinator
        webView.load(URLRequest(url: url))
        return webView
    }

    func updateUIView(_ uiView: WKWebView, context: Context) {}

    // Creates coordinator to handle web navigation events 
    func makeCoordinator() -> Coordinator {
        Coordinator(isLoading: $isLoading, currentURL: $currentURL)
    }

    class Coordinator: NSObject, WKNavigationDelegate {
        @Binding var isLoading: Bool
        @Binding var currentURL: String

        init(isLoading: Binding<Bool>, currentURL: Binding<String>) {
            _isLoading = isLoading
            _currentURL = currentURL
        }

        func webView(_ webView: WKWebView, didStartProvisionalNavigation navigation: WKNavigation?) {
            isLoading = true
        }

        // Updates URL and indicates loading has completed
        func webView(_ webView: WKWebView, didFinish navigation: WKNavigation?) {
            isLoading = false
            currentURL = webView.url?.absoluteString ?? ""
        }
    }
}
```

在 SwiftUI 视图中按如下方式使用它：

```swift
struct WebViewContainer: View {
    // Tracks loading state of web view
    @State private var isLoading = false
    // Tracks current URL displayed
    @State private var currentURL = ""

    var body: some View {
        VStack {
            // Displays loading indicator while loading
            if isLoading {
                ProgressView()
            }
            // Shows current URL
            Text("URL: \(currentURL)")
                .font(.caption)
                .lineLimit(1)
                .truncationMode(.middle)

            // Embeds the advanced web view
            AdvancedWebView(
                url: URL(string: "https://www.jetbrains.com")!,
                isLoading: $isLoading,
                currentURL: $currentURL
            )
        }
    }
}
```

`AdvancedWebView` 与 `WebViewContainer` 负责执行以下任务：

* 创建一个带有自定义导航委托的 `WKWebView`，以便跟踪加载进度和 URL 的变化。
* 利用 SwiftUI 的 `@State` 绑定机制，可以根据导航事件动态更新用户界面。
* 页面加载期间显示 `ProgressView` 旋转指示器。
* 使用 `Text` 组件在视图的顶部显示当前的 URL。
* 使用 `UIHostingController` 将该组件集成到你的 Compose 用户界面中。

## 下一步 {id="what-s-next"}

* 了解如何在 Compose 绘制屏幕内容的同时，使用 [原生 SwiftUI 导航功能来实现系统生成的 Liquid Glass 效果](ios-liquid-glass.md)。
* 了解如何[将 Compose Multiplatform 与 UIKit 框架集成](compose-uikit-integration.md)。
