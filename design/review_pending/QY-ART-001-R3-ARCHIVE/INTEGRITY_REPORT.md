# QY-ART-001-R3 · 交付完整性核验报告

核验人：WorkBuddy（归档监督）
核验时间：2026-12-05 10:30 +08:00
核验对象：`design/review_pending/QY-ART-001-R3/`（main 分支）
核验基准 commit：`75966b360804fe451cc337e9505abecabf2f7f68`（`docs: 修正交付清单哈希`，Hanxd2026，2026-12-05T02:30:27Z）

## 核验方法

从 GitHub 原始文件地址逐文件下载真实字节流，复算 SHA-256，与 DSH 的 `MANIFEST.json` / `SHA256SUMS.txt` 登记值逐项比对；PNG 用图像库读取实际像素尺寸。GitHub 接口返回的 `SHA` 是 git blob 的 SHA-1，**不是** SHA-256，不能作为完整性依据，故全部按内容重算。

## 核验时点的说明

本轮核验期间，main 从 `d56f290`（bot 状态更新）前进到 `75966b3`（DSH 修正清单）。`75966b3` 同时补齐了手机预览、局部裁切、缩放检查、READABILITY.md，并修正了清单哈希。**本报告以 `75966b3` 为唯一基准**，先前基于旧提交的中途结论已作废。

## 逐项结果

### 高清原图（3）

| 文件 | 实测字节 | 实测 SHA-256 | 哈希 | 尺寸 |
|---|---|---|---|---|
| A/A_stele_3072x2048.png | 6979474 | f4b8fc1137f88d5aba4559e35aa577f36efffe49c907dbe01f8260ef3fe134a4 | ✅ | 3072×2048 |
| B/B_mirror_3072x2048.png | 5626367 | b70a59bc9a51e97161ae88166f30d99d50f9726fbf13543a10e41cae17f9eda3 | ✅ | 3072×2048 |
| C/C_scroll_3072x2048.png | 6771122 | e351b8b735806baa063a5bf74acd4fdb593589ff21e4f61a24585f53abcc9b0f | ✅ | 3072×2048 |

### 辅助材料（19 张 PNG）

- 三方向对照图 1 张：`comparison/three_directions.png`，3072×820，哈希 ✅
- 手机竖屏真实比例预览 3 张：A/B/C 各 `mobile/*_1080x1920.png`，实测尺寸均 1080×1920，哈希 ✅
- 关键局部高清裁切 12 张：A/B/C 各 `crops/` 下 edge_detail、hexagram_detail、material_detail、text_detail，哈希 ✅
- 缩放可读性检查 3 张：A/B/C 各 `scale_check_*.png`，实测尺寸均 1600×2307，哈希 ✅

以上 19 张 + 3 张高清原图 = 22 张 PNG，字节数与 SHA-256 **全部匹配** DSH 清单。

### 文本文件（4）：CRLF/LF 差异说明

直接按 GitHub 下载内容复算，4 个文本文件的哈希与 DSH 清单不一致：

| 文件 | GitHub LF 字节 | DSH 清单字节 | 差值 = 行数 |
|---|---|---|---|
| DIRECTIONS.md | 5852 | 5997 | 145 |
| HEXAGRAM_CHECK.json | 3044 | 3282 | 238 |
| READABILITY.md | 1814 | 1844 | 30 |
| README.md | 1917 | 1968 | 51 |

将下载内容的 LF 还原为 CRLF 后复算，四个文件哈希**全部与 DSH 清单逐字节一致**：
- DIRECTIONS.md → `7a9c2c50d12d556cb0e3e3347c73aeca8f54e83a4e981ed5367321a2644894c0`
- HEXAGRAM_CHECK.json → `fba0e810ee94364d67b3316d385e5d114fdefbff60e2f8263e5828bc4498fbc4`
- READABILITY.md → `0a8b1cb1fa65fe11cecc464b0b41788f2ba152bca9970ebdbb020afb0934cbcb`
- README.md → `d503325b4bd6d4822fd7f9b81e8ccd78b87d2d60bc3920c06522c04e4cc5e274`

结论：DSH 在 Windows 本地按 CRLF 计算哈希，推送到 GitHub 后 git 自动规范化为 LF，属跨平台换行差异，**非内容篡改、非数据错误**。若 GPT 需要 raw 地址与 `SHA256SUMS.txt` 直接校验一致，建议 DSH 统一以 LF 重算清单，或在 `.gitattributes` 固定换行策略。WorkBuddy 不改原文件，已在 `VERIFIED_MANIFEST.json` 同时给出 LF 口径哈希。

## 乾卦六爻验证记录

`HEXAGRAM_CHECK.json`（CRLF 口径哈希已核）记录 A/B/C 三方向 `detected_bands` 均为 6、`six_lines_verified: true`，并含 A/B/C 三张手机预览的六爻检测（均为 6 段）。此记录存在且与文件哈希一致；WorkBuddy 不重复做审美判断。

## 数量与体量

DSH R3 交付共 **26 个文件**（22 PNG + 4 文本），清单登记合计 **37,912,740 字节 ≈ 36.16 MiB**。其中：高清原图 3 张、手机预览 3 张、局部裁切 12 张、缩放检查 3 张、对照图 1 张、文档 4 份。

## 边界声明

本轮仅归档与完整性检查。未做审美判断，未修改任何原始作品、V3、生产页面、渲染代码或部署；未改动 `reports/automation/monitor_state.json`（bot 管理），任务状态保持 `GPT_REVIEW_PENDING`。
