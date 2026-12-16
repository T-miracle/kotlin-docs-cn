[//]: # (title: 添加 iOS 依赖项)

在 Kotlin Multiplatform 项目中，你可以直接使用以预构建库形式提供的 Apple SDK 依赖项（如 Foundation 和 Core Bluetooth），无需额外配置。

你也可以在 iOS 源码集中复用 iOS 生态系统的其他库和框架。Kotlin 支持与 Objective-C 依赖项互操作，也支持与通过 `@objc` 特性将 API 导出到 Objective-C 的 Swift 依赖项互操作。目前尚不支持纯 Swift 依赖项。

在 Kotlin Multiplatform 项目中，可以使用 [cinterop 工具](#with-cinterop)或 [CocoaPods 依赖管理器](#with-cocoapods)管理 iOS 依赖项（不支持纯 Swift Pod）。

### 使用 cinterop {id=with-cinterop}

你可以使用 cinterop 工具为 Objective-C 或 Swift 声明创建 Kotlin 绑定，以便在 Kotlin 代码中调用它们。

添加[库](#add-a-library)与[框架](#add-a-framework)的步骤略有不同，但基本流程如下：

1. 下载依赖项。
2. 构建依赖项，获取二进制文件。
3. 创建专用的 `.def` [定义文件](https://kotlinlang.org/docs/native-definition-file.html)，向 cinterop 描述该依赖项。
4. 调整构建脚本，使其在构建过程中生成绑定。

#### 添加库 {id=add-a-library}

1. 下载库的源码，将其存放在项目可以引用的位置。
2. 构建库（库作者通常会提供构建指南），获取二进制文件的路径。
3. 在项目中创建 `.def` 文件，例如 `DateTools.def`。
4. 在文件首行添加 `language = Objective-C`。如果要使用纯 C 依赖项，请省略
   language 属性。
5. 设置以下两个必填属性：

    * `headers` 指定 cinterop 要处理哪些头文件。
    * `package` 指定生成的声明应放入哪个包中。

   例如：

    ```none
    headers = DateTools.h
    package = DateTools
    ```

6. 在构建脚本中添加与此库互操作的配置：

    * 传入 `.def` 文件的路径。如果 `.def` 文件与 cinterop 配置同名，
      且位于 `src/nativeInterop/cinterop/` 目录中，则可以省略路径。
    * 使用 `includeDirs` 选项指定 cinterop 查找头文件的位置。
    * 配置对库的二进制文件的链接。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    kotlin {
        iosArm64() {
            compilations.getByName("main") {
                val DateTools by cinterops.creating {
                    // Path to the .def file
                    definitionFile.set(project.file("src/nativeInterop/cinterop/DateTools.def"))

                    // Directories for header search (an analogue of the -I<path> compiler option)
                    includeDirs("include/this/directory", "path/to/another/directory")
                }
                val anotherInterop by cinterops.creating { /* ... */ }
            }

            binaries.all {
                // Linker options required to link to the library.
                linkerOpts("-L/path/to/library/binaries", "-lbinaryname")
            }
        }
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    kotlin {
        iosArm64 {
            compilations.main {
                cinterops {
                    DateTools {
                        // Path to the .def file
                        definitionFile = project.file("src/nativeInterop/cinterop/DateTools.def")

                        // Directories for header search (an analogue of the -I<path> compiler option)
                        includeDirs("include/this/directory", "path/to/another/directory")
                    }
                    anotherInterop { /* ... */ }
                }
            }

            binaries.all {
                // Linker options required to link to the library.
                linkerOpts "-L/path/to/library/binaries", "-lbinaryname"
            }
        }
    }
    ```

    </tab>
    </tabs>

7. 构建项目。

现在，你可以在 Kotlin 代码中使用此依赖项。为此，请导入 `.def` 文件的 `package` 属性中指定的包。对于上面的示例，导入方式如下：

```kotlin
import DateTools.*
```

> 查看[使用 cinterop 工具和 libcurl 库](https://github.com/Kotlin/kotlin-hands-on-intro-kotlin-native)的示例项目。
>
{style="tip"}

#### 添加框架 {id=add-a-framework}

1. 下载框架的源码，将其存放在项目可以引用的位置。
2. 构建框架（框架作者通常会提供构建指南），获取二进制文件的路径。
3. 在项目中创建 `.def` 文件，例如 `MyFramework.def`。
4. 在文件首行添加 `language = Objective-C`。如果要使用纯 C 依赖项，请省略
   language 属性。
5. 设置以下两个必填属性：

    * `modules`：cinterop 要处理的框架名称。
    * `package`：用于存放这些声明的包名。

    例如：
    
    ```none
    modules = MyFramework
    package = MyFramework
    ```

6. 在构建脚本中添加与该框架互操作的配置：

    * 传入 .def 文件的路径。如果 `.def` 文件与 cinterop 配置同名，
      且位于 `src/nativeInterop/cinterop/` 目录中，则可以省略路径。
    * 使用 `-framework` 选项将框架名传给编译器和链接器。使用 `-F` 选项将框架源码
      和二进制文件的路径传给编译器和链接器。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    kotlin {
        iosArm64() {
            compilations.getByName("main") {
                val DateTools by cinterops.creating {
                    // Path to the .def file
                    definitionFile.set(project.file("src/nativeInterop/cinterop/DateTools.def"))

                    compilerOpts("-framework", "MyFramework", "-F/path/to/framework/")
                }
                val anotherInterop by cinterops.creating { /* ... */ }
            }

            binaries.all {
                // Tell the linker where the framework is located.
                linkerOpts("-framework", "MyFramework", "-F/path/to/framework/")
            }
       }
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    kotlin {
        iosArm64 {
            compilations.main {
                cinterops {
                    DateTools {
                        // Path to the .def file
                        definitionFile = project.file("src/nativeInterop/cinterop/MyFramework.def")

                        compilerOpts("-framework", "MyFramework", "-F/path/to/framework/")
                    }
                    anotherInterop { /* ... */ }
                }
            }

            binaries.all {
                // Tell the linker where the framework is located.
                linkerOpts("-framework", "MyFramework", "-F/path/to/framework/")
            }
        }
    }
    ```

    </tab>
    </tabs>

7. 构建项目。

现在，你可以在 Kotlin 代码中使用此依赖项。为此，请导入 `.def` 文件的 package 属性中指定的包。对于上面的示例，导入方式如下：

```kotlin
import MyFramework.*
```

详细了解 [Swift/Objective-C 互操作](https://kotlinlang.org/docs/native-objc-interop.html)和[如何在 Gradle 中配置 cinterop](multiplatform-dsl-reference.md#cinterops)。

### 使用 CocoaPods {id=with-cocoapods}

1. 完成 [CocoaPods 集成的初始配置](multiplatform-cocoapods-overview.md#set-up-an-environment-to-work-with-cocoapods)。
2. 在项目的 `build.gradle(.kts)` 中调用 `pod()` 函数，
   添加对 CocoaPods 仓库中所需 Pod 库的依赖。

    <tabs group="build-script">
    <tab title="Kotlin" group-key="kotlin">

    ```kotlin
    kotlin {
        cocoapods {
            version = "2.0"
            //..
            pod("SDWebImage") {
                version = "5.20.0"
            }
        }
    }
    ```

    </tab>
    <tab title="Groovy" group-key="groovy">

    ```groovy
    kotlin {
        cocoapods {
            version = '2.0'
            //..
            pod('SDWebImage') {
                version = '5.20.0'
            }
        }
    }
    ```

    </tab>
    </tabs>

   可以通过以下方式添加对 Pod 库的依赖：

   * [从 CocoaPods 仓库添加](multiplatform-cocoapods-libraries.md#from-the-cocoapods-repository)
   * [添加对本地库的依赖](multiplatform-cocoapods-libraries.md#on-a-locally-stored-library)
   * [从自定义 Git 仓库添加](multiplatform-cocoapods-libraries.md#from-a-custom-git-repository)
   * [从自定义 Podspec 仓库添加](multiplatform-cocoapods-libraries.md#from-a-custom-podspec-repository)
   * [使用自定义 cinterop 选项](multiplatform-cocoapods-libraries.md#with-custom-cinterop-options)

3. 在 IntelliJ IDEA 中选择 **Build** | **Reload All Gradle Projects**（在 Android Studio 中选择 **File** | **Sync Project with Gradle Files**），
   重新导入项目。

要在 Kotlin 代码中使用该依赖项，请导入 `cocoapods.<library-name>` 包。对于上面的示例，导入方式如下：

```kotlin
import cocoapods.SDWebImage.*
```

> * 查看演示[如何在 Kotlin 项目中配置不同 Pod 依赖项](https://github.com/Kotlin/kmp-with-cocoapods-multitarget-xcode-sample)的示例项目。
> * 查看[包含多个目标的 Xcode 项目依赖 Kotlin 库](https://github.com/Kotlin/kmp-with-cocoapods-multitarget-xcode-sample)的示例项目。
> 
{style="tip"}

## 下一步 {id=what-s-next}

查看有关在多平台项目中添加依赖项的其他资源，详细了解：

* [接入平台库](https://kotlinlang.org/docs/native-platform-libs.html)
* [添加对多平台库或其他多平台项目的依赖](multiplatform-add-dependencies.md)
* [添加 Android 依赖项](multiplatform-android-dependencies.md)
