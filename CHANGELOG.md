# Changelog

## AdBlock_lok.20261230 — 2026-12-30

- 2026-12-30 稳定版发布：新增 79 条 EasyList China 无条件域名 REJECT，自动静态检查通过；未进行 iOS 真机回归。见 `docs/reviews/2026-12-30.json` 与 `CHANGELOG.md`。
- Source commit: b65c9fd16830dabe6194fae3ea8ab82c296483d2; rollback: 20261224.

- 发布前重新核对最新 EasyList China：79 条全部保留；另有 1 条新增（03stxs0k92.com）留待下一期，未纳入本次已经授权的清单。
- 独立对比 AWAvenue 的前后固定源，发现 4 条撤回：ads.google.cn、adsense.google.cn、biz.weibo.com、gemini.yahoo.com；均无本地 REJECT 或新候选重叠，动态 RULE-SET 自行跟进。自动发布 dry-run 正确停在人工核验门槛；本次完成人工复核后只发布固定 79 条，无需扩大拦截范围。
- 本地单元测试 8 项通过，未进行 iOS 真机测试。


## AdBlock_lok.20261224 — 2026-12-24

- 2026-12-24 稳定版发布：复核 12 月 23 日候选，新增 60 条 EasyList China 无条件域名 REJECT，静态检查通过；未进行 iOS 真机回归。见 `docs/reviews/2026-12-24.json` 与 `CHANGELOG.md`。
- 12 月 23 日固定候选来源差集、清单、覆盖与保护规则复核通过；发布前再次检查最新来源，60 条均未撤回。当前来源另有 10 条待下期审查、370 条撤回均不影响这 60 条或本地静态 REJECT。
- 固定来源：`7674bff9407c6e8fbb99ec6328fc3c69bda88bdc`；原 DIRECT、Rewrite、MITM、Cleaner 和 iOS 捷径保持不变；回滚至 `20261216`。

## AdBlock_lok.20261216 — 2026-12-16

- 2026-12-16 稳定版发布：新增 50 条 EasyList China 无条件域名 REJECT，自动静态检查通过；未进行 iOS 真机回归。见 `docs/reviews/2026-12-16.json` 与 `CHANGELOG.md`。
- Source commit: ae6cab8b757b16612acf0a142183b4573d10b982; rollback: 20261211.

## AdBlock_lok.20261211 — 2026-12-11

- 经用户授权补发 12 月 9 日周度审查：新增 76 条 EasyList China 无条件域名 REJECT，来源差集完全一致；格式、重复、DIRECT、本地 REJECT、AWAvenue、源例外冲突均为 0；撤回 0 条。来源固定 commit `59b2f6605be784ac1bab81dbcce9ae2994ac1f85`。
- 固定入口和日期归档一致；原 Rewrite、MITM、Cleaner、捷径不变。证据：`docs/reviews/2026-12-09.{md,json}` 与 `rules/candidates/2026-12-09.list`。
- 未执行 CI 或 iOS 实机回归，未完整审查 GY Gist / AdGuard。异常可回滚到 20261202。

## AdBlock_lok.20261202 — 2026-12-02

- 经用户明确授权，发布 EasyList China 新增 74 条无条件域名规则；固定来源 9125f8d3061f5bc19cb27798874a0ae3a5893633，基线 62bcd76b6e30c47af4dec62d97c6569350be5618。上游撤回 0 条，格式、去重、DIRECT guard、静态 REJECT、AWAvenue 与源例外核验通过。
- AWAvenue 同期删除 1 条规则，未发现仍被本地静态 REJECT 覆盖的撤回项。固定入口与日期归档一致，原 Rewrite、MITM、Cleaner 与捷径保持不变。
- 证据见 `docs/reviews/2026-12-02.{md,json}` 及 `rules/candidates/2026-12-02.list`。
- 未执行 CI 或 iPhone/Shadowrocket 实机回归；本次只发布 EasyList China 域名增量，未完整审查 GY Gist / AdGuard。出现异常可回滚至 20261129。

