# 範本 box_points（R 版）：幾組的分布比較（箱形圖疊上每一個原始點）。
# 資料：一列一個觀測；group＝組別、value＝數值。每組少於 5 點時不畫箱形，只畫點與中位數。
# 比值類（保留比）可把 LOG_Y 設 TRUE，並用 REFERENCE 標出 1。
# 圖說要寫：箱形的定義（中位數、四分位距、鬚為 1.5 倍四分位距內最遠點）、每組 n。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "box_points"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS <- list(group = "group", value = "value")
LABELS <- list(y = "Reaction time (ms)", x = NULL)
GROUP_ORDER <- NULL
MIN_N_FOR_BOX <- 5
LOG_Y <- FALSE
REFERENCE <- NULL          # 例如 list(value = 1, label = "no compression")
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 60)
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), unlist(COLUMNS))
d <- data.frame(group = as.character(d[[COLUMNS$group]]), value = suppressWarnings(as.numeric(d[[COLUMNS$value]])))
d <- d[is.finite(d$value), ]
if (LOG_Y && any(d$value <= 0)) stop("對數軸只能畫正值。")
groups <- ordered_levels(d$group, GROUP_ORDER)
n <- table(factor(d$group, groups))
d$label <- factor(paste0(d$group, "\n(n=", n[d$group], ")"), paste0(groups, "\n(n=", n[groups], ")"))
small <- names(n)[n < MIN_N_FOR_BOX]
if (length(small)) warn("這些組少於 ", MIN_N_FOR_BOX, " 個點，不畫箱形，只畫點與中位數：", paste(small, collapse = ", "))
cols <- setNames(boya_colors(groups), levels(d$label))
many <- max(n) > 50
p <- ggplot(d, aes(label, value, colour = label)) +
  geom_boxplot(data = d[!(d$group %in% small), ], aes(fill = label), width = 0.55, outlier.shape = NA, linewidth = 0.35, alpha = 0.3) +
  stat_summary(data = d[d$group %in% small, ], fun = median, geom = "crossbar", width = 0.5, linewidth = 0.4) +
  geom_jitter(size = if (many) 0.3 else 0.7, alpha = if (many) 0.6 else 1,
              position = position_jitter(width = 0.16, height = 0, seed = 0)) +
  scale_colour_manual(values = cols, guide = "none") + scale_fill_manual(values = cols, guide = "none") +
  labs(x = LABELS$x, y = LABELS$y) + theme_boya()
if (!is.null(REFERENCE)) {
  p <- p + geom_hline(yintercept = REFERENCE$value, linetype = "dashed", linewidth = 0.3, colour = "#777777") +
    annotate("text", x = Inf, y = REFERENCE$value, label = REFERENCE$label, hjust = 1, vjust = -0.4,
             size = SMALL_PT / .pt, colour = "#555555")
}
if (LOG_Y) p <- p + scale_y_log10()
save_plot(p, opt, 0.9)
