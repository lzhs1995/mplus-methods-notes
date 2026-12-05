# Validation status · 驗證狀態

Initial publication: 2026-11-10.

| Check | Status |
|---|---|
| Python data generation | Run locally with the Python standard library |
| Same seed gives identical generated files | Checked independently in two temporary directories |
| Row counts, columns, numeric range, binary coding | Checked for all five examples |
| Relative Markdown links | Checked locally |
| Original research files in public tree | Excluded; public material is newly prepared |
| Mplus parser and estimation | **Not run at initial publication: Mplus was not installed in the publishing environment.** One later batch run is recorded below |
| Convergence and replication of maximum log likelihood | Not evaluated |
| Statistical recovery, power, model selection, causal identification | Not evaluated |

## 2026-12-01 demo batch · 示範批次

For the demo video, the five examples were run once as a batch in Mplus 9 on Windows on 2026-12-01 (Taipei time; the output headers show 11/30/2026 from the Windows clock). The batch inputs differ from `examples/*/model.inp` only in the `DATA: FILE` name. Each of the five outputs reports normal termination and contains no `*** WARNING`. The three mixture models report that the best log likelihood was replicated, and Mplus suggests rerunning with at least twice the random starts; that rerun was not done. The outputs are not in this repository. The rows marked "Not evaluated" above still apply.

2026-12-01（台北時間；輸出檔頭依 Windows 時鐘顯示 11/30/2026）為製作示範影片，在 Windows 上以 Mplus 9 對五個示例做過一次批次執行。批次輸入與 `examples/*/model.inp` 只差 `DATA: FILE` 的檔名。五份輸出都回報正常終止，沒有 `*** WARNING`；三個混合模型回報最佳對數概似值已重現，Mplus 建議以至少兩倍的隨機起始值重跑，這次沒有重跑。輸出不在本倉庫中；上表標為「Not evaluated」的各項仍然成立。

An executable-looking input file is not evidence that Mplus accepted or estimated it. Before research use, run the intended Mplus version, inspect all warnings and errors, inspect replicated likelihoods for mixture models, and assess substantive identification and measurement assumptions. Synthetic examples do not establish causal identification.

Python 檢查通過不代表 Mplus 語法已執行或模型已收斂。投入研究前，須用實際 Mplus 版本檢查錯誤與警告、混合模型最大概似值重現、識別條件與測量假設。合成資料示例不建立因果識別。
