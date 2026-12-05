---
doc_id: QY-REPORT-ANCHORS
title: 审查锚点台账（task → commit SHA）
version: 1.0.36
date: 2026-12-05
status: REVIEW_PENDING
owner: DSH
reviewer: GPT
approver: 用户
scope: DSH→GPT 交付的 commit 锚点登记
---

# REVIEW-ANCHORS · 审查锚点台账

> 规则（`docs/gpt/CMD-2026-12-02-001.md`）：每次交付只认**完整 40 位 commit SHA**；`git ls-tree -r --full-tree <sha>` 为权威文件清单；短 SHA 不作锚点；历史不删。

| task_id | 交付日期 | 完整 commit SHA（40） | commit URL | 证据入口 | 状态 |
|---|---|---|---|---|---|
| QY-FRM-001 | 2026-12-01 | `0c9570cac08551b94f9f8a8551bb2dc44f4fa5b9` | https://github.com/Hanxd2026/qiankun-64gua/commit/0c9570cac08551b94f9f8a8551bb2dc44f4fa5b9 | `reports/01`、`reports/02`、`reports/03b` | 待 GPT L2 |
| QY-FRM-002 | 2026-12-02 | `1c79116dd8510e20555baecc6eacf93c88abc0fd` | https://github.com/Hanxd2026/qiankun-64gua/commit/1c79116dd8510e20555baecc6eacf93c88abc0fd | `reports/05`–`09`；`reports/manifests/` | 待 GPT L2（修复已提交） |
| QY-AUTO-002 | 2026-12-02 | `3d20f0b3e2bb67f5fc7a349b79bda7619174a1d3` | https://github.com/Hanxd2026/qiankun-64gua/commit/3d20f0b3e2bb67f5fc7a349b79bda7619174a1d3 | 实质修订 `baccd4cb367d41bc93775cffcafb46e5eeeac15b`；`reports/12` v1.1.1；`docs/tasks/QY-AUTO-002.md` | **GPT L2 HOLD（历史）** |
| QY-AUTO-002（第二轮修订） | 2026-12-02 | `aaea4da9ce7cb687d8a41ba2c5b68a8ed6f3b143` | https://github.com/Hanxd2026/qiankun-64gua/commit/aaea4da9ce7cb687d8a41ba2c5b68a8ed6f3b143 | 实质修订 `48b09818a8cd5d9ef480835251f906944f4327bb`；历史基线 `3d20f0b3e2bb67f5fc7a349b79bda7619174a1d3`；R1 `baccd4cb367d41bc93775cffcafb46e5eeeac15b`；`reports/12` v1.1.2 | **GPT L2 HOLD（历史）** |
| QY-AUTO-002（第二轮交付） | 2026-12-02 | `35de9f0718cdfbfe0ce09224f6427c55167f48d1` | https://github.com/Hanxd2026/qiankun-64gua/commit/35de9f0718cdfbfe0ce09224f6427c55167f48d1 | 第二轮实质修订（父 `aaea4da9ce7cb687d8a41ba2c5b68a8ed6f3b143`）；`reports/12` v1.1.2；`docs/tasks/QY-AUTO-002.md` v1.0.3 | **GPT L2 HOLD（历史）** |
| QY-AUTO-002（第三轮审查基线） | 2026-12-02 | `f7679776c1335d8d1033167187da5af34174f1eb` | https://github.com/Hanxd2026/qiankun-64gua/commit/f7679776c1335d8d1033167187da5af34174f1eb | 第二轮回填提交（父 `35de9f0718cdfbfe0ce09224f6427c55167f48d1`）；**不是第三轮实质修订**；`reports/12` v1.1.3 审查基线 | **GPT L2 HOLD（历史）** |
| QY-AUTO-002（第三轮实质修订） | 2026-12-02 | `e804ed1ca90bc738ad285ae99bbefb51720e756d` | https://github.com/Hanxd2026/qiankun-64gua/commit/e804ed1ca90bc738ad285ae99bbefb51720e756d | 第三轮实质修订（父 `f7679776c1335d8d1033167187da5af34174f1eb`）；5 文档；`reports/12` v1.1.3；`docs/tasks/QY-AUTO-002.md` v1.0.4 | **GPT L2 HOLD（待复审）** |
| QY-AUTO-002（第三轮交付锚点） | 2026-12-02 | `a86df1990308a97be0ef782f0c58e3e585471932` | https://github.com/Hanxd2026/qiankun-64gua/commit/a86df1990308a97be0ef782f0c58e3e585471932 | 第三轮回填 SHA（父 `e804ed1ca90bc738ad285ae99bbefb51720e756d`）；`docs/tasks/QY-AUTO-002.md`、`reports/REVIEW-ANCHORS.md` | **GPT L2 HOLD（待复审）** |
| QY-AUTO-002（C1/C2 修正） | 2026-12-03 | `dbb262b7a65eb106c7b2b1221dd23e1cfecb3807` | https://github.com/Hanxd2026/qiankun-64gua/commit/dbb262b7a65eb106c7b2b1221dd23e1cfecb3807 | `reports/12` v1.1.4（C1 字段一致性）；`docs/tasks/QY-AUTO-002.md` v1.0.5（C2 锚点角色核验） | **GPT L2 HOLD（待复审）** |
| QY-AUTO-002（P1 证据闭环盘点） | 2026-12-03 | `61cb82962749f33d825f2b69742998e1cc770040` | https://github.com/Hanxd2026/qiankun-64gua/commit/61cb82962749f33d825f2b69742998e1cc770040 | `reports/14_三项P1_Finding证据闭环盘点_2026-12-03.md`；`reports/12` v1.1.4；`docs/tasks/QY-AUTO-002.md` v1.0.6 | **OPEN（P1，未关闭）** |
| QY-AUTO-002（报告14 定点修正） | 2026-12-03 | `7063a4c1fb33b146e79fcce115a62bc45dc6a9b7` | https://github.com/Hanxd2026/qiankun-64gua/commit/7063a4c1fb33b146e79fcce115a62bc45dc6a9b7 | `reports/14` v1.0.1（C1–C6 修正）；`docs/tasks/QY-AUTO-002.md` v1.0.7 | **OPEN（P1，未关闭）** |
| QY-AUTO-002（报告14 锚点/C3 补正） | 2026-12-03 | `4863d9524ad684156ee4ac482a955db694fe7ba5` | https://github.com/Hanxd2026/qiankun-64gua/commit/4863d9524ad684156ee4ac482a955db694fe7ba5 | `reports/14` v1.0.2（锚点三分、C3 措辞）；`docs/tasks/QY-AUTO-002.md` v1.0.8 | **OPEN（P1，未关闭）** |
| QY-AUTO-002（报告14 v1.0.2 回填） | 2026-12-03 | `63d45cff16300f135f40670f35fe1e19ae845f89` | https://github.com/Hanxd2026/qiankun-64gua/commit/63d45cff16300f135f40670f35fe1e19ae845f89 | 报告 v1.0.2 后续锚点回填提交（父 `4863d9524ad684156ee4ac482a955db694fe7ba5`）；`docs/tasks/QY-AUTO-002.md` v1.0.8 | **OPEN（P1，未关闭）** |
| QY-AUTO-002（reports/12 P0-1/2/3） | 2026-12-03 | `4c587ea256b3f944a52d69eb6957e3a07843423d` | https://github.com/Hanxd2026/qiankun-64gua/commit/4c587ea256b3f944a52d69eb6957e3a07843423d | 报告12 v1.1.5（认证闸门/拓扑排序/迁移矛盾输入）；`docs/tasks/QY-AUTO-002.md` v1.1.0 | **P0 文档修订完成；其他 OPEN（P1）** |
| QY-AUTO-002（reports/12 C7 测试补正） | 2026-12-03 | `50f61dbf63c57403d68e6eca1478f6c3065d000a` | https://github.com/Hanxd2026/qiankun-64gua/commit/50f61dbf63c57403d68e6eca1478f6c3065d000a | 报告12 v1.1.6（§2.4.5 C7 认证前置）；`docs/tasks/QY-AUTO-002.md` v1.1.1 | **P0-1 C7 补正完成；其他 OPEN（P1）** |
| QY-AUTO-002（C7 补正回填） | 2026-12-03 | `62ba9ec148fc8d3a8985993649979773c0842628` | https://github.com/Hanxd2026/qiankun-64gua/commit/62ba9ec148fc8d3a8985993649979773c0842628 | C7 实质补正 `50f61dbf63c57403d68e6eca1478f6c3065d000a` 的后续锚点回填；`docs/tasks/QY-AUTO-002.md` v1.1.1 | **P0-1 C7 补正完成；其他 OPEN（P1）** |
| QY-AUTO-002（reports/12 排序键数据契约） | 2026-12-03 | `eb7cbd4d66a99c8af3c301b36b9d8b07a1f7c7fa` | https://github.com/Hanxd2026/qiankun-64gua/commit/eb7cbd4d66a99c8af3c301b36b9d8b07a1f7c7fa | 报告12 v1.1.7（`committer_unix_seconds` 数据契约/O7–O10）；`docs/tasks/QY-AUTO-002.md` v1.1.2 | **P0-2 文档修订完成；D9 等 OPEN（P1）** |
| QY-AUTO-002（排序键数据契约回填） | 2026-12-03 | `11ba41736170b4519a846ab420e8df88c8dbb93d` | https://github.com/Hanxd2026/qiankun-64gua/commit/11ba41736170b4519a846ab420e8df88c8dbb93d | 数据契约 `eb7cbd4d66a99c8af3c301b36b9d8b07a1f7c7fa` 的后续锚点回填；任务单 v1.1.2 | **P0-2 文档修订完成；D9 等 OPEN（P1）** |
| QY-AUTO-002（迁移排序键补正） | 2026-12-03 | `c8eecf1512bdc7cc26f6b4ea54be5507c805a91e` | https://github.com/Hanxd2026/qiankun-64gua/commit/c8eecf1512bdc7cc26f6b4ea54be5507c805a91e | 报告12 v1.1.8（§3.3.1 迁移取键/M10–M14）；任务单 v1.1.3 | **P0-2 迁移键补正完成；D9 等 OPEN（P1）** |
| QY-AUTO-002（迁移排序键回填） | 2026-12-03 | `e78e73b7538126a2f7c67c8924084c885e8b109b` | https://github.com/Hanxd2026/qiankun-64gua/commit/e78e73b7538126a2f7c67c8924084c885e8b109b | 迁移排序键 `c8eecf1…` 的后续锚点回填；任务单 v1.1.3 | **P0-2 迁移键补正完成；D9 等 OPEN（P1）** |
| QY-AUTO-002（D2/D6/D8/D9 待审材料） | 2026-12-03 | `31c927d133002e6f1f358e1ca48b23ceae0b3adb` | https://github.com/Hanxd2026/qiankun-64gua/commit/31c927d133002e6f1f358e1ca48b23ceae0b3adb | `reports/15_D2D6D8D9待审材料_2026-12-03.md`；任务单 v1.1.4 | **D2/D6/D8/D9 均 OPEN（P1）** |
| QY-AUTO-002（D2/D6/D8/D9 材料回填） | 2026-12-03 | `ca979edcaa1ec3e97e14ee2118d37841f1323e02` | https://github.com/Hanxd2026/qiankun-64gua/commit/ca979edcaa1ec3e97e14ee2118d37841f1323e02 | 报告15 `31c927d…` 的后续锚点回填；任务单 v1.1.4 | **D2/D6/D8/D9 均 OPEN（P1）** |
| QY-AUTO-002（D2/D6/D8/D9 设计方案） | 2026-12-03 | `1c6b788bd176c8ec5a13d0df4073d4cc52cd9c5c` | https://github.com/Hanxd2026/qiankun-64gua/commit/1c6b788bd176c8ec5a13d0df4073d4cc52cd9c5c | `reports/16_D2D6D8D9设计方案_2026-12-03.md`；任务单 v1.1.5 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.1 补正） | 2026-12-03 | `261fc9953ff8f9fb7de6ceb89f0d3f9435bc4168` | https://github.com/Hanxd2026/qiankun-64gua/commit/261fc9953ff8f9fb7de6ceb89f0d3f9435bc4168 | 报告16 v1.0.1（GPT HOLD 定点补正）；任务单 v1.1.6 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.2 补正） | 2026-12-03 | `8638bc9aaf99b039affcbffc08516f91c83bb019` | https://github.com/Hanxd2026/qiankun-64gua/commit/8638bc9aaf99b039affcbffc08516f91c83bb019 | 报告16 v1.0.2（信任链/幂等键/补扫闸门/anchor 保护）；任务单 v1.1.7 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.3 补正） | 2026-12-03 | `8d8efdca0a8647cd716cb37e568ddb8acd77a337` | https://github.com/Hanxd2026/qiankun-64gua/commit/8d8efdca0a8647cd716cb37e568ddb8acd77a337 | 报告16 v1.0.3（txn/nonce、reopen 并发、T2 唯一状态、anchor=head 空增量）；任务单 v1.1.8 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.3 回填） | 2026-12-03 | `f65e888ee23708e660f5d232bceffcd199a0e5a8` | https://github.com/Hanxd2026/qiankun-64gua/commit/f65e888ee23708e660f5d232bceffcd199a0e5a8 | 报告16 v1.0.3 的后续锚点回填；任务单 v1.1.8 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.4 补正） | 2026-12-03 | `01cd00df6881cad6c78fbc637db7cbebc9e3f05b` | https://github.com/Hanxd2026/qiankun-64gua/commit/01cd00df6881cad6c78fbc637db7cbebc9e3f05b | 报告16 v1.0.4（C1–C5：D8 字段规则、D9 图遍历、D2 snapshot、D6 生命周期、状态范围）；任务单 v1.1.9 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.5 补正） | 2026-12-03 | `a1af35a4bf676dc2c5a04f7a9c1c7c438ddb5234` | https://github.com/Hanxd2026/qiankun-64gua/commit/a1af35a4bf676dc2c5a04f7a9c1c7c438ddb5234 | 报告16 v1.0.5（C6 D9 HTTP 语义、C7 四阶段、C8 D6 恢复）；任务单 v1.2.0 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.6 补正） | 2026-12-03 | `dc3cf545b3d49e91972c2203d5c8a48c4865278e` | https://github.com/Hanxd2026/qiankun-64gua/commit/dc3cf545b3d49e91972c2203d5c8a48c4865278e | 报告16 v1.0.6（C9 completed 传播、C10 404 证据、C11 PREPARED 恢复）；任务单 v1.2.1 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.7 补正） | 2026-12-03 | `3f7a1c097cfb48819105f64d3bbeb1d5e6322434` | https://github.com/Hanxd2026/qiankun-64gua/commit/3f7a1c097cfb48819105f64d3bbeb1d5e6322434 | 报告16 v1.0.7（C12 completed 条件统一/传播去重、C13 404 一律 HOLD）；任务单 v1.2.2 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.7 交付锚点） | 2026-12-03 | `a0c1d9b9519ca42e69d8e54945e4675146e622e7` | https://github.com/Hanxd2026/qiankun-64gua/commit/a0c1d9b9519ca42e69d8e54945e4675146e622e7 | **v1.0.7 后续锚点回填提交；父提交 `3f7a1c097cfb48819105f64d3bbeb1d5e6322434`**；实质修订与交付锚点分开登记 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.8 补正） | 2026-12-03 | `35b8ecfd214f41ff5fbc236fd565a21b901adb1d` | https://github.com/Hanxd2026/qiankun-64gua/commit/35b8ecfd214f41ff5fbc236fd565a21b901adb1d | 报告16 v1.0.8（C14 completed 唯一生成、C15 v1.0.7 交付锚点登记）；任务单 v1.2.3 | **方案待审；四项仍 OPEN（P1）** |
| QY-AUTO-002（报告16 v1.0.8 交付锚点） | 2026-12-03 | `a5058c8cdcdf8e5ba4f365ad2b970764c674ac47` | https://github.com/Hanxd2026/qiankun-64gua/commit/a5058c8cdcdf8e5ba4f365ad2b970764c674ac47 | **v1.0.8 后续锚点回填提交；父提交 `35b8ecfd214f41ff5fbc236fd565a21b901adb1d`**；实质修订与交付锚点分开登记 | **方案待审；四项仍 OPEN（P1）** |
| QY-PROD-GATE-001（产品制作启动条件核验） | 2026-12-03 | `adcdd076274bf9be9778cc0128d8b447de599d44` | https://github.com/Hanxd2026/qiankun-64gua/commit/adcdd076274bf9be9778cc0128d8b447de599d44 | `reports/产品制作启动条件核验报告_2026-12-03.md` v1.0.0（只读核验，非开工批准） | **QY-TEAM-001 UNKNOWN；数据/C-01/仓库审批 BLOCKED；不构成产品启动批准** |
| QY-PROD-GATE-001（产品制作启动条件核验 v1.0.1） | 2026-12-03 | `f8e42912fa2ad02e3fe44e5b09f8680f134e2078` | https://github.com/Hanxd2026/qiankun-64gua/commit/f8e42912fa2ad02e3fe44e5b09f8680f134e2078 | `reports/产品制作启动条件核验报告_2026-12-03.md` v1.0.1；原始六项P1追溯+64卦差异机器输出；父提交 `1eab395ae527418493f35a3705ae8c0bc26b3c95` | **六项P1均 OPEN；QY-TEAM-001 未 PASS；不构成启动批准** |
| QY-VIS-000（乾卦V3基准/64卦模板） | 2026-12-04 | `b788de80e73170c60ee14328c8b8003d3f274932` | https://github.com/Hanxd2026/qiankun-64gua/commit/b788de80e73170c60ee14328c8b8003d3f274932 | 乾卦V3基准归档、分层SVG模板、八卦/六爻组件、坤卦试验稿；报告 `reports/乾卦V3基准冻结与64卦模板_2026-12-04.md`；父提交 `2c42c78932569c352eab710755a71fd7246c5a88` | **TEMPLATE_BUILT_PENDING_GPT_REVIEW；未批量生产** |
| QY-VIS-000（乾卦V3模板视觉修订） | 2026-12-04 | `5dd94b9f9f67457825338a0b0f37af2a6bcd3b6e` | https://github.com/Hanxd2026/qiankun-64gua/commit/5dd94b9f9f67457825338a0b0f37af2a6bcd3b6e | 单列竖排/楷体标题/纸纹山体/六爻面板加框；报告 v1.0.1；父提交 `1afa80bc296de38ae63bcc012d89e6ba3fc0a26c` | **TEMPLATE_BUILT_PENDING_GPT_REVIEW；未批量生产** |
| QY-VIS-B3（六爻标题局部验证） | 2026-12-04 | `32c74fb45b520deddfb6402e6182a970d291e641` | https://github.com/Hanxd2026/qiankun-64gua/commit/32c74fb45b520deddfb6402e6182a970d291e641 | B3 标题三爻→六爻局部对照、原图只读分析、固定底图技术方案；报告 `reports/B3六爻标题局部验证_2026-12-04.md`；父提交 `211583637447fcdd241cc2042abb17f0339d49af` | **B3_LOCAL_PROTOTYPE_PENDING_GPT_REVIEW；未批量** |
| QY-VIS-B3-v2（六爻标题可运行原型） | 2026-12-04 | `61e9f9a7180eb6b1984d04525f787b23ee13f5c4` | https://github.com/Hanxd2026/qiankun-64gua/commit/61e9f9a7180eb6b1984d04525f787b23ee13f5c4 | 乾坤 B3 标题稿、固定区/八卦盘校验、6 卦结构测试；报告 `reports/B3六爻标题局部验证_v2_2026-12-04.md`；父提交 `bea9697ac1214a27aa249c64ff1eb8851b7d027d` | **B3_LOCAL_PROTOTYPE_PENDING_GPT_REVIEW；未批量** |
| QY-ART-001 R4（乾卦 A/C 修订） | 2026-12-05 | `d12e714f59ad99f7a6caeceb6d4d79bc9cdeccf9` | https://github.com/Hanxd2026/qiankun-64gua/commit/d12e714f59ad99f7a6caeceb6d4d79bc9cdeccf9 | R4 A/C 修订、手机重排、HEXAGRAM_VALIDATION、MANIFEST/SHA；父提交 `8b4f05e3264cd0ee1cc96eb778dfa6f3a6e40845`；审计 `reports/QY-TEAM-001_R4_monitor_state_audit_2026-12-05.md` | **GPT_REVIEW_PENDING（R4）** |
| QY-VISUAL-ENGINE-001（固定视觉引擎骨架） | 2026-12-04 | `fc161bec878fecc53186e7e82d037632eba536f8` | https://github.com/Hanxd2026/qiankun-64gua/commit/fc161bec878fecc53186e7e82d037632eba536f8 | 设计变量/布局/组件/renderer/validator；报告 `reports/QY-VISUAL-ENGINE-001_固定视觉渲染引擎_2026-12-04.md`；父提交 `48851ce09da24162c48154daddc3e26d2c0edf25` | **PENDING；资产与字体未批准；未批量** |

