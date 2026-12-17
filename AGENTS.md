# Kotlin 中文文档维护与部署

本仓库维护七个上游和两个独立的 Writerside 实例。「语言」站点（`kr`）整合六个上游，「多平台」站点（`mpd`）单独构建。只做翻译时，从「编辑与验证」开始。同步上游时，先按仓库核对增量。只有任务包含发布时才将站点源码推送到 `main`。构建和部署由 GitHub Actions 完成，禁止提交部署 ZIP。

## 上游与同步基线

从 [译者说](docs/topics/translator-says.md) 核对仓库和分支，从 [docs/v.list](docs/v.list) 读取上次同步的完整提交 SHA。译者说通过 `%变量名%` 展示各库基线。每个上游独立计算增量，不能用本仓库的 `HEAD`、Kotlin 版本号或已发布的 ZIP 代替基线。

| GitHub 上游 | 分支 | 基线变量 | 本地目录树 | 主目录引用的片段 |
| --- | --- | --- | --- | --- |
| `JetBrains/kotlin-web-site` | `master` | `commitId` | `docs/kr.tree` | 主目录，首页为 `home.topic` |
| `Kotlin/kotlinx.coroutines` | `master` | `coroutinesCommitId` | `docs/kc.tree` | `coroutines` |
| `JetBrains/lincheck` | `master` | `lincheckCommitId` | `docs/kl.tree` | `lincheck` |
| `Kotlin/api-guidelines` | `main` | `apiGuidelinesCommitId` | `docs/api-guidelines.tree` | `api-guidelines` |
| `Kotlin/dokka` | `master` | `dokkaCommitId` | `docs/dokka.tree` | `dokka` |
| `Kotlin/kotlinx.serialization` | `master` | `serializationCommitId` | `docs/serialization.tree` | `serialization` |
| `JetBrains/kotlin-multiplatform-dev-docs` | `master` | `multiplatformCommitId` | `multiplatform/mpd.tree` | 独立站点，首页为 `get-started.topic` |

### 同步多平台文档

- 第七个仓库的根目录对应本地 `multiplatform/`。核对 `topics/`、`images/`、`snippets/`、`mpd.tree`、`writerside.cfg`、`labels.list`、`keymap.xml`、`v.list`、`cfg/` 及许可证。保留独立的模块、资源、版本变量、中文目录和站点地址。上游统计、搜索凭据、IDE 和 CI 配置不导入。
- `mpd` 有自己的 `HelpTOC.json`、`config.json` 和图片目录。不要把它作为第六个片段加入 `kr.tree`。更新同步基线时改主站 `docs/v.list` 中的 `multiplatformCommitId`，与译者说核对。
- 保留上游跨站链接。双站打包时只将另一个包内存在的文档地址改为相对路径，并保留原锚点。编辑标题时注意同名章节的 ID 及跨站锚点。

### 同步序列化文档

- 从上游 `docs-website/` 读取 Writerside 文档，将 `serialization.tree`、`topics/` 和 `images/` 映射到本地 `docs/` 下的对应位置。上游 `docs/` 中的旧版指南不参与站点同步。
- 保留 `docs/serialization.tree` 的中文导航。主站通过 `docs/writerside.cfg` 注册 `serialization`，由 `docs/kr.tree` 的 `<include from="serialization" element-id="serialization"/>` 引入。链接到已收录的指南时使用本地主题名，如 `serialization.md`。API 参考仍指向 `kotlinlang.org/api/`。
- `serializationCommitId` 只记录上游提交。示例共用主站的 `kotlinVersion`、`serializationVersion`、`kotlinxIoVersion` 和 `okioVersion`。核对上游 `docs-website/v.list` 和 `labels.list`，合并缺少的定义，避免用独立站点的配置覆盖主站版本。

## 拉取与优选

1. 在仓库根目录运行 `git status --short --branch` 和 `git remote -v`，保留已有工作区修改。`origin` 指向中文仓库。上游可使用已核对的同名 remote，也可直接使用 URL。
2. 逐库执行下列 PowerShell 示例，按表替换仓库、分支和变量名。每次 fetch 成功后立即保存目标 SHA，下一次 fetch 会改写 `FETCH_HEAD`。

   ```powershell
   $repo = 'JetBrains/kotlin-web-site'
   $branch = 'master'
   $key = 'commitId'
   [xml]$vars = Get-Content -LiteralPath docs/v.list -Raw -Encoding utf8
   $base = $vars.SelectSingleNode("//var[@name='$key']").value
   if ($base -notmatch '^[0-9a-f]{40}$') { throw "检查 docs/v.list 中的 $key" }
   git fetch --no-tags "https://github.com/$repo.git" $branch
   if ($LASTEXITCODE -ne 0) { throw "拉取 $repo 失败" }
   $target = git rev-parse --verify 'FETCH_HEAD^{commit}'
   if ($LASTEXITCODE -ne 0) { throw "无法确定 $repo 的目标提交" }
   git merge-base --is-ancestor $base $target
   if ($LASTEXITCODE -ne 0) { throw "核对 $repo 的基线对象、分支和历史" }
   git log --reverse --oneline "$base..$target"
   git diff --name-status -M $base $target
   ```

