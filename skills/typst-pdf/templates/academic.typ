// Minimal Token-Saving Academic Paper / Technical Report Typst Template
// Usage via compile_pdf.py: --tpl academic --title "Title" --author "Author"

#let academic(
  title: "",
  subtitle: "",
  author: "",
  date: datetime.today().display("[year]-[month]-[day]"),
  paper: "a4",
  font-size: 10.5pt,
  body,
) = {
  set document(title: title, author: author)
  set page(
    paper: paper,
    margin: (x: 2.2cm, y: 2.2cm),
    numbering: "1 / 1",
    number-align: center,
  )
  set text(
    font: ("Times New Roman", "Liberation Serif", "SimSun", "Songti SC", "Noto Serif CJK SC", "Microsoft YaHei"),
    size: font-size,
    lang: "zh",
    region: "cn",
  )
  set par(leading: 0.85em, justify: true, first-line-indent: 0pt)
  set heading(numbering: "1.1 ")
  show heading.where(level: 1): it => {
    v(0.8em)
    text(font: ("Times New Roman", "Liberation Sans", "SimHei", "PingFang SC", "Noto Sans CJK SC", "Microsoft YaHei"), size: 13.5pt, weight: "bold", fill: rgb("#1F4E79"), it)
    v(0.3em)
  }
  show heading.where(level: 2): it => {
    v(0.5em)
    text(font: ("Times New Roman", "Liberation Sans", "SimHei", "PingFang SC", "Noto Sans CJK SC", "Microsoft YaHei"), size: 11.5pt, weight: "bold", fill: rgb("#2E75B6"), it)
    v(0.2em)
  }
  // Standard academic three-line table
  set table(
    stroke: (_, y) => (
      top: if y == 0 { 1.2pt + black } else if y == 1 { 0.6pt + black } else { 0pt },
      bottom: 0pt,
    ),
    inset: (x: 8pt, y: 5pt),
  )
  show table: it => {
    box(stroke: (bottom: 1.2pt + black), it)
  }
  // Clean code block style
  show raw.where(block: true): it => block(
    fill: luma(246),
    inset: 8pt,
    radius: 3pt,
    width: 100%,
    text(size: 9pt, it),
  )

  if title != "" {
    align(center)[
      #text(font: ("Times New Roman", "Liberation Sans", "SimHei", "PingFang SC", "Noto Sans CJK SC", "Microsoft YaHei"), size: 16pt, weight: "bold", fill: rgb("#1F4E79"), title)
      #if subtitle != "" [ \ #v(0.2em) #text(size: 10.5pt, fill: luma(90), subtitle) ]
      #if author != "" [ \ #v(0.3em) #text(size: 9.5pt, fill: luma(110), [#author · #date]) ]
    ]
    v(0.6em)
    line(length: 100%, stroke: 0.6pt + rgb("#CBD5E1"))
    v(0.6em)
  }

  body
}

// Highlighted callout box (zero styling boilerplate for AI output)
#let callout(title, body, bg: rgb("#EFF6FF"), border: rgb("#3B82F6")) = block(
  fill: bg,
  stroke: (left: 3pt + border),
  inset: (x: 10pt, y: 8pt),
  radius: 2pt,
  width: 100%,
)[
  #text(weight: "bold", fill: rgb("#1E3A8A"), title) \
  #body
]
