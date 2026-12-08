# 範本 likert_diverging（R 版）：李克特量表各題的作答分布（以中立項為中心的分歧長條圖）。
# 資料：一列一題一個選項；item、response、count（沒有 count 欄就把 COLUMNS$count 設 NULL，一列算一人）。
# 選項順序寫在 LEVELS（最負面到最正面）；奇數個選項時中立項左右各放一半。
# 圖說要寫：每題作答人數、百分比的分母、中立項如何擺放。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "likert_diverging"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS <- list(item = "item", response = "response", count = "count")
LEVELS <- c("非常不同意", "不同意", "普通", "同意", "非常同意")
ITEM_ORDER <- NULL          # NULL＝依同意比例排序
LABELS <- list(x = "受訪者比例（%）")
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 120)
need <- unlist(COLUMNS[!vapply(COLUMNS, is.null, logical(1))])
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), need)
d$n <- if (is.null(COLUMNS$count)) 1 else suppressWarnings(as.numeric(d[[COLUMNS$count]]))
unknown <- setdiff(unique(d[[COLUMNS$response]]), LEVELS)
if (length(unknown)) warn("這些選項不在 LEVELS，未計入：", paste(unknown, collapse = ", "))
d <- d[d[[COLUMNS$response]] %in% LEVELS & is.finite(d$n), ]
tab <- xtabs(n ~ item + response, data.frame(item = d[[COLUMNS$item]], response = factor(d[[COLUMNS$response]], LEVELS), n = d$n))
share <- 100 * prop.table(tab, 1)
k <- length(LEVELS)
mid <- if (k %% 2) (k + 1) / 2 else NA
neg_cols <- seq_len(floor(k / 2))
pos_cols <- (ceiling(k / 2) + 1):k
positive <- rowSums(share[, pos_cols, drop = FALSE])
negative <- rowSums(share[, neg_cols, drop = FALSE])
items <- if (is.null(ITEM_ORDER)) names(sort(positive)) else rev(ITEM_ORDER)
rows <- list()
for (it in items) {
  s <- share[it, ]
  left <- -(sum(s[neg_cols]) + if (!is.na(mid)) s[mid] / 2 else 0)
  for (j in seq_len(k)) {
    rows[[length(rows) + 1]] <- data.frame(item = it, level = LEVELS[j], xmin = left, xmax = left + s[j])
    left <- left + s[j]
  }
}
bars <- do.call(rbind, rows)
totals <- rowSums(tab)
bars$item <- factor(bars$item, items, labels = with_n(items, totals[items]))
bars$level <- factor(bars$level, LEVELS)
bars$y <- as.numeric(bars$item)
fills <- setNames(diverging_colors(k, low = "#D55E00", high = "#0072B2"), LEVELS)
ends <- do.call(rbind, lapply(items, function(it) {
  b <- bars[bars$item == levels(bars$item)[match(it, items)], ]
  data.frame(y = b$y[1], left = min(b$xmin), right = max(b$xmax), neg = negative[it], pos = positive[it])
}))
p <- ggplot(bars) +
  geom_rect(aes(xmin = xmin, xmax = xmax, ymin = y - 0.31, ymax = y + 0.31, fill = level), colour = "white", linewidth = 0.2) +
  geom_vline(xintercept = 0, colour = "#555555", linewidth = 0.3) +
  geom_text(data = ends, aes(x = left - 1.5, y = y, label = sprintf("%.0f%%", neg)), hjust = 1, size = SMALL_PT / .pt) +
  geom_text(data = ends, aes(x = right + 1.5, y = y, label = sprintf("%.0f%%", pos)), hjust = 0, size = SMALL_PT / .pt) +
  scale_fill_manual(values = fills, drop = FALSE) +
  scale_y_continuous(breaks = seq_along(items), labels = levels(bars$item), expand = expansion(add = 0.5)) +
  scale_x_continuous(limits = c(-100, 100), breaks = seq(-100, 100, 25), labels = abs(seq(-100, 100, 25))) +
  labs(x = LABELS$x, y = NULL, fill = NULL) + theme_boya() +
  theme(legend.position = "top", axis.line.y = element_blank(), axis.ticks.y = element_blank()) +
  guides(fill = guide_legend(nrow = 1))
warn("左側數字為不同意類合計、右側為同意類合計；中立項左右各占一半。圖說請寫分母。")
save_plot(p, opt, 0.08 * length(items) + 0.22)
