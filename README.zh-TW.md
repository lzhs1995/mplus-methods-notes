<div align="center">

<img src="assets/logo.svg" alt="Mplus Methods Notes 標誌：中介模型的三個節點" width="80">

# Mplus 方法筆記

**中介、調節、潛在轉換分析（LTA）、Mover–Stayer 與多群組 LTA 的教學筆記及固定種子合成 Mplus 示例；是學習資源，不是重現資料包。**

![Python 3.10+, standard library only](https://img.shields.io/badge/Python-3.10%2B_standard_library-356484)
![Mplus: your own licensed copy](https://img.shields.io/badge/Mplus-your_own_licensed_copy-555)

[English](README.md) · 繁體中文

[觀看示範](#demo) · [功能](#features) · [架構](#architecture) · [使用方式](#usage) · [這不是什麼](#boundaries) · [自我檢查](#check) · [相關專案](#related-projects) · [更新紀錄](#更新紀錄) · [引用](#引用) · [Star 歷史](#star-歷史)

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

<a id="features"></a>

## 功能

<p align="center"><img src="assets/features-overview.png" width="100%" alt="圖 1：六格編號的終端畫面。1 generate_synthetic.py 為每個示例產生 1,200 筆資料，Python 檢查通過；2 mediation.out 的 INDIRECT 為 0.257；3 moderation.out 的 XW 為 0.407；4 LTA 轉換表第 1 列第 2 欄為 0.262；5 變動群的轉換為 0.432；6 同一轉換在第 0 組為 0.232、第 1 組為 0.455"></p>
<p align="center">圖 1. 五個示例，以及每個示例該讀的那一行輸出（取自<a href="https://www.youtube.com/watch?v=r0wtwrbc3PQ">示範影片</a>畫面）</p>

畫面只經裁切、縮放與標框，圖內文字為英文。第 1 格是 Python 生成與檢查；第 2–6 格摘自 2026-12-01 在 Windows 上以 Mplus 9 執行的一次批次輸出，資料由 `scripts/generate_synthetic.py` 產生。資料為合成，每個數值都只來自那一次執行；輸出不在本倉庫中。影片使用提交 `ca2958e`，`examples/`、`notes/` 與 `scripts/` 在 `main` 上沒有改動；批次輸入與 `examples/*/model.inp` 只差 `DATA: FILE` 的檔名。

1. **產生資料。** `scripts/generate_synthetic.py` 以種子 20261110 加上各主題的位移，為每個示例產生 1,200 筆資料。`scripts/validate_examples.py` 產生兩次並比對一致，輸出 `PASS`。
2. **中介分析。** 輸入檔定義 `indirect = a*b`。讀 New/Additional Parameters 下的 `INDIRECT` 一列；這次估計為 0.257。
3. **調節分析。** 輸入檔定義乘積項 `xw = x*w`。讀 `Y ON` 下的 `XW` 一列；這次估計為 0.407。
4. **潛在轉換分析。** 轉換表的列是第一期類別，欄是第二期類別。第 1 列第 2 欄是從類別 1 轉到類別 2 的機率；這次估計為 0.262。
5. **Mover–Stayer LTA。** 輸入檔把穩定群（`ms#2`）的轉換固定，使其留在原類別。第一期在類別 1 的變動群（`MS = 1`）轉到類別 2 的估計機率為 0.432。
6. **多群組 LTA。** `KNOWNCLASS` 設定兩個觀察到的群組。同一轉換在第 0 組為 0.232，在第 1 組為 0.455；組間差異仍需正式檢定。

<a id="architecture"></a>

## 架構

<p align="center"><a href="assets/architecture.svg"><img src="assets/architecture.png" width="100%" alt="圖 2：倉庫內，1 generate_synthetic.py 寫出 3 synthetic.dat；2 validate_examples.py 呼叫生成程式並檢查 4 五份 model.inp；另有 5 筆記與 6 VALIDATION.md、PROVENANCE.md。倉庫外，7 你自己授權的 Mplus 讀取 model.inp 與 synthetic.dat，寫出 8 model.out；筆記連結到 9 Mplus 使用指南"></a></p>
<p align="center">圖 2. 倉庫內外各自執行的部分（main 3cb32e3，圖內文字為英文）</p>

實線表示執行程式或寫入檔案，虛線表示讀取；編號與方框對應。

- **倉庫內（1–6）。** 生成程式只用亂數，寫出各示例的 `synthetic.dat` 與 `examples/synthetic-manifest.json`（1、3），兩者都被 Git 忽略。離線檢查在暫存資料夾呼叫生成程式兩次，檢查列數、欄數、有限數值與 0/1 編碼，確認每份 `model.inp` 讀取 `synthetic.dat`，並檢查本地 Markdown 連結（2、4）；它回報 `"mplus_estimation": "NOT_RUN"`。筆記說明每個問題該讀哪一行輸出（5）；`VALIDATION.md` 與 `PROVENANCE.md` 記錄已檢查與未檢查的項目，以及材料來源（6）。
- **倉庫外（7–9）。** 在示例資料夾以你自己授權的 Mplus 執行 `mplus model.inp`；LTA 示例需要混合模型功能（7）。Mplus 在輸入檔旁寫出 `model.out`，Git 會忽略 `*.out`、`*.gh5` 與 `*.log`（8）。筆記連結到 Mplus 使用指南的相應章節（9）。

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

`scripts/validate_examples.py` 會輸出一段 JSON 摘要。2026-12-09 加入圖片後的結果如下：

```json
{
  "status": "PASS",
  "synthetic_examples": 5,
  "rows_each": 1200,
  "deterministic": true,
  "local_links_checked": 35,
  "mplus_estimation": "NOT_RUN"
}
```

`NOT_RUN` 表示這個腳本不會啟動 Mplus。本倉庫沒有 CI workflow，修改示例或連結後請自行執行這項檢查。

## 原始研究內容

原五個倉庫已私有保存：`Mediation` 主要是模型輸出，`Moderation` 原本只有簡短 README，其餘 LTA 倉庫混有語法、資料、輸出和稿件。此處依主題重新整理，提供新編合成示例，不公開搬運原始研究內容。來源與授權範圍見 [PROVENANCE.md](PROVENANCE.md)。

## 參考資料

指令與模型規格以 [Mplus 官方使用指南](https://www.statmodel.com/ugexcerpts.shtml)為準。各篇筆記連結到相應的官方章節。本專案與 Mplus 作者及產品無隸屬關係。

## 更新紀錄

| 日期 | 改動 | 合併 PR |
| --- | --- | --- |
| 2026-12-09 | 新增功能、架構與相關專案章節。 | [#3](https://github.com/lzhs1995/mplus-methods-notes/pull/3) |
| 2026-12-06 | 新增首頁並記錄 2026-12-01 示範批次。 | [#2](https://github.com/lzhs1995/mplus-methods-notes/pull/2) |
| 2026-12-05 | 在兩份 README 新增 Mplus 操作導覽。 | [#1](https://github.com/lzhs1995/mplus-methods-notes/pull/1) |

目前尚無標記版本。完整紀錄見 [CHANGELOG.md](CHANGELOG.md) 與[已合併的 PR](https://github.com/lzhs1995/mplus-methods-notes/pulls?q=is%3Apr+is%3Amerged)。

<a id="related-projects"></a>

## 相關專案

本倉庫不是 GitHub fork，不含第三方程式碼，也沒有其他 GitHub 專案提供這裡使用的程式碼、資料或設計。示例依賴不在 GitHub 上的 Mplus 及其文件。

<p align="center"><a href="assets/related-projects.svg"><img src="assets/related-projects.png" width="100%" alt="圖 3：mplus-methods-notes 需要 Mplus 才能估計示例，以 Mplus 使用指南作為指令的依據，並重新整理同作者五個私有原始倉庫的主題而不複製檔案；同作者另外三個研究工具與本倉庫沒有共用程式碼"></a></p>
<p align="center">圖 3. Mplus、其文件與同作者的其他專案（核查於 2026-12-09，圖內文字為英文）</p>

| 專案 | 關係 | 相同之處 | 不同之處 |
| --- | --- | --- | --- |
| Mplus（Muthén & Muthén） | 必需的程式，另行授權；不隨附，也無隸屬關係 | 五份 `model.inp` 都是 Mplus 輸入檔；圖 1 的估計值來自 Mplus 9 | 本倉庫不附 Mplus 程式，也不附輸出檔；Python 檢查不會啟動 Mplus |
| [Mplus 使用指南](https://www.statmodel.com/ugexcerpts.shtml) | 指令語意的依據 | 筆記連結到第 3 章與第 8 章，包括範例 8.13–8.15 | 不重新散布其範例檔；這裡的示例使用虛構變數與參數 |
| 五個原始倉庫（私有） | 同作者較早的材料，2026-11-10 轉為私有 | 同樣的五個主題 | 111 個原檔都沒有複製；筆記、輸入檔與生成程式均為新編。見 [PROVENANCE.md](PROVENANCE.md) |

臺北時間 2026-12-09 02:13 以 GitHub API 核查：本倉庫 `fork: false`，沒有授權檔案。

同作者的專案：

- [clauder-rstudio-workbench](https://github.com/lzhs1995/clauder-rstudio-workbench)：RStudio 智慧代理工作臺，含 ClaudeR 連線、compareGroups 表格與成對 CMAverse 中介分析。
- [stata-workbench-shared-session](https://github.com/lzhs1995/stata-workbench-shared-session)：人與代理共用的 Stata 執行環境。
- [thesis-refiner](https://github.com/lzhs1995/thesis-refiner)：以證據追溯精煉論文，用 NotebookLM 審閱凍結 PDF 並在本地核驗。

## 引用

如果 Mplus Methods Notes 對已發表的研究有幫助，請引用：

```text
Lu, R. Mplus Methods Notes [Computer software]. https://github.com/lzhs1995/mplus-methods-notes
```

```bibtex
@software{Lu_Mplus_Methods_Notes,
author = {Lu, Ruipeng},
title = {{Mplus Methods Notes}},
url = {https://github.com/lzhs1995/mplus-methods-notes}
}
```

GitHub 儲存庫側欄的「Cite this repository」按鈕會根據 [CITATION.cff](CITATION.cff) 給出相同的 APA 與 BibTeX 條目。

## Star 歷史

[![Star History Chart](https://api.star-history.com/svg?repos=lzhs1995/mplus-methods-notes&type=Date)](https://star-history.com/#lzhs1995/mplus-methods-notes&Date)

尚未附授權檔案，見 [PROVENANCE.md](PROVENANCE.md)。
