= 概述 / Overview

这是一份零样式样板的极简 `.typ` 示例文件。AI 只需输出纯内容、数学公式与三线表，排版完全交给预置模板处理。

This is a minimal `.typ` file with zero layout boilerplate. Math and CJK glyphs render natively without garbling:

$ E[T_"ext"] = (exp(a tau) - 1) / a $

= 实验对比表 / Benchmark Table

#table(
  columns: (auto, auto, auto, auto),
  align: (left, right, right, right),
  [*方法 / Method*], [*输出 Token*], [*编译耗时*], [*公式乱码*],
  [HTML + Headless Browser], [~2,400], [~3,200 ms], [偶发],
  [python-docx + Word], [~3,100], [~4,500 ms], [依赖字体],
  [Typst (`--tpl academic`)], [~420], [~130 ms], [无],
)

#callout("核心结论 / Key Takeaway")[
  内容与样式彻底解耦后，单次 PDF 生成可稳定节省 70%–85% 输出 Token。
]
