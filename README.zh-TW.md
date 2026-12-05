<div align="center">

<img src="assets/logo.svg" alt="Mplus Methods Notes 標誌：中介模型的三個節點" width="80">

# Mplus 方法筆記

**中介、調節、潛在轉換分析（LTA）、Mover–Stayer 與多群組 LTA 的教學筆記及固定種子合成 Mplus 示例；是學習資源，不是重現資料包。**

![Python 3.10+, standard library only](https://img.shields.io/badge/Python-3.10%2B_standard_library-356484)
![Mplus: your own licensed copy](https://img.shields.io/badge/Mplus-your_own_licensed_copy-555)

[English](README.md) · 繁體中文

[觀看示範](#demo) · [使用方式](#usage) · [這不是什麼](#boundaries) · [自我檢查](#check)

<img src="assets/hero.svg" alt="示意圖：中介、調節、潛在轉換、mover–stayer LTA 與多組 LTA 五個範例，各標出其 model.inp 路徑" width="900">

</div>

整理中介、調節、潛在轉換分析（LTA）、Mover–Stayer 模型與多群組 LTA 的教學筆記和合成示例，由 Ruipeng LU（盧瑞鵬）維護。

這是方法學習入口，不是實證重現資料包。所有示例資料都由固定亂數種子產生；不包含調查個體資料、未發表稿件、研究估計輸出或原倉庫歷史。

<a id="demo"></a>

<a href="https://www.youtube.com/watch?v=r0wtwrbc3PQ"><img src="https://i.ytimg.com/vi/r0wtwrbc3PQ/maxresdefault.jpg" alt="五個 Mplus 模型，各該讀哪一行？" width="560"></a>
<br><sub>五個 Mplus 模型，各該讀哪一行？（1:48）· English / 繁體中文字幕 · 合成資料</sub>

| 主題 | 說明 | 示例 |
|---|---|---|
| 中介分析 | [間接效果](notes/mediation.md) | [線性中介](examples/mediation/model.inp) |
| 調節分析 | [交互作用](notes/moderation.md) | [觀察變數乘積項](examples/moderation/model.inp) |
| 潛在轉換分析 | [狀態與轉換](notes/lta.md) | [兩期、兩類](examples/lta/model.inp) |
| Mover–Stayer LTA | [穩定與變動群體](notes/mover-stayer.md) | [三期、兩狀態](examples/mover-stayer/model.inp) |
| 多群組 LTA | [群組比較](notes/multiple-group.md) | [已知群組的轉換差異](examples/multiple-group/model.inp) |

[跟著五個採用合成資料的 Mplus 範例](https://www.youtube.com/watch?v=r0wtwrbc3PQ)，從讀取間接效果與交互作用係數，到讀取兩個已知群組的轉換機率。

<a id="usage"></a>

## 使用方式

先用 Python 3.10 以上版本產生合成資料，不需安裝額外套件：

```bash
python3 scripts/generate_synthetic.py
python3 scripts/validate_examples.py
```

再進入單一示例目錄，以已授權的 Mplus 執行，例如：

```bash
cd examples/mediation
mplus model.inp
```

混合模型示例需要支援相應功能的 Mplus 版本。Python 檢查涵蓋資料維度、有限數值、二元編碼、可重現生成與文件連結。**本次首版尚未執行 Mplus 估計**，不把靜態檢查當成語法執行、收斂、類別數或推論品質的驗證，詳見[驗證狀態](VALIDATION.md)。

2026-12-01 為製作示範影片，曾在 Windows 上以 Mplus 9 對五個示例做過一次批次執行，資料由 `scripts/generate_synthetic.py` 產生。五個模型都回報正常終止、沒有警告；三個混合模型重現了最佳對數概似值，Mplus 建議以至少兩倍的隨機起始值重跑，這次沒有重跑。這些輸出不在本倉庫中；單次執行也不涵蓋[驗證狀態](VALIDATION.md)中仍列為未評估的檢查。

<a id="boundaries"></a>

## 這不是什麼

- 不是實證重現資料包。示例使用虛構變數及參數，不重現、也不驗證原研究模型的結果。
- Python 檢查通過，不代表 Mplus 已接受或估計了模型。
- 合成資料示例不建立因果識別；統計復原、檢定力與模型選擇都未評估。
- 目前尚未授予再散布授權，見 [PROVENANCE.md](PROVENANCE.md)。
- Mplus 是另行授權的商業產品，本專案與 Mplus 作者無隸屬關係。

<a id="check"></a>

## 自我檢查

`scripts/validate_examples.py` 會輸出一段 JSON 摘要。2026-12-05 的結果如下：

```json
{
  "status": "PASS",
  "synthetic_examples": 5,
  "rows_each": 1200,
  "deterministic": true,
  "local_links_checked": 33,
  "mplus_estimation": "NOT_RUN"
}
```

`NOT_RUN` 表示這個腳本不會啟動 Mplus。本倉庫沒有 CI workflow，修改示例或連結後請自行執行這項檢查。

## 原始研究內容

原五個倉庫已私有保存：`Mediation` 主要是模型輸出，`Moderation` 原本只有簡短 README，其餘 LTA 倉庫混有語法、資料、輸出和稿件。此處依主題重新整理，提供新編合成示例，不公開搬運原始研究內容。來源與授權範圍見 [PROVENANCE.md](PROVENANCE.md)。

## 參考資料

指令與模型規格以 [Mplus 官方使用指南](https://www.statmodel.com/ugexcerpts.shtml)為準。各篇筆記連結到相應的官方章節。本專案與 Mplus 作者及產品無隸屬關係。

## 相關專案

- [clauder-rstudio-workbench](https://github.com/lzhs1995/clauder-rstudio-workbench)：RStudio 智慧代理工作臺，含 ClaudeR 連線、compareGroups 表格與成對 CMAverse 中介分析。
- [stata-workbench-shared-session](https://github.com/lzhs1995/stata-workbench-shared-session)：人與代理共用的 Stata 執行環境。
- [thesis-refiner](https://github.com/lzhs1995/thesis-refiner)：以證據追溯精煉論文，用 NotebookLM 審閱凍結 PDF 並在本地核驗。

尚未附授權檔案，見 [PROVENANCE.md](PROVENANCE.md)。
