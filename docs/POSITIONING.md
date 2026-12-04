# Boya 不做什麼，以及為什麼

> 借鑑 academic-research-skills 的定位文件做法（AR11，只借方法）。本頁把散在 `AGENTS.md`、`VERIFICATION.md` 與 `docs/borrowing/` 的拒絕項集中列出，每條寫理由與決定紀錄。要改任何一條，先改這裡並寫進決定紀錄，再改對應檔案。

## 一、研究判斷不交給自動流程

| 不做 | 理由 | 可以做的替代 | 決定紀錄 |
|---|---|---|---|
| 一句話就從想法一路跑到論文或報告 | 研究問題、來源、理論、方法、解釋、論證、投稿地與作者責任必須由研究者決定；串成整條流程會跳過這些決定 | 使用者叫到的單一步驟自己做到完再交出；`boya` 逐關接力，每到「只有你能決定」就硬停 | `AGENTS.md`；`docs/borrowing/2026-12-04-CCFA-Skills.md`、`EvoScientist.md` 不借項 |
| 排程、主動執行、推送到聊天平台 | 無人值守的流程沒有人看關卡 | `paper-watch` 在叫到時掃一次並記住上次位置 | `docs/borrowing/2026-12-04-EvoScientist.md`、`nature-skills.md` NS19 |
| 未經批准自動跑實驗、自動挑結果 | 實驗範圍、花費與結果解釋屬研究判斷 | 研究者簽好合約後，用 `research-code` 的 `budget_loop.py` 在合約內探索，結果標探索性 | `VERIFICATION.md`「刻意不採用」；CCFA 需維護者決定項（2026-12-04 決定借） |
| 多 agent 長跑編排 | 長鏈條難以稽核，責任分散 | 單一步驟內短暫另開乾淨上下文分工，結果交回主責整合 | `AGENTS.md`；`docs/borrowing/2026-12-04-EvoScientist.md` EV9 |

## 二、學術誠信

| 不做 | 理由 | 可以做的替代 | 決定紀錄 |
|---|---|---|---|
| 編造文獻、數字、結果、期刊或會議規定、等級 | 會直接造成學術不端 | 查不到標「待補」「待查」；查無不等於不存在 | `skills/boya/references/preflight.md` |
| 以降低 AI 偵測分數為目標改寫 | 目標應是清楚、準確、像作者本人；規避偵測可能違反機構規定 | `academic-revision` 論文人性化模式；`ai-use-disclosure` 如實揭露 | `skills/academic-revision`、`skills/ai-use-disclosure` |
| 一鍵寫整篇、沒有材料就整節生成 | 作者責任與作者聲音；沒有材料的生成無法核對 | 依作者確認的論證鏈與材料一次起草一節，每句對到材料、標待核，作者逐句確認並如實揭露（2026-12-04 維護者決定）；`academic-revision` 只改既有文字 | `skills/paper-outline` 第 6 步、`skills/academic-revision` |
| 改評估、資料切分或測試集讓結果變好 | 結果失去意義 | 需要改時停下交研究者並記為偏離 | `skills/research-code`、`skills/experiment-analysis` |
| 判斷可專利性、新穎性或給法律意見 | 需要專利代理人與法律專業 | `patent-draft` 只產初稿與待確認清單 | `skills/patent-draft` |

## 三、資料與版權

| 不做 | 理由 | 可以做的替代 | 決定紀錄 |
|---|---|---|---|
| 在公開倉庫放 JCR、中科院分區等受版權保護的資料 | 版權與轉發限制 | 使用者用 `venue_tiers.py fetch` 下載到自己電腦，結果標次級來源待複查 | `docs/borrowing/2026-12-04-paper-quality-filter.md` PQ6 |
| 打包會議 LaTeX 模板 | 各模板授權不同；打包的模板會過期 | 記官方下載連結；投稿規定檔檢查使用者手上的模板 | `docs/borrowing/2026-12-04-CCFA-Skills.md` 需維護者決定 |
| 收非開放授權的範文全文 | 版權 | 只收書目、連結與寫法卡，全文放使用者本機 | `docs/borrowing/2026-12-04-CCFA-Skills.md` B34 |
| 用非法管道取得全文 | 違法 | 開放取用、出版社 API、使用者本人授權的機構登入 | `skills/literature-search` |

## 四、架構

| 不做 | 理由 | 可以做的替代 | 決定紀錄 |
|---|---|---|---|
| 多份共用片段拼裝、`manifest.yaml` 分片載入 | 文理研究者都要能直接讀懂每個 skill | 一頁共同前置；少量材料放 `knowledge/`、`templates/` | `VERIFICATION.md`「刻意不採用」；CCFA B36 |