## AdBlock_lok.20261129 — 2026-11-29

### Added
- 根据 2026-11-25 EasyList China 审查，正式纳入 64 条新增无条件 `||domain^` 域名规则，转换为 `DOMAIN-SUFFIX,REJECT`。本期来源 commit：`62bcd76b6e30c47af4dec62d97c6569350be5618`；相较基线 `297ba1e483a2d1162f403fd72ac0deacf35daeca` 新增 64、撤回 310。
- 对候选清单与固定来源差集逐条比对，64 条完全一致且无重复；EasyList 交叉命中 0、本地 REJECT 覆盖 0、AWAvenue 覆盖 0、DIRECT guard 冲突 0、上游例外冲突 0；310 条上游撤回均未在本地静态 REJECT 中继续拦截。
- 保留 `docs/reviews/2026-11-25.{md,json}` 和 `rules/candidates/2026-11-25.list` 作为来源与审核证据；审查文件原始状态不改写，本发布决定记录于本日志。

### Preserved and risks
- 原 DIRECT guards、AWAvenue RULE-SET、URL Rewrite、MITM hostname、Cleaner 与 iOS 捷径均不修改；固定订阅入口与本期日期归档逐字节一致。
- **未进行 iPhone/Shadowrocket 实机或 App 回归测试。** 社区来源收录和规则层冲突检查不能证明每个域名仅用于广告，也不保证零误杀；如出现 App 启动、登录或业务页面异常，按 `docs/MAINTENANCE.md` 回滚。
- 本次依用户 2026-11-29 明确要求发布；稳定版新增规则总数由 153 增至 217。

## AdBlock_lok.20261119 — 2026-11-19

### Added
- 经 2026-11-19 用户明确授权，一次补齐 11 月 11 日和 18 日增量，发布 153 条 EasyList China 无条件 `||domain^` 域名规则；11 月 11 日的 86 条均包含在本期，不重复加入。
- 固定来源 commit `297ba1e483a2d1162f403fd72ac0deacf35daeca`、blob `251837cac9b586894da3077a667e00e9e25e882d`；上一稳定基线 commit `63567f7ac9c204c43a2170ca1232574957b78cad`。独立核对来源差集恰为 153 条，候选清单与 JSON 一致；域名格式、去重、本地 DIRECT/REJECT、AWAvenue 域名覆盖及上游例外检查未发现冲突。上游撤回 2 条，自动报告显示均未在本地拦截。
- 保留两期原始候选审查文档与清单（其历史状态仍为仅审查），本日志记录最终发布决定。

### Preserved and risks
- 原 DIRECT、RULE-SET、URL Rewrite、MITM、Cleaner 与 iOS 捷径完全不变；固定入口与本期日期归档使用相同内容。
- 未执行 iPhone/Shadowrocket 实机测试；来源收录不证明域名只用于广告，若有误杀可回退到 AdBlock_lok.20261104。每周自动任务仍仅生成候选，未经授权不自动发布。

## AdBlock_lok.20261104 — 2026-11-04

### Added
- 经 2026-11-04 GitHub Actions 候选审查 PR #12（已合并审查记录）及独立复核，正式模块新增 70 条 EasyList China 无条件 `||domain^`，转换为 `DOMAIN-SUFFIX,REJECT`。
- 固定上游来源：`easylist/easylistchina` commit `63567f7ac9c204c43a2170ca1232574957b78cad`，blob `7359ab540ae3c8e8f9d26688d224887cfd890870`；相较 2026-10-28 commit `ef624b775f18035510632920d7910094b282ce83` 新增 70、撤回 0。
- 对 70 条规则逐条验证来源原文、无条件匹配、唯一性与相对旧版的新增；本地已有 REJECT 覆盖 0、DIRECT 冲突 0、AWAvenue 覆盖 0、上游例外冲突 0。留存 `docs/reviews/2026-11-04.{md,json}` 以及 `rules/candidates/2026-11-04.list`。

