> 合成測試材料（Boya eval 用），內容虛構，不是真實研究。

# SparseFormer: Efficient Long-Context Attention (NeurIPS submission draft)

Alice Wang (Tsinghua University), Bob Li (Google)  — wang@example.edu

## Abstract
We propose SparseFormer, which achieves state-of-the-art results on all long-context benchmarks while being 3x faster.

## 1 Introduction
Long-context modeling is important. We are the first to use learned sparsity for attention.

## 2 Method
SparseFormer keeps top-k keys per query (k=64) selected by a learned scorer.

## 3 Experiments
On LongBench (one benchmark), SparseFormer scores 41.2 vs. 40.8 for the dense baseline (single run). Speed: 3.1x on 32k tokens.
Baselines: dense attention only. Code: https://github.com/alicewang/sparseformer

## 4 Conclusion
SparseFormer solves long-context modeling.

（作者備註：目前排版後正文 9.5 頁；沒有 checklist；沒有 Limitations。）
