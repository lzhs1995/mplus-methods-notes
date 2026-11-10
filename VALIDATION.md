# Validation status · 驗證狀態

Initial publication: 2026-11-10.

| Check | Status |
|---|---|
| Python data generation | Run locally with the Python standard library |
| Same seed gives identical generated files | Checked independently in two temporary directories |
| Row counts, columns, numeric range, binary coding | Checked for all five examples |
| Relative Markdown links | Checked locally |
| Original research files in public tree | Excluded; public material is newly prepared |
| Mplus parser and estimation | **Not run: Mplus is not installed in the publishing environment** |
| Convergence and replication of maximum log likelihood | Not evaluated |
| Statistical recovery, power, model selection, causal identification | Not evaluated |

An executable-looking input file is not evidence that Mplus accepted or estimated it. Before research use, run the intended Mplus version, inspect all warnings and errors, inspect replicated likelihoods for mixture models, and assess substantive identification and measurement assumptions. Synthetic examples do not establish causal identification.

Python 檢查通過不代表 Mplus 語法已執行或模型已收斂。投入研究前，須用實際 Mplus 版本檢查錯誤與警告、混合模型最大概似值重現、識別條件與測量假設。合成資料示例不建立因果識別。
