[//]: # (title: 在 iOS 互操作场景中处理触摸事件)

在 iOS 上，Compose Multiplatform 可以与原生的 UIKit 和 SwiftUI 框架集成。处理触摸事件是集成时的一项挑战。当 Compose Multiplatform 应用包含原生界面元素时，应用可能需要根据上下文以不同方式响应互操作区域内的触摸。

在原先的处理策略下，Compose Multiplatform 对原生视图中的触摸事件只有一种处理方式，即完全交由原生界面处理，Compose 甚至感知不到这些事件的发生。

## 互操作区域内的滚动与触摸 {id=touches-in-interop-scrolling}

如果互操作区域内的每次触摸都立即发送给底层的原生界面元素，外层的可组合容器就无法响应同一次触摸。最明显的问题出现在滚动时。如果互操作区域位于可滚动容器内，用户可能期望该区域具有以下行为。

* 想与该区域交互时，它会响应触摸。
* 想滚动父容器时，它不会响应触摸。

为解决这一问题，Compose Multiplatform 借鉴了 [`UIScrollView`](https://developer.apple.com/documentation/uikit/uiscrollview) 的做法。首次检测到触摸时，系统会短暂延迟 150 毫秒，让应用判断容器是否需要处理这次触摸。

* 如果 Compose 组件在延迟期间消费了任何触摸事件，Compose Multiplatform 就不会把这次触摸序列传给原生界面元素。
* 如果延迟期间没有事件被消费，Compose Multiplatform 会将本次触摸序列后续的控制权交给原生界面。

因此，在可滚动内容上，如果用户按住不动，界面会将其理解为想与原生元素交互。如果用户快速滑动，则更可能是想与父元素交互。

如果互操作视图不需要响应用户交互，可以预先禁用所有触摸处理。为此，请在调用 `UIKitView` 或 `UIKitViewController` 的构造函数时，将 `isInteractive` 参数设为 `false`。

> 对于互操作视图中更复杂的手势处理场景，请使用 `UIGestureRecognizer` 类或其子类。这样既可以在原生互操作视图中检测所需的手势，也可以取消 Compose 中的触摸序列。
>
{style="note"}

## 选择触摸处理策略 {id=choosing-the-strategy-for-touch-processing}
<primary-label ref="Experimental"/>

在 Compose Multiplatform %org.jetbrains.compose% 中，还可以试用实验性 API，对互操作界面进行更精细的控制。

`UIKitView` 和 `UIKitViewController` 的新构造函数接受 `UIKitInteropProperties` 对象作为实参。可以通过该对象设置以下选项。

* `interactionMode` 参数用于为当前互操作视图选择触摸处理策略。
* `isNativeAccessibilityEnabled` 选项用于更改互操作视图的无障碍行为。

`interactionMode` 参数可以设为 `Cooperative` 或 `NonCooperative`。

* `Cooperative` 是新的默认模式。如上所述，Compose Multiplatform 会在处理触摸事件时引入延迟。实验性 API 允许你尝试不同的延迟时长，调整默认的 150 毫秒延迟。
* NonCooperative 模式沿用先前的策略，Compose Multiplatform 不处理互操作视图中的任何触摸事件。尽管存在上述问题，但如果确定互操作区域中的触摸始终无须由 Compose 层处理，就可以使用此模式。
* 要禁用与原生界面的一切交互，请将 `interactionMode = null` 传给构造函数。

## 下一步 {id=what-s-next}

进一步了解如何在 Compose Multiplatform 中集成 [UIKit](compose-uikit-integration.md) 和 [SwiftUI](compose-swiftui-integration.md)。
