[//]: # (title: 为 Kotlin Multiplatform 项目配置 iOS 交付流水线)

本教程将介绍如何为包含 iOS 目标的 Kotlin Multiplatform 项目设置 TeamCity Cloud。你将创建一条持续集成（CI）流水线，在托管的 macOS 构建代理上构建和测试 iOS 应用，配置 Apple 签名凭据，并将构建版本上传到 TestFlight。最后，你将自动化这一流程，让每次向 GitHub 仓库推送代码都触发一次新构建。

从将项目连接到 TeamCity Cloud 到发布 iOS 应用，[Kotlin Multiplatform IDE 插件](https://plugins.jetbrains.com/plugin/14936-kotlin-multiplatform)会在 IDE 中引导你完成整个设置流程。

在此工作流中，TeamCity Cloud 会：

* 提供托管的 macOS 构建代理，无需你自行准备 Mac。
* 为你生成必要的流水线配置。
* 对构建版本进行签名并发布到 [TestFlight](https://developer.apple.com/testflight/)。
* 提供免费的入门套餐，每月包含一定的构建时长和存储空间。

## 创建 TeamCity 流水线 {id=create-the-teamcity-pipeline}

### 从 IDE 开始设置 CI {id=start-ci-setup-from-the-ide}

1. 提交并推送项目更改。如果尚未配置 CI，
   Kotlin Multiplatform IDE 插件会显示提示，邀请你开始设置 CI。
2. 点击 **Configure CI**。
   ![推送更改后出现 Configure CI 提示](ios-pipeline-Configure-CI.png){width=450 style="block"}
   插件会生成在托管的 macOS 构建代理上构建和测试 iOS 应用所需的文件。这些文件会添加到本地项目中，但不会自动提交。
3. 如果尚未安装 TeamCity 插件，IDE 会提示你安装。
   点击 **Install TeamCity plugin**，然后返回设置流程。
   ![安装插件以设置 CI/CD](ios-pipeline-install-plugin.png){width=700 style="block"}

    > 也可以直接从 JetBrains Marketplace 安装 [TeamCity](https://plugins.jetbrains.com/plugin/25142) 插件。
    >
    {style="note"}

4. 当 IDE 显示 **Pipeline is ready** 时，流水线的初始配置就完成了。
   点击 **Continue**，并在出现提示时允许 IDE 将生成的文件添加到 Git。在你将这些文件提交到仓库之前，它们只会保存在本地。

### 创建或连接 TeamCity Cloud 工作区 {id=create-or-connect-a-teamcity-cloud-workspace}

TeamCity 需要通过云工作区在托管的 macOS 构建代理上运行构建。

1. 阅读并接受 TeamCity Cloud 服务条款。
2. 点击 **Create free account**，创建 TeamCity Cloud 账号。

    > TeamCity Cloud 由 JetBrains 托管，提供免费的入门套餐。
    > 免费套餐每月包含一定的构建时长和存储空间，
    > 足以让你免费上手并测试这条流水线。
    > 随着 CI/CD 需求增长，你可以随时升级套餐。
    >
    {style="note"}

3. 在浏览器中点击 **Authorize JetBrains**，授权此次集成。

TeamCity 会创建或连接工作区，并准备构建环境。这个过程通常不到 30 秒。

## 构建 iOS 应用 {id=build-the-ios-app}

工作区准备就绪后，IDE 会自动打开 **TeamCity** 选项卡并启动首次构建。

首次运行时，TeamCity 会使用本地尚未提交的项目文件，在托管的 macOS 构建代理上构建 iOS 应用并运行已配置的测试。这样，在将生成的文件提交到仓库之前，你就能验证流水线是否按预期工作。

![iOS 应用构建成功](ios-pipeline-first-build.png){width=700 style="block"}

自动构建成功后，点击 **Publish to TestFlight** 配置签名和部署。

## 配置 Apple 签名和 TestFlight {id=configure-apple-signing-and-testflight}

要将构建版本上传到 TestFlight，TeamCity 需要 App Store Connect 凭据和 Apple 代码签名凭据。

### 创建 App Store Connect API 密钥 {id=create-an-app-store-connect-api-key}

1. 登录 [App Store Connect](https://appstoreconnect.apple.com/)。
2. 转到 **Users and Access**，选择 **Keys**。
3. 创建一个具有上传应用所需权限的 API 密钥。
4. 下载私钥（`.p8` 文件）。
5. 记下该密钥对应的 **Issuer ID** 和 **Key ID**。

`.p8` 文件只能下载一次，请妥善保管。

### 导出 Apple Distribution 证书 {id=export-an-apple-distribution-certificate}

1. 在 Xcode 中转到 **Settings** | **Accounts**，或打开 [Apple 开发者门户](https://developer.apple.com/account/)，
   然后创建或找到你的 Apple Distribution 证书。
2. 在 Mac 上打开 **Keychain Access**（钥匙串访问），在 **My Certificates** 下找到该证书。
3. 右键点击证书，选择 **Export**，将其保存为 `.p12` 文件。
4. 设置导出密码并妥善保管，稍后会用到。

> 如果没有可用的 Mac，可以在 Windows 或 Linux 上使用 OpenSSL
> [生成](https://www.ssl.com/how-to/manually-generate-a-certificate-signing-request-csr-using-openssl/)
> 证书签名请求（CSR），再将获得的证书
> [转换](https://www.ssl.com/how-to/create-a-pfx-p12-certificate-file-using-openssl/)
> 为 `.p12` 文件。
>
{style="note"}

### 在 IDE 中添加 Apple 凭据 {id=add-apple-credentials-in-the-ide}

返回 IDE，填写 **Add Apple signing credentials** 表单。TeamCity 会将这些值作为部署凭据安全存储，不会将其添加到项目源文件中。

|-------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Issuer ID** | 标识你的 App Store Connect API 集成。 |
| **Key ID** | 标识你创建的 API 密钥。 |
| **Private Key** | 从 App Store Connect 下载的 `.p8` 文件。 |
| **Team ID** | 你的 Apple 开发者团队标识符。 |
| **Bundle ID** | 应用的唯一标识符（例如 `com.company.app`），与应用目标中配置的值和 App Store Connect 中列出的值一致。 |
| **Certificate** | 包含私钥的 `.p12` 分发证书。 |
| **.p12 password** | 导出证书时指定的密码。 |
{style="none"}

### 将首个构建版本上传到 TestFlight {id=upload-the-first-build-to-testflight}

添加凭据后，流水线中就会包含签名和部署步骤。

1. 点击 **Deploy to TestFlight**。
    TeamCity 会重新运行流水线，创建已签名的 iOS 构建版本，并将其上传到 App Store Connect。
2. 打开 App Store Connect 或 TestFlight，确认其中已显示该构建版本。

## 自动构建和发布 {id=automate-builds-and-publishing}

### 连接仓库 {id=connect-the-repository}

要自动执行这一流程，请将 GitHub 仓库连接到 TeamCity，让每次推送都触发一次新构建。

1. 部署流水线首次成功运行后，在 IDE 中点击 **Connect repository**。
   TeamCity 会在浏览器中打开并确认仓库已获授权。它会自动检测仓库和分支，并将其关联到流水线。
2. 返回 IDE，提交并推送生成的流水线配置文件。

现在，每当你向配置的分支推送更改时，TeamCity 都会触发流水线。

### 验证流水线 {id=verify-the-pipeline}

iOS 交付流水线已准备就绪！每次向配置的分支推送更改，都会触发 TeamCity 执行以下操作：

1. 在托管的 macOS 构建代理上启动构建。
2. 构建 Kotlin Multiplatform 项目。
3. 运行已配置的测试。
4. 对 iOS 应用进行签名。
5. 将新构建版本上传到 TestFlight。

![iOS 交付流水线已准备就绪](ios-pipeline-success.png){width=700 style="block"}

点击 **Done** 结束设置流程。

从现在起，你只需推送代码，剩下的工作交给 TeamCity 即可。

## 下一步 {id=what-s-next}

* 进一步了解 [TeamCity Cloud 流水线](https://www.jetbrains.com/help/teamcity/cloud/create-and-edit-pipelines.html)，
  自定义更多设置，例如创建其他项目、设置构建代理要求等。
* 了解如何[发布多平台应用](multiplatform-publish-apps.md)。
* [配置 GitHub Actions](github-actions-for-kmp.md)，为 Kotlin Multiplatform 应用实现持续集成。
