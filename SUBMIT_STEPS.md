# T0Mua v1.0.1 · 海外 Agent Skill 渠道执行清单（2026-12-30 调研留证）

> 2026-12-30 17:45 更新（T36）：所有者已拍板 MIT 与合规四件套、授权代操；公开仓库 `Songsong13667288759/t0mua` 已推送合规四件套并发布 `v1.0.1-rev108-T35` Release（T35 现行交接总包）；仍未代提交任何第三方目录/厂商审核表单、未伪造外部回执。
> 调研基线：2026-12-30 实测 `Songsong13667288759` 下 9 个公开仓库均为 AllWays / MCP 目录相关，无 `t0mua` 仓库；GitHub 搜索 `t0mua` 返回 0；skills.sh 搜索 `t0mua` 无本技能条目；`glama.ai/skills` 404。

## 0. 关键口径修正

此前「T0Mua 海外线无对应受理形态」的判断**仅对 MCP 类目录成立**（Glama MCP Registry、DSH Plugin Hub、官方 MCP Registry 等需 MCP server）。对**开放 Agent Skill 生态**不成立：T0Mua 的 `SKILL.md` + 两个只读 Python 3 标准库脚本 + 两个自包含 HTML 页面，正符合 `agentskills.io` 可移植规范（离线/无网络属于 `compatibility` 声明项，不构成拒收理由）。

**共同硬前置**：所有海外目录都要求一个**公开 GitHub 仓库**（含 `skills/<name>/SKILL.md`，`name` 与目录名一致）；纯本地包无法自提交。

## 1. 逐渠道受理规则与门槛

| 渠道 | 机制 | 硬门槛 | 当前状态 / 下一动作 |
|---|---|---|---|
| **skills.sh (Vercel)** | 匿名安装遥测自动收录；无提交表单、无 publish API | 公开仓库 + 合法 frontmatter（`name`/`description` 为字符串）；需有人真实运行 `npx skills add <owner>/<repo>` 且开启遥测；全部通过伙伴安全审计才会展示 | 未收录。先由所有者建公开仓库并决定 LICENSE，再由用户自然安装；**不刷安装量、不伪造 CI 遥测** |
| **Skills Directory (skillsdirectory.com)** | Web 表单 `/submit`，GitHub 登录提交 repo URL，人工审核 | description <200 字符、SKILL.md YAML 合法、50+ 安全规则扫描 | 未提交；`FORM_FIELDS_EN.txt` 已备短描述 |
| **SkillsLLM (skillsllm.com)** | Web 表单 `/submit`，登录后提交 repo URL | 公开仓库 URL；审核时长未公开 | 未提交 |
| **ClawHub** | CLI `clawhub publish ./path --version 1.0.1`；Node >=20、GitHub 账号 >=1 周、VirusTotal 扫描、MIT-0 | 须先由所有者明确同意 MIT-0 许可（当前未决定）；会剥离 README/CHANGELOG/.github，以 SKILL.md 为唯一内容载体 | **不适用**：所有者选 MIT，ClawHub 固定 MIT-0，故不走 ClawHub |
| **SkillsMP (skillsmp.com)** | 自动抓取含 SKILL.md 的公开 GitHub 仓库 | 公开仓库 + SKILL.md + >=2 GitHub stars | 未满足星标门槛，自然积累后再观察 |
| **agentskills.in** | 索引公开 GitHub 仓库；可开 Issue 附 repo URL，或 CLI `skills submit` | 公开仓库 + SKILL.md | 未提交 |
| **awesome-claude-skills (travisvn)** | Fork + PR 加一行 README | **>=10 GitHub stars**，禁止 AI 辅助生成/提交的 PR，非推广、非 SaaS wrapper，要求 README/SKILL.md + 许可信息 | 未满足；且**明确禁止 AI 辅助 PR**，不由助手代发 |
| **awesome-agent-skills** | Fork + PR（每条 description <=10 词） | 需真实社区使用，人工审核，一技能一 PR | 未满足 |
| **awesome-claude-code** | GitHub Issue 表单（**禁止 PR**） | 人工提交、README 清晰、无遥测 | 未满足 |
| **Glama / MCP Registry / DSH Hub** | MCP server 目录 | 需 MCP server 与 `server.json` / `glama.json` | **现形态不适配**；不得构造伪 MCP |

## 2. 有序推进建议（需所有者逐项授权）

1. **LICENSE 决策**（已完成）：所有者 2026-12-30 拍板 MIT，`LICENSE` 已随仓库提供。
2. **建公开仓库并推送**（已完成）：`Songsong13667288759/t0mua`，README 安装命令与仓库名一致。
3. **Web 表单类提交**（P1）：Skills Directory / SkillsLLM / agentskills.in，由所有者本人登录提交 repo URL，回执截图交助手回填。
4. **自然安装收录**（P1）：由真实用户在非 CI 环境运行 `npx skills add Songsong13667288759/t0mua`；不人为刷量、不绕过安全审计。
5. **社区列表**（P2）：>=2 stars 后观察 SkillsMP；>=10 stars 且由所有者本人手工发 PR/Issue（遵守「禁止 AI 辅助 PR」条款）。

## 3. 与国内线的边界关系

- 本海外候选件**独立于且不动**已提交包 `c708caac…`、SkillHub 适配包 `914913c0…`、Kimi 候选 `bd5330fb…` 与冻结 HTML `1b33410f…` / `23bb64a0…`。
- WorkBuddy `T0Mua / v1.0.1 · os_00c84b5e63e08cbc` 审核中；腾讯 SkillHub `songsong13667288759-t0mua` v1.0.1 安全审核中；批准回执 0、到账回执 0、`productionReadinessGate=blocked`、`publicLaunchAllowed=false`。
- 英文禁用未证实完成态 `approved / listed / live / settled / certified / audited`（否定或边界语境除外）。


## 4. T36 真实执行记录（2026-12-30）

- 经所有者明确授权代操，使用本机 GitHub PAT（repo scope）通过 **REST API** 更新本仓库根目录 `LICENSE` / `SECURITY.md` / `PRIVACY.md` / `CHANGELOG.md` / `README.md` / `SUBMIT_STEPS.md` / `FORM_FIELDS_EN.txt` / `SHA256SUMS.txt` / `RELEASE_FACTS_T36.json`；`skills/t0mua-frontier-edition/` 全目录逐字节不动。
- 发布真实 GitHub Release `v1.0.1-rev108-T35`，附件为 T35 单一现行交接总包（SHA-256 `279640f2cc7b58301b2abcee89a5ea1f7f079ab85662b192937deec0c0632860`），冻结锚点、合并链根 `4701c13fd0bab7248a5b27f385be0de5ba8fd2319689d7052fa902a75fea7df4` 零漂移。
- 仍由所有者本人执行：国内 8 厂商、WorkBuddy 开放平台审核跟进、SkillHub 目录表单、GitHub OAuth/npm 登录与包名确认、托管 MCP 部署。本仓库与 Release **不代表**任何平台批准、上架、收录、认证或到账。
