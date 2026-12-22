# Project Log（项目日志）

## Day 4 — 程序正确性验证

### Step 4.1 手动计算评分指标

目的：通过手动计算练习数据的 Brier Score 和 Log Loss，
验证 analyze.py 中评分计算的正确性。

数据来源：data/practice.csv

测试集数据：

| Event ID | Predicted Probability (p) | Actual Outcome (y) |
|---|---:|---:|
| D | 0.8 | 1 |
| E | 0.3 | 0 |
| F | 0.6 | 1 |

#### 1. Brier Score

Brier Score = [(0.8-1)² + (0.3-0)² + (0.6-1)²] / 3
            = (0.04 + 0.09 + 0.16) / 3
            = 0.096667

#### 2. Log Loss

Log Loss = -[ln(0.8) + ln(1-0.3) + ln(0.6)] / 3
         = -[ln(0.8) + ln(0.7) + ln(0.6)] / 3
         = 0.363548

#### 3. 结果核对

| Metric | Manual Calculation | Expected Program Output |
|---|---:|---:|
| Brier Score | 0.096667 | 0.096667 |
| Log Loss | 0.363548 | 0.363548 |

#### 4. 验证结论

手动计算结果与 analyze.py 输出结果一致，
两项评分指标均通过本次练习数据验证。


## Snapshot Integrity and Git Line Ending Correction

- Issue: Git automatically converted the frozen snapshot
  from CRLF to LF, resulting in a SHA256 mismatch.
- Cause: Automatic line-ending normalization during Git staging.
- Correction: Added a file-specific rule in .gitattributes
  to preserve the original bytes of data/snapshot.csv.
- Verification: The SHA256 of the newly cloned snapshot
  matches the original frozen SHA256.
- Data impact: No changes to observations, labels, prices,
  research rules or statistical results.