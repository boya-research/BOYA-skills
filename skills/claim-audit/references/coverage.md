# 長稿逐段查證

在工作目錄執行下列命令，`scripts/` 依技能安裝位置調整。使用 UTF-8 Markdown。清單含逐行原文，留在與原稿相同的授權環境。

```bash
python3 scripts/paragraph_coverage.py index manuscript.md scope.json
python3 scripts/claim_audit.py init manuscript.md --output claims.json --document-id draft1
python3 scripts/paragraph_coverage.py check manuscript.md scope.json --audit claims.json
```

每個非空內容行佔一項，包含標題、表格列、範例與替代文字，略過分隔符。手動換行的段落可保留多個相鄰編號。圖片內文及附件還要另查。段號可在初次建檔時改成既有識別碼，需保持唯一。

1. 先核對每段的 `line`、`text`。將每個可以分開核對的事實列入 `expected`，例如 `["P0012.a", "P0012.b"]`。對照原段落，把遺漏的前提補上。純標題等無外部主張項目在 `reason` 說明依據。完成盤點才填 `reviewed` 為 true。這個欄位只記盤點。
2. 在 `claims.json` 用 `claim_audit.py` 逐筆加入同一子編號、主張、位置及證據，規則同主流程。`links` 填應一起查的段號，`translation` 可填另一版文字或其摘要值。`decision` 僅記使用者明確決定，預設空白。
3. `check` 重讀原稿，發現版本或索引缺失時停止。`covered` 表示表內預列主張都有支持且項目都已盤點。人工漏拆、外部資料可信度及作者授權仍需另查。`review` 表示有待核項，`block` 表示有不支持或扭曲的主張。`author_pending` 列作者未決項。

```bash
python3 scripts/paragraph_coverage.py index revised.md next.json --previous scope.json
python3 scripts/paragraph_coverage.py diff scope.json next.json
```

新版本只自動配對兩邊均唯一且文字不變的項目。人工核對移動、拆分、合併與重複項。`candidates` 只供查找，依舊清單恢復確定的編號、相依關係和翻譯欄，刪除或合併的舊號列在 `retired`，不另派。新版重建主張檔，重新確認範圍與判定。`diff` 比對兩份清單，依登記的雙向關係列出 `recheck`，請回看所有相關處及原始來源。`diff` 本身不修改檔案。結束碼 0 表示無待查差異或表內已涵蓋，1 表示有項目要處理，2 表示資料或命令錯誤。
