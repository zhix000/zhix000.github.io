# 维护你的学术主页

适用版本：**原版布局（已同步紧凑论文卡片）**  
项目位置：`C:\Users\Administrator\Desktop\homepage\zhicheng-liao-homepage`  
文档更新：2026-12-06

这份操作文档对应你当前的源码，而不只是一般的模板教程。它涵盖修改资料、更新论文、加入论文项目页、预览、发布和排错。当前两个版本内容管理方式相同，主要差别是样式文件和个人介绍的写法。

## 一、先分清三件事

| 内容 | 在哪里 | 用途 |
| --- | --- | --- |
| 源码 | 本项目根目录的 `_config.yml`、`_pages/`、`_data/` 等 | 日常修改这些文件 |
| 本地预览 | `preview/index.html` | 从源码生成，用来检查效果 |
| 线上网站 | `https://zhix000.github.io/` | 上传源码并完成 GitHub Pages 构建后得到的网站 |

**不要把 `preview/index.html` 当成长期维护的源码。** 直接改预览，下一次运行生成工具就会覆盖。也不要把 `C:\Users\...` 或 `file:///C:/...` 写进线上网页链接。

你有两套个人主页版本。部署时选其中一套作为仓库根目录，不能把两个版本的 `_config.yml`、`_pages/about.md` 混着上传到同一位置。给每篇论文增加 `papers/项目名/` 目录，不需要再建一个 GitHub 账户。

## 二、修改信息时应该打开哪个文件？

| 要修改的内容 | 编辑位置 |
| --- | --- |
| 姓名、邮箱、头像、学校简介、GitHub、Scholar | `_config.yml` → `author` |
| 正文自我介绍、研究兴趣、导师 | `_pages/about.md` 开头的介绍部分 |
| News、获奖信息、教育经历 | `_pages/about.md` 对应章节 |
| 论文名称、作者、会议、缩略图、资源链接 | `_data/publications.yml` |
| 论文弹窗中的 BibTeX | `_data/publications.yml` → `bibtex` |
| 可下载的 BibTeX / PDF | `files/` |
| 头像与个人主页论文缩略图 | `images/` |
| 一篇论文自己的项目网站 | `papers/项目名/index.html` 及其 `assets/` |
| 顶部菜单名称、锚点 | `_data/navigation.yml` |
| 导航栏左侧的 Homepage 文字 | `_includes/masthead.html` |
| 本版的外观微调 | `assets/css/research-upgrade.css`；论文卡片覆盖样式为 `assets/css/publication-format.css` |

两份项目的论文卡片都由 `_data/publications.yml` 自动生成。**不要在生成后的 HTML 中逐张手工添加论文。**

## 三、修改个人信息

### 1. 修改资料栏

打开 `_config.yml`，例如：

```yaml
author:
  name          : "Zhicheng Liao"
  avatar        : "images/profile.jpg"
  bio           : "M.S. Student<br>School of Computer Science<br>South China Normal University"
  email         : "zcliao@m.scnu.edu.cn"
  github        : "zhix000"
  googlescholar : "https://scholar.google.com/citations?user=pYJxwA8AAAAJ&hl=en"
  location      : "Guangzhou, China"
  pronouns      : ""
```

`github` 只填用户名；Scholar 填完整 URL。`<br>` 控制资料栏中的换行。代词字段目前留空，因此不会显示。YAML 使用空格缩进，不能用 Tab。

### 2. 修改正文和导师

打开 `_pages/about.md` 顶部的介绍段落。此版本使用 Markdown，例如：

```markdown
Hi! I am **Zhicheng Liao**, an M.S. student ... advised by Prof. **Baoliang Chen**.
```

在保留 front matter（顶部两条 `---` 之间的配置）的情况下，修改正文文字即可。

当前导师姓名为 **Baoliang Chen**。如果更改教育阶段或身份，需要同时检查资料栏 `bio`、正文介绍和 Education，避免三处不一致。

### 3. 更换头像

把新照片放进 `images/`，在 `_config.yml` 更新 avatar 路径即可。当前头像来自你提供的 `scholar.jpg`，图片文件未改动；圆角及面部裁切由 CSS 完成。

