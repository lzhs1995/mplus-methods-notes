# Latent transition analysis · 潛在轉換分析

The example has two hidden classes at each of two waves and four binary indicators per wave. Matching threshold labels constrain the same item/class measurement parameters across time. The regression `c2 ON c1` estimates transitions. Equal labels encode an assumption; they do not test it or establish that the classes have the same meaning.

示例每期設兩個潛在類別，每期四個二元指標。跨期使用相同閾值標籤以設定測量不變性，`c2 ON c1` 表示轉換關係。相同標籤只是施加假設，並不表示假設已被檢驗或類別意義必然相同。

Check measurement invariance, class separation, label alignment, and replication of the best likelihood before interpreting transitions. Do not treat modal class assignments as error-free observed outcomes. The true simulated states are deliberately not included as analysis variables.

解讀前應核對測量不變性、類別分離、標籤對齊及最佳概似值重現。最可能類別不能直接視為無分類誤差的觀察結果；本例不把真實生成狀態提供為分析變數。

Reference: [Mplus User's Guide, Chapter 8, examples 8.13–8.14](https://www.statmodel.com/usersguide/chapter8.shtml).
