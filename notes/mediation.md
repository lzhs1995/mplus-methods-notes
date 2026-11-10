# Mediation · 中介分析

The synthetic example uses `x → m → y` with a direct `x → y` path. The product `a*b` is the indirect effect for this linear, additive illustration. It should not be carried over unchanged to nonlinear models, exposure–mediator interactions, or causal claims without their additional assumptions. The generator uses independent disturbances solely to make a transparent teaching setup.

合成示例包含 `x → m → y` 與直接路徑 `x → y`。`a*b` 在此線性、加性規格中表示間接效果；非線性模型、暴露與中介交互作用或因果解釋均需另外處理。生成器使用獨立擾動，只為建立容易理解的教學情境。

Run [model.inp](../examples/mediation/model.inp) after generating its data. Read the estimates and uncertainty for `indirect` and `total`; do not interpret a significant indirect effect as proof of the causal assumptions.

Reference: [Mplus User's Guide, Chapter 3](https://www.statmodel.com/usersguide/chapter3.shtml) and [MODEL INDIRECT documentation](https://www.statmodel.com/HTML_UG/chapter17V8.htm).