### Preserved and risks
- 原 DIRECT guards、社区 RULE-SET、URL Rewrite、MITM、响应清理脚本 `scripts/adblock-clean.js` 与 iOS 捷径保持原样；稳定入口 `Shadowrocket-AdBlock.sgmodule` 与日期归档 `Shadowrocket-AdBlock-lok.20261104.sgmodule` 必须逐字节相同。
- **未做 iPhone/Shadowrocket 实机测试。** 过滤源收录和冲突检查不能证明所有域名仅用于广告，也不保证没有误杀；若遇到启动/登录/加载异常，按 `docs/MAINTENANCE.md` 以 Git 历史回滚到 `AdBlock_lok.20261029`。
- 本次发布依据用户 2026-11-04 明确授权；每周自动扫描仍只生成候选 Draft PR，不获准自行发布。

## AdBlock_lok.20261029 — 2026-10-29

### Added
- 已归档 2026-10-28 GitHub Actions 候选审查（PR #10）；稳定版新增 74 条 EasyList China 无条件 `||domain^` 规则，并转换为 `DOMAIN-SUFFIX,REJECT`。
- 来源锁定：`easylist/easylistchina` commit `ef624b775f18035510632920d7910094b282ce83`；见 `docs/reviews/2026-10-28.{md,json}` 与 `rules/candidates/2026-10-28.list`。
- 75 条候选均通过来源增量、去重、AWAvenue 覆盖、原有 DIRECT guard、来源例外检查；保留 `jieshengsz.com` 待进一步识别，防止可能的业务网站被整个域名误拦截。实发 74 条。

### Preserved and risks
- 完全保留原 DIRECT guards、AWAvenue RULE-SET、URL Rewrite、MITM、`scripts/adblock-clean.js`、iOS 捷径；稳定入口和日期归档必须逐字节相同。
- 仅完成规则层校验，**未做 iPhone / Shadowrocket 实机回归**；不保证具体 App 的广告被全部清除，也不保证零误杀。如出现 App 启动/登录/业务页面异常，按 `docs/MAINTENANCE.md` 通过 Git 历史回退至 `AdBlock_lok.20261023`。
- 本次稳定版发布来自 2026-10-29 用户明确指令；每周自动扫描仍只创建待审查 PR，后续不自动发布未经审核的规则。


## AdBlock_lok.20261023 — 2026-10-23

### Added
- 基于 2026-10-21 自动审查 Draft PR #8 和人工核验，向稳定模块新增 62 条 EasyList China 无条件 `||domain^` 规则，以 `DOMAIN-SUFFIX,REJECT` 实现。
- 来源锁定：`easylist/easylistchina` commit `5917795aae3d190292c6b02a5bacbbb46feb4052`；对应审查记录 `docs/reviews/2026-10-21.{md,json}`、`rules/candidates/2026-10-21.list`。
- 核验范围：逐条确认新增条目存在于固定来源而不在上一基线；无重复；无本地 DIRECT guard、AWAvenue 覆盖或来源例外冲突。同期来源撤回 6 条，均非本地静态 REJECT，本期无需删除。

### Preserved and risks
- 保留原有 DIRECT、社区 RULE-SET、URL Rewrite、MITM、Response Cleaner 及 iOS 捷径；固定订阅入口与 `Shadowrocket-AdBlock-lok.20261023.sgmodule` 内容必须一致。
- 仅通过规则和来源校验，未做 iPhone / App 实机回归测试；上游收录不代表已独立验证纯广告用途。出现启动或业务功能异常时应按 `docs/MAINTENANCE.md` 回滚。
- 发布获得仓库所有者 2026-10-23 的明确授权；候选审查不代表以后自动发布的长期授权。


## AdBlock_lok.20261015 — 2026-10-15

