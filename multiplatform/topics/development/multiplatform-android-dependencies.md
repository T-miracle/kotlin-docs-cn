[//]: # (title: 添加 Android 专属依赖项)

为 Kotlin Multiplatform 模块添加 Android 专属依赖项的流程与纯 Android 项目相同。在 Gradle 文件中声明依赖项，然后导入项目，即可在 Kotlin 代码中使用该依赖项。

建议将 Android 依赖项添加到对应的 Android 源码集中。为此，请修改项目 `shared` 目录下的 `build.gradle(.kts)` 文件：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    //...
    sourceSets {
        androidMain.dependencies {
            implementation("com.example.android:app-magic:12.3")
        }
    } 
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    //...
    sourceSets {
        androidMain {
            dependencies {
                implementation 'com.example.android:app-magic:12.3'
            }
        }
    }
}
```

</tab>
</tabs>

对于配置名称较复杂的依赖项，从 Android 项目的顶层迁移到多平台项目的特定源码集可能有些麻烦。例如，迁移顶层的 `debugImplementation` 依赖项时，需要在 `androidDebug` 源码集中声明相应的实现依赖项。为简化迁移，你也可以直接在 `android {}` 块中添加 `dependencies {}` 块：

<tabs group="build-script">
<tab title="Kotlin" group-key="kotlin">

```kotlin
kotlin {
    android {
        //...
        dependencies {
            implementation("com.example.android:app-magic:12.3")
        }
    }
}
```

</tab>
<tab title="Groovy" group-key="groovy">

```groovy
kotlin {
    android {
        //...
        dependencies {
            implementation 'com.example.android:app-magic:12.3'
        }
    }
}
```

</tab>
</tabs>

这里声明的依赖项与在顶层块中声明的依赖项处理方式完全相同。将 Android 依赖项集中在这里，能让它们在构建脚本中一目了然。

你也可以沿用 Android 项目的惯例，将依赖项放在脚本末尾的独立 `dependencies {}` 块中。我们强烈**不建议**这样做，因为将 Android 依赖项放在顶层块中、将其他目标的依赖项放在各个源码集中，容易让人混淆。

## 下一步 {id="what-s-next"}

如需进一步了解如何为多平台项目添加依赖项，请参阅：

* [Android 官方文档中的依赖项添加指南](https://developer.android.com/studio/build/dependencies)
* [添加多平台库依赖项](multiplatform-add-dependencies.md)
* [添加 iOS 依赖项](multiplatform-ios-dependencies.md)