## 使用规则

1. 交付时：`git push` → 记录完整 SHA → 登记本表 → 把 SHA + commit URL 发给 GPT。
2. GPT 复审：以该 SHA 的树为准；若有后续提交，以新 SHA 为新锚点，旧锚点保留。
3. DSH 自测（L1）只作为证据附件，不构成独立验收。
4. 本表不记录 ZIP、附件或临时链接。

## 变更记录

| 版本 | 日期 | 变更 | 签署 |
|---|---|---|---|
| 1.0.0 | 2026-12-02 | 首版；登记 QY-FRM-001 锚点 `0c9570c…` | DSH-8138cdf7 |
| 1.0.1 | 2026-12-02 | 登记 QY-FRM-002 修复提交 `1c79116…` | DSH-8138cdf7 |
| 1.0.2 | 2026-12-02 | 登记 QY-AUTO-002（基线 3d20f0b3e2bb67f5fc7a349b79bda7619174a1d3，修订 baccd4cb367d41bc93775cffcafb46e5eeeac15b，GPT L2 HOLD） | DSH-8138cdf7 |
| 1.0.3 | 2026-12-02 | 登记 QY-AUTO-002 最新交付 aaea4da9ce7cb687d8a41ba2c5b68a8ed6f3b143 / 实质修订 48b09818a8cd5d9ef480835251f906944f4327bb（保留历史） | DSH-8138cdf7 |
| 1.0.4 | 2026-12-02 | 登记第二轮交付 35de9f0718cdfbfe0ce09224f6427c55167f48d1（reports/12 v1.1.2）；保留 aaea4da9ce7cb687d8a41ba2c5b68a8ed6f3b143/3d20f0b3e2bb67f5fc7a349b79bda7619174a1d3/baccd4cb367d41bc93775cffcafb46e5eeeac15b | DSH-8138cdf7 |
| 1.0.5 | 2026-12-02 | 登记第三轮最终交付 f7679776c1335d8d1033167187da5af34174f1eb（reports/12 v1.1.3）；保留 35de9f0718cdfbfe0ce09224f6427c55167f48d1 等历史 | DSH-8138cdf7 |
| 1.0.6 | 2026-12-02 | 登记第三轮交付 e804ed1ca90bc738ad285ae99bbefb51720e756d；保留 f7679776c1335d8d1033167187da5af34174f1eb 等历史 | DSH-8138cdf7 |
| 1.0.7 | 2026-12-03 | C2 锚点角色修正：f7679776c1335d8d1033167187da5af34174f1eb=第三轮审查基线、e804ed1ca90bc738ad285ae99bbefb51720e756d=第三轮实质修订、a86df1990308a97be0ef782f0c58e3e585471932=第三轮交付锚点；历史保留 | DSH-8138cdf7 |
| 1.0.8 | 2026-12-03 | 登记 C1/C2 修正交付 dbb262b；保留全部历史 | DSH-8138cdf7 |
| 1.0.9 | 2026-12-03 | 登记 P1 证据闭环盘点交付 61cb829；三项 Finding 均 OPEN | DSH-8138cdf7 |
| 1.0.10 | 2026-12-03 | 登记报告14 C1–C6 修正交付 7063a4c；三项 Finding 仍 OPEN | DSH-8138cdf7 |
| 1.0.11 | 2026-12-03 | 登记报告14 锚点/C3 补正交付 4863d95；三项 Finding 仍 OPEN | DSH-8138cdf7 |
| 1.0.12 | 2026-12-03 | 登记报告14 v1.0.2 后续锚点回填 63d45cf；三项 Finding 仍 OPEN | DSH-8138cdf7 |
| 1.0.13 | 2026-12-03 | 登记 reports/12 v1.1.5 P0-1/2/3 修订 4c587ea | DSH-8138cdf7 |
| 1.0.14 | 2026-12-03 | 登记 reports/12 v1.1.6 C7 测试认证补正 50f61db | DSH-8138cdf7 |
| 1.0.15 | 2026-12-03 | 登记 C7 回填 62ba9ec 与排序键数据契约 eb7cbd4 | DSH-8138cdf7 |
| 1.0.16 | 2026-12-03 | 登记数据契约回填 11ba417 与迁移排序键补正 c8eecf1 | DSH-8138cdf7 |
| 1.0.17 | 2026-12-03 | 登记迁移键回填 e78e73b 与 D2/D6/D8/D9 待审材料 31c927d | DSH-8138cdf7 |
| 1.0.18 | 2026-12-03 | 登记材料回填 ca979ed 与设计方案 1c6b788 | DSH-8138cdf7 |
| 1.0.19 | 2026-12-03 | 登记报告16 v1.0.1 补正 261fc99 | DSH-8138cdf7 |
| 1.0.20 | 2026-12-03 | 登记报告16 v1.0.2 补正 8638bc9 | DSH-8138cdf7 |
| 1.0.21 | 2026-12-03 | 登记报告16 v1.0.3 补正 8d8efdc | DSH-8138cdf7 |
| 1.0.22 | 2026-12-03 | 登记 v1.0.3 回填 f65e888 与 v1.0.4 补正 01cd00d | DSH-8138cdf7 |
| 1.0.23 | 2026-12-03 | 登记报告16 v1.0.5 补正 a1af35a | DSH-8138cdf7 |
| 1.0.24 | 2026-12-03 | 登记报告16 v1.0.6 补正 dc3cf54 | DSH-8138cdf7 |
| 1.0.25 | 2026-12-03 | 登记报告16 v1.0.7 补正 3f7a1c0 | DSH-8138cdf7 |
| 1.0.26 | 2026-12-03 | 登记 v1.0.7 交付锚点 a0c1d9b（父 3f7a1c0） | DSH-8138cdf7 |
| 1.0.27 | 2026-12-03 | 登记报告16 v1.0.8 补正 35b8ecf | DSH-8138cdf7 |
| 1.0.28 | 2026-12-03 | 登记 v1.0.8 交付锚点 a5058c8（父 35b8ecf） | DSH-8138cdf7 |
| 1.0.29 | 2026-12-03 | 登记产品制作启动条件核验报告 adcdd07 | DSH-8138cdf7 |
| 1.0.30 | 2026-12-03 | 登记产品核验报告 v1.0.1 补正 f8e4291（父 1eab395） | DSH-8138cdf7 |
| 1.0.31 | 2026-12-04 | 登记乾卦V3基准/64卦模板 b788de8 | DSH-8138cdf7 |
| 1.0.32 | 2026-12-04 | 登记乾卦V3模板视觉修订 5dd94b9 | DSH-8138cdf7 |
| 1.0.33 | 2026-12-04 | 登记 B3 六爻标题局部验证 32c74fb | DSH-8138cdf7 |
| 1.0.34 | 2026-12-04 | 登记 B3 v2 可运行原型 61e9f9a | DSH-8138cdf7 |
| 1.0.35 | 2026-12-04 | 登记 QY-VISUAL-ENGINE-001 fc161be | DSH-8138cdf7 |
| 1.0.36 | 2026-12-05 | 登记 QY-ART-001 R4 锚点 d12e714；状态修正见 R4 state audit | DSH-8138cdf7 |

> 签署：DSH-8138cdf7 · 2026-12-02
