# 範本 dot_ci（R 版）：幾個方法在幾個設定上的比較（點圖加誤差棒，疊原始重複點）。
# 與 Python 版 dot_ci.py 同一份說明與資料格式：一列一次重複；group＝方法、condition＝設定、value＝分數。
# 用法：Rscript dot_ci.R --data results.csv --out fig.pdf --error ci95
#       Rscript dot_ci.R --demo --out preview.pdf      # 圖上蓋示範字樣，不可交付
# 圖說要寫：誤差的定義（--error）、每格重複次數、分數方向。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "dot_ci"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS <- list(group = "method", condition = "dataset", value = "score")
LABELS <- list(y = "Accuracy (%)", x = NULL)
GROUP_ORDER <- NULL
CONDITION_ORDER <- NULL
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 85, list(error = "ci95"))
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), unlist(COLUMNS))
d <- data.frame(group = as.character(d[[COLUMNS$group]]), condition = as.character(d[[COLUMNS$condition]]),
                value = suppressWarnings(as.numeric(d[[COLUMNS$value]])))
d <- d[is.finite(d$value), ]
groups <- ordered_levels(d$group, GROUP_ORDER)
d$group <- factor(d$group, groups)
d$condition <- factor(d$condition, ordered_levels(d$condition, CONDITION_ORDER))
s <- do.call(rbind, lapply(split(d, list(d$group, d$condition), drop = TRUE), function(x) {
  st <- summarize_values(x$value, opt$error)
  data.frame(group = x$group[1], condition = x$condition[1], mean = st[["mean"]], lo = st[["lo"]], hi = st[["hi"]], n = st[["n"]])
}))
if (opt$error != "none" && min(s$n) < 2) warn("有格子只有 1 次執行，那幾格沒有誤差棒；圖說要寫明，或補跑重複。")
s_err <- s[s$n >= 2 & opt$error != "none", ]
cols <- boya_colors(groups)
dodge <- position_dodge(width = 0.7)
p <- ggplot(d, aes(condition, value, colour = group)) +
  geom_point(position = position_jitterdodge(jitter.width = 0.12, dodge.width = 0.7, seed = 0), size = 0.6, alpha = 0.55) +
  geom_errorbar(data = s_err, aes(y = mean, ymin = lo, ymax = hi), position = dodge, width = 0.15, linewidth = 0.4) +
  geom_point(data = s, aes(y = mean, fill = group), position = dodge, size = 1.6, shape = 21, colour = "white", stroke = 0.3) +
  scale_colour_manual(values = cols) + scale_fill_manual(values = cols, guide = "none") +
  labs(x = LABELS$x, y = LABELS$y, colour = NULL) + theme_boya() + theme(legend.position = "top")
warn("圖說請寫：", ERROR_LABEL[[opt$error]], "；每格重複次數 ", paste(sort(unique(s$n)), collapse = ","), "。")
save_plot(p, opt, 0.62)