3. 先看完整路径变化，再用 `git ls-tree -r --name-only` 分别检查新旧提交的文档入口，用 `git diff -M $base $target -- <上游路径>` 审阅差异。按各自的 `.tree`、主题文件名和引用关系定位本地文件。各来源共享 `docs/topics/`、`docs/images/` 和 `docs/snippets/`，留意同名文件和跨目录移动。
4. 优选正文、目录、图片、示例、变量和相关配置的变更。暂存区干净、提交只涉及所需文件且路径一致时，可用 `git cherry-pick --no-commit <SHA>` 逐个应用并检查暂存区。暂存区已有其他修改、提交混有无关文件或路径不同时，按文件或片段移植。不要整库合并或用上游目录覆盖中文站。
5. 对照旧英文、新英文和本地译文合并。保留未变段落的中文，按语义更新有变化的段落。新增或未译内容可保留英文并列出待译项。重命名时迁移已有译文，删除前检查其他目录树和链接，必要时更新 `docs/redirection-rules.xml`。
6. 该库范围内的文档变更全部处理并验证后，将对应变量更新到实际覆盖的完整 SHA。若有遗漏或冲突，保留原基线并报告原因。单独核对版本、发布日期和发布说明链接等变量。交付时逐库列出起止 SHA、变更、待译项和验证结果。

## 编辑与验证

- 用 IntelliJ IDEA 的 Writerside 插件打开项目，两个模块入口为 [docs/writerside.cfg](docs/writerside.cfg) 和 [multiplatform/writerside.cfg](multiplatform/writerside.cfg)。保留 `docs/kr.tree` 中的中文导航、译者说和五个 `<include>`，以及 `docs/cfg/` 中的站点地址、样式、统计和页脚设置。
- 遵循 `.editorconfig`，使用 UTF-8 和 LF。保留 Markdown 硬换行、Writerside 标签、`%变量%`、代码示例和链接目标。翻译标题时保留显式 ID，原有自动锚点被引用时补上稳定 ID。
- 检查变更涉及的目录项、片段、变量、图片和跨页锚点。在 Writerside 预览受影响页面和主目录，查看构建报告中的新增错误。运行 `git diff --check` 和 `git diff --cached --check`，结合 `git status --short` 检查新增文件、冲突和误改。无法构建时说明已做的静态检查及未验证项。

### Kotlin 站点组件

- 标准 Writerside 的 IDE 预览和 Web Help 会省略部分上游扩展属性。保留主题中的按钮、练习、进度和列表属性。修改这些属性、按钮文字、相关版本变量、目录树或练习测试文件后，运行 `python tools/writerside_components.py`，将生成的 `docs/cfg/static/components-data.js` 与源文件一起维护。用 `python tools/writerside_components.py --check` 检查数据是否过期。
- `docs/cfg/thirdparty/custom-settings.html` 先加载组件数据，再加载 `static/components.js`。保持两个脚本的顺序，在 Writerside 初始化 Playground 前注入隐藏测试。保持 `automaticLinkSummaries` 开启，脚本按上游目录树限定链接摘要范围。
- 预览和独立构建都要抽查。打开 Kotlin 之旅的 Hello World 练习，检查编辑器目标为 JUnit、参考答案不含测试代码、滚动到练习后欢迎页显示已读进度。检查协程概览的按钮和中文悬浮摘要、初级类教程的自动编号，以及 API 参考的卡片。标准预览使用 `static/components.js`、`static/components-data.js` 和 `static/custom.css`。官网构建器原生处理练习、进度和按钮，在临时副本中移除这些兼容脚本的引用，并恢复卡片面板。

## 构建与部署

