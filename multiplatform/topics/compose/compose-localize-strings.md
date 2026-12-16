# 字符串本地化

本地化是指让应用适应不同语言、地区和文化习惯的过程。本指南介绍如何为各平台设置翻译目录、[使用地区特有的格式](compose-regional-format.md)、[处理从右向左书写的语言](compose-rtl.md)以及[测试本地化功能](compose-localization-tests.md)。

要在 Compose Multiplatform 中实现字符串本地化，需要为应用的界面元素提供各支持语言的译文。Compose Multiplatform 提供通用资源库，并自动生成用于访问译文的代码，简化了这一过程。

## 设置翻译目录 {id="set-up-translation-directories"}

请将所有字符串资源放在通用源码集的 `composeResources` 目录中。默认文本放在 `values` 目录中，其他语言的译文各自存放在独立目录中。目录结构如下。

```
commonMain/composeResources/
├── values/
│   └── strings.xml
├── values-es/
│   └── strings.xml
├── values-fr/
│   └── strings.xml
└── ... (other locale directories)
```

对于使用多种文字系统的语言（例如中文或塞尔维亚语），除了为各文字系统创建专属目录（`values-b+zh+Hans`、`values-b+zh+Hant`），还应添加一个不指定文字系统的目录（`values-zh`），以免系统报告的区域设置不含文字系统信息时找不到对应资源。详情请参见[语言和地区限定符](compose-multiplatform-resources-setup.md#language-and-regional-qualifiers)。

在 `values` 目录及各本地化目录下的 `strings.xml` 文件中，以键值对的形式定义字符串资源。例如，将英文文本添加到 `commonMain/composeResources/values/strings.xml`。

```xml
<resources>
    <string name="app_name">My Application</string>
    <string name="greeting">Hello, world!</string>
    <string name="welcome_message">Welcome, %s!</string>
</resources>
```

接着，创建对应的本地化文件。例如，将西班牙语译文添加到 `commonMain/composeResources/values-es/strings.xml`。

```xml
<resources>
    <string name="app_name">Mi Aplicación</string>
    <string name="greeting">¡Hola mundo!</string>
    <string name="welcome_message">¡Bienvenido, %s!</string>
</resources>
```

## 生成静态访问类 {id="generate-class-for-static-access"}

添加完所有译文后，构建项目以生成资源访问类。Compose Multiplatform 会处理 `composeResources` 目录中的 `strings.xml` 文件，为每个字符串资源生成相应的静态访问属性。

生成的 `Res.strings` 对象让你能在共享代码中安全地访问本地化字符串。要在应用界面中显示这些字符串，请使用可组合函数 `stringResource()`。它会根据用户当前的区域设置获取正确的文本。

```kotlin
import project.shared.generated.resources.Res

@Composable
fun MyApp() {
    Text(stringResource(Res.strings.app_name))
    Text(stringResource(Res.strings.greeting))
    Text(stringResource(Res.strings.welcome_message, "User"))
}
```

在上例中，`welcome_message` 字符串包含一个动态值占位符（`%s`）。生成的访问器和 `stringResource()` 函数都支持传入相应的参数。

## 下一步 {id="what-s-next"}

* [了解如何管理区域格式设置](compose-regional-format.md)
* [了解如何处理从右向左书写的语言](compose-rtl.md)
