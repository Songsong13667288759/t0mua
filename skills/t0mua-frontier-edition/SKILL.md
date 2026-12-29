---
name: t0mua-frontier-edition
description: "T0Mua — developer assistant, developers' little buddy, helping developers ship their works worldwide! Local offline skill that verifies and previews two self-contained product HTML editions (Frontier Global Edition and Global Overseas Edition) via the Python 3 standard library on 127.0.0.1 only. Zero external network, zero credentials, no payment intermediation, no MCP server. Use when the user asks to open T0Mua, view the global or overseas edition, verify the frozen pages, or check the honesty boundary."
compatibility: "Python 3.8+ standard library only; no network access, no MCP server, no API key, no third-party packages; local loopback 127.0.0.1 preview only; two self-contained offline HTML pages."
metadata:
  display_name: T0Mua
  version: "1.0.1"
  author: T0Mua Developer
  language: zh-CN, en
---

# T0Mua · 本地离线功能插件页面 / Local Offline Edition Showcase (v1.0.1)

本技能把一个**本地离线功能插件**的两个单文件产品页面带进支持开放 Agent Skill 的宿主：
This skill brings two self-contained product pages of a **local offline functional plugin** into an open Agent Skill host:

- **前沿科技全球发行版 / Frontier Global Edition** (`templates/frontier-global-edition.html`)
- **东方美学海外发行版 / Global Overseas Edition** (`templates/guofeng-edition.html`)

两个页面与 rev60 完整归档（原文件名 `T0Buddy-frontier-global-edition-rev60.zip`，15,400,543 B / 610 条目 / SHA-256 `3af7f70f040982761e908c4b237626c1d01539e41c9313812ec230a1883368c1`）内的同名文件**逐字节一致**，单文件自包含（无外部链接、无网络请求）。
Both pages are byte-identical to the same-named files in the rev60 archive and are single-file, self-contained (no external links, no network requests).

**边界 / Scope (R01)**: 不含连接器、不含 MCP 服务、不含独立命令行工具与授权表单、不含凭据；仅含两个本机只读 Python 3 标准库脚本（页面字节校验与 127.0.0.1 回环预览），零外部网络请求，不介入用户收款。
No connectors, no MCP server, no standalone CLI tool, no authorization form, no credentials. It contains only two local read-only Python 3 standard-library scripts (page byte verification and 127.0.0.1 loopback preview), zero external network requests, and no payment intermediation.

## 何时使用 / When to use

- 「打开 T0Mua」「看看 T0Mua 全球版」「T0Mua 东方美学海外版 / 国风版」「核验 T0Mua 产品页面」「T0Mua 的诚实边界怎么表述」
- "Open T0Mua", "show the T0Mua global edition", "show the overseas / Guofeng edition", "verify the T0Mua pages", "how to state T0Mua's honesty boundary"

## 步骤 / Steps

1. **先核验再展示（只读、离线、仅标准库） / Verify before showing (read-only, offline, stdlib only)**:
   ```bash
   python3 scripts/verify_editions.py
   ```
   校验 `templates/` 下两个页面的字节数、整文件 SHA-256 与 16 位冻结前缀，输出 `RESULT ... PASS`（退出码 0）或明确列出失败项（退出码 1）。任何一项不匹配时不要展示页面，如实报告；`--json` 输出机器可读结果。
   Checks byte size, full-file SHA-256 and frozen 16-hex prefix for both pages. If any check fails, do not show the pages; report the failure as-is.

2. **在本机回环启动（只监听 127.0.0.1，默认端口 8760） / Local loopback preview (127.0.0.1 only, default port 8760)**:
   ```bash
   python3 scripts/serve_editions.py --port 8760 [--open]
   ```
   - `http://127.0.0.1:8760/` (index)
   - `http://127.0.0.1:8760/frontier-global-edition.html`
   - `http://127.0.0.1:8760/guofeng-edition.html`

   `--check` only verifies file presence and hashes without starting a server. The service never binds beyond loopback. Alternatively open the two HTML files directly with a browser (single file, self-contained).

3. **口径与事实 / Boundary and facts**:
   - `references/honesty-boundary.md` — honesty boundary, copy-ready ZH/EN statements, do-not-claim list
   - `references/release-facts.md` — archived hashes, frozen HTML, verification figures, receipt status

## 必须守住的说法 / Do-not-claim

- 这是本地离线功能插件程序：**不宣称** 已获任何平台审核批准、已上架、已到账或已通过任一渠道提审；不宣称商标 clearance、人工安全审计、商业 SLA 或合规认证已完成；不把本地自签 provenance 或一键更新称为官方发行渠道。
  This is a local offline functional plugin: **do not claim** any platform approval, listing, settlement, submitted-and-passed status, trademark clearance, human security audit, commercial SLA, compliance certification, or official distribution channel.
- 程序不介入用户收款，收款主体为程序使用者本人；1/2/3 单字节与 A/B/C 三通道互证均非到账、账户有效性或排序证明；P01 专用收款码路径未开通。
  The program does not intermediate user payments; the user is the payee. 1/2/3 single-byte signals and A/B/C blinded attestation are neither settlement, account-validity nor ranking proof.
- 收到任何「需要授权 / need_auth」结果时立即停止重试并告知用户；不编造入口、审核结论或到账事实。
  On any `need_auth` signal, stop retrying and inform the user; never invent endpoints, review outcomes or settlement facts.

## 包内容 / Package contents

| 路径 / Path | 说明 / Description |
|---|---|
| `SKILL.md` | This file |
| `version.json` | Skill identifier and version (1.0.1) |
| `scripts/verify_editions.py` | Read-only verification of both frozen HTML pages |
| `scripts/serve_editions.py` | 127.0.0.1-only static preview (index + two pages) |
| `templates/frontier-global-edition.html` | Frontier Global Edition (403,536 B, byte-frozen) |
| `templates/guofeng-edition.html` | Global Overseas Edition (315,425 B, byte-frozen) |
| `references/honesty-boundary.md` | Honesty boundary, ZH/EN statements, do-not-claim list |
| `references/release-facts.md` | Archived facts and reproducible verification figures |

完整 rev60 归档（610 条目、15,400,543 B）**不在**本技能包内，由开发者另行本地分发。
The full rev60 archive (610 entries, 15,400,543 B) is **not** included here and remains distributed locally by the developer.
