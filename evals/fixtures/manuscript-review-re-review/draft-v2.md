> 合成測試材料（Boya eval 用），內容虛構，不是真實研究。

# SparseFormer v2（節選）

## Abstract
SparseFormer improves LongBench score by 0.6 points over Longformer and runs 3x faster at 32k tokens.

## 3 Experiments
Baselines: dense attention, Longformer, BigBird (official configs). Results averaged over 3 seeds (std 0.2–0.4): SparseFormer 41.4, Longformer 40.8, BigBird 40.5, dense 40.8.
New: on RULER, SparseFormer 61.0 vs Longformer 63.2.

## 2 Method
（未修改）
