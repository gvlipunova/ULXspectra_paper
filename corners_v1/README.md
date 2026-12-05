# Corner plots of the v1 best fits

`corners_v1.tex` is a separate document, not part of `main.tex`. It holds
the corner plots of the 15 best fits of Table 6 in version v1 of the paper.
NGC247SS appears twice, for 0.3–10 and 0.3–1.7 keV.

Each fit has four corner plots:
- the sampled free parameters;
- the same parameters in physical units;
- derived geometry;
- derived emission.

The emission corner is missing for NGC1313B NS5r, NGC1313H NS5r and M51ULS
NS6r, because these fits launch no wind.

## Sources

- **The fit list and the Table 6 values:** ULXspectra tag `manuscript-v1`
  (c039e83):
  - `docs/scripts/mc_table/paper_best_fits.txt`;
  - `docs/data/table6_best_fits.md`.
- **The plots:** ULXspectra-mc commit 88dedfc, branch
  mc-transfer-corrections:
  - `docs/scripts/replot_corners_v1.py RUN_DIR OUTDIR` redraws the fitter's
    corners (`psrcs/corners_tools.py`) from each run's stored posterior.
  - `docs/scripts/build_corners_v1.py REPLOT_DIR <this folder>` copies the
    plots to `figures/` and writes and compiles `corners_v1.tex`.

## Building

Run `pdflatex corners_v1.tex` here. The built `corners_v1.pdf` (59 pages,
about 25 MB) is not tracked in git; it is listed in `.gitignore`, like the
XSPEC note.
