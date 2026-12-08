# 範本 correlation_matrix（R 版）：多個變數兩兩相關（下三角矩陣，格內寫係數）。
# 資料：寬格式，一列一個觀測、每欄一個數值變數。缺值成對刪除。不標顯著性星號。
# 用法：Rscript correlation_matrix.R --data scores.csv --out fig.pdf --method spearman
# 圖說要寫：相關方法、缺值處理、n。

suppressPackageStartupMessages(library(ggplot2))
HERE <- (function() { a <- grep("^--file=", commandArgs(FALSE), value = TRUE); if (length(a)) dirname(normalizePath(sub("^--file=", "", a[1]))) else getwd() })()
source(file.path(HERE, "_figkit.R"))
source_theme(HERE)

TEMPLATE_ID <- "correlation_matrix"
# ── 依作者資料改這裡 ─────────────────────────────
VARIABLES <- NULL          # NULL＝所有數值欄；或 c("欄1", "欄2", ...)，也是顯示順序
DISPLAY <- c()             # c(欄名 = "顯示名稱")
# ───────────────────────────────────────────────

opt <- parse_args(TEMPLATE_ID, 85, list(method = "pearson"))
d <- read_data(data_path(opt, HERE, TEMPLATE_ID), if (is.null(VARIABLES)) character(0) else VARIABLES)
vars <- if (is.null(VARIABLES)) names(d)[vapply(d, is.numeric, logical(1))] else VARIABLES
if (length(vars) > 15) stop("變數有 ", length(vars), " 個，請挑重點或改用聚類熱圖。")
m <- stats::cor(d[vars], method = opt$method, use = "pairwise.complete.obs")
nn <- crossprod(!is.na(as.matrix(d[vars])))
cells <- expand.grid(i = seq_along(vars), j = seq_along(vars))
cells <- cells[cells$i > cells$j, ]
lab <- function(v) ifelse(v %in% names(DISPLAY), DISPLAY[v], v)
cells$row <- factor(lab(vars[cells$i]), rev(lab(vars[-1])))
cells$col <- factor(lab(vars[cells$j]), lab(vars[-length(vars)]))
cells$r <- m[cbind(cells$i, cells$j)]
cells$txt <- sub("^(-?)0\\.", "\\1.", sprintf("%.2f", cells$r))
cells$txt <- sub("^-", "\u2212", cells$txt)
cells$ink <- ifelse(abs(cells$r) > 0.6, "white", "black")
p <- ggplot(cells, aes(col, row, fill = r)) + geom_tile(colour = "white") +
  geom_text(aes(label = txt, colour = ink), size = SMALL_PT / .pt) +
  scale_colour_identity() +
  scale_fill_gradientn(colours = diverging_colors(7), limits = c(-1, 1), name = paste0(tools::toTitleCase(opt$method), " r")) +
  labs(x = NULL, y = NULL) + theme_boya() +
  theme(axis.text.x = element_text(angle = 45, hjust = 1), axis.line = element_blank(), axis.ticks = element_blank(),
        legend.position = "right", legend.key.height = unit(8, "mm"), legend.key.width = unit(2, "mm"))
warn(opt$method, " 相關，成對刪除缺值，最小 n=", min(nn[lower.tri(nn)]), "（共 ", nrow(d), " 列）。")
save_plot(p, opt, 0.85)
