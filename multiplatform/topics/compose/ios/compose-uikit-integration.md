[//]: # (title: 与 UIKit 集成)

<show-structure depth="3"/>

Compose Multiplatform 可以与 [UIKit](https://developer.apple.com/documentation/uikit) 框架互操作。本页通过示例介绍如何在 UIKit 应用中嵌入 Compose Multiplatform，以及如何在 Compose Multiplatform 界面中嵌入原生 UIKit 组件。

> 有关 SwiftUI 互操作，请参阅[](compose-swiftui-integration.md)。
>
{style="tip"}

## 在 UIKit 应用中使用 Compose Multiplatform {id="use-compose-multiplatform-inside-a-uikit-application"}

要在 UIKit 应用中使用 Compose Multiplatform，只需将你的 Compose Multiplatform 代码添加到任何[容器视图控制器](https://developer.apple.com/documentation/uikit/view_controllers)中即可。这个示例展示了如何在 `UITabBarController` 类中使用 Compose Multiplatform：

```swift
let composeViewController = Main_iosKt.ComposeOnly()
composeViewController.title = "Compose Multiplatform inside UIKit"

let anotherViewController = UIKitViewController()
anotherViewController.title = "UIKit"

// Set up the UITabBarController
let tabBarController = UITabBarController()
tabBarController.viewControllers = [
    // Wrap the created ViewControllers in a UINavigationController to set titles
    UINavigationController(rootViewController: composeViewController),
    UINavigationController(rootViewController: anotherViewController)
]
tabBarController.tabBar.items?[0].title = "Compose"
tabBarController.tabBar.items?[1].title = "UIKit"
```

应用的显示效果如下。

![UIKit](uikit.png){width=300}

> 使用 Compose Multiplatform 渲染时，必须显式启用高刷新率。请在应用的 `Info.plist` 文件中添加 `CADisableMinimumFrameDurationOnPhone` 键，否则应用会在运行时崩溃。
>
{style="note"}

你可以在[示例项目](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/interop/ios-compose-in-uikit)中仔细研究这段代码。

### 让 Compose 视图适应内容大小 {id="size-compose-views-to-fit-their-content"}
<primary-label ref="Experimental"/>

Compose 视图可以通过 `sizeThatFits()` 方法报告所需的尺寸，无需额外配置。

这个尺寸示例使用了位于 `main.ios.kt` 文件中的 Kotlin 函数 `MainComposeView()`：

```kotlin
fun MainComposeView(): UIView = ComposeUIView {
    Text(
        "This Compose view wraps text to fit the available width",
        modifier = Modifier.fillMaxWidth().padding(16.dp)
    )
}
```

在 Swift 代码中，使用[自动布局](https://developer.apple.com/library/archive/documentation/UserExperience/Conceptual/AutolayoutPG/index.html)约束视图宽度，并将该宽度传给 `sizeThatFits()`。高度则传入 `UIView.noIntrinsicMetric`，让 Compose 根据内容计算高度，再通过视图的高度约束应用计算结果。

可用空间或内容发生变化时，请安排下一轮布局，以便重新测量并更新约束。如果应用修改了 Compose 内容，请在 Compose 处理完变更后调用 `view.setNeedsLayout()`。

```swift
import UIKit

class ComposeContentViewController: UIViewController {
    // Uses the bridge name generated for your Kotlin file
    // for example, main.ios.kt -> Main_iosKt
    private let composeView = Main_iosKt.MainComposeView()
    private var heightConstraint: NSLayoutConstraint!

    override func viewDidLoad() {
        super.viewDidLoad()

        composeView.translatesAutoresizingMaskIntoConstraints = false
        view.addSubview(composeView)

        // Provisional height until Compose has measured its content
        heightConstraint = composeView.heightAnchor.constraint(equalToConstant: 1)

        NSLayoutConstraint.activate([
            composeView.leadingAnchor.constraint(equalTo: view.safeAreaLayoutGuide.leadingAnchor),
            composeView.trailingAnchor.constraint(equalTo: view.safeAreaLayoutGuide.trailingAnchor),
            composeView.topAnchor.constraint(equalTo: view.safeAreaLayoutGuide.topAnchor),
            heightConstraint
        ])
    }

    override func viewDidLayoutSubviews() {
        super.viewDidLayoutSubviews()
        guard composeView.bounds.width > 0 else { return }

        // The initial result may be a fallback; measure again on subsequent layout passes
        let preferredSize = composeView.sizeThatFits(
            CGSize(
                // For a fixed height, swap width and height here and in the layout constraints
                width: composeView.bounds.width,
                height: UIView.noIntrinsicMetric
            )
        )

        if heightConstraint.constant != preferredSize.height {
            heightConstraint.constant = preferredSize.height
            view.setNeedsLayout()
        }
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="override func viewDidLayoutSubviews()"}

> 如果你的 Kotlin 函数返回了一个 `UIViewController`，那么需要将其添加到一个容器视图控制器中，并在其对应的 `view` 上调用 `sizeThatFits()` 方法。
>
{style="note"}

## 在 Compose Multiplatform 中使用 UIKit {id="use-uikit-inside-compose-multiplatform"}

要在 Compose Multiplatform 中使用 UIKit 元素，请将其添加到 Compose Multiplatform 提供的 [UIKitView](https://github.com/JetBrains/compose-multiplatform-core/blob/47c012bfe2d4570fb08432253298b8e2b6e38ade/compose/ui/ui/src/uikitMain/kotlin/androidx/compose/ui/interop/UIKitView.uikit.kt) 中。你可以完全使用 Kotlin 编写这段代码，也可以使用 Swift。

### 地图视图 {id="map-view"}

在 Compose Multiplatform 中，你可以使用 UIKit 的 [`MKMapView`](https://developer.apple.com/documentation/mapkit/mkmapview) 组件来实现地图视图。要设置该组件的大小，可以使用 Compose Multiplatform 中的 `Modifier.size()` 或 `Modifier.fillMaxSize()` 函数：

```kotlin
UIKitView(
    factory = { MKMapView() },
    modifier = Modifier.size(300.dp),
)
```

应用的显示效果如下。

![MapView](mapview.png){width=300}

下面的进阶示例展示了如何在 Compose Multiplatform 中封装 UIKit 的 [`UITextField`](https://developer.apple.com/documentation/uikit/uitextfield/)。

```kotlin
@OptIn(ExperimentalForeignApi::class)
@Composable
fun UseUITextField(modifier: Modifier = Modifier) {
    // Holds the state of the text in Compose
    var message by remember { mutableStateOf("Hello, World!") }

    UIKitView(
        factory = {
            // Creates a UITextField integrated with Compose state
            val textField = object : UITextField(CGRectMake(0.0, 0.0, 0.0, 0.0)) {
                @ObjCAction
                fun editingChanged() {
                    // Updates the Compose state when text changes in UITextField
                    message = text ?: ""
                }
            }
            // Adds a listener for text changes within the UITextField
            textField.addTarget(
                target = textField,
                action = NSSelectorFromString(textField::editingChanged.name),
                forControlEvents = UIControlEventEditingChanged
            )
            textField
        },
        modifier = modifier.fillMaxWidth().height(30.dp),
        update = { textField ->
            // Updates UITextField text from Compose state
            textField.text = message
        }
    )
}
```

* 该工厂参数包含了 `editingChanged()` 函数以及 `textField.addTarget()` 监听器，用于检测 `UITextField` 中发生的任何变化。
* `editingChanged()` 函数被添加了 `@ObjCAction` 注解，这样它就能够与 Objective-C 代码实现互操作。
* `addTarget()` 函数中的 `action` 参数用于传递 `editingChanged()` 函数的名称，这样当发生 `UIControlEventEditingChanged` 事件时，该函数就会被触发。
* 当可观察的消息状态发生变化时，系统会调用传给 `UIKitView()` 的 `update` 回调。
* 该函数会更新 `UITextField` 中的 `text` 属性，这样用户就能看到更新后的内容了。

你可以在我们的[示例项目](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/interop/ios-uikit-in-compose)中查看这个示例的代码实现。

### 相机视图 {id="camera-view"}

你可以使用 [`AVCaptureSession`](https://developer.apple.com/documentation/avfoundation/avcapturesession) 和 [`AVCaptureVideoPreviewLayer`](https://developer.apple.com/documentation/avfoundation/avcapturevideopreviewlayer) 在 Compose Multiplatform 中实现相机视图。

这样，你的应用就可以访问设备的摄像头，并显示实时的预览画面。

以下示例展示了如何实现基本的相机视图。

```kotlin
UIKitView(
    factory = {
        val session = AVCaptureSession().apply {
            val device = AVCaptureDevice.defaultDeviceWithMediaType(AVMediaTypeVideo)!!
            val input = AVCaptureDeviceInput.deviceInputWithDevice(device, null)!!
            addInput(input)
        }
        val previewLayer = AVCaptureVideoPreviewLayer(session)
        session.startRunning()

        object : UIView() {
            override fun layoutSubviews() {
                super.layoutSubviews()
                previewLayer.frame = bounds
            }
        }.apply {
            layer.addSublayer(previewLayer)
        }
    },
    modifier = Modifier.size(300.dp)
)
```

以下进阶示例展示了如何拍照、添加 GPS 元数据，并通过原生 `UIView` 显示实时预览。

```kotlin
@OptIn(ExperimentalForeignApi::class)
@Composable
fun RealDeviceCamera(
    camera: AVCaptureDevice,
    onCapture: (picture: PictureData.Camera, image: PlatformStorableImage) -> Unit
) {
    // Initializes AVCapturePhotoOutput for photo capturing
    val capturePhotoOutput = remember { AVCapturePhotoOutput() }
    // ...
    // Defines a delegate to capture callback: process image data, attach GPS, setup onCapture
    val photoCaptureDelegate = remember {
        object : NSObject(), AVCapturePhotoCaptureDelegateProtocol {
            override fun captureOutput(
                output: AVCapturePhotoOutput,
                didFinishProcessingPhoto: AVCapturePhoto,
                error: NSError?
            ) {
                val photoData = didFinishProcessingPhoto.fileDataRepresentation()
                if (photoData != null) {
                    val gps = locationManager.location?.toGps() ?: GpsPosition(0.0, 0.0)
                    val uiImage = UIImage(photoData)
                    onCapture(
                        createCameraPictureData(
                            name = nameAndDescription.name,
                            description = nameAndDescription.description,
                            gps = gps
                        ),
                        IosStorableImage(uiImage)
                    )
                }
                capturePhotoStarted = false
            }
        }
    }
    // ...
    // Sets up AVCaptureSession for photo capture
    val captureSession: AVCaptureSession = remember {
        AVCaptureSession().also { captureSession ->
            captureSession.sessionPreset = AVCaptureSessionPresetPhoto
            val captureDeviceInput: AVCaptureDeviceInput =
                deviceInputWithDevice(device = camera, error = null)!!
            captureSession.addInput(captureDeviceInput)
            captureSession.addOutput(capturePhotoOutput)
        }
    }
    // Sets up AVCaptureVideoPreviewLayer for the live camera preview
    val cameraPreviewLayer = remember {
        AVCaptureVideoPreviewLayer(session = captureSession)
    }
    // ...
    // Creates a native UIView with the native camera preview layer
    UIKitView(
        modifier = Modifier.fillMaxSize().background(Color.Black),
        factory = {
            val cameraContainer = object: UIView(frame = CGRectZero.readValue()) {
                override fun layoutSubviews() {
                    CATransaction.begin()
                    CATransaction.setValue(true, kCATransactionDisableActions)
                    layer.setFrame(frame)
                    cameraPreviewLayer.setFrame(frame)
                    CATransaction.commit()
                }
            }
            cameraContainer.layer.addSublayer(cameraPreviewLayer)
            cameraPreviewLayer.videoGravity = AVLayerVideoGravityResizeAspectFill
            captureSession.startRunning()
            cameraContainer
        },
    )
    // ...
    // Creates a Compose button that executes the capturePhotoWithSettings callback when pressed
    CircularButton(
        imageVector = IconPhotoCamera,
        modifier = Modifier.align(Alignment.BottomCenter).padding(36.dp),
        enabled = !capturePhotoStarted,
    ) {
        capturePhotoStarted = true
        val photoSettings = AVCapturePhotoSettings.photoSettingsWithFormat(
            format = mapOf(AVVideoCodecKey to AVVideoCodecTypeJPEG)
        )
        if (camera.position == AVCaptureDevicePositionFront) {
            capturePhotoOutput.connectionWithMediaType(AVMediaTypeVideo)
                ?.automaticallyAdjustsVideoMirroring = false
            capturePhotoOutput.connectionWithMediaType(AVMediaTypeVideo)
                ?.videoMirrored = true
        }
        capturePhotoOutput.capturePhotoWithSettings(
            settings = photoSettings,
            delegate = photoCaptureDelegate
        )
    }
}
```
{initial-collapse-state="collapsed" collapsible="true" collapsed-title="val capturePhotoOutput = remember { AVCapturePhotoOutput() }"}

`RealDeviceCamera` 这个可组合项负责执行以下任务：

* 使用 `AVCaptureSession` 和 `AVCaptureVideoPreviewLayer` 来设置原生视图预览功能。
* 创建一个 `UIKitView`，该视图用于承载一个自定义的 `UIView` 子类，这个子类负责处理布局更新，并包含预览层。
* 初始化一个 `AVCapturePhotoOutput` 对象，并配置一个用于处理照片捕获操作的委托对象。
* 使用 `CLLocationManager`（通过 `locationManager` 接口）来获取照片拍摄时刻的 GPS 坐标信息。
* 将捕获到的图像转换为 `UIImage` 类型，将其封装成 `PlatformStorableImage` 对象，并通过 `onCapture` 方法提供名称、描述以及 GPS 位置等元数据。
* 显示一个圆形的可组合按钮，点击即可拍照。
* 使用前置摄像头时启用镜像，让自拍预览更自然。
* 在 `layoutSubviews()` 方法中，使用 `CATransaction` 动态更新视图布局，从而避免出现动画效果。

> 若要在真实设备上进行测试，你需要将 `NSCameraUsageDescription` 这个键添加到你的应用的 `Info.plist` 文件中。如果没有这个键，应用在运行时就会崩溃。
>
{style="note"}

你可以在[ImageViewer 示例项目](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/imageviewer)中查看该示例的完整代码。

### 网页视图 {id="web-view"}

使用 [`WKWebView`](https://developer.apple.com/documentation/webkit/wkwebview) 可以在 Compose Multiplatform 界面中显示可交互的网页内容。要设置组件大小，请使用 Compose Multiplatform 的 `Modifier.size()` 或 `Modifier.fillMaxSize()`。

```kotlin
UIKitView(
    factory = {
        WKWebView().apply {
            loadRequest(NSURLRequest(URL = NSURL(string = "https://www.jetbrains.com")))
        }
    },
    modifier = Modifier.size(300.dp)
)
```
下面的进阶示例为网页视图配置导航委托，实现 Kotlin 与 JavaScript 之间的交互。

```kotlin
@Composable
fun WebViewWithDelegate(
    modifier: Modifier = Modifier,
    initialUrl: String = "https://www.jetbrains.com",
    onNavigationChange: (String) -> Unit = {}
) {
    // Creates a delegate to listen for navigation events
    val delegate = remember {
        object : NSObject(), WKNavigationDelegateProtocol {
            override fun webView(
                webView: WKWebView,
                didFinishNavigation: WKNavigation?
            ) {
                // Updates the current URL after navigation is complete
                onNavigationChange(webView.URL?.absoluteString ?: "")
            }
        }
    }
    UIKitView(
        modifier = modifier,
        factory = {
            // Instantiates a WKWebView and sets its delegate
            val webView = WKWebView().apply {
                navigationDelegate = delegate
                loadRequest(NSURLRequest(uRL = NSURL(string = initialUrl)))
            }
            webView
        },
        update = { webView ->
            // Reloads the web page if the URL changes
            if (webView.URL?.absoluteString != initialUrl) {
                webView.loadRequest(NSURLRequest(uRL = NSURL(string = initialUrl)))
            }
        }
    )
}
```

`WebViewWithDelegate` 这个可组合项执行以下功能：

* 创建一个实现 `WKNavigationDelegateProtocol` 接口的稳定委托对象，并通过 Compose 的 `remember` 在重组期间保留该对象。
* 创建 `WKWebView`，通过 `UIKitView` 将其嵌入应用，并为其设置上一步创建的委托对象。
* 加载由 `initialUrl` 参数指定的初始网页。
* 通过委托对象观察导航状态的变化，并通过 `onNavigationChange` 回调传递当前 URL。
* 使用 `update` 参数来检测所请求的 URL 是否发生了变化，并据此重新加载网页。

## 下一步 {id="what-s-next"}

了解如何[将 Compose Multiplatform 与 SwiftUI 框架集成](compose-swiftui-integration.md)。
