# 範本 paired_slope（R 版）：同一批對象在兩個以上條件下的變化（配對點線圖）。
# 資料：一列一個對象在一個條件下的值；subject、condition、value。缺任一條件的對象被排除並列出，不補值。
# 比值類可把 LOG_Y 設 TRUE（粗線改為幾何平均），REFERENCE 標出 1。
# 圖說要寫：對象數、配對單位、粗線是平均或中位數、被排除的對象。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "paired_slope"
# ── 依作者資料改這裡 ─────────────────────────────
COLUMNS <- list(subject = "subject", condition = "condition", value = "value")
LABELS <- list(y = "Score")
CONDITION_ORDER <- c("Before", "After")
LOG_Y <- FALSE
REFERENCE <- NULL          # 例如 list(value = 1, label = "no compression")
CENTER <- "mean"           # mean 或 median
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 55)
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), unlist(COLUMNS))
d <- data.frame(subject = as.character(d[[COLUMNS$subject]]), condition = as.character(d[[COLUMNS$condition]]),
                value = suppressWarnings(as.numeric(d[[COLUMNS$value]])))
d <- d[is.finite(d$value), ]
conds <- ordered_levels(d$condition, CONDITION_ORDER)
if (!is.null(CONDITION_ORDER)) conds <- intersect(conds, CONDITION_ORDER)
d <- d[d$condition %in% conds, ]
complete <- names(which(tapply(d$condition, d$subject, function(x) all(conds %in% x))))
dropped <- setdiff(unique(d$subject), complete)
if (length(dropped)) warn("這些對象缺某個條件的值，已排除（圖說要寫）：", paste(dropped, collapse = ", "))
d <- d[d$subject %in% complete, ]
d$condition <- factor(d$condition, conds)
first <- d[d$condition == conds[1], c("subject", "value")]
last <- d[d$condition == conds[length(conds)], c("subject", "value")]
up_ids <- first$subject[first$value < last$value[match(first$subject, last$subject)]]
d$dir <- ifelse(d$subject %in% up_ids, "up", "down")
center_fun <- if (LOG_Y && CENTER == "mean") function(v) exp(mean(log(v))) else if (CENTER == "mean") mean else median
ctr <- aggregate(value ~ condition, d, center_fun)
p <- ggplot(d, aes(condition, value, group = subject, colour = dir)) +
  geom_line(linewidth = 0.3, alpha = 0.6) + geom_point(size = 0.6, alpha = 0.6) +
  geom_line(data = ctr, aes(group = 1), colour = "black", linewidth = 0.9) +
  geom_point(data = ctr, aes(group = 1), colour = "black", size = 1.6) +
  scale_colour_manual(values = c(up = "#0072B2", down = "#D55E00"), guide = "none") +
  labs(x = NULL, y = LABELS$y,
       title = sprintf("n=%d; last > first: %d, not: %d", length(complete), length(up_ids), length(complete) - length(up_ids))) +
  theme_boya() + theme(plot.title = element_text(size = SMALL_PT, hjust = 0))
if (!is.null(REFERENCE)) p <- p + geom_hline(yintercept = REFERENCE$value, linetype = "dashed", linewidth = 0.3, colour = "#777777")
if (LOG_Y) p <- p + scale_y_log10()
warn("粗線為", if (LOG_Y && CENTER == "mean") "幾何平均" else if (CENTER == "mean") "平均" else "中位數", "；圖說請寫配對單位與 n=", length(complete), "。")
save_plot(p, opt, 1.15)
