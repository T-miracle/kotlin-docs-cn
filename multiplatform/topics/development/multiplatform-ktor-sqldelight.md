[//]: # (title: 使用 Ktor 和 SQLDelight 创建多平台应用)

<secondary-label ref="IntelliJ IDEA"/>
<secondary-label ref="Android Studio"/>

<tldr>
<p>本教程使用的是 IntelliJ IDEA，但你也可以在 Android Studio 中按照这些步骤进行操作——这两种 IDE 都具有相同的核心功能，并且都支持 Kotlin Multiplatform。</p>
</tldr>

本教程介绍如何使用 IntelliJ IDEA 和 Kotlin Multiplatform 为 iOS 和 Android 开发一款功能较丰富的移动应用。该应用将：

* 使用 [Ktor](https://ktor.io/docs/create-client.html) 和 [`kotlinx.serialization`](https://kotlinlang.org/docs/serialization.html) 通过网络从公共数据源 [Launch Library](https://lldev.thespacedevs.com/docs) 获取数据。
* 使用 [SQLDelight](https://github.com/cashapp/sqldelight) 将数据保存到本地数据库。
* 显示火箭发射记录列表，包括发射日期、结果和详细说明。
* 通过 [Koin](https://insert-koin.io/) 提供各平台的数据库驱动程序。

iOS 和 Android 应用共用一个模块。你只需在共享模块中实现一次业务逻辑和数据访问层，再分别使用原生技术开发两个应用的用户界面。

![Android 和 iOS 模拟器](android-and-ios.png){width=600}

> 你可以在 GitHub 仓库中找到[模板项目](https://github.com/kotlin-hands-on/kmm-networking-and-data-storage)和[最终应用](https://github.com/kotlin-hands-on/kmm-networking-and-data-storage/tree/final)的源代码。
>
{style="note"}

## 创建项目 {id="create-a-project"}

1. 按照[快速入门指南](quickstart.md)中的说明[配置 Kotlin Multiplatform 开发环境](quickstart.md#set-up-the-environment)。
2. 在 IntelliJ IDEA 中，选择 **File** | **New** | **Project**。
3. 在左侧面板中选择 **Kotlin Multiplatform**。如果使用 Android Studio，可以在 **New Project** 向导的 **Generic** 选项卡中找到该模板。
4. 在 **New Project** 窗口中填写以下字段：

   * **Name**：SpaceTutorial
   * **Project ID**：com.jetbrains.spacetutorial

5. 选择 **Android** 和 **iOS** 目标。
6. 为 iOS 选择 **Do not share UI**，以便分别为两个平台实现原生界面。
7. 填写完所有字段并指定目标后，点击 **Create**。

   ![创建使用 Ktor 和 SQLDelight 的多平台项目](create-ktor-sqldelight-multiplatform-project.png){width=800}

## 添加 Gradle 依赖项 {id="add-gradle-dependencies"}

要将多平台库添加到共享模块，请在该模块的 `build.gradle.kts` 文件中找到相应源码集的 `dependencies {}` 块，并使用 `implementation` 声明依赖项。

`kotlinx.serialization` 和 SQLDelight 还需要额外配置。

在 `gradle/libs.versions.toml` 文件中修改或添加版本目录条目，列出所有必要的依赖项：

1. 在 `[versions]` 块中核对 AGP 版本，并添加其他版本条目：

   ```toml
   [versions]
   agp = "9.0.1"
   material3 = "1.11.0-alpha07"
   # ...
   coroutinesVersion = "%coroutinesVersion%"
   dateTimeVersion = "%dateTimeVersion%"
   koin = "%koinVersion%"
   ktor = "%ktorVersion%"
   sqlDelight = "%sqlDelightVersion%"
   ```
   {initial-collapse-state="collapsed" collapsible="true" collapsed-title="[versions]"}

2. 在 `[libraries]` 块中添加以下库引用：

   ```
   [libraries]
   ...
   koin-core = { module = "io.insert-koin:koin-core", version.ref = "koin" }
   koin-androidx-compose = { module = "io.insert-koin:koin-androidx-compose", version.ref = "koin" }
   kotlinx-coroutines-core = { module = "org.jetbrains.kotlinx:kotlinx-coroutines-core", version.ref = "coroutinesVersion" }
   kotlinx-datetime = { module = "org.jetbrains.kotlinx:kotlinx-datetime", version.ref = "dateTimeVersion" }
   ktor-client-android = { module = "io.ktor:ktor-client-android", version.ref = "ktor" }
   ktor-client-content-negotiation = { module = "io.ktor:ktor-client-content-negotiation", version.ref = "ktor" }
   ktor-client-core = { module = "io.ktor:ktor-client-core", version.ref = "ktor" }
   ktor-client-darwin = { module = "io.ktor:ktor-client-darwin", version.ref = "ktor" }
   ktor-serialization-kotlinx-json = { module = "io.ktor:ktor-serialization-kotlinx-json", version.ref = "ktor" }
   sqldelight-android-driver = { module = "app.cash.sqldelight:android-driver", version.ref = "sqlDelight" }
   sqldelight-native-driver = { module = "app.cash.sqldelight:native-driver", version.ref = "sqlDelight" }
   sqldelight-runtime = { module = "app.cash.sqldelight:runtime", version.ref = "sqlDelight" }
   ```
   {initial-collapse-state="collapsed" collapsible="true" collapsed-title="[libraries]"}

3. 在 `[plugins]` 块中，指定所需的 Gradle 插件：

   ```toml
   [plugins]
   # ...
   kotlinxSerialization = { id = "org.jetbrains.kotlin.plugin.serialization", version.ref = "kotlin" }
   sqldelight = { id = "app.cash.sqldelight", version.ref = "sqlDelight" }
   ```

4. 版本目录更新后，IDE 会提示你重新同步项目。点击 **Sync Gradle Changes** 同步 Gradle 文件：![同步 Gradle 文件](gradle-sync.png){width=50}

5. 在 `sharedLogic/build.gradle.kts` 文件的最开头，将以下代码添加到 `plugins {}` 块中：

   ```kotlin
   plugins {
       // ...
       alias(libs.plugins.kotlinxSerialization)
       alias(libs.plugins.sqldelight)
   }
   ```

6. 通用源码集需要各个库的核心构件，还需要 Ktor 的[序列化功能](https://ktor.io/docs/serialization-client.html)，以便在 Ktor 中使用 `kotlinx.serialization`。iOS 和 Android 源码集还分别需要相应平台的 SQLDelight 驱动程序和 Ktor 引擎。

    在同一个 `sharedLogic/build.gradle.kts` 文件中，添加所有所需的依赖项：

    ```kotlin
    kotlin {
        // ...
    
        sourceSets {
            commonMain.dependencies {
                implementation(libs.kotlinx.coroutines.core)
                implementation(libs.ktor.client.core)
                implementation(libs.ktor.client.content.negotiation)
                implementation(libs.ktor.serialization.kotlinx.json)
                implementation(libs.sqldelight.runtime)
                implementation(libs.kotlinx.datetime)
                implementation(libs.koin.core)
            }
            androidMain.dependencies {
                implementation(libs.ktor.client.android)
                implementation(libs.sqldelight.android.driver)
            }
            iosMain.dependencies {
                implementation(libs.ktor.client.darwin)
                implementation(libs.sqldelight.native.driver)
            }
        }
    }
    ```

7. 指定依赖项后，点击 **Sync Gradle Changes** 再次同步 Gradle 文件。

完成 Gradle 同步后，你就完成了项目的配置工作，可以开始编写代码了。

> 有关 Kotlin Multiplatform 依赖项的详细指南，请参阅[Kotlin Multiplatform 库的依赖项设置](multiplatform-add-dependencies.md)。
>
{style="tip"}

## 创建应用数据模型 {id="create-an-application-data-model"}

本教程中的应用通过公共类 `SpaceSDK` 访问网络和缓存服务。应用的数据模型包含三个实体类，分别表示：

* 发射任务的基本信息
* 任务徽章图片的链接
* 发射相关文章的网址

> 本教程通过这个数据模型演示序列化过程。最终的用户界面只会显示部分数据。你可以尝试添加文章链接和任务徽章，丰富示例中的信息。
>
{style="note"}

创建所需的数据类：

1. 在 `sharedLogic/src/commonMain/kotlin/com/jetbrains/spacetutorial` 目录中创建 `entity` 包，然后在包内创建 `Entity.kt` 文件。
2. 声明所有用于表示基本实体的数据类：

   ```kotlin
   ```
   {src="multiplatform-tutorial/Entity.kt" initial-collapse-state="collapsed" collapsible="true" collapsed-title="data class RocketLaunch" include-lines="3-48" }

每个可序列化类都必须标注 `@Serializable`。除非你在注解参数中显式指定序列化器，否则 `kotlinx.serialization` 插件会为标注了 `@Serializable` 的类自动生成默认序列化器。

`@SerialName` 注解允许你单独指定序列化时使用的字段名，从而在数据类中为属性选用更易读的名称。

## 配置 SQLDelight 并实现缓存逻辑 {id="configure-sqldelight-and-implement-cache-logic"}

SQLDelight 库允许你根据 SQL 查询生成类型安全的 Kotlin 数据库 API。在编译过程中，该生成工具会验证这些 SQL 查询，并将其转换成可以在共享模块中使用的 Kotlin 代码。

### 配置 SQLDelight {id="configure-sqldelight"}

SQLDelight 依赖项已经包含在该项目中。要配置这个库，请打开 `sharedLogic/build.gradle.kts` 文件，在文件末尾添加 `sqldelight {}` 代码块。该代码块中列出了各种数据库及其相关参数：

```kotlin
sqldelight {
    databases {
        create("AppDatabase") {
            packageName.set("com.jetbrains.spacetutorial.cache")
        }
    }
}
```

`packageName` 参数用于指定生成的 Kotlin 源代码所属的包名。

按提示同步 Gradle 项目文件，或连按两次 <shortcut>Shift</shortcut>，搜索并执行 **Sync All Gradle, Swift Package Manager projects** 操作。

> 为了便于编辑 `.sq` 文件，可以安装官方的 [SQLDelight 插件](https://plugins.jetbrains.com/plugin/8191-sqldelight)。
>
{style="tip"}

### 生成数据库 API {id="generate-the-database-api"}

首先，创建一个包含所有所需 SQL 查询的 `.sq` 文件。默认情况下，SQLDelight 插件会在源码集的 `sqldelight` 文件夹中查找 `.sq` 文件：

1. 在 `sharedLogic/src/commonMain` 目录中，创建一个名为 `sqldelight` 的新目录。
2. 在 `sqldelight` 目录中创建 `com/jetbrains/spacetutorial/cache` 目录结构，与包名对应。
3. 在 `cache` 目录中，创建一个名为 `AppDatabase.sq` 的文件（其名称应与你在 `build.gradle.kts` 文件中指定的数据库名称相同）。你应用中的所有 SQL 查询语句都会被保存在这个文件中。
4. 在 `AppDatabase.sq` 中添加以下代码，创建存储发射数据的表，并定义稍后会用到的函数：

   ```sql
   import kotlin.Boolean;
   
   CREATE TABLE Launch (
       flightNumber TEXT NOT NULL,
       missionName TEXT NOT NULL,
       launchDateUTC TEXT NOT NULL,
       imageSmall TEXT NOT NULL,
       imageLarge TEXT NOT NULL,
       statusId INTEGER NOT NULL,
       statusName TEXT NOT NULL,
       statusDescription TEXT NOT NULL
   );
   
   insertLaunch:
   INSERT INTO Launch(flightNumber, missionName, launchDateUTC, imageSmall, imageLarge, statusId, statusName, statusDescription)
   VALUES(?, ?, ?, ?, ?, ?, ?, ?);
   
   removeAllLaunches:
   DELETE FROM Launch;
   
   selectAllLaunchesInfo:
   SELECT Launch.*
   FROM Launch;
   ```

5. 生成相应的 `AppDatabase` 接口（稍后你将使用数据库驱动程序来初始化这个接口）。为此，请在项目根目录下的终端中运行以下命令：

   ```shell
   ./gradlew generateCommonMainAppDatabaseInterface
   ```

   生成的 Kotlin 代码被保存在 `sharedLogic/build/generated/sqldelight` 目录中。

### 为各平台创建数据库驱动程序工厂 {id="create-factories-for-platform-specific-database-drivers"}

要初始化 `AppDatabase` 接口，你需要向它传递一个 `SqlDriver` 实例。SQLDelight 提供了多种针对不同平台的 SQLite 驱动实现，因此你需要为每个平台分别创建相应的实例。

你可以使用[预期接口与实际接口](multiplatform-expect-actual.md)来实现这一目标。本项目将使用 [Koin](https://insert-koin.io/)，演示如何在 Kotlin Multiplatform 中使用依赖注入。

1. 先为数据库驱动程序工厂定义接口。在 `sharedLogic/src/commonMain/kotlin/com/jetbrains/spacetutorial/` 目录下创建 `cache` 包。
2. 在 `cache` 包中创建 `DatabaseDriverFactory` 接口：

   ```kotlin
   package com.jetbrains.spacetutorial.cache
   
   import app.cash.sqldelight.db.SqlDriver

   interface DatabaseDriverFactory {
       fun createDriver(): SqlDriver
   }
   ```

3. 为 Android 创建实现该接口的类：在 `sharedLogic/src/androidMain/kotlin` 目录下，创建 `com.jetbrains.spacetutorial.cache` 包，然后在该包中创建 `AndroidDatabaseDriverFactory.kt` 文件。
4. Android 平台的 SQLite 驱动程序由 `AndroidSqliteDriver` 类实现。在 `AndroidDatabaseDriverFactory.kt` 文件中，将数据库信息和上下文引用传递给 `AndroidSqliteDriver` 的构造函数：

   ```kotlin
   package com.jetbrains.spacetutorial.cache
   
   import android.content.Context
   import app.cash.sqldelight.db.SqlDriver
   import app.cash.sqldelight.driver.android.AndroidSqliteDriver

   class AndroidDatabaseDriverFactory(private val context: Context) : DatabaseDriverFactory {
       override fun createDriver(): SqlDriver {
           return AndroidSqliteDriver(AppDatabase.Schema, context, "launch.db")
       }
   }
   ```

5. 对于 iOS，在 `sharedLogic/src/iosMain/kotlin/com/jetbrains/spacetutorial/` 目录下创建 `cache` 包。
6. 在 `cache` 包中，创建 `DatabaseDriverFactory.kt` 文件，并添加以下代码：

   ```kotlin
   package com.jetbrains.spacetutorial.cache
   
   import app.cash.sqldelight.db.SqlDriver
   import app.cash.sqldelight.driver.native.NativeSqliteDriver

   class IOSDatabaseDriverFactory : DatabaseDriverFactory {
       override fun createDriver(): SqlDriver {
           return NativeSqliteDriver(AppDatabase.Schema, "launch.db")
       }
   }
   ```

稍后，你将在各平台的代码中使用这些工厂类。

### 启用缓存功能 {id="implement-cache"}

到目前为止，你已经为平台数据库驱动程序添加了相应的实现类，并定义了一个 `AppDatabase` 接口来执行数据库操作。现在，你需要创建一个 `Database` 类，这个类将会封装 `AppDatabase` 接口，并包含相关的缓存逻辑。

1. 在通用源码集 `sharedLogic/src/commonMain/kotlin` 的 `com.jetbrains.spacetutorial.cache` 包中创建 `Database` 类，存放两个平台共用的逻辑。

2. 要为 `AppDatabase` 提供驱动程序，需要将一个抽象的 `DatabaseDriverFactory` 实例传递给 `Database` 类的构造函数：

   ```kotlin
   package com.jetbrains.spacetutorial.cache

   internal class Database(databaseDriverFactory: DatabaseDriverFactory) {
       private val database = AppDatabase(databaseDriverFactory.createDriver())
       private val dbQuery = database.appDatabaseQueries
   }
   ```

   这个类的[可见性](https://kotlinlang.org/docs/visibility-modifiers.html#class-members)为 `internal`，只有多平台模块内部的代码才能访问它。

3. 在 `Database` 类中，实现一些数据处理操作。首先，创建 `getAllLaunches()` 函数，该函数用于返回所有火箭发射记录的列表。而 `mapLaunchSelecting()` 函数则用于将数据库查询的结果转换为 `RocketLaunch` 对象的形式：

    ```kotlin
    import com.jetbrains.spacetutorial.entity.Image
    import com.jetbrains.spacetutorial.entity.LaunchStatus
    import com.jetbrains.spacetutorial.entity.RocketLaunch
    
    internal class Database(databaseDriverFactory: DatabaseDriverFactory) {
        private val database = AppDatabase(databaseDriverFactory.createDriver())
        private val dbQuery = database.appDatabaseQueries
    
        internal fun getAllLaunches(): List<RocketLaunch> {
            return dbQuery.selectAllLaunchesInfo(::mapLaunchSelecting).executeAsList()
        }
    
        private fun mapLaunchSelecting(
            flightNumber: String,
            missionName: String,
            launchDateUTC: String,
            imageSmall: String,
            imageLarge: String,
            statusId: Long,
            statusName: String,
            statusDescription: String
        ): RocketLaunch {
            return RocketLaunch(
                id = flightNumber,
                missionName = missionName,
                launchDateUTC = launchDateUTC,
                image = Image(
                    small = imageSmall,
                    large = imageLarge
                ),
                status = LaunchStatus(
                    id = statusId.toInt(),
                    name = statusName,
                    description = statusDescription
                )
            )
        }
    }
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="internal fun getAllLaunches()"}

4. 添加 `clearAndCreateLaunches()` 函数，用于清除数据库中的旧数据并插入新数据：

    ```kotlin
    internal class Database(databaseDriverFactory: DatabaseDriverFactory) {
        // ...
    
        internal fun clearAndCreateLaunches(launches: List<RocketLaunch>) {
            dbQuery.transaction {
                dbQuery.removeAllLaunches()
                launches.forEach { launch ->
                    dbQuery.insertLaunch(
                        flightNumber = launch.id,
                        missionName = launch.missionName,
                        launchDateUTC = launch.launchDateUTC,
                        imageSmall = launch.image.small,
                        imageLarge = launch.image.large,
                        statusId = launch.status.id.toLong(),
                        statusName = launch.status.name,
                        statusDescription = launch.status.description,
                    )
                }
            }
        }
    }
    ```

## 实现 API 服务 {id="implement-the-api-service"}

要通过网络获取数据，可以调用 [Launch Library 公共 API](https://lldev.thespacedevs.com/docs) 的 `/2.3.0/launches` 端点，获取所有发射记录的列表。

创建一个类，用于将该应用与 API 连接起来：

1. 在 `sharedLogic/src/commonMain/kotlin/com/jetbrains/spacetutorial/` 目录下，创建一个名为 `network` 的包。
2. 在 `network` 目录中，创建 `SpaceApi` 类：

    ```kotlin
    package com.jetbrains.spacetutorial.network
    
    import io.ktor.client.HttpClient
    import io.ktor.client.plugins.contentnegotiation.ContentNegotiation
    import io.ktor.serialization.kotlinx.json.json
    import kotlinx.serialization.json.Json
    
    class SpaceApi {
        private val httpClient = HttpClient {
            install(ContentNegotiation) {
                json(Json {
                    ignoreUnknownKeys = true
                    useAlternativeNames = false 
                })
            }
        }
    }
    ```

    这个类负责发送网络请求，并将 JSON 响应反序列化为 `com.jetbrains.spacetutorial.entity` 包中的实体对象。它会初始化 Ktor 的 `HttpClient` 实例，并将其保存在 `httpClient` 属性中。

    这里使用 Ktor 的 [`ContentNegotiation`](https://ktor.io/docs/serialization-client.html) 插件反序列化 `GET` 请求的响应。该插件将请求体和响应体视为 JSON，并按需执行序列化和反序列化。

3. 声明一个获取数据的函数，返回火箭发射记录列表：

    ```kotlin
    import com.jetbrains.spacetutorial.entity.RocketLaunch
    import com.jetbrains.spacetutorial.entity.LaunchListResponse
    import io.ktor.client.request.get
    import io.ktor.client.call.body
    
    class SpaceApi {
        // ...
        
        suspend fun getAllLaunches(): List<RocketLaunch> {
            return (httpClient.get("https://lldev.thespacedevs.com/2.3.0/launches/previous/?mode=list&format=json").body() as LaunchListResponse).results
        }
    }
    ```

`getAllLaunches` 函数调用了挂起函数 `HttpClient.get()`，因此也需要使用 `suspend` 修饰符。`HttpClient.get()` 会异步从网络获取数据，只能在协程或其他挂起函数中调用。网络请求在 HTTP 客户端的线程池中执行。

用于发送 GET 请求的 URL 会被作为参数传递给 `get()` 函数。

## 构建 SDK {id="build-an-sdk"}

共享模块提供公共类 `SpaceSDK`，供 iOS 和 Android 应用与 Space API 交互。

1. 在通用源码集 `sharedLogic/src/commonMain/kotlin` 的 `com.jetbrains.spacetutorial` 包中创建 `SpaceSDK` 类。它将为 `Database` 和 `SpaceApi` 提供统一的访问接口。

   要创建一个 `Database` 类实例，需要提供一个 `DatabaseDriverFactory` 实例：

   ```kotlin
   package com.jetbrains.spacetutorial
   
   import com.jetbrains.spacetutorial.cache.Database
   import com.jetbrains.spacetutorial.cache.DatabaseDriverFactory
   import com.jetbrains.spacetutorial.network.SpaceApi

   class SpaceSDK(databaseDriverFactory: DatabaseDriverFactory, val api: SpaceApi) { 
       private val database = Database(databaseDriverFactory)
   }
   ```

   这样，各平台的代码就能通过 `SpaceSDK` 的构造函数注入相应的数据库驱动程序。

2. 添加 `getLaunches` 函数，该函数利用创建好的数据库及 API 来检索并存储发射记录列表：

    ```kotlin
    import com.jetbrains.spacetutorial.entity.RocketLaunch
    
    class SpaceSDK(databaseDriverFactory: DatabaseDriverFactory, val api: SpaceApi) {
        // ...
   
        @Throws(Exception::class)
        suspend fun getLaunches(forceReload: Boolean): List<RocketLaunch> {
            val cachedLaunches = database.getAllLaunches()
            return if (cachedLaunches.isNotEmpty() && !forceReload) {
                cachedLaunches
            } else {
                api.getAllLaunches().also {
                    database.clearAndCreateLaunches(it)
                }
            }
        }
    }
    ```

该函数根据 `forceReload` 参数的值决定是返回缓存的发射记录，还是从网络下载数据并更新缓存。如果缓存为空，无论 `forceReload` 的值如何，函数都会从网络下载数据。

调用 SDK 的应用可以通过 `forceReload` 标志强制获取最新的发射记录，从而实现下拉刷新。

Kotlin 中的异常都是非受检异常，而 Swift 只支持受检错误（详见[与 Swift/Objective-C 的互操作性](https://kotlinlang.org/docs/native-objc-interop.html#errors-and-exceptions)）。为了让 Swift 代码识别可能发生的异常，应在供 Swift 调用的 Kotlin 函数上使用 `@Throws` 注解，列出可能抛出的异常类。

## 创建 Android 应用 {id="create-the-android-application"}

IntelliJ IDEA 已完成初始 Gradle 配置，将 `sharedUI` 和 `sharedLogic` 模块连接到 Android 应用（`androidApp`）。

按提示同步 Gradle 项目文件，或连按两次 <shortcut>Shift</shortcut>，搜索并执行 **Sync All Gradle, Swift Package Manager projects** 操作。

### 为 `androidApp` 添加访问互联网的权限 {id="add-internet-access-permission-for-androidapp"}

要访问互联网，Android 应用需要具备相应的权限。在 `androidApp/src/main/AndroidManifest.xml` 文件中，添加 `<uses-permission>` 标签即可：

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.INTERNET" />
    <!--...-->
</manifest>
```

### 添加依赖注入代码 {id="add-dependency-injection-code"}

使用 Koin 进行依赖注入时，你可以声明多个模块（组件集合），供不同场景使用。本项目为 Android 和 iOS 应用各创建一个模块，再在各平台的原生界面中使用对应模块启动 Koin。

声明一个 Koin 模块，该模块将包含用于开发 Android 应用的所有组件：

1. 在 `sharedUI/build.gradle.kts` 文件中，为 `androidMain` 源码集添加 Koin Android 依赖项：

   ```kotlin
   kotlin {
       // ...
       sourceSets {
           androidMain.dependencies {
               // ...
               implementation(libs.koin.androidx.compose)
           }
       }
   }
   ```

2. 创建 `sharedUI/src/androidMain/kotlin` 目录，用于存放专门针对 Android 平台的 UI 代码。
3. 在 `sharedUI/src/androidMain/kotlin` 目录中，创建 `com.jetbrains.spacetutorial` 包。
4. 从 `sharedUI` 模块中删除 `commonMain` 和 `commonTest` 源码集，因为 Android 界面并不会被共享使用。
5. 在 `sharedUI/src/androidMain/kotlin/com.jetbrains.spacetutorial` 包中，创建 `AppModule.kt` 文件。

   在该文件中声明一个 Koin 模块，在模块中为 `SpaceApi` 和 `SpaceSDK` 各定义一个[单例](https://insert-koin.io/docs/reference/koin-core/definitions#defining-a-singleton)：

    ```kotlin
    import com.jetbrains.spacetutorial.cache.AndroidDatabaseDriverFactory
    import com.jetbrains.spacetutorial.network.SpaceApi
    import org.koin.android.ext.koin.androidContext
    import org.koin.dsl.module
    
    val appModule = module {
        single<SpaceApi> { SpaceApi() }
        single<SpaceSDK> {
            SpaceSDK(
                databaseDriverFactory = AndroidDatabaseDriverFactory(androidContext()),
                api = get()
            )
        }
    }
    ```

   这里向 `SpaceSDK` 构造函数注入了 Android 专属的 `AndroidDatabaseDriverFactory` 实例。`get()` 函数负责解析模块内部的依赖关系。调用 `SpaceSDK()` 时，Koin 会将之前声明的 `SpaceApi` 单例传给 `api` 参数。

6. 在 `androidApp/build.gradle.kts` 文件中，为 `androidApp` 模块添加 Koin Android 依赖项： 

   ```kotlin
   kotlin {
       // ...
       dependencies {
           // ...
           implementation(libs.koin.androidx.compose)
       }
   }
   ```

7. 在 `androidApp` 模块中，位于 `src/main/kotlin/com/jetbrains/spacetutorial` 目录下，创建一个 `MainApplication` 类，该类将用于启动 Koin 模块。

   将你在 `AppModule.kt` 文件中声明的模块传递给 `modules()` 函数：

   ```kotlin
   package com.jetbrains.spacetutorial
   
   import android.app.Application
   import org.koin.android.ext.koin.androidContext
   import org.koin.core.context.GlobalContext.startKoin
    
   class MainApplication : Application() {
       override fun onCreate() {
           super.onCreate()
    
           startKoin {
               androidContext(this@MainApplication)
               modules(appModule)
           }
       }
   }
   ```

8. 在你的 `AndroidManifest.xml` 文件的 `<application>` 标签中，指定你创建的 `MainApplication` 类：

    ```xml
    <manifest xmlns:android="http://schemas.android.com/apk/res/android">
        ...
        <application
            ...
            android:name="com.jetbrains.spacetutorial.MainApplication">
            ...
        </application>
    </manifest>
    ```

现在，你可以开始构建用户界面，展示通过平台专属的数据库驱动程序获取的数据。

### 为发射记录列表准备 ViewModel {id="prepare-the-view-model-with-the-list-of-launches"}

你将使用 Jetpack Compose 和 Material 3 实现 Android 用户界面。首先，创建一个通过 SDK 获取发射记录列表的 ViewModel。接着，配置 Material 主题。最后，编写一个可组合函数，将这些组件组合起来。

1. 在 `sharedUI/src/androidMain/kotlin` 目录中，位于 `com.jetbrains.spacetutorial` 包内，创建一个名为 `RocketLaunchViewModel.kt` 的文件：

   ```kotlin
   package com.jetbrains.spacetutorial
   
   import androidx.compose.runtime.State
   import androidx.compose.runtime.mutableStateOf
   import androidx.lifecycle.ViewModel
   import com.jetbrains.spacetutorial.entity.RocketLaunch
    
   class RocketLaunchViewModel(private val sdk: SpaceSDK) : ViewModel() {
       private val _state = mutableStateOf(RocketLaunchScreenState())
       val state: State<RocketLaunchScreenState> = _state
    
   }
    
   data class RocketLaunchScreenState(
       val isLoading: Boolean = false,
       val launches: List<RocketLaunch> = emptyList()
   )
   ```

   `RocketLaunchScreenState` 实例会存储从 SDK 接收到的数据以及请求的当前状态。

2. 在 `RocketLaunchViewModel` 类中添加 `loadLaunches` 函数，在 ViewModel 的协程作用域内调用 SDK 的 `getLaunches` 函数：

   ```kotlin
   import androidx.lifecycle.viewModelScope
   import kotlinx.coroutines.launch
   
   class RocketLaunchViewModel(private val sdk: SpaceSDK) : ViewModel() {
       //...
       
       fun loadLaunches() {
           viewModelScope.launch { 
               _state.value = _state.value.copy(isLoading = true, launches = emptyList())
               try {
                   val launches = sdk.getLaunches(forceReload = true)
                   _state.value = _state.value.copy(isLoading = false, launches = launches)
               } catch (_: Exception) {
                   _state.value = _state.value.copy(isLoading = false, launches = emptyList())
               }
           }
       }
   }
   ```

3. 在 `RocketLaunchViewModel` 类中，添加一个 `init {}` 块，在其中调用 `loadLaunches()` 方法，这样一旦创建了 `RocketLaunchViewModel` 对象，就会立即向 API 发起数据请求：

    ```kotlin
    class RocketLaunchViewModel(private val sdk: SpaceSDK) : ViewModel() {
        // ...

        init {
            loadLaunches()
        }
    }
    ```

4. 现在，在 `AppModule.kt` 文件中，需要在 Koin 模块中指定 ViewModel：

    ```kotlin
    import org.koin.core.module.dsl.viewModel
    
    val appModule = module {
        // ...
        viewModel { RocketLaunchViewModel(sdk = get()) }
    }
    ```

### 构建 Material 主题 {id="build-the-material-theme"}

你可以使用 Material 主题提供的 `AppTheme` 函数来构建主可组合函数 `App()`：

1. 使用 [Material Theme Builder](https://m3.material.io/theme-builder#/custom) 为 Compose 应用生成主题。选择颜色和字体，然后点击右下角的 **Export theme**。
2. 在导出界面中，点击 **Export** 下拉菜单，选择 **Jetpack Compose (Theme.kt)**。
3. 解压该压缩文件，然后将 `theme` 文件夹复制到 `sharedUI/src/androidMain/kotlin/com/jetbrains/spacetutorial` 目录中：

   ![主题目录的位置](theme-directory.png){width=299}

4. 在 `theme` 包中的每个文件中，将 `package` 这一行修改为你所创建的包的名称：

    ```kotlin
    package com.jetbrains.spacetutorial.theme
    ```

5. 在 `Color.kt` 文件中添加两个变量，分别存储表示发射成功和失败的颜色值：

    ```kotlin
    val app_theme_successful = Color(0xff4BB543)
    val app_theme_unsuccessful = Color(0xffFC100D)
    ```

### 实现展示逻辑 {id="implement-the-presentation-logic"}

创建应用的主可组合函数 `App()`，并在 `ComponentActivity` 类中调用它：

1. 在 `sharedUI/src/androidMain/kotlin/com/jetbrains/spacetutorial` 目录下创建 `App.kt` 文件。
2. 打开 `App.kt` 文件，然后插入以下代码：

    ```kotlin
    package com.jetbrains.spacetutorial
    
    import androidx.compose.material3.pulltorefresh.rememberPullToRefreshState
    import androidx.compose.runtime.Composable
    import androidx.compose.runtime.getValue
    import androidx.compose.runtime.mutableStateOf
    import androidx.compose.runtime.remember
    import androidx.compose.runtime.rememberCoroutineScope
    import androidx.compose.runtime.setValue
    import androidx.compose.ui.tooling.preview.Preview
    import org.koin.androidx.compose.koinViewModel
    import androidx.compose.material3.ExperimentalMaterial3Api
    
    @OptIn(
      ExperimentalMaterial3Api::class
    )
    @Composable
    @Preview
    fun App() {
        val viewModel = koinViewModel<RocketLaunchViewModel>()
        val state by remember { viewModel.state }
        val coroutineScope = rememberCoroutineScope()
        var isRefreshing by remember { mutableStateOf(false) }
        val pullToRefreshState = rememberPullToRefreshState()
    }
    ```

   这里使用 [KoinViewModel API](https://insert-koin.io/docs/reference/koin-compose/compose-viewmodel) 引用在 Android 的 Koin 模块中声明的 `viewModel`。

3. 添加界面代码，显示加载画面和结果列表，并支持下拉刷新：

    ```kotlin
    import androidx.compose.foundation.layout.Arrangement
    import androidx.compose.foundation.layout.Column
    import androidx.compose.foundation.layout.fillMaxSize
    import androidx.compose.foundation.layout.padding
    import androidx.compose.foundation.lazy.LazyColumn
    import androidx.compose.foundation.lazy.items
    import androidx.compose.material3.*
    import androidx.compose.material3.pulltorefresh.PullToRefreshBox
    import androidx.compose.material3.pulltorefresh.rememberPullToRefreshState
    import androidx.compose.runtime.*
    import androidx.compose.ui.Alignment
    import androidx.compose.ui.Modifier
    import androidx.compose.ui.tooling.preview.Preview
    import androidx.compose.ui.unit.dp
    import com.jetbrains.spacetutorial.entity.RocketLaunch
    import com.jetbrains.spacetutorial.theme.AppTheme
    import com.jetbrains.spacetutorial.theme.app_theme_successful
    import com.jetbrains.spacetutorial.theme.app_theme_unsuccessful
    import kotlinx.coroutines.launch
    import org.koin.androidx.compose.koinViewModel
    
    @OptIn(ExperimentalMaterial3Api::class)
    @Composable
    @Preview
    fun App() {
        val viewModel = koinViewModel<RocketLaunchViewModel>()
        val state by remember { viewModel.state }
        val coroutineScope = rememberCoroutineScope()
        var isRefreshing by remember { mutableStateOf(false) }
        val pullToRefreshState = rememberPullToRefreshState()
    
        AppTheme {
            Scaffold(
                topBar = {
                    TopAppBar(
                        title = {
                            Text(
                                "Space Launches",
                                style = MaterialTheme.typography.headlineLarge
                            )
                        }
                    )
                }
            ) { padding ->
                PullToRefreshBox(
                    modifier = Modifier
                        .fillMaxSize()
                        .padding(padding),
                    state = pullToRefreshState,
                    isRefreshing = isRefreshing,
                    onRefresh = {
                        isRefreshing = true
                        coroutineScope.launch {
                            viewModel.loadLaunches()
                            isRefreshing = false
                        }
                    }
                ) {
                    if (state.isLoading && !isRefreshing) {
                        Column(
                            verticalArrangement = Arrangement.Center,
                            horizontalAlignment = Alignment.CenterHorizontally,
                            modifier = Modifier.fillMaxSize()
                        ) {
                            Text("Loading...", style = MaterialTheme.typography.bodyLarge)
                        }
                    } else {
                        LazyColumn {
                            items(state.launches) { launch: RocketLaunch ->
                                Column(
                                    verticalArrangement = Arrangement.spacedBy(8.dp),
                                    modifier = Modifier.padding(16.dp)
                                ) {
                                    Text(
                                        text = launch.missionName,
                                        style = MaterialTheme.typography.headlineSmall
                                    )
                                    Text(
                                        text = if (launch.status.id == 3) "Successful" else "Unsuccessful",
                                        color = if (launch.status.id == 3) app_theme_successful else app_theme_unsuccessful
                                    )
                                    Text(
                                        text = "Launch year: ${launch.launchYear}"
                                    )
                                    val details = launch.status.description
                                    if (details.isNotBlank()) {
                                        Text(details)
                                    }
                                }
                                HorizontalDivider()
                            }
                        }
                    }
                }
            }
        }
    }
    
    ```
    {initial-collapse-state="collapsed" collapsible="true" collapsed-title="import com.jetbrains.spacetutorial.theme.AppTheme"}

4. 最后，在 `androidApp/src/main/AndroidManifest.xml` 文件的 `<activity>` 标签中指定 `MainActivity` 类：

    ```xml
    <manifest xmlns:android="http://schemas.android.com/apk/res/android">
        ...
        <application
            ...
            <activity
                ...
                android:name="com.jetbrains.spacetutorial.MainActivity">
                ...
            </activity>
        </application>
    </manifest>
    ```

5. 运行 Android 应用。在运行配置菜单中选择 **androidApp**，选定模拟器，然后点击运行按钮。应用会自动发送 API 请求并显示发射记录列表。背景色取决于你的 Material 主题：

   ![Android 应用](android-application.png){width=350}

你刚刚创建了一个 Android 应用，它的业务逻辑是使用 Kotlin Multiplatform 模块实现的，而其用户界面则是通过 Jetpack Compose 的原生功能来呈现的。

## 创建 iOS 应用 {id="create-the-ios-application"}

本项目的 iOS 部分使用 [SwiftUI](https://developer.apple.com/xcode/swiftui/) 构建用户界面，采用[模型–视图–视图模型（MVVM）](https://en.wikipedia.org/wiki/Model–view–viewmodel)模式。

IntelliJ IDEA 会生成一个已经与共享模块连接好的 iOS 项目。Kotlin 模块会以 `sharedLogic/build.gradle.kts` 文件中指定的名称被导出（`baseName = "SharedLogic"`），并且可以通过普通的 `import` 语句来导入该模块：`import SharedLogic`。

### 为 SQLDelight 添加动态链接选项 {id="add-the-dynamic-linking-flag-for-sqldelight"}

默认情况下，IntelliJ IDEA 生成的项目都是为与 iOS 框架进行静态链接而设计的。

要在 iOS 上使用原生 SQLDelight 驱动程序，需要添加相应的动态链接标志，这样 Xcode 工具才能找到系统提供的 SQLite 二进制文件：

1. 在 IntelliJ IDEA 中选择 **File** | **Open Project in Xcode**，在 Xcode 中打开项目。
2. 在 Xcode 中，点击项目名称即可打开其设置界面。
3. 切换到 **Build Settings** 选项卡，选择 **All** 列表，搜索 **Other Linker Flags** 字段。
4. 展开该字段，点击 **Debug** 旁的加号，将 `-lsqlite3` 粘贴到 **Any Architecture | Any SDK** 中。
5. 对 **Other Linker Flags** | **Release** 字段重复上述操作。

   ![在 Xcode 项目中添加链接器标志后的效果](xcode-other-linker-flags.png){width="434"}
6. 返回到 IntelliJ IDEA。

### 为 iOS 依赖注入准备 Koin 辅助类 {id="prepare-a-koin-class-for-ios-dependency-injection"}

要在 Swift 代码中使用 Koin 类和函数，需要创建一个专门的 `KoinComponent` 类，并为 iOS 环境声明相应的 Koin 模块。

1. 在 `sharedLogic/src/iosMain/kotlin/com/jetbrains/spacetutorial` 目录中，创建 `KoinHelper.kt` 文件。
2. 添加 `KoinHelper` 类，该类会通过惰性 Koin 注入机制来包装 `SpaceSDK` 类：

    ```kotlin
    package com.jetbrains.spacetutorial
   
    import org.koin.core.component.KoinComponent
    import com.jetbrains.spacetutorial.entity.RocketLaunch
    import org.koin.core.component.inject

    class KoinHelper : KoinComponent {
        private val sdk: SpaceSDK by inject<SpaceSDK>()

        suspend fun getLaunches(forceReload: Boolean): List<RocketLaunch> {
            return sdk.getLaunches(forceReload = forceReload)
        }
    }
    ```

3. 在 `KoinHelper` 类下方，添加 `initKoin()` 函数。在 Swift 中，你可以使用这个函数来初始化并启动 iOS 版本的 Koin 模块：

    ```kotlin
    import com.jetbrains.spacetutorial.cache.IOSDatabaseDriverFactory
    import com.jetbrains.spacetutorial.network.SpaceApi
    import org.koin.core.context.startKoin
    import org.koin.dsl.module
    
    fun initKoin() {
        startKoin {
            modules(module {
                single<SpaceApi> { SpaceApi() }
                single<SpaceSDK> {
                    SpaceSDK(
                        databaseDriverFactory = IOSDatabaseDriverFactory(), api = get()
                    )
                }
            })
        }
    }
    ```

现在，你可以在 iOS 应用中启动 Koin 模块，让共享的 `SpaceSDK` 类使用原生数据库驱动程序。

### 实现用户界面 {id="implement-the-ui"}

首先，使用 `HStack` 和 `VStack` 构建 SwiftUI 视图 `RocketLaunchRow`，用于显示单条发射记录。你还将为 `RocketLaunchRow` 结构体添加扩展，提供便于展示数据的辅助方法。

1. 在 IntelliJ IDEA 中，确保已切换到 **Project** 视图。
2. 在 `iosApp/iosApp` 文件夹中，在 `ContentView.swift` 文件旁边创建一个新的 Swift 文件，将其命名为 `RocketLaunchRow`。
3. 使用以下代码更新 `RocketLaunchRow.swift` 文件：

    ```Swift
    import SwiftUI
    import SharedLogic
    
    struct RocketLaunchRow: View {
        var rocketLaunch: RocketLaunch
    
        var body: some View {
            HStack() {
                VStack(alignment: .leading, spacing: 10.0) {
                    Text("\(rocketLaunch.missionName)")
                        .font(.system(size: 18))
                        .bold()
                        .fixedSize(horizontal: false, vertical: true)
                    Text(launchText).foregroundColor(launchColor)
                    Text("Launch year: \(String(rocketLaunch.launchYear))")
                    Text("\(rocketLaunch.status.description_)")
                }
                Spacer()
            }
        }
    }
    
    extension RocketLaunchRow {
        private var launchText: String {
            let isSuccess = rocketLaunch.status.id == 3
            return isSuccess ? "Successful" : "Unsuccessful"
        }
    
        private var launchColor: Color {
            let isSuccess = rocketLaunch.status.id == 3
            return isSuccess ? Color.green : Color.red
        }
    }
    ```

   发射记录列表将显示在项目中已有的 `ContentView` 视图中。

4. 在 `ContentView.swift` 文件中，为 `ContentView` 添加扩展，在其中定义一个 `ViewModel` 类，负责准备和管理数据：

    ```Swift
    extension ContentView {
        enum LoadableLaunches {
            case loading
            case result([RocketLaunch])
            case error(String)
        }
        
        @MainActor
        class ViewModel: ObservableObject {
            @Published var launches = LoadableLaunches.loading
        }
    }
    ```

    ViewModel（`ContentView.ViewModel`）通过 [Combine 框架](https://developer.apple.com/documentation/combine)与视图（`ContentView`）相连：
    * `ContentView.ViewModel` 类遵循 `ObservableObject` 协议。
    * `launches` 属性带有 `@Published` 特性，每当属性值变化时，ViewModel 就会发出通知。


5. 删除 `ContentView_Previews` 结构体。本教程不实现与 ViewModel 兼容的预览功能。

6. 更新 `ContentView` 类的代码，以便显示发射记录列表，并添加重新加载的功能。

   * 这只是基本的界面代码。下一节将实现 `loadLaunches` 函数。
   * `viewModel` 属性带有 `@ObservedObject` 特性，用于订阅 ViewModel 的变更。

   ```swift
   struct ContentView: View {
       @ObservedObject private(set) var viewModel: ViewModel
   
       var body: some View {
           NavigationView {
               listView()
               .navigationBarTitle("Space Launches")
               .navigationBarItems(trailing:
                   Button("Reload") {
                       self.viewModel.loadLaunches(forceReload: true)
               })
           }
       }
   
       private func listView() -> AnyView {
           switch viewModel.launches {
           case .loading:
               return AnyView(Text("Loading...").multilineTextAlignment(.center))
           case .result(let launches):
               return AnyView(List(launches) { launch in
                   RocketLaunchRow(rocketLaunch: launch)
               })
           case .error(let description):
               return AnyView(Text(description).multilineTextAlignment(.center))
           }
       }
   }
   ```

7. `RocketLaunch` 类被用作初始化 `List` 视图的参数，因此它需要[遵守 `Identifiable` 协议](https://developer.apple.com/documentation/swift/identifiable)。该类已经拥有一个名为 `id` 的属性，所以你只需要在 `ContentView.swift` 文件的末尾添加一个扩展即可：

    ```Swift
    extension RocketLaunch: Identifiable { }
    ```

### 加载数据 {id="load-the-data"}

要在 ViewModel 中获取有关火箭发射的数据，你需要使用多平台库中的 `KoinHelper` 类创建一个实例。这个实例能够让你使用正确的数据库驱动程序来调用 SDK 中的相关函数。

1. 在 `ContentView.swift` 文件中，展开 `ViewModel` 类，添加一个 `KoinHelper` 对象以及 `loadLaunches` 函数：

   ```Swift
   extension ContentView {
       // ...
       class ViewModel: ObservableObject {
           // ...
           let helper: KoinHelper = KoinHelper()
   
           init() {
               self.loadLaunches(forceReload: false)
           }
    
           func loadLaunches(forceReload: Bool) {
               // TODO: retrieve data
           }
       }
   }
   ```

2. 在 `loadLaunches()` 函数中调用 `KoinHelper.getLaunches()`（该函数将请求委托给 `SpaceSDK` 类），并将结果保存到 `launches` 属性中：

    ```Swift
    func loadLaunches(forceReload: Bool) {
        Task {
            do {
                self.launches = .loading
                let launches = try await helper.getLaunches(forceReload: forceReload)
                self.launches = .result(launches)
            } catch {
                self.launches = .error(error.localizedDescription)
            }
        }
    }
    ```

    当你将一个 Kotlin 模块编译成 Apple 框架时，可以使用 Swift 的 `async`/`await` 机制来调用[挂起函数](https://kotlinlang.org/docs/whatsnew14.html#support-for-kotlin-s-suspending-functions-in-swift-and-objective-c)。
   
    由于在 Kotlin 中，`getLaunches` 函数被标注了 `@Throws(Exception::class)` 注解，因此任何属于 `Exception` 类或其子类的异常都会以 `NSError` 的形式传递到 Swift 中。因此，`loadLaunches()` 函数能够捕获所有这类异常。

3. 进入该应用的入口文件 `iOSApp.swift`，然后初始化 Koin 模块、视图以及 ViewModel：

    ```Swift
    import SwiftUI
    import SharedLogic
    
    @main
    struct iOSApp: App {
        init() {
            KoinHelperKt.doInitKoin()
        }
        
        var body: some Scene {
            WindowGroup {
                ContentView(viewModel: .init())
            }
        }
    }
    ```

4. 在 IntelliJ IDEA 中切换到 **iosApp** 运行配置，选择模拟器并运行应用，查看结果：

![iOS 应用](ios-application.png){width=350}

> 你可以在 [`final` 分支](https://github.com/kotlin-hands-on/kmm-networking-and-data-storage/tree/final)上找到项目的最终版本。
>
{style="note"}

## 下一步 {id="what-s-next"}

本教程中包含一些可能耗费较多系统资源的操作，例如在主线程中解析 JSON 数据或向数据库发送请求。如果你想了解如何编写并发代码以及优化你的应用，请参阅[协程指南](https://kotlinlang.org/docs/coroutines-guide.html)。

你还可以查看这些额外的学习资料：

* [在多平台项目中使用 Ktor HTTP 客户端](https://ktor.io/docs/http-client-engines.html#mpp-config)
* [了解 Koin 和依赖注入](https://insert-koin.io/docs/setup/why)
* [让 Android 应用在 iOS 上运行](multiplatform-integrate-in-existing-app.md)
* [了解更多关于多平台项目结构的信息](multiplatform-discover-project.md)。
