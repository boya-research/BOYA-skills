# 範本 forest（R 版）：一排估計值與區間（森林圖）。
# 資料：一列一個估計；label、estimate、lower、upper，可選 group（並排序列）、section（分段）。
# 區間由作者的分析程式算好；範本不估計。估計值不在區間內會停下來。
# 圖說要寫：點與區間的定義、參考線意義、是否經多重比較校正。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "forest"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS <- list(label = "label", estimate = "estimate", lower = "lower", upper = "upper",
                group = "labeler", section = "section")   # group／section 不用就設 NULL
LABELS <- list(x = "Paired difference (condition − reference)")
REFERENCE <- 0                # 比值類改 1 並把 LOG_X 設 TRUE
LOG_X <- FALSE
GROUP_ORDER <- NULL
SHOW_VALUES <- TRUE
VALUE_DIGITS <- 3
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 85)
need <- unlist(COLUMNS[!vapply(COLUMNS, is.null, logical(1))])
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), need)
x <- data.frame(label = as.character(d[[COLUMNS$label]]),
                est = suppressWarnings(as.numeric(d[[COLUMNS$estimate]])),
                lo = suppressWarnings(as.numeric(d[[COLUMNS$lower]])),
                hi = suppressWarnings(as.numeric(d[[COLUMNS$upper]])),
                group = if (is.null(COLUMNS$group)) "" else as.character(d[[COLUMNS$group]]),
                section = if (is.null(COLUMNS$section)) "" else as.character(d[[COLUMNS$section]]))
x <- x[is.finite(x$est), ]
bad <- with(x, is.finite(lo) & is.finite(hi) & (est < lo | est > hi))
if (any(bad)) stop("估計值不在區間內：", paste(x$label[bad], collapse = ", "), "；請先檢查分析結果。")
if (LOG_X && any(x$est <= 0 | (is.finite(x$lo) & x$lo <= 0))) stop("對數軸只能畫正值。")
x$row <- factor(paste(x$section, x$label, sep = " | "), rev(unique(paste(x$section, x$label, sep = " | "))))
x$group <- factor(x$group, ordered_levels(x$group, GROUP_ORDER))
x$section <- factor(x$section, unique(x$section))   # 分段照資料出現順序
groups <- levels(x$group)
cols <- if (identical(groups, "")) c("#000000") else boya_colors(groups)
names(cols) <- groups
fmt <- function(v) formatC(v, format = "f", digits = VALUE_DIGITS)
x$text <- ifelse(is.finite(x$lo) & is.finite(x$hi), sprintf("%s [%s, %s]", fmt(x$est), fmt(x$lo), fmt(x$hi)),
                 sprintf("%s (no interval)", fmt(x$est)))
dodge <- position_dodge(width = 0.6)
p <- ggplot(x, aes(est, row, colour = group, group = factor(group, rev(levels(group))))) +   # 反轉分組，第一個序列排在上面
  geom_vline(xintercept = REFERENCE, linetype = "dashed", linewidth = 0.3, colour = "#555555") +
  geom_errorbar(aes(xmin = lo, xmax = hi), width = 0, orientation = "y", linewidth = 0.45, position = dodge, na.rm = TRUE) +
  geom_point(shape = 15, size = 1.4, position = dodge) +
  scale_colour_manual(values = cols, guide = if (identical(groups, "")) "none" else "legend") +
  scale_y_discrete(labels = function(v) sub("^.* \\| ", "", v)) +
  labs(x = LABELS$x, y = NULL, colour = NULL) + theme_boya() + theme(legend.position = "top")
if (any(x$section != "")) p <- p + facet_grid(section ~ ., scales = "free_y", space = "free_y", switch = "y") +
  theme(strip.placement = "outside", strip.background = element_blank(),
        strip.text.y.left = element_text(angle = 0, face = "bold", size = SMALL_PT + 1))
if (SHOW_VALUES) p <- p + geom_text(aes(x = Inf, label = text), hjust = 0, size = SMALL_PT / .pt, position = dodge,
                                     show.legend = FALSE) + coord_cartesian(clip = "off") +
  theme(plot.margin = margin(2, 75, 2, 2))
if (LOG_X) p <- p + scale_x_log10()
warn("圖說請寫：點與區間的定義、參考線意義、是否經多重比較校正。")
save_plot(p, opt, 0.055 * max(1, length(groups)) * length(unique(x$row)) + 0.25)
