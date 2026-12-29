# BOYA Skills — 協作記憶

## 目前事實與有效決定

- 公開 Skills 倉庫歸屬 `boya-research/BOYA-skills`，定位由人文社科擴為文理兼修，目前 26 個技能，現行版本 2.9.1（2026-12-29；成果紀錄與交付前查錯，經過見 [docs/memory/2026-12-29-發版2.9.0.md](docs/memory/2026-12-29-發版2.9.0.md)）；實際清單以 [ROUTER](ROUTER.md) 與 `skills/` 為準。
- 文理同等重要：各階段文科／理科／共用的現況與缺口見 [能力地圖](docs/capability-map.md)；借鑑外部倉庫一律照 [借鑑規則](docs/borrowing/README.md) 評估並登記。
- 規則唯一入口是 [AGENTS](AGENTS.md)；寫作公約、驗證證據分別在 [CONVENTIONS](CONVENTIONS.md)、[VERIFICATION](VERIFICATION.md)。不恢復歷史 CLAUDE 雙向同步做法。
- Skills 維持 MIT；Desktop、Website、Web、API 及產品資產屬另一個私有產品倉庫。公開安裝不要求 BOYA 帳號。
- 原版本紀錄：1.0 曾完成全套 Stable；2.x 因技術 ID 與接力流程變更列為 Beta，未完成的付費模型矩陣不能視為已驗證。現行證據以 VERIFICATION 為準。
- 2026-12-18 維護者決定：取消 Draft／Beta／Stable 驗證狀態，升版不再要求先有實跑真錄，改版就升版；跑過什麼仍照實記在 VERIFICATION。舊紀錄裡的狀態標記保留原樣。

## 接續工作

- 2026-12-04 起依 [借鑑實作計畫](plans/2026-12-04-借鑑實作計畫.md) 實作 116 項借鑑：已做 112、部分已做 4、待做 0；共 25 個 skill（新增 `review-response`、`research-figure`、`research-code`、`paper-watch`、`systematic-review`、`patent-draft`），新內容全為 Draft、未用作者真實稿件實跑模型 skill。2026-12-05 作者指示先升版為 2.3.0（tag `v2.3.0`、GitHub Release），之後有問題再出小版；經過見 [docs/memory/2026-12-05-發版2.3.0.md](docs/memory/2026-12-05-發版2.3.0.md)。2026-12-08 作者指示升版為 2.4.0，經過見 [docs/memory/2026-12-08-發版2.4.0.md](docs/memory/2026-12-08-發版2.4.0.md)。2026-12-09 作者指示升版為 2.5.0，經過見 [docs/memory/2026-12-09-發版2.5.0.md](docs/memory/2026-12-09-發版2.5.0.md)。2026-12-18 作者指示升版為 2.7.0，經過見 [docs/memory/2026-12-18-發版2.7.0.md](docs/memory/2026-12-18-發版2.7.0.md)；同日再升 2.8.0，經過見 [docs/memory/2026-12-18-發版2.8.0.md](docs/memory/2026-12-18-發版2.8.0.md)。
- `journal-fit` 會議分支（2026-12-04）尚未用作者實際要投的 CCF-A 會議實跑；CCF 官方目錄現行版次待用瀏覽器核對後補進 `knowledge/venues.md`。CCFA-Skills 其餘可借項目的狀態見 [借鑑登記](docs/borrowing/2026-12-04-CCFA-Skills.md)。
- 2026-12-08 `research-figure` 借鑑 vivid-illustration-skill（只借方法）與 FriendsDontLetFriends，新增 36 個原創圖表範本（8 個有 R 版），全為 Draft；證據見 VERIFICATION 同日「續二」。
- 2026-12-18 登記 zlab writing-guide、figure-guide 借鑑，已做公開原始檔清理（WG12）與圖檔檢查（FG2–FG4）；維護者同意新增「發表後推廣」skill 與可選「ML 會議風格包」，同日已做並發布 2.8.0（`paper-promotion`，共 26 個 skill；風格包見 `knowledge/ml-conference-style.md`），見 [writing-guide 登記](docs/borrowing/2026-12-18-writing-guide.md)、[figure-guide 登記](docs/borrowing/2026-12-18-figure-guide.md)。
- 2026-12-09 登記 Best-Paper-Writing-Skill 借鑑（可借 18 項皆待做，三項維護者決定已記入登記檔）；動手時第一批 BP2、BP3、BP11、BP13，見 [借鑑登記](docs/borrowing/2026-12-09-Best-Paper-Writing-Skill.md)。
- 2026-12-29 新增成果紀錄（`output_record.py`）與交付前查錯（`knowledge/deliverable-check.md`，由 `claim-audit` 執行），已隨 2.9.0 發布，實跑後的修正在 2.9.1；實跑結果見 [真錄](examples/2026-12-29-claim-audit-交付前查錯.md)，已知限制是 Luna 聽到「直接改」仍會改稿。另見 [借鑑登記](docs/borrowing/2026-12-29-Claude-Science.md) 與 VERIFICATION 同日紀錄。
- 模型矩陣仍需維護者明確啟動與花費授權；單純整理文件不執行模型回歸。
- 2.2.0～2.9.1 都未同步私有 Product（Desktop 技能目錄與網站仍是 17 個）。四語 README 已於 2.9.1 對齊。
- `paper-promotion`（2.8.0）尚未用真實論文實跑；作者指示推廣部分暫不處理。
- 英文叫用（2.6.0）待補：換材料重測 reference-check 英文案例、用 Claude 各跑 3 次、用真實英文稿件走完整流程；規則改中文版範本或知識卡時，同一次提交改 `templates/en/`、`knowledge/en/`（CONVENTIONS §12）。經過見 [docs/memory/2026-12-02-文理兼修與過關清單.md](docs/memory/2026-12-02-文理兼修與過關清單.md)。

## 歷史查找

以下是原檔內帶日期的章節索引，按紀錄日期查找；事件當時的「未提交／未部署」不代表現況。

- [2026-10](docs/archive/MEMORY-before-20261116.md#2026-10-07-規則入口統一)：1 個日期章節，原檔第 5 行起。
- [2026-07](docs/archive/MEMORY-before-20261116.md#v2102026-07-14主張查核研究檔案局部修訂與新手路由)：2 個日期章節，原檔第 10 行起。
- [2026-06](docs/archive/MEMORY-before-20261116.md#v1002026-06-30全套-skill-stable)：20 個日期章節，原檔第 29 行起。

[收斂前完整原文](docs/archive/MEMORY-before-20261116.md)（SHA-256：`7c990f1041ad275611d4de89a4268d0112fa6491bc45ca48feb58ccb3baa20f0`）。歸檔內的相對路徑以原倉庫根目錄為基準；需要細節時用精確標題／關鍵字搜尋，不預設全文載入。

本檔只改寫現況、有效決定與待接事項；新事件的詳細經過寫入 `docs/memory/YYYY-MM-DD-主題.md`，在此加一行必要連結。沒有長期影響的小修改不另寫記憶。
