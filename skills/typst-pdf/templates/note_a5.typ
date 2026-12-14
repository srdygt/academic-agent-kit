// A5 Mobile-Friendly Study Note / Cheat Sheet Typst Template
// Usage via compile_pdf.py: --tpl note_a5 --title "Notes"

#let note_a5(
  title: "",
  subtitle: "",
  body,
) = {
  set document(title: title)
  set page(
    paper: "a5",
    margin: (x: 1.2cm, y: 1.3cm),
    numbering: "1 / 1",
    number-align: center,
  )
  set text(
    font: ("Microsoft YaHei", "PingFang SC", "Noto Sans CJK SC", "SimHei", "Liberation Sans"),
    size: 10.5pt,
    lang: "zh",
    region: "cn",
  )
  set par(leading: 0.8em, justify: true)
  show heading.where(level: 1): it => {
    v(0.6em)
    text(size: 13pt, weight: "bold", fill: rgb("#1F4E79"), it)
    v(0.2em)
  }
  show heading.where(level: 2): it => {
    v(0.4em)
    text(size: 11.2pt, weight: "bold", fill: rgb("#2E75B6"), it)
    v(0.15em)
  }
  if title != "" {
    align(center)[
      #text(size: 14.5pt, weight: "bold", fill: rgb("#1F4E79"), title)
      #if subtitle != "" [ \ #text(size: 9.5pt, fill: luma(100), subtitle) ]
    ]
    v(0.4em)
    line(length: 100%, stroke: 0.6pt + rgb("#CBD5E1"))
    v(0.4em)
  }
  body
}

#let tip(body) = block(
  fill: rgb("#FFFBEB"),
  stroke: (left: 2.5pt + rgb("#F59E0B")),
  inset: 8pt,
  width: 100%,
  body,
)
