[//]: # (title: 教程：让 Android 应用也能在 iOS 上运行)

<secondary-label ref="Android Studio"/>

本教程介绍如何将现有 Android 应用改造为跨平台应用，让它既能在 Android 上运行，也能在 iOS 上运行。这样，你只需在一处编写代码，就能同时用于 Android 和 iOS。

本教程使用一个[示例 Android 应用](https://github.com/Kotlin/kmp-integration-sample)。应用只有一个界面，用于输入用户名和密码。应用会验证登录凭据，并将其保存到内存数据库中。

为了让应用同时支持 iOS 和 Android，你需要先将部分代码移到共享模块中，让它们能够跨平台使用。然后，在 Android 应用中使用这些跨平台代码，最后在新建的 iOS 应用中复用同一份代码。

> 如果你还不熟悉 Kotlin Multiplatform，建议先阅读[从头创建跨平台应用](quickstart.md)
> 这篇教程。
>
{style="tip"}

## 准备开发环境 {id=prepare-an-environment-for-development}

1. 按照快速入门指南中的说明，[设置 Kotlin Multiplatform 开发环境](quickstart.md#set-up-the-environment)。

   > 根据 Apple 的要求，本教程中的某些步骤（如运行 iOS 应用）
   > 需要在运行 macOS 的 Mac 上完成。
   >
   {style="note"}

2. 在 Android Studio 中，从版本控制系统新建项目：

   ```text
   https://github.com/Kotlin/kmp-integration-sample
   ```

   `master` 分支包含项目的初始版本，即一个简单的 Android 应用。要查看包含 iOS 应用和共享模块的最终版本，请切换到 `final` 分支。
   
3. 切换到 **Project** 视图：

   ![Project 视图](switch-to-project.png){width="513"}

## 让代码支持跨平台 {id=make-your-code-cross-platform}

按以下步骤将代码改造为跨平台代码：

1. [确定哪些代码需要跨平台使用](#decide-what-code-to-make-cross-platform)
2. [为跨平台代码创建共享模块](#create-a-shared-module-for-cross-platform-code)
3. [测试代码共享](#add-code-to-the-shared-module)
4. [为 Android 应用添加对共享模块的依赖](#add-a-dependency-on-the-shared-module-to-your-android-application)
5. [让业务逻辑支持跨平台](#make-the-business-logic-cross-platform)
6. [在 Android 上运行跨平台应用](#run-your-cross-platform-application-on-android)

### 确定哪些代码需要跨平台使用 {id=decide-what-code-to-make-cross-platform}

先确定 Android 应用中的哪些代码适合与 iOS 共享，哪些代码适合保留原生实现。一个简单的原则是尽量共享希望复用的代码。Android 和 iOS 应用的业务逻辑通常相同，因此很适合复用。

在示例 Android 应用中，业务逻辑位于 `com.jetbrains.simplelogin.androidapp.data` 包中。接下来创建的 iOS 应用也会使用相同的逻辑，因此应将这些代码改造为跨平台代码。

![要共享的业务逻辑](business-logic-to-share.png){width=366}

### 为跨平台代码创建共享模块 {id=create-a-shared-module-for-cross-platform-code}

供 iOS 和 Android 共同使用的跨平台代码将存放在共享模块中。Android Studio 和 IntelliJ IDEA 都提供了创建 Kotlin Multiplatform 共享模块的向导。

创建一个共享模块，以便将它接入现有的 Android 应用和即将创建的 iOS 应用：

1. 在 Android Studio 主菜单中选择 **File** | **New** | **New Module**。
2. 在模板列表中选择 **Kotlin Multiplatform Shared Module**。
   保留模块名 `shared`，输入以下包名：
   
   ```text
   com.jetbrains.simplelogin.shared
   ```
   
3. 点击 **Finish**。向导会创建共享模块，相应地修改构建脚本，并启动 Gradle 同步。
4. 等待同步完成。
   此时，`shared` 目录中会出现以下文件结构：

   ![创建完成后 shared 目录中的文件结构](shared-directory-structure.png){width="341"}

   要进一步了解生成的项目布局，请参阅 [Kotlin Multiplatform 项目结构基础](multiplatform-discover-project.md)。

5. 由于 `shared` 模块将作为 Android 应用的库使用，请将 `shared/build.gradle.kts` 中的 `kotlin.android {}` 块
   替换为以下 `androidLibrary {}` 块：

    ```kotlin
    import org.jetbrains.kotlin.gradle.dsl.JvmTarget

    kotlin {
        androidLibrary {
            namespace = "com.jetbrains.simplelogin.shared"
            compileSdk = libs.versions.android.compileSdk.get().toInt()
            compilerOptions {
                jvmTarget = JvmTarget.JVM_11
            }
        
            androidResources {
                enable = true
            }
        
            withHostTestBuilder {
            }
        
            withDeviceTestBuilder {
                sourceSetTreeName = "test"
            }.configure {
                instrumentationRunner = "androidx.test.runner.AndroidJUnitRunner"
            }
        }
        //...
    }
    ```
   
### 向共享模块添加代码 {id=add-code-to-the-shared-module}

有了共享模块后，在 `shared/src/commonMain/kotlin/com.jetbrains.simplelogin.shared` 目录中添加一些可共享的通用代码：

1. 使用以下代码新建 `Greeting` 类：

    ```kotlin
    package com.jetbrains.simplelogin.shared

    class Greeting {
        private val platform = getPlatform()

        fun greet(): String {
            return "Hello, ${platform.name}!"
        }
    }
    ```

2. 将已有文件中的代码分别替换为以下内容：

     * `commonMain/Platform.kt`：

         ```kotlin
         package com.jetbrains.simplelogin.shared
       
         interface Platform {
             val name: String
         }
        
         expect fun getPlatform(): Platform
         ```
     
     * `androidMain/Platform.android.kt`：

         ```kotlin
         package com.jetbrains.simplelogin.shared
         
         import android.os.Build

         class AndroidPlatform : Platform {
             override val name: String = "Android ${Build.VERSION.SDK_INT}"
         }

         actual fun getPlatform(): Platform = AndroidPlatform()
         ```
     * `iosMain/Platform.ios.kt`：

         ```kotlin
         package com.jetbrains.simplelogin.shared
       
         import platform.UIKit.UIDevice

         class IOSPlatform: Platform {
             override val name: String = UIDevice.currentDevice.systemName() + " " + UIDevice.currentDevice.systemVersion
         }

         actual fun getPlatform(): Platform = IOSPlatform()
         ```

现在，你有了一个通用的 `getPlatform()` 函数。它会返回一个平台专属的对象，该对象的一个属性保存着平台名称。

### 为 Android 应用添加对共享模块的依赖 {id=add-a-dependency-on-the-shared-module-to-your-android-application}

要在 Android 应用中使用跨平台代码，先将共享模块接入应用，再将业务逻辑代码移到该模块中，并改造成跨平台代码。

1. 在 `app/build.gradle.kts` 文件中添加对共享模块的依赖：

    ```kotlin
    dependencies {
        // ...
        implementation(project(":shared"))
    }
    ```

2. 按照 IDE 的提示同步 Gradle 文件，或选择菜单项 **File** | **Sync Project with Gradle Files**。
3. 在 `app/src/main/java/` 目录下的 `com.jetbrains.simplelogin.androidapp.ui.login` 包中，
   打开 `LoginActivity.kt` 文件。
4. 为确认共享模块已成功接入应用，请在 `onCreate()` 方法中添加 `Log.i()` 调用，
   将 `greet()` 函数的返回结果写入日志：

    ```kotlin
    override fun onCreate(savedInstanceState: Bundle?) {
        enableEdgeToEdge()
        super.onCreate(savedInstanceState)

        Log.i("Login Activity", "Hello from shared module: " + (Greeting().greet()))
   
        // ...
    }
    ```
5. 按照 IDE 的提示导入缺少的类。
6. 在工具栏中，点击运行配置下拉菜单旁的调试图标：

   ![调试列表中选定的应用](app-list-android.png){width="300"}

7. 在 **Logcat** 工具窗口中搜索日志中的“Hello”，即可找到
   来自共享模块的问候语：

   ![来自共享模块的问候语](shared-module-greeting.png){width="700"}

### 让业务逻辑支持跨平台 {id=make-the-business-logic-cross-platform}

现在，你可以将业务逻辑代码提取到 Kotlin Multiplatform 共享模块的 `commonMain` 源码集中，让 Android 和 iOS 都能使用这些代码。

1. 将 `app` 目录中包含业务逻辑代码的 `com.jetbrains.simplelogin.androidapp.data` 包移到
   `shared/src/commonMain` 目录中的 `com.jetbrains.simplelogin.shared` 包下。

   ![拖放包含业务逻辑代码的包](moving-business-logic.png){width=300}

2. 当 Android Studio 询问要执行什么操作时，选择移动包，然后确认重构。

   ![重构业务逻辑包](refactor-business-logic-package.png){width=300}

3. 忽略所有关于代码依赖特定平台的警告，点击 **Refactor Anyway**。

   ![关于代码依赖特定平台的警告](warnings-android-specific-code.png){width=450}

4. 将 Android 专属代码替换为跨平台 Kotlin 代码，或通过
   [预期声明和实际声明](multiplatform-connect-to-apis.md)接入 Android 专属 API，从通用代码中移除 Android 专属代码。具体方法见下面两节。

   #### 将 Android 专属代码替换为跨平台代码 {id=replace-android-specific-code-with-cross-platform-code initial-collapse-state="collapsed" collapsible="true"}
   
   为了让代码在 Android 和 iOS 上都能正常运行，请将刚刚移动的 `data` 目录中的 JVM 依赖项尽可能替换为 Kotlin 多平台依赖项。

   1. 在 `LoginDataValidator` 类中，将 `android.util` 包中的 `Patterns` 类替换为
      用于验证电子邮件地址的 Kotlin 正则表达式：
   
       ```kotlin
       // Before
       private fun isEmailValid(email: String) = Patterns.EMAIL_ADDRESS.matcher(email).matches()
       ```
   
       ```kotlin
       // After
       private fun isEmailValid(email: String) = emailRegex.matches(email)
       
       companion object {
           private val emailRegex = 
               ("[a-zA-Z0-9\\+\\.\\_\\%\\-\\+]{1,256}" +
                   "\\@" +
                   "[a-zA-Z0-9][a-zA-Z0-9\\-]{0,64}" +
                   "(" +
                   "\\." +
                   "[a-zA-Z0-9][a-zA-Z0-9\\-]{0,25}" +
                   ")+").toRegex()
       }
       ```
   
   2. 移除 `Patterns` 类的导入指令：
   
       ```kotlin
       import android.util.Patterns
       ```

   3. 在 `LoginDataSource` 类的 `login()` 函数中，将 `IOException` 替换为 `RuntimeException`。
      通用源码集无法使用 `java.io.IOException`。

          ```kotlin
          // Before
          return Result.Error(IOException("Error logging in", e))
          ```

          ```kotlin
          // After
          return Result.Error(RuntimeException("Error logging in", e))
          ```

   4. 同样移除 `IOException` 的导入指令：

       ```kotlin
       import java.io.IOException
       ```

   #### 为各平台分别实现 UUID 生成逻辑 {id=implement-platform-specific-uuid-generation initial-collapse-state="collapsed" collapsible="true"}
   
   在 `LoginDataSource` 类中，`fakeUser` 的通用唯一标识符（UUID）是通过 `java.util.UUID` 类生成的，但该类在 iOS 上不可用。
   
   ```kotlin
   val fakeUser = LoggedInUser(java.util.UUID.randomUUID().toString(), "Jane Doe")
   ```
   
   虽然 Kotlin 标准库提供了[用于生成 UUID 的类](https://kotlinlang.org/docs/uuids.html)，但这里我们将练习如何使用各平台的专属功能来生成 UUID。
   
   在共享代码中为 `randomUUID()` 函数提供 `expect` 声明，并在 Android 和 iOS 对应的源码集中分别提供 `actual` 实现。你也可以进一步了解如何[接入平台专属 API](multiplatform-connect-to-apis.md)。
   
   1. 将 `login()` 函数中的 `java.util.UUID.randomUUID()` 调用改为 `randomUUID()` 调用。
       接下来，你将分别为两个平台实现该函数：
   
       ```kotlin
       val fakeUser = LoggedInUser(randomUUID(), "Jane Doe")
       ```
   
   2. 在 `shared/src/commonMain` 目录的 `com.jetbrains.simplelogin.shared` 包中新建 `Utils.kt` 文件，
      提供 `expect` 声明：
   
       ```kotlin
       package com.jetbrains.simplelogin.shared
       
       expect fun randomUUID(): String
       ```
   
   3. 在 `shared/src/androidMain` 目录的 `com.jetbrains.simplelogin.shared` 包中新建 `Utils.android.kt` 文件，
      为 `randomUUID()` 提供 Android 平台的 `actual` 实现：
   
       ```kotlin
       package com.jetbrains.simplelogin.shared
       
       import java.util.*
      
       actual fun randomUUID() = UUID.randomUUID().toString()
       ```
   
   4. 在 `shared/src/iosMain` 目录的 `com.jetbrains.simplelogin.shared` 包中新建 `Utils.ios.kt` 文件，
      为 `randomUUID()` 提供 iOS 平台的 `actual` 实现：
   
       ```kotlin
       package com.jetbrains.simplelogin.shared
       
       import platform.Foundation.NSUUID
      
       actual fun randomUUID(): String = NSUUID().UUIDString()
       ```
   
   5. 在 `shared/src/commonMain` 目录下的 `LoginDataSource.kt` 文件中
      导入 `randomUUID` 函数：
   
      ```kotlin
      import com.jetbrains.simplelogin.shared.randomUUID
      ```
   
现在，Kotlin 会在 Android 和 iOS 上使用各自平台的 UUID 实现。

### 在 Android 上运行跨平台应用 {id=run-your-cross-platform-application-on-android}

执行 `app` 运行配置，确认 Android 应用仍能像之前一样正常工作。

![Android 登录应用](android-login.png){width=300}

## 让跨平台应用在 iOS 上运行 {id=make-your-cross-platform-application-work-on-ios}

将 Android 应用改造为跨平台应用后，就可以创建 iOS 应用，并在其中复用共享业务逻辑。

1. [在 Xcode 中创建 iOS 项目](#create-an-ios-project-in-xcode)
2. [配置 iOS 项目以使用 KMP 框架](#configure-the-ios-project-to-use-a-kmp-framework)
3. [在 Android Studio 中设置 iOS 运行配置](#set-up-an-ios-run-configuration-in-android-studio)
4. [在 iOS 项目中使用共享模块](#use-the-shared-module-in-the-ios-project)

### 在 Xcode 中创建 iOS 项目 {id=create-an-ios-project-in-xcode}

1. 在 Xcode 中，点击 **File** | **New** | **Project**。
2. 在对话框中切换到 **iOS** 选项卡：

   ![iOS 项目模板](ios-project-wizard-1.png){width=700}

3. 选择 **App** 模板，然后点击 **Next**。

4. 将产品名称设为“simpleLoginIOS”，然后点击 **Next**。

   ![iOS 项目设置](ios-project-wizard-2.png){width=700}

5. 将存放跨平台应用的目录选作项目位置，
   例如 `kmp-integration-sample`。

    在 Android Studio 中，你会看到以下结构：
    
    ![Android Studio 中的 iOS 项目](ios-project-in-as.png){width=194}

6. 为了与跨平台项目中其他顶层目录的命名保持一致，
   请关闭 Xcode，然后将 `simpleLoginIOS` 目录重命名为 `iosApp`。

   > 如果在 Xcode 打开时重命名文件夹，你会收到警告，并且可能损坏项目。
   >
   {style="warning"}

   ![Android Studio 中重命名后的 iOS 项目目录](ios-directory-renamed-in-as.png){width=194}

### 配置 iOS 项目以使用 KMP 框架 {id=configure-the-ios-project-to-use-a-kmp-framework}

你可以将 iOS 应用与 Kotlin Multiplatform 构建的框架直接集成。

> 有关 SwiftPM 和 CocoaPods 等其他集成方式，请参阅 [iOS 集成方式概述](multiplatform-ios-integration-overview.md)。
> 
{style="note"}

1. 在 Android Studio 中，右键点击 `iosApp/simpleLoginIOS.xcodeproj` 目录，选择
   **Open In** | **Open In Associated Application**，用 Xcode 打开 iOS 项目。
2. 在 Xcode 的 **Project** 导航器中点击项目名称，打开 iOS 项目设置。

3. 在左侧 **Targets** 区域选择 **simpleLoginIOS**，然后点击 **Build Phases** 选项卡。

4. 点击 **+** 图标，选择 **New Run Script Phase**。

    ![添加运行脚本阶段](xcode-run-script-phase-1.png){width=700}

5. 在运行脚本字段中粘贴以下脚本：

    ```bash
    if [ "YES" = "$OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED" ]; then
        echo "Skipping Gradle build task invocation due to OVERRIDE_KOTLIN_BUILD_IDE_SUPPORTED environment variable set to \"YES\""
        exit 0
    fi
    cd "$SRCROOT/.."
    ./gradlew :shared:embedAndSignAppleFrameworkForXcode
    ```

6. 取消勾选 **Based on dependency analysis**。
   这样可以确保 Xcode 在每次构建时都运行脚本，且不会每次都警告缺少输出依赖项。

   ![添加脚本](xcode-run-script-phase-2.png){width=700}

7. 将 **Run Script** 阶段上移到 **Compile Sources** 阶段之前：

   ![移动 Run Script 阶段](xcode-run-script-phase-3.png){width=700}

8. 在 **Build Settings** 选项卡的 **Build Options** 下，禁用 **User Script Sandboxing** 选项：

   ![用户脚本沙盒设置](disable-sandboxing-in-xcode-project-settings.png){width=700}

   > 如果使用了默认的 `Debug` 和 `Release` 以外的自定义构建配置，请在 **Build Settings**
   > 选项卡的 **User-Defined** 下添加 `KOTLIN_FRAMEWORK_BUILD_TYPE` 设置，并将其设为 `Debug` 或 `Release`。
   >
   {style="note"}

9. 在 **Info** 选项卡中添加自定义属性 `CADisableMinimumFrameDurationOnPhone`，将其设为 `YES`，
   以便在 iOS 上启用高刷新率。

10. 在 **Signing & Capabilities** 选项卡中选择你的开发团队。如果还没有团队，请先创建一个。
    这样就可以为 KMP 模块生成的 `shared` 框架签名。

    在这里还要确保 **Bundle Identifier** 的值唯一，否则 Xcode 可能构建失败。

11. 在 Xcode 中构建项目（在主菜单中选择 **Product** | **Build**）。
    如果配置正确，项目应该能成功构建。可以放心忽略“build phase will be run during every build”警告。
   
    > 如果你在禁用 **User Script Sandboxing** 选项之前就构建过项目，构建可能会失败。
    > 这是因为 Gradle 守护进程可能仍在沙盒中运行，需要重启。
    > 再次构建项目前，先在项目目录（本例中为 `kmp-integration-sample`）中运行以下命令，以停止守护进程：
    > 
    > ```shell
    > ./gradlew --stop
    > ```
    > 
    {style="note"}

### 在 Android Studio 中设置 iOS 运行配置 {id=set-up-an-ios-run-configuration-in-android-studio}

确认 Xcode 配置正确后，返回 Android Studio：

1. 在主菜单中选择 **File | Sync Project with Gradle Files**。
   等待 Gradle 同步完成。

   Android Studio 会自动生成名为 **simpleLoginIOS** 的运行配置，并将 `iosApp` 目录标记为已关联的 Xcode 项目。

2. 在运行配置列表中选择 **simpleLoginIOS**。
   选择一个 iOS 模拟器，然后点击 **Run**，验证 iOS 运行配置是否正常工作。

   ![运行配置列表中的 iOS 运行配置](ios-run-configuration-simplelogin.png)

### 在 iOS 项目中使用共享模块 {id=use-the-shared-module-in-the-ios-project}

`shared/build.gradle.kts` 文件将每个 iOS 目标的 `binaries.framework.baseName` 属性都设为 `sharedKit`。这就是 Kotlin Multiplatform 为 iOS 应用构建的框架名称。

要测试集成效果，请在 Swift 代码中调用通用代码：

1. 在 Android Studio 中打开 `iosApp/simpleLoginIOS/ContentView.swift` 文件并导入框架：

   ```swift
   import sharedKit
   ```

2. 为了验证框架是否已正确接入，请更新 `ContentView` 结构体的代码，
   使用 `shared` 模块中的 `greet()` 函数：

   ```swift
   struct ContentView: View {
       var body: some View {
           Text(Greeting().greet())
           .padding()
       }
   }
   ```

3. 使用 Android Studio 中的 iOS 运行配置运行应用，查看结果：

   ![来自共享模块的问候语](xcode-iphone-hello.png){width=300}

4. 再次更新 `ContentView.swift` 文件中的代码，使用共享模块中的业务逻辑渲染应用界面：

   ```kotlin
   ```
   {src="android-ios-tutorial/ContentView.swift" initial-collapse-state="collapsed" collapsible="true"}

5. 在 `simpleLoginIOSApp.swift` 文件中导入 `sharedKit` 模块，并为 `ContentView()` 函数指定实参：

    ```swift
    import SwiftUI
    import sharedKit
    
    @main
    struct SimpleLoginIOSApp: App {
        var body: some Scene {
            WindowGroup {
                ContentView(viewModel: .init(loginRepository: LoginRepository(dataSource: LoginDataSource()), loginValidator: LoginDataValidator()))
            }
        }
    }
    ```

6. 再次执行 iOS 运行配置，确认 iOS 应用显示了登录表单。
7. 输入用户名“Jane”和密码“password”。
8. 由于你[之前已完成集成配置](#configure-the-ios-project-to-use-a-kmp-framework)，
    iOS 应用会使用通用代码验证输入：

   ![简单的登录应用](xcode-iphone-login.png){width=300}

## 查看效果：只需在一处更新逻辑 {id=enjoy-the-results-update-the-logic-only-once}

现在，应用已经支持跨平台。只需更新 `shared` 模块中的业务逻辑，就能在 Android 和 iOS 上看到效果。

1. 修改用户密码的验证逻辑，将“password”视为无效密码。
    为此，请更新 `LoginDataValidator` 类的 `checkPassword()` 函数。要快速找到该类，请连按两次 <shortcut>Shift</shortcut>，粘贴类名，再切换到 **Classes** 选项卡：

   ```kotlin
   package com.jetbrains.simplelogin.shared.data
   
   class LoginDataValidator {
   //...
       fun checkPassword(password: String): Result {
           return when {
               password.length < 5 -> Result.Error("Password must be >5 characters")
               password.lowercase() == "password" -> Result.Error("Password shouldn't be \"password\"")
               else -> Result.Success
           }
       }
   //...
   }
   ```

2. 在 Android Studio 中分别运行 iOS 和 Android 应用，查看更改效果。
   在 iOS 上，轻点红色警告三角形即可查看错误消息：

   ![Android 和 iOS 应用中的密码错误提示](android-iphone-password-error.png){width=600}

你可以查看[本教程的最终代码](https://github.com/Kotlin/kmp-integration-sample/tree/final)。

## 还可以共享哪些代码？ {id=what-else-to-share}

除了已经共享的业务逻辑，你还可以选择共享应用中其他层的代码。例如，[Android 应用](https://github.com/Kotlin/kmp-integration-sample/blob/final/app/src/main/java/com/jetbrains/simplelogin/androidapp/ui/login/LoginViewModel.kt)和 [iOS 应用](https://github.com/Kotlin/kmp-integration-sample/blob/final/iosApp/SimpleLoginIOS/ContentView.swift#L84)的 `ViewModel` 类代码几乎相同。如果两个移动应用需要使用相同的表示层，就可以共享这些代码。

## 下一步 {id=what-s-next}

将 Android 应用改造为跨平台应用后，你还可以：

* [添加对多平台库的依赖](multiplatform-add-dependencies.md)
* [添加 Android 依赖项](multiplatform-android-dependencies.md)
* [添加 iOS 依赖项](multiplatform-ios-dependencies.md)

你可以使用 Compose Multiplatform 为所有平台创建统一的界面：

* [了解 Compose Multiplatform 和 Jetpack Compose](compose-multiplatform-and-jetpack-compose.md)
* [探索可用的 Compose Multiplatform 资源](compose-multiplatform-resources.md)
* [创建共享逻辑和界面的应用](compose-multiplatform-new-project.md)

你也可以查看以下社区资源：

* [视频：如何将 Android 项目迁移到 Kotlin Multiplatform](https://www.youtube.com/watch?v=vb-Pt8SdfEE&t=1s)
* [视频：让 Kotlin JVM 代码为 Kotlin Multiplatform 做好准备的三种方法](https://www.youtube.com/watch?v=X6ckI1JWjqo)
