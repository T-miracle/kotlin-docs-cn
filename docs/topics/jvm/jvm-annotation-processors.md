[//]: # (title: 在 Kotlin 项目中使用注解处理器)

<tldr>

* 以下情况请使用 **[kapt](kapt.md)**：
  * 你使用的是 Maven 项目。
  * 你使用的是 Gradle 项目，但需要的 Java 注解处理器尚不支持 KSP。[查看受支持的库列表](ksp-overview.md#supported-libraries)。
* 以下情况请使用 **[KSP](ksp-overview.md)**：
  * 你使用的是 Gradle 项目，且需要的 Java 注解处理器支持 KSP。
  * 你想自己编写注解处理器。

</tldr>

注解处理器会在编译时分析源代码，用于生成样板代码、验证用法或生成其他构件。Kotlin 提供了两种使用注解处理器的方式：

* [kapt 编译器插件](#use-kapt-with-java-annotation-processors)先根据 Kotlin 源代码生成桩文件，再对这些桩文件运行 Java 注解处理器。生成桩文件会增加构建时间，而且通过桩文件无法充分识别[扩展函数](extensions.md)或[空安全](null-safety.md)等 Kotlin 特有的语言结构。

  kapt 同时支持 Maven 和 Gradle。建议所有 Maven 项目，以及使用 [MapStruct](https://mapstruct.org/) 等尚未支持 KSP 的处理器库的 Gradle 项目采用 kapt。

* [KSP 框架](#use-ksp-in-gradle-projects)通过专为 Kotlin 设计的 API 直接读取 Kotlin 源代码，无需生成桩文件。它原生支持 Kotlin 特有的语言特性，构建速度也比 kapt 更快。

  目前，KSP 仅为 Gradle 提供官方支持。要编写自己的处理器，或使用 [Dagger](https://dagger.dev/) 等兼容 KSP 的库，建议选择 KSP。

## 使用 kapt 运行 Java 注解处理器 {id=use-kapt-with-java-annotation-processors}

[kapt](kapt.md) 让你可以在 Kotlin 项目中直接使用现有的 Java 注解处理器，无需修改处理器本身。

下面的示例介绍如何使用 [MapStruct](https://mapstruct.org/) 注解处理器。它在编译时生成类型安全的映射实现，用于在不同的 JavaBean 之间转换数据。

1. 在构建文件中应用 `kapt` 插件，并将 MapStruct 添加到 `dependencies` 部分：

   <tabs group="build-tool">
   <tab title="Maven" group-key="maven">

   ```xml
   <properties>
       <kotlin.version>%kotlinVersion%</kotlin.version>
       <maven.compiler.release>17</maven.compiler.release>
       <mapstruct.version>1.6.3</mapstruct.version>
   </properties>

   <dependencies>
       <dependency>
           <groupId>org.mapstruct</groupId>
           <artifactId>mapstruct</artifactId>
           <version>${mapstruct.version}</version>
       </dependency>
   </dependencies>

   <plugin>
       <groupId>org.jetbrains.kotlin</groupId>
       <artifactId>kotlin-maven-plugin</artifactId>
       <version>${kotlin.version}</version>
       <extensions>true</extensions>
       <configuration>
           <annotationProcessorPaths>
               <annotationProcessorPath>
                   <groupId>org.mapstruct</groupId>
                   <artifactId>mapstruct-processor</artifactId>
                   <version>${mapstruct.version}</version>
               </annotationProcessorPath>
           </annotationProcessorPaths>
       </configuration>
   </plugin>
   ```

   * `<extensions>true</extensions>` 选项会[自动配置 kapt](maven-configure-project.md#automatic-configuration)。它会注册 `src/main/kotlin` 和 `src/test/kotlin` 两个源码根目录，并添加 `kapt` 和 `compile` 执行配置，将它们绑定到相应的生命周期阶段，确保 `kapt` 目标在编译之前运行。
   * `maven.compiler.release` 属性同时配置 Java 和 Kotlin 编译器，确保 kapt 生成的 Java 源文件也使用相同的 JVM 目标版本进行编译。

   </tab>
   <tab title="Gradle Kotlin" group-key="kotlin">

   ```kotlin
   plugins {
       kotlin("kapt") version "%kotlinVersion%"
   }

   dependencies {
       implementation("org.mapstruct:mapstruct:1.6.3")
       kapt("org.mapstruct:mapstruct-processor:1.6.3")
   }
   ```

   </tab>
   <tab title="Gradle Groovy" group-key="groovy">

   ```groovy
   plugins {
       id "org.jetbrains.kotlin.kapt" version "%kotlinVersion%"
   }

   dependencies {
       implementation "org.mapstruct:mapstruct:1.6.3"
       kapt "org.mapstruct:mapstruct-processor:1.6.3"
   }
   ```

   </tab>
   </tabs>

2. 定义数据类和映射器接口：

   ```kotlin
   import org.mapstruct.Mapper
   import org.mapstruct.factory.Mappers

   data class UserDto(val id: Long, val firstName: String, val lastName: String)

   data class UserEntity(val id: Long, val firstName: String, val lastName: String)

   @Mapper
   interface UserMapper {
       fun toDto(entity: UserEntity): UserDto
       fun toEntity(dto: UserDto): UserEntity

       companion object : UserMapper by Mappers.getMapper(UserMapper::class.java)
   }
   ```

3. 构建项目。MapStruct 会在生成的源文件目录中创建 `UserMapperImpl` 类。通过 `UserMapper` 的伴生对象调用生成的实现：

   ```kotlin
   fun main() {
       val entity = UserEntity(id = 1L, firstName = "John", lastName = "Doe")
       val dto = UserMapper.toDto(entity)
       println(dto)
       // UserDto(id=1, firstName=John, lastName=Doe)
   }
   ```

## 在 Gradle 项目中使用 KSP {id=use-ksp-in-gradle-projects}

在 Gradle 项目中，既可以通过 [KSP](ksp-overview.md) 使用已有的注解处理器，也可以编写自己的处理器，根据源文件中的注解生成代码。

### 通过 KSP 使用 Java 注解处理器 {id=use-ksp-with-java-annotation-processors}

在 Gradle 项目中，建议对兼容的注解处理器使用 KSP。它比 kapt 更快，而且能够直接识别 Kotlin 特有的语言结构。请参阅[已支持 KSP 的库列表](ksp-overview.md#supported-libraries)。

下面的示例介绍如何使用 [Dagger](https://dagger.dev/)。这是一个编译时依赖注入框架，能够根据依赖关系图生成对象装配代码。

1. 在 `build.gradle(.kts)` 文件中应用 KSP 插件，并将 Dagger 添加到 `dependencies` 块：

   <tabs group="build-script">
   <tab title="Kotlin" group-key="kotlin">

   ```kotlin
   // build.gradle.kts

   plugins {
       kotlin("jvm") version "%kotlinVersion%"
       id("com.google.devtools.ksp") version "%kspVersion%"
   }

   dependencies {
       implementation("com.google.dagger:dagger:2.59.2")
       ksp("com.google.dagger:dagger-compiler:2.59.2")
   }
   ```

   </tab>
   <tab title="Groovy" group-key="groovy">

   ```groovy
   // build.gradle

   plugins {
       id 'org.jetbrains.kotlin.jvm' version '%kotlinVersion%'
       id 'com.google.devtools.ksp' version '%kspVersion%'
   }

   dependencies {
       implementation 'com.google.dagger:dagger:2.59.2'
       ksp 'com.google.dagger:dagger-compiler:2.59.2'
   }
   ```

   </tab>
   </tabs>

   > 要查找 KSP 的最新版本，请查看 GitHub 上的 [Releases](https://github.com/google/ksp/releases) 页面。
   >
   {style="tip"}

2. 为 Kotlin 类添加 Dagger 注解：

   ```kotlin
   import javax.inject.Inject
   import javax.inject.Singleton
   import dagger.Component
   import dagger.Module
   import dagger.Provides

   @Singleton
   class UserRepository @Inject constructor() {
       fun getUser(): String = "John Doe"
   }

   @Module
   class AppModule {
       @Provides
       @Singleton
       fun provideUserRepository(): UserRepository = UserRepository()
   }

   @Singleton
   @Component(modules = [AppModule::class])
   interface AppComponent {
       fun userRepository(): UserRepository
   }
   ```

3. 构建项目。Dagger 会在 `build/generated/ksp` 目录中生成实现类，例如 `DaggerAppComponent`。在代码中使用生成的类：

    ```kotlin
    fun main() {
        val appComponent = DaggerAppComponent.create()
        val userRepository = appComponent.userRepository()
        println("User: ${userRepository.getUser()}")
        // User: John Doe
    }
    ```

有关 Dagger 对 KSP 的支持，请参阅其[文档](https://dagger.dev/dev-guide/ksp.html)。

### 创建自己的注解处理器 {id=create-your-own-annotation-processor}

可以通过 KSP API 编写自己的注解处理器，在编译时生成代码。构建新处理器通常需要三个模块：

* `annotation` 模块负责声明自定义注解。
* `processor` 模块负责实现 `SymbolProcessor` 和 `SymbolProcessorProvider` 接口。`SymbolProcessor` 包含主要处理逻辑，`SymbolProcessorProvider` 负责创建处理器。需要在 `META-INF/services/` 路径下注册该提供程序。
* `app` 模块应用 KSP 插件，依赖处理器，并使用该注解。

完整步骤请参阅 [KSP 快速入门指南](ksp-quickstart.md#create-your-own-processor)。

## 下一步 {id=what-s-next}

* [了解更多 kapt 配置选项](kapt.md)
* [开始使用 KSP](ksp-quickstart.md)
* [了解如何从 kapt 迁移到 KSP](ksp-kapt-migration.md)
