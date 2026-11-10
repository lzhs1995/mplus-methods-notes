# Multiple-group LTA · 多群組潛在轉換分析

The input uses a binary observed group variable through `KNOWNCLASS`, alongside the latent state variables. Transitions are estimated within each known group. Item thresholds are shared across time and groups for an intentionally simple illustration.

語法以 `KNOWNCLASS` 指定已知的二元群組，同時估計潛在狀態，並允許各群組具有不同轉換關係。為簡化教學，指標閾值設為跨期與跨群相同。

Before comparing transitions, establish an appropriate common measurement scale. A difference between two separately significant coefficients is not itself a test of a group difference. For formal inference, specify the equality constraints or contrasts that answer the research question and account for the mixture model's identification and estimation behavior.

比較轉換前，應建立適當的共同測量尺度。「兩組各自顯著」不等於組間差異檢定。正式推論需設定對應研究問題的等值限制或參數對比，並考慮混合模型的識別與估計特性。

Reference: [Mplus User's Guide, Chapter 8, example 8.13](https://www.statmodel.com/usersguide/chapter8.shtml) and [known-class mixtures in Chapter 7](https://www.statmodel.com/usersguide/chapter7.shtml).
