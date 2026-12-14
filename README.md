# evanquinne-blog

`blog.evanquinne.com` 的源码。Hugo 静态站，推送到 GitHub 后由 Cloudflare Pages 自动构建发布。

## 写一篇文章

在 `content/posts/` 新建一个 `.md` 文件（文件名随意，网址取自 `title`），开头写：

```yaml
---
title: 文章标题
date: 2026-12-20T10:00:00+08:00
tags: [随想]
draft: false
---
```

下面用 Markdown 写正文。`draft: true` 的文章不会发布。

提交到 GitHub 后约一分钟，Cloudflare Pages 自动上线。

## 本地预览

```powershell
..\tools\bin\hugo.exe server -D
```

然后打开 http://localhost:1313 。

## 目录

- `hugo.yaml` 站点配置（标题、域名、永久链接规则）
- `content/posts/` 文章
- `layouts/` 页面模板；`assets/css/blog.css` 样式（设计令牌与 evanquinne.com 同源）
- `static/_redirects` Blogger 旧地址 301；`static/_headers` 安全与缓存头

## 运维

见 `C:\Users\yufan\lobsterai\project\EVANQUINNE-OPS.md`。
