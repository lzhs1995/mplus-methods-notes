# Mplus 方法筆記

[English](README.md) · **繁體中文**

整理中介、調節、潛在轉換分析（LTA）、Mover–Stayer 模型與多群組 LTA 的教學筆記和合成示例，由 Ruipeng LU（盧瑞鵬）維護。

這是方法學習入口，不是實證重現資料包。所有示例資料都由固定亂數種子產生；不包含調查個體資料、未發表稿件、研究估計輸出或原倉庫歷史。

| 主題 | 說明 | 示例 |
|---|---|---|
| 中介分析 | [間接效果](notes/mediation.md) | [線性中介](examples/mediation/model.inp) |
| 調節分析 | [交互作用](notes/moderation.md) | [觀察變數乘積項](examples/moderation/model.inp) |
| 潛在轉換分析 | [狀態與轉換](notes/lta.md) | [兩期、兩類](examples/lta/model.inp) |
| Mover–Stayer LTA | [穩定與變動群體](notes/mover-stayer.md) | [三期、兩狀態](examples/mover-stayer/model.inp) |
| 多群組 LTA | [群組比較](notes/multiple-group.md) | [已知群組的轉換差異](examples/multiple-group/model.inp) |

[跟著五個採用合成資料的 Mplus 範例](https://www.youtube.com/watch?v=r0wtwrbc3PQ)，從讀取間接效果與交互作用係數，到讀取兩個已知群組的轉換機率。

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

## 原始研究內容

原五個倉庫已私有保存：`Mediation` 主要是模型輸出，`Moderation` 原本只有簡短 README，其餘 LTA 倉庫混有語法、資料、輸出和稿件。此處依主題重新整理，提供新編合成示例，不公開搬運原始研究內容。來源與授權範圍見 [PROVENANCE.md](PROVENANCE.md)。

指令與模型規格以 [Mplus 官方使用指南](https://www.statmodel.com/ugexcerpts.shtml)為準。本專案與 Mplus 作者及產品無隸屬關係。
