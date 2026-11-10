# Moderation · 調節分析

The example includes `x`, `w`, and their observed product `x*w`. The coefficient of the product is the change in the slope of `x` for a one-unit increase in `w`. The input reports slopes at `w=-1`, `0`, and `1` in the generated metric. These values are illustrative, not automatically the mean and plus/minus one sample standard deviation.

示例放入 `x`、`w` 及觀察到的乘積 `x*w`。乘積項係數表示 `w` 增加一單位時，`x` 斜率的變化。語法列出生成尺度上 `w=-1、0、1` 的斜率；這些值並非自動等於樣本平均與正負一個標準差。

The variables are simulated around zero; real data may need a substantively chosen centering scheme. This is an observed-variable interaction, not a latent interaction using `XWITH`.

本例為觀察變數交互作用，不是 `XWITH` 潛在交互作用。實際資料的中心化基準應依研究問題選擇。

Reference: [Mplus User's Guide, Chapter 3](https://www.statmodel.com/usersguide/chapter3.shtml) and [DEFINE / MODEL command reference](https://www.statmodel.com/HTML_UG/chapter17V8.htm).
