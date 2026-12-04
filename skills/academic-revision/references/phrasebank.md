# 英文學術措辭庫（依功能，Draft，2026-12-04）

借鑑 nature-skills nature-polishing 的措辭庫與各節動作（Apache-2.0，只借做法；以下句型為原創的通用框架，不取自任何已發表文章）。用法：先確定這句話的**功能**與**證據強度**，再選句型；不堆砌、不為了「像論文」而套用。句型裡的方括號由作者材料填入，沒有材料就不寫。

## 指出缺口

- Existing methods [do X], but they [assume / require / ignore Y], which [limits Z].
- Although [A] has been studied extensively, [specific aspect B] remains [unclear / unmeasured / untested].
- 避免：「no prior work has studied…」（除非有系統性檢索證據）；改寫成「we are not aware of work that…」並附檢索範圍。

## 說明想法與貢獻

- Our key observation is that [observation], which suggests [idea].
- We propose [method], which [mechanism] to address [limitation].
- Our contributions are threefold: (1) …; (2) …; (3) …（每條對到論文中的一個節或實驗）。

## 描述方法

- Given [input], [module] produces [output] by [operation].
- To [goal], we [design choice], because [reason or evidence].

## 報告結果（強度要與證據相稱）

| 證據 | 可用動詞 |
|---|---|
| 多個資料集、多個種子、有統計檢定 | outperforms, consistently improves |
| 單一設定或少量重複 | improves … on [dataset] under [setting] |
| 探索性或質性觀察 | we observe, suggests, is consistent with |
| 沒有因果設計 | is associated with（不寫 causes, leads to） |

- [Method] achieves [metric value] on [dataset], compared with [baseline value] for [baseline]（數字只取自結果檔）。
- The improvement is largest when [condition], suggesting that [interpretation].

## 比較與對照

- Unlike [A], which [property], our approach [property].
- In contrast to [finding of study X] under [condition], we find [finding] under [condition].

## 限制與未來工作

- Our evaluation is limited to [scope]; whether [claim] holds for [other setting] remains to be tested.
- [Method] assumes [assumption], which may not hold when [case].

## 審慎措辭（不過度，也不過弱）

- 一段只用一兩處 hedge；同一句不疊加 may / might / possibly。
- 真正有把握的結果不必 hedge；沒有把握的不能寫成定論。

## 各節常見動作（對照 `paper-outline` 會議論文模式）

引言：背景 → 缺口 → 為什麼難 → 想法 → 貢獻；方法：總覽 → 各模組（怎麼運作、為什麼需要、為什麼有效）；實驗：設定 → 主結果 → 消融 → 分析 → 限制；結論：回答研究問題、不新增主張。
