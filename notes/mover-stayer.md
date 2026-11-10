# Mover–stayer LTA · 穩定與變動群體

A higher-level latent variable separates movers from stayers. The example uses three waves with two hidden states at each wave. Under probability parameterization, the stayer transitions are fixed to an identity matrix; mover transitions are estimated. The two groups may have different initial state distributions.

高層潛在變數區分 movers 與 stayers。本例有三期、每期兩個狀態，使用機率參數化，把 stayer 轉換固定為單位矩陣，mover 轉換則由模型估計；兩群的初始狀態分布可以不同。

A person can be a mover and still happen not to change state during observation. The model is therefore not equivalent to grouping people by observed change. Exact zero/one probability constraints and large finite logit values are different parameterizations; the example uses exact probability constraints.

mover 在觀察期間也可能剛好不變，因此不能用觀察到的改變直接分群。機率固定為零或一，與用很大的有限 logit 近似，是不同設定；本例採機率限制。

Reference: [Mplus User's Guide, Chapter 8, example 8.15](https://www.statmodel.com/usersguide/chapter8.shtml). The published example is linked, not copied.