### Added
- 根据 EasyList China 最新固定 Commit `dcc067a21ac9628d117349303933efd0ddefa08e`，相对 2026-10-07 基线新增 88 条无路径、无修饰条件的 `||domain^`，转为 `DOMAIN-SUFFIX,REJECT`。
- 同期来源移除 414 条无条件域名规则；2026-10-07 发布的 162 条均仍在来源中，无需因本次撤回删除。
- 保存本期来源 SHA、撤回列表、逐域审查和候选规则文件。

### Maintenance cadence
- 从双周审查调整为每周审查，计划每周三北京时间约 09:17 运行；仅自动创建候选和 Draft PR，稳定版仍需人工授权发布。

### Preserved and risks
- 现有 DIRECT guards、社区 RULE-SET、URL Rewrite、MITM、`scripts/adblock-clean.js`、iOS 捷径均不修改；固定订阅入口与当期日期文件内容保持完全一致。
- 本期未进行 iPhone 或 App 实机验证。无条件域名增量不保证修复具体 App 的开屏广告；混合业务 API 需独立抓日志分析。
- 依据 2026-10-07 对无条件域名增量的已有发布授权及本次 2026-10-15 立即更新要求发布，保留回滚历史。


## AdBlock_lok.20261007 — 2026-10-07

### Naming

- 本次发布名称由 `AdBlock_lok.2` 改为 `AdBlock_lok.20261007`，以后以实际更新日期 `YYYYMMDD` 标识。
- GitHub 与下载副本统一使用 `Shadowrocket-AdBlock-lok.20261007.sgmodule`；固定订阅入口 `Shadowrocket-AdBlock.sgmodule` 与日期文件保持相同内容。
- 本次仅同步名称、文件名和文档，过滤规则未改变。

### Added

- 加入 EasyList China 最近约两周新增的 162 条无条件域名过滤规则，以 DOMAIN-SUFFIX / REJECT 写入稳定模块。
- 保存固定来源 SHA、逐域记录、Shadowrocket 规则清单及本期报告。

### Preserved

- 原有全部 REJECT、DIRECT guards、社区 RULE-SET、URL Rewrite、MITM hostname 与响应清理脚本保持不变。
- 稳定订阅地址保持不变。

### Validation

- 格式、去重、来源增量、域名覆盖和白名单/源例外冲突检查通过。
- 用户明确授权直接更新，未执行 iOS / App 实测。DNS 活跃性未完成核验；不将规则层检查描述为实机兼容保证。


## AdBlock_lok.1 — 2026-09-22

命名清理版本，不改变广告过滤逻辑。

### Changed

- 模块显示名称改为独立维护版本 `AdBlock_lok.1`。
- Response Cleaner 文件由 `scripts/gy-startup-ads-clean.js` 更名为 `scripts/adblock-clean.js`。
- Script 标识与调试前缀去除 `GY` 品牌前缀。
- 稳定模块的所有 `script-path` 已切换到新文件名。

本文件只记录 `lok347/shadowrocket-adblock` 自用维护版本的变化。

## Migration baseline — 2026-09-22

首次建立可维护仓库基线。

### Added

- 将 GY AdBlock v6.2 迁入普通 GitHub Repository。
- 新增本地托管的 `scripts/gy-startup-ads-clean.js`。
- 新增 README、维护 SOP 与变更记录。
- 建立 `main` 稳定版 / `dev` 开发版工作流。

### Changed

- 模块版本标记为 `v6.2-lok.1`。
- Response Cleaner 的 `script-path` 从原作者 Gist 改为本仓库 `main` Raw 地址。
- 保留原作者与 upstream 链接，不改变 v6.2 的广告识别与清理逻辑。

### Review

- 2026-09-22 检查 upstream：仍为 GY AdBlock v6.2，最后活动 2026-09-16。
- 本次没有发现需要新增或删除的广告规则，因此不对过滤逻辑做额外修改。
