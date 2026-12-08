# 範本 scatter_regression（R 版）：兩個連續變數的關係（散點、最小平方法直線與 95% 信賴帶）。
# 資料：一列一個觀測；x、y，可選 group。直線只是描述，不代替作者的迴歸模型；終端印出斜率、r、n。
# 圖說要寫：一點代表什麼、直線的方法、r 或 R²、n。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "scatter_regression"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS <- list(x = "hours", y = "score", group = NULL)
LABELS <- list(x = "Weekly study hours", y = "Exam score")
GROUP_ORDER <- NULL
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 85)
need <- unlist(COLUMNS[!vapply(COLUMNS, is.null, logical(1))])
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), need)
x <- data.frame(x = suppressWarnings(as.numeric(d[[COLUMNS$x]])), y = suppressWarnings(as.numeric(d[[COLUMNS$y]])),
                group = if (is.null(COLUMNS$group)) "" else as.character(d[[COLUMNS$group]]))
x <- x[is.finite(x$x) & is.finite(x$y), ]
if (nrow(x) > 2000) warn("點數超過 2000，散點會糊成一片；考慮改用六角格或密度圖。")
x$group <- factor(x$group, ordered_levels(x$group, GROUP_ORDER))
groups <- levels(x$group)
for (g in groups) {
  s <- x[x$group == g, ]
  fit <- stats::lm(y ~ x, s)
  warn(if (g == "") "全部" else g, "：n=", nrow(s), "，斜率 ", signif(coef(fit)[2], 4), "，截距 ", signif(coef(fit)[1], 4),
       "，r=", round(stats::cor(s$x, s$y), 3))
}
cols <- if (identical(groups, "")) c("#0072B2") else boya_colors(groups)
names(cols) <- groups
p <- ggplot(x, aes(x, y, colour = group, fill = group)) +
  geom_point(size = 0.7, alpha = 0.7, stroke = 0) +
  geom_smooth(method = "lm", formula = y ~ x, linewidth = 0.6, alpha = 0.25, level = 0.95) +
  scale_colour_manual(values = cols, guide = if (identical(groups, "")) "none" else "legend") +
  scale_fill_manual(values = cols, guide = "none") +
  labs(x = LABELS$x, y = LABELS$y, colour = NULL) + theme_boya()
save_plot(p, opt, 0.75)