如果新照片的构图不同，调整本版样式中的 `div.author__avatar img`：`object-position`、`transform` 和 `transform-origin`。建议另外保留原片；上线使用的副本可适当缩小压缩，以改善加载速度。

## 四、添加一篇论文：完整操作

### 1. 准备文件

例如新增项目标识为 `new-work`，先准备：

```text
images/new-work-overview.png   # 个人主页中的论文预览图
images/new-work-method.png     # 点 Method 后展示的框架图
files/new-work.bib             # 可下载的 BibTeX
files/new-work.pdf             # 可选：可公开的论文 PDF
```

如果只有一张图，overview 和 method 可以填同一路径。路径和文件名区分大小写，尽量使用英文小写与连字符。

### 2. 在 publications.yml 增加一条记录

将以下示例放在 `_data/publications.yml` 最上方；页面按文件中的顺序展示。下面是**结构示例**，标题、年份、作者及链接都需要换成真实信息。

```yaml
- id: "new-work"
  short_title: "New Work"
  title: "Your Actual Paper Title"
  venue: "Actual Conference YEAR"
  authors: ["Zhicheng Liao", "Coauthor One", "Coauthor Two"]
  summary: "One concise sentence about the main contribution."
  citation: "Full conference or journal citation, YEAR."
  image: "/images/new-work-overview.png"
  image_alt: "Description of the research overview"
  figure_caption: "Research overview"
  method_image: "/images/new-work-method.png"
  paper_url: "https://arxiv.org/abs/ACTUAL_ARXIV_ID"
  project: "/papers/new-work/"
  code: "https://github.com/zhix000/ACTUAL_REPOSITORY"
  bib_file: "/files/new-work.bib"
  bibtex: |
    @inproceedings{your_actual_key,
      title={Your Actual Paper Title},
      author={Liao, Zhicheng and Actual, Coauthor},
      booktitle={Actual Conference Name},
      year={YEAR}
    }
```

| 字段 | 是否需要 | 说明 |
| --- | --- | --- |
| `id` | 必填 | 每篇唯一；建议英文小写和连字符，不能与页面其他 ID 重复 |
| `short_title`、`title`、`venue`、`authors` | 必填 | 简称、正式标题、真实发表状态、作者顺序 |
| `summary`、`citation` | 建议填写 | 一句话介绍和正式出处 |
| `image`、`image_alt`、`figure_caption` | 必填 | 预览图、无障碍替代文字、图下的简短说明 |
| `method_image` | 必填 | 当前卡片始终展示 Method；可以与 image 相同 |
| `paper_url` | 必填 | Paper 按钮与论文标题的链接；建议填完整 HTTPS 地址 |
| `project` 或 `website` | 可选 | 论文项目页；本次已给两份主页补齐支持 |
| `arxiv`、`code` | 可选 | 没有就删除该字段，不要留下示例地址 |
| `bib_file`、`bibtex` | 必填 | 下载文件和弹窗内容；两处保持一致 |

`project` 优先于 `website`。二者作用相同，通常只写 `project` 即可。没有这两个字段时，不显示 Project 按钮。只有预印本时写 `arXiv YEAR`；论文接收或正式发表后，再同步更新 venue、citation、BibTeX 和 News。

自己姓名与 `_config.yml` 中的 `author.name` 完全一致时，页面会自动加粗。共同一作、通讯作者符号应以论文真实信息为准。

### 3. BibTeX 要改两处

`publications.yml` 中的 `bibtex` 用于弹窗与复制，`files/new-work.bib` 用于下载。修改其中一个不会自动更新另一个。建议复制同一段 BibTeX 到两处，避免正文、弹窗与下载版本不一致。

### 4. 重新生成并检查

```powershell
python tools/build_preview.py --serve
```

打开 `http://127.0.0.1:8000/`，检查新卡片的作者顺序、图片、Paper / Project / Code、图片放大、BibTeX 复制和下载。

## 五、把论文项目主页放到 papers/项目名/

