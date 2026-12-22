# Kotlin 中文文档（已翻译，维护中）

## 注意

本中文翻译文档会尽量及时同步官方文档，但是不保证每次都能及时更新，如果您介意这一点，请以 [官方文档](https://kotlinlang.org/docs) 为准！

如果您觉得本文档有错误，或者有晦涩难懂的地方，请提交 [issue](https://github.com/T-miracle/kotlin-docs-cn/issues)。

您也可以 Clone [本文档项目](https://github.com/T-miracle/kotlin-docs-cn.git) 进行本地修改，然后给我的分支推送请求。

## 如何启动

在 IntelliJ IDEA 中安装 Writerside 插件，打开项目。语言文档位于 `docs/`，多平台文档位于 `multiplatform/`。两个模块各自维护主题、图片和目录树。

### 本地预览「语言」和「多平台」

使用含完整文档历史的 Git 检出。安装 Python 3.10 或更高版本和 Docker（Linux 容器），在项目根目录运行

```sh
python tools/build_site.py build
python tools/build_site.py serve
```

打开[语言首页](http://127.0.0.1:18798/kotlin/home.html)或[多平台首页](http://127.0.0.1:18798/kotlin/multiplatform/get-started.html)，在目录顶部切换。手机上先打开菜单。按 Ctrl+C 停止预览。修改文档后，先停止服务，重新构建再启动。

IDEA 内置主站预览使用标准 Writerside 前端。要从中切到本地多平台页，也需启动上述预览服务并保留默认端口。

构建脚本使用 Kotlin 官网专用构建器，默认在线加载官网前端。可通过 `--frontend` 指定完整的本地前端目录或 HTTPS 地址。构建产物和检查报告保存在 `build/`，不会替换仓库根目录的发布包。详见 [维护与部署说明](AGENTS.md)。

## 更新 Algolia 搜索索引

两个站点分别使用 `kotlin_docs_cn` 和 `kotlin_multiplatform_cn`。前端的公开搜索密钥在各自的 `cfg/buildprofiles.xml` 中。索引脚本直接读取部署包的页面、章节锚点和版本信息。

在 Python 环境中安装 `lxml`，然后检查构建结果。默认命令只统计和校验，不访问 Algolia。

```shell
python -m pip install lxml
python tools/search_index.py
```

## 发布

将站点源码推送到 `main` 后，[GitHub Actions](.github/workflows/publish.yml) 自动构建并校验两个站点，在运行器解压后通过 rsync 并行增量上传变更文件，在日志中实时显示四路传输进度，再用同一批构建产物按记录增量更新 Algolia。也可以从 Actions 手动运行。无需提交 ZIP。凭据配置、触发路径和上线检查见 [AGENTS.md](AGENTS.md#构建与部署)。

## 如何使用 `WriterSide`

请参阅 [WriterSide 官方文档](https://www.jetbrains.com/help/writerside/discover-writerside.html)

## 当前同步官方提交修订记录

非Fork分支，[点击查看当前修订号](https://docs.namichong.com/kotlin/translator-says.html#current-commit-id)

## 许可范围

T-miracle 为本站独立编写的构建、部署和维护工具采用 [MITNC-1.0](LICENSE-MITNC)。此许可不涵盖上游文档、译文、示例和图片。各上游项目和第三方材料保留各自的许可及版权声明。
