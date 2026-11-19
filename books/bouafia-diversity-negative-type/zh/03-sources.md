# 精确证据、来源与下一步

## Lean 证明的究竟是哪一句？

原论文定理 1 包含具体五点数据、正定性、两次求解与精确改善量。公开 Lean 定理的陈述则是对一个普遍正确性命题的否定。不能因为证明用了同一个例子，就把整篇论文的每个结论都说成同一条 Lean 定理。

::: {.theorem #universal-refutation title="负型空间上的普遍正确性命题不成立" lean="D5/S3/Geometry/BouafiaNegativeTypeDiversityDeletionRefutation.result" mathesis="collected:bouafia-diversity-negative-type:2:s1"}
下述命题不成立：对每个正整数 $n$、$\{0,\ldots,n-1\}$ 上的每个度量，只要平方根度量可等距嵌入某个有限维实欧氏空间，则对指数相似度 $Z_{ij}=e^{-d(i,j)}$，删除算法存在一个首次非负停止时刻；并且对每个这样的首次停止时刻，归一化总权重严格为正，返回值属于概率单纯形且其能量不大于任意其他概率的能量。

这里“首次停止”还要求此前每个活跃集合非空、每个活跃主矩阵行列式非零、此前各解尚未全非负。删除每次取严格正坐标，停止则允许零坐标。
:::

这精确对应公开声明 `result : ¬ claim`。它与定理 1 关联同一个源文节点，但只提取普遍正确性反驳；完整五点证书另列在前章。Lean 证明构造同样的五点、平方根等距嵌入、两次真实逆矩阵求解、正总质量及显式更优概率。故反驳不是靠奇异矩阵、除以零或不停止取巧。形式化中从零计数，首次停止为 $k=1$。

`DiversityMaximizing` 要求返回值确为非负且总和为 1 的概率，并与全部可行概率比较；不是仅与剩余支撑内的概率比较。空空间由 $n>0$ 排除。相似度使用度量本身的指数，平方根只出现在负型定义中。完整主子矩阵正定性、最优者公式与后续欧氏结论没有被这条公开定理逐项陈述。

## 逐项覆盖与共享任务

下列结果已有论文中的书面证明或证书。共享任务邀请参与者形式化其完整陈述；普遍正确性反驳则已有上文介绍的独立 Lean 证明。

| 原论文结果 | 本书采用的证据 | 共享任务 |
|---|---|---|
| 定理 1：完整五点证书 | 源文论证；普遍反驳另有精确 Lean 声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/31) |
| 命题 2：最优性准则 | 源文论证；未匹配完整公开声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/32) |
| 推论 3：唯一最优者 | 源文论证；未匹配完整公开声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/33) |
| 定理 4：欧氏反例 | 源文论证；未匹配完整公开声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/34) |
| 命题 5：小尺度传递 | 源文论证；未匹配完整公开声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/35) |
| 推论 6：Huntsman 小尺度构型 | 源文论证；未匹配完整公开声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/36) |
| 推论 7：尺度区间与极限 | 源文论证；未匹配完整公开声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/37) |
| 推论 8：稳定性与任意点数 | 源文论证；未匹配完整公开声明 | [形式化任务](https://github.com/the-omega-institute/trureturing-requests/issues/38) |

## 应该保留的文献边界

问题出自 [Bouafia, *Magnitude and diversity of trees*](https://arxiv.org/abs/2605.03681v1)，第 4.1 节第 18 页。其定理 4 的加权树假设没有被移除，本例也没有推翻该定理。更早的指数权重反复限制算法见 [Huntsman, *Diversity enhancement via magnitude*](https://arxiv.org/abs/2201.10037v1)，附录 A；该处的最优性结论针对幸存子集。

八点坐标与距离目标反例属于 [Huntsman, *Peeling metric spaces of strict negative type*](https://arxiv.org/abs/2509.19565v3)，附录 G.3 定理 4。本文贡献是指数相似度扩展、明确正尺度证书及其传递条件，不能把 Huntsman 的构型重新署为本文原创。小尺度归一化权重的极限公式来自 [Roff–Willerton, *The microscopic weighting on a metric space*](https://arxiv.org/abs/2607.05349v1)，定理 4.11；亦见 [Huntsman–Thomas–Ukawu, *Scalably computing metric magnitude*](https://arxiv.org/abs/2607.23354v1)，附录 C.1 式 (4)。

一般子集最大化理论见 [Leinster–Meckes, *Maximizing diversity in biology and beyond*](https://arxiv.org/abs/1512.06314v1)，定理 7.1、命题 10.3。它不许可永久排除最初负权重的点。一般正定二次型已有相关失败例子，见 [Kosachev](https://arxiv.org/abs/2610.33908v1)，附录 A；其对角元不相等，不是这里的度量指数相似度矩阵。

## 怎样推进形式化？

[精确固定的 Lean 源码](https://github.com/the-omega-institute/trureturing/blob/8a24ea4e79de962725aab9d9b49cc605fcc211d8/D5/S3/Geometry/BouafiaNegativeTypeDiversityDeletionRefutation.lean)可直接核对定义与证明。[本书的逐项比较](https://github.com/mathesis-papers/bouafia-diversity-negative-type/blob/main/.mathesis/REVIEW.md)说明每个数学范围。共享请求是唯一协调入口；先说明准备处理的范围，再在自己的 fork 上建立聚焦分支，按[上游贡献规则](https://github.com/the-omega-institute/trureturing/blob/dev/docs/CONTRIBUTING.md)直接向 `dev` 提交 PR。

剩余数学边界同样重要：本论文没有证明五点最小，没有证明一个通用的允许重新加入点的修复算法，也没有给出全部尺度上的成功或失败分类。它教给我们的可靠检查是：不要只看幸存点上的平衡，还要检查每个被删点能否带来更低能量。
