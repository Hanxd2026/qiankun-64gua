# 六爻完整性验证规则

本版本不再只检查“检测到六条横向金色带”，而是逐条验证六条阳爻在最终画面中的完整可见性。

## 1. 检测对象

- A：`A/A_stele_R4_3072x2048.png`、`A/A_mobile_R4_1080x1920.png`
- C：`C/C_scroll_R4_3072x2048.png`、`C/C_mobile_R4_1080x1920.png`
- B 冻结，不在本轮修订验证范围。

## 2. 检测区域

- 桌面与手机**分别定义**。
- 区域顶部从第一条线上方 **20px** 开始，底部延伸到第六条线下方 20px。
- 不从第一条线的边界开始截取；`HEXAGRAM_VALIDATION.json` 记录 `detection_region`。
- 每张验证截图显示红色区域顶线、绿色六线框和 Y1–Y6 标签。

## 3. 逐条连续性

对每条线：

1. 取线中心行，沿检测宽度采样；
2. 统计金色像素覆盖率；
3. 计算中心行最大连续缺口 `max_gap_px`；
4. 通过条件：`coverage ≥ 0.97` 且 `max_gap_px ≤ 4`。

## 4. 遮挡检查

- **中心核心遮挡**：取每条线中心 2px 高的核心带，检查非金色像素比例；通过条件 `≤ 0.08`。
  这是为了排除文字、图案、阴影压在线上的情况，同时不把细线外缘抗锯齿误判为遮挡。
- **文字框重叠**：对标题、副题、标签、释文等文字框与每条线矩形求交；通过条件 `0 px²`。
- 六条线的文字框重叠均为 0。

## 5. 数量与区域

- 检测区域内应恰好有 **6 条**连续金色带。
- 每条带按中心位置匹配期望线；匹配偏差超过 18px 视为失败。
- A/C 桌面与手机全部 6/6 通过。

## 6. 限制

- 该验证是基于最终 PNG 的颜色/几何检查，不是 OCR，也不是对“文化含义”的审查。
- 文字框重叠使用设计布局坐标；仍需人工看验证截图确认视觉效果。
- 目视检查仍由 GPT/用户完成；本文件不宣布审美通过。

## 7. 结果文件

- `HEXAGRAM_VALIDATION.json`
- `validation/desktop_A_hexagram_validation.png`
- `validation/mobile_A_hexagram_validation.png`
- `validation/desktop_C_hexagram_validation.png`
- `validation/mobile_C_hexagram_validation.png`
