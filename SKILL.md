---
name: cube-plot-style
description: Create and revise scientific figures, including trajectories, statistical line charts, bars, scatter plots, heatmaps, and qualitative comparisons.
---

# Cube Plot Style

Use this skill when the user explicitly invokes `$cube-plot-style`. When the user explicitly invokes `$occam-code-skill`, apply this style to every new or revised figure in that task. An ordinary plotting request or automatic selection of `occam-code-skill` does not activate the skill. For remote work, read the skill on the Mac and run the plotting code in the selected project environment.

When working in an active `$forceps` session, keep its pinned server and workspace. Run the remote plotting script with Forceps's `plot --python /path/to/project/python figures/chart.py` command to use the local Cube helpers and palette. The invocation rules above still apply.

Use the [palette definition](references/palette.json) for all authored colors. The [visual palette](references/palette.png) shows the categorical shades, neutrals, derived edges, and continuous scales. When applying transparency, keep the underlying color traceable to the palette.

Choose the [chart type](references/style-spec.md) that expresses the quantity, state, or relationship the reader needs to compare. Assign categories in palette row order. Use shade 4 for trajectories, shade 2 for bars, and shade 3 for statistical lines. Select scatter shades at the final figure size based on point diameter, overlap, and emphasis. Within one family, use shades 1 and 3 for two ordered groups, 1, 3, and 4 for three, and all four for four. Preserve established color meanings across panels. In mixed figures, style each panel by chart type and keep typography and category assignments consistent throughout.

1. **Include only what the comparison needs.** Draw the data, necessary axis labels, units, ticks, and a legend or colorbar where needed. Include centroids, uncertainty bands, thresholds, endpoints, arrows, or marginal densities only when requested or essential to the comparison. Get permission before adding value labels, explanatory text, callouts, decoration, or repeated titles.
2. **Place each legend once.** For panels that share a key, center one deduplicated legend above the figure. A separately exported legend can occupy that same position in the final layout. Otherwise, use one complete in-axis legend per panel that needs one, combining entries from both axes of a dual-axis plot. Choose a position clear of the data and adjust wrapping or figure size if needed. A self-explanatory series may omit its legend. Panels using the same continuous scale may share a colorbar.
3. **Aim for about 90% useful canvas coverage.** At publication size, estimate the bounding-box area of the necessary content, including axes, labels, legends, and colorbars, relative to the page. Check whitespace inside the axes and between panels separately. Trim outer margins and excess gaps first. Preserve genuine empty regions, extrema, zero baselines, equal aspect ratios, and comparable scales.
4. **Inspect the exports.** Use `save_figure` to check paint colors before writing files. For existing Matplotlib PDFs, run the [palette checker](scripts/check_palette.py) with the continuous scales used in that figure. Export each new or revised figure as a vector PDF by default. When the user explicitly requests other formats, export exactly the requested set. View each export at publication size and correct illegible type, overlap, excess margins, or clipping while preserving the data and statistical meaning.

The [Matplotlib helpers](scripts/cube_plot.py) provide marker outlines, dual-axis lines and grouped bars, merged in-axis legends, top shared legends, and checked export. Shared legends require Matplotlib 3.7 or later. Pass every participating axis, including twins, after plotting the data and setting limits. Check the final placement visually.
