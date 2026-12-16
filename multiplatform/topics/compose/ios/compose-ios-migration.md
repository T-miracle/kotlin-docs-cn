[//]: # (title: iOS 迁移指南)

本页从升级到 1.7.0 开始，逐一介绍将项目中的 Compose Multiplatform 库升级到新版本时，iOS 平台上需要注意的事项。

## 从 Compose Multiplatform 1.6.11 升级到 1.7.0 {id=compose-multiplatform-1-6-11-to-1-7-0}

### 移除 UIKitView 和 UIKitViewController 的 background 参数 {id=removed-background-parameter-in-uikitview-and-uikitviewcontroller}

已弃用的 `UIKitView` 和 `UIKitViewController` API 带有 `background` 参数。由于该参数的功能可通过其他方式实现，新 API 已将其移除。

* 要为新创建的互操作视图实例设置背景，可以使用 `factory` 参数。
* 如果背景需要更新，请将相关代码放在 `update` Lambda 表达式中。

### 触摸或手势可能不再按预期工作 {id=touches-or-gestures-may-stop-working-as-expected}

新的默认[触摸处理行为](compose-ios-touch.md)通过一段延迟来判断触摸针对的是互操作视图，还是容纳该视图的 Compose 容器。用户必须按住并保持不动至少 150 毫秒，互操作视图才会收到触摸事件。

如果希望 Compose Multiplatform 沿用先前的触摸处理方式，可以试用新的实验性 `UIKitInteropProperties` 构造函数。将其 `interactionMode` 参数设为 `UIKitInteropInteractionMode.NonCooperative`，Compose 就会将触摸事件直接传给互操作视图。

这个构造函数被标记为实验性，是因为我们最终希望只用一个布尔标志来表示互操作视图能否交互。目前需要通过 `interactionMode` 参数显式指定的行为，未来很可能会自动推导。

### accessibilityEnabled 已替换为 isNativeAccessibilityEnabled，且默认关闭 {id=accessibilityenabled-replaced-by-isnativeaccessibilityenabled-and-turned-off-by-default}

旧版 `UIKitView` 和 `UIKitViewController` 构造函数中的 `accessibilityEnabled` 参数已移到 `UIKitInteropProperties.isNativeAccessibilityEnabled` 属性中，并且默认值已改为 `false`。

启用 `isNativeAccessibilityEnabled` 会使合并后的 Compose 子树也受到原生无障碍解析机制的影响。因此，除非确实需要使用互操作视图（如 Web 视图）提供的丰富无障碍功能，否则不建议将它设为 true。

有关该属性及其默认值的设计原因，请参见 [`UIKitInteropProperties` 类的源码文档](https://github.com/JetBrains/compose-multiplatform-core/blob/jb-main/compose/ui/ui/src/uikitMain/kotlin/androidx/compose/ui/viewinterop/UIKitInteropProperties.uikit.kt)。

### 移除 onResize 参数 {id=onresize-parameter-removed}

在旧版 `UIKitView` 和 `UIKitViewController` 构造函数中，`onResize` 参数用于根据 `rect` 实参自定义视图的外框，但不会影响 Compose 布局本身，使用起来不够直观。此外，`onResize` 的默认实现还需要正确设置互操作视图的外框，并包含正确裁剪视图的实现细节。

移除 `onResize` 后，可以采用以下做法。

* 如果需要响应互操作视图外框的变化，可以选择以下任一方式。
    * 重写互操作视图 `UIView` 的 [`layoutSubviews`](https://developer.apple.com/documentation/uikit/uiview/1622482-layoutsubviews) 方法。
    * 重写互操作视图控制器 `UIViewController` 的 [`viewDidLayoutSubviews`](https://developer.apple.com/documentation/uikit/uiviewcontroller/1621398-viewdidlayoutsubviews) 方法。
    * 在 `Modifier` 链中添加 `onGloballyPositioned`。
* 如果需要设置互操作视图的外框，请使用 `size`、`fillMaxSize` 等相应的 Compose 修饰符。

### 部分 onReset 用法不再有效 {id=some-onreset-usage-patterns-were-invalidated}

将非空的 `onReset` Lambda 表达式与 `remember { UIView() }` 配合使用是错误的。

以下面的代码为例。

```kotlin
val view = remember { UIView() }

UIKitView(factory = { view }, onReset = { /* ... */ })
```

`UIKitView` 进入组合时，只会调用 `factory` 和 `onReset` 中的一个。因此，当 `onReset` 不为 null 时，记住的 `view` 和屏幕上实际显示的视图可能不是同一个实例。可组合项离开组合后，可能会留下一个视图实例。此后，系统可以通过 `onReset` 重置并复用该实例，无须通过 `factory` 创建新实例。

为避免这种错误，请不要在构造函数中指定 `onReset` 的值。有时，需要根据生成互操作视图的函数进入组合时的上下文，从视图内部执行回调。在这种情况下，可以考虑在 `onReset` 重置视图时通过 `update` 将回调保存在视图中。
