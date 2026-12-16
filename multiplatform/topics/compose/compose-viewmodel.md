[//]: # (title: 多平台 ViewModel)

Android 的[ViewModel](https://developer.android.com/topic/libraries/architecture/viewmodel)允许你将应用的业务逻辑与 UI 组件连接起来。借助 Compose Multiplatform，你也可以在通用代码中使用 ViewModel。

本页面将指导你如何在多平台项目中设置并使用 ViewModel：

* [设置依赖项](#set-up-dependencies)。
* [在通用代码中使用 ViewModel](#using-viewmodel-in-common-code)。
* [将 ViewModel 的作用域限定到导航目的地](#viewmodel-scoping-with-navigation-3)。
* [使用 Koin 或 Metro 注入依赖项](#viewmodel-and-dependency-injection)。
* [选择 ViewModel 和界面代码的共享范围](#levels-of-code-sharing)，从共享全部代码到仅共享仓库层或数据层。

## 设置依赖项 {id="set-up-dependencies"}

要跨平台共享 ViewModel 和界面元素，请按以下步骤操作。

1. 在 Gradle 版本目录文件中定义以下依赖项。

    ```toml
    [versions]
    androidx-viewmodel = "2.10.0"
    
    [libraries]
    androidx-lifecycle-viewmodel-compose = { module = "org.jetbrains.androidx.lifecycle:lifecycle-viewmodel-compose", version.ref = "androidx-viewmodel" }
    androidx-lifecycle-viewmodel-navigation3 = { module = "androidx.lifecycle:lifecycle-viewmodel-navigation3", version.ref = "androidx-viewmodel" }
    ``` 
   
    > 你可以通过[版本新特性](https://www.jetbrains.com/help/kotlin-multiplatform-dev/whats-new-compose.html)了解 Compose Multiplatform 中 ViewModel 实现的变化，也可以关注 [EAP 版本更新](https://github.com/JetBrains/compose-multiplatform/blob/master/CHANGELOG.md)。
    >
    {style="tip"}
2. 在 KMP 模块的 `build.gradle.kts` 文件中，将以下依赖项添加到 `commonMain` 源码集中：

    ```kotlin
    kotlin {
       // ...
       sourceSets {
           // ...
           commonMain.dependencies {
               implementation(libs.androidx.lifecycle.viewmodel.compose)
               implementation(libs.androidx.lifecycle.viewmodel.navigation3)
           }
           // ...
       }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="implementation(libs.androidx.lifecycle.viewmodel.compose)"}

> 根据你选择的代码共享方式，所需的依赖项可能会有所不同。详情请参阅[](#levels-of-code-sharing)。
>
{style="note"}

如果项目包含桌面端目标，还需要添加 `kotlinx-coroutines-swing` 依赖项。在 `ViewModel` 中运行协程时，`ViewModel.viewModelScope` 会绑定到 `Dispatchers.Main.immediate`，而桌面端默认可能没有该调度器。Kotlinx Coroutines Swing 库可以让 ViewModel 协程在 Compose Multiplatform 中正常工作。
    
1. 在 Gradle 版本目录中：

    ```toml
    [versions]
    kotlinx-coroutines = "1.10.2"
    
    [libraries]
    kotlinx-coroutines-swing = { module = "org.jetbrains.kotlinx:kotlinx-coroutines-swing", version.ref = "kotlinx-coroutines" }
    ```

2. 在 `build.gradle.kts` 文件中：

    ```kotlin
    kotlin {
       // ...
       sourceSets {
           // ...
           jvmMain.dependencies {
               implementation(libs.kotlinx.coroutines.swing)
           }
           // ...
       }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="implementation(libs.kotlinx.coroutines.swing)"}
     
    详情请参阅[`Dispatchers.Main` 文档](https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-core/kotlinx.coroutines/-dispatchers/-main.html)。

## 在通用代码中使用 ViewModel {id="using-viewmodel-in-common-code"}

Compose Multiplatform 提供了通用的 `ViewModelStoreOwner` 实现，因此在通用代码中使用 `ViewModel` 类的方法与 [Android 最佳实践](https://developer.android.com/topic/libraries/architecture/viewmodel#best-practices)中介绍的基本相同。

一个重要区别是，非 JVM 平台无法通过类型反射创建对象。因此，在通用代码中不能无参调用 `viewModel()` 函数。每次创建 `ViewModel` 实例时，至少要传入一个初始化器。

如果只提供初始化器，Compose Multiplatform 会在内部创建默认工厂。你也可以自定义工厂，调用显式指定工厂的 `viewModel()` 重载，这与[使用 Jetpack Compose 时的做法相同](https://developer.android.com/topic/libraries/architecture/viewmodel#jetpack-compose)。

让我们定义一个 ViewModel，并将其与某个可组合项连接起来：

1. 定义一个简单的 `OrderViewModel` 类，用于管理用户界面状态，包括所订购商品的数量和价格等信息：

   ```kotlin
   data class OrderUiState(val quantity: Int = 0, val price: String = "$0.00")

   class OrderViewModel : ViewModel() {
      val uiState: StateFlow<OrderUiState>
          field = MutableStateFlow(OrderUiState())

      fun setQuantity(n: Int) {
          uiState.update { it.copy(quantity = n, price = "$${n * 2}.00") }
      }
   }
   ```

    > 此示例使用[显式幕后字段](https://kotlinlang.org/docs/properties.html#explicit-backing-fields)，该功能在 Kotlin 2.4.0 中进入稳定阶段。使用较早版本的 Kotlin 时，需要添加 `-Xexplicit-backing-fields` 编译器选项，或沿用旧的幕后字段写法并调用 `.asStateFlow()`。
    >
    {style="note"}

2. 调用通用的 `viewModel()` 函数并传入初始化器，将自定义 ViewModel 添加到可组合函数中。

    ```kotlin
    import com.example.ui.OrderViewModel
    
    @Composable
    fun CupcakeApp(
       viewModel: OrderViewModel = viewModel { OrderViewModel() },
    ) {
       // ...
    }
    ```

## 使用 Navigation 3 限定 ViewModel 的作用域 {id="viewmodel-scoping-with-navigation-3"}

在通用代码中将 ViewModel 与 Navigation 3 搭配使用时，ViewModel 的作用域默认不会限定到导航条目。除非显式指定，否则即使用户已离开当前界面，每个 ViewModel 仍与当前 `Activity` 关联，作用域并不限于单个界面。

要让每个导航条目拥有各自的 ViewModel 和可保存的 Compose 状态，请在定义导航目的地时将以下 Navigation 3 装饰器传给 `NavDisplay`。

```kotlin
import androidx.lifecycle.viewmodel.navigation3.rememberViewModelStoreNavEntryDecorator
import androidx.navigation3.runtime.rememberSaveableStateHolderNavEntryDecorator

//...

NavDisplay(
   entryDecorators = listOf(
       // Saves Compose state per entry
       rememberSaveableStateHolderNavEntryDecorator(),
       // Scopes ViewModel per entry
       rememberViewModelStoreNavEntryDecorator()
   ),
   backStack = backStack,
   entryProvider = entryProvider { }
)
```

## ViewModel 与依赖注入 {id="viewmodel-and-dependency-injection"}

依赖注入框架允许你根据当前环境或目标平台向组件注入不同的依赖项。你可以使用 Koin、Metro 或其他支持 Kotlin Multiplatform 的依赖注入框架来管理 ViewModel。

有关依赖注入的进阶示例，请参阅[共享数据访问层](multiplatform-ktor-sqldelight.md)教程。

### Koin {id="koin"}

Koin 是一个运行时依赖注入框架，支持通过 DSL 或注解配置依赖项。要在 Compose 中将 Koin 与 ViewModel 搭配使用，请添加 `koin-compose-viewmodel` 依赖项。

然后，你可以使用 `koinViewModel()` 将一个 ViewModel 注入到一个可组合函数中：

```kotlin
@Composable
fun CupcakeApp(
   viewModel: UserViewModel = koinViewModel()
) {
   // ...
}
```

详情请参阅 Koin 文档中关于[ViewModel 支持](https://insert-koin.io/docs/reference/koin-core/viewmodel)以及[在 Compose 中注入 ViewModel](https://insert-koin.io/docs/reference/koin-compose/compose-viewmodel)的相关内容。

### Metro {id="metro"}

Metro 是一个编译时依赖注入框架，以 Kotlin 编译器插件的形式实现。要在 Compose 中将 Metro 与 ViewModel 搭配使用，请添加 `metrox-viewmodel-compose` 依赖项。

然后，你可以使用 `metroViewModel()` 将一个 ViewModel 注入到可组合函数中：

```kotlin
@Composable
fun CupcakeApp(
   viewModel: UserViewModel = metroViewModel()
) {
   // ...
}
```

详情请参阅 MetroX 文档中关于[ViewModel 集成](https://zacsweers.github.io/metro/latest/metrox-viewmodel/)以及[在 Compose 中访问 ViewModel](https://zacsweers.github.io/metro/latest/metrox-viewmodel-compose/)的相关内容。

## 代码共享范围 {id="levels-of-code-sharing"}

你可以自行决定共享哪些代码，以及为哪些代码保留平台专属实现。

* 若希望在不同平台之间共享用户界面及业务逻辑，请参阅[关于共享逻辑与用户界面的教程](compose-multiplatform-new-project.md)。
* 如果想要共享某些代码，但不希望同时共享用户界面的实现方式，可以参考[共享逻辑教程](multiplatform-upgrade-app.md)。

以下示例展示了如何在不同层次的代码共享环境中使用 ViewModel。所有示例均基于前面介绍的 `OrderViewModel` 类。

### 共享 ViewModel 和界面 {id="shared-viewmodel-and-ui"}

在这种方法中，包括 `ViewModel` 和 UI 在内的所有组件都通过 Compose Multiplatform 进行共享。你只需编写一次应用的所有 UI 代码，这些代码就能在所有平台上正常运行。

```kotlin
@Composable
fun CupcakeApp(
   viewModel: OrderViewModel = viewModel { OrderViewModel() }
) {
   val uiState by viewModel.uiState.collectAsState()
    
   Column(modifier = Modifier.padding(16.dp)) {
       Text("Quantity: ${uiState.quantity}")
       Text("Price: ${uiState.price}")

       Button(onClick = { viewModel.setQuantity(6) }) {
           Text("Set Quantity to '6'")
       }
   }
}
```

### 共享 ViewModel，保留平台专属界面 {id="shared-viewmodel-and-platform-specific-ui"}

在这种模式下，`ViewModel`（业务逻辑部分）是共享的，但不同平台会使用各自的原生视图实现方式。更多相关信息请参阅[为 Kotlin Multiplatform 配置 ViewModel](https://developer.android.com/kotlin/multiplatform/viewmodel)。

由于在这种情况下 UI 并不需要被共享，因此你可以将 ViewModel 库的 Compose Multiplatform 版本替换为 `androidx.lifecycle` 库。

1. 更新 Gradle 版本目录中的依赖项：

    ```toml
    [versions]
    androidx-viewmodel = "2.10.0"
    
    [libraries]
    androidx-lifecycle-viewmodel = { module = "androidx.lifecycle:lifecycle-viewmodel", version.ref = "androidx-viewmodel" }
    ```

2. 在 `build.gradle.kts` 文件中，将该依赖项声明为 `api` 类型，因为它需要被导出到二进制框架中：

    ```kotlin
    kotlin {
       // ...
       sourceSets {
           // ...
           commonMain.dependencies {
               api(libs.androidx.lifecycle.viewmodel)
           }
           // ...
       }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="api(libs.androidx.lifecycle.viewmodel)"}

#### Android 实现 {id="android-implementation"}

在 Android 系统中，Jetpack Compose 会自动查找由 `Activity` 提供的 `ViewModelStoreOwner`，并为其提供 `OrderViewModel`。

```kotlin
@Composable
fun AndroidCupcakeApp(
   viewModel: OrderViewModel = viewModel { OrderViewModel() }
) {
   val uiState by viewModel.uiState.collectAsState()

   Column {
       Text("Quantity: ${uiState.quantity}")
       Text("Price: ${uiState.price}")
       Button(onClick = { viewModel.setQuantity(6) }) {
           Text("Set Quantity to '6'")
       }
   }
}
```

#### iOS 实现 {id="ios-implementation"}

iOS 没有内置的 `ViewModelStoreOwner`，因此需要手动将 ViewModel 的生命周期与 SwiftUI 关联起来。建议使用 [KMP-ObservableViewModel](https://klibs.io/project/rickclephas/KMP-ObservableViewModel) 库，让 SwiftUI 直接观察 Kotlin Multiplatform 中的 ViewModel。该库会处理 iOS 上的 ViewModel 生命周期和存储所有者逻辑。

1. 导出 ViewModel API，以便在 Swift 中对其进行访问：
    
   ```kotlin
   listOf(
      iosArm64(),
      iosSimulatorArm64(),
   ).forEach {
      it.binaries.framework {
         export(libs.androidx.lifecycle.viewmodel)
         baseName = "shared"
      }
   }
   ```

2. 在 `commonMain` 中，使用 KMP-ObservableViewModel 的 ViewModel 基类以及 `@NativeCoroutinesState` 注解来定义你的 ViewModel：
    
   ```kotlin
    import com.rickclephas.kmp.observableviewmodel.ViewModel
    import com.rickclephas.kmp.nativecoroutines.NativeCoroutinesState
    import kotlinx.coroutines.flow.MutableStateFlow
    import kotlinx.coroutines.flow.StateFlow
    import kotlinx.coroutines.flow.asStateFlow
     
    class OrderViewModel : ViewModel() {
        private val _uiState = MutableStateFlow(OrderUiState())

        @NativeCoroutinesState
        val uiState: StateFlow<OrderUiState> = _uiState.asStateFlow()

        fun setQuantity(n: Int) {
            _uiState.value = _uiState.value.copy(quantity = n)
        }
    }
   ```
    
3. 在 iOS 用户界面的入口点中使用 ViewModel：
    
   ```swift
    import SwiftUI
    import shared
    import KMPObservableViewModelSwiftUI

    @main
    struct iOSCupcakeApp: App {
        var body: some Scene {
            WindowGroup {
                CupcakeView()
            }
        }
    }

    struct CupcakeView: View {
        @StateViewModel private var viewModel = OrderViewModel()

        var body: some View {
            VStack {
                Text("Quantity: \(viewModel.uiState.quantity)")
                Text("Price: \(viewModel.uiState.price)")

                Button("Set Quantity to '6'") {
                    viewModel.setQuantity(n: 6)
                }
            }
        }
    }
   ```

### 共享仓库层或数据层，保留平台专属 ViewModel 和界面 {id="shared-repo-data-layer-platform-specific-viewmodels-and-ui"}

你也可以仅共享数据层和仓库层，在各平台上分别实现 ViewModel。这样就能沿用各平台的原生开发模式，例如在 Android 上通过 Hilt 注入依赖项，在 iOS 上将 Combine 与 `ObservableObject` 搭配使用。

1. 创建一个包含数据逻辑的共享仓库类：

    ```kotlin
    class OrderRepository {
       fun calculatePrice(quantity: Int) = "$${quantity * 2}.00"
    }
    ```

2. 实现平台专属的 ViewModel。

   * 在 Android 上，使用标准的 Android ViewModel 并向其中注入仓库。

       ```kotlin
       class AndroidOrderViewModel(
        private val repo: OrderRepository
       ) : ViewModel() {
    
         val uiState: StateFlow<OrderUiState>
            field = MutableStateFlow(OrderUiState())
    
         fun setQuantity(n: Int) {
            uiState.update {
               it.copy(quantity = n, price = repo.calculatePrice(n))
            }
         }
       }
       ```

   * 在 iOS 上，可以使用 `ObservableObject` 在 Swift 中原生实现 ViewModel：

       ```swift
       import shared
    
       class IOSOrderViewModel: ObservableObject {
          private let repo: OrderRepository
          @Published var uiState: OrderUiState = OrderUiState()
    
          init(repo: OrderRepository) {
              self.repo = repo
          }
    
          func setQuantity(n: Int32) {
              uiState = OrderUiState(quantity: n, price: repo.calculatePrice(quantity: n))
          }
       }
       ```

3. 实现平台专属的用户界面。

   * 在 Android 设备上：

       ```kotlin
       @Composable
       fun AndroidCupcakeApp(
          viewModel: AndroidOrderViewModel = viewModel { AndroidOrderViewModel(OrderRepository()) }
       ) {
          val uiState by viewModel.uiState.collectAsState()
    
          Column {
              Text("Quantity: ${uiState.quantity}")
              Text("Price: ${uiState.price}")
              Button(onClick = { viewModel.setQuantity(6) }) {
                  Text("Set Quantity to '6'")
              }
          }
       }
       ```

   * 在 iOS 系统中：

       ```swift
       struct IOSCupcakeApp: App {
          @StateObject var viewModel = IOSOrderViewModel(repo: OrderRepository())
    
          var body: some View {
              VStack {
                  Text("Quantity: \(viewModel.uiState.quantity)")
                  Text("Price: \(viewModel.uiState.price)")
                  Button("Set Quantity to '6'") {
                      viewModel.setQuantity(n: 6)
                  }
              }
          }
       }
       ```

## 下一步 {id="what-s-next"}

* 查看[完整示例](https://github.com/JetBrains/compose-multiplatform/tree/master/examples/nav_cupcake)。
* 有关针对 Android 平台的更多指导信息，请参阅[为 Kotlin Multiplatform 配置 ViewModel](https://developer.android.com/kotlin/multiplatform/viewmodel)。
* 了解如何在使用原生 UI 与共享 ViewModel 时[将 Compose Multiplatform 与 SwiftUI 结合使用](compose-swiftui-integration.md)。
