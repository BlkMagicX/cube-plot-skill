# Cube Plot Style

A plotting skill for publication figures. It covers trajectories, statistical comparisons, bar charts, scatter plots, heatmaps, and qualitative panels. Invoke it with `$cube-plot-style` to create or revise a figure.

## Palette

![Cube Plot Style palette: six color families in four shades, with HEX and RGB values, neutral colors, bar edges, and continuous scales](references/palette.png)

Read each row from light to dark. Use shade **2** for bars, **3** for statistical lines, and **4** for trajectories. Choose scatter shades according to point size, overlap, and the role of the points. For ordered subgroups within one family, use shades **1 and 3** for two groups, **1, 3, and 4** for three, and all four shades for four.

The [palette definition](references/palette.json) supplies the colors used by the plotting helpers and the chart above. See the [style guide](references/style-spec.md) for figure-specific settings and the [skill instructions](SKILL.md) for invocation and export.
