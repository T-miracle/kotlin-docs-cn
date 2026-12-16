[//]: # (title: 教程：将库发布到 Maven Central)

本教程将介绍如何将 Kotlin Multiplatform 库发布到 [Maven Central](https://central.sonatype.com/) 仓库。

发布库需要完成以下步骤：

1. 准备凭据，包括 Maven Central 账号和用于签名的 PGP 密钥。
2. 在库项目中配置发布插件。
3. 向发布插件提供凭据，以便插件对制品进行签名并上传。
4. 在本地或通过持续集成运行发布任务。

本教程假设你满足以下条件：

* 正在创建一个开源库。
* 将库的代码存放在 GitHub 仓库中。
* 使用 macOS 或 Linux。如果你使用 Windows，请使用 [GnuPG 或 Gpg4win](https://gnupg.org/download) 生成密钥对。
* 尚未在 Maven Central 上注册，或已有可用于[发布到 Central Portal](https://central.sonatype.org/publish-ea/publish-ea-guide/) 的账号
  （2024 年 3 月 12 日之后创建，或已由支持团队迁移到 Central Portal）。
* 使用 GitHub Actions 进行持续集成。

> 如果你的环境有所不同，这里的大部分步骤仍然适用，
> 但你可能需要根据实际情况做些调整。
> 
> 一项[重要限制](multiplatform-publish-lib-setup.md#host-requirements)是，
> Apple 目标必须在运行 macOS 的计算机上构建。
> 
{style="note"}

## 示例库 {id=sample-library}

本教程以 [fibonacci](https://github.com/Kotlin/multiplatform-library-template/) 库为例。你可以参考该仓库的代码，了解发布配置的工作方式。

如果要复用这些代码，**务必将所有示例值替换为自己项目的值**。

## 准备账号和凭据 {id=prepare-accounts-and-credentials}

要将库发布到 Maven Central，请先在 [Maven Central](https://central.sonatype.com/) 门户登录或注册新账号。

### 选择并验证命名空间 {id=choose-and-verify-a-namespace}

你需要一个经过验证的命名空间，才能在 Maven Central 上唯一标识库的制品。

Maven 制品通过[坐标](https://central.sonatype.org/publish/requirements/#correct-coordinates)标识，例如 `com.example:fibonacci-library:1.0.0`。坐标由三部分组成，以冒号分隔：

* `groupId`：采用反向域名格式，例如 `com.example`。
* `artifactId`：库本身的唯一名称，例如 `fibonacci-library`。
* `version`：版本字符串，例如 `1.0.0`。版本可以是任意字符串，但不能以 `-SNAPSHOT` 结尾。

在 Maven Central 上注册的命名空间决定了 `groupId` 的可用范围。例如，注册 `com.example` 命名空间后，可以发布 `groupId` 为 `com.example`、`com.example.libraryname`、`com.example.module.feature` 等值的制品。

登录 Maven Central 后，转到 [Namespaces](https://central.sonatype.com/publishing/namespaces) 页面。点击 **Add Namespace** 按钮，注册命名空间：

<tabs>
<tab id="github" title="使用 GitHub 仓库">

如果你没有自己的域名，可以用 GitHub 账号创建命名空间：

1. 输入 `io.github.<your username>` 作为命名空间，例如 `io.github.kotlinhandson`，然后点击 **Submit**。
2. 复制新建命名空间下显示的 **Verification Key**。
3. 使用刚才指定的用户名登录 GitHub，创建一个以验证密钥为名称的公开仓库，
   例如 `http://github.com/kotlin-hands-on/ex4mpl3c0d`。
4. 返回 Maven Central，点击 **Verify Namespace** 按钮。验证成功后，就可以删除
   刚才创建的仓库。

</tab>
<tab id="domain" title="使用域名">

要将自己拥有的域名用作命名空间，请按以下步骤操作：

1. 以反向域名格式输入命名空间。如果域名为 `example.com`，请输入 `com.example`。
2. 复制显示的 **Verification Key**。
3. 新建一条 DNS TXT 记录，将验证密钥作为记录内容。

   有关如何在不同域名注册商处完成此操作，请参阅 [Maven Central 常见问题解答](https://central.sonatype.org/faq/how-to-set-txt-record/)。
4. 返回 Maven Central，点击 **Verify Namespace** 按钮。验证成功后，就可以删除
   刚才创建的 TXT 记录。

</tab>
</tabs>

#### 生成密钥对 {id=generate-a-key-pair}

在发布到 Maven Central 前，需要使用 [PGP 签名](https://central.sonatype.org/publish/requirements/gpg/)对制品进行签名，让用户能够验证制品的来源。

为此，先生成一个密钥对：

* _私钥_用于对制品进行签名，切勿与他人共享。
* _公钥_可以与他人共享，供他们验证制品的签名。

<tabs group ="key-pair-tools">
<tab title="使用 Kotlin Gradle 插件" group-key="kgp">

Kotlin Gradle 插件提供了用于生成密钥对的 Gradle 任务。

1. 使用以下命令生成密钥对。请按以下格式提供私钥库的密码和你的姓名：

    ```bash
    ./gradlew -Psigning.password=example-password generatePgpKeys --name "John Smith <john@example.com>"
    ```

   密钥对保存在 `build/pgp` 目录中。

2. 将密钥对从 `build/pgp` 目录移至安全位置，以免意外删除或遭到未经授权的访问。

</tab>
<tab title="使用 gpg 工具" group-key="gpg">

你可以从 [GnuPG 网站](https://gnupg.org/download/index.html)获取用于管理签名的 `gpg` 工具，也可以通过 [Homebrew](https://brew.sh/) 等包管理器安装：

```bash 
brew install gpg
```

1. 使用以下命令开始生成密钥对，并按提示提供必要信息：

    ```bash
    gpg --full-generate-key
    ```

2. 选择密钥类型时，采用推荐的默认设置。
   可以留空并按 <shortcut>Enter</shortcut> 接受默认值。

    ```text
    Please select what kind of key you want:
        (1) RSA and RSA
        (2) DSA and Elgamal
        (3) DSA (sign only)
        (4) RSA (sign only)
        (9) ECC (sign and encrypt) *default*
        (10) ECC (sign only)
        (14) Existing key from card
    Your selection? 9
    
    Please select which elliptic curve you want:
        (1) Curve 25519 *default*
        (4) NIST P-384
        (6) Brainpool P-256
    Your selection? 1
    ```

   > 撰写本文时，默认设置是使用 `Curve 25519` 的 `ECC (sign and encrypt)`。
   > 较早版本的 `gpg` 可能默认使用 `3072` 位的 `RSA` 密钥。
   >
   {style="note"}

3. 当系统提示指定密钥有效期时，可以选择默认选项，即永不过期。

   如果选择创建在指定时间后自动过期的密钥，则需要在密钥过期时[延长有效期](https://central.sonatype.org/publish/requirements/gpg/#dealing-with-expired-keys)。

    ```text
    Please specify how long the key should be valid.
        0 = key does not expire
        <n>  = key expires in n days
        <n>w = key expires in n weeks
        <n>m = key expires in n months
        <n>y = key expires in n years
    Key is valid for? (0) 0
    Key does not expire at all
    
    Is this correct? (y/N) y
    ```

4. 输入姓名、电子邮件地址和可选的备注，将密钥与身份关联起来。
   备注字段可以留空：

    ```text
    GnuPG needs to construct a user ID to identify your key.

    Real name: Jane Doe
    Email address: janedoe@example.com
    Comment:
    You selected this USER-ID:
        "Jane Doe <janedoe@example.com>"
    ```

5. 输入用于加密密钥的口令，然后按提示再次输入。

   请妥善保管此口令并对其保密。稍后给制品签名时，你需要使用该口令访问私钥。

6. 使用以下命令查看刚刚创建的密钥：

   ```bash
   gpg --list-keys
   ```

   输出类似于：

    ```text
    pub   ed25519 2024-10-06 [SC]
          F175482952A225BFD4A07A713EE6B5F76620B385CE
    uid   [ultimate] Jane Doe <janedoe@example.com>
          sub   cv25519 2024-10-06 [E]
    ```

    接下来的步骤会用到输出中由一长串字母和数字组成的密钥标识符。

</tab>
</tabs>

#### 上传公钥 {id=upload-the-public-key}

要让 Maven Central 接受你的公钥，需要先[将公钥上传到密钥服务器](https://central.sonatype.org/publish/requirements/gpg/#distributing-your-public-key)。可用的密钥服务器有多个，这里默认使用 `keyserver.ubuntu.com`。

<tabs group ="key-pair-tools">
<tab title="使用 Kotlin Gradle 插件" group-key="kgp">

Kotlin Gradle 插件提供了用于上传公钥的 Gradle 任务。

运行以下命令并指定公钥路径，上传你的公钥：

```bash
./gradlew uploadPublicPgpKey --keyring /path_to/build/pgp/public_KEY_ID.asc
```

</tab>
<tab title="使用 gpg 工具" group-key="gpg">

要让 Maven Central 接受你的公钥，需要先[将公钥上传到密钥服务器](https://central.sonatype.org/publish/requirements/gpg/#distributing-your-public-key)。可用的密钥服务器有多个，这里默认使用 `keyserver.ubuntu.com`。

运行以下命令，使用 `gpg` 上传公钥。请**将参数中的密钥 ID 替换为你自己的密钥 ID**：

```bash
gpg --keyserver keyserver.ubuntu.com --send-keys F175482952A225BFC4A07A715EE6B5F76620B385CE
```

**导出私钥** {id="export-your-private-key"}

为让 Gradle 项目访问私钥，你需要将私钥导出到文件中。系统会提示你输入创建密钥时使用的口令。

使用以下命令，**传入自己的密钥 ID** 作为参数：

```bash
gpg --armor --export-secret-keys F175482952A225BFC4A07A715EE6B5F76620B385CE > key.gpg
```

这条命令会创建一个包含私钥的 `key.gpg` 文本文件。

> 切勿与任何人共享私钥文件，只有你本人应有权访问它，
> 因为持有私钥的人可以使用你的凭据为文件签名。
>
{style="warning"}

</tab>
</tabs>

## 配置项目 {id=configure-the-project}

### 准备库项目 {id=prepare-your-library-project}

如果你从模板项目开始开发库，现在可以将项目中的默认名称改为自己库的名称，包括库模块名称和顶层 `build.gradle.kts` 文件中的根项目名称。

如果项目包含 Android 目标，请按照[准备发布 Android 库的步骤](https://developer.android.com/build/publish-library/prep-lib-release)操作。至少需要为库[指定合适的命名空间](https://developer.android.com/build/publish-library/prep-lib-release#choose-namespace)，以便编译资源时生成唯一的 `R` 类。请注意，此命名空间与[之前创建的](#choose-and-verify-a-namespace) Maven 命名空间不同。

```kotlin
// build.gradle.kts

android {
    namespace = "io.github.kotlinhandson.fibonacci"
}
```

### 设置发布插件 {id=set-up-the-publishing-plugin}

本教程使用 [vanniktech/gradle-maven-publish-plugin](https://github.com/vanniktech/gradle-maven-publish-plugin) 来简化向 Maven Central 发布制品的流程。你可以[了解该插件的优势](https://vanniktech.github.io/gradle-maven-publish-plugin/#advantages-over-maven-publish)，并参阅[插件文档](https://vanniktech.github.io/gradle-maven-publish-plugin/central/)了解用法和可用的配置选项。

要将插件添加到项目中，请将以下代码行添加到库模块的 `build.gradle.kts` 文件中的 `plugins {}` 块：

```kotlin
// <module directory>/build.gradle.kts

plugins {
    id("com.vanniktech.maven.publish") version "%vanniktechPublishPlugin%" 
}
```

> 要查看插件的最新可用版本，请访问其 [Releases 页面](https://github.com/vanniktech/gradle-maven-publish-plugin/releases)。
> 
{style="note"}

在同一文件中添加以下配置，务必按自己的库修改所有值：

```kotlin
// <module directory>/build.gradle.kts

mavenPublishing {
    publishToMavenCentral()
    
    signAllPublications()
    
    coordinates(group.toString(), "fibonacci", version.toString())
    
    pom { 
        name = "Fibonacci library"
        description = "A mathematics calculation library."
        inceptionYear = "2024"
        url = "https://github.com/kotlin-hands-on/fibonacci/"
        licenses {
            license {
                name = "The Apache License, Version 2.0"
                url = "https://www.apache.org/licenses/LICENSE-2.0.txt"
                distribution = "https://www.apache.org/licenses/LICENSE-2.0.txt"
            }
        }
        developers {
            developer {
                id = "kotlin-hands-on"
                name = "Kotlin Developer Advocate"
                url = "https://github.com/kotlin-hands-on/"
            }
        }
        scm {
            url = "https://github.com/kotlin-hands-on/fibonacci/"
            connection = "scm:git:git://github.com/kotlin-hands-on/fibonacci.git"
            developerConnection = "scm:git:ssh://git@github.com/kotlin-hands-on/fibonacci.git"
        }
    }
}
```

> 你也可以使用 [Gradle 属性](https://docs.gradle.org/current/userguide/build_environment.html)进行配置。
> 
{style="tip"}

其中最重要的设置包括：

* `coordinates`，指定库的 `groupId`、`artifactId` 和 `version`。
* 发布库时使用的[许可证](https://central.sonatype.org/publish/requirements/#license-information)。
* [开发者信息](https://central.sonatype.org/publish/requirements/#developer-information)，
  列出库的作者。
* [源代码管理（SCM）信息](https://central.sonatype.org/publish/requirements/#scm-information)，
  指定库源代码的托管位置。

### 在本地运行检查 {id=run-local-checks}

将项目发布到 Maven Central 之前，最好先在本地检查项目配置是否正确。

#### 在本地检查签名 {id=check-signing-locally}

运行以下命令，验证签名密钥是否已正确配置：

```bash
./gradlew checkSigningConfiguration
```

这个 Gradle 任务会检查你的公钥是否已上传到 `keyserver.ubuntu.com` 或 `keys.openpgp.org` 密钥服务器。

如果任务报错，请查看输出，了解具体的修复方法。

#### 在本地检查 `pom.xml` 文件 {id=check-the-pom-xml-file-locally}

要将库发布到 Maven Central，`pom.xml` 文件必须满足 Maven Central 的[要求](https://central.sonatype.org/publish/requirements/#required-pom-metadata)。

针对计划发布的每个库，运行以下命令，将 `<PUBLICATION_NAME>` 替换为发布项名称：

```bash
./gradlew checkPomFileFor<PUBLICATION_NAME>Publication
```

使用 [vanniktech/gradle-maven-publish-plugin](https://github.com/vanniktech/gradle-maven-publish-plugin) 时，发布项通常名为 `Maven`。此时，任务命令如下：

```bash
./gradlew checkPomFileForMavenPublication
```

如果任务报错，请查看输出，了解具体的修复方法。

## 使用持续集成发布到 Maven Central {id=publish-to-maven-central-using-continuous-integration}

### 生成用户令牌 {id=generate-the-user-token}

Maven Central 需要通过 Maven 访问令牌授权你的发布请求。打开 [Setup Token-Based Authentication](https://central.sonatype.com/usertoken) 页面，点击 **Generate User Token** 按钮。

输出类似于下面的示例，包含用户名和密码。Maven Central 不会存储这些凭据，如果丢失，就需要重新生成。

```xml
<server>
    <id>${server}</id>
    <username>l2nfaPmz</username>
    <password>gh9jT9XfnGtUngWTZwTu/8141keYdmQpipqLPRKeDLTh</password>
</server>
```

### 在 GitHub 中添加机密 {id=add-secrets-to-github}

为了在 GitHub Actions 工作流中使用发布所需的密钥和凭据，同时确保它们不会泄露，需要将这些值保存为机密。

1. 在 GitHub 仓库的 **Settings** 页面中，点击 **Security** | **Secrets and variables** | **Actions**。
2. 点击 `New repository secret` 按钮，添加以下机密：

   * `MAVEN_CENTRAL_USERNAME` 和 `MAVEN_CENTRAL_PASSWORD` 分别对应在 Central Portal 网站上[生成用户令牌](#generate-the-user-token)
     时得到的用户名和密码。
   * `SIGNING_KEY_ID` 是签名密钥标识符的**最后 8 个字符**。例如，`20B385CE` 是以下标识符对应的密钥 ID：
     `F175482952A225BFC4A07A715EE6B5F76620B385CE`。
   * `SIGNING_PASSWORD` 是生成 GPG 密钥时设置的口令。
   * `GPG_KEY_CONTENTS` 应包含[你的 `key.gpg` 文件](#export-your-private-key)的全部内容。

   ![在 GitHub 中添加机密](github-secrets.png){width=700}

下一步配置持续集成（CI）时会用到这些机密的名称。

### 将 GitHub Actions 工作流添加到项目中 {id=add-a-github-actions-workflow-to-your-project}

你可以配置持续集成来自动构建和发布库。这里以 [GitHub Actions](https://docs.github.com/en/actions) 为例。

首先，在仓库的 `.github/workflows/publish.yml` 文件中添加以下工作流：

```yaml
# .github/workflows/publish.yml

name: Publish
on:
  release:
    types: [released, prereleased]
jobs:
  publish:
    name: Release build and publish
    runs-on: macOS-latest
    steps:
      - name: Check out code
        uses: actions/checkout@v4
      - name: Set up JDK 21
        uses: actions/setup-java@v4
        with:
          distribution: 'zulu'
          java-version: 21
      - name: Publish to MavenCentral
        run: ./gradlew publishToMavenCentral --no-configuration-cache
        env:
          ORG_GRADLE_PROJECT_mavenCentralUsername: ${{ secrets.MAVEN_CENTRAL_USERNAME }}
          ORG_GRADLE_PROJECT_mavenCentralPassword: ${{ secrets.MAVEN_CENTRAL_PASSWORD }}
          ORG_GRADLE_PROJECT_signingInMemoryKeyId: ${{ secrets.SIGNING_KEY_ID }}
          ORG_GRADLE_PROJECT_signingInMemoryKeyPassword: ${{ secrets.SIGNING_PASSWORD }}
          ORG_GRADLE_PROJECT_signingInMemoryKey: ${{ secrets.GPG_KEY_CONTENTS }}
```

提交并推送该文件后，每当你在托管项目的 GitHub 仓库中创建一个发行版（包括预发布版），工作流就会自动运行。它会检出当前版本的代码，设置 JDK，然后运行 Gradle 的 `publishToMavenCentral` 任务。

使用 `publishToMavenCentral` 任务时，你仍需在 Maven Central 网站上检查并[手动发布部署内容](#create-a-release-on-github)。也可以使用 `publishAndReleaseToMavenCentral` 任务，完全自动化发布流程。

你还可以将工作流配置为[在向仓库推送标签时触发](https://stackoverflow.com/a/61892639)。

> 上面的脚本通过在 Gradle 命令中添加 `--no-configuration-cache`，为发布任务禁用了 Gradle 的[配置缓存](https://docs.gradle.org/current/userguide/configuration_cache.html)。
> 这是因为发布插件目前不支持配置缓存，
> 详情请参阅这个[尚未解决的问题](https://github.com/gradle/gradle/issues/22779)。
>
{style="tip"}

此操作需要使用你之前保存为[仓库机密](#add-secrets-to-github)的签名信息和 Maven Central 凭据。

工作流配置会自动将这些机密传入环境变量，供 Gradle 构建过程使用。

### 在 GitHub 上创建发行版 {id=create-a-release-on-github}

配置好工作流和机密后，现在可以[创建发行版](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository#creating-a-release)，触发库的发布流程。

1. 确认库的 `build.gradle.kts` 文件中指定的版本号
   正是你要发布的版本号。
2. 打开 GitHub 仓库主页。
3. 点击右侧边栏中的 **Releases**。
4. 点击 **Draft a new release** 按钮。如果之前尚未在此仓库中创建过发行版，
   请点击 **Create a new release** 按钮。
5. 每个发行版都有一个标签。在标签下拉菜单中新建标签，设置发行版标题。
   标签名和标题可以相同。
   
   通常可以让两者都与 `build.gradle.kts` 文件中指定的库版本号一致。

   ![在 GitHub 上创建发行版](create-release-and-tag.png){width=700}

6. 仔细检查此次发布的目标分支，尤其是目标并非默认分支时。为新版本
   添加相应的发行说明。
7. 可以通过描述下方的复选框将发行版标记为预发布版，这适用于
   Alpha、Beta 或 RC 等抢先体验版本。
   
   如果仓库中已有发行版，也可以将此次发布的版本标记为最新版。
8. 点击 **Publish release** 按钮，创建新的发行版。
9. 点击 GitHub 仓库页面顶部的 **Actions** 选项卡。在这里，你会看到新发行版
   已触发发布工作流。
    
   点击该工作流，即可查看发布任务的输出。
10. 工作流运行结束后，转到 Maven Central 的 [Deployments](https://central.sonatype.com/publishing/deployments)
    控制面板。这里应该会出现一个新的部署。

    在 Maven Central 执行检查期间，该部署可能会在 _pending_（等待中）或 _validating_（验证中）状态停留一段时间。

11. 部署进入 _validated_（已通过验证）状态后，检查其中是否包含你上传的所有制品。
    确认无误后，点击 **Publish** 按钮发布这些制品。

    ![发布设置](published-on-maven-central.png){width=700}

    > 发布后，制品需要一段时间才能在 Maven Central 仓库中公开访问，通常约为 15～30 分钟，有时可能需要数小时。
    > 制品被编入索引并可在 [Maven Central 网站](https://central.sonatype.com/)上搜索到，可能还需要更长时间。
    >
    {style="tip"}

如果希望部署通过验证后自动发布制品，请将工作流中的 `publishToMavenCentral` 任务替换为 `publishAndReleaseToMavenCentral`。

## 下一步 {id=what-s-next}

* [进一步了解多平台库的发布配置和要求](multiplatform-publish-lib-setup.md)
* [在 README 中添加 shield.io 徽章](https://shields.io/badges/maven-central-version)
* [使用 Dokka 分享项目的 API 文档](https://kotl.in/dokka)
* [添加 Renovate 以自动更新依赖项](https://docs.renovatebot.com/)
* [在 JetBrains 的搜索平台上推广你的库](https://klibs.io/)
* [在 Kotlin Slack 的 `#feed` 频道中与社区分享你的库](https://kotlinlang.slack.com/)
  （访问 https://kotl.in/slack 注册）。
