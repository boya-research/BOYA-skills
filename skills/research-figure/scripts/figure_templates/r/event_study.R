# 範本 event_study（R 版）：事件研究圖（相對時間上的係數與區間）。
# 資料：一列一期；rel_time、estimate、lower、upper，可選 group。係數與區間來自作者迴歸；基準期係數為 0、沒有區間。
# 圖說要寫：基準期、區間類型與標準誤聚類層級、控制變數、樣本期間。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "event_study"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS <- list(time = "rel_time", estimate = "estimate", lower = "lower", upper = "upper", group = NULL)
LABELS <- list(x = "Periods relative to the event", y = "Estimated effect")
BASE_PERIOD <- -1
GROUP_ORDER <- NULL
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 85)
need <- unlist(COLUMNS[!vapply(COLUMNS, is.null, logical(1))])
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), need)
x <- data.frame(t = as.numeric(d[[COLUMNS$time]]), est = suppressWarnings(as.numeric(d[[COLUMNS$estimate]])),
                lo = suppressWarnings(as.numeric(d[[COLUMNS$lower]])), hi = suppressWarnings(as.numeric(d[[COLUMNS$upper]])),
                group = if (is.null(COLUMNS$group)) "" else as.character(d[[COLUMNS$group]]))
x$est[x$t == BASE_PERIOD & !is.finite(x$est)] <- 0
miss <- x$t[!is.finite(x$est)]
if (length(miss)) warn("這些期沒有估計值，略過：", paste(miss, collapse = ", "))
x <- x[is.finite(x$est), ]
x$group <- factor(x$group, ordered_levels(x$group, GROUP_ORDER))
groups <- levels(x$group)
cols <- if (identical(groups, "")) c("#0072B2") else boya_colors(groups)
names(cols) <- groups
x$base <- x$t == BASE_PERIOD
dodge <- position_dodge(width = if (length(groups) > 1) 0.3 else 0)
p <- ggplot(x, aes(t, est, colour = group)) +
  geom_hline(yintercept = 0, linewidth = 0.3, colour = "#555555") +
  geom_vline(xintercept = BASE_PERIOD + 0.5, linetype = "dashed", linewidth = 0.3, colour = "#999999") +
  geom_line(aes(group = group), linewidth = 0.3, alpha = 0.5, position = dodge) +
  geom_errorbar(aes(ymin = lo, ymax = hi), width = 0, linewidth = 0.45, position = dodge, na.rm = TRUE) +
  geom_point(aes(shape = base), size = 1.4, fill = "white", position = dodge, stroke = 0.5) +
  scale_shape_manual(values = c(`FALSE` = 16, `TRUE` = 21), guide = "none") +
  scale_colour_manual(values = cols, guide = if (identical(groups, "")) "none" else "legend") +
  scale_x_continuous(breaks = function(l) seq(ceiling(l[1]), floor(l[2]), by = max(1, round(diff(l) / 8)))) +
  labs(x = LABELS$x, y = LABELS$y, colour = NULL) + theme_boya()
warn("空心點是基準期（", BASE_PERIOD, "）。圖說請寫基準期、區間類型與標準誤聚類層級。")
save_plot(p, opt, 0.6)