1. 运行 `python tools/build_site.py build`，默认使用 Docker 的 `ked-websites-stable` 镜像分别构建 `kotlin-docs-cn/kr` 和 `kotlin-multiplatform-docs/mpd`。可用 `--builder /path/to/idea.sh` 指定安装了对应 Supernova 的 Linux 构建器。构建在临时副本中进行，检查 `build/{kr,mpd}-report.html`，有错误时不替换部署包。
2. 默认预览在线加载 Kotlin 官网的前端资源，需联网，资源可能变化。正式发布前确认前端使用条件和版本。使用有权分发的静态前端时传入 `--frontend <目录>`，目录应包含 `app.js`、`app.css` 和所有动态加载的资源。双站共用 `docs/cfg/static/sections.js` 与 `sections.css`，两包各自携带一份。默认输出至被忽略的 `build/`。运行 `python tools/build_site.py serve`，从 [语言](http://127.0.0.1:18798/kotlin/home.html) 切到 [多平台](http://127.0.0.1:18798/kotlin/multiplatform/get-started.html)，再切回语言。检查桌面和手机目录、选中状态、跨站链接和图片。IDEA 内置主站预览的多平台按钮也使用该默认端口。

3. 正式发布由 [Publish Kotlin docs](.github/workflows/publish.yml) 负责。提交源码、配置、工具和相关文档。推送到 `main` 时，`docs/**`、`multiplatform/**`、`tools/**` 或该工作流变化会触发发布。也可在 Actions 中选择 `main` 手动运行。不要把本地 ZIP 复制到仓库根目录或手工上传到服务器。
4. Actions 在 Linux 上检查组件和单元测试，使用 Docker 从同一提交构建双站。检查上传的 Writerside 报告、三个 ZIP 的完整性及搜索记录。通过后由 `tools/deploy.sh` 在 GitHub 运行器解压，校验 SSH 主机公钥和服务器上的 rsync。按内容校验和执行文件级增量同步，四路并行上传语言页面、语言图片、多平台页面、多平台图片，分别写入 `TARGET/`、`TARGET/images/`、`TARGET/multiplatform/`、`TARGET/multiplatform/images/`。页面任务排除独立同步的子目录。查看 Actions 的 Parallel rsync 步骤，按 KR、KR-images、MPD、MPD-images 标签查看实时进度、速率和文件统计。任何一路失败都阻止后续索引更新。保留远端其他文件，删除或改名时检查旧 URL 和重定向。
5. 服务器使用仓库 Actions Secrets 中的 `HOST`、`PORT`、`USER`、`PRIVATE_KEY`、`SSH_HOST_KEY`（已核验的主机公钥类型和 Base64 公钥）及 `TARGET`（绝对路径）。不得在日志、源码或构建产物中泄露凭据。

### 文档更新后的 Algolia 同步

- 每次发布页面后，同一工作流从同一批 `build/webHelpKR2.zip`、`build/webHelpMPD2.zip` 自动运行 `python tools/search_index.py --publish`。语言站使用 `kotlin_docs_cn`，多平台站使用 `kotlin_multiplatform_cn`。两个模块的 `cfg/buildprofiles.xml` 仅使用公开查询密钥。写入密钥使用 Actions Secret `ALGOLIA_WRITE_KEY`，限这两个索引及各自的 `_staging` 索引。
- `tools/stabilize_site.py` 使用源文件最后一次 Git 提交日期生成页面和站点地图日期，移除构建时间，统一自动 ID 及其引用、目录和映射顺序、文本换行及 ZIP 元数据。Actions 检出完整历史。保留显式锚点及导航数组顺序。检查报告附件里的 `sha256.json`，其中按包列出了每个文件的 SHA-256。
- 索引脚本按 `parent` 分组读取正式索引，关闭结果去重，核对读取总数。按 `objectID` 比较完整记录，先批量写入新增和修改项，再删除失效项。仅更新变化的设置，不清空或全量替换索引。部分失败时重跑会从远端实际状态继续。禁止并发发布。安装 `lxml` 后可用 `python tools/search_index.py` 离线检查，不加 `--publish`。
- 验证可复现性时，在第一次部署成功后对同一 `main` 提交手动触发第二次完整构建。核对两次清单和 ZIP 的 SHA-256，第二次四路 rsync 合计应为 0 个文件，两个 Algolia 索引的 added、updated、deleted、settings 都应为 0。即使无变化仍须验证中文查询。传输校验信息和保存 Actions 报告不计入站点文件数。
- 部署与搜索都成功才算发布完成。索引失败时页面可能已更新，检查失败步骤及密钥权限，修复后重跑当前版本的工作流。避免重跑已过时的提交。
- 核对本次提交的 Actions 结果，访问[首页](https://docs.namichong.com/kotlin/)、[同步记录](https://docs.namichong.com/kotlin/translator-says.html#current-commit-id) 和[多平台入口](https://docs.namichong.com/kotlin/multiplatform/get-started.html)，检查七个 SHA、双站目录、图片、切换和变更页面。分别搜索“协程基础”和“共享代码”，确认结果跳转到中文页面及正确章节。
