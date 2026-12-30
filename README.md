# 施昊哲 · 个人学术主页

复旦大学物理学系博士研究生施昊哲的个人学术主页，目标地址为 **https://de-sitter.github.io**。

网站是一个不依赖框架的中英双语静态站点：暖纸色底、深墨蓝文字、轨道线条视觉，包含研究兴趣、论文、开源项目、荣誉、媒体报道与联系方式。页面默认显示英文；中英文切换位于页面右上角，选择会被浏览器记住，也支持通过 `?lang=en`、`?lang=zh` 直接打开指定语言。

## 本地预览

在项目目录中启动一个静态文件服务器（不需要 Node.js 或任何依赖）：

```bash
python -m http.server 4783
```

然后访问：

- English（默认）：http://127.0.0.1:4783/?lang=en
- 中文：http://127.0.0.1:4783/?lang=zh

如果命令行里没有可用的 Python，也可以直接双击项目根目录的 `index.html` 在浏览器中查看，不需要启动服务器。

完成后按 `Ctrl+C` 关闭服务器。

## 目录结构

```text
.
├── index.html               # 由构建脚本生成，请勿直接修改
├── site.json                # 全部中英文内容的唯一数据源
├── robots.txt
├── sitemap.xml
├── .nojekyll                # 告诉 GitHub Pages 不要用 Jekyll 处理
├── rebuild.cmd              # Windows 快捷构建脚本（双击即可）
├── assets/
│   ├── css/style.css        # 样式与响应式布局
│   ├── js/main.js           # 语言切换、移动端菜单、导航高亮
│   ├── fonts/               # 自托管字体及 OFL 许可证
│   └── img/                 # 头像、favicon、社交分享图
└── tools/
    ├── build.py             # 构建脚本（Python 3，仅标准库）
    └── og-card.html         # 社交分享图（1200×630）的可编辑源文件
```

## 修改内容与重新构建

所有文字与条目都在 `site.json` 中。需要修改时：

1. 用 VS Code 或记事本打开 `site.json`，修改后保存（中文与英文内容都要保留）。
2. 重新生成页面：
   - **最简单：** 双击项目根目录的 `rebuild.cmd`。脚本会自动寻找可用的 Python，生成完成后按任意键关闭窗口。
   - **命令行：** 在项目目录中运行 `python tools/build.py`。如果系统提示找不到 `python`，直接改用双击 `rebuild.cmd`。

3. 刷新浏览器预览，确认中文与英文两种模式。

更新时可以参考以下约定：

- 新增论文：在 `publications.items` 中添加一项。作者数组中的 `self: true` 会把自己的名字加粗；`links` 是底部的按钮。
- 新增项目：在 `projects.items` 中添加一项。`featured: true` 会成为顶部通栏卡片；`status: true` 会显示“代码暂未公开”标签；`links` 中放仓库或论文链接。
- 新增荣誉：把条目放进 `honors.groups` 对应分组的 `items`。
- 新增媒体报道：在 `press.items` 中添加一项，填写来源、日期、标题、摘要和原文链接；图标可选 `newspaper`、`sparkles`、`wechat`、`globe` 等。
- 大部分长文本会自动换行。需要强制换行时使用 `\n`（例如 `research.heading` 或 `facts[].value`），不要写 HTML 标签；内容会在构建时统一转义。
- 新增图片放在 `assets/img/`，并同步更新 `site.json` 中相应路径。

`index.html` 是生成产物；直接改它会在下次构建时被覆盖。

## 设计与技术说明

- 纯静态 HTML / CSS / JavaScript，无运行时依赖、无分析统计、无外部 CDN。
- 字体使用开源的 Newsreader 与 Manrope（SIL Open Font License 1.1），许可证保存在 `assets/fonts/`。拉丁字形使用自托管字体，中文自动回退到系统字体（苹方、微软雅黑等）。
- 页面支持 320px–1440px 以上的响应式宽度；移动端提供折叠菜单；键盘可完整操作导航，支持 `prefers-reduced-motion`。
- 页面头像来自 GitHub 账号 [@de-Sitter](https://github.com/de-Sitter) 的公开头像；favicon 与轨道装饰均为站点自绘 SVG。
- 已添加 Open Graph 社交分享图、JSON-LD 人物结构化数据、`sitemap.xml` 与 `robots.txt`。

如果姓名、职位或头像发生变化，可以同步更新 `site.json` 与头像文件，并按需从 `tools/og-card.html` 重新生成 `assets/img/og-image.png`（1200×630）：

```bash
# 先启动本地预览，然后执行（Chrome 可执行文件的路径按系统调整）
chrome --headless=new --hide-scrollbars --window-size=1200,630 \
  --screenshot=assets/img/og-image.png http://127.0.0.1:4783/tools/og-card.html
```

## 发布到 GitHub Pages

仓库已按“用户主页”形式组织：仓库名必须是 `de-Sitter.github.io`，并且为公开仓库。

1. 在 GitHub 创建公开仓库 `de-Sitter.github.io`（不要初始化 README）。
2. 在本地项目目录中初始化 Git 并推送 `main` 分支：

```bash
git init -b main
git add .
git commit -m "Initial personal website"
git remote add origin https://github.com/de-Sitter/de-Sitter.github.io.git
git push -u origin main
```

3. 打开仓库 **Settings → Pages**，在 **Build and deployment** 中选择 **Deploy from a branch**，分支选择 `main`、目录选择 `/(root)`，保存。
4. 等待 1–2 分钟后访问 https://de-sitter.github.io 。

之后每次修改内容只需重新运行 `python tools/build.py`，再提交并推送：

```bash
git add . && git commit -m "Update content" && git push
```

站点不需要 GitHub Actions，也不需要额外的构建环境；GitHub Pages 会直接提供本目录中的静态文件。
