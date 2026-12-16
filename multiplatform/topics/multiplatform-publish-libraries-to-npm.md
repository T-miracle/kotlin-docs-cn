[//]: # (title: 教程：将库发布到 npm)

<tldr>
<p>借助 <a href="https://npm-publish.petuska.dev/latest/">npm-publish Gradle 插件</a>，手动或通过 GitHub Actions 将 Kotlin Multiplatform 库发布到 npm。</p>
</tldr>

发布库需要完成以下步骤：

1. 准备凭据，包括 [npm 账号](https://docs.npmjs.com/creating-a-new-npm-user-account)和[访问令牌](https://docs.npmjs.com/creating-and-viewing-access-tokens)。
2. 在 Kotlin Multiplatform 项目中配置发布插件。
3. 向发布插件提供凭据，或为持续集成配置受信任的发布者（Trusted Publisher）。
4. 手动或通过持续集成（CI）运行发布任务。

本教程使用 GitHub 托管项目，通过 GitHub Actions 运行 CI。

## 示例库 {id=sample-library}

你可以使用[示例库项目](https://github.com/Kotlin/kotlin-multiplatform-web-library)跟随本教程操作，查看可正常工作的配置。

如果要复用代码，请务必**将所有示例值替换为自己项目的值**。

## 准备账号和凭据 {id=prepare-accounts-and-credentials}

要发布到 npm，你需要先[登录 npm 门户](https://www.npmjs.com/login)。

本教程需要用到一个组织和一个访问令牌来配置手动发布。

### 创建一个简单的组织 {id=create-a-simple-organization}

为避免命名冲突，本教程将库发布到 npm 组织名下。

请按照 [npm 文档](https://docs.npmjs.com/creating-an-organization)的说明创建新组织。

### 生成访问令牌 {id=generate-an-access-token}

要手动发布到 npm，你需要一个允许在新建组织名下发布包的访问令牌。请按照 [npm 指南](https://docs.npmjs.com/creating-and-viewing-access-tokens)的说明生成令牌。

本教程使用以下简化的安全配置：
* 启用 **Bypass two-factor authentication (2FA)**（跳过双重身份验证）选项。
* 将令牌的常规权限和组织权限都设为 **Read and write**。

## 配置库项目 {id=configure-the-library-project}

如果使用[示例项目](https://github.com/Kotlin/kotlin-multiplatform-web-library)，请在发布前修改以下默认名称：

* 库模块的名称。
* 在 `settings.gradle.kts` 文件中设置的项目名称。

设置好名称后，按照以下步骤配置发布流程。

### 设置发布插件 {id=set-up-the-publishing-plugin}

本教程使用官方的 [npm-publish 插件](https://github.com/Kotlin/npm-publish)来简化向 npm 发布包的流程。有关插件及其可用配置选项的更多信息，请参阅[插件文档](https://npm-publish.petuska.dev)。

将插件添加到 Kotlin Multiplatform 项目中：

1. 打开库模块的 `build.gradle.kts` 文件。

2. 将以下代码行添加到 `plugins {}` 块：

    ```kotlin
    // <module directory>/build.gradle.kts
    
    plugins {
        kotlin("npm-publish") version "%npmPublishPlugin%"
    }
    ```
    
    > 要查看插件的最新可用版本，请访问 [Releases](https://github.com/Kotlin/npm-publish/releases) 页面。
    > 
    {style="note"}

3. 添加以下配置。
   请务必按自己的库修改各项取值。只需提供 `organization`、`authToken`、`packageName` 和 `version` 这几个参数，其余内容用于演示更完整的配置：

    ```kotlin
    // <module directory>/build.gradle.kts
    npmPublish {
        organization = "organization_name_without_the_@_sign"
        
        registries {
            npmjs {
                // You'll pass your npm token as this environment variable
                // when you run the command to publish the package
                authToken = System.getenv("NPM_TOKEN")
            }
        }
    
        packages {
            named("js") {
                version = "0.0.1"
                packageName = "greetings"
                readme = file("../README.md")
    
                packageJson {
                    license = "Apache 2.0"
                    homepage = "https://github.com/Kotlin/kotlin-multiplatform-web-library#readme"
                    description = "Shared Kotlin/JS Greetings library"
                    keywords = listOf("kotlin", "kotlin-js", "greetings", "shared", "api")
                    author {
                        name = "Kotlin Developer Advocate"
                        url = "https://github.com/kotlin-hands-on/"
                    }
                    contributors = listOf(
                        Person {
                            name = "John Smith"
                            email = "john.smith@example.com"
                            url = "https://github.com/johnsmith"
                        },
                    )
                    repository {
                        type = "git"
                        url = "https://github.com/Kotlin/kotlin-multiplatform-web-library.git"
                    }
                }
            }
        }
    }
    ```

    > 也可以使用 [Gradle 属性](https://docs.gradle.org/current/userguide/build_environment.html)进行配置。
    > 
    {style="tip"}

`npmPublish {}` 块中的重要设置包括：

* `organization` 参数和 `registries {}` 块用于指定身份验证信息。
  本例使用 npm 主注册表，并指定环境变量名 `NPM_TOKEN`。运行发布任务时，该变量应保存访问令牌。
* `packageName` 和 `version` 参数用于定义包的必需选项：
  * 省略 `version` 参数时，默认使用模块版本。
  * 省略 `packageName` 参数时，默认使用模块名称。
* `packageJson {}` 块包含各种元数据。

## 手动发布 {id=publish-manually}

如果你还在尝试不同的项目结构，或者想自行实现发布自动化，手动发布会很有用。

现在，你可以从本地计算机将库发布到 npm。运行以下命令，将 `YOUR_ACCESS_TOKEN` 替换为之前生成的访问令牌：

```bash
NPM_TOKEN=YOUR_ACCESS_TOKEN ./gradlew :shared:publishJsPackageToNpmjsRegistry
```

发布后，你应该能在 npm 注册表中看到该库。打开 npm 组织页面，查看其中的 **Packages** 选项卡。注意，组织名下的包不会显示在你的个人 **Packages** 页面中。

![已发布到 npm 的库](published-on-npm.png){width=700}

### 问题排查 {id=troubleshooting}

手动发布时常见的问题有以下几种：

* 注意 `build.gradle.kts` 配置中的 `version` 字段。
  如果指定的版本号与已发布版本相同或更低，npm 将拒绝发布。
* 为组织作用域内的包生成令牌时，
  请务必**同时**设置常规权限和组织权限。

## 使用持续集成（CI）发布 {id=publish-using-continuous-integration-ci}

借助 npm 的受信任发布者机制，你可以通过 OpenID Connect 快速设置 CI，完全省去生成和维护令牌的工作。

本例将使用 [GitHub Actions](https://docs.github.com/en/actions) 设置工作流。

### 创建 GitHub Actions 工作流文件 {id=create-a-github-actions-workflow-file}

创建 `.github/workflows/publish.yml` 文件，配置 GitHub Actions：

```yaml
# .github/workflows/publish.yml

name: Publish

on:
  release:
    types: [released, prereleased]

permissions:
  id-token: write  # Required for GitHub Actions
                   # to integrate with npm trusted publishing
  contents: read

jobs:
  publish:
    name: Release build and publish
    runs-on: ubuntu-latest
    steps:
      # Check out the triggering branch
      - name: Check out code
        uses: actions/checkout@v4

      # Set up the JDK to run the Gradle task
      - name: Set up JDK 21
        uses: actions/setup-java@v4
        with:
          distribution: 'zulu'
          java-version: 21

      # Run the publishing Gradle task for the library module
      - name: Publish to npm
        run: ./gradlew :shared:publishJsPackageToNpmjsRegistry
```

将此文件提交并推送到托管项目的 GitHub 仓库后，每当你在该仓库中创建 GitHub 发行版，工作流就会运行。

> 也可以将工作流配置为[在向仓库推送标签时触发](https://stackoverflow.com/a/61892639)。
> 
{style="tip"}

### 将 GitHub Actions 设为受信任的发布者 {id=set-up-github-actions-as-your-trusted-publisher}

发布工作流后，就可以使用该 GitHub Actions 工作流，为 npm 包添加一个[受信任的发布者](https://docs.npmjs.com/trusted-publishers)：

1. 打开[已发布的包](#publish-manually)的页面。
2. 打开 **Settings** 选项卡，找到 **Trusted Publisher** 区域。
3. 在 **Select your publisher** 下点击 **GitHub Actions** 按钮。
4. 在表单中填写：
   * 你的 GitHub 用户名或组织名称。
   * 仓库名称。
   * 工作流文件名（本教程使用 [publish.yml](#create-a-github-actions-workflow-file)）。
5. 点击 **Setup connection** 按钮。

![为 GitHub Actions 配置 npm 受信任的发布者](npm-trusted-publisher-github.png)

> [npm 不会验证你提供的工作流标识信息](https://docs.npmjs.com/trusted-publishers#troubleshooting)，
> 请务必确认填写无误。
> 
{style="warning"}

创建的连接会显示在包设置的 **Trusted Publishers** 区域中，表明指定的工作流现已获得向 npm 发布包的授权。

### 在 GitHub 上创建发行版 {id=create-a-release-on-github}

设置好工作流和受信任的发布者连接后，即可通过[创建 GitHub 发行版](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository#creating-a-release)触发发布流程：

1. 在 `build.gradle.kts` 配置中，将包版本设为你要发布的版本。

   > 如果版本号已被使用或低于某个已发布的版本，npm 将拒绝发布。
   > 
   {style="note"}

2. 打开 GitHub 仓库。
3. 点击右侧边栏中的 **Releases**。
4. 点击 **Draft a new release** 按钮。如果之前尚未在此仓库中创建过发行版，
   请点击 **Create a new release** 按钮。
5. 创建或选择一个 Git 标签。尽量让标签与模块版本一致，便于在不同系统间统一版本编号。
6. 设置发行版标题。使用与标签相同的名称会更方便。
   
   为便于跟踪，建议让标签中的版本号与 `build.gradle.kts` 文件中指定的库版本号保持一致。

   ![在 GitHub 上创建发行版](create-release-and-tag-for-npm.png){width=700}

7. 点击 **Publish release** 按钮。

要确认 GitHub Actions 是否已触发，请点击 GitHub 仓库页面顶部的 **Actions** 选项卡。你应该能看到刚刚发布的发行版触发了一次发布工作流。点击该工作流即可查看发布任务的日志。

工作流运行结束后，npm 注册表中该包的页面上应该会列出新版本。

![通过 CI/CD 发布到 npm 的库](published-second-version-on-npm.png){width=700}

## 下一步 {id=what-s-next}

* [在 README 中添加 shield.io 徽章](https://shields.io/badges/npm-version)
* [使用 Dokka 生成 API 文档](https://kotl.in/dokka)
* [使用 Renovate 自动更新依赖项](https://docs.renovatebot.com/)
* [在 Kotlin Slack 中与社区分享你的库](https://kotlinlang.slack.com/)
  （访问 https://kotl.in/slack 注册）。
