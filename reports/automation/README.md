# reports/automation · 监控状态说明

## 文件

| 文件 | 作用 |
|---|---|
| `monitor_state.json` | QY-AUTO-001 Phase A 的持久状态；由 `.github/workflows/repository-monitor.yml` 在窗口内原子更新并提交（提交信息带 `[skip-monitor]`） |
| `monitor_state.lock` | Linux runner 上的进程互斥锁（不提交；`.gitignore` 可选） |

## 状态字段

| 字段 | 含义 |
|---|---|
| `last_seen_sha` | 最近一次看到的非机器人 `main` 提交 SHA |
| `last_processed_sha` | 最近一次已登记处理（去重锚点）的 SHA；`NO_UPDATE` 判定依据 |
| `last_check_at` | 最近一次**写入状态**的检查时间（Asia/Taipei ISO 8601） |
| `last_result` | `NEW_COMMIT` / `NO_UPDATE`（仅日志）/ `WRAPUP_DEFERRED` / `NEVER_RUN` |
| `pending_review_sha` | 待 GPT 审查的 SHA（Phase A 只登记，**不触发 GPT**） |
| `pending_review_status` | `GPT_REVIEW_PENDING` / `DEFERRED_TO_NEXT_DAY` / `NONE` |
| `gpt_trigger` | 固定 `NOT_IMPLEMENTED`：Phase B/C 通道未验证，禁止宣称自动审查 |
| `last_commit` | 最近检测到的提交详情（父提交、说明、文件清单，文件最多 300 个） |

## 设计要点

1. **原子更新**：临时文件写入 + `os.replace`，不会出现半个 JSON。
2. **并发保护**：workflow `concurrency: repository-monitor` 串行；脚本再加 Linux `flock`。
3. **防自触发**：忽略 `github-actions[bot]` 与提交信息含 `[skip-monitor]` 的提交，避免状态提交被当成“新提交”。
4. **窗口**：08:00–22:29 正常；22:30–22:59 只收尾（新提交延后到次日）；23:00–07:59 不写入。
5. **无新提交**：不写状态文件（避免每 30 分钟产生无意义提交），仅在 Actions Step Summary 记录 `NO_UPDATE`。
6. **失败**：API 异常退出非 0，状态保持不变，由 Actions 运行记录报错。

## 明确未实现（Phase B/C）

- 没有调用 GPT、没有创建审查任务、没有回写 `reports/gpt-reviews/`。
- `pending_review_status=GPT_REVIEW_PENDING` 只表示“等待审查”，**不等于已唤醒 GPT**。
