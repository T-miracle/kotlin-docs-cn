[//]: # (title: 定义文件)


Kotlin/Native 允许你在 Kotlin 代码中调用 C 和 Objective-C 库的功能。专用工具 cinterop 会处理这些库并生成相应的 Kotlin 绑定，让你可以像调用普通 Kotlin 方法一样调用库中的方法。

要生成这些绑定，每个库都需要一个定义文件，文件名通常与库名相同。这个属性文件详细说明了如何使用该库。查看完整的[可用属性列表](#properties)。

开发项目时的一般流程如下。

1. 创建一个 `.def` 文件，描述要在绑定中包含的内容。
2. 在你的 Kotlin 代码中使用生成的绑定。
3. 运行 Kotlin/Native 编译器以生成最终的可执行文件。

## 创建并配置定义文件 {id=create-and-configure-a-definition-file}

下面以 C 库为例，创建定义文件并生成绑定。

1. 在你的 IDE 中，选中 `src` 文件夹并通过 **File | New | Directory** 创建一个新目录。
2. 将新目录命名为 `nativeInterop/cinterop`。
   
   这是 `.def` 文件的默认存放位置。要使用其他位置，可以在 `build.gradle.kts` 文件中覆盖此设置。
3. 选中新建的子文件夹，并通过 **File | New | File** 创建一个 `png.def` 文件。
4. 添加必要的属性：

   ```none
   headers = png.h
   headerFilter = png.h
   package = png
   
   compilerOpts.linux = -I/usr/include -I/usr/include/x86_64-linux-gnu
   linkerOpts.osx = -L/opt/local/lib -L/usr/local/opt/png/lib -lpng
   linkerOpts.linux = -L/usr/lib/x86_64-linux-gnu -lpng
   ```

   * `headers` 列出需要为其生成 Kotlin 存根的头文件。可以指定多个文件，用空格分隔。本例中只有 `png.h`。请确保在指定路径（本例为 `/usr/include/png`）下可以找到引用的文件。
   * `headerFilter` 指定实际要包含的头文件。在 C 中，使用 `#include` 指令引用其他文件时，也会一并引入被引用文件所包含的头文件。如果不需要全部引入，可以设置此参数，[使用 glob 模式](https://en.wikipedia.org/wiki/Glob_(programming)进行筛选。

     如果不想将外部依赖项（例如系统头文件 `stdint.h`）引入互操作库，可以使用 `headerFilter`。它还可以帮助减小库的体积，并解决系统与 Kotlin/Native 提供的编译环境之间可能存在的冲突。

   * 要针对特定平台调整行为，可以使用 `compilerOpts.osx` 或 `compilerOpts.linux` 等形式为选项指定平台专用值。本例使用后缀 `.osx` 和 `.linux` 分别指定 macOS 和 Linux 的设置。也可以省略后缀（如 `linkerOpts=`），使配置适用于所有平台。

5. 要生成绑定，请单击通知中的 **Sync Now**（立即同步），同步 Gradle 文件。

   ![同步 Gradle 文件](gradle-sync.png)

绑定生成后，可以在 IDE 中通过这些绑定查看原生库的 API。

> 你也可以使用命令行中的 [cinterop 工具](#generate-bindings-using-command-line) 来配置绑定生成。
>
{style="tip"}

## 属性 {id=properties}

下表列出了定义文件中可用的全部属性。它们可以控制生成的二进制文件包含哪些内容。详情请参阅下方对应章节。

| **属性** | **说明** |
|---|---|
| [`headers`](#import-headers) | 需要包含在绑定中的库头文件列表。 |
| [`modules`](#import-modules) | 需要包含在绑定中的 Objective-C 库的 Clang 模块列表。 |
| `language` | 指定语言。默认为 C，必要时可改为 `Objective-C`。 |
| [`compilerOpts`](#pass-compiler-and-linker-options) | cinterop 工具传给 C 编译器的编译选项。 |
| [`linkerOpts`](#pass-compiler-and-linker-options) | cinterop 工具传给链接器的链接选项。 |
| [`excludedFunctions`](#ignore-specific-functions) | 应忽略的函数名列表，名称之间以空格分隔。 |
| [`staticLibraries`](#include-a-static-library) | [实验性功能](components-stability.md#stability-levels-explained)。将静态库包含在 `.klib` 中。 |
| [`libraryPaths`](#include-a-static-library) | [实验性功能](components-stability.md#stability-levels-explained)。用空格分隔的目录列表。cinterop 工具在这些目录中查找要包含在 `.klib` 中的库。 |
| [`package`](#set-the-package-name) | 生成的 Kotlin API 的包名前缀。 |
| [`headerFilter`](#filter-headers-by-globs) | 使用 glob 模式筛选头文件，导入库时只包含匹配的头文件。 |
| [`excludeFilter`](#exclude-headers) | 导入库时排除指定的头文件，优先级高于 `headerFilter`。 |
| [`strictEnums`](#configure-enums-generation) | 应生成为[Kotlin 枚举](enum-classes.md)的枚举列表，各项以空格分隔。 |
| [`nonStrictEnums`](#configure-enums-generation) | 应生成为整数值的枚举列表，各项以空格分隔。 |
| [`noStringConversion`](#set-up-string-conversion) | 用空格分隔的函数列表。这些函数的 `const char*` 形参不会自动转换为 Kotlin 的 `String` 类型。 |
| `allowedOverloadsForCFunctions` | 默认假定 C 函数名唯一。如果存在多个同名函数，只会选择其中一个。可以在 `allowedOverloadsForCFunctions` 中指定允许重载的函数，改变这一行为。 |
| [`disableDesignatedInitializerChecks`](#allow-calling-a-non-designated-initializer) | 停用编译器检查，允许通过 `super()` 调用 Objective-C 的非指定初始化器。 |
| [`foreignExceptionMode`](#handle-objective-c-exceptions) | 将 Objective-C 代码抛出的异常包装为 Kotlin 的 `ForeignException` 异常。 |
| [`userSetupHint`](#help-resolve-linker-errors) | 添加自定义消息，例如帮助用户解决链接器错误。 |

<!-- | `excludedMacros`                                                                    |                                                                                                                                                                                                                          |
| `objcClassesIncludingCategories`                                                    |                                                                                                                                                                                                                          | -->

除了属性列表外，你还可以在定义文件中包含[自定义声明](#add-custom-declarations)。

### 导入头文件 {id=import-headers}

如果 C 库没有 Clang 模块，而是由一组头文件组成，可以使用 `headers` 属性指定要导入的头文件：

```none
headers = curl/curl.h
```

#### 使用 glob 模式过滤头文件 {id=filter-headers-by-globs}

可以在 `.def` 文件中通过 `headerFilter` 属性指定 glob 模式，筛选头文件。只要头文件匹配其中任意一个模式，它的声明就会包含在绑定中。

这些 glob 模式匹配的是头文件相对于相应包含目录的路径，例如 `time.h` 或 `curl/curl.h`。因此，如果通常通过 `#include <SomeLibrary/Header.h>` 引入库，可以使用以下过滤器筛选头文件。

```none
headerFilter = SomeLibrary/**
```

如果未设置 `headerFilter`，则会包含所有头文件。建议设置 `headerFilter`，并尽可能精确地指定 glob 模式，让生成的库只包含必要的声明。这有助于避免升级 Kotlin 或开发工具时出现问题。

#### 排除头文件 {id=exclude-headers}

要排除特定头文件，可以使用 `excludeFilter` 属性。指定头文件中的声明不会包含在绑定中，因此可以排除冗余或存在问题的头文件，提高编译效率。

```none
excludeFilter = SomeLibrary/time.h
```

> 若同一头文件同时被 `headerFilter` 包含又被 `excludeFilter` 排除，则该头文件最终不会包含在绑定中。
>
{style="note"}

### 导入模块 {id=import-modules}

若 Objective-C 库包含 Clang 模块，可使用 `modules` 属性指定要导入的模块：

```none
modules = UIKit
```

### 设置包名 {id="set-the-package-name"}

使用 `package` 属性为生成的 Kotlin API 指定包名前缀。

```none
package = png
```

如果未指定此属性，编译器会在根包中生成声明。

> `kotlin` 和 `kotlinx.cinterop` 是保留名称，不能用作包名前缀。
>
{style="note"}

### 传递编译器和链接器选项 {id=pass-compiler-and-linker-options}

使用 `compilerOpts` 属性向负责分析头文件的底层 C 编译器传递选项。使用 `linkerOpts` 属性向负责链接最终可执行文件的链接器传递选项。例如：

```none
compilerOpts = -DFOO=bar
linkerOpts = -lpng
```

你也可以指定仅适用于特定目标的选项：

```none
compilerOpts = -DBAR=bar
compilerOpts.linux_x64 = -DFOO=foo1
compilerOpts.macos_x64 = -DFOO=foo2
```

在此配置下，Linux 上会使用 `-DBAR=bar -DFOO=foo1` 分析头文件，而 macOS 上会使用 `-DBAR=bar -DFOO=foo2`。  
请注意，任何定义文件选项都可以同时包含通用部分和平台特定部分。

### 忽略特定函数 {id=ignore-specific-functions}

使用 `excludedFunctions` 属性指定要忽略的函数名。如果头文件中声明的某些函数不一定可调用，而工具很难或无法自动判断它们是否可用，这个属性就很有用。也可以用它绕过互操作机制本身的缺陷。

### 包含静态库 {id=include-a-static-library}

<primary-label ref="experimental-general"/>

有时，直接随产品分发静态库更方便，这样就不必假定用户环境中已安装该库。要在 `.klib` 中包含静态库，请使用 `staticLibraries` 和 `libraryPaths` 属性。

```none
headers = foo.h
staticLibraries = libfoo.a
libraryPaths = /opt/local/lib /usr/local/opt/curl/lib
```

在上述配置下，cinterop 工具会在 `/opt/local/lib` 和 `/usr/local/opt/curl/lib` 中查找 `libfoo.a`。如果找到，就将该库的二进制文件包含在 `.klib` 中。

程序使用这样的 `.klib` 时，静态库会自动链接。

### 配置枚举生成方式 {id=configure-enums-generation}

使用 `strictEnums` 属性可将指定的枚举生成为 Kotlin 枚举类型，使用 `nonStrictEnums` 则会将其生成为整数值。对于未列入这两份列表的枚举，工具会根据启发式规则决定生成方式。

### 设置字符串转换 {id=set-up-string-conversion}

使用 `noStringConversion` 属性可以为指定函数停用从 `const char*` 形参到 Kotlin `String` 的自动转换。

### 允许调用非指定初始化器 {id=allow-calling-a-non-designated-initializer}

默认情况下，Kotlin/Native 编译器不允许将非指定的 Objective-C 初始化器作为 `super()` 构造函数调用。  
如果库中未正确标记指定的 Objective-C 初始化器，此行为可能会带来不便。  
要禁用这些编译器检查，请使用 `disableDesignatedInitializerChecks` 属性。

### 处理 Objective-C 异常 {id=handle-objective-c-exceptions}

默认情况下，当 Objective-C 异常到达 Objective-C 与 Kotlin 的互操作边界并进入 Kotlin 代码时，程序会崩溃。

要将 Objective-C 异常传播到 Kotlin 代码，请启用 `foreignExceptionMode = objc-wrap` 属性进行包装处理。
在此模式下，Objective-C 异常会被转换为 Kotlin 异常，其类型为 `ForeignException`。

### 帮助解决链接器错误 {id="help-resolve-linker-errors"}

当 Kotlin 库依赖 C 或 Objective-C 库（例如使用 [CocoaPods 集成](https://kotlinlang.org/docs/multiplatform/multiplatform-cocoapods-overview.html)）时，可能会出现链接器错误。
如果依赖库未在本机安装，或未在项目构建脚本中显式配置，就可能出现“Framework not found”错误。

如果你是库作者，可以通过自定义消息帮助用户解决链接器错误。
为此，请在 `.def` 文件中添加 `userSetupHint=message` 属性，或向 `cinterop` 传递 `-Xuser-setup-hint` 编译器选项。

### 添加自定义声明 {id=add-custom-declarations}

有时需要在生成绑定前向库中添加自定义 C 声明（例如用于[宏](native-c-interop.md#macros)）。无需创建额外的头文件，只需在 `.def` 文件末尾添加分隔符 `---`，然后写入这些声明。

```none
headers = errno.h
---

static inline int getErrno() {
    return errno;
}
```

`.def` 文件的这部分内容会被视为头文件的一部分，因此带有函数体的函数应声明为 `static`。工具会先包含 `headers` 列表中的文件，再解析这些声明。

## 通过命令行生成绑定 {id=generate-bindings-using-command-line}

除了使用定义文件，还可以在调用 `cinterop` 时将相应属性作为选项传入，指定绑定中包含的内容。

以下是生成 `png.klib` 编译库的命令示例：

```bash
cinterop -def png.def -compiler-option -I/usr/local/include -o png
```

生成的绑定通常只适用于特定平台。如果面向多个目标平台开发，需要为每个平台分别生成绑定。

* 对于不在 sysroot 搜索路径中的主机库，可能需要额外提供头文件。
* 对于提供配置脚本的标准 UNIX 库，可能需要将配置脚本使用 `--cflags` 选项时的输出添加到 `compilerOpts` 中（输出可能不包含精确路径）。
* 配置脚本使用 `--libs` 选项时的输出可以传给 `linkerOpts` 属性。

## 后续步骤 {id=whats-next}

* [C 互操作性绑定](native-c-interop.md#bindings)
* [与 Swift/Objective-C 的互操作性](native-objc-interop.md)