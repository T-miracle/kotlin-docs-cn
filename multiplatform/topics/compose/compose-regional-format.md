# 管理区域格式设置

文本框、日期和时间选择器等组件会根据当前区域设置自动调整数字、日期、时间和货币的显示格式。系统默认的区域设置或应用内的自定义区域设置决定了所用的格式，使数据在各平台上保持一致的显示效果。

## 各区域的格式规则 {id="locale-formatting-patterns"}

Compose Multiplatform 遵循各平台的本地化惯例，处理以下格式。

 * 数字分隔符。千位分隔符可以是逗号或句点，例如 `en-US` 中的 `1,234.56` 和 `de-DE` 中的 `1.234,56`。
 * 日期和时间格式。例如，2020 年 12 月 1 日在 `en-US` 下显示为 `12/1/20`，在 `fr-CA` 下显示为 `2020-12-01`。
 * 货币符号及其位置。货币符号可以放在金额之前或之后，例如 `en-US` 下的 `$5,001` 和 `fr-FR` 下的 `5.001,00 €`。

无论使用系统默认的区域设置还是应用内的自定义区域设置，这些格式规则都会自动生效。

目前，iOS 使用 `kotlinx-datetime` 库进行格式化，Android 和桌面端则使用 JDK API。以下示例展示了如何在 iOS 源码集中按当地习惯设置日期和货币格式。

```kotlin
import androidx.compose.foundation.layout.Column
import androidx.compose.material.Text
import androidx.compose.runtime.Composable
import kotlinx.datetime.Clock
import kotlinx.datetime.TimeZone
import kotlinx.datetime.todayIn
import platform.Foundation.NSNumber
import platform.Foundation.NSNumberFormatter
import platform.Foundation.NSNumberFormatterCurrencyStyle
import platform.Foundation.NSLocale
import platform.Foundation.currentLocale

@Composable
fun RegionalFormatExample() {
    val currentLocale = NSLocale.current
    val languageCode = currentLocale.languageCode 
    val countryCode = currentLocale.countryCode 

    // Sample value to format as currency
    val amount = 1234.56

    // Uses NSNumberFormatter for currency formatting on iOS
    val currencyFormatter = NSNumberFormatter().apply { 
        numberStyle = NSNumberFormatterCurrencyStyle
        locale = currentLocale
    }
    val formattedCurrency = currencyFormatter.stringFromNumber(NSNumber(amount)) 

    // Gets current date using `kotlinx-datetime`
    val today = Clock.System.todayIn(TimeZone.currentSystemDefault())
    val formattedDate = today.toString()

    Column {
        Text("Current language: $languageCode")
        Text("Current country: $countryCode")
        Text("Amount: $amount")
        Text("Formatted currency: $formattedCurrency")
        Text("Today's date: $formattedDate")
    }
}
```

## 确保格式的一致性 {id="ensure-consistent-formatting"}

目前各平台尚无统一的格式化 API，但大多数情况下，各平台的格式化行为一致。为确保所有支持的地区都能正确显示数据，请执行以下检查。

* 测试一些边缘情况，比如非常大的数值、负数或零。
* 在每个目标平台上验证所有支持的区域设置下的显示格式。

## 下一步 {id="what-s-next"}

了解如何管理应用的[资源环境](compose-resource-environment.md)，例如应用内的主题和语言。
