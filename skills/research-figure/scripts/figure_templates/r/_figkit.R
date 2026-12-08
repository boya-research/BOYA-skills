# 範本共用的小工具（R 版）：讀參數、讀 CSV、算平均與誤差、示範資料浮水印、存檔。
# Boya 原創（MIT）。只依賴 ggplot2 與 R 內建套件；範本複製到作者工作夾時，本檔與 theme_boya.R 一起複製。

DEMO_LABEL <- "示範資料・不可交付"
SMALL_PT <- 6   # 圖內標註最小字級（pt）

script_dir <- function() {
  file_arg <- grep("^--file=", commandArgs(trailingOnly = FALSE), value = TRUE)
  if (length(file_arg)) dirname(normalizePath(sub("^--file=", "", file_arg[1]))) else getwd()
}

source_theme <- function(here) {
  for (cand in c(file.path(here, "theme_boya.R"), file.path(here, "..", "..", "theme_boya.R"))) {
    if (file.exists(cand)) return(invisible(source(cand)))
  }
  stop("找不到 theme_boya.R；請和範本放在同一個資料夾。")
}

parse_args <- function(template_id, width_mm, defaults = list()) {
  a <- commandArgs(trailingOnly = TRUE)
  opt <- modifyList(list(data = NULL, demo = FALSE, out = paste0(template_id, ".pdf"), png = FALSE,
                         width_mm = width_mm, dpi = 600), defaults)
  i <- 1
  while (i <= length(a)) {
    key <- sub("^--", "", a[i])
    key <- gsub("-", "_", key)
    if (key %in% c("demo", "png")) {
      opt[[key]] <- TRUE
      i <- i + 1
    } else {
      if (i == length(a)) stop("參數 --", key, " 缺值")
      val <- a[i + 1]
      opt[[key]] <- if (key %in% c("width_mm", "dpi")) as.numeric(val) else val
      i <- i + 2
    }
  }
  if (is.null(opt$data) && !opt$demo) stop("請給 --data <你的檔案>.csv，或用 --demo 看版面。")
  opt
}

data_path <- function(opt, here, template_id) {
  if (opt$demo) file.path(here, "..", "demo", paste0(template_id, ".csv")) else opt$data
}

read_data <- function(path, required) {
  if (!file.exists(path)) {
    alt <- file.path(dirname(path), "demo", basename(path))
    if (file.exists(alt)) path <- alt else stop("找不到資料檔：", path)
  }
  d <- utils::read.csv(path, check.names = FALSE, stringsAsFactors = FALSE, encoding = "UTF-8",
                       na.strings = c("", "NA", "N/A", "nan", "NaN", "null", "None", "-"))
  missing <- setdiff(required, names(d))
  if (length(missing)) {
    stop(path, " 缺少欄位：", paste(missing, collapse = ", "), "；現有欄位：", paste(names(d), collapse = ", "),
         "。改範本開頭的 COLUMNS 對應到你的欄名，不要改資料。")
  }
  d
}

ordered_levels <- function(x, order = NULL) {
  seen <- unique(as.character(x))
  if (is.null(order)) return(seen)
  c(intersect(order, seen), setdiff(seen, order))
}

summarize_values <- function(v, error) {
  v <- v[is.finite(v)]
  n <- length(v)
  m <- mean(v)
  if (error == "none" || n < 2) return(c(mean = m, lo = m, hi = m, n = n))
  s <- stats::sd(v)
  half <- switch(error, sd = s, se = s / sqrt(n), ci95 = stats::qt(0.975, n - 1) * s / sqrt(n),
                 stop("未知的誤差類型：", error))
  c(mean = m, lo = m - half, hi = m + half, n = n)
}

ERROR_LABEL <- c(sd = "平均 ± 標準差", se = "平均 ± 標準誤", ci95 = "平均與 95% 信賴區間（t 分布）", none = "平均（未畫誤差）")

warn <- function(...) message("[提醒] ", ...)

with_n <- function(name, n) {
  cjk <- grepl("[\u4e00-\u9fff\u3040-\u30ff]", name)
  ifelse(cjk, sprintf("%s（n=%d）", name, as.integer(n)), sprintf("%s (n=%d)", name, as.integer(n)))
}

save_plot <- function(p, opt, height_ratio) {
  w <- opt$width_mm / 25.4
  h <- w * height_ratio
  outs <- opt$out
  if (opt$png && !grepl("\\.png$", opt$out)) outs <- c(outs, sub("\\.[^.]+$", ".png", opt$out))
  for (f in outs) {
    dir.create(dirname(f), showWarnings = FALSE, recursive = TRUE)
    if (grepl("\\.png$", f)) {
      grDevices::png(f, width = w, height = h, units = "in", res = opt$dpi, type = "cairo")
    } else if (grepl("\\.svg$", f)) {
      grDevices::svg(f, width = w, height = h)
    } else {
      grDevices::cairo_pdf(f, width = w, height = h)
    }
    print(p)
    if (opt$demo) {
      grid::grid.text(DEMO_LABEL, rot = 20, gp = grid::gpar(col = "#B0B0B0", fontsize = 16, alpha = 0.45))
    }
    grDevices::dev.off()
  }
  message("已輸出：", paste(outs, collapse = "、"))
  if (opt$demo) warn("這是示範資料畫的圖，只能看版面，不能放進論文。換成真實資料：--data <你的檔案>.csv")
}