你参考的 [CHAI 页面](https://linzhiqiu.github.io/papers/chai/) 是个人站点中的一个独立论文项目页。你也可以采用类似 URL 组织方式，但使用自己的论文内容与设计。这里不是复制 CHAI 的论文内容或源码。

### 1. 文件与线上地址的对应关系

| 本地源码文件 | GitHub Pages 构建后的访问地址 |
| --- | --- |
| 个人主页 `_pages/about.md`（permalink 为 `/`） | `https://zhix000.github.io/` |
| `papers/new-work/index.html` | `https://zhix000.github.io/papers/new-work/` |
| `papers/new-work/assets/teaser.svg` | `https://zhix000.github.io/papers/new-work/assets/teaser.svg` |

目录结构建议：

```text
你的个人主页项目根目录/
├── _config.yml
├── _pages/about.md
├── _data/publications.yml
├── images/
├── files/
└── papers/
    ├── new-work/
    │   ├── index.html
    │   └── assets/
    │       ├── style.css
    │       ├── teaser.svg
    │       ├── method.png      # 自己添加
    │       └── demo.mp4        # 可选
    └── another-paper/
        ├── index.html
        └── assets/
```

**`papers/` 放在项目根目录，不放在 `preview/` 或 `docs/` 内。** 文件夹名称就是 URL 的一部分：`new-work` 可以换成 `ma-clip`、`agqg`、`igao` 等实际项目简称。

### 2. 使用附带的项目页模板

两份项目都附带 `docs/templates/paper-page/`。这是带占位文字的静态模板，包括标题、作者、资源区、Abstract、方法图、结果展示与 Citation；它不是你已经完成的论文页面，也没有加入个人主页的论文列表。

在项目根目录运行：

```powershell
python tools/new_paper_page.py new-work
```

这个命令会将模板复制到 `papers/new-work/`。只允许英文小写、数字和连字符；如果该目录已经存在，会停止，**不会覆盖已有论文项目页**。

然后修改：

1. `papers/new-work/index.html`：真实标题、作者、单位、摘要、方法、结果、引用。
2. `papers/new-work/assets/`：自己的图片、视频、CSS。
3. 资源区目前是不可点击的提示文字；将对应 `<span>` 替换成真实链接，例如：

```html
<a class="resource" href="https://arxiv.org/abs/ACTUAL_ID">Paper</a>
<a class="resource" href="https://github.com/zhix000/ACTUAL_REPOSITORY">Code</a>
```

没有的资源直接删掉，不要放假链接。填好内容后删除模板顶部的占位提示。不要把 `new-work` 示例名称或 YEAR、Coauthor、Replace 等占位内容直接发布。

### 3. 在个人主页卡片里加 Project

在这篇论文对应的 YAML 记录中填写：

```yaml
project: "/papers/new-work/"
```

本次已经在两个版本的 `_pages/about.md` 加入可选字段渲染，无需再手工改 HTML 卡片。重新生成后，Paper 旁边就会出现 Project。

如果项目网站已经单独发布，也可以直接写完整地址：

```yaml
project: "https://YOUR_PROJECT_DOMAIN/"
```

`Paper` 指向论文正文，`Project` 指向图文展示网站，`Code` 指向代码仓库。三个链接可以不同，不要把自己的 GitHub 账户页当成每篇论文的代码仓库。

### 4. 检查本地项目页

运行预览服务后访问：

```text
http://127.0.0.1:8000/                  # 个人主页
http://127.0.0.1:8000/papers/new-work/  # 论文项目页
```

预览工具已支持把根目录 `papers/` 同步复制到 `preview/papers/`。修改源码后重新生成，再刷新；服务不会自动监控文件变化。可以按 Ctrl+C 停止，再运行相同命令。

直接双击 `preview/index.html` 时，项目目录链接在 file:// 模式下未必自动打开 index.html，因此项目页联调优先使用上面的 HTTP 服务。

### 5. 使用已有项目网站：例如你已经做好的 IGAO 页面

如果已有一套独立静态项目站点，可以把它的**可发布静态文件**放进 `papers/igao/`：

```text
papers/igao/
├── index.html
├── iqa.html
├── attention.html
└── assets/
```

例如你现有的 IGAO 项目包含这些文件时，应连同 assets 一起复制，不能只复制 index.html。对应论文记录填写 `project: "/papers/igao/"`，然后预览和发布。

不要把另一份个人主页的 `_config.yml`、`.git/`、node_modules、运行缓存或整个源码工程混进论文展示目录。若是 React/Vite/其他前端框架，应先得到可发布的静态构建产物，并将构建基础路径设置为实际子目录；开发服务器源码不能直接当作静态网页上传。

## 六、项目子目录里的链接怎么写？

### 项目页自己的资源：使用相对路径

```html
<link rel="stylesheet" href="assets/style.css">
<img src="assets/method.png" alt="Method overview">
<video controls preload="metadata" poster="assets/poster.jpg">
  <source src="assets/demo.mp4" type="video/mp4">
</video>
<a href="../../">Personal homepage</a>
```

在 `papers/new-work/index.html` 里，`assets/method.png` 指向当前项目的 assets；`../../` 返回个人主页。不要误写 `/assets/method.png`，那会指向整个个人站点根目录的 assets，而不是当前项目目录。

### 个人主页的数据字段：内部路径使用站点路径

`publications.yml` 使用 `/images/...`、`/files/...`、`/papers/...`；主页模板会经 `relative_url` 处理。完整 HTTPS 项目地址则作为外部链接直接使用。

### 静态页面与 Jekyll 页面的区别

推荐的论文项目页是普通 HTML，文件开头**不写** `---` YAML front matter，也不使用 `{{ ... }}` Liquid 表达式。这样它与个人主页的侧栏布局相互独立，按静态文件发布。[Jekyll 静态文件说明](https://jekyllrb.com/docs/static-files/)

如果将来确实要用 Jekyll 布局或 `permalink` 构建项目页，那是另一种做法，需要正确配置 front matter，并用原生 Jekyll 检查输出。本项目的 Python 工具只渲染当前个人主页用到的 Liquid/Markdown 子集，复制 papers 中的静态页面，不代替整个 Jekyll 构建系统。[Jekyll permalink 说明](https://jekyllrb.com/docs/permalinks/)

## 七、修改 News、奖项、教育与导航

这些内容仍在 `_pages/about.md`，不是 `_data/timeline.yml`（timeline.yml 属于另一份独立 refined 设计，不是本指南的两个版本）。

本版 News 使用 Markdown 列表，在 `_pages/about.md` 的 `# 🔥 News` 标题下添加：

```markdown
- *YEAR*: Our paper **Actual Title** was accepted at **Actual Conference**.
```

将 YEAR 等示例值替换成真实信息。新增消息放在最前面。

原版的 Education / Honors 使用 Markdown 列表；侧栏美化版则在英文 HTML 标题后保留 Markdown 列表。更新时保持现有写法即可。日期只写你能确认的精度；未知年份不要补写。

顶部链接在 `_data/navigation.yml`。当前锚点为：

```yaml
main:
  - title: "About Me"
    url: "/#about-me"
  - title: "News"
    url: "/#-news"
  - title: "Publications"
    url: "/#-publications"
  - title: "Honors and Awards"
    url: "/#-honors-and-awards"
  - title: "Education"
    url: "/#-education"
```

改显示文字不必同时改锚点；但改了正文中的 ID，就必须同步更改 URL。侧栏美化版的 `assets/js/classic-navigation.js` 负责避免固定导航遮挡标题，通常无需修改。

## 八、预览、发布和更新流程

### 1. 只有 Python 也能预览当前页面

在本项目根目录打开终端：

```powershell
python -m pip install -r requirements-preview.txt
python tools/build_preview.py --serve
```

若 8000 端口被占用：

```powershell
python tools/build_preview.py --serve --port 8001
```

只生成文件：`python tools/build_preview.py`。工具不会删除 preview 里已经不再存在于源码的旧文件；如果你删除或改名过项目目录，不要把残留预览当作已经发布的源码。正式发布使用源文件，不上传 preview。

### 2. 原生 Jekyll 预览

安装 Ruby 与 Bundler 后运行：

```powershell
bundle install
bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

打开 `http://127.0.0.1:4000/` 和 `/papers/new-work/`。改 `_config.yml` 后重启。当前交付验证使用 Python 预览；本地环境尚未安装 Ruby/Jekyll，因此没有将 Python 预览表述为原生 Jekyll 构建验证。

### 3. 发布到 zhix000.github.io

配置已经是：

```yaml
repository : "zhix000/zhix000.github.io"
url        : "https://zhix000.github.io"
baseurl    : ""
```

把**选定版本的源码内容**放入 `zhix000/zhix000.github.io` 仓库根目录。根目录应直接看到 `_config.yml`、`_pages/`、`_data/`、`papers/`；不能再多套一层本地项目文件夹。

在 GitHub 仓库选择 **Settings → Pages → Build and deployment → Deploy from a branch → main → /(root)**。如果你的默认分支不是 main，选择实际分支。构建状态在 Pages / Actions 中查看。[GitHub 官方发布源说明](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

本项目使用 Jekyll，根目录不要新增 `.nojekyll`，也不要把预览 index.html 复制到根目录去与 `_pages/about.md` 的 `/` 输出竞争。已有仓库中如果有旧的根 index.html，先确认它是否是旧生成文件，再处理；不要误删其他真实页面。[GitHub Pages 创建说明](https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site)

两份源码使用相同的发布地址。换用另一个版本时，保留你已经维护好的 `papers/`、个人数据、CNAME（如果使用）和自定义资源，再更新对应布局与样式。

### 4. 以后日常更新

如果已经 clone 并连接自己的仓库：

```powershell
git status
git add _config.yml _pages _data images files papers assets _includes _layouts tools docs
git commit -m "Update publications and project pages"
git push
```

没有改到的目录可以不写；某个目录还不存在时不要把它放进 git add。GitHub 网页编辑器也可以修改单个文件并提交。每次提交前检查 git status，确认提交的是这次需要的内容。

发布只针对你实际 push 的仓库；修改桌面文件不会自动同步线上站点。本次操作没有替你创建远程仓库、上传或发布。

## 九、发布前检查与常见问题

| 现象 | 优先检查 |
| --- | --- |
| 修改后没有变化 | 是否只改了 preview？是否重新运行生成？是否刷新缓存？线上是否已 push 并构建成功？ |
| 卡片没有 Project | 字段是否写在对应论文的同一缩进下？路径是否非空？是否修改的是正在使用的版本？ |
| /papers/new-work/ 404 | 是否真的有 papers/new-work/index.html？目录名和大小写是否一致？是否上传到源码根目录？ |
| 项目页图片或 CSS 丢失 | 是否漏传 assets？是否误用了 /assets/ 根路径？是否残留 file:/// 或 C:\ 路径？ |
| 页面出现原始 {{ ... }} | Jekyll 源码是否未经构建就当作静态页面展示？是否把带 front matter 的源码交给了 Python 的静态复制？ |
| 显示个人主页侧栏而非独立项目页 | 是否误给项目页加了默认 front matter / 布局？推荐使用不带 front matter 的独立 HTML |
| BibTeX 不一致 | YAML 内的 bibtex 与 files/*.bib 是否同时更新？ |
| YAML 报错 | 是否使用 Tab、漏冒号、缩进错误、特殊字符未加引号？ |
| 新论文没有排在最前 | 列表按文件顺序，不自动按年份排序 |
| 线上图片仍是旧版 | 刷新浏览器缓存，或给新的图片使用新的文件名并更新引用 |

发布前至少检查：姓名和作者顺序、发表状态、全部资源链接、Project 返回个人主页、桌面和手机布局、两篇以上论文时的排列、图片加载、BibTeX 复制与下载。视频建议 `preload="metadata"`，避免首屏自动加载大文件。

需要回退时，可以查看 `git log --oneline`，对已发布的某次内容提交使用 `git revert 提交号` 生成回退提交，然后 push。不要为了回退普通内容使用强制推送。

## 十、推荐的长期维护习惯

- 新论文：准备图和 BibTeX → 添加论文记录 → 建项目页 → 本地预览 → 提交发布。
- 每篇论文独立放在 `papers/英文简称/`，资源放在自己的 assets 里，避免互相覆盖。
- 所有显示内容以真实资料和论文版本为准；未接收时不写接收会议，未确认年份时不补年份。
- 保留源码备份和原始照片；不要把实验数据全集、缓存、node_modules 或无关大文件放进个人主页仓库。
- 页面上的模板署名已按你的要求移除；随源码分发的 LICENSE 和第三方许可说明仍保留。

文档依据当前两份代码编写。CHAI 链接仅用于说明“个人站点 /papers/项目名/”的组织方式；具体网页设计与素材应使用你自己的内容。
