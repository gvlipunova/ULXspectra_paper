# Cyg X-3: notes for the paper (from the code session)

These notes come from the code session in `ULXspectra` (branch `fix-results-integrity`) and record work
on Cyg X-3. They are numbered: new notes are appended, and edited notes keep their number.
The data files live outside both repositories, in `ULX_spectra/data/CygX3/`; that folder's `README.md`
has the full catalogue.

## Note 1 (2026-12-01): why Cyg X-3, and what is known

Cyg X-3 is a Wolf-Rayet X-ray binary with an orbital period of 4.8 h.
It is argued to be an obscured ULX seen close to face-on, through a funnel in an optically thick outflow.

- The IXPE polarisation is high and nearly independent of energy, about 20% in the hard state and 10–12%
  in the intermediate and ultrasoft states. It is interpreted as reflection and scattering of a hidden
  source by the funnel walls (Veledina et al. 2024a, b).
- Ahlberg et al. (2026) model polarisation from funnel-type outflows. A low albedo gives high
  polarisation but weak collimation; a high albedo gives the reverse. They propose that the state
  transitions are reflection from the funnel surface plus scattering in a diffuse medium above the funnel.
  - Their adopted values: i ≈ 30°, M ~ 3 M☉, funnel grazing angle α ≲ 15°, outflow optical depth
    τ_outfl = 18, albedo λ = 1/6.
  - Their paper gives no spectra or SED.
- Distance: d = 9.67 (+0.53/−0.48) kpc from the VLBA parallax (Reid & Miller-Jones 2023).
- Inclination: i = 29.5 ± 1.2° (Antokhin et al. 2022).
- The intrinsic luminosity is very uncertain:
  - 1.6–4.7 × 10³⁸ erg/s: isotropic, absorption-corrected, five states (Hjalmarsdotter et al. 2009).
  - About 1.4 × 10³⁹ erg/s: Veledina et al. 2024b.
  - 7 × 10⁴⁰ to 5 × 10⁴¹ erg/s: funnel models (Chaurasia et al. 2025).

## Note 2 (2026-12-01): data available for an SED

- **No machine-readable absorption-corrected X-ray spectrum is published** (searched VizieR, Zenodo
  and the papers below). Absorption-corrected X-ray SEDs are therefore being made with XSPEC from the
  public data (NuSTAR, IXPE, NICER, Swift, INTEGRAL), in every state. They will appear on branch
  `cygx3-seds`.
- **Published models that are absorption-corrected or intrinsic:**
  - Hjalmarsdotter et al. 2009: RXTE, five states, eqpair.
  - Hjalmarsdotter et al. 2008: INTEGRAL hard state.
  - Zdziarski et al. 2010: RXTE hard state, compps in a Compton-thick cloud.
  - Veledina et al. 2024b: IXPE ultrasoft, diskbb.
  - Chaurasia et al. 2025: AstroSat + Insight-HXMT soft state.
- **Observed spectra and fluxes:**
  - Veledina et al. 2024a: NuSTAR 90802323004 (hard) and 90801336002 (intermediate).
  - Koljonen et al. 2018: hypersoft state, NuSTAR 90202051002.
  - Koljonen & Tomsick 2020: hard state, NuSTAR 10102002002.
  - Cangemi et al. 2021: INTEGRAL state-stacked spectra.
  - Szostek et al. 2008 and Koljonen et al. 2010: RXTE state classification.
- **IR photometry** (2MASS JHK, AllWISE W1–W4, Spitzer Cygnus-X IRAC + MIPS 24 µm, ISO):
  - Dereddened with A_λ ∝ λ^−2.14 for two extinction values: A_K = 1.44 (Koljonen & Maccarone 2017)
    and A_K = 2.1 (van Kerkwijk et al. 1996).
  - The resulting νLν is about 10³⁵–3 × 10³⁶ erg/s at 1–5 µm for A_K = 1.44. J reaches 2 × 10³⁷ erg/s
    for A_K = 2.1, so it depends strongly on the extinction.
  - This IR is dominated by free-free emission from the Wolf-Rayet wind (van Kerkwijk et al. 1996;
    Koch-Miramond et al. 2002), so for the disc+wind model it is an upper limit.
  - The bands come from different epochs, and the source is variable.
- **Radio and mm:** 1.2–225 GHz, about 80–140 mJy, from the jet (Veledina et al. 2024a, Table 2).
- **γ-rays:** Fermi-LAT, AGILE, LHAASO. These are outside the energy range of the model.

## Note 3 (2026-12-01): implications for fitting with the code

- The model gives the observed νLν at inclination i, but in Cyg X-3 the observed X-rays may be mostly
  scattered or reflected light from a hidden source.
- So a fit that leaves i free and fits the X-ray SED alone is not directly comparable with the funnel
  picture. A comparison has to check that the best-fit i and Ṁ are compatible with i ≈ 30° and with
  the polarimetric constraint that the source is hidden.

## References

All arXiv IDs below are from the literature search. Check them before they go into `refs.bib`
(VERIFY).

- Ahlberg V., Veledina A., Churazov E., Khabibullin I. 2026, A&A 713, A216, arXiv:2605.29487
  (already in refs.bib as Ahlberg2026).
- Antokhin I. I. et al. 2022, arXiv:2112.04805.
- Cangemi F. et al. 2021, A&A 645, A60, arXiv:2011.06863.
- Chaurasia et al. 2025, ApJ, arXiv:2505.02982.
- Hjalmarsdotter L. et al. 2008, arXiv:0707.2032.
- Hjalmarsdotter L. et al. 2009, arXiv:0810.1685.
- Koch-Miramond L. et al. 2002, A&A 396, 877, arXiv:astro-ph/0207466.
- Koljonen K. I. I. et al. 2010, arXiv:1003.4351.
- Koljonen K. I. I. et al. 2018, A&A 612, A27, arXiv:1712.07933.
- Koljonen K. I. I., Maccarone T. J. 2017, arXiv:1708.04050.
- Koljonen K. I. I., Tomsick J. A. 2020, arXiv:2004.08536.
- Reid M. J., Miller-Jones J. C. A. 2023, ApJ 959, 85, arXiv:2309.15027.
- Szostek A., Zdziarski A. A., McCollough M. L. 2008, arXiv:0803.2217.
- van Kerkwijk M. H. et al. 1996, arXiv:astro-ph/9604100.
- Veledina A. et al. 2024a, Nature Astronomy, arXiv:2303.01174.
- Veledina A. et al. 2024b, A&A, arXiv:2407.02655.
- Zdziarski A. A., Misra R., Gierliński M. 2010, arXiv:0905.1086.
- Zdziarski A. A. et al. 2012, arXiv:1205.4402.
