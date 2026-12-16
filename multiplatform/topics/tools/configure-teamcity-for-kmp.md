# 为 Kotlin Multiplatform 应用配置 TeamCity

<web-summary>了解如何为 Kotlin Multiplatform（KMP）配置 TeamCity Cloud 或 TeamCity On-Premises 项目。
本教程使用 TeamCity 流水线，既支持即时编辑 YAML 配置，也提供直观的可视化编辑器。</web-summary>

本文介绍如何配置 [TeamCity](https://www.jetbrains.com/teamcity/?source=google&medium=cpc&campaign=EMEA_en_DE_TeamCity_Branded&term=jetbrains%20teamcity&content=771411250243&gad_source=1&gad_campaignid=12704027475&gbraid=0AAAAADloJzi5LQxd_2GSPDer8jKk00xHY&gclid=CjwKCAjwyMnNBhBNEiwA-Kcgu9u9Gprgz8eDZs4p-aG14ZSEn3A3JARU_VXxZaEFPMrxGydCbvNJdxoCmToQAvD_BwE) 来构建、测试和部署 KMP 应用。TeamCity 支持所有主流版本控制系统（VCS）服务商，包括 GitHub、GitLab、Bitbucket、Azure DevOps 和 Perforce 等。你可以结合使用本地代理与云代理，构建易于扩展的混合工作流。TeamCity 还提供用于实现高可用性的多节点部署、高级用户管理、问题跟踪器集成和 AI 助手等功能。

[免费试用 TeamCity](https://www.jetbrains.com/teamcity/download/)。可以选择云端版本，使用由 JetBrains 托管且已预装主流构建工具和 SDK 的代理，也可以选择 TeamCity On-Premises，获得更全面的控制权和免费的终身 Professional 许可证。

本教程基于 [Jetcaster KMP 示例](https://github.com/kotlin-hands-on/jetcaster-kmp-migration/)。

## 创建项目 {id=create-a-new-project}

每个 TeamCity 工作流都从项目开始。项目包含构建配置和流水线等实体，用于执行实际的 CI/CD 流程。此外，项目还可以保存用于启动云代理的云配置文件、与子对象共享参数等。

> 详情请参阅以下 TeamCity 文档：
> * [项目管理员指南](https://www.jetbrains.com/help/teamcity/project-administrator-guide.html#Steps%2C+Configurations+and+Projects)
> * [创建和编辑项目](https://www.jetbrains.com/help/teamcity/creating-and-editing-projects.html#Create+New+Projects+in+Kotlin+DSL)
>
{style="tip"}

1. 点击侧边导航栏中的加号按钮，新建项目。
2. 指定项目名称，也可以填写项目描述。
3. 点击 **Create** 后，TeamCity 会提示你选择用于执行实际构建任务的对象类型，
   即构建配置或流水线。

   <img src="teamcity-kmp-projectselector.png" width="500" alt="选择构建配置或流水线"/>

   <deflist type="medium">
   <def title="构建配置（Build configuration）">
   支持 TeamCity 的全部功能，允许将配置设置保存为 Kotlin DSL 代码，自定义程度很高。不过，使用构建配置可能需要更多经验和手动设置。

   详情请参阅[创建和编辑构建配置](https://www.jetbrains.com/help/teamcity/creating-and-editing-build-configurations.html)。
   </def>
   <def title="流水线（Pipeline）">
   提供直观的可视化编辑器、可编辑的 YAML 配置和方便访问的设置。流水线面向经验较少的用户和较简单的工作流，于 TeamCity 2025.11 中引入，目前尚不具备构建配置的部分功能。

   详情请参阅[创建和编辑流水线](https://www.jetbrains.com/help/teamcity/create-and-edit-pipelines.html)。
   </def>
   </deflist>

   本教程选择流水线，因为它配置起来更简单，并且支持构建和测试示例项目所需的全部功能。

4. 选择 **Connect new repository**，然后选择 **GitHub** 创建可在后续项目中复用的永久 GitHub 连接，
   或选择 **Any Git URL**，仅连接到指定仓库（Jetcaster 示例应用仓库或你的个人复刻仓库）。

5. TeamCity 确认可访问所需仓库后，会获取分支信息并提示你设置流水线的基本行为。

   <img src="teamcity-kmp-pipelinesettings.png" width="450" alt="流水线基本设置"/>

   保留默认设置，让流水线跟踪仓库中的所有分支，使用 `main` 作为默认分支，并在每次有更改提交到仓库时自动触发新一轮运行。

## 添加流水线作业 {id=add-pipeline-jobs}

流水线准备就绪后，TeamCity 会打开其设置页面。使用左上角的开关可以在可视化编辑器和代码编辑器之间切换。

<img src="teamcity-kmp-clientarea.png" width="450" alt="主工作区"/>

TeamCity 流水线由作业组成，每个作业包含一系列依次执行的构建步骤。构建步骤是 TeamCity 工作流程中的最小单元，封装了一组特定操作。

在 TeamCity 界面中，点击作业卡片即可编辑该作业的设置，点击作业下方颜色较深的区域则可以修改流水线的全局设置。

### 流水线通用设置 {id=common-pipeline-settings}

本教程无需配置任何全局流水线选项。有关影响流水线中所有作业的设置，请参阅[这篇文章](https://www.jetbrains.com/help/teamcity/pipeline-settings.html)。这类设置包括：

* **Auto-run pipelines**：配置流水线的自动运行条件。可以在远程仓库收到新提交时运行（默认启用），
  也可以在有人为仓库创建拉取请求时运行，或按计划定时运行。
* **Repository**：从不同的 VCS 托管服务商处检出并处理多个仓库。
* **Integrations**：连接外部 npm 和 Docker 注册表。如果计划在 Docker Hub 的公开镜像中执行构建步骤，
  除非流水线运行得非常频繁，超出 Docker Hub 对匿名拉取的速率限制，否则无需配置相应集成。

### 代理设置 {id=agent-settings}

构建代理负责处理构建任务，可以安装在物理机或云主机上。这些计算机必须安装相应构建任务所需的全部工具。例如，本流水线的第 2 个作业需要 Android SDK，第 3 个作业使用 Xcode 构建 iOS 版应用。

* TeamCity Cloud 使用由 JetBrains 托管、[预装了多种构建工具](https://www.jetbrains.com/help/teamcity/cloud/jetbrains-hosted-agents.html#Agent+Software)的代理。
  本教程无需连接其他代理。
* 如果使用 TeamCity On-Premises，需要确保每个作业都至少有一个可运行该作业的代理。
  详情请参阅[安装并启动 TeamCity 代理](https://www.jetbrains.com/help/teamcity/install-and-start-teamcity-agents.html)。

本教程中的作业会指定对代理的要求，以确保它们只会分配给装有所需工具的代理。

### 运行共享测试 {id=run-shared-tests}

切换到 YAML 流水线编辑器，粘贴以下配置，设置第一个作业：

```yaml
jobs:
  Job1:
    name: Run tests
    steps:
      - type: gradle
        use-gradle-wrapper: true
        name: Gradle test
        jdk-home: '%\env.JDK_17_0%'
        tasks: jvmTest
    files-publication:
      - path: '**/build/reports/tests/**/*'
        share-with-jobs: false
        publish-artifact: true
    allow-reuse: false
```

此作业使用 Java 17 运行 Gradle 的 `jvmTest` 任务，收集路径匹配 `.../build/reports/tests/...` 的所有文件，将它们归入 `test-reports` 文件夹，然后将该文件夹作为制品发布。

你还可以启用作业选项 **Optimizations | Parallel tests**，将测试套件拆分成多个较小的批次，每批由单独的构建代理处理。这样可以显著缩短总运行时间，但会使用更多资源。要启用并行测试，请修改流水线的 YAML 配置，添加如下所示的 `parallelism` 设置：

```yaml
    ...
    allow-reuse: false
    parallelism: 3
```

**Allow reuse** 优化选项指定在流水线配置和源代码都没有变化时，TeamCity 是否应跳过任务的重复执行。

更多信息请参阅[作业设置](https://www.jetbrains.com/help/teamcity/job-settings.html)和 [Gradle 构建步骤](https://www.jetbrains.com/help/teamcity/gradle.html)。

### 构建 Android 调试包 {id=build-the-android-debug-package}

按如下方式修改流水线的 YAML 配置：

```yaml
jobs:
  Job1:
    name: Run tests
    ...
    Job2:
      name: Build Android
      steps:
        - type: gradle
          jdk-home: '%\env.JDK_17_0%'
          tasks: ':mobile:assembleDebug'
          use-gradle-wrapper: true
      files-publication:
        - path: mobile/build/outputs/apk/debug/*.apk
          share-with-jobs: false
          publish-artifact: true
      runs-on:
        self-hosted:
          - requirement: exists
            name: Android home
            parameter: env.ANDROID_HOME
      dependencies:
        - Job1
```

* `requirement` 块确保该作业只会分配给安装了 Android SDK 的代理。
* `dependencies` 部分确保该作业只在 `Job1` 成功完成后启动。

### 构建 iOS 模拟器应用 {id=build-the-ios-simulator-application}

最后，将以下内容添加到流水线的 YAML 配置中：

```yaml
jobs:
  Job1:
    ...
  Job2:
    ...
  Job3:
    name: Build iOS
    steps:
      - type: script
        script-content: |-
          xcodebuild build \
            -project JetcasterMigration/JetcasterMigration.xcodeproj \
            -configuration Debug \
            -scheme JetcasterMigration \
            -sdk iphonesimulator \
            -derivedDataPath ./build \
            -verbose
    files-publication:
      - path: build/Build/Products/Debug-iphonesimulator/**/*
        share-with-jobs: false
        publish-artifact: true
    dependencies:
      - Job1
```

**Build iOS** 与前两个作业不同，它使用通用的[命令行构建步骤](https://www.jetbrains.com/help/teamcity/command-line.html)，可以运行命令或调用代理所在计算机上安装的任意工具。

`dependencies` 部分指定了对 `Job1` 的依赖。这意味着 **Build Android** 和 **Build iOS** 作业可以并行运行，但都要等 `Job1` 中的测试流程完成后才能启动。

> 使用构建配置时，可以将 Script 构建步骤替换为专用的 [Xcode Project 步骤](https://www.jetbrains.com/help/teamcity/xcode-project.html)。
>
{style="tip"}

## 运行流水线 {id=run-the-pipeline}

点击右上角的 **Save and Run** 启动工作流。作业完成后，可以在构建日志旁的 **Artifacts** 选项卡中查看它发布的制品。

<img src="teamcity-kmp-artifacts.png" alt="TeamCity 制品" width="450"/>

`Job1` 还会显示 **Tests** 选项卡，供你检查测试结果。

<img src="teamcity-kmp-tests.png" alt="TeamCity 测试" width="450"/>

## 下一步 {id=what-s-next}

你可以继续修改这个示例，使用更多功能：

* **通过 VCS 连接添加流水线**
 
  [向项目添加新流水线](#create-a-new-project)时，选择 **GitHub** 而非 **Any Git URL**。这样，后续基于 GitHub 的项目就无需重新配置 VCS 访问权限，还能使用额外的流水线功能：

    * TeamCity 可以直接向 GitHub [发布运行状态](https://www.jetbrains.com/help/teamcity/create-and-edit-pipelines.html#Publish+Run+Statuses+to+VCS)（成功、失败或运行中）。
    * [**On new changes** 触发器](https://www.jetbrains.com/help/teamcity/pipeline-settings.html#On+New+Changes)和 [**Repository** 条目](https://www.jetbrains.com/help/teamcity/pipeline-settings.html#Repository)中会出现 **Pull requests** 开关，
      让你可以跟踪和构建尚未提交到稳定分支的更改。

* **探索高级构建配置**

  从流水线切换到[构建配置](https://www.jetbrains.com/help/teamcity/configuring-general-settings.html)，即可使用高级功能：

    * 使用[构建链](https://www.jetbrains.com/help/teamcity/build-chain.html)和[组合配置](https://www.jetbrains.com/help/teamcity/composite-build-configuration.html)运行工作流中的指定部分。
      例如，只运行 **Test &rarr; Build iOS**，不触发 **Build Android**，或单独运行测试配置。
    * 使用 JetBrains 提供的完整构建步骤、社区方案以及 [GitHub Releases](https://blog.jetbrains.com/teamcity/2025/09/teamcity-github-releases-plugin/) 等非内置步骤。
    * 在 [Kubernetes 集群中部署代理](https://www.jetbrains.com/help/teamcity/setting-up-teamcity-for-kubernetes.html)，或将该集群用作[外部执行器](https://www.jetbrains.com/help/teamcity/kubernetes-executor.html)。
    * 设置与[问题跟踪器](https://www.jetbrains.com/help/teamcity/integrating-teamcity-with-issue-tracker.html)和[机密保管库](https://www.jetbrains.com/help/teamcity/hashicorp-vault.html)的集成。
