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
      plot.margin = ggplot2::margin(2, 2, 2, 2)
    )
}
