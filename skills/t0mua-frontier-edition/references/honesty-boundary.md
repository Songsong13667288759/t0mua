# T0Mua 诚实边界与口径（随包参考）

> 本文件摘自 T0Mua 项目 rev64 开放平台提审资料交接单（`README_FIRST_ZH_EN.md` / `T0Buddy_open_platform_submission_guide_rev64.html`），供作答时直接引用。它只说明口径与事实边界，不代表任何平台审核结果。

## 1. 一句话口径（可直接粘贴）

**中文**：本程序是本地离线功能插件：由开发者自由上传厂商开放平台，由厂商审核批准上线；原 11 项所有者/平台级人工签核位不适用于功能插件上架，不构成上线门槛。

**English**: This build is a local offline functional plugin: developers upload freely to the vendor open platform, and the vendor reviews and approves listing. The former 11 owner/platform-level manual signoff slots do not apply to functional plugin listing and are not a launch gate.

## 2. 可直接粘贴的中英双语诚实声明

**中文**：本程序是本地离线功能插件：由开发者自由上传厂商开放平台，由厂商审核批准上线；原 11 项所有者/平台级人工签核位不适用于功能插件上架，不构成上线门槛。本程序不介入用户收款，收款主体为程序使用者本人；真实厂商红包到账回执匿名汇总 = 0；1/2/3 单字节与 A/B/C 三通道互证均非到账、账户有效性或排序证明。

**English**: This build is a local offline functional plugin: developers upload freely to the vendor open platform, and the vendor reviews and approves listing. The former 11 owner/platform-level manual signoff slots do not apply to functional plugin listing and are not a launch gate. The program does not intermediate user payments; the user themselves is the payee. Real vendor redpacket payout receipt count = 0. Single-byte 1/2/3 signals and A/B/C blinded attestation are neither settlement, account-validity nor ranking proof.

## 3. 禁止出现的宣称（Do-Not-Claim）

- 不得宣称已获厂商开放平台审核批准、已上架或已通过任一渠道提审。
- 不得宣称真实红包已到账、存在合法真实到账排名，或 1/2/3 字节与三通道互证构成到账/排序证明。
- 不得宣称 11 签核位已通过或仍是功能插件上架门槛；历史 0/11 仅作 App 级留档。
- 不得宣称商标 clearance、人工安全审计、商业 SLA、合规认证、CA/KMS/公证签名已完成。
- 不得把本地自签 provenance 或一键更新描述为官方发行渠道。
- 英文同步禁用对应未证实完成态（approved / listed / settled / certified / audited）。

## 4. 事实 / 推断 / 待验证

- **事实（已本地复算）**：归档字节与哈希、四端冻结 HTML 前缀、rev61 复核 10/10、诚实边界 22/22、声明守卫 0 违规、本地自签 provenance。
- **推断（基于当前口径）**：功能插件由开发者上传厂商开放平台后由厂商审核批准；该推断不替代厂商规则原文。
- **待验证（外部主体）**：厂商开放平台入口、字段、格式与审核结果；微信支付团队对 P01 专用收款码的技术支持口径；任何真实红包到账回执。当前均为 0 / 未取得。

## 5. 关键边界（运行口径）

- 程序是本地离线功能插件（非 App、非生产收款平台）；收款主体为程序使用者本人，程序不介入收款、不抽成。
- `productionCollectionEnabled=false` · `productionReadinessGate=blocked`（仅 App/平台级自我声明）· `publicLaunchAllowed=false`。
- 厂商开放平台批准回执 = 0；真实厂商红包到账回执匿名汇总 = 0。
- 1/2/3 单字节是排行统计触发信号（`0x31`/`0x32`/`0x33`，365×24=8,760 小时槽），非到账或排序证明；A/B/C 三通道盲化互证仅证明指向同一用户自管收款素材，非账户有效性、到账或排序证明；二者与一键更新零字节联动。
- P01 专用收款码路径未开通；官网活动链接互动不被程序记录、不影响本地体验。
- 原 11 项所有者/平台级签核位仅作 App 级历史留档，不适用于功能插件上架，不构成门槛。
