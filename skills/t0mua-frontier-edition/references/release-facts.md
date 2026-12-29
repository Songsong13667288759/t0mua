# T0Mua rev60 随包事实（本技能包内可复算部分）

## 1. 完整归档（不在本技能包内）

| 项目 | 值 |
|---|---|
| 归档文件 | `T0Buddy-frontier-global-edition-rev60.zip` |
| 大小 / 条目 | 15,400,543 B / 610 条目 |
| SHA-256 | `3af7f70f040982761e908c4b237626c1d01539e41c9313812ec230a1883368c1` |
| 确定性复现 | 16/16（固定 DOS 时间戳 1980-01-01，排除墙钟） |
| 离线验签 | 11/11（本地 HMAC-SHA256 自签，非 CA/KMS/公证） |
| rev61 质量复核 | 10 PASS / 0 FAIL；根 `70a2799e5e9150fe`（排除墙钟） |
| 诚实边界 / 声明守卫 | 22/22；0 违规 |

## 2. 本技能包携带的两个页面（与 rev60 归档内文件逐字节一致）

| 技能包内路径 | rev60 归档内路径 | 字节数 | 整文件 SHA-256 | 冻结前缀 |
|---|---|---|---|---|
| `templates/frontier-global-edition.html` | `overseas/T0Buddy_frontier_global_edition.html` | 403,536 | `1b33410faf7531cc1ea25c6f340d3d8118ebc92bc8ee0ece9f86e2c527c0d8e8` | `1b33410faf7531cc` |
| `templates/guofeng-edition.html` | `overseas/T0Buddy_overseas_guofeng_edition.html` | 315,425 | `23bb64a0ef89695a60de8100d923aecb09bd3745dd8de50dcff6e3b4e585c7e3` | `23bb64a0ef89695a` |

四端产品 HTML 逐字节冻结；另外两端（`dev-console/static/index.html` 前缀 `ec3e8b7f1bef525b`、`owner-console/static/index.html` 前缀 `15402007cb489033`）依赖本地后端服务，不在本技能包内。

复算命令（离线）：

```bash
python3 scripts/verify_editions.py
python3 scripts/serve_editions.py --check
```

## 3. 不在本技能包内、由开发者另行分发的内容

- rev60 完整归档（610 条目，含 `dev-console/`、`owner-console/`、`overseas/` 与证据材料）。
- rev61 复核报告、rev62 提审执行包、rev63 本地 WorkBuddy 插件市场记录、rev64 交接单与证据包（位于 rev64 资料包 / 本地插件 `t0buddy-local-plugin` 的 `references/`）。
- WorkBuddy 本地插件 `t0buddy-local-plugin`（v1.1.0）在 `workbuddy-plugins-local` 本地市场注册，随带完整 rev60 归档与核验/启动脚本。

## 4. 现状口径（截至 2026-12-29）

- 厂商开放平台批准回执：0；真实厂商红包到账回执：0。
- WorkBuddy 官方开放平台提审状态：以开发者本人在 `open.workbuddy.cn` 的实际提交记录为准；在通过审核并由开发者点击发布前，不得称为「已上架 / 已上线」。
- 本技能包自身仅为「技能包已打包并通过本地结构校验」，不等于平台审核通过。
