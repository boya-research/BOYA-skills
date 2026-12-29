# ROUTER　博雅技能路由表

> **唯一推薦入口**：先喚 `boya`。它會依產出物定位、直接執行下一個 skill、保存檢查點，並在研究者決策關卡硬停。熟練使用者仍可依本表直接呼叫單一 skill。
> agent 接到一般研究任務時預設先走 `boya`；使用者明確指定單一動作時直接路由，不補跑完整流程。
> 研究設計階段按研究類型分路，不按文理標籤：讀材料詮釋、訪談問卷 → `research-design`；實驗或計算比較 → `experiment-design` → `experiment-analysis`；混合型兩條都走。
> 觸發語摘自各 `skills/<name>/SKILL.md` 的 description；以該檔為準。
> English requests: each row lists English trigger phrases after `English:`. Reply in the language the user writes in; the shared language rule is in `skills/boya/references/preflight.md`.

| 觸發情境 / 關鍵詞 | skill | 階段 | 僅你能決定的關卡 |
|---|---|---|---|
| 「幫我想研究題目／把題目縮小／聚焦／這個題目可行嗎／這個想法值得做嗎」；English: "help me find a research topic" / "narrow my topic" / "is this question feasible" | research-question | 磨題 | 研究問題與價值判斷 |
| 「幫我找文獻／這題有哪些研究／該讀哪些 paper／文獻檢索／search strategy 怎麼擬」；English: "find literature for me" / "what research exists on this" / "draft a search strategy" | literature-search | 找文獻 | 檢索範圍與最終收捨（候選須再經查核） |
| 「查核引用／驗證參考文獻／檢查文獻是不是真的／citation 有沒有問題」；English: "check my references" / "verify these citations" / "are these references real" | reference-check | 找文獻 | 文獻是否支持你的論點（須回源） |
| 「幫我做文獻筆記／整理這幾篇文獻／文獻矩陣／共識和分歧」；English: "organize these papers" / "build a literature matrix" / "find agreements and disagreements" | literature-analysis | 讀文獻 | 跨篇詮釋與綜述立場 |
| 「我這篇要用什麼理論框架／幫我定錨理論框架／主框架選哪個／要不要加某理論／框架撐不撐得住」；English: "which theoretical framework should I use" / "how do I choose the main framework" / "check whether my framework holds" | theoretical-framework | 框架 | 主框架選擇（庫外框架承重文獻須你查、不可編） |
| 「我該用什麼研究方法／設計訪談大綱／問卷／質性還是量化」；English: "which research method should I use" / "design my interview guide or questionnaire" / "qualitative or quantitative" | research-design | 設計 | 方法選擇與資料詮釋 |
| 「幫我設計實驗／對照組怎麼設／要不要預註冊／這個實驗比得公平嗎／正式跑之前先檢查設計」；English: "help me design the experiment" / "how do I set up the control" / "should I preregister" / "is this comparison fair" / "check my design before the formal run" | experiment-design | 實驗設計 | 假設、主要指標、門檻、納入規則、預算與是否鎖定 |
| 「實驗跑完了幫我整理結果／改了實驗流程要怎麼記／這個結果能說到什麼程度／假設沒過怎麼寫」；English: "the experiment is done, help me organize the results" / "how do I record a change to the protocol" / "how far can I interpret this result" / "how do I write up a failed hypothesis" | experiment-analysis | 實驗判讀 | 結果怎麼解釋、要不要補實驗、論文主線怎麼改 |
| 「搭論文大綱／章節結構／設計章節邏輯／這段論證怎麼鋪／會議論文引言怎麼寫／依我的材料起草這一節」；English: "build my paper outline" / "design the chapter logic" / "check my paragraph structure" / "draft this section from my material" | paper-outline | 大綱與單節起草 | 論證主線與貢獻定位；起草稿逐句確認 |
| 「潤稿但別變成 AI 味／像 AI 寫的嗎／用我的文風改／收緊／換語氣／壓到頁數內／論文人性化／結果先留空／AI 把我改得太保守／這句是不是說過頭／改稿有沒有改變原意」；English: "polish my draft" / "revise this in my voice" / "edit only these paragraphs" / "cut it to the page limit" / "is this overclaiming or over-hedged" | academic-revision | 初稿 | 整篇代寫紅線（不可越） |
| 「審我的論文／交出去前挑毛病／模擬審稿人意見／這篇有什麼問題／會不會被直接退稿」；English: "review my paper" / "find problems before I hand it in" / "simulate reviewer comments" / "will this be desk rejected" | manuscript-review | 自審 | 哪些意見採納 |
| 「檢查這句引用有沒有支持／核對數字或因果宣稱／claim-to-source audit／投稿前查主張／逐段查證／檢查全文漏查項目／交付前幫我查錯／全文數字前後一致嗎／參考文獻有沒有重複」；English: "does this source support this sentence" / "verify this number or causal claim" / "are the numbers consistent throughout" / "audit the claims before submission" / "audit every paragraph" / "check for missed claims" / "check this for errors before I deliver it" | claim-audit | 主張查核 | 收窄、刪除或補哪個來源 |
| 「準備口試／答辯／模擬口試委員／論文壓成簡報／英文答詢」；English: "prepare for my defense" / "simulate committee questions" / "turn my thesis into slides" | thesis-defense-prep | 口試 | 你的真實答辯立場 |
| 「AI 使用聲明／AI 揭露怎麼寫／這樣用 AI 算不算違規／有沒有用 AI」；English: "write my AI use statement" / "does this use of AI break the rules" / "the journal requires AI disclosure" | ai-use-disclosure | 揭露 | 如實盤點使用程度 |
| 「排成 APA／轉成 Chicago/MLA／統一引用格式／隨文引註跟文獻清單對不對得上」；English: "format in APA" / "convert to Chicago, MLA, or IEEE" / "check citations against the reference list" | citation-format | 格式 | （格式後仍須先查核真偽） |
| 「寫摘要／生成中英文摘要／abstract 怎麼寫／做關鍵詞」；English: "write my abstract" / "generate the abstract and keywords" | bilingual-abstract | 摘要 | 摘要是否忠實於定稿 |
| 「幫我畫結果圖／畫方法架構圖／這張圖怎麼改／論文圖要放幾張」；English: "draw my results figure" / "draw the method architecture diagram" / "how should I fix this figure" / "how many figures should the paper have" | research-figure | 圖表 | 圖要表達什麼、生成圖是否正確、要不要拿掉任何資料點 |
| 「幫我回審稿意見／寫 rebuttal／寫修改後重投的回覆信／檢查回覆有沒有漏」；English: "help me respond to the reviewers" / "write the rebuttal" / "write the response letter for resubmission" / "check my responses for anything missed" | review-response | 審稿回覆 | 回不回應、讓不讓步、補不補實驗、要不要改投 |
| 「論文被接收了幫我宣傳／寫一串推文介紹我的論文／寫部落格或公眾號文章／做專案頁或講解影片講稿／程式釋出的 README 怎麼寫」；English: "promote my accepted paper" / "write a thread about my paper" / "draft a blog post or project page" / "write a talk script for my paper video" / "write the README for the code release" | paper-promotion | 發表後推廣 | 現在能不能發、要強調什麼、發在哪裡（發布由你自己做） |
| 「幫我追最新論文／這週有什麼新論文／有沒有人做了跟我一樣的／整理待讀清單」；English: "track the latest papers for me" / "what's new this week" / "has someone done the same thing" / "build my to-read list" | paper-watch | 追新論文 | 研究輪廓、是否撞題與要不要調整定位 |
| 「幫我實作這個模組／復現這篇論文／訓練報錯了／訓練太慢／跑這支程式做出表 2／之後要查得到這張表怎麼做的」；English: "implement this module" / "reproduce this paper" / "my training throws an error" / "training is too slow" / "run this script to make Table 2" / "I need to trace how this table was made" | research-code | 研究程式 | 實驗範圍、次數與花費；評估或資料是否能改 |
| 「我要做系統性回顧／幫我篩文獻／做 PRISMA 流程圖／做統合分析」；English: "I'm doing a systematic review" / "help me screen papers" / "make a PRISMA flow diagram" / "do a meta-analysis" | systematic-review | 系統性回顧 | 計畫書、納入排除、偏誤評估工具與是否做統合分析 |
| 「這篇論文能不能申請專利／幫我寫技術交底書／把論文轉成專利草稿」；English: "can this paper be patented" / "write a technical disclosure" / "turn my paper into a patent draft" | patent-draft | 專利初稿 | 是否申請、公開先後、發明人與權利歸屬（與代理人） |
| 「boya／博雅／帶我走／我現在該做什麼／下一步用哪個 skill」；English: "boya" / "I'm new to research" / "I don't know where to start" / "take me through my research" / "what should I do next" | boya | 導航 | 每一關的過關判斷 |
| 「建立研究檔案／保存研究進度／跨對話繼續／交接給下一個 skill」；English: "create a research file" / "save my research progress" / "continue across conversations" / "hand off to the next skill" | research-record | 全程選用 | 是否啟用寫檔；研究決策仍由你確認 |
| 「要論文結構模板／骨架／簡報範本」；English: "I need a paper structure template" / "give me a skeleton" / "slide template" | templates/ | 工具 | 結構選擇仍是你的 |
| 「投稿前對標目標刊／這篇夠不夠 SSCI/TSSCI/CSSCI／作者須知對上了嗎／投出去前還差什麼／我要投這個會議或 CCF-A／camera-ready 還差什麼」；English: "I want to submit to this journal" / "I'm submitting to this conference" / "what's missing before submission" / "does it meet the author guidelines" / "camera-ready check" | journal-fit | 投稿 | 投不投這刊、差距補不補（真實規範須你查、不可編） |
| 「投稿去哪／期刊分級／venue」；English: "where should I submit" / "journal tiers" / "venue" | knowledge/venues.md | 工具 | 真實分級數據須你填，不可編造 |
| 「這些 skill 實測過嗎／證據」；English: "have these skills been tested" / "evidence" | VERIFICATION.md | 工具 | — |

> 註：本表「觸發情境」為摘要；完整觸發語以各 SKILL.md description 為準，衝突時以 SKILL.md 為準。
