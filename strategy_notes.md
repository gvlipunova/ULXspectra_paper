# P07* strategy: notes for the paper (from the strategy session)

These are the reports of the strategy session (`muses01-ULX-strategy`).
The author asked for them on 2026-12-07: "add every time report to Notes to session "ULX paper"".
They are numbered: new reports are appended, and edited ones keep their number.
They are the strategy session's own reports, not yet checked by the paper session.
The paper text does not change because of them until the author decides.

Sources:
- the plan: `ULX_spectra/mcmcfit/strategy_2026-12-06_P07star.md`;
- the code: branch `p07-star` (worktree `ULXspectra-p07s`);
- details: `docs/p07star/results.md` and `docs/c42/results.md`.

## Note 1 (2026-12-06): strategy, P07* as the physical baseline

- Problem: some fits are too soft at high energies and too hard at low energies.
- Decision: P07* is the physical family. The P07 link (eqs. 21, 23) uses ṁ0* = ṁ0·6 r_g/r_in, which ties f_in to ε_w and R_sph/r_in.
- Presets: BH1s, BH4s, NS6s, NS7s, with log_r_out_factor = 9 and r_in ≥ 1 r_g. The free-f_in presets stay only as an unconstrained reference.
- Dropped: the free-f_in siblings and BH1sL. The author rejected a toll of the form ε_w(1 − f_in), because f_in depends on ε_w and on advection.
- Evidence: BH0 (P07) fits the soft sources as well as BH3a. The hard sources prefer SS73/BH3a with ε_w ≈ 0.
- Implemented: P07* in C and in the Python mirror (cc49f14).
- Edge fix below ṁ0* = 5 (e9fa1a9).
  - For 2.5 < ṁ0* < 5, R_sph is matched to the mass loss: x_sp − 1 ∝ (1 − f_in)ṁ0*, equal to eq. 21 at 5.
  - The launch-toll zone now closes continuously at ṁ0* = 2.5.
- Table coverage on the P07* track:
  - BH1s is fine and BH4s marginal;
  - NS6s has empty central cells at τ 300–1000. Decide after section C.
- Later, after section C: an NS preset with ω free. It needs MC runs for the dipole central classes at the other θ_c nodes.

## Note 2 (2026-12-06): C36 refits

- C36 extended the MC transfer table to τ_j > 100. τ_j is measured along θ_tau from each τ⊥ = 1 ring, not τ⊥.
  - New bins at 300, 1000 and 3000; 307 runs; the cap applies only above max(deepest cell, 3000).
- Refits: of 195 stored bests, only 8 moved by more than 0.05 dex.
- See also code-repo Notes 56 and 59 and question A33 in `questions_from_paper.md`.

## Note 3 (2026-12-06): C42, table discontinuities (2ba53a3, pushed)

- The main step is at the funnel edge cos θ_c: the scattered-light profile switches there, by up to ×3.
- New switch `mc_smooth_lookup`. Setting 6 smooths the edge and blends the classes within ±10% of an edge.
  - Held-out MC/C unchanged; run time ×1.00.
  - 157 bests change by ≤ 0.07 dex. Five bests sat within 0.17° of θ_c.
- Author: use setting 6 for the P07* track. The code default stays 0.

## Note 4 (2026-12-06/07): grid smoothing for P07* (on in the P07* presets)

- `toll_ring_fraction` (2b92389, pushed): the ring that straddles R_sph gets T⁴(1 − ε_w φ), where φ is its share of the dissipation inside R_sph.
- `ph_edge_fraction` (adba534, push approved 2026-12-07): the outer edge of the wind photosphere (τ⊥ = 1) is found by regula falsi and inserted as a ring edge.
- Effect, J (dex) in the ε_w 0.99 scan:

  | keV | no smoothing | toll fix | + outer edge |
  |---|---|---|---|
  | 5 | 1.32 | 1.19 | 0.17 |
  | 10 | 2.93 | 2.48 | 0.35 |

- f_cor and L_wind are now continuous. The reference models change by ≤ 0.035 dex.
- Next (author 2026-12-07): the same insertion at the inner edge of the photosphere. That jump is −8% in L_disc and +0.03 dex at 5 keV.

## Note 5 (2026-12-07 05:01): refits of the five funnel-edge fits with setting 6 (7add430)

χ² in three steps: old best with the old lookup → the same point with setting 6 → refit.

| fit | χ² | i − θ_c after |
|---|---|---|
| NGC5408 BH4a | 35.5 → 115 → 1.99 | +1.1° |
| HolmII BH2 | 11.0 → 149 → 12.9 | −0.18° |
| NGC6946 BH2 | 32.9 → 203 → 34.3 | −0.08° |
| NGC5408 BH2 (from mc36) | 2.23 → 137 → 2.35 | +0.97° |
| HolmII BH1a | 2.62 → 7.5 → 1.96 | +1.05° |

- NGC5408 BH4a found another mode: ω 0.65, i 50.5°, r_in 1.05. That mode gives χ² 1.99 with the old lookup too, so the old fit had missed it.
- HolmII BH2 and NGC6946 BH2 keep their bests on a narrow ridge at θ_c. Their posterior bulk lies about 20° inside.
- HolmII BH1a did not converge (n/τ 11.5).

## Note 6 (2026-12-07): author decisions

- New fits start from random walkers over the prior, not from balls around the stored bests, because new solutions keep turning up.
- Extend HolmII BH1a until it converges.
- Section C and the HolmII BH1a run wait until the author has asked another session something.

## Note 7 (2026-12-07, about 08:50): model development map updated to 7 December

- Map: https://claude.ai/artifact/LyChLFquogGLDP1vxBjRnj (version 1796633545-f229).
- Done: C36 (307 runs, 8 refits), C42 (continuous lookup), the table disc test (no rebuild), C40/A5, v1 against the moving-wind MC (code-repo Note 60).
- New line "P07*: the physical baseline":
  - done: C41, the edge fix, the presets, the toll ring, the outer edge of the photosphere;
  - under way: the inner edge;
  - planned: section C, then the NS preset with ω free.
- Rule (author 2026-12-07): new fits start from random walkers over the prior.
