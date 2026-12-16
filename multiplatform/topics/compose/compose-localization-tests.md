# 本地化测试
<show-structure depth="2"/>

测试本地化功能时，请确认应用在不同区域设置下显示正确的译文，且格式和布局符合当地习惯。

## 在各平台测试不同的区域设置 {id="testing-locales-on-different-platforms"}

### Android {id="android"}

在 Android 设备上，前往**设置 | 系统 | 语言和输入法 | 语言**即可更改系统区域设置。进行自动化测试时，可以通过 `adb` shell 直接更改模拟器的区域设置。

```shell
adb -e shell
setprop persist.sys.locale [BCP-47 language tag];stop;sleep 5;start
```

此命令会重启模拟器，之后就可以使用新的区域设置重新运行应用。

也可以在使用 Espresso 等框架运行测试之前，通过代码更改区域设置。例如，使用 `LocaleTestRule()` 在测试过程中自动切换区域设置。

### iOS {id="ios"}

在 iOS 上，可以前往**设置 | 通用 | 语言与地区**更改设备的系统语言和地区。使用 XCUITest 进行自动化界面测试时，可以通过启动参数模拟区域设置的变化。

```swift
app.launchArguments = [
    "-AppleLanguages", "(es)",
    "-AppleLocale", "es_ES"
]
```

### 桌面端 {id="desktop"}

在桌面端，JVM 的区域设置通常会默认使用操作系统的区域设置。不同桌面平台的设置位置有所不同。

可以在设置测试环境时，或在应用启动后、界面初始化之前，通过代码指定 JVM 的默认区域设置。

```java
java.util.Locale.setDefault(java.util.Locale("es_ES"))
``` 

### Web {id="web"}

要快速测试，可以在浏览器设置中更改语言。要进行自动化测试，可以使用 Selenium 或 Puppeteer 等浏览器自动化工具模拟语言环境的变化。

也可以尝试绕过 `window.navigator.languages` 属性的只读限制，使用自定义区域设置。详情请参见 [](compose-resource-environment.md) 教程。

## 关键测试场景 {id="key-testing-scenarios"}

### 自定义区域设置 {id="custom-locale"}

* 通过编程方式覆盖当前的区域设置。
* 确保界面元素、格式化字符串和布局会随区域设置正确调整，并在适用时正确处理从右向左书写的文本。

### 默认资源 {id="default-resources"}

如果指定的区域设置没有对应的翻译资源，应用应能回退到默认资源。

* 使用上述平台专属方法，切换到应用不支持的区域设置。
* 确认回退机制能够正确加载并显示默认资源。

### 特定语言和地区的用例 {id="locale-specific-cases"}

为避免常见的本地化问题，请重点检查以下场景。

* 测试[地区特有的格式](compose-regional-format.md)，例如日期格式（`MM/dd/yyyy` 与 `dd/MM/yyyy`）和数字格式。
* 验证[从右向左与从左向右书写时的行为差异](compose-rtl.md)，确保阿拉伯语、希伯来语等从右向左书写的语言能正确显示字符串、布局和对齐方式。
* 测试使用多种文字系统的语言。例如，依次将区域设置切换为 `zh-Hans`、`zh-Hant` 和 `zh`，验证每种设置是否都能匹配到正确的资源文件。
