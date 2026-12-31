---
name: "t0mua-frontier-edition"
slug: "songsong13667288759-t0mua"
displayName: "T0Mua"
version: "1.0.1"
summary: "T0Mua，开发者助理，开发者小伙伴，帮助开发者作品全球上线！本地离线功能插件，两个单文件自包含产品页与本机回环预览。"
description: "T0Mua — developer assistant, developers' little buddy, helping developers ship their works worldwide! 本地离线、零外部网络、零凭据、不含独立命令行工具与授权表单；仅含两个本机只读 Python 3 标准库脚本（页面字节校验与 127.0.0.1 回环预览），不介入用户收款。"
author: "T0Mua Developer"
---

# T0Mua · 本地离线功能插件页面（WorkBuddy 技能包 v1.0.1）

本技能包把一个**本地离线功能插件**的两个单文件产品页面带进 WorkBuddy：

- **前沿科技全球发行版 / Frontier Global Edition**（`templates/frontier-global-edition.html`）
- **东方美学海外发行版 / Global Overseas Edition**（`templates/guofeng-edition.html`）

两个页面与 rev60 完整归档（原文件名 `T0Buddy-frontier-global-edition-rev60.zip`，15,400,543 B / 610 条目 / SHA-256 `3af7f70f040982761e908c4b237626c1d01539e41c9313812ec230a1883368c1`）内的同名文件**逐字节一致**，单文件自包含（无外部链接、无网络请求）。本技能不含连接器、不含 MCP 服务、不含命令行工具、不含授权表单、不含凭据；全部在本机回环完成，零外部网络。

## 何时使用

用户说「打开 T0Mua」「看看 T0Mua 全球版」「T0Mua 东方美学海外版 / 国风版」「核验 T0Mua 产品页面」「T0Mua 的诚实边界怎么表述」等。

## 步骤

1. **先核验再展示**（只读、离线、仅标准库）：
   ```bash
   python3 scripts/verify_editions.py
   ```
   校验 `templates/` 下两个页面的字节数、整文件 SHA-256 与 16 位冻结前缀，输出 `RESULT ... PASS`（退出码 0）或明确列出失败项（退出码 1）。任何一项不匹配时不要展示页面，如实报告；`--json` 输出机器可读结果。

2. **在本机回环启动**（只监听 127.0.0.1，默认端口 8760）：
   ```bash
   python3 scripts/serve_editions.py --port 8760 [--open]
   ```
   终端打印首页与两个页面的地址：
   - `http://127.0.0.1:8760/`（索引页）
   - `http://127.0.0.1:8760/frontier-global-edition.html`
   - `http://127.0.0.1:8760/guofeng-edition.html`

   `--open` 用默认浏览器打开索引页；`--check` 只检查两个页面文件在位与哈希（不启动服务）。也可以不启服务，直接用浏览器打开 `templates/` 下的两个 HTML 文件（单文件、自包含）。端口被占用时换一个 `--port`；服务不对外暴露，只服务这两个页面和索引页。

3. **口径与事实**：
   - 诚实边界、可直接粘贴的中英双语声明、禁止出现的宣称：`references/honesty-boundary.md`。
   - 随包事实（归档哈希、冻结 HTML、复核数字、回执现状）：`references/release-facts.md`。

## 必须守住的说法

- 这是本地离线功能插件程序：**不宣称** 已获任何平台审核批准、已上架、已到账或已通过任一渠道提审；不宣称商标 clearance、人工安全审计、商业 SLA 或合规认证已完成；不把本地自签 provenance 或一键更新称为官方发行渠道。
- 程序不介入用户收款，收款主体为程序使用者本人；1/2/3 单字节与 A/B/C 三通道互证均非到账、账户有效性或排序证明；P01 专用收款码路径未开通。
- 收到任何「需要授权 / need_auth」结果时立即停止重试并告知用户；不编造入口、审核结论或到账事实。

## 包内容

| 路径 | 说明 |
|---|---|
| `SKILL.md` | 本文件 |
| `version.json` | 技能标识与版本 |
| `scripts/verify_editions.py` | 只读核验两个页面的字节数、整文件 SHA-256 与冻结前缀 |
| `scripts/serve_editions.py` | 127.0.0.1 本地静态服务（仅两个页面 + 索引页） |
| `templates/frontier-global-edition.html` | 前沿科技全球发行版（单文件、自包含、逐字节冻结） |
| `templates/guofeng-edition.html` | 东方美学海外发行版（单文件、自包含、逐字节冻结） |
| `references/honesty-boundary.md` | 诚实边界、中英声明、禁宣清单 |
| `references/release-facts.md` | 随包事实与复核数字 |

完整 rev60 归档（610 条目、15,400,543 B，含 dev-console / owner-console 与证据材料）**不在**本技能包内：本技能包面向 WorkBuddy 市场的小包上传，只随带上述两个用户可见的单文件页面；完整归档由开发者在本地插件 `t0buddy-local-plugin` 与官方发行物中另行分发。
