# Corner plots with χ² of the version-1 refits (v1p07)

`corners_v1p07.tex` is a separate document, not part of `main.tex` (author 2026-12-14: "remake for the version-1
refits figures with corners to show chi2 values"; ~20:47: "I meant only the 15 best fits"). It holds the corner
plots of the 15 row bests of the v1p07 results table: for each source and band, the fit with the lowest best χ²
(10 v1p07 runs and 5 C44-round NS runs that the table reuses). The first version (402e838) held all 90 fits; the
scripts still make that version with `--all` (see Building).

Each fit starts on a new page and has up to three corners, always in this sequence (author 2026-12-15 ~14:2x:
"Sampled parameters in physical units page - is not needed. derived geometry contains rin and inclination again.
Can you try to get rid of repetitions and systemize the order of corner plots"):
- the sampled free parameters;
- derived geometry;
- derived emission.

The physical-units corner of `corners_v1` is no longer made.

**No repetitions.** The derived corners leave out every quantity that is a sampled free parameter of the fit in
another form (`SAMPLED_FORM` in `corners_chi2_v1p07.py`):
- m = 10^log_m_bh, log ṁ₀, R_in,disc = r_in_factor, log x_launch, log η_magn, cos θ_w = omega_frac, i = incl_deg
  (as defined in `psrcs/corner_specs_mcmc.py`).
- Also any quantity that is exactly a monotonic function of one sampled parameter in the fit's samples (rank
  correlation |ρ| = 1 to 1e-9). In the 15 this is only the spherization radius of the windless NS6sn fits, which
  equals x_launch there.
- A near-proportionality is physics, not a repeat, and the quantity stays: x_sp ∝ ṁ₀ in NS fits, |ρ| 0.96–0.99997.
- What each fit leaves out is named under its heading and recorded in `log.json` (`repeats_removed`).

What the geometry corner keeps: log x_sp, log x_wind,in, log x_wind,out and ṁ_w/ṁ₀ (the wind radii only where they
are defined in ≥ 95 % of the samples). The emission corner has no repeats.

**Layout:**
- The figure titles hold only the fit, the corner kind, best χ², dof, N/τ, flags and samples, wrapped to the corner's
  width.
- The longer notes are in the text with readable names, as on the axes: the repeats under each fit's heading, and the
  quantities left out because they are undefined in part of the samples in each figure's caption.
- Corners with 2–3 quantities are drawn at least 6.5 in wide, so that they fill the page width like the larger ones.

**One quantity order in every corner, for all presets** (`CANON`; absent quantities are skipped):
1. mass, accretion rate;
2. radii from inside out: r_in, magnetospheric parameter η, spherization x_sp, launch x_launch, wind photosphere
   in and out, outer disc radius;
3. wind: ε_w, ṁ_w/ṁ₀, β_w, opening (ω, cos θ_w);
4. inclination i.

Emission: maximum temperatures from inside out (disc, funnel wall, wind visible, wind global), then f_T,cor and
L_wind/L_disc (isotropic).

**Source order:** one list in `build_corners_v1p07.py` (`SOURCE_ORDERS`), chosen with env `CORNERS_SOURCE_ORDER`:
- `paper` (default): the order of the paper's source table, tab:sources in sections/09_fitting.tex (code names);
- `numeric`: Holmberg II, IX, M51, M81, M101, then NGC by number.

Within a source, 0.3–10 keV comes before 0.3–1.7 keV.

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

Not drawn: 4 corners, where fewer than two quantities are defined and vary. These are the geometry and emission
corners of the windless NS fits HolmIX NS6sn and NGC1313B NS6sn: no wind photosphere, and the rest of the geometry
is sampled parameters or constant.

Quantities undefined in more than 5 % of a fit's samples are left out of those corners and named in the title (a
deviation from corners_v1, which drops the samples instead). In the 15 row bests this concerns the wind photosphere
radii (log_x_wind_in, log_x_wind_out; geometry corner) and the four wind emission quantities (L_iso_wind2disc,
kTwind_thick_corr_max_visible_keV, kTwind_thick_corr_max_global_keV, kT_wall_keV; emission corner) in 6 fits, with
the share of samples without a wind photosphere: HolmII BH1s 52 %, NGC300 NS6sw 19 %, NGC247S BH4s 16 %, NGC5408
BH4s 14 %, NGC6946 BH4s 12 %, NGC55 BH4s 8 %. Below 5 %, the samples are left out instead: NGC1313H NS6sw 289 of
9400 (3.1 %), NGC7793 NS7sw 23 of 8400 (0.3 %), both corners.

The scatter layers are images (opaque, indexed colours) inside vector PDFs: 41 figures, 2.7 MB (13 fits × 3 and
2 × 1); document 45 pages, 2.8 MB.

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
and compiles `corners_v1p07.tex` (15 row bests: 45 pages, 2.8 MB). Set the title-page date with
`CORNERS_DATE="15 December 2026"` (default: the build date, written in as text, not \today).

The document compiles both from this folder and from the repository root (`pdflatex corners_v1p07/corners_v1p07.tex`,
as Overleaf does): `\graphicspath{{./}{corners_v1p07/}}`. Without it, a root build finds none of the figures. The
contents list each fit with its band, best χ² and dof, as links to the fit's first page (also PDF bookmarks); the
fit names in the summary table link to the same pages. The built PDF is not in the repository
(`.gitignore`). CPU: 375 s for all 90 fits in the first version, one thread each, under the CPU governor; this version
(three corners, no repeats, canonical order) 32 s for the 15 fits.
