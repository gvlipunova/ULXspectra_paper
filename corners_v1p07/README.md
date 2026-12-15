# Corner plots with χ² of the version-1 refits (v1p07)

`corners_v1p07.tex` is a separate document, not part of `main.tex` (author 2026-12-14: "remake for the version-1
refits figures with corners to show chi2 values"; ~20:47: "I meant only the 15 best fits"). It holds the corner
plots of the 15 row bests of the v1p07 results table: for each source and band, the fit with the lowest best χ²
(10 v1p07 runs and 5 C44-round NS runs that the table reuses). The first version (402e838) held all 90 fits; the
scripts still make that version with `--all` (see Building).

Each fit has the four corners of `corners_v1`:
- the sampled free parameters;
- the same parameters in physical units;
- derived geometry;
- derived emission.

What is added on every corner:
- each sample (a random subset of up to 3000) coloured by Δχ² = χ² − χ²_best, in ten levels up to the 95th
  percentile, with a colour bar that gives Δχ² (right) and absolute χ² (left);
- the best point, best_eval of the results table (decision 67), as a red star and lines. For the derived corners its
  quantities come from one model evaluation at its parameters under the run's own settings (code bc0e790); that
  evaluation reproduces best_eval in all 90 fits;
- in the title: best χ², dof (fitted SED points − free parameters), N/τ, the flags of the results table (capped;
  non-stationary; μ < 0.14 caveat, decision 76) and the samples used.

Samples as in the results table: the production chain after the run's burn-in, thinned by τ_max/2 (the stored
archive, or the full chain thinned the same way). Runs of decision 79 (a1), capped runs and HolmII BH1s (6 of the
15): the half-chain burn, samples from step 7500 on.

Not drawn: 2 emission corners, where fewer than two emission quantities are defined and vary (the wind quantities
are undefined in every sample): the windless NS fits HolmIX NS6sn and NGC1313B NS6sn.

Quantities undefined in more than 5 % of a fit's samples are left out of those corners and named in the title (a
deviation from corners_v1, which drops the samples instead). In the 15 row bests this concerns the wind photosphere
radii (log_x_wind_in, log_x_wind_out; geometry corner) and the four wind emission quantities (L_iso_wind2disc,
kTwind_thick_corr_max_visible_keV, kTwind_thick_corr_max_global_keV, kT_wall_keV; emission corner) in 6 fits, with
the share of samples without a wind photosphere: HolmII BH1s 52 %, NGC300 NS6sw 19 %, NGC247S BH4s 16 %, NGC5408
BH4s 14 %, NGC6946 BH4s 12 %, NGC55 BH4s 8 %. Below 5 %, the samples are left out instead: NGC1313H NS6sw 289 of
9400 (3.1 %), NGC7793 NS7sw 23 of 8400 (0.3 %), both corners.

The scatter layers are images (opaque, indexed colours) inside vector PDFs: 58 figures, 5.0 MB (13 fits × 4 and
2 × 3).

## Sources

- **Fits, best χ², flags, N/τ:** ULXspectra branch p07-star, `docs/v1p07/results.md`, `docs/v1p07/best_eval/`,
  `docs/v1p07/capped_half_burn_79a1.json` (worktree ULXspectra-p07s, 629862b).
- **Number of fitted points (for dof):** the evaluation of the 90 bests under bc0e790 in ULXspectra branch stage1-c
  (`docs/stage1_c/eval_final49.jsonl`, 5ea4132).
- **Runs:** ULXspectra-v1p07/results and ULXspectra-c43b/results (posterior.npz or chain.npy/blobs.npy).

## Building

From a ULXspectra tree at bc0e790 (the code of the v1p07 runs), with `scripts/` of this folder:

    python3 scripts/manifest_v1p07.py P07S/docs/v1p07 S1C/docs/stage1_c/eval_final49.jsonl [--all] > scripts/manifest.json
    sh scripts/run_all_v1p07.sh scripts/manifest.json REPLOT_DIR 4     # corners_chi2_v1p07.py per fit
    python3 scripts/build_corners_v1p07.py scripts/manifest.json REPLOT_DIR corners_v1p07

Without `--all` the manifest holds the 15 row bests (row bests are chosen among all 90 fits); with `--all`, all 90
(the 402e838 version, 330 figures, 337 pages). `build_corners_v1p07.py` copies the plots to `figures/` and writes
and compiles `corners_v1p07.tex` (15 row bests: 61 pages, 5.0 MB). Set the title-page date with
`CORNERS_DATE="15 December 2026"` (default: the build date, written in as text, not \today).

The document compiles both from this folder and from the repository root (`pdflatex corners_v1p07/corners_v1p07.tex`,
as Overleaf does): `\graphicspath{{./}{corners_v1p07/}}`. Without it, a root build finds none of the figures. The
contents list each fit with its band, best χ² and dof, as links to the fit's first page (also PDF bookmarks); the
fit names in the summary table link to the same pages. The built PDF is not in the repository
(`.gitignore`). CPU: 375 s for all 90 fits, one thread each, under the CPU governor; the 15-fit version reuses
those plots unchanged.
