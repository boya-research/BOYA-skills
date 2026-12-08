# 論文圖的 ggplot2 樣式（Draft）。與 plot_style.py 同一套原則：以最終寬度作圖、嵌入字型、色盲友善配色、同方法同色。
# 用法：
#   source("theme_boya.R")
#   p <- ggplot(df, aes(x, y, colour = method)) + geom_line() + theme_boya() + scale_colour_manual(values = boya_colors(levels(df$method)))
#   ggsave("fig.pdf", p, width = 85, height = 85 * 0.62, units = "mm", device = cairo_pdf)

okabe_ito <- c("#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#F0E442", "#000000")

boya_colors <- function(names) {
  if (length(names) > length(okabe_ito)) stop("方法超過 8 個；請合併或改用線型、標記區分")
  stats::setNames(okabe_ito[seq_along(names)], names)
}

theme_boya <- function(base_pt = 7) {
  ggplot2::theme_classic(base_size = base_pt) +
    ggplot2::theme(
      axis.line = ggplot2::element_line(linewidth = 0.3),
      axis.ticks = ggplot2::element_line(linewidth = 0.3),
      axis.text = ggplot2::element_text(size = base_pt - 1),
      legend.text = ggplot2::element_text(size = base_pt - 1),
      legend.title = ggplot2::element_blank(),
      legend.background = ggplot2::element_blank(),
      plot.margin = ggplot2::margin(3, 3, 3, 3)
    )
}

# 與 plot_style.py 的 lighten()、diverging_colors() 同一套算法，兩邊顏色一致。
mix_hex <- function(a, b, t) {
  ra <- grDevices::col2rgb(a)[, 1]
  rb <- grDevices::col2rgb(b)[, 1]
  v <- round(ra + (rb - ra) * t)
  sprintf("#%02X%02X%02X", v[1], v[2], v[3])
}

lighten <- function(color, amount = 0.6) mix_hex(color, "#FFFFFF", amount)

diverging_colors <- function(n = 7, low = "#0072B2", high = "#D55E00", neutral = "#F2F2F2") {
  if (n < 2) stop("n 至少為 2")
  half <- (n - 1) / 2
  vapply(seq_len(n) - 1, function(i) {
    if (i < half) mix_hex(low, neutral, i / half) else if (i > half) mix_hex(neutral, high, (i - half) / half) else toupper(neutral)
  }, character(1))
}
