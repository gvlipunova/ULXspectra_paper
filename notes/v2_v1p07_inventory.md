# Inventory for decision 93: paper v2 completed with the v1p07 fits

Made 2026-12-16 09:05 (decision 93, relayed by the strategy session 09:03; Note 264).
Read-only scan of main_v2.tex, sections_v2/ and the sections/ files main_v2 inputs. No paper file changed.
Data source for every R item (P07*, relayed by strategy 09:04): final table ULXspectra-p07s/docs/v1p07/results.md (ULXspectra origin/p07-star 6f4309c (= local 7553b9d), branch p07-star, not on origin; push asked of the author); best points docs/v1p07/best_eval/*.json (90); capped ranges docs/v1p07/capped_ranges_79a1.md and capped_half_burn_79a1.json (12 runs); posterior_summary.txt/best_params.txt/posterior.npz in ULXspectra-v1p07/results/mcmc_SRC.PRESET.v1p07_0p3-{10,1p7}keV/ and, for the 25 C44-round runs, ULXspectra-c43b/results/mcmc_SRC.PRESET.TAG/. All read by absolute path only, with each run's best_eval (decision 67) and posterior_summary from the half-chain burn for capped rows (decision 79 a1), as-run beside.

Verdicts: **R** replace from v1p07 data, no new computation beyond reading/plotting (< 2 min each); **S** short script at the 15 row bests, model evaluations only, no MCMC/MC (seconds to minutes); **MC** needs new Monte Carlo, stop and list cost; **K** keep (model test, illustration or method, not a fit result), possibly with a label; **X** remove.

## A. Tables

| # | Item | Where | Verdict | Data / computation |
|---|---|---|---|---|
| A1 | tab:bestfit_params: 15 rows, χ²/n, posterior medians ±68%, 2nd-best column | sections_v2/10_results.tex:144–205 | R | canonical table + posterior_summary per row best; columns change: ε_w free in all four presets, ṁ_in/ṁ₀ → derived f_in or ṁ₀*; NS r_m col (†) stays; regenerate rows by a script (figures/make_bestfit_params_table.py reads old ULXspectra-mc b551655 summaries: new script or new input). Capped-row flags (decisions 70, 72, 73, 74, 77, 78 c, 79 a1); decision-76 μ<0.14 caveat on 3 rows. |
| A2 | tab:bestfit_params column "rms (dex)" best → with MC | same | MC (left part R) | best-fit rms = 0.08√(χ²/n) is R; the "→ MC" part needs one MC run per row best (15 runs, 10⁵–10⁶ packets). Cost to be estimated by the calc/P07* session; stop. Option: drop the MC half of the column until App. D is redone. |
| A3 | tab:bestfit_params ‡ (wind-energy test) | same, footnote | S | docs/scripts/wind_energy_check.py at the 15 row bests: model evaluations only (old run: seconds per fit). Needs the script run in P07*'s/calc session's tree (read-only rule for me) or a copy; ask who runs it. In P07*, ε_w sets f_in, so the footnote text changes. |
| A4 | tab:bestfit_params § (funnel edge, |i − θ_c| < 4°) | same, footnote | R | from best-fit i and ω (θ_c) of BH4s row bests; arithmetic only. |
| A5 | tab:bestfit_params v2 footnote (302 / 2.23 / 11 NS fill) and "Preliminary" caption line | 10_results.tex:145, 193–203 | X | removed once rows are v1p07; decision-57/87 fill-cell sentence moves to App. D if still relevant. |
| A6 | tab:fitpresets: "P07* presets; fits in progress"; upper (old) part | 10_results.tex:31–70 | R/text | drop "fits in progress"; old presets: keep as reference block or move to a note (author's choice; v2 readme says "limited number of presets"). |
| A7 | tab:masses (published) | A5_masses.tex:10–55 | K | literature, no fit dependence. |
| A8 | tab:mc_fits, tab:mc_ratio, tab:mc_calib, tab:mc_heldout_bh/ns, tab:mc_funnel, tab:ngc7793_sets, tab:therm | A3_monte_carlo.tex; 11_discussion.tex:143 | K | model tests / table construction on stated parameter sets, not fit results; label "parameter sets of earlier fits" where not already. |
| A9 | tab:params, tab:presets, tab:rsph | 02_model_overview.tex | K | already v2 (ω ≥ 0.20, P07*). |

## B. Figures

| # | Item | Where | Verdict | Data / computation |
|---|---|---|---|---|
| B1 | fig:chi2_overview | 10_results.tex:81 | R | figures/plot_chi2_overview.py reads ULXspectra-mc final_round_*.tsv (9fc8e3c) via final_round_data.py: new input from the canonical table (6 presets × 15 rows); best BH vs best NS per row. |
| B2 | fig:chi2_all | 10_results.tex:102 | R | figures/plot_chi2_all.py, same input change; caption: NS5ar open square and "three BH4a with ω < 0.20" lines go. |
| B3 | fig:best_fits_mc | 10_results.tex:118 | MC | needs MC at the 15 row bests (same runs as A2). Cost estimate needed; stop. Model curves alone are S. |
| B4 | fig:masses | A5_masses.tex:57 | R | figures/plot_mass_comparison.py; best BH fit per row (BH1s/BH4s) from the canonical table + posterior_summary. |
| B5 | A6 figures (old Figs. 24–30: spectra, M, i, r_in, ṁ₀, f_in, ε_w by source) | A6_fits_overview.tex | R (+S for spectra) | ULXspectra-mc docs/scripts/plot_fits_by_source.py with the v1p07 fit list; parameter panels from posterior_summary (R); spectra panel needs the model spectrum of each of 90 fits (S, model evaluations; or 15 row bests only, per "per-fit figures cover the 15 row bests"). Script lives in ULXspectra-mc: run read-only copy here or by the calc session. |
| B6 | fig:best_fits_components (old Fig. 31) | A6_fits_overview.tex:24 | S | docs/scripts/plot_best_fits_components.py at the 15 row bests (model split, no MC). |
| B7 | corners | corners_v1p07/ | done | 402e838 / d0c92cc pushed. |
| B8 | fig:holmix_mcnomc, fig:mc_spectra, funnel figures, fig:corrected_B, slim-disc figures, Ahlberg comparison | A3_monte_carlo.tex, 11_discussion.tex | K | model tests on stated parameter sets. |
| B9 | illustrations at NGC5408 BH3a / NGC7793 NS5r (wind_geometry, temperatures, visibility, wind_ring_spectrum, streamlines) | sections/06–08 | K (relabel) | "example parameter set" labels; redraw at v1p07 bests is optional (S). |

## C. Text quoting fit numbers or rankings

| # | Item | Where | Verdict | Data / computation |
|---|---|---|---|---|
| C1 | "The fits of this section are those of version 1 … in progress" | 10_results.tex:19–20 | R | rewrite: fits are the v1p07 round. |
| C2 | Which family fits each source (AUTHOR comment, derived list) | 10_results.tex:22–30 | R | rederive from B1; interpretation stays AUTHOR. |
| C3 | r_out sentence "only in the two poorest fits, M101ULS and NGC247SS…" | 10_results.tex:131–133 | X/R | P07* fixes r_out = 10⁹ r_g: sentence and log r_out column go. |
| C4 | tab:bestfit_params caption "ε_w fixed at 0.5 in BH4a …", ṁ_in/ṁ₀ | 10_results.tex:145–151 | R | P07* wording (ε_w free; f_in derived). |
| C5 | Sect. 7.3 with/without correction (first-round BH3a/BH4a) | 10_results.tex:207–243 | K | author's decision 2026-11-28: keep, labelled as first round; already carries the ω < 0.20 v2 remark. |
| C6 | parameters.tex old-preset paragraphs (BH0/BH2/NS2, NS ε_w = 0.5, BH3a ε_w, "24 of the 135 fits", BH0 vs BH3a χ²) | sections_v2/parameters.tex:12–41 | K or R | v1-reference text explaining why P07*; numbers are v1 fits by design. Author to say keep as motivation or shorten. |
| C7 | Wind energy test: "Of the 182 fits … 91 … 70 … 48"; "free in BH0, BH2 and BH3a and fixed at 0.5 …" | 11_discussion.tex:82–93 | S | wind_energy_check.py over the 90 v1p07 fits (model evaluations; old run of 182 fits: minutes). Rewrite for ε_w free in all presets. |
| C8 | Moving-wind section: "Applied to the 23 best fits …", "17 of the 18 fits", NGC5408 BH3a/BH2 | 11_discussion.tex:215–231 | ? | made with v1 bests and the stage-1 profiles; v1p07 bests would need the same application (S if a script exists, else MC). Ask calc session; or keep labelled as v1 fits (it motivates v3). |
| C9 | A6 text "In 8 of the 11 BH fits …", hard end, "all four NS fits" | A6_fits_overview.tex:26–28 | S | from B6 fractions. |
| C10 | A6 text "Figures 24–30 of version 1 … 13 presets …" | A6_fits_overview.tex:14–16 | R | point to the new figures, 6 presets × 15 rows. |
| C11 | A5 text "mass of the best BH fit" | A5_masses.tex:6 | R | follows B4. |
| C12 | App. D "Monte Carlo check of the best fits" (within 0.055 dex; three poorest; first-round failures; NGC247SS NS edge-on rejected) | A3_monte_carlo.tex:706–735 | MC | same runs as A2/B3. NGC247SS NS: v1p07 NS6sn is windless/edge-on with the decision-76 caveat. |
| C13 | "Of the 182 best fits of the previous round, 13 have i > 63.4°" | A3_monte_carlo.tex:682 | R | count over the 90 v1p07 bests (posterior/best_eval i). |
| C14 | f_cor: "At the 37 old BH best fits … 0.03–0.92", "of the 87 old full best fits … only NGC300 BH3…" | sections/08_spectrum.tex:91–94 | S (or K as "old fits") | recount over v1p07 bests (model diagnostic). sections/ is v1 text: v2 change needs a sections_v2 copy of 08_spectrum. |
| C15 | "1.2–2.2 R_sph at the old best fits" | sections/07_wind_temperature.tex:123 | S (or K) | as C14; needs sections_v2 copy. |
| C16 | NGC247SS band choice "Above 1.7 keV no preset reproduces …" | sections/09_fitting.tex:48–51 | check | verify against v1p07 (NGC247SS 0.3–10 BH4s 219.7 row best); sections_v2 copy if text changes. |
| C17 | 00_summary, 12_conclusions | sections/ | check | no preset names (v1 inventory); recheck once results are in. |
| C18 | A3 line 264–318: "Two fits of version 1 …", held-out NS4a–NS7 | A3_monte_carlo.tex | K | model tests of the table, labelled version 1. |

## D. Captions

| # | Item | Verdict |
|---|---|---|
| D1 | "Preliminary: fits of version 1 …" lines in fig:chi2_overview, fig:chi2_all, fig:best_fits_mc, tab:bestfit_params, fig:masses | X when each item is replaced (fig:best_fits_mc only with B3). |
| D2 | 10_results.tex:123 "Fig. 31 of version 1 (its Appendix G)" | R → new components figure (B6). |
| D3 | main_v2.tex:94–101 \newlabel stubs for fig:fits_* and fig:best_fits_components ("24–31 in v1") | X once the figures are included in v2. |

## E. Waiting on others

1. [Resolved 09:04] data paths above; the table commit 7553b9d is local in P07*'s tree; cite as "ULXspectra origin/p07-star 6f4309c (= local 7553b9d)" until pushed.
2. Who runs S scripts that live in ULXspectra-mc (wind_energy_check.py, plot_best_fits_components.py, plot_fits_by_source.py): I may only read P07*'s tree; copying a script into the paper repo is possible if strategy agrees.
3. MC items (A2 right half, B3, C12): cost estimate from the calc/P07* session; then the author decides.
4. Author: C6 (keep v1-motivation text), A6 (old presets block), C8 (moving-wind numbers on v1 fits).

## Status 2026-12-16 09:26 (decision 93)
- Done (local): tables A1 (tab:bestfit_params, 9ae8203; ‡ e334015), tab:fitpresets (94 b, b98056d); figures chi2_overview, chi2_all, masses (23dee94), fits_spectra and best_fits_components (e334015); text C1, C2, C3, C13 (595fca2), 07/08 numbers (e334015), wind-energy paragraph (e334015), parameters.tex (94 a, b98056d); MC items relabelled as v1 (52025ab).
- C16 checked: text holds; a possible v2 sentence (BH4s reaches the hard part at the funnel edge from the disc) sent to strategy for the author. C17 checked: no change.
- Waiting: parameter panels (Figs. 25-30 of v1) at the v1p07 fits (calculation session); NGC1313H wind share (Q4); MC items (decision 95); 94 c recompute (last); author: shading of NGC247S/SS in fig:fits_spectra, "(explain)" in the wind-energy paragraph.
