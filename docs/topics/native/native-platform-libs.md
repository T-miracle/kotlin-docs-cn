[//]: # (title: 平台库)

为了访问操作系统的原生服务，Kotlin/Native 发行版为每个目标平台提供了一组预构建的专用库，称为 _平台库_。

平台库中的包默认可用，无需指定额外的链接选项。Kotlin/Native 编译器会自动检测代码使用了哪些平台库，并链接所需的库。

不过，编译器发行版中的平台库只是原生库的封装和绑定。因此，你还需要在本机安装原生库本身（`.so`、`.a`、`.dylib`、`.dll` 等文件）。

## POSIX 绑定 {id="posix-bindings"}

Kotlin 为所有基于 UNIX 和 Windows 的目标平台（包括 Android 和 iOS）提供 POSIX 平台库。这些库提供了对各平台遵循[POSIX 标准](https://en.wikipedia.org/wiki/POSIX)的实现的绑定。

要使用此库，请在项目中导入相应的包。

```kotlin
import platform.posix.*
```

> 由于各个平台的 POSIX 实现存在差异，`platform.posix` 包中的内容也有所不同。
>
{style="note"}

可以通过以下链接查看各个受支持平台的 `posix.def` 文件。

* [iOS](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/platformLibs/src/platform/ios/posix.def)
* [macOS](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/platformLibs/src/platform/osx/posix.def)
* [tvOS](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/platformLibs/src/platform/tvos/posix.def)
* [watchOS](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/platformLibs/src/platform/watchos/posix.def)
* [Linux](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/platformLibs/src/platform/linux/posix.def)
* [Windows (MinGW)](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/platformLibs/src/platform/mingw/posix.def)
* [Android](https://github.com/JetBrains/kotlin/tree/master/kotlin-native/platformLibs/src/platform/android/posix.def)

[WebAssembly](wasm-overview.md) 目标平台不提供 POSIX 平台库。

## 常用原生库 {id="popular-native-libraries"}

Kotlin/Native 为不同平台上的常用原生库提供了绑定，例如 OpenGL、zlib 和 Foundation。

在 Apple 平台上，Kotlin/Native 还包含 `objc` 库，用于[与 Objective-C API 互操作](native-objc-interop.md)。

可以根据安装方式，按以下步骤在编译器发行版中查看各个 Kotlin/Native 目标平台可用的原生库。

* 如果[安装了独立的 Kotlin/Native 编译器](native-get-started.md#download-and-install-the-compiler)：

  1. 打开解压后的编译器发行版目录，例如 `kotlin-native-prebuilt-macos-aarch64-2.1.0`。
  2. 进入 `klib/platform` 目录。
  3. 选择对应目标平台的文件夹。

* 如果使用 IDE 中的 Kotlin 插件（IntelliJ IDEA 和 Android Studio 均自带此插件）：

  1. 在命令行工具中执行以下命令，进入 `.konan` 文件夹。

     <tabs>
     <tab title="macOS 和 Linux">

     ```none
     ~/.konan/
     ```

     </tab>
     <tab title="Windows">

     ```none
     %\USERPROFILE%\.konan
     ```

     </tab>
     </tabs>

  2. 打开 Kotlin/Native 编译器发行版目录，例如 `kotlin-native-prebuilt-macos-aarch64-2.1.0`。
  3. 进入 `klib/platform` 目录。
  4. 选择对应目标平台的文件夹。

> 要查看各个受支持平台库的定义文件，请在编译器发行版中进入 `konan/platformDef` 目录，再选择所需的目标平台。
> 
{style="tip"}

## 后续步骤 {id="what-s-next"}

[深入了解与 Swift/Objective-C 的互操作](native-objc-interop.md)
