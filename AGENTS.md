# AGENTS.md · 给 AI 助手的执行约定

> 本文件优先级高于一切"优化/重构"的默认习惯。

## 这个仓库是什么

一个**已经构建完成、可直接运行的静态单文件网页**。

- 仓库根目录的 `index.html` 就是最终产物（约 20 MB）。
- **没有** `package.json`、`package-lock.json`、`src/`、`vite.config.*`、`dist/`，**没有任何构建命令**。
- 文件内部已内嵌全部 JS、CSS、字体、AI 模型，**运行时不需要联网、不需要安装依赖、不需要编译**。

## 唯一正确的操作

```
原样复制 index.html 到目标位置
```

具体分两种情况：

| 用户要求 | 正确做法 |
|---|---|
| "部署这个项目到桌面 / 给我一个 HTML 文件" | 把仓库根目录的 `index.html` **原样复制**到目标路径（如 `~/Desktop/index.html`）。不要打开编辑器改任何内容。 |
| "部署成网站 / 要一个网址" | 仓库是纯静态站，根目录的 `index.html` 可直接被 GitHub Pages 托管：Settings → Pages → Deploy from a branch → `main` / `/ (root)`。**不要**新建构建工作流。 |

## 明确禁止

- ❌ 不要"重新实现""复刻""重写"这个页面。
- ❌ 不要格式化、美化、压缩、加注释、改标题、改文案、拆分成多文件。
- ❌ 不要执行 `npm install` / `npm run build` / `vite build`（本项目没有这些）。
- ❌ 不要引入 CDN 替换内嵌资源（那会破坏离线能力）。
- ❌ 不要重命名 `index.html` 内的任何文件引用。

## 交付前必须自检

复制完成后计算哈希，与 `SHA256.txt` 比对：

```bash
sha256sum index.html      # Linux
shasum -a 256 index.html  # macOS
certutil -hashfile index.html SHA256   # Windows
```

期望值：

```
06a3b55844787e1a2d19e78b2e6788db1e033dcb81e4c923449223c502d5860d
```

哈希一致 = 交付正确。不一致 = 文件被改动过，请重新从仓库原样获取，不要试图"修好它"。

## 如果你确实无法获取原文件

如实告知用户"未能取得原始文件"，**不要用重新编写代码的方式顶替**。重新生成的页面在视觉和交互上不可能与原版一致，属于错误交付。