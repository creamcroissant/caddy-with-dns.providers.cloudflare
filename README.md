# Caddy Custom Build

通过 GitHub Actions 自动编译含常用插件的 Caddy 二进制。

## 内置模块

| 模块 | 用途 |
| --- | --- |
| `github.com/caddy-dns/cloudflare` | Cloudflare DNS-01 证书签发 |
| `github.com/mholt/caddy-l4` | Layer 4 代理（TCP/UDP 转发）|
| `github.com/mholt/caddy-ratelimit` | HTTP 限流（滑动窗口，返回 429 + Retry-After）|

## 工作流

- **每日构建** `.github/workflows/build-caddy.yml`
  - 每天 03:37 UTC 检查上游 Caddy 最新稳定版，若尚无对应 `<版本>-custom` 的 Release 则编译
  - linux/amd64 + linux/arm64 双架构
  - 支持手动触发，可指定 Caddy 版本与额外模块
  - 编译后校验三个模块均存在，缺失即失败
- **每月上游检查** `.github/workflows/monthly-upstream-check.yml`
  - 每月 1 日 02:17 UTC 检查上游版本并写入本文件
  - 同时保证仓库每月有一次提交，避免 GitHub 因 60 天无活动禁用定时任务

## 下载

```bash
# 替换为最新 tag
TAG=v2.11.9-custom
wget https://github.com/creamcroissant/caddy-with-dns.providers.cloudflare/releases/download/$TAG/caddy-linux-amd64
chmod +x caddy-linux-amd64
```

## 上游版本

<!-- upstream-check:start -->
| 项目 | 值 |
| --- | --- |
| 上游最新稳定版 | `v2.11.9` |
| 本地构建状态 | 已构建（`v2.11.9-custom`） |
| 最后检查时间 | 2026-12-04 12:53 UTC |
<!-- upstream-check:end -->
